# Final engineering checks

November 28 update: implementation `33d373d` is published and its [clean Git checkout](FINAL_PUBLISHED_CHECK.md) passed. The fingerprints and diagnostic findings below preserve the preceding engineering checkpoint.

Updated November 27, 2026. These changes follow the [frozen reviewer findings](../evaluation/FINAL_REVIEW_FINDINGS.md). The original candidate lists, source captures, six agent runs, and reviewer submissions remain unchanged. No further reviewer input is requested, and the revised product has not received a new reviewer assessment.

## Implemented changes

| Finding | Change | What it establishes |
|---|---|---|
| Authentic quotations accompanied inaccurate explanations | New results separate source facts/reasoning from comparisons/limitations. Every point carries same-case evidence IDs and a model-supplied attribution. | Reference structure and exact source text are checked; factual entailment, attribution in mixed text, and legal correctness still need inspection. |
| Query-ranked excerpts could omit critical facts or disposition | Section selection includes available factual and disposition context alongside a query match. | A diagnostic on captured Griffin text now includes the actual search sequence for two ordinary queries. This does not prove a model will interpret it correctly. |
| Duplicate JJV source records used reading/output capacity | Conservative grouping requires agreeing court, date, normalized full caption, and a shared numbered citation, with compatible lead/combined opinions. | Original records/opinion text remain intact; missing or conflicting metadata stays separate. Known aliases are not presented as new decisions. |
| Rereads and retrieval exhausted round capacity | Task-local read reuse and token/context/tool/time reserves favor completion from already delivered evidence. One correction may repair invalid structured output using the same sources, only within remaining limits; valid cases survive failures. | Existing hard limits and default five candidates remain. Deterministic tests cover correction; the successful live probe did not need it. Completion is not guaranteed. |
| Dense interface hid important actions | Compact search controls, visible provider permissions, concise source previews, direct Evidence/Save/Export controls, and point-to-passage navigation. | Old rounds remain readable. Essential sharing disclosures and error guidance remain visible. |

The independent code review identified actual adapter scope names missing from the separate-opinion guard and an overbroad “Court reasoning” UI heading. The correction uses actual scope values and the neutral heading “Source reasoning.” This does not turn model-supplied attribution into independently verified attribution.

## Direct browser observations

These were interactions through the browser, not assertions against returned HTML. They used isolated test workspaces and the current built UI; the owner's research and existing servers were untouched.

| Workflow | Observed |
|---|---|
| Official-PDF local search | Created the synthetic backpack matter; three real cases returned; Gant passages and official source link opened. |
| Saving versus feedback | Saved Gant while relevance remained unselected; then entered an optional relevance reason. |
| Repeat search and history | Round 2 showed the reason in its activity; round history, selection, and feedback survived reload. Clearing feedback and starting round 3 retained the saved case. |
| Simulated CourtListener failure | A fresh uncached query produced a visible failed-round message. Previous round and saved collection remained accessible. |
| Export during failure | CSV was downloaded through the UI and its single original saved record verified. |
| Simulated recovery | The same query completed in a new round; all three rounds and the original saved case persisted after reload. The source viewer labeled the returned fixture as synthetic. |
| Recorded model-output playback | Three actual structured results rendered in an isolated workspace. A point-to-passage button focused the exact second Houghton excerpt; saving left feedback unselected, survived reload, and reopened the structured inspector. No new provider call occurred in this browser check. |

Outage traffic used injected HTTPX transport, with zero external CourtListener requests and zero model calls. Supplementary HTTP checks recorded one failed attempt / zero cache hits and two recovery attempts / zero cache hits. The visual observations and supplemental API assertions are recorded separately.

Evidence is under `data/release-validation/2026-11-27/`: `browser-outage-check.json`, `local-browser-check.json`, `model-browser-check.json`, screenshots, and the downloaded CSV. A limitation-only model result initially displayed its entire explanation on the card; a one-line fallback correction now shows the concise limitation, verified after rebuilding/reloading. Browser-record hashes identify the relevant files at each checkpoint. This is developer QA, not a reviewer usability session.

## Installation and process interruption

[FINAL_INSTALL_CHECK.md](FINAL_INSTALL_CHECK.md) records fresh dependencies, fresh official-PDF downloads, runtime manifests, automated checks, launcher checks, and three local HTTP scenarios. It is an explicit current-source copy, not a clean Git checkout of a final published commit. The earlier published-checkout record remains separate.

An additional automated test kills a real isolated server after its synthetic source request enters transport, then starts it again. Earlier history, saved cases, and the source-request ledger survive; retrying the same request ID completes once and later identical retries return the saved result. The unfinished round itself is not persisted or resumed. This does not guarantee exactly-once external billing across process termination.

## Model integration and final check status

The first post-change live integration attempt used the reused public purse scenario and local official PDFs. It made five model calls (15,035 input / 973 output tokens) and failed closed at final evidence validation, publishing no explanations. Its report is retained at `data/live-checks/20261128T034716.json`. It is a failed developer integration check, not an erased or replaced evaluation result.

The recorded follow-up completed with three results, nine analysis points, and six source passages: five model calls, four tools, 15,031 input / 881 output tokens, and 22.582 seconds. Actual response points match the stored results; every cited ID belongs to delivered evidence for the same case and the returned text matches it. The report is `data/live-checks/20261128T040614201532.json`; `model-integration-check.json` records the audit. This reused public local-PDF scenario is a developer integration check, not a new CourtListener test or reviewer comparison. It did not invoke correction; recovery is covered by deterministic tests. The first failure's exact cause remains unknown because its report did not contain the raw final answer.

**Observed remaining accuracy issue:** Houghton's second reasoning point attributes a passage to the court, but it continues Justice Breyer's concurrence. The captured page includes both the majority's closing holding and the concurrence; its scope is explicitly not opinion-segmented. The source inspector exposes the boundary, but structural reference checks do not resolve this attribution. Preserve the output and report this limitation; do not describe the revised model as legally validated.

| Final engineering check | Result |
|---|---|
| Backend suite in fresh environment | 289 passed, including interruption/restart and grounding/correction behavior; one existing TestClient/HTTPX deprecation warning |
| Frontend unit checks | Nine passed |
| Production build | Passed; repeated after the final one-line card-preview change |
| Installation/launcher/import | Passed within the scope recorded in docs/validation/FINAL_INSTALL_CHECK.md |
| Independent code review | No blocking regression after the adapter-scope and UI-label fixes; mixed-PDF attribution remains a known limitation |
| Artifact preservation | Canonical complete reviewer response, all 96 baseline files, and both final ZIPs unchanged |
| Credential scan | Zero configured credential matches across 123 prospective source/docs/review files; zero matches in the 115-file installation copy |

The final runtime-source SHA-256 is `346265caeb4d8ae4f9cce3cc15a7e91c247bee1b1cb816433fe5158da5d93e60`. Backend and frontend unit tests preceded only the last card-preview fallback change; that one-line frontend change was verified by TypeScript/Vite builds in both environments and direct browser reload. Backend code did not change afterward. The runtime fingerprint includes backend/frontend/scripts/examples; later status-only documentation edits do not alter it. No remote-history or video credential audit is implied.

## Verification limits and remaining release tasks

- Automated Playwright tests could not start a page because macOS denied Chromium's process bootstrap. No automated browser-workflow pass is claimed. Direct browser observations above are separate.
- The owner selected the [MIT License](../../LICENSE) on November 28, 2026. [Third-party notices](../../THIRD_PARTY_NOTICES.md) record the separate source-access/distribution qualifications.
- Published-implementation checkout verification is complete; see [the clean-checkout report](FINAL_PUBLISHED_CHECK.md).
- Broader retrieval/citator coverage, automatic memory, webhooks, and extra providers remain deferred.
