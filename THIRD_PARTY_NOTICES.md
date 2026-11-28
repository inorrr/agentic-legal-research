# Third-party notices and source inventory

Dependency inventory recorded November 27, 2026; project-license status updated November 28. This file identifies reused services, data, and dependencies. It is an inventory, not a new license grant or a substitute for upstream copyright/license notices. Casework's original code and documentation use the [MIT License](LICENSE); third-party materials retain their own terms. Retain each dependency's complete LICENSE/NOTICE files when distributing its code or a bundle containing it.

## Project and external assistance

Yinuo Zhao is the individual project author. OpenAI ChatGPT/Codex assisted with design, implementation, documentation, source inspection, and testing; the author remains responsible for understanding the submitted system. See [ATTRIBUTION.md](ATTRIBUTION.md). Model-generated explanations are Casework outputs, not judicial text or provider-endorsed legal conclusions.

## Data, services, and assets

| Material | Source / use | Distribution and provenance |
|---|---|---|
| CourtListener case metadata and opinions | Free Law Project / CourtListener REST API; live search and opinion reading | Keep case/opinion IDs, source links, extraction method, text hashes, and locators. Full caches and evaluation source captures are local ignored data, not an application-owned dataset. |
| Six local demo opinions | Official U.S. Reports PDFs at GovInfo and Library of Congress | [Seed metadata](examples/vehicle_search/seed_cases.json) lists each URL/date/citation. [Source documentation](docs/development/DATA_SOURCE.md) records scope and pinpoints. The importer downloads PDFs locally rather than bundling them into source control. |
| Synthetic questions and fixtures | Project-authored scenarios and clearly labeled test doubles | [Vehicle scenarios](examples/vehicle_search/scenarios.json); [reviewer questions](examples/reviewer_evaluation). Do not pass synthetic source responses off as judicial records. |
| Reviewer/faculty feedback | User-supplied submissions | Preserve attribution and original wording; they are evaluation evidence, not independently established legal truth. Do not assume that including them grants rights to unrelated materials mentioned in them. |
| Optional model access | Official OpenAI Python SDK; user-configured external service | SDK license below concerns software only. Model access, data handling, and usage charges are separate service terms. Never redistribute credentials. |
| UI styling | Project CSS, system font stack | No web font files or external font download are configured in the current stylesheet. Listing Inter/Georgia/system families does not bundle or license those fonts. |
| Demo UI screenshot | User-supplied capture used in the presentation | Local input `data/presentation/casework_ui.png`; contains the prototype interface and public example matter. No stock-image license is claimed. |

[GovInfo's reuse policy](https://www.govinfo.gov/about/policies) distinguishes government works from embedded third-party material. [Library of Congress guidance](https://www.loc.gov/legal/security-copyright-and-privacy/understanding-copyright/) calls for item-level rights assessment. Do not infer that every item hosted by either institution is unrestricted. These policies were consulted November 27, 2026; the collection-specific LOC rights page returned 403 during this check, so no new collection-level permission is inferred.

[CourtListener's terms](https://wiki.free.law/c/terms/courtlistener/courtlistenercom-terms-of-service-and-policies), consulted November 27, 2026, govern service access separately from the code. Do not share tokens, evade limits, or suggest Free Law Project verified generated analysis. Each installation needs its own appropriate access; a working personal token does not establish product/team distribution arrangements.

## Python application and test dependencies

Versions below come from `backend/requirements-dev.lock`; license identifiers were inspected in the matching installed distributions' metadata/LICENSE files. All 31 lock entries matched installed versions. The lock was produced on macOS arm64 / Python 3.14, without hashes; this inventory does not establish cross-platform compatibility. Standard-library modules, including `sqlite3`, are part of the user's Python runtime rather than vendored packages here.

| Distribution | Locked version | Reported license |
|---|---|---|
| `annotated-doc` | 0.0.6 | MIT |
| `annotated-types` | 0.8.0 | MIT |
| `anyio` | 4.16.0 | MIT |
| `certifi` | 2026.10.23 | MPL-2.0 |
| `click` | 8.5.1 | BSD-3-Clause |
| `distro` | 1.9.0 | Apache-2.0 |
| `fastapi` | 0.162.7 | MIT |
| `fonttools` | 4.68.0 | MIT |
| `h11` | 0.16.0 | MIT |
| `httpcore` | 1.0.9 | BSD-3-Clause |
| `httpx` | 0.28.1 | BSD-3-Clause |
| `idna` | 3.20 | BSD-3-Clause |
| `iniconfig` | 2.3.1 | MIT |
| `jiter` | 0.19.0 | MIT |
| `openai` | 2.54.0 | Apache-2.0 |
| `opentelemetry-api` | 1.45.2 | Apache-2.0 |
| `packaging` | 26.3 | Apache-2.0 OR BSD-2-Clause |
| `pluggy` | 1.7.0 | MIT |
| `pydantic` | 2.14.3 | MIT |
| `pydantic_core` | 2.50.4 | MIT |
| `Pygments` | 2.21.0 | BSD-2-Clause |
| `pypdf` | 6.21.4 | BSD-3-Clause |
| `pytest` | 9.2.0 | MIT |
| `python-dotenv` | 1.2.4 | BSD-3-Clause |
| `sniffio` | 1.3.1 | MIT OR Apache-2.0 |
| `socksio` | 1.0.0 | MIT (installed LICENSE; metadata says UNKNOWN) |
| `starlette` | 1.10.0 | BSD-3-Clause |
| `tqdm` | 4.70.1 | MPL-2.0 AND MIT |
| `typing-inspection` | 0.4.5 | MIT |
| `typing_extensions` | 4.16.0 | PSF-2.0 |
| `uvicorn` | 0.54.0 | BSD-3-Clause |

The FontTools distribution also contains `LICENSE.external` for bundled test-font material; its headline MIT identifier does not replace those notices. Certifi's certificate bundle has its own notice within its MPL-2.0 distribution. tqdm contains MPL/MIT components. Preserve actual distribution notices rather than flattening every dependency to MIT.

Primary project/license locations include [FastAPI](https://github.com/fastapi/fastapi), [Uvicorn](https://github.com/Kludex/uvicorn), [pypdf](https://github.com/py-pdf/pypdf), [FontTools](https://github.com/fonttools/fonttools), [OpenAI Python](https://github.com/openai/openai-python), [HTTPX](https://github.com/encode/httpx), [python-dotenv](https://github.com/theskumar/python-dotenv), and [pytest](https://github.com/pytest-dev/pytest). The exact installed package notices, rather than the moving main-branch pages, were the basis of the local metadata check.

## Frontend dependency inventory

The following covers all 57 non-root entries recorded in `frontend/package-lock.json`, including development tools and optional platform-specific packages. It does not imply every platform package is installed or shipped in the browser bundle. License fields are package-declared metadata, not an independent compatibility opinion. Preserve the relevant upstream notices if distributing prebuilt JavaScript or binaries.

| Package path | Locked version | Declared license |
|---|---|---|
| `@emnapi/core` | 2.0.0-beta.2 | MIT |
| `@emnapi/runtime` | 2.0.0-beta.2 | MIT |
| `@emnapi/wasi-threads` | 2.2.0 | MIT |
| `@napi-rs/wasm-runtime` | 1.2.6 | MIT |
| `@oxc-project/types` | 0.156.0 | MIT |
| `@playwright/test` | 1.65.1 | Apache-2.0 |
| `@rolldown/binding-android-arm-eabi` | 1.2.19 | MIT |
| `@rolldown/binding-android-arm64` | 1.2.19 | MIT |
| `@rolldown/binding-darwin-arm64` | 1.2.19 | MIT |
| `@rolldown/binding-darwin-x64` | 1.2.19 | MIT |
| `@rolldown/binding-freebsd-x64` | 1.2.19 | MIT |
| `@rolldown/binding-linux-arm-gnueabihf` | 1.2.19 | MIT |
| `@rolldown/binding-linux-arm64-gnu` | 1.2.19 | MIT |
| `@rolldown/binding-linux-arm64-musl` | 1.2.19 | MIT |
| `@rolldown/binding-linux-ppc64-gnu` | 1.2.19 | MIT |
| `@rolldown/binding-linux-s390x-gnu` | 1.2.19 | MIT |
| `@rolldown/binding-linux-x64-gnu` | 1.2.19 | MIT |
| `@rolldown/binding-linux-x64-musl` | 1.2.19 | MIT |
| `@rolldown/binding-openharmony-arm64` | 1.2.19 | MIT |
| `@rolldown/binding-wasm32-wasi` | 1.2.19 | MIT |
| `@rolldown/binding-win32-arm64-msvc` | 1.2.19 | MIT |
| `@rolldown/binding-win32-x64-msvc` | 1.2.19 | MIT |
| `@rolldown/pluginutils` | 1.1.1 | MIT |
| `@tybys/wasm-util` | 0.10.4 | MIT |
| `@types/react` | 19.3.0 | MIT |
| `@types/react-dom` | 19.3.0 | MIT |
| `csstype` | 3.2.3 | MIT |
| `detect-libc` | 2.1.2 | Apache-2.0 |
| `fdir` | 6.5.0 | MIT |
| `fsevents` | 2.3.3 | MIT |
| `lightningcss` | 1.33.0 | MPL-2.0 |
| `lightningcss-android-arm64` | 1.33.0 | MPL-2.0 |
| `lightningcss-darwin-arm64` | 1.33.0 | MPL-2.0 |
| `lightningcss-darwin-x64` | 1.33.0 | MPL-2.0 |
| `lightningcss-freebsd-x64` | 1.33.0 | MPL-2.0 |
| `lightningcss-linux-arm-gnueabihf` | 1.33.0 | MPL-2.0 |
| `lightningcss-linux-arm64-gnu` | 1.33.0 | MPL-2.0 |
| `lightningcss-linux-arm64-musl` | 1.33.0 | MPL-2.0 |
| `lightningcss-linux-x64-gnu` | 1.33.0 | MPL-2.0 |
| `lightningcss-linux-x64-musl` | 1.33.0 | MPL-2.0 |
| `lightningcss-win32-arm64-msvc` | 1.33.0 | MPL-2.0 |
| `lightningcss-win32-x64-msvc` | 1.33.0 | MPL-2.0 |
| `nanoid` | 3.3.20 | MIT |
| `picocolors` | 1.1.1 | ISC |
| `picomatch` | 4.0.7 | MIT |
| `playwright` | 1.65.1 | Apache-2.0 |
| `playwright-core` | 1.65.1 | Apache-2.0 |
| `postcss` | 8.5.32 | MIT |
| `react` | 19.3.1 | MIT |
| `react-dom` | 19.3.1 | MIT |
| `rolldown` | 1.2.19 | MIT |
| `scheduler` | 0.28.0 | MIT |
| `source-map-js` | 1.2.2 | BSD-3-Clause |
| `tinyglobby` | 0.2.17 | MIT |
| `tslib` | 2.9.1 | 0BSD |
| `typescript` | 5.9.3 | Apache-2.0 |
| `vite` | 8.3.8 | MIT |

All 57 package entries have a license field. Direct application libraries are React/React DOM (MIT); TypeScript and Playwright are Apache-2.0, and Vite is MIT. The lock also includes MPL-2.0, ISC, BSD-3-Clause, and 0BSD dependencies. Relevant upstream repositories: [React](https://github.com/facebook/react), [TypeScript](https://github.com/microsoft/TypeScript), [Vite](https://github.com/vitejs/vite), [Playwright](https://github.com/microsoft/playwright), and [DefinitelyTyped](https://github.com/DefinitelyTyped/DefinitelyTyped).

## Optional presentation tooling

`scripts/build_midterm_deck.py` is a separate developer utility, not an app runtime requirement. Its presentation packages are not installed in the application virtual environment or pinned by the app lock. Do not describe a fresh app install as reproducing the deck automatically.

| Tool / asset | Use | License/provenance qualification |
|---|---|---|
| python-pptx | Editable slide creation | [Upstream MIT license](https://github.com/scanny/python-pptx/blob/master/LICENSE). |
| ReportLab open-source toolkit | PDF generation | [Official licensing FAQ](https://docs.reportlab.com/developerfaqs/) identifies BSD licensing; retain the installed distribution's exact notice. |
| Pillow | Image handling | [Upstream MIT-CMU license](https://github.com/python-pillow/Pillow/blob/main/LICENSE). |
| PyMuPDF / MuPDF | Optional rendering/inspection of generated slides | [Official licensing](https://pymupdf.io/licensing): AGPLv3 or commercial. No commercial license is asserted. Review the actual redistribution/use arrangement before packaging this tool with the app. |
| Arial, Georgia, Courier New | Slide builder reads macOS Supplemental fonts | System-provided fonts, not repo-owned font files. Their use/embedding rights are separate from the application license; do not redistribute the font binaries with source code. |

These upstream presentation references were consulted November 27, 2026. Exact versions from the former temporary presentation environment are not established by the current app dependency inventory. No presentation libraries, font binaries, or third-party license texts were silently relicensed by this document.

## Inventory checkpoint

- Backend lock SHA-256: `d66a973c7af38ca05d881a853e516fa0371e4731b01bb3da35f446b3a54d518f`.
- Frontend lock SHA-256: `a44478297e81cd7fdd7c55dbab3680823f75f838f1a341ab37f8c8deaf474af1`.
- Checked: 31 Python lock entries against installed versions/licenses; 57 npm lock entries and their declared license fields; current source/asset references.
- Not established by this inventory: blanket source redistribution rights, a dependency vulnerability audit, exhaustive notice compliance of a future packaged release, or compatibility on untested systems. The separate root LICENSE grants rights to Casework's original code and documentation.

When dependencies or distribution format change, refresh this inventory and retain all applicable copyright, license, attribution, and NOTICE material in the actual delivered artifact.
