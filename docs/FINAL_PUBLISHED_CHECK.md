# Published implementation: clean-checkout verification

Verified November 28, 2026 against published implementation commit [`33d373db86b1c0065812a1741e867b16a1b6a02d`](https://github.com/inorrr/agentic-legal-research/commit/33d373db86b1c0065812a1741e867b16a1b6a02d), tree `09cb0ef4424772567d054bdeb787f62e7b822cb4`.

**The README installation and application checks passed from a genuine Git checkout.** This supersedes the earlier remaining published-checkout task; the [November 27 source-copy record](FINAL_INSTALL_CHECK.md) is preserved as a separate historical checkpoint. The later documentation-only commit adding this report does not change the tested application or build files.

## Isolation and procedure

Cloned the public application repository into a new temporary directory. Created a new Python virtual environment and new npm dependency/cache directories. The unchanged locked dependencies were installed while publication was being prepared; after publication, fetched and checked out the exact implementation SHA before installing the editable app or running its checks. Both lock hashes were verified unchanged.

No configuration, provider credentials, databases, caches, imported PDFs, or reviewer artifacts were copied from the development workspace. OpenAI and CourtListener credentials were removed from check subprocesses. Official PDFs were freshly downloaded by the importer. The checkout was clean before and after the checks; generated dependencies/state remained ignored. `Start-Casework.command` retained Git mode `100755`.

Environment: macOS 26.6.2 arm64; Python 3.14.0; Node.js 22.20.0; npm 10.9.3. This does not establish verification on other platforms or every supported runtime version.

## Executed results

| Check | Result |
|---|---|
| Locked Python install and editable app install | Passed with a new venv; no reused installed packages |
| `npm ci` | Passed with new dependency/cache directories |
| `pip check` | Passed |
| Backend pytest suite | **289 passed**; one existing Starlette TestClient/HTTPX deprecation warning |
| Frontend transport and source checks | **Nine passed** |
| TypeScript/Vite production build | Passed |
| Official corpus importer | Six fresh PDFs imported; zero failures; 175 pages, 378,221 extracted characters |
| Three real local HTTP scenarios | Passed: source passages, feedback/repeat search, independent selections, CSV, scope, and restart persistence |
| Synthetic source failure/recovery HTTP check | Passed: uncached failure, retained history/selection/export, and recovered round; no external provider traffic |
| Normal single-server launcher | Health, bootstrap, HTML, JavaScript, and CSS all returned HTTP 200 |
| Fresh bootstrap | Six local opinions, zero matters, both external providers unavailable as expected without keys |
| Publication contents | 117 tracked files at the tested commit; raw reviews, three reviewer-derived working records, credential files, and runtime state absent |
| Credential checks | Neither configured development credential appeared in the 117 audited published file contents; no values printed or copied into the checkout |
| Cleanup | Temporary launcher and smoke-test servers stopped; Git working tree clean |

The importer and dependency installers used network access. There were **zero model calls and zero real CourtListener requests** in these checks. Source outage traffic was injected synthetic transport. The default pip cache emitted a nonblocking permission warning; cache-disabled/new-cache installation succeeded. No application failure was observed during this checkout verification.

## Commands and evidence

The installation followed the [README](../README.md): fresh venv, locked Python install, editable backend, `npm ci`, corpus import, backend/frontend tests, production build, HTTP smoke, failure rehearsal, and the normal launcher. The launcher's browser-opening flag was omitted for this HTTP check; this does not claim a new rendered-browser session.

Exact command arrays, exit codes, durations, environment identifiers, checkout/lock hashes, and scoped reports are retained locally under `data/release-validation/published-check/`. `report.json` consolidates the checks. These local records are separate from the publicly documented results and are not required to run the app.

The published tree was compared file-by-file against the audited publication manifest, including Git blob hashes and executable mode. The main-branch update was a normal descendant of `23b459c2c5cab69327c198d76fbbe545edb8ae3c`, without forcing or replacing history.

## Limits

- Direct browser checks on the same application code are recorded separately in [FINAL_ENGINEERING_CHECKS.md](FINAL_ENGINEERING_CHECKS.md). Automated Chromium bootstrap was blocked; no automated browser-workflow pass is claimed.
- This clean install did not test fresh API-key onboarding, live CourtListener/model access, or semantic legal accuracy. Prior integration checks retain their own dates and scope.
- Mixed majority/concurrence PDF attribution remains a known model error. Exact quotations and passing tests do not validate legal conclusions or current law.
- Credential scanning covers the published file contents and the two configured development credentials. An attempt to expand the shallow clone's history failed with a connection reset; no complete-history or video credential audit is claimed.
- No final recording URL exists yet. Repository publication is complete; the final video and roster K15 submission remain separate in [FINAL_SUBMISSION.md](FINAL_SUBMISSION.md).
