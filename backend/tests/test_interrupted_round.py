"""Actual process interruption with synthetic transport, never provider calls."""
import json
import os
from pathlib import Path
import socket
import sqlite3
import subprocess
import sys
import threading
import time
from urllib.error import URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[2]
CHILD = r'''
import importlib.util
from pathlib import Path
import sys, time
import httpx, uvicorn
spec = importlib.util.spec_from_file_location('rehearsal', sys.argv[1])
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
workspace, port, mode = Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
module.prepare_workspace(workspace)
module.set_mode(workspace, 'recovered' if mode == 'recovered' else 'unavailable')
app = module.make_app(workspace, port=port)
if mode == 'hold':
    def hold(self, request):
        (workspace / 'transport-entered').write_text('synthetic request entered\n')
        while True:
            time.sleep(.05)
    httpx.MockTransport.handle_request = hold
uvicorn.run(app, host='127.0.0.1', port=port, log_level='error')
'''


def test_killed_request_preserves_prior_work_and_can_be_retried(tmp_path):
    """An unfinished round isn't resumed; previous work and source ledger survive."""
    workspace = tmp_path / 'workspace'
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', 0))
        port = probe.getsockname()[1]
    base = f'http://127.0.0.1:{port}'
    environment = {key: value for key, value in os.environ.items()
                   if key not in {'OPENAI_API_KEY', 'OPENAI_MODEL', 'COURTLISTENER_API_TOKEN'}}
    token = ''

    def request(path, body=None):
        req = Request(base + path, data=None if body is None else json.dumps(body).encode(),
                      headers={'Content-Type': 'application/json', 'X-Workspace-Token': token})
        with urlopen(req, timeout=10) as response:
            return json.load(response)

    def start(mode, log):
        process = subprocess.Popen([sys.executable, '-c', CHILD,
            str(ROOT / 'scripts/serve_failure_demo.py'), str(workspace), str(port), mode],
            cwd=ROOT, env=environment, stdout=log, stderr=subprocess.STDOUT)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise AssertionError('Isolated interruption server exited during startup')
            try:
                return process, request('/api/bootstrap')['csrf_token']
            except (OSError, ValueError):
                time.sleep(.05)
        process.kill()
        process.wait(timeout=5)
        raise AssertionError('Isolated interruption server startup timed out')

    path = '/api/matters/synthetic-failure-rehearsal'
    body = {'consent_source': True, 'use_model': False,
            'search_query': 'synthetic interrupted uncached request',
            'request_id': 'same-interrupted-request'}
    failures = []

    def blocked_request():
        try:
            request(path + '/search', body)
        except (OSError, URLError) as error:
            failures.append(type(error).__name__)

    with (tmp_path / 'server.log').open('w') as log:
        process, token = start('hold', log)
        worker = None
        try:
            before = request(path)
            worker = threading.Thread(target=blocked_request, daemon=True)
            worker.start()
            deadline = time.monotonic() + 5
            while not (workspace / 'transport-entered').exists() and time.monotonic() < deadline:
                time.sleep(.02)
            assert (workspace / 'transport-entered').exists(), 'Transport was never entered'
            process.kill()
            process.wait(timeout=5)
            worker.join(timeout=5)
            assert not worker.is_alive() and failures
            process, token = start('recovered', log)
            after = request(path)
            assert after == before
            with sqlite3.connect(workspace / 'courtlistener-cache.sqlite3') as db:
                assert db.execute('SELECT count(*) FROM source_requests').fetchone()[0] == 1
            recovered = request(path + '/search', body)
            assert recovered['status'] == 'completed'
            assert recovered['metrics']['api_requests'] == 2
            again = request(path + '/search', body)
            assert again['id'] == recovered['id']
            final = request(path)
            assert len(final['rounds']) == 2
            assert final['rounds'][0] == before['rounds'][0]
            assert final['selections'] == before['selections']
            assert request('/rehearsal/status')['external_source_requests'] == 0
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
            if worker is not None:
                worker.join(timeout=5)
