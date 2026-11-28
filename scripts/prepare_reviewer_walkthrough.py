#!/usr/bin/env python3
"""Serve an isolated actual Casework UI for a reviewer usability walkthrough.

Uses existing verified public PDFs, never loads .env files, and disables both
external providers. This is local lexical search, not the paired-agent audit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import socket

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data/reviewer-evaluation/2026-11-27-final/app-session'
MARKER = '.casework-reviewer-walkthrough'
BANNER = 'Reviewer usability session · six public PDFs · keyword search · no cloud or live source calls'
DISABLED_ENV = ('OPENAI_API_KEY', 'OPENAI_MODEL', 'COURTLISTENER_API_TOKEN')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def prepare_workspace(directory: Path, corpus: Path, port: int) -> dict:
    """Copy only verified public corpus inputs; preserve existing session history."""
    directory, corpus = Path(directory), Path(corpus)
    if directory.is_symlink() or corpus.is_symlink():
        raise ValueError('Workspace and corpus directories cannot be symlinks.')
    if directory.exists() and any(directory.iterdir()) and not (directory / MARKER).is_file():
        raise ValueError('Refusing an existing unmarked workspace.')
    for name in (MARKER, 'workspace.sqlite3', 'corpus', 'walkthrough_manifest.json'):
        if (directory / name).is_symlink():
            raise ValueError('Walkthrough paths cannot be symlinks.')
    index_path = corpus / 'index.json'
    if index_path.is_symlink():
        raise ValueError('Corpus index cannot be a symlink.')
    raw = index_path.read_bytes()
    data = json.loads(raw)
    cases = data.get('cases', [])
    if data.get('schema_version') != 1 or len(cases) != 6:
        raise ValueError('Supply the existing six-case public PDF demo corpus.')
    files = {}
    for case in cases:
        case_id = case.get('id', '')
        if not re.fullmatch(r'us_scotus_[a-z0-9_]+', case_id) or case_id in files:
            raise ValueError('Unexpected or repeated public corpus identity.')
        source = corpus / (case_id + '.pdf')
        if source.is_symlink():
            raise ValueError('Public PDF inputs cannot be symlinks.')
        body = source.read_bytes()
        if not body.startswith(b'%PDF-') or sha(body) != case.get('pdf_sha256'):
            raise ValueError('Public PDF hash mismatch; no workspace changed.')
        files[case_id] = body
    manifest_path = directory / 'walkthrough_manifest.json'
    if manifest_path.exists():
        previous = json.loads(manifest_path.read_text())
        if previous['input_index_sha256'] != sha(raw) or previous['port'] != port:
            raise ValueError('Use the same corpus and port when resuming an existing session.')
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / 'corpus'
    target.mkdir(exist_ok=True)
    for case in cases:
        case_id = case['id']
        pdf = target / (case_id + '.pdf')
        if pdf.is_symlink() or (pdf.exists() and sha(pdf.read_bytes()) != case['pdf_sha256']):
            raise ValueError('Existing public PDF copy has changed; preserve it and use a new workspace.')
        if not pdf.exists():
            pdf.write_bytes(files[case_id])
        # Source text/PDF bytes remain unchanged; only this derived index's link
        # points at the exact local PDF copy for network-independent inspection.
        case['original_source_url'] = case['source_url']
        case['source_url'] = f'http://127.0.0.1:{port}/walkthrough/opinions/{case_id}.pdf'
    (target / 'index.json').write_text(json.dumps(data, indent=2) + '\n')
    manifest = {'kind': 'actual_app_local_pdf_usability_session', 'port': port,
        'input_index_sha256': sha(raw), 'derived_index_sha256': sha((target / 'index.json').read_bytes()),
        'pdf_sha256': {c['id']: c['pdf_sha256'] for c in cases},
        'external_source_requests': 0, 'model_calls': 0,
        'reviewer_assessment_completed': False,
        'scope': 'Actual UI and local lexical search only; not live CourtListener or model research.'}
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    (directory / MARKER).write_text('casework-reviewer-local-pdf-session-v1\n')
    return manifest


def make_app(directory: Path, *, corpus: Path, port: int, ui_dir: Path):
    # Dedicated server process only. Do not import the credential-loading launcher.
    for name in DISABLED_ENV:
        os.environ.pop(name, None)
    from fastapi import HTTPException
    from fastapi.responses import FileResponse, HTMLResponse
    from fastapi.staticfiles import StaticFiles
    from legal_research.main import create_app

    if not (ui_dir / 'index.html').is_file():
        raise ValueError('Build the UI first: npm run build --prefix frontend')
    manifest = prepare_workspace(directory, corpus, port)
    app = create_app(data_dir=directory, source_cache_path=directory / 'unused-source-cache.sqlite3')
    # Defensive request guard: remain local-only even if this process's environment
    # were accidentally changed later. No source or model adapter is instantiated.
    @app.middleware('http')
    async def local_only(request, call_next):
        for name in DISABLED_ENV:
            os.environ.pop(name, None)
        response = await call_next(request)
        if request.url.path == '/' and 'text/html' in response.headers.get('content-type', ''):
            body = b''.join([chunk async for chunk in response.body_iterator]).decode()
            banner = ('<aside style="position:fixed;top:0;left:0;right:0;z-index:9999;'
                'background:#fff2c7;color:#3b3421;padding:7px 14px;font:14px sans-serif">' + BANNER + '</aside>')
            headers = {k: v for k, v in response.headers.items() if k.lower() != 'content-length'}
            return HTMLResponse(body.replace('<body>', '<body style="padding-top:34px">' + banner, 1),
                status_code=response.status_code, headers=headers)
        return response

    @app.get('/walkthrough/status')
    def status():
        return {**manifest, 'session_kind': 'facilitated_or_direct_usability_only',
                'cloud_disabled': True, 'live_source_disabled': True}

    @app.get('/walkthrough/opinions/{filename}')
    def local_pdf(filename: str):
        if filename not in {case_id + '.pdf' for case_id in manifest['pdf_sha256']}:
            raise HTTPException(404, 'No supplied public opinion with this filename.')
        return FileResponse(directory / 'corpus' / filename, media_type='application/pdf')

    app.mount('/', StaticFiles(directory=ui_dir, html=True), name='walkthrough_ui')
    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reviewer', choices=('reviewer1', 'reviewer2', 'qa'), required=True)
    parser.add_argument('--base', type=Path, default=BASE)
    parser.add_argument('--corpus', type=Path, default=ROOT / 'data/corpus')
    parser.add_argument('--ui', type=Path, default=ROOT / 'frontend/dist')
    parser.add_argument('--port', type=int)
    args = parser.parse_args()
    port = args.port or {'reviewer1': 5193, 'reviewer2': 5194, 'qa': 5195}[args.reviewer]
    if not 1024 <= port <= 65535:
        parser.error('Use a port between 1024 and 65535.')
    with socket.socket() as probe:
        try:
            probe.bind(('127.0.0.1', port))
        except OSError:
            parser.error('Requested port is in use. Leave other sessions running or choose a new unused session/port.')
    directory = args.base / args.reviewer
    app = make_app(directory, corpus=args.corpus, port=port, ui_dir=args.ui)
    print(f'Actual Casework local demo for {args.reviewer}: http://127.0.0.1:{port}', flush=True)
    print('No credentials loaded. Keep this terminal open; Ctrl+C stops the server and preserves this session.', flush=True)
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=port)


if __name__ == '__main__':
    main()
