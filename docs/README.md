# Principia Collatz atlas

**Collection through 17 December 2026, 04:40 UTC.** Start with [index.html](index.html) in a browser, or read the [37-page review](output/pdf/Collatz-review.pdf). Extract the entire ZIP first to keep the print links and downloads together. The main search works offline with JavaScript enabled. Hosted source links require network access. Paths to original local sources require the project checkout in its original relative location.

## What would finish the proof?

* [All 3,173 sufficient-condition records](All-Z.csv) and [the 745-page print version](output/pdf/All-statements.pdf) give premise, dependencies, obstacles, source and assessments. Each record must be read with all of its hypotheses. The records overlap and include conditional paper arguments and drafts.
* [The 859 quantitative targets](Estimates.csv) and [the 175-page print version](output/pdf/Quantitative.pdf) give the quantity, threshold, quantifier, domain and a judgment of the missing step. There are 639 primary quantitative conditions and 220 further estimates on structural rows.
* [The 50 comparisons](Ratings.csv) give three independent reviewers’ scores and reasons for each selected target. [The 254 structural families](Families.csv) and [membership list](Structural-review.csv) cover all 2,534 structural entries. Each family has a separate assessment by one reviewer. The ratings are subjective research priorities on a 0–4 scale.
* [The wider list](Criteria.csv) also keeps the two separate open steps, partial results, branch-specific claims and blocked proposals. [Find a page by ID](Print-locations.csv) in any print volume.
* [Read the leading proposal](Best-target.md), [the request 2828 audit](Request-2828.md), [the additional reductions](Further-implications.md) and [the paired-landing argument](Paired-landings.md). The proposed universal inputs are open.

The [guide](Guide.md), [methods](Methods.md) and [notation](Notation.md) apply to the integrated version. Material in the three review folders records earlier passes and additional evidence. For conflicts use the integrated entries and [Lean errata](lean/errata.csv). A source-level review is different from a new Lean axiom check or a comparator verdict. No end-to-end proof is claimed.

## How to check an entry

1. Search its ID, theorem name, author or text in [the atlas](index.html#catalogue). Open the detail to see dependencies and the source, with a page or line when available. Use [the numerical index](index.html#quant) for X and Y, and [the panel](index.html#ratings) to compare proposed Z statements.
2. Check the [PDF register](PDFs.csv), [page index with text hashes](PDF-pages.csv), [notes and messages](Research-sources.csv), [review of discussion leads](Discussion.csv) and [additional note matches](Note-screen.csv). Use the exact source ID, original path and cited version when following a live link. Search hits alone do not establish an implication.
3. For one Sparse request use [the lookup](index.html#sparse), [the original table](Sparse-18822.csv) and [the arithmetic controls](Sparse-checks.csv). The numbering starts at zero. An infinite subfamily, a whole payment and removing an issuer from a particular list are different outcomes.

For large integers, hashes, affine formulas and rational fractions, import CSV columns as **text**. Comma-separated list files use UTF-8. Some cells beginning with formula characters are prefixed with an apostrophe for safe import. The HTML and printed lists display the intended mathematics.

## Independent arithmetic checks

Run these commands from an extracted copy using Python 3.10 or later without optimization. They use only the standard library and the tables included here.

```text
python -B check_sparse.py
python -B neighbor.py
python -B first_link.py
python -B lean/dyadic.py
```

The first checks all original affine forms, the direct identities, the priced control subfamilies and the 2828 tables down to 17 adjacent pairs. It treats the donor and sibling proofs, the empty-output claim and the final affine implication as external to the arithmetic. The next two regenerate Odd-neighbor.csv and the three First-link tables. The fourth checks the two dyadic centers. Further replay scripts in the review folders use the original PDF or Lean caches. The package contains the resulting evidence tables and excludes raw caches, original papers, chat bodies and three verbatim passage columns in intermediate tables.

To reproduce the HTML from the finished tables run `python -B build_html.py` with Beautiful Soup and markdown-it-py. The offline browser checks in `test_atlas.py` use Playwright with Chromium. The optional print tools use Windows fonts, ReportLab, fontTools and PyMuPDF. The three PDFs and page maps are supplied. The archive contains a SHA256SUMS manifest of the packaged files.
