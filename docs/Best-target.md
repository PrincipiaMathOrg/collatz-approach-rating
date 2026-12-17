# A first failure with two earlier premises

**S46 · D108–D110 · A sufficient condition on paper.** The reviewers rated this the most promising target in the shortlist, with scores of 2.75, 2.60 and 2.85 out of 4. It combines the choices in the Lean crossing theorem with the smaller missing-middle test in Kolpakov’s PDFs. All three checked the implication. The universal construction below remains open.

**What I would try first.** Work on the branch m≡15 mod 24. Seek an exact family where an earlier call from both r and 3r reaches a forced failure, while the old single-premise paths are insufficient at the chosen cutoffs. On m≡7 mod 12 the additional call yields nothing. A proof still has to handle that branch.

## The target

For each case in [PowerInterior.joint_iff](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerInteriorBoundary.lean&raw=1), lines 65–67, retain the full configuration A=(d,b,a,y,x,z,h,v,k,l,j,t,m) and its exact hypotheses Demand, Site, Limit, Anchor, Balance and Residual. The symbol w below is a new variable, separate from v. Use the [original input and output sets](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentBoundary.lean&raw=1), lines 22–30.

| Available inputs I | Target outputs O |
|---|---|
| All positive numbers below m | m |
| 9x and 27z | 27x and 9z |
| 2m−1, 3m−1, 3m, 3m+3 | 2m+1, 3m+1, 3m+2 |
| Six adjacent sources at their specified indices | Six adjacent destinations at those indices |

Only consider x≤203m, z≤769m, with m in the two products of D84. Discard a configuration if Tⁱ(u)=Tʲ(N) for some u in I and N in O with 0≤i,j≤23. Here T halves even inputs and sends odd n to (3n+1)/2. The [two products](First-failure.md) are an efficient necessary test from fixed affine meetings. They need not capture every individual meeting by step 23.

Take **each** positive odd w in the [P052 residual set](local/middle-review.md) satisfying m≤6w+1 and the following upper conditions. At least one of the three cases applies to every retained m.

| Residue of m | w to consider | Effect of the extra rule |
|---|---|---|
| 7 mod 12 | w=(m−1)/6 | Both seeds already belong to I and 6w+1=m. Every earlier conclusion is below m. |
| 27 mod 96 | 16w≤3m−1 | All w,3w and both arguments of each earlier rule are below m. The conclusions 6r+1 can be added immediately. |
| 15 mod 24 | 173w≤4381m | The seeds and the calls can lie above m. Both arguments of every earlier call must be justified. |

> **Prove for every retained A and w that either Buy holds or a finite derivation starting from I together with w and 3w reaches an element of O or the single number 6w+1.**

[Buy](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTwinBoundary.lean&raw=1), lines 31–45, preserves the original alternatives of a crossing, a patch or the specified label at j. All its parameters and the label used there stay fixed. A derivation may use exactly the following moves.

1. Travel along ordinary shortcuts in either direction.
2. Move between c and 9c−1 in either direction only for [Funded d b c](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerDirectedPrice.lean&raw=1), lines 20–21. This requires Valid c and either PowerTradedRank.rank c < PowerTradedRank.rank d or PowerDoorOrder.rank c < PowerDoorOrder.rank b.
3. For odd positive q, use 9q→27q only if q<x and 27q→9q only if q<z. For each of the six slots s use its source-to-destination rule only in its assigned zone and only at an index p<t(s). Use the [source and destination definitions](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentRules.lean&raw=1) and the [strict walk](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentRoom.lean&raw=1), lines 27–29 and 67–99.
4. For **odd 0<r<w** add 6r+1 if **both r and 3r** have already been derived. Using the rule at w would assume precisely the missing step.

The first three moves come from the original walk. The fourth is an auxiliary rule for this paper argument. Paths and clocks may vary with the inputs. A pair that leads only from one output to another does not by itself settle the test.

## Why the statement implies Collatz

To obtain the right side of PowerInterior.joint_iff, fix a configuration satisfying all six hypotheses. Assume that Buy and the original Bridge both fail. Define one predicate on positive n by

> P(n) holds if some u in I has a Walk from u to n, using only moves 1–3.

The set I contains 1 since [Anchor.price.high](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentAnchor.lean&raw=1) gives m≥7. Each Walk predicate with fixed seed is Strict by PowerAdjacentRoom.certify. Their nonempty union is Strict because every move so far has a single premise. Equivalences are two such moves. Every input labels itself. Every output lacks a label by the absence of Bridge. In particular m is the first positive failure of **this P**. No identification with the first failing start of the actual reach-one function was made.

A meeting from any input to any output contradicts shortcut invariance. Thus the P041 products, based on the [20,453 fixed entries](https://principia-math.com/api/ws/files/4af12b39060755084b78775925ee12eb#page=1), and the extra short-meeting filter are justified. If x>203m or z>769m, [PowerInterior.cheap](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerInteriorBoundary.lean&raw=1), lines 30–37, applied at i=m would give P(m). Balance already gives 9 min(x,z)≤40m.

Now [P056](https://principia-math.com/api/ws/files/0134a192cce6224ff3173638d88502d4#page=1) supplies an odd positive witness with P(w), P(3w) and failure at 6w+1. Take the least among **all** such witnesses before applying [P052](https://principia-math.com/api/ws/files/8ab230d9bad01ec96b8caad6756ec96d#page=1). Both certificate arguments work for a single normalized shortcut-invariant predicate. The [branch argument](First-failure.md) and [independent certificate replay](local/middle-review.md) put this w in the required set. The small-leaf rule follows from 4381r<173w, which implies r<m.

By minimality the fourth move preserves this P. It is essential to choose the witness first. Arbitrary unions of predicates satisfying a two-premise rule need not satisfy that rule. Induction on the derivation now gives P at every derived vertex. Every element of O and the extra target 6w+1 fail P. The proposed theorem would contradict this, proving Buy or Bridge for every required configuration. The cited Lean reduction then gives both open steps.

## A quantitative form

**D109.** For a fixed retained A without Buy, let H include all inputs, outputs and the values w,3w,6w+1 for all allowed w. For each w form the least subset of 1 through H containing the seeds and closed under moves 1–4 whenever every vertex in that move is present in the range. Let E_A(H) count the choices of w for which this closure avoids all targets. It would suffice to show

> For each such A there exists a finite H with E_A(H)<1.

The count is a nonnegative integer. There are finitely many candidate w at a fixed m, so the maximum vertex over one finite derivation per w gives a single H. If there are no candidates the count is already zero. The converse is immediate by finite forward propagation. This formulation is a finite closure at given data. The outer hypotheses, including existence of paths and the conditions on the rank, can themselves be unbounded.

## Simplifying the interior test

The precise arithmetic test in Residual can also be shortened. At the given x,z,m, every positive u that is cheap by one of 203u<x, 769u<z, 40u<9 min(x,z) is already below m. Thus the [Within predicate](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerInteriorBoundary.lean&raw=1), lines 23–28, holds exactly when C·m≥N. Testing u=m gives necessity. For sufficiency, C·u<N≤C·m forces u<m.

For any positive output N it therefore suffices to exclude **Pattern(⌈N/m⌉,N)**. This is equivalent to the full Residual test there. Indeed, the [Pattern witness](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerInteriorReturn.lean&raw=1), lines 18–39, uses C only through positivity and an upper budget on a positive multiple of C. A witness at a larger C works at this smallest positive one. Simplifying the price quantifier does not prove that a pattern always exists.

## Extra endpoints if the original witness is kept

**D110, beyond the panel score.** One can further allow a as a seed and y as a target. To justify this version use the construction in [PowerAdjacentBoundary.at_active](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentBoundary.lean&raw=1), lines 62–78. If the conjecture fails, [PowerPhaseBoundary.open_steps_iff and exact_demand](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPhaseBoundary.lean&raw=1) produce an active d. The construction gives a configuration with no Buy or Bridge and explicitly obtains **no Walk from a to y**. Absence of Bridge gives Residual by the same argument as PowerInterior.joint_iff. Use P(n)=Walk(a,n) at this configuration. Anchor.input, Anchor.output and Site.legs make all inputs true and all outputs false for this P. It contains a and excludes y. The previous argument applies again. Simply reading the shorter conclusion of at_active would lose the extra separation witness.

This is a deduction from the recorded proof and the cited certificates. I have not proved the universal derivation claim or established a new family of payments with it.
