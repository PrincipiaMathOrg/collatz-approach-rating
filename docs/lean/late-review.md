# Second pass over the Lean sources

The official conjecture remains open. This is a source review. There is no new Lean build, axiom report or comparator result here. Among the later additions I found guarded payments, a further full three-row criterion, algebraic reductions for Catalan survival and partial checks. None proves all the missing inputs.

- [57-file register](late-files.csv) gives each public URL, digest, declaration count and role. All 57 raw hashes matched the later manifest. I counted 16,175 declarations lexically, with no open markers in these 57 texts. Their imported dependencies were not rebuilt.
- [297 additional full implications](late-criteria.csv) contains 281 structural rows and 16 quantitative rows. One is an explicit implication under an old map alias, and 296 are inferences from the cited texts. Representatives come from 293 hosted sources counted by row, three attachment rows and one archived row. These include another pass over the main snapshot. Their number measures indexed formulations, with substantial overlap.
- [Six replacements](errata.csv) take priority over the same IDs in [the original file](candidates.csv). The first-failure condition in L-0b31755dd97, L-8b83f9a5489 and L-76300237469 uses **Row314UnitCore.First**, the least failure among positive integers prime to 3. L-5930520b116, L-eda658fc6f3 and L-206b2861d32 have changes to the definition preview only. The last uses PowerNineOpposite.First. Do not infer the relevant order from a short name or an automatic definition link.
- The supplementary counts are additive after the replacements. Combined there are 2,418 full rows, including 167 quantitative rows. This does not identify mathematically independent routes. A cycle-only commitment and an escape-only commitment can still be paired as in [the original register](README.md).
- To regenerate from the same caches, run `python late_scan.py` and `python late_review.py` after the baseline exports. The first script looks beyond familiar theorem names at headers, predicate definitions, growth and density language, minima, failures and aliases. It skips some long or repetitive generated declarations. The second resolves selected additional cases, checks receipts and exports the new rows. The analysis is necessarily incomplete for arbitrary equivalent statements, composite implications and custom notation.

## A thin progression for request 2828

**LX-5b21ed3ff73.** Let R be the actual reaches-one label. Fix any positive modulus D with at most **13** factors of two and choose any residue r. On the progression u=r+D·t it suffices to have just one fixed implication between R(A) and R(C), for all sufficiently large t, where

> A = 15968380 + 14348907u,  
> C = 1293438203 + 1162261467u = 81A − 577.

For instance, D=59049·8192=483729408 is allowed. Neither Below nor any funding or residual guard is part of the hypothesis. The forms above are the two physical arms after 22 shortcuts. The reduction to two unequal odd-slope forms uses [AffineCriterion.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) and the normalization argument in [the earlier review](review.md). The extension to 13 bits below is an inference on paper.

### Why every residue works through 13 bits

Write D=2^s d with d odd. For fixed r the first s decisions of each shortcut orbit are constant in t. With p odd decisions at zero-based times e₁,…,eₚ, the formula is

> 2^s T^s(y) = 3^p y + I_y, where I_y = Σⱼ 3^(p−j) 2^eⱼ.

After division by 2^s each slope in t is odd. Suppose the resulting affine functions agree. If C has q odd decisions then equality of slopes forces p=q+4 on A. Equality of constants forces I_C−I_A=577·3^q, so q>0. Placing all odd decisions as late as possible gives

> I_C/3^q ≤ 2^(s−q) (1−(2/3)^q).

For s≤13 and q≥4 this is at most 512. For q=1,2,3 the first odd decision on C must occur at time at least 9. Indeed, if it occurred by time 8, the respective upper bounds on I_C, using the latest remaining positions, would be 256, 4864 and 12544. Each is below 577·3^q.

Hence 512 divides C. From 81A=577+C the parity of each of the first nine A decisions is the same as for 577/81, read modulo powers of two. On odd-denominator fractions the parity is that of the numerator in reduced form. The nine entries before applying each decision are

> 577/81, 302/27, 151/27, 80/9, 40/9, 20/9, 10/9, 5/9, 4/3.

Consequently the first three odd times are 0,2,7 and the fourth is at least 9. Since p=q+4,

> I_A/3^q ≥ 27 + 4·9 + 128·3 + 512 = 959.

This requires I_C/3^q ≥1536. But the latest-position bound for q=1,2,3 is at most 4096/3, a contradiction. Distinctness is proved. Shortcut invariance and the one-way affine theorem now give both open steps.

### Why the bit limit matters

At 14 bits there is a class C≡8192 mod 16384, since its coefficient of u is odd. Put C=8192c for odd c. Continuing the same parity calculation adds 2/3 and 1/3. At time 11 the two arms have become 4c+1 and 4c. Three more shortcuts give (3c+1)/2 on both. Thus the implication on that entire class is automatic. Thirteen is sharp for the assertion that **every** class still has distinct normalized forms. It does not restrict how far one may thin a suitably chosen class.

### One eligible class at every modulus

**LX-1f2af9a642f.** For any of the 18,796 nonidentical normalized request pairs, choose any modulus D=2^s d with d positive odd. Prescribe an arbitrary residue modulo d. Modulo 2^s choose the unique residue making the arm with smaller odd slope divisible by 2^s. With equal slopes use either arm. Combine the two choices by the Chinese remainder theorem. The selected arm takes s halves. In the restricted variable its new slope is its old slope times d. The other new slope is its old slope times d times a nonnegative power of three. Distinctness follows from the slope order, unless the original slopes were equal and both arms took only halves. In that case the nonzero constant difference survives division. The same unguarded one-direction criterion applies.

**LX-98a0839db7d.** For each fixed pair and progression above there is also a common exponent B from `collatz_of_affine_rare_orientation`. It suffices for the count of failures of one fixed direction on every sufficiently late dyadic block [2^k,2^(k+1)) to be at most 2^k/(log(2^k))^B. This threshold concerns actual oriented failures. It is unrelated to the number of unpaid parameters in a proof by induction. There is no guarantee here for a freely chosen small B.

The same logic applies to the height line (638+729q,5744+6561q) on any fixed odd-modulus subprogression, and to any one fixed j≥85 in the dyadic family with Bⱼ=7570+9·2^j(2t+1) and partner 9Bⱼ−1. See LX-73ad5092793 and LX-618020d95e9. The exact center traces in [dyadic.py](dyadic.py) continue on the 1,2 cycle. At time 85 both centers are 2, with 46 and 40 odd steps. Every subsequent pair of decisions adds one odd on each arm. At j+1 steps the new slopes are odd with ratio 81. No induction over j is necessary for that implication.

## The four Catalan sources

Use the odd acceleration S(x)=(3x+1)/2^ν₂(3x+1), with x positive and odd. Let sⱼ(x) sum ν₂(3w+1) over the first j odd steps and let Mₕ(x)=max_{0≤j≤h}(2j−sⱼ(x)). The integer test in CatalanRTest.lean replaces y by (3y+2^ν₂(y))/4 when this quotient is integral. It survives if it reaches a power of two through such steps. Direct survival for all odd x is false. At 3 the quotient is 10/4.

The following are sufficient **paper compositions**. Source links and signatures are in [the CSV](late-criteria.csv). The source results are exact identities, including the survival criterion in CatalanSurvival.lean line 68. They do not give these universal bounds.

1. **Variable shift.** For every odd x>0 some 2^a x survives. By `reachesOneT_of_survives` and `reachesOneT_two_pow_mul` the original x reaches 1. Ordinary and shortcut iterations give the same reachability since an odd ordinary step is followed by a halving.
2. **Bounded prefix deficit.** For every x the Mₕ(x) are bounded in h. Starting with any such bound a, the test after j steps is 2^(a+sⱼ−2j) S^j(x) by `integral_iff` and `Rm_eq`, lines 56 and 71. A nonpower y=2^c w with odd w≥3 shrinks by a factor (3+1/w)/4≤5/6. The test therefore reaches a power of two. Conversely the deficit is constant after S reaches one by `stime_after_one`, line 62. A common bound across all starts is impossible, as 2^j−1 has j initial valuations equal to one.
3. **Finite prefix.** It suffices that each x admits a,h with Mₕ(x)≤a and 6^h>5^h·2^a x. If no power of two had been reached, the h contractions would give a positive integer below one.
4. **First-passage sum.** For each odd x choose an odd iterate w=S^k(x) and h with 6^h>5^h w. Sum the right sides of `SignedFirstPassage.firstPassage_telescope` at w for N=2,4,…,2h, with any allowed cut lengths. A strict bound below one suffices. Every term equals an indicator. By `exitAfter_iff_firstPassage`, line 141, any first nonintegral step among these h would contribute one. The finite test with a=0 applies to w and reachability transfers back to x.
5. **Free kernel.** For each odd x>1, one h≥96 with K(h+1,Mₕ)<K(h,Mₕ) suffices. Line 207 of CatalanFreeKernel.lean gives Mₕ(Mₕ+1)<6h and therefore Mₕ<h/4. At a least failing start x, which must be odd and at least 3, every odd iterate y is ≥x. Multiplying the h ratios S(y)/y=(3+1/y)/2^ν₂(3y+1) gives 2^(2h−sₕ)≥(6/5)^h>2^(h/4), impossible. The kernel argument needs the true Mₕ.
6. **Endpoint bound.** In that same product it suffices to find just one h>0 with 2^sₕ x^h>(3x+1)^h for each odd x>1, or above a verified base. This forces S^h(x)<x at the proposed minimum.
7. **Density version.** For every ε>0 and every lower cutoff choose X beyond it and some A≥0 with fewer than εX odd positive x≤X failing M_{2^A X}(x)≤A. Each passing input reaches one by strict integer descent. If Collatz fails, the lower-density theorem in ReachesOneLowerDensity.lean line 31 gives at least δX failures of all parities for every large X, for some δ>0. Fix L with 2^(−L)<δ/2. Remove multiples of 2^L and divide each remaining failure by its maximal power of two. At most L originals map to any one odd failure. Thus there are at least δX/(2L) odd failures, contradicting the proposed estimate.

## What the remaining files add

The 57 files consist of one generated import list, 30 contributors to a composition, 11 supporting results, four finite checks and 11 partial tables. The labels in the register indicate the role of the source taken separately. Some supporting identities are used above.

- [The 247 receipts](receipt-index.csv) include 221 from the main snapshot and 26 later files. Each `originalNNN` has the same guarded theorem. A hit at k, a live issuer, the invariant predicate and agreement below the buyer at V are necessary. LX-33ef9cbda1d excludes their union on the actual-label sparse test LX-0050c9cd1b1. For an existing reduction from StepOn of A minus D to StepOn of A, take A=D to get StepOn of D. Thus the minimum in `localized_of_label_failure` avoids each such deletion. Neither a funding record alone nor a theorem for one parameter settles an entire request.
- LX-77e99d6736a retains **all three rows** of `PureBelowQuarterResidual.criterion`. LX-2fc548b2c71 uses `PureLaterRankTransfer.bothRanks` on the first row at exactly ThreeHeightSixRank.W. Both later exits must meet the strict cost test. `PureSuccessorUpper5888` supplies upper exits for 4096≤t<6016, leaving the other exit to check.
- GuardedOutstandingJ323, J325 and J361 handle individual cofactors. The lookahead and odd-meeting files are partial tables, as are the two completeness checks and the unified depth-21 files A,B,C,E,F. No global cover follows by counting files. Block valuations, a two-block Cramer relation, dead siblings on a doubling ray, harmonic parity algebra, odd-run lengths and tower identities enter as supporting facts unless accompanied by the requisite exclusion or transfer.

## Additional checks on the main snapshot

- **229 forms** produce Q(P,b) for every positive b≡1 mod 9. At P=ReachesOne this supplies the callback of `TriplingNineStackedThree.collatz_of` in full. **Nine** other forms give agreement with the label at 1 on every positive input. **Seven** extend the link (4w−1)→(8w−1) from an uncovered set to all positive w. Their respective two and three odd steps give the distinct odd-slope pair 9w−1 and 27w−1. All source binders must be supplied, even when the displayed target is just a named predicate.
- **29 imported remainder forms** use the actual namespace of Remaining. Most feed `Row314CrossedFloorBatchCriterion.open_steps_iff`. The orbit-forest and tied-profile rows have their own parent IDs. An attachment gives a 20-index mask in LX-1a283f0c369. A restriction to the other 19 indices in LX-143371d8f18 still assumes the catalogue, and LX-4087d3afe75 must retain six corrected screens and five no-terminal assumptions. The old NoEndpoint and Screen claims have counterexamples in Row314CatalogueScreenTruth.lean, lines 65–224.
- **Kolpakov's 76m window.** LX-be2c4bb8620 in attachment P059, `Row314ShortBound76.witness`, replaces 144m by 76m for an odd v with 6v+1≥m, R(v), R(3v), ¬R(6v+1) at a proposed global minimum m. This is the source of a narrower sufficient exclusion. The attachment uses 15 branch files. I found no hosted file of that name and did not certify its proof.
- **A slope obstruction.** For a proposed minimum m and any known failed endpoint y in the same labeling, it suffices to find n≥1 with 2y σₙ(y)+n·2^n<2m·2^n, where σ is shortcutSlope. In `Axis36Barrier.obstruction`, line 22, take A=2^(n+1), B=Am−1. The Paid interval contains all positive inputs below m. Integer slack of one in the proposed estimate contradicts the strict barrier after scaling by A. See LX-728c2992d88.
- **A common return ceiling.** LX-d123054965e uses `CycleBlindnessTransport.uniform_descent_iff_forall_limInfLe` with a single M≥1 and a verified base through M. An orbit-dependent M does not give the same conclusion. **Adaptive jumps** in LX-5f391976349 use the spelling cstep in the archived AdaptiveJumpAudit.lean. The uniform count B is required only for n>2. The same source rules out B<13.

## Independent assessment and the joint test

I favor **S30 at 2.75/4** over S02 and S17, both 2.5. The extra six strict prior slots in PowerAdjacentBoundary.lean expose six choices of directed crossing or purchase on the same rank. S40 also scores **2.5**. It gives greater choice of signs and paths at the cost of more parameters, with no uniform estimate for the necessary search height. These are priorities for further attempts, not probabilities. [Ratings S30–39](ratings3.csv) and [rating S40](ratings4.csv) give the reasons.

I checked the [joint finite test](../joint.md) against the hosted hypotheses. Use the same ReachesOne label at the two potentially different minima. `PowerUnitPair.root` gives Root from the invariant and the least failed unit. `PowerUnitSix.select` and `aligned` take that Root. `signed` uses the unit minimum. `PowerSquareFirst.reverse_limit` in PowerSquareWindow.lean applies only when the reverse index carries the common prior. The optional second unit pair uses the 67-step alignment in PowerUnitPair.lean. The sparse choice uses V at the actual localized failure and only its genuine earlier-comparison arrows. A rank imported from another proof cannot supply such arrows.

One can further insist on **two** sparse separations c≤B<196609m, allowing c=B. Apply `OneFamilyPaperSourceRule.sourceRule_paperRequests` to m. The issuer has no strict drop, so one of its requested buyers B is sparse, has the stated upper bound and fails Q. Now apply `OneFamilySparseLocalizedFailure.minimum_of_sparse_separation` to this B. Its c has V(c)≤V(B), which reduces to c≤B on S. The localized conditions apply to c. Both B and c may contribute opposite endpoint signs, with orientations enumerated separately. Earlier V arrows are guaranteed at c. The issuer of c need not be m. See LX-9d05396281e.
