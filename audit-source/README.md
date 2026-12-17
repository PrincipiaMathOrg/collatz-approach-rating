# Supporting analysis sources

Start with the [integrated guide](../docs/Guide.md), [catalogue](../docs/All-Z.csv) and [explanation of the evidence](../docs/Methods.md). This folder preserves additional work behind the 17 December 2026 snapshot. Inputs represent different points in the review. Some proposed statements and scores in early tables were revised later.

| Stage | Files |
|---|---|
| Collection and change lists | `harvest.py`, `freeze.py`, `late.py`, `activity.py`, `archive.py`, `lean/fetch.py` |
| Paper, attachment and source indexes | `documents.py`, `extras.py`, `pdf_index.py`, `source_index.py`, `source_manifest.py`, `support.py` |
| Candidate extraction and review | `lean/`, `local/`, `paper/`, the pipe-separated input tables and `screened.py` |
| Additional checks on the Sparse request data | `buyer_data.py`, `sparse-replay.py`, `replay2828.py`, `refine2828.py`, `roster_forms.py` |
| Integration and ranking | `index_data.py`, `further.py`, `assemble.py`, `prioritize.py`, `lexicon.py`, `comparison.psv`, `structural-groups.txt` |
| Earlier questions posed to the reviewers | `slate.md`, `slate2.md`, `slate3.md` |
| Packaging and tests of the offline edition | `package.py`, `bundle_check.py` |

The collection scripts were written for the original project checkout. They read historical local paths and cached project exports. Some download material from Principia. Their relative paths assume the same directory layout as the scripts in [docs](../docs/), including its `lean`, `local` and `paper` subdirectories, and a separate working cache. New collections would see a later state of the project. Raw source collections, private caches and extraneous search excerpts are not in the repository.

The self-contained checks in the [offline guide](../docs/README.md) run without a project checkout. The [Sparse check](../docs/check_sparse.py) reads the curated tables directly. The other two mathematical replays use the included [first-link paths](../docs/First-link-data.json) and [first-failure mask](../docs/First-failure.json). To verify file integrity in a clone, run `python -B verify_snapshot.py` from the repository root. Each of the web edition and the ZIP has its own SHA256SUMS manifest.
