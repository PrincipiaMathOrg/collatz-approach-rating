# Which original Sparse output progressions are covered?

I can document **31 of the 18,822 zero-based output rows** in the archived Principia Lean sources. Of these, 30 have retained buyers and one has none. The evidence below leaves 18,791 rows without a documented whole-row discharge in this audit. This is a lower bound on coverage. Several different methods can cover part of the same row.

For request q let its physical buyer be B = b + du, u ≥ 0. Its comparison Q(P,B) is P(B) ↔ P(9B−1). The relevant payment uses shortcut invariance of P and the rank hypothesis Below(V,P,B) at the actual buyer. The price is V(B) = B when an original issuer survives, and 9·196609·B otherwise. A whole row here means all natural cofactors under this interface. Unconditional ordinary meetings require only invariance. Removing a request from the list used to establish the interval bound is a separate operation.

## What landed

Paths below are under the hosted `Collatz/Community/Ledger/`. The snapshot's `lean-late.json` gives landings by kolpakovalexander and zero sorries for all five files. I matched the normalized SHA-256 of each file and read the cited declarations. This is a source audit without a new kernel or comparator run.

| Whole rows | Why the comparison follows | Lean file, lines and normalized hash prefix |
|---|---|---|
| 26 | Ordinary equality at a common clock for every cofactor, independent of Below. The 16 sheets contain all 26 literal forms. | `OneFamilyWholeBuyerUnion.lean` 15–39, 41–76, 86–110, `contact`, `direct_rows`, `pay`, `residual`, `bf0fbcfc52c5` |
| q14567 | Two strictly earlier comparisons. B = 10112720842 + 6879707136u. | `OneFamilySparse14567.lean` 1473, 1735–1754, `prices`, `pay`, `step`, `9facba00d8fd` |
| q14750 | One strictly earlier comparison. B = 3681657226 + 2415919104u. | `OneFamilySparse14750.lean` 1585, 1688–1694, 1757–1764, `price`, `pay`, `step`, `3cdea3e34e99` |
| q13714, q13719 | B = 785098 + 42467328v. The two rows use v = 20 + 18u and v = 32 + 18u. The proof handles every actual issuer and the unretained case. | `OneFamilySparseSiblingWindow.lean` 1632–1643, 1915–1975, `pay`, `pay13714`, `pay13719`, `residual`, `71fe8fadbfa1` |
| q15063 | No issuer survives on B = 1141976458 + 1207959552j. The original row starts at j = u + 1. The proof also supplies Q with Below. | `OneFamilySparse15063Paid.lean` 6–25, `no_source`, `paid`, `original_line`, `step_on`, `245cc0a7b339` |

The direct indices are 908, 1452, 4502, 4539, 4544, 5767, 7015, 8578, 8605, 11881, 12181, 12192, 13459, 14035, 15162, 15165, 15198, 15223, 15226, 15642, 16996, 16999, 17006, 17514, 17517 and 18022. I recovered them by joining Lean's literal buyer pairs against [the request table](../Sparse-18822.csv). No aggregate Lean theorem counting 31 is claimed.

## The various counts

* **P485 p. 1** counts 28 under its single fixed affine donor restriction, including 26 direct, q14750 and empty q15063. Its 710 rows have at least one priced witness each. The 18,794 controls measure failure of that menu. Their 18,613 distinct physical buyers are paid by other means. Those points and their particular binary classes do not exhaust the original rows.
* **P483 pp. 7–8** links “Previous 18 progressions” to the whole-buyer union. These are the 16 direct binary classes plus q14567 and q14750. I obtain 28 complete and 1,330 partially intersected original rows. Adding the single enlarged sibling progression gives 30 complete and 1,338 partial. P483's larger dispatcher on 785098 + 4718592j increases the partial count to 1,423 and reports the same 30 complete. The paper says all additional covered buyers outside j = 0 mod 9 are unretained. In my direct tally, adding q15063's expanded empty line to the **19** classes gives 31 complete, 1,338 partial. The 18 disjoint classes in n-feb5b7dd24 are a different later construction.
* **P433 pp. 1–2, P432 pp. 1–2** move from 2,376 universal strict prices over 1,794 target rows to 2,386 over 1,803. The first grid is P432's embedded `paid-cells/CELLS.json`. The nine further rows appear under `endpoint_counts` in the ten-pair `CHECKED.json`. They add 8,162 direct cells, 7,163 new paid cells and 132,131 outside at 14 bits. The combined 29,540,352 row addresses comprise 1,957,296 direct, 4,086,080 further paid and 23,496,976 outside. Only q14567 and q14750 are complete in this test. Each of q13714 and q13719 has two cells outside this test but is independently covered by the landed sibling proof. A universal price alone buys a donor edge. The path between the buyer's two ports still needs proof, as illustrated by `OneFamilySparse5130Original.lean` 46–52 and `OneFamilySparse5130Reduced.lean` 24–32.
* **P494 p. 1** removes 206 source callbacks, leaving 18,616. Exactly 29 of the 31 documented output rows occur in the first 53 source deletions. The next 153 address source descent. Even when a designated issuer always drops, the same physical buyer can have another surviving issuer. This is also why q2828's live nominal-issuer proof cannot be applied indiscriminately.

## Additional checks and limits

[The read-only arithmetic script](sparse_audit.py) uses the snapshot under `../corpus` and the request table. Run `python -B sparse_audit.py` with PyMuPDF available. It reads attached coefficients, checks hashes, and never runs the attached scripts. In the raw coordinate k = (B−10)/144, the fraction of an output k = a + du inside a class x mod y is zero when gcd(d,y) fails to divide a−x, and otherwise gcd(d,y)/y. For every full-row match I also checked the first lift and stride divisibility. For negative coverage tests, relaxing the starting point of a progression to a congruence can only enlarge coverage.

In addition to the 20 classes I tested the following published sets, giving them the benefit of all overlaps when taking upper bounds.

* The 18,613 dyadic lifts in P485's `forward-closures/` occupy less than 1/255 of any original row. I used an enlarged class of depth max(28, first lower clock − 4, first upper clock − 4) in k. The recorded slope corrections can only make the classes narrower.
* The 1,571 pure ternary classes in P328's `pure_trits/CHECKED.json` occupy at most 13595916101/984770902183611232881 of any row. This uses the table's maximum odd part of the raw stride, 3¹⁴.
* I projected the 862 chart entries in `OneFamilySparse*Dyadic*Page*.lean`, 77 named subprogressions in `OneFamilySparseInfiniteDyadicBuyers.lean`, and 6,800 listed receipt lifts in 221 `OneFamilyFundedIssuer*.lean` files. For this coverage test I even allowed every listed lift regardless of issuer survival. The actual issuer theorem requires it, as seen in `OneFamilyIssuerPayment.lean` 48–59, 81–85.
* Adding P432's 14-bit counts on their native rows still leaves a positive gap on each remaining row. For q12013 the half with B ≡ 6990154 mod 2²³ meets at clock 23 and already contributes to the depth-14 direct cells. Its stride has 2-adic order 22. I subtracted this one known overlap. The maximum of the resulting upper bounds is below 0.847, on q12013. This is a check of these specified sets only. It excludes neither different proofs nor further cross-row transfers. The 133-ball dispatcher above was reviewed from P483 separately.

The landed `every_progression` theorems in `OneFamilySparseDyadicRefinement.lean` 79–85 and `OneFamilySparseTernaryRefinement.lean` 78–86 each give **some** funded subprogression in every progression. Neither quantifier covers every cofactor. A point can miss the selected children indefinitely. I found no 32nd complete row justified by the inspected evidence.

