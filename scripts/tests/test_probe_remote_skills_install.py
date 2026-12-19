from __future__ import annotations

import importlib.util
import json
import os
import signal
import time
from unittest.mock import patch
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('remote_probe', ROOT / 'scripts/probe_remote_skills_install.py')


class RemoteSkillsProbeTests(unittest.TestCase):
    def setUp(self):
        self.probe = importlib.util.module_from_spec(SPEC)
        SPEC.loader.exec_module(self.probe)

    def test_success_and_failure_keep_command_logs_and_exit_status(self):
        # 忽略子进程退出码或丢失日志会让此测试失败。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for code, want in [(0, 'PASS'), (7, 'FAIL')]:
                log = root / f'{code}.log'
                result = self.probe.run_command(
                    [sys.executable, '-c', f'print("evidence"); raise SystemExit({code})'],
                    cwd=root, env=None, timeout=5, log=log,
                )
                self.assertEqual(result['status'], want)
                self.assertEqual(result['returncode'], code)
                self.assertIn('evidence', log.read_text())

    def test_timeout_is_a_failed_harness_observation(self):
        # 超时被误记为 PASS 或误用 CLI 超时诊断会让此测试失败。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            result = self.probe.run_command(
                [sys.executable, '-c', 'import time; time.sleep(10)'],
                cwd=root, env=None, timeout=0.1, log=root / 'timeout.log',
            )
            self.assertEqual(result['status'], 'FAIL')
            self.assertEqual(result['reason'], 'HARNESS_TIMEOUT')
            self.assertLess(result['seconds'], 3)

    def test_timeout_stops_descendants_not_just_command_parent(self):
        # 只 kill 父进程会留下后台下载；后代不得在超时后写入文件。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            ready, leaked = root / 'ready', root / 'leaked'
            child = ('from pathlib import Path; import time; '
                     f'Path({str(ready)!r}).write_text("ready"); '
                     f'time.sleep(2); Path({str(leaked)!r}).write_text("orphan")')
            parent = ('import subprocess, sys, time; '
                      f'subprocess.Popen([sys.executable, "-c", {child!r}]); time.sleep(10)')
            result = self.probe.run_command(
                [sys.executable, '-c', parent], cwd=root, env=None,
                timeout=1, log=root / 'descendant.log',
            )
            self.assertTrue(ready.exists(), 'descendant did not start before timeout')
            self.assertEqual(result['reason'], 'HARNESS_TIMEOUT')
            time.sleep(1.3)
            self.assertFalse(leaked.exists(), 'descendant survived the command deadline')

    def test_integrity_rejects_missing_changed_and_extra_resources(self):
        # 只校验 SKILL.md 或只比文件数量会漏掉资源缺损和内容变化。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, installed = root / 'source', root / 'installed'
            source.mkdir()
            installed.mkdir()
            for folder in [source, installed]:
                (folder / 'SKILL.md').write_text('name: functional-testing\n')
                (folder / 'prompt.md').write_text('expected prompt\n')
            self.assertEqual(self.probe.compare_trees(source, installed)['status'], 'PASS')
            (source / 'resource.md').write_text('required\n')
            (installed / 'prompt.md').write_text('corrupted\n')
            (installed / 'extra.md').write_text('unexpected\n')
            result = self.probe.compare_trees(source, installed)
            self.assertEqual(result['status'], 'FAIL')
            self.assertEqual(result['missing'], ['resource.md'])
            self.assertEqual(result['changed'], ['prompt.md'])
            self.assertEqual(result['extra'], ['extra.md'])

    def test_missing_source_and_installation_cannot_pass_as_empty_trees(self):
        # 两个缺失目录不可因空清单相等而通过。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            result = self.probe.compare_trees(root / 'source', root / 'installed')
            self.assertEqual(result['status'], 'FAIL')


    def test_missing_git_blocks_probe_and_marks_installations_not_run(self):
        # 前置工具缺失时不得输出成功，也不得把未执行安装隐藏为零样本。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            output = root / 'evidence'
            result = subprocess.run(
                [sys.executable, str(ROOT / 'scripts/probe_remote_skills_install.py'),
                 '--output', str(output), '--trials', '1'],
                env={**os.environ, 'PATH': str(root)}, capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            summary = json.loads((output / 'summary.json').read_text())
            self.assertEqual(summary['status'], 'BLOCKED')
            self.assertEqual(sum(s['status'] == 'NOT_RUN' for s in summary['steps']), 3)

    def test_existing_evidence_is_preserved(self):
        # 重复运行不得覆盖上次输出或清理已有文件。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / 'summary.json').write_text('previous evidence')
            result = subprocess.run(
                [sys.executable, str(ROOT / 'scripts/probe_remote_skills_install.py'),
                 '--output', str(root)], capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual((root / 'summary.json').read_text(), 'previous evidence')


    def test_extra_directory_symlink_cannot_hide_from_integrity_check(self):
        # rglob 默认不进入目录链接；链接本身仍必须参与完整性比较。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source, installed = root / 'source', root / 'installed'
            source.mkdir()
            installed.mkdir()
            (source / 'SKILL.md').write_text('skill')
            (installed / 'SKILL.md').write_text('skill')
            (installed / 'hidden-resources').symlink_to(source, target_is_directory=True)
            result = self.probe.compare_trees(source, installed)
            self.assertEqual(result['status'], 'FAIL')
            self.assertEqual(result['extra'], ['hidden-resources'])

    def test_source_drift_does_not_mask_an_install_command_failure(self):
        # 用受控外部命令结果驱动真实主流程，来源漂移不能覆盖确定性 FAIL。
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / 'evidence'
            reference = None
            def external_command(command, *, cwd, env, timeout, log):
                nonlocal reference
                log.write_text('functional-testing\n')
                result = {'status': 'PASS', 'returncode': 0, 'seconds': 0, 'log': log.name}
                if log.name == 'reference-clone.log':
                    reference = Path(command[-1])
                    for language in ['en', 'zh']:
                        leaf = reference / f'skills/{language}/testing-types/functional-testing'
                        leaf.mkdir(parents=True)
                        (leaf / 'SKILL.md').write_text('skill')
                elif log.name == 'reference-head.log':
                    log.write_text('a' * 40 + '\n')
                elif log.name == 'remote-head-after.log':
                    log.write_text('b' * 40 + '\tHEAD\n')
                elif log.name == '1-en-install.log':
                    result.update(status='FAIL', returncode=7)
                elif 'install.log' in log.name:
                    dest = Path(env['HOME']) / '.agents/skills/functional-testing'
                    dest.mkdir(parents=True)
                    (dest / 'SKILL.md').write_text('skill')
                return result
            with patch.object(self.probe, 'run_command', side_effect=external_command), \
                 patch.object(sys, 'argv', ['probe', '--output', str(output), '--trials', '1']):
                self.assertEqual(self.probe.main(), 1)
            summary = json.loads((output / 'summary.json').read_text())
            self.assertEqual(summary['status'], 'FAIL')
            self.assertEqual(summary['source_stability'], 'BLOCKED')

    def test_sigterm_preserves_summary_and_stops_active_child(self):
        # 模拟 CI 取消发生在第一次预检查中，验证真实信号与进程组清理。
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            tools = root / 'bin'
            tools.mkdir()
            marker = root / 'pid'
            git = tools / 'git'
            git.write_text(f'#!{sys.executable}\nimport os, time\nfrom pathlib import Path\n'
                           'Path(os.environ["PROBE_CHILD_MARKER"]).write_text(str(os.getpid()))\n'
                           'time.sleep(30)\n')
            git.chmod(0o755)
            output = root / 'evidence'
            process = subprocess.Popen(
                [sys.executable, str(ROOT / 'scripts/probe_remote_skills_install.py'),
                 '--output', str(output), '--trials', '1'],
                env={**os.environ, 'PATH': str(tools), 'PROBE_CHILD_MARKER': str(marker)},
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            child_pid = None
            try:
                deadline = time.monotonic() + 5
                while not marker.exists() and time.monotonic() < deadline:
                    time.sleep(0.01)
                self.assertTrue(marker.exists(), 'probe did not start child')
                child_pid = int(marker.read_text())
                process.send_signal(signal.SIGTERM)
                self.assertNotEqual(process.wait(timeout=5), 0)
                self.assertTrue((output / 'summary.json').exists(), 'cancelled probe lost summary')
                summary = json.loads((output / 'summary.json').read_text())
                self.assertEqual(summary['status'], 'BLOCKED')
                self.assertTrue(any(step.get('reason') == 'CANCELLED' for step in summary['steps']))
                self.assertEqual(sum(step['status'] == 'NOT_RUN' for step in summary['steps']), 3)
                with self.assertRaises(ProcessLookupError):
                    os.kill(child_pid, 0)
            finally:
                if process.poll() is None:
                    process.kill()
                    process.wait()
                if child_pid:
                    try:
                        os.killpg(child_pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass


if __name__ == '__main__':
    unittest.main()
