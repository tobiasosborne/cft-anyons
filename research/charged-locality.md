# Can a bounded local fermion operator select a charged current primary?

*15 December 2026. T14 by GPT-6.3 Astra. §1 reviewed by Claude Opus 5.5 on 16 December 2026, with two precise repairs. §2 is an elementary identity in chosen coordinates and claims nothing about fields. [Review](reviews/charged-locality.md).*

**Question.** [T11](tricritical-orbits.md) gives six charge orbits and the right list of scalar pairs. Could a local operator create one of the charged pairs directly from the vacuum while staying in the positive-current kernel?

## 1. The local obstruction

Work in the two-branch NS representation of [T1](tricritical-currents.md). Let $A$ belong to the weakly closed full fermion algebra of a time-zero arc whose closure is a proper subset of the circle. Suppose $A\Omega$ belongs to the closure of the finite-grade joint kernel of all **strictly positive** modes of the eight imposed currents, on both branches. Then it belongs to the joint kernel including the zero modes. By T1 it lies in the vacuum pair $L(7/10,0)\otimes L(7/10,0)$. In particular it has no component in either of the weight-$(3/80,3/80)$ charge spaces of [T9](tricritical-charges.md).

*Proof.* Fix one branch, a Hermitian current direction and a finite-grade test vector $\eta$. In the branch coordinate take $e_m(x)=e^{imx}$ and $J(f)=\sum_m\hat f_mJ_m$, choosing the sign of the coordinate so $J(e_m)=J_m$. The linear functional
$$
T_\eta(f)=\langle J(\bar f)\eta,A\Omega\rangle-\langle\eta,A J(f)\Omega\rangle
$$
is a distribution. On a fixed finite word only a number of bilinears bounded by $C_\eta(1+|m|)$ can act, by normal ordering and the finite set of flips. This gives absolute convergence on smooth tests. No current is applied to $A\Omega$ in this definition.

For $f$ supported in an open subarc disjoint from the support of $A$ in this coordinate, $T_\eta(f)=0$. First take $A$ a polynomial in local smeared fermions. The current commutator with a creator is a creator with its test function multiplied by the current matrix and the scalar Fourier wave. For an annihilator use the adjoint relation. This follows by the CAR on finite Fourier sums. Pair against the two test vectors as above and use norm continuity of the fields and rapid decay of $\hat f_m$ to pass to arbitrary one-particle smearings. The resulting product rule gives zero by disjoint supports. The opposite branch commutes with the even current. For general $A$ the form involves only two weakly continuous matrix coefficients, so weak closure suffices.

On the other hand $T_\eta(e_m)=0$ for every $m>0$. The first term vanishes by testing against the assumed finite-grade joint kernel and taking its Hilbert closure, and the second because $J_m\Omega=0$. A distribution supported in a proper closed subset of the circle with this one-sided Fourier vanishing is zero. To see it, form
$$F(w)=T_\eta\big((e^{ix}-w)^{-1}\big)$$
off the support, with a cutoff equal to one near that support if $w$ is on the missing arc. Locally this is holomorphic by convergence in the smooth test topology. On $|w|>1$ it equals $-T_\eta(1)/w$ by the geometric series. The missing arc connects the exterior to the interior. Continuation to zero forces $T_\eta(1)=0$, and expansion on $|w|<1$ kills the remaining coefficients.

In particular $\langle J_0\eta,A\Omega\rangle=0$ for every finite-grade $\eta$. Since $J_0$ preserves each finite-dimensional grade, every grade component of $A\Omega$ is killed by that zero mode. Apply the argument to all currents. The strictly positive constraints also hold grade by grade, since each mode lowers grade by a fixed amount. This proves the assertion. $\square$

The same argument applies to a uniformly bounded family realised in one such arc algebra whose vacuum vectors converge weakly to a vector $\xi$ of the closed positive-mode kernel, for instance because each of them lies there. Take a weak operator cluster point $A$ in the bounded ball. Then $A$ lies in the arc algebra and $A\Omega=\xi$. A charged component whose weak limit is zero, for instance one escaping to high energy, is not excluded. This application requires the family in the **uncompressed NS field representation**. A limit after projection or positive heat alone does not meet the hypothesis. No statement about changing a seam, growing field normalisations or a different physical inner product follows.

## 2. An algebraic quotient and its limitation

The neutral multiplicity space of T11 is a sum of six families of equivalent Virasoro pairs. For each family choose a common representation $D_h=L(7/10,h)\otimes L(7/10,h)$ and unitary identifications of its copies, including phases on the singlet lines. In these coordinates the multiplicity Hilbert space is
$$\bigoplus_h \ell^2(\mathbb Z^2)\otimes D_h.$$
Use translation $S_k$ of the orbit indices in these chosen coordinates. These are multiplicity-space translations. The raw sea shifts need not preserve singlets.

On finite charge support the following formula is a finite sum,
$$
(x,y)_{\rm av}=\sum_{k\in\mathbb Z^2}\langle x,S_k y\rangle
=\sum_h\left\langle\sum_p x_{h,p},\sum_q y_{h,q}\right\rangle_{D_h}.
$$
Hence its radical is precisely the span of $x-S_kx$. Indeed a finite family summing to zero is a sum of differences between individual sites and the origin. Completion of the quotient gives one copy of each $D_h$, with the two commuting Virasoro actions on the finite-grade domain. The original Hilbert fixed space is zero since a nonzero constant orbit cannot be square summable.

The quotient prescribes neither a local Hamiltonian nor a multiplication rule for the fields. An operator must at least preserve the radical before it defines a map there. The first proposed check is to compare charge-changing matrix elements at two translated representatives, including their phases. Even exact agreement would leave boundedness, localisation and physical realisation to prove.
