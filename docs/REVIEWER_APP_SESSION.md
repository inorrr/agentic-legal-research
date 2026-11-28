# Optional developer walkthrough — superseded reviewer task

**Not part of the final reviewer package.** The user has already received interface feedback from both reviewers: they like the core components, want less unnecessary text, and want key functions to be more obvious. The planned repeat reviewer walkthrough was removed on November 27, 2026. The preparation below is retained only as an optional developer QA checkpoint; do not request another reviewer session from these instructions.

The final reviewer package includes one brief actual-interface session after the fixed-choice reading and model-explanation audit. The owner can facilitate it on their computer or by screen share; reviewers need no installation or API account. Record whether a reviewer directly used the controls, directed the owner, merely observed, or did not run the task. Facilitated observation is not evidence of independent task completion.

This session uses the actual Casework frontend and backend with the six existing public PDFs. It exercises local lexical search, source inspection, optional feedback, repeated rounds, saving, CSV export, and refresh persistence. It does **not** test live CourtListener retrieval, model planning, credential setup, fresh installation, or legal quality. Actual paired-agent explanations belong to the preceding audit. No external provider calls are made, and the UI displays a banner stating the local-only scope.

## Owner startup

Use the existing installed repository and built UI. These commands bypass the normal credential-loading launcher and never read `.env.local`:

```bash
.venv/bin/python scripts/prepare_reviewer_walkthrough.py --reviewer reviewer1
```

Reviewer 1 uses `http://127.0.0.1:5193/`. For the second reviewer, use a separate workspace:

```bash
.venv/bin/python scripts/prepare_reviewer_walkthrough.py --reviewer reviewer2
```

Reviewer 2 uses `http://127.0.0.1:5194/`. Keep the terminal open; Ctrl+C stops only that server and preserves the session. Do not send a localhost address as if it were a remote review site. Screen-share only the isolated application window. If the frontend has not been built, run `npm run build --prefix frontend` first.

The launcher copies and hash-checks only the six public PDFs and their text index into `data/reviewer-evaluation/2026-11-27-final/app-session/<reviewer>/`. Original files remain unchanged. The derived index points source links to exact local PDF copies, retaining the official origin URLs as provenance. Existing unmarked workspaces, symlink inputs/state paths, tampered PDFs, and mismatched corpus/port on resumption are rejected. Each reviewer has independent application history; the owner’s normal workspace, private matters, credentials, and shared source quota ledger are not used.

Use `--reviewer qa` for developer checks at port 5195. QA history must not be presented as either reviewer’s actions. The launcher's status route is `/walkthrough/status`, which identifies the local-only session; it is not evidence that a reviewer completed the task. Default session ports are fixed to preserve stored local PDF links on restart. If a port is occupied, stop only the matching walkthrough server or use an unused `--base` with a chosen `--port`; do not overwrite an existing session or stop unrelated servers.

## Session script

Open a fresh reviewer workspace only after the reviewer has saved Parts A and B. Use the **Probable cause and a passenger's purse** example and the **Six-case local demo** source. Keep the example's Supreme Court/date scope. This public synthetic example is separate from the three frozen comparison questions.

1. Have the reviewer create the matter and search. Ask what they think is being searched and whether a model is involved.
2. Ask them to open a result's evidence view, locate a passage/page, and open the exact local copy of the official PDF.
3. Ask them to save a case and explain how saving differs from relevance feedback. Try optional feedback with a short reason; label a control-only vote `Interface test only`, or record that it was skipped.
4. Start another search round, inspect activity, and locate the earlier round and saved case. Do not imply that new cases establish improved relevance.
5. Export the collection as CSV and inspect the saved case's identity and source link.
6. Refresh the browser and reopen the matter. Check history, feedback, and the saved collection. This does not test a server restart.
7. Collect the most useful part, the most confusing part, misleading language, and one priority improvement.

Aim for roughly 10–15 minutes, recording actual time and assistance. Mark each task completed, completed with help, blocked, or not attempted. Record errors rather than silently fixing them before the reviewer can describe the effect. Do not coach legal answers or enter assessment ratings for the reviewer.

The package-ready plain-text instructions are `data/reviewer-evaluation/2026-11-27-final/app-session/WALKTHROUGH_INSTRUCTIONS.txt`. Responses belong in the combined final reviewer form; optional CSV download is an interaction artifact, not required legal evidence. No databases, credentials, or private facts should be returned.

## Verification record

Four focused automated tests passed: actual local search/feedback/save/repeat/export flow, exact PDF bytes, disabled source/model requests, restart preservation, isolation guards, and port consistency. Test inputs are synthetic public-corpus-shaped fixtures. They do not validate the genuine PDFs' legal content or constitute reviewer use. The existing Starlette TestClient/HTTPX deprecation warning remains.

The genuine six-PDF session is prepared separately for developer browser QA. Record those observations separately from the automated tests and completed human sessions. Source/model request counts for this walkthrough are zero.

The temporary developer QA server was started immediately before the user steering arrived, then stopped without browser actions or reviewer activity. No reviewer workspaces were started. Only the `qa` workspace was initialized; its public PDF copies and manifest remain as an optional development artifact.
