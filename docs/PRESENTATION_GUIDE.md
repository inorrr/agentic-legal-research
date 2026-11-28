# Casework Demo 1 — Presentation Guide

Prepared 2026-11-18 for the approximately four-minute midpoint format. The product remains an incomplete prototype. The eight-slide deck covers all seven required sections, with the code minute split across two slides.

## Archived local deck

- Editable PowerPoint, local-only: `data/presentation/Casework_Demo_1.pptx`
- PDF, local-only: `data/presentation/Casework_Demo_1.pdf`
- Slide overview, local-only: `data/presentation/Casework_Overview.png`

These generated files and their private local workspace are excluded from the public source release. The archived HTML/plain-text review packages are also retained locally. A fresh checkout can build and run Casework using the [README](../README.md); it does not contain this historical deck or presentation database.

The PowerPoint includes narration and square-bracket screen actions in its speaker notes. Use Presenter View while recording. The target is **4:10**, matching the sum of the supplied section durations; shorten pitch and technology by five seconds each if aiming for exactly four minutes.

| Slides | Section | Time |
|---|---|---|
| 1 | Introduction | 0:00–0:10 |
| 2 | Pitch | 0:10–0:40 |
| 3 | Technology | 0:40–1:10 |
| 4–5 | Code | 1:10–2:10 |
| 6 | Product demo | 2:10–3:10 |
| 7 | Risks | 3:10–3:40 |
| 8 | Next steps | 3:40–4:10 |

## Use the prepared app

For the original local archive only, the prepared presentation used **http://127.0.0.1:5176**. No running server at that address is implied by a fresh checkout. This presentation workspace contains a copy of genuine, previously completed public-scenario integration history. Original user workspaces and the original source-check database are preserved. The source cache and request ledger remain shared, so the presentation does not bypass provider limits.

In the original local archive, if the presentation server has stopped, double-click `data/presentation-session/Start-Presentation.command` and keep that terminal open. Port 5175 is a separate main workspace; use 5176 for this presentation.

1. Select the passenger-belongings matter. There are three historical rounds: rounds 1 and 3 are source-only; **round 2 is model-assisted**.
2. Select **Search round 2** to show State v. Nix, State v. Hall, and State v. Lynn. Open an actual evidence passage and its source link. Save a currently unsaved case if demonstrating the save action.
3. Select round 1 to show the saved feedback on State v. Lewis. Leave the reason unchanged: it matches the snapshot used by round 2. Return to round 2 and expand its activity.
4. Point to **Search again** to explain the repeat-search workflow. In the supplied screenshot, the source/model consent boxes are unchecked, so the button is disabled; a new model-assisted round requires both disclosures to be accepted. The prepared demo does not require a new external request; clearly describe the displayed results as completed rounds.
5. Open the saved collection and export CSV. Two saved cases were present and exported successfully during preparation; the row count will increase if you save another case during the demo.
6. Return to slide 7 for risks and slide 8 for next steps.

Slide 6 contains the user-supplied screenshot of the actual Casework interface, preserved intact. It shows completed model-assisted round 2 with three case results and two saved cases, State v. Lewis and State of Tennessee v. Andre JuJuan Lee Green. The result explanations and evidence passages are below the visible area; open the prepared app to demonstrate them. The unchecked source/model disclosures explain the disabled Search again button. This is a completed-round view, not a running search.

Browser automation was unavailable during preparation; this screenshot was supplied by the user. The app's health, current capabilities, served UI HTML, stored history, feedback snapshot, and CSV export were checked through the local API. The supplied image documents this interface view, but does not establish a complete browser walkthrough or a fresh external research run.

## Code and reproduction

Slides 4–5 show excerpts from `research_agent.py`, with spacing adjusted and omissions labeled. The complete implementation is in `backend/src/legal_research/main.py`, `research_agent.py`, and `courtlistener.py`. Code excerpts are editable text in the PowerPoint, and the architecture is drawn with editable shapes.

The builder is [scripts/build_midterm_deck.py](../scripts/build_midterm_deck.py). Presentation-only dependencies are `python-pptx`, `reportlab`, `Pillow`, and `PyMuPDF`; they were installed in a separate temporary environment, leaving application dependencies unchanged. The builder uses Arial, Georgia, and Courier New from macOS's supplemental font directory. It does not read credentials, mutate application state, or call external research services.

The builder requires `deck_notes.json`, `demo_evidence.json`, and the original `casework_ui.png` in its output directory. Inputs, rendered files, public demo metadata, and the isolated presentation workspace are under ignored `data/presentation/` and `data/presentation-session/`. They are local presentation assets and are not included in a fresh Git checkout. Preserve the downloaded PowerPoint/PDF and these local inputs if rebuilding later. Keep the existing YouTube Demo 1 link until a revised recording is supplied, and record the actual demonstrated revision before submission.
