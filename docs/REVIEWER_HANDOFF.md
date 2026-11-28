# Final combined reviewer handoff

**Archived instructions — reviewer collection is closed.** Yinuo has directed that no more reviewer input is available. Do not send these materials again or request completion/clarification. Reviewer 2's complete final response covers Parts A, B, and C; Reviewer 1's final assessment is unavailable. Report the single-reviewer scope and all source-access limits. See [FINAL_REVIEW_FINDINGS.md](FINAL_REVIEW_FINDINGS.md). The original preparation instructions below are retained for provenance.

Updated November 27, 2026. The owner asked to combine all remaining reviewer work into one package per person. Both candidate-selection submissions and qualitative interface feedback are already received. Do not ask for another selection task or interface walkthrough. See [selection findings](SELECTION_REVIEW.md), [interface feedback](INTERFACE_REVIEW_FEEDBACK.md), and the [final protocol](FINAL_REVIEW_PROTOCOL.md).

## Archived files prepared for handoff

The original handoff assigned one archive per reviewer. These are archived materials, not a new send request:

- `data/reviewer-evaluation/2026-11-27-final/Casework_reviewer1_final.zip`
- `data/reviewer-evaluation/2026-11-27-final/Casework_reviewer2_final.zip`

These replace the earlier reading-only ZIPs as the intended handoff. The originals remain unchanged for provenance. Packages contain public source material and blank assessment fields, with no API keys, private matters, or other-reviewer responses. No application installation or API account is required.

## One response, three parts

Open `START_HERE.txt` and complete `REVIEW_RESPONSE.txt` in order. Keep the full unzipped folder together so source links work. The HTML reading option is retained through `index.html`.

1. **Part A — read the fixed choices.** Use the same three selections per question/version that the reviewer already submitted. Read only those opinion files; do not replace a selection. Complete relevance, stance, misleading similarity, passage/attribution, and effort fields. Record actual order, prior familiarity, and any partly read or unavailable text. Save Part A before opening later materials. The original HTML pages remain available as an alternative; preserve any actual JSON exports and identify the format used.
2. **Part B — inspect actual Casework explanations.** Open the recorded agent outputs and cited passages for the five- and twenty-candidate versions. Assess whether each passage supports the explanation, whose reasoning it represents, and what material distinctions or errors matter. Full opinion context is supplied separately. These additional readings occur after the discovery allowance and do not increase Part A's discoveries or replace its judgments. Failed or partial runs remain visible rather than being silently replaced.
3. **Part C — clarify remaining reference distinctions.** Answer the short source-linked questions about earlier reference suggestions. Keep uncertain or inaccessible items explicit. No agreement with another reviewer's label is presumed, and no comprehensive current-validity check is requested.

Return one completed `REVIEW_RESPONSE.txt`, with any HTML review exports if that option was used. The opinion files need not be returned. Each reviewer works independently and keeps a copy. Breaks are fine; record active reading/judgment time separately from breaks and waiting. If later material was opened early, note the exposure; do not repeat the task as a fresh independent attempt.

## Archived message that accompanied the package

> Thank you for the selections and interface feedback. I have combined the remaining review into this final package, so there is no new interface questionnaire.
>
> Please unzip the folder, read `START_HERE.txt`, and complete `REVIEW_RESPONSE.txt`. First read and rate your original fixed case choices, then save those answers. Afterward, check Casework's actual explanations against their cited passages and answer the short reference clarifications. The opinion texts and an HTML reading option are included.
>
> Please return the completed response file and keep your copy. You may take breaks. If something cannot be assessed, mark it uncertain or incomplete rather than guessing. This is the last planned review package; I may only need a brief clarification if an answer is missing or ambiguous.

## Existing feedback and discrepancies

Both reviewers like the core components and recommend reducing unnecessary text and making key functions easier to identify. This is qualitative feedback reported by Yinuo; individual transcripts and task telemetry were not supplied. It is recorded without requiring another interface session.

Reviewer 1's written ranks and named reasons include the choices missing checkbox marks in question 1/twenty and question 3/twenty. The forms preserve this reported intent and flag it. Record any correction separately. Reviewer 2's final response confirms that question 3 selection used five then twenty despite the assigned reverse order; the later reading stage used twenty then five. Do not claim successful selection-stage counterbalancing or ask for a replacement attempt. Both reviewers' relevant experience is already self-reported.

## Scope and interpretation

The human task uses frozen candidate metadata, which lacks snippets and may contain duplicate decisions. The controlled agent runs use the same frozen first-five/first-twenty pools and normal three-opinion limit. Query reformulation does not change these pools; this is not unrestricted live retrieval. Actual calls, failures, evidence, and source/code hashes remain recorded locally.

Selection is not useful-case discovery, an exact quote is not necessarily a supported explanation, and a larger list is not automatically better. Report the received judgments with their single-reviewer and source-access limits; see the final findings. Developer testing, installation, source-ID matching, and simulated failure checks stay separate from reviewer effort.

## Preserved earlier artifacts

- Original selection packets: `data/evaluation/2026-11-27/` (HTML, ZIP, and plain text).
- Returned selections: `reviews/reviewer1_selection.txt` and `reviews/reviewer2_selection.txt`.
- Normalized choices and selected source capture: `data/reviewer-evaluation/2026-11-27-selection-intake/`.
- Earlier reading-only packets: `data/reviewer-evaluation/2026-11-27-reading/`.

Do not overwrite any completed response or original package. Use a new output directory for a revised build and retain provenance. Generated packages are local artifacts under ignored `data/`; they are not included automatically in a Git checkout.
