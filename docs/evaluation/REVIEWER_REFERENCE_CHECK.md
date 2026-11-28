# Final reference clarifications

**Archived instructions — reviewer collection is closed.** Yinuo has directed that no more reviewer input is available. Do not send these materials again or request completion/clarification. Reviewer 2's complete final response covers Parts A, B, and C; Reviewer 1's final assessment is unavailable. Report the single-reviewer scope and all source-access limits. See [FINAL_REVIEW_FINDINGS.md](FINAL_REVIEW_FINDINGS.md). The original preparation instructions below are retained for provenance.

**Response coverage:** Reviewer 2 answered all seven prompts but explicitly reports no direct inspection of the nine supplied PDF files. They relied on Part A/B text and source metadata, with further limits for Kordosky and Witt. These are attributed qualifications, not seven independently verified reference conclusions. The original source package and submitted answers remain separate; see [final findings](FINAL_REVIEW_FINDINGS.md) for source-check flags.

Prepared November 27, 2026. The combined reviewer package uses this as **Part C**, after the fixed-choice reading judgments are saved and the actual Casework explanations have been checked. It is a short clarification of submitted reference reasoning, not another candidate search or an answer key.

Seven neutral prompts cover:

1. Jimeno: the proposition used, decided facts versus illustration, and syllabus versus Court attribution.
2. Wells and Kordosky: the distinction between written policy and evidence of an established agency practice.
3. Bertine: the factual predicate for any proposed contrary or conditional comparison.
4. Chambers, Meyers, and Johns: the specified delay, object searched, search sequence, and justification.
5. Witt: the necessary jurisdictional and temporal qualifications.
6. Chadwick and Acevedo: the precise historical proposition and any qualification from later treatment.
7. Preston: the search doctrine addressed and its relationship to the stated probable-cause facts.

Each response allows **keep, revise, no earlier judgment, uncertain, or unable**, followed by a brief classification/correction, source locator, and reason. A reviewer may refer to an existing Part B answer instead of repeating it. No other reviewer's stance labels are shown. One optional final field captures any remaining material citation, identity, attribution, publication-status, or factual correction. The optional rental-driver question is excluded.

All additional reading is `assessed_after_budget=true`. It cannot change the saved discovery selections or increase discovery counts. The facilitator computes pool membership and known misses separately; reviewers are not asked to repeat rank lookups. Interface feedback, expertise, and question approval are already supplied and are not requested again here. Uncertainty remains a legitimate recorded result; no exhaustive citator review or certification of current law is requested.

The local materials are under `data/reviewer-evaluation/2026-11-27-final/reference-checks/`:

- `reference_checks.json`: seven prompts, source metadata, and blank response fields, consumed by the final package builder.
- `REFERENCE_CHECK.txt`: plain-text reading instructions and source locations. Package-facing file paths start with `part_c/`.
- `reference_inventory.csv`: 18 question/case rows covering 15 case names, with submitted identities preserved and all discovery/miss fields blank. Submitted roles, reasons, passages, and reviewer names are excluded from this neutral inventory. It is not a finalized reference answer key.
- `sources/`: nine complete official U.S. Reports PDFs. Acevedo reuses the existing imported official PDF; the other eight were downloaded from GovInfo or the Library of Congress. Source links and SHA-256 hashes are recorded in `source_manifest.json`.
- `reference_manifest.json`: artifact and original reference-input hashes for preservation checks.

The Kordosky opinion is available as an external source link only. The official Witt PDF URL returned HTTP 403 during preparation, so no local copy is claimed; reviewers can use the link or mark inability to check. No CourtListener API or model calls were made for this section. Providing sources and questions does not complete their legal assessment, reconcile every case identity, or establish current validity.

Keep the original reference submissions unchanged. Record subsequent corrections and any remaining disagreement separately. The final package includes these materials only after Parts A and B so that suggested reference cases do not influence within-budget discovery or actual model inputs.
