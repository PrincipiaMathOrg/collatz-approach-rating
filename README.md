# Collatz approach rating

A searchable guide to what would suffice to prove Collatz in [Principia’s Collatz project](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5). The collection ends **17 December 2026 at 04:40 UTC**.

**[Open the interactive atlas](https://principiamathorg.github.io/collatz-approach-rating/)** · [Read the 37-page review](https://principiamathorg.github.io/collatz-approach-rating/output/pdf/Collatz-review.pdf) · [Download the offline ZIP](https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/download/v2026.12.17/Collatz-atlas.zip) · [Get all release files](https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/tag/v2026.12.17)

## How might this help with a current proof attempt?

Search for a theorem, a request number, a phrase or a nearby inequality. Open a result to see its hypotheses, source, obstacles and links to related work. A few questions can help put a new result in context.

* Which sufficient statement would this result advance? What would still have to be proved?
* Does the bound go in the needed direction, on the required domain and at the rank used by the caller?
* Could another route supply the missing hypothesis? Does a recorded obstruction already rule out a proposed uniform bound?

For example, [request 2828](docs/Request-2828.md) distinguishes paying a whole progression under an induction hypothesis from proving an unconditional implication on one smaller progression. The latter would already suffice for Collatz. The [leading combined proposal](docs/Best-target.md) shows how two reductions can be used together and where that combination stops helping.

## Find a statement

| Question | Search | Data or print |
|---|---|---|
| What would imply full Collatz? | [3,173 records](https://principiamathorg.github.io/collatz-approach-rating/#catalogue) | [CSV](docs/All-Z.csv) · [745-page PDF](https://principiamathorg.github.io/collatz-approach-rating/output/pdf/All-statements.pdf) |
| What quantity needs to reach what threshold? | [859 estimates](https://principiamathorg.github.io/collatz-approach-rating/#quant) | [CSV](docs/Estimates.csv) · [175-page PDF](https://principiamathorg.github.io/collatz-approach-rating/output/pdf/Quantitative.pdf) |
| Which hypotheses look most approachable? | [50 targets, three reviews each](https://principiamathorg.github.io/collatz-approach-rating/#ratings) | [Scores and reasons](docs/Ratings.csv) |
| What other arguments use a similar construction? | [254 structural families](https://principiamathorg.github.io/collatz-approach-rating/#families) | [Families](docs/Families.csv) · [Members](docs/Structural-review.csv) |
| What would settle one open step or one branch? | [Filter by scope](https://principiamathorg.github.io/collatz-approach-rating/#catalogue?scope=escape) | [Other scopes](docs/Other-scope.csv) · [Combined index](docs/Criteria.csv) |
| How much of one Sparse request is covered? | [18,822 outputs](https://principiamathorg.github.io/collatz-approach-rating/#sparse) | [Request table](docs/Sparse-18822.csv) · [Arithmetic checks](docs/Sparse-checks.csv) |
| Where is the evidence? | [PDFs](https://principiamathorg.github.io/collatz-approach-rating/#pdfs) · [Discussions](https://principiamathorg.github.io/collatz-approach-rating/#reviewed) | [PDF register](docs/PDFs.csv) · [Sources](docs/Research-sources.csv) · [Print pages](docs/Print-locations.csv) |

## How to read the counts and ratings

The 3,173 records include 2,257 explicit statements and 916 inferences. They overlap and include alternative formulations, older versions and conditional claims. The 859 estimates consist of 639 primarily quantitative records and 220 cross-references to structural records. Always keep the stated side conditions.

Three AI reviewers independently assessed the same 50 selected targets on a 0–4 scale. The scores reflect judgments about the remaining mathematical work. They do not give probabilities, assign work or change project priorities. An obstruction, a finite certificate, a paper argument and a theorem in a Lean source file carry different evidence. This audit did not perform a new Lean comparator run or establish an end-to-end proof.

[Guide](docs/Guide.md) · [Methods and limitations](docs/Methods.md) · [Notation](docs/Notation.md) · [Earlier approaches](docs/Attempts.csv) · [Additional implications](docs/Further-implications.md) · [Paired landings](docs/Paired-landings.md)

## Download and reproduce

Extract [Collatz-atlas.zip](https://github.com/PrincipiaMathOrg/collatz-approach-rating/releases/download/v2026.12.17/Collatz-atlas.zip) and open `index.html`. The ZIP contains all three PDFs, CSVs, supporting reviews, the browser and independent checks. The [docs directory](docs/) contains the individual files, with web navigation added to the browser. The mathematical data and PDFs are identical in the two versions. Large CSVs are best downloaded and read with exact integers or text columns.

For a checkout of this repository, run the following from the repository root with Python 3.10 or newer. These four checks need only the standard library.

```sh
cd docs
python -B check_sparse.py
python -B neighbor.py
python -B first_link.py
python -B lean/dyadic.py
```

See the [offline guide](docs/README.md) for the limits of each check and the [supporting analysis sources](audit-source/README.md) for earlier review inputs and scripts. The repository does not redistribute full conversations, working caches or the collection of third-party papers. A source citation may refer to an original project checkout or a hosted file that has since changed.

Corrections are welcome. Including the record ID, the relevant theorem or page, and the specific condition that should change makes a correction easiest to check.
