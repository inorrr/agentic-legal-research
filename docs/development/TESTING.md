# Testing Casework

Install the dependencies using the [README](../../README.md). Run the commands below from the repository root. Backend tests use synthetic fixtures and need no provider credentials or private reviewer files.

## Automated checks

```bash
.venv/bin/python -m pytest backend/tests -q
npm run test:transport --prefix frontend
npm run test:source --prefix frontend
npm run build --prefix frontend
```

The backend suite covers filters, consent, budgets, evidence references, persistence, duplicate handling, export, and failure/recovery behavior. Frontend checks cover transport and source rendering helpers; the build checks TypeScript and bundles the interface. These checks do not establish legal accuracy.

## Local HTTP and failure checks

Import the six official demo PDFs once, then exercise the local application using disposable state:

```bash
.venv/bin/python scripts/import_demo_corpus.py
.venv/bin/python scripts/smoke_local_workspace.py
.venv/bin/python scripts/serve_failure_demo.py --check --report data/failure-check.json
```

The importer downloads public source PDFs. The smoke check uses port 8011 and imported local opinions. The failure rehearsal simulates CourtListener being unavailable; it does not contact CourtListener or a model. It checks that prior history and saved cases survive, export remains available, and a new round can recover. See [the outage guide](../validation/SOURCE_FAILURE_CHECK.md) for a separate visual walkthrough.

## Browser checks

```bash
cd frontend
npx playwright install chromium
npm run test:e2e
```

Playwright uses a disposable workspace and server on port 5185, with external providers disabled. Import the local corpus first. `CASEWORK_E2E_PORT` can select another port. Browser installation and launch depend on the host environment. Chromium bootstrap was blocked on the development Mac; no successful automated browser run is claimed for that environment.

For a manual check, create a synthetic local matter, search, open evidence, give and remove relevance feedback, save a case independently of feedback, search again, inspect earlier rounds, export CSV, and reload/restart. Record what was actually observed separately from API responses and unit tests. Use disposable state for failure simulations.

## Recorded results and evaluation

- [Published clean-checkout verification](../validation/FINAL_PUBLISHED_CHECK.md): exact revision, fresh installation, 289 backend tests, nine frontend checks, build, import, HTTP scenarios, and launcher verification.
- [Engineering checks](../validation/FINAL_ENGINEERING_CHECKS.md): direct browser observations, source/model diagnostics, and remaining accuracy limitations.
- [Reviewer findings](../evaluation/FINAL_REVIEW_FINDINGS.md): the separate human assessment, including errors and study limits.
- [Scripts guide](../../scripts/README.md): optional source probes and evaluation tooling.

Live CourtListener/OpenAI probes require separately configured access, consume source quota or model usage, and are not part of the offline suite. Original reviewer submissions and captured run artifacts are local evidence, not required test fixtures. Keep original evaluation results unchanged when testing later code revisions.
