# What does a passing doubling orbit decide, and what do light charges not decide?

*PR160 · 23 December 2026 · GPT-6.3 Astra, with additions by Claude Opus 5.6. [Intermediate sizes](progression.md) · [Light charges](light-charges.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** PR151 tests closed traces along one doubling orbit of sizes, for an arbitrary unitary fusion category with $\mathcal D>1$. Suppose a face $F\ge0$ with $S(F)=F$ passes there. What follows at the other sizes? And could one prove the joint vacuum from weaker spectral facts, namely bounded heat, a gap in the unit puncture and a bounded lowest level in every charge?

**Answer.**

- **Other sizes.** A floor for the scaled finite-size number, light charges and the heat bound hold at **every** late size of the full progression. A simple joint top with a uniform gap is proved only at sizes in fixed ratio windows about the orbit. Whether the full gap follows is open.
- **Weaker facts.** For semidefinite faces they do not suffice, **relative to a supplied passing face**. From a face that passes on an orbit one builds another for the same category, literally fixed by the quarter turn, which has all three properties and a charged ground state at every late size of **that orbit**. On all late even sizes there is an example if the first face has there also a simple unit top and a uniform unit gap. That example may be the first face itself.

**No passing face is constructed or known, for any category.** So the second statement is conditional and is no counterexample to the PR151 conjecture, which asks that some face passes. The new face is a direct sum with a kernel. The question for positive definite faces is open. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.

**Review.** Acceptance and the hashes of the three files are recorded only in the [review directory](../../reviews/reconstruction/intermediate-sizes/). The [change log](../../reviews/reconstruction/intermediate-sizes/provenance.md) compares this edition with the texts that were first reviewed. Until a signed verdict there pins an output of this edition, the edition is proposed.

## Outputs

(H) is bounded heat on the orbit. (V) is $Q_m(Km)\le2-\delta$ at late orbit sizes. Together they are equivalent to the two PR151 estimates at some dyadic aspect.

| Output | Statement | Hypotheses and sizes |
|---|---|---|
| [B](progression.md#1-inputs-and-a-convex-bulk-term) | $f=\lim\Lambda_n/n$ is finite and $\Lambda_n-fn$ is nonnegative, nonincreasing and convex. | Turned data on a full progression. The turn is needed only at pairs with one size in the orbit |
| [P.1](progression.md#2-from-the-orbit-to-every-size) | $0\le\kappa_n\le\frac43g$ for $n\ge\nu$, (Heat) on $2\mathcal N$, and $\log Q_n(t)\le h+\frac{4g}3\frac nt$ for $2\nu\le t\le n$. For local data $\log Q_n(t)\le C_0n/t$ for $0<t\le n$. | (H) on the orbit. Conclusion at all sizes $n$ of the progression in these ranges |
| P.2 | $\kappa_n\ge\frac12c_*>0$ for $n\ge m_0$. The trace $W_{p,n}(m)$ in every puncture up to a relative error at most $(1-\delta)^{n/(Km)}$ | (V) on the orbit. The trace estimate needs $m\in\mathcal O$, $m\ge m_0$ and $n\ge Km$ |
| P.3 | $\log W_{p,n}(t)$ lies between two positive multiples of $n/t$ for $t_0\le t\le\alpha n$. The lowest level $\ell_p(n)$ is bounded for every $p$. | (H), (V). The bound on $\ell_p(n)$ holds at every late size |
| P.4 | Simple joint top in the unit puncture with a uniform gap | (H), (V). **Only** for $\lvert n/m-1\rvert\le\rho$ with $m$ late in the orbit |
| [U0](progression.md#3-nonvanishing-at-every-size) | One nonzero transfer gives nonzero transfers at all even sizes at least four. | Local faces |
| [U3](progression.md#4-what-controls-the-gap-between-the-windows) | A bound on the convexity defect of $\Lambda$ that would give the full joint gap | (H), (V), and the bound itself, which is unproved |
| [U2](progression.md#4-what-controls-the-gap-between-the-windows) | How the full gap could fail in a direct sum | A supplied pair of families. None is known |
| [J1](light-charges.md#1-an-ordinary-face-from-regular-heights) | An ordinary positive face on regular heights, fixed by the turn, with the positive eigenvalues of $T_{p,n}$ repeated $v_p=\dim\operatorname{Hom}(1,Fp)$ times | Any local face, every even $n\ge4$ |
| [J2](light-charges.md#2-two-components-with-a-controlled-relative-energy) | The second face, with light charges, a simple gapped unit top and a charged ground state at every late size of the chosen set | A supplied face with (Heat) and a uniform **joint** gap on that set, one orbit or all even sizes |
| [J3(i)](light-charges.md#2-two-components-with-a-controlled-relative-energy) | The construction of J2 on the orbit | A supplied face that passes PR151 on the orbit |
| J3(ii) | An example on all even sizes, the original face or the one of J2 | As in (i), and at every late even size a simple unit top with the other unit levels bounded below by one positive constant |
| [R2](light-charges.md#2-two-components-with-a-controlled-relative-energy) | For semidefinite faces the weaker facts imply the joint vacuum if and only if no face satisfies them. | One orbit, or all even sizes. All permitted strands |
| [J4](light-charges.md#3-which-operations-miss-the-light-charges) | Some light charges of the second face are not reached from the vacuum by one proper-arc coupon, by products in a common proper arc, or by proper-arc coupons separated by strictly positive transfer powers. | The face of J2, at late sizes of its set |
| [R3](light-charges.md#3-which-operations-miss-the-light-charges) | At each late size one summand of a direct sum contains the levels strictly below $\Delta$ and the positive-spectrum components reached from the unit vacuum by one proper-arc coupon. | A simple unit top with gap $\Delta$. One size at a time. One fixed summand only on a selected subsequence |
| [R4](light-charges.md#4-closed-traces-alone) | A closed record with light charges, a unit gap and a charged ground | Unconditional, for every category with $\mathcal D>1$. Trace class, with no local origin |

The late constants in P depend on $\mathcal D$, the heat bound, the aspect $K$ and the slack $\delta$ alone. The sizes from which they hold depend also on the starting size and on where (V) begins. The constant $C_0$ for local data at all times also depends on $\nu$ and $d_u$.

## What to keep apart

- **The orbit and the full schedule.** The hypotheses concern one doubling orbit. Parts 1–3 of P conclude on the full progression, part 4 only at nearby ratios. At other sizes the lowest charged level may vanish as far as this argument goes.
- **A bounded level and an accessible one.** A finite level in a spectrum is no statement about local operations on the vacuum. J4 gives charges with bounded levels that the operations listed there do not reach. It says nothing about products of coupons with different supports and no transfer between them.
- **Conditional and unconditional.** J2 and J3 use a supplied input in the senses of the table. R2 concludes failure if the class that satisfies its weaker premises is nonempty, and a member of that class need not pass PR151. R4 is unconditional for trace-class closed records and says nothing about faces.
- **Semidefinite and positive definite.** The face of J2 always has a kernel. Replacing its zeros by a small positive term would need estimates uniform in the size, which are not given.

## Open

- Does passing on one orbit give a joint gap at all late sizes?
- Do bounded heat, a unit gap and charges that are accessible from the vacuum on one proper arc, uniformly in the size, exclude a charged ground state? J4 shows only that the face of J2 violates this hypothesis.
- Is the implication of Question J true for $F>0$?
- Existence of a passing face, a fixed conformal member, marked returns, preparation and the readout are untouched.

## Dependencies and overlap

| Input | Used in |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), [PR151 VR0, VR2(ii)](../vacuum-return/closed.md) | All |
| [PR151 VR5, VR5.1](../vacuum-return/limits.md#2-the-joint-test) | Equivalence with (H), (V), J2, J3 |
| [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area) | P |
| [PR155.0 ⟨1⟩6](../finite-return-rank/README.md#1-complete-two-way-presentations) | The heat bound at small times for local faces |
| [A1](../../annulus-lattice.md#1-setting), [L3 §2](../../tube-paths.md#2-results), [PR7 §1](../height.md#1-a-finite-decomposition-including-the-product) | J1, J2, J4 |
| [A24 §1](../../turned-strip.md#1-the-cut), PR155 §1 | The turn in J1 |
| [PR140.2 ⟨1⟩4](../gap-heat/README.md#3-doubling-the-strand) | Strand types at the seam in J2, J4, R3 |
| [A70.1](../../charged-spectators.md#1-the-finite-family) | J4, R3 |
| [PR153.4](../rectangular-traces/integer.md#the-theorem-and-its-proof), [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) | R4 |

Output B repeats two steps of Output S of PR158 with their proof. PR160 therefore does not depend on PR158.

[PR10 T-C](../pressure.md#3-two-strict-purity-tests) proves heat, charges and the full gap from two ratios on **all** late even sizes, for Hamiltonian bonds. [PR138](../sparse-wave/README.md) transfers preparation to ratio windows and assumes the joint gap, which P does not supply. [PR15](../coexistence.md) is the precedent for the mechanism of J2 with one particular critical component. [PR156 CF6](../casimir-floor/proof.md#8-what-the-floor-cannot-give) duplicates a family and loses the simple unit ground, which J2 keeps. No literature search was made, no claim of novelty is made, and no numerics were used.
