#!/usr/bin/env python3
"""Copy allowlisted working-tree source into an isolated installation directory.

This produces a SHA-256 manifest, not a Git checkout or publication. It excludes
credentials, runtime data, raw reviews, Git metadata, installed dependencies, and
build products. Run installation and behavioral checks separately in the copy.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
ROOT_FILES = {
    '.env.example', '.gitignore', 'AGENTS.md', 'ATTRIBUTION.md', 'LICENSE',
    'MIDTERM_DEMO_CHECKLIST.md', 'PROJECT_PROPOSAL.md', 'PROJECT_TODO.md',
    'README.md', 'Start-Casework.command', 'THIRD_PARTY_NOTICES.md', 'reviews/README.md',
}
TREE_SUFFIXES = {
    'backend': {'.py', '.toml', '.lock', '.cjs', '.json'},
    'frontend': {'.ts', '.tsx', '.js', '.mjs', '.css', '.html', '.json', '.svg', '.png'},
    'scripts': {'.py', '.md', '.html'},
    'examples': {'.json', '.md', '.csv'},
    'docs': {'.md'},
}
EXCLUDED_PARTS = {
    '.git', '.venv', 'node_modules', 'dist', '__pycache__', '.pytest_cache',
    '.ruff_cache', 'htmlcov', 'test-results', 'playwright-report',
}
EXCLUDED_RELATIVE_PATHS = {
    'examples/reviewer_evaluation/reference_cases.csv',
    'examples/reviewer_evaluation/reference_cases.reviewer1.json',
    'examples/reviewer_evaluation/review_intake.json',
}


def digest(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def paths(root: Path) -> list[Path]:
    selected = [root / name for name in ROOT_FILES if (root / name).is_file()]
    selected += [root / 'data' / 'README.md'] if (root / 'data' / 'README.md').is_file() else []
    for tree, suffixes in TREE_SUFFIXES.items():
        for path in (root / tree).rglob('*'):
            relative = path.relative_to(root)
            if relative.as_posix() in EXCLUDED_RELATIVE_PATHS:
                continue
            if any(part in EXCLUDED_PARTS or part.endswith('.egg-info') or part.startswith('.')
                   for part in relative.parts):
                continue
            if path.is_file() and path.suffix in suffixes:
                selected.append(path)
    for path in selected:
        if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != root.parent):
            raise ValueError(f'Symlink source is not allowed: {path.relative_to(root)}')
    return sorted(selected, key=lambda path: path.relative_to(root).as_posix())


def snapshot(root: Path, destination: Path, manifest_path: Path) -> dict:
    root = root.resolve()
    destination = destination.resolve()
    if destination == root or destination.is_relative_to(root):
        raise ValueError('Use a separate installation directory outside the source repository.')
    destination.mkdir(parents=True, exist_ok=True)
    # A new venv may be installed before source stabilization. Nothing else may
    # already be in the destination, preventing accidental overwrite or reuse.
    if any(item.name != '.venv' for item in destination.iterdir()):
        raise ValueError('Destination must be empty except for a newly created .venv.')
    records = []
    for path in paths(root):
        relative = path.relative_to(root).as_posix()
        payload = path.read_bytes()
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(payload)
        shutil.copymode(path, target)
        records.append({'path': relative, 'bytes': len(payload), 'sha256': digest(payload)})
    stable = json.dumps(records, sort_keys=True, separators=(',', ':')).encode()
    runtime = [item for item in records if item['path'].split('/')[0] in {'backend', 'frontend', 'scripts', 'examples'}]
    runtime_stable = json.dumps(runtime, sort_keys=True, separators=(',', ':')).encode()
    manifest = {
        'schema_version': 1,
        'created_at_utc': datetime.now(timezone.utc).isoformat(),
        'kind': 'allowlisted_current_working_tree_source_copy_not_git_checkout',
        'source_root': str(root),
        'installation_root': str(destination),
        'snapshot_sha256': digest(stable),
        'runtime_source_sha256': digest(runtime_stable),
        'file_count': len(records),
        'files': records,
        'excluded': ['credentials and hidden local configuration except .env.example/.gitignore',
                     'data except data/README.md', 'raw reviews', 'Git metadata',
                     'existing Python/npm environments', 'generated builds and test reports'],
        'limits': ['No Git commit identity implied.', 'No install/test outcome implied.',
                   'Allowlisting is not a substitute for scanning the selected contents for secrets.'],
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', required=True, type=Path)
    parser.add_argument('--manifest', required=True, type=Path)
    args = parser.parse_args()
    try:
        manifest = snapshot(ROOT, args.destination, args.manifest)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({key: manifest[key] for key in ('kind', 'file_count', 'snapshot_sha256', 'runtime_source_sha256')}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
