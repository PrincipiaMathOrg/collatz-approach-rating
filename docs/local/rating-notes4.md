# S40 simultaneous witness audit

I rate [S40](../joint.md) **2.20 out of 4**. The reduction is sound with the actual reaching label throughout. It can exploit multiple choices of endpoints and the two finite lookups. The proposed enumeration also includes many tuples for which no global label exists. No general method is given to force a crossing for *every* tuple. Increasing the height can amount to proving termination separately for each possible minimum.

I checked the source statements under [the local Lean ledger](../../../lean/Collatz/Ledger/) without a fresh build.

| Ingredients | Why they can be combined |
|---|---|
| The two minima | `PowerSixBand.lean` 27–30 defines the first unrestricted failure. `PowerTriplingBand.lean` 26–37, 134 gives its residue constraints and 3m's positive sign. `Row314UnitCore.lean` 135–165 gives the lift and the appropriate second minimum n because f(1)=1. `PowerUnitPair.lean` 64–65 derives Root from that same minimum. `PowerUnitEdge.lean` 152 gives its two classes. If n=36j+23, then y=(2n−1)/3=24j+15 is odd and T(y)=n. Therefore m≤y, and the lift gives y≤m. |
| Two trit directions | `PowerTritFirst.lean` 28–30, 52–67 and `PowerReverseFirst.lean` 27–29, 47–62 supply gaps and the corresponding one-way priors for an arbitrary invariant P at the same least m. `PowerSquareFirst.lean` 36–45 combines only the common strict range below min(x,z). `PowerReverseFirst.lean` 70–87 bounds the reverse valuation. |
| Catalan middle | `CatalanMiddle.lean` 28–35 and 97–111 supplies the positive 54t+40, negative 54t+39, bound and prior for that same m. Its index t can be zero. |
| Unit comparisons | `PowerUnitSix.lean` 1701–1746 applies select, signed and aligned to one and the same n,u,v. The four signs are f(u)=f(6v+1)=f(1) and f(6u+1)=f(v)=f(n). The lookup is finite. Root is used in the reduction from a true minimum and need not be evaluated in the tuple test. |
| Six neighboring slots | `PowerAdjacentWalk.lean` 23–45 and each of the six `PowerAdjacent…Up/Down.lean` schemes at line 13 match the table. `PowerAdjacentRules.lean` 33–41, 95–116 permits taking the least gap separately in each direction under this single label. The strict priors follow by minimality. Lines 153–183 give separation, the designated reverse gap and uniqueness at its prior. No existence claim about simultaneous arbitrary rank separators is needed. |

Two clarifications would improve the draft. The theorem at `PowerSquareWindow.lean` 70–75 has the fully qualified name **`PowerSquareFirst.reverse_limit`** in the project namespace. It applies with k=z when z<x. Also H≥32768M contains all G and F elements and prior arrow endpoints, since 27z≤20763M, each slot endpoint is at most 16384M+1 and n≤2M. The 64-step equality in the tuple definition is a separate finite arithmetic test. It need not be witnessed by a path confined to that H.

For a fixed tuple, assigning truth to exactly the vertices reached from G gives the least solution to the positive implications and initial truths. It respects all required false vertices precisely when that reached set avoids F. Its existence alone carries no assertion that the Boolean assignment extends beyond H. The reduction uses the restriction of the genuine label in the counterexample direction and ordinary reversed paths from 1 to m in the convergence direction.

