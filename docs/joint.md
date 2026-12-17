# One finite obstruction combining several first failures

**S40 · D71–D74 · Inferred from the project, on paper.** The remaining theorem is that arbitrarily large finite ranges of proposed first failures admit no surviving configuration, with a height cutoff allowed to depend on the range. This would exclude cycles and escape together. I have not proved that theorem. The reduction below uses the cited Lean implications at their stated hypotheses and elementary arithmetic. It is a synthesis for this inventory, with no claim of priority or new Lean verification.

## The finite test

Use the shortcut T(2k)=k, T(2k+1)=3k+2 and positive arguments throughout. Choose M≥2. Consider all tuples meeting the following conditions. All parameter inequalities are inclusive unless marked strict.

1. Choose 2≤m≤M with m≡7 or 15 mod 24, or m≡27 or 91 mod 96. Choose n with m≤n, 2n≤3m+1, and n≡7 mod 12 or 23 mod 36. Require n=m if 3∤m. Require 2n=3m+1 if n≡23 mod 36.
2. Choose positive odd x,z with m≤27x, x≤203m, m≤9z, z≤769m, x≠z and 9 min(x,z)≤40m. One may impose 1≤ν₂(27z+1)≤14. Choose 0≤t≤102m with m≤54t+39.
3. Choose odd u,v>0 with u<102n and v<15n satisfying the actual two finite lookups in PowerUnitSix.Selected n u v. Require Tⁱ(6u+1)=Tʲv for some 0≤i,j≤64. A version omitting the two lookups still suffices. Do **not** require Root or any infinite High test in this enumeration.
4. Select six lower neighbors w_r, one for each row and direction in the table, with 4w_r≤C_r m+1. In each zone the two chosen w_r must differ. Among the three w→w+1 slots require one with 4w=9m+1.

| Lower argument w in this zone | C for w+1 → w | C for w → w+1 |
|---|---:|---:|
| w≡16 or 25 mod 27 | 1163 | 1538 |
| w≡7 or 34 mod 81 | 9714 | 9750 |
| w≡61 mod 81 | 65536 | 65536 |

Form two finite sets. For each slot call the tail and head of the indicated arrow its source and destination.

* G contains 1 through m−1, every positive integer below n prime to 3, 3m, 9x, 27z, 54t+40, u, 6v+1 and the six sources.
* F contains m, n, 27x, 9z, 54t+39, 6u+1, v and the six destinations.

Fix any integer H≥32768M. This includes every listed endpoint and the strict prior arrows. Test the 64-step equality separately. Its intermediate values can exceed H. On vertices 1 through H put the following edges when both ends are present.

* Ordinary shortcuts y↔T(y) in both directions.
* For odd 0<a<x put 9a→27a. For odd 0<a<z put 27a→9a.
* For 0≤s<t put 54s+40→54s+39.
* For each slot r and every w in that zone strictly below w_r, use its arrow in that direction only.

Let E(M,H) count tuples with **no directed path from any member of G to any member of F**. A shared endpoint is a path of length zero. The required estimate is

> For arbitrarily large M there exists a finite H≥32768M such that E(M,H)<1.

The condition is equivalently an empty list, since the count is integral. A separate finite crossing for each admissible tuple is equivalent by taking maxima. At each fixed M the height is allowed to vary without a prescribed rate. The statement does not ask for any one pair of clocks to work uniformly. A finite set of M values, or a very small positive fraction of surviving tuples, does not prove the estimate.

## Why it suffices

Suppose a positive start fails. Put f(y)=1 if y reaches 1 and 0 otherwise. Take m least with f(m)=0 and n least with f(n)=0 and 3∤n. Both exist. The unit lift gives m≤n≤(3m+1)/2, and n=m when m is a unit. The first-failure and unit-class lemmas give the indicated residues. For n≡23 mod 36 the odd integer y=(2n−1)/3 maps to n. Then m≤y, so the upper bound 2n≤3m+1 forces equality. First failure also gives f(3m)=1.

For this same f and m take the first failures of the two trit directions, then the first CatalanMiddle gap. The witnesses give exactly x,z,t above. Their signs put 9x,27z,54t+40 in G and 27x,9z,54t+39 in F. Each earlier arrow in the specified direction preserves membership in the set f=1. Apply the square bound to the common prior at min(x,z), never to both indices separately.

At the same least unit n take PowerUnitSix.select, signed and aligned. They supply u,v, their four signs and the bounded meeting. For each of the six slots take its least gap under f. The finite bounds follow from the corresponding witnesses. Opposite directions cannot fail at one w. PowerAdjacentRules.least identifies the exact w for the zone containing (9m+1)/4. The strict earlier arrows for those slots preserve success too.

Thus G consists of successes and F of failures. Every allowed edge carries success forward, so this tuple survives for every H and every M≥m. This contradicts the estimate. Conversely, if Collatz holds, all the finitely many m≤M reach 1 along finite paths. Choose H above their joint maximum and 32768M. Each tuple has 1 in G and m in F, giving a crossing by reversing the ordinary path. This direction explains why simply enlarging H until everything merges can be as hard as the original problem.

## Further restrictions supported by the same sources

One can enlarge G by 2m−1, 3m−1, 3m+3 and F by 2m+1, 3m+1, 3m+2. PowerTriplingBand.at_first supplies every sign for the same f and m. No additional cutoffs are needed.

A further safe restriction on step 2 is to require the odd parts of 81x+1, 27z+1 and 81t+59 all to be at least n. They are prime to 3 and lie on the failing paths from 27x, 9z and 54t+39. In particular if x<z then 2^ν₂(81x+1) n≤360m+1, so ν₂(81x+1)≤8. If z<x then 2^ν₂(27z+1) n≤120m+1, so ν₂(27z+1)≤6, sharpened to 5 by PowerSquareFirst.reverse_limit in PowerSquareWindow.lean.

The potential gain is the freedom to connect **any** forced success to **any** forced failure, choosing a different path for each tuple. The cost is more parameters. An alternative to direct enumeration is a Boolean feasibility test with one bit per vertex, equality on ordinary edges, the required signs, and implications for the prior comparisons. Forward propagation from G gives its least feasible assignment whenever it misses F. The vertex cutoff remains unbounded. No arbitrary cheaper-buyer edges can be added. The predicate throughout this argument is the actual reaching label. A separator from another rank has no automatic right to these signs.

## A version using Kolpakov’s Sparse comparisons

**D75 and D76.** Two additional choices make the test more selective. The preceding S40 score concerns the original four steps. Each addition works alone or together with the other.

* From [PowerUnitPair.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerUnitPair.lean&raw=1) lines 1039–1061, select the actual incoming and outgoing table entries p,q at the same n. They are distinct odd positives with p<27n and q<9n. Put p,9q into G and 9p,q into F. Require Tⁱ(9p)=Tʲq with i,j≤67 as an independent finite check.
* [OneFamilySparseLocalizedFailure.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySparseLocalizedFailure.lean&raw=1) lines 56–73 applies to the very same f and missing m. Choose an additional c with 0<c<196609m, S(c) and Residual4(c), so V(c)=c. Put one of c,9c−1 in G and the other in F, enumerating both choices. Require the member of F to be at least m. Add both directions d↔9d−1 for each d>0 with d≡1 mod 9 and V(d)<c. Here V(d)=d on S and 9·196609d otherwise. Take H≥1769481M, since d≤V(d)<c and all these endpoints then fit. Test S and Residual4 by the actual finite definitions in [TriplingMersenneSupport.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingMersenneSupport.lean&raw=1) line 422 and [TriplingFullHorizonResidual.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingFullHorizonResidual.lean&raw=1) line 152.

The localized failure theorem supplies an actual separation and [the precise earlier-comparison hypothesis](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FTriplingRevisedRank.lean&raw=1) at c. This justifies those additional edges. Its last clause also permits rejecting a candidate c whenever it belongs to a proved StepOn family at **that same V**. In particular one may remove the paid 2828 subfamilies and the whole output progressions identified in the Sparse audit using their respective proofs. For a finite test choose a fixed finite list of decidable exclusions. Do not quantify over all possible proofs in the enumeration. Deleting an issuer from a source list alone never licenses such an exclusion.

The counterexample would still provide a surviving tuple for every H. Conversely, under Collatz, the same paths between 1 and m still give crossings. The extra options are conditional reductions. They do not establish that every tuple has a crossing.

## A version using two successful premises

**D81 and D82.** Add a new positive odd variable b, separate from the unit-six v and the six adjacent slots. It is the least missing middle of [S41](First-failure.md). Require m≤6b+1 and 173b≤4381m, with the sharper intervals in D82 on their respective branches. Put b and 3b in G and 6b+1 in F. Reject b outside the residual P052 classes. One can also reject m outside the residual P041 classes. These tests are finite.

In place of plain path reachability take the least set containing G and closed under all the original arrows and the following rule. For each positive odd a<b whose **two** vertices a and 3a both belong to the set, add 6a+1. Repeat until no vertex is added. Count a survivor when this set is disjoint from F. The old H≥32768M still accommodates these new endpoints. If using D76 as well, keep its larger height. The target is again zero survivors for arbitrarily large M and some finite H.

A genuine counterexample gives exactly these labels and earlier rules by the [shorter interval and table checks](local/middle-review.md). Induction on the closure steps shows that every added vertex succeeds. If Collatz holds, reversing the finite ordinary paths from m to 1 gives the same converse as before. This version is a paper implication conditional on the P052, P056 and optional P041 inputs. The S40 panel did not rate these extra restrictions.

## Source locations

* [PowerSixBand.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSixBand.lean&raw=1) lines 27–30
* [PowerTriplingBand.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTriplingBand.lean&raw=1) lines 26–37, 134
* [Row314UnitCore.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FRow314UnitCore.lean&raw=1) lines 135–176
* [PowerUnitPair.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerUnitPair.lean&raw=1) lines 53–68
* [PowerUnitEdge.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerUnitEdge.lean&raw=1) lines 152
* [PowerUnitSix.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerUnitSix.lean&raw=1) lines 1701–1757
* [PowerTritFirst.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTritFirst.lean&raw=1) lines 28–30, 52–67
* [PowerReverseFirst.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerReverseFirst.lean&raw=1) lines 27–29, 47–87
* [PowerSquareFirst.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSquareFirst.lean&raw=1) lines 36–45
* [PowerSquareWindow.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSquareWindow.lean&raw=1) lines 70–75
* [CatalanMiddle.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FCatalanMiddle.lean&raw=1) lines 31–37, 97–111
* [PowerAdjacentWalk.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentWalk.lean&raw=1) lines 23–45
* [PowerAdjacentRules.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentRules.lean&raw=1) lines 18–41, 95–116, 153–183
