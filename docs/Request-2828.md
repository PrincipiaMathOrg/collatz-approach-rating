# Request 2828 and the 18,822 Sparse progressions

**Closing 2828 under its original conditions would discharge one output progression.** The whole Sparse argument still has to cover the other required buyers. An unguarded implication on a single infinite subprogression is a different, sufficient statement for the entire conjecture. D63–D68 and D77–D79 record the implications and numerical versions.

## A concrete one-line target

Let f(x)=1 if x ever reaches 1 and 0 otherwise. For each natural t put

> x = 127950236832292 + 205891132094649 t.

**If f(x+1)=1 implies f(x)=1 for every sufficiently large t, then Collatz follows.** The reverse direction on an entire tail is also sufficient. One must choose the direction once. The implication remains open.

This is D78. It comes from u=300611743+483729408t, which lies in the 52333 class of the original 2828 remainder. The two arms of the physical comparison are consecutive integers after 35 forced shortcut steps. The common slope is 3³⁰. The [17 adjacent cases](2828-adjacent.csv) are particularly short examples of the same reduction. A selected-family theorem under Below cannot be substituted into this sentence.

## What the Lean result buys

Write T(2n)=n, T(2n+1)=3n+2 for the shortcut. A buyer b asks for Q(P,b), meaning P(b)↔P(9b−1) for a predicate invariant under T. An issuer is a source that calls this buyer and passes the specified no-drop test. The original Sparse rank V(b) is b when some issuer survives and 9·196609·b otherwise. Below(V,P,b) gives Q(P,d) at positive d≡1 mod 9 when V(d)<V(b).

[The exact theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySource2828.lean&raw=1) lines 10–16 takes b=378082666+339738624u. It supplies Q(P,b) using invariance **and** Below(V,P,b) when u mod 59049≠52333 **and** u mod 6561≠5958. The disjoint exceptions are

> 52333 and 5958+6561j for j=0,…,8.

This proves coverage of 59039/59049, about **99.9831%** of parameter residues, with the cited hypotheses. Each exception has infinitely many parameters. The [complete Sparse implication](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingFullHorizonResidual.lean&raw=1) line 171 requires the original StepOn condition for **every** positive Sparse buyer passing Residual4. Another sufficient version specializes to f using [localized failure](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySparseLocalizedFailure.lean&raw=1).

## What remains after the paper tests?

The [three-page paper, p. 3](https://principia-math.com/api/ws/files/5b9a810000c5d0cbc3bdf6687f36dbb8#page=3) contains two additional tables in its attachments. I matched all 23 intersecting request progressions by exact congruences and replayed the 20 uniform drops. Besides the central source, only requests 7461 and 12217 survive that test. For their cofactors the 13-bit refinement has 463 and 527 affine drop certificates respectively. Both ordered certificate hashes matched.

| u mod 59049 | Other possible issuer | Binary lifts per class | Remaining per class | Total remaining |
|---|---:|---:|---:|---:|
| 52333 | 7461 | 8,192 | 6,899 | 6,899 |
| 5958+6561j for 0≤j≤8 | 12217 | 8,192 | 1,627 | 14,643 |
| All other residues | None | 8,192 | 0 | 0 |

Together the upper set has **21,542 of 483,729,408** residues, giving **at least 99.99554668% covered** in this refinement at the original price. The [complete remainder](2828-binary-remainder.csv) records every candidate residue, its issuer and its two normalized forms. An address is only potentially relevant. A live competing issuer, loss of the central issuer, the actual Residual4 guard and failure of other payments are additional issues. The proportions say nothing about the probability of the conjecture or how much of a proof remains.

I also checked a finite union of [additional subfamilies](2828-subfamilies.csv) at compatible prices. The [earlier-buyer paper](https://principia-math.com/api/ws/files/5300f2bae4a5e586ca57b742385bb5de) rules out the remaining 7461 issuer at u≡12655 mod 16384 by a drop at clock 43. The [affine catalogue](https://principia-math.com/api/ws/files/f274266fb573c02690dd309b0e23d938) supplies a separate payment for u≡0 mod 2¹³⁶. At u=0 the first affordable endpoints are 1523 and 1004 at clocks 94 and 158. The same prefixes give affordable slopes for the lifted buyers. This binary class meets every one of the ten ternary classes. For nine of them it also meets the 13-bit remainder.

The union adds those two families, 37 ValuationMergers entries, 52 ExceptionalPorts charts, five PairedCentres progressions and 29 OrdinaryTrits grants. I checked each modulus and removed overlap by prefix inclusion on powers of two and three and the Chinese remainder theorem. The hosted PairedCentres statements and the upper-port argument in OrdinaryTrits are used as inputs. [The per-class rational bounds](2828-upper-bounds.csv) leave at most about **0.00445274%** of the original parameter space under this finite list. The small improvement over the preceding table does not remove any whole one of the ten classes. This is an inferred arithmetic combination without a separate Lean verdict.

## Why an unconditional tail is different

For an affine start a+du with d even, the next parity is fixed by a. At an even a replace (a,d) by (a/2,d/2). At an odd a replace it by ((3a+1)/2,3d/2). After 22 such steps the two arms give

    A = T²²(b)     =   15968380 +   14348907u
    C = T²²(9b−1)  = 1293438203 + 1162261467u = 81A−577.

For u=r+59049t, these forms have distinct odd slopes 3²⁵ and 3²⁹. [AffineCriterion.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) lines 45 and 177 apply to distinct normalized forms. Thus either fixed direction on one entire tail suffices. No earlier payment, retention or sieve condition can be required. On *each* of the 21,542 smaller progressions I also followed the next 13 forced parity decisions exactly. At step 35 there are 20,549 unequal slope pairs and 993 pairs with equal slopes and different constants. All remain eligible. For a wider range of even-modulus choices see [the second Lean review](lean/late-review.md).

A proposed universal bound L on the two **direct meeting clocks** cannot work on a whole original ternary class. Choose infinitely many t with 2ᴸ dividing A, possible since its slope is odd. Then TⁱA has slope 3²⁵/2ⁱ for i≤L. On any fixed parity word, TʲC has slope 3^(29+o)/2ʲ for some o≥0. These slopes cannot be equal by unique prime factorization. Each of the finitely many choices gives at most one accidental equality. This leaves adaptive clocks, label implications and estimates as distinct possibilities.

### How few exceptions would suffice?

For one orientation write d_k for the fraction of t in [2ᵏ,2^(k+1)) having f(A)=1 and f(C)=0. Use the actual label, even where no guard survives.

* **Lean implication, D65.** For the exponent B supplied by the affine theorem, an eventual bound d_k≤(ln 2ᵏ)^(−B) suffices. A fixed power saving in 2ᵏ implies it. We do not freely choose B.
* **Paper, D66.** [The square-root test, p. 2](https://principia-math.com/api/ws/files/e2e2b46db2a3a4c1a5d153c9298043a3#page=2) allows Σ d_k/√k finite. Eventual d_k=O(k^(−1/2−ε)) suffices for any fixed ε>0. O(1/√k) alone leaves a harmonic series.
* **Additional paper inputs, D67.** [The sharper law, pp. 2–3](https://principia-math.com/api/ws/files/d94528afa75c8af1e0331325e84ef02b#page=2) would allow liminf √k d_k=0 here. After removing powers of 2 and 3 the two slope factors are equal. This relies on additional density and joint-limit results discussed in [the review](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-5244f8ebfc). The summability criterion alone does not imply this weaker sufficient test.

## The other 18,821 requests

The [table](Sparse-18822.csv) was checked against the source Huffman tables and the attachments. Its zero-based rows cover 10,809 distinct source forms. The buyer pairs normalize to 17,210 with unequal slopes, 1,586 with equal slopes and different constants, and 26 identities. Thus **18,796** rows have the same unguarded implication opportunity as 2828 on any one fixed odd-modulus subprogression. This counts opportunities to apply a theorem. It supplies no new universal label implication.

* The 26 identities, 14567 and 14750, 13714 and 13719, and empty 15063 give the 31 documented whole outputs. See the [precise Lean file and line audit](local/sparse-review.md). The corresponding 20 disjoint progression classes cover 31 whole and intersect 1,338 further outputs partially.
* The [same-source paper](https://principia-math.com/api/ws/files/3724483c9ea86308374262e89e8ad196) classifies 10,550 candidate pairs with smaller intercept and no larger stride. The tables record 2,386 universal price successes on 1,803 rows and 8,164 counterexamples. The two 2828 candidates, 2827 and 2829, both have counterexamples to universal affordability. Among the 29,540,352 depth-14 addresses in this particular test, 1,957,296 are direct, 4,086,080 have another payment and 23,496,976 lie outside. Only 14567 and 14750 are complete by this method.
* I replayed [the clock receipts](Sparse-checks.csv) for all 18,613 distinct control buyers of 18,794 rows in the P485 affine catalogue. At each, the indicated clocks are the first affordable hits, or first hits of 1 when the budget cannot afford 1. I checked the slopes, first positive lifts, mutual disjointness and intersections with the original rows. The longest first clock is 354. With the 26 direct identities, 14750 and empty 15063 this gives at least one paid subfamily for every nonempty output. The separate [cofinal paper result](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-4d50a0f92d) asserts much more, with genuinely retained Residual4 buyers in each sufficiently large octave on all 18,821 nonempty progressions. The positive lifts above can leave Residual4 and do not establish that stronger result.
* The later file inventory increased the issuer receipts checked in the scoped overlap calculation from 6,800 to 7,692 and finally to [7,840 across 251 files](lean/final-review.md). Even the generous upper bound for the specific menus in the [Sparse audit](local/sparse-review.md) remains below 0.847 on each of the other rows. This calculation only tests those menus. It omits the general 2828 ternary argument above, among others.
* **Issuer deletion is different.** For the original source n=553831+497664u, the two earlier siblings and [five exact contacts](2828-meetings.csv) bypass request 2828 when proving source descent. It is among the first 53 bypassed requests in [P494](https://principia-math.com/api/ws/files/b1913da7a9219472637cfaf0857a7227). The two tables there remove 206 occurrences. A [later report](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-19cca06219) gives 444 removals and 18,378 retained occurrences. The later external receipt was unavailable for independent replay. Either count can coexist with multiple possible issuers for the same buyer.
## Reproduce the arithmetic offline

[check_sparse.py](check_sparse.py) needs Python 3.10 or later and the accompanying CSV and [certificate data](Replay-2828.json). It reads the tables locally. Run `python -B check_sparse.py` from the extracted directory. It checks the Sparse roster hash, all 18,822 affine pairs, the 26 direct identities and all 18,794 listed witness subfamilies from the fixed forward test. It also checks each competing issuer at 2828, the 20 initial drops, 990 binary certificates against the original ordered hashes, all 21,542 possible addresses and the 17 adjacent pairs. The four additional complete payments, the empty output and the implication from the affine criterion to Collatz rely on their cited arguments. None of those proofs is certified by this script.
