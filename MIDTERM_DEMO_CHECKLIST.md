# Midpoint Video and Working Repository

The requested deliverables are a short video and a working repository. The user supplied the updated video requirements on 2026-11-18: approximately four minutes covering introduction, pitch, technology, code, demo, risks, and next steps. A partial prototype is acceptable. Their section durations total 4:10. Deadlines and submission mechanics still need confirmation; the additional engineering checks below are project readiness checks, not newly imposed course requirements.

**Demo 1 — work in progress:** [Watch the first demo](https://youtu.be/doyNzaxG2VA). The product is still incomplete and under active development. The user supplied this video on 2026-11-14; the recording has not been independently reviewed against the checklist, and course submission is not confirmed.

## Current readiness (2026-11-18)

Live CourtListener discovery, a model-assisted feedback round, and a third source-search round passed on a public passenger-belongings scenario. Source excerpts, CSV, request idempotency, and restart persistence were checked. The latest backend run passed 168 tests after the budget fix; the earlier seven frontend checks and production build passed. These are recorded results, not new runs today. Demo 1 and a public repository now exist; the last verified publication was `23b459c2c5cab69327c198d76fbbe545edb8ae3c`. **Still to confirm:** coverage of the new seven-section video format, the revision demonstrated, and actual course submission. The reviewer is available, but the walkthrough, legal-quality assessment, and broader evaluation remain follow-up work. See [validation](docs/VALIDATION.md), [timed script](docs/MIDTERM_VIDEO_SCRIPT.md), and [owner inputs](docs/OWNER_INPUTS.md).

Checked implementation items below reflect API/source tests. The existing recording has not been independently reviewed; do not infer that it satisfies every checkbox.

## Working slice

- [ ] Launch from documented instructions using a user's own required credentials.
- [x] Identify the actual supported topic, courts, dates, and source.
- [x] Enter a public/synthetic matter and retrieve real cases.
- [ ] Open a passage and explain how it supports one relevance explanation. Exact text matches and live source references are verified; browser evidence inspection remains pending. Professional interpretation review is planned follow-up.
- [ ] Give optional feedback, search again, and show its actual effect on agent actions. Live feedback snapshot, revised query, and new cases were verified through the API; the browser demonstration/recording remains pending.
- [x] Show retained history and filters; another round remains available.
- [x] Save cases independently of voting; export and inspect the CSV.
- [x] Refresh/restart and show persistent state if implemented.
- [x] Show basic settings or explicitly state they are unfinished.

A scaffold status screen alone does not meet the working-agent target. Label fixtures, cached data, replays, and edited waiting periods. Never claim subsequent-treatment verification or legal review that has not occurred.

## Repository readiness

- [x] Code, dependency locks, configuration example, and permitted demo scenario are included.
- [ ] Setup works from a clean checkout with stated runtime versions. Fresh source-copy install passed on macOS/Python 3.14/Node 22.20; no Git checkout or cross-platform validation yet.
- [x] Instructions distinguish user API costs from free software.
- [x] README lists implemented and unfinished capabilities accurately.
- [x] Credentials, private matters, and runtime databases are excluded.
- [x] Tests and a real integration-run record are available.
- [x] Architecture, data provenance, limitations, attribution, and license status are documented.
- [x] Intended public repository/access verified during the 2026-11-14 publication.
- [ ] Record and verify that the submitted commit matches the video; do not rely on the stale local Git HEAD.

## Required video coverage

Follow the seven supplied sections. The target is approximately four minutes; the suggested section times add to 4:10. Use the [complete script with square-bracket actions](docs/MIDTERM_VIDEO_SCRIPT.md).

| Time | Content |
|---|---|
| 0:00–0:10 | Introduction: Yinuo Zhao, individual project, Casework |
| 0:10–0:40 | Pitch: problem, lawyer audience, why it matters |
| 0:40–1:10 | Technology: stack, GPT-4.1 mini, source and model APIs |
| 1:10–2:10 | Code: endpoint → agent policy/evidence validation → source adapter |
| 2:10–3:10 | Demo: actual completed rounds, evidence, feedback, saved cases and export |
| 3:10–3:40 | Risks: legal interpretation, retrieval gaps, source limits |
| 3:40–4:10 | Next steps: reviewer evaluation, shortlist comparison, reliability/install checks |

- [ ] Introduction identifies the individual developer and project (10 seconds).
- [ ] Pitch explains the problem and why it matters (30 seconds).
- [ ] Technology identifies the actual technologies, models, and tools (30 seconds).
- [ ] Code walkthrough shows important implementation logic (one minute).
- [ ] Product demo shows what currently works; a partial prototype is acceptable (one minute).
- [ ] Risks describe remaining challenges or uncertainties (30 seconds).
- [ ] Next steps identify concrete work before final submission (30 seconds).

Pre-open three code files and bookmark the functions. Show source code during the code minute and the actual interface during the demo minute. Prepared completed rounds are acceptable demonstration material when clearly labeled; they are not evidence of instantaneous live retrieval. Keep the product explicitly incomplete. No formal A/B/C study is required by this product plan.

## Next steps to explain in the recording

Use the 30-second closing section for the concrete priorities in the script:

- [ ] Reviewer walkthrough: assess explanation support and actual contrary-case discovery, and measure user effort; review findings remain pending.
- [ ] Retrieval assessment: compare five versus approximately twenty candidate metadata records with bounded opinion reads and provider requests; document the workflow's relationship to existing tools.
- [ ] Product reliability: improve failure recovery and verify a clean installation before final submission.

These boxes track what the video explains, not completed experiments. The fuller [development tasks](PROJECT_TODO.md#next-steps-from-faculty-feedback), including a relevance guide, unused questions, frozen outputs, and separation of assessment from steering feedback, remain in the plan without requiring every detail in the short closing. These follow-up tasks are not new midpoint recording prerequisites. Do not present improved relevance, completed legal review, or a larger implemented shortlist as established.

Leave **Watch this research** monitoring out of the approximately four-minute script so it does not displace the seven required sections. It remains a potential later extension using CourtListener alerts or webhooks, not an implemented capability or final-submission commitment. See the [monitoring next step](PROJECT_TODO.md#potential-extension-research-monitoring).

## Submission record

- Official deadline/time zone: TBD
- Video target and coverage: approximately four minutes; seven sections above, supplied 2026-11-18. Suggested durations total 4:10. Exact hard cap and submission/file rules are not specified in the supplied text.
- Video URL/file: [Demo 1 — work in progress](https://youtu.be/doyNzaxG2VA). The product is still incomplete.
- Repository URL and branch: [inorrr/agentic-legal-research](https://github.com/inorrr/agentic-legal-research), `main`.
- Demonstrated commit: TBD
- Verified setup/check commands: README installation, pytest (latest recorded run: 168 passed), frontend test:transport (3 passed), test:source (4 passed), npm run build; local PDF and live CourtListener integration records in docs/VALIDATION.md. These are earlier recorded checks; automated browser execution remains unverified.
- Actual source coverage: CourtListener U.S. case search within user filters; specific Supreme Court/federal circuit choices or all available U.S. courts, including state courts. Six official Supreme Court PDFs remain an independent local demo. Neither source establishes exhaustive/current law.
- Known missing verification/deliverables: review/revision of the video against all seven sections, additional live questions and pagination, professional review, fresh-checkout installation, license selection, publication of any subsequent edits, and confirmation that the submitted commit matches the video.
- Submission channel/confirmation: TBD

See [PROJECT_TODO.md](PROJECT_TODO.md) for the full plan.
