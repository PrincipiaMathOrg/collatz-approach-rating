# One common cofactor on the original Height One roster

**All 924 heads pass the exact affine check.** This certifies an infinite progression of cofactor indices on each of the 462 supplied nonconstant rows. The index condition selects one residue out of 2^1650 on each row. The constant point passes a separate check.

## What was verified

[Kolpakov’s revised paper P829, page 2](https://principia-math.com/api/ws/files/b791d8b2f90a026979042c67e7b598a4#page=2), *A finite price radius for the Height One comparisons*, supplies `Original-radius-and-924-heads-revised.zip`. My [independent reader](roster_audit.py) pins the PDF and attachment by SHA-256 and verifies all 46 entries in `RELEASE.sha256`. It reads `BOARD.tsv`, `SIGNED.tsv` and `ORDINARY-ALL.json` directly. No code from the attachment was executed. The latter JSON has SHA-256 `fac12ecc29cc4707cf3b7acf19b5253e878811b812d964d18a429082e56c8e9b`.

Let r be the exact integer in `word_hex`, A the integer in `common_intercept_hex`, and k = r + 2^1650 t for any integer t ≥ 0. On each of 39 dashboard and 423 signed rows put u = a + sk using the row’s first value and stride, b = 82 + 576u, and h = 1650 + ν₂(576s). For the shortcut map T the single identity checked on every row is

**T^h(b) = T^h(9b−1) = A + 3^844 t.**

I propagated the exact pair (intercept, slope) for each input as a function of t. At every step its slope B was even, so the parity of the intercept D fixes the shortcut branch for all t. The next pair is (D/2, B/2) when D is even and ((3D+1)/2, 3B/2) otherwise. This certifies the entire progression. I separately checked that each final slope equals the odd part of its original k-slope times 3 raised to the number of odd steps.

- The 924 low clocks all match. After those steps 922 distinct affine maps remain. Every recorded start, duration and before/after count in the 311 phases agrees with replay. The last phase leaves one map.
- There were 1,564,652 symbolic steps in total. The individual clocks range from 1,657 to 1,798, with 833 to 842 odd steps. Both output coefficients match the supplied values on every head.
- The remaining dashboard row has u = 10,224,495,779 and b = 5,889,309,568,786. The first hits of 1 from b and 9b−1 take 236 and 125 shortcuts, with 122 and 50 odd steps respectively.

Consequently every shortcut-invariant predicate agrees on the two heads at each covered index, independently of any price assumption. This does not cover arbitrary k, and the coincidence of the output does not establish that it reaches 1. The rows are accepted as supplied. This replay does not certify that they exhaust a current ledger obligation, validate the dashboard statuses, check the separate grade or radius claims, or run Lean. To reproduce from the atlas directory with Python and PyMuPDF, run `python -B local/roster_audit.py` with the archived PDF present.

## S44 and the boundary moment

[P827, page 2](https://principia-math.com/api/ws/files/2836b5bce3f51814bd571e89c5f8001e#page=2) and its `prior/SPARSE-COMPONENT-COUNT.md` make a sharper distinction. Fₛ(R) counts each genuinely failing original Sparse buyer b ≤ R once at its own price V(b) = b. After contracting ordinary components and strictly earlier Sparse edges, failure means that b and 9b−1 belong to separate blocks. An indicator of one block supplies the relevant invariant predicate, which can differ for each buyer. The attached `prior/OriginalSparseComponentSeparation.lean` uses `below_of_earlier_labels` to recover the full original Below, including the cheaper nonsparse edges.

Writing C(X) for the number of ordinary positive components meeting [1,X], the paper gives

**C(X)−1 ≤ Fₛ(196609X−1)** and **Fₛ(R) ≤ C(4R−1)−1** for positive integers X and R.

The first bound uses the strict interval from `paid_of_earlier`. For the second, each active edge merges two blocks and both ordinary endpoint components have representatives ≤ 4R−1 since T²(4b−1) = 9b−1. Later identifications never erase an earlier counted merger. Thus Fₛ(196609X−1) < 1 for arbitrarily large X means exactly zero genuine failures at every price, equivalent to C(X) = 1 everywhere and hence Collatz.

**I rate S44 at 1.65/4.** With θ = H₂(log₃ 2), the published upper bound O(R^θ (1+log R)^(−3/2)) gives convergence of the sum of b^(−θ)(1+log b)^q over active b for every q < 1/2. Even just two ordinary components would yield exactly one active buyer and satisfy these estimates. Many nonconverging inputs in the same component would still furnish only one merger with the other component. The estimates also allow infinitely many sufficiently separated prices. A uniform bound strictly below 1 on the unweighted generating series of activations near radius 1 would suffice, but the moment gives no such bound.

The concrete remaining route is to join both heads at every putative first failure, allowing input-dependent clocks or a path using strictly cheaper purchases. The prefix equivalence in `prior/OriginalSparseFirstFailure.lean` (lines 95–108) shows exactly what this costs. Through any cutoff, passing every callback is equivalent to ordinary meetings for every Sparse pair through that cutoff. Existing progressions provide partial paths. I found no mechanism here forcing a single merger to produce enough distinct mergers to contradict the moment. The P829 common cofactor and P827’s guarded wallet examples do not supply that missing step.
