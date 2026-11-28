# Recorded five-versus-twenty agent runs

Recorded November 27, 2026. These are six genuine first-attempt runs of Casework's existing research agent with the configured model, using the approved questions and frozen CourtListener candidate lists. They provide the actual explanations for the final reviewer package. No reference labels or reviewer choices entered the model inputs, and no unfavorable output was rerun.

| Question | Candidates | Run status | Distinct source records read | Explanations returned |
|---|---:|---|---:|---:|
| Consent / locked briefcase | 5 | Completed | 2 | 2 |
| Consent / locked briefcase | 20 | Partial: observed token limit | 3 | 0 |
| Inventory / closed box | 5 | Completed | 3 | 3 |
| Inventory / closed box | 20 | Completed | 1 | 1 |
| Delayed station search | 5 | Completed | 2 | 2 |
| Delayed station search | 20 | Completed | 2 | 2 |

Ten explanations cite 28 passages. Every explanation matches the actual final SDK response; all cited passages match source opinion identities, hashes, and exact offsets. These checks establish faithful evidence handling, not whether the passages support the model's interpretation. Reviewer 2's final Part B assesses all ten explanations: only Fenimore/five receives unqualified support, eight receive partial/overstated assessments, and Ingram/twenty cannot be fully verified from the reviewer's available context. Cited-passage judgments apply to ten output groups (five supported and five partially supported), not 28 individually rated passages. These submitted assessments remain separate from the exact-text checks. Independent source checks retain a factual qualification even for the reviewer-supported Fenimore item; see the final findings. Reviewer 1's final assessment is unavailable and reviewer collection is closed. See [final findings](FINAL_REVIEW_FINDINGS.md).

The consent/five run returned JJV and J.J.V. as separate source records. Reviewer 2 identifies these as two records of the same decision; source-identity checks and any reviewer metadata corrections are recorded in the final findings. Preserve both frozen outputs and do not count them as two distinct decisions. The consent/twenty run returned no final explanation after the normal observed-token threshold, so its explanation support is not assessed. More candidates did not guarantee a completed answer. No legal-quality winner is established.

## Controls and limits

Both conditions use the same facts, stated position, filters, empty history/feedback, metadata order, model, and normal execution limits. Five is an exact prefix of twenty. The source adapter returns that fixed pool regardless of later query changes; requested queries are recorded. This evaluates selection and explanation from a frozen pool, not unrestricted live retrieval or comprehensive recall.

The stated position is appended verbatim to facts because the product has no separate position field. Both conditions receive the same additional notice explaining the frozen pool. The normal maximum remains three distinct opinion reads and three outputs, six model calls, eight tools, a 90-second deadline, and existing token/context controls. Rereading the same opinion is possible; source-record counts are not verified unique-decision counts.

Eighteen opinion records were already cached during human-packet preparation. Cache state is hidden from candidate metadata; later runs may reuse additional earlier captures. Actual source usage is reported separately. One run per condition is descriptive and stochastic, not a replicated experiment.

## Actual usage and provenance

- Configured model: `gpt-4.1-mini`; actual response model: `gpt-4.1-mini-2025-04-14`.
- 28 model calls; 124,696 input tokens and 2,560 output tokens.
- 3 CourtListener requests and 14 cache hits during these runs.
- No monetary estimate is reported without a verified pricing basis.

Files are under `data/reviewer-evaluation/2026-11-27-final/agent-runs/`. The predeclared plan, aggregate manifest, per-run transcripts, rounds, source snapshots, requested limits, code hashes, model identifiers, and verification report remain available. All six runs, including the partial result, are included in both final packages. Original human selections and prior snapshots remain unchanged.

Reproduce with `scripts/run_reviewer_agent_comparison.py` only when a new run is needed, using explicit provider opt-ins and a new output directory. Existing results should be retained rather than overwritten. See [scripts documentation](../scripts/README.md), [final protocol](FINAL_REVIEW_PROTOCOL.md), and [handoff](REVIEWER_HANDOFF.md).
