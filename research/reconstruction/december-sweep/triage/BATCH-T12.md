# Batch summary · T12 · Interaction from a return, charged descent, reverse thermal comparison

*Claude Opus 5.6, 25 December 2026. Slots 15a, 15b, 24, 27. All four sessions finished and all four files are complete. These are first readings and sign no verdict. Records: `15a.md`, `15b.md`, `24.md`, `27.md` in this folder.*

*For comparison I opened parts of drafts 09a (§6), 09b (§6), 12a (Theorem 6), 13a (Outputs 1, 6), 25, 26 (M1–M4, M8, M10, M13) and 28 (E, F). I did not check their proofs and did not read other batches' records, except `COORDINATOR-CHECKS.md`. What I say about the other drafts named in my assignment rests on that assignment's description.*

## Ranked results graded GOLD or SILVER

| Rank | Result | Grade | One line |
|---|---|---|---|
| 1 | 27.4, 27.5, 27.10 | GOLD | Under bounded heat alone, ring and plane arc algebras agree except for one projection in a finite-dimensional centre, and the missed thermal weight is exact |
| 2 | 27.7, 27.7a | GOLD | With the second unit level above the bulk line, vacuum and thermal probabilities control each other uniformly on any fixed fraction below one of every late even ring |
| 3 | 24 Outputs 1–4 | GOLD | The descent of PR163 carries the full charged calculus exactly, and positive-time access in both directions |
| 4 | 24 Output 9B | SILVER | Real-time exchange and trace-class heat imply the abstract turned cone (TC) of PR149 |
| 5 | 24 Outputs 5, 6, 9A | SILVER | Exhaustion, duality and braided exchange descend, under conditions on every factor |
| 6 | 27.2, 27.6, 27.1 | SILVER | Averaging lemma; the centre is finite, with a bulk-line test; (RC) of PR169 discharged by PR175 |
| 7 | 15b Lemma 7 | SILVER | Unconditional exact loss of a powered compressed step |
| 8 | 15b Theorem 11, 15a B–C with H | SILVER | One-sided criteria under which a fixed finite-range word has the returned heat, gap and spectrum |
| 9 | 15b Proposition 10, 15a K | SILVER | Covariance and entropy tests that can reject a boundary and a range |
| 10 | 15a G, 15b Lemma 4, 27.5a, 27.8, 27.9, 27.11, 24 Outputs 7–8A | SILVER | See the records |

The supporting-functional extractions themselves (15a A, F; 15b Lemma 1, Theorems 5, 6) are ORE as a readout. The proofs look right and the hypotheses are the selection problem in dual form.

I found no fatal error in any of the four drafts. Nothing in the batch constructs a passing rule or bears directly on existence.

## Answers to the five questions

**1. What 15a and 15b produce.** Both produce a Hamiltonian on the lattice: one Hermitian word $h\in\operatorname{End}(Y^k)$, exactly finite range, the same at all sizes and in all punctures, with one ground subtraction and one time scale.
- *Hypotheses.* An exact marked return with the PR149 inputs, a chart of the lattice word spaces, weakly convergent local marks, and an inequality on mixtures of short marginals at different sizes.
- *How finite range arises.* By assumption, in dual form. The inequality holds exactly when a suitable $h$ exists. No Trotter limit and no truncation is used.
- *Unconditional parts.* 15b Lemma 7. 15a's comparison of a compressed step with the full cost needs only a positive generator with trace-class heat and a chart.
- *Twins.* They agree on the mechanism, reached separately, with no contradiction. 15b Theorem 11 is the better formulation. Its flat test is equivalent to the statement that the returned heat has vanishing relative entropy to the Gibbs state of one $k$-local sum.

**2. No-go.** Neither draft proves that a particular face, or a class of faces, has no finite-range Hamiltonian. They give necessary conditions *for their own flat tests*.
- 15a (20): the charted thermal state must have asymptotically maximal entropy among states with the same averaged $k$-cell marginal.
- 15b (15): some $k$-local sum must have vanishing variance in that state and a fixed scaled covariance with the heat. A uniform lower bound on the covariance matrix, modulo scalar sums, excludes range $k$ for that chart.
- Failure rejects a chart and a range for this route. It does not refute PR0.

**3. Descent in 24.**
- *Unconditional at finite size:* coupons, channels, equal-time products, adjoints, exchange and regular heights.
- *With heat on the factors:* positive-time access in both directions, with explicit constants.
- *With duality and dense time-zero ranges on each factor:* exhaustion and complementary duality.
- *With the corresponding property on each factor:* marked return, matching and braided spacelike exchange.

So the reduction of PR163 now covers marks and local operations, on review. The readout for an arbitrary category reduces to prime modular inputs only as far as these conditions hold on **every** factor. 09a Lemma 9 is the special case of trivial second label. 09b M7 is one term of the general expansion. 09b M8 also handles products of rules on one modular category, which 24 does not.

**4. Reverse comparison in 27.** Yes, for neutral events.
- *Form.* Uniform absolute continuity of probabilities, and a normal isomorphism of local algebras compatible with short real times. No operator-norm comparison of raw coupons, no entropy bound and no rate.
- *Constants.* They depend on the face, the fraction, the aspect range and the accuracy. They do not grow with the ring.
- *With PR169.* Together they are two-sided if the centre is scalar, and otherwise on the part $z$ that the vacuum sees.
- *Sharp obstruction.* An extra strand at bulk pressure keeps heat, and the joint test if the original rule passes it, and defeats the reverse bound on one cell.

**5. Next assignment.** See the last section.

## Twins and neighbours

- **27, 26 and 13a converge.** Three provers found that a coupon whose weak limit vanishes on one ring has vanishing weak limit on a ring of another circumference, and that the resulting maps of arc algebras are faithful (26 for the unit restriction). 27 and 26 also share the bulk-line test, the finite centre and the counterexample with an added strand. This is strong evidence. File **one** change-of-circumference theorem from the three. 27 has the weakest hypotheses and the exact loss. 26 has charges. 13a has a finite estimate with a power.
- **24 with 12a.** Theorem 6 of 12a states, from bounded heat on any category, the exchange of full charged families for $|u|<\tau(r_1,r_2)$. That is hypothesis (21) of 24, with $\nu=v_*<1.783$. If both survive, (TC) holds for all neutral–field pairs with $\kappa=v_*$, directly on $\mathcal C$ and without descent.
- **24 with 28.** 28 E claims (TC) for neutral pairs with constant one by building the turned space. 24 9B gets the abstract form from commutation alone. With reviewed PR175 LM1 this already gives neutral (TC) with $\kappa=v_*$ (my corollary, unreviewed). The two are consistent. 28 has the better constant and a real turned generator. 24 shows that the abstract form of (TC) carries no more than exchange.
- **15a and 15b with 28, 13a, 13b, 12a, 12b, 01b, 22.** Those provide real-time dynamics of the limit with no lattice Hamiltonian, which serves the readout of PR149. They do not give the finite-range word that PR0 asks for. The marks in 15a (M) and 15b (A) are weaker than what 12a claims (lossless lifts, but on the rings of the face and not on a chart $Y^n$ of a Hamiltonian). So the local-lift drafts could discharge the mark hypotheses of 15 when the chart is the ring of the face itself. The marginal inequality would remain.
- **27 with 25, 03b, 04a.** Entropy bounds from heat, and a qualitative comparison. No conflict. 27.11 warns that heat and a joint gap do not make the vacuum faithful, so any statement in 25 or 04a that reads thermal information from the vacuum has to allow for the centre.
- **27 with 02a.** A decoupled critical neutral factor passes neutral tests with the category inert. 27 does not detect this either: a scalar neutral centre says nothing about whether the category is active.

## Conflicts

None found within the batch or against the reviewed negative results I compared (PR140, PR154, PR160 J, PR171, PR177). PR160 J2 and J4 are of the same kind as 27.11.

## Ideas worth keeping

1. Average an insertion over many depths before doubling (27.2).
2. The neutral obstruction is a finite centre visible in arbitrarily short arcs (27.5, 27.10).
3. Complete polar parts to unitaries inside cells, so equal-time products survive kernels (24, 09a).
4. (TC) follows from exchange by one trip round the time circle (24 §9B).
5. A finite-range generator in the limit means small relative entropy to one local Gibbs state across all sizes (15b).
6. Demand smallness of errors only on each fixed energy band, and a fixed relative bound above (15a §9, 15b §8).

## Proposed review order

1. **27.2, 27.4, 27.5, 27.10** with 26 M2–M3 and 13a Outputs 1 and 6, as one theorem. High.
2. **24 §§1–4.** High. Largely algebraic, so quick to referee.
3. **24 §9B**, with the neutral corollary from PR175 stated separately, next to 28 E–F and 12a Theorem 6. High.
4. **27.6, 27.7, 27.11**, restated with "scalar centre" as hypothesis. High.
5. **24 §§5–6, 9A.** Medium to high.
6. **15b Lemma 7** alone. Medium to high.
7. **15b Theorem 11 and Proposition 10 merged with 15a B, C, H, K.** Medium.
8. **24 §§7–8A, 27.8–9.** Medium.

## Proposed next assignment: one component from heat and a floor

Take a self-turned face $F\ge0$ on an arbitrary nontrivial $\mathcal C$ with bounded heat on one doubling orbit and a positive floor for $\kappa_n$, and **no gap hypothesis of any kind**. By 27.5 and 27.6 every limit has a finite-dimensional abelian algebra $\mathcal Z$, of dimension at most $e\,C(1)$, that contains every stationary local projection, lies in every arc and commutes with energy. Fix a minimal projection $z$ of $\mathcal Z$. Prove or refute the following. (i) The neutral net on $z\mathfrak h$ has, after subtracting the lowest energy there, a unique ground vector that is cyclic and separating for every proper arc. By 27.5a every energy eigenvector is already cyclic, so uniqueness is the point. (ii) Under the floor some component is infinite dimensional. (iii) The puncture spaces that are locally equivalent to such a component, with the charged families of 12a, form a category determined by $Z(\mathcal C)$ and a connected étale algebra as in PR168, and that algebra is trivial exactly when the joint test holds on the component. If all three hold, failure of the PR151 test becomes a definite algebraic datum of the limit. Existence would then split into finding heat with a floor, and excluding a nontrivial étale algebra. The first thing to try is uniqueness in (i), using short-time locality and positive energy on $z\mathfrak h$. The first thing to fear is a component with a degenerate lowest level. This rests on 27.4–27.6, so review those first.

A smaller job for the coordinator is to line up 12a Theorem 6, 24 §9B, 26 M12 and 27.10 against the list of inputs of PR149. If they survive, what remains of that list for a passing rule should be mainly the exact return and the energy density.
