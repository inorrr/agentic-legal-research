"""Controlled evaluation capture safeguards; all source responses are synthetic."""
import copy
import importlib.util
from pathlib import Path

import pytest

from legal_research.courtlistener import SourceError

SPEC = importlib.util.spec_from_file_location('reviewer_capture', Path(__file__).resolve().parents[2]/'scripts/capture_reviewer_snapshot.py')
capture = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(capture)


def question():
    return dict(id='synthetic', question='Synthetic question', facts='Synthetic facts',
        research_position='Synthetic position', search_query='synthetic', court='scotus',
        date_from='2000-01-01', date_to='2020-12-31', reviewer_approved=True,
        initial_feedback={}, previously_seen_case_ids=[])


class Source:
    metrics = {'api_requests': 1, 'cache_hits': 0}
    last_search = {'count': 20, 'pages_examined': 1}

    def __init__(self):
        self.calls = []
        self.candidates = [dict(id=f'cl-{i}', cluster_id=i, case_name=f'Synthetic {i}',
            court='scotus', decision_date='2010-01-01', source_url=f'https://www.courtlistener.com/opinion/{i}/')
            for i in range(1, 21)]

    def search(self, query, **kwargs):
        self.calls.append((query, kwargs))
        return self.candidates

    def get_case(self, case_id):
        if case_id == 'cl-2':
            raise SourceError('opinion_text_missing', 'Synthetic missing text')
        case = next(c for c in self.candidates if c['id'] == case_id)
        return {**case, 'opinion_id': 100, 'canonical_text': 'Synthetic evidence.',
            'text_sha256': 'synthetic-hash', 'opinion_scope': 'lead'}


def test_unapproved_and_feedback_questions_cannot_start_assessment_capture():
    source = Source()
    q = question(); q['reviewer_approved'] = False
    with pytest.raises(ValueError, match='approve'):
        capture.create_snapshot(q, source)
    assert source.calls == []
    q = question(); q['initial_feedback'] = {'cl-1': {'relevance': 'relevant'}}
    with pytest.raises(ValueError, match='empty feedback'):
        capture.create_snapshot(q, source)
    assert source.calls == []


def test_capture_freezes_one_order_and_scope_without_labels():
    source = Source(); q = question(); q['reviewer_approved'] = False
    result = capture.create_snapshot(q, source, development=True)
    assert result['evaluation_status'] == 'development_only'
    assert result['full_twenty_available'] is True
    assert source.calls == [('synthetic', dict(court='scotus', date_from='2000-01-01',
        date_to='2020-12-31', limit=20, excluded_ids=set()))]
    source.candidates[0]['case_name'] = 'Changed after capture'
    assert result['candidates'][0]['case_name'] == 'Synthetic 1'
    assert all('relevance' not in c for c in result['candidates'])


def test_enrichment_preserves_order_and_input_and_records_missing_text():
    source = Source(); original = capture.create_snapshot(question(), source)
    before = copy.deepcopy(original)
    result = capture.enrich_snapshot(original, source, ['cl-1', 'cl-2'])
    assert original == before
    assert [c['id'] for c in result['candidates']] == [c['id'] for c in before['candidates']]
    assert result['candidates'][0]['opinion']['text'] == 'Synthetic evidence.'
    assert 'opinion' not in result['candidates'][1]
    assert result['opinion_enrichment'][1]['category'] == 'opinion_text_missing'


def test_enrichment_rejects_unknown_duplicate_and_excess_choices_before_reads():
    source = Source(); original = capture.create_snapshot(question(), source)
    def forbidden(*args): raise AssertionError('No source read should occur')
    source.get_case = forbidden
    for ids in (['cl-999'], ['cl-1', 'cl-1'], ['cl-1', 'cl-2', 'cl-3', 'cl-4']):
        with pytest.raises(ValueError):
            capture.enrich_snapshot(original, source, ids)


def test_enrichment_rejects_identity_drift():
    source = Source(); original = capture.create_snapshot(question(), source)
    source.candidates[0]['cluster_id'] = 999
    with pytest.raises(ValueError, match='identity'):
        capture.enrich_snapshot(original, source, ['cl-1'])


def test_existing_frozen_output_cannot_be_overwritten(tmp_path):
    path = tmp_path/'snapshot.json'
    capture.write_new(path, {'original': True})
    before = path.read_bytes()
    with pytest.raises(FileExistsError):
        capture.write_new(path, {'original': False})
    assert path.read_bytes() == before


def test_capture_enrichment_and_packet_share_source_identity_contract(tmp_path):
    import httpx
    from legal_research.courtlistener import CourtListenerSource
    from legal_research.evaluation import build_packet
    records = [dict(cluster_id=i, caseName=f'Synthetic case {i}', court_id='scotus',
        court='Synthetic court', dateFiled='2010-01-01', absolute_url=f'/opinion/{i}/synthetic/',
        citation=['SYNTHETIC TEST'], opinions=[{'id': 100+i, 'type': '020lead'}]) for i in range(1, 21)]
    def transport(request):
        if request.url.path.endswith('/search/'):
            return httpx.Response(200, json={'count': 20, 'results': records, 'next': None})
        assert request.url.path == '/api/rest/v4/opinions/101/'
        return httpx.Response(200, json={'id': 101,
            'cluster': 'https://www.courtlistener.com/api/rest/v4/clusters/1/',
            'type': '020lead', 'plain_text': 'Synthetic transport test text. ' * 30})
    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        source = CourtListenerSource(tmp_path/'cache.sqlite3', 'synthetic-test-token', _client=client)
        snapshot = capture.create_snapshot(question(), source)
        snapshot['evidence_kind'] = 'synthetic_fixture'
        metadata_packet = build_packet(snapshot)
        hydrated = capture.enrich_snapshot(snapshot, source, ['cl-1'])
        packet = build_packet(hydrated)
    assert packet['packet_id'] == metadata_packet['packet_id']
    assert packet['source_snapshot_hash'] != metadata_packet['source_snapshot_hash']
    assert packet['candidates'][0]['opinion']['opinion_id'] == 101
    assert packet['conditions']['5'] == packet['conditions']['20'][:5]
    assert packet['agent_outputs'] == {}
