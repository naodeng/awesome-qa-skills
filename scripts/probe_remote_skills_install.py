#!/usr/bin/env python3
"""Probe public GitHub distribution independently of the checkout compatibility gate."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
import platform
import os
from pathlib import Path
import re
import signal
import subprocess
import tempfile
import time

SOURCE = 'naodeng/awesome-qa-skills'
REMOTE = f'https://github.com/{SOURCE}.git'


def run_command(command, *, cwd, env, timeout, log):
    """保留命令日志和真实退出状态，超时时终止本次进程组。"""
    started = time.monotonic()
    result = {'command': command, 'log': log.name}
    with log.open('w', encoding='utf-8') as stream:
        try:
            process = subprocess.Popen(command, cwd=cwd, env=env, stdout=stream,
                                       stderr=subprocess.STDOUT, start_new_session=True)
        except OSError as error:
            stream.write(str(error))
            return {**result, 'status': 'BLOCKED', 'reason': str(error), 'seconds': 0}
        try:
            process.wait(timeout=timeout)
            result['status'] = 'PASS' if process.returncode == 0 else 'FAIL'
        except subprocess.TimeoutExpired:
            result.update(status='FAIL', reason='HARNESS_TIMEOUT')
        except KeyboardInterrupt:
            result.update(status='BLOCKED', reason='CANCELLED')
        finally:
            if result.get('reason') in ('HARNESS_TIMEOUT', 'CANCELLED'):
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass  # 进程组已自然退出，无需再次终止。
            process.wait()

    return {**result, 'returncode': process.returncode,
            'seconds': round(time.monotonic() - started, 3)}


def file_manifest(directory):
    """对完整 Skill 目录生成路径和内容摘要，不排除 Eval 或资源。"""
    manifest = {}
    for path in sorted(directory.rglob('*')):
        relative = path.relative_to(directory).as_posix()
        if path.is_symlink():
            manifest[relative] = 'symlink:' + str(path.readlink())
        elif path.is_file():
            manifest[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return manifest


def compare_trees(source, installed):
    """逐文件校验安装副本，拒绝缺失目录、资源缺损和内容漂移。"""
    if not (source / 'SKILL.md').is_file() or not (installed / 'SKILL.md').is_file():
        return {'status': 'FAIL', 'reason': 'Missing source or installed SKILL.md'}
    expected, actual = file_manifest(source), file_manifest(installed)
    missing = sorted(expected.keys() - actual.keys())
    extra = sorted(actual.keys() - expected.keys())
    changed = sorted(path for path in expected.keys() & actual.keys()
                     if expected[path] != actual[path])
    return {'status': 'FAIL' if missing or extra or changed else 'PASS',
            'expected_files': len(expected), 'installed_files': len(actual),
            'missing': missing, 'extra': extra, 'changed': changed}


def main():
    """隔离 HOME 和缓存，记录基准来源、重复远程发现与双语安装证据。"""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True, help='New evidence directory')
    parser.add_argument('--trials', type=int, default=3)
    parser.add_argument('--timeout', type=float, default=360, help='Per-command harness seconds')
    parser.add_argument('--cli-version', default='1.11.0', help='Exact CLI version; never latest')
    args = parser.parse_args()
    if args.trials < 1 or not math.isfinite(args.timeout) or args.timeout <= 0 or not re.fullmatch(r'\d+\.\d+\.\d+', args.cli_version):
        parser.error('Require positive trials/timeout and an exact x.y.z CLI version')
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error('Output directory must be empty; existing evidence is preserved')
    output.mkdir(parents=True, exist_ok=True)
    summary = {'source': SOURCE, 'cli_version': args.cli_version, 'trials': args.trials,
               'harness_timeout_seconds': args.timeout, 'steps': [], 'status': 'NOT_RUN',
               'started_at_utc': datetime.now(timezone.utc).isoformat(), 'platform': f'{platform.system()} {platform.release()} {platform.machine()}',
               'timing_scope': 'npm bootstrap separate; CLI trials reuse npm cache, fresh HOME/clone',
               'wire_bytes': 'NOT_MEASURED', 'pure_discovery_seconds': 'NOT_MEASURED'}
    (output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')

    def record(phase, command, *, cwd, env, trial=None):
        """每条命令结束即落盘；取消时将控制权交给统一收口。"""
        label = f'{trial}-{phase}' if trial is not None else phase
        step = {'phase': phase, **run_command(command, cwd=cwd, env=env,
                    timeout=args.timeout, log=output / f'{label}.log')}
        if trial is not None:
            step['trial'] = trial
        summary['steps'].append(step)
        (output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
        if step.get('reason') == 'CANCELLED':
            raise KeyboardInterrupt
        return step

    def cancel(signum, frame):
        """把 CI 的 SIGTERM 转为可记录且能清理子进程的取消。"""
        raise KeyboardInterrupt

    previous_handler = signal.signal(signal.SIGTERM, cancel)
    try:
        with tempfile.TemporaryDirectory(prefix='qa-remote-probe-') as temporary:
            root = Path(temporary)
            env = dict(os.environ, HOME=str(root / 'bootstrap-home'),
                       XDG_CONFIG_HOME=str(root / 'bootstrap-home/.config'),
                       TMPDIR=str(root), DISABLE_TELEMETRY='1', DO_NOT_TRACK='1', CI='1',
                       npm_config_ignore_scripts='true', npm_config_fetch_retries='0',
                       npm_config_fetch_timeout='30000')
            Path(env['HOME']).mkdir()
            npx = ['npx', '--yes', '--cache', str(root / 'npm-cache'), f'skills@{args.cli_version}']
            commands = [('git-version', ['git', '--version']), ('node-version', ['node', '--version']),
                        ('npm-version', ['npm', '--version']), ('npm-bootstrap', npx + ['--version']),
                        ('reference-clone', ['git', 'clone', '--depth=1', REMOTE, str(root / 'reference')])]
            for label, command in commands:
                result = record(label, command, cwd=root, env=env)
                if result['status'] != 'PASS':
                    break
            if all(step['status'] == 'PASS' for step in summary['steps']):
                reference = root / 'reference'
                head = record('reference-head', ['git', '-C', str(reference), 'rev-parse', 'HEAD'],
                              cwd=root, env=env)
                if head['status'] != 'PASS':
                    return 1
                sha = (output / 'reference-head.log').read_text().strip()
                if not re.fullmatch(r'[0-9a-f]{40}', sha):
                    head.update(status='FAIL', reason='Invalid reference SHA')
                    return 1
                summary['reference_sha'] = sha
                summary['reference_pack_bytes'] = sum(
                    p.stat().st_size for p in (reference / '.git/objects/pack').glob('*.pack'))
                for language in ['en', 'zh']:
                    skill = reference / f'skills/{language}/testing-types/functional-testing'
                    (output / f'{language}-expected-manifest.json').write_text(
                        json.dumps(file_manifest(skill), indent=2) + '\n')
                for trial in range(1, args.trials + 1):
                    for mode in ['discovery', 'en-install', 'zh-install']:
                        label = f'{trial}-{mode}'
                        home = root / label
                        home.mkdir()
                        trial_env = dict(env, HOME=str(home), XDG_CONFIG_HOME=str(home / '.config'),
                                         GIT_TRACE2_EVENT=str(output / f'{label}-git-trace.jsonl'))
                        source = (f'https://github.com/{SOURCE}/tree/main/skills/zh'
                                  if mode == 'zh-install' else SOURCE)
                        flags = (['--list'] if mode == 'discovery' else
                                 ['--skill', 'functional-testing', '-g', '-a', 'codex', '-y'])
                        result = record(mode, npx + ['add', source] + flags, cwd=root,
                                        env=trial_env, trial=trial)
                        if result['status'] == 'PASS':
                            if mode == 'discovery':
                                if 'functional-testing' not in (output / f'{label}.log').read_text():
                                    result.update(status='FAIL', reason='Missing functional-testing discovery')
                            else:
                                language = mode[:2]
                                result['integrity'] = compare_trees(
                                    reference / f'skills/{language}/testing-types/functional-testing',
                                    home / '.agents/skills/functional-testing')
                                result['status'] = result['integrity']['status']
                                lock = home / '.agents/.skill-lock.json'
                                if lock.exists():
                                    (output / f'{label}-lock.json').write_text(lock.read_text())
                        (output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
                        print(f"{label}: {result['status']} ({result['seconds']}s)", flush=True)
                end = record('remote-head-after', ['git', 'ls-remote', REMOTE, 'HEAD'],
                             cwd=root, env=env)
                if end['status'] == 'PASS':
                    remote_head = (output / 'remote-head-after.log').read_text().split()
                    if not remote_head or not re.fullmatch(r'[0-9a-f]{40}', remote_head[0]):
                        end.update(status='FAIL', reason='Invalid remote HEAD response')
                    else:
                        summary['remote_sha_after'] = remote_head[0]
    except KeyboardInterrupt:
        if not any(step.get('reason') == 'CANCELLED' for step in summary['steps']):
            summary['steps'].append({'phase': 'probe', 'status': 'BLOCKED', 'reason': 'CANCELLED'})
    except (OSError, UnicodeError) as error:
        summary['steps'].append({'phase': 'probe', 'status': 'FAIL', 'reason': str(error)})
    finally:
        signal.signal(signal.SIGTERM, previous_handler)
        completed = {(step.get('trial'), step['phase']) for step in summary['steps']}
        for trial in range(1, args.trials + 1):
            for mode in ['discovery', 'en-install', 'zh-install']:
                if (trial, mode) not in completed:
                    summary['steps'].append({'trial': trial, 'phase': mode, 'status': 'NOT_RUN',
                                             'reason': 'Prerequisite failed'})
        statuses = [step['status'] for step in summary['steps']]
        summary['status'] = 'FAIL' if 'FAIL' in statuses else ('BLOCKED' if 'BLOCKED' in statuses else 'PASS')
        if summary.get('remote_sha_after') and summary['remote_sha_after'] != summary['reference_sha']:
            summary['source_stability'] = 'BLOCKED'
            summary['source_stability_reason'] = 'Remote HEAD changed; rerun against a stable source'
            if summary['status'] == 'PASS':
                summary['status'] = 'BLOCKED'
        (output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(f"{summary['status']}: {output / 'summary.json'}")
    return 0 if summary['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
