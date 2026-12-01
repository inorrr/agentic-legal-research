# Development Scripts

## Save and check a CourtListener token

**Recorded project status:** CourtListener setup and live source/model application checks are complete. Direct browser checks covered local search, feedback, saving, export, persistence, and simulated source failure/recovery; automated Chromium launch was blocked. One reviewer completed the detailed final assessment, and both reviewers supplied preparatory reviews, selections, and qualitative interface feedback reported by the owner. These checks do not establish comprehensive legal accuracy or validate the later product changes. See [engineering checks](../docs/validation/FINAL_ENGINEERING_CHECKS.md) and [review findings](../docs/evaluation/FINAL_REVIEW_FINDINGS.md). The setup instructions below are for a fresh installation or intentional credential replacement; an already configured installation does not need setup repeated.

In a new local Terminal window, run from the project root:

```bash
.venv/bin/python scripts/configure_courtlistener.py
```

Paste the token at the hidden prompt and press Enter; no characters will appear. The command saves only the CourtListener setting to ignored `.env.local`, preserves the existing OpenAI configuration, and restricts the file to its owner. It then checks a public automobile query and one full opinion (at most two requests, no model calls). The sanitized result is saved to `data/courtlistener-auth-check.json`.

A failed check does not remove the saved token; use the safe status/error category to diagnose access. Do not paste the token into chat or a shell command. This script checks access separately from the now-implemented application source adapter. It does not exercise model-assisted research or the browser workflow.

## Use the broader source in the application

Restart with Start-Casework.command or `.venv/bin/python scripts/start_local.py --open`, and use the URL it opens. Create a new matter with **CourtListener · broader U.S. case search**. Existing matters retain their original source; restarting does not silently widen their scope. The source offers all available U.S. courts or specific SCOTUS/federal-circuit filters, dates from 1600 through today, and a UI default of 1900 through today. The vehicle/container demonstration topic and six offline fixtures do not restrict live-source research questions.

Source queries require the CourtListener consent checkbox. Optional model analysis additionally requires the OpenAI consent checkbox. With model assistance off, the app performs a visible keyword search and retrieves source excerpts without generating a legal interpretation. Optional search terms can refine the query. Live source/model API checks and separate direct local/simulated-outage browser checks are recorded in docs/validation/FINAL_ENGINEERING_CHECKS.md.

The saved real-run reports are `data/live-source-checks/first-source-round.json` and `data/live-source-checks/model-feedback-round.json`. The first query reported 2,851 matches and retrieved three full case/opinion records. The model follow-up returned three new cases with nine checked excerpts in 25.2 seconds, using five model calls, four tools, four source requests, 20,942 input tokens, and 517 output tokens; export and request-idempotency checks passed. These reports are ignored local artifacts and are not bundled fixtures or a claim of legal correctness.

Each round uses at most four uncached CourtListener requests. The app maintains a persistent local allowance of 5/minute, 50/hour, and 125/day; these match the observed account-usage response. Provider 429 responses still take precedence. Cached reads cost no source API request, and source limits remain separate from model-call limits.

`data/courtlistener-cache.sqlite3` stores query-bearing search URLs, public case metadata, opinion snapshots, and the rate ledger. Search responses expire after 24 hours and are refetched when requested. Confirmed missing-text responses are also cached for 24 hours before another read can recheck them. Positive opinion snapshots persist indefinitely; opinion-update checking and cache cleanup controls are not implemented. Deleting a matter does not delete its shared cache. Do not remove the cache to bypass the request allowance.

## CourtListener access probe

`validate_courtlistener.py` checks a small real search and linked opinion text. It is separate from the application, uses Python's standard library, and does not call an LLM. Run from the project root.

For authenticated validation, obtain your own token from [CourtListener's token page](https://www.courtlistener.com/profile/api-token/), then enter it at the hidden terminal prompt:

```bash
.venv/bin/python scripts/validate_courtlistener.py --prompt-token --output data/courtlistener-auth-check.json
```

Alternatively, the script reads an already configured `COURTLISTENER_API_TOKEN` environment variable when `--prompt-token` is omitted. This probe does not load `.env`. Do not paste tokens into chat, command arguments, source files, or reports. The single-server app launcher separately loads allowlisted OpenAI and CourtListener configuration from `.env.local`.

An explicit unauthenticated network diagnostic is available:

```bash
.venv/bin/python scripts/validate_courtlistener.py --anonymous --output data/courtlistener-anonymous-check.json
```

Defaults: keyword `automobile`, court `scotus`, decision dates 1980-01-01 through 2020-12-31, one search page and at most two opinion fetches. Add `--pages 2` to exercise the returned next cursor when available (at most four total requests). `--max-opinions 1` reduces the text sample. The script checks returned court/date constraints, separate cluster/opinion IDs and their relationship, source links, safe pagination, and nonempty opinion text. It prefers `html_with_citations`, then `plain_text`; other text formats are not parsed by this diagnostic.

Reports store public metadata, text-field names, lengths/hashes, and fixed error categories under ignored `data/`; raw text, response bodies, and credentials are omitted. Redirects are rejected before following them. There are no retries. This is a small sample, not a coverage audit or quotation validator. An unchanged `next` cursor beyond the requested page budget is left unvisited.

`passed` means the authenticated sample succeeded; `anonymous_access_only` cannot establish account access. `blocked` or `partial` exits with code 1; inspect the report's stage/category. A missing token makes zero requests. On 401/403 check credentials/entitlements; on DNS failure use an environment that can reach the source; on 429 stop and wait for the applicable allowance. The standalone script does not manage rolling quotas across runs or contribute to the application's local rate ledger. Check your account's actual allowance and avoid repeated back-to-back probes; the observed account limits here are 5/minute, 50/hour, 125/day.

Offline verification:

```bash
.venv/bin/python -m pytest backend/tests -q
```

`test_courtlistener_probe.py` uses synthetic injected responses. It tests filter/identity failures, missing text, hostile pagination, credential-safe errors, and request budgets. It makes no network calls. See [DATA_SOURCE.md](../docs/development/DATA_SOURCE.md) for the actual live checks and blockers.

## Local official-PDF corpus

Run `.venv/bin/python scripts/import_demo_corpus.py` to download/extract the six allowlisted PDFs. Original PDFs, hashes, and extracted page text go to ignored `data/corpus/`. Cached PDFs avoid repeated downloads; results are actual source text, not mock responses. `pypdf` and `fonttools` are runtime dependencies.

Run `.venv/bin/python scripts/smoke_local_workspace.py` for the real-source HTTP walkthrough with a disposable SQLite database on port 8011. It makes no model calls and writes a safe report under `data/`. `serve_e2e.py --port 5185` supports Playwright with another disposable workspace, a copied public corpus, and both providers disabled. The production UI must already be built. Set `CASEWORK_E2E_PORT` to change the Playwright server port; existing user servers need not be stopped. Automated Chromium bootstrap is blocked in the current environment; direct CUA checks are recorded separately.

## Opt-in live model check

`python scripts/validate_live_agent.py --live` runs one bounded model-assisted purse-scenario check against the **local official-PDF corpus**, using the confirmed `.env.local` or environment configuration. It sends public synthetic facts and official source excerpts to OpenAI and may incur API charges. Reports go to ignored data/live-checks; raw provider errors and credentials are never printed. Without --live, no request is made. This is separate from the no-model HTTP smoke test and the completed CourtListener application checks recorded above; the local-PDF script alone does not test live source integration.


For a developer diagnostic, add `--record-transcript` to retain actual requests and model outputs for this fixed public scenario. It omits encrypted response content and records only a fixed category for provider failures. Reports are ignored local artifacts; do not use this recording mode with private matters or publish it without inspection. The six frozen reviewer-comparison runs are never replaced by these later checks.

## Current-source installation snapshot

`check_release_snapshot.py --destination /tmp/casework-check/repo --manifest data/release-validation/source-manifest.json` copies explicitly allowlisted source and writes per-file/runtime SHA-256 manifests. Use an empty destination (a newly created `.venv` alone is allowed). Credentials, runtime data, raw reviews, installed dependencies, build output, and Git metadata are excluded. This creates a working-tree source copy, not a Git checkout or an installation success claim. Follow the README inside the copy, install fresh dependencies, and record the executed checks separately. See [FINAL_INSTALL_CHECK.md](../docs/validation/FINAL_INSTALL_CHECK.md).

## Final evaluation preparation

These sections document the archived evaluation method and tooling. Reviewer collection is closed. The original reviewer submissions and captured snapshots are local inputs excluded from the source release; the example commands below require those inputs. See [the readable reviewer questions](../docs/evaluation/REVIEWER_QUESTIONS.md) and [the walkthrough](../docs/evaluation/REVIEWER_WALKTHROUGH.md). Both plain-text selection submissions were received. Preserve the original questions, candidate snapshots, and submitted responses.

- `capture_reviewer_snapshot.py` freezes metadata with at most one uncached CourtListener request, or enriches a frozen list with up to three chosen opinion reads. It requires explicit `--allow-source-requests`, uses the existing shared quota ledger, and makes no model calls. Existing output files are never overwritten.
- `prepare_reviewer_comparison.py` creates a local first-five/first-twenty packet from supplied source snapshots. It performs no network calls and adds no cases or judgments. Missing opinion snapshots can be requested by the reviewer and added afterward without changing the frozen task.
- `prepare_reviewer_reading.py` builds stage-2 reading/rating bundles from normalized fixed selections and hydrated snapshots. It is offline, reads no credentials, does not add cases or infer ratings, and refuses an existing output directory. It checks packet/rank/case identity and the three-selection allowance before writing. Each reviewer receives their own selected opinion files, a plain-text ratings form, optional HTML pages, and per-question `selection_import.json` files that transcribe choices only.
- `serve_failure_demo.py --check --report data/failure-rehearsal-http-check.json` runs a disposable local HTTP outage/recovery check. Its external transport is simulated; it never loads credentials or calls a model. See [the manual browser steps](../docs/validation/SOURCE_FAILURE_CHECK.md).

### Build the reading/rating bundles

The normalized selection intake is `data/reviewer-evaluation/2026-11-27-selection-intake/selection_intake.json`. The corresponding hydrated directory contains one `<question_id>.json` per question. All eighteen selected source records have captured opinions; source acquisition used twenty-one request attempts including two provider 429s and a network failure before successful retries, with no model calls. Do not refetch solely to rebuild the offline packages.

The command used for the prepared output was:

```bash
.venv/bin/python scripts/prepare_reviewer_reading.py \
  --selections data/reviewer-evaluation/2026-11-27-selection-intake/selection_intake.json \
  --snapshots-dir data/reviewer-evaluation/2026-11-27-selection-intake/hydrated \
  --output data/reviewer-evaluation/2026-11-27-reading
```

That output directory now exists, so the same command will refuse to overwrite it. To rebuild, choose a new directory under `data/`. `--packet-manifest` defaults to `data/evaluation/2026-11-27/packet_manifest.json`; supply the matching manifest explicitly for a different frozen task.

The prepared directory contains `Casework_reviewer1_reading.zip`, `Casework_reviewer2_reading.zip`, reviewer subdirectories, and `reading_manifest.json`. Each bundle has `START_HERE.txt`, `reading_and_ratings.txt`, the reviewer's selected opinion snapshots, `index.html`, and question-specific HTML/packet/selection-import files. The manifest records input/file hashes. The builder leaves original selections, candidate snapshots, and earlier HTML/text packages unchanged. Source capture and bundle creation do not establish reviewer reading or legal findings.

The plain-text route returns the completed ratings file. In the optional HTML route, import the supplied question-specific `selection_import.json` once before reading. It is marked as a facilitator transcription of text selections, not a browser export; openings, ratings, and times are blank. Re-importing replaces browser state, so export existing work first and never overwrite new ratings with the seed. Preserve the incomplete-checkbox and order-deviation provenance from the submitted selections. See the [review protocol](../docs/evaluation/FINAL_REVIEW_PROTOCOL.md) for the assessment method.

At the reading-package preparation checkpoint, 46 focused automated capture/evaluation/reading checks passed. Limited browser QA observed Reviewer 1/question 1 restoring three choices with zero openings, starting, opening/closing a supplied opinion, and showing one opening with unassessed rating fields. That checkpoint did not establish packet-browser export or offline `file://` behavior. The later [final findings](../docs/evaluation/FINAL_REVIEW_FINDINGS.md) record Reviewer 2's completed detailed assessment and the absence of Reviewer 1's final assessment; collection is closed. The paired-agent results and archived combined packages are documented below.

The ordinary app retains the five-candidate default. Controlled human shortlist review, paired agent evaluation, exact quotation checks, legal explanation support, and browser observations are separate evidence categories.


## Final combined reviewer package

`scripts/run_reviewer_agent_comparison.py` records one actual product-agent run for each approved question and candidate limit, with the same frozen pool and maximum three distinct opinion reads. It ignores query refinement for this controlled task and records that limitation. It uses the existing private backend configuration, official model endpoint, shared source cache/quota ledger, and normal limits. It preserves failures and exact prompts/results; reference labels and reviewer choices are not model inputs. Running it incurs model usage and may fetch additional opinions; do not rerun merely to improve an outcome.

The completed runs are under `data/reviewer-evaluation/2026-11-27-final/agent-runs/`. A new intentional run requires a new output path:

```bash
.venv/bin/python scripts/run_reviewer_agent_comparison.py \
  --snapshots-dir data/reviewer-evaluation/2026-11-27-selection-intake/hydrated \
  --output data/reviewer-evaluation/NEW_RUN_DIRECTORY/agent-runs \
  --allow-model-requests --allow-source-requests
```

`prepare_reviewer_final.py` is an offline packager. It validates the unchanged reading manifest and both actual agent conditions, keeps the original reading files byte-for-byte under `part_a/`, separates model/source audit content into `part_b/`, and includes the final reference checks under `part_c/`. Each reviewer returns one `REVIEW_RESPONSE.txt`; all answers remain blank. Existing interface feedback is acknowledged without another walkthrough task. The HTML option is retained.

```bash
.venv/bin/python scripts/prepare_reviewer_final.py \
  --reading-dir data/reviewer-evaluation/2026-11-27-reading \
  --agent-dir data/reviewer-evaluation/2026-11-27-final/agent-runs \
  --references data/reviewer-evaluation/2026-11-27-final/reference-checks/REFERENCE_CHECK.txt \
  --reference-checks data/reviewer-evaluation/2026-11-27-final/reference-checks/reference_checks.json \
  --support-dir data/reviewer-evaluation/2026-11-27-final/reference-checks \
  --output data/reviewer-evaluation/2026-11-27-final
```

Those final reviewer directories/ZIPs now exist; this command refuses to overwrite them. Use a new output directory for a rebuild. See the [review protocol](../docs/evaluation/FINAL_REVIEW_PROTOCOL.md) and [actual runs](../docs/evaluation/PAIRED_AGENT_RUNS.md). Generated artifacts remain ignored. Do not include credentials, runtime databases, raw reviewer responses, or the superseded optional `app-session/` checkpoint in a package.

## Archived midpoint presentation builder

`build_midterm_deck.py` preserves the local-only builder for the earlier Demo 1 slides. It is not part of application setup, build, or tests. It requires `deck_notes.json`, `demo_evidence.json`, and `casework_ui.png` under the selected presentation directory (by default `data/presentation/`); these local inputs are omitted from the source release. It also requires the extra presentation dependencies `python-pptx`, `reportlab`, `Pillow`, and `PyMuPDF`, plus the macOS system fonts referenced in the script. A normal source checkout and application dependency install do not reproduce that archived deck.
