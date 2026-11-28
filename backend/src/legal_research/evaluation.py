"""Offline reviewer packets from an explicitly supplied, frozen discovery snapshot.

This module never searches, reads credentials, chooses reference cases, or assigns
legal judgments. The paired shortlist task is distinct from testing an unrestricted
agent search loop. Source acquisition and legal review remain separate activities.
"""
from __future__ import annotations

import copy
import hashlib
import json
from datetime import date, datetime
from urllib.parse import urlparse


def _text(value, field, maximum=2000000):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError(f'{field} must be a nonempty string within its size limit')
    return value


def _source_url(value):
    value = _text(value, 'source_url', 2000)
    parsed = urlparse(value)
    if (parsed.scheme != 'https' or parsed.hostname not in {'courtlistener.com', 'www.courtlistener.com'}
            or parsed.username or parsed.password or parsed.port not in {None, 443}):
        raise ValueError('Source links must use HTTPS on CourtListener')
    return value


def build_packet(snapshot: dict, *, first_condition: int = 5) -> dict:
    """Validate metadata and freeze a five-versus-twenty reviewer task.

    Candidate order is retained exactly as supplied. No reference case injection,
    reranking, or model calls occur. Optional opinion text must be an actual stored
    source snapshot; hashes establish consistency, not legal correctness or origin.
    """
    if first_condition not in (5, 20) or type(first_condition) is not int:
        raise ValueError('First condition must be five or twenty')
    if not isinstance(snapshot, dict) or snapshot.get('source_mode') != 'courtlistener':
        raise ValueError('A CourtListener snapshot is required')
    evidence_kind = snapshot.get('evidence_kind')
    if evidence_kind not in {'real_source_snapshot', 'synthetic_fixture'}:
        raise ValueError('Label evidence_kind as real_source_snapshot or synthetic_fixture')
    captured_at = _text(snapshot.get('captured_at'), 'captured_at', 100)
    datetime.fromisoformat(captured_at.replace('Z', '+00:00'))
    filters = {key: _text(snapshot.get(key), key, 100) for key in ('court', 'date_from', 'date_to')}
    start, end = date.fromisoformat(filters['date_from']), date.fromisoformat(filters['date_to'])
    if start > end:
        raise ValueError('Date filters are reversed')
    raw = snapshot.get('candidates')
    if not isinstance(raw, list) or not 20 <= len(raw) <= 200:
        raise ValueError('Supply 20–200 frozen candidates; fewer than twenty is an incomplete comparison')
    candidates = []
    ids = set()
    # Validate the complete supplied pool, then keep its first twenty records.
    for rank, case in enumerate(raw, 1):
        if not isinstance(case, dict):
            raise ValueError('Each candidate must be an object')
        candidate = {key: _text(case.get(key), key, 4000)
                     for key in ('id', 'case_name', 'court', 'decision_date')}
        if candidate['id'] in ids:
            raise ValueError('Duplicate case ID in frozen candidate pool')
        ids.add(candidate['id'])
        filed = date.fromisoformat(candidate['decision_date'])
        if not start <= filed <= end or filters['court'] not in {'all', candidate['court']}:
            raise ValueError('Candidate is outside the fixed court/date filters')
        candidate.update(rank=rank, citation=str(case.get('citation', ''))[:4000],
                         source_url=_source_url(case.get('source_url')),
                         snippet=str(case.get('snippet', case.get('summary', '')))[:6000])
        cluster = case.get('cluster_id')
        opinions = case.get('opinions')
        if (type(cluster) is not int or cluster < 1 or not isinstance(opinions, list) or not opinions
                or any(not isinstance(o, dict) or type(o.get('id')) is not int or o['id'] < 1 for o in opinions)
                or not urlparse(candidate['source_url']).path.startswith(f'/opinion/{cluster}/')
                or (evidence_kind == 'real_source_snapshot' and candidate['id'] != f'cl-{cluster}')):
            raise ValueError('Candidate case, cluster, opinion IDs, and source link must agree')
        candidate['cluster_id'] = cluster
        candidate['opinion_ids'] = [o['id'] for o in opinions]
        opinion = case.get('opinion')
        if opinion is not None:
            if not isinstance(opinion, dict) or type(opinion.get('opinion_id')) is not int or opinion['opinion_id'] < 1:
                raise ValueError('Opinion snapshots need a positive integer opinion_id')
            if (opinion.get('cluster_id') != cluster or opinion['opinion_id'] not in candidate['opinion_ids']
                    or _source_url(opinion.get('source_url')) != candidate['source_url']):
                raise ValueError('Opinion snapshot does not belong to this candidate case')
            text = _text(opinion.get('text'), 'opinion text')
            digest = hashlib.sha256(text.encode()).hexdigest()
            if opinion.get('text_sha256', digest) != digest:
                raise ValueError('Opinion snapshot hash does not match its text')
            candidate['opinion'] = {'opinion_id': opinion['opinion_id'], 'cluster_id': cluster, 'text': text,
                                    'text_sha256': digest, 'source_url': _source_url(opinion.get('source_url')),
                                    'scope': str(opinion.get('scope', opinion.get('opinion_scope', 'unverified opinion attribution')))[:500]}
        candidates.append(candidate)
    candidates = candidates[:20]
    task = {key: _text(snapshot.get(key), key, 20000)
            for key in ('question_id', 'question', 'facts', 'research_position', 'query')}
    feedback = snapshot.get('feedback', {})
    seen = snapshot.get('previously_seen_case_ids', [])
    if not isinstance(feedback, dict) or not isinstance(seen, list) or any(not isinstance(x, str) for x in seen):
        raise ValueError('Feedback/history must be explicit JSON objects and case IDs')
    packet = {'schema_version': 1, 'kind': 'controlled_frozen_shortlist_review',
              'status': 'pending_reviewer_assessment', 'evidence_kind': evidence_kind,
              'evaluation_status': str(snapshot.get('evaluation_status', 'awaiting_reviewer_assessment')),
              'reviewer_approved_question': snapshot.get('reviewer_approved_question') is True,
              'captured_at': captured_at, 'task': {**task, **filters},
              'feedback': copy.deepcopy(feedback), 'previously_seen_case_ids': list(seen),
              'ranking_description': _text(snapshot.get('ranking_description'), 'ranking_description', 3000),
              'reviewer_open_limit_per_condition': 3, 'agent_opinion_read_limit': 3,
              'condition_order': [first_condition, 20 if first_condition == 5 else 5],
              'conditions': {'5': [c['id'] for c in candidates[:5]],
                             '20': [c['id'] for c in candidates]},
              'candidates': candidates, 'agent_outputs': {},
              'limitations': ['Controlled shortlist review, not a live retrieval benchmark.',
                             'Source provenance and reviewer legal judgments require independent checking.',
                             'The second condition can benefit from memory; alternate order across questions.',
                             'Opening limits are reviewer-session accounting, not access control.',
                             'Reference cases must remain outside discovery inputs.']}
    # Optional outputs are already completed research rounds; never synthesize them.
    for condition, round_ in snapshot.get('agent_rounds', {}).items():
        if condition not in packet['conditions'] or not isinstance(round_, dict):
            raise ValueError('Agent rounds must be keyed by 5 and/or 20')
        read_ids = round_.get('read_case_ids')
        if (not isinstance(read_ids, list) or len(set(read_ids)) > 3 or len(set(read_ids)) != len(read_ids)
                or any(cid not in packet['conditions'][condition] for cid in read_ids)):
            raise ValueError('Recorded agent reads must be at most three IDs in the condition pool')
        if round_.get('candidate_limit') != int(condition):
            raise ValueError('Agent round candidate limit does not match condition')
        outputs = []
        returned = round_.get('results', [])
        if not isinstance(returned, list) or len(returned) > 3:
            raise ValueError('At most three completed agent results are allowed')
        for result in returned:
            cid = result.get('id')
            if cid not in read_ids or cid in [r['id'] for r in outputs]:
                raise ValueError('Agent result must be a unique case it actually read')
            source = next(c for c in candidates if c['id'] == cid)
            opinion = source.get('opinion')
            passages = result.get('passages')
            if not opinion or not isinstance(passages, list) or not 1 <= len(passages) <= 3:
                raise ValueError('Agent explanations require an opinion snapshot and supporting passages')
            kept = []
            for passage in passages:
                text = _text(passage.get('text'), 'passage', 10000)
                if text not in opinion['text'] or passage.get('opinion_id') != opinion['opinion_id']:
                    raise ValueError('A supplied passage does not match the frozen opinion identity/text')
                kept.append({'text': text, 'opinion_id': opinion['opinion_id'],
                             'locator_label': str(passage.get('locator_label', 'Stored source excerpt'))[:500]})
            output = {'id': cid, 'explanation': _text(result.get('explanation'), 'explanation', 10000),
                      'passages': kept}
            output['explanation_sha256'] = hashlib.sha256(json.dumps(output, sort_keys=True,
                                                                     ensure_ascii=False).encode()).hexdigest()
            outputs.append(output)
        packet['agent_outputs'][condition] = {'read_case_ids': list(read_ids), 'results': outputs,
                                              'status': str(round_.get('status', 'unknown'))}
    # Keep the task identity stable while chosen opinions are acquired later.
    # Any change to metadata/order/filters/context still creates a different task.
    identity = {key: packet[key] for key in ('schema_version', 'kind', 'evidence_kind', 'evaluation_status', 'task',
                                            'feedback', 'previously_seen_case_ids',
                                            'ranking_description', 'condition_order', 'conditions')}
    identity['candidates'] = [{k: v for k, v in case.items() if k != 'opinion'} for case in candidates]
    serialized = json.dumps(identity, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    packet['packet_id'] = hashlib.sha256(serialized.encode()).hexdigest()
    packet['source_snapshot_hash'] = hashlib.sha256(json.dumps(packet, sort_keys=True, ensure_ascii=False,
                                                              separators=(',', ':')).encode()).hexdigest()
    return packet


def render_review_html(packet: dict, template: str) -> str:
    """Escape embedded JSON so untrusted opinion text cannot become HTML/script."""
    payload = json.dumps(packet, ensure_ascii=False).replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e')
    payload = payload.replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
    return template.replace('/*__PACKET__*/null', payload)
