# Three further tests of what would suffice

Here f(v) means the orbit of the positive integer v reaches 1. Use the shortcut T(2a)=a and T(2a+1)=3a+2. If two trajectories meet, even at different times, their f values agree. The integer replays below support reductions to open statements. They do not establish those statements.

## S49 · Eight odd steps on the successful side

[The first successful link note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-8d53e21f90) gives M04. Start at a hypothetical least failure n. Any such n is 3 mod 4. Even n drops at once and T²(4t+1)=3t+1<4t+1 when t>0.

The [primary paths](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-d457a684da) partition n≡3 mod 4. In each row put n=x+wt for t≥0, w a power of two. A link is an affine form v=a+bt. The previous label meets 27v−1 under ordinary iteration. Use n itself as the initial label. The last v meets a smaller positive start. Take the **first** v with f(v) true. Then f(27v−1) is false. An empty replacement path would give an immediate descent.

> **S49.** For the permitted first successful links on these paths, prove f(v) ⇒ f(27v−1) under the following restrictions. Require 0<v<4096n, v≡1 mod 6, e=ν₂(b)≤22, at least four odd inputs in steps 0 through e−1 and at least four in steps e through e+17. Require Tʲv>2 for 0≤j≤e+18.

This would contradict the first successful link. The restrictions do require proof. The [independent replay](first_link.py) uses [the recorded affine rows](First-link-data.json). It checked 91 primary paths, 290 replacements and 1,105 link occurrences including 358 primary ones. Each preceding connection, endpoint descent and initial four-odd requirement was checked for all t by affine arithmetic.

There are 988 binary words of length 18 with fewer than four ones. For each primary occurrence the remaining slope after e steps is odd. Each weak parity word therefore selects one t class modulo 2¹⁸. For every one of 358·988=353,704 cases, the replay finds one of two outcomes.

* **349,008 substitutions.** The same n has an alternative path with the required four extra odd inputs at every possible link. Select the first successful v again on this path.
* **4,696 earlier drops.** One of the preceding labels would meet a smaller positive start, contrary to that label being false. Using a later label here would be invalid.

The no-small-state check uses all preimages of {1,2} after 18 steps, since T permutes these two states. It yields 129 exceptional n, all reaching 1 within 245 steps. See the [path table](First-link-rows.csv), [per-link counts](First-link-summary.csv) and [small starts](First-link-small.csv). Path labels such as `P008` in these three files are local path numbers, independent of the PDF register. Summing the rows checks certificates. The central direction at the remaining links is still open.

## S47 · One prescribed pair at each candidate

The [odd-neighbor comparison](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-c450b99a16) M01 can be restricted further using the [fixed P041 products](First-failure.md). A least failure m must be in those products and satisfy m≡3 or 7 mod 12. Both m and 2m+1 would fail by [PowerTriplingBand.at_first](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTriplingBand.lean&raw=1).

> **S47 · M02.** For every m≥2 in either surviving product, without assuming that it is a least failure, find its row below and prove f(8w−3) ⇒ f(8w−1) for that particular w.

| m for t≥0 | w | Smaller positive start | Residual addresses |
|---|---|---|---:|
| 12t+3 | 3t+1 | 9t+2 | 108,795,240 |
| 24t+7 | 3t+1 | 24t+5 | 56,339,296 |
| 192t+91 | 27t+13 | 144t+67 | 9,507,372 |
| 1536t+763 | 243t+121 | 1296t+643 | 1,800,440 |
| 9216t+3067 | 98304t+32731 | 8192t+2727 | 370,125 |
| 9216t+6139 | 196608t+131002 | 5832t+3886 | 318,150 |

The [complete table](Odd-neighbor.csv) gives exact clocks and six further rows already excluded by descent. In every displayed row w≡1 mod 3. The smaller start meets 8w−3. The failure meets 8w−1, using 2m+1 in the first row and m in all others. For example, in the first row 2m+1=8w−1 and T³(8w−3)=3w−1=9t+2. In general T³(8w−1)=27w−1. The proposed implication thus contradicts the forced signs.

The [replay](neighbor.py) checks disjoint coverage modulo 9216, computes both sides of every identity as affine forms, and intersects with the [P041 mask](First-failure.json). It accounts for 177,130,623 addresses modulo 2²³·3⁷. Only the last two rows, totaling 688,275 addresses, use 3w≤64m+110 in place of 4w≤m+1. Each retained address still represents infinitely many m.

## S48 · A smaller odd trajectory with different gaps

The [gap transfer note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-edd92bc87e) gives constructions on two restricted families of gap sequences. Here is the general condition M03 and two weaker sufficient conditions inferred from it.

Write x₀=m for the least positive odd failure and use consecutive odd terms 2^{eᵢ}xᵢ₊₁=3xᵢ+1. Every xᵢ≥m. The desired construction is an integer c>0, integers qᵢ and natural numbers dᵢ=o(i) satisfying

* 2^{eᵢ}qᵢ₊₁=3qᵢ+2^{dᵢ}−c,
* gᵢ=eᵢ+dᵢ₊₁−dᵢ≥1,
* 0<cm+q₀<2^{d₀}m.

Set uᵢ=(cxᵢ+qᵢ)/2^{dᵢ}. Substitution gives 2^{gᵢ}uᵢ₊₁=3uᵢ+1. All uᵢ are positive by forward induction. If one is a nonintegral dyadic with denominator 2ᵈ in lowest terms, the next denominator exponent is d+gᵢ since 3 times an odd numerator plus 2ᵈ is odd. It would increase at least one bit per step forever, exceeding dᵢ along the tail. Thus every uᵢ is integral. The next equation forces it to be odd. In particular the gᵢ are its exact odd gaps.

Now 0<u₀<m forces the smaller odd trajectory to reach 1, so its gaps are eventually 2. In contrast,

> Σ_{i<N} eᵢ = log₂(m/x_N) + Σ_{i<N} log₂(3+1/xᵢ) ≤ N log₂(3+1/m).

The mean of the gᵢ differs by (d_N−d₀)/N, which tends to zero. Since m>1, log₂(3+1/m)<2. This gives the contradiction.

### M11 · An infinite subsequence suffices

It is enough that liminf dᵢ/i < 2−log₂(3+1/m). The right side is below 1, so the denominator-growth contradiction still works along a subsequence. Along a subsequence the mean of the gᵢ is then bounded away from 2 on the low side. This already rules out arrival at 1.

### M10 · Unbounded deficits on finite prefixes suffice

For the same fixed m, allow the parameters of the construction to change with N. Keep the recurrence and positive gaps for 0≤i<N, the initial strict decrease and terminal divisibility 2^{d_N} ∣ cx_N+q_N. Ask that

> 2N−Σ_{i<N}eᵢ−d_N+d₀ be unbounded above.

The last u_N is integral. Going backwards, 3uᵢ=2^{gᵢ}uᵢ₊₁−1 is integral and uᵢ is dyadic, so uᵢ is integral. Positivity holds forwards. Each uᵢ before u_N is odd, so all but possibly the last gap are exact. Only finitely many positive odd starts are below m. All succeed, hence beyond a common time every such exact odd orbit stays at 1 with gaps 2. For long enough prefixes the last gap is at least 1 and at most 2, losing at most one from 2. For shorter prefixes the deficit is bounded by their length since each gap is positive. Thus the displayed deficit is bounded, giving the contradiction.

These two weakenings concern nonarrival. They do not assert preservation of escape versus periodicity. No construction satisfying any of these conditions for every candidate trajectory is known from this review.

## A different quantitative question

S50 asks for a small vertex cover of a graph of paired first landings. See the [graph construction and proof of sufficiency](Paired-landings.md) for the exact scale, a necessary choice of record length and two alternative estimates.
