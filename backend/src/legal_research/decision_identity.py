"""Conservative grouping of duplicate source records, not opinion-text merging.

Different source IDs are grouped only when the same CourtListener court, date,
punctuation-normalized full caption and numbered citation agree. Both records
must offer a lead/combined opinion. Missing metadata and separately identified
dissents/concurrences remain distinct. Original source identities and snapshots
are never rewritten; these matches are metadata-based, not a legal conclusion.
"""
from __future__ import annotations

from datetime import date
import re
import unicodedata


def _normalized(value):
    if not isinstance(value, str):
        return ''
    return ''.join(character for character in unicodedata.normalize('NFKC', value).casefold()
                   if character.isalnum())


def _provider(case):
    provider = _normalized(case.get('source_provider'))
    if provider:
        return provider
    return 'courtlistener' if case.get('retrieval_mode') == 'courtlistener' else ''


def _citations(case):
    citations = case.get('citation')
    if not isinstance(citations, str):
        return set()
    # Compare entire parallel citations, not reporter names or case-name tokens.
    # A numbered citation must begin/end with a number and include a reporter.
    return {normalized for citation in citations.split(';')
            if re.fullmatch(r'\s*\d[^;]*\d\s*', citation) and
            (normalized := _normalized(citation)) and
            any(character.isalpha() for character in normalized)}


def _has_primary_opinion(case):
    scope = str(case.get('opinion_scope') or '')
    if 'dissent' in scope or 'concurr' in scope:
        return False
    if 'lead' in scope or 'combined' in scope:
        return True
    kinds = [str(item.get('type', '')) for item in (case.get('opinions') or [])
             if isinstance(item, dict)]
    return any('lead' in kind or 'combined' in kind for kind in kinds)


def same_decision(left, right):
    """Return a conservative identity match without borrowing another opinion."""
    left_provider, right_provider = _provider(left), _provider(right)
    if left.get('id') and left.get('id') == right.get('id'):
        return not (left_provider and right_provider and left_provider != right_provider)
    if left_provider != 'courtlistener' or right_provider != 'courtlistener':
        return False
    court, filed = left.get('court'), left.get('decision_date')
    if not court or court != right.get('court') or filed != right.get('decision_date'):
        return False
    try:
        date.fromisoformat(filed)
    except (TypeError, ValueError):
        return False
    name = _normalized(left.get('case_name'))
    return bool(name and name == _normalized(right.get('case_name'))
                and _citations(left) & _citations(right)
                and _has_primary_opinion(left) and _has_primary_opinion(right))


def _identity_record(case):
    return {key: case[key] for key in (
        'id', 'case_name', 'citation', 'court', 'decision_date', 'source_url',
        'source_provider', 'opinion_ids', 'opinions',
    ) if key in case}


def deduplicate_decisions(cases):
    """Keep first-ranked representatives and retain alternate-record provenance.

    Input dictionaries are not modified. No passages/opinions are combined and
    different source IDs remain directly readable through their own snapshots.
    """
    representatives = []
    for case in cases:
        existing = next((item for item in representatives if same_decision(item, case)), None)
        if existing is None:
            representatives.append(dict(case))
            continue
        if existing['id'] == case.get('id'):
            continue
        aliases = list(existing.get('duplicate_records', []))
        if case['id'] not in {item['id'] for item in aliases}:
            aliases.append(_identity_record(case))
        for alias in case.get('duplicate_records', []):
            if alias['id'] != existing['id'] and alias['id'] not in {item['id'] for item in aliases}:
                aliases.append(dict(alias))
        existing['duplicate_records'] = aliases
        existing['duplicate_match'] = 'matching_court_date_caption_and_reported_citation'
        if case.get('previously_seen_decision'):
            existing['previously_seen_decision'] = True
    return representatives


def is_seen_decision(case, seen_ids):
    """Honor observed alias identity when deciding whether a result is new."""
    return bool(case.get('previously_seen_decision') or case.get('id') in seen_ids
                or any(alias.get('id') in seen_ids for alias in case.get('duplicate_records', [])))
