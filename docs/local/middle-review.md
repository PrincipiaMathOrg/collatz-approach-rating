# Independent check of Kolpakov’s shorter missing-middle certificates

**Result.** The 525 progressions in [P056, page 1](https://principia-math.com/api/ws/files/0134a192cce6224ff3173638d88502d4#page=1) support the exact bound **173v ≤ 4381m**. The cumulative exclusions through [P052, page 1](https://principia-math.com/api/ws/files/8ab230d9bad01ec96b8caad6756ec96d#page=1) leave **34,823,243 of 191,102,976 odd residue classes** for the least witness. The universal statement on their positive lifts remains open.

## What the bound says

Let T be the shortcut map, halving even n and sending odd n to (3n+1)/2. Fix one label P on positive integers with P(1) and P(n) ↔ P(T(n)) for every n>0. Suppose m is its first positive failure. A missing middle means an odd v>0 with P(v), P(3v) and failure at 6v+1. The certificate forces one with

```
m ≤ 6v+1,       v ≤ (4381/173)m = 25.323699… m.
```

For the contradiction, assume every eligible odd w with 173w≤4381m satisfies the implication from P(w) and P(3w) to P(6w+1). A proof tree for m uses four ordinary moves, halving, doubling, the odd shortcut and the inverse odd shortcut (2n−1)/3 at n≡2 mod 3. Each preserves the label in both directions. At a join J the argument must equal 6w+1 with positive odd w within price. The two children must prove P(3w) and P(w). Every terminal L is positive and strictly below m, hence true. Induction on the tree proves P(m), impossible. The first inequality follows from the failure of P(6v+1).

The independent reader flattened all subprogressions. For m=b+dt the checks were 2≤b≤d+1, positive d, pairwise incompatible residues modulo the gcd of their steps and ∑1/d=1. Together these certify exact coverage for all m≥2, since a missing residue would recur periodically. Each affine path checks parity or divisibility on the full progression. For w=c+et, the two price tests are 173c≤4381b and 173e≤4381d. For an earlier argument a+ht the tests are 0<a<b and 0<h≤d.

| Part of P056 | Progressions | Nodes | J joins | Earlier leaves | Largest intercept ratio | Largest slope ratio |
|---|---:|---:|---:|---:|---:|---:|
| 15 mod 24, from 117 roots | 500 | 30,338 | 1,600 | 2,100 | 4381/173 | 2048/81 |
| Other residues | 25 | 81 | 3 | 28 | 5/27 | 3/16 |

Four calls attain the largest intercept ratio, all with m=519+15552t and w=13143+393216t. This is a maximum in the supplied trees. The check makes no claim of optimality over other certificates.

Outside 15 mod 24 the same data give the sharper **16v≤3m**. Only three of the 25 trees call J. When m≡7 or 19 mod 24 they use w=(m−1)/6 directly. When m≡27 mod 96 they use w=(3m−1)/16 with T³(m)=6w+1. In all three cases w and 3w are strictly below m. Every other tree in this part rules out m by ordinary steps alone.

## What the exclusions use

Take the least positive odd v with the three labels. It obeys the bound since some witness does. The two rules below hold simultaneously for that v.

- Every positive x with 26x<v has P(x). Indeed the exact bound already grants this whenever 4381x<173v, since then x<m.
- For every positive odd w<v, the conjunction P(w) and P(3w) implies P(6w+1).

For v=18t+17, w=16t+15 is smaller and odd. The reader checked T²(w)=2v+1, T³(3w)=v and T³(6w+1)=6v+1. Thus a proof of P(2v+1) also excludes this v. For the two crest tests the reader used n=3v or n=v in the shifted case. Writing n+1=2^e z, z odd, each 1≤e≤17 and 3^e z≡3 mod 4 gives an affine meeting T^(e+2)(n)=T^(e+3)(2n+1). Every such progression was checked.

The [P057 archive](https://principia-math.com/api/ws/files/985245847c9b30f34364782780db5226#page=1) is embedded unchanged in both later archives. Direct joins were checked at their published clocks. The earlier trees used exact affine guards for every w<v and every leaf x with Kx<v. The 144 and 76 rows use stricter guards than K=26. Transport checks covered all 93 recorded rows whose moduli divide the grid, including duplicates, giving 73 distinct progressions. Three exact meetings transfer the two successes and the missing middle to a strictly smaller positive odd witness. The reader checked all 11 listed initial exceptions and their completeness. The 169 rows outside this grid were omitted.

For the 3,536 compressed P052 trees, the reader compared actual forward paths on the two sides up to their first odd slopes. Both terminal affine coefficients had to agree. This checked 428,052 ordinary steps, 10,063 paired calls, 7,110 small leaves and 3,931 and 2,558 uses of the known labels at v and 3v respectively. The compressed format lists the w child before the 3w child. The explicit format reverses that order.

| Cumulative stage | Distinct progressions in stage | Newly excluded odd classes | Still open |
|---|---:|---:|---:|
| Two ordinary comparisons | 2,332 | 107,122,905 | 83,980,071 |
| Middle crest | 17 | 0 | 83,980,071 |
| Shifted crest | 17 | 4,728,942 | 79,251,129 |
| Earlier 144 | 3,216 | 10,786,183 | 68,464,946 |
| Earlier 76 | 304 | 8,456,539 | 60,008,407 |
| Three meetings | 73 | 55,612 | 59,952,795 |
| P056 earlier 26 | 126 | 1,427,339 | 58,525,456 |
| Shifted direct | 3,019 | 85,048 | 58,440,408 |
| Shifted paired | 74 | 9,078 | 58,431,330 |
| P052 compressed trees | 3,536 | 23,608,087 | 34,823,243 |

The grid is the odd residues modulo 2^19·3^6 = 382,205,952. A binary prefix tree with ternary masks reproduced every stage. A separate rectangle sweep in reversed binary and ternary digit order gave the same final union of **156,279,733**. About 18.22% remain on this test. Each remaining residue represents infinitely many candidates. Neither the 37 signed runs nor request 2828 is this grid.

The [compressed residue table](middle-mask.bin.gz) stores the remaining classes. After gzip decompression there are 262,144 rows of 92 bytes each. For positive odd v, the zero-based row i=⌊(v mod 524288)/2⌋ holds a little-endian bit mask. Bit j=v mod 729 is one if the class remains, zero if excluded. Bits 729 through 735 are zero. The decompressed SHA-256 is `1ff57bea9ac7d509ed41fe24fe233a4e193010baeb916e6d33f9878a66da24b4`. There are 63,322 nonempty rows and 261 distinct row masks including the empty one. Append `--write-mask` to the reader command to regenerate the file.

## Separate check of D78

The 21,542 entries of the archived [2828 table](../2828-binary-remainder.csv) contain [17 adjacent equal-slope pairs](../2828-adjacent.csv). The reader recomputed their endpoints from B=378082666+339738624u and 9B−1, checking each parity for all lifts. At u=300611743+483729408t the 35-step endpoints are x+1 and x for x=127950236832292+3^30 t. By [AffineCriterion.lean, lines 45 and 177–181](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1), the common odd slope leaves the distinct forms unchanged on normalization. One fixed direction of genuine ReachesOne implication on every t past a cutoff suffices. No rank, source or Below guard may remain. The table filter and the 17 endpoints were checked here. The implication itself is open.

## Reproduction and limits

Run `python -B middle_audit.py` from this directory with the archived corpus and PyMuPDF available. [The independent reader](middle_audit.py) checks all three PDF hashes against the snapshot, pins the three ZIP hashes, checks every manifest entry and compares shared files. The P056 release manifest hash matches the one printed in the PDF. Attached code was read as text only. No attached code ran and no new trajectories were searched. The review verifies exact arithmetic and the paper inference under the hypotheses above. It supplies no Lean kernel or comparator receipt.
