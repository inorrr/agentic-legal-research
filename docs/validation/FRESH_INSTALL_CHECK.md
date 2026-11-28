# Fresh-checkout installation check — 2026-11-26

**Result: passed for the published revision below on this Mac.** A new Git clone, Python virtual environment, npm dependency directory, and local database were used. No existing `.venv`, `node_modules`, credentials, research databases, source caches, or downloaded PDFs were copied into the checkout. This is stronger evidence than the earlier fresh-source-copy installation check.

This check covers the published product, **not the new, uncommitted reviewer-comparison work**. Repeat it against the final published revision before claiming that the final release installs correctly. It does not establish browser usability, live CourtListener/OpenAI access, cross-platform support, or legal correctness.

## Exact environment and revision

| Item | Observed value |
|---|---|
| Repository | `https://github.com/inorrr/agentic-legal-research.git` |
| Checked commit | `23b459c2c5cab69327c198d76fbbe545edb8ae3c` |
| Checkout | `/tmp/casework-fresh-install-u2qc_oli/repo` |
| System | macOS 26.6.2, arm64 |
| Python | 3.14.0 |
| Node.js / npm | 22.20.0 / 10.9.3 |
| Isolation | New venv; pip cache disabled; new npm cache; no `.env` or `.env.local`; provider environment variables removed for startup/smoke |
| Git state | Clean immediately after cloning and after all checks |

The existing project checkout and its Git metadata were not modified by this installation test. Only the disposable checkout's dependencies and ignored runtime files were created. Temporary test servers were stopped after validation.

## Executed checks

| Step | Command or procedure | Result |
|---|---|---|
| Clone | `git clone --depth 1 https://github.com/inorrr/agentic-legal-research.git <new-directory>/repo` | Succeeded; commit recorded above |
| Python environment | `python3 -m venv .venv` | Succeeded |
| Locked dependencies | `.venv/bin/python -m pip --disable-pip-version-check --no-cache-dir install -r backend/requirements-dev.lock` | Succeeded |
| Application installation | `.venv/bin/python -m pip --disable-pip-version-check --no-cache-dir install --no-deps -e ./backend` | Succeeded |
| Frontend dependencies | `npm ci --cache <new-directory>/npm-cache` in `frontend/` | Succeeded; 26 packages added; npm reported zero vulnerabilities at check time |
| Official demo import | `.venv/bin/python scripts/import_demo_corpus.py` | Six fresh PDF downloads/imports succeeded; zero failures; 175 pages and 378,221 extracted characters |
| Backend checks | `.venv/bin/python -m pytest backend/tests -q` | 168 passed; one existing Starlette TestClient/HTTPX deprecation warning |
| Frontend checks | `npm run test:transport` and `npm run test:source` in `frontend/` | Three transport tests and four source tests passed |
| Production build | `npm run build` in `frontend/` | TypeScript check and Vite build passed |
| Dependency consistency | `.venv/bin/python -m pip check` | No broken requirements found |
| Single-origin startup | `.venv/bin/python scripts/start_local.py --port 55368`, with a previously free port | Launcher built the UI and started successfully; health, UI HTML, JavaScript, and CSS each returned HTTP 200 |
| Fresh workspace | Read `/api/bootstrap` from that server | Six local demo cases, zero matters, model unavailable, CourtListener unavailable as expected without credentials |
| Real local HTTP workflow | `.venv/bin/python scripts/smoke_local_workspace.py` | All three original scenarios passed: real imported source text, feedback/repeat search, independent case selection, CSV, fixed court scope, and restart persistence |

The dependency install and PDF import used the network. No model or CourtListener research request was made. Backend tests use mocks for external providers; the smoke test uses genuine downloaded PDF text and loopback HTTP. Search results in the smoke test are lexical matches and have not been professionally assessed.

The temporary check directory contains `http_check.json` and `launcher.log`; the checkout contains `data/local-workspace-smoke.json` and `data/corpus/index.json`. These are local evidence files, not tracked repository inputs. The reported installation outcome and exact version are retained here even if temporary files are later removed.

## Repeat for the final revision

Use a new directory and follow the checked-out README. Do not reuse the current project's venv, frontend dependencies, `.env.local`, or `data/`. Record `git rev-parse HEAD`, OS, and runtime versions before testing. The final revision must include the changes being submitted.

Run the installation/import/check commands above. Use the normal launcher and its printed URL; choose a free explicit port only when necessary. A missing source connection or installation dependency should be recorded as a failed or blocked step, not replaced by copied local assets.

The **manual browser walkthrough remains separate**: open the fresh app, create a matter, run the local demo search, inspect a passage, give feedback, start another round, save/export a case, restart, and confirm the history remains. Record the browser/version and observed result. HTTP 200 responses and automated tests do not complete that walkthrough. Follow [the final validation plan](../evaluation/FINAL_VALIDATION_PLAN.md) for the separate simulated CourtListener outage check.

## Limits and next action

- Only macOS arm64 with Python 3.14.0 and Node 22.20.0 was tested; the README's broader supported-version range was not exhaustively exercised.
- No rendered browser, manual user interaction, fresh credential setup, paid API integration, or reviewer assessment was performed in this check.
- The new candidate-comparison tooling was not present in the published commit tested here. Re-run the fresh-checkout check after that work is finalized and published.
- The existing dependency deprecation warning remains; the passing result does not eliminate it.
