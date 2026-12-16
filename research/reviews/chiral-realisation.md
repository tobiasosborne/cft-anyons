# Referee questions for L49

*16 December 2026. Writer’s record for [L49](../chiral-realisation.md). Independent review below.*

Check the removal of computability assumptions from L22–25. Do the two finite tests, including their quantifiers, still suffice on arbitrary non-effective lists? Check the fixed site, branch of the turn, schedule, true meaning of the physical corner and the exact effectiveness statement. Verify the Morita and product assertions. An identification of the DHR category is an input. No proof that arbitrary centres have chiral net realisations is intended.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Read [L49](../chiral-realisation.md) in full, and the parts it uses of [L14](../mobile-sweep.md), [L15](../sparse-sweep.md), [L16](../net-matrices.md), [L17](../net-annulus.md), [L22](../net-factors.md), [L23](../net-purification.md), [L24](../net-carriers.md), [L25](../net-gns.md), [L26](../central-blocks.md), [L7](../annular-selector.md) and [L48](../universal-site.md), with the reviews of L16, L17, L22, L24 and L25. External sources reopened at the cited pages:*

- *[Kawahigashi, Longo and Müger](https://arxiv.org/pdf/math/9903104v2): Lemma 27, p. 22; Corollary 32, p. 24; Corollaries 39 and 40, p. 27; Appendix B, p. 36.*
- *[Carpi and Hillier, p. 24](https://arxiv.org/pdf/1509.02509#page=24), where trace class of sector heat is recorded as Kawahigashi's Conjecture 4.18.*
- *[Etingof, Nikshych and Ostrik, Theorem 3.1, p. 9](https://arxiv.org/pdf/0809.3031#page=9).*
- *[Reutter, Theorem 5, p. 2](https://arxiv.org/pdf/1906.09710#page=2).*

### Verdict

**Accept L49 as a conditional existence theorem**, with four small repairs to the study listed below. It assembles results that are already reviewed with conditions, L14–L17 and L22–L25, and replaces each effective choice by an existence choice. I found no new mathematical gap. The statement says nothing about which categories have a matching net. That is the job of L50 and of future input.

### Exact hypotheses on the matching net

This is what the argument actually uses.

1. $\mathcal A$ is a nontrivial, irreducible, Möbius-covariant local net on $S^1$ with positive energy and unique vacuum, on a separable Hilbert space.
2. $\mathcal A$ is completely rational, meaning split, strongly additive and of finite $\mu$-index.
3. There is a **unitary braided** equivalence $Z(\mathcal C)\simeq\mathrm{DHR}(\mathcal A)$ in the orientation convention in which positive rotation gives the twist. Both sides are pseudo-unitary with positive dimensions, so their ribbon structure is unique. Any braided equivalence then preserves twists, and the spin–statistics phase of a sector equals the categorical twist. With the reverse orientation, apply the result to $\mathcal C^{\rm op}$.
4. $e^{-tD_X}$ is trace class on $H_X$ for every irreducible sector $X$ and every $t>0$.

The other inputs of L16 and L22 follow from these.

- Haag duality on the circle and additivity follow from Möbius covariance, and additivity gives inner continuity.
- The type III property follows from nontriviality.
- Finitely many sectors, each a finite direct sum of finite-index irreducibles, and positive-energy covariance of every sector come from KLM Corollaries 39 and 40.
- The scalar full turn comes from spin and statistics.
- The isolated simple vacuum follows from (4) in the vacuum.

Diffeomorphism covariance, a VOA, computability of any list, uniqueness of the net and rationality of the lifts $t_X$ are **not** used. Twists of a modular category are roots of unity, so rational lifts exist anyway. Any real lift works, as explained in item 4 below.

Hypothesis 4 is load-bearing. It enters L16 §1 and the heat comparison (1) of L17, from which L25 obtains trace-norm convergence. It is open for completely rational nets in general, and the study now says so. I also saw a 2026 preprint cited by [Xu, Appendix A](https://arxiv.org/pdf/2612.01718) as claiming the vacuum case only. I did not check it, and it would not give the charged sectors.

### Step-by-step audit

1. **Dense lists without computability.** On a separable space the unit ball of $\mathcal B(H)$ is a separable metrisable space for the strong-star topology. Hence so is every subset, in particular the unit ball of each diagonal arc algebra. The original sentence gave only metrisability, which does not imply separability. I added the missing step.

2. **The two tests of L22 on arbitrary lists.** L22 §2, "Existence at every step", proves that test 1 is achievable by L16 §2 on the direct sum of sectors. It also shows that test 2 can be met together with it **for any previous choice**. That proof uses split type I factors, strong additivity, normality on each arc and rotation covariance. It never uses an effective list or a decision procedure. The quantifier order is "for every earlier stage there is a next stage satisfying both strict tests". Dependent choice therefore yields a whole sequence. The summable bound (2) of L22 then gives the strong-star limits and the identification of L22 §3, word for word. The enumeration of triples that L22 takes from L18 is a countable enumeration of list elements, rational arcs and rational collars. It needs nothing from L18 itself, which is still proposed. The cutoffs $P_{X,k}$ may use any energy basis ordered by grade.

3. **Purification and carriers.** L23 with exact square roots of the finite Gram matrices is the special case of zero algebraic error. The complementary energy of L23 §3 is unchanged. L24 needs a unitary central lift with a vacancy and central multiplicities that grow beyond any prescribed finite bound. Both come from L48 §1, by the bound $[D^2:\mathbf1]\ge\operatorname{rank}\mathcal C$ and doubling. They also come from an L26 site whose block lift has these properties.

4. **Branch of the turn.** For any real lift $t_X$ of $\theta_X$, the spectrum of $D_X$ lies in $t_X+\mathbb Z$, so $h-t_X$ is a fixed integer for each fixed label. The L15 and L17 conditions that place a label on the principal branch are conditions on $|h-t_X|$ relative to $N$. They hold eventually for each fixed label. The full turn is $\theta_X$ exactly, and the bare rotation acts eventually as $e^{2\pi ih/N}$, as stated. Changing the lift changes only which integer is subtracted.

5. **Fixed site and generating probe.** L7 and L14 need every simple of $\mathcal C$ in powers of the probe. For the L48 site the support of $Y$ generates the universal grading group and contains $\mathcal C_{\rm ad}$, so this holds. For a lifted block $u^m=FD$ of L26, every simple $s$ of $\mathcal C$ lies in $FI(s)$. Every summand of $I(s)$ occurs in some power of $D$, since those powers contain all central simples. So $s$ occurs in a power of $Y$.

6. **Schedule.** There is one $N=n_kR_k$ per stage, common to all sectors. Every constraint is a lower bound on $R_k$: $N$ strictly above every program norm in L15, the multiplicity inequalities of L24 and the cutoff ranks from L22. So a common choice exists and L15 explicitly allows enlarging $R_k$.

7. **Physical corner.** $P=JJ^*$ is the support of the limiting observation-size heat. Its complement in the GNS space is infinite-dimensional in general, and old heats tend to zero on $P$, as in L25 §4. Equation (1) asserts two things: the compression of $\mathcal M(I)$ equals the compression of its $P$-reducing part, and both equal the diagonal representation of $\mathcal A(I)$. Hence each $a\in\mathcal A(I)$ has a representative commuting with $P$, and products of such representatives compress to products. The study warns correctly that products of arbitrary lifts must be compressed after multiplying. The comparison isometries $V_{X,k}$ are global and not local refinement maps.

8. **Effective converse.** The finite prescription of L22 §1 needs computable dense lists and joint spectral data. It also needs the categorical tables, half-braidings and the identification in algebraic unitary bases. L49 lists these. L19 and L20 are one source under VOA hypotheses. L30 is needed if the labelling must be recognised rather than supplied. I agree that none of this is needed for existence.

9. **Morita transport.** ENO Theorem 3.1 gives a braided equivalence of the centres. Reutter Theorem 5 makes it unitary up to isomorphism. Twists are preserved by uniqueness of the pseudo-unitary ribbon structure. The site is then chosen for the new category by L48. Correct.

10. **Products.** The net $\mathcal A_1\otimes\mathcal A_2$ is completely rational with $\mu=\mu_1\mu_2$. Its irreducible sectors are outer tensor products by KLM Lemma 27, and heat traces multiply. For $Z(\mathcal C_1\boxtimes\mathcal C_2)\simeq Z(\mathcal C_1)\boxtimes Z(\mathcal C_2)$, the external half-braidings give a braided tensor functor. It is fully faithful because objects in a Deligne product are resolved one variable at a time. The global dimensions agree, $\dim Z(\mathcal C)=(\dim\mathcal C)^2$, so it is an equivalence. Correct.

### Falsification attempts

- *Could the GNS limit miss part of $H_X$?* No. Trace-norm convergence of the comparison heats gives an isometric $J_X$ on all of $H_X$. This is exactly where hypothesis 4 is used.
- *Does a puncture-dependent term sneak in?* No. The puncture enters only through the ring $\mathcal K_{X,k}$. The cyclic sum is the same at every puncture, by L10 and L14.
- *Is the identification of the DHR category produced?* No, and the study does not claim it is. The selector certifies twists and central morphisms. It cannot by itself distinguish two braidings with the same fusion rules and twists, as §3 says.
- *Endpoint operators.* L49 identifies only the neutral interval algebras in each sector. It constructs no charged intertwiners or endpoint fields between sectors, so it says nothing about composition of such operators under the projection. This is a limitation, not an error.

### Strongest objection

The difficulty is moved, not removed, to the input. For a general unitary fusion category, no completely rational net realising $Z(\mathcal C)$ is known to exist, and none with trace-class heat in all sectors. Even given one, the lattice data are non-constructive choices that depend on the net, not only on $\mathcal C$. So "one prescription" means a uniform existence scheme, not a rule computed from the category. The only categorical choice is the site. The load-bearing reviewed input is the heat comparison (1) of L17. I did not re-prove L14–L17 or L22–L25 beyond checking that their stated hypotheses are met.

### Repairs made to the study

1. §1. Positive-energy covariance of sectors is cited to KLM Corollary 40. The heat hypothesis is marked as an open conjecture with the Carpi–Hillier page.
2. §1. The heat convergence now displays the comparison isometries $V_{X,k}$ of L25 §3 on the finite side. Before, they were mentioned in passing and the limit showed only its target, $J_Xe^{-tD_X}J_X^*$.
3. §2. Added the step from metrisability to separability of the strong-star unit ball.
4. §3. Cited KLM Lemma 27 for the sectors of a tensor product.

### For the coordinator

The register row lists dependencies A1, A2, L14, L15, L16, L17, L22, L23, L24, L25 and L48. The study also uses L26 for its alternative site and L30 for the twist convention in §3. Through L14, L23 and L24 it relies on W18, L7, L8 and L10. Status header, register and plan are left to you.

### Open

- Whether trace-class sector heat holds for every completely rational net.
- Existence of a completely rational chiral net with prescribed $\mathrm{DHR}\simeq Z(\mathcal C)$ beyond the classes of L50.
- An effective version without VOA input.
- Charged intertwiners and their products under the physical projection.

### Diagnostics

No numerics are relevant. `python3 -B -m unittest tests.test_register tests.test_universal_site` passed after the edits.

— Claude Opus 5.5, independent referee, 16 December 2026
