#!/usr/bin/env python3
"""Batch convert templates bundled with this standalone Skill."""
import argparse
import subprocess
import sys
from pathlib import Path


def detect_from(file: Path) -> str:
    ext = file.suffix.lower()
    if file.name.endswith('.word.md'):
        return 'markdown'
    return {
        '.md': 'markdown',
        '.markdown': 'markdown',
        '.json': 'json',
        '.csv': 'csv',
        '.tsv': 'excel',
        '.docx': 'word',
        '.xlsx': 'excel',
        '.xmind': 'xmind',
    }.get(ext, 'markdown')


def run_convert(convert_script: Path, src: Path, to_fmt: str, out: Path) -> int:
    cmd = [sys.executable, str(convert_script), str(src), '--from', detect_from(src), '--to', to_fmt, '--output', str(out)]
    return subprocess.call(cmd)


def default_artifacts_dir(skill_dir: Path) -> Path:
    cache_dir = Path.home() / '.cache' / 'awesome-qa-skills'
    categories = {'testing-types', 'testing-workflows', 'skill-engineering'}
    if skill_dir.parent.name in categories and skill_dir.parent.parent.name in {'en', 'zh'}:
        cache_dir /= skill_dir.parent.parent.name
    return cache_dir / skill_dir.name / 'artifacts'


def main() -> None:
    parser = argparse.ArgumentParser(description='Batch convert all bundled template files into target formats.')
    parser.add_argument('--templates-dir', type=Path, help='template directory (defaults to this Skill package)')
    parser.add_argument('--artifacts-dir', type=Path, help='output directory (defaults to the user cache)')
    parser.add_argument('--targets', default='word,excel,xmind,json,csv,markdown', help='comma-separated target formats')
    parser.add_argument('--skip-same', action='store_true', help='skip conversion when source format equals target format')
    parser.add_argument('--overwrite', action='store_true', help='replace existing output files')
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parent.parent
    templates_dir = args.templates_dir if args.templates_dir is not None else skill_dir / 'output-templates'
    artifacts_dir = args.artifacts_dir if args.artifacts_dir is not None else default_artifacts_dir(skill_dir)
    templates_dir = templates_dir.resolve()
    artifacts_dir = artifacts_dir.resolve()

    local_convert = (Path(__file__).resolve().parent / 'convert_formats.py').resolve()
    targets = [t.strip() for t in args.targets.split(',') if t.strip()]

    if not templates_dir.is_dir():
        raise SystemExit(f'templates directory not found: {templates_dir}')

    files = [p for p in sorted(templates_dir.iterdir()) if p.is_file()]
    bundled = skill_dir / 'output-templates'
    sources = set(files)
    if bundled.is_dir():
        sources.update(p for p in bundled.iterdir() if p.is_file())
    source_ids = {(stat.st_dev, stat.st_ino) for stat in map(Path.stat, sources)}
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    total = 0
    failed = 0

    for src in files:
        src_fmt = detect_from(src)
        for to_fmt in targets:
            if args.skip_same and src_fmt == to_fmt:
                continue
            out_ext = {
                'json': '.json',
                'csv': '.csv',
                'excel': '.tsv',
                'markdown': '.md',
                'word': '.word.md',
                'xmind': '.xmind.md',
            }.get(to_fmt)
            if out_ext is None:
                print(f'[FAILED] unsupported target format: {to_fmt}')
                failed += 1
                continue
            out = artifacts_dir / f"{src.stem}.to-{to_fmt}{out_ext}"
            total += 1
            existing = out.stat() if out.exists() else None
            if out.is_symlink() or (existing and (existing.st_dev, existing.st_ino) in source_ids):
                failed += 1
                print(f'[FAILED] refusing to overwrite template source: {out}')
                continue
            if existing and not args.overwrite:
                failed += 1
                print(f'[FAILED] output already exists (pass --overwrite to replace): {out}')
                continue
            rc = run_convert(local_convert, src, to_fmt, out)
            if rc != 0:
                failed += 1
                print(f'[FAILED] {src.name} -> {to_fmt}')
            else:
                print(f'[OK] {src.name} -> {out.name}')

    print(f'\nDone. total={total}, failed={failed}, artifacts={artifacts_dir}')
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
