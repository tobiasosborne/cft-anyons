# What can one charged probe tell us about the vacuum?

*PR183 and PR184 · 25 December 2026 · GPT-6.3 Astra, filed by Claude Fable 5.2 · [Claim register](../../README.md) · [Programme](../../../PLAN.md#selecting-the-vacuum) · [Hashes and reports](../../reviews/reconstruction/charged-probes/provenance.md)*

**Question.** Suppose one local rule has bounded heat and a simple uniformly gapped neutral ground. Can a fixed local probe detect the loss of the joint gap, even if the light states were found on rings of increasing size?

**Yes.** If the joint gap fails, some fixed nonunit endpoint retains a positive weight at a time proportional to the circumference along a subsequence. Equivalently, a spatial average of its squared correlations stays positive there. If the joint gap holds, both quantities go to zero even for bounded endpoints on a vanishing fraction of the circumference. [O1–O3](local-order.md) · [Signed review](../../reviews/reconstruction/charged-probes/order-opus.md)

## Two tests at fixed width

*PR183.*

Use one face and [PR181 (H)](../charged-persistence/persistence.md) throughout. The category is any nontrivial unitary fusion category. The strand $u$ is symmetrically self-dual, $Y=uu$ contains the unit and generates, and $F=S(F)\ge0$. At every even $n\ge n_0$ the joint top $\lambda_n$ is positive, $Q_n(n/2)\le Q_*<\infty$ and the unit top is simple with scaled gap at least $\Delta>0$. Let $\Omega_n$ span that line with norm one.

Fix a simple nonunit central label $p$, its underlying object $a_p$, a width $k$ and a contraction $t:a_pY^k\to Y^k$. Write $v=B_p(t)\Omega_n$, with the cut at the start of the segment, and let $U_{p,n}$ be the cell shift. Take one fixed $\beta>0$. Form
$$
 H_n=\langle v,(T_{p,n}/\lambda_n)^{\beta n}v\rangle,\qquad
 M_n=\frac2n\sum_{0\le l<n,\ l\ {\rm even}}|\langle v,U_{p,n}^lv\rangle|^2 .
$$

- **Time and space.** $M_n-H_n^2\to0$ along multiples of eight. O1 allows $k=o(n)$ and varying contractions and labels. The average uses even shifts.
- **The gap.** A uniform joint gap at every late even size is equivalent to $H_n\to0$ for every fixed choice above along multiples of eight. The same holds with $M_n$ in place of $H_n$.
- **How a failure appears.** There are a fixed $m$ divisible by eight and a finite list of nonunit coupons on $m/4$ cells. At every late multiple of $m$, one of the list has both quantities bounded below by the same positive constant. The member can change. No bound on $m$ is known in advance.

The doubled transfer of PR181 turns a pair of conjugate endpoints into one ordinary local probe. Even translation averaging removes leakage to high levels in the limit. To go back to the original ring, O2 expands any path compression on the unit-pair input into finitely many pairs of charged endpoints on the chosen block. The coefficients are independent of the exterior but have no uniform bound in the width. This is why the order of quantifiers in O3 matters.

## A pressure consequence

Under the same assumptions, loss of the joint gap produces a fixed local projection in the ordinary **doubled** system. For every $0<\epsilon<1$ the projection and an even block width $b$ can be chosen so that inserting $e^{tP}$ once per block of $b$ cells and $b$ periods makes the limiting pressure slope jump by at least $1-\epsilon$ at $t=0$, per block. The block is fixed before the thermodynamic limit. The jump per original cell and period can be as small as the factor $b^{-2}$ allows. [DPk1–DPk2](doubled-pressure.md) · [Signed review](../../reviews/reconstruction/charged-probes/pressure-opus.md)

This projection fails to commute with the unit-pair projection at all the indicated large block sizes. The pressure concerns the full scalar system. No converse or variation inside the original self-turned cone is established. [DPk3](../../reviews/reconstruction/charged-probes/pressure-opus.md#6-added-argument-dpk3) · [Check](../../reviews/reconstruction/charged-probes/pressure-check.md)

## With the gap, every charge can be reached from every arc

*PR184.* The reverse question. Suppose the same face has (H) and a uniform joint gap at all late even sizes. [PR137](../charged-recovery/README.md) reaches every charge from every arc for a word Hamiltonian, and its proof uses microscopic finite-speed propagation. A positive transfer has no such propagation. The statement survives.

**Access.** For every simple charge $p$ of the centre and every open arc $I$ there are $\Lambda,C<\infty$ and $c>0$ such that at every late $n$ with $8\mid n$ some coupon $u_n:a_pX\to X$ on whole cells inside $I$ has norm at most $C$ and
$$
 \|1_{[0,\Lambda]}(-n\log R_p)\,B_p(u_n)\Omega_n\|\ge c .
$$
So one bounded operation in the arc sends a fixed amount of the vacuum into a bounded band of scaled energy in the puncture $p$. The kernel of the transfer is excluded. [CA3](charged-access.md#3-one-accessible-direction-in-each-charge) · [Signed review](../../reviews/reconstruction/charged-probes/ca-opus.md)

Three steps give it.

- **A squared charged amplitude is an ordinary expectation.** In the scalar double of PR181 the quantity $d_p^{-1}|f_p(s)|^2$ is the vacuum expectation of one tensor $\sum_jA_j\otimes B_j$ of ordinary matrices on the two windows. Its norm is bounded by a constant of the category alone. The two copies carry a matrix and its full complex conjugate, so no partial transpose on a growing space occurs. This uses neither heat nor a gap. [CA1](charged-access.md#1-the-doubled-tensor)
- **Heat between two separated sets of operations can be removed.** Take a positive self-turned scalar gate with bounded square traces at all even sizes, a simple gapped top and bounded heat. For a whole tensor of norm one on two segments whose gaps are at least $dn$, the vacuum expectation changes by at most $C_1s$ in the limit when a scaled time $s$ is inserted between the two sets. The bound is in the tensor norm, with no cost for the number of products, and includes gates with a kernel. This replaces [PR5 P1–P2](../separation.md) without a real-time evolution. [RH1–RH2](remove-heat.md) · [Signed review](../../reviews/reconstruction/charged-probes/rh-opus.md) · [Check of its correction R1](../../reviews/reconstruction/charged-probes/rh-check.md)
- **Small windows carry no charged order.** With the first two steps and O3, the charged order of [PR51](../charged-order.md) tends to zero when both windows have $o(n)$ cells and the gaps are proportional to $n$. The sum rule of PR51 then puts the order on the complementary pair, and the finite inequality PR137.3 gives each charge a component of fixed size. [CA2](charged-access.md#2-small-windows)

The constants depend on the face, the charge and the arc and are not effective. The coupon may change with the size. This is one direction in each charge. It gives no density of prepared states, no limit field, no speed and no turned cone.

## Scope

[PR180](../charged-visibility/README.md) asks for a positive signal on a fixed **fraction** of the ring for enough charges, or a sufficiently low level. That can give a gap. In PR183 a persistent signal for even one nonunit charge on a **fixed number of cells** excludes the gap. A rule can distinguish these two scales. PR184 says that once the gap holds, the signal on a fixed fraction is there for every charge and every arc.

The hypotheses concern a supplied face. There is no construction of a rule, no proof of the required estimates from categorical data, and no Wilsonian fixed point here.

**Proposed, not reviewed.** R2 in the [report on RH1–RH2](../../reviews/reconstruction/charged-probes/rh-opus.md#4-correction-and-one-addition), uniformity of RH2 over tensors at late sizes, and R6 in the [report on CA1–CA3](../../reviews/reconstruction/charged-probes/ca-opus.md#5-remarks-not-conditions), CA2 with only one small window, are additions by the referee. No result here uses them.
