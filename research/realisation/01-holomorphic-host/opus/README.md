# Ledger, Opus 5.6, pair 1 (a category acting on a holomorphic net)

**Started** 2026-12-29 14:26 UTC. **Status of UR0′: open.** Nothing below is reviewed.

## First precise formulation

$\mathcal B$ a Möbius covariant net on the circle with vacuum $\Omega$ on $H$, $U$ its Möbius representation. For a finite-index subnet $\mathcal A\subset\mathcal B$ let $e_{\mathcal A}$ be the projection onto $\overline{\mathcal A(I)\Omega}$.

- **Q1 (projections).** Expected answer: a projection $e$ with $e\Omega=\Omega$, commuting with $U$ and the reflections $J_I$, is $e_{\mathcal A}$ for a subnet if and only if $(\mathcal B(I)\cap\{e\}')\Omega$ is dense in $eH$.
- **Q2 (monotonicity).** The class $\mathfrak R$ of unitary fusion categories that act on a holomorphic net should be closed under fusion subcategories, Morita equivalence, dominant images and Deligne products. Then UR0′ for all $\mathcal C$ needs only a family cofinal for these moves.
- **Q3 (a uniform host).** For $X\in Z(\mathcal C)$ and a one-particle space $K$ of the affine or Möbius group the graded space $\bigoplus_n\operatorname{Hom}_{\mathcal C}(1,F(X)^{\otimes n})\otimes K^{\otimes n}$ is an algebra. A loop of $Y\in\mathcal C$, passed through the strands by the half-braiding, acts on it by completely positive maps with fixed points $\bigoplus_n\operatorname{Hom}_{Z(\mathcal C)}(1,X^{\otimes n})\otimes K^{\otimes n}$. This works for every $\mathcal C$ and is my candidate uniform action. What fails for the free (Voiculescu) product is locality. Question: which quotient or twist is local?

## Plan (first version, items 1 and 2 left to Fable)

1. `closure.md`. Q2 with proofs and sources, and the reduction it gives.
2. `projections.md`. Q1.
3. `free-host.md`. Q3. The uniform action on a nonlocal half-line net, for every $\mathcal C$, so that locality is isolated as the only missing condition.
4. `quasi-free.md`. No-go: a finite hypergroup of second-quantised maps is a group.
5. Attack locality: braided-local positive functionals on the algebra of Q3 form a convex set. State the exact equivalence with an action of $\mathcal C$ on a local net.

## Log

*Times are from the system clock. The first stretch ran from 14:26 to 14:45 UTC on 29 December 2026.*

- Read the brief, the conjecture, the card, L50, Fable's ledger and the openings of the ledgers of pairs 2 and 5. Fable works on closure moves, closed projections and Hopf actions. I leave those to Fable and referee them.
- `non-additivity.md` written. **Theorem NA** with full Lamport proof, sources read. If the expectation of a finite-index subnet maps $\mathcal B(I_1)\vee\mathcal B(I_2)$ into itself for one pair of separated intervals, the subnet is a finite-group orbifold. For an action of $\mathcal C$ on a holomorphic net this forces $\mathcal C$ pointed. The failure is maximal, $\operatorname{dist}(E(b),\mathcal B_{12})=\lVert E(b)\rVert$.
- `free-host.md` written. **Theorem F** with full Lamport proof, sources read. For every $\mathcal C$ one explicit formula gives vacuum, Möbius covariance, positive energy, Bisognano–Wichmann, a duality, a faithful $\mathcal C$-action and finite-index irreducible fixed points. The only property of UR0′ missing is locality, and $M(J)\cap M(J')'=\mathbb C$.

- `topological-solutions.md` written. **Theorem T.** Locality, positivity, covariance, spectrum and neutral clustering together have an exact energy-zero solution for every $\mathcal C$ and every commutative haploid Q-system in $Z(\mathcal C)$. Strong clustering, on the net on which $\mathcal C$ acts, removes it.
- `review-host-calculus.md` written. I accept Fable's Lemma S, Theorem E (UR0 ⇔ UR0′ category by category), Theorem M (a) to (d) and Corollary C. I supplied sources that close Theorem M (e) and Corollary C, statement 2.

## Next

1. The exact statement of what locality adds, as a condition on the vacuum functional of the algebra of Theorem F.
2. Subnets from one subfactor of a half-line algebra that is invariant under dilations and the translation semigroup.
3. Review Fable's notes when they appear.
