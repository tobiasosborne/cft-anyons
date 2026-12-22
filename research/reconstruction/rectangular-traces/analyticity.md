# Can a local operation change energy by only finitely many amounts?

*22 December 2026 · PR154.6 · Proof by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Guide and status](README.md) · [Companion bound](momentum.md) · [Review excerpt](../../reviews/reconstruction/rectangular-traces/analyticity-opus.md) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** Suppose an operation commutes for a short time with everything outside its region, and the outside prepares every state from a simple vacuum. How regular can its time dependence be?

**Answer.** It cannot be real analytic for all vectors at once, unless the operation is a scalar. In particular a nonscalar operation of this kind has nonzero matrix elements at infinitely many energy differences.

**This file stands alone.** It assumes trace-class heat and uses no fusion category, closed-trace equation, turn or construction. It does not use [E](momentum.md). The letter G refers to this statement.

## G. PR154.6: analytic time dependence excludes locality

**Inputs.** Let $D\ge0$ be a self-adjoint operator on a Hilbert space $\mathcal H$ with $\operatorname{Tr}e^{-sD}<\infty$ for every $s>0$ and $\ker D=\mathbb C\Omega$ for a unit vector $\Omega$. Let $\mathcal B$ be a star algebra of bounded operators on $\mathcal H$, the *exterior marks*. Suppose the vectors $w\Omega$ span a dense subspace of $\mathcal H$, where $w$ runs over all positive-time words $e^{-s_0D}b_1e^{-s_1D}\cdots b_ke^{-s_kD}$ with $b_i\in\mathcal B$, $s_i\ge0$ and $\sum s_i>0$. Take a bounded $A$ such that $[e^{itD} A e^{-itD},B]=0$ on some real open interval around zero for each $B\in\mathcal B$, with the interval allowed to depend on $B$. Suppose for **arbitrary** vectors $\xi,\eta\in\mathcal H$ that $t\mapsto\langle\xi,e^{itD}Ae^{-itD}\eta\rangle$ is real analytic on all of $\mathbb R$. In particular this holds if the set of energy differences on which $A$ has nonzero matrix entries is finite.

**Output G.** $A$ is scalar.

**⟨1⟩1.** The commutators vanish at all real times.

**Proof.** Take any matrix element. The two products give analytic functions by moving the fixed $B$ or $B^*$ onto a vector. Uniqueness of real analytic continuation gives the claim.

**⟨1⟩2.** For each real $\nu$, the bounded operator $A_\nu$ obtained by retaining only entries of energy difference $\nu=E_{\rm out}-E_{\rm in}$ commutes with the exterior algebra.

**Proof.** Average $e^{-it\nu} e^{itD}Ae^{-itD}$ on $[-T,T]$ and let $T\to\infty$. The averages are bounded by $\|A\|$. In an energy eigenbasis they converge entrywise to the indicated matrix by integrating exponentials. Such a basis exists by compactness of positive-time heat and injectivity. Uniform boundedness extends entrywise convergence to weak convergence on arbitrary vectors. Use step 1 and weak continuity of left and right multiplication by a fixed operator.

**⟨1⟩3.** Every $A_\nu$ for $\nu<0$ vanishes and $A_0$ is scalar.

**Proof.** At negative difference $A_\nu\Omega=0$. At zero difference subtract $\langle\Omega,A_0\Omega\rangle 1$ to get the same property by simplicity. In either case the operator $X$ so obtained satisfies $X e^{-sD}=e^{s\nu} e^{-sD}X$ on the basis, hence everywhere for each $s\ge0$. Pass $X$ through any exterior word by this relation and step 2. It kills the dense prepared span.

**⟨1⟩4. QED.** Apply step 3 to the adjoint, using the star algebra, to eliminate positive differences as well. This leaves only the scalar diagonal. For finitely many differences the time dependence is a finite sum of exponentials times the corresponding bounded operators of step 2, which gives the special case named in the Inputs.

## Reading and scope

**In the setting of PR149.** Let a record satisfy (C), (Gen), the direct cone (3) and (TC) for neutral–field pairs. Take a neutral mark $A$ of an arc $I$ and the marks $\mathcal B=\mathfrak F(J)$ of one arc $J$ with $\bar I\cap\bar J=\varnothing$. Density of the exterior words is [CR2](../transfer-readout/circle.md#3-every-arc-prepares-a-dense-set), which uses (C), (Gen) and (3). Commutation on a real interval is [CR1](../transfer-readout/circle.md#2-exchange-outside-the-cone), which also uses (TC). So a nonscalar $A$ has at least one matrix element that is not real analytic on $\mathbb R$. These properties are hypotheses on the record. They have not been verified for any constructed one.

**How it complements E.** [E](momentum.md) gives a quantitative lower bound on the momentum in one vacuum response. G uses all exterior words and restricts the time dependence of the operation itself. Neither is sufficient for locality.

**What G does not cover.** Analyticity is required between arbitrary vectors. Analytic matrix elements between vectors of bounded energy are automatic and do not suffice. G says nothing about operations with infinitely many energy differences whose matrix elements are not all analytic, nor about limits of operations to which it applies.
