# Reviewer submissions and evaluation decisions

Raw reviewer responses and generated review artifacts are excluded from the public source release. Original submissions, HTML and plain-text packets, and captured source material remain preserved in the local project archive. This document provides the public summary and provenance; archived paths below are local-only, not download links.

**Later closure update:** initial reviews below remain preserved. The owner has closed reviewer collection with no further input. Reviewer 2's complete final response supplies 18 case-rating slots, assessments of all ten model explanations, and seven reference responses. Reviewer 1's final assessment is unavailable. The single final reviewer, self-reported task order, grouped passage ratings, and reference-source access limits remain explicit. See [FINAL_REVIEW_FINDINGS.md](FINAL_REVIEW_FINDINGS.md).

Recorded November 27, 2026. Two reviewers supplied question reviews and initial reference judgments. These are useful preparation for the evaluation; neither submission records using Casework, choosing from the five/twenty lists, or assessing actual agent outputs.

The owner clarified that **“AI pilot” names Casework, not the author of the second review**. Treat the files as two reviewer submissions. The original CSV identifier `chatgpt_ai_pilot` is retained in the raw submission and mapped to `reviewer2` in the working copy. It is not evidence of AI authorship. No further authorship confirmation is required on that basis.

## What was received

| Submission | What it establishes | What it does not establish |
|---|---|---|
| Reviewer 1 (local file `reviews/reviewer1.txt`) | Approval of the four original questions and shared scope; 12 reference-table rows; self-reported experience of over a decade in U.S. litigation, including suppression motions and appellate briefing. | No completed product task, timing, candidate choices, or actual explanation ratings. Some rows group several cases or use paraphrases. |
| Reviewer 2 (local file `reviews/reviewer2.md`) and reference CSV (local file `reviews/reviewer2_reference_cases.csv`) | Approval of four revised questions; 16 question/case reference records with source links, passages, factual distinctions, and qualifications. | No completed shortlist task or agent audit. Relevant professional experience is not described in this initial submission; it was subsequently self-reported in the selection response. |

Original files remain byte-for-byte unchanged. File hashes, attribution, question versions, and counts are recorded in `examples/reviewer_evaluation/review_intake.json` (local intake record). The CSV timestamps are November 28 at 01:14:05 UTC, equivalent to November 27 at 8:14:05 p.m. Eastern; the review documents themselves do not give separate dates.

## Adopted question wording

Use the wording explicitly approved by Reviewer 2 as version 2 in [questions.json](../../examples/reviewer_evaluation/questions.json) and the [readable question sheet](REVIEWER_QUESTIONS.md). Reviewer 1's approval applies to the original wording, preserved in [questions.original.json](../../examples/reviewer_evaluation/questions.original.json); do not describe every revision or reference label as a consensus finding.

| Question | Incorporated clarification |
|---|---|
| Consent and a locked briefcase | The driver owns the briefcase; police find the key themselves and open it without damage; the driver does not hand over the key or separately authorize opening it. |
| Inventory and a sealed box | The testimony describes one officer's own usual practice. The record does not establish a department-wide practice or training. |
| Search the following day | This is the first search, after roadside probable cause and towing. Identify federal rules separately from independent state constitutional rules; the state remains unspecified. |
| Unlisted rental driver — optional | The rental is still active. The driver challenges the search of the car, and the threshold privacy question remains separate from other search justifications. |

Three questions remain required and the fourth optional. The all-U.S.-courts, 1900-01-01 through 2026-11-26 scope and predeclared search queries are unchanged. No suggested case name, ID, reference label, or expected answer was added to the retrieval inputs. No additional question-approval round is required before preparing the comparison.

## Reference judgments and unresolved differences

The working `examples/reviewer_evaluation/reference_cases.csv` (local reviewer-derived artifact) contains Reviewer 2's 16 submitted records, with only the reviewer identifier normalized. It is **Reviewer 2's initial reference set, not a merged consensus or fully verified answer key**. Reviewer 1's table is also preserved as local structured rows in `examples/reviewer_evaluation/reference_cases.reviewer1.json`, including original wording and grouped citations. Keep both sources available during the later reference audit.

| Question | Reviewer 2 reference rows |
|---|---:|
| Consent and a locked briefcase | 5 |
| Inventory and a sealed box | 4 |
| Search the following day | 4 |
| Unlisted rental driver | 3 |

The submitted roles are 4 supporting, 7 contrary, 4 look-alike, and 1 other. These counts describe proposed reference roles, not successful system discoveries. All pool-membership, opening, agent-result, and miss fields are still blank. Six rows lack an individual opinion ID: McFarlane, Gutierrez-Mederos, Castillo, Carter, White, and Woodley. The remaining supplied IDs also need identity checks before being reported as verified.

Preserve these distinctions during review:

- Reviewer 1 cites Jimeno on both sides of question 1; Reviewer 2 treats it as mixed/framework authority. Keep the proposition and passage separate, and count the case only once in a discovery total.
- Reviewer 1 suggests Chadwick as a supporting analogy for question 3; Reviewer 2 supplies a state-law comparison in Witt. These are different rationales, not interchangeable labels. Historical treatment and jurisdiction matter.
- White is submitted with `reference_role=contrary` but `stance_to_user_position=neutral`: its adverse result involved different proof. Retain both fields rather than forcing an adverse outcome to contradict the precise proposition.
- Retain qualifications about unpublished/nonprecedential dispositions, majority versus dissent, factual differences, and unresolved questions. A source excerpt is not automatically a supporting holding.

## Limited primary-source spot-check

These checks identify concrete audit issues; they do not replace the reviewers' later judgments or validate all 16 records. No exhaustive subsequent-treatment search or CourtListener-ID reconciliation has been completed.

| Primary source inspected | Observation relevant to the reference audit |
|---|---|
| [Jimeno, 500 U.S. 248](https://www.govinfo.gov/content/pkg/USREPORTS-500/pdf/USREPORTS-500-248.pdf), majority at 251–52 | The decided container was a folded paper bag. The locked-briefcase comparison concerns forced opening, so it does not directly decide use of a found key. Reviewer 1's longer separate-permission wording appears in the syllabus at 248; the majority at 252 uses different wording. Its scope-delimitation sentence is at 252. Check attribution and pinpoints before adopting those quotations as verified references. |
| [Wells, 495 U.S. 1](https://www.govinfo.gov/content/pkg/USREPORTS-495/pdf/USREPORTS-495-1.pdf), majority at 4–5 | The opinion relies on absence of an agency policy and discusses standardized criteria or established routine. Do not equate silence in a written manual with proof that no policy or routine existed. |
| [Acevedo, 500 U.S. 565](https://www.govinfo.gov/content/pkg/USREPORTS-500/pdf/USREPORTS-500-565.pdf), majority at 576, 579–80 | The opinion rejects the separate Chadwick–Sanders treatment of containers within cars. Chadwick should not be used as an unqualified current rule that securing a container necessarily requires a warrant. This does not mean every proposition in Chadwick was overruled. |
| [Witt](https://www.njcourts.gov/system/files/court-opinions/2015/a_9_14.pdf), majority parts VIII–X | The towing/impoundment discussion rests on New Jersey constitutional grounds, and the new rule was prospective. Do not present it as a nationwide federal rule. |
| [Fenimore](https://www.njcourts.gov/system/files/court-opinions/2025/a_18_24.pdf), opinion parts III–IV | The court distinguishes New Jersey's automobile exception from federal doctrine. Its police-barracks facts are not identical to a next-day first search after roadside towing. |

The original reference submissions have not been silently corrected or relabeled based on these checks. Record any agreed corrections separately with their source and reason.

## Prepared reviewer packets — initial checkpoint

Three real CourtListener metadata requests returned twenty candidate records per required question, with no model calls. Six offline pages and two reviewer archives were generated under `data/evaluation/2026-11-27/`. The two selection-stage packets used identical frozen data with opposite assigned first-version orders. Selected opinion text was captured after choices were returned. See [the review protocol](FINAL_REVIEW_PROTOCOL.md) for the assessment method and [selection findings](SELECTION_REVIEW.md) for observed order deviations.

The browser check observed both landing pages and the first question's five/twenty switch. It did not enter choices or ratings or complete a review. The packets currently have no result snippets or full opinion snapshots. Potential duplicate source records were flagged without changing the frozen lists; twenty records does not necessarily mean twenty distinct decisions. The local packet manifest records these limits, hashes, source usage, and archive checks.

## Work planned at the initial checkpoint — superseded by final findings

1. Use the three captured version-2 snapshots and their first-five prefixes. Reference files remain outside search inputs; do not add expected cases or retune a frozen query to force a desired result.
2. Send the prepared separate reviewer packets from the same question/data. Reviewer 1 sees five first for questions 1/3 and twenty first for question 2; Reviewer 2 sees the reverse. Keep each person's choices and exports separate. Prior knowledge from preparing references and repeated exposure to overlapping lists are limitations to record.
3. Each reviewer chooses and opens up to three opinions per version. Capture selected text, complete independent judgments, and export the records. Only then discuss agreements or differences. Additional reference reading cannot increase the within-budget discovery count.
4. Run the separate paired-agent comparison and assess the actual explanations against their passages. Without those outputs, explanation support remains not assessed.
5. Finish source/identity checks and reference reconciliation for the results being reported. Preserve disagreements, missing text, and uncertain judgments. A newly useful case can be added as a later discovery without changing the initial reference set.

At this initial checkpoint, question review, reference intake, and candidate-packet preparation were complete. **Later November 27 update:** both plain-text selection submissions are received, including self-reported expertise and selection times; see [SELECTION_REVIEW.md](SELECTION_REVIEW.md). All 18 selected records now have captured opinion text, and separate reading/rating bundles are ready. Reviewer 2's final response now covers all three paired-list reading tasks, ten actual explanations, and seven reference prompts. Reviewer 1 did not return a final response and no further input is requested. Keep uncertain source claims explicit and use [final findings](FINAL_REVIEW_FINDINGS.md) for current coverage and conclusions. The default product candidate limit remains five.
