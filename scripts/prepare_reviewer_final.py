#!/usr/bin/env python3
"""Combine fixed discovery ratings, actual agent audits, and reference clarifications.

Offline packaging only. Inputs are immutable reading bundles and actual recorded
agent rounds; no credentials, retrieval, model calls, or legal judgments occur.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

from legal_research.evaluation import build_packet


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def identifier(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', value):
        raise ValueError('Unsafe reviewer, question, case, or run identifier')
    return value


def safe_name(name: str) -> str:
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or '\\' in name or any(p.startswith('.') for p in path.parts):
        raise ValueError('Bundle filenames must be safe relative paths')
    if path.suffix.lower() not in {'.txt', '.json', '.html', '.csv', '.pdf', '.png', '.jpg', '.jpeg', '.webp'}:
        raise ValueError('Unexpected bundle file type')
    return name


def json_bytes(value: dict) -> bytes:
    return (json.dumps(value, ensure_ascii=False, indent=2)+'\n').encode()


def text_page(title: str, text: str) -> bytes:
    """A read-only, offline HTML alternative; untrusted source strings are escaped."""
    return (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
            f'<title>{html.escape(title)}</title><style>body{{max-width:960px;margin:40px auto;padding:0 24px;'
            'font:17px/1.55 system-ui;background:#f6f5f0;color:#203344}pre{white-space:pre-wrap;overflow-wrap:anywhere;'
            'font:15px/1.6 ui-monospace,monospace}a{color:#28564d}</style>'
            f'<h1>{html.escape(title)}</h1><p><a href="../index.html">Return to package index</a>. '
            'Enter responses in REVIEW_RESPONSE.txt; this page does not save ratings.</p>'
            f'<pre>{html.escape(text)}</pre></html>').encode()


def opinion_file(case: dict) -> bytes:
    opinion = case['opinion']
    lines = ['CASEWORK - POST-DISCOVERY AUDIT SOURCE', case['case_name'],
             'Case record: '+case['id'], 'Citation: '+(case['citation'] or 'Unavailable'),
             f"Court: {case['court']} | Date: {case['decision_date']}",
             f"Opinion ID: {opinion['opinion_id']}", 'Opinion scope: '+opinion['scope'],
             'Source: '+opinion['source_url'], 'Canonical text SHA-256: '+opinion['text_sha256'], '',
             'Open only after freezing Part A. Extra reading here is assessed_after_budget=true',
             'and cannot increase the fixed-budget discovery count. Check passage attribution.', '',
             'BEGIN CAPTURED OPINION TEXT', '']
    return ('\n'.join(lines)+opinion['text']+'\n\nEND CAPTURED OPINION TEXT\n').encode()


def load_reading_bundles(root: Path) -> tuple[dict[str, dict[str, bytes]], dict]:
    manifest = json.loads((root/'reading_manifest.json').read_text())
    bundles = {}
    for entry in manifest['reviewers']:
        reviewer = identifier(entry['reviewer_id'])
        if reviewer in bundles:
            raise ValueError('Duplicate reviewer in reading manifest')
        files = {}
        for name, expected_hash in entry['files'].items():
            safe_name(name)
            path = root/reviewer/name
            if path.is_symlink():
                raise ValueError('Reading inputs cannot be symlinks')
            body = path.read_bytes()
            if digest(body) != expected_hash:
                raise ValueError('Reading input differs from its recorded manifest')
            files[name] = body
        bundles[reviewer] = files
    return bundles, manifest


def validate_agent_input(snapshot: dict, reading_packets: list[dict]) -> dict:
    """Bind actual outputs to the original task and validate every cited source."""
    packet = build_packet(snapshot)
    rounds, provenance = snapshot.get('agent_rounds', {}), snapshot.get('agent_run_provenance', {})
    if set(rounds) != {'5', '20'} or set(provenance) != {'5', '20'}:
        raise ValueError('Both actual agent runs and their provenance are required')
    run_ids = set()
    for condition in ('5', '20'):
        run = provenance[condition]
        rid = identifier(run.get('run_id'))
        if rid in run_ids:
            raise ValueError('Each condition needs a distinct run ID')
        run_ids.add(rid)
        if not isinstance(run.get('model'), str) or not run['model'].strip():
            raise ValueError('Record the actual model for every run')
        if run.get('candidate_ids') != packet['conditions'][condition]:
            raise ValueError('Run provenance does not match the exact frozen candidate pool')
        if rounds[condition].get('results') and run.get('exact_text_verified') is not True:
            raise ValueError('Actual output passages must have a recorded exact-text check')
        if not str(rounds[condition].get('status', '')).strip():
            raise ValueError('Record the actual run status, including failures')
    for original in reading_packets:
        rebuilt = build_packet(snapshot, first_condition=original['condition_order'][0])
        if rebuilt['packet_id'] != original['packet_id']:
            raise ValueError('Agent evaluation changed the frozen discovery task')
    return packet


def _audit_material(snapshot: dict, packet: dict, condition_order: list[int]) -> tuple[str, list[str], dict[str, bytes], dict]:
    qid = identifier(packet['task']['question_id'])
    task = packet['task']
    text = [f'QUESTION: {qid}', task['question'], '', 'FACTS', task['facts'], '',
            'POSITION TO INVESTIGATE', task['research_position'], '',
            'This is a recorded controlled agent run, not a fresh live search. Candidate lists were frozen.',
            'Model interpretations below are the outputs to assess, not a supplied legal answer key.', '']
    response = [f'PART B - {qid}', 'Actual audit order used: ____________________', '']
    files, runs = {}, []
    cases = {case['id']: case for case in packet['candidates']}
    for limit in condition_order:
        condition = str(limit)
        raw = snapshot['agent_rounds'][condition]
        output = packet['agent_outputs'][condition]
        provenance = snapshot['agent_run_provenance'][condition]
        run_id = identifier(provenance['run_id'])
        text += [f'{limit}-CANDIDATE RUN: {run_id}', 'Model: '+provenance['model'],
                 'Actual status: '+output['status'], 'Stop reason: '+str(raw.get('stop_reason') or 'None recorded'),
                 'Agent read IDs: '+(', '.join(output['read_case_ids']) or 'None'),
                 'Actual metrics: '+json.dumps(raw.get('metrics', {}), ensure_ascii=False, sort_keys=True), '']
        response += [f'RUN {run_id} | {limit} candidates | recorded status: {output["status"]}',
                     'Materials viewed / incomplete / unable to assess and reason: ____________________', '']
        report = {'run_id': run_id, 'candidate_limit': limit, 'status': output['status'],
                  'result_count': len(output['results']), 'read_case_ids': output['read_case_ids'],
                  'audit_items': []}
        if not output['results']:
            text += ['NO CASE EXPLANATIONS WERE RETURNED. Do not invent explanations or replace the run.', '']
            response += ['No explanations returned; support assessment: NOT ASSESSED.',
                         'What does this missing output prevent you from judging? ____________________', '']
        for number, result in enumerate(output['results'], 1):
            cid = identifier(result['id'])
            item = f'{run_id}__{cid}'
            case = cases[cid]
            opinion_path = f'part_b/opinions/{qid}/{cid}.txt'
            files[opinion_path] = opinion_file(case)
            text += [f'ITEM {item}', f'{number}. {case["case_name"]}',
                     'Citation: '+(case['citation'] or 'Unavailable'),
                     'Source: '+case['source_url'], 'Full context: '+opinion_path,
                     'Explanation SHA-256: '+result['explanation_sha256'], '',
                     'ACTUAL CASEWORK EXPLANATION (unchanged)', result['explanation'], '']
            response += [f'ITEM {item}: {case["case_name"]}',
                         'Audit reading is after the discovery budget: assessed_after_budget=true.',
                         'Read already in Part A? (yes / no / partly): ____________________',
                         'Relevant to the question? (relevant / not relevant / uncertain / not assessed): ____________________',
                         'Relation to position (supporting / contrary / mixed / neutral / uncertain / not assessed): ____________________',
                         'Looks similar but materially different? (yes / no / uncertain): ____________________',
                         'Overall explanation support (supported / partly supported / unsupported / uncertain / not assessed): ____________________',
                         'Material factual or legal distinction / misleading claim / suggested correction:',
                         '________________________________________________________________________']
            passage_ids = []
            for index, passage in enumerate(result['passages'], 1):
                passage_id = f'{item}__p{index}'
                passage_ids.append(passage_id)
                text += [f'CITED PASSAGE {passage_id}', 'Locator: '+passage['locator_label'],
                         f'Opinion ID: {passage["opinion_id"]}', passage['text'], '']
                response += [f'Passage {passage_id}',
                             'Supports the explanation? (supported / partly / unsupported / uncertain / not assessed): ____________________',
                             'Attribution (court reasoning/holding / separate opinion / party argument / uncertain): ____________________',
                             'Source match/locator problem, missing context, and reason: ____________________']
            response += ['Full context consulted (file, page/paragraph or opening words): ____________________',
                         'Reading/judgment minutes, excluding waiting: ____________________', '']
            report['audit_items'].append({'item_id': item, 'case_id': cid,
                                          'explanation_sha256': result['explanation_sha256'],
                                          'passage_ids': passage_ids})
        response += ['Run-level concerns (including missing contrary authority or unsupported certainty):',
                     '________________________________________________________________________', '']
        runs.append(report)
    response += ['Which version was more useful on this question, or tie/inconclusive? Why?',
                 '________________________________________________________________________',
                 'Does a difference reflect pool coverage, case choice, or explanation quality? Identify evidence:',
                 '________________________________________________________________________', '']
    return '\n'.join(text)+'\n', response, files, {'question_id': qid, 'runs': runs}


def _part_a_response(raw: bytes) -> str:
    text = raw.decode()
    text = text.replace('RETURN: Save and return this completed reading_and_ratings.txt file to Yinuo.',
                        'RETURN: Complete this Part A in REVIEW_RESPONSE.txt, then save/freeze it before Part B.')
    text = text.replace('Optional HTML: instructions and frozen comparison pages are in index.html.',
                        'Optional HTML: the original discovery pages remain in part_a/index.html.')
    text = text.replace('Read: opinions/', 'Read: part_a/opinions/')
    text = text.replace('The packet\nhas no model explanations;', 'Part A\nhas no model explanations;')
    text = text.replace('A later paired-agent\nexplanation audit is separate.',
                        'The paired-agent\nexplanation audit is in Part B of this same final package, after you freeze Part A.')
    text = text.replace('Explanation support: NOT ASSESSED - no paired model explanation supplied.',
                        'Explanation support: NOT ASSESSED in Part A; actual explanations are assessed later in Part B.')
    return text


def build_final_bundles(reading: dict[str, dict[str, bytes]], reading_manifest: dict,
                        agent_snapshots: dict[str, dict], references: str, reference_checks: dict,
                        support_files: dict[str, bytes] | None = None) -> tuple[dict, dict]:
    if not references.strip() or not reference_checks.get('checks'):
        raise ValueError('Include the final reference-check material and response items')
    manifests = {r['reviewer_id']: r for r in reading_manifest['reviewers']}
    if set(reading) != set(manifests):
        raise ValueError('Reading reviewer set differs from its manifest')
    bundles, reports, all_run_ids = {}, [], set()
    validated = {}
    # Validate all input packets before generating any reviewer-facing output.
    for reviewer, original in reading.items():
        identifier(reviewer)
        expected = manifests[reviewer]['files']
        if set(original) != set(expected) or any(digest(body) != expected[n] for n, body in original.items()):
            raise ValueError('Reading artifacts were changed after their recorded preparation')
        if 'reading_and_ratings.txt' not in original:
            raise ValueError('Missing original reading form')
        packets = [json.loads(body) for name, body in original.items() if name.endswith('/packet.json')]
        if not packets:
            raise ValueError('No original discovery packets supplied')
        for packet in packets:
            qid = packet['task']['question_id']
            if qid not in agent_snapshots:
                raise ValueError('Every discovery question needs both recorded agent runs')
            validate_agent_input(agent_snapshots[qid], [packet])
            validated[qid] = build_packet(agent_snapshots[qid])
    for qid, snapshot in agent_snapshots.items():
        if qid not in validated:
            raise ValueError('Unexpected agent question outside the fixed reviewer task')
        for run in snapshot['agent_run_provenance'].values():
            if run['run_id'] in all_run_ids:
                raise ValueError('Run IDs must be unique across questions')
            all_run_ids.add(run['run_id'])
    for reviewer, original in reading.items():
        files = {'part_a/'+safe_name(name): body for name, body in original.items()}
        response = [f'CASEWORK - {reviewer.upper()} - FINAL REVIEW RESPONSE', '',
                    'One return file for the remaining review. Complete Parts A, B, then C in that order.',
                    'Work independently. Blank fields are intentional; uncertainty and incomplete work are valid answers.',
                    'Reviewer ID: '+reviewer, 'Date(s) completed: ____________________',
                    'Prior exposure since your selections (including earlier reading/other tools): ____________________', '',
                    'PART A - FIXED-CHOICE READING AND RATINGS',
                    'Do not open part_b or part_c yet. Keep every earlier case selection fixed.',
                    'Use this form or the preserved Part A HTML, not duplicate attempts in both formats.',
                    'If using HTML, attach its three actual exports and mark Part A below as completed in HTML.',
                    'Part A format used / attached export filenames: ____________________', '',
                    _part_a_response(original['reading_and_ratings.txt']), '',
                    'END OF PART A - SAVE BEFORE CONTINUING',
                    'I saved/froze all Part A judgments before viewing agent explanations or reference materials:',
                    'Confirmation and date/time (or explain deviation): ____________________',
                    'Any early exposure, changed choices, additional reading, or missing sections: ____________________', '',
                    'PART B - ACTUAL CASEWORK EXPLANATION AUDIT',
                    'Now open part_b/agent_audit.txt (or .html). Review both versions for each question.',
                    'Do not revise Part A. Additional readings are assessed_after_budget=true and never count as discoveries.',
                    'Exact text matching is an engineering check; assess whether the passage supports the interpretation.', '']
        audit_text = ['CASEWORK - ACTUAL AGENT OUTPUT AUDIT', '',
                      'AFTER PART A ONLY. Preserve the fixed discovery judgments before opening this material.',
                      'Record all answers in REVIEW_RESPONSE.txt. No legal assessment is prefilled.', '',
                      'The five- and twenty-candidate runs use the same frozen query/pool and at most three',
                      'distinct opinion reads each. This is a controlled replay, not a live search coverage test.', '']
        questions = []
        packets = [json.loads(body) for name, body in original.items() if name.endswith('/packet.json')]
        for packet in packets:
            qid = packet['task']['question_id']
            material, blanks, opinion_files, report = _audit_material(agent_snapshots[qid], validated[qid],
                                                                      packet['condition_order'])
            audit_text.append(material)
            response.extend(blanks)
            files.update(opinion_files)
            # Only the validated actual outputs and provenance, not transcripts or local paths.
            public_record = {'task': validated[qid]['task'], 'agent_outputs': validated[qid]['agent_outputs'],
                             'run_provenance': copy.deepcopy(agent_snapshots[qid]['agent_run_provenance'])}
            files[f'part_b/records/{qid}.json'] = json_bytes(public_record)
            questions.append(report)
        material = '\n'.join(audit_text)+'\n'
        files['part_b/agent_audit.txt'] = material.encode()
        files['part_b/agent_audit.html'] = text_page('Casework actual explanation audit', material)
        files['part_c/REFERENCE_CHECK.txt'] = references.encode()
        files['part_c/REFERENCE_CHECK.html'] = text_page('Casework final reference checks', references)
        files['part_c/reference_checks.json'] = json_bytes(reference_checks)
        for name, body in (support_files or {}).items():
            safe_name(name)
            if not name.startswith('part_c/') or name in files:
                raise ValueError('Supporting files belong only in part_c and cannot replace generated files')
            files[name] = body
        response += ['', 'PART C - FINAL REFERENCE CLARIFICATIONS',
                     'Open part_c/REFERENCE_CHECK.txt only now. Keep Parts A and B unchanged.',
                     'These are brief clarification checks, not a new case-selection exercise or a consensus answer key.',
                     'Use keep/revise/uncertain/unable to assess as appropriate. Additional source reading is',
                     'assessed_after_budget=true and cannot increase Part A discovery counts.', '']
        seen_checks = set()
        for check in reference_checks['checks']:
            check_id = identifier(check['id'])
            if check_id in seen_checks:
                raise ValueError('Duplicate reference clarification ID')
            seen_checks.add(check_id)
            response += [f"CHECK {check_id}: {check['title']}",
                         'Read the corresponding prompt and supplied sources in part_c/REFERENCE_CHECK.txt.']
            for field in check.get('response_fields', ['Decision and reason', 'Source identity and locator']):
                if isinstance(field, dict):
                    if field.get('value', '') not in ('', None):
                        raise ValueError('Reference judgments must remain blank')
                    field = field.get('label')
                if not isinstance(field, str) or not field.strip():
                    raise ValueError('Reference response fields must be nonempty labels')
                response += [field+': ____________________']
            response.append('')
        response += ['Additional reference corrections or unresolved issues (optional): ____________________',
                     'Post-budget reference reading/judgment minutes: ____________________', '',
                     'INTERFACE FEEDBACK ALREADY RECEIVED',
                     'Yinuo recorded that both reviewers like the core components and recommend less unnecessary',
                     'text and more obvious key functions. No repeat interface walkthrough is requested.', '',
                     'FINAL COMPLETION CHECK',
                     'Parts completed (A/B/C) and anything intentionally left unassessed: ____________________',
                     'Other comments (optional): ____________________',
                     'May Yinuo quote your feedback anonymously in the project report? (yes / no / restrictions): ____________________',
                     'Return this edited REVIEW_RESPONSE.txt. If Part A used HTML, attach only those actual review exports.',
                     'Keep your copy; opinion files, source data, and this complete ZIP do not need to be returned.',
                     'This is the final planned review package. A short clarification may be needed if a response is ambiguous.', '']
        files['REVIEW_RESPONSE.txt'] = ('\n'.join(response)+'\n').encode()
        files['START_HERE.txt'] = (f'CASEWORK - FINAL REVIEW PACKAGE - {reviewer}\n\n'
            'Unzip the whole folder and start with REVIEW_RESPONSE.txt. This single response file covers the remaining review. '
            'Use a plain-text editor; no API account or installation is needed for any part of this package.\n\n'
            '1. Part A: read only your fixed chosen opinions in part_a/opinions and fill the unchanged discovery questions. '
            'The original HTML workflow remains in part_a/index.html. If you already started those ratings, transfer or attach '
            'that work; do not restart or replace choices. Save/freeze Part A before going further.\n'
            '2. Part B: open part_b/agent_audit.txt or .html and assess the actual recorded Casework explanations. '
            'Full source context is in part_b/opinions. Extra reading here does not count toward Part A discoveries.\n'
            '3. Part C: open part_c/REFERENCE_CHECK.txt last and respond to the short reference clarifications. '
            'These are reviewer-supplied suggestions, not a definitive legal answer key. No new case selections are required.\n\n'
            'Both reviewers already supplied interface feedback: keep the core components, reduce unnecessary text, '
            'and make key functions more obvious. No repeat interface walkthrough is requested.\n\n'
            'Return REVIEW_RESPONSE.txt, plus actual Part A JSON exports only if you used that HTML option. '
            'Do not send API keys, private client facts, or your browser profile. Keep your copy.\n\n'
            'All blank answers are for you to complete; incomplete/uncertain is acceptable. Work independently. '
            'Do not count text and HTML as separate attempts. Original earlier packets remain preserved. '
            'Phase order is a review instruction, not a technical access restriction.\n').encode()
        files['index.html'] = _index(reviewer)
        bundles[reviewer] = files
        reports.append({'reviewer_id': reviewer, 'question_audits': questions,
                        'part_a_preserved_hashes': {name: digest(body) for name, body in original.items()},
                        'ratings_prefilled': False, 'reviewer_assessment_completed': False,
                        'files': {name: digest(body) for name, body in files.items()}})
    return bundles, {'schema_version': 1, 'phase': 'combined_final_review_prepared',
                     'source_requests': 0, 'model_calls': 0,
                     'reviewer_assessment_completed': False, 'reviewers': reports}


def _index(reviewer: str) -> bytes:
    return (f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        f'<title>Casework — {html.escape(reviewer)} final review</title><style>body{{max-width:880px;margin:48px auto;'
        'padding:0 24px;font:17px/1.6 system-ui;background:#f6f5f0;color:#203344}section{background:white;'
        'border:1px solid #d9ddd9;border-radius:12px;padding:20px;margin:20px 0}a{color:#28564d}.note{color:#5d6871}</style>'
        f'<h1>Casework — {html.escape(reviewer)} final review</h1>'
        '<p>Use one <a href="REVIEW_RESPONSE.txt">plain-text response file</a> for all remaining feedback. '
        '<a href="START_HERE.txt">Read the instructions</a>. Complete the parts in order.</p>'
        '<section><h2>A · Independent reading</h2><p>Keep your fixed choices. Fill Part A of the response file; '
        'the <a href="part_a/index.html">original HTML option</a> is retained. Save/freeze all Part A judgments '
        'before inspecting explanations or reference material.</p></section>'
        '<section><h2>B · Actual explanations</h2><p>After Part A, inspect the '
        '<a href="part_b/agent_audit.html">recorded explanations and cited passages</a> '
        '(<a href="part_b/agent_audit.txt">plain text</a>). Record judgments in Part B of your response. '
        'Additional reading does not increase discovery counts.</p></section>'
        '<section><h2>C · Final reference clarifications</h2><p>Last, review the '
        '<a href="part_c/REFERENCE_CHECK.html">brief reference checks</a> '
        '(<a href="part_c/REFERENCE_CHECK.txt">plain text</a>). Keep your earlier independent judgments unchanged.</p></section>'
        '<p>Interface feedback is already recorded. No repeat application walkthrough is requested.</p>'
        '<p class="note">These are review instructions, not access controls. Pages are read-only except the preserved '
        'Part A reviewer interface. Return REVIEW_RESPONSE.txt and any actual Part A HTML exports.</p></html>').encode()


def write_bundles(bundles: dict, report: dict, output: Path) -> None:
    # The final parent can already contain agent-runs; reviewer outputs must be new.
    output.mkdir(parents=True, exist_ok=True)
    targets = [output/'final_manifest.json']
    for reviewer in bundles:
        identifier(reviewer)
        targets.extend((output/reviewer, output/f'Casework_{reviewer}_final.zip'))
    if any(path.exists() for path in targets):
        raise FileExistsError('A final reviewer output already exists; choose a new output directory')
    for reviewer, files in bundles.items():
        for name, body in files.items():
            path = output/reviewer/safe_name(name)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
        archive = output/f'Casework_{reviewer}_final.zip'
        with zipfile.ZipFile(archive, 'x', zipfile.ZIP_DEFLATED) as z:
            for name, body in files.items():
                z.writestr(reviewer+'/'+name, body)
        entry = next(r for r in report['reviewers'] if r['reviewer_id'] == reviewer)
        entry.update(archive=archive.name, archive_sha256=digest(archive.read_bytes()))
    (output/'final_manifest.json').write_bytes(json_bytes(report))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reading-dir', type=Path, required=True)
    parser.add_argument('--agent-dir', type=Path, required=True)
    parser.add_argument('--references', type=Path, required=True)
    parser.add_argument('--reference-checks', type=Path, required=True)
    parser.add_argument('--support-dir', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    reading, manifest = load_reading_bundles(args.reading_dir)
    qids = {q['question_id'] for reviewer in manifest['reviewers'] for q in reviewer['questions']}
    snapshots = {qid: json.loads((args.agent_dir/(identifier(qid)+'.json')).read_text()) for qid in qids}
    support = {}
    if args.support_dir:
        for path in args.support_dir.rglob('*'):
            if path.is_symlink():
                raise ValueError('Supporting files cannot be symlinks')
            if path.is_file():
                name = path.relative_to(args.support_dir).as_posix()
                if name in {'REFERENCE_CHECK.txt', 'reference_checks.json'}:
                    continue
                support['part_c/'+name] = path.read_bytes()
    bundles, report = build_final_bundles(reading, manifest, snapshots, args.references.read_text(),
                                          json.loads(args.reference_checks.read_text()), support)
    report['input_files'] = {str(path): digest(path.read_bytes()) for path in
                            [args.reading_dir/'reading_manifest.json', args.references, args.reference_checks,
                             *[args.agent_dir/(qid+'.json') for qid in sorted(qids)]]}
    write_bundles(bundles, report, args.output)
    print(f'Prepared {len(bundles)} final reviewer packages; no source or model calls were made by this builder.')


if __name__ == '__main__':
    main()
