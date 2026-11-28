"""Combined-package safety and provenance tests; synthetic model/source outputs."""
import copy
import importlib.util
import json
from pathlib import Path
import zipfile

import pytest

from legal_research.evaluation import build_packet

ROOT = Path(__file__).resolve().parents[2]


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT/'scripts'/filename)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


builder = module('final_builder', 'prepare_reviewer_final.py')
reading_builder = module('original_reading_builder', 'prepare_reviewer_reading.py')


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
                   'opinions': [{'id': i+100, 'type': '020lead'}],
                   'opinion': {'opinion_id': i+100, 'cluster_id': i,
                               'source_url': f'https://www.courtlistener.com/opinion/{i}/synthetic/',
                               'text': f'FULL TEXT {i}: Synthetic source passage. Remaining context.',
                               'scope': 'Synthetic majority text.'}}
                  for i in range(1, 21)]}
    records, original = [], {'packets': []}
    identity = build_packet(source)['packet_id']
    for reviewer, choices in [('reviewer1', [1, 2, 3]), ('reviewer2', [3, 4, 5])]:
        original['packets'].append({'reviewer_id': reviewer, 'question_id': 'synthetic_q',
                                   'packet_id': identity, 'first_condition': 5})
        for limit in [5, 20]:
            records.append({'reviewer_id': reviewer, 'question_id': 'synthetic_q', 'question_number': 1,
                            'packet_id': identity, 'candidate_limit': limit,
                            'written_ranks': choices, 'checked_ranks': choices,
                            'selected_case_ids': [f'fixture-{i}' for i in choices],
                            'submitted_condition_order': [5, 20], 'checkbox_match': True})
    reading, manifest = reading_builder.build_bundles({'records': records}, {'synthetic_q': source}, original,
                                                    '<script>const packet=/*__PACKET__*/null;</script>')
    source['agent_rounds'], source['agent_run_provenance'] = {}, {}
    for limit in [5, 20]:
        source['agent_rounds'][str(limit)] = {
            'candidate_limit': limit, 'status': 'completed', 'read_case_ids': ['fixture-1'],
            'metrics': {'model_calls': 3},
            'results': [{'id': 'fixture-1', 'explanation': 'ACTUAL SYNTHETIC OUTPUT <script>unsafe()</script>',
                         'passages': [{'text': 'Synthetic source passage.', 'opinion_id': 101,
                                       'locator_label': 'Synthetic section 1'}]}]}
        source['agent_run_provenance'][str(limit)] = {
            'run_id': f'synthetic_q_{limit}', 'model': 'synthetic-test-model',
            'candidate_ids': [f'fixture-{i}' for i in range(1, limit+1)], 'exact_text_verified': True}
    refs = {'checks': [{'id': 'R1', 'title': 'Synthetic reference uncertainty',
                        'response_fields': ['Decision (keep / revise / uncertain / unable)', 'Reason and source locator']}]}
    return reading, manifest, {'synthetic_q': source}, 'Synthetic reference instructions.', refs


def test_original_reading_is_preserved_and_agent_answers_stay_out_of_part_a():
    inputs = fixture()
    before = copy.deepcopy(inputs)
    bundles, report = builder.build_final_bundles(*inputs)
    assert inputs == before
    for reviewer, original in inputs[0].items():
        files = bundles[reviewer]
        for name, body in original.items():
            assert files['part_a/'+name] == body
        part_a = b'\n'.join(body for name, body in files.items() if name.startswith('part_a/'))
        assert b'ACTUAL SYNTHETIC OUTPUT' not in part_a
        assert b'Synthetic reference instructions' not in part_a
        response = files['REVIEW_RESPONSE.txt'].decode()
        assert 'ACTUAL SYNTHETIC OUTPUT' not in response
        assert response.index('PART A -') < response.index('PART B -') < response.index('PART C -')
        assert 'Read: part_a/opinions/fixture-' in response
        assert 'save/froze' not in response
        assert 'saved/froze all Part A judgments' in response
        assert 'No repeat interface walkthrough is requested' in response
        assert report['reviewers'][0]['ratings_prefilled'] is False
    assert b'FULL TEXT 4:' not in b'\n'.join(v for k, v in bundles['reviewer1'].items() if k.startswith('part_a/'))


def test_actual_outputs_context_and_stable_passage_ids_are_packaged_without_ratings():
    bundles, report = builder.build_final_bundles(*fixture())
    files = bundles['reviewer1']
    text = files['part_b/agent_audit.txt'].decode()
    assert 'ACTUAL SYNTHETIC OUTPUT <script>unsafe()</script>' in text
    assert 'synthetic_q_5__fixture-1__p1' in text
    assert 'FULL TEXT 1: Synthetic source passage. Remaining context.' in files['part_b/opinions/synthetic_q/fixture-1.txt'].decode()
    page = files['part_b/agent_audit.html'].decode()
    assert '&lt;script&gt;unsafe()&lt;/script&gt;' in page and '<script>unsafe()' not in page
    response = files['REVIEW_RESPONSE.txt'].decode()
    assert 'Overall explanation support (supported / partly supported / unsupported / uncertain / not assessed): ____________________' in response
    assert 'assessed_after_budget=true' in response
    assert 'CHECK R1: Synthetic reference uncertainty' in response
    assert len(report['reviewers'][0]['question_audits'][0]['runs']) == 2


def test_partial_run_is_visible_and_never_filled_with_invented_explanations():
    args = fixture()
    run = args[2]['synthetic_q']['agent_rounds']['20']
    run.update(status='partial', results=[], stop_reason='Synthetic token budget stop.')
    bundles, _ = builder.build_final_bundles(*args)
    text = bundles['reviewer1']['part_b/agent_audit.txt'].decode()
    assert 'Actual status: partial' in text and 'Synthetic token budget stop.' in text
    assert 'NO CASE EXPLANATIONS WERE RETURNED' in text
    response = bundles['reviewer1']['REVIEW_RESPONSE.txt'].decode()
    assert 'No explanations returned; support assessment: NOT ASSESSED.' in response
    assert 'ITEM synthetic_q_20' not in response


@pytest.mark.parametrize('damage', ['missing_run', 'wrong_pool', 'wrong_text', 'wrong_task', 'missing_check'])
def test_unbound_or_incomplete_agent_material_is_rejected(damage):
    args = fixture()
    source = args[2]['synthetic_q']
    if damage == 'missing_run': del source['agent_rounds']['20']
    if damage == 'wrong_pool': source['agent_run_provenance']['5']['candidate_ids'].reverse()
    if damage == 'wrong_text': source['agent_rounds']['5']['results'][0]['passages'][0]['text'] = 'Not in source.'
    if damage == 'wrong_task': source['facts'] = 'Changed frozen facts.'
    if damage == 'missing_check': source['agent_run_provenance']['5']['exact_text_verified'] = False
    with pytest.raises(ValueError): builder.build_final_bundles(*args)


def test_reading_tampering_and_unsafe_support_files_are_rejected():
    args = fixture()
    args[0]['reviewer1']['reading_and_ratings.txt'] += b'Changed selection'
    with pytest.raises(ValueError, match='Reading artifacts'): builder.build_final_bundles(*args)
    with pytest.raises(ValueError, match='Unexpected bundle file type'):
        builder.build_final_bundles(*fixture(), support_files={'part_c/source.sqlite3': b'database'})
    with pytest.raises(ValueError, match='safe relative'):
        builder.build_final_bundles(*fixture(), support_files={'../secret.txt': b'private'})
    with pytest.raises(ValueError, match='cannot replace'):
        builder.build_final_bundles(*fixture(), support_files={'part_c/REFERENCE_CHECK.txt': b'overwritten'})


def test_archives_preserve_inputs_and_refuse_overwriting_existing_review_outputs(tmp_path):
    bundles, report = builder.build_final_bundles(*fixture())
    output = tmp_path/'final'
    (output/'agent-runs').mkdir(parents=True)
    sentinel = output/'agent-runs/sentinel.txt'
    sentinel.write_text('Existing run')
    builder.write_bundles(bundles, report, output)
    assert sentinel.read_text() == 'Existing run'
    with zipfile.ZipFile(output/'Casework_reviewer1_final.zip') as archive:
        assert archive.testzip() is None
        for name, body in bundles['reviewer1'].items():
            assert archive.read('reviewer1/'+name) == body
    before = (output/'reviewer1/REVIEW_RESPONSE.txt').read_bytes()
    with pytest.raises(FileExistsError): builder.write_bundles(bundles, report, output)
    assert (output/'reviewer1/REVIEW_RESPONSE.txt').read_bytes() == before
