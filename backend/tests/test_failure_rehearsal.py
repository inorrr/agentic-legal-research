"""Isolated simulated source outage exercises actual app/adapter failure paths."""
import importlib.util
from pathlib import Path

from fastapi.testclient import TestClient
import pytest

from legal_research import courtlistener

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts/serve_failure_demo.py'
spec = importlib.util.spec_from_file_location('casework_failure_rehearsal', SCRIPT)
rehearsal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rehearsal)


@pytest.fixture
def app(tmp_path, monkeypatch):
    # Register restoration before the dedicated-process setup mutates globals.
    monkeypatch.setattr(courtlistener, 'CourtListenerSource', courtlistener.CourtListenerSource)
    monkeypatch.setenv('OPENAI_API_KEY', 'synthetic-should-never-be-used')
    monkeypatch.setenv('OPENAI_MODEL', 'synthetic-disabled-model')
    monkeypatch.setenv('COURTLISTENER_API_TOKEN', 'synthetic-should-be-replaced')
    ui = tmp_path / 'ui'; ui.mkdir()
    (ui / 'index.html').write_text('<html><body><div id="root"></div></body></html>')
    instance = rehearsal.make_app(tmp_path / 'isolated', port=5180, ui_dir=ui)
    instance.state.test_directory = tmp_path / 'isolated'
    return instance


def test_uncached_outage_preserves_history_selection_and_export_then_recovers(app):
    with TestClient(app) as client:
        bootstrap = client.get('/api/bootstrap').json()
        assert bootstrap['capabilities']['agent_available'] is False
        assert rehearsal.BANNER in client.get('/').text
        headers = {'X-Workspace-Token': bootstrap['csrf_token']}
        path = '/api/matters/' + rehearsal.MATTER_ID
        before = client.get(path).json()
        body = {'use_model': False, 'consent_source': True, 'search_query': 'unique-uncached-fixture-query'}
        failed = client.post(path + '/search', headers=headers, json=body).json()
        assert failed['status'] == 'failed'
        assert failed['error']['category'] == 'source_unavailable'
        assert failed['metrics']['api_requests'] == 1
        assert failed['metrics']['cache_hits'] == 0
        after = client.get(path).json()
        assert after['rounds'][0] == before['rounds'][0]
        assert after['selections'] == before['selections']
        assert rehearsal.SAVED_ID in client.get(path + '/export.csv').text
        assert app.state.rehearsal_attempts == [{'mode': 'unavailable', 'path': '/api/rest/v4/search/'}]
        rehearsal.set_mode(app.state.test_directory, 'recovered')
        recovered = client.post(path + '/search', headers=headers, json=body).json()
        assert recovered['status'] == 'completed'
        assert len(recovered['results']) == 1
        assert recovered['metrics']['api_requests'] == 2
        result = recovered['results'][0]
        assert result['case_name'].startswith('SYNTHETIC')
        assert result['source_url'] == 'http://127.0.0.1:5180/rehearsal/source'
        assert result['passages'] and all('SYNTHETIC TRANSPORT FIXTURE' in p['text'] for p in result['passages'])
        final = client.get(path).json()
        assert len(final['rounds']) == 3
        assert final['selections'] == before['selections']
        assert client.get('/rehearsal/status').json()['external_source_requests'] == 0


def test_timeout_reaches_network_error_path_without_external_calls(app):
    rehearsal.set_mode(app.state.test_directory, 'timeout')
    with TestClient(app) as client:
        token = client.get('/api/bootstrap').json()['csrf_token']
        response = client.post('/api/matters/' + rehearsal.MATTER_ID + '/search',
            headers={'X-Workspace-Token': token}, json={'consent_source': True,
            'use_model': False, 'search_query': 'uncached-timeout'})
        failure = response.json()
        assert failure['error']['category'] == 'network_error'
        assert failure['metrics']['api_requests'] == 1 and failure['metrics']['cache_hits'] == 0
        assert len(app.state.rehearsal_attempts) == 1
        assert 'synthetic-rehearsal-token' not in response.text


def test_model_requests_stay_disabled(app):
    with TestClient(app) as client:
        token = client.get('/api/bootstrap').json()['csrf_token']
        result = client.post('/api/matters/' + rehearsal.MATTER_ID + '/search',
            headers={'X-Workspace-Token': token}, json={'consent_source': True,
            'consent_external': True, 'use_model': True, 'search_query': 'fixture'})
        assert result.status_code == 409
        assert not app.state.rehearsal_attempts


def test_refuses_existing_unmarked_workspaces_and_symlinks(tmp_path):
    unrelated = tmp_path / 'existing'; unrelated.mkdir()
    original = unrelated / 'workspace.sqlite3'; original.write_bytes(b'untouched')
    with pytest.raises(ValueError, match='unmarked'):
        rehearsal.prepare_workspace(unrelated)
    assert original.read_bytes() == b'untouched'
    link = tmp_path / 'linked'; link.symlink_to(unrelated, target_is_directory=True)
    with pytest.raises(ValueError, match='symlink'):
        rehearsal.prepare_workspace(link)


def test_existing_rehearsal_state_is_not_reseeded(app):
    from legal_research.workspace import Workspace
    directory = app.state.test_directory
    before = Workspace(directory / 'workspace.sqlite3').detail(rehearsal.MATTER_ID)
    rehearsal.seed_workspace(directory, 'http://127.0.0.1:9999')
    assert Workspace(directory / 'workspace.sqlite3').detail(rehearsal.MATTER_ID) == before
