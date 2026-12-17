# What the last four papers add

**17 December, through 04:40 UTC.** The four new papers are two submissions followed by revisions. Alexander Kolpakov credits earlier work by other contributors in the revisions. An [independent check of the Lean changes](lean/final-review.md) and [a review of the new notes](paper/final-review.md) accompany the final collection. The [04:00 dashboard](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=a45e7d92be704e29acd89f7aeaf6054c) still has 21 of 40 original families covered and reports 178 of 423 exact runs closed. Several other subdivisions have different denominators.

## One cofactor for 924 heads

[Revised report P829, p. 2](https://principia-math.com/api/ws/files/b791d8b2f90a026979042c67e7b598a4#page=2) gives one enormous residue r modulo 2^1650. Each nonconstant board or signed row takes u=a+sk, b=82+576u. On the same k=r+2^1650 t, all 924 starts b and 9b−1 arrive at one affine function A+3^844 t after the respective prescribed shortcut clocks. The [independent review](local/roster-review.md) checks the exact coefficients, the 311 construction stages and the separate constant point. The [original version](https://principia-math.com/api/ws/files/828a7506858f86fb2b47f36227fa618a#page=1) predates the correction on earlier results.

I also normalized each of the original 462 nonconstant pairs **before restricting k**. Of these, 442 have different slopes and the other 20 have different constants at equal slopes. Thus every one is eligible for the unguarded affine criterion on any one odd-modulus subprogression. Two are already adjacent.

| Row | Buyer b | Shortcuts | Tʰ(b) | Tʰ(9b−1) |
|---|---|---:|---|---|
| B09 | 241426+294912k | 15 | 48341+59049k | 48340+59049k |
| B22 | 506752786+2415919104k | 28 | 1003256+4782969k | 1003255+4782969k |

For a single row in [the table](Original-roster.csv), prove one direction between the two actual reach-one labels on all sufficiently large k. This would imply the conjecture by [AffineCriterion.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1), lines 45 and 177. See D104, D106, D107 and P-W02 for alternative B09 pairs. The common cofactor of P829 makes the normalized forms identical. It cannot supply this distinct-pair implication.

The price estimates are separate. P829 gives a comparison bank of size 2^78 n and a global price cap 2^2121 c. The older [Row314SharperInterval](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FRow314SharperInterval.lean&raw=1), lines 42–44 and 89–113, permits the stronger endpoint test using A·196609≤2^2131. In particular two independent positive endpoints x,y affordable at that price suffice. D100 states the exact test and retains the remaining interface. A list of protected comparisons still has to be matched to the scope of its induction theorem.

## One progression inside each seven-trit prefix

The [revised P827, p. 1](https://principia-math.com/api/ws/files/2836b5bce3f51814bd571e89c5f8001e#page=1) contains two exact lists. [P828](https://principia-math.com/api/ws/files/7f0d18c8c0b8108ed39ee713d6db6a5e#page=1) is the earlier text. In a row b=a+3^e t a donor c is given affinely in t. The two identities are Tʰ(c)=b and Tʰ(9c−1)=9b−1. The original price W(c) is at most KFc, with K the published cap plus 1, F the named fee. Both the constant and slope of KFc are strictly below those of b. Thus W(c)<b≤W(b). Under the original Below premise, the donor comparison is available and both paths transport it.

| Table | Progressions | Exponent e | Clock h | Named wallet theorems |
|---|---:|---:|---:|---:|
| GRANTS | 156 | 616 through 757 | 636 through 792 | 138 |
| ALL-HEADERS | 243 | 616 through 625 | 636 through 650 | 1 |

Exactly one record coincides, leaving **398 disjoint progressions**. Each of the 243 residues b≡1 mod 9 in the modulus 2187 has one of the second table’s progressions. A depth-seven prefix contains many much finer residues. These purchases say nothing by themselves about all the others.

[My reader](trits.py) pinned the archive, checked its release manifest, verified every used source hash and named equation, and recomputed the affine trajectories and both price inequalities. Its [table](Original-trits.csv) records the exact progression data. The reader did not run the archive’s scripts. These results use the published price lemmas as inputs. Their induction hypothesis concerns W, so they cannot simply be credited to the Sparse rank V.

## From a number of gaps to a theorem

For the [counting argument in P827, p. 2](https://principia-math.com/api/ws/files/2836b5bce3f51814bd571e89c5f8001e#page=2), connect positive integers by shortcut steps in either direction. Let C(X) count the resulting components with a representative at most X. Let F_s count genuine failures of the original Sparse callback in a price prefix. To count a buyer, some invariant label must respect the actual strictly cheaper comparisons and disagree at this buyer. A different label may witness each failure. Define F_o using admissible original guarded buyers and their W prices.

The paper contracts the components joined by all earlier purchases. A new edge between distinct blocks would be witnessed by the indicator of one block. [OriginalSparseComponentSeparation](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOriginalSparseComponentSeparation.lean&raw=1) lines 25–43 justifies using the entire Below premise. Counting such mergers with the actual price and interval inputs gives

* C(X)−1≤F_s(196609X−1) and C(X)−1≤F_o(2^2131 X−1)
* F_s(R) and F_o(R) are each at most C(4R−1)−1.

In particular **F_s(196609X−1)<1 for arbitrarily large X** would give one component and imply Collatz. So would the analogous bound on F_o. On the other hand, with α=log₃2 and θ=−α log₂α−(1−α) log₂(1−α), the reported upper order at R=2^h is 2^(θh)/(1+h)^(3/2). This implies convergence of the reported boundary moments. A single genuine failure would satisfy every one of those convergence tests. That is why the panel ranked S44 low. D98 and D99 identify the additional growth mechanism that could turn this upper estimate into a contradiction.

## A signed identity at one complex point

The embedded note `prior/SPARSE-COMPONENT-COUNT.md` in [P827](https://principia-math.com/api/ws/files/2836b5bce3f51814bd571e89c5f8001e) gives an analytic criterion for every invariant Boolean label. Here is the narrower D93 version I derived using [constant_iff_band_labels](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOriginalSparseComponentSeparation.lean&raw=1), line 143.

Take f to be the true reach-one indicator. Sum only over positive Sparse b satisfying ResidualBand. Define

> D(z) = Σ (f(b)−f(9b−1)) exp(2πizb/144), &nbsp; z₀ = (−1+i√3)/2.

The [address theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingSparsePivotWallet.lean&raw=1) lines 16–22 gives b=10+144j. Therefore D(z₀+1)=exp(2πi·5/72)D(z₀). Now the single unproved identity

> D(z₀+1) = (z₀+1)² D(z₀)

would force D(z₀)=0, because (z₀+1)²=exp(2πi/3). A nonzero first coefficient at b has magnitude 1. At z₀ its term has magnitude ρ^(b/144), where ρ=exp(−π√3)<1/4. All later terms together have magnitude at most ρ/(1−ρ) times that, strictly less than a third. Thus zero implies agreement at **every** retained b. The band theorem makes f constant and f(1)=1. This reduction leaves the identity itself open. A first discrepancy may occur too late for any fixed numerical precision to detect.

A still narrower support in D105 retains only band buyers in Residual4 and omits established payments at V. At the **first** Sparse discrepancy for this same f, every earlier Sparse label agrees. This gives Below, so the first discrepancy cannot be on a paid progression. The argument does not erase later discrepancies from a fixed label whose earlier comparisons failed.

### A finite sequence with the same consequence

For each N and j<N use b=10+144j. Let c_j(N) be zero off the band of D93 and otherwise the difference of the two indicators for reaching 1 within N shortcuts. The finite test D95 asks for

> liminf as N→∞ of 3^(−N) · abs(Σ_{j<N} 3^(N−1−j)c_j(N)) = 0.

For each fixed j both bits eventually stabilize, including when they stay zero forever. After the first J digits the remaining contribution has magnitude at most 1/(2·3^J) uniformly in N. The limiting signed sum therefore exists. Its first nonzero digit outweighs the tail. A zero liminf forces every limiting digit to vanish. This gives the same band implication. The estimate concerns unbounded N, so no fixed computation of the finite sums suffices.

### Other analytic inputs

D91 instead asks for genuine modularity of the full signed series, padded by zeros off Sparse. The [Sturm bound formula](https://www.lmfdb.org/knowledge/show/cmf.sturm_bound) gives index 144·(1+1/2)·(1+1/3)=288 and weight-two cutoff 48. Only b=10 is possible up to that degree, and T¹⁶(89)=10 eliminates it. Actual modularity is unproved. Separate continuation tests in D97 use the [Pólya–Carlson theorem](https://pure.mpg.de/pubman/item/item_3362941_5/component/file_3400691/MPIM-Preprint_2021-40.pdf#page=10). They give finiteness with the stated hypotheses. A proof for the resulting determining prefix is still needed to get one component.
