#!/usr/bin/env python3
"""Run an isolated, visibly simulated CourtListener outage/recovery rehearsal.

No .env file is loaded. HTTPX MockTransport handles every source request; cloud
models are disabled. Existing application workspaces and ledgers are untouched.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
from urllib.request import Request, urlopen
from uuid import uuid4

import httpx

ROOT = Path(__file__).resolve().parents[1]
MODES = ('unavailable', 'timeout', 'recovered')
MARKER = '.casework-failure-rehearsal'
MATTER_ID = 'synthetic-failure-rehearsal'
SAVED_ID = 'synthetic-prior-saved-case'
CLUSTER_ID = 990000001
OPINION_ID = 990000002
BANNER = 'Failure rehearsal — simulated CourtListener, no external calls'
FIXTURE_TEXT = ('SYNTHETIC TRANSPORT FIXTURE. This is not a judicial opinion or legal authority. '
                'The vehicle and container words exercise text extraction and the source viewer only. ' * 12)


def prepare_workspace(directory: Path) -> Path:
    """Only initialize a new or explicitly marked disposable directory."""
    if directory.is_symlink():
        raise ValueError('Rehearsal workspace cannot be a symlink.')
    directory = directory.resolve()
    if directory.exists() and any(directory.iterdir()) and not (directory / MARKER).is_file():
        raise ValueError('Refusing to use an existing unmarked directory. Choose a new rehearsal workspace.')
    directory.mkdir(parents=True, exist_ok=True)
    for name in (MARKER, 'workspace.sqlite3', 'courtlistener-cache.sqlite3', 'mode.txt'):
        if (directory / name).is_symlink():
            raise ValueError('Rehearsal state files cannot be symlinks.')
    (directory / MARKER).write_text('casework-simulated-source-rehearsal-v1\n')
    return directory


def set_mode(directory: Path, mode: str):
    if mode not in MODES:
        raise ValueError('Unknown rehearsal mode.')
    if not (directory / MARKER).is_file() or directory.is_symlink() or (directory / 'mode.txt').is_symlink():
        raise ValueError('Choose an initialized rehearsal workspace.')
    (directory / 'mode.txt').write_text(mode + '\n')


def seed_workspace(directory: Path, base_url: str):
    from legal_research.workspace import Workspace
    workspace = Workspace(directory / 'workspace.sqlite3')
    if workspace.detail(MATTER_ID) is not None:
        return
    stamp = '2005-01-01T00:00:00+00:00'
    workspace.create({'id': MATTER_ID, 'title': 'SYNTHETIC outage rehearsal — not legal research',
        'question': 'Exercise source-unavailable handling and preservation of prior work.',
        'facts': 'Synthetic engineering scenario only. No legal conclusions are being tested.',
        'source': 'courtlistener', 'court': 'scotus', 'date_from': '1980-01-01',
        'date_to': '2020-12-31', 'created_at': stamp})
    saved = {'id': SAVED_ID, 'case_name': 'SYNTHETIC saved record — not a legal case',
        'citation': 'TEST FIXTURE / NOT AUTHORITY', 'court': 'scotus',
        'court_name': 'Synthetic fixture', 'decision_date': '2005-01-01',
        'source_url': base_url + '/rehearsal/source', 'summary': '', 'passages': [],
        'explanation': 'Seeded engineering fixture used to check that saved work survives a failed request.',
        'explanation_kind': 'synthetic_engineering_fixture', 'is_new': True}
    workspace.round(MATTER_ID, {'id': 'synthetic-prior-round', 'number': 1,
        'query': 'synthetic seed; no source request occurred', 'status': 'completed',
        'mode': 'synthetic_engineering_fixture', 'source': 'courtlistener',
        'created_at': stamp, 'actions': [], 'results': [saved],
        'stop_reason': 'Synthetic prior state, seeded for preservation checks only.',
        'feedback_snapshot': {}, 'settings_snapshot': workspace.settings()})
    workspace.set_case_state('selections', MATTER_ID, SAVED_ID, saved)


def make_app(directory: Path, *, port: int, ui_dir: Path | None = None):
    from fastapi.responses import HTMLResponse, JSONResponse
    from legal_research import courtlistener
    from legal_research.main import create_app

    directory = prepare_workspace(directory)
    mode_path = directory / 'mode.txt'
    if not mode_path.exists():
        set_mode(directory, 'unavailable')
    base_url = f'http://127.0.0.1:{port}'
    seed_workspace(directory, base_url)
    # This process is dedicated to the rehearsal; do not read or forward real keys.
    os.environ.pop('OPENAI_API_KEY', None)
    os.environ.pop('OPENAI_MODEL', None)
    os.environ['COURTLISTENER_API_TOKEN'] = 'synthetic-rehearsal-token-not-a-credential'
    original = courtlistener.CourtListenerSource
    attempts = []

    def transport(request):
        mode = mode_path.read_text().strip()
        attempts.append({'mode': mode, 'path': request.url.path})
        if mode == 'unavailable':
            return httpx.Response(503, json={'detail': 'Injected simulated service unavailability'})
        if mode == 'timeout':
            raise httpx.ConnectTimeout('Injected synthetic timeout', request=request)
        if mode != 'recovered':
            raise RuntimeError('Unknown rehearsal mode; no real network fallback exists.')
        if request.url.path == courtlistener.SEARCH_PATH:
            return httpx.Response(200, json={'count': 1, 'next': None, 'results': [{
                'cluster_id': CLUSTER_ID, 'caseName': 'SYNTHETIC recovery record — not a legal case',
                'court_id': 'scotus', 'court': 'Synthetic fixture court', 'dateFiled': '2005-01-01',
                'absolute_url': f'/opinion/{CLUSTER_ID}/synthetic-recovery-fixture/',
                'citation': ['TEST FIXTURE / NOT AUTHORITY'],
                'opinions': [{'id': OPINION_ID, 'type': '020lead'}]}]})
        if request.url.path == f'/api/rest/v4/opinions/{OPINION_ID}/':
            return httpx.Response(200, json={'id': OPINION_ID,
                'cluster': f'{courtlistener.BASE}/api/rest/v4/clusters/{CLUSTER_ID}/',
                'type': '020lead', 'plain_text': FIXTURE_TEXT})
        raise AssertionError('Unexpected source route in isolated fixture transport.')

    class SimulatedSource(original):
        def __init__(self, cache_path, token, **kwargs):
            client = httpx.Client(transport=httpx.MockTransport(transport))
            super().__init__(cache_path, 'synthetic-rehearsal-token-not-a-credential', _client=client)
            self._owned_client = True

        def search(self, *args, **kwargs):
            rows = super().search(*args, **kwargs)
            return [{**row, 'source_url': base_url + '/rehearsal/source',
                     'source_provider': 'SIMULATED CourtListener transport'} for row in rows]

        def get_case(self, case_id):
            case = super().get_case(case_id)
            if case:
                case['source_url'] = base_url + '/rehearsal/source'
                for section in case.get('sections', []):
                    section['source_url'] = base_url + '/rehearsal/source'
            return case

    # The production endpoint imports this class at request time. Only this
    # dedicated process receives the override; production files stay unchanged.
    courtlistener.CourtListenerSource = SimulatedSource
    app = create_app(data_dir=directory, source_cache_path=directory / 'courtlistener-cache.sqlite3')
    app.state.rehearsal_attempts = attempts
    app.state.original_source_class = original

    @app.get('/rehearsal/status')
    def status():
        return JSONResponse({'mode': mode_path.read_text().strip(), 'simulated': True,
            'external_source_requests': 0, 'model_calls': 0, 'transport_attempts': attempts})

    @app.get('/rehearsal/source')
    def fixture_source():
        return HTMLResponse('<h1>Synthetic test fixture — not legal authority</h1><p>' + FIXTURE_TEXT + '</p>')

    if ui_dir is not None:
        from fastapi.staticfiles import StaticFiles
        if not (ui_dir / 'index.html').is_file():
            raise ValueError('Build the UI first: npm run build --prefix frontend')

        @app.middleware('http')
        async def rehearsal_banner(request, call_next):
            response = await call_next(request)
            if request.url.path == '/' and 'text/html' in response.headers.get('content-type', ''):
                content = b''.join([chunk async for chunk in response.body_iterator]).decode()
                notice = ('<aside style="position:fixed;top:0;left:0;right:0;z-index:9999;'
                    'background:#fff2c7;color:#3b3421;padding:7px 14px;font:14px sans-serif">'
                    + BANNER + ' · mode: ' + mode_path.read_text().strip() + '</aside>')
                headers = {k: v for k, v in response.headers.items() if k.lower() != 'content-length'}
                return HTMLResponse(content.replace('<body>', '<body style="padding-top:34px">' + notice, 1),
                    status_code=response.status_code, headers=headers)
            return response
        app.mount('/', StaticFiles(directory=ui_dir, html=True), name='rehearsal_ui')
    return app


def check_http(report_path: Path | None = None):
    """Real local HTTP; synthetic external transport; no browser claim."""
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', 0))
        port = probe.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    token = ''

    def request(path, body=None):
        req = Request(base + path, data=None if body is None else json.dumps(body).encode(),
            headers={'Content-Type': 'application/json', 'X-Workspace-Token': token})
        with urlopen(req, timeout=10) as response:
            data = response.read()
            return json.loads(data) if 'json' in response.headers.get('Content-Type', '') else data.decode('utf-8-sig')

    with tempfile.TemporaryDirectory(prefix='casework-source-failure-') as temp:
        directory = Path(temp) / 'workspace'
        with (Path(temp) / 'server.log').open('w+') as log:
            process = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), '--workspace',
                str(directory), '--port', str(port), '--mode', 'unavailable'], cwd=ROOT,
                stdout=log, stderr=subprocess.STDOUT)
            try:
                deadline = time.monotonic() + 15
                while True:
                    if process.poll() is not None:
                        raise RuntimeError('Rehearsal server exited before startup.')
                    try:
                        bootstrap = request('/api/bootstrap')
                        break
                    except OSError:
                        if time.monotonic() >= deadline:
                            raise RuntimeError('Rehearsal server did not start.') from None
                        time.sleep(.05)
                token = bootstrap['csrf_token']
                assert not bootstrap['capabilities']['agent_available']
                assert BANNER in request('/')
                before = request('/api/matters/' + MATTER_ID)
                query = 'synthetic-uncached-outage-' + uuid4().hex
                path = '/api/matters/' + MATTER_ID + '/search'
                failed = request(path, {'consent_source': True, 'use_model': False, 'search_query': query})
                after_failure = request('/api/matters/' + MATTER_ID)
                assert failed['status'] == 'failed' and failed['error']['category'] == 'source_unavailable'
                assert failed['metrics']['api_requests'] == 1 and failed['metrics']['cache_hits'] == 0
                assert after_failure['rounds'][0] == before['rounds'][0]
                assert after_failure['selections'] == before['selections']
                assert SAVED_ID in request('/api/matters/' + MATTER_ID + '/export.csv')
                set_mode(directory, 'recovered')
                recovered = request(path, {'consent_source': True, 'use_model': False, 'search_query': query})
                after_recovery = request('/api/matters/' + MATTER_ID)
                assert recovered['status'] == 'completed' and len(recovered['results']) == 1
                assert recovered['metrics']['api_requests'] == 2 and recovered['metrics']['cache_hits'] == 0
                assert len(after_recovery['rounds']) == 3 and after_recovery['selections'] == before['selections']
                state = request('/rehearsal/status')
                report = {'mode': 'real_loopback_http_with_simulated_source_transport',
                    'passed': True, 'browser_manually_verified': False,
                    'external_source_requests': 0, 'model_calls': 0,
                    'failure': {'status': failed['status'], 'category': failed['error']['category'],
                        'message': failed['stop_reason'], 'metrics': failed['metrics']},
                    'recovery': {'status': recovered['status'], 'metrics': recovered['metrics']},
                    'prior_round_unchanged': True, 'saved_collection_unchanged': True,
                    'export_after_failure_passed': True, 'rounds_after_recovery': 3,
                    'transport_attempts': state['transport_attempts'],
                    'ui_html_banner_verified': True,
                    'manual_browser_check': 'Pending: error display, round navigation, saved-case view, and retry interaction.'}
            finally:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill(); process.wait()
    if report_path:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(json.dumps(report, indent=2) + '\n')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', type=Path, default=ROOT / 'data/failure-rehearsal')
    parser.add_argument('--port', type=int, default=5180)
    parser.add_argument('--mode', choices=MODES)
    parser.add_argument('--set-mode', choices=MODES, help='Change an already initialized rehearsal; do not start a server')
    parser.add_argument('--check', action='store_true', help='Run automated real-HTTP outage/recovery check in a disposable workspace')
    parser.add_argument('--report', type=Path, help='Optional JSON report for --check')
    args = parser.parse_args()
    if not 1024 <= args.port <= 65535:
        parser.error('Choose a port from 1024 through 65535.')
    if args.check:
        print(json.dumps(check_http(args.report), indent=2)); return
    if args.set_mode:
        set_mode(args.workspace, args.set_mode)
        print('Simulated source mode: ' + args.set_mode); return
    directory = prepare_workspace(args.workspace)
    if args.mode:
        set_mode(directory, args.mode)
    app = make_app(directory, port=args.port, ui_dir=ROOT / 'frontend/dist')
    print(BANNER, flush=True)
    print(f'Open http://127.0.0.1:{args.port} and leave this terminal open.', flush=True)
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=args.port, log_level='warning')


if __name__ == '__main__':
    main()
