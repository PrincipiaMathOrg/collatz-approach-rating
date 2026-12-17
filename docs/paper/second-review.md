# Second review of the paper criteria

This review covers H01–H50 and P-A01 through P-X17 in the original inventories. It checks the direction of implications, tests counterexamples and names missing hypotheses. It does not certify the cited Lean builds or reproduce every paper proof.

## Two blocked targets and a missing comparison

**H14 and H15 score 0 under the external Syracuse estimate.** The implication from a short residence time is sound. The requested upper bound fails even for ordinary transient paths. In [R1305.523](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-24-output.md#L523) and [R1305.600](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-24-output.md#L600), the graph accepts every odd path inside 1 < x < 3ʳ, including paths that will later hit 1. Its length index νᵣ deducts an initial r steps.

Apply [Inselmann, Theorem 1.10, p. 5](https://arxiv.org/pdf/2402.03276v3#page=5) with ε = 1/50. For each sufficiently large r, density one among odd starts supplies m in [2^(1.5r), 2^(1.5r+1)] whose odd iterates Uᵏm lie between (3/4)ᵏm^(1−ε) and (3/4)ᵏm^(1+ε) through log₂m / log₂(4/3) steps. That includes 3r. For all 0 ≤ k ≤ 3r,

> 0 < (1.47 − 3 log₂(4/3))r ≤ log₂(Uᵏm) ≤ 1.53r + 1.02 < r log₂3.

Thus νᵣ ≥ 2r eventually. The requested liminf below log₍₃⁄₂₎2 ≈ 1.70951 is impossible under the stated theorem. For H15, a nonzero product along this path gives Dᵣ θ^(2r) ≥ 1 by [R1305.753](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-24-output.md#L753), ruling out its distortion target as well. H16 uses the shortcut map T and deletes the basin that reaches the trivial cycle inside the box. This counterargument does not settle H16.

**H17 and S25 score 0 literally, 1.4 after repair.** In [R1379.656](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-69-output.md#L656), J(2) = T²(2) = 2. Even an unbounded number of jumps cannot lower 2. Restrict to n ≥ 3 and verify T(2) = 1 separately, as in [Eliahou, Fromentin and Simonetto, Definition 1.5](https://arxiv.org/pdf/2107.11160#page=3). Their [Conjecture 5.1](https://arxiv.org/pdf/2107.11160#page=15) proposes four jumps for n ≥ 2^500. The whole smaller interval still needs an ordinary proof of convergence or descent.

**H02 needs the original minimum.** In [R0052.58](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/agent-code/collatz-frontier/proof_skeletons.md#L58), TSC-03 may shift from the least bad seed N to a later strict-barrier seed y. A positive merging ancestor smaller than y is compatible with minimality if y > N. Indeed N itself merges with y. In TSC-04 require a merger below N or prove that the particular normalization preserves the relevant minimality. The cycle arm remains independent.

## Scope checks and stricter readings

* H03 needs the endpoint and normalization cases outside the first-crossing test, together with the full escape premise. H05 needs only κ ≠ 0 where κ = 0 characterizes integrality. A proof of κ > 0 would suffice.
* In H12 choose some fixed η,c,C > 0 and restrict both the sum and product to n > 1. In H21 the upper bound on 2j−Aⱼ already suffices infinitely often for each fixed n by [R1422.243](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/round-88-output.md#L243). H23 and H36 require a certified B > 1. With B = 1 even the orbit at 1 misses the strict test.
* For H35 and H36, n = 2^(3K+1)−5 shadows the negative cycle with valuation word (1,2)^K. The first 2K odd states alternate between 3 and 1 mod 8, so p₁+2p₅ = 1/2, below log₂(3/2). This defeats a uniform early bias bound. The limsup along each fixed orbit remains open. See [R1271.3467](https://github.com/PrincipiaMathOrg/collatz/blob/510467f1350a1c5076a11d21118dc9fefcee12b7/campaign/rounds/RESULTS.md#L3467).
* H38 at m = 5 forces π(5) ≥ π(3) + π(10). Every positive nonincreasing ansatz fails, including inverse powers. Along a nontrivial cycle the strict increase comes from the additional doubling predecessor at the image of an odd step. Retain the sum of incoming masses.
* P-D13 needs an explicit cutoff convention. If “above N” means strictly greater, use N = n₀−1 for a least failure n₀. The comparison gives n₀^(c−A) ≤ K 2^A (n₀/(n₀−1))^c / κ for an asymptotic lower proportion κ y^(−A). To absorb the last factor into 2, include n₀ < 1/(1−2^(−1/c)) in the checked base. The inclusive convention allows N = n₀. In either case c > A and effective constants are essential. See [n-d0388c7c2b](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-d0388c7c2b).
* P-A12 and P-A13 need independent populations and the future-minimum guard. With m = 5 and e = 3, the inputs 13 and 53 both map to 5 under U, yet T²(5) = 4. This explains the false signal without the guard. The guarded inequality Mⱼ² ≤ Bⱼ ≤ 2·2ʲMⱼ has the correct direction. See [n-a3364890cb](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-a3364890cb).
* P-C02 uses the upper ceiling λ* < 0.2540387945 under escape and the cycle limit −1/2. A limsup at least 0.2540387945 would suffice on that review. Reaching 0.255 infinitely often is stronger. Decay of the raw energy alone allows the cycle case. See [n-d64528825e](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-d64528825e).
* P-R05, P-R07 and P-R11 require the exact earlier certificates and the caller’s own prefix. The 18,378 source occurrences in the reduced census do not furnish a tally of paid requests.

## What a single class would have to prove

**P-H09 and S21.** The checked relation in [n-32b95a5f69](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-32b95a5f69) sends j+2 to j with s replaced by 3s only for j ≥ 85. A recurrence proof needs both 85 and 86, the earlier cases and the isolated point unless covered independently. The proposed 14…84 list in [n-bde72100d2](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-bde72100d2) leaves this recurrence incomplete. The raw perturbations for B = 7570 + 9·2ʲs and 9B−1 have coefficients 9 and 81. The coefficients 27 and 243 refer to the substituted cofactor 3s. As an independent alternative, for j = 14 and s = 2t+1, direct integer iteration gives T¹⁵B = 59049t+31043 and T¹⁵(9B−1) = 177147t+93122. The distinct odd slopes mean **one fixed unconditional direction for actual ReachesOne on this single tail** suffices by P-D05, [n-c607d444ff](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-c607d444ff). Thus the whole proposed list as unconditional Q statements would be more than sufficient via P-D05. This alternative does not follow from a local induction step under Below.

**S29, request 2828, 1.8/4.** For B = 378082666+339738624u, exact iteration gives A = T²²B = 15968380+3^15 u and C = T²²(9B−1) = 1293438203+3^19 u = 81A−577. On u = r+3^10 t for any one fixed 0 ≤ r < 59049, the normalized slopes are 3^25 and 3^29. Either fixed one-way implication f(A) ⇒ f(C) or f(C) ⇒ f(A) on the entire tail suffices by the same P-D05. The original Sparse buyer, including P223.1, assumes Below at the caller. It gives no such unconditional tail.

For any proposed bound L on direct meeting clocks, choose arbitrarily large t making 2^L divide A. Such t exist because 3^25 is odd. On these inputs TⁱA has slope 3^25/2ⁱ for i ≤ L. Each fixed parity word of length j ≤ L gives TʲC slope 3^(29+o)/2ʲ with o ≥ 0. These slopes cannot agree. Finitely many clocks and parity words yield only finitely many accidental equalities. This rules out bounded menus of direct meetings while allowing unbounded clocks or a different argument.

## Best three outside the original sixteen

| Rank | Target | Score | Why it merits attention and what is missing |
|---|---|---:|---|
| 1 | S17 / P-L11, [n-93110b1559](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-93110b1559) | 2.5 | Both signs occur at one least failed unit, u < 102n and v < 15n. One may choose the direction at each n. The bounded meeting links the two failures only. The missing contradiction must use at least one successful endpoint or minimality. |
| 2 | P-X01, [n-af881c722d](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-af881c722d) | 2.25 | On a single fixed left ray require pₖ(d,9d−1) < 8d. The 27v family already uses three cheaper calls. The direct edge gives equality at best. Calls on the other rays need separate payment. |
| 3 | S22 / L270, [middle clocks](../../../catalan-middle-clocks.md) | 2.2 | Actual successful paths allow descent on the sum of two arrival times, including helpers of greater size. The signed centre −19/27 obstructs the proposed fixed affine savings. A proof needs information from the positive paths and strict decrease of the chosen rank. |

Across the two shared slates, S17 displaces S06. My leading three become S02 (2.7), S17 (2.5) and S01 (2.4). The scores are judgments of current methods. They carry no probability interpretation.

