# Source failure and recovery check

This rehearsal exercises the real application endpoint, CourtListener adapter, request accounting, saved history, and export. **CourtListener responses are simulated.** Direct browser interaction verified failure, retained work, CSV export, and recovery on November 27, 2026. This establishes a developer browser walkthrough of the simulation, not a real provider outage or successful live recovery.

## Direct browser check — completed November 27, 2026

The ChatGPT in-app browser interacted with the isolated single-server rehearsal at `http://127.0.0.1:5180`. The record is `data/release-validation/2026-11-27/browser-outage-check.json`; its code hashes identify the tested checkpoint rather than an eventual published commit.

| Evidence type | Observed result |
|---|---|
| Direct browser interaction | Simulation banner visible; source consent gated Search again; a fresh query produced a visible failed round. |
| Direct browser interaction | Earlier round selectable and the original saved record retained. CSV downloaded through the UI; its one original row was verified. |
| Direct browser interaction | Switching the injected transport to recovery produced a new completed round. All three rounds and the saved case persisted after reload; the source inspector explicitly labeled the fixture synthetic. |
| Supplemental HTTP/state assertions | Failed round used one transport attempt and zero cache hits; recovery used two attempts and zero cache hits. Status history was completed → failed → completed. |
| External traffic | Zero external CourtListener requests and zero model calls. Request counts above are attempts through injected HTTPX transport. |

Screenshots are `browser-evidence/source-failure.jpg` and `browser-evidence/source-recovery.jpg`; the downloaded file is `browser-evidence/selected-cases-after-failure.csv`, all relative to `data/release-validation/2026-11-27/`. The temporary browser tab was closed. This was developer QA, not a reviewer session or legal-quality assessment.

A separate direct browser check of the official-PDF workspace created a synthetic matter, opened Gant evidence, saved independently of relevance, used feedback in round 2, and cleared feedback before round 3 while retaining the saved case. See `local-browser-check.json` in the same evidence directory and [FINAL_ENGINEERING_CHECKS.md](FINAL_ENGINEERING_CHECKS.md). Those observations do not establish cloud-model behavior.

Automated Playwright testing remains separate: Chromium was denied process bootstrap before any page opened. No automated browser-workflow pass is claimed. Direct CUA interactions above are actual page observations, not assertions against returned HTML or screenshots of expected output.

## Earlier automated and HTTP checkpoint

On 2026-11-26, five focused automated tests and a real loopback HTTP check passed. The HTTP check started a separate application process and used a temporary workspace. It verified:

- An uncached source request reached the simulated HTTP transport and received HTTP 503: one request attempt, zero cache hits, and the recorded category `source_unavailable`.
- The previous round and saved collection remained exactly unchanged. CSV export still contained the saved record after the failure.
- Switching the simulated transport to recovered and starting another round completed a search and opinion read: two request attempts, zero cache hits, one synthetic result.
- All three rounds remained in history, and the original saved record remained selected.
- Model access was disabled. There were **zero external source requests and zero model calls**. The report's `api_requests` counts attempts through the mocked source transport, not actual external traffic.
- The served HTML contained the explicit simulation banner. This verifies returned HTML, **not browser rendering or interaction**.

The focused tests also cover a simulated connection timeout, blocked model use, refusal to overwrite an unmarked workspace, and preservation of existing rehearsal state. An existing Starlette TestClient/HTTPX deprecation warning remains.

Reproduce from the repository root:

```bash
.venv/bin/python -m pytest backend/tests/test_failure_rehearsal.py -q
npm run build --prefix frontend
.venv/bin/python scripts/serve_failure_demo.py --check --report data/failure-rehearsal-http-check.json
```

The JSON report is local and ignored by Git. The automated check stops its server and removes its disposable database afterward. It does not touch your normal workspace, presentation history, credentials, or shared CourtListener quota ledger.

## Reproduce the browser walkthrough

The recorded walkthrough above is complete. The steps below are a developer reproduction guide, not another reviewer task.

Start a dedicated rehearsal server and leave its terminal open:

```bash
.venv/bin/python scripts/serve_failure_demo.py --mode unavailable
```

Open `http://127.0.0.1:5180/`. If that port is occupied, add `--port 5181` and use that port. The persistent rehearsal workspace is `data/failure-rehearsal/`; the launcher refuses an existing unmarked directory. This launcher never loads `.env.local`, uses a fake source token, disables the cloud model, and routes all source requests to `httpx.MockTransport`. Its synthetic case links open a local fixture page. Do not present its records as real court cases.

1. Confirm the banner **“Failure rehearsal — simulated CourtListener, no external calls.”** Select **SYNTHETIC outage rehearsal — not legal research**. Confirm one previous round and one saved record.
2. Leave **Use AI assistance** off. Accept the CourtListener query-sharing disclosure, then expand **Search options & limits** and enter a new unique query in **Keywords or quoted phrases**. Use a new suffix each rehearsal so an earlier cached success cannot hide the injected outage.
3. Click **Search again**. Confirm a failed-round alert and source-unavailable reason, with guidance that earlier rounds and saved cases are kept. The November 27 browser run observed the failed message; record the actual wording if it changes in a later revision.
4. Navigate back to round 1, inspect the saved collection, and export CSV. Record whether the earlier result, selection, and download remain usable. Return to the failed round and inspect its activity.
5. In another terminal, switch the simulated service to recovered:

```bash
.venv/bin/python scripts/serve_failure_demo.py --set-mode recovered
```

6. Return to the app, accept any required source disclosure again, and click **Search again** using the same query that failed. Confirm a new completed round containing **SYNTHETIC recovery record — not a legal case**, while the failed round, prior round, and saved record remain. Open the fixture passage; it explicitly states that it is not legal authority.
7. Optionally switch to `--set-mode timeout`, choose another uncached query, and repeat. Expected detail: **“CourtListener could not be reached. Check your connection and try later.”**

Use `--workspace /absolute/path/to/a/new-rehearsal-directory` on both the server and mode-switch commands if keeping separate sessions. The normal adapter's local request limits remain active within this separate rehearsal; wait if repeated practice reaches them. Do not delete a live workspace or shared ledger to bypass limits. Ctrl+C stops the rehearsal without deleting its local history.

## Reporting the result

In the final demonstration, label this **simulated source failure** and describe the observed preservation and recovery behavior. Use the captured code hashes and screenshot/CSV records for provenance. A later revision requires checks appropriate to its changes; this record does not verify an unknown future build. Keep browser observations, supplemental HTTP/state checks, automated tests, and legal explanation assessments distinct.
