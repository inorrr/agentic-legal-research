#!/usr/bin/env python3
"""Build reading/rating bundles from fixed selections and captured opinions.

Offline only: no credentials, network requests, inferred ratings, or replacement
selections. Original selection packets and source snapshots are never modified.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import html
import json
from pathlib import Path
import re
import textwrap
import zipfile

from legal_research.evaluation import build_packet, render_review_html

ROOT = Path(__file__).resolve().parents[1]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def slug(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', value):
        raise ValueError('Reviewer and question identifiers must be safe filename components')
    return value


def wrapped(value: str) -> str:
    return textwrap.fill(value, 96, break_long_words=False, break_on_hyphens=False)


def selection_seed(packet: dict, records: list[dict], reviewer: str) -> dict:
    """Transcribe choices, explicitly leaving reading and judgments unobserved."""
    return {
        'schema_version': 1,
        'kind': 'facilitator_transcribed_text_selections',
        'reviewer_id': reviewer,
        'packet_id': packet['packet_id'],
        'question_id': packet['task']['question_id'],
        'evidence_kind': packet['evidence_kind'],
        'evaluation_status': packet['evaluation_status'],
        'condition_order': packet['condition_order'],
        'source_snapshot_hash': packet['source_snapshot_hash'],
        'provenance': {
            'response_format': 'plain_text',
            'is_browser_export': False,
            'reading_not_yet_observed': True,
            'records': [{key: r.get(key) for key in (
                'candidate_limit', 'written_ranks', 'checked_ranks', 'checkbox_match',
                'checkbox_mismatch_note', 'selection_basis', 'source_file', 'source_sha256',
                'planned_condition_order', 'submitted_condition_order',
                'actual_selection_order_status', 'selection_minutes_self_reported')}
                for r in records],
        },
        'conditions': {str(r['candidate_limit']): {
            'chosen': list(r['selected_case_ids']), 'opened': [], 'ratings': {},
            'started_at': None, 'finished_at': None, 'observations': '',
        } for r in records},
    }


def _validated_records(records: list[dict], packet: dict) -> list[dict]:
    if len(records) != 2 or sorted(r['candidate_limit'] for r in records) != [5, 20]:
        raise ValueError('Each reviewer/question needs exactly one record per condition')
    for record in records:
        limit = record['candidate_limit']
        if type(limit) is not int or record['packet_id'] != packet['packet_id']:
            raise ValueError('Selection belongs to a different frozen task')
        chosen, ranks = record['selected_case_ids'], record['written_ranks']
        if (not isinstance(chosen, list) or len(chosen) > 3 or len(set(chosen)) != len(chosen)
                or not isinstance(ranks, list) or len(ranks) != len(chosen)
                or any(type(rank) is not int or not 1 <= rank <= limit for rank in ranks)
                or chosen != [packet['conditions'][str(limit)][rank-1] for rank in ranks]):
            raise ValueError('Fixed selections must match supplied ranks and the three-case allowance')
    return sorted(records, key=lambda r: packet['condition_order'].index(r['candidate_limit']))


def _missing_reason(snapshot: dict, case_id: str) -> str:
    events = [e for e in snapshot.get('opinion_enrichment', []) if e.get('case_id') == case_id]
    if events and events[-1].get('status') == 'unavailable':
        event = events[-1]
        return f"{event.get('category', 'unavailable')}: {event.get('message', 'Text not supplied')}"
    return 'No captured opinion text supplied; this is not proof that the opinion does not exist.'


def _opinion_file(case: dict) -> str:
    opinion = case['opinion']
    header = [
        'CASEWORK - CAPTURED OPINION', case['case_name'],
        'Case record ID: '+case['id'], 'Citation: '+(case['citation'] or 'Unavailable'),
        'Court: '+case['court'], 'Decision date: '+case['decision_date'],
        f"Opinion ID: {opinion['opinion_id']}", 'Opinion scope: '+opinion['scope'],
        'Original source: '+opinion['source_url'],
        'Canonical source-text SHA-256: '+opinion['text_sha256'], '',
        'The complete captured canonical text follows unchanged. Its formatting is an',
        'application source snapshot, not official page numbering. Use an actual source',
        'page/paragraph if shown, or a short exact quote and paragraph beginning as a locator.',
        'Check whose reasoning appears in the text; a separate opinion or party argument',
        'is not automatically the court\'s holding. No legal assessment is prefilled.', '',
        'BEGIN CAPTURED OPINION TEXT', '',
    ]
    return '\n'.join(header) + opinion['text'] + '\n\nEND CAPTURED OPINION TEXT\n'


def build_bundles(selections: dict, snapshots: dict[str, dict], original_manifest: dict,
                  template: str) -> tuple[dict[str, dict[str, bytes]], dict]:
    """Validate everything in memory before the CLI writes any new artifact."""
    records = selections.get('records')
    if not isinstance(records, list) or not records:
        raise ValueError('Provide normalized selection records')
    groups: dict[str, dict[str, list[dict]]] = {}
    for record in records:
        reviewer, qid = slug(record['reviewer_id']), slug(record['question_id'])
        groups.setdefault(reviewer, {}).setdefault(qid, []).append(record)
    original = {(e['reviewer_id'], e['question_id']): e for e in original_manifest['packets']}
    bundles, reviewer_reports = {}, []
    for reviewer, questions in groups.items():
        files: dict[str, bytes] = {}
        lines = [f'CASEWORK - {reviewer.upper()} - READING AND RATINGS', '',
                 'Stage 2: read only your fixed selections and record your own judgments.',
                 'Response format: plain text', 'Reviewer ID: '+reviewer,
                 'Date completed: ____________________', '',
                 wrapped('The selections below were transcribed from your submitted text packet. They are not new choices. '
                         'Read the selected opinion files for each list only; do not replace a selection or read an extra '
                         'case to improve the result. Reopening the same selected opinion is allowed.'), '',
                 wrapped('Work independently. For a case appearing in both lists, use the same supplied opinion and '
                         'record the judgment under each list. Note prior reading and exclude waiting from reading time. '
                         'No openings, ratings, or reading times have been inferred from your selections.'), '',
                 wrapped('If text is unavailable, record that limitation and leave legal judgments unassessed. '
                         'The packet has no model explanations; explanation support remains NOT ASSESSED. '
                         'A later paired-agent explanation audit is separate.'), '',
                 'RETURN: Save and return this completed reading_and_ratings.txt file to Yinuo.',
                 'Keep your copy. You do not need to return the opinion files.', '',
                 'Optional HTML: instructions and frozen comparison pages are in index.html.',
                 'Use one rating format per question; record any switch or earlier reading.', '']
        pages, report_questions, unique_available, unique_selected = [], [], set(), set()
        ordered = sorted(questions.items(), key=lambda item: item[1][0]['question_number'])
        for qid, raw_records in ordered:
            if qid not in snapshots or (reviewer, qid) not in original:
                raise ValueError('Missing captured snapshot or original packet manifest entry')
            snapshot = copy.deepcopy(snapshots[qid])
            if snapshot.get('question_id') != qid:
                raise ValueError('Snapshot question does not match selections')
            selected = {cid for r in raw_records for cid in r['selected_case_ids']}
            # Discovery packets exclude agent interpretations and other reviewers' text.
            snapshot.pop('agent_rounds', None)
            for candidate in snapshot['candidates']:
                if candidate['id'] not in selected:
                    candidate.pop('opinion', None)
            expected = original[(reviewer, qid)]
            packet = build_packet(snapshot, first_condition=expected['first_condition'])
            if packet['packet_id'] != expected['packet_id']:
                raise ValueError('Hydration changed the original frozen candidate task')
            question_records = _validated_records(raw_records, packet)
            seed = selection_seed(packet, question_records, reviewer)
            prefix = f'questions/{qid}/'
            files[prefix+'packet.json'] = (json.dumps(packet, ensure_ascii=False, indent=2)+'\n').encode()
            files[prefix+'selection_import.json'] = (json.dumps(seed, ensure_ascii=False, indent=2)+'\n').encode()
            files[prefix+'review.html'] = render_review_html(packet, template).encode()
            pages.append((qid, packet['task']['question']))
            cases = {c['id']: c for c in packet['candidates']}
            available, missing = [], []
            for case_id in sorted(selected):
                slug(case_id)
                case = cases[case_id]
                unique_selected.add(case_id)
                if case.get('opinion'):
                    filename, content = f'opinions/{case_id}.txt', _opinion_file(case).encode()
                    if filename in files and files[filename] != content:
                        raise ValueError('Conflicting opinion snapshots for the same selected record')
                    files[filename] = content
                    available.append(case_id)
                    unique_available.add(case_id)
                else:
                    missing.append({'case_id': case_id, 'reason': _missing_reason(snapshot, case_id)})
            task, number = packet['task'], question_records[0]['question_number']
            lines += ['', f'QUESTION {number}: {qid}', 'Packet ID: '+packet['packet_id'], '',
                      'RESEARCH QUESTION', task['question'], '', 'FACTS', task['facts'], '',
                      'POSITION TO INVESTIGATE', task['research_position'], '',
                      f"Scope: {task['court']}; {task['date_from']} through {task['date_to']}",
                      'Search query: '+task['query'],
                      'Assigned list order: '+', then '.join(map(str, packet['condition_order'])),
                      'Submitted selection-file order: '+', then '.join(map(str, question_records[0]['submitted_condition_order'])),
                      'Actual reading order used for this stage: ____________________', '']
            if question_records[0]['submitted_condition_order'] != packet['condition_order']:
                lines += [wrapped('ORDER NOTE: Your selection file presents the lists in a different order from the '
                                  'assignment. Actual selection order has not been confirmed. The original packet '
                                  'identity and assigned order are retained; please record what order you actually '
                                  'used, rather than treating the assignment as observed behavior.'),
                          'Actual earlier selection order / explanation (if known): ____________________', '']
            for record in question_records:
                condition = record['candidate_limit']
                lines += [f'QUESTION {number} - {condition}-CANDIDATE VERSION',
                          'Fixed selected ranks: '+', '.join(map(str, record['written_ranks'])),
                          'Fixed selected case records: '+', '.join(record['selected_case_ids']), '']
                if not record.get('checkbox_match', True):
                    lines += [wrapped('SELECTION NOTE: Your written ranks and reasons name the cases below, '
                                      'but some corresponding boxes were left unchecked. This packet uses that '
                                      'explicit written intent and preserves the mismatch. If incorrect, tell '
                                      'Yinuo before reading; do not substitute a different case after seeing text.'),
                              'Written ranks as submitted: '+str(record['written_ranks']),
                              'Checked ranks as submitted: '+str(record['checked_ranks']),
                              'Selection clarification, if needed: ____________________', '']
                for case_id in record['selected_case_ids']:
                    case = cases[case_id]
                    lines += [f"SELECTED RANK {case['rank']}: {case['case_name']}", 'Record ID: '+case_id,
                              'Citation: '+(case['citation'] or 'Unavailable'),
                              f"Court: {case['court']} | Decision date: {case['decision_date']}"]
                    if case.get('opinion'):
                        opinion = case['opinion']
                        lines += ['Read: opinions/'+case_id+'.txt',
                                  f"Opinion ID: {opinion['opinion_id']}", 'Opinion scope: '+opinion['scope'],
                                  'Source: '+opinion['source_url']]
                    else:
                        lines += ['OPINION TEXT NOT SUPPLIED', _missing_reason(snapshot, case_id),
                                  'Keep the selection. Record the limitation; do not choose a replacement.']
                    lines += ['', 'Opened/read status (read / partly read / not read / unavailable): ____________________',
                              'Read earlier for another list or task? Describe: ____________________',
                              'Relevant to this question? (relevant / not relevant / uncertain / not assessed): ____________________',
                              'Relation to stated position (supporting / contrary / mixed / neutral / uncertain / not assessed): ____________________',
                              'Looks similar but materially different? (yes / no / uncertain / not assessed): ____________________',
                              'Reason and material factual or legal distinction:', '________________________________________________________________________',
                              '________________________________________________________________________',
                              'Passage locator (source page/paragraph if present, or paragraph beginning):',
                              '________________________________________________________________________',
                              'Short exact passage supporting your judgment:', '________________________________________________________________________',
                              '________________________________________________________________________',
                              'Passage attribution (court holding/reasoning, separate opinion, party argument, or uncertain):',
                              '________________________________________________________________________',
                              'Explanation support: NOT ASSESSED - no paired model explanation supplied.',
                              'Reading time in minutes (exclude waiting; note repeated reading): ____________________',
                              'Judgment time in minutes: ____________________', '']
                lines += ['VERSION OBSERVATIONS',
                          'Which selected cases would you keep and why? ____________________',
                          'Did a read case challenge the position? Identify it or write none/uncertain: ____________________',
                          'Missing text, duplicates, confusing interactions, or other limitations: ____________________',
                          'Additional reading outside the fixed selections (if any): ____________________',
                          'Version completed / incomplete and reason: ____________________', '',
                          'Do not count a case as discovered merely because its name appeared in the list.', '']
            report_questions.append({'question_id': qid, 'packet_id': packet['packet_id'],
                                     'condition_order': packet['condition_order'],
                                     'source_snapshot_hash': packet['source_snapshot_hash'],
                                     'selected_case_ids': sorted(selected), 'available_opinions': available,
                                     'missing_opinions': missing, 'opening_and_rating_records_prefilled': False})
        files['reading_and_ratings.txt'] = ('\n'.join(lines)+'\n').encode()
        instructions = ('CASEWORK - STAGE 2\n\nUnzip the complete folder. Start with reading_and_ratings.txt. '
                        'It lists your fixed selections and the corresponding opinion files. Read only those '
                        'selections, complete the blank ratings, and return the edited ratings file.\n\n'
                        'Optional browser route: open index.html, then the question page. Before reading, import '
                        'that question\'s selection_import.json using Restore review JSON. This is a facilitator '
                        'transcription of your text selections, NOT a browser export or evidence of prior reading. '
                        'Click Start this version and open only your chosen opinions.\n\n'
                        'Import once at the beginning. Import replaces browser state: do not re-import over '
                        'new ratings; export and preserve work first. Return exported JSON if using the browser '
                        'route and say which format you used. Do not count text and HTML work as separate attempts.\n\n'
                        'Missing opinion text stays missing, with no replacement selection. Record actual reading '
                        'order, prior exposure, and missing-text reasons. No model explanations are supplied. '
                        'Reference answers and the other reviewer\'s ratings are excluded. The original selection '
                        'packets remain unchanged.\n')
        files['START_HERE.txt'] = instructions.encode()
        links = ''.join(f'<li><a href="questions/{html.escape(qid)}/review.html">{html.escape(qid)}</a>'
                        f' — <a href="questions/{html.escape(qid)}/selection_import.json">selection import JSON</a></li>'
                        for qid, _ in pages)
        files['index.html'] = (f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Casework — {html.escape(reviewer)} reading</title>'
                              '<style>body{max-width:850px;margin:48px auto;padding:0 24px;font:17px/1.6 system-ui;background:#f6f5f0;color:#203344}li{margin:18px 0}a{color:#28564d}</style>'
                              f'<h1>Casework — {html.escape(reviewer)} reading and ratings</h1>'
                              '<p>Start with <a href="reading_and_ratings.txt">the plain-text rating sheet</a>. '
                              'Open only the listed opinion files and return your completed sheet.</p>'
                              '<p>Optional HTML: open a question, restore its selection import JSON once, then Start '
                              'and open your fixed choices. Do not import over new work. These seeds record choices '
                              'only; no openings or ratings have been filled in.</p><ul>'+links+'</ul>'
                              '<p><a href="START_HERE.txt">Full instructions</a>. Record any selection mismatch, '
                              'actual order, and unavailable text. No model explanation audit is included.</p></html>').encode()
        bundles[reviewer] = files
        reviewer_reports.append({'reviewer_id': reviewer, 'selected_unique_case_records': len(unique_selected),
                                 'available_unique_opinion_files': len(unique_available), 'questions': report_questions,
                                 'files': {name: digest(content) for name, content in files.items()}})
    return bundles, {'schema_version': 1, 'phase': 'reading_and_ratings_prepared',
                     'reviewer_assessment_completed': False, 'source_requests': 0, 'model_calls': 0,
                     'reviewers': reviewer_reports}


def write_bundles(bundles: dict[str, dict[str, bytes]], manifest: dict, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=False)
    for reviewer, files in bundles.items():
        for name, content in files.items():
            target = output/reviewer/name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        archive = output/f'Casework_{reviewer}_reading.zip'
        with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED) as zipped:
            for name, content in files.items():
                zipped.writestr(f'{reviewer}/{name}', content)
        next(r for r in manifest['reviewers'] if r['reviewer_id'] == reviewer).update(
            archive=archive.name, archive_sha256=digest(archive.read_bytes()))
    (output/'reading_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--selections', type=Path, required=True)
    parser.add_argument('--snapshots-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True, help='New directory under ignored data/')
    parser.add_argument('--packet-manifest', type=Path,
                        default=ROOT/'data/evaluation/2026-11-27/packet_manifest.json')
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to((ROOT/'data').resolve()) or output.exists():
        parser.error('Use a new output directory under ignored data; existing packets are preserved')
    try:
        selections = json.loads(args.selections.read_text())
        original = json.loads(args.packet_manifest.read_text())
        qids = {slug(r['question_id']) for r in selections['records']}
        snapshots = {qid: json.loads((args.snapshots_dir/f'{qid}.json').read_text()) for qid in qids}
        template = (ROOT/'scripts/templates/reviewer_comparison.html').read_text()
        bundles, manifest = build_bundles(selections, snapshots, original, template)
        manifest['selection_intake_sha256'] = digest(args.selections.read_bytes())
        manifest['original_packet_manifest_sha256'] = digest(args.packet_manifest.read_bytes())
        manifest['hydrated_input_hashes'] = {qid: digest((args.snapshots_dir/f'{qid}.json').read_bytes()) for qid in qids}
        write_bundles(bundles, manifest, output)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps({'output': str(output), 'reviewers': [
        {'reviewer_id': r['reviewer_id'], 'selected': r['selected_unique_case_records'],
         'opinion_files': r['available_unique_opinion_files'], 'archive': r['archive']}
        for r in manifest['reviewers']], 'completed_review': False}, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
