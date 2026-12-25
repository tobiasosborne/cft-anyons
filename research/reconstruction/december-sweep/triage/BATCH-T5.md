# Batch T5 · charged operations, crossing loss and two-point separation

*Claude Opus 5.6, 25 December 2026. Slots 04b, 04a, 21, 22, all read in full. First reading only, no verdict. Records: [04b](04b.md) · [04a](04a.md) · [21](21.md) · [22](22.md).*

**Nothing in this batch constructs a passing rule.** Every positive theorem takes a supplied face with a unit gap, and mostly heat. The unconditional results are two no-gos (04b B13, 04a O, the latter relative to a compact set of summable rules), one fact on étale algebras (04b B6), a crossing loss for strict faces (21 Output 2) and charged operations at fixed microscopic times only (21 Output 2b).

## Ranked list

**GOLD** (I checked the crux by hand and found it sound, unless noted)

1. **04b B1–B5, B7a and 04a A–D, G′.** A charge below the **full** unit gap by a margin is reached from the vacuum by a contraction on less than half the ring. The threshold of PR165 and PR180 rises from $\frac12\Delta$ to $\Delta$, with the unit gap needed at the tested size only. Two independent proofs.
2. **04b B13.** Every self-turned positive rule near a neutral background fails PR151 on every doubling orbit, whatever the sign and size of the mixed blocks, if only the charged block $F_{11}$ is small. Extends PR171.
3. **22 S3.** With bounded heat only, limits of separated marks multiply and commute at short real times, for disjoint arcs of any length. Strengthens PR166.
4. **04a H, H′ with G.** Access to charges from a condition on the **unit** puncture alone. With heat, a unit gap, neutral access on exact halves and merely bounded charged levels, the joint gap follows. GOLD if the new use of PR168.8 survives.
5. **04a E.** Every direction in a band of charged levels below the unit gap is reached on one strict subarc, with a bounded right inverse.

**SILVER**

6. **04a N, with L and M.** Small entropy of the unit vacuum across small gaps gives the joint gap, the converse direction to PR184 CA2. Would be GOLD. The geometry of L is unverified.
7. **21 Output 2.** Crossing loss of the canonical fold weights is uniform for every strict face, without heat or gap. Settles one of the two missing parts of PR157.
8. **22 S4, S5.** Under the joint gap the overlap of TC7 is strictly below one at each fixed positive gap fraction. At zero gap it always equals one.
9. **21 Output 7.** One probability comparison in the unit vacuum gives an explicit charged gap. Sound, but its hypothesis probably fails at criticality, see below.
10. **04b B6.** Charges of nontrivial twist form a sufficient set.
11. **22 S7–S9.** Small windows carry no charged order, every arc gives access. Orbit-only twin of PR184.
12. **04b B7, B9, B11, B12, B14.** The theorem with less heat, with the unit gap in the even half-rotation sector, with a second difference of norms, and with a finite rank bound.
13. **04a F, G, J, K.** Conditional joint gap from access, removal of heat between separated operations from orbit heat only, and companions.
14. **04a O.** Near a compact set of summable rules no rule passes.
15. **21 Outputs 4, 5, 8.** Admissible term on all central blocks from one word inequality, transport of bounded tests, erasure from a first moment.
16. **22 Lemma P, S6, S1–S2. 04b B8, B10. 04a I.** Tools. **21 Outputs 1, 3, 6, 9, 10** serve 21.

## The five questions

1. **Threshold.** Let $\Delta$ be the scaled unit gap at $n$, with one heat bound $Q_n(r)\le\mathcal DH_0$ at one $r\le(1-\theta)n$, and $\ell_p(n)\le\Delta-\varepsilon$. Then a contraction on at most $(\frac12-\delta)n$ cells has two-point value at least $c_0$ at time $2n$, all constants independent of $n$. The $\frac12$ came from PR165 G2 bounding a mirror pair of the charged state by one. 04b replaces this by $B\le d_p\,1\otimes\operatorname{ptr}B$ applied after a high power, so the charge is paid for once, and gets $s_X^2\ge d_p^{-1}e^{-me/l}-e^{-m\Delta/l}$. 04a reflects a projection and loses no $d_p$. Both hold by hand. **Sharpness.** The method stops at $\Delta$. PR160 R3 gives a nearly matching obstruction for the endpoint statement, relative to a supplied seed. For the joint-gap conclusion it is undecided.
2. **Crossing loss.** The loss is proved, uniformly and unconditionally, for strictly positive faces with fixed bounds and for canonical weights. The **uniform weight** is not. The mixing test is logically much weaker than an operator inequality, but it compares the vacuum on **touching** sides with a product state. I expect it to fail as $\log n$ grows for critical faces. This is a heuristic and should be decided first.
3. **B13, exactly.** $u=\mathcal V\oplus w$, $\mathcal V$ a multiple of the unit, $w\ne0$, no mixed part in the cup, $uu$ generating. $F\ge0$, $S(F)=F$, blocks relative to $P_0\otimes P_0$ and $P_1\otimes P_1$. **Only condition:** $\|F_{11}\|\le a/31^2$ with $a\le(\lambda_n^{(0)})^{1/2n}$ for all even $n\ge4$, $\lambda_n^{(0)}$ the norm for the neutral block $F_{00}$. **Conclusion:** $\|T_{p,n}\|\le\frac9{16}\lambda_n$ for every $p$ with $\operatorname{Hom}(\mathsf Fp,1)=0$ and every even $n\ge4$. Hence PR151 fails on every doubling orbit, with no heat assumed. **Neighbourhoods:** the ball $\|F-F_0\|\le c_0/1000$ if $F_0\ge c_0P_0\otimes P_0$, and some open neighbourhood of **every** neutral background with one nonzero transfer, kernels included.
4. **Cut-off drafts.** Both files are complete notes, with a proof for every stated output. `04a` has fourteen sections, outputs A–O. Its last headings concern an idea that is not in the file. `22` has S1–S9 and Lemma P. Open is only the case of sublinear positive gaps. Neither has a closing self-audit.
5. **Construction.** None.

## Twins and neighbours

- **04a and 04b** agree on the main theorem by independent cruxes. 04b is shorter and more explicit, and adds B6–B14. 04a adds the whole band (E), neutral criteria (H, N) and heat removal (J). Merge.
- **PR184** (joint gap ⟹ access) is matched independently by 22 S7–S9, on one orbit. **04a N** goes the other way. Together, given heat and a unit gap, the joint gap would be nearly equivalent to an entropy condition on the unit vacuum. Mind the sizes: PR184 concludes along multiples of eight.
- **PR183** (lost gap ⟹ a fixed probe with long-range order) has no counterpart here and is not superseded.
- **PR184 RH2, 04a J, 22 S3** are three versions of one fact. RH2: joint gap, whole tensor, linear rate. 04a J: orbit heat only, one product, Hölder rate. 22 S3: orbit heat only, operator identity and commutation, no rate. A single statement from orbit heat for the whole tensor is the natural goal.
- **PR181** turns any joint-gap conclusion at arbitrarily large sizes into all late sizes, under its unit hypotheses at all late even sizes. This applies to 04b B7a and 04a G.

## Conflicts

None between the drafts. One tension: 21 treats a neutral comparison of adjacent sides as a plausible criterion, while 04a H compares two states on the **same** half ring, and N uses gaps of positive fraction. I think 04a has the better-posed hypotheses. Within 22 the sublinear alternative of S2 is excluded by its own S8.

## Ideas across the batch

- **Reduce the charged gap to the unit vacuum.** 04a H, H′, N, 21 Output 7 and 22 S2 all do this. The best next question: which neutral condition on a constructed rule can be checked?
- Pay the factor $d_p$ once, after a high power (04b). Reflect projections, not states (04a).
- Put adjoint tests in the same two clusters (22). This removes length restrictions.
- A microscopic loss can bound a macroscopic average (21).
- Product tests suffice for uniformly approximable functionals (22 Lemma P).

## Proposed review order

1. 04b B1–B5, B7a with 04a A–D, G′. Compare with 09a, not read here. Include 04b B6.
2. 04b B13, against other extensions of PR171.
3. 22 S3–S5, as additions to PR166 and PR169.
4. 04a E, F, G, H, H′, with 04b B7.
5. 04a J–N, attacking L ⟨1⟩2 first.
6. 21 Outputs 1–5, after a decision on the mixing hypothesis of Output 7.
7. 22 S6–S9 merged into PR184. 04b B8–B12, B14. 04a I, O. 21 Output 8.

## Not checked

The geometry of 04a L. The count in 21 Lemma 2a. PR166 DP1 as used in 22 S3 ⟨1⟩6. The redrawing in 22 S8. Imports were read where the crux leaned on them, not everywhere, as each record says.
