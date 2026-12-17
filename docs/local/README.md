# Local Collatz reductions and open conditions

[Reviewed statements](local_criteria.csv) · [Source inventory](local_sources.csv) · [Automated passage matches](local_candidates.csv) · [First ratings](ratings.csv) · [Second ratings](ratings2.csv) · [Assessment and corrections](review.md)

This is the local, mainly non-Lean contribution to the project-wide audit. It includes the early work on divergence, cycles and analytic tests alongside the newer comparison arguments. Several papers express the same mathematical obligation using different observables. Keep those variants for their different cutoffs, admissible labels, dependencies and possible methods. The counts are counts of records. They do not measure independent proofs, solved requests, eliminated positive integers, or proximity to a proof.

## What is sufficient

| Scope | Bounds | Structural statements | How to combine |
|---|---:|---:|---|
| full | 163 | 73 | A valid implication with all its listed hypotheses would prove convergence. |
| escape | 92 | 9 | This addresses noDivergentOrbit. Add a valid cycle exclusion. |
| cycle | 15 | 9 | This addresses noNontrivialCycle. Add a valid escape exclusion. |
| branch | 7 | 2 | A restricted certificate or family. Supply every missing branch before using the parent implication. |

The 370 rows include 330 explicit statements and 40 deductions from the cited arguments. They use 146 distinct primary source paths. These counts include historical warnings. L102 is a refuted premise, and L094 and L238 retain proposals with a missing bridge. Other rows can rely on outside theorems, conditional papers or an earlier source interface. “Equivalent” describes a mathematical reduction under its stated inputs. It does not assert that the outstanding estimate has been proved. Read the dependencies and obstruction columns alongside each statement. In particular, do not conjoin two reductions using different labels or ranks halfway through their proofs.

An escape exclusion and a cycle exclusion may be paired after each reaches its own official goal. For instance L054 and L055 split the shifted and unshifted word sums. L059 and L060 concern opposite caps in the same finite construction, with the combined test at common parameters in L058. L266 only excludes cycles, whereas L267 would exclude both failure modes. If a paper proves that a hypothetical failure forces a large lower bound, the candidate is usually the incompatible upper bound. The source's lower bound alone leaves the main problem open.

| Records | Subject |
|---|---|
| L001–L032 | Angular norms, radial deficits, horizontal series, ray 29, timed arrivals |
| L033–L061 | Harmonic comparisons, marked sections, discounted potentials, odd words |
| L062–L094 | Parity and arrival laws, spectral edge, joint real and ternary series |
| L095–L153 | Survival operators, canonical trace, last exits, concentrated source mass and clock gaps |
| L154–L198 | Tripling, compatible ranks, Sparse, Three, short returns and first failures |
| L199–L238 | Directed affine comparisons, sampling criteria, trit transforms and cycle tests |
| L239–L278 | Independent helper papers, capped inverse rows, Catalan tests and cycle descents |
| L279–L317 | Arithmetic and prime sampling, stopped phases, late rebounds, cycle denominators |
| L318–L341 | Ninefold and sixfold comparisons, harmonic exceptions and midpoint records |
| L342–L360 | Additional cross-checks, including short intervals, cost, variation and coincident successful paths |
| L361–L370 | Earlier graph and verifier criteria from the figures, including four distinct rank and support choices |

For example, L027 requires an upper of little-o of 2ʲ/√j along one sequence, at one fixed progression with genuine arrivals and the stated clock. L013 grants isolated scales for the permanent angular integral by the separate Hart paper, [P-E08](../paper/paper-targets.csv). L011 by itself has a window requirement. In L267 the sharpened escape ceiling is below 0.2540387945 according to [n-d64528825e](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-d64528825e). Under that paper audit, limsup at least 0.254039 would suffice. The missing theorem is a positive lower bound on these drops along arbitrarily late dates.

## Conventions and formulas

**Orbits.** The shortcut is T(2u)=u, T(2u+1)=3u+2. The odd map U, also called S, sends an odd x to (3x+1)/2^{ν₂(3x+1)}. An odd unit is a positive odd integer prime to three. An unrestricted unit just excludes multiples of three. A meeting x∼y means Tⁱx=Tʲy for some i,j≥0. K_t counts odd inputs before shortcut time t. Gaps are e_i=ν₂(3Uⁱx+1) and s_j is the sum of the first j gaps. The orbit minimum M is attained even on a divergent path. A first hit may have time ∞. Unless the row specifies a different target, τ is the first shortcut time to 1 and τ_R the first visit to a state at most R. The ordinary map uses two steps for an odd shortcut. Invariant labels are preserved along every permitted step.

Use f=1 on starts reaching 1 and zero elsewhere, with f(0)=1 in theta tests. Write g=1−f for the failure mark unless a source defines its own g. Use ρ for the limiting reach-one fraction, δ or D=ln(2/√3) for the shortcut drift, e(t)=exp(2πit), Φ for the standard normal distribution and [x]₊=max(x,0). For estimates, a cofinal bound means it holds at cutoffs tending to infinity. Constants in little-o and big-O estimates must respect any indicated uniformity. Positive lower predecessor density is needed at every fixed target prime to three when turning density one into universal convergence by contradiction. A hypothetical failure has a failing unit on its forward orbit.

**Angular and marked series.** On E₈, Q(v)=‖v‖²/2 and H_f(y,θ)=Σ_v f(Q(v)) exp(−2πyQ(v)) e(v·θ). Let H_X(θ)=H_f(1/(2X),θ) and A(X)=∫∣H_X∣ on the character torus with Haar probability. A finite marking at X=2ʲ counts arrivals within 5j shortcuts unless a later deadline is specified. Use the stated truncation Q(v)≤jX when allowed. A progression marking labels the index t by the input a+st. At a common deadline J let N_J(X) count t with X≤t<2X−1 for which the mark is 1 at t and 0 at t+1. The eventual version always leaves nonarrivals unmarked. Ray 29 uses a=5004055690642 and s=2972033482752.

Write σ₃(n)=Σ_{d∣n}d³, R(n)=24Σ_{d∣n,d odd}d. The marked E₈ series is Σ_{n≥1}240σ₃(n)g(n)qⁿ and C_j=Σ_{n≥1}R(n)g(n+j²)qⁿ. U_m extracts coefficients with indices multiplied by m. V_m substitutes qᵐ. For L018 let f indicate equality to the invariant label at 1, let F be the marked E₈ series with g=1−f, t=8b, q=1−1/t, Q=2ᴶ, J=1044 at original Three Rows height-one buyers and J=27 at original retained Sparse buyers. Truncate each series at 2t(⌈log₂t⌉+20). See [n-a73b1db906](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-a73b1db906).

In L049–L052 each trial h_s is bounded for its own s, h_s(1)=1 and h_s(2x)=s h_s(x). For e_s(n)=h_s(2n+1)−s h_s(3n+2) put a=ν₃(n), p_a=3(3ᵃ−1)/(3^{a+2}−1) and D_s(n)=e_s(n) for a=0, D_s(n)=e_s(n)−s⁻²p_a e_s(4n/3) otherwise.

**Odd words and the ternary series.** In L058–L060 fix k≥0 and b prime to three for k>0. Keep forward words of m positive exponents with total ≤2m. Starting at (P,d)=(0,1), update to (3P+d,2^{a_i}d). Write Q=3ᵐ. Choose U as the positive odd representative of (P+Qb)/d modulo 3^{m+k} below 2·3^{m+k}, then x=(dU−P)/Q and R_m=P/(dU). At either depth keep only x≤B and U>1, with L=2^{2·3ᵏ} and B=L(2¹⁷H)²⁹. Here U is an endpoint, unrelated to the map symbol.

For the joint series take independent positive gaps of mass 2⁻ᵉ unless a tilted law is specified. With s_i the cumulative gap total, V_n=Σ_{i=1}^n 3^{i−1}2^{−s_i}, A_n=3ⁿ2^{−s_n}, Z_n=V_n mod 3ⁿ. The real limit is V and the ternary limit is Z. For the original law use ρ_n(y)=3ⁿPr(Z_n≡y mod 3ⁿ). The density normalized on units is h_n=(2/3)ρ_n. W in L076 has independent density 1_{w≥1}/w². The F phase in L083–L084 is log₂M−C/ln2, the negative of the later stopped phase before period reduction.

**Escape.** Each even departure contributes survival factor 1, each odd departure from x contributes 3x/(3x+1). J_t is the product through t departures and J∞ its limit. A visit to a fixed periodic component forces this product to tend to zero. In L100 the killed crossing mass is Σ_{τ_R(x)<∞} x^{−α}J_{τ_R(x)}(x)^α where τ_R here is the first crossing above R before repetition. The canonical trace h in L103–L113 uses the Cesàro limit in harmonic-envelope.md. At nonperiodic odd a, h(a)/a is comparable to the natural density of starts reaching a. For a finite exit test use the exact horizon and necessary orbit restrictions in the cited statement. Any enlargement that retains each true exit may serve for a uniform upper bound. Density estimates on most candidate exits can lose the one visited by the hypothetical escaping ray.

**Ranks and comparisons.** P denotes a shortcut-invariant predicate, normally normalized by P(1) and ultimately instantiated by reaching 1. Q(B) means P(B)↔P(9B−1). The usual valid tripling address has B≡1 mod9. Several separate reductions change that domain explicitly. Below grants only comparisons at strictly cheaper valid addresses for the same predicate and rank. A paid interval supplies success of the entire stated initial range at that caller. Sparse means the actual source support in the named theorem. Its original V(c) is c on that support and 1769481c elsewhere. A condition for a particular tracker, residue family or source occurrence does not automatically supply the universal callback. Preserve the complete root assembly and all remaining buyers in any claimed application. The 59049 pairs in L040 are an analytic reparameterization. That number alone establishes no correspondence with request 2828.

For L196 put N=2ʲ, p(q)=10021+13122q. Vary nonnegative q,q′ independently and count n=p(q)<N and n′=4p(q′)+1<N respectively. Take odd m>1 prime to six with m^512≤N and Tⁱm≥m for 1≤i≤5j. Choose 2≤e≤13 with 2ᵉm≡4 mod9, b=(2ᵉm−1)/3 and c=4b+1. U_j(m,e), V_j(m,e+2) count the two respective rows first hitting m from strictly above at 4.8j<t≤4.84j, with last odd parents b and c. See [n-a3364890cb](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-a3364890cb).

For L197–L198 take the sum of I⁵σ₃(w)/(I+w)⁸ over τ(w)>H, I/2²²<w≤I, w≡37 mod96, Tᵗw>w^0.47 through ⌊log₂w⌋ and Tᵗw<w for 2≤t≤⌊3.81log₂w⌋. The deadline H is finite and may vary with I. See [n-316886afa7](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-316886afa7) and [the inverse-tree glossary](../paper/README.md).

For L318–L341 write x_t=991+1458t and B_n=7570+18432n. The quick-hit predicate Q_C(n) means that at some clock i there is a positive z=Tⁱn with 2ⁱ≤2^160 n, Cz≤n and (Cz)⁵≤n⁴. F(u)=6u+1 in the sixfold comparisons. A summable series over disagreements among quick starts and a pointwise implication on the remaining starts are distinct sufficient tests when each uses its own indicated argument.

**Catalan tests.** The integer map R(x)=(3x+2^{ν₂x})/4 discards half-integers. Powers of two are fixed unless explicitly killed. In L260–L261 the score is 2 at 9 or 14 modulo 16, −1 at 2,5,10 or 13, and zero elsewhere including the cemetery. For L266–L268 start mass 1/x at every odd x>1, kill powers of two too, and combine masses upon collision. With mass p_n(u,h) at 2ʰu for odd u>1, E_n=Σp_n² and V_n=Σ(h+2)²p_n². In L277–L278 use ε=3ᴺ2⁻ᵐ, W_N(x)=3ᴺ2^{−s_N(x)} and D_{N,m}=ε⁻¹Σ_{x>0 odd}W_N(x)1_{xW_N(x)<ε}.

**Prime and phase tests.** An admissible prime family here uses L_X/ℚ Galois, totally real or CM, with [L_X:ℚ]ln(2X)+ln∣disc L_X∣=X^{o(1)} and any nonempty union of conjugacy classes on unramified primes. The required assumptions include the specified Dedekind RH and short-interval results for the fields and their composita with binary cyclotomic fields. These and other literature inputs are treated as assumptions of the local arguments. This audit does not certify them. For integer samples the prime-transfer hypotheses can be dropped when a separate natural-density theorem is cited.

Let C=Σ ln(1+1/(3x)) over odd inputs before the first attainment of the true minimum M, Z=C−ln M and Φ_P=Z/ln2 mod P. In L295–L296 set E_F(X)=Σ_{n≤X}(1_{n≡2 mod3}−1/3)F(n)/n, D_F=Σ_{n≥1}(F(n)−F(Tn))/n and Q_F=Σ_{y≡2 mod3}F(y)/(y(2y−1)). The first-entry proxy uses F at the first state ≤R or p upon no entry. L297 takes R_X=min((ε_X+1/X)^{−1/2},√(X/H₁)) with ε_X=X⁻¹max_{Y≤X}∣Σ_{n≤Y}(B(n)−b)∣.

**Cycle words.** In L308–L316 write the positive division exponents as a_i indexed cyclically with primitive length k and total s, S_i(j)=Σ_{0≤t<j}a_{i+t}, D=2ˢ−3ᵏ and N_i=Σ_{0≤j<k}3^{k−1−j}2^{S_i(j)}. The positive rational cycle has values N_i/D of common reduced denominator b. For gcd(k,s)=1 put m=min_i(kS₀(i)−is). Set kS₀(i)−is−m=r+kH_r with 0≤r<k, so Q(X)=Σ_r 2^{H_r}Xʳ. For g=gcd(k,s)>1, k=gq and s=gp use norm-comparison.md equations (2)–(3), with B_r=min_{j<g}(S₀(jq+r)−jp), V_{j,r}=2^{S₀(jq+r)−jp−B_r} and C_{j,r}=Σ_{0≤i<q}3^{q−1−i}2^{B_{r+i}−B_r}V_{j,r+i}. A Fourier order is active when the corresponding component of (V_{j,r}x_{jq+r})_j is nonzero. The variable classes in L314 are those r where S₀(jq+r)−(jq+r)s/k varies with j.

## Scope and reproducibility

Run the following from the workspace root with Python 3.11 or later to rebuild the manifest and reviewed CSV.

```powershell
python collatz/results/closure-atlas/local/index_sources.py
python collatz/results/closure-atlas/local/build_criteria.py
```

The index covers collatz, output, tmp, root instructions and the local Collatz skill, including supported archive members. A path containing ! denotes an archive member. The snapshot lists 29,948 paths and archive members, including duplicate copies. It screened 989 manuscript entries and 757 code entries, alongside 439 output entries containing prose indicators and 61 miscellaneous text entries. It separately identifies 380 compiler transcripts, 247 external metadata entries, 158 PDF entries and 22,725 Lean entries, all counting archive copies. It marks images, machine-specific formats and three very large machine data files separately. These totals describe this local snapshot and overlap other inventories. PDFs and Lean have their own reviews in the project-wide audit.

The text search examined 16,406 candidate passages after deduplication and filtering. It collects broad matches, including negative results, plans, duplicate ideas and false positives. The short snippets are an audit trail for further discovery. Only the reviewed CSV is the mathematical selection. The index skips dependency trees, secret/session files, external corpora and the output atlas itself. For screened text the digest uses decoded text after newline normalization. Compiler transcripts and files lacking prose indicators use raw byte hashes. Binary visual material is inventoried without OCR in this local pass. The script checks manuscripts directly, uses prose indicators on code and logs, and searches a limited set of compiler prose. It does not recursively unpack nested archives.

The reviewed CSV is built from the numbered PSV files. Each record gives the workspace-relative primary source and a 1-based line in the working snapshot, often the beginning of an argument or the decisive display. The builder checks record structure and presence of every cited line. Secondary references in a record supply external hypotheses or subsequent revisions. The list groups algebraic restatements and specializations where practical, and it cannot guarantee every possible logical implication or every incidental remark. No proof attempt, numerical search, experiment, Lean build, posting or part assignment was performed for this review.
