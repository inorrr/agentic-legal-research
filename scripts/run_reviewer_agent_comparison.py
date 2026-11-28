#!/usr/bin/env python3
"""Run the product agent once per frozen question/condition, retaining failures.

Explicit provider opt-ins are required. No reviewer selections, reference labels,
or private matters are read. This is a controlled metadata-pool experiment, not
live search recall: searches return the same fixed prefix regardless of query.
"""
from __future__ import annotations

import argparse
import copy
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import sqlite3
import time

from legal_research.evaluation import build_packet
from legal_research.research_agent import AgentLimits, run_research

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = ('consent_locked_briefcase', 'inventory_closed_box', 'delayed_station_search')
NOTICE = '''
Controlled evaluation: search_cases returns the fixed candidate list captured for
the stated search query. Later search queries do not change its membership or order;
there is no live metadata retrieval or pagination. Choose from this available list.
Opinion reads use actual source snapshots and retain the same three-distinct-case
allowance, including cached reads. Do not infer relevance from source rank.
'''
METADATA_KEYS = ('id', 'cluster_id', 'case_name', 'citation', 'court', 'court_name',
                 'decision_date', 'source_url', 'source_provider', 'summary',
                 'opinion_ids', 'opinions', 'retrieval_mode', 'treatment_status')


def sha(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def write_new(path: Path, body: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8') as stream:
        json.dump(body, stream, indent=2, ensure_ascii=False)
        stream.write('\n')


def source_opinion(case: dict) -> dict:
    return {'opinion_id': case['opinion_id'], 'cluster_id': case['cluster_id'],
            'text': case['canonical_text'], 'source_url': case['source_url'],
            'text_sha256': case['text_sha256'], 'opinion_scope': case['opinion_scope']}


class FrozenSource:
    """Hide cache/reading state from the frozen metadata delivered to the model."""
    source_mode = 'courtlistener'

    def __init__(self, snapshot: dict, source, candidate_limit: int):
        build_packet(snapshot)  # Validate identities, fixed filters and any text.
        if candidate_limit not in (5, 20) or type(candidate_limit) is not int:
            raise ValueError('Expected five or twenty candidates')
        self.snapshot = snapshot
        self.source = source
        self.limit = candidate_limit
        self.request_budget = source.request_budget
        self.metrics = source.metrics
        self.last_search = {}
        self.search_log = []
        self.read_log = []
        self.captured = {}
        self.by_id = {c['id']: c for c in snapshot['candidates'][:candidate_limit]}

    def search(self, query, *, court, date_from, date_to, limit, excluded_ids):
        if (limit != self.limit or (court, date_from, date_to) != tuple(
                self.snapshot[k] for k in ('court', 'date_from', 'date_to'))):
            raise ValueError('Frozen comparison constraints cannot change')
        cases = [{key: copy.deepcopy(case[key]) for key in METADATA_KEYS if key in case}
                 for case in self.by_id.values()]
        # Explicitly equal navigation state; no human-selected opinion text or
        # pre-existing cache state is included in model search results.
        for case in cases:
            case.update(text_status='not_read', passages=[])
        self.last_search = {'total': len(cases), 'count': len(cases), 'has_more': False,
                            'exhausted': True, 'returned_count': len(cases), 'pages_examined': 0}
        self.search_log.append({'requested_query': query,
            'frozen_capture_query': self.snapshot['query'],
            'query_refinement_changes_pool': False, 'excluded_ids_ignored': sorted(excluded_ids),
            'returned_case_ids': list(self.by_id), 'filters': {
                'court': court, 'date_from': date_from, 'date_to': date_to}})
        return cases

    def get_case(self, case_id):
        if case_id not in self.by_id:
            raise ValueError('Opinion must belong to this condition pool')
        if case_id not in self.captured and len(self.captured) >= 3:
            raise ValueError('Three distinct opinions already read')
        baseline = self.by_id[case_id]
        before = copy.deepcopy(self.metrics)
        case = self.source.get_case(case_id)
        if case is None or any(case.get(k) != baseline.get(k)
                               for k in ('id', 'cluster_id', 'court', 'decision_date', 'source_url')):
            raise ValueError('Retrieved identity does not match frozen metadata')
        if (case.get('opinion_id') not in [o['id'] for o in baseline['opinions']]
                or sha(case['canonical_text'].encode()) != case.get('text_sha256')):
            raise ValueError('Retrieved opinion identity or text hash is invalid')
        prior = baseline.get('opinion')
        if prior and (prior['opinion_id'] != case['opinion_id']
                      or prior.get('text_sha256', sha(prior['text'].encode())) != case['text_sha256']):
            raise ValueError('Source text changed after the original frozen capture')
        self.captured[case_id] = source_opinion(case)
        self.read_log.append({'case_id': case_id, 'opinion_id': case['opinion_id'],
            'text_sha256': case['text_sha256'], 'full_text_characters': len(case['canonical_text']),
            'source_requests': self.metrics['api_requests']-before['api_requests'],
            'cache_hits': self.metrics['cache_hits']-before['cache_hits']})
        # Return original case metadata, paired with the verified source text and
        # product-generated sections, rather than mutable cached search metadata.
        return {**case, **{k: copy.deepcopy(baseline[k]) for k in METADATA_KEYS if k in baseline}}


def serializable(value):
    return value.model_dump(exclude_none=True) if hasattr(value, 'model_dump') else value


class RecordedResponses:
    def __init__(self, client):
        self.client = client
        self.calls = []

    def create(self, **kwargs):
        kwargs['instructions'] += NOTICE
        request = json.loads(json.dumps(kwargs, default=serializable, ensure_ascii=False))
        # No credentials are in request arguments. Encrypted reasoning, if any,
        # is not useful audit content and is omitted from the stored transcript.
        for item in request.get('input', []):
            if isinstance(item, dict) and item.get('type') == 'reasoning':
                item.pop('encrypted_content', None)
        event = {'started_at': now(), 'request': request}
        self.calls.append(event)
        try:
            response = self.client.responses.create(**kwargs)
        except Exception:
            event.update(completed_at=now(), status='provider_request_failed')
            raise  # run_research emits its existing sanitized failure category.
        output = json.loads(json.dumps(getattr(response, 'output', []), default=serializable))
        for item in output:
            if isinstance(item, dict) and item.get('type') == 'reasoning':
                item.pop('encrypted_content', None)
        event.update(completed_at=now(), response_id=getattr(response, 'id', None),
            response_model=getattr(response, 'model', None), status=getattr(response, 'status', None),
            usage=serializable(getattr(response, 'usage', None)), output=output,
            output_text=getattr(response, 'output_text', ''))
        return response


class RecordedClient:
    def __init__(self, client):
        self.responses = RecordedResponses(client)


def validate_round(snapshot: dict, round_: dict, captured: dict) -> dict:
    result = copy.deepcopy(snapshot)
    for case in result['candidates']:
        if case['id'] in captured:
            case['opinion'] = captured[case['id']]
    result['agent_rounds'] = {str(round_['candidate_limit']): round_}
    build_packet(result)
    by_id = {c['id']: c for c in result['candidates']}
    for answer in round_['results']:
        opinion = by_id[answer['id']]['opinion']
        for passage in answer['passages']:
            if (passage['opinion_text_sha256'] != opinion['text_sha256'] or
                    passage['source_url'] != opinion['source_url'] or
                    opinion['text'][passage['text_start']:passage['text_end']] != passage['text']):
                raise ValueError('Agent output passage does not match exact frozen offsets')
    return result


def wait_for_source_capacity(cache: Path, requests=3) -> int:
    """Wait before a run; never change the shared provider ledger or round clock."""
    from legal_research.courtlistener import RATE_WINDOWS
    elapsed = 0
    while cache.exists():
        at = time.time()
        with sqlite3.connect(cache) as db:
            blocked = db.execute('SELECT blocked_until FROM source_limits WHERE id=1').fetchone()
            waits = [max(0, blocked[0]-at)] if blocked else [0]
            for window, allowance in RATE_WINDOWS:
                rows = [r[0] for r in db.execute(
                    'SELECT at FROM source_requests WHERE at>? ORDER BY at', (at-window,))]
                excess = len(rows)+requests-allowance
                if excess > 0:
                    waits.append(rows[excess-1]+window-at)
        wait = math.ceil(max(waits))
        if wait <= 0:
            return elapsed
        if wait > 300:
            raise ValueError('Source allowance needs a longer pause; no model run started.')
        duration = min(wait+1, 30)
        print(json.dumps({'status': 'waiting_before_agent_run', 'wait_seconds': duration}), flush=True)
        time.sleep(duration)
        elapsed += duration
    return elapsed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshots-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--cache', type=Path, default=ROOT/'data/courtlistener-cache.sqlite3')
    parser.add_argument('--allow-model-requests', action='store_true')
    parser.add_argument('--allow-source-requests', action='store_true')
    args = parser.parse_args()
    if not args.allow_model_requests or not args.allow_source_requests:
        parser.error('Both explicit provider-request opt-ins are required.')
    if args.output.exists():
        parser.error('Output exists; use a new path and retain the earlier runs.')
    paths = [args.snapshots_dir/(qid+'.json') for qid in QUESTIONS]
    snapshots = [json.loads(path.read_text()) for path in paths]
    for snapshot in snapshots:
        packet = build_packet(snapshot)
        if (not packet['reviewer_approved_question'] or packet['evidence_kind'] != 'real_source_snapshot'
                or snapshot.get('feedback') or snapshot.get('previously_seen_case_ids')):
            parser.error('Approved real snapshots with empty feedback/history are required.')
    from legal_research.config import load_local_configuration
    from legal_research.courtlistener import CourtListenerSource
    from openai import OpenAI
    config = load_local_configuration(ROOT/'.env.local', os.environ)
    if not all(config.get(k) for k in ('OPENAI_API_KEY', 'OPENAI_MODEL', 'COURTLISTENER_API_TOKEN')):
        parser.error('Existing local provider configuration is incomplete.')
    args.output.mkdir(parents=True)
    code_paths = [Path(__file__), ROOT/'backend/src/legal_research/research_agent.py',
                  ROOT/'backend/src/legal_research/courtlistener.py']
    manifest = {'schema_version': 1, 'kind': 'actual_controlled_paired_agent_runs',
        'started_at': now(), 'model': config['OPENAI_MODEL'], 'run_count_planned': 6,
        'policy': NOTICE.strip(), 'runs': [],
        'limitations': [
            'One actual model run per question/condition; stochastic results, not a replicated experiment.',
            'Frozen metadata search ignores subsequent query changes and history exclusions.',
            'Eighteen opinions were already cached during human-packet preparation; later conditions may reuse additional earlier agent reads. Cache state is hidden from search metadata.',
            'Agent reads count distinct opinions even when cached; preparation downloads and human choices are not agent discoveries.',
            'The original question facts are followed by the stated research position in the model facts field because the product has no separate position field.',
            'No reviewer choices, reference answers, prior labels, or private matters enter the model inputs.',
            'Exact text verification does not establish legal support or current validity.'],
        'code_sha256': {str(p.relative_to(ROOT)): sha(p.read_bytes()) for p in code_paths}}
    write_new(args.output/'predeclared_plan.json', manifest)
    client = OpenAI(api_key=config['OPENAI_API_KEY'], base_url='https://api.openai.com/v1',
                    max_retries=0, timeout=30)
    try:
        for number, (path, snapshot) in enumerate(zip(paths, snapshots)):
            combined = copy.deepcopy(snapshot)
            combined['agent_rounds'], combined['agent_run_provenance'] = {}, {}
            order = (5, 20) if number != 1 else (20, 5)
            for limit in order:
                waited = wait_for_source_capacity(args.cache)
                run_id = snapshot['question_id']+'_'+str(limit)
                directory = args.output/run_id
                source = CourtListenerSource(args.cache, config['COURTLISTENER_API_TOKEN'], request_budget=4)
                frozen = FrozenSource(snapshot, source, limit)
                recorder = RecordedClient(client)
                limits = AgentLimits(candidate_limit=limit)
                matter = {key: snapshot[key] for key in ('question', 'facts', 'court', 'date_from', 'date_to')}
                matter.update(facts=snapshot['facts']+'\n\nPosition to investigate: '+snapshot['research_position'],
                              preferred_summary='concise', search_query=snapshot['query'])
                start = now()
                print(json.dumps({'status':'starting_agent_run','run_id':run_id}), flush=True)
                try:
                    round_ = run_research(frozen, matter, {}, set(), config['OPENAI_MODEL'],
                                         config['OPENAI_API_KEY'], limits=limits, _client=recorder)
                finally:
                    source.close()
                checked = validate_round(snapshot, round_, frozen.captured)
                for case in combined['candidates']:
                    if case['id'] in frozen.captured:
                        case['opinion'] = frozen.captured[case['id']]
                provenance = {'run_id': run_id, 'question_id': snapshot['question_id'], 'candidate_limit': limit,
                    'model': config['OPENAI_MODEL'], 'started_at': start, 'completed_at': now(),
                    'requested_limits': asdict(limits), 'prompt_policy': NOTICE.strip(),
                    'matter_sent': matter, 'source_input_sha256': sha(path.read_bytes()),
                    'code_sha256': manifest['code_sha256'], 'candidate_ids': list(frozen.by_id),
                    'searches': frozen.search_log, 'source_reads': frozen.read_log,
                    'wait_before_run_seconds': waited,
                    'actual_status': round_['status'], 'stop_reason': round_['stop_reason'],
                    'metrics': round_['metrics'], 'exact_text_verified': True,
                    'actual_response_models': sorted({c['response_model'] for c in recorder.responses.calls
                                                     if c.get('response_model')}),
                    'model_response_ids': [c['response_id'] for c in recorder.responses.calls if c.get('response_id')],
                    'reviewer_judgments': 'not_assessed', 'attempt': 1, 'rerun': False}
                write_new(directory/'round.json', round_)
                write_new(directory/'transcript.json', {'calls': recorder.responses.calls})
                write_new(directory/'run_manifest.json', provenance)
                write_new(directory/'snapshot.json', checked)
                combined['agent_rounds'][str(limit)] = round_
                combined['agent_run_provenance'][str(limit)] = provenance
                manifest['runs'].append(provenance)
                print(json.dumps({'status':round_['status'],'run_id':run_id,
                    'read_count':len(round_['read_case_ids']), 'result_count':len(round_['results']),
                    'metrics':round_['metrics']}), flush=True)
            build_packet(combined)
            write_new(args.output/(snapshot['question_id']+'.json'), combined)
    finally:
        client.close()
        manifest['completed_at'] = now()
        manifest['completed_run_count'] = len(manifest['runs'])
        write_new(args.output/'manifest.json', manifest)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
