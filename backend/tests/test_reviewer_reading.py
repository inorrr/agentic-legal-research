"""Synthetic stage-2 packaging checks; no real source or reviewer judgments."""
import copy
import importlib.util
import json
from pathlib import Path
import zipfile

import pytest

from legal_research.evaluation import build_packet

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location('reading_builder', ROOT/'scripts/prepare_reviewer_reading.py')
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


def fixture():
    source = {'question_id': 'synthetic_q', 'question': 'Synthetic question?',
              'facts': 'Synthetic facts.', 'research_position': 'Synthetic position.',
              'query': 'Synthetic query', 'court': 'all', 'date_from': '2000-01-01',
              'date_to': '2026-01-01', 'captured_at': '2026-01-01T00:00:00Z',
              'source_mode': 'courtlistener', 'evidence_kind': 'synthetic_fixture',
              'reviewer_approved_question': True, 'ranking_description': 'Synthetic fixed order.',
              'candidates': [
                  {'id': f'fixture-{i}', 'cluster_id': i, 'case_name': f'Synthetic {i}',
                   'citation': 'TEST ONLY', 'court': 'ca9', 'decision_date': '2024-01-01',
                   'source_url': f'https://www.courtlistener.com/opinion/{i}/synthetic/',
                   'opinions': [{'id': i+100, 'type': '020lead'}]}
                  for i in range(1, 21)]}
    metadata = build_packet(source)
    for c in source['candidates']:
        c['opinion'] = {'opinion_id': c['cluster_id']+100, 'cluster_id': c['cluster_id'],
                        'source_url': c['source_url'], 'text': f'COMPLETE OPINION {c["id"]}\n'+'Long source text. '*1000,
                        'opinion_scope': 'Synthetic majority text.'}
    original = {'packets': []}
    records = []
    for reviewer, chosen in [('reviewer1', [1, 2, 3]), ('reviewer2', [3, 4, 5])]:
        original['packets'].append({'reviewer_id': reviewer, 'question_id': 'synthetic_q',
                                    'packet_id': metadata['packet_id'], 'first_condition': 5})
        for condition in [5, 20]:
            records.append({'reviewer_id': reviewer, 'question_id': 'synthetic_q', 'question_number': 1,
                            'packet_id': metadata['packet_id'], 'candidate_limit': condition,
                            'written_ranks': chosen, 'checked_ranks': chosen,
                            'selected_case_ids': [f'fixture-{i}' for i in chosen],
                            'planned_condition_order': [5, 20], 'submitted_condition_order': [5, 20],
                            'checkbox_match': True, 'selection_reason': 'Synthetic metadata reason.',
                            'source_file': 'synthetic_submission.txt', 'source_sha256': 'a'*64})
    return {'records': records}, {'synthetic_q': source}, original


def build(selections, snapshots, manifest):
    return builder.build_bundles(selections, snapshots, manifest,
                                 '<script>const packet=/*__PACKET__*/null;</script>')


def test_only_own_selected_text_is_packaged_and_full_text_is_retained():
    selections, snapshots, original = fixture()
    before = copy.deepcopy((selections, snapshots, original))
    bundles, report = build(selections, snapshots, original)
    assert (selections, snapshots, original) == before
    first = bundles['reviewer1']
    assert sorted(n for n in first if n.startswith('opinions/')) == [f'opinions/fixture-{i}.txt' for i in [1, 2, 3]]
    packet = json.loads(first['questions/synthetic_q/packet.json'])
    assert packet['packet_id'] == original['packets'][0]['packet_id']
    assert len(packet['candidates']) == 20
    assert [c['id'] for c in packet['candidates'] if c.get('opinion')] == ['fixture-1', 'fixture-2', 'fixture-3']
    assert packet['agent_outputs'] == {}
    text = snapshots['synthetic_q']['candidates'][0]['opinion']['text']
    assert text in first['opinions/fixture-1.txt'].decode()
    assert 'COMPLETE OPINION fixture-4' not in b'\n'.join(first.values()).decode()
    assert report['reviewers'][0]['available_unique_opinion_files'] == 3


def test_transcribed_import_seed_does_not_claim_reading_or_prefill_finish_excuse():
    selections, snapshots, original = fixture()
    selections['records'][0].update(checkbox_match=False, checked_ranks=[1],
                                  checkbox_mismatch_note='Written choices include two unchecked cases.')
    selections['records'][0]['selection_reason'] = 'This is not a reading observation.'
    bundles, _ = build(selections, snapshots, original)
    seed = json.loads(bundles['reviewer1']['questions/synthetic_q/selection_import.json'])
    assert seed['kind'] == 'facilitator_transcribed_text_selections'
    assert seed['provenance']['is_browser_export'] is False
    assert seed['provenance']['records'][0]['checkbox_match'] is False
    for condition in seed['conditions'].values():
        assert condition['chosen'] == ['fixture-1', 'fixture-2', 'fixture-3']
        assert condition['opened'] == [] and condition['ratings'] == {}
        assert condition['started_at'] is None and condition['finished_at'] is None
        assert condition['observations'] == ''


def test_unavailable_text_is_not_replaced_or_counted_as_read():
    selections, snapshots, original = fixture()
    snapshots['synthetic_q']['candidates'][1].pop('opinion')
    snapshots['synthetic_q']['opinion_enrichment'] = [{'case_id': 'fixture-2', 'status': 'unavailable',
                                                     'category': 'network_error', 'message': 'Synthetic source outage.'}]
    bundles, report = build(selections, snapshots, original)
    assert 'opinions/fixture-2.txt' not in bundles['reviewer1']
    sheet = bundles['reviewer1']['reading_and_ratings.txt'].decode()
    assert 'OPINION TEXT NOT SUPPLIED' in sheet and 'Synthetic source outage.' in sheet
    question = report['reviewers'][0]['questions'][0]
    assert question['selected_case_ids'] == ['fixture-1', 'fixture-2', 'fixture-3']
    assert question['missing_opinions'][0]['case_id'] == 'fixture-2'


@pytest.mark.parametrize('damage', ['rank_mismatch', 'out_of_pool', 'too_many', 'different_task'])
def test_invalid_selections_cannot_become_a_plausible_packet(damage):
    selections, snapshots, original = fixture()
    record = selections['records'][0]
    if damage == 'rank_mismatch': record['written_ranks'] = [3, 2, 1]
    if damage == 'out_of_pool': record.update(written_ranks=[1, 2, 6], selected_case_ids=['fixture-1', 'fixture-2', 'fixture-6'])
    if damage == 'too_many': record.update(written_ranks=[1, 2, 3, 4], selected_case_ids=[f'fixture-{i}' for i in range(1, 5)])
    if damage == 'different_task': snapshots['synthetic_q']['question'] = 'A different task'
    with pytest.raises(ValueError): build(selections, snapshots, original)


def test_submitted_order_deviation_stays_visible_without_rewriting_task_identity():
    selections, snapshots, original = fixture()
    for r in selections['records'][:2]: r['submitted_condition_order'] = [20, 5]
    bundles, _ = build(selections, snapshots, original)
    sheet = bundles['reviewer1']['reading_and_ratings.txt'].decode()
    assert 'ORDER NOTE:' in sheet and 'Actual reading order used for this stage: ____________________' in sheet
    packet = json.loads(bundles['reviewer1']['questions/synthetic_q/packet.json'])
    assert packet['condition_order'] == [5, 20]
    assert packet['packet_id'] == original['packets'][0]['packet_id']


def test_archives_match_generated_files_and_existing_output_is_preserved(tmp_path):
    bundles, report = build(*fixture())
    output = tmp_path/'new'
    builder.write_bundles(bundles, report, output)
    with zipfile.ZipFile(output/'Casework_reviewer1_reading.zip') as archive:
        assert archive.testzip() is None
        for name, data in bundles['reviewer1'].items():
            assert archive.read('reviewer1/'+name) == data
    before = (output/'reviewer1/reading_and_ratings.txt').read_bytes()
    with pytest.raises(FileExistsError): builder.write_bundles(bundles, report, output)
    assert (output/'reviewer1/reading_and_ratings.txt').read_bytes() == before


def test_conflicting_text_for_same_case_across_questions_is_not_silently_overwritten():
    selections, snapshots, original = fixture()
    second = copy.deepcopy(snapshots['synthetic_q'])
    second['question_id'] = 'synthetic_q2'
    second['candidates'][0]['opinion']['text'] = 'A different snapshot for the same case.'
    snapshots['synthetic_q2'] = second
    identity = build_packet(second)['packet_id']
    additions = []
    for r in selections['records']:
        another = copy.deepcopy(r)
        another.update(question_id='synthetic_q2', question_number=2, packet_id=identity)
        additions.append(another)
    selections['records'] += additions
    for reviewer in ['reviewer1', 'reviewer2']:
        original['packets'].append({'reviewer_id': reviewer, 'question_id': 'synthetic_q2',
                                    'packet_id': identity, 'first_condition': 5})
    with pytest.raises(ValueError, match='Conflicting opinion snapshots'):
        build(selections, snapshots, original)
