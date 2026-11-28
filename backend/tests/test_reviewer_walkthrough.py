"""Isolated real UI/API walkthrough uses only copied public source material."""
import importlib.util
import json
from pathlib import Path

from fastapi.testclient import TestClient
import pytest

SCRIPT = Path(__file__).resolve().parents[2] / 'scripts/prepare_reviewer_walkthrough.py'
spec = importlib.util.spec_from_file_location('casework_reviewer_walkthrough', SCRIPT)
walkthrough = importlib.util.module_from_spec(spec)
spec.loader.exec_module(walkthrough)


@pytest.fixture
def sources(tmp_path):
    corpus = tmp_path / 'input'; corpus.mkdir()
    cases=[]
    for n in range(6):
        body=b'%PDF-1.0\nSYNTHETIC TEST ONLY '+str(n).encode()
        case_id=f'us_scotus_2000_fixture_{n}'
        (corpus / (case_id + '.pdf')).write_bytes(body)
        cases.append({'id': case_id, 'case_name': 'Synthetic fixture '+str(n), 'citation': 'TEST ONLY',
            'court': 'scotus', 'decision_date': '2000-01-01', 'source_url': 'https://example.test/opinion.pdf',
            'pdf_sha256': walkthrough.sha(body), 'summary': 'vehicle container probable cause',
            'pages': [{'pdf_page': 1, 'text': 'Synthetic vehicle container probable cause test text. '*30}]})
    (corpus / 'index.json').write_text(json.dumps({'schema_version':1, 'cases':cases}))
    ui=tmp_path / 'ui'; ui.mkdir(); (ui/'index.html').write_text('<html><body><div id="root"></div></body></html>')
    return corpus, ui


def make_client(tmp_path, sources, monkeypatch):
    for name in walkthrough.DISABLED_ENV:
        monkeypatch.setenv(name, 'synthetic-disabled-value')
    corpus, ui=sources
    return TestClient(walkthrough.make_app(tmp_path/'isolated', corpus=corpus, port=5195, ui_dir=ui))


def test_actual_app_flow_and_no_external_providers(tmp_path, sources, monkeypatch):
    with make_client(tmp_path, sources, monkeypatch) as client:
        boot=client.get('/api/bootstrap').json()
        assert boot['capabilities']['corpus_count']==6
        assert not boot['capabilities']['agent_available'] and not boot['capabilities']['courtlistener_available']
        assert walkthrough.BANNER in client.get('/').text
        headers={'X-Workspace-Token':boot['csrf_token']}
        matter=client.post('/api/matters', headers=headers,json={'title':'Test','question':'vehicle container probable cause'}).json()
        path='/api/matters/'+matter['id']
        first=client.post(path+'/search',headers=headers,json={'use_model':False}).json()
        assert first['status']=='completed' and len(first['results'])==3
        case=first['results'][0]
        assert case['passages'] and case['source_url'].startswith('http://127.0.0.1:5195/walkthrough/opinions/')
        pdf=client.get('/walkthrough/opinions/'+case['id']+'.pdf')
        assert walkthrough.sha(pdf.content)==case['pdf_sha256']
        assert client.put(path+'/selections/'+case['id'],headers=headers).status_code==200
        assert client.put(path+'/feedback/'+case['id'],headers=headers,json={'relevance':'relevant','reason':'container'}).status_code==200
        second=client.post(path+'/search',headers=headers,json={'use_model':False}).json()
        assert second['number']==2 and second['feedback_snapshot'][case['id']]['reason']=='container'
        assert case['id'] in client.get(path+'/export.csv').text
        assert len(client.get(path).json()['selections'])==1
        assert client.get('/walkthrough/status').json()['external_source_requests']==0
        assert client.post(path+'/search',headers=headers,json={'use_model':True,'consent_external':True}).status_code==409
        # An attacker/reviewer cannot bypass disabled source access by creating a live matter.
        live=client.post('/api/matters',headers=headers,json={'title':'Live attempt','question':'container','source':'courtlistener'}).json()
        blocked=client.post('/api/matters/'+live['id']+'/search',headers=headers,json={'consent_source':True}).json()
        assert 'not configured' in blocked['detail']
        assert client.get('/.env.local').status_code==404
        assert client.get('/walkthrough/opinions/not-allowed.pdf').status_code==404


def test_preserves_session_history_on_restart(tmp_path,sources,monkeypatch):
    with make_client(tmp_path,sources,monkeypatch) as client:
        headers={'X-Workspace-Token':client.get('/api/bootstrap').json()['csrf_token']}
        matter=client.post('/api/matters',headers=headers,json={'title':'Persist','question':'vehicle container'}).json()
        client.post('/api/matters/'+matter['id']+'/search',headers=headers,json={})
    with make_client(tmp_path,sources,monkeypatch) as client:
        assert len(client.get('/api/matters/'+matter['id']).json()['rounds'])==1


def test_refuses_unmarked_symlink_and_invalid_public_copy(tmp_path,sources):
    corpus,_=sources
    other=tmp_path/'other'; other.mkdir(); (other/'private').write_text('unchanged')
    with pytest.raises(ValueError,match='unmarked'):
        walkthrough.prepare_workspace(other,corpus,5195)
    assert (other/'private').read_text()=='unchanged'
    linked=tmp_path/'linked'; linked.symlink_to(other,target_is_directory=True)
    with pytest.raises(ValueError,match='symlink'):
        walkthrough.prepare_workspace(linked,corpus,5195)
    pdf=next(corpus.glob('*.pdf')); pdf.write_bytes(b'%PDF-tampered')
    with pytest.raises(ValueError,match='hash mismatch'):
        walkthrough.prepare_workspace(tmp_path/'new',corpus,5195)
    assert not (tmp_path/'new').exists()


def test_existing_session_requires_same_port(tmp_path,sources):
    corpus,_=sources
    walkthrough.prepare_workspace(tmp_path/'session',corpus,5195)
    with pytest.raises(ValueError,match='same corpus and port'):
        walkthrough.prepare_workspace(tmp_path/'session',corpus,5196)
