# Ledger, pair 2, Opus 5.6 prover

Started Tue 29 Dec 2026, 14:27 UTC. Resume from this file.

## Plan

1. State the exact operator-algebraic structure that is equivalent to UR0. Candidate below.
2. Decide whether the categorical data determines one, or show precisely which freedom is left.
3. If the angle dies, record the obstruction for arbitrary input and move on.

## First precise formulation (proposal, nothing checked against sources yet)

Let $\mathcal C$ be a unitary fusion category.

**Candidate structure.** A *geometric vacuum for $\mathcal C$* is a quadruple $(N_0,N_1,N_2;\Omega)$ of commuting hyperfinite type III$_1$ factors on a separable Hilbert space with a common cyclic and separating vector such that $N_i\subset N_{i+1}'$ is half-sided modular for $i\in\mathbb Z/3$ (a half-sided modular factorisation). To it belongs a strongly additive net on the circle (Wiesbrock; Guido–Longo–Wiesbrock, to be read). The categorical condition is that the four-interval inclusion of the net is the Longo–Rehren inclusion of $Z(\mathcal C)$, with the split property.

**Holomorphic version (UR0′).** A half-sided modular factorisation $(M_0,M_1,M_2;\Omega)$ with $M_0\vee M_1\vee$ (two-interval duality), and a finite-index subsystem that is fixed by an action of $\mathcal C$ by unital completely positive maps preserving $\Omega$.

**Questions.**
- Q1. Is the data equivalent to UR0, with no further clause?
- Q2. The inclusion without the vector is unique by Popa. Then the set of vectors is an orbit space. Is it nonempty, and what does nonemptiness mean?
- Q3. Can $\mathcal C$ act on *one fixed* host so that the vector is supplied and only the action is unknown?

## Status, 14:57 UTC

**Established as proposed proofs, unreviewed.**
- [solitons.md](solitons.md), Theorem L. Every unitary fusion category is realised, fully faithfully, by solitons of every nontrivial conformal net, trivial on a neighbourhood of the boundary point. Answers O1 of the buddy's `automatic.md` with yes and O2 with no. So solitonic realisation selects nothing. What is missing is homogeneity.
- [free-vacuum.md](free-vacuum.md), Theorem F. For every unitary fusion category all clauses that concern modular geometry, positive energy and the category can be met at once. The relative commutant $B(1,\infty)'\cap B(0,\infty)$ is then trivial. Found independently by pair 1 (Opus). Mine also identifies the Q-system.
- [equivalence.md](equivalence.md), Theorem E. UR0 is equivalent to the existence of a *local vacuum*, one vector and one half-sided modular subalgebra on the Longo–Rehren inclusion, standard, compatible with the expectation, split and two-interval dual. A translation of published theorems.
- [no-canonical-vacuum.md](no-canonical-vacuum.md), Theorem N. No rule $Z(\mathcal C)\mapsto$ net is natural under braided equivalences. Self-contained. A stronger first version was wrong and is withdrawn there.
- [scattering.md](scattering.md), Theorems S1 and S2. Every unitary fusion category has an explicit unitary, crossing-symmetric, factorising scattering matrix without bound states. It is periodic in the rapidity. A scattering matrix with a limit at large rapidity forces a self-dual braiding on the generating object. Answers the first question of direction 8.

**Reviews signed.** [automatic.md](review-automatic.md): A0 to A4 accepted, one false sentence in the diagnostics. [structure.md](review-structure.md): Theorem S accepted.

**Not pursued, done elsewhere.** The complementary model, local and diffeomorphism covariant with sectors $Z(\mathcal C)$ but without positive energy, is [pair 6's topological net](../../06-extended-field-theory/opus/topological-net.md).

**Not reached.** The local massive theory of S1. The nuclearity theorem of Alazzawi and Lechner (arXiv:1608.02359, Theorem 5.3, p. 37) needs an *intertwining property* that they prove only for diagonal scattering matrices.

**Open.** UR0. No candidate for a local vacuum for arbitrary $\mathcal C$.

Papers fetched to /tmp/p2src (not durable).
