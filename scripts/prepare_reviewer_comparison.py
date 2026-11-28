#!/usr/bin/env python3
"""Build an offline five-versus-twenty review packet from supplied source snapshots.

No credentials, API requests, private database reads, or synthetic cases are added.
See docs/evaluation/FINAL_VALIDATION_PLAN.md before collecting data or interpreting results.
"""
import argparse
import json
from pathlib import Path

from legal_research.evaluation import build_packet, render_review_html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path, help='Frozen source-ranked metadata and optional opinion snapshots')
    parser.add_argument('--output', type=Path, required=True, help='New or empty output directory under ignored data/')
    parser.add_argument('--first-condition', type=int, choices=[5, 20], default=5)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    out = args.output.resolve()
    if not out.is_relative_to(root / 'data'):
        parser.error('Reviewer artifacts must be written under the ignored project data directory')
    if out.exists() and any(out.iterdir()):
        parser.error('Output directory is not empty; preserve earlier packets and use a new directory')
    try:
        packet = build_packet(json.loads(args.snapshot.read_text()), first_condition=args.first_condition)
    except (ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    template = (root / 'scripts/templates/reviewer_comparison.html').read_text()
    out.mkdir(parents=True, exist_ok=True)
    (out / 'packet.json').write_text(json.dumps(packet, indent=2, ensure_ascii=False))
    (out / 'review.html').write_text(render_review_html(packet, template))
    print(json.dumps({'packet_id': packet['packet_id'], 'review': str(out / 'review.html'),
                      'status': packet['status'], 'evidence_kind': packet['evidence_kind'],
                      'reviewer_approved_question': packet['reviewer_approved_question'],
                      'opinion_snapshots_available': sum('opinion' in c for c in packet['candidates'])}, indent=2))


if __name__ == '__main__':
    main()
