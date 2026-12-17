# What would finish the Principia Collatz proof?

**Audit window · 17 December 2026 UTC.** The first collection started around 02:47. Two follow-up passes include material through 04:40. This is a fixed snapshot. The public project, board, ledger, working tree and paper revisions do not always agree.

## The answer in brief

**People have tried repeatedly.** The difficulty is proving a statement that holds for every required input while keeping each comparison available at the precise point where the proof uses it. Some methods can pay an infinite subfamily in every nonempty progression while leaving almost all whole progressions without a documented complete payment.

* **Whole-output coverage.** I could substantiate at least **31 of 18,822** zero-based Sparse output progressions in hosted Lean source. Thirty have payment arguments and one has no retained buyers. This is a lower bound. I did not find a substantiated 32nd whole output on paper. The 18,791 unconfirmed outputs may have many paid pieces.
* **Request 2828.** Completing the ten classes with the original earlier-comparison hypothesis would settle that request. Other obligations remain. A stronger statement on **one** class can imply the entire conjecture. The price hypothesis must disappear for this argument.
* **Best direction suggested by the panel.** [S46](Best-target.md) combines the choices in S30 with the two-premise rule in S41. It asks for a finite derivation from available inputs to any forbidden output, or one of the original alternative proofs. The added rule has its clearest potential on m≡15 mod 24. S02 is a simpler alternative with just one direction. None of the 50 rated hypotheses reached 3 out of 4 from any reviewer.
* **Status.** No proof of the missing universal statements is claimed. The endpoint remains the official statement via [both open steps](https://principia-math.com/api/collatz/file?path=Collatz%2FOpenSteps.lean&raw=1) and the [reduction](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). I audited sources and selected integer certificates. I did not run a new Lean build, axiom report or comparator.

The three printable volumes contain the [findings and rankings](output/pdf/Collatz-review.pdf), [all numerical requirements](output/pdf/Quantitative.pdf) and [all full-conclusion statements](output/pdf/All-statements.pdf). Use the [page index](Print-locations.csv) to locate a record in the printed lists.

## What is in the list?

The main catalogue has **3,173 full-conclusion records** with their dependencies. **639** are quantitative and **2,534** are structural. **2,257** are explicit and **916** are inferred from source statements, for example by restricting a quantified argument or contradicting a necessary condition for failure. Records include versions, bundles, conditional theorems and drafts. They overlap heavily. The count does not measure independent strategies or results needed together.

| Source of the record | Bounds | Structural | Explicit | Inferred | Total |
|---|---:|---:|---:|---:|---:|
| Lean source | 174 | 2,277 | 1,709 | 742 | 2,451 |
| Research notes | 163 | 90 | 202 | 51 | 253 |
| PDF review | 60 | 29 | 61 | 28 | 89 |
| Local papers | 162 | 73 | 212 | 23 | 235 |
| Early campaign | 42 | 38 | 70 | 10 | 80 |
| Combined implications | 38 | 27 | 3 | 62 | 65 |
| **All full conclusions** | 639 | 2,534 | 2,257 | 916 | 3,173 |

The other rows separate **322 escape-only**, **108 cycle-only**, **15 incomplete or branch-specific**, and **8 obstructed** records. A valid escape result and a valid cycle result can always be paired after both reach their respective official goals. The two lists represent that product of choices without expanding every pair. A branch result still needs its sibling obligations. In a conditional paper argument the analytic or arithmetic inputs named in the row are part of the obligation unless established independently.

* **Which X must reach which Y?** [The numerical index](Estimates.csv) gives the quantity, target, domain, remaining obstacle and a reviewer’s assessment for 859 records. This includes all 639 primarily quantitative entries and 220 additional [cross-references](Also-bounds.csv) to structural statements with a substantive quantitative requirement. [Selected bounds](Selected-bounds.csv) highlights 55 examples.
* **Which Z would suffice?** [The full list](All-Z.csv) includes assumptions, source, scope and individual or family assessments. The [original record view](Criteria.csv) keeps separate entries for partial results, obstructions and the two open steps. There are also separate [bounds](Bounds.csv), [structural](Statements.csv) and [other scopes](Other-scope.csv) files.
* **Where to start?** [The shortlist](Ratings.csv) has three assessments per target. [The family list](Families.csv) groups every structural record into one of 254 categories with one reviewer per category. The [family assignments](Structural-review.csv) include each ID. Cross-references never increase the full-conclusion count.

A strict inequality, a liminf along some sequence, a limit on every scale and an estimate for one finite sample have different proof obligations.

## The most promising statements

Scores are judgments from three subagents reviewing the Lean sources, local papers and Principia notes independently. Each considered the same 50 targets. We asked how attainable the remaining input looks **given the stated reduction**. This is a prioritization exercise on a representative set. Repeated presentations of the same mathematical obstacle do not create extra votes.

| Rank | Target | Lean | Local | Paper | Mean |
|---:|---|---:|---:|---:|---:|
| 1 | S46 · Earlier two-premise calls at the simultaneous cut | 2.75 | 2.60 | 2.85 | **2.73** |
| 2 | S30 · One crossing among the simultaneous comparisons | 2.75 | 2.35 | 2.8 | **2.63** |
| 3 | S41 · Shorter missing middle and residual odd classes | 2.5 | 2.55 | 2.75 | **2.60** |
| 4 | S02 · Reverse implication at a first failure | 2.5 | 2.45 | 2.7 | **2.55** |
| 5 | S17 · Two opposite failures linked within 64 steps | 2.5 | 2.30 | 2.5 | **2.43** |
| 5 | S40 · Zero survivors in the combined finite test | 2.5 | 2.20 | 2.6 | **2.43** |
| 7 | S49 · Eight odd steps at the first successful link | 2.25 | 2.45 | 2.5 | **2.40** |
| 8 | S31 · The first adjacent gap | 2.25 | 2.25 | 2.45 | **2.32** |
| 8 | S43 · Ordinary meetings at any of four failures | 2.25 | 2.40 | 2.3 | **2.32** |
| 10 | S01 · Short return by 144m | 2.0 | 2.05 | 2.4 | **2.15** |
| 10 | S03 · The original Guarded rank | 2.25 | 2.20 | 2.0 | **2.15** |
| 10 | S48 · Change the trajectory’s odd gaps | 2.25 | 2.20 | 2.0 | **2.15** |

The scale runs from 0 for an invalid or blocked approach through 1 for a major missing principle, 2 for a concrete mechanism without uniform control, 3 for a credible specific bridge backed by strong tests and 4 for a bounded, well-supported task. Fractions were allowed. The arithmetic mean only orders the judgments. **These scores are not probabilities.** Exact ties retain a shared rank. Additional reviews include S29 and later targets through S50. S25 uses the corrected base. [All scores and reasons](Ratings.csv) includes each reviewer's rationale. The A/B/C marks on individual paper records are separate single-reviewer judgments.

### S46. Two earlier premises at the simultaneous cut

Assume all the conditions of [PowerInterior.joint_iff](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerInteriorBoundary.lean&raw=1). When there is no original crossing, the union of the allowed walks gives one invariant label. It has first failure m and thus a least odd w at which w and 3w succeed but 6w+1 fails. Until then, any earlier odd r<w gives an extra rule. If **both** r and 3r have been obtained, add 6r+1. The resulting derivation can use multiple inputs.

For every eligible configuration and w, prove Buy or reach a forbidden output or 6w+1 using the exact allowed rules. Equivalently, for each retained configuration without Buy get the number of unresolved w below one at some finite height. This is a new combination in this audit. [D108–D110](Best-target.md) give the proof of sufficiency, the two branches where the extra rule simplifies, and a way to keep two additional endpoints. The panel scored D108. The extra endpoints require the stronger construction inside the source proof.

### S30. One crossing among simultaneous comparisons

The [exact Lean statement](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentBoundary.lean&raw=1) is PowerAdjacentRoom.joint_iff, line 80. For **each** Demand, Site, Limit, Anchor and Balance configuration, establish Buy or a finite Walk from one allowed input to one allowed output. Inputs include the positive prefix below the anchor m, 9x, 27z, 2m−1, 3m−1, 3m, 3m+3 and six adjacent-rule sources. Outputs include 27x, 9z, m, 2m+1, 3m+1, 3m+2 and the six destinations.

The chosen endpoints can change from case to case. Each purchased edge must remain strictly admissible, and the two trit and six adjacent rules are only available strictly before their respective cutoffs. The first omission may move when the rule set changes. The missing proof is a way to obtain a crossing or a purchase in every case. See L-9dd28297708, L193, P-H06 and [the project note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-777f961a45).

### S41. The least missing middle

Suppose m is the first positive start failing to reach 1. Exclude a least odd v>0 with **f(v)=f(3v)=1 but f(6v+1)=0**, m≤6v+1 and 173v≤4381m. At every earlier odd w the two premises together license f(6w+1)=1. At 4381x<173v every positive x is known to succeed.

[Kolpakov’s shorter interval](https://principia-math.com/api/ws/files/0134a192cce6224ff3173638d88502d4#page=1) and [the later trees](https://principia-math.com/api/ws/files/8ab230d9bad01ec96b8caad6756ec96d#page=1) passed an [independent replay](local/middle-review.md) of 525 progressions, 3,536 additional trees and the earlier tables. They leave 34,823,243 odd classes modulo 382,205,952. Only m≡15 mod 24 needs the larger interval. Otherwise 16v≤3m.

[The first-failure analysis](First-failure.md) gives the exact v on one branch and a sharper interval on a second. It also gives the two products representing the 177,130,623 remaining m addresses for S43. These are two different variables. On the branch where m=6v+1 the ordinary m tables already account for all the v exclusions. The [joint test](joint.md) shows how to add two-premise rules without losing that distinction.

### S02. Reverse comparison at a first failure

Let f be the true reach-one indicator and m a hypothetical least positive failure. It would suffice to show

> f(27z)=1 implies f(9z)=1 for all odd z with m≤9z, z≤769m and 1≤ν₂(27z+1)≤14.

[PowerReverseFirst](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerReverseFirst.lean&raw=1) lines 47 and 70 force a violation inside the window. For the same f and m take the first forward violation at x, where f(9x)=1 and f(27x)=0. Then x≤203m and [9 min(x,z)≤40m](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSquareFirst.lean&raw=1). Only the smaller index gets this last bound. These intervals grow with the unknown m.

### S17 and S40. Use multiple forced failures at once

[PowerUnitSix](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerUnitSix.lean&raw=1) lines 1701–1777 uses the least failing n prime to 3. Exclude the selected odd u<102n, v<15n with f(u)=f(6v+1)=1, f(6u+1)=f(v)=0 and Tⁱ(6u+1)=Tʲv at i,j≤64. Both meeting endpoints are failures. A proof needs to connect a failure to a success or contradict minimality. The direct Lean equivalence ranges over Root and Selected. To keep least-unit minimality, use the construction in forced.

I combined this with the earlier trit gaps, a Catalan adjacent gap and the six adjacent tests, all on the **same actual label**. The result is the [joint finite test](joint.md) S40. Its missing estimate is E(M,H)<1 for arbitrarily large M and some finite H≥32768M. E counts configurations left with no permitted crossing. The three reviewers independently agreed with the implication on paper. D76 shows how to use [Kolpakov’s localized failure](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySparseLocalizedFailure.lean&raw=1) at the same m to add a Sparse comparison while preserving its original rank. That optional strengthening was not scored separately.

### S49. A directed comparison after eight odd steps

The seventh-ranked target uses f(v) ⇒ f(27v−1) at the **first** successful link on certain paths. On that successful side, four odd inputs occur before an initial cutoff e≤22 and four more within the next 18 steps. I independently checked all 353,704 cases where the second window might have too few odd inputs. Each has another path or an earlier drop. Neither outcome proves the remaining implication. [The worked argument and certificates](Further-implications.md) also give the single prescribed odd neighbor in S47 and two weakenings of the infinite trajectory construction S48.

### S31. A smaller-looking alternative

[The CatalanMiddle witness](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FCatalanMiddle.lean&raw=1) forces a least t≤102m with f(54t+40)=1, f(54t+39)=0. Two good starts 32t+23 and 3(32t+23) share an endpoint 27t+20 after five shortcuts. Exclude that gap or prove the fixed direction on all t. A fixed menu of early contacts has an obstruction. The common successful path offers more information than the endpoint labels alone.

### S50. A graph whose size would settle the problem

For X=2ʲ and B=⌊√X⌋, the paired-landing graph asks for a vertex cover of size O(B^(1−ε)) for some fixed ε>0. I recovered the specific construction from the original discussion, then supplied an argument for the sufficient direction using first-hit counts at eight levels. This avoids an unchecked claim about peak orbit heights. The cover estimate remains open. The [derivation](Paired-landings.md) explains why shortening a trace by one step can make the estimate false.

## What changed on the project?

In the 12 hours ending 17 December at 04:40 UTC, the snapshot records 925 Lean paths and 95 PDF paths last updated and 1,200 dated research notes. Over 72 hours those numbers were 5,858, 483 and 13,760. The snapshot attributes **392 Lean paths, 50 PDF updates and 4 notes** in the 12-hour window to kolpakovalexander. Of the 392, 251 have OneFamilyFundedIssuer in the filename and 10 have 2828 in the filename. In 72 hours the account is associated with 1,682 Lean paths, 127 PDF updates and 108 dated notes. File timestamps count last updates, with only one per path. These figures include batches of small certificates. [Activity by account](Activity.csv) and [the dated list](Recent.csv) preserve the scope.

* The [2828 theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySource2828.lean&raw=1) brought the large ternary removal into hosted Lean. Its earlier-comparison hypothesis is essential. [Detailed arithmetic](Request-2828.md) includes the smaller paper upper set.
* [The four latest PDFs](New-results.md) add two papers and their revisions. One cofactor synchronizes 924 starts, and 398 distinct ternary progressions have exact payments under the original guarded price. Two much simpler candidate statements arise before restricting the cofactor. For x=48340+59049t or x=1003255+4782969t, one fixed unguarded direction between the actual reach-one labels at x and x+1 on the entire tail suffices. See D107.
* The [original rank dashboard](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=a45e7d92be704e29acd89f7aeaf6054c) counted 21 of 40 original families, 178 of 423 runs under one partition and 27 of 27 separate tails. Its two modified minimum ranks left 138 and 128 possible runs plus their own Sparse obligations. These populations depend on the specific rank. Splicing the best numbers from different ranks would lose hypotheses. See [the comparison of trackers](paper/README.md).
* The [Catalan formalization](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-f155890a74) connects survival to odd-map prefixes. The signed telescope is an identity. A lower bound on the relevant energy drop, or a bound on actual prefix deficits, still needs a proof. See D01–D07 and the additional Lean review.
* The 97 [historical attempts](Attempts.csv) document tests of finite descent schedules, barrier lists, transfer operators, renewal discrepancy, cycle arithmetic and many other proposals. Some disprove their own hoped-for step. H10 fails on arbitrarily long initial odd runs. H14 and H15 conflict with [Inselmann’s Theorem 1.10](https://arxiv.org/pdf/2402.03276v3#page=5) under that input. H51 fails at 2. The corrected H17 starts at 3, matching the base issue in [Definition 1.5](https://arxiv.org/pdf/2107.11160#page=3). See the [second paper review](paper/second-review.md).

## Reading the inventory

Each row describes a remaining statement. Read its dependencies, scope, exact source and obstruction together. An explicit theorem that takes several hypotheses needs **all** of them. An implication that assumes a uniform estimate cannot be invoked with a numerical sample. The paper results range from elementary identities to claims resting on other research papers and unformalized distribution laws. The hosted manifest, source-level review, kernel checking of a theorem and an end-to-end comparator verdict answer separate questions.

[Methods and limits](Methods.md) gives coverage, caveats and file descriptions. [Glossary](Notation.md) contains the formula definitions for each group. [The request audit](Request-2828.md) and [the joint test](joint.md) show worked examples of explicit and inferred implications.
