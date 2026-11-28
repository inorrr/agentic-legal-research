# Midpoint Video Script — Approximately Four Minutes

Updated 2026-11-18 to follow the seven sections supplied by the user. Their suggested durations total **4 minutes 10 seconds**, which fits an approximately four-minute video. The schedule below follows those durations. Rehearse with a timer; if targeting exactly 4:00, shorten the pitch and technology sections by five seconds each.

This is a script for the revised recording, not a claim that the existing [Demo 1](https://youtu.be/doyNzaxG2VA) already satisfies the new format. Keep the product labeled **incomplete / work in progress**. Only the paragraphs in blockquotes are spoken; square brackets describe screen actions.

## Before recording

- Open the app, a simple title/stack view, and the three code files below. Increase editor font size and bookmark the relevant symbols so navigation does not consume the code minute. Do not open credential files or account settings.
- Use the public/synthetic passenger-purse example with CourtListener selected. The question is: **How do courts address searches of passenger-owned containers when police have probable cause to search a vehicle?** Keep the court/date filters visible.
- Complete two genuine research rounds during rehearsal. Between them, save a case-specific feedback reason. Confirm the second round's recorded feedback snapshot includes that reason, then leave it unchanged: case cards show current feedback, not the historical snapshot. Respect any provider wait shown between rounds. Choose an actual returned case whose passage you can explain; do not assume a particular case will appear.
- The one-minute demo below explicitly shows those completed rounds. It does not portray cached or historical results as a new live search. If the rehearsed round failed, use the actual failure as a prototype limitation or complete a successful rehearsal before using the success narration.
- Keep one case available to save and export during the demonstration. Keep the full workflow rehearsal in [MIDTERM_WALKTHROUGH.md](MIDTERM_WALKTHROUGH.md); it is longer than the recording segment.
- Check the remote revision before recording. The last verified publication was `23b459c2c5cab69327c198d76fbbe545edb8ae3c`; local Git history was not advanced because this session could not write `.git`. Record the revision actually demonstrated rather than assuming local `git rev-parse HEAD` identifies the working code.

## 1. Introduction — 0:00–0:10

[Show “Casework — Demo 1 / Work in progress” and “Yinuo Zhao — Individual project.”]

> My project is Casework, a case-research assistant for lawyers. I'm Yinuo Zhao, and this is my individual term project.

## 2. Pitch — 0:10–0:40

[Show the research question and a case card with its evidence link.]

> Finding cases is only part of legal research. Lawyers also need to compare the facts, inspect the reasoning, and decide which cases deserve closer attention, including cases that challenge their position. Casework brings those steps into one workspace: search, inspect supporting passages, provide feedback, and build a saved collection. The goal is to make that workflow easier to follow and review.

## 3. Technology — 0:40–1:10

[Show a concise stack view: React / TypeScript / Vite → FastAPI / Python → SQLite; external services: CourtListener and OpenAI.]

> The interface uses React and TypeScript, with a Python FastAPI backend and SQLite for local storage. CourtListener supplies U.S. case search and opinion text. GPT-4.1 mini, through the OpenAI Responses API, chooses search and reading tools within a custom agent loop. Users supply their own API credentials. Research history stays local, while opted-in searches and model analysis use external services.

## 4. Code — 1:10–2:10

[1:10–1:20: Open `backend/src/legal_research/main.py`, the `/api/matters/{matter_id}/search` endpoint. Highlight the `run_research(...)` call and `feedback_snapshot`.]

> This endpoint loads the question, feedback, and previously seen cases, starts research, and saves the round with a snapshot of the feedback used.

[1:20–1:55: Switch to `backend/src/legal_research/research_agent.py`. Show `source_policy()`, then the final loop resolving `proposed.evidence_ids` against `delivered_evidence`.]

> The agent loop controls the work. It prioritizes reading opinions before spending more requests on searches. Each search returns up to five candidates, and the final response can include up to three cases. Each cited passage must reference evidence already retrieved for that case. The application copies the stored source text; it rejects unknown evidence references. That verifies quotation provenance, not legal interpretation.

[1:55–2:10: Switch to `backend/src/legal_research/courtlistener.py`, `CourtListenerSource.search()`. Highlight fixed filter parameters and the opinion-read reserve.]

> The CourtListener adapter preserves court and date filters, caches responses, and reserves reading capacity within four uncached source requests per round.

## 5. Demo — 2:10–3:10

[2:10–2:20: Open the prepared CourtListener matter and select its first completed round. Keep the question and filters visible.]

> This example concerns a passenger's purse during a vehicle search. I'm showing two completed research rounds, so we can focus on the workflow.

[2:20–2:35: Click **Inspect evidence ↗** for one actual result; show its excerpt, opinion identity/text-section label, and source link. Close the viewer and click **＋ Save case**.]

> Each result includes an explanation and an inspectable source passage. I can open the evidence and save a useful case independently of its relevance rating.

[2:35–2:55: Show the case-specific feedback saved before round two. Point to **Search again →** without starting a new request. Use **Search round** to select the completed second round, then expand **Search activity · round 2**.]

> Here is feedback I saved before the second round. Search again uses that feedback while retaining the explicit filters. The activity view shows the queries and reading actions actually taken. Earlier rounds remain available for comparison.

[2:55–3:10: Open **Saved cases**, click **↓ Export collection · CSV**, and show the downloaded rows.]

> Finally, I can export my saved cases as a CSV for further review.

## 6. Risks — 3:10–3:40

[Show three short risk labels: “Legal interpretation,” “Limited retrieval,” and “API reliability.”]

> The main risk is legal reliability: an accurate quotation can still be interpreted incorrectly. The small candidate shortlist may miss important or contrary cases, and the system does not check whether a case remains good law. Source limits, missing text, and response times also affect usability. This is an incomplete prototype, and professional review is still pending.

## 7. Next steps — 3:40–4:10

[Show three priorities: “Reviewer walkthrough,” “Retrieval evaluation,” and “Reliable installation and recovery.” End on the project/repository name.]

> Before the final submission, I'll run a walkthrough with my reviewer, assess explanation support and contrary-case discovery, and measure user effort. I'll compare five versus roughly twenty candidate records while keeping reading budgets fixed, and document how the workflow compares with existing tools. I'll also improve failure recovery and verify installation from a clean checkout. The priority is a dependable, reviewable working product.

## Recording checks

- Cover all seven sections; the code and product demo each receive approximately one minute.
- Use “I” for this individual project. A partial prototype is explicitly acceptable under the supplied requirements.
- Do not claim the second round improved relevance merely because the query changed or new cases appeared.
- Show actual completed round history. If substituting footage of a fresh search, label shortened waits and keep the recorded feedback/action sequence intact.
- Keep the existing Demo 1 URL until a replacement recording is supplied. Do not mark the revised video or submission complete before it exists.
- Webhooks, automatic preference learning, generated memos, and other extensions are outside this short closing plan; they remain future ideas rather than promised implemented features.
