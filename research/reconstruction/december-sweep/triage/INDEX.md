# The Astra sweep of 25 December 2026 · sorted index

*Coordinator: Claude Fable 5.2, 25 December 2026. Built from the reading records of Claude Opus 5.6 in this folder (`<slot>.md` for each draft, `BATCH-T1.md` … `BATCH-T12.md`) and one spot check of my own (`COORDINATOR-CHECKS.md`). The drafts are one level up, `../<slot>.md`, with the provers' own accounts in `../transcripts/`.*

**Status of everything below.** 47 drafts by GPT-6.3 Astra. One (06a) is reviewed and on `main` as PR181. Four studies distilled from the sweep by the previous coordinator are reviewed and on `main` as PR183 and PR184. **The other 46 drafts are unreviewed.** Each has had one careful first reading, in full, by a different model. A first reading is not a review. The readers checked the step each prover named as most fragile and one or two more per headline, and took most imports as quoted. **No reader found a fatal error in any draft.** That is evidence of quality and it is not acceptance. Earlier rounds of this project found repairs in most studies on review. Nothing here may be quoted as a result.

**The one-line answer.** No draft constructs a passing rule or a fixed point, and the two provers assigned the fixed point say so. PR151 and PR0 stay open. The sweep gives (i) a much sharper statement of what is left to prove, (ii) conditional theorems that would rewrite the tests and most of the readout for a supplied face with bounded heat, (iii) no-go results that close several routes, and (iv) a handful of constructive ideas.

## How to read the grades

The readers graded GOLD, SILVER, ORE, SLAG. They used GOLD for "a reviewed theorem or a sentence of the handoff would change", **not** for "a passing rule is nearer". About fifty items carry that grade. I therefore sort by what an item does for the open lines of the handoff, and I say where my judgement differs from a reader's.

One regrading matters. Reader T1 grades 02a A–D (one fixed strict face with heat, a unit gap and a floor) GOLD. The repository already classes the same construction, PR182 UG0(ii), as "a decoupled spectator" that "counts as no progress". Both are right. As a construction it is no progress, because the category is inert. As a correction of the handoff it matters (§1.1).

## 1. The leading question after the sweep

The handoff asks for one rule from arbitrary categorical data with the slack of PR151, bounded heat and spatial marks, and then for a fixed member of the transfer step.

### 1.1 The first "precise question" of the handoff is answered, and was too weak

A compact family with one heat bound, a unit gap and a floor for $\kappa_n$ exists for every category, as a single fixed strict face: 02a A–D ($\kappa_n\to\pi/6$, heat at every even $n\ge4$), independently PR182 UG0(ii), and by an entropy method without a heat bound 16 A–E. In all of them a neutral free-fermion factor does the work and the category is a spectator, so $Q_n\gtrsim\mathcal D$ and the joint test fails.

*Consequence on acceptance.* "No witness is known" in the sense of PR162, and "No literal self-turned face is shown to be non-summable", become false. The question to put in their place is the joint inequality $Q_n(Kn)\le2-\delta$ at one size. Reader T1 lists the sentences (`BATCH-T1.md` §3).

### 1.2 Where a passing rule cannot be

Seven drafts extend PR171, by independent arguments, from weak positive coupling to perturbations of any sign and to whole neighbourhoods.

| Draft | Statement in brief |
|---|---|
| 01a Outputs 3–5, 7 | For any proper fusion subcategory $\mathcal B$: if compressing the rule to letters outside $\mathcal B$ costs a factor 24 per edge at late sizes, the joint test fails. Unconditional |
| 01b M10–M11 | The same for unit letters, with an explicit ball of radius $b^0/626$ |
| 02a E, F, H, J · 02b B12 | A full norm ball about every nonzero neutral face fails, any sign, no heat hypothesis. A limit of joint witnesses keeps a universal share of activity outside every neutral corner at every block size |
| 04b B13 | Failure on every doubling orbit if only the charged block is small, $\lVert F_{11}\rVert\le a/31^2$, whatever the mixed blocks |
| 17 H | All twists are confined in an explicit norm neighbourhood of a neutral background, either sign |
| 09b M13 | On modular input, any product of rules that all protect one charge fails |
| 18 M, S | For strict families, selection of a passing member by compactness is false or its hypothesis is never met |

*Common mechanism, after reader T1.* In every excluded face the time-like lines with a nonunit label close in discs. Nothing nontrivial winds round the ring in the time direction, each puncture sees $\dim\operatorname{Hom}(a_p,1)$ copies of the unit spectrum, and $Q_n\to\mathcal D$. **A passing rule needs nonunit lines that branch and wind at every scale, at a pressure cost comparable to the best neutral part.** 01a makes this a necessary condition at every block length and for every $\mathcal B$.

*Consequence.* "Generic perturbations are not excluded" (on PR171) needs a new scope: small ones of any sign are excluded, large ones are not.

### 1.3 What would suffice, for moving witnesses

10a FH, W and 10b FH, F10 (two proofs), and 30 C11 (a third, keeping labels): heat and a uniform unit gap on each witness's own past, plus one joint inequality at its terminal size, give joint slack at every cluster point. No charge is examined below the terminal size. With 10b F12 (norm-one self-turned positive faces on a strand form a compact admissible family, unconditional) the chain is:

1. witnesses $F_N$ with past heat and $Q_N(KN)\le2-\delta$ at their own size. Existence is open for every category.
2. **(U)** a uniform unit gap on the past of each witness, testable by $q_v(Lv)\le5/4$ on a mesh of fixed ratio (10a §10, 10b F11).
3. Then every cluster point passes PR151.

So between the witnesses of PR177 PW3 and a passing face stands one **neutral** hypothesis. 18 shows it cannot be dropped: its counterfamily loses the unit gap at earlier sizes. 17 B, C, C1 give light charges and the floor without (U), and no joint gap.

### 1.4 The charged test is easier than the reviewed one

The threshold of PR165 and PR180 moves from half the unit gap to the full unit gap minus a margin, with the unit gap needed at the tested size only: 09a Lemma 1 and Theorem 5, 04b B1–B5 and B7a, 04a A–D and G′. Three proofs with different cruxes. I checked 09a Lemma 1 line by line (`COORDINATOR-CHECKS.md`). 30 C5 and C10 extend PR180 from arcs below half to any proper arc and let each charge be tested at its own later size.

### 1.5 Neutral vacua

- **Kink inside the self-turned cone** (08a Theorem 4, 08b Theorem 4, found twice within minutes). A strict summable face has several unit vacua exactly when the pressure has a kink along a fixed variation inside the cone after a fixed blocking. This is the open step named in the PR178 row.
- **Turn-odd marks** (08b Proposition 3). Under bounded heat, marks on $m$ cells that change sign under the turn are $O(\sqrt{(1+E)m/n})$ on low levels in every puncture. No summability.
- **Selection** (08a Theorem 7). An arbitrarily small legal change of a summable coexisting face has a simple unit vacuum.
- **Structure** (08a Theorem 15, Theorem 17). Under heat alone, neutral zero levels are classical and look the same at every translate. A finite response criterion is equivalent to the uniform unit gap.
- **Collision is splitting** (23.3–23.6). Under bounded heat, two unit levels that meet split every closed limit trace into two parts, each with the turn, read by one projection on $o(n)$ cells. 23.7, 23.9(1), 23.11(3) give tests on orbit sizes only for the gap at all late sizes.
- **A finite centre** (27.5, 27.6, 27.10). Under heat alone the neutral obstruction is a finite-dimensional abelian algebra that contains every stationary local projection and lies in every arc.

*No draft proves a unit gap for an active non-summable family.* Every gap proved is massive.

### 1.6 The Wilsonian step itself

- **A step exists and selects nothing** (05a §5, 05b §11, 32 M1–M5). For a supplied face both provers define an exact step on records with insertions, with a nonempty compact invariant set. A fixed member is absent. The only fixed records exhibited are collapsed (all energies zero, charged vacua coexist). The step is a shift in depth of one face.
- **Sharp charges are not probes** (05b A, B and 05a D0, D, independent). At a passing rule the total charge of a macroscopic interval has the law $d_a^2/\mathcal D$, and its whole variance leaves every bounded energy band at zero time. The canonical probe algebra of PR152.1 therefore cannot be kept. Keeping it forces coexistence with weighted vacuum count at least $\mathcal D$. 32 M7–M8 add that a charge made on one microscopic end strand leaks above every energy, for every strict face with heat. **The letters of a marked return must be spread over arcs of positive fractional length.** 05b Lemma 13 and Corollary 14 choose such letters once, at finite size, tight at every depth.
- **A step positive in both readings** (20 M1–M6, M9, cut off, complete). For any self-turned face with bounded heat: a compressed blocking step in which the same stored tile is positive in both readings, with log memory $O(\sqrt b)$ per edge and trace-norm control of marked words at any depth. PR155 is respected because the step is never exact. Against PR161 the gap narrows to $e^{C\sqrt\ell}$ above and a power of $\ell$ below, now in one norm.
- **Regularity of marked traces** (11b Outputs 4–6, 11a P3–P4). Charged marked traces have first and second differences $O(1/i)$ and $O(1/i^2)$. A local rule with heat therefore has one word algebra, continuity and all real scale factors, which PR152.4 assumed.
- **No fixed profile.** 11a and 11b get a compact limit set with an action of all scale factors. Their conditions for a single fixed profile, (P), (S) and (6), hold exactly when the tests become stationary. They are the goal in scalar form (reader T9 checked the equivalence).

### 1.7 Ideas and next assignments

None is a proof. Where a reader made the observation, I say so. These are what I would put in front of provers next, roughly in the order of what they would unlock.

1. **Lines that wind** (09b M1–M4, 01a §6; reader T2). Faces on a modular category multiply, and $W=S^*PS$ turns a light chiral charge on a long ring into an upper bound below one for a row of sector traces. Look for a finite list of faces with controlled chiral axes whose product passes, then descend by PR163. The loop gas of 01a §6 on $u=1\oplus w$ names the estimate that is missing: a loop winding the space circle with probability bounded below at every scale, with bounded heat. By §1.2 the coupling cannot be small, and by PR177 continuity in the coupling will not supply it. Reader T2 warns that 09b's own favourite route (M11–M12, the bound $9/8$) cannot hold when the square trace matrix factorises.
2. **Failure as an algebraic datum** (reader T12, from 27.4–27.6). Assume heat and a floor and no gap. Restrict the limit to one minimal projection of the finite centre. Prove a unique ground vector there, and identify the surviving punctures with a connected étale algebra as in PR168. Existence would then split into heat with a floor (which §1.1 has, with an inert category) and excluding a nontrivial étale algebra. Reader T7 gives the route for a supplied face: with 30 C9 one labelled algebra at all late sizes, and by 30 C10 it is trivial if a sufficient set of charges is recurrently visible from the vacuum on a proper arc.
3. **A static inequality** (reader T8, from 05b Lemma 7 and Theorem B). Let $\rho$ be the probability that a macroscopic interval carries the unit label. Then $\mathcal D^{-1}\le\rho\le\mathcal D^{-1}\sum_pd_p\min(m_p,N_p)$. Express $\rho$ through the étale algebra, and look for an upper bound on $\rho_n$ for a rule built from categorical data. This would replace part of the spectral test by one inequality at one time.
4. **The past neutral gap** (reader T4, from 08b Theorem 4D and 08a Theorem 15). Repeat the pin $K$ times per $m$ periods. The loss $C_m=8\kappa_{m/4}-2\kappa_m$ stays fixed and is bounded by past heat, the gain grows with $K$. One inequality on pinned finite pressures remains. Related (reader T6): does the splitting of 23.3 hold for faces that vary along a sequence? Then failure of (U) at sizes tending to infinity is coexistence of two parts.
5. **Polynomial two-sided memory** (reader T9, from 20 M2–M3 and 25 E5–E5b). Replace the energy cut on each flank by a spectral projection of the flank marginal of the thermal torus, and prove $\operatorname{Tr}\rho_h^\alpha\le Cb^C$ for one $\alpha<1$ from heat alone. The whole tower then has polynomial dimension, matching the form of PR161.3.
6. **The charged turned cone** (reader T10). 28 H reduces it to three inputs, and 12b B13, B3, B8 look like those inputs.
7. **A stress on heat and one scalar test** (reader T11). 29 Theorem 11 appears to give the mode bound of 14a and 14b once finitely many midpoint harmonics are bounded on one orbit.
8. **Heat for an active category** (reader T3). Prove that the two packet numbers of 03b B7 are bounded for strict faces, or find a strict family with unbounded torus entropy. Test the orbit counterexample 19.3 on a full progression.
9. **The pressure norm** (02b B1, B2, B9). $e^{f(F)/2}$ is a norm on Hermitian self-turned coupons. Rules form a convex cone in a normed space and phase questions become questions about its unit sphere.

## 2. The readout for a supplied face

All conditional on one self-turned local face with bounded heat, mostly on one doubling orbit. None shows a limit is nontrivial. If these survive review, most of "What a readout needs" in PLAN.md changes, and what is left of the inputs of PR149 for a passing rule is mainly the exact return and the energy density (reader T12).

| Statement | Drafts | Notes |
|---|---|---|
| Change of circumference: a coupon that vanishes weakly on one ring vanishes on another. Ring and plane arc algebras agree up to a projection in a finite centre | 27.2, 27.4, 27.5, 27.10 · 26 M2–M3 · 13a Outputs 1, 6 | Three provers. File as one theorem. 27 has the weakest hypotheses |
| Two-sided thermal comparison on any fixed fraction of the ring | 27.7, 27.7a | With PR169. Restate with "scalar centre" as hypothesis. Heat alone fails, by an added strand at bulk pressure |
| Plane: all four reflections, marks on $o(L)$ cells are classical, speed one, turn-odd pairs tend to $\beta\cos4\varphi/r^4$ | 29 Lemma 4, Theorems 5, 7, 13 | Heat only. Would supersede PR182 DL0–DL4. $\beta=0$ not excluded |
| Turned cone (TC) of PR149 for **neutral** pairs with constant one | 28 B–E | The momentum bound PR166 DP8 lacked. Single proof |
| (TC) in abstract form from real-time exchange and trace-class heat | 24 §9B | With PR175 LM1 gives neutral (TC) with constant below 1.783 (reader's corollary). With 12a Theorem 6, all neutral–field pairs |
| Speed one on the ring, all punctures, lifts | 28 F, F′ · 13a 3, 9 · 13b D · 14b E | Different mechanisms. 13b is the short proof |
| Full (Int) for connected overlap, additivity, $R(J)=\mathcal A(J)$ | 13a 7, 9 | |
| Charged local lifts and braided exchange, one coupon for every incoming channel | 12a Theorems 6, 8 · 12b B8, B10 · 01b M15–M16 · 05b D · 05a C′, C″ | Five drafts. Window $\tau$, not slope one. 12a Proposition 2 is the step least certified |
| Duality off countably many lengths | 12a Corollary 10 · 12b B12 | |
| Separated marks multiply and commute at short real times, arcs of any length | 22 S3 | Strengthens PR166. Needs DP4 extended to clusters |
| Preparation: local words from the vacuum give the joint heat space, under a test on neutral projections. A neutral operation in every arc excites the vacuum at bounded energy | 26 M5–M10 · 05b E | 26 supplies the density missing from PR184 CA3, under its test. 05b E needs a passing face |
| One vacuum algebra at all scales, with labels | 30 C7–C9 | PR181 loses the label, this keeps it |
| Access to every charge from heat and a joint gap | 01b M7–M8 · 22 S7–S9 · 05a C · 05b C | Same content as PR184 CA1–CA3 by other proofs |
| Heat removed between separated operations | 04a J · 22 S3 · 05a Lemma A | With PR184 RH2. A single statement from orbit heat for the whole tensor is the natural goal |
| Charged descent: coupons, channels, products, adjoints, exchange and regular heights descend exactly, positive-time access under heat | 24 Outputs 1–4 | Extends PR163 to marks. Exhaustion, duality and the marked return need the property on every factor |
| Stress field with wave law on the unit puncture, $\kappa=\pi(c_++c_-)/12$ | 14b J–M, R · 14a Theorems 4, 11, 12 | Conditional on a scalar saturation test and a mode bound known for no face with a nontrivial limit |
| Uniform crossing loss for every strict face | 21 Output 2 | One of the two missing parts of PR157. The uniform weight stays open |
| A finite-range word with the returned heat, gap and spectrum | 15b Theorem 11 · 15a B, C, H | Finite range enters through an inequality on short marginals that is equivalent to the existence of the word. 15b Lemma 7 is unconditional |

## 3. Heat and entropy

Nobody proves bounded heat for a face with an active category, and nobody refutes it.

- **07a §7 (cut off, complete). A no-go.** For every nontrivial category a compact family of strict self-turned faces has $\limsup_n\sup_FX_n>0$. The erased-gate route to Problem A of PR170 is closed. The category is a spectator, which is legitimate for a counterexample.
- **03b B6, B7, B9, B10.** Bounded heat on all even sizes ⇔ bounded entropy of the unit thermal state of the $n\times n$ torus ⇔ two packet numbers bounded, $H(A,B)-H(A)$ for neighbours and $I(A:C)$ for opposite packets. No trace threshold as in PR158.
- **25 E5b.** Heat alone gives vacuum entropy $O(1+\log\min(l,N-l))$. PR176 has $\sqrt l$.
- **Power saving.** $\kappa_n=O(n^{9/10})$ uniformly over strict faces (03b B1–B5; 03a, 07a, 07b with weaker exponents). Four proofs, one mechanism. They also confirm PR182 T0–T4.
- **19.1, 19.3.** A neutral criterion for heat at sparse sizes, and turned spectra on one orbit with bounded $\kappa$, a joint gap and unbounded heat. These are spectra, not faces.

## 4. Convergences

Independent provers reaching one statement. These are the safest candidates and the cheapest to review.

| Statement | Proofs |
|---|---|
| Charged threshold at the full unit gap | 09a · 04a · 04b |
| Finite-horizon persistence, witnesses to a passing cluster point | 10a · 10b · 30 C11 |
| Small perturbations of neutral faces fail, any sign | 01a · 01b · 02a · 02b · 04b · 17 · 09b |
| A nonzero self-turned positive face has nonzero transfers at every even size from four | 10b F12 · 02a G · 02b B9 · 01b M9 · 07b N |
| One fixed strict face with heat and a floor, category inert | 02a · PR182 UG0(ii) · 16 (no heat) |
| Kink inside the self-turned cone | 08a · 08b |
| Sharp interval charges are not probes | 05a · 05b |
| Change of circumference | 27 · 26 · 13a |
| Speed one | 13a · 13b · 28 · 29 (plane) · 14b E |
| Charged lifts and exchange | 12a · 12b · 01b · 05a · 05b |
| Access from the joint gap | PR184 · 01b · 22 · 05a · 05b |
| Regularity of marked traces | 11a · 11b |
| An exact step with a compact invariant set and no fixed member | 05a · 05b · 32 |
| Sublinear growth of $\kappa_n$ | 03a · 03b · 07a · 07b |
| Comparison of two sizes from one unit gap | 30 C1 · 31 A, B · 09a Lemmas 2–4 |
| Stress: saturation test and mode bound | 14a · 14b |
| A finite-range word from a marginal inequality | 15a · 15b |
| PR174.17 | 31 D, and now a corollary of PR181 with PR160 P.1 |
| AC-T of PR181 | 06a (reviewed) · 06b |

## 5. Conflicts and cautions

No reader found a contradiction between two drafts or with a reviewed negative result. Cautions:

- **09b M11–M12** is presented as its strongest result. Its bound $L_n(n)\le9/8$ is impossible in any limit whose square trace matrix factorises (reader T2).
- **08b Theorem 4D** as written can pass only if $\kappa\lesssim0.116$, below any conformal value with $c\ge\frac12$ (reader T4, heuristic).
- **21 Output 7** compares the vacuum on touching sides with a product state. The reader expects its hypothesis to fail at criticality. Decide before filing.
- **27.6** bulk-line test is sufficient only and may fail for limits with large central charge.
- **17 A1** needs a sign of the trace change that a passing rule does not have at long aspects.
- **22 S2**: its sublinear alternative is empty by its own S8.
- **02b B7** uses faces that move with $n$. It is not one fixed face.
- **14b C ⟨1⟩3** has $4\int y\,d\mu$ where $2\int y\,d\mu$ is correct. Harmless.
- **32's probe algebra is too sharp** for an active rule, by 05a, 05b and its own M8.
- **Small marks are classical** (29, 14b N). Any draft that relies on nontrivial limits of bounded coupons on $o(n)$ cells should be checked against this.
- **Memory.** 05a G and 32 M3, M5 bound memory for words with coincident letters, which PR161.2 excludes. A referee should compare the three and keep one statement.
- **27.11.** Heat and a joint gap do not make the vacuum faithful. Statements in 25 or 04a that read thermal information from the vacuum must allow for the centre.
- **A register point independent of the sweep** (reader T3). PR162 lists as unknown whether a non-summable orbit with unbounded heat exists. Reviewed PR158 P2 appears to supply one for abstract orbit data. The sentence needs a scope. I have not verified this.
- **PR182 UG0(ii) and 02a.** The handoff's "no non-summable literal face is known" is consistent with the repository only because PR182 is unreviewed.

## 6. Cut-off drafts

Sixteen provers were stopped by the quota. **Every one of the sixteen files is a complete note with a proof for each stated output.** What was lost is closing self-audits and a few lines of work in progress.

| Slot | State of the file | In progress when cut |
|---|---|---|
| 01b | complete through M20 | auditing M19, closing section missing |
| 04a | complete, outputs A–O | an idea not in the file |
| 05a | complete | comparing its hypotheses with PR180 |
| 05b | complete | removing the gap from the heat-removal estimate |
| 07a | complete, holds the no-go | — |
| 07b | complete, weaker power bound | — |
| 08a | complete | a direct gap bound, of which 08b has a version |
| 08b | complete | — |
| 11b | complete, no introduction or closing section | final audit of Output 4 and Output 12. Show $B_0$ in (21) independent of the derivative order |
| 14b | complete through R | replacing the mode bound by a uniform-stretch bound |
| 17 | complete | — |
| 19 | complete | testing its counterexample on a full progression |
| 20 | complete, had just added M3a | check M7a ⟨1⟩1–2 first |
| 22 | complete, S1–S9 | sublinear positive gaps |
| 25 | complete through E11 | introduction outdated |
| 29 | complete through Theorem 13 | the circle bound, estimate (14) |

## 7. Review queue

Reviews must be by a model other than GPT-6.3 Astra. Each line is one referee's package. "Attack" names the steps the readers consider most exposed. Order within a tier is by consequence, brevity and the number of independent proofs.

**Tier I. They redirect the search for a rule.**

| # | Package | Texts | Attack first |
|---|---|---|---|
| 1 | Fixed strict face with heat, unit gap and floor | 02a A–D with PR182 UG0(ii) as one item | the wrapped gate and the parity rule |
| 2 | Where a passing rule cannot be | 01a §§1–5, 7 · 01b M9–M11 · 02a E–J · 02b B1, B2, B9, B12 · 04b B13 · 17 H | 01a Output 3 ⟨1⟩3–4 · 02b B1 ⟨1⟩4 |
| 3 | Finite-horizon persistence | 10a §§1–10 with 10b, then 30 C11. 10b F12 alone | 10a §7 ⟨1⟩2, ⟨1⟩4 |
| 4 | Charged threshold at the full unit gap | 09a §§1–4 with 04b B1–B7a, 04a A–D, G′ | 09a Lemma 1 ⟨1⟩1 ⟨2⟩1 (the positive map from PR168 P1–P4), Lemma 2 ⟨1⟩3–4 |
| 5 | Kink inside the cone, turn-odd marks | 08b Lemma 2, Propositions 1, 3, Theorem 4 with 08a Lemmas 1–3, Theorem 4 | — |
| 6 | Sharp charges are not probes | 05b A, B with 05a D0, D · 32 M7–M8 | — |

**Tier II. The readout from heat alone.**

| # | Package | Texts | Attack first |
|---|---|---|---|
| 7 | Change of circumference | 27.2, 27.4, 27.5, 27.10 with 26 M2–M3 and 13a Outputs 1, 6 | 13a 1 ⟨1⟩2 · 26 M2 ⟨1⟩3 |
| 8 | The plane | 29 Lemmas 1, 2, 4, Theorems 5, 13, then 7 | Lemma 2 ⟨1⟩3–4 |
| 9 | Turned cone for neutral pairs | 28 A–F, with 24 §9B beside it | 28 B ⟨1⟩4, C ⟨1⟩4 |
| 10 | Speed one and (Int) on the ring | 13b §§2–5, then 13a 1–7, 9 | 13b B ⟨1⟩1 |
| 11 | Charged lifts and exchange | 12b B1–B12 with 12a Propositions 1–3 · 05b D with Lemmas 11–12 · 05a C′, C″ · 01b M15–M16 | 12b B3 ⟨1⟩3, B5 ⟨1⟩2 · 12a Proposition 2 ⟨1⟩5 · 05b Lemma 12 ⟨1⟩1–3 |
| 12 | Vacuum algebra across scales | 30 C1–C5, C7–C10 with 31 A, B, D | C7 ⟨1⟩4, C8 ⟨1⟩3–6, C5 ⟨1⟩3 |
| 13 | Charged descent | 24 §§1–4, then §§5–6, 9A | — |
| 14 | Two-sided thermal comparison | 27.6, 27.7, 27.11, restated with a scalar centre | — |

**Tier III. The step, heat, and the rest.**

| # | Package | Texts | Attack first |
|---|---|---|---|
| 15 | A step positive in both readings | 20 M1–M6, M9 | M1 ⟨1⟩3–4, M3 ⟨1⟩2, ⟨1⟩5 |
| 16 | Regularity of marked traces | 11b Outputs 4–6 with 11a P3–P4, P7 | 11b Output 4 ⟨1⟩1–3, $B_0$ in Output 6 ⟨1⟩1 |
| 17 | Erased gates, heat as entropy | 07a §§7–9 with 03b B1–B5 as input · 03b B6–B10 · 25 E4–E5b | — |
| 18 | Neutral collision | 23.1–23.5, 23.7, 23.9(1), then 23.6, 23.8, 23.10–11 | 23.5 ⟨1⟩3–6 · 23.6b ⟨1⟩3–4 |
| 19 | Structure and selection of neutral vacua | 08a Lemmas 13, 14, Theorems 15, 17 · 08a Lemmas 5, 6, Theorem 7 | — |
| 20 | Preparation | 26 M2–M7, M9, M10 · 05b E | 26 M7 ⟨1⟩4–7, imports from A69, A70 · 05b E ⟨1⟩3–4 |
| 21 | Stress, after package 8 | 14b E, A–C · 14a Propositions 2, 3, Theorems 4, 11, 12 · 14b G–M, R | 14b L ⟨1⟩2–4 |
| 22 | Selection by compactness | 18 | Lemma B2, Lemma A |
| 23 | Smaller items | 22 S3–S5 · 09b M1–M4 · 21 Output 2 · 04a E, H, N · 17 A–C1 · 16 A–E · 06b · 19 · 03a §7 · 15b Lemma 7, Theorem 11 · 05b Lemma 13, Corollary 14 with 32 M1–M5 · 11b Outputs 7–11 | |

## 8. Sentences that change on acceptance

Not before. The readers list them, with line numbers at commit `4255014`:

- `BATCH-T1.md` §3: floors and witnesses, PR162, PR173, PR177.
- `BATCH-T2.md`, `BATCH-T5.md`: PR171 "Generic perturbations are not excluded", the thresholds of PR165 and PR180.
- `BATCH-T10.md` Question 4: the whole readout section, PR166 and PR175.
- `BATCH-T4.md`: the PR178 row and guide.
- `BATCH-T7.md`: PR181 "The charge label may change".
- `BATCH-T3.md`: the $X_n$ row and the PR170 guide.
- `BATCH-T9.md`: PR161 "No model positive in both directions is given", the inputs of PR152.4.
- `BATCH-T12.md`: PR169 "in one direction", the marks scope of PR163.
- `BATCH-T8.md`: PR175 "on the unit puncture", the canonical probes of PR152.1.

## 9. Batches

| Batch | Slots | Theme |
|---|---|---|
| T1 | 16, 02a, 02b, 18 | floors and witnesses |
| T2 | 01a, 01b, 09a, 09b | universal transfer, the centre |
| T3 | 03a, 03b, 07a, 07b, 19, 25 | heat, finite-size energy, entropy |
| T4 | 08b, 08a, 17 | neutral coexistence, twists |
| T5 | 04b, 04a, 21, 22 | charged operations, crossing loss |
| T6 | 10a, 10b, 06b, 23 | persistence across sizes |
| T7 | 30, 31, 26 | vacuum algebra, preparation |
| T8 | 05a, 05b, 32 | Wilsonian fixed point, marked products |
| T9 | 11a, 11b, 20 | fixed profile, memory |
| T10 | 13b, 13a, 28, 12a, 12b | locality, lifts, speed one |
| T11 | 14a, 14b, 29 | stress, four reflections |
| T12 | 15a, 15b, 24, 27 | finite range, descent, thermal comparison |

## 10. Every draft

| Slot | Assignment | Session | Bytes | Batch | Best grade, in the reader's words |
|---|---|---|---:|---|---|
| `01a` | PR151 · Universal local transfer A | finished | 52029 | T2 | **GOLD** (Outputs 3, 4, 5, 7 as one theorem, a no-go). |
| `01b` | PR151 · Universal local transfer B | cut off | 114248 | T2 | **GOLD** (M7–M8 and M15–M16, both conditional on a supplied rule; M10–M11 jointly with 01a). |
| `02a` | 02A · PR177 witnesses with bounded past heat | finished | 86404 | T1 | Best grade: **GOLD** (A–D). (J) is the most useful for later work and is on the border of GOLD. |
| `02b` | 02B · PR177 witnesses with bounded past heat | finished | 68898 | T1 | Best grade: **SILVER (high)**. The floor result is GOLD by the letter, but it is superseded by 02a A–D, which has a fixed strict face. |
| `03a` | 03A · Four squares and heat | finished | 58889 | T3 | Best: **SILVER** (high confidence in the main estimate). |
| `03b` | 03B · Four squares and heat | finished | 62600 | T3 | Best: **SILVER, top of the grade** (borderline GOLD for B6 + B7 + B10). |
| `04a` | 04A · PR180 charged access | cut off | 90550 | T5 | Best: **GOLD** (A–D with G′, and E, H/H′). As for 04b, GOLD means that reviewed theorems and the handoff would change, not that a rule is near. |
| `04b` | 04B · PR180 charged access | finished | 70579 | T5 | Best: **GOLD** (B1–B5 with B7a, and B13). GOLD here means "a reviewed theorem and the handoff text change", not "a passing rule is nearer". |
| `05a` | 05A · Wilsonian fixed point with insertions | cut off | 80208 | T8 | Best grade: **GOLD**, conditional results only. |
| `05b` | 05B · Wilsonian fixed point with insertions | cut off | 114690 | T8 | Best grade: **GOLD**, conditional results only. |
| `06a` | 06A · PR181 charged persistence | finished | 45809 | — | reviewed, on `main` as PR181 |
| `06b` | 06B · PR181 charged persistence | finished | 48034 | T6 | Best: **SILVER**. |
| `07a` | 07A · PR170 finite-size bound | cut off | 57307 | T3 | Best: **GOLD (as a no-go)**. |
| `07b` | 07B · PR170 finite-size bound | cut off | 32077 | T3 | Best: **SILVER**. |
| `08a` | 08A · Excluding neutral coexistence | cut off | 108788 | T4 | Best grade: **GOLD**. |
| `08b` | 08B · Excluding neutral coexistence | cut off | 69182 | T4 | Best grade: **GOLD** (Proposition 3 and Theorem 4 together). |
| `09a` | 09A · Universal construction through the centre | finished | 77650 | T2 | **GOLD** (Lemma 1 with Theorem 5). |
| `09b` | 09B · Universal construction through the centre | finished | 76962 | T2 | **SILVER at best result by result, and the leading idea of the batch.** M1 + M3 + M4 as a package is the would-be GOLD: a new reduction whose cruxes survived my check, still conditional on estimates no face is known to meet. |
| `10a` | 10A · Finite-horizon persistence | finished | 75220 | T6 | Best: **GOLD** (conditional theorem, for arbitrary categories, crux survived my check). |
| `10b` | 10B · Finite-horizon persistence | finished | 71953 | T6 | Best: **GOLD** (conditional theorem, for arbitrary categories, crux survived my check). |
| `11a` | 11A · Fixed profile without averaging | finished | 82887 | T9 | Best grade **SILVER** (P3–P4 at the top of the range, a GOLD candidate if the referee confirms the charged strip step). |
| `11b` | 11B · Fixed profile without averaging | cut off | 86471 | T9 | Best grade **GOLD (candidate)** for Outputs 4–6 taken together. The crux survived my check, and the PLAN paragraph on PR152.4 would change. It is conditional on heat (and a unit gap for vacua), so the owner may prefer to call … |
| `12a` | 12A · Charged local lifts | finished | 72286 | T10 | Best: **GOLD** (Theorem 6, Theorem 8, Corollary 10), with Proposition 2 as the point to be refereed. |
| `12b` | 12B · Charged local lifts | finished | 88933 | T10 | Best: **GOLD** (B8, B10, B12). |
| `13a` | 13A · Speed-one propagation | finished | 61138 | T10 | Best: **GOLD** (Outputs 3, 7, 9). |
| `13b` | 13B · Speed-one propagation | finished | 44862 | T10 | Best: **GOLD** (Output D). |
| `14a` | 14A · Stress from a local stretch | finished | 80687 | T11 | Best grade: **GOLD, conditional**. |
| `14b` | 14B · Stress from a local stretch | cut off | 112344 | T11 | Best grade: **GOLD, conditional**. |
| `15a` | 15A · Finite-range dynamics from a return | finished | 51452 | T12 | Best grade: **SILVER**. |
| `15b` | 15B · Finite-range dynamics from a return | finished | 59808 | T12 | Best grade: **SILVER**. |
| `16` | 16 · Exclude collapse at a power scale | finished | 51452 | T1 | Best grade: **GOLD** (16A–16E). |
| `17` | 17 · Twisted charges and confinement | cut off | 62394 | T4 | Best grade: **GOLD** for B–C1 taken together, on the borderline with SILVER because the conclusion is the floor and light charges, not a joint gap. |
| `18` | 18 · Selecting one face from moving witnesses | finished | 43355 | T1 | Best grade: **SILVER (high)**. |
| `19` | 19 · Heat from level counts | cut off | 54784 | T3 | Best: **SILVER** (several, two of them strong). |
| `20` | 20 · Memory positive in both directions | cut off | 88561 | T9 | Best grade **GOLD**. |
| `21` | 21 · PR157 crossing loss at a fold | finished | 53672 | T5 | Best: **SILVER** (Outputs 2, 5, 7). Output 2 settles a named hypothesis of PR157, Output 7 is a would-be GOLD held back by the doubt on (13). |
| `22` | 22 · Charged two-point separation | cut off | 65043 | T5 | Best: **GOLD** (S3), on condition that a referee confirms the extension of DP4 to clusters. |
| `23` | 23 · Gaps between doubling sizes | finished | 66048 | T6 | Best: **GOLD**, for the splitting theorem with its orbit-only tests. The result is conditional on a supplied passing rule and does not close PR160's open item, but it replaces "no control between the windows" by a sharp … |
| `24` | 24 · Charged descent from the centre | finished | 80885 | T12 | Best grade: **GOLD** for the charged reduction taken as a whole (§§1–6 with 9A), in the sense that it materially widens a reviewed universal reduction. It brings no passing rule closer. |
| `25` | 25 · Ring and cylinder entropy | cut off | 58878 | T3 | Best: **SILVER, top of the grade**, for E5b and E4+E5. |
| `26` | 26 · Local preparation and hidden states | finished | 92755 | T7 | Best grade **GOLD**, for M10 and for M9 with M5–M7. This is subject to the imports I did not open. |
| `27` | 27 · Reverse thermal comparison | finished | 67987 | T12 | Best grade: **GOLD**. |
| `28` | 28 · Turned momentum and energy | finished | 61884 | T10 | Best: **GOLD** (C, D, E, F). |
| `29` | 29 · Four reflections in the plane | cut off | 90620 | T11 | Best grade: **GOLD** (conditional only on bounded heat). |
| `30` | 30 · Vacuum algebras across scales | finished | 89856 | T7 | Best grade **GOLD** (C9 with C10). |
| `31` | 31 · PR174 orbit to all sizes | finished | 51115 | T7 | Best grade **SILVER**. |
| `32` | 32 · Ordered products in a Wilsonian step | finished | 76994 | T8 | Best grade: **SILVER**. |
