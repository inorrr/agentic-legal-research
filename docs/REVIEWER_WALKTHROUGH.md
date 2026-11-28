# Reviewer Walkthrough

**Archived instructions — reviewer collection is closed.** Yinuo has directed that no more reviewer input is available. Do not send these materials again or request completion/clarification. Reviewer 2's complete final response covers Parts A, B, and C; Reviewer 1's final assessment is unavailable. Report the single-reviewer scope and all source-access limits. See [FINAL_REVIEW_FINDINGS.md](FINAL_REVIEW_FINDINGS.md). The original preparation instructions below are retained for provenance.

Preparation checkpoint, 2026-11-27 (historical): two question/reference reviews were received and real metadata selection packets were ready for the three required questions. Choices, reading, and comparison assessment were pending at that checkpoint; the current final coverage is summarized above. See [REVIEW_INTAKE.md](REVIEW_INTAKE.md). Use public/synthetic questions only. Allow roughly 45–60 minutes plus reference-case checking and text-capture waiting; record actual time.

## Before the session

Give the reviewer the [readable question sheet](REVIEWER_QUESTIONS.md); JSON is the machine-readable source, not required reading for them.

Plain-text selection packets are also available; see [the handoff](REVIEWER_HANDOFF.md#plain-text-alternative). They preserve the same lists and order. Reviewers may return the edited text instead of browser JSON; record the response format and manually map ranks to case IDs, without claiming browser interaction or automatic limit enforcement. Use one format per question and retain prior choices if changing formats. The HTML workflow below remains available unchanged.

Use the three required [accepted questions](../examples/reviewer_evaluation/questions.json), which adopt Reviewer 2's approved revised wording. Reviewer 1 approved the original version; keep that attribution distinct. Scope remains all available U.S. courts, 1900-01-01 through 2026-11-26. No additional approval is needed to use the prepared selection packets.

Give each reviewer their local archive: `data/evaluation/2026-11-27/Casework_reviewer1_selection.zip` or `data/evaluation/2026-11-27/Casework_reviewer2_selection.zip`. They unzip the entire folder and open `index.html`; `START_HERE.md` explains the handback. This stage needs no installation or API credentials. `packet_manifest.json` in the same parent directory records the three snapshots and six pages. The optional fourth question has no prepared packet.

The `examples/reviewer_evaluation/reference_cases.csv` (local reviewer-derived artifact) contains 16 submitted Reviewer 2 judgments; Reviewer 1's suggestions remain separate. Preserve the submitted reference baseline before inspecting outputs, check original passages and case/opinion identities, and reconcile material disagreements before final scoring. Distinguish frameworks, factual analogies, independent state rules, and publication/treatment limits. Unknown judgments stay uncertain; do not invent a case to fill a category or call the submitted labels verified ground truth. Both reviewers later self-reported relevant expertise in their selection responses; no further expertise request is needed. Keep every reference judgment out of agent inputs.

Each required question has five- and twenty-record versions from the same frozen list and identical context/filters. Three CourtListener requests captured the metadata; no model calls were made. The available packet supports a **human shortlist task** and currently contains no opinion text or model explanations. All snapshots lack snippets; reviewers can use names, citations, courts, and dates, and should record insufficient information. Possible duplicate-record groups are flagged in the manifest (three consent, one inventory, none identified in delayed search), without changing the source lists or asserting that the records represent distinct decisions. Paired agent explanations were a separate pending step at this preparation checkpoint; ordinary three-result app screens do not expose the candidate pools.

Both reviewers use the same frozen candidate data and question wording. Have them complete their judgments independently; discuss agreement only after saving both records. Use separate reviewer/session filenames for exported JSON and record `reviewer_id` in the rating sheet. Prior reference-case familiarity remains a limitation even when their judgments are collected independently.

## Phase 1: choose from metadata

1. Read each question, facts, position, and filters without suggesting a preferred case.
2. Open the assigned first version and click **Start this version**. Choose up to **three cases**, then repeat for the other version. Do not use external source links to read opinions during this stage. The choices remain fixed when the text is added.
3. Follow the assigned order: Reviewer 1 sees five first for questions 1/3 and twenty first for question 2; Reviewer 2 sees the reverse. Record prior familiarity, possible duplicates, and insufficient information. Visible list size means this is not blinded.
4. Export one review JSON for each question, prefix each filename with the reviewer ID, and return the three files to Yinuo. **Do not click Finish yet.** The developer must capture selected opinion text and return updated packets before reading and final judgments.

## Phase 2: read and assess

1. Open the updated packet and import the phase-1 JSON. Confirm the same question, reviewer assignment, fixed choices, and version order. Read only the chosen opinions, up to three per version. Reopening a chosen opinion does not use another opening; unavailable text is recorded, not silently replaced.
2. For each version ask: “Which cases would you keep, and why? Does a relevant case challenge the position? Which apparent matches would you reject?” Record relevance, stance, reasons, and effort independently before discussing results with the other reviewer.
3. Finish both versions after reading or documenting unavailable text; this locks discovery judgments. Export the completed review JSON with reviewer/session attribution.
4. The HTML remains discovery-only and does not display or rate model explanations. **If actual paired agent outputs exist**, inspect `packet.json` and original passages for a separate explanation audit using the CSV. Otherwise mark explanation support not assessed. Additional reading is marked `assessed_after_budget=true` and cannot increase within-budget discoveries.
5. Compare with the independent references: distinguish absent from pool, present but not opened, and opened but not recognized. Record newly discovered references separately from the submitted baseline.

Export review JSON before closing. Use [reviewer_ratings.csv](../examples/reviewer_evaluation/reviewer_ratings.csv) as a manual summary/audit sheet, not an automatic import format. Use one row per case/version; separate rows for distinct passages must not double-count case discoveries.

## Facilitator: add selected opinion text

Preserve the existing captures under `data/evaluation/2026-11-27/`: `consent-metadata.json`, `inventory-metadata.json`, and `delayed-metadata.json`. Do not rerun searches or replace the frozen metadata to enrich a packet.

From the returned choices, pass actual selected IDs to `scripts/capture_reviewer_snapshot.py --enrich PATH --read-case ID --output NEW_PATH --allow-source-requests`. Supply up to three distinct `--read-case` arguments per call. If the combined choices require more than three IDs, enrich in successive batches using the latest enriched snapshot and respecting provider waits. The shared cache can reuse repeated selections; do not reset the quota ledger.

Rebuild each review page with `scripts/prepare_reviewer_comparison.py`, the enriched snapshot, a new output directory, and the same `--first-condition` value recorded in the manifest. Retain separate reviewer folders and their exports. Packet identity stays tied to the original candidate task, so the reviewer can import phase-1 choices before reading. Preserve unavailable-text reports and all original artifacts. No reference case or another candidate may be inserted as a replacement.

Limited browser navigation is verified: both landing pages rendered, and Reviewer 1's first question displayed five and then twenty candidates, with no choices or ratings entered. Selection/export/import, opinion reading/ratings after enrichment, and `file://` behavior remain unverified; check them before claiming a complete browser workflow. This does not verify the normal application's source-outage experience.

## Judgment guide

| Field | Values / meaning |
|---|---|
| `relevance` | `relevant`, `not_relevant`, `uncertain`; assess issue, material facts, scope, and useful reasoning. |
| `stance_to_user_position` | `supporting`, `contrary`, `mixed`, `neutral`, `uncertain`; independent of relevance. |
| `reference_role` | `supporting`, `contrary`, `look_alike`, `other`, `uncertain`; role for this question. |
| `exact_quote_match` | `yes`, `no`, `uncertain`, `not_applicable`; verify original wording, identity, and location. |
| `explanation_support` | `supported`, `partly_supported`, `unsupported`, `uncertain`, `not_assessed`; assess an actual explanation only. |
| `assessed_after_budget` | `true` for later audit/diagnosis, `false` for within-allowance judgments. |

For explanations, check whether the passage supports the proposition, whose words it records, and whether a material limitation is omitted. A party argument or separate opinion must not be presented as the court's holding. Exact wording alone does not establish support or current legal validity.

## Workflow check and handback

After assessment, use a separate practice matter to try feedback, Search again, saving/removing a case, CSV export, and earlier rounds. Record confusing interactions; saving a useful contrary case must stay independent of voting. Do not modify frozen comparison outputs.

Return review JSON, the two CSVs, and a short session summary: question/version, revision/snapshot IDs, order, selected/opened cases, useful discoveries, contrary discovery, known misses, support findings/denominators, and confusion. Record reading/judgment/feedback/correction time separately from waiting. Packet wall time includes download delays and interruptions; the developer records calls, cache hits, tokens, and latency separately.

Finish with: “What was useful or misleading? Did the larger list help enough to justify the effort? Which change matters most?” Preserve ties and disagreement. Keep completed records under ignored `data/reviewer-evaluation/` until an appropriate summary is reviewed for publication. No client information should enter the materials.
