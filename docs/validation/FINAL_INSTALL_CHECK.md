# Current-source installation check — November 27, 2026

Historical checkpoint: the later [published implementation checkout](FINAL_PUBLISHED_CHECK.md) passed on November 28. Fingerprints and “current source” references below describe the November 27 checkpoint, not later publication/documentation edits.

**Passed for the final runtime fingerprint below.** This check uses an explicit source copy of the current working tree, a new Python virtual environment, a new npm dependency directory/cache, fresh downloads of the six official demo PDFs, and disposable local workspaces. No existing dependencies, credentials, research databases, source caches, or downloaded PDFs were copied.

This is **not a clean Git checkout of a published final revision**. The working tree contains unpublished changes and local Git metadata does not identify them. The source manifest records the exact tested contents. A final published-checkout check remains a separate release task. The [earlier clean checkout](FRESH_INSTALL_CHECK.md) applies only to its recorded published commit.

## Environment and isolation

| Item | Recorded value |
|---|---|
| System | macOS 26.6.2, arm64 |
| Python | 3.14.0 |
| Node.js / npm | 22.20.0 / 10.9.3 |
| Install directory | `/var/folders/02/bg5krrfx4s7dp76fsxr1pfcr0000gn/T/casework-final-install-08aaav6m/repo` |
| Python install | New venv; locked dependencies installed with pip cache disabled; editable application installed without copying an earlier environment |
| Frontend install | `npm ci` into a new `node_modules`, with a new npm cache |
| Providers | OpenAI and CourtListener credentials removed from subprocess environments; no `.env.local` in the source copy |
| Source copy | Initially 112 allowlisted files; final refreshed snapshot has 115. Raw reviews, runtime data, credentials, `.git`, dependencies, and build output excluded |
| Initial runtime fingerprint | `f109e42bfafa8e7f929720e59a13ff06b196ac4be42c4dae5b9115e7de5c964b` |
| Full-suite runtime checkpoint | `1075b4664abc007134b66e925adb8e30c5b43ded40317eae9d87ebdd06813faa` |
| Latest runtime fingerprint after card fallback fix | `346265caeb4d8ae4f9cce3cc15a7e91c247bee1b1cb816433fe5158da5d93e60` |
| Final full source-copy fingerprint | `1435cba02a4803abbe5d465e870c885975efc1efea45c0d572223f2d1b79a5ec` |

`scripts/check_release_snapshot.py` creates the explicit source copy and SHA-256 manifest. Synthetic checks verified its exclusions and rejection of existing destinations and symlink sources. The manifest fingerprints file paths, sizes, and content hashes; its runtime subset covers backend, frontend, scripts, and examples, separately from documentation.

## Executed initial checks

| Step | Result |
|---|---|
| New Python venv and locked install | Passed |
| Editable backend installation | Passed |
| New npm installation | Passed; npm reported zero vulnerabilities at check time |
| Backend suite | 275 passed; one existing Starlette TestClient/HTTPX deprecation warning |
| Frontend unit checks | Nine passed: three transport and six source/control checks |
| TypeScript and Vite production build | Passed |
| `pip check` | No broken requirements; pip also noted the default cache was unwritable and disabled it |
| Official PDF importer | Six fresh downloads imported; zero failures; 175 pages, 378,221 characters |
| Normal single-origin launcher | Passed; health, bootstrap, HTML, JavaScript, and CSS returned HTTP 200 |
| Fresh bootstrap | Six local cases, zero matters, model unavailable, CourtListener unavailable as expected without credentials |
| Three real local HTTP scenarios | Passed: source excerpts, feedback/repeat search, independent saved cases, CSV, fixed scope, and restart persistence |
| Copied-source credential scan | 112 files checked against both configured credential values in memory; zero matches. Generic OpenAI-key pattern also found zero candidates. No credential values were logged. |

The PDF importer and dependency installers used the network. There were zero CourtListener or model research requests in this installation check. Backend tests simulate external services; the HTTP smoke uses genuinely downloaded public opinion text. The initial launcher-check harness used an outdated bootstrap field name, was corrected to the actual capabilities contract, and then passed; the application endpoints had returned HTTP 200 in both attempts. Both temporary launcher processes and smoke-test servers stopped.

## Final runtime recheck

The initial 275-test checkpoint preceded further grounding/validation adjustments, the actual process-interruption test, a diagnostic-script change, and a UI-label correction. After those changes stabilized, all changed allowlisted source files were refreshed in the newly installed environment. `source_manifest_final.json` records each old/new content hash and the final fingerprint; the original manifest/results remain intact. Both dependency lockfiles were unchanged, so dependencies were not reinstalled or copied from the user's environment.

| Final check | Result |
|---|---|
| Backend suite in the isolated installation | **289 passed**, including the real process-kill/restart regression; one existing TestClient/HTTPX warning |
| Frontend unit checks | **Nine passed** |
| TypeScript/Vite build after UI update | Passed |
| Launcher at the full-suite checkpoint | Passed: HTTP 200 for health, bootstrap, HTML, final JavaScript, and CSS; six local cases, zero matters, external providers unavailable |
| Manifest integrity | All 115 copied file hashes match; the runtime subset matches the current project source |
| Final selected-source credential scan | Both configured credential values checked in memory; zero matches across 115 files. Generic OpenAI/GitHub/AWS-access-ID/private-key patterns returned zero candidates. |

The fresh PDF import, dependency installation/consistency check, and three lexical HTTP smoke scenarios belong to the initial checkpoint and remain applicable to unchanged components. The final launcher and full backend/frontend checks were rerun after the source refresh. Temporary final-check servers stopped. This sequence verifies the refreshed runtime in a newly installed environment; it does not retroactively change the initial test count or imply a new Git checkout.

An independent read-only audit verified the initial 112-file manifest, then the refreshed 115-file snapshot, 75 runtime files, unchanged locks, 289/9 test results, build, and stopped launcher.

### Final card fallback adjustment

A subsequent rendered-browser check found that a structured result with a limitation but no comparison showed the full concatenated explanation as its card preview. Only `frontend/src/main.tsx` changed to prefer the limitation before the legacy explanation. That file was copied into the isolated installation; its SHA-256 changed from `c8cd725be931053d6dfde99c3e27f5bef3bf1f91a8e71df5a15d69de2358311a` to `986866abfe7dc4e17c984e7937f5c240bfb70f727db24b6fe08afb3a10acd426`.

The TypeScript/Vite build passed again. All 115 copied file hashes match the updated manifest; its runtime subset matches the current project. The two configured-credential and generic-pattern scans again returned zero matches. Backend files, dependency locks, and frontend helper logic were unchanged, so the 289 backend and nine frontend unit tests were not repeated for this rendering-only adjustment. The earlier launcher/HTTP observations remain labeled at their checkpoint; the exact rendered-case recheck belongs to the separate manual browser record.

`source_manifest_before_ui_fallback.json` and `integrity_before_ui_fallback.json` retain the independently audited checkpoint. The latest manifest records this additional one-file delta and new fingerprints. Documentation may receive later result-count edits without changing the separately recorded runtime fingerprint.

## Evidence boundaries

- This verifies installation and engineering behavior on one Mac, not other platforms or every supported runtime version.
- It does not verify API credential onboarding, current legal validity, complete retrieval, or explanation correctness.
- The frontend agent's two Playwright tests were blocked before page creation by macOS browser-launch permissions. They were not rerun here; no automated browser workflow pass is claimed.
- Manual browser observations belong to the separate browser/outage record. HTTP responses and unit tests are not a substitute for rendered interactions.
- Credential scanning covers the selected source copy, not Git history, the remote repository, video frames, or unrelated files.

Reports, commands, durations, source manifests, and scoped scans are under `data/release-validation/`. Temporary dependency logs and the installation remain at the path above; all user-owned workspaces and frozen reviewer/agent artifacts remain separate.
