# Development Log

## 2026-11-13 — Product scope and repository scaffold

### Decisions and changes

Replaced the research-experiment framing in README, proposal, todo list, and midpoint checklist with a working local-first product plan. Kept faculty feedback files unchanged. Added architecture, development instructions, decision record, attribution, and root AGENTS.md for continuity.

Created React/TypeScript/Vite frontend and Python/FastAPI backend. The only API is GET /api/health; the frontend shows scaffold status and checks it through the Vite proxy. No model calls, real search, persistence, settings, memory, or exports are implemented. Added ignored runtime-data directory, placeholder environment configuration, Python manifest, exact-version Python dependency snapshot, npm manifest/lock, and backend smoke test.

### Checks performed

- Installed backend in project .venv on Python 3.14.0/macOS arm64.
- Installed frontend on Node 22.20.0/npm 10.9.3 using /tmp/legal-research-npm-cache after the default cache was unwritable.
- `python -m pytest backend/tests`: 1 passed. Dependency warning: Starlette TestClient deprecates its HTTPX integration; revisit the test transport on the next dependency update.
- `npm run build`: TypeScript check and Vite production build passed.
- Started both development servers and verified the frontend HTML and proxied /api/health over HTTP; stopped the processes afterward. No visual browser review performed.
- Python source/manifests parsed successfully; local Markdown links checked.
- npm reported zero vulnerabilities in the installed dependency tree at installation time. This is not a security audit.

The Python version snapshot is platform-specific and has no hashes; compatibility with the planned Python 3.12 minimum and other operating systems has not been tested. Clean-checkout reproduction remains outstanding.

### Blockers and remaining decisions

`git init -b main` failed because this environment does not permit creating `.git` in the project directory. Files were written successfully; no Git repository, commit, remote, or publication was created. The user can run that command locally. License remains unselected (MIT proposed).

Source access/terms, legal topic, court/date scope, legal reviewer, model choice, and official submission requirements remain unresolved. Do not confuse the course assignment URL in feedback_abel.md with the intended application remote.

### Next action

Validate CourtListener search and full-opinion retrieval on a small public example, document usable IDs/text/coverage/access terms in docs/DATA_SOURCE.md, then implement normalized case records and the first search → source inspection → selection → export slice. Follow PROJECT_TODO.md. No new product pivot or formal comparative study is needed.

## 2026-11-13 — Initial topic and real-source access investigation

### Decisions and changes

Selected Fourth Amendment warrantless vehicle/container searches, U.S. Supreme Court only, decision dates 1980-01-01 through 2020-12-31. Added docs/DATA_SOURCE.md documenting six primary sources, access observations, API field/identity expectations, current terms/limits/privacy, coverage boundaries, and the unresolved gate. Added six metadata-only seeds and three original synthetic scenarios under examples/vehicle_search/. Expected matches are engineering examples; no legal reviewer has been secured.

Added scripts/validate_courtlistener.py, a standalone standard-library probe separate from the application. It supports an environment token, hidden interactive token prompt, or explicit anonymous diagnostic; checks immutable scope and cluster/opinion links; rejects unsafe pagination and redirects; and saves only audit metadata and text hashes/lengths. Default budget is three requests; optional second page raises it to four. No credential persistence, model calls, retries, automatic quota management, PDF downloader, application source adapter, or corpus import was added.

Updated README, decisions, architecture source status, checklist, script/data instructions, and attribution. Faculty feedback files were not edited. No publishing, account changes, messages, or paid requests occurred.

### Checks performed and results

- Public web retrieval opened official full U.S. Reports PDFs for Ross (46 pages, Library of Congress), Acevedo (38), Knowles (7), Houghton (19), Gant (34), and Collins (31), the latter five from GovInfo. Inspected opinion text beyond syllabi and printed-page references. These are public web checks, not successful backend downloads or CourtListener API runs.
- CourtListener's volume 556 index exposed Gant's date, citation, docket, and cluster URL. Its opinion page returned a JavaScript/anti-bot screen. Browser fallback could not attach to its new tab; no browser verification is claimed.
- Reviewed current official CourtListener search/case-law/authentication/usage/terms documentation and GovInfo reuse policy. Defaults documented as 5/minute, 50/hour, 125/day; account-specific permissions and limits remain unverified.
- `.venv/bin/python scripts/validate_courtlistener.py --anonymous --output data/courtlistener-anonymous-check.json`: exited 1; one search request attempted, blocked by `dns_failure` before HTTP response.
- `.venv/bin/python scripts/validate_courtlistener.py --output data/courtlistener-auth-check.json`: exited 1; `token_missing`, zero requests. Checked only presence of the named environment variable and project `.env`; no secret was printed or written.
- `.venv/bin/python -m pytest backend/tests -q`: **24 passed** (23 synthetic probe tests and existing health test), in 0.27 seconds. Existing Starlette/HTTPX deprecation warning remains. These do not demonstrate live API access.
- Seed/scenario JSON parsed and cross-references, date windows, and page ranges checked. Frontend unchanged; no new frontend build or visual review needed for this task.

### Blockers and next action

The authenticated query → opinion-text gate is **not complete**. A personal CourtListener token and a runtime with working outbound DNS/network access are needed. Run the documented `--prompt-token` command from a terminal with source access, inspect the resulting real metadata/text fields, and exercise `--pages 2` if a next page exists within the account allowance. Do not mark credential, live pagination, API coverage, or text-path checks complete until observed.

After that, implement the normalized source adapter and first search → source inspection → selection → export slice. If access cannot be obtained, a manually curated official-PDF demonstration is possible but requires an importer and must be labeled accordingly. The six seeds alone are not exhaustive or current legal coverage. Git initialization, licensing, product-access arrangements before distribution, and legal review remain outstanding.

## 2026-11-13 — Midpoint implementation pass

### Built

Implemented the official-PDF importer and local lexical corpus, SQLite workspace/schema v1, typed matter/settings/feedback APIs, per-round snapshots, unseen-first retrieval, independent saved cases, sanitized CSV export, settings, and deletion. Added local host/origin and mutation-token checks, scoped feedback, explicit model consent, serialized mutations, explicit SQLite cleanup, and per-round request-ID idempotency.

Built the complete React workspace: scenario creation, fixed filters, case cards, source modal, positive/negative feedback and reason editing, round history/action traces, saved collection/export, settings, and responsive styles. Failed/partial model rounds display their status/stop reason rather than implying no relevant cases exist.

Added an optional OpenAI Responses tool loop with search/read tools, fixed filters, bounded calls/time/context, exact source-quote validation, sanitized errors, and usage records. Six model calls/eight tools/90 seconds maximum; observed total-token cutoff can be exceeded by one response. No live model requests were made. User selected new-key creation; secure picker unavailable, organization/project IDs not yet supplied, destination not confirmed. Do not create or write a key until the remaining setup inputs are resolved.

### Actual checks

- Direct official PDF import: six PDFs, 175 pages, 378,221 text characters. Source hashes/page provenance retained under ignored data/corpus.
- Backend suite: 60 passing tests, including 16 offline model-agent tests. Existing TestClient dependency deprecation warning remains.
- Real HTTP smoke across three synthetic matters: actual source passages, feedback-altered queries, repeated discovery, selected-case CSV, and backend-restart persistence passed. Report at data/local-workspace-smoke.json. No model calls.
- TypeScript/Vite build passed, including after frontend failure-state fixes.
- Isolated source-copy installation: new Python virtual environment from locked versions, npm ci, 60 backend tests, and frontend build passed on macOS arm64/Python 3.14/Node 22.20. Not a Git checkout or cross-platform test.
- Playwright workflow added and Chromium downloaded into /tmp/legal-research-browsers. Browser process cannot launch due to sandbox Mach-port permission denial; no visual screenshot, completed browser test, or video claimed. Tests remain available for local execution.
- Read-only review caught and fixed explicit SQLite connection closure and delete/write races.

### Documentation and next action

Updated README, development plan, midpoint checklist, architecture, data-source update, decisions, attribution, and AGENTS.md. Added OWNER_INPUTS.md, VALIDATION.md, and MIDTERM_WALKTHROUGH.md. Historical feedback files remain unchanged.

Next: obtain OpenAI organization/project IDs and confirm key destination through the credential flow, configure a supported model, run a real bounded agent scenario and inspect its evidence, then complete browser/manual verification and recording. Official course details remain unavailable. CourtListener token access, license, Git initialization/remote, legally trained review, video, and submission are still pending. The current six-case corpus is a demo dataset, not permanent product coverage. Do not call the project submission-ready or label lexical mode an LLM agent.

## 2026-11-13 — Failed-to-fetch recovery

User reported the purse example failed to fetch. Confirmed connection refused on both previous servers (5173/8000); browser had retained a page after those processes stopped. Added scripts/start_local.py and executable Start-Casework.command: build assets and serve UI/API together on 127.0.0.1:5173, with no auto-reload or separate proxy requirement. Only frontend/dist is exposed; private workspace/configuration paths remain outside the static root. Keep the user's local terminal open for a stable session.

Improved transport errors and Retry connection to preserve drafts/history, avoid replaying ambiguous failed writes, and refresh stale session tokens only after a known pre-handler rejection. Added three frontend transport tests and one static-serving/filesystem-boundary test. Backend: 61 passed. Frontend transport: 3 passed. TypeScript/Vite build passed. Real same-origin purse HTTP request completed with Houghton/Acevedo/Ross; temporary test matter removed. Browser visual verification still pending. Started a detached local launcher with logs in ignored data/local-server.log; it may still be subject to environment lifecycle, so the user-facing launcher remains the reliable local start path.

User has emailed for course requirements and awaits a response. User approved reasonable personal organization/project display names, but OpenAI assigns actual account IDs; none were supplied and no credentials were created. Proposed display names: Yinuo's Projects / Legal Research Agent. Credential setup remains separate from working local mode.

## 2026-11-13 — Credential destination preparation

User supplied the actual OpenAI organization and project identifiers in the conversation. New-key creation was previously selected; the proposed key name is Legal Research Agent. The secure picker/destination form remain unavailable. Verified the supported encrypted-key helper exists and the proposed root .env.local target is absent (not tracked; directory is not yet a Git repository). No key has been created or written. Final confirmation of the local destination is still required before creation.

Prepared local configuration so a securely saved key will be usable: the single-server launcher invokes legal_research.serve, which reads allowlisted .env.local settings inside the backend process. Explicit process values win, interpolation is disabled, symlink/nonregular targets rejected, and no secret values logged. Added python-dotenv and refreshed the dependency snapshot. Eight new configuration/server tests passed; full backend suite now 69 passed, with existing TestClient dependency warning. Tests used synthetic values only. Existing running server is not restarted until key/model configuration is ready.

After destination confirmation, use the official encrypted-key connector and helper with the user-supplied IDs; do not substitute another organization/project. Then configure a supported model and perform the bounded live test.

## 2026-11-13 — Confirmed key setup and successful live agent

The user confirmed the proposed key creation and destination. Created Legal Research Agent in the supplied Personal / Default project through the encrypted connector/helper flow. Saved the credential only to ignored `.env.local` with mode 0600, configured `gpt-4.1-mini`, and verified model access without exposing the key. Existing-key use for this project is authorized; do not recreate it. Added the missing HTTPX SOCKS dependency and refreshed the dependency snapshot.

Live testing exposed two implementation issues: model-transcribed quotations failed strict source matching, then duplicated page/snippet payloads exhausted the observed-token budget. Final responses now select validated evidence IDs; original source slices are copied into results. Search/read payloads are compact, pages remain bounded, and the agent finalizes after reading three distinct cases. Original round budgets remain unchanged. Provider failures are classified without exposing raw response bodies; client cleanup is guarded.

Successful direct public purse run: five model calls, four tools, 12,490 input / 524 output tokens, 26.8 seconds, three cases. Every excerpt was independently checked against stored page offsets. Successful foreground HTTP run: five calls, four tools, 12,372 input / 498 output tokens, 18.6 seconds, three cases, temporary workspace. Reports are ignored under data/live-checks/ and data/live-agent-foreground-http.json. These checks incurred API usage; no unsupported monetary estimate or legal-quality claim is made. Added opt-in scripts/validate_live_agent.py --live for reproduction.

All 81 backend tests passed, including 27 agent tests; the existing TestClient deprecation warning remains. The frontend production build passed during launcher startup. Earlier browser automation remains blocked; no visual test or recording was completed.

The launcher now accepts --port or chooses a free port in 5173–5183. The detached server on 5174 loaded the key but could not connect to OpenAI, while foreground execution succeeded. Stopping the old server was denied; opening Terminal from this environment was unavailable. The user must start Start-Casework.command in their own terminal and use its printed/opened URL. A synthetic demo matter in the persistent workspace contains the failed detached-server round; successful HTTP validation used disposable state.

Updated setup, architecture, attribution, validation, checklist, and handoff documentation. Next: verify the browser workflow using the local launcher, demonstrate optional feedback and a subsequent live model round, inspect interpretation against sources, then record the video. Course details, license/remote, publication and submission remain unresolved. Do not claim submission readiness.

## 2026-11-13 — Browser rehearsal handoff

User reports the app is open in their browser. Updated the recording walkthrough to reflect completed model setup, live initial checks, and the launcher's selected URL; corrected the submission-record test count. Browser-control tooling is unavailable in this session, so opening the page alone is not recorded as a successful end-to-end test. Next user check: cloud purse search, inspect evidence, save cases, give reasoned feedback, repeat search, export, and refresh to confirm persistence.

## 2026-11-13 — Broader case discovery takes priority

User stopped the demo sequence to flag the six-case database as too small. Audited the code: the limitation is real, with a fixed local corpus, SCOTUS/date validators, PDF-only evidence, and no paginated live search. Recommended live CourtListener search with lazy text retrieval/local cache; preserve the six cases as fixtures and existing workspace features.

Rechecked official provider documentation and local token presence without exposing credentials. No CourtListener token is configured. The bounded anonymous probe made one search request and received HTTP 401; it now reaches the API, so historical DNS failure is no longer the current observed blocker. No model calls or corpus downloads were made. Updated the ordered plan and source/handoff notes. Authenticated search/full-text validation is the next dependency; broader integration is planned, not implemented.

## 2026-11-13 — Private CourtListener token setup command

User obtained a CourtListener token and asked how to use it. Added scripts/configure_courtlistener.py for execution in their own interactive Terminal: hidden input, atomic owner-only .env.local update preserving existing settings, then the bounded public search/one-opinion probe (at most two source requests, no model calls). Empty/control/whitespace input and symlink/nonregular destinations are rejected; temporary secret files use an ignored .env.* name and are cleaned up. Errors never print raw provider exceptions. Failed access checks leave the entered token saved and report that access remains unverified.

Focused setup tests: **21 passed**, using only synthetic values in temporary directories and mocked network calls. Reviewed the helper and updated README, script instructions, owner inputs, and agent handoff. No real credentials were read or changed, and no live request was made in this implementation step. Wait for the user to run the command, then inspect data/courtlistener-auth-check.json and continue broader integration based on its actual result. Saving a token does not connect the app to CourtListener yet.

## 2026-11-13 — Live CourtListener integration and scope clarification

The user completed private token setup; authenticated search returned 20 records and text for one record. The first text was only 31 characters, so further checks used substantive opinions. Actual account limits were verified as 5/minute, 50/hour, and 125/day. Credentials remain local; no new credential setup is needed.

Implemented CourtListener source selection, user court/date filters, metadata-first search, bounded pagination with unseen-case preference, lazy opinion reading, and a shared SQLite source cache. Source requests and OpenAI analysis require separate browser consent. New live matters can search all available U.S. courts or selected Supreme Court/federal circuits; old local matters retain their fixed demo source. Source tools and the viewer distinguish opinion text sections from PDF pages, retain identities/hashes/offsets, and label short records and opinion types. One lead/combined or available opinion is read per case. No treatment checking or comprehensive opinion aggregation is claimed.

The first live query reported 2,851 matches and returned three cases beyond the six seeds in 8.9 seconds with four source requests. A second round with feedback and the live model used a revised query, returned three new source identities, and passed all nine exact-excerpt checks (five model calls, four tools/source requests, 20,942 input / 517 output tokens, 25.2 seconds). CSV and request-idempotency checks passed. These checks used actual external services through in-process API routes, not browser automation. Reports are under data/live-source-checks.

A workspace disconnection interrupted final review and documentation. After reconnection, completed cached identity checks and missing-text handling: a 24-hour negative cache avoids repeated unsuccessful fetches, unavailable records are deprioritized, other candidates remain searchable, and source-limit warnings survive cached reads. Positive feedback receives space even when a question is long. Positive opinion snapshots remain cached without update checking; deleting a matter does not delete shared source cache entries. Those limits are documented and reflected in the interface.

Final verification: **157 backend tests passed; 3 transport and 4 source UI tests passed; TypeScript/Vite build passed.** A third source-only round was exercised through a real temporary local HTTP server: three new source identities, three source requests and one search-cache hit, 6.7 seconds. Six excerpts matched canonical text/hash/opinion identity. Source-query filters and feedback snapshots were retained; CSV matched saved selections. Restarting the server preserved all three rounds, feedback, and selections. Same-origin UI HTML returned successfully; this does not establish rendered browser behavior. The temporary server was stopped. No further paid model check was necessary during recovery.

Clarified the product/demo distinction throughout proposal, README, decisions, plans, walkthrough, architecture/data-source notes, validation, and AGENTS.md. Product: general U.S. case discovery with source/user filters. Demonstration/evaluation topic: Fourth Amendment warrantless vehicle/container searches. Six original Supreme Court opinions: independent local fixtures, not a permanent database/topic restriction. Faculty feedback files remain unchanged.

Next user action: restart their local launcher and create a new CourtListener matter to load the updated backend/UI. Remaining work: browser demonstration, additional live questions and pagination, legal-quality review, fresh-checkout installation of this revision, official course details, license/remote, and video/submission. No publication or coursework submission occurred.

## 2026-11-13 — Candidate shortlist as demo future work

At the user's request, added a closing narration line and midpoint checklist item for testing approximately twenty candidate metadata records per model search call against the current five. Added the experiment to PROJECT_TODO.md with fixed questions/filters, bounded opinion reads and source requests, and relevance/discovery/time/usage measures. This is planned work, not a new implementation or a midpoint prerequisite; five is not a validated optimum. No runtime limits changed, live requests were made, or tests were rerun for this Markdown-only update. Next: mention the experiment during the demo's closing next steps and continue the existing browser rehearsal/recording checklist.

## 2026-11-13 — Faculty feedback follow-up and reviewer correction

The user asked to make remaining faculty-feedback items next steps, then clarified that they already have a reviewer. Updated current planning/status documents and AGENTS.md to reflect confirmed availability without claiming recorded qualifications or completed legal review. Historical log/decision entries retain their original status; this entry supersedes their earlier reviewer-availability statements. Fixture review-status metadata now says review is pending; expected cases and facts are unchanged.

Added explicit follow-up tasks for a dated existing-tool comparison, a short relevance guide, the reviewer's walkthrough, human reading/judgment/feedback/correction effort, final assessment kept separate from search-steering feedback, and actual discovery of relevant contrary cases. Retained the proposed five-versus-about-twenty candidate metadata comparison with existing opinion-reading/request budgets. Updated proposal, demo closing narration, and recording checklist; aligned both suggested timelines at approximately 3:25, subject to the unknown official limit. These are future work, not completed validation, new recording prerequisites, or a reinstated three-condition study.

No application behavior or runtime limits changed; no external requests, reviewer outreach, or publication occurred. Local documentation links and new section anchors passed checks; both fixture JSON files parsed with review-pending status. Reviewed status consistency and clarified that professional interpretation review is follow-up rather than a new browser-rehearsal prerequisite. No application tests were rerun for these documentation and descriptive-metadata edits. Next: continue browser rehearsal/recording and prepare the available reviewer's guide and walkthrough as follow-up.

## 2026-11-14 — Potential CourtListener research monitoring

At the user's request, added optional **Watch this research** monitoring to the development checklist, proposal, and demo notes. The potential feature would follow saved queries and citations, initially using native email alerts and possibly a separate HTTPS webhook receiver later. The plan covers endpoint protection, duplicate events, offline delivery, explicit monitoring dates, opt-in bounded model analysis, and provider access/cost checks. Citation alerts are not treatment verification, and webhooks do not automatically refresh cached opinion text. Included official provider references and an optional brief demo closing line.

This is planning only: no webhook endpoint, alert subscription, hosted service, or model call was created. No runtime behavior changed; application tests were not rerun for these Markdown-only edits. Existing browser rehearsal and reviewer follow-up remain the priority.

## 2026-11-14 — Recording workspace preparation

The user is preparing to record. Found older servers on 5173 and 5174 still exposing the six-case backend without CourtListener capability. Rebuilt the current frontend successfully and started an isolated recording workspace on 5175 using existing credentials and the main CourtListener cache/request ledger. Existing user matters were not modified or deleted. Runtime launch helpers and preparation reports are under ignored data/recording-session.

Health, current capability flags, and UI HTML passed local HTTP checks. A single bounded public-scenario preflight received a model response but failed at the CourtListener search tool: one model call, one tool/source attempt, 1,096 input and 26 output tokens, about 12.7 seconds, no cases returned. A separate network probe reported a CourtListener hostname-lookup failure; HTTP access to its root returned 403. This run does not supersede the earlier successful source checks with a claim of current connectivity. No browser-control connection was available; no visual verification is claimed.

Removed only the temporary preparation matter, retaining its diagnostic report, then created a clean passenger-purse matter with all-courts wording, 1900–2026-11-14 dates, zero rounds, no feedback, and no saved cases. Corrected the walkthrough's question/scope mismatch. Stopped the tool-owned recording server and verified port 5175 is free, the launcher is executable, and the persisted recording database contains one matter with zero rounds/feedback/selections. The user can launch data/recording-session/Start-Recording.command in their own Terminal on 5175. Confirm a successful live search there before recording; no further credential setup is needed. No application code changed, and the full test suite was not rerun.

## 2026-11-14 — Preserve opinion reads within the source budget

The user reported a recording round stopping at the four-request source budget. The latest round in the main workspace showed four successful metadata searches, each returning five candidates, followed by a budget failure with no opinion read. The running current server on 5175 uses the main workspace; the separate recording workspace still has zero rounds. Older servers on 5173/5174 remain stale. No user matters, rounds, feedback, selections, credentials, or source ledgers were changed.

The agent now requests an opinion read after discovery, blocks repeated metadata searches when capacity is needed for evidence, and completes with supported results when its uncached allowance is used. Known cached unread opinions remain eligible. The execution guard rechecks policy for every tool call, including unexpected multiple calls in one model response; provider failures and finalization cannot be bypassed by extra calls. Optional uncached pagination reserves capacity for up to three discovered opinions, with a distinct pagination-pause note rather than a false error. Actual provider limits and missing-text failures remain explicit. The four-request ceiling and persistent 5/minute, 50/hour, 125/day limits are unchanged.

Validation: **168 backend tests passed**, including a synthetic replay of repeated query variations, normal search-plus-three-read completion, fewer-result finalization, cached reads at zero remaining requests, empty-query refinement, sparse pagination, and same-response guard enforcement. Tests use synthetic model responses and mock HTTP sources; no live provider call or browser verification was performed for this fix. Frontend files were unchanged, so the earlier successful build was retained. Next: restart the user's launcher to load the backend changes, open its displayed URL (currently 5175), and start another round before recording. Existing failed rounds remain as honest history.

## 2026-11-14 — Demo 1 link and credential audit

Added the user's video link, https://youtu.be/doyNzaxG2VA, near the top of README and to the midpoint submission record. Labeled it **Demo 1 — work in progress**, explicitly stating that the product is still incomplete. The video itself was not reviewed, and adding its link does not establish completed checklist steps or course submission.

Credential audit found no configured OpenAI key or CourtListener token in 66 tracked/current working files, all 66 local Git blobs (including any unreachable objects), the one local commit object, or the three built frontend files. Exact raw-value and Base64 comparisons ran in memory without printing credentials. An independent token/private-key/credential-URL scan found only synthetic test values. The tracked .env.example contains blank credential fields; no runtime database is tracked. The real .env.local is untracked, ignored, and owner-only (0600). Backend/bootstrap/frontend configuration review found no provider-key exposure to the browser.

GitHub metadata confirms the repository is public. Its sole advertised branch/ref, main at af10428460cc920e0c619bf22215392d602494be, matches the scanned local commit. This audit covers repository files/history and the local frontend build, not video frames, external logs, or credentials in unrelated locations. No credentials were changed or revoked. Markdown/diff checks passed; no application tests were rerun for this documentation-only step. These documentation edits and the previous budget fix remain local and uncommitted; no push occurred. Next: commit and publish the intended changes, then record the demonstrated/submitted commit accurately.

## 2026-11-14 — Authorized publication handoff

The user requested a push of the pending changes: Demo 1 link and incomplete-product label, opinion-reading budget fix and regression tests, and associated planning/handoff updates. Final review found no publication blockers; the earlier 168-test backend result applies to the unchanged code. README now identifies the existing public repository and retains the pending-license limitation.

Local Git metadata is read-only in this session. Publication therefore uses GitHub's Git-data API with the existing main commit as parent and an expected-head check, without force-pushing or rewriting history. This leaves the local working files in place but does not advance local Git history. A future session must inspect the remote head and synchronize the checkout before creating another local commit; do not republish these same changes as an unrelated commit. This publication does not establish that the video demonstrates the exact submitted revision or that coursework has been submitted.

## 2026-11-18 — Revised approximately four-minute video format

The user supplied seven required sections: introduction 10 seconds, pitch 30 seconds, technology 30 seconds, code 60 seconds, demo 60 seconds, risks 30 seconds, and next steps 30 seconds. These total 4:10; a partial prototype is acceptable. Added docs/MIDTERM_VIDEO_SCRIPT.md with approximately 466 spoken words and square-bracket screen actions. The introduction accurately identifies an individual project. The code minute focuses on the search endpoint, agent policy/evidence validation, and CourtListener adapter; the demo minute explicitly uses genuine completed rounds with matching feedback history. It does not imply instantaneous live retrieval or demonstrated relevance improvement.

Updated the midpoint checklist, walkthrough, proposal, todo list, owner inputs, decision record, README index, and agent handoff. Superseded the old 3:25 outline and unknown-video-duration dependency. Preserved the existing Demo 1 URL and incomplete-product label; the video itself has not been reviewed against the new format. Deadlines and submission mechanics remain unknown. Reviewer assessment, bounded five-versus-twenty candidate comparison, failure recovery, and clean installation are the short closing priorities; webhooks and other extensions remain outside the script.

Checks: verified all seven sections, the 250-second timing sum, spoken-word counts, code symbols and factual implementation claims, local Markdown links, and git diff whitespace. An independent read-only review found no material accuracy or coverage issues. No application code, credentials, or runtime data changed, and no app tests, external calls, video edits, or publication were performed. The prior publication succeeded at 23b459c2c5cab69327c198d76fbbe545edb8ae3c; local Git history still predates it. These new recording-document edits are local. Next: rehearse the script, review/revise the recording, and identify the actual demonstrated revision before submission.

## 2026-11-18 — Presentation deck and running demonstration

Created an eight-slide editable PowerPoint and matching vector PDF for the seven required video sections, splitting the code minute into two slides. The deck uses an ivory/navy/green palette, editable architecture shapes, implementation excerpts, genuine stored case results, and full speaker notes/actions timed to 4:10. It retains the Demo 1 / work-in-progress label. Artifacts and previews are under ignored data/presentation; the PowerPoint and PDF were also saved as persistent user deliverables. Added scripts/build_midterm_deck.py and docs/PRESENTATION_GUIDE.md. Presentation-only packages were installed in a temporary environment, not added to application dependencies.

Rebuilt the frontend and started the current main workspace on 5175. Prepared a separate presentation workspace on 5176 from a SQLite backup of the existing public-scenario source-check history, preserving original matters and sharing the main CourtListener cache/request ledger. The presentation contains three genuine completed rounds: 1 and 3 source-only, 2 model-assisted. Round 2 returns State v. Nix, State v. Hall, and State v. Lynn; its feedback snapshot matches the saved reason on State v. Lewis. Two saved cases and CSV export were checked. Runtime launch helpers are under data/presentation-session. No new source or model request was made.

Browser screenshot/control capability was unavailable. Slides therefore use clearly labeled recorded result summaries and exact code/source excerpts rather than claiming UI screenshots. The Lynn excerpt explicitly reports a party argument, not a court holding. App health, capabilities, UI HTML, history, feedback snapshot, and two-row CSV passed API checks. Both servers were left running. A rendered browser walkthrough is still not independently verified.

Validation: visually reviewed all eight rendered slides, checked page geometry and editable slide/notes counts, verified code claims and recorded-source provenance, and scanned the PowerPoint contents against the configured credential values without exposing them; no values were found. Frontend build passed. App code was unchanged, so the backend suite was not rerun. New presentation/docs/builder changes were not committed or pushed. Next: open the deck in Presenter View, use http://127.0.0.1:5176 and select round 2 for the product segment, then return to the risk/next-step slides.


## 2026-11-18 — Actual interface screenshot in the deck

The user supplied a screenshot of the Casework workspace. Slide 6 now embeds that original image without cropping or altering its proportions, replacing the designed result/excerpt summary. It shows completed model-assisted round 2, three results, and the Lewis/Green saved collection; passages are below the visible area. Updated slide 6 notes and the presentation guide to match, including the unchecked disclosures that leave Search again disabled. The screenshot links to the prepared local app. Demo 1 / Work in progress remains visible.

Rebuilt PowerPoint, PDF, and previews. Verified eight slides/pages, 250-second notes timing, all shapes within slide bounds, one slide-6 image in both formats, and exact original image bytes inside the PPTX. Visually checked the rendered demo slide and ran git diff whitespace checks. No application changes, new research requests, credential changes, or browser automation were performed. Next: record the prepared script, using the app for passage inspection, feedback history, and CSV export.


## 2026-11-18 — Restarted stopped presentation demo

The user reported that the demo could not open. Nothing was listening on 5176; the presentation launcher, built assets, and SQLite database remained intact. Restarted the existing launcher in a foreground tool session without rebuilding or changing data. Health, UI, JavaScript/CSS assets, and local API reads returned HTTP 200. Confirmed three completed rounds and two selections; both configured external integrations are available. No new source/model requests were made. Attempts to open a persistent user Terminal window failed because the environment could not launch Terminal, so the server currently depends on the tool session. If it stops again, run data/presentation-session/Start-Presentation.command from the user's Terminal and keep it open for recording.


## 2026-11-26 — Final evaluation preparation and reliability checks

The user accepted the new faculty feedback and asked to proceed. Revised proposal, priorities, decisions, and owner inputs; added a concrete final validation plan, reviewer walkthrough, and example-first final demo outline. Prepared three required synthetic questions plus an optional fourth, all awaiting reviewer approval, with blank reference-case and rating sheets. Explicitly include supporting/contrary cases and misleading look-alikes, known reference misses rather than comprehensive recall, separate reading versus waiting effort, and explanation support distinct from quote matching. No reviewer findings or legal labels were invented.

Added internal five/twenty candidate configuration while retaining five in the product, the three-opinion/final-result caps, and all existing model/source limits. Round records now retain the exact metadata delivered by each search and delivered-evidence case IDs. Added source snapshot capture with explicit opt-in and shared quota accounting, selected-opinion enrichment without changing frozen metadata, and an offline controlled human comparison packet. The reviewer selects at most three cases per version, exports choices for source capture, and can restore the same task after hydration. Source text is bound to the recorded case/opinion identity. Finished discovery judgments are frozen; changed opened evidence invalidates restoration. The separate after-budget model-explanation audit uses actual supplied outputs only. This human shortlist exercise is distinct from still-pending paired agent runs.

Added a standalone source-failure rehearsal with a marker-protected disposable workspace and HTTPX MockTransport through the real adapter. The UI HTML explicitly identifies simulation; credentials are not loaded and model use is disabled. Automated tests and actual loopback HTTP showed an uncached503 failure (one attempt, zero cache hits), preservation of previous round/selection/CSV, and a new completed round after simulated recovery (two attempts, zero cache hits). No external provider calls or user-workspace changes occurred. The expected browser messages are documented; visual interaction remains pending because no associated browser-control tool is available.

A genuine clean checkout of published commit23b459c2c5cab69327c198d76fbbe545edb8ae3c successfully installed fresh dependencies, downloaded/imported six official PDFs, passed168 backend/7 frontend tests and production build, and completed the three original local HTTP smoke scenarios. This validates the published revision on macOS arm64/Python3.14/Node22.20, not the current unpublished evaluation changes. Details and exact commands are in docs/FRESH_INSTALL_CHECK.md. Main Git metadata and credentials were untouched; temporary servers were stopped.

Current-tree verification:209 backend tests,7 frontend tests, TypeScript/Vite build, documentation links, draft-question/empty-CSV checks, and git whitespace checks passed. Independent code review identified and resolved wrong-case opinion binding, stale hydration judgments, and discovery-versus-explanation-audit separation issues. Existing TestClient/HTTPX deprecation warning remains. No new model/CourtListener research calls, reviewer contact, commits, pushes, or coursework submission occurred. Next: reviewer approves questions and independent references, capture real frozen metadata, perform the bounded review and separate paired-agent explanation audit, observe the manual browser outage/recovery, and retest a clean checkout of the eventual final published revision.


## 2026-11-27 — Incorporated two reviews and prepared candidate-selection packets

Read the two supplied question/reference reviews and preserved all three source files byte-for-byte. The user clarified that “AI pilot” refers to Casework, not reviewer authorship. Recorded that clarification, adopted Reviewer 2's exact approved revisions as question version 2, archived the original wording approved by Reviewer 1, and retained the same queries, court/date filters, empty history/feedback, and limits. Organized Reviewer 2's 16 submitted reference rows with a documented reviewer-ID alias; separately transcribed Reviewer 1's 12 table rows without inventing IDs or converting paraphrases into quotations. These remain attributed judgments, not a consensus answer key or completed product review. A limited five-opinion primary-source check flagged attribution, factual, state-law, and treatment caveats; full citation/identity and current-treatment verification remains open.

Captured real CourtListener metadata for the three required questions using the existing shared cache/request ledger: one uncached request each, 20 records per snapshot, no model calls. Created 6 offline reviewer pages and 2 ZIP archives in data/evaluation/2026-11-27, with the same candidate data and opposite first-version orders. Reference answers and credentials are excluded. This is stage 1 selection only; reviewers must return their fixed choices before selected opinions are captured and final reading/ratings occur. No actual reviewer response or paired-agent output was fabricated. Capture revealed absent result snippets and possible duplicate decision records (heuristic groups: 3 consent, 1 inventory, 0 delayed); preserved source order and recorded limitations instead of silently replacing results.

CUA browser observations confirmed both landing pages and the first question's 5/20 switch, approved wording, and zero chosen/opened opinions. No choices, ratings, finished sessions, browser exports/imports, file:// test, or hydrated reading test was performed. This does not complete the main-app browser or outage walkthrough.36existing focused capture/evaluation tests passed; JSON/CSV/source-hash/link checks passed, and 16 archive files passed integrity, reference-exclusion, and in-memory configured-secret checks. No application code or credentials changed; no messages, commit, push, or course submission occurred. Updated the proposal, TODO, validation plan, walkthrough, owner inputs, handoff, README, decision log, and agent context. Next human step: send each reviewer their selection archive and collect the three question exports; then hydrate only selected opinions and continue independent assessment. Paired agent evaluation and final-revision installation/outage work remain separate.


## 2026-11-27 — Plain-text reviewer packets alongside HTML

At the user's request, created two standalone UTF-8 .txt selection packets from the six existing packet.json files. Each includes all three questions, both candidate lists in the assigned order, the exact supplied case metadata and record IDs, unchecked choice boxes, and blank response/effort/familiarity fields. Reviewers may return one edited text file or labeled written selections without a browser or JSON export. The selection allowance remains up to three per version; text relies on instructions rather than automatic enforcement. It remains the metadata-selection stage, with opinion capture and final reading/ratings to follow.

Updated the handoff, walkthrough, and agent context to accept and attribute response_format=text, manually reconcile selected ranks to packet/case identities, and distinguish text-format feedback from UI testing. Existing HTML pages, ZIPs, packet JSON, source snapshots, and raw reviews were preserved. Verification compared all 12 text lists and 150 candidate entries with their source packets, checked question wording/metadata/order and blank answer fields, and matched all 23 pre-existing artifact hashes. A whitespace-sensitive validation assertion was corrected to account for wrapped text; the final checks passed. No new application tests were needed for this format-only artifact conversion, and no source/model requests, browser actions, messages, or publication occurred. Conversion provenance and hashes are in data/evaluation/2026-11-27/text_packet_manifest.json.


## 2026-11-27 — Returned selections and prepared independent reading packets

Received reviews/reviewer1_selection.txt and reviews/reviewer2_selection.txt, preserving both verbatim. Normalized 36 written choices across 12 lists and 18 source IDs; retained packet identities, ranks, reasons, self-reported times, and both reviewers' self-reported relevant experience. Reviewer 1's two incomplete checkbox sets are flagged alongside explicit written ranks corroborated by named reasons. Reviewer 2's question 3 file order differs from the assignment; actual selection order remains unconfirmed. Submitted date annotations/repeated citation text are preserved without changing frozen metadata. Both reviewers describe insufficient factual/doctrinal previews, missing citations, and possible duplicates. This is metadata-selection feedback, not useful-case discovery or evidence that twenty is better.

Captured only the 18 selected records, sharing text across reviewers and retaining source quota/cache rules.21 CourtListener requests included one retried network failure and two retried provider 429 responses; all selected text is now available. Zero model calls. Reports and hydrated snapshots are under data/reviewer-evaluation/2026-11-27-selection-intake/. Added scripts/prepare_reviewer_reading.py with provenance checks and10focusedtests; it creates reviewer-specific ZIPs containing blank text rating sheets, full canonical opinion files (12/15), optional HTML and choice-only imports. Original task IDs/order remain unchanged, no other-reviewer-only opinion text/reference answers are included, and no openings/ratings/timestamps are fabricated. The next step is independent reading and rating of the fixed choices; paired-agent explanation assessment remains separate.

Verification:46 reading/capture/evaluation tests passed. Independent artifact audit checked canonical text/hash equality, six packet identities/metadata/orders, blank judgments/import states, ZIP/manifests, raw submission hashes, and all 23 preserved phase-1 artifact hashes. All 51 ZIP entries had zero in-memory matches for both configured credentials. Limited CUA browser QA on temporary port 5182 imported Reviewer 1's consent choices (3 chosen, 0 opened), started the version, displayed JJV's frozen text/source hash, and closed it (3 chosen, 1 opened), with all rating fields unassessed. No Finish, rating, export, file://, main-app or outage assessment occurred. QA was not saved as a reviewer outcome; temporary tab/server closed. Saved a scoped preparation-check report; no new full-suite/frontend run, publication, reviewer contact, or coursework submission. Updated selection findings, handoff, plan, checklist, proposal, README, owner inputs, validation, and agent context.


## 2026-11-27 — Combined final reviewer packages and actual paired outputs

The user asked to combine all remaining reviewer input into one package. During preparation they supplied both reviewers' existing interface feedback: core components are liked, with requests for less unnecessary text and more obvious key functions. Recorded it as owner-reported qualitative input, removed the repeat UI task, and stopped the newly prepared isolated app-session checkpoint. That optional developer checkpoint retains four passing tests but is explicitly superseded and excluded from the reviewer ZIPs; its short-lived server was stopped before any browser/reviewer task. No private workspace or credentials were included.

Added a frozen-source comparison harness around the existing product agent and recorded six genuine first-attempt GPT-4.1-mini runs. Candidate metadata is unchanged and cache state hidden, with the first-five exact prefix, same facts/position/filters/history, normal model/tool/time/token bounds, and three distinct opinion reads. Queries are recorded but cannot alter the frozen pool. No reviewer choices/reference labels entered prompts. Five runs completed; consent/twenty hit the observed-token threshold and produced no final explanation. Consent/five returned the duplicate-looking JJV/J.J.V. records. Both outcomes remain preserved, without quality reruns or inferred legal judgments. Totals:28 model calls,124696 input/2560 output tokens,3 CourtListener requests/14 cache hits. Ten explanations and28 passages match actual model responses and canonical source identities/hashes/offsets.

Added an offline final packager producing Casework_reviewer1_final.zip and reviewer2_final.zip under data/reviewer-evaluation/2026-11-27-final/. One REVIEW_RESPONSE.txt covers unchanged fixed-choice reading, then actual explanation checks, then seven neutral reference clarifications. Original Part A HTML/text files remain byte-identical. Full agent-opinion context and nine official reference PDFs are supplied separately, with unavailable external references explicit. Later reading is after-budget and cannot inflate discovery counts. No other-reviewer responses, reference labels in discovery, API keys, private matters, or runtime databases are packaged. HTML is retained; no repeat interface questionnaire is requested.

Verification:240 backend tests passed with the existing TestClient/HTTPX warning. Independent code and artifact audits passed exact candidate/task controls, real response equality, source hashes/offsets, blank ratings/imports, ZIP/disk/manifest equality, PDF hashes and relative links. All115 ZIP entries contain neither configured credential; all96 original review/packet files retain their baseline hashes. Limited CUA QA observed the final landing page, actual Part B passages and partial/no-output disclosure, return navigation, and Part C checks; no ratings, export, file://, main-app or outage test. Temporary tab/server closed. No new frontend changes/build, reviewer messages, commit/push, or coursework submission. Updated the protocol, handoff, checklist, proposal/status, owner inputs, validation, run report, interface feedback, scripts guide, decisions, and agent context. Next user action: send each person their own final ZIP and return the completed consolidated responses; developer installation/failure and result interpretation remain separate.


## 2026-11-27 — Complete final review intake and closed collection

The owner ended reviewer collection, supplied the complete Reviewer 2 response, and authorized removing the shortened copy. Canonical reviews/reviewer2_final.txt contains the exact full 84,659-byte submission, SHA-256 06e0a57ec94942fc1693fc7b86400d559dfcb0558847117b87c5fe159317cea6. It is the sole final-review source. Reviewer 1's final remains unavailable; no clarification or additional reviewer task is requested.

Normalized all 18 Part A slots / 15 unique opinions and all ten Part B explanation assessments; recorded seven Part C responses with explicit lack of direct PDF inspection. Selected relevance is 8/9 for both list sizes. Q3 twenty selects two strictly contrary cases, while five selects two mixed cases; both have 3/3 relevant selections. Reported effort of 59 reading + 31 judgment minutes includes repeat readings and does not establish a speed advantage. Q3 selection order is now confirmed as five then twenty; reading order was twenty then five. Freeze/no-extra-reading confirmations remain self-reports.

Part B yields one unqualified supported rating, one cannot-verify rating, and eight partial/overstated assessments. Passage assessments cover ten output groups, not 28 individual passages. Source checks confirm Griffin's invented timing/location and preserve other qualifications separately from reviewer ratings: Fenimore's sequence, JJV's district, Snoddy's argument attribution, Toran/Bradley quote errors, and reference access/chronology limits. Do not treat reviewer labels as an infallible key.

Updated findings, final-demo outline, checklist, status/handoff documents, and normalized intake. Keep default five; prioritize faithful explanations, targeted passages, duplicate handling/finalization, UI clarity, and final installation/browser failure checks. Original selections, candidate pools, HTML/text packages, source files, and paired runs remain unchanged. Data checks verify coverage, identities, source hashes, CSV fields, and all 96 baseline files plus both final archives. No application changes, new model/source calls, application test rerun, reviewer contact, publication, or submission. The latest full backend result remains 240 passing tests. No more reviewer input is needed.


## 2026-11-27 — Post-review product hardening and final engineering checks

Implemented structured analysis with same-case evidence links and attribution, factual/disposition context selection, conservative duplicate-decision aliases, repeated-read reuse, bounded completion/correction, and clearer UI controls. Valid cases survive another item's structural failure. One tools-disabled correction may use existing evidence within remaining limits. Original reviewer/evaluation artifacts remain unchanged; these fixes have no new reviewer assessment.

| Verification | Actual outcome |
|---|---|
| Fresh current-source installation | New Python/npm dependencies and six fresh official PDFs imported; three real local HTTP scenarios and launcher/assets passed. This is an allowlisted source copy, not a final published Git checkout. |
| Final backend / frontend checks | 289 backend tests and nine frontend unit checks passed. Production build passed in both environments; one final card-preview fallback edit was followed by fresh builds and a direct browser check. Existing TestClient/HTTPX deprecation warning remains. |
| Direct browser local workflow | Three rounds, source inspection, save independent of voting, add/remove feedback, history navigation, and reload persistence observed. |
| Direct browser simulated outage | Uncached failure message, retained history/selection, downloaded CSV, new recovered round, and reload observed; zero external source/model calls. HTTP supplements are separate. |
| Process interruption | Real isolated server killed during synthetic source transport; prior work and request ledger survived restart; same-ID retry completed and later retries were idempotent. Unfinished round is not resumable. |
| First new live attempt | Failed final validation, zero results; five model calls, 15,035 input / 973 output tokens, 22.255 seconds. Report retained. Exact failure cause unavailable from that report. |
| Recorded follow-up | Completed three cases / nine points / six passages; five calls, four tools, 15,031 input / 881 output tokens, 22.582 seconds. Actual model-output equality, delivered same-case evidence, and exact text checked. Correction not invoked; deterministic tests cover it. |
| Recorded-output browser check | Actual result playback in isolated workspace verified analysis points, attribution labels, exact passage focus, independent saving, and reload. No new provider call through the browser. |
| Independent review and preservation | No blocking code regression after fixes; complete reviewer response, all 96 baseline files, and both final ZIP hashes unchanged. |
| Credential checks | Zero configured credential matches in 123 prospective source/docs/review files and 115 installation-copy files. This is not a remote-history or video audit. |

The runtime-source fingerprint is `346265caeb4d8ae4f9cce3cc15a7e91c247bee1b1cb816433fe5158da5d93e60`. It covers backend/frontend/scripts/examples and is independent of later status-document edits. All temporary QA tabs/servers were closed; existing user workspaces and servers were untouched.

**Accuracy limitation observed in the new run:** Houghton's second point attributes reasoning to the court while its cited excerpt continues Breyer's concurrence on a mixed PDF page. The source link is real and the attribution remains wrong. Source-reference success is not entailment, correct speaker attribution, or legal validation. Do not imply the old Griffin error is solved solely by better context selection or that model quality improved based on this one diagnostic.

Artifacts: `data/live-checks/20261128T034716.json` (failed), `20261128T040614201532.json` (recorded follow-up), and `data/release-validation/2026-11-27/` reports/screenshots. [Engineering checks](FINAL_ENGINEERING_CHECKS.md) and [installation record](FINAL_INSTALL_CHECK.md) provide scope and reproducibility. Automated Playwright remains blocked before page creation; direct CUA browser observations are separate. Default five and the frozen six-run evaluation are unchanged. No reviewer outreach, publication, or course submission occurred.

Updated active README/proposal/checklist, architecture, decisions, owner inputs, final-demo outline, and agent handoff. Added source snapshot utility, final installation/engineering reports, third-party dependency notices, and a qualified official-source competitor comparison. Consolidated stale duplicate todos into completed work, remaining release decisions, and deferred features. License selection, appropriate provider distribution arrangements, final video details/recording, authorized publication, and exact published-checkout verification remain; no more reviewer input is requested.


## 2026-11-28 — Confirmed final deliverables and prepared publication

The owner supplied the final requirements and authorized pushing the completed implementation/build-run files. Checked the official final-project page: README must explain product, installation, key implementation choices, and external resources. The owner supplied a separate about-3½-minute target covering problem, technology, code, working demo, and risks. Prepared FINAL_SUBMISSION.md, a timed 210-second script, and the matching screen sequence. The old midpoint plan and Demo 1 remain historical.

Read only the owner's roster row and column headings. J15 already contains the intended application repository; K15 is blank and H15 retains a midpoint recording. No cells changed. The actual final video URL is unavailable; do not submit a placeholder. Private delivery URLs stay in an ignored local handoff artifact.

Reworked README into a runnable source-install guide with optional source/model configuration, direct key design choices, external-resource attribution, evaluation evidence, and unresolved accuracy limits. Original reviews and three reviewer-derived working reference/intake files are now explicitly excluded from publication while preserved locally; public findings remain attributed. Repaired links to local-only review/presentation artifacts and retained optional historical deck tooling as separate from application setup. Snapshot allowlist checks confirm these exclusions and include the explanatory reviews README.

The actual GitHub main branch is 23b459c2c5cab69327c198d76fbbe545edb8ae3c, ahead of stale local metadata. Publication will create a normal descendant through the repository API, preserving current history and executable launcher mode. A separate genuine Git checkout has fresh locked dependencies ready; tests/import/launcher checks will run after the published implementation is identified. No new model/CourtListener research calls, reviewer requests, license choice, or final video submission occurred during preparation. Actual publication and checkout results must be recorded after they happen.


## 2026-11-28 — Published implementation and verified its clean Git checkout

Published 117 audited files as `33d373db86b1c0065812a1741e867b16a1b6a02d` through the GitHub repository API, as a normal child of `23b459c` with an expected-head check and no forced update. Verified remote main and the entire tree against local Git blob hashes and modes; retained executable launcher mode `100755`. Original raw reviews, three reviewer-derived working records, credentials, and runtime assets remained local. Public summaries preserve evaluation findings and limitations.

A separate genuine Git checkout of that exact implementation used fresh Python/npm dependencies and no copied credentials/data. README checks passed 289 backend tests, nine frontend checks, production build, pip consistency, six fresh official PDF imports (175 pages / 378,221 characters), three real local HTTP scenarios with restart, simulated source outage/recovery with retained history/export, and the normal launcher/API/HTML/JavaScript/CSS. Git stayed clean and temporary servers stopped. There were no real CourtListener or model calls. Existing TestClient/HTTPX and pip-cache warnings were nonblocking. The source-copy check remains a separate historical record; FINAL_PUBLISHED_CHECK.md documents actual published-code reproducibility.

The configured-key scan covered the 117 published file blobs. A subsequent attempt to expand the shallow checkout's Git history failed with a connection reset; no full-history scan is claimed and installation results are unaffected. The failed history-fetch record is preserved locally.

A documentation-only follow-up records successful checks and clears completed repository tasks. It does not change the tested application/build files. The final video URL is still unavailable, so no roster cell or video link was fabricated or submitted. H15/J15 remain unchanged; K15 awaits the new uploaded recording. License choice remains open, and no further reviewer input is requested.

## 2026-11-28 — Adopted the owner's selected MIT license

The owner explicitly selected MIT after reviewing its permissions and conditions. Added the standard root LICENSE with Copyright (c) 2026 Yinuo Zhao, a README license section, and consistent current planning/handoff/attribution notes. Original Casework code and documentation are covered; third-party code, data, excerpts, fonts, and external service terms remain separate. Historical decision and validation entries are preserved. Dependency manifests, versions, and application behavior are unchanged.

Added LICENSE to the source-snapshot allowlist. A temporary 117-file snapshot included an exact copy of LICENSE and preserved exclusions for credentials and private reviewer records; Python syntax validation passed. Full application suites were not repeated for this documentation and allowlist change. Publication is prepared as a normal descendant of verified remote main `8a29458246db78c2cbb6a1eaf819625438f25e89`; inspect the remote for the resulting revision. No reviewer input, paid provider calls, or final video submission is involved. The remaining final delivery task is the recording and its real URL.
