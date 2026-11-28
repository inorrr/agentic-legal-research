# Reviewer selection results — phase 1

Raw reviewer responses and generated review artifacts are excluded from the public source release. Original submissions, HTML and plain-text packets, and captured source material remain preserved in the local project archive. This document provides the public summary and provenance; archived paths below are local-only, not download links.

Recorded November 27, 2026. Both reviewers returned completed plain-text selection packets: Reviewer 1 (local file `reviews/reviewer1_selection.txt`) and Reviewer 2 (local file `reviews/reviewer2_selection.txt`). The original submissions remain unchanged. The normalized local record is `data/reviewer-evaluation/2026-11-27-selection-intake/selection_intake.json`; it retains source hashes, packet IDs, written and checked ranks, case IDs, reasons, timing, and discrepancies.

This completes the **metadata-selection stage**. It records which opinions the reviewers want to read, not whether those opinions are relevant or support a legal explanation. No opinion openings, useful-case findings, contrary-case discoveries, or explanation-support judgments are established by these files. Plain-text completion also does not verify the browser interface.

## Selections and reported effort

Ranks refer to the unchanged frozen list for that question. Every written answer identifies three valid, distinct source records. Selection times are self-reported and exclude breaks or waiting according to the form; they were not independently timed.

| Reviewer | Question | Selected ranks in five | Selected ranks in twenty | Minutes: five | Minutes: twenty |
|---|---|---|---|---:|---:|
| 1 | Consent and a locked briefcase | 1, 3, 5 | 1, 3, 12 | 3 | 4 |
| 1 | Inventory and a sealed box | 1, 2, 5 | 1, 2, 5 | 2 | 4 |
| 1 | Search the following day | 1, 2, 4 | 1, 12, 19 | 3 | 4 |
| 2 | Consent and a locked briefcase | 1, 4, 5 | 1, 9, 12 | 2 | 3 |
| 2 | Inventory and a sealed box | 2, 3, 5 | 2, 9, 13 | 2 | 3 |
| 2 | Search the following day | 1, 2, 3 | 2, 12, 19 | 2 | 3 |

There are **36 selection events across 12 lists**, covering **18 distinct source IDs**, six per question. These are not 18 verified distinct judicial decisions. Reviewer 1 selected 12 source IDs across their lists; Reviewer 2 selected 15. Repeated selections across conditions or reviewers do not create new cases or require duplicate source downloads.

Reviewer 1 reported 20 minutes total: 8 minutes on five-candidate lists and 12 on twenty-candidate lists. Reviewer 2 reported 15 minutes: 6 and 9 respectively. These descriptive totals do not establish a reliable speed difference: the task is small, times are reported rather than measured, and order and familiarity can affect later selections.

Five of the six reviewer/question comparisons contain changed selections and choices beyond rank five. Reviewer 1's inventory choices were the same in both conditions. This shows a difference in selection behavior. The later Reviewer 2 reading judgments are summarized in [final findings](FINAL_REVIEW_FINDINGS.md); Reviewer 1's final judgments are unavailable.

## Experience, exposure, and selection order

- Reviewer 1 self-reports over ten years of U.S. legal practice involving suppression, appellate research, and case analysis. They report reviewing the draft questions previously, but no prior inspection of the candidate lists or HTML packet.
- Reviewer 2 self-reports over ten years of U.S. legal practice with criminal-procedure/Fourth-Amendment familiarity. Their exposure field says, “None prior to this prompt; plain-text packet only.” Retain that submitted statement without inferring its scope or treating reference-case familiarity as controlled.
- Both give November 27, 2026 as the completion date. Qualifications, timing, and independence are submitted information, not independently verified observations.

Reviewer 1's submitted list orders match the plan: five/twenty, twenty/five, five/twenty. Reviewer 2's first two match: twenty/five, five/twenty. **Reviewer 2's third question is presented as five/twenty, although the assigned packet order was twenty/five.** Its packet ID remains the assigned one. The final response confirms selection order five/twenty and later reading order twenty/five. Preserve the discrepancy; do not claim that question 3 selection achieved the planned counterbalancing or repeat it as a fresh independent attempt.

## Discrepancies preserved during normalization

1. **Reviewer 1, consent, twenty candidates:** boxes are checked for ranks 1 and 3, while the written answer is 1, 3, 12. The reason explicitly says rank 12, Saucedo, was added. The normalized record retains the written choices as reported intent and records the incomplete checkbox marks.
2. **Reviewer 1, delayed search, twenty candidates:** only rank 1 is checked, while the written answer is 1, 12, 19. The reason explicitly identifies Dowl and Reaves at ranks 12 and 19. The same normalization rule applies. Do not describe the checkboxes as consistent or silently alter the original file. If the reviewer later corrects their intent, preserve the correction as a separate record.
3. **People v. Lewis, consent rank 13:** Reviewer 1 writes the date as `2009-09-16 -> 1995-07-10`; Reviewer 2 writes `2012-03-13 -> 1995-07-10`. The frozen source already says `1995-07-10`. Keep these as submitted annotations, not evidence that the captured date required correction. Neither reviewer selected this record.
4. **Reviewer 2, delayed search rank 13:** “Citation unavailable” appears twice in the candidate entry. This is a duplicate line in the response, not a different source citation or case identity.

All six packet IDs and the question/facts/position text match the assigned tasks. All 150 candidate entries retain their source IDs and within-condition ordering. The date annotations and repeated citation line above do not change the frozen source metadata. Reviewer 1's additional written selections also occur in Reviewer 2's checkbox-consistent submissions, so fetching their opinions does not depend on silently resolving a disputed new case choice.

## Feedback relevant to the product

Both reviewers repeatedly report that names, citations, courts, and dates provide too little information to assess factual similarity or the legal basis of a search. Their reasons often rely on rank, court level, and jurisdictional variety to decide what to inspect. They flag missing citations and possible duplicate records, including JJV/J.J.V., Greer, Monaghan, Wilcox, Rodriguez, and Allensworth. Some same-caption records may instead be different or related proceedings; identity requires checking.

These observations support concrete follow-up work:

- Provide source-backed previews that help readers identify material facts and the issue or search justification. Label snippets accurately; do not present generated guesses as court holdings.
- Investigate duplicate identities and related proceedings before counting unique cases or designing deduplication. Shared names alone are insufficient.
- Make court names readable and clearly distinguish available citations from missing metadata.

These are implementation priorities to consider after the current comparison, not features already delivered. Preserve the current candidate lists, metadata, and ordering for this frozen evaluation. A redesigned preview or deduplication policy would require a separately identified comparison rather than silently changing the baseline mid-session.

## Reading packets and final response

All **18 selected source records now have captured opinion text**. Retrieval used 21 CourtListener requests, including a retried network failure and two retried provider rate-limit responses, with zero model calls. Shared cache and quota rules were retained. The report and hydrated snapshots are under `data/reviewer-evaluation/2026-11-27-selection-intake/`; the original selections and metadata snapshots remain unchanged.

The two `Casework_reviewer1_reading.zip` / `Casework_reviewer2_reading.zip` bundles are under `data/reviewer-evaluation/2026-11-27-reading/`. Each contains a blank `reading_and_ratings.txt`, the reviewer's selected full opinion texts (12 and 15 files respectively), and an optional HTML workflow with choice-only import files. Source hashes and packet identities are retained. No openings, ratings, or reading times have been prefilled. See the [review protocol](FINAL_REVIEW_PROTOCOL.md).

**Final response and closure:** the combined packages are archived under `data/reviewer-evaluation/2026-11-27-final/`. They preserve fixed-choice reading and add actual agent explanations and reference clarifications after discovery judgments. Reviewer 2 returned all 18 case-rating slots across 15 opinion records, ten explanation assessments, and seven reference responses, and reports freezing Part A before the later sections. They judged 8 of 9 selected slots relevant in each list condition. Delayed search yielded two strictly contrary cases under twenty, versus two mixed and none strictly contrary under five. Mixed stances remain separate from contrary and irrelevant labels. Reviewer 1's final assessment is unavailable. Collection is closed with no more input requested. These are self-reported text judgments, not observed browser openings or proof that twenty candidates is better. Reference answers retain direct-source access limits; see [final findings](FINAL_REVIEW_FINDINGS.md).
