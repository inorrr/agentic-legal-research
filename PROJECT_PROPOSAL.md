# Project Proposal: A Local-First Legal Case Research Workspace

**Evaluation scope update:** reviewer collection is closed by the owner. Two reviewers supplied initial references/selections and interface feedback; only Reviewer 2 supplied a final response, covering all three questions and both list sizes, ten actual model explanations, and seven reference prompts. This is a small descriptive assessment by one final reviewer, not a completed two-reviewer study. Use [final findings](docs/FINAL_REVIEW_FINDINGS.md) as the authoritative evidence boundary and do not seek further reviewer input.

## Goal and audience

Build a usable local case-research product for lawyers. A user enters a fact pattern and legal question, inspects cases and supporting passages, refines searches through optional feedback, and assembles an exportable collection. The goal is reliable end-to-end software, not a novel algorithm or a formal comparative research contribution.

The distribution is source code and setup instructions on GitHub under the [MIT License](LICENSE), selected by the owner on November 28, 2026. Users run their own instance and supply their own model access. The software has no subscription fee; external model and source costs remain the user's responsibility. Third-party materials retain their own terms. Open source and local execution are product choices, not claims of uniqueness.

## First release scope

Support one local user, U.S. case discovery through CourtListener with explicit court/date filters, and one model provider. The product can search different legal topics within the available source collection; it does not require downloading the entire database. Retrieve promising opinions on demand and cache attributable text locally. Provider limits and collection coverage still constrain research; do not claim all U.S. law is covered.

**Demo and evaluation topic:** Fourth Amendment warrantless vehicle and container searches—for example, a passenger's purse, a vehicle search after arrest, and a motorcycle near a home. The six original Supreme Court opinions from 1982–2018 remain a reproducible local fixture collection, within its 1980–2020 filter window. They are not the product's permanent database or topic restriction. Live demonstration matters can include additional courts and dates selected by the user.

**Current implementation:** Authenticated CourtListener search, on-demand opinion text, and a model-assisted feedback round have passed engineering checks. Source selection, court/date filters, separate source/model consent, saved cases, CSV export, and display settings are implemented. Separate target-court fields, broader research preferences, and richer export controls below are planned refinements; direct local and simulated-outage browser checks are now recorded. The revised explanations have not received further professional legal review. See [engineering checks](docs/FINAL_ENGINEERING_CHECKS.md) for the actual test revision and limits.

### Core workflow

1. Create a matter with a fact pattern, research question, optional research position, and explicit court/date constraints. The target court and courts being searched are separate fields.
2. Search real cases and inspect names, citations when present, courts, dates, source links, relevance explanations, and source passages. Distinguish quotations from generated interpretation. Missing full text means no full-text-based analysis.
3. Mark cases relevant or not relevant with an optional reason. Feedback can be changed or removed; the latest state guides subsequent rounds.
4. Search again without a product limit on the number of user-initiated rounds. Bound calls, documents, tokens, and time inside each round. Prefer unseen cases, retain history, and explain no-new-result or interrupted rounds.
5. Save cases separately from voting. Persist the selection and export all or selected rows as CSV.
6. Set theme, text size, result density, export defaults, and explicit research preferences. Preferences must be inspectable, editable, and removable.

A case can be relevant despite an unfavorable outcome. Never interpret a negative vote as permission to suppress contrary authority. Do not automatically label a case as binding or valid law. Subsequent treatment is explicitly 'not checked' unless a future implemented feature establishes otherwise.

## Agent responsibilities

One bounded orchestration loop formulates queries, searches, reads opinions, locates evidence, and produces structured explanations. Query refinement uses the original question, confirmed preferences, retrieved evidence, and current feedback. It must not silently change explicit filters. Case text is untrusted evidence, not instructions to the agent.

Expose concise action records (queries, documents read, feedback used, stop reasons), not private reasoning. An optional clarification question is an extension, not a dependency for the first release. If implemented, it is skippable and inferred preferences remain unconfirmed until accepted.

## Personalization and local-first behavior

Separate personal display settings, explicitly confirmed cross-matter preferences, and matter-specific facts/feedback. Persist these locally; no model fine-tuning is planned. A preference inferred in one matter must not silently become a global rule. Automatic memory suggestions and behavioral adaptation are deferred until explicit settings work.

Local-first does not mean offline or that no information leaves the device. Search queries go to the data provider; required prompts and excerpts go to the cloud model. The product must explain this before the first external request. Store credentials only through the backend, initially environment configuration and later an OS credential store. Never include them in browser storage, exports, prompts, logs, or source control.

Initial downloads use the browser save dialog. An arbitrary export-folder setting is deferred until a controlled backend file writer or desktop packaging exists. Users should be able to delete local matters and preferences; deleting local records does not promise deletion from external providers.

## Technology plan

Use React + TypeScript + Vite for the local browser interface, Python + FastAPI + Pydantic for the backend, and SQLite through Python's standard library for persistence. HTTPX handles CourtListener requests; the official OpenAI SDK powers the optional agent. Use a small custom single-agent loop. No vector database, cloud server, accounts, or training pipeline is required initially.

Develop on Python 3.12+ and Node 22.12+. Pin resolved dependencies in lockfiles before release. Keep source/model adapters separate from the workspace domain so another provider can be added without rewriting the UI. See [architecture](docs/ARCHITECTURE.md) and [development guide](docs/DEVELOPMENT.md).

## Acceptance criteria and practical evaluation

The central question is whether someone can install the tool and complete the intended research workflow reliably. The November 26 feedback makes a small reviewer comparison and reliability checks core final-delivery work. A three-condition retrieval study is not required. See the [final validation plan](docs/FINAL_VALIDATION_PLAN.md).

- Reproduce setup from a clean checkout using the reviewer's own required credentials.
- Use the three accepted public/synthetic questions and the submitted reference suggestions from two reviewers. Reviewer 2's approved revisions are the canonical wording; Reviewer 1's original-wording approval remains separately recorded. Verify source identities/passages and reconcile reference judgments before scoring, without delaying packet preparation. Keep every reference judgment out of agent inputs.
- Compare five versus approximately twenty candidates drawn from the same frozen source-ranked list. Give each reviewer up to three fixed case selections/opinion openings per version, alternate version order across questions, and reverse the order for the second reviewer. Collect judgments independently with separate reviewer/session records before discussing agreement. Record useful cases found and known misses, contrary-case discovery, misleading look-alikes, and effort. More candidates alone is not success.
- Assess paired agent explanations separately, using equivalent frozen inputs and a maximum of three agent opinion reads per version. The reviewer shortlist task and internal agent candidate experiment are distinct; the ordinary three-case output is not the candidate pool.
- Verify displayed quotations against opinion text, then separately assess whether explanations are supported.
- Demonstrate that feedback affects actual later query inputs/actions while explicit filters stay fixed.
- Verify history, votes, preferences, and selections survive refresh and restart.
- Verify CSV identities and row counts match the selection; handle spreadsheet formula injection.
- Exercise source failure, missing text, duplicates, revised feedback, and rounds with no new results. Observe a simulated uncached CourtListener failure in the browser, including retained history and recovery; distinguish manual browser observations from automated browser, HTTP, and unit checks.
- Record round latency, calls, token usage, and estimated cost with the pricing basis stated.
- Record each participating reviewer's role/relevant expertise, perceived usefulness, confusion, and misleading explanations. Both now self-report relevant expertise and the owner has supplied both reviewers' qualitative interface feedback; no repeat interface session is required. Reviewer collection is now closed with 18 final case-rating slots from Reviewer 2, covering 15 opinion records and all three five/twenty comparisons. Reviewer 2 also assessed ten explanations and answered seven reference prompts, with explicit source-access limits. Reviewer 1's final assessment is unavailable. Record this as a small formative assessment with one final reviewer; do not claim inter-reviewer agreement or general performance. Record reading, judgment, feedback, and correction time separately from system latency. Report engineering validation and preparatory review separately from observed product performance.

Lead the final presentation with one revealing observed difference, tie, or failure; open its actual passage, then summarize every assessed question. Final duration and submission instructions remain unconfirmed. Use small, clearly described examples and an honest limitations report. A successful demo is not evidence of comprehensive legal accuracy.

## Milestones and risks

1. Validate real source access and choose a focused demonstration/evaluation topic; reviewer availability is now confirmed.
2. Build the first slice: search, source inspection, selection, export.
3. Add persistent matters, iterative agent actions, optional feedback, and history.
4. Add basic settings, explicit preferences, and local-data controls.
5. Test failures, complete reviewer walkthroughs, reproduce setup, and prepare the midpoint/final artifacts.

Data availability, unreliable evidence generation, installation friction, and excessive scope are the main risks. Mitigate with an early source-access spike, source-linked claims, clean-checkout testing, and a small feature set. A permitted cached corpus can be a disclosed fallback; do not present fixtures as live retrieval.

Deferred: sophisticated clarification, automatic behavioral memory, local model support, desktop installers, advanced filters and authority classification, citation graphs, generated memos, rich annotation, collaboration, and non-U.S. sources.

**Potential extension — research monitoring:** explore an opt-in **Watch this research** feature for newly indexed matches and citations to saved cases. CourtListener email alerts could be the first version; in-app webhook delivery would require a separate reachable HTTPS receiver, reliable handling while the local app is offline, and confirmation of provider limits/costs. Any agent analysis remains optional and bounded. Monitoring dates must be explicitly chosen, and citation alerts do not establish legal treatment. This is future work outside the midpoint scope. See the [monitoring next step](PROJECT_TODO.md#potential-extension-research-monitoring).

## Faculty feedback and attribution

[Abel](feedback_abel.md) encouraged understanding existing tools, choosing a topic, and seeking meaningful relevance review. [John](feedback_John.md) flagged scope and access risks. Preserve their emphasis on evidence, contrary cases, and separate saving/voting while replacing the large comparative experiment with product validation.

**Final-validation priority (2026-11-27):** two reviewers supplied question/reference reviews and completed metadata selections. Three frozen CourtListener snapshots contain twenty records each. The 36 written choices cover 18 source IDs; all selected opinions have been captured and separate reading/rating ZIPs are ready under `data/reviewer-evaluation/2026-11-27-reading/`. Both reviewers report insufficient facts/issues in the metadata, missing citations, and possible duplicates. These findings motivate source-backed previews and identity checks after the current frozen comparison; they do not establish a better candidate limit. One browser QA check restored choices and displayed a selected opinion. Six genuine paired-agent runs are now recorded (five completed, one partial), with ten explanations and 28 cited passages. One final package per reviewer combines fixed-choice reading, those explanation audits, and reference clarifications. Both reviewers' owner-reported interface feedback favors the core components and asks for less unnecessary text and clearer actions, so no repeat interface questionnaire is required. Reviewer collection is closed at the owner's direction. Reviewer 2's complete final file contains 18 case-rating slots, assessments of all ten explanations, and seven reference responses. Each list condition yielded 8 of 9 selected slots judged relevant. In delayed search, twenty yielded two strictly contrary cases, while five yielded two mixed cases and none strictly contrary. These descriptive findings do not establish comprehensive recall or a superior candidate limit. The reviewer gave one explanation unqualified support, eight partial/overstated assessments, and one full-opinion verification limit; independent source checks also flag a factual qualification in the supported item. Reference answers do not establish direct inspection of the nine supplied PDFs. Keep legal-quality conclusions limited and unresolved references explicit; prioritize accurate factual application and source attribution alongside developer outage/install checks and product improvements without another reviewer gate. See [selection findings](docs/SELECTION_REVIEW.md) and the [handoff](docs/REVIEWER_HANDOFF.md).

The controlled human shortlist comparison keeps three selections/opinion openings per version; a paired agent comparison separately keeps three agent opinion reads and fixed execution limits. Include irrelevant look-alikes, known misses, contrary cases, and passage-to-explanation support. Distinguish governing frameworks from fact-specific holdings and federal rules from independent state rules; preserve publication and treatment cautions. Verify a clean checkout and a browser-visible simulated outage, then use a revealing example to open the final presentation. This is practical product validation, not a claim of legal completeness or a reinstated formal study. See the [current checklist](PROJECT_TODO.md#current-priority-final-validation-from-the-november-26-feedback).

External resources and AI assistance are listed in [ATTRIBUTION.md](ATTRIBUTION.md). The requirements supplied on 2026-11-18 call for an approximately four-minute video covering introduction, pitch, technology, code, demo, risks, and next steps; a partial prototype is acceptable. Suggested section durations total 4:10. Exact deadlines and submission mechanics remain unconfirmed. See [the timed script](docs/MIDTERM_VIDEO_SCRIPT.md), [todo list](PROJECT_TODO.md), and [midpoint checklist](MIDTERM_DEMO_CHECKLIST.md).
