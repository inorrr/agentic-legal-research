# Final reviewer findings

Raw reviewer responses and generated review artifacts are excluded from the public source release. Original submissions, HTML and plain-text packets, and captured source material remain preserved in the local project archive. This document provides the public summary and provenance; archived paths below are local-only, not download links.

Recorded November 27, 2026. The complete Reviewer 2 response (local file `reviews/reviewer2_final.txt`) is the canonical final submission. Reviewer collection is closed: Reviewer 1's final assessment is unavailable, and no further input is requested. Both reviewers' earlier question reviews, selections, and owner-reported interface feedback remain available.

**The main finding is that exact quotations do not guarantee accurate explanations.** Reviewer 2 assessed all ten agent explanations: eight received partial or overstated assessments, one was rated supported, and one could not be fully verified. Human selections from the five- and twenty-candidate lists produced the same relevant-case count, with a difference in the kinds of authority selected for delayed searches. These are descriptive findings from one final reviewer, three questions, and one agent run per condition—not a general accuracy estimate or a proven best list size.

## Evidence and limits

| Evidence | Available | Reporting limit |
|---|---|---|
| Initial question/reference reviews | Two reviewers | Attributed judgments, not a reconciled or comprehensive answer key. |
| Metadata selections | Both reviewers; 36 condition-specific choices | Selection alone does not establish usefulness. |
| Interface feedback | Both reviewers, summarized by Yinuo | Core components liked; reduce text and clarify key actions. No individual transcript or timed usability session. |
| Part A: selected-opinion judgments | Reviewer 2; 18 rated slots across six lists, representing 15 unique opinion records | Reading and times are self-reported; three records recur across conditions. |
| Part B: agent explanations | Reviewer 2 assessed all 10 outputs across six runs | One run returned no explanation. Citation ratings group each output's passages; they are not 28 individual passage ratings. |
| Part C: reference clarifications | Seven responses | Reviewer explicitly reports no direct inspection of the nine supplied PDFs; some references remain uncertain or inaccessible. |

The reviewer reports freezing Part A before Parts B/C, retaining all selections, and reading no extra Part A opinions. These are submitted process statements, not browser telemetry. Question 3's selection order is confirmed as five then twenty, contrary to its assignment; reading was twenty then five. Do not call the completed study fully counterbalanced.

## Human selections: equal relevance counts, different authorities

These are Reviewer 2's judgments after reading three fixed choices per version. A relevant case can support, contradict, or partly support the position. A material factual difference does not automatically make it irrelevant.

| Question | Five: relevant / selected | Twenty: relevant / selected | Five: stances | Twenty: stances |
|---|---:|---:|---|---|
| Consent / locked briefcase | 2 / 3 | 2 / 3 | 1 supporting, 1 contrary, 1 neutral | 1 supporting, 1 contrary, 1 neutral |
| Inventory / closed box | 3 / 3 | 3 / 3 | 2 supporting, 1 contrary | 1 supporting, 1 contrary, 1 mixed |
| Delayed station search | 3 / 3 | 3 / 3 | 1 supporting, 2 mixed | 1 supporting, 2 contrary |
| Total | 8 / 9 | 8 / 9 | 4 supporting, 2 contrary, 2 mixed, 1 neutral | 3 supporting, 4 contrary, 1 mixed, 1 neutral |

For delayed searches, the twenty-list selection included Dowl (rank 12) and Reaves (rank 19), both rated relevant and contrary. The five-list selection instead included Griffin and Courtney, both rated mixed; Fenimore, rated supporting, appeared in both. This illustrates different selected authorities at an equal reading allowance. Mixed cases also contain contrary reasoning; do not count them as failed contrary discovery.

In the consent task, Snoddy in twenty and Apple in five were rated not relevant/neutral. The reviewer selected a different relevant contrary case in each list, Saucedo versus Odom. More metadata did not increase relevant-case counts in this sample.

Only selected cases were assessed. Unopened records are unassessed, not known misses. Part C reading is after-budget and cannot count as discovery. There is no comprehensive recall measure or final inter-reviewer agreement score.

### Self-reported Part A effort

| Question | Five: reading + judgment minutes | Twenty: reading + judgment minutes |
|---|---:|---:|
| Consent | 8 + 5 = 13 | 9 + 5 = 14 |
| Inventory | 13 + 6 = 19 | 10 + 5 = 15 |
| Delayed search | 9 + 5 = 14 | 10 + 5 = 15 |
| Total | 30 + 16 = 46 | 29 + 15 = 44 |

The 90 minutes sum the submitted Part A fields, including repeated readings. They are not measured session duration and exclude selection, Part B/C, waiting, and correction work. Repeated cases and order effects prevent treating the two-minute difference as a speed advantage.

## Actual agent explanations

The table condenses submitted labels; raw reasons remain in the response and normalized record.

| Run / output | Reviewer explanation assessment | Reviewer cited-passage group assessment |
|---|---|---|
| Consent 5 / JJV | Partially supported / overstated | Partially supported |
| Consent 5 / J.J.V. | Partially supported / overstated | Supported |
| Consent 20 | No explanations: observed-token stop | Not applicable |
| Inventory 5 / Toran | Overstated / misapplied to facts | Supported |
| Inventory 5 / Foster | Overstated / internally contradictory | Supported |
| Inventory 5 / Mortel | Partially supported | Partially supported / mismatched snippets |
| Inventory 20 / Ingram | Cannot verify full opinion text | Supported from excerpts |
| Delayed 5 / Griffin | Overstated / factually inaccurate | Partially supported |
| Delayed 5 / Fenimore | Supported | Supported |
| Delayed 20 / Griffin | Overstated / factually inaccurate | Partially supported |
| Delayed 20 / Rodriguez | Overstated / mischaracterized holding | Partially supported |

There are five supported and five partially supported citation **groups**. The earlier engineering check verifies identity, exact text, and offsets for all 28 passages. Neither count is a legal-accuracy rate. Ingram's full-opinion assessment remains unverified by the reviewer despite its supported-excerpt label; the full file was present in the package, but the reviewer reports not having it in their context.

**Griffin is the clearest explanation failure.** Both variants describe a delayed or post-impoundment warrantless search. The captured opinion describes a public apartment parking-lot search, followed by towing and a later warrant. Developer inspection confirms the timing/location mismatch flagged by the reviewer, despite authentic cited text.

Other useful findings are the reviewer's concerns about Foster's reasoning and Mortel's excerpts, two JJV records for one decision, and the consent/twenty run's zero-output token stop. Preserve nuance: Rodriguez does discuss roadside versus impounded searches; the concern is framing its holding. Foster's disputed third sentence is conditional, so the developer does not independently adopt an unqualified internal-contradiction finding.

## Separate source-check flags

Reviewer judgments are evidence, not an infallible answer key. Preserve submitted labels and record developer checks separately.

- JJV is a Florida **Fourth** District decision in the captured source; the optional reviewer correction says First District. Its duplicate identity is a separate finding.
- Snoddy's quoted sentence recounts a party's argument despite the submitted court-holding label.
- Some Part A quotes match only after explicit encoding/whitespace normalization. Others contain textual mismatches: Toran omits “inventory” from “inventory search,” and Bradley substitutes “while” for “whether.” These must not be presented as verified verbatim quotations.
- Fenimore received the sole unqualified supported explanation rating, but its model output says “after a mandatory impoundment.” The source describes a search before towing, with impoundment imminent. Preserve the rating without claiming that output is independently error-free. Its syllabus also needs distinct attribution.
- Part C's Witt date conflicts with the September 24, 2015 date recorded in the supplied case materials. Its disposition and other historical-treatment statements remain qualified, not a definitive reference key. Seven received answers do not establish direct source verification or current legal validity.

## Decisions and remaining developer work

Keep the five-candidate default. This sample does not justify changing it or prove that five is superior. Prioritize:

1. **Faithful explanations:** preserve material facts, search sequence, disposition, jurisdiction, and qualifications. Distinguish a case's actual holding from analogy to the user's facts; check important claims against the relevant passage.
2. **Targeted evidence:** select the passages that substantiate the explanation and distinguish holdings, facts, quoted authority, arguments, and syllabi. Expose uncertainty or absent support.
3. **Duplicate handling and completion:** identify duplicate decisions carefully and reserve enough of existing budgets for a final response. Preserve the evaluated runs; later fixes are a new revision.
4. **Clearer interface and previews:** reduce repetition, make search/evidence/save/export obvious, and expose factual/doctrinal distinctions through concise source-backed previews. Retain necessary disclosures and error guidance.
5. **Final engineering verification:** complete installation of the intended final revision and visible simulated outage/recovery checks. Separate browser, HTTP, and automated evidence. Do not imply reviewers tested later changes.

Reviewer collection is closed. The findings above reflect the completed assessment and its stated limits.

## Reproducibility

The complete response is 84,659 bytes; SHA-256 `06e0a57ec94942fc1693fc7b86400d559dfcb0558847117b87c5fe159317cea6`. Normalized records, per-case CSV, source flags, and verification are under `data/reviewer-evaluation/2026-11-27-final-intake/`. The full response is the sole final submission at the user's request. Original selections, snapshots, HTML/text packages, and [six actual runs](PAIRED_AGENT_RUNS.md) remain unchanged.
