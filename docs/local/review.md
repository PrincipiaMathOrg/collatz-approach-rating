# Independent assessment of remaining Collatz criteria

The [first](ratings.csv) and [second](ratings2.csv) comparison sheets use a 0–4 ordinal scale for prospects of proving the outstanding universal premise, conditional on the reduction. The scores are judgments about existing methods. There is no statistical model behind them.

My combined top three among S01–S28 are S02 at 2.45, S17 at 2.30 and S03 at 2.20. S17 displaces S01. The extra leverage in S17 comes from the common least unit, the choice between two different implications, and a physical meeting with both clocks at most 64. The meeting links the two failed targets. A proof still needs to connect one of them to a successful input or contradict the shared guards.

## Request 2828 and S29

I rate S29 at 1.85. For the stated B=378082666+339738624u, the affine recurrence through 22 shortcuts gives

    T²²(B)      =   15968380 +   14348907u
    T²²(9B−1)   = 1293438203 + 1162261467u.

The affine update is forced as long as the slope is even. Each step halves the slope at an even intercept and multiplies it by 3/2 at an odd intercept. Both final slopes are odd, respectively 3¹⁵ and 3¹⁹. Substitution u=r+59049t at any one fixed residue r therefore gives the distinct normalized slopes 3²⁵ and 3²⁹. On the [directed affine criterion](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-e3606f461d), either fixed implication for the genuine reach-one label along that one tail would prove Collatz. The physical target can be stated without any assumptions about cheaper buyers.

That is a stronger task than paying classes with access to the earlier comparisons at a particular rank. A guarded argument supplies a conditional implication at its caller. One cannot remove the antecedent and use the affine theorem. Even completing all guarded residues in this one request would require the rest of the compatible rank argument. A direction freely chosen for each individual t would have no force. Both slopes share the same prime-to-six part, so a vanishing raw proportion of exceptions also misses the quantitative burden.

## Three alternatives outside the comparison slates

1. **L193, 2.35.** [PowerAdjacentRoom](../../../results/tripling-budget/h1-two-returns.md#L2131) allows a single valid directed path from any listed successful endpoint to any listed failed endpoint in the same strict rectangle, or a purchase. It offers many more possible endpoints than one fixed direction at a single pair. The burden is to produce a finite path for every genuinely guarded instance, without spending a forbidden boundary call. This is a close development of S02 with additional simultaneous allowances.
2. **L360, 2.25.** [CatalanMiddle](../../../catalan-middle-clocks.md#L52) reduces the first failure m to a least n≤102m at which P(54n+40) holds and P(54n+39) fails. The two good arms coincide after five shortcuts at a single value. This removes the need to reason about two unrelated successful tails in this version of the problem. The signed centre −19/27 obstructs the simplest finite menu of fixed time savings, so a uniform argument must use more of the actual paths.
3. **L051, 1.90.** The [real potential criterion](../../../discounted-theta-slack.md#L122) is a concrete way to look for a new proof independent of the current rank. It allows a controlled negative drift and residue-dependent one-sided errors. The size-only trial fails already at a small residue. Any new potential must supply the global lower bound without defining itself from unknown hitting times.

## Checks on three historical statements

**H17 needs a base correction.** The original [round 69 formulation](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-69-output.md#L650-L686) lets n=2 into the jump test. Its [shortcut rule](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-69-output.md#L21-L28) gives J(2)=T²(2)=2, so no number of such jumps achieves a strict decrease. Check 1 and 2 directly. Require the jump inequality only for n≥3 or beyond a larger verified interval. For each such n it would suffice to have some finite j(n) with J^{j(n)}(n)<n by strong induction. A uniform bound is a stronger quantitative hypothesis. The S25 rating uses the corrected version. The literal historical premise scores zero.

**H36 is sound with continued odd trajectories.** In [the mod-8 calculation](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/RESULTS.md#L3469-L3478), the mean valuation through k odd departures is at least 1+p₁+2p₅. A trajectory avoiding the proved interval below B has all x_i≥B. Telescoping gives

    A_k/k ≤ log₂(3+1/B) + log₂(x₀/B)/k.

The claimed strict limsup for each individual start contradicts this, including periodic failures. The frequencies use the first k odd inputs of the odd map. If frequencies are defined only before a first hit, phrase the test on an orbit assumed never to visit 1. No common subsequence across starts is necessary. Long finite prefixes shadowing a signed cycle explain why finite equidistribution checks cannot prove the needed asymptotic bias.

**H38 is sound on n>2.** In the [killed transfer argument](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-67-output.md#L730-L836), nonnegative incoming mass bounded by π(m) makes π nondecreasing along each surviving edge. Any nonrepeating infinite orbit would contribute infinitely many distinct terms at least as large as its positive initial π. A nontrivial cycle contains an odd input n with image m. Its distinct positive predecessor 2m adds positive mass and forces π(m)>π(n), contradicting cyclic monotonicity. The sum over incoming edges and strict positivity everywhere are both necessary for this argument. Constructing π from future occupation times would require an independent summability estimate.
