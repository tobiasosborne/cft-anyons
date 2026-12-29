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

## Status, 14:50 UTC

**Established as proposed proofs, unreviewed.**
- [equivalence.md](equivalence.md), Theorem E. UR0 is equivalent to the existence of a *local vacuum*, one vector and one half-sided modular subalgebra on the Longo–Rehren inclusion, standard, compatible with the expectation, split and two-interval dual. A translation of published theorems.
- [free-vacuum.md](free-vacuum.md), Theorem F. For every unitary fusion category all clauses that concern modular geometry, positive energy and the category can be met at once. The relative commutant $B(1,\infty)'\cap B(0,\infty)$ is then trivial. So the content of UR0 is the cyclicity of $\Omega$ for the relative commutant, with the split property. The factors are not claimed to be hyperfinite.
- [no-canonical-vacuum.md](no-canonical-vacuum.md), Theorem N. No rule $Z(\mathcal C)\mapsto$ net is natural under braided equivalences. Self-contained. It closes every uniqueness principle whose input is the centre alone. A stronger first version was wrong and is withdrawn there.
- [scattering.md](scattering.md), Theorems S1 and S2. Every unitary fusion category has an explicit unitary, crossing-symmetric, factorising scattering matrix without bound states. It is periodic in the rapidity. A scattering matrix with a limit at large rapidity forces a self-dual braiding on the generating object. Answers the first question of direction 8.

**In progress.** The local theory of S1. Second quantisation with $-S$, wedge algebras, modular nuclearity, local algebras in two dimensions, for every $\mathcal C$. This would give locality and positive energy with the symmetry $\mathcal C$, massive and not conformal. Sources to read: Lechner math-ph/0601022, Alazzawi–Lechner 1608.02359, Buchholz–Lechner math-ph/0402072.

**Open.** UR0. No candidate for a local vacuum for arbitrary $\mathcal C$.

**Buddy.** At 14:46 UTC the Fable ledger holds a formulation and a list of sources, no claim to review yet.

Papers fetched to /tmp/p2src (not durable).
