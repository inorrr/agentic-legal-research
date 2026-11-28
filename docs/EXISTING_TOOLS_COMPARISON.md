# Existing tools and Casework's intended contribution

Reviewed November 27, 2026 against the official pages linked below; Casework license status updated November 28. This is a documented-capability comparison, not a hands-on benchmark, pricing quote, security assessment, or claim that undocumented features are absent. Casework's column describes the working repository; feature fixes made after the frozen evaluation are separate from that evaluation.

## Comparison

| Area | Casework | Harvey | CourtListener directly |
|---|---|---|---|
| Case discovery | U.S. CourtListener search with explicit court/date filters; optional bounded model search/read loop. Local six-PDF demo is separate. | Legal research across public/proprietary knowledge sources and jurisdictions; source access depends on the licensed products. [H1, H2] | Case-law search through the website/API, including documented keyword and semantic modes. Casework currently uses keyword requests. [C1] |
| Source inspection | Stored exact excerpts with source IDs, links, hashes, and locators; model interpretation remains subject to review. | Source-linked answers; Ask LexisNexis separately offers U.S. primary law and Shepard's indicators. [H1] | Original case records and linked opinions are the source being searched, rather than Casework's generated explanation layer. [C1] |
| Iteration and feedback | Optional, revisable matter-specific relevance votes/reasons inform later user-started rounds. Saved cases remain separate. | Harvey documents agentic workflows and research; the reviewed pages do not establish equivalence to Casework's exact case-vote-to-next-round contract. Mark that detail unknown, not absent. [H1] | Users can revise searches. The reviewed source docs do not specify Casework's matter-specific feedback/agent loop. [C1] |
| Saved work | Local matters, round history, independent case collection, CSV export. | Vault stores/organizes documents and supports shared review and knowledge bases. The reviewed Vault page does not establish an identical saved-case CSV workflow. [H3] | Notes can save case law and other items in an account. Search, citation, and docket alerts are available. [C2, C3] |
| Execution and storage | Loopback Python server and browser UI; SQLite workspace and cache on the user's device. External providers still receive opted-in queries/model inputs. | Region-based service accounts, synced applications, workspace administration, and contractual data controls are documented. A downloadable self-hosted equivalent is not established by these sources. [H1] | Hosted source website/API; local caching and application history are Casework's additional layer. [C1] |
| Access and operating cost | Original code and documentation use the [MIT License](../LICENSE). User supplies provider access; API costs and source access restrictions remain separate. | Licensed seats/products and sales-led access; do not assume the same access or pricing as a student project. [H1] | API entitlements and service terms apply. A public data source does not make all product access unrestricted. [C4] |
| Evidence for quality | One final reviewer, three paired questions, ten assessed explanations; important errors were found. No broad accuracy or superiority claim. | Vendor capability claims here have not been tested in this project. | This project has not benchmarked direct CourtListener research against Casework. |
| Current-law checking | No comprehensive citator or subsequent-treatment verification. | Shepard's indicators are documented for the separately licensed Ask LexisNexis integration; not every Harvey output automatically has them. [H1] | Citation alerts notify about new citations; they should not be equated with comprehensive legal-validity verification. [C3] |

## What the project contributes

Agentic, citation-backed legal research already exists. Casework's defensible contribution is a small, inspectable, locally run research workflow combining bounded source/model access, persistent rounds, explicit optional relevance feedback, separate saved authorities, and source provenance. That design can be useful as an individual working-product project without claiming a new research algorithm or the first legal AI assistant.

“Local-first” describes the workspace's execution and persistence, not offline operation or a blanket confidentiality advantage. Casework's original code and documentation are open source under MIT; third-party materials and external services retain their own terms. Do not pitch Casework as a free replacement with Harvey's coverage, governance, integrations, or citator capabilities.

The project's strongest demonstration is the evaluated workflow and its limits: equal relevant-case counts from the two candidate-list sizes, different selected contrary authorities, and an explanation that changed a material fact despite authentic quotations. See [final findings](evaluation/FINAL_REVIEW_FINDINGS.md). No competitor was run on those questions, so these observations cannot support competitor comparisons.

## Official sources

All accessed November 27, 2026. Capabilities can change.

- **H1:** [Harvey FAQ](https://help.harvey.ai/articles/harvey-faq), page marked updated November 17, 2026: product scope, cited sources, regional accounts, licensed access, and the separately licensed LexisNexis integration.
- **H2:** [Harvey Knowledge](https://www.harvey.ai/platform/knowledge): public/proprietary source partners and jurisdictional coverage. No completeness claim is inferred.
- **H3:** [Harvey Vault](https://www.harvey.ai/platform/vault): storage, organization, knowledge bases, and collaboration.
- **C1:** [CourtListener Legal Search API](https://wiki.free.law/c/courtlistener/help/api/rest/v4/search): source search, filters, result metadata, keyword/semantic modes.
- **C2:** [CourtListener Notes](https://wiki.free.law/c/courtlistener/help/general/using-notes-to-annotate-content): saving and annotating decisions and other source items.
- **C3:** [CourtListener Alerts](https://wiki.free.law/c/courtlistener/help/alerts/): search, docket, and citation notifications.
- **C4:** [CourtListener terms and policies](https://wiki.free.law/c/terms/courtlistener/courtlistenercom-terms-of-service-and-policies), terms marked modified August 5, 2026. Source/service access remains separate from Casework's code license; see [third-party notices](../THIRD_PARTY_NOTICES.md).
