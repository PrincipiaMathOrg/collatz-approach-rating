# Notation and formulas

The same letters are reused in different parts of the project. Read the formula key for the row’s source together with its hypotheses. The catalogue preserves source variable names, including Greek letters and the order of arguments. The original statements control any ambiguity.

## Reading a sufficient condition

* **Full** means the stated premise or bundle would imply the conjecture, subject to every dependency listed. It does not say the premise is proved. **Escape** and **cycle** correspond to the two separate open steps. **Branch** and **partial** leave further proof obligations. **Blocked** flags a specific obstruction to the literal strategy.
* A **bound** identifies a count, threshold, asymptotic estimate, strict comparison, or range that matters to closure. A **structural** condition asks for an implication, object or construction. A structural condition may also have numerical parameters.
* **Explicit** means the connection was stated in the underlying material. **Implicit** includes direct consequences of the cited results, specializations and combinations derived during the audit. A record can express the negation of a necessary condition for failure.
* In a Lean signature, ∀ means for every, ∃ means there exists, → means implies or takes as an input, ∧ means both, ∨ means at least one and ↔ means equivalence. Curly braces in a binder hide an argument that Lean can infer. Section variables and typeclass assumptions can add hypotheses. Read the header and the surrounding file before using a theorem.

## Formulas for the Principia notes

Except where a row specifically uses the ordinary unaccelerated map, T(2x)=x and T(2x+1)=3x+2. Continue around 1↔2 when observing a fixed time. Write f(x) for the bit indicating eventual arrival at 1, τ(x) for the first arrival time, ∞ when absent, and f_D(x) for 1 if τ(x)≤D. An invariant P satisfies P(x)↔P(Tx) on positive inputs. A normalized P has P(1). For a general P one can use the bit [P(x)↔P(1)]. A first failure always means the smallest **positive** failure of the particular label in use. Whenever x=0 occurs in a link, the usual reachability value is false. Angular series use a different convention at 0.

Let J_t(x) count odd departure states T^i x with 0≤i<t. On positive odd starts let S(x)=(3x+1)/2^a where a=ν₂(3x+1), and s_j(x) the sum of these a over j odd steps. The letter S is reused for the Sparse support and a progression stride where indicated. All logarithms written ln are natural. Powers, densities, constants and clock normalizations inside a row refer to its own source. In particular the meaning of V, R, D, L, Q, B and ρ changes between routes. When the analytic inputs apply, ρ or d₁ is the ordinary density of f=1 and d_C,d_D the densities of extra-cycle basins and escape. A positive predecessor theorem explains why a zero-density conclusion can sometimes exclude a single counterexample.

### §1. Catalan representatives and collision energy

Start from odd x with R(x)=(3x+2^ν₂(x))/4, iterating on positive integer outputs. For survival counts stop upon reaching a power of two or a half-integer, with the former successful. For the collision criterion kill both kinds of endpoints. Start with mass 1/x on odd x>1 only. Add masses arriving at a common surviving site. At 2^h u, u odd and >1, write p_n(u,h) for the mass after n steps. Then E_n=∑p_n², V_n=∑(h+2)²p_n² and L_n=(V_n−V_{n+1})/E_n. The desired inequality is a **lower** estimate on the drop divided by E_n. The paper gives an upper obstruction under failure. Its sharper referee value λ* lies strictly between 0.2540387944 and 0.2540387945. In particular 0.255 infinitely often suffices on that input.

At depth n take balanced binary words w of length 2n−2 with at least as many zeroes as ones in every prefix. Let t_i, i=0,…,n, be the positions of ones in 1w1, starting from position 0. The representative x_w is the least positive residue of −∑2^{t_i}3^{−i−1} mod 4^n. For P-C07 and P-C08 only, τ denotes first passage to zero of h_t=2−∑_{i<t} ε_i, ε_i(x)=2(T^i x mod 2)−1. The fair nearest-neighbor first-hit probability from a to 0 in exactly s steps is p_s(a), with p₀(a)=1_{a=0}. At t=2n−r sum D_r(a)=∑ ε_t(x)/x over the stated window with τ>t and h_t=a.

### §2. Inverse gaps, odd rows and the real and ternary law

Use independent positive integer gaps e_i and s_i=∑_{j≤i} e_j. In the ordinary law Pr(e_i=k)=2^(−k), in the tilted law 3·4^(−k). Evaluate V_n=∑_{i=1}^n 3^(i−1)2^(−s_i) both in the reals and mod 3^n. Let Y_n be the least positive odd representative of the second value. Then D_n=Y_n−V_n>0. In P-A07 and P-A09, H=2^⌊7n/4⌋ and δ=3^n/H. In P-A01 one can equivalently enumerate the strictly increasing positive s_i up to the deadline, put E=2^s_n V_n and assign 3^n/(2^s_n y−E) to the row indexed by the representative 1<y≤3^n if it is odd.

For P-F06 and P-X10 take the infinite sum under the ordinary gap law, R in the reals, Z in the 3-adic integers. For d≥0, Z_d represents Z mod 3^d, Z₀=0. Write μ_d for the law of (R−Z_d)/3^d mod 1 and h_d(t)=lim_{δ↓0} μ_d((t−δ,t])/δ. For b≥1, μ_{−b} is the law of 3^b R mod 1. In P-O07 the source measure K has mass ln(4/3)/2 and positive mass at every odd 3-unit. Q_j(A)=∑_{S^j y∈A}K(y). Here K is the specific measure in the source.

### §3. Two branches at the same minimum

Take N=2^j, p(q)=10021+13122q and **independent** q,q′≥0. In the first arm take n=p(q)<N and in the second n′=4p(q′)+1<N. Choose m>1 odd, coprime to 6, with m^512≤N and T^i m≥m for 1≤i≤5j. Choose 2≤e≤13 with 2^e m≡4 mod 9 and put b=(2^e m−1)/3, c=4b+1. Count first visits to m at 4.8j<t≤4.84j with all preceding values strictly above m. U_j(m,e) uses the first arm and last odd state b, V_j(m,e+2) the second arm and last odd state c. Times can differ. Sum their products to form B_j, or maximize their minimum to form M_j, zero if empty. In particular M_j²≤B_j≤2NM_j.

The first-passage guard on m rules out successful minima such as 5. An incoming-only count can have the wrong scale even on that control. The [reported Lean implication](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-7976aacd3f) depends on its stated analytic inputs. For the further clock selection in P-X08 take a sublattice Λ of ℤ² of index d. The shortest nonzero dual vector of the transformed lattice under (t,p)↦(t/√j,t−p log₂3) must tend to infinity along each fixed root and exponent. The trivial quotient gives the stated simpler version.

### §4. Actual buyers, sparse sources and path prices

For a buyer b, Q_P(b) means P(b)↔P(9b−1). A buyer pays if that comparison follows from the eligible earlier calls and other hypotheses of the chosen theorem. “Below” permits only comparisons the chosen rank makes strictly earlier, including any domain restriction. A fee or inequality is always tested at the actual caller. An off-domain buyer cannot be used simply because its integer value is smaller. A progression can have infinitely many genuine guarded buyers, no buyers, or some of each. A count of residue classes by itself distinguishes none of these.

- On physical ray 29 write B(t)=5004055690642+2972033482752t for t≥0 and S=2972033482752 for its stride. In the affine criteria, normalize at+b by applying T while the slope is even, since parity is then fixed on the progression. Test that the two resulting forms differ. Some stronger tests demand distinct slopes after removing all factors of 2 and 3.
- For P-H04 let the seeds be 1 and a and allow ordinary shortcut edges both ways plus the earlier Q edges in the indicated physical prefixes. Add 9t→27t on positive odd t≤p and 27t→9t on positive odd t≤q. When y is still missing at p=q=0, first minimize i so the (i,i) closure contains y. At q=i−1 minimize p to obtain x. At p=x−1 minimize q to obtain z. The strict rectangle is (x−1,z−1). For the earliest price k=min(x,z), 9k≤40m uses the first missing positive m for that very same label. The diagonal recursion must be cut again below k.
- The six further rules at adjacent v,v+1 in P-H06 and P-H07 have 4v−1≤Cm at a first omission. The pairs of constants C, in the order v+1→v then v→v+1, are (1163,1538) for v≡16,25 mod 27, (9714,9750) for v≡7,34 mod 81 and (65536,65536) for v≡61 mod 81. Every rule is used strictly below its own first cutoff in the joint construction.
- In P-X01 and P-X02 set d(t)=7570+294912t, L(u)=d(2^65 u−7), R(u)=d(2^65 u−3), T₀(u)=d(9·2^63 u−7). The grade of a ray buyer b is 8b on L or T₀ and 9b on R. The path price p_k(x,y) is the least maximum grade on a finite walk joining x to y with ordinary edges either way and Q edges from the chosen L(3^k u) ray. At b=L(3^k u) the edge itself costs 8b. Only a **strict** improvement removes that active edge.
- Original Sparse support S contains B=10+144k when at least one of the 18,822 records produces its source n=n₀+n_s t and k=k₀+k_s t at the same t≥0 with no drop below n in the first Nat.size(n) shortcuts. The original weight V(B) is B for a retained buyer and 9·196609B otherwise. W is the original Three Rows price. The full Residual4 predicate includes additional tests and the original admissibility conditions. Use its precise Lean definition for an actual application.
- For P-L14 let a live source be one satisfying the no-drop test. Keep(y) holds when y is even, 3∤y, or one of the 12,188 actual rows at parameter t produces that terminal y and a live start x with 2x≤3y+1. The row start is x=4(r+h)+3+4ht for its encoded r,h. SStar consists of parents c≡10 mod 144 from a positive-stride request with a live, kept source. ForwardPaid(c) means both c and 9c−1 have positive forward iterates u,v with 196609u≤c and 196609v≤c. The clocks may differ.

### §5. Angular, modular and discount tests

Write σ_s(n)=∑_{d∣n} d^s. For E₈ use Q(v)=∥v∥²/2, with 240σ₃(n) vectors on positive shell n. For D₃ take the integer triples with even coordinate sum and the same Q. With f(0)=1 define

    H_f(y,θ) = ∑_v f(Q(v)) exp(−2πyQ(v)+2πi⟨v,θ⟩)
    H_X(θ)   = H_f(1/(2X),θ)
    A(X)     = ∫ ∣H_X(θ)∣ dθ

The measure is probability Haar measure on the character torus. At dyadic X=2^j the finite mark uses arrival by 5j steps and also marks zero. The truncated version keeps Q(v)≤jX. The half-root test instead evaluates at α/2, α=e₁−e₂ and the row’s specified y. A bound on one observable does not automatically bound another. [P451, Theorem 1](https://principia-math.com/api/ws/files/55add358568958727c97a7fe4287842f) states the any-subsequence exponent criterion. Its finite variant entails extra timing information as in P-X11.

- For P-E13 normalize the predicate P by f_P(n)=[P(n)↔P(1)]. Put F(q)=∑_{n≥1}240σ₃(n)(1−f_P(n))q^n, t=8b, q=1−1/t and Q=2^J with J=1044 on Three Rows and J=27 on Sparse. For P-E14 use the reaching label for F, with a_n and g_r as in P-R16.
- For P-M01 through P-M03 use R(n)=24∑_{d∣n, odd d} d at positive degrees, C(q)=∑_{n≥1}R(n)g(n+1)q^n, g=1−f. U_j extracts coefficients at multiples of j and divides the degrees by j. For the general centered section C₁ use the actual indicator for the predicate being tested. Preserve the section’s prescribed constant term in any modularity claim.
- For P-M07 and P-M08 put e(n)=h_s(2n+1)−s h_s(3n+2), a=ν₃(n) for n≥1. The normalized residual is D_s(n)=e(n)−s^(−2)p_a e(4n/3), p_a=3(3^a−1)/(3^(a+2)−1), omitting the second term when a=0. A bounded trial at each s need not control the boundary as s tends to 1.
- For P-M09 the line indices are t_j=t+λj+1152j² with the odd λ specified by the source’s chosen elliptic translation. The source brackets the starting index by simultaneous clock-20 mergers. For P-M12 and P-M13 the functional is J(P)=(∂_t^5−∂_t^3) ln P(exp(−2πe^t)) at t=0. Use the exact corrected series specified by the linked note.
- For P-X15 put A=2πH, x=e^(−A), D=q d/dq, G=(1−q)∑_{j≥0, τ(j+3)≤H}s^τ(j+3)q^j. At q=x the functions D⁴ ln G and (A⁴D⁴−6A³D³+6A²D²)ln G have simple zeros in 1−x<s<1 in the source’s eventual regime. Let e_D,e_E be their distances from 1.
- For P-X16 and P-X17 process B(t) consecutively from t=0, proceeding to the next buyer only upon first arrival at 1. At each cumulative completion time s include the factor (1+z)^(2^s) in the product G(q) over F₂ with z=1/j(q) for the modular j-invariant. In a failure case the finite exponent E is the sum of 2^s for the completed buyers. Verifying more buyers raises a **lower** bound on its bit count. The useful new result would be a conflicting **upper** bound.

### §6. Actual inverse-tree weight

For integer scale I≥2, finite H and S_H={n>0 : τ(n)≤H}, put

    κ      = ζ(4)/140 = π⁴/12600
    v_I(n) = I⁵ σ₃(n)/(I+n)⁸
    W_H(I) = ∑_{τ(n)>H} v_I(n)
    D_H(I) = κI − ∑_{n∈S_H} v_I(n) = I(κ−R_H(I))

Here R_H(I) is the full arrived row sum divided by I. The positive vacuum correction satisfies 0<D_H(I)−W_H(I)<1/(240I³). Write W_{C,H} for W_H restricted to n in C. The corresponding indicator of nonarrival at a finite deadline includes future successes. A lower bound on arrived mass proves an upper bound on the deficit only when its size reaches the required main term **with the correct error**.

For P-I09 through P-I11 restrict W_H to I/2^22<w≤I, w≡37 mod 96. The mask uses values above w^0.47 through the first ⌊log₂ w⌋ shortcuts and below w at steps 2 through ⌊3.81 log₂ w⌋. This defines V*_H(I) with the stated divisor weight. Use the source’s floor conventions at endpoints.

### §7. Additional conditions for the sampling tests

- In P-F07 put n=⌊J/(2−log₂3)⌋, t=2⌊√n⌋, h=⌊c√J⌋ and R=2^h. For 4h<s≤t, M_s(x) is the largest number of odd y in [2^s x,2^s(x+1)) separated pairwise by more than 8R, each with τ(y)>5(J+s), such that for all 1≤a≤s, every positive integer v within R of 2^(−a)y has τ(v)≤5(J+s−a).
- In P-F09 write J=log₂X and fix 0<α<1/2. Before choosing p select a list of distinct primes q between 5 and 2^(J^α). Its size tends to infinity and the list can change with X. Pair the multipliers disjointly in any chosen order. Here p is the common prime in [X,2X).
- For P-F10 let M be the orbit minimum. Sum log₂(1+1/(3x)) over odd steps before its first visit and subtract log₂M. Reduce modulo either log₂3 or log₂6 to obtain the phase Φ. Let p_r=Pr(M=r). For r>1 the source’s conditional phase measures live on arcs of length at most b, strictly shorter than half the period. Select two separated nonnegative smooth tests g₀,g₁ with supports farther than b apart, each positive at a support point of the M=1 law. The vector v_r is the conditional expectation of (g₀(Φ),g₁(Φ)) given M=r. The smaller coordinate of v₁ is δ>0.
- For P-F11 take E_{X,H} to consist of z≤X with z≡3 mod 4, 3z+1>2X, and the next H ordinary Collatz iterates all above X. H bounds only the candidate filter. Taking a shared exit statistic to zero would still leave cycles to exclude.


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

For L197–L198 take the sum of I⁵σ₃(w)/(I+w)⁸ over τ(w)>H, I/2²²<w≤I, w≡37 mod96, Tᵗw>w^0.47 through ⌊log₂w⌋ and Tᵗw<w for 2≤t≤⌊3.81log₂w⌋. The deadline H is finite and may vary with I. See [n-316886afa7](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-316886afa7) and [the inverse-tree glossary](local/../paper/README.md).

For L318–L341 write x_t=991+1458t and B_n=7570+18432n. The quick-hit predicate Q_C(n) means that at some clock i there is a positive z=Tⁱn with 2ⁱ≤2^160 n, Cz≤n and (Cz)⁵≤n⁴. F(u)=6u+1 in the sixfold comparisons. A summable series over disagreements among quick starts and a pointwise implication on the remaining starts are distinct sufficient tests when each uses its own indicated argument.

**Catalan tests.** The integer map R(x)=(3x+2^{ν₂x})/4 discards half-integers. Powers of two are fixed unless explicitly killed. In L260–L261 the score is 2 at 9 or 14 modulo 16, −1 at 2,5,10 or 13, and zero elsewhere including the cemetery. For L266–L268 start mass 1/x at every odd x>1, kill powers of two too, and combine masses upon collision. With mass p_n(u,h) at 2ʰu for odd u>1, E_n=Σp_n² and V_n=Σ(h+2)²p_n². In L277–L278 use ε=3ᴺ2⁻ᵐ, W_N(x)=3ᴺ2^{−s_N(x)} and D_{N,m}=ε⁻¹Σ_{x>0 odd}W_N(x)1_{xW_N(x)<ε}.

**Prime and phase tests.** An admissible prime family here uses L_X/ℚ Galois, totally real or CM, with [L_X:ℚ]ln(2X)+ln∣disc L_X∣=X^{o(1)} and any nonempty union of conjugacy classes on unramified primes. The required assumptions include the specified Dedekind RH and short-interval results for the fields and their composita with binary cyclotomic fields. These and other literature inputs are treated as assumptions of the local arguments. This audit does not certify them. For integer samples the prime-transfer hypotheses can be dropped when a separate natural-density theorem is cited.

Let C=Σ ln(1+1/(3x)) over odd inputs before the first attainment of the true minimum M, Z=C−ln M and Φ_P=Z/ln2 mod P. In L295–L296 set E_F(X)=Σ_{n≤X}(1_{n≡2 mod3}−1/3)F(n)/n, D_F=Σ_{n≥1}(F(n)−F(Tn))/n and Q_F=Σ_{y≡2 mod3}F(y)/(y(2y−1)). The first-entry proxy uses F at the first state ≤R or p upon no entry. L297 takes R_X=min((ε_X+1/X)^{−1/2},√(X/H₁)) with ε_X=X⁻¹max_{Y≤X}∣Σ_{n≤Y}(B(n)−b)∣.

**Cycle words.** In L308–L316 write the positive division exponents as a_i indexed cyclically with primitive length k and total s, S_i(j)=Σ_{0≤t<j}a_{i+t}, D=2ˢ−3ᵏ and N_i=Σ_{0≤j<k}3^{k−1−j}2^{S_i(j)}. The positive rational cycle has values N_i/D of common reduced denominator b. For gcd(k,s)=1 put m=min_i(kS₀(i)−is). Set kS₀(i)−is−m=r+kH_r with 0≤r<k, so Q(X)=Σ_r 2^{H_r}Xʳ. For g=gcd(k,s)>1, k=gq and s=gp use norm-comparison.md equations (2)–(3), with B_r=min_{j<g}(S₀(jq+r)−jp), V_{j,r}=2^{S₀(jq+r)−jp−B_r} and C_{j,r}=Σ_{0≤i<q}3^{q−1−i}2^{B_{r+i}−B_r}V_{j,r+i}. A Fourier order is active when the corresponding component of (V_{j,r}x_{jq+r})_j is nonzero. The variable classes in L314 are those r where S₀(jq+r)−(jq+r)s/k varies with j.



## Additional definitions for PDF and joint records

**Inverse rows.** For the next-odd map U, b_{n,L}(y) is the sum of 1/x over positive odd x with Uⁿx=y and s_n(x)≤L. When restricted to 1<y≤3ⁿ odd, B denotes the maximum, with an empty maximum counted as zero. Use the particular height, target and endpoint restrictions of the cited paper.

**Timed arrivals in D32–D34.** Write N=2ʲ. Choose odd m>1 prime to 3 with m⁵¹²≤N and Tⁱm≥m for 1≤i≤5j. Choose 2≤e≤13 with 2ᵉm≡4 mod 9. The two last odd starts are b=(2ᵉm−1)/3 and 4b+1. Take the first family from 10021+13122v<N and the other independently from 40085+52488v′<N, v,v′≥0. They first arrive at m at times 4.8j<t≤4.84j, staying strictly above m earlier.

**Synchronized version in P344.** Use the least positive n satisfying 4ⁿ·2^ceil(√(2n))≥2ʲ3ⁿ. Write s=floor(j+n log₂3−log₂m). Require Uⁿx=m and s_n=s with the specified last odd input on each branch. A ballot condition also requires s_b(x)≥2b for every 1≤b≤n.

**Combined tests.** [Request 2828](Request-2828.md) defines the issuer rank, the normalized affine arms and their true labels. [First failure](First-failure.md) defines the least missing middle and the two residual products for m. [Combined crossing](Best-target.md) defines the two-premise extension to the Lean path formulation. [Joint test](joint.md) specifies all vertices, arrows, cutoffs and the result that provides each sign. Distinct witnesses in one combined test must refer to the same predicate.
