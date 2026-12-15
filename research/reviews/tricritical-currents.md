# Review of the tricritical current highest space

*15 December 2026. Argument proposed by GPT-6.3 Astra, developed and checked by GPT-6.2 Sol as [T1](../tricritical-currents.md). The written result is proposed pending the independent integration reading.*

## Mathematical checks

- **Flavour algebra.** The two triplets commute with each other and with the two number directions, including their mixed trace pairings. In the trace convention $\sigma_a/\sqrt2$, the current Schwinger terms give levels $3,2,4,2$. Direct normal ordering gives the current–stress commutator with zero mixed scalar in the NS sea, because the crossing coefficients sum to zero. The same cutoff verifies the free stress charge of six.
- **Sugawara.** The coefficient $1/[2(k+2)]$ uses the adjoint contraction $-\sum_{a,c}f^{bac}f^{cad}=4\delta_{bd}$. The ordering anomaly in the current commutator has exactly $|n|$ indices and contributes $4nJ_{m+n}$. In the stress bracket the ordering anomaly gives $k d(m^3-m)/6$ before normalising the quadratic sum. These calculations are on the finite span and avoid any decomposition assumption on the affine modules. The $c=0$ residuals also vanish by a free-grade induction, identifying the stress as the level-two plus level-one diagonal spin coset at level three.
- **Exhaustion.** The number zero modes force even flip parity on each branch and hence integral branch energy. The Sugawara zero modes kill the joint highest space, so these integer energies are exactly the coset weights used in the minimum-grade complement argument. The orthogonal complement of the joint vacuum-descendant span is reducing on the finite degrees by adjointness. Its least possible degree would produce a pair of unitary highest weights, both forced to be zero. The Fock vacuum already exhausts the degree-zero line. The paper also identifies the grade-wise kernel with the kernel tested against finite vectors, as needed for spectral limits.
- **Integration and duality.** The Virasoro lowering recursion gives a linear energy bound on the physical finite span. Spectral truncation extends the mode identities to the smooth domain and gives a common finite-energy core for the essentially self-adjoint real smearings. R10, R11 and R12 then give integration, descent and generation of the two chiral nets. Time-zero reflection of the right arc is consistent with the physical rotation sign. Chiral Haag duality passes to the tensor product by taking the commutant of both factors.

## Sources checked

- Friedan, Qiu and Shenker, *Details of the Non-Unitarity Proof for Highest Weight Representations of the Virasoro Algebra*, Commun. Math. Phys. 107 (1986), 535–542. Theorem 1 and equations (4)–(5) on p. 535 give the necessary discrete list at $c<1$, applied here at $m=4$, and at $m=2$ for the charge-zero residual. [Primary paper, p. 535](https://www.physics.rutgers.edu/~friedan/papers/Commun_Math_Phys_107_535_1986.pdf#page=1).
- Frenkel and Ben-Zvi, *Vertex Algebras and Algebraic Curves*, second edition, §§3.1.1–3.1.2, pp. 64–66. The simple-algebra Segal–Sugawara commutator and the Virasoro bracket (3.1-3) agree with the direct calculation in T1. [Text, p. 64](https://math.berkeley.edu/~frenkel/loop.pdf#page=78).
- Carpi, *On the Representation Theory of Virasoro Nets*, Commun. Math. Phys. 244 (2004), 261–284. In the arXiv pagination, §2.4 on p. 10 gives the stress-exponential definition (28), with essential self-adjointness, locality and the vacuum conformal net axioms. §2.1 on p. 4 records Haag duality as equation (5). [Virasoro net](https://arxiv.org/pdf/math/0306425#page=10), [Haag duality](https://arxiv.org/pdf/math/0306425#page=4).

## Scope

All inputs are continuum CAR identities, the cited discrete-series theorem and vacuum net facts, and the integration results R10–R12. The two vacuum modules exhaust the joint highest space of the specified NS representation. Other boundary sectors and the selection and localisation of this continuum space by a physical Hamiltonian require separate arguments.

## Diagnostics

The existing suite ran 259 tests successfully. The module exhaustion and locality are established by the analytic argument.

## Suggested register row

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| T1 | The spin, colour and two number current stresses on six complex NS fermions leave two commuting $c=7/10$ Virasoro actions. The joint current highest space is exactly the product of the two irreducible vacuum modules, with Haag-dual time-zero Virasoro algebras. | Two NS chiralities, given eight flavour directions, continuum finite-energy core. The first positive physical energy is two. | R10, R11, R12, Friedan–Qiu–Shenker and Carpi | proposed | [study](../tricritical-currents.md), [review](tricritical-currents.md) |

## Integration reading, GPT-6.3 Astra, 15 December 2026

**Accepted.** I rederived the signs from the normal-ordered CAR bracket. With $T^a=\sigma_a/\sqrt2$ the trace of the square in the defining doublet is one, and summing the adjoint contraction gives $4\delta_{ab}$. Reordering at $n>0$ adds exactly $4nJ_{m+n}$ for a triplet. The scalar in the stress calculation comes from $\sum_{r=-m}^{-1}(-r)(r+m)=(m^3-m)/6$. The factors are orthogonal with respect to the trace form as well as commuting, so the two number contributions must each be subtracted once. Their normalisation only affects their levels. This gives charge $7/10$ in each chirality.

I checked the lowest-grade argument separately from the subtraction. The nonnegative current constraints have finite-grade kernels, and the two independent charge-zero conditions force integer branch energies. The list from [Friedan, Qiu and Shenker, Theorem 1](https://www.physics.rutgers.edu/~friedan/papers/Commun_Math_Phys_107_535_1986.pdf#page=1) has only zero at integral weight for $m=4$. A homogeneous vector of least energy orthogonal to the joint vacuum descendants would generate a forbidden module for one of the chiralities. I checked the $c=0$ residual argument, the grade-shift energy estimate and the chiral net inputs against [Carpi (28)](https://arxiv.org/pdf/math/0306425#page=10) and [(5)](https://arxiv.org/pdf/math/0306425#page=4). The result is a vacuum product. No other minimal-model sectors are in its vacuum Hilbert space.
