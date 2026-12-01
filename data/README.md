# Local runtime data

Casework stores local application state and generated artifacts here by default. All contents except this README are ignored by Git. `LEGAL_RESEARCH_DATA_DIR` can select a different application data directory. Keep API keys in the private backend configuration, not in this directory, and use public or synthetic examples for demonstrations.

- `workspace.sqlite3` stores matters, round history, feedback, preferences, and saved cases.
- `courtlistener-cache.sqlite3` stores query-bearing search records, opinion snapshots, and the shared source-request ledger. Deleting a matter does not delete this cache.
- `corpus/` contains the official PDFs and extracted text downloaded by the demo importer.
- Local validation reports, captured evaluation materials, presentation files, and private project archives also remain under ignored data paths. They are not distributed with the source release or required for the offline automated tests.

Original reviewer submissions are preserved separately under local `reviews/`. Public findings and technical results are linked from the [documentation index](../docs/README.md). Shareable seed metadata and synthetic scenarios are in [examples/vehicle_search/](../examples/vehicle_search/).
