# Owner Inputs and Remaining Gates

## Current inputs for final validation — reviewer collection closed

Yinuo has stated that no more reviewer input is available. Do not request missing pages, another review, recruitment, expertise, question approval, an interface walkthrough, or clarification. Both provider credentials are already configured.

The complete `reviews/reviewer2_final.txt` supplies 18 case-rating slots across 15 opinion records, all ten explanation assessments, and seven reference responses. Some answers explicitly lack direct source inspection. Reviewer 1's final response is not received; no further response is expected or requested. This supports a limited single-reviewer final assessment and does not block continued development. See [FINAL_REVIEW_FINDINGS.md](FINAL_REVIEW_FINDINGS.md).

Developer-owned work has implemented structured source-linked analysis, conservative duplicate handling, budget reserves, and clearer controls. Direct local and simulated-failure browser checks are complete. Bounded model-response recovery, a successful recorded integration check, matching installation verification, and the unresolved mixed-PDF attribution issue are recorded in FINAL_ENGINEERING_CHECKS.md. No substitute legal judgments should be generated. The final account must separate the six actual agent runs from the single final reviewer's judgments and their verification limits.

Final requirements were supplied November 28: publish the completed implementation/build-run files with a complete README; record about 3½ minutes covering problem, technology, code, working demo, and risks; place the final URL in roster K15. J15 already contains the correct repo and H15 must remain unchanged. The user authorizes the repository push and later final-URL placement; no final URL or deadline has been supplied. See FINAL_SUBMISSION.md. The older four-minute format belongs to the midpoint.

## Earlier inputs for the live-agent demo

**CourtListener setup and expanded API checks are complete locally.** No further token entry is needed. The first live application query reported 2,851 matches and retrieved three full case/opinion records. A model-assisted follow-up used saved feedback and returned three new cases; nine exact excerpts, CSV export, and repeated-request idempotency were checked. This validates the engineering workflow, not legal quality. Current local and simulated-outage browser observations are recorded separately in FINAL_ENGINEERING_CHECKS.md; they do not establish live CourtListener browser coverage or legal correctness.

1. **OpenAI setup is complete locally:** the confirmed key was created securely and stored in ignored `.env.local`; GPT-4.1 mini was configured. Direct and foreground HTTP live purse checks passed. No further organization/project IDs are needed. Start the app in your own terminal using Start-Casework.command; this tool environment's detached server could not reach the API. The launcher now chooses a free local port automatically.
2. **Course requirements:** The user supplied the approximately four-minute video format on 2026-11-18: introduction, pitch, technology, code, demo, risks, and next steps. Suggested times total 4:10, and a partial prototype is acceptable. See the [timed script](MIDTERM_VIDEO_SCRIPT.md). Still needed: deadline/time zone and submission channel/mechanics. The repository is already public; assignment-specific access rules remain to confirm.
3. **Browser checks are developer-owned and completed for the local workflow and synthetic outage/recovery:** no additional owner or reviewer session is required. The automated Chromium launcher remains blocked; actual browser observations are recorded separately. A new live CourtListener/model browser recording may still be useful for the final demonstration, but no new credentials or reviewer input are needed.

## Publication and remaining decisions

- The intended [public repository](https://github.com/inorrr/agentic-legal-research) now contains implementation `33d373d`, published November 28 as a normal descendant of the existing branch. Its clean Git checkout passed the README checks; see FINAL_PUBLISHED_CHECK.md. A later documentation-only commit records these results. Local Git metadata is still older/read-only; inspect actual remote state before another publication. Do not use the course assignment URL by default.
- License decision completed November 28: the owner chose MIT, now recorded in the root [LICENSE](../LICENSE). Source/data and dependency terms remain separate.
- Two reviewers supplied question/reference reviews, selections, and owner-reported interface feedback. Reviewer collection is now closed; report Reviewer 2's complete final response, its source-access limits, and Reviewer 1's unavailable final assessment without asking for additional responses.
- Record a new final video using FINAL_VIDEO_SCRIPT.md (about 3:30) and supply its uploaded URL. Preserve the midpoint in H15; the final belongs in K15. Publishing source alone does not complete that video submission.

## Source limits and local cache

CourtListener rounds are limited to four uncached source requests, with a persistent conservative allowance of 5/minute, 50/hour, and 125/day. The account's usage endpoint reported these limits; a provider rate-limit response still takes precedence because other tools may consume the same account allowance. Unlimited user-started rounds do not bypass these waiting periods.

Search pages and confirmed missing-text responses are cached for 24 hours. Positive opinion snapshots persist until explicitly removed; automatic opinion-update checks are not implemented. The cache contains search queries and public source text and is separate from matter history. Deleting a matter does not delete its source cache. Cache cleanup controls remain unfinished.

## Offline midpoint fallback

The six official PDFs remain useful for offline demonstrations and repeatable checks. They are a bounded test dataset, not the product's permanent case coverage. Broader U.S. source search is now configured and API-tested; keep its live workflow distinct from the offline fallback.
