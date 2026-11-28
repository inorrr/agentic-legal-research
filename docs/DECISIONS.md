# Decision Record

## Accepted — 2026-11-13

- Deliver a working product; no requirement to establish algorithmic novelty or run a three-condition study.
- Local-first single-user browser workspace, open-source distribution intended, free software with external usage costs disclosed.
- React/TypeScript/Vite + Python/FastAPI + SQLite; one bounded agent and one provider initially.
- U.S. case search with explicit court/date filters. Keep a focused demonstration/evaluation topic; non-U.S. sources remain deferred.
- Unlimited Search again rounds, bounded work per round, optional editable feedback.
- Saved cases and relevance feedback remain independent; contrary cases can be relevant.
- Explicit settings and editable preferences first; automatic cross-matter learning deferred.
- Browser save dialog first; arbitrary download-directory settings deferred.
- Real quotes, source provenance, and honest coverage/treatment limits are core requirements.

## Open dependencies

- Broader coverage and live pagination checks. CourtListener authentication and actual limits are verified; public-distribution/product-access arrangements remain unresolved. See docs/DATA_SOURCE.md.
- Reviewer walkthrough and findings; the user confirms a reviewer is available. Record relevant expertise and completed assessment before claiming professional validation.
- Broader model evidence quality, feedback-driven repeat rounds, and cost evaluation. Initial model choice, credential integration, and live checks are complete as recorded below.
- Release/install packaging and local Git synchronization with the published application remote. The owner selected MIT on November 28; see the license decision below.
- Official midpoint/final deadlines and submission rules. The approximately four-minute video target and seven required sections were supplied on 2026-11-18.

## Superseded

The earlier proposal centered on feedback/no-feedback retrieval experiments. That is no longer the core deliverable. Selective clarification and retrieval-disagreement policies are possible future features, not a claim of novelty or a prerequisite for implementation.

## Initial legal collection — 2026-11-13

Selected Fourth Amendment warrantless vehicle and container searches, U.S. Supreme Court only (`scotus`), decision dates 1980-01-01 through 2020-12-31. Begin with Ross, Acevedo, Knowles, Houghton, Gant, and Collins. This is a historical demonstration scope, not complete current law or a legally reviewed corpus. Three synthetic scenarios exercise material factual differences and retention of relevant contrary authorities.

Official U.S. Reports PDFs for all six seeds were readable through public web research. CourtListener's public index identifies Gant; its full opinion page was challenged, and the local API probe failed DNS resolution. No token is configured. Keep CourtListener as the intended search integration, but do not mark the live data-path gate complete. Official PDFs are a documented manual fallback, not an implemented import or search feature. No legally trained reviewer is secured.

## Midpoint implementation — 2026-11-13

Use the official-PDF local fallback now that direct downloads work; keep it visibly distinct from CourtListener search. The six cases are a demo dataset, not permanent product coverage. Implement optional OpenAI research without making live calls until new key setup is complete. User chose new-key creation; organization/project IDs and destination confirmation remain pending. Official submission requirements are not yet available.

## Live model integration — 2026-11-13

The user supplied organization/project IDs and confirmed creating and saving the new key to `.env.local`. Setup is complete; do not repeat creation or request those inputs again. GPT-4.1 mini passed direct and foreground HTTP public-scenario checks. Final responses select evidence IDs; the application copies verified source text instead of asking the model to transcribe quotations. Compact tool payloads and finalization after three read cases keep the original per-round budgets practical. This implementation decision does not establish legal correctness.

The launcher selects a free loopback port from 5173–5183 unless explicitly configured. Start it in the user's own terminal because detached execution in this tool environment could not reach OpenAI. Browser review and the live feedback/repeat demonstration remain next.

## Broader source and clarified topic — 2026-11-13

The user rejected six cases as sufficient product coverage. Implemented live CourtListener search with on-demand opinion reading and local caching. New matters choose source and scope; old local matters retain the original collection. All-courts search can retrieve state cases as well as federal cases. The product supports research across U.S. legal topics within available source coverage.

Keep **Fourth Amendment warrantless vehicle and container searches** as the midpoint demonstration/evaluation topic. The purse, arrested-driver, and motorcycle examples provide repeatable questions; they are not product restrictions. The six original Supreme Court PDFs remain fixtures and a local fallback. This supersedes earlier first-release wording that confined the entire product to one topic and six cases.

CourtListener credentials and account limits are verified. Three live rounds, including a model-assisted feedback round, returned additional case identities. Exact text, export, idempotency, and server-restart persistence passed. Browser demonstration and professional assessment remain pending. Source quotas, incomplete opinions, and unverified subsequent treatment remain explicit limitations.

## Updated midpoint video requirements — 2026-11-18

Follow the user's supplied format: introduction 10 seconds, pitch 30 seconds, technology 30 seconds, code one minute, demo one minute, risks 30 seconds, and next steps 30 seconds. These allocations sum to 4:10 for an approximately four-minute video; a partial prototype is acceptable. This supersedes the earlier proposed 3:25 outline and unknown-duration notes. The project remains individual, so introduce Yinuo Zhao as the developer rather than inventing a team.

Use three code areas: the search endpoint, agent policy/evidence validation, and CourtListener adapter. Keep the product demonstration to one minute using clearly identified completed rounds or honestly edited live waits. Do not imply that a changed query proves better legal relevance. The existing Demo 1 link stays labeled incomplete and has not been reviewed for compliance with this new format. See [MIDTERM_VIDEO_SCRIPT.md](MIDTERM_VIDEO_SCRIPT.md); deadlines and submission mechanics remain unconfirmed.


## Final validation priorities — 2026-11-26

The user accepted a focused revision in response to the latest faculty feedback. Keep the product architecture and scope. Promote the existing reviewer, candidate-list comparison, installation, and failure-handling work from midpoint next steps to core final-delivery tasks. Defer additional product features while this work is completed.

Prepare three fresh synthetic questions plus an optional fourth; obtain reviewer approval and an independent reference set of supporting cases, relevant contrary cases, and irrelevant look-alikes. Compare first-five versus up-to-twenty candidates from the same frozen ordered source snapshot. The human shortlist task allows up to three fixed case selections/opinion openings per version, alternates version order, and records useful discoveries, known misses, contrary cases, and effort. Reference cases and review labels are not search inputs, and known-reference misses are not comprehensive recall.

Keep the human comparison distinct from paired agent runs: five/twenty refers to candidate metadata, while three is a separate agent opinion-reading/final-output bound. Actual paired agent outputs and source passages are needed for explanation-support assessment; a reviewer packet without those outputs does not establish agent-quality improvement. Freeze inputs and outputs before final assessment and identify later diagnostic reading separately.

Test README installation from a clean checkout of the stated revision and a simulated source outage on an uncached browser request. Record retained work, visible error, and recovery, distinguishing manual browser observations, automated browser checks, HTTP checks, and unit tests. Open the final presentation with a revealing observed comparison and actual passage, then summarize all questions, including ties or failures. The final video's duration, deadline, and submission mechanics remain unknown. See [FINAL_VALIDATION_PLAN.md](FINAL_VALIDATION_PLAN.md).


## Reviewer intake and accepted revisions — 2026-11-27

Treat the two submissions in reviews/ as reviewer feedback. The user clarified that “AI pilot” refers to Casework; do not infer AI authorship from that phrase or the CSV's original identifier. Preserve source files verbatim and document the working alias reviewer2.

Adopt the exact revised wording approved by Reviewer 2 as question version 2, with the original wording archived. Reviewer 1 approved version 1; do not imply consensus on later wording or reference roles. Keep all filters, queries, budgets, and empty feedback/history unchanged. Question approval is now recorded and packet preparation can proceed without another approval round.

Use Reviewer 2's 16-row reference sheet as an attributed initial set, with Reviewer 1's submitted table maintained separately. Source-check flags and disagreements remain explicit. Reference cases must not enter search prompts or be inserted into frozen lists. Reverse first-version order across the two reviewers, collect independent judgments in separate records, and discuss differences afterward. No actual walkthrough, model-explanation assessment, or candidate-list improvement is established by these preparatory submissions. See docs/REVIEW_INTAKE.md.


## One final reviewer package — 2026-11-27

The user requested consolidation of all remaining reviewer input. Preserve the original reading stage and collect its judgments before showing actual model explanations; put brief reference clarifications last. Each reviewer returns one consolidated response, with HTML exports only when that option is used. Record all six actual paired-run outcomes, including the partial token-limit failure; do not rerun for more favorable results.

The user then supplied existing qualitative interface feedback from both reviewers: they like the core components and recommend less unnecessary text and clearer key actions. Remove the repeat interface walkthrough from reviewer requirements. Record the feedback as owner-reported without invented timings/transcripts, and plan UI simplification after preserving the evaluation baseline. Developer installation/failure checks remain separate. This is the last planned human assessment package; missing or ambiguous answers may require a short clarification.


## Reviewer collection closed with complete Reviewer 2 evidence — 2026-11-27

The owner has ended reviewer collection and supplied the complete Reviewer 2 response as the sole final submission. Reviewer 1's final assessment remains unavailable. No follow-up, replacement review, recruitment, or new interface task is required.

Use all 18 Part A ratings, ten explanation assessments, and seven qualified reference responses. Preserve labels and separate source-check flags; some reviewer quotations/metadata need corrections, and reference PDF inspection is not established. Keep exact quote integrity distinct from explanation support. No final agreement score, comprehensive recall, causal effort benefit, or general list-size winner is justified.

Keep the five-candidate default: both conditions yielded 8/9 reviewer-relevant selections, with different authorities on the delayed-search question. Prioritize faithful explanations and targeted evidence before widening the shortlist; then address duplicate decisions, finalization within budgets, and UI clarity. New product revisions receive developer checks without implying further reviewer validation. The final can lead with the Q3 authority comparison and Griffin source-versus-explanation mismatch. Complete remaining installation and visible simulated-outage checks independently of reviewer availability.

## Post-review product hardening and evidence boundaries — 2026-11-27

Retain five metadata candidates per search. Improve available context and claim-to-source associations before widening the list. New analysis points separate source accounts from analyst comparisons, carry same-case evidence references and attribution, and retain `legal_support_status=not_verified`. Structural checks and exact quotations must not be described as semantic entailment or legal validation.

Group duplicate decisions only where court/date/full caption/shared citation agree and opinion types are compatible; keep original records and separate opinions intact. Repeated reads and completion reserves operate inside existing budgets. Preserve every original paired run and the complete reviewer response.

Use the supplied interface feedback to simplify controls and previews while retaining visible provider disclosures. Verify the product directly in a disposable browser workspace. Record simulated source failures as simulations, HTTP assertions separately from visual observations, and blocked automated browser launch as blocked.

Because local Git metadata does not identify all current edits, the new installation check uses an explicitly hashed working-tree source copy with fresh dependencies and corpus downloads. It cannot substitute for the eventual authorized published-commit checkout. Third-party notices and documented existing-tool comparisons are complete; choosing a project license, final publication, and coursework submission remain owner decisions.

## Final delivery scope — 2026-11-28

Apply the user's confirmed final requirements: push the completed implementation and all build/run dependencies, explain product/setup/design/external resources in README, and target about 3½ minutes covering problem, technology, code, a working demo, and risks. Preserve the midpoint recording separately. The owner authorizes the public repository update and final URL placement in roster K15 once a real final recording URL exists; retain J15 and leave H15 unchanged. No deadline is inferred. Original reviewer submissions and working reference/intake records remain local, with public attributed findings. License choice remains pending and no license is silently applied.

## MIT license selected — 2026-11-28

After reviewing the license's permissions and conditions, the owner explicitly chose MIT. Apply the standard root [LICENSE](../LICENSE) with copyright © 2026 Yinuo Zhao to original Casework code and documentation, and include it in source snapshots. Third-party code, data, quotations, and assets retain their own terms; external source/model access and charges remain separate. This supersedes earlier pending-license notes. Package publishing and desktop distribution remain outside the current source-install release.
