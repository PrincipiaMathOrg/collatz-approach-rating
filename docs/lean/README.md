# Lean routes to both Collatz obligations

The official endpoint remains **open**. [Reduction.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) gives `collatz_of_open_steps` at line 69. It needs **both** NoNontrivialCycle and NoDivergentOrbit. A result giving every positive start ReachesOne also gives both. The two declarations in [OpenSteps.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FOpenSteps.lean&raw=1) are unresolved. I inspected source and provenance without building Lean, checking the comparator, or certifying new proofs.

Start with [candidates.csv](candidates.csv). Filter `scope = full` and, for numerical questions, `kind = bound`. The source column and line locate the declaration. [Review of S02, S17, S18, S21 and related targets](review.md) gives the short proofs and caveats. The table below counts the original index. [Additional criteria](late-criteria.csv) and [the second pass](late-review.md) cover further source compositions, 57 subsequent files and the final ratings.

**Use [errata.csv](errata.csv) in place of the six matching IDs in the original index.** Three rows use the minimum among failed ternary units. Three more have corrected definition previews. These replacements take precedence over the automatic definition links. Appending the 297 additional rows gives 2,418 full formulations, including 167 quantitative rows.

| What the implication supplies | Explicit | Inferred | Total |
|---|---:|---:|---:|
| Both halves | 1,708 | 413 | 2,121 |
| Cycle exclusion | 50 | 17 | 67 |
| Boundedness | 163 | 19 | 182 |
| All rows | 1,921 | 449 | 2,370 |

The full rows include **151 quantitative entries** and 1,970 structural ones. There are **150** distinct quantitative pairs of title and statement. L-15ed8fcf001 and L-931583850d4 both use `PowerCycleHarmonic.open_steps_iff`. The local preflight version requires six extra tree checks that the hosted statement omits. Both rows are retained so readers can see the different dependencies.

A structural row can still contain numbers. For example, parameters of an infinite arithmetic progression describe its domain. The bounds filter is a search aid. These counts refer to indexed formulations including old versions, clients, bundled equivalent forms, and draft conditions. Several give exactly the same mathematical goal. The 2,121 full rows refer to 2,075 distinct declaration name and signature combinations, with 1,890 rows represented in the hosted files. An indexed condition is a proposed **input** to a reduction. The rows cannot be counted as solved problems or ranked as independent chances.

A cycle-only row and an escape-only row together give a full criterion, provided each has all its stated side conditions. The two lists represent those combinations without enumerating a Cartesian product. A stronger common label can sometimes discharge both in one step, as in the directed tests below.

## Request 2828 has two very different possible conclusions

Write R for ReachesOne, T for the shortcut map, and Q(P,B) for P(B) ↔ P(9B−1). The paper's row with zero-based index 2828 has issuer 553831+497664u and buyer B(u) = 378082666+339738624u.

1. **Conditional removal.** [OneFamilySource2828.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySource2828.lean&raw=1) lines 10 and 16 require the invariant P and the original earlier-comparison hypothesis at the actual buyer. Selected means u mod 59049 ≠ 52333 and u mod 6561 ≠ 5958. Exactly ten residues are outside this rule. These are 52333 and the nine lifts of 5958. They are exceptions to this rule only. Further results may pay some of them. Even paying all of 2828 under this original hypothesis merely removes the row. Other buyers in StepOn Residual4 still need payment. The full StepOn criterion is [TriplingFullHorizonResidual.r4_iff_collatz](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingFullHorizonResidual.lean&raw=1) at line 171. See L-f8aa52f5111, L-e09c94dcb70 and L-09eae278a82.
2. **An unguarded one-way tail on even one class would suffice for all Collatz.** For one fixed r in 0,…,59048, let u=r+59049t. Prove R(B(u)) ⇒ R(9B(u)−1) for every sufficiently large t, or the fixed reverse direction. This statement does not assume earlier comparisons, a live source, a request sieve, a rank, or an arbitrary invariant extending R. Conditional coverage gives no such implication automatically.

For the second claim, each affine slope stays even for the first 22 shortcut decisions. The constant therefore fixes the parity at each step. Exactly,

- T²²(B(u)) = 15968380 + 14348907u.
- T²²(9B(u)−1) = 1293438203 + 1162261467u.

Substituting u=r+59049t leaves unequal odd slopes 847288609443 and 68630377364883. The constants are positive. [AffineCriterion.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) lines 45 and 177 give identity of normalization for odd slopes and the one-way tail theorem for **unequal normalized forms**. Apply it in the chosen direction. This is L-5aabc04f28d, a composition inferred from hosted source. The missing law needs a proof on the whole tail.

[request_check.py](request_check.py) independently decodes the four Huffman tables in [TriplingMersenneSupport.lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingMersenneSupport.lean&raw=1), verifies the complete published tuple SHA-256 and normalizes all 18,822 physical pairs. There are 17,210 with unequal final slopes, 1,586 with equal final slopes but unequal constants, and 26 identical forms. Thus one unguarded fixed direction on **any one** of the 18,796 unequal pairs suffices, even on an arbitrary fixed subprogression of positive odd modulus. Substitution preserves slope oddness and inequality of the affine functions. This is L-76f67f587b0. All counts are exact integer replays. They measure applicability of a reduction, not success at its remaining hypothesis.

## Representative numerical thresholds

An entry ID selects the exact header, dependencies and linked definitions in the CSV. In this table, cofinally means at arbitrarily large scales for every requested tolerance. A bound on one finite sample never establishes that quantifier.

| ID or IDs | Sufficient quantitative statement |
|---|---|
| L-289a952f04f, L-d708e1aa55f | At a first failure m, preclude an odd v with m ≤ 6v+1, v ≤ 144m, R(v), R(3v), ¬R(6v+1). A separate sufficient test precludes the least adjacent gap R(54t+40), ¬R(54t+39) with t ≤ 102m. The two successful starts at v=32t+23 merge in five shortcuts. |
| L-7b9aa64bdb7, L-0304782e75f | Reverse test R(27z) ⇒ R(9z) on the first-failure window m ≤ 9z, z ≤ 769m and 1 ≤ ν₂(27z+1) ≤ 14 for odd z. The forward alternative R(9x) ⇒ R(27x) has x ≤ 203m, m ≤ 27x and x odd. |
| L-302a2f563d0, L-6dfb22378b2, L-eb049fe5ce5 | For the two least directed failures with the same label, the smaller k satisfies 9k ≤ 40m. Exclude their joint configuration. The guarded physical alternative retains the asymmetric height cuts and every Site hypothesis. |
| L-861a9a41122, L-eda658fc6f3 | At a least failed unit n, exclude simultaneous opposite violations for the selected odd u < 102n, v < 15n with Tⁱ(6u+1)=Tʲ(v), i,j≤64. |
| L-951bb1ea26f | Assuming LauGeneralized and InselmannTheorem, show liminf Bⱼ/4ʲ = 0 or liminf Mⱼ/2ʲ = 0. These are the sum of two-branch products and the maximum smaller branch in BjDefinitions. The external inputs remain explicit hypotheses in this theorem. |
| L-44a52e4437c, L-c87c9f0069b | For one pair of unequal normalized affine forms, bound label disagreements through X by C X^(1−ε), some ε>0. A named instance uses 27t+1 and 54t+1. |
| L-4484e92a440, L-25a5b2502e3 | For the exponent B supplied by the affine theorem, bound either one fixed oriented count on [2ᵏ,2ᵏ⁺¹) by 2ᵏ/(log 2ᵏ)^B for all sufficiently large k. B cannot be chosen freely. |
| L-2277e840291 | Count adjacent label changes on [2ᵏ,2ᵏ⁺¹). A bound C·2ᵏ/k^(1/2+δ) for fixed δ>0 and all sufficiently large k suffices. |
| L-8dc7e01c77d, L-444620d5266 | Summability of 1/i over the positive indices violating one fixed orientation between 1+729i and 2+729i suffices. Another test sums 1/i over R(i), R(i+1), ¬R(2i+1). |
| L-f90404baec5 | For every integer K and lower cutoff choose Y beyond it with K·M(Y)^24 < Y^7, where M counts failed odd positive starts ≤Y prime to 3. |
| L-7cb372ef430, L-15d62e2097c | In one fixed class modulo a positive B, require liminf of failure count through N divided by N to be zero. Another criterion needs cofinally small actual basin variance on dyadic shells. |
| L-3796a9a06f2 | At clock h = 6⌊log₂Y⌋, make the fraction of starts 1 through Y with shortcut odd count ≥ 13h/25 cofinally arbitrarily small. |
| L-e943b4a1d4c, L-f14b95f821c | For ordinary, unaccelerated odd count Jₜ(x), force Σₓ≥₁ (x + 2^(20t)/2^(57Jₜ(x)))^(−2) to zero. One unbounded subsequence suffices since a limit is known. Its value is the sum of 1/x² over all failures. |
| L-86ea7d7a11a, L-f5a7f56ed8a, L-4fe3283b95a | A fixed finite bound on waiting for a successful start from every sufficiently large position of one arithmetic progression suffices. Uniform positive lower density of successes across every sufficiently long translated window also suffices. |
| L-b387a153953 | Bound every failing index on one ray 29 subprogression a+2ᵉ3ᵈt by one M. The ray is x ↦ 5004055690642+2972033482752x. |
| L-addae9c6d2d, L-b20c11ec2b8 | Supply the base 0<n<2^71 and force a first failed ray 29 parameter below 108593741014. Alternatively, verify all ray indices below M and force every completion model E to have fewer than M one-bits. |
| L-01e143e8450, L-4012c1a82e4 | A gap set of size ≤42 for each completion model on ray 29 suffices. A separate terminal sequence uses a bound ≤272. The two sequences must be kept distinct. |
| L-0c61364014b | For each completion model E on ray 29 find n,j with 0<n<2^9906 and n⌊E/2^258⌋+1=4ʲ. |
| L-8671c0a276f | Keep the actual W i H and nonnegative v. Require v(i)<1/256 cofinally and v(i)+W i H<1/256 cofinally with a suitable H. |
| L-b24f578952f | For every positive z supply M,D,j with all positive starts below M settled, z+1≤DM, at most M+1 even shortcuts through j and 2D·3^(odd count) ≤ 2ʲ. |
| L-576c34e853f, L-d123d06e86e | Pay Row314WeightedRepresentatives.Sparse 786436. Another theorem uses any M≥1769481 and the corresponding Sparse M. Changing M changes the earlier-comparison budget. |

## Structural alternatives that are easy to overlook

| ID or IDs | Remaining proposition |
|---|---|
| L-14bd7e493b3, L-2c392cae4e0 | R(v) and R(3v) imply R(6v+1) for all odd v. Equivalently, R(54t+40) implies R(54t+39) for all natural t. |
| L-fd52a1b3ec1 | At any violation of the short-return implication, find another with a meeting of the failed ends and a strictly smaller sum of actual first hitting times of the two successful starts. This is an inferred descent condition from the local paper. |
| L-2b2fcf1d0b3, L-5dd7ef0f88f | For all odd u show R(u) implies R(6u+1), or prove the reverse implication uniformly. |
| L-76d4fbd8ce1, L-08d579f1756 | R(9r) implies R(72r+7) for all positive r. Even the fixed family r=3t+2 on a tail suffices, by the affine argument in the review. |
| L-880d0cca47b, L-7b56cb3035a | For every positive q, R(638+729q) ↔ R(5744+6561q). The narrower Required version is sufficient too. |
| L-9a61f74fc75, L-4b29b6ba072 | For all t>0 put x=991+1458t and prove R(x) ⇒ R(9x). A different adjacent test uses y=1+729(87+128t), R(y) ⇒ R(y+1), omitting t≡179 or 223 modulo 256. |
| L-ed96fd5ed41, L-ef4aaa402da | For one fixed s and cutoff prove a fixed directed implication between R(1+3ˢn) and R(1+3^(s+1)n) for every n beyond that cutoff. |
| L-d295ee42932, L-b0e7cd45f48 | For one k prove Q(R,7570+288·2ᵏn) on all n. Taking k=80 and using the tail transport reduces this to levels 85 and 86 together. |
| L-5db2e24f686, L-ebabc91d2d4 | A different argument uses only level 85 or only level 86. For B=7570+9·2ʲ(2t+1), prove one fixed direction between R(B) and R(9B−1) for all sufficiently late t. See [review.md](review.md). |
| L-7c51e83f34a, L-0501a19cd0f | All starts 5004055690642+2972033482752t reach 1. Alternatively, all starts 50783581761269046346+64840882448303620272t reach 1. A local payment on a single ray is a different hypothesis. |
| L-2bb4bb41c6c, L-f8b35c25c7d | On one specified rank keep all Source, Purchased, and Below guards and prove Q at the actual parent. The three-gate successor adds an exclusion for Funded. Do not combine cuts from incompatible ranks. |
| L-6966d883930 | Prove absence of every Row314ResidualBuyerRank.Source. Read the full Source predicate, including its orbit-dependent guards. |
| L-585ef9e050a, L-09eae278a82 | StepOnS or StepOn Residual4. For the latter, take every shortcut-invariant P and every positive sparse buyer B passing Residual4. From TriplingAgreementBelowWith V P B infer Q(P,B). The universal quantification of P is essential to that version. |
| L-e7b6d6dfe59 | In SparseTowardSource.collatz_iff_towardSource, for every request and each parameter surviving the prescribed drops test, prove that if either physical arm reaches 1, its issuing source also reaches 1. This version uses the actual ReachesOne label. |
| L-84216ea6390 | Start with OneFamilyWholeBuyerUnion.residual_paths. Apply three general restriction lemmas in sequence to the predicate that is still live, preserving V. This removes settled buyers, path cases, selected 2828 buyers and the two additional arithmetic rays in the CSV. Overlapping deletions need no disjointness assumption. |
| L-a17a1722500 | **Cycle only.** Establish the integral-word exclusion for the displayed admissible words of length ≥3631. Combine with one escape criterion to get full Collatz. |

## Source coverage and limitations

[Sources](sources.csv) has 90,266 source occurrences, or 35,475 distinct texts after normalizing a UTF-8 byte-order mark and CRLF. The source populations overlap. The hash joins preserve the distinction.

| Input | Occurrences |
|---|---:|
| Public project Lean manifest, 16,325 of 16,325 listed sources matched | 16,325 |
| Local collatz/lean project, included dependencies, and other local collatz Lean | 7,878 + 385 + 1,264 |
| Lean members from both attachment registers through P826, including 3,717 L125 entries read from the original ZIP | 64,306 |
| Other workspace drafts matching Collatz terms, plus historic source files | 78 + 4 |
| Retired workspace area, 16 Lean files and 10 Lean strings inside JSON bundles | 26 |

The offline [archive register](archive.csv) covers all 51 items from the retired editor. Its Challenge and Solution concern the Round 52 carry factorization, a different statement. The main inventory uses the frozen public manifest, taken before the separate late addendum. The generated Community import list changed during retrieval. Removing only newer imports reproduced the original manifest hash exactly. For 425 entries with a different normalized hash the original bytes were checked separately.

[Crosscheck](crosscheck.csv) identifies ledger name matches and inspects local project imports reachable from each hosted root. The hosted LEDGER text stops on 15 December and trails the local copy. Four referenced tables do not appear in the public manifest, namely PowerTerminal13A, PowerHeightNineReverse, PowerHeightEighthTable and PowerCycleSteps. The checkout supplies them and closes the four import gaps in this source scan. Their identity to build-time inputs cannot be independently inferred. Among 2,139 hosted candidate rows across all scopes, 1,793 had neither a missing listed project import nor a marked project module in the scan. Another 272 needed at least one of those local files. In 74 cases an imported route or the root itself contained open markers. A module can contain unrelated open declarations. A module import does not show that a particular proof uses them. This is a file-level diagnostic only. It does not establish theorem-level axiom dependencies, the code in external packages, or the current server build.

- [Candidates](candidates.csv) records exact source headers in whitespace-normalized form. The source and line resolve collisions. For anonymous examples a number following # denotes the declaration line, not a globally reusable theorem name. The definition preview helps read the main predicates. Its lexical resolution of names, imports, section variables and local notation is approximate. Consult the exact source for overloaded names and active include or omit directives.
- [Occurrences](occurrences.csv) tracks 3,126 declaration and condition occurrences by normalized text and line. Join on normalized_sha to recover duplicate copies in the source inventory. [Definitions](definitions.csv) and [premise links](premise_links.csv) expand named predicates. [Bridges](bridges.csv) lists 311 atomic targets with unparameterized equivalences. A parent ID follows a composition back toward its conclusion. [Open routes](open_routes.csv) separates unresolved placeholders, including the nine old branch obligations. Partial methods without a direct identified implication are marked as support only.
- An implication row requires every premise in its statement, dependencies and applicable section context. In an equivalence with parameters, it suffices to supply one admissible choice and its conditions. A selected witness row binds the witness chosen by the theorem. A pointwise lift supplies the additional arguments for each positive input. A draft or an open route gives a possible proof shape that still needs checking. The source type indicates the selected representative, with hosted source preferred when available.
- This is a source census and a collection of substantiated inferences. The parser recognizes the two project obligations, ordinary and shortcut convergence, in-scope aliases, split conjunctions and important exact intermediates. I added first-failure, common-label, rank, and affine compositions. No finite list can exhaust arbitrary logically equivalent restatements, every substitution into a parameterized theorem or every combination of conditional reductions. Independent conditions may also escape lexical recognition under custom notation. Neither the automatic flags nor my ratings certify truth.

## Reproducing the audit

Run the scripts in this directory. The raw corpus and scratch database are private working caches. Reproduction requires the project checkout, the frozen manifest, the parent registers, original attachment cache and project-source database. The Python scripts only read Lean as text. On a fresh cache run `python extract.py`, then `python fetch.py` to retrieve missing public files, `python extract.py ../corpus/lean`, and `python supplement.py`. Then run `python snapshot.py`, `python filter.py`, `python catalogue.py`, `python crosscheck.py` and `python verify.py`. A later manifest can differ from the live endpoint. Check missing hashes before using a new run. The two small arithmetic replays are `python request_check.py` and `python dyadic.py`.
