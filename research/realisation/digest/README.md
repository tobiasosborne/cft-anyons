# Digest of the first wave

*Written by a single Opus 5.6 reader on 29 December 2026, from the drafts at commit `ce5b4ee`. It consolidates and signs nothing.*

**Question.** What do the fourteen provers of the [realisation line](../README.md) leave behind, taken together, and what should be read first?

**Answer.** [UR0](../conjecture.md#1-statements) is open, and no draft realises the centre of a category for which this was unknown. What the drafts claim is a chain of exact reformulations, one new analytic criterion on lattice hosts, and a set of explicit models which show that almost every single property of the wanted theory can be had for every category without the theory. Each of the seven directions ends at an existence statement that its provers leave open.

**Everything below is proposed**, as recorded under URD in the [register](../../README.md#realisation-without-a-lattice). "Accepted" means that the other model of the pair signed a verdict. Whether that suffices for the register is the coordinator's decision.

| File | Holds |
|---|---|
| [01](01-holomorphic-host.md) · [02](02-modular-geometry.md) · [03](03-explicit-subalgebras.md) · [04](04-closure-and-reduction.md) · [05](05-correlators-and-positivity.md) · [06](06-extended-field-theory.md) · [07](07-genus-and-arithmetic.md) | one page per direction, with every labelled statement of both provers. 1F3 is item 3 of Fable in direction 1, 4O4 item 4 of Opus in direction 4 |
| [definitions](definitions.md) | 29 notions, and the letters that collide |
| [results](results.md) | 43 claimed results in seven themes, with scope, sources, verdicts and flags |
| [conjectures](conjectures.md) | 37 open statements and the implications between them |
| [obstructions](obstructions.md) | 32 exclusions, each with what it does not exclude |
| [compositions](compositions.md) | 11 short deductions that join drafts |
| [conflicts](conflicts.md) | 32 points of tension, shared risks and wording that outruns a proof |
| [sources](sources.md) | external sources, read or recalled |

## 1. The expected relations

[Conjecture §2](../conjecture.md#2-expected-relations) lists six relations as expected. The drafts claim three in full and two in part. The sixth, whether UR2 gives UR0, is unchanged except under extra hypotheses.

| Relation | Claimed by | Sources | What stays open |
|---|---|---|---|
| UR1 ⇒ UR0 | both provers of 04, [Res-2](results.md#1-relations-between-the-forms-of-the-conjecture) | read | nothing found |
| UR0 ⇔ UR0′ | 01 Fable and both provers of 04, [Res-1](results.md#1-relations-between-the-forms-of-the-conjecture). It holds **for each category separately**, with the same net | read | "conformal subnet" is taken as Möbius covariant, [Conf-22](conflicts.md#4-conventions-that-do-not-match) |
| UR0 ⇒ UR2 | both provers of 04, [Res-4](results.md#1-relations-between-the-forms-of-the-conjecture) | read | structural clauses only. Trace-class heat, central charges and the lattice clauses are not covered |
| UR2 ⇒ UR0 | nobody. 04 Opus claims it with finite index over completely rational chiral halves, one with a mirror, [Res-5](results.md#1-relations-between-the-forms-of-the-conjecture) | read, two inputs conditional | the general case, [Conj-37](conjectures.md#6-questions-inside-a-method) |
| UR0 with one realised member of each unitary Witt class ⇔ UR1 | both provers of 04, [Res-3](results.md#1-relations-between-the-forms-of-the-conjecture) | read | flag F1 below |
| Net and vertex-algebra forms | 03 Fable, from algebra to net only, and only for the class $\mathscr G$ built from lattices, unitary extensions and rational cosets, [Res-32](results.md#5-growth-on-lattice-hosts) | Gui read, four steps quoted | everything outside $\mathscr G$, and the converse. Still only expected |

**One import carries most of this.** Flag F1 is the *braided* identification of the sectors of a local extension with local modules. The sources that were read state it without proof ([Conf-1](conflicts.md#1-load-bearing-imports-that-several-drafts-share)). One version of UR0 ⇔ UR0′ avoids it.

## 2. The strongest reformulations and the smallest sufficient statement

Each line is claimed to be equivalent to UR0.

- **Prime doubles.** $\mathcal M\boxtimes\mathcal M^{\rm rev}$ is realised for every prime unitary modular $\mathcal M$ ([Res-8](results.md#2-the-class-mathfrak-u-of-realised-categories)).
- **One step.** If $\mathcal E\subsetneq\mathcal F$ is maximal and $\mathcal E$ is realised, so is $\mathcal F$ ([Res-13](results.md#2-the-class-mathfrak-u-of-realised-categories)).
- **Symmetry and residue.** (FS) For each realised $\mathcal D$ one net for $Z(\mathcal D)$ has a finite symmetry group inducing every braided autoequivalence. (T) UR0 holds when the centre has no Tannakian subcategory ([Res-12](results.md#2-the-class-mathfrak-u-of-realised-categories), [Comp-6](compositions.md#comp-6-one-symmetric-net-per-category-and-one-residue)).
- **One vector.** For every $\mathcal C$ there is a half-sided modular inclusion with a finite-index subalgebra of type $\mathcal C$ that the compressing Möbius maps carry into itself ([Res-17](results.md#3-exact-reformulations-on-operator-algebras)).
- **One functional.** For every $\mathcal C$ there is a regular thermal functional on an algebra with charges in $Z(\mathcal C)$, with a split net of two-interval index $(\dim\mathcal C)^2$ ([Res-25](results.md#4-the-thermal-form)).

**The weakest hypothesis reached** is the reader's join of the first line with [Comp-1](compositions.md#comp-1-six-forms-of-the-conjecture-for-one-category). UR0 follows if for every prime unitary modular $\mathcal M$ there are a completely rational net with a mirror and a finite-index subnet whose module category dominates $\mathcal M$. The host need not be holomorphic, and the category may be larger than $\mathcal M$. Being equivalent to UR0, this is a wider target and not an easier theorem.

## 3. The most significant findings

| | Finding | State |
|---|---|---|
| 1 | **[Res-1](results.md#1-relations-between-the-forms-of-the-conjecture).** UR0 and UR0′ are equivalent category by category. | complete three times, two versions accepted |
| 2 | **[Res-7, Res-8](results.md#2-the-class-mathfrak-u-of-realised-categories).** Realisation passes down along domination, so any cofinal family suffices, such as doubles of prime modular categories. | complete, accepted except for the prime form |
| 3 | **[Res-9 to Res-11](results.md#2-the-class-mathfrak-u-of-realised-categories).** For graded extensions of $\mathcal D$ only the image in $\operatorname{Aut}^{br}Z(\mathcal D)$ matters. All of them are settled by one sufficiently symmetric net. | complete, first two accepted (one conditionally), third unreviewed |
| 4 | **[Res-28, Res-29](results.md#5-growth-on-lattice-hosts).** For a unitary subalgebra of a lattice vertex algebra with the same conformal vector, maximal growth of the graded dimension, finite index and complete rationality are the same condition. | complete, accepted with one citation to add |
| 5 | **[Res-23 to Res-25](results.md#4-the-thermal-form).** Thermal equilibrium on a local net over the line gives a conformal net, without a hypothesis of conformal symmetry. Realising $\mathcal M$ becomes the existence of one functional on an algebra that the draft claims is not zero. | complete, **unreviewed** |
| 6 | **[Res-32](results.md#5-growth-on-lattice-hosts).** If $Z(\mathcal C)$ is the representation category of some vertex algebra in the class $\mathscr G$, then UR0 and UR0′ hold for $\mathcal C$. | complete, partly accepted, quoted sources to open |
| 7 | **[Obs-1](obstructions.md#1-no-go-statements-with-a-proof).** On a holomorphic net a category that acts interval by interval is pointed. For any other category the action must leave the algebra generated by two separated intervals. | complete, accepted |
| 8 | **[Obs-2](obstructions.md#1-no-go-statements-with-a-proof).** No choice of net is natural in the centre. A fixed-point or variational principle must break the symmetry of the centre or have several solutions. | complete, unreviewed |
| 9 | **[Obs-3](obstructions.md#1-no-go-statements-with-a-proof).** Quasi-free correlators see symmetric categories only. | complete, accepted |
| 10 | **[Obs-13 to Obs-20](obstructions.md#2-what-a-single-property-does-not-buy).** Explicit models for every category have all but one or a few of the wanted properties. Locality together with positive energy and a unique vacuum is what is missing. | complete, partly accepted |
| 11 | **[Conj-17](conjectures.md#4-sufficient-statements-on-explicit-data), growth.** For each $\mathcal C$ some even unimodular lattice algebra has a unitary subalgebra of maximal growth with acting category $\mathcal C$. A dominating one suffices, [Comp-2](compositions.md#comp-2-growth-on-one-lattice-host-settles-everything-the-acting-category-dominates). | open, no candidate family |
| 12 | **[Conj-20](conjectures.md#4-sufficient-statements-on-explicit-data), semifinite representation.** An $\mathcal M$-charged shift system has a covariant representation with controlled counting of energy. This would give $\mathcal M$ among the sectors of a net. | open. Rationality and a mirror are needed on top, [Comp-5](compositions.md#comp-5-a-weak-thermal-realisation-with-a-mirror-suffices) |

## 4. A ranking

These are judgements of one reader, who is an Opus model and may favour Opus. They weigh power (what follows for arbitrary input), elegance, and how far the text can be relied on now.

| Rank | Direction | Reason |
|---|---|---|
| 1 | 04 closure and reduction | almost all relations, the smallest inputs, the only account of what is missing beyond known moves. Opus's half is refereed, Fable's is not. It constructs nothing |
| 2 | 03 explicit subalgebras | the one new analytic theorem with a signed acceptance, and a rigid list of what a solution must look like |
| 3 | 05 correlators and positivity | the strongest reformulation and the best formed existence problem. Its main files have had no referee, which keeps it below 03 |
| 4 | 01 holomorphic host | the equivalence, monotonicity and the most useful no-go statement |
| 5 | 02 modular geometry | a clean exact structure and a good no-go. It also shows that modular geometry alone selects nothing |
| 6 | 06 extended field theory | carefully refereed, short proofs. By its own referee's words the equivalence brings no new existence information |
| 7 | 07 genus and arithmetic | a sharp comparison with lattices and a bold new object. The bold half was cut off before it could be tested |

| Pair | Ahead | Why |
|---|---|---|
| 01 | Opus for power, Fable for use | Theorem NA and the free host are the new ideas. Theorem E and monotonicity are what others build on |
| 02 | close, Opus broader | the solitons and the no-go on naturality go further. Theorem S is the sharper equivalence, and only Fable's work has been refereed |
| 03 | Opus | RO3.1 and RO3.2 removed Fable's own obstruction, as Fable concedes. Theorem G is a sound second route that names the category, which growth does not |
| 04 | Opus slightly | the image theorem, one commutant equality and unitarity. Fable's full symmetry is the most elegant single statement, and Fable wrote all three finished reviews |
| 05 | Opus clearly | a complete chain from thermal states to realisation. Fable's quasi-free no-go is short and final, but the planned dictionary is missing |
| 06 | Fable | the centre of the commutant, and the shorter no-go. Opus supplied the explicit topological net |
| 07 | Fable for reliability, Opus for daring | the reduction to prime doubles is complete. The Clifford net rests on an open existence question |

## 5. What to review first, and what to ask

Recommendations only. Nothing here has been started.

**Review.** The full order with reasons is in [results §9](results.md#9-first-candidates-for-review), which also lists the statements that already carry an acceptance.

1. Settle the two shared citations, F1 and the comparison of indices ([Conf-1, Conf-2](conflicts.md#1-load-bearing-imports-that-several-drafts-share)). This is a reading task and firms up more results than any new proof.
2. Res-1 with Res-6, then Res-7 and Res-8.
3. Res-28 and Res-29, with a second reading of Lemma A.
4. The thermal chain Res-23 to Res-25, by a model other than Opus. This is the largest unreviewed claim. Lemma D3 of [universal-algebra](../05-correlators-and-positivity/opus/universal-algebra.md) is the place to press.
5. Res-11, Obs-2 and Res-38, which have had no referee.

**Ask.**

1. *For the owner.* Does "conformal subnet" in UR0′ mean Möbius covariant, or diffeomorphism covariant and containing the Virasoro net?
2. Can full symmetry fail for some realised $\mathcal D$? By Res-11 UR0 implies it, so a counterexample would refute UR0. It is the most exposed consequence found.
3. Does the algebra $\mathfrak U(\mathcal M)$ of [5O4](05-correlators-and-positivity.md) have a semifinite covariant representation for one argument valid for all $\mathcal M$?
4. Is there any cofinal family with a uniform candidate for growth on lattice hosts ([Conj-18](conjectures.md#4-sufficient-statements-on-explicit-data))?
5. Which operation makes a soft model local without losing its vacuum ([Conj-28](conjectures.md#6-questions-inside-a-method))?

## 6. Progress

| Stage | Files | State |
|---|---|---|
| 1 | seven direction pages | complete |
| 2 | definitions, results, conjectures, obstructions, compositions, conflicts, sources | complete |
| 3 | this page | complete |

**Not done.** No proof was checked line by line, no external source was opened, and no statement was reviewed. The compositions have had no reader. Reviews that the provers planned and did not write are listed in [conflicts §6](conflicts.md#6-state-of-the-files), with broken links and stale headers in the drafts.
