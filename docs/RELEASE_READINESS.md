# Release readiness and remaining decisions

Updated November 28, 2026. Implementation `33d373d` is published as a normal descendant of the existing public branch and its clean Git checkout passed. A later documentation-only commit records those results. Local Git metadata is still older/read-only; verify the actual remote head before any future publication.

No further reviewer input is required. One complete final reviewer response is available, with scope and source-access limitations preserved in [final findings](FINAL_REVIEW_FINDINGS.md). Do not reopen collection or claim that later developer fixes were reviewed by either person.

## Developer-owned completion checks

| Work | Required evidence / completion condition |
|---|---|
| Explanation and evidence fixes | Source-linked points, improved context selection, and bounded completion changes are implemented; bounded recovery and final checks are complete (289 backend / nine frontend checks and build). The follow-up live probe completed without correction; mixed-PDF Houghton attribution remains unresolved. Deterministic reference checks do not establish legal entailment. Preserve original evaluation runs. |
| Duplicate decisions | Conservative identity grouping and focused checks are implemented; preserve distinct opinions and avoid merging merely similar names. Default five remains. See [engineering checks](FINAL_ENGINEERING_CHECKS.md). |
| Interface clarity | Direct CUA browser interaction observed the local three-round workflow, source inspection, independent saving/feedback, reload persistence, and feedback removal. CSV export was observed in the outage workflow. Recorded actual model-output playback also verified structured point-to-passage navigation, saving, and reload; it made no new model call in the browser. |
| Installation | The historical [source-copy check](FINAL_INSTALL_CHECK.md) and the newer genuine [published Git-checkout check](FINAL_PUBLISHED_CHECK.md) both passed within their documented scopes. The latter verifies implementation `33d373d` with fresh dependencies/import and README checks. |
| Failure and recovery | **Direct browser check completed:** uncached simulated failure, visible error, retained history/saved collection, UI CSV download, new recovered round, and reload persistence. Zero external source/model calls. See [source failure evidence](SOURCE_FAILURE_CHECK.md); HTTP and automated evidence remain separate. |
| Secret/data audit | Completed current-content scan: 123 prospective source/docs/review files and 115 installation-copy files contain neither configured credential. The final 117-file published implementation manifest was also verified; raw responses and reviewer-derived working records are excluded. Exclude credentials, private matters, runtime databases, caches, and full imported corpora. A clean present tree is not by itself a clean history or video audit. |
| Attribution | [Third-party notices](../THIRD_PARTY_NOTICES.md) now records source provenance and the locked dependency inventory. Preserve required upstream notices in any distributed bundle. |
| Product comparison | [Existing-tools comparison](EXISTING_TOOLS_COMPARISON.md) records official capabilities and unknowns. No performance or novelty claim against untested products. |
| Final presentation | Use [the example-first outline](FINAL_DEMO_OUTLINE.md), actual source passages, all-question results, exact demonstrated revision, and honest remaining limits. The supplied final target is about 3½ minutes; see FINAL_VIDEO_SCRIPT.md and FINAL_SUBMISSION.md. |

The browser findings above are recorded in `data/release-validation/2026-11-27/browser-outage-check.json` and `local-browser-check.json`, including tested code hashes, screenshots, and the downloaded CSV. They are developer observations, not another reviewer assessment. Playwright could not launch a page because macOS denied Chromium's process bootstrap; no automated browser-workflow pass is claimed.

The initial failed live diagnostic and the later structurally successful run are both preserved; successful engineering checks do not establish legal accuracy. Latest actual outcomes and counts belong in [FINAL_ENGINEERING_CHECKS.md](FINAL_ENGINEERING_CHECKS.md), [VALIDATION.md](VALIDATION.md), and the [development log](DEVELOPMENT_LOG.md).

## Owner decisions and external arrangements

These do not stop local engineering work.

- **Project license:** No project LICENSE is present at this checkpoint. MIT was proposed but not selected. Add the owner's chosen license before representing the source as released under it. Dependency licenses do not license Casework's original code.
- **CourtListener product access:** The [current terms](https://wiki.free.law/c/terms/courtlistener/courtlistenercom-terms-of-service-and-policies) direct product/team users to Free Law Project about commercial arrangements. Existing personal access does not demonstrate a blanket arrangement for a distributed product. Record any confirmed arrangement or clearly delimit personal-source setup; do not promise universal free production access. No outreach or account change is performed by this checklist.
- **Publication and submission:** Implementation publication and exact published-checkout verification are complete. The final video URL/submission remains pending. Confirm actual remote state before any subsequent push/release. The application repository is `https://github.com/inorrr/agentic-legal-research`, not the course assignment remote. Publish or submit only when requested; then verify a clean checkout of that actual published revision rather than substituting the current-source-copy check.
- **Final delivery:** The owner supplied about 3½ minutes covering problem, technology, code, working demo, and risks; final URL goes in K15, repo remains J15, midpoint remains H15. The deadline and actual final recording URL are still absent. Source publication is now authorized; video placement waits for the actual URL.

## Source and distribution boundaries

CourtListener's automated-client rules make credential owners responsible for requests, forbid credential pooling and limit evasion, and require honest attribution. Casework must not imply that Free Law Project produced or verified its model analysis. Each installation uses its own access; never distribute a shared token. These statements summarize the [official terms](https://wiki.free.law/c/terms/courtlistener/courtlistenercom-terms-of-service-and-policies), not a determination of a particular account's contractual entitlement.

The public source distribution should contain code, synthetic scenarios, seed metadata, source links, and selected evaluation summaries. Full opinion/PDF captures, reviewer packages, databases, and cached queries remain local ignored artifacts unless a separately reviewed distribution is intended. Document visibility does not automatically establish permission to redistribute every embedded work.

The optional slide builder is separate from the app installation. It uses presentation libraries and system fonts not included in the application lockfile. In particular, PyMuPDF is offered under AGPLv3 or commercial licensing; do not silently add it to a packaged application or assume the proposed MIT license covers it. See [third-party notices](../THIRD_PARTY_NOTICES.md) for sources and limits.

## Deferred scope

Automatic memory, webhooks/monitoring, extra providers, desktop installers, configurable export directories, memos, advanced comparison, citation graphs, collaboration, and local models remain optional future work. They are not prerequisites for demonstrating the reviewed core product.
