"""Conservative decision grouping; synthetic identities and no source calls."""
from copy import deepcopy

import pytest

from legal_research.decision_identity import (
    deduplicate_decisions, is_seen_decision, same_decision,
)


def record(number=1, **changes):
    return {
        'id': f'cl-{number}', 'case_name': 'JJV v. State',
        'citation': '17 So. 3d 881; 2009 WL 2949303',
        'court': 'fladistctapp', 'decision_date': '2009-09-16',
        'source_provider': 'CourtListener',
        'source_url': f'https://www.courtlistener.com/opinion/{number}/example/',
        'opinion_ids': [100 + number],
        'opinions': [{'id': 100 + number, 'type': 'combined-opinion'}],
        **changes,
    }


def test_punctuation_and_parallel_citation_alias_keeps_original_provenance():
    # Regression shape from the JJV/J.J.V. pair: shared reporter citation,
    # separate record/opinion IDs and lead versus combined source metadata.
    original = record()
    alias = record(2, case_name='J.J.V. v. State',
                   citation='17 So.3d 881; 2009 Fla. App. LEXIS 13750',
                   opinions=[{'id': 102, 'type': 'lead-opinion'}])
    snapshot = deepcopy([original, alias])
    grouped = deduplicate_decisions([original, alias])
    assert len(grouped) == 1
    assert grouped[0]['id'] == 'cl-1'
    assert grouped[0]['opinion_ids'] == [101]
    assert grouped[0]['duplicate_records'][0]['id'] == 'cl-2'
    assert grouped[0]['duplicate_records'][0]['opinion_ids'] == [102]
    assert [original, alias] == snapshot
    assert is_seen_decision(grouped[0], {'cl-2'})


@pytest.mark.parametrize('changes', [
    {'court': 'ca11'},
    {'decision_date': '2009-09-17'},
    {'decision_date': ''},
    {'case_name': 'State v. Different Defendant'},
    {'citation': '18 So. 3d 881'},
    {'citation': ''},
    {'citation': 'Citation unavailable'},
    {'opinions': []},
    {'opinions': [{'id': 102, 'type': 'dissenting-opinion'}]},
    {'opinion_scope': 'concurring_opinion'},
    {'source_provider': 'Unrelated provider'},
])
def test_similar_names_or_conflicting_missing_metadata_do_not_merge(changes):
    assert not same_decision(record(), record(2, **changes))
    assert len(deduplicate_decisions([record(), record(2, **changes)])) == 2


def test_repeated_source_id_is_still_a_single_record_without_rich_metadata():
    assert deduplicate_decisions([{'id': 'cl-1'}, {'id': 'cl-1'}]) == [{'id': 'cl-1'}]
    assert not same_decision({'case_name': 'Same'}, {'case_name': 'Same'})


def test_deduplication_keeps_order_and_does_not_accumulate_duplicate_aliases():
    first, alias, different = record(), record(2), record(3, citation='18 So. 3d 881')
    grouped = deduplicate_decisions([first, alias, different])
    again = deduplicate_decisions([*grouped, alias])
    assert [item['id'] for item in again] == ['cl-1', 'cl-3']
    assert len(again[0]['duplicate_records']) == 1
    assert not is_seen_decision(different, {'cl-1'})
    assert is_seen_decision({**alias, 'previously_seen_decision': True}, {'cl-1'})
