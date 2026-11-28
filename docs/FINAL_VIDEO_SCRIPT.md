# Casework final video script — about 3½ minutes

Updated November 28, 2026. Target **3:30 (210 seconds)**. This final script supersedes the midpoint's seven-section 4:10 recording plan for the final submission. Read only the blockquotes; square brackets describe screen actions. Rehearse once and shorten pauses or navigation before increasing narration speed.

| Time | Focus | Screen |
|---|---|---|
| 0:00–0:35 | Project, problem, revealing example | Casework and recorded Houghton source inspector |
| 0:35–1:00 | Technology and data flow | Architecture summary |
| 1:00–1:45 | Important code | Search endpoint, agent loop, evidence validator |
| 1:45–2:45 | Working demonstration | Fresh local search, inspect, feedback, repeat, save/export |
| 2:45–3:30 | Evidence and limitations | Findings and engineering-check summaries |

## 0:00–0:35 — Project and problem

[Show Casework. Put “Yinuo Zhao · Individual project” on screen. Open the recorded Houghton result; visibly label this segment “Previously recorded model output.” Show its second reasoning point, click its passage button, then show the preceding “Justice Breyer, concurring” boundary.]

> My project is Casework, a local case-research workspace for lawyers. I’m Yinuo Zhao, and this is my individual project.
>
> Lawyers search past decisions to support arguments, identify contrary authority, and compare important facts. Finding a case is only the beginning; they must inspect what it actually says.
>
> Here is a revealing failure: the agent linked real text but attributed concurrence reasoning to the court. Casework exposes the claim and source together, but that attribution problem remains.

## 0:35–1:00 — Technology

[Show a compact architecture view: React browser interface → FastAPI → SQLite, CourtListener, and optional OpenAI. Label the six official PDFs “Local demo fixtures.”]

> The interface uses React and TypeScript, with a Python FastAPI backend and SQLite for local history, feedback, and saved cases. CourtListener supplies broader U.S. case search. Optional GPT-4.1 mini assistance plans searches and reads opinions. Users supply their own API access. Local storage does not mean offline: authorized queries and model prompts leave the device.

## 1:00–1:45 — Code

[Open `backend/src/legal_research/main.py`, nested `search()` inside `create_app()`. Show consent checks and the stored feedback snapshot. Switch to `research_agent.py`, `AgentLimits` and `run_research()`. Finish at `_validate_analysis()` and highlight same-case evidence lookup. Use the code map below; do not scroll through the whole file.]

> The search endpoint checks source and model consent separately and preserves the matter’s court and date filters. Each round stores the feedback it actually used.
>
> The agent loop has explicit call, time, and token limits. It receives five candidate records per search and reads at most three opinions. It reserves capacity to finish and can attempt one correction within the remaining budget.
>
> The validator binds each analysis point to evidence delivered for that same case, then copies the source text. Valid cases survive another item’s failure. These are structural checks; they cannot prove legal correctness.

## 1:45–2:45 — Working demo

[Switch to a fresh disposable local workspace. Choose “Arrested driver and a backpack in the car,” create the matter, and click **Search collection**. Show that **Use AI assistance** is off.]

> Here I’m running a fresh search over six official opinions, with cloud assistance off. This is the reproducible local demo; the CourtListener integration searches a larger collection.

[Open Gant’s **Inspect evidence**, show a passage and official-source link, then close. Click **Save case** and point to the still-unselected relevance buttons.]

> I can inspect the source and save a useful case. Saving does not mark it relevant, and a case against my position may still belong in the collection.

[Mark **Relevant**, enter `secured driver arrest offense`, click **Save reason**, then **Search again**. Expand **Search activity** to show the reason. Click **Export collection · CSV**.]

> Feedback is optional. I add a reason, search again, and inspect the recorded activity. Earlier rounds and saved cases remain available. I can repeat this workflow and export the collection. Each round is bounded, while the user can start further rounds within provider limits.

## 2:45–3:30 — Evidence and remaining risks

[Show the three-question results table from FINAL_REVIEW_FINDINGS.md and the engineering-check totals. Keep the “one final reviewer” qualification visible. End on the repository README.]

> One final reviewer found eight of nine selected cases relevant under both five- and twenty-candidate conditions, so this does not establish a winning list size. The original explanations also contained material errors.
>
> The engineering checks passed 289 backend tests, nine frontend checks, and the build. Direct browser checks covered persistence and simulated outage recovery; automated browser launch was blocked.
>
> Important limits remain: incomplete source coverage, API costs and quotas, no verified current-law status, and mixed-opinion attribution. The project delivers an inspectable research workflow, with the lawyer responsible for evaluating the authorities.

## Code map and recording preparation

Function names are the stable anchors; line numbers may move before the published revision.

| View | File and anchor | What to highlight |
|---|---|---|
| Request boundary | [main.py](../backend/src/legal_research/main.py), `create_app()` → `search()` (currently line 161) | Separate consent, fixed matter scope, feedback/round persistence |
| Agent policy | [research_agent.py](../backend/src/legal_research/research_agent.py), `AgentLimits` (line 87), `run_research()` (line 425) | Five candidates, three reads, limits, bounded correction and retained valid results |
| Evidence binding | [research_agent.py](../backend/src/legal_research/research_agent.py), `_validate_analysis()` (line 308) | Same-case delivered evidence, attribution structure, copied source text |
| Optional adapter view | [courtlistener.py](../backend/src/legal_research/courtlistener.py), `CourtListenerSource.search()` / `get_case()` | Fixed filters, lazy reads, cache and request allowance |

Prepare the following before recording:

- Build the UI and import the local demo corpus using the [README](../README.md). For a disposable local workspace with both providers disabled, run `.venv/bin/python scripts/serve_e2e.py --port 5185` and keep its terminal open. It copies the imported public corpus and creates a temporary database; use a free port if 5185 is occupied.
- Keep the recorded-output browser separate from the fresh local demonstration. The prepared local playback workspace is `data/release-validation/2026-11-27/model-ui-playback/`; it contains actual output from `data/live-checks/20261128T040614201532.json`. These ignored local artifacts are not prerequisites for installing the public app. Do not edit the model output to remove its attribution error or call playback a new model request.
- At the opening, show Houghton point 2 and `us_scotus_1999_houghton:p13:e2`; the preceding excerpt contains the explicit concurrence boundary. The actual output, not a recreated quotation, is the evidence. See [engineering checks](FINAL_ENGINEERING_CHECKS.md).
- Prepare the three code positions in separate editor tabs. Enlarge text enough to read and hide terminals containing configuration, unrelated files, private matters, or reviewer contact details.
- Use the final verified repository revision on the closing screen. Do not display a stale local Git SHA as the submitted revision.
- Confirm the new video has audible narration, legible code/source text, a working demo, an accurate playback label, and a duration near 3½ minutes. The final URL is not yet available; keep Demo 1 identified as a historical prototype recording.

## Delivery

The final repository must contain the implementation and everything required to build/run it. Its README must explain the product, setup, key design choices, and external tools/data, as required by the [official final-project specification](https://onexi.org/project.html#deliverable-3-final-project).

Once the final recording is uploaded, place **that new URL** in **Project Final (Video), K15** on the owner's roster row. Verify the repository URL in **J15** and leave the midpoint video in **H15** unchanged. Do not use a placeholder, the midpoint URL, or a local file path in K15. Private course/email links are intentionally not included in this public document. Record the actual submitted URL and revision only after those actions occur.
