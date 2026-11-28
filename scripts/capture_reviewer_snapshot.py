#!/usr/bin/env python3
"""Freeze CourtListener metadata, then optionally add selected opinion snapshots.

Explicit opt-in is required for source requests. No model calls, reference labels,
or production matter changes. Use the existing shared source ledger; never reset it.
"""
from __future__ import annotations

import argparse
import copy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def create_snapshot(question, source, *, development=False):
    if not question.get('reviewer_approved') and not development:
        raise ValueError('Have the reviewer approve this question first, or label this as a development snapshot.')
    if question.get('initial_feedback') or question.get('previously_seen_case_ids'):
        raise ValueError('This first-round comparison requires empty feedback and previous-case history.')
    candidates = source.search(question['search_query'], court=question['court'],
        date_from=question['date_from'], date_to=question['date_to'], limit=20,
        excluded_ids=set())
    return {
        'schema_version': 1,
        'question_id': question['id'], 'question': question['question'], 'facts': question['facts'],
        'research_position': question['research_position'], 'court': question['court'],
        'date_from': question['date_from'], 'date_to': question['date_to'],
        'query': question['search_query'], 'captured_at': datetime.now(timezone.utc).isoformat(),
        'source_mode': 'courtlistener',
        'evidence_kind': 'real_source_snapshot',
        'evaluation_status': 'development_only' if development else 'awaiting_reviewer_assessment',
        'reviewer_approved_question': bool(question.get('reviewer_approved')),
        'ranking_description': 'CourtListener score order, with adapter availability/history ordering; identical frozen order for both conditions.',
        'candidates': copy.deepcopy(candidates), 'feedback': {}, 'previously_seen_case_ids': [],
        'capture_metrics': copy.deepcopy(source.metrics),
        'discovery': copy.deepcopy(source.last_search),
        'candidate_count': len(candidates),
        'full_twenty_available': len(candidates) >= 20,
        'opinion_enrichment': [],
    }


def enrich_snapshot(snapshot, source, case_ids):
    if not 1 <= len(case_ids) <= 3 or len(set(case_ids)) != len(case_ids):
        raise ValueError('Select one to three distinct case IDs per enrichment call.')
    result = copy.deepcopy(snapshot)
    by_id = {case['id']: case for case in result['candidates']}
    if any(case_id not in by_id for case_id in case_ids):
        raise ValueError('Every selected case must already be in the frozen candidate list.')
    from legal_research.courtlistener import SourceError
    for case_id in case_ids:
        try:
            case = source.get_case(case_id)
            if case is None:
                raise ValueError('Case metadata is absent from this source cache; use the original shared cache.')
            original = by_id[case_id]
            if any(case.get(key) != original.get(key) for key in ('id', 'cluster_id', 'court', 'decision_date')):
                raise ValueError('The cached case identity differs from the frozen metadata.')
            if not case.get('canonical_text'):
                raise ValueError('No canonical opinion text was returned.')
            by_id[case_id]['opinion'] = {
                'opinion_id': case['opinion_id'], 'cluster_id': case['cluster_id'], 'text': case['canonical_text'],
                'source_url': case['source_url'], 'text_sha256': case['text_sha256'],
                'opinion_scope': case['opinion_scope'],
            }
            result['opinion_enrichment'].append({'case_id': case_id, 'status': 'available'})
        except SourceError as error:
            result['opinion_enrichment'].append({'case_id': case_id, 'status': 'unavailable',
                'category': error.category, 'message': error.message})
    result['last_enrichment_metrics'] = copy.deepcopy(source.metrics)
    return result


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation preserves the frozen input and prevents accidental overwrites.
    with path.open('x', encoding='utf-8') as stream:
        json.dump(data, stream, indent=2, ensure_ascii=False)
        stream.write('\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--question-id')
    mode.add_argument('--enrich', type=Path, help='Existing frozen snapshot; candidate order stays unchanged')
    parser.add_argument('--questions', type=Path, default=ROOT/'examples/reviewer_evaluation/questions.json')
    parser.add_argument('--read-case', action='append', default=[])
    parser.add_argument('--output', type=Path, required=True, help='New ignored local JSON output path')
    parser.add_argument('--cache', type=Path, default=ROOT/'data/courtlistener-cache.sqlite3')
    parser.add_argument('--allow-source-requests', action='store_true')
    parser.add_argument('--development-snapshot', action='store_true')
    args = parser.parse_args()
    if not args.allow_source_requests:
        parser.error('Add --allow-source-requests to send the synthetic query or selected case requests to CourtListener.')
    if args.output.exists():
        parser.error('Output exists. Choose a new filename to preserve the frozen input.')
    if args.enrich:
        if args.development_snapshot:
            parser.error('--development-snapshot applies only to a new metadata capture.')
        snapshot = json.loads(args.enrich.read_text())
        ids = args.read_case
        if not 1 <= len(ids) <= 3 or len(set(ids)) != len(ids):
            parser.error('Enrichment requires one to three distinct --read-case IDs.')
        if not set(ids).issubset({c['id'] for c in snapshot['candidates']}):
            parser.error('An ID was not present in the frozen snapshot.')
    else:
        if args.read_case:
            parser.error('First capture metadata; add selected opinions separately using --enrich.')
        questions = json.loads(args.questions.read_text())['questions']
        question = next((q for q in questions if q['id'] == args.question_id), None)
        if question is None:
            parser.error('Unknown question ID.')
        if not question.get('reviewer_approved') and not args.development_snapshot:
            parser.error('Question approval is pending. Use --development-snapshot only for a labeled preparation run.')
    from legal_research.config import load_local_configuration
    from legal_research.courtlistener import CourtListenerSource, SourceError
    configuration = load_local_configuration(ROOT/'.env.local', os.environ)
    token = configuration.get('COURTLISTENER_API_TOKEN', '')
    if not token:
        parser.error('CourtListener access is not configured locally.')
    source = CourtListenerSource(args.cache, token, request_budget=3 if args.enrich else 1)
    try:
        if args.enrich:
            result = enrich_snapshot(snapshot, source, args.read_case)
        else:
            result = create_snapshot(question, source, development=args.development_snapshot)
        write_new(args.output, result)
        print(json.dumps({'output': str(args.output.resolve()), 'candidates': len(result['candidates']),
            'opinion_snapshots': sum(bool(c.get('opinion')) for c in result['candidates']),
            'source_requests': source.metrics['api_requests'], 'cache_hits': source.metrics['cache_hits'],
            'status': result['evaluation_status']}, indent=2))
        return 0
    except SourceError as error:
        print(json.dumps({'status': 'source_failure', 'category': error.category,
            'message': error.message, 'retry_after': error.retry_after}), file=sys.stderr)
        return 2
    except (OSError, ValueError):
        print('Snapshot preparation failed; input files were preserved. Check paths and source identities.', file=sys.stderr)
        return 2
    finally:
        source.close()


if __name__ == '__main__':
    raise SystemExit(main())
