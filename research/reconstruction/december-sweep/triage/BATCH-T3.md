# Batch T3 · heat bounds, the finite-size energy and entropy

Reader: Claude Opus 5.6, 25 December 2026. Slots 03a, 03b, 07a, 07b, 19, 25, all read in full. These are first readings, not verdicts. What was hand-checked is listed in each record.

**In short.** Nobody proves bounded heat, and nobody refutes it. The batch gives four independent proofs of a uniform power saving, one route to Problem A of PR170 closed, two new exact or near-exact reformulations of bounded heat, and one clean consequence of bounded heat for the vacuum. The four cut-off drafts are essentially complete files and hold most of the best material. I found no fatal error in any draft.

## Ranked results

| # | Result | Slot | Grade | Crux |
|---|---|---|---|---|
| 1 | **Erased gates.** For every nontrivial category a compact family of strict self-turned faces has limsup_n sup_F X_n > 0. So X_n ≤ K/n fails uniformly, and Problem A cannot be reached through the open chain | 07a §7 | GOLD (no-go) | confirmed |
| 2 | **Heat without a threshold.** On a full progression, bounded heat ⇔ sup_n S(π_n) < ∞ for the unit thermal state π_n of the n×n torus ⇔ two short-packet numbers Δ_n, i_n bounded | 03b B6, B7, B9, B10 | SILVER+ (borderline GOLD) | confirmed, strip identity imported from PR169 |
| 3 | **Logarithmic entropy of the vacuum from heat.** Δ_hS_N ≤ U at every size, hence S_N(l) = O(1+log min(l,N−l)). PR176 has √l | 25 E5b | SILVER+ | confirmed |
| 4 | **Neutral criterion.** κ ≤ B and a bounded count of *unit* levels up to a fixed margin above the bulk line, on a sparse set of sizes, give heat in all charges | 19.1 | SILVER+ | confirmed |
| 5 | **Sharp orbit counterexample.** Turned spectra on one doubling orbit with κ = B, simple joint top, joint gap above κ and unbounded heat | 19.3 | SILVER+ | confirmed |
| 6 | **Large information cannot hide**, relative to a thermal reference with a summable separated expansion, which heat supplies | 25 E4, E5 | SILVER+ | confirmed |
| 7 | **Power saving.** κ_n, w_n and the log four-square ratio are O(n^{9/10}) uniformly over strict faces | 03b B1–B5 (also 03a n^{15/16}, 07a and 07b n^{19/20}) | SILVER | confirmed |
| 8 | Logarithmic heat at the borderline gap, and exponents with a shortfall (sharp at the borderline) | 19.6, 19.11, 19.12 | SILVER | 19.6 confirmed |
| 9 | Heat from finite-parameter approximation of half-ring words (Borsuk–Ulam), and from one correlation signal | 19.4a, 19.8 | SILVER | 19.4 and 19.7 confirmed |
| 10 | Logarithmic mutual information from a floor, an upper bound on κ and a variance test (V) on finite thermal squares, then correlations and nonabelian local algebras | 25 E2, E3, E6–E11 | SILVER, conditional | E2 confirmed, E7–E11 not checked |
| 11 | DR2 coefficient of order n² at the original power for one fixed strict face. Pressure kink inside the self-turned cone | 07a §§8–9 | SILVER | followed |
| 12 | Open-square brackets t² ≤ e^{fn²} ≤ Z_1(n,n) ≤ C P², and the sufficient test P ≤ Kt | 03a §7 | SILVER as inequalities, ORE as a route | mostly confirmed |
| 13 | Independent confirmation of PR182 T0–T4 | 03a §8, 03b B8 | SILVER as evidence | followed |
| 14 | Weighted corner contraction, uniform in the spectator. Nonvanishing and a finite bulk for every nonzero F = S(F) ≥ 0 | 07b W, N | SILVER lemmas | W confirmed |

## Answers to the coordinator's questions

1. **Are the sublinear bounds one mechanism?** Yes. All four use the folded eigenvector with M ≥ χχ* (PR182 T1), the exact 45° change of grid, corner squares kept instead of paid for by d_u^j, rectangle norms readable in both lattice directions, and a recursion over scales. 03b has the best exponent and the simplest inequality, (n+2j)p_n ≤ log L(n,2j)+log L(j,j)+const.
   - **New?** Yes against the reviewed register, where only the linear bound exists (Λ_n − fn nonincreasing). PR182 T4, unreviewed, has n·2^{−√log n}.
   - **Useful downstream?** PR151, PR156, PR157, PR162 and PR165 need O(1) and gain nothing. It does have one real use: 07a §7 needs w_n/n → 0 uniformly over a family. It also makes Λ_n/n → f with an explicit uniform rate, and by PR176 ES2 bounds the line entropy per cell by O(n^{−1/10}).
   - **Obstruction to O(1).** All agree: a cost per doubling at sharp corners, summed over scales. My estimate is that this recursion cannot do better than about n^{0.89}.
   - **Exact form (03b).** Fix even k ≥ 6, n = kℓ, and cut the ring into k packets of ℓ cells, with A and B neighbours and C opposite A. In π_n = T_{1,n}^n/Z_1(n,n) put Δ_n = H(A,B)−H(A) and i_n = I(A:C). Bounded heat on all even sizes ⇔ sup Δ_n < ∞ and sup i_n < ∞. A log n in H(A) is allowed.
2. **PR182 T0–T4.** Both provers **confirm** them, by different cuts. 03b improves constants (3j for 4j, 6i for 8i). 03a and 03b both supply the endpoint N = 4 in T3, which PR182 passes over. T4 is superseded by the power saving.
3. **Cut-off drafts.** 07a: complete, unreported no-go. 07b: complete proof of a weaker power bound with a good lemma. 19: complete, was testing its counterexample on a full progression. 25: complete through E11, with an outdated introduction. None has a proof missing in the middle.
4. **Bounded heat for faces with an active category?** No route yields it. The nearest are criteria (19.1, 19.4a, 19.8, 03b B7), all unverified on any face. No counterexample to uniform heat over strict faces either: 07a's family breaks X_n through the open chain only, and 19.3 and 19.12 are spectra, not faces. In 07a §§7–9 the category is a spectator, which is legitimate for a counterexample but says nothing about active charges.
5. **Does 25 derive (R)?** No. It bypasses (R): floor + κ ≤ B + (V) ⇒ I ≥ c log(a/g) − C. (V) bounds variances of one averaged observable per scale on finite thermal squares. It is unverified.

## Twins and conflicts
- **03a and 03b**: no conflict. 03b is stronger in exponent and has the equivalence. 03a has a constant depending on d_u only, covers singular faces explicitly and has the open-square test.
- **07a and 07b**: no conflict. The same bound. 07a adds the no-go, 07b the weighted corner lemma.
- **No contradictions** anywhere in the batch.
- **A register point, independent of these drafts.** PR162 lists as unknown whether a non-summable orbit with unbounded heat exists. Reviewed PR158 P2 already appears to supply one for abstract orbit data (κ_n → ∞), and 19.3 supplies one with bounded κ. The sentence needs a scope.

## Ideas worth keeping
- Entropy S(π_n) in place of the trace q_n(n): no threshold, no dependence on 𝒟 in the statement.
- Bounded information across proportional gaps + concavity ⇒ logarithm (25 E5b). Compare 03b B10.
- Spending one relative-entropy budget over many scales with one fixed reference state (25 E3).
- Closed rings only: an open chain can wet into another phase near a first-order point (07a).
- Compactness of half-ring operations as a source of heat (19.4a), with 25 E5 as a near-converse.
- Correlation curvature as a certificate of heat (19.8).
- Corner state q_s and corner number μ_s (07b W).
- **A next target.** Prove sup Δ_n < ∞ and sup i_n < ∞ for strict faces, or find one strict family where S(π_n) is unbounded. Test 19.3 on a full progression: if it survives there with κ bounded, no argument from closed traces can derive heat from bounded κ.

## Proposed review order
1. 07a §§7–9 (no-go). Input w_n/n → 0 from unit 4 below.
2. 03b B6, B7, B9, B10.
3. 25 E4, E5, E5b.
4. Power saving: 03b B1–B5 as the main text, with 03a's d_u-only constant and 07b's N and W. PR182 T0–T4 can be closed with it.
5. 19 §§2, 3, 6, then §§4 and 7.
6. 25 E2, E3, E6, then E7–E11 after an edition.
7. 03a §7 and 19 §§5, 8–10.
