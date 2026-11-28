# Final demo outline — about 3½ minutes

Updated November 28, 2026. The owner supplied the final format: **about 3½ minutes**, covering the problem, technology, code, a working demonstration, and main risks/limitations. Use the [timed final script](FINAL_VIDEO_SCRIPT.md). The midpoint's 4:10 script remains historical and does not set the final timing.

The project remains Yinuo Zhao's individual project. Reviewer collection is closed. Use the complete [final findings](FINAL_REVIEW_FINDINGS.md), the preserved original runs, and the later [engineering checks](FINAL_ENGINEERING_CHECKS.md) without implying that the revised product received another legal review.

## Main recording sequence

| Time | Purpose | Concrete screen/action |
|---|---|---|
| 0:00–0:35 | Introduce Casework, explain lawyers' research task, show one revealing failure | Previously recorded Houghton explanation → associated excerpt → explicit concurrence boundary |
| 0:35–1:00 | Explain technologies and data flows | React/TypeScript, FastAPI, SQLite, CourtListener, optional GPT-4.1 mini; local official-PDF fixtures distinct |
| 1:00–1:45 | Show the technically important implementation | `main.py` → `search()`; `research_agent.py` → `AgentLimits`, `run_research()`, `_validate_analysis()` |
| 1:45–2:45 | Demonstrate current functionality | Fresh local backpack search → Gant evidence → save independently → optional feedback → Search again → activity → CSV |
| 2:45–3:30 | State measured evidence and practical limits | One-reviewer comparison table, engineering checks, source/attribution/quota/current-law limitations, repository README |

Do not demonstrate every feature. Screen actions belong inside the timing, not after the narration. Use the [script's code map and preparation steps](FINAL_VIDEO_SCRIPT.md#code-map-and-recording-preparation) to avoid browsing for files during the recording.

## Opening example: an inspectable error that remains

Use the actual recorded output from `data/live-checks/20261128T040614201532.json`, available in the prepared local playback workspace `data/release-validation/2026-11-27/model-ui-playback/`. Label the screen **Previously recorded model output**. This is a later developer diagnostic using a reused public local-PDF scenario, not the frozen reviewer experiment or a model call happening in the video.

Houghton's second reasoning point attributes a passage to the court, but `us_scotus_1999_houghton:p13:e2` continues Justice Breyer's concurrence. The preceding excerpt, `p13:e1`, contains both the closing majority holding and the explicit concurrence boundary. Show the actual text and point-to-passage navigation. A genuine source reference can accompany wrong attribution; the revised interface makes inspection easier but does not solve semantic accuracy.

Do not modify the stored output, substitute a cleaner answer, or infer legal-quality improvement from a successful API response. The first post-change live attempt failed validation and remains recorded. The later successful run returned three cases, nine points, and six passages; its correction path was not invoked. Deterministic tests cover that path.

## Working demo boundaries

The one-minute interactive segment uses a new disposable workspace with the six official PDFs and cloud assistance off. Search, source inspection, feedback, repeat rounds, saving, and export are actual UI actions. State this source scope aloud. The product also supports broader CourtListener U.S. case search, whose existing live integration checks are separate from this local demonstration.

Saving is independent of relevance feedback. Relevant contrary authorities can be retained. Show the feedback reason in the next round's activity rather than claiming that a changed query proves improved legal relevance. Earlier rounds and saved cases remain available. Unlimited user-started rounds still have per-round and provider limits.

Recorded model output and a fresh local search must remain visibly distinct. Do not present an old round as newly generated, hide a failed round, or imply no information leaves the device when cloud/source calls are enabled.

## All-question evidence summary

Keep this table legible on screen during the findings segment; only the concise overall result needs narration. The detailed [reviewer findings](FINAL_REVIEW_FINDINGS.md) remain in the repository.

| Question | Reviewer 2: relevant selected, five / twenty | Original agent five | Original agent twenty |
|---|---|---|---|
| Consent | 2/3 / 2/3 | Two outputs for one JJV decision; explanations flagged | Token stop; zero outputs |
| Inventory | 3/3 / 3/3 | Three outputs with reasoning/completeness concerns | One output; full-opinion support unverified by reviewer |
| Delayed search | 3/3 / 3/3 | Griffin factual error; Fenimore rated supported with separate source qualification | Griffin factual error; Rodriguez framing concern |
| Total | **8/9 / 8/9** | Five candidate metadata records per search | Twenty metadata records in the frozen comparison |

Only Reviewer 2 completed the final assessment: 18 rated slots representing 15 opinion records and ten assessed explanations. Eight explanations received partial/overstated assessments, one was rated supported, and one could not be fully verified. Citation ratings cover ten output groups; all 28 passages passed separate exact-text engineering checks. These are different measures. Two reviewers supplied preparatory reviews/selections and owner-reported interface feedback, not two complete final assessments.

This small descriptive comparison does not establish a general list-size winner, comprehensive recall, a causal speed gain, or final inter-reviewer agreement. Keep the default five candidates. Three final results and three opinions read are separate bounds.

## Backup example for questions or a longer presentation

The original delayed-search comparison offers a different revealing contrast. Reviewer 2 selected Dowl and Reaves from twenty, both rated contrary; five yielded Griffin and Courtney, both rated mixed. Fenimore appeared in both. All three selected cases were relevant in each condition. Mixed cases contain contrary reasoning, so this is a difference in selected authorities, not proof that five missed all adverse authority.

The original Griffin explanation is the clearest reviewer-identified factual failure: it describes a delayed search after towing, while the captured opinion describes a parking-lot search followed by towing and a later warrant. Use the unchanged `data/reviewer-evaluation/2026-11-27-final/agent-runs/delayed_station_search_20/round.json` beside its captured opinion if asked. This backup material is not an additional segment to squeeze into the 3½-minute recording.

## Reliability claims and delivery

The recorded checks passed 289 backend tests, nine frontend checks, and the production build. Direct browser observations cover local rounds, source inspection, independent saving/feedback, CSV, persistence, and simulated outage/recovery. Automated Playwright could not create a page; do not claim it passed. See [engineering checks](FINAL_ENGINEERING_CHECKS.md) and [installation record](FINAL_INSTALL_CHECK.md) for exact revisions and the distinction between a working-tree source copy and a published Git checkout.

- [x] Final duration and required content supplied; timed script prepared.
- [x] Complete available reviewer findings and preserved failures identified.
- [x] Working local workflow and recorded-model playback distinguished.
- [ ] Rehearse the actual screen actions and narration near 3½ minutes.
- [ ] Show the verified published repository revision; inspect the recording for private matters, credentials, and reviewer contact details.
- [ ] Record/upload the final video and verify its viewing access.
- [ ] Place the new final URL in **Project Final (Video), K15**; verify repository link **J15** and leave midpoint video **H15** unchanged.

No final video URL or completed roster submission is claimed yet. The final repository/README requirements are in the [official project specification](https://onexi.org/project.html#deliverable-3-final-project). Private course/email URLs are not reproduced here.
