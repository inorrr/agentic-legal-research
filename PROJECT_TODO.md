# Development Checklist

Updated November 28, 2026. This checklist supersedes the earlier overlapping midpoint task lists. The goal is a working local product, not a novel research algorithm. Historical checkpoints remain in [DEVELOPMENT_LOG.md](docs/DEVELOPMENT_LOG.md) and [MIDTERM_DEMO_CHECKLIST.md](MIDTERM_DEMO_CHECKLIST.md).

## Current status

Reviewer collection is permanently closed. Two reviewers supplied initial reviews, selections, and owner-reported interface feedback; only Reviewer 2 supplied a complete final assessment. No further reviewer input is needed. Keep the five-candidate default and preserve the original comparison unchanged.

The planned developer-owned hardening and verification are complete for this revision. Known legal-accuracy limits and release tasks remain below. See [engineering checks](docs/FINAL_ENGINEERING_CHECKS.md) for exact outcomes, including unsuccessful attempts. New fixes have developer checks, not a new legal review.

## 1. Evaluation and findings — complete within available evidence

- [x] Preserve approved questions, both preparatory reviews, 36 written selections, frozen five/twenty metadata pools, and HTML/plain-text review packages.
- [x] Capture all 18 selected source records; retain original source text, identifiers, and hashes.
- [x] Record six genuine paired agent attempts with equal maximum three-opinion allowances. Preserve the token-limit failure and duplicate JJV outputs without quality reruns.
- [x] Normalize Reviewer 2's complete response: 18 rated slots / 15 unique opinion records, ten explanation assessments, and seven qualified reference responses.
- [x] Separate exact quote integrity from explanation support. Record Griffin's material sequence error and other source/attribution qualifications without editing reviewer judgments.
- [x] Summarize all questions and self-reported effort. Both conditions yield 8/9 relevant selections; no general winner, comprehensive recall, causal speed gain, or final inter-reviewer agreement is established.
- [x] Record both reviewers' interface feedback without requesting another walkthrough.
- [x] Prepare an [example-first final outline](docs/FINAL_DEMO_OUTLINE.md) using the delayed-search authority contrast and Griffin's actual source.

Evidence: [final findings](docs/FINAL_REVIEW_FINDINGS.md), [paired runs](docs/PAIRED_AGENT_RUNS.md), and [selection findings](docs/SELECTION_REVIEW.md). Source-access limits and unresolved legal interpretations remain limitations, not requests for more reviewer work.

## 2. Product changes in response to findings

- [x] Separate source facts/reasoning from comparisons/limitations and associate each analysis point with same-case source passages. Retain exact-text checks and explicit attribution; semantic support remains unverified.
- [x] Include available factual/disposition context alongside query-matched evidence. Use captured Griffin text as a selector diagnostic without replacing the evaluated output.
- [x] Group duplicate decisions conservatively; retain original source records, separate opinions, and known aliases across rounds.
- [x] Reuse already-read evidence and reserve capacity for finalization within existing model/source limits.
- [x] Reduce repeated interface text, expose Evidence/Save/Export actions, show source previews, and retain visible data-sharing permissions and actionable errors.
- [x] Preserve older round rendering and independent saving versus relevance feedback.
- [x] Add bounded recovery from structurally invalid model output, inspect a recorded live diagnostic, and verify the revised point-to-passage interface. The live check returned three results; correction was exercised in automated tests, not needed in that live run. Mixed-PDF attribution remains unresolved.

## 3. Engineering verification

- [x] Verify the earlier published revision from a fresh Git checkout; retain its exact commit and historical test counts separately.
- [x] Install current allowlisted source in a separate directory with fresh Python/npm dependencies and fresh official-PDF downloads. Run tests/build/launcher and local HTTP scenarios. This is a source copy, not a final published Git checkout.
- [x] Directly exercise three local browser rounds, evidence inspection, saving independently, adding/removing feedback, history navigation, and reload persistence.
- [x] Directly observe a simulated uncached CourtListener failure, retained history/collection, CSV download, and recovery after a new round. Record browser observations separately from API/unit checks and use zero external provider calls.
- [x] Kill an isolated server during a synthetic source request, restart, and verify prior work and the request ledger survive; same-ID retry completes and subsequent retries are idempotent. Unfinished rounds are not resumed.
- [x] Refresh the installation runtime fingerprint and full-suite results: 289 backend tests, nine frontend checks, build, and launcher passed. The final card-preview correction received new builds and a direct browser check.
- [x] Complete current-source credential/link and baseline-preservation audits. This does not audit remote history or final video frames, or authorize publication of raw reviewer material.

Automated Playwright could not create a page because macOS denied Chromium bootstrap; no automated browser pass is claimed. Direct browser QA above is separate. Details: [FINAL_INSTALL_CHECK.md](docs/FINAL_INSTALL_CHECK.md), [FINAL_ENGINEERING_CHECKS.md](docs/FINAL_ENGINEERING_CHECKS.md), and [SOURCE_FAILURE_CHECK.md](docs/SOURCE_FAILURE_CHECK.md).

## 4. Release and final presentation

- [x] Document the implemented stack, supported runtime, locked dependencies, and local/cloud data flows.
- [x] Add [third-party notices](THIRD_PARTY_NOTICES.md) and a dated, qualified [comparison with existing tools](docs/EXISTING_TOOLS_COMPARISON.md).
- [x] Reconcile active status/handoff documents with the verified revision.
- [x] Owner selected the [MIT License](LICENSE) on November 28, 2026. Added the standard license with Yinuo Zhao's copyright notice; third-party materials retain their own terms.
- [ ] Resolve source-provider access/distribution requirements appropriate to the intended release; a personal working token does not establish product distribution terms.
- [x] Record the supplied final requirements: about 3½ minutes; problem, technology, code, working demo, risks; final video in K15, repo in J15, midpoint H15 unchanged. See [final submission](docs/FINAL_SUBMISSION.md). No deadline or final URL has been supplied.
- [ ] Record the final video: open the actual revealing passage, show implemented fixes, summarize every assessed question, and identify the demonstrated revision.
- [x] Publish implementation `33d373d` to the intended public remote and verify its exact clean Git checkout. All 289 backend/nine frontend checks, build, import, HTTP scenarios, failure/recovery, and launcher passed. See [published check](docs/FINAL_PUBLISHED_CHECK.md).
- [ ] Record/upload the final video, add its real URL to the README and K15, and verify H15/J15 remain correct. No placeholder final link.

See [RELEASE_READINESS.md](docs/RELEASE_READINESS.md). Existing Demo 1 remains an incomplete prototype recording. Local implementation/testing does not imply publication or course submission.

## Implemented foundation and retained behavior

- [x] React/TypeScript UI, FastAPI backend, SQLite persistence, local official-PDF corpus, and authenticated CourtListener search with lazy opinion reads.
- [x] Explicit source/court/date filters; optional model assistance; bounded single-agent search/read loop; unlimited user-started rounds subject to per-round and provider limits.
- [x] Matter/round history, optional revisable feedback and reasons, separate saved-case collection, and protected CSV export.
- [x] Local display/summary preferences, browser-managed downloads, matter deletion, server-side credentials, and separate source/model consent. No telemetry service is implemented.
- [x] Persistent source cache/request ledger, missing-text expiry, provider error handling, request-ID idempotency, and automated constraint/state/export tests.

## Deferred product work

Known accuracy work: segment mixed majority/concurrence PDF pages and verify claim attribution. The live Houghton diagnostic still misattributes concurrence reasoning to the court; source linking alone does not fix it. Broader live coverage and pagination checks beyond sampled questions; stronger factual/holding verification; subsequent-treatment/citator coverage; source-cache cleanup/refresh controls; settings reset; credential keyring setup; large local-corpus indexing; and packaging across more operating systems. These are documented limitations/extensions, not reasons to reopen the reviewer study. Arbitrary global preference learning is deferred; current settings are explicit and matter feedback stays matter-specific.

## Potential extension: research monitoring

- [ ] Explore an opt-in **Watch this research** feature after the core workflow and reviewer evaluation: notify lawyers when CourtListener indexes new results for a saved query or new material cites a saved case. This is a potential extension, not a midpoint requirement or implemented capability.

Start with CourtListener's native email alerts as a lower-infrastructure option. If in-app notifications prove useful, assess a separate reachable HTTPS webhook receiver and queue, endpoint protection, duplicate-event handling, and delivery when the local app reconnects. Keep the existing loopback app private. Users should be able to pause or delete watches; incoming results should link to the originating matter for review without automatically changing its filters or saved-case collection. Optional agent analysis should require consent and retain per-run usage budgets; receiving an alert alone should not trigger paid model calls.

Confirm provider access, alert limits, and any service/hosting costs before implementation. Monitoring needs an explicitly approved ongoing date window; never silently extend a matter's fixed cutoff. Search alerts use keyword queries. Citation notifications are leads for review, not verification of negative treatment or current law. Webhooks do not replace interactive search or guarantee that cached opinion snapshots are refreshed.

Provider references, consulted 2026-11-14: [Alert APIs](https://wiki.free.law/c/courtlistener/help/api/rest/v4/alerts), [webhook setup](https://wiki.free.law/c/courtlistener/help/api/webhooks/getting-started), and [webhook events and terms](https://wiki.free.law/c/courtlistener/help/api/webhooks/about).

## Later, only after the core works

Automatic memory suggestions; selective clarification; local models; desktop installers; configurable export folders; memos; advanced comparison; citation graphs; collaboration.
