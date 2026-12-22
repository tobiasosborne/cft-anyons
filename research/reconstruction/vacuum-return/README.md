# Which condition forces one simple vacuum in all punctures together?

*PR151 · 22 December 2026 · Claude Opus 5.6. [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take an arbitrary nontrivial unitary fusion category $\mathcal C$ and a family of positive transfers on all punctures whose closed traces are exchanged by the categorical quarter turn. Compare its closed traces across repeated doubling of the size. What forces every limit to have one joint ground state, in the unit puncture?

**Answer.** Follow one orbit of doubled sizes. Once the heat is bounded there, one strict inequality between unit traces at some fixed dyadic aspect, uniform in the size, is necessary and sufficient. Positivity, the turn, an exact return and a simple unit ground do not suffice, for any $\mathcal C$. The turn also gives an estimate for one doubling: in a continuous family of transfers on fixed spaces, the members below a threshold at some size of an orbit form an open set, and they converge doubly exponentially to a constant record with one unit ground. Every other member stays at or above the threshold at every size of the orbit. **The study exhibits no finite-dimensional local rule that satisfies the bounded heat and the inequality, and gives no way to choose one from an arbitrary $\mathcal C$.** This is the open step.

**Scope.** These are statements about closed traces. Doubling compares the aspect and puncture coordinates of the spectra at different sizes. The identification of retained local variables and the integration of marked words, which a Wilsonian return requires, are not treated.

**Review.** The [recheck](../../reviews/reconstruction/vacuum-return/recheck-sol.md) by GPT-6.2 Sol accepts VR0–VR6, with VR3.1 and VR5.1, at the hashes of the three modules below. The [first report](../../reviews/reconstruction/vacuum-return/review-sol.md) concerns the previous edition and contains the step checks. The recheck accepted an earlier edition of this guide with stated repairs of its wording. Those repairs were made afterwards, with small later changes of wording and status. **The present guide contains no proof and was not refereed separately.**

| Reviewed module | SHA-256 |
|---|---|
| `closed.md` | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| `doubling.md` | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` |
| `limits.md` | `95b85ee36475db675dd989b71c480b81922c9b7f443e1e61bbeb53506221d6cd` |

| Part | Output | Review |
|---|---|---|
| [Closed traces](closed.md) | VR0. The turn puts a top eigenvalue in the unit puncture. VR1. Exact returns have $\kappa\ge0$, with $\kappa=0$ only for $D=0$. The neutral ratio $\alpha$ and its limit. VR2. At bounded unit heat the positive values of $\kappa$ are bounded below. Constant records exist for every $\mathcal C$. | [recheck](../../reviews/reconstruction/vacuum-return/recheck-sol.md) |
| [Doubling](doubling.md) | VR3. $\varepsilon_{2n}\le84\mathcal D^3\varepsilon_n^2$ below $\varepsilon_0(\mathcal C)$. VR3.1. All levels and compact sets of aspects, the limit $v=Cv$, openness. | [recheck](../../reviews/reconstruction/vacuum-return/recheck-sol.md) |
| [Limits](limits.md) | VR4. The invariant compact set of limits. VR5. The joint test is equivalent to a simple joint ground of all limits, and then every charge and $1/b$ heat growth follow, without convergence. VR5.1. Under the joint test the heat bound is equivalent to a Casimir bound. VR6. What relabelling symmetries add. | [recheck](../../reviews/reconstruction/vacuum-return/recheck-sol.md) |

**Inputs for families.** $T_{p,n}\ge0$ on finite-dimensional spaces, for all $p\in\operatorname{Irr}Z(\mathcal C)$ and sizes closed under doubling, not all zero at any size, with the exact turn of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace). No Hamiltonian, stencil, speed, target theory or property of a special $\mathcal C$ is used. VR0(iv) gives such data for every $\mathcal C$ from any $F\ge0$ with $S(F)=F$ and nonzero transfers. VR1 and VR2(i) concern records (E), whose inputs are stated there.

**Notes on the reviewed text.** The recheck asks for four clarifications of remarks in the modules. They change no output, and are recorded here so that the reviewed files keep their hashes. In the reading of VR2, *any relabelling* means any group $\Gamma$ of label permutations that fix $1$ and commute with $C$, and the record in (iii) has several unit grounds only for $\lvert\Gamma\rvert>1$. Two copies of it have $N_1=2\lvert\Gamma\rvert$ in every case. In the comparison with PR10, one ratio replaces two only together with (Heat) or the Casimir bound of VR5.1. The step from the Casimir bound to (Heat) uses the power comparison of PR10 T-C, and the converse uses exact telescoping. In the reading of VR6, the two gains from a symmetry need $\mathfrak V_\Gamma=\varnothing$ and $\mathfrak N_\Gamma=\{e_1\}$ respectively.

## The uniform tests

With $\lambda_n=\|T_n\|$ and $K=2^J$, $J\ge1$,
$$
 1+\varepsilon_n=\frac{\operatorname{Tr}T_{1,n/2}^{\,n}}{\lambda_n^{n/2}},\qquad
 \pi_n(K)=\frac{\operatorname{Tr}T_{1,2Kn}^{\,n}}{\mathcal D\,(\operatorname{Tr}T_{1,Kn}^{\,n})^2},\qquad
 \alpha_n(K)=\log\frac{\operatorname{Tr}T_{1,n}^{Kn}}{\operatorname{Tr}T_{1,Kn}^{\,n}} .
$$
The number $\varepsilon_n$ is defined for $n\in2\mathcal N$. Rows three to five assume the second row. All limits are along one orbit $n=\nu2^k$. *Every limit* means every member of $\Omega$ at every shift.

| Uniform statement along the orbit | What it gives |
|---|---|
| $\varepsilon_n\le\varepsilon_0$ at one size | Convergence to a constant record $v=Cv$, $v_1=1$ (VR3, VR3.1) |
| $\sup_n\varepsilon_n<\infty$ | Nonempty compact set $\Omega$ of closed spectral limits with $S\Omega=\Omega$ (VR4) |
| $\liminf_n\lvert\alpha_n(K)\rvert>0$ at one $K$ | No limit is a balanced sum at the aspect $K$, so none is balanced at all aspects. The ground states may still be several, or charged (VR4(iv)) |
| $\limsup_nq_n(Kn)<2$ at one $K$, with $q_n(m)=\lambda_n^{-m}\operatorname{Tr}T_{1,n}^m$ | Simple *unit* ground in every limit. Charged ground states may remain, unless the family is also $\Gamma$-covariant with $\mathfrak N_\Gamma=\{e_1\}$, as in VR6(ii) |
| $\liminf_n\pi_n(K)>\frac12$ at one $K$ | Simple *joint* ground in every limit, a uniform joint gap, every charge, infinite-dimensional sectors and heat of order $1/b$ in the logarithm (VR5). Conversely a simple joint ground in every limit gives this inequality at some $K$ |

The words *massive*, *coexisting* and *critical* occur in no hypothesis or conclusion. A reader may call a constant record $v=Cv$ with $v_1=1$ a massive phase, one with $v_1\ge2$ a coexistence, and a balanced unit trace times $v$ a neutral spectator. These limit records have $\alpha=0$ and joint ground weight at least $\mathcal D\ge2$. The last row excludes all of them.

## Points settled in the audit

- **When $\alpha$ vanishes.** It vanishes identically for the limit of a contracting rule and for explicitly balanced records. At finite sizes of a contracting rule it can be nonzero. There $\alpha_n(K)\to0$ as $n\to\infty$ at fixed $K$. In the other order, at fixed $n$ and $K\to\infty$, it tends to $\log(\mathcal DN_1/\sum_pd_pN_p)$ with the exact finite-size multiplicities. This equals $\log\mathcal D$ exactly when every top eigenvector at that size lies in the unit puncture (VR3.1(ii)).
- **Unit and joint vacuum.** $N_1=1$ does not give a simple joint ground, by $v^0$ in VR2(ii). $\alpha\to\log\mathcal D$ at large aspect says that all ground states are neutral, and not that there is one. The joint tests are $\limsup_nQ_n(Kn)<2$ and $\liminf_n\pi_n(K')>\frac12$. They are equivalent under the heat bound, with possibly different $K$ and $K'$. The strict uniform limits matter. A bound at one size counts ground states at that size only.
- **What $\varepsilon_n$ controls.** Below $\varepsilon_0$ it controls every level at that size and the number of low ones, and all aspects in a compact interval of $(0,\infty)$ uniformly as $n\to\infty$. It does not control infinite aspect at fixed $n$. Above $\varepsilon_0$ its boundedness gives the heat bound of VR4 and nothing about ground states.
- **Cycles.** The argument allows $\Omega$ to contain a scale cycle, or to be a larger set without a fixed point. Whether data (F) can have a cycle is open. If the joint test passes, the conclusions of VR5 hold for every member, with a scale-dependent constant $\kappa^{(a)}$ in the heat law. For a fixed member this is the law of [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) at dyadic aspects. Existence of a fixed member is not shown.

## What failed

- **Exact return and symmetry alone.** Two obstructions hold for every $\mathcal C$ (VR2). A constant record with $v_1=1$ satisfies positivity, the turn, an exact return and a simple unit ground, and its joint ground is not simple. For any group $\Gamma$ of label permutations that fix $1$ and commute with $C$ there is an invariant constant record, with $v_1=\lvert\Gamma\rvert$. A nonempty class of records that contains $Z+Z$ with each $Z$ cannot force simplicity. Covariance under $\Gamma$ excludes $v_1=1$ at all sizes if $\mathfrak V_\Gamma=\varnothing$. It cannot exclude $v_1\ge2$. Where it acts trivially on the labels it excludes nothing (VR6).
- **Continuity in a parameter.** Two contracting rules with different $v$ in a connected family force a parameter where $\varepsilon_n\ge\varepsilon_0$ at all sizes of the orbit (VR3.1(iii)). That parameter can still have several ground states in the limit.
- **Contraction near several constant records.** We found no analogue of VR3 near $v_1\ge2$. Heuristically, splittings between the components enter at first order. This is not an estimate.
- **Heat from the joint test.** The joint test alone was not shown to bound $\varepsilon_n$. VR5.1 isolates the missing Casimir bound. For Hamiltonian bonds under condition (R) it is [PR10 T-B](../pressure.md), which does not cover a general positive gate.

## The remaining obstruction

> **Conjecture.** For every unitary fusion category with $\mathcal D>1$ there are a symmetrically self-dual $u$, with $uu$ generating and containing $1$, an $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$, an even $\nu\ge4$ and $K=2^J$ with $J\ge1$, such that the transfers $T_n$ of VR0(iv) are nonzero for $n=\nu2^k$, $k\ge0$, the limit $f=\lim_k\Lambda_n/n$ is finite, and
> $$
>  \sup_k\,n(\Lambda_n-fn)<\infty,\qquad\liminf_{k\to\infty}\frac{\operatorname{Tr}T_{1,2Kn}^{\,n}}{\mathcal D\,(\operatorname{Tr}T_{1,Kn}^{\,n})^2}>\frac12\qquad(n=\nu2^k).
> $$

For given $u,F,\nu$ the two inequalities, for some $K$, hold if and only if $\varepsilon_n$ is bounded and every closed spectral limit of the orbit has a simple joint ground (VR5, VR5.1). They involve only the unit puncture, since $\lambda_n=\|T_{1,n}\|$. The set $\{F\ge0:S(F)=F\}$ is a convex cone. For every $\mathcal C$ it contains the contracting projection of VR2(ii). Nonzero transfers and the two estimates are further requirements on $F$. The missing idea is a reason, valid for every $\mathcal C$, why some $F$ in the cone keeps the second ratio above one half with uniform slack. A size $n\in2\mathcal N$ of the orbit with $\varepsilon_n\le\varepsilon_0$ forces a constant limit with $v_1=1$ and $\pi_n(K)\to1/\mathcal D\le\frac12$, so a rule that passes on the orbit has no such size. Staying above $\varepsilon_0$ is not enough, because a constant record with $v_1\ge2$ does so too.

Even if the conjecture holds, three tasks remain for the programme, and none follows from it. One must show that the limit set contains a fixed record. Preparation of all states from the vacuum by marks is needed, since the joint test allows a further component that starts at positive level. The [readout](../transfer-readout/README.md) of locality and an energy density has further hypotheses. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.
