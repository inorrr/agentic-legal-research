"""Offline regression checks for source structure and resource use, not legal accuracy."""
import copy
import json

import pytest

from legal_research.research_agent import AgentLimits, _select_sections
from test_research_agent import Client, Corpus, call, final, run, sequence
from test_live_research_agent import CASE, LiveSource, final as live_final, read, run as live_run


def alter_points(transform):
    response = final()
    payload = json.loads(response['output_text'])
    transform(payload['cases'][0]['analysis_points'])
    response['output_text'] = json.dumps(payload)
    return response


def test_every_displayed_analysis_point_retains_its_source_links_and_attribution():
    result = run(Client(sequence()))
    case = result['results'][0]
    assert case['source_reference_status'] == 'checked'
    assert case['legal_support_status'] == 'not_verified'
    assert case['explanation'].startswith('Source reasoning:')
    assert '\nComparison:' in case['explanation']
    assert len(case['passages']) == 1  # Shared references do not duplicate the quote.
    for point in case['analysis_points']:
        assert set(point['evidence_ids']) <= {passage['evidence_id'] for passage in case['passages']}
    assert case['analysis_points'][1]['attribution'] == 'analyst'


@pytest.mark.parametrize('change', [
    lambda points: points[1].update(evidence_ids=[]),
    lambda points: points[1].update(evidence_ids=['unread:p1:e1']),
    lambda points: points[1].update(evidence_ids=['synthetic:p2:e1', 'synthetic:p2:e1']),
    lambda points: points[1].update(attribution='court'),
    lambda points: points[0].update(attribution='analyst'),
    lambda points: points[0].update(attribution='party_argument'),
    lambda points: points[0].update(text='   '),
    lambda points: points.pop(0),
])
def test_invalid_claim_mapping_fails_closed(change):
    result = run(Client(sequence(alter_points(change))))
    assert result['status'] == 'failed'
    assert result['results'] == []


@pytest.mark.parametrize('scope', ['dissent', 'dissenting_opinion', 'concurrence', 'concurring_opinion'])
def test_known_separate_opinion_cannot_be_attributed_to_the_court(scope):
    class Dissent(Corpus):
        def get_case(self, case_id):
            case = super().get_case(case_id)
            case['pages'][0]['opinion_scope'] = scope
            return case

    rejected = run(Client(sequence()), Dissent())
    assert rejected['status'] == 'failed'
    accepted = run(Client(sequence(alter_points(lambda points: points[0].update(attribution='separate_opinion')))), Dissent())
    assert accepted['status'] == 'completed'
    assert accepted['results'][0]['analysis_points'][0]['attribution'] == 'separate_opinion'


@pytest.mark.parametrize('scope', ['combined_opinion_may_include_separate_opinions', 'unknown_opinion_type_verify_source'])
def test_ambiguous_scope_is_not_misclassified_as_a_known_separate_opinion(scope):
    class Mixed(Corpus):
        def get_case(self, case_id):
            case = super().get_case(case_id)
            case['pages'][0]['opinion_scope'] = scope
            return case
    result = run(Client(sequence()), Mixed())
    assert result['status'] == 'completed'
    assert result['results'][0]['passages'][0]['opinion_scope'] == scope
    assert result['results'][0]['legal_support_status'] == 'not_verified'


def test_unstructured_explanation_is_not_accepted_for_a_new_model_round():
    response = final()
    response['output_text'] = json.dumps({'cases':[{
        'case_id':'synthetic', 'explanation':'Unmapped factual claims.',
        'evidence_ids':['synthetic:p2:e1'],
    }]})
    assert run(Client(sequence(response)))['status'] == 'failed'


def test_search_sequence_context_is_not_displaced_by_repeated_rule_language():
    # Synthetic regression for the Griffin failure class: the research question
    # concerns delay, but the opinion's actual sequence must remain visible.
    sections = [
        {'section_number':1, 'text':'Delayed station search and automobile exception are discussed in another decision.'},
        {'section_number':2, 'text':'Delayed station search automobile exception; a second discussion of the other decision.'},
        {'section_number':3, 'text':'Delayed station search automobile exception; additional quoted legal background.'},
        {'section_number':4, 'text':'The following facts are relevant. Officers searched in a public parking lot. The officers then stopped the search and towed the car. The police subsequently obtained a warrant.'},
        {'section_number':5, 'text':'For these reasons, we affirm the judgment on the facts before us.'},
    ]
    chosen = _select_sections({'sections':sections}, 'delayed station search automobile exception', [])
    assert {item['section_number'] for item in chosen} == {1, 4, 5}
    assert _select_sections({'sections':sections}, 'ignored', [3, 2]) == [sections[2], sections[1]]


def test_budget_reserve_compacts_sources_before_the_observed_stop():
    client = Client(sequence())
    result = run(client, limits=AgentLimits(observed_token_stop=5000))
    assert result['status'] == 'completed'
    assert len(client.requests) == 3
    assert client.requests[-1]['tool_choice'] == 'none'
    compact = client.requests[-1]['input']
    assert len(compact) == 1 and compact[0]['role'] == 'user'
    data = json.loads(compact[0]['content'])
    assert data['read_cases'][0]['evidence'][0]['evidence_id'] == 'synthetic:p2:e1'
    assert any(action['tool'] == 'finalization_reserve' for action in result['actions'])
    assert result['metrics']['input_tokens'] + result['metrics']['output_tokens'] < 5000


def test_repeat_reads_do_not_refetch_or_resend_already_delivered_source_text():
    result, source, client = live_run([
        call('search_cases', {'query':'passenger purse'}), read(), read(), live_final(),
    ])
    assert result['status'] == 'completed'
    assert source.reads == ['cl-101']
    repeat = json.loads(client.requests[3]['input'][-1]['output'])
    assert repeat['evidence'] == []
    assert 'cl-101:o201:s3:e1' in repeat['previously_delivered_evidence_ids']
    assert any(action['tool'] == 'repeat_read_guard' for action in result['actions'])


def test_conservative_duplicate_identity_avoids_second_opinion_read():
    primary = {**CASE, 'case_name':'J.J.V. v. State', 'citation':'17 So. 3d 881',
               'opinions':[{'id':201, 'type':'020lead'}]}
    duplicate = {**primary, 'id':'cl-202', 'case_name':'JJV v State'}

    class DuplicateSource(LiveSource):
        def search(self, query, **kwargs):
            super().search(query, **kwargs)
            return [copy.deepcopy(primary), copy.deepcopy(duplicate)]

    result, source, client = live_run([
        call('search_cases', {'query':'synthetic consent'}), read(), read('cl-202'), live_final(),
    ], source=DuplicateSource())
    assert result['status'] == 'completed'
    assert source.reads == ['cl-101']
    duplicate_output = json.loads(client.requests[3]['input'][-1]['output'])
    assert duplicate_output['duplicate_of'] == 'cl-101'
    assert result['read_case_ids'] == ['cl-101']
    assert any(action['tool'] == 'duplicate_decision' for action in result['actions'])


def test_seen_alias_is_not_reported_as_a_new_decision():
    class KnownAlias(LiveSource):
        def search(self, query, **kwargs):
            records = super().search(query, **kwargs)
            records[0]['duplicate_records'] = [{'id':'cl-prior'}]
            return records

    result, _, _ = live_run([
        call('search_cases', {'query':'synthetic'}), read(), live_final(),
    ], source=KnownAlias(), seen={'cl-prior'})
    assert result['results'][0]['is_new'] is False
    assert result['results'][0]['duplicate_records'] == [{'id':'cl-prior'}]


def test_one_invalid_answer_gets_a_bounded_actionable_correction():
    invalid = alter_points(lambda points: points[1].update(attribution='court'))
    client = Client([*sequence(invalid), final()])
    result = run(client)
    assert result['status'] == 'completed'
    assert len(result['results']) == 1
    assert result['metrics']['model_calls'] == 4
    assert client.requests[-1]['tool_choice'] == 'none'
    correction = json.loads(client.requests[-1]['input'][-1]['content'])
    assert correction['rejected_items'] == [{'item_index':0, 'code':'analyst_attribution_mismatch', 'case_id':'synthetic'}]
    assert 'analyst' in correction['requirements']['analyst_attribution_mismatch']
    assert sum(action['tool'] == 'correct_answer' for action in result['actions']) == 1


def test_validation_code_is_sanitized_when_no_correction_call_remains():
    invalid = alter_points(lambda points: points[1].update(evidence_ids=['invented-private-secret']))
    client = Client(sequence(invalid))
    result = run(client, limits=AgentLimits(model_calls=3))
    assert result['status'] == 'failed'
    assert result['error'] == {'category':'evidence_validation_failed',
                               'validation_codes':['undelivered_or_wrong_case_evidence']}
    assert 'invented-private-secret' not in json.dumps(result)
    assert len(client.requests) == 3
    assert not any(action['tool'] == 'correct_answer' for action in result['actions'])


def two_case_response(second_valid=False):
    first = json.loads(final()['output_text'])['cases'][0]
    second = json.loads(final(evidence_id='second:p2:e1', case_id='second')['output_text'])['cases'][0]
    if not second_valid:
        second['analysis_points'][1]['attribution'] = 'court'
    response = final()
    response['output_text'] = json.dumps({'cases':[first, second]})
    return response


def two_case_source():
    from test_research_agent import CASE as LOCAL_CASE
    class TwoCases(Corpus):
        def get_case(self, case_id):
            return {**super().get_case(case_id), 'id':case_id}
    return TwoCases([{**LOCAL_CASE, 'id':'second'}])


def two_case_sequence():
    return [call('search_cases', {'query':'synthetic'}),
            call('read_case', {'case_id':'synthetic', 'pdf_pages':[2]}),
            call('read_case', {'case_id':'second', 'pdf_pages':[2]}),
            two_case_response()]


def test_valid_case_survives_another_case_failure_without_remaining_call_budget():
    result = run(Client(two_case_sequence()), two_case_source(), limits=AgentLimits(model_calls=4))
    assert result['status'] == 'partial'
    assert [case['id'] for case in result['results']] == ['synthetic']
    assert result['error']['validation_codes'] == ['analyst_attribution_mismatch']


def test_failed_correction_retains_valid_case_and_does_not_retry_twice():
    client = Client([*two_case_sequence(), two_case_response()])
    result = run(client, two_case_source())
    assert result['status'] == 'partial'
    assert [case['id'] for case in result['results']] == ['synthetic']
    assert len(client.requests) == 5
    assert sum(action['tool'] == 'correct_answer' for action in result['actions']) == 1


def test_corrected_case_can_join_retained_case_without_repeat_source_reads():
    source = two_case_source()
    client = Client([*two_case_sequence(), two_case_response(second_valid=True)])
    result = run(client, source)
    assert result['status'] == 'completed'
    assert [case['id'] for case in result['results']] == ['synthetic', 'second']
    assert result['metrics']['tool_calls'] == 3
    assert len(source.calls) == 1


def test_correction_cannot_fetch_additional_evidence_and_keeps_valid_results():
    client = Client([*two_case_sequence(), call('search_cases', {'query':'forbidden new search'})])
    source = two_case_source()
    result = run(client, source)
    assert result['status'] == 'partial'
    assert [case['id'] for case in result['results']] == ['synthetic']
    assert len(source.calls) == 1
    assert result['metrics']['tool_calls'] == 3
    assert 'correction_did_not_finalize' in result['error']['validation_codes']


def test_correction_provider_failure_keeps_previously_validated_case():
    result = run(Client([*two_case_sequence(), RuntimeError('private-provider-text')]), two_case_source())
    assert result['status'] == 'partial'
    assert [case['id'] for case in result['results']] == ['synthetic']
    assert 'private-provider-text' not in json.dumps(result)


def test_observed_token_stop_does_not_allow_a_correction_request():
    invalid = alter_points(lambda points: points[1].update(attribution='court'))
    invalid['usage'] = {'input_tokens':5000, 'output_tokens':100}
    client = Client(sequence(invalid))
    result = run(client, limits=AgentLimits(observed_token_stop=5000))
    assert result['status'] == 'failed'
    assert result['error']['validation_codes'] == ['analyst_attribution_mismatch']
    assert len(client.requests) == 3
