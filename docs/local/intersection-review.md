# Independent first-failure overlap audit

**P052 removes zero additional classes in the m=6v+1 branch after P049.** The [fixed P041 contacts](https://principia-math.com/api/ws/files/4af12b39060755084b78775925ee12eb#page=1) do remove 3,948,273 further classes elsewhere. The [compressed table](../First-failure.json) matches the fixed-contact complement exactly, including the identities of the classes.

## Why these tests can be combined

Fix one shortcut-invariant label P with P(1). At its first positive failure m, every positive y<m succeeds. When m=6v+1 with odd v, both v and 3v are below m, and every earlier positive odd w<v has 6w+1<m. Thus v is the least missing middle and the [P052 exclusions](middle-review.md) apply to it. A later failed point 6v+1 would require a separate least-witness argument.

The [reader](intersection_audit.py) checked all 8,474 ORDINARY and 10,261 CHARTS rows of [P049](https://principia-math.com/api/ws/files/fda830ff5c7d4cc6fdf817376f8887b6#page=1). The initial slope must be divisible by 2 to the power of the clock. This fixes the whole parity word on every lift. With q odd steps in k shortcuts the final slope is 3^q times the original slope divided by 2^k. Both endpoint coefficients must match and every donor is strictly smaller and positive.

| Grid | Classes | Left by P049 | Left after also applying P052 |
|---|---:|---:|---:|
| CHARTS on odd v mod 2¹⁹·729 | 191,102,976 | 8,716,996 | 8,716,996 |
| ORDINARY at m=6v+1 on odd v mod 2²²·729 | 1,528,823,808 | 68,335,383 | 68,335,383 |
| Projection of surviving ORDINARY classes onto the smaller grid | 191,102,976 | 8,549,625 | 8,549,625 |

I solved 6v+1 congruences separately at powers of two and three, reversed the binary digits to turn each prefix into an interval and swept interval endpoints with ternary masks in **v** coordinates. The result uses 130,587 binary addresses with 437 trits and 25,728 with 438. Only v≡387 mod 729 distinguishes these masks. In the parent file t=(v−1)/2 this is t≡193 mod 729. The raw SHA-256 after converting to t columns matches the corrected [intersection table](../intersection-mask.bin.gz), `d09e6ee7c13f442b0cc604298f427c98f8fa1ac612976a3a35b483fbcf0d5b68`.

## All m and the four forced failures

All 20,453 P041 fixed rows passed, including their source indices and lift substitutions in the P049 archive. Counts by target m, 2m+1, 3m+1, 3m+2 were 8,474, 4,718, 4,337 and 2,924. The first two targets alone give the same fixed union. A separate sweep matched the complete set encoded by all 1,452 disjoint binary blocks of First-failure.json, with 130,587 binary addresses taking 1,133 residues modulo 2187 and 25,728 taking those residues plus 136. The [branch counts](../First-failure.csv) also agree.

| Branch of m | Left by P049 | Left by fixed P041 |
|---|---:|---:|
| 7 mod 24 | 56,339,296 | 56,339,296 |
| 91 mod 96 | 11,996,087 | 11,996,087 |
| 27 mod 96 | 19,188,249 | 19,105,896 |
| 15 mod 24 | 93,555,264 | 89,689,344 |
| All m mod 2²³·2187 | 181,078,896 | 177,130,623 |

The sign premise is PowerTriplingBand.at_first in P041’s original/PowerTriplingBand.lean, lines 30–37 and 134–135. Every residual m is odd. With unrestricted clocks, T(3m+1)=T(m) and T(2m+1)=3m+2, so D83 needs contact with either of the two orbits of m and 2m+1. For genuine reachability at a first failure, a meeting with positive y<m contradicts the common signs.

Two variable-contact examples from P041 page 1 pass on every lift and each entire progression misses the fixed table. For m=1347327+113246208k, T²¹(m)=T²⁰((m−1)/2). For m=439596700911+24679069470425088k, T(m)=T³⁴(360992294847+20266198323167232k). The full variable-contact density was outside this check.

The P049 page 2 obstruction still matters. Its example m=26,646,790,799,359 survives the corrected intersection. A fixed bound on the ordinary clocks to m cannot cover all such classes. This does not rule out input-dependent clocks or other targets. The counts refer to candidate classes, each with infinitely many lifts.

Run `python -B intersection_audit.py` with the archived PDFs, local middle mask and parent tables. No attached code ran. This is a verification of supplied arithmetic and the conditional implication, without a Lean build.
