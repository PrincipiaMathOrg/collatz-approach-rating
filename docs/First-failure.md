# What would close the first-failure route?

**D80–D85 · P041, P049, P052 and P056.** These are sufficient conditions obtained from Kolpakov’s papers and the Lean signs at a common first failure. The finite counts below are for specific tables. They do not estimate the chance of a counterexample.

## A single ordinary meeting would be enough at each remaining integer

Let f(x) indicate eventual arrival at 1 and let m be its hypothetical least positive failure. Use T(2k)=k and T(2k+1)=3k+2. Every positive y<m succeeds. By [PowerTriplingBand.at_first](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTriplingBand.lean&raw=1), lines 26–37 and 134, **m, 2m+1, 3m+1 and 3m+2 all fail**. An ordinary meeting between a smaller positive y and any of these four would contradict invariance.

The exact remaining target I used for S43 is

> For every m≥2 in either product described below, choose 0<y<m and h from {m, 2m+1, 3m+1, 3m+2} such that Tⁱ(y)=Tʲ(h) for some finite i,j≥0.

The clocks may depend on m. One can also rule out first failure by another method on any subset. Requiring such a meeting everywhere is a strong choice. If Collatz holds, y=1 and h=m work with a suitably chosen j, which illustrates the difficulty of the universal quantifier.

## What is left by the fixed tables?

[Ordinary descent, p. 1](https://principia-math.com/api/ws/files/fda830ff5c7d4cc6fdf817376f8887b6#page=1) supplies 8,474 affine contacts with h=m, with clocks through 23. [Common first omission, p. 1](https://principia-math.com/api/ws/files/4af12b39060755084b78775925ee12eb#page=1) includes them and uses all four choices, giving 20,453 table entries. An entry on m=a+bt verifies the comparison for y=c+dt using 0<c<a and 0<d≤b and both affine coefficients at the meeting. Each intermediate slope must be even until the specified clock. Each entry applies at every natural t.

The common period is N=2²³·3⁷=18,345,885,696. I checked the contacts and counted the union using the two coprime factors. Repeated contacts add no extra credit.

| Necessary residue of m | Addresses in that branch | Open after P049 | Open after fixed P041 | Further exclusions |
|---|---:|---:|---:|---:|
| 7 mod 24 | 764,411,904 | 56,339,296 | 56,339,296 | 0 |
| 91 mod 96 | 191,102,976 | 11,996,087 | 11,996,087 | 0 |
| 27 mod 96 | 191,102,976 | 19,188,249 | 19,105,896 | 82,353 |
| 15 mod 24 | 764,411,904 | 93,555,264 | 89,689,344 | 3,865,920 |
| All four combined | 1,911,029,760 | 181,078,896 | **177,130,623** | **3,948,273** |

The remaining classes outside these four branches number zero for both tables. The [exact residual set](First-failure.json) consists of 1,452 disjoint binary prefixes. Each prefix has an associated list of allowed ternary residues. There are just two distinct lists, and the second adds a single residue to the first. Thus the whole open set after the fixed table is the disjoint union of

* 156,315 binary residues modulo 2²³ crossed with the same 1,133 residues modulo 2187
* 25,728 of those binary residues crossed with the single extra residue 136 modulo 2187.

In the file, a triple [d,r,j] denotes m mod d=r and bit (m mod 2187) of masks[j] equal to 1, numbering the least significant bit 0. Expand each d to 2²³ if desired. The two products count 156315·1133+25728=177130623 classes, each with infinitely many members. For example, m=4839+5308416k has y=3823+4194304k and T⁵(y)=2m+1. It is already excluded by the second table.

The [P041 report](https://principia-math.com/api/ws/files/4af12b39060755084b78775925ee12eb#page=1) goes further using ten return rules and additional meetings from trit comparisons, on other periods. Its stated total density among all m is 15014432414042295306713 / 15160451091960013258752. I did not fold those additional results into the fixed-period count. One should use the individual sets with their overlap and exact hypotheses when invoking that stronger version. Even zero density of possible failures would still require an argument excluding every failure.

## How this restricts S41

Call a positive odd w a missing middle if f(w)=f(3w)=1 but f(6w+1)=0. Use its **least** occurrence. Then for odd a<w, simultaneous success at a and 3a gives success at 6a+1. [The independent certificate replay](local/middle-review.md) explains how P056 forces such a w and P052 removes odd residue classes. Together these arguments give sharper cases.

1. **m≡7 mod 12.** Set w=(m−1)/6. This is odd, w and 3w are smaller than m and 6w+1=m. No earlier w works since its last endpoint would be below m. This covers both of the first two rows in the table.
2. **m≡27 mod 96.** Set a=(3m−1)/16. Then a is odd, a and 3a are smaller than m and T³(m)=(9m+5)/8=6a+1. The least w therefore satisfies (m−1)/6≤w≤(3m−1)/16. We cannot simply set w=a.
3. **m≡15 mod 24.** Use (m−1)/6≤w≤4381m/173 by [P056](https://principia-math.com/api/ws/files/0134a192cce6224ff3173638d88502d4#page=1). This is the only branch requiring that larger bound. In all cases every positive x with 4381x<173w is below m and succeeds.

For the first branch, [P049](https://principia-math.com/api/ws/files/fda830ff5c7d4cc6fdf817376f8887b6#page=1) also supplies 10,261 charts directly in w. These leave 8,716,996 of 191,102,976 odd classes on the P052 grid. The global P049 table refines this to 68,335,383 of 1,528,823,808 odd classes, projecting to 8,549,625 classes on the coarser grid. **P052 adds zero further exclusions here.** Every survivor already lies in its open set. For the other two branches the least w can move, so the one-variable intersection does not apply.

The important coordinate convention is that the supplied [P052 mask](local/middle-mask.bin.gz) uses the binary index of k=(w−1)/2 but the **ternary residue of w**. A computation in k must read bit (2k+1) mod 729. An initial calculation missed this permutation and incorrectly suggested 2,225,938 additional removals. The corrected counts above supersede that calculation.

## Two orbits and a limit on the method

Every m remaining in these products is odd. Thus T(3m+1)=T(m) and T(2m+1)=3m+2. With arbitrary finite clocks it suffices to work with just **m and 2m+1**. Conversely, any meeting with one of the other two gives a meeting with one of these. The [independent second count](local/intersection-review.md) also found that the first two targets already give the entire fixed union.

**No uniform finite clock limit can finish these products by ordinary meetings with smaller inputs.** For any K≥23 take m≡−1 modulo 2^(K+1) and m≡1 modulo 3^(K+1). The [full argument](lean/s43.md) extends [P049, p. 2](https://principia-math.com/api/ws/files/fda830ff5c7d4cc6fdf817376f8887b6#page=2) to both target orbits. This obstruction applies even with all four choices. S30 also permits other inputs, directed comparisons and a purchase. The fixed P041 exclusions can be used at its actual anchor, independently of whether that anchor equals the least failure of the reach-one label.

## Reproduction

The [P049 intersection reader](intersection.py) and the [fixed contact reader](ports.py) pin the table hashes and check the equalities and counts with integers. With the two original ZIPs extracted from the PDFs and local/middle-mask.bin.gz available, run `python -B ports.py Ordinary-descent.zip Common-first-omission.zip` from the audit folder. This also writes [the table](First-failure.csv) and [the compressed representation](First-failure.json). The [P052 reader](local/middle_audit.py) has separate instructions and needs the underlying papers. No Lean comparator result is implied.
