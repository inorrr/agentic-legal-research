# Casework — Agentic Legal Case Research

Casework is a local case-research workspace for lawyers. Enter a question and fact pattern, find U.S. cases, inspect the source passages behind an explanation, refine later searches with optional feedback, and save an exportable collection.

The course-project implementation supports live CourtListener search and optional OpenAI assistance. It also includes a reproducible six-case local demo. **It remains a prototype: authentic source passages do not guarantee correct legal interpretation or current law.**

[Install and run](#install-and-run) · [Final project demo](https://youtu.be/wnmmn35DRI8) · [Documentation](docs/README.md) · [Engineering checks](docs/validation/FINAL_ENGINEERING_CHECKS.md)

[Demo 1 — incomplete early prototype](https://youtu.be/doyNzaxG2VA) is retained as a historical recording and does not represent every current capability.

![Casework opening screen with the new-matter form and synthetic example selector](docs/assets/casework-opening-screen.jpg)

*Opening screen in local demo mode.*

## What you can do

1. Create a matter with a research question, facts, source, and court/date filters.
2. Search available CourtListener cases or the imported local opinions. Turn on model assistance when configured.
3. Open a case's evidence, inspect exact excerpts and source links, and distinguish source reasoning from model comparisons or limitations.
4. Optionally mark a result relevant or not relevant, add a reason, or remove feedback. **Search again** uses the current feedback and preserves earlier rounds.
5. Save useful cases independently of feedback, including contrary authorities, and export the collection as CSV.
6. Set appearance, text size, spacing, and preferred explanation length. Settings and matter history persist locally.

There is no product limit on user-started rounds. Each round has a work budget, and provider quotas can require waiting. Feedback is a research aid, not permission to suppress relevant contrary cases.

## Install and run

Requires Git, Python 3.12+, and Node.js 22.12+ with npm. Verification used macOS arm64, Python 3.14, and Node 22.20; other platforms have not been independently verified. The commands below use a macOS/Linux terminal.

### First-time setup — no API key needed

Run these commands in order. Installation and the demo import require internet access; the imported local demo can then run without provider credentials.

```bash
git clone https://github.com/inorrr/agentic-legal-research.git
cd agentic-legal-research
python3 -m venv .venv
.venv/bin/python -m pip install -r backend/requirements-dev.lock
.venv/bin/python -m pip install --no-deps -e ./backend
npm ci --prefix frontend
.venv/bin/python scripts/import_demo_corpus.py
python3 scripts/start_local.py --open
```

The importer downloads six official U.S. Reports PDFs from GovInfo/Library of Congress into ignored `data/corpus/`. This local mode needs no API key and makes no model requests. Choose a synthetic example, create the matter, and select **Search collection**.

The last command builds the frontend, starts the UI/API together, and opens your browser. The address starts at `http://127.0.0.1:5173`; if occupied, the launcher chooses the next free port through 5183. **Use the URL printed in the terminal. Keep that terminal open while using Casework.**

### Start again after installation

Open a terminal in the cloned `agentic-legal-research` folder and run:

```bash
python3 scripts/start_local.py --open
```

On macOS, you can also double-click `Start-Casework.command` in that folder. Press **Ctrl+C** in the server terminal to stop; your saved research remains on this device. You do not need to reinstall dependencies or import the demo on every launch.

If the browser says the app is unreachable, restart the launcher and choose **Retry connection** or refresh. A browser tab can outlive its server. If startup reports missing dependencies, finish the first-time setup above. If every default port is occupied, choose another with `python3 scripts/start_local.py --open --port 5184`.

### Optional: live CourtListener search

Obtain your own [CourtListener API token](https://www.courtlistener.com/profile/api-token/), then run:

```bash
.venv/bin/python scripts/configure_courtlistener.py
```

Enter the token at the hidden terminal prompt. The script preserves existing OpenAI settings, writes owner-only `.env.local`, and checks one public search and one opinion, with no model calls. Restart Casework, create a new matter using **CourtListener · broader U.S. case search**, choose filters, and accept the source-query disclosure.

Live source search does not require the six PDFs. Existing local matters retain their original source. Available court choices include the Supreme Court, federal circuits, and all available U.S. courts; the last option can return state cases. Source coverage is incomplete and source access/usage terms apply to each user's account.

### Optional: model assistance

Use your own OpenAI API key and an available model. The verified project configuration used `gpt-4.1-mini`. A ChatGPT subscription is separate from API access and usage costs.

In a fresh checkout, copy `.env.example` to `.env.local` with your editor. If CourtListener setup already created `.env.local`, edit that existing file and preserve its token. Fill these backend-only settings privately:

```dotenv
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4.1-mini
```

Put your actual key after `OPENAI_API_KEY=` in the local file; do not paste it into chat, source code, or frontend variables. On macOS/Linux, restrict the file with `chmod 600 .env.local`. Restart the launcher, enable **Use AI assistance**, and accept the separate OpenAI disclosure. Model assistance is optional for either source. The launcher loads the allowlisted settings from `.env.local`; existing process environment values take precedence. The template is never loaded automatically.

## Key design choices

| Choice | Purpose |
|---|---|
| React/TypeScript/Vite UI + FastAPI/Pydantic backend | A small browser interface with typed request boundaries; one loopback server for normal use. |
| SQLite and immutable round snapshots | Keep matters, used feedback/settings, results, and saved cases inspectable across restarts. Saving and relevance votes are separate records. |
| One bounded agent loop using OpenAI Responses | Plan queries, search, read promising opinions, and finalize with explicit limits rather than unrestricted automatic research. |
| CourtListener metadata first, opinions on demand | Search a larger collection without downloading every opinion. Reuse attributable local snapshots and a persistent request ledger. |
| Same-case evidence IDs and exact source slices | Associate each analysis point with text actually delivered to the model. Reference integrity is checked; semantic support and speaker attribution are not proved. |
| Conservative duplicate grouping | Require agreeing court, date, full caption, and shared citation; retain original records and separate opinions. |
| Explicit scope and provider permissions | Preserve user court/date filters. Ask separately before sending source queries and model inputs outside the device. |

The default is **five metadata candidates per model search**, at most three distinct opinions read, and at most three final results. A round allows six model calls, eight tool calls, a 90-second deadline, and token/context guards. One correction may repair invalid structured output using already delivered sources within the remaining budget. Valid cases survive a partial failure. These limits do not guarantee completion or a hard dollar cap.

CourtListener allows up to four uncached requests per round in this implementation. A conservative persistent limiter tracks 5/minute, 50/hour, and 125/day; provider responses take precedence. Search pages and confirmed missing-text responses are cached for 24 hours. Positive opinion snapshots persist without automatic refresh. Deleting a matter does not clear the shared source cache. See [architecture](docs/development/ARCHITECTURE.md) for details.

No vector database, training pipeline, automatic cross-matter memory, or multi-agent framework is required. Explicit display/summary settings are the implemented personalization.

## Data, models, and external resources

- **Case discovery:** CourtListener / Free Law Project API supplies live metadata and opinion text. Users configure their own access; no shared token or full-text dataset is distributed.
- **Local demo:** six linked official Supreme Court PDFs—Ross, Acevedo, Knowles, Houghton, Gant, and Collins—downloaded by the importer. Fourth Amendment vehicle/container searches are the demo/evaluation topic, not the live product's topic restriction.
- **Model:** optional OpenAI Responses API through the official Python SDK. Model and source usage may incur costs.
- **Libraries:** React, TypeScript, Vite, FastAPI, Pydantic, HTTPX, python-dotenv, pypdf, FontTools, SQLite, pytest, and Playwright. Exact application/test resolutions are in the Python and npm lockfiles.
- **Assistance and provenance:** [ATTRIBUTION.md](ATTRIBUTION.md) identifies AI assistance and reused resources; [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) records dependency/source notices. Synthetic questions and fixtures are separate from real source and reviewer evidence.

Local-first is not offline: CourtListener receives opted-in queries; OpenAI receives opted-in questions, facts, feedback, and selected passages. Credentials remain backend-side. Runtime databases, cached queries, imported PDFs, full transcripts, and original reviewer submissions are excluded from the source release. No telemetry service is implemented. This is a single-user loopback application, not a publicly hosted multi-user service.

## Test and evaluate

From the project root after installation:

```bash
.venv/bin/python -m pytest backend/tests -q
npm run test:transport --prefix frontend
npm run test:source --prefix frontend
npm run build --prefix frontend
.venv/bin/python scripts/smoke_local_workspace.py
```

Backend tests create synthetic fixtures and require no provider keys or private review files. The HTTP smoke test uses the imported official corpus and a disposable workspace on port 8011. For a simulated source outage/recovery check, with no external provider traffic:

```bash
.venv/bin/python scripts/serve_failure_demo.py --check --report data/failure-check.json
```

Optional Playwright checks require a Chromium installation and permission to launch it:

```bash
cd frontend
npx playwright install chromium
npm run test:e2e
```

They build the app and use a disposable server on port 5185, with providers disabled and the local corpus imported. Override the port with `CASEWORK_E2E_PORT`. Automated Chromium bootstrap was blocked in the development environment; direct browser observations are recorded separately and are not an automated browser pass.

**Recorded evidence:** Published implementation `33d373d` passed a clean Git-checkout installation, 289 backend tests, nine frontend checks, production build, six fresh PDF imports, local HTTP scenarios, simulated outage/recovery, and launcher checks. Separate direct browser checks covered search, feedback, saving, export, and persistence. See [engineering checks](docs/validation/FINAL_ENGINEERING_CHECKS.md) and [published clean-checkout verification](docs/validation/FINAL_PUBLISHED_CHECK.md) for tested revisions and limitations.

The frozen five-versus-twenty comparison has six real agent attempts, including one token-limit failure. Two reviewers supplied preparation/selection feedback; only one completed the final assessment. Both human conditions yielded 8/9 relevant selections; the evidence does not establish a general list-size winner. [Final findings](docs/evaluation/FINAL_REVIEW_FINDINGS.md) distinguish reviewer judgments, exact quotation checks, and source qualifications.

## Main limitations

- Explanations can misstate facts or attribution despite authentic passages. A later Houghton diagnostic attributed concurrence reasoning to the court on a mixed PDF page. Inspect the actual opinion; the fixes have no new reviewer assessment.
- Retrieval is bounded and not exhaustive. Missing text, short records, provider outages/quotas, and model limits can produce partial or failed rounds.
- Subsequent treatment and current-law validity are not checked. Source text may include syllabi or separate opinions; PDF pages are not reporter pinpoints.
- An interrupted in-flight round is not resumable. Completed work and source-request accounting persist; retrying is not an exactly-once billing guarantee.
- Automatic memory, memos, webhooks, desktop installers, additional providers, and arbitrary export folders remain deferred.

## Project map and documentation

```text
backend/             API, agent, source adapters, persistence, and tests
frontend/            Browser interface and frontend tests
scripts/             Setup, launcher, evaluation, and validation tools
examples/            Synthetic questions, seed metadata, and templates
docs/
  development/       Architecture, developer guide, data sources, and testing
  evaluation/        Reviewer methods and findings
  validation/        Installation, test, and failure-check reports
reviews/             Local-only reviewer submissions; public README only
data/                Local generated files and runtime state; ignored
```

Use the [documentation index](docs/README.md) to find a guide or report. The public root contains the README, license/attribution notices, launcher, and configuration.

[Development guide](docs/development/DEVELOPMENT.md) · [Architecture](docs/development/ARCHITECTURE.md) · [Testing](docs/development/TESTING.md) · [Review findings](docs/evaluation/FINAL_REVIEW_FINDINGS.md) · [Existing-tools comparison](docs/EXISTING_TOOLS_COMPARISON.md)

## License

Casework's original code and documentation are available under the [MIT License](LICENSE), copyright © 2026 Yinuo Zhao. Third-party code, data, excerpts, and other materials retain their own terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The software license does not include source/model service access or API usage costs.

Individual course project by Yinuo Zhao. The public source repository is [inorrr/agentic-legal-research](https://github.com/inorrr/agentic-legal-research).
