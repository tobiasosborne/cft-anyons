# What can a second vacuum of a positive transfer be?

*PR168 · 23 December 2026 · Claude Opus 5.6. [Separation and the zero algebra, PR168.0–PR168.5](algebra.md) · [Rings of nearly equal size, PR168.6–PR168.10](circles.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take a transfer on all punctures of an arbitrary nontrivial unitary fusion category $\mathcal C$ that is positive when the ring is cut into two halves. If a charged vector reaches the top of the spectrum in a limit, what is it? The [test of PR151](../vacuum-return/README.md) excludes such vectors by one threshold on a sum of traces. Which charges have to be excluded, and at what threshold?

**Answer.** Three statements, each under its own hypotheses.

- **Separation.** A charged vector close to the top has expectations on every neutral half-ring word that differ from those of the simple unit vacuum by at most the bound in PR168.2(iii). No heat bound and no locality is used. So the joint gap is the unit gap together with one test on pairs of charges (PR168.2, PR168.3).
- **Zero spaces.** Suppose that along a sequence of transfers some powers of the normalised transfers approach projections of fixed ranks $N_p$, one for each charge. This is hypothesis (Z). Then $\bigoplus_pN_pp$ carries a C\*-algebra object of $Z(\mathcal C)$. It is connected if and only if $N_1=1$. It need not be commutative (PR168.4). At finite size one tolerance serves all transfers, sizes and amounts of memory, for a given bound on the rank (PR168.5).
- **Commutativity.** For a local self-turned rule with bounded heat on an orbit, each closed limit and scale with a **simple unit ground** has a commutative zero algebra. So it is a connected étale algebra. The charges that occur have trivial twist and $\sum_pd_pN_p\le\mathcal D$. The test of PR151 holds with the least dimension $a^{\rm et}_{\mathcal C}$ of a nontrivial connected étale algebra in place of $2$, provided the unit sum alone stays below $2$, both as strict upper limits along the orbit (PR168.9, PR168.10).

**These are statements about supplied transfers.** No rule is constructed. A nontrivial étale zero algebra is **not** excluded, so the joint vacuum is not proved. For every $\mathcal C$ the contracting rules of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) have one, of dimension $\mathcal D$. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) and the [existence question](../../../PLAN.md#fixed-point-first) remain open.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/charged-zero-spaces/). Until a signed verdict there by a different model accepts an output, it is proposed.

## Hypotheses, kept apart

| Name | Content | Outputs that use exactly this |
|---|---|---|
| **(P)** | One nonzero completely positive map on the morphisms $Fz\otimes W\to Fz'\otimes W$ with the charge as a spectator, and a positive operator on each $\operatorname{Hom}(Fp\otimes W,W)$. No ring, size, turn or locality | PR168.2(i). PR168.5, where the closeness of a power to a projection, or flatness of $Q$, is assumed as displayed |
| (P) and a **simple unit top** at the one size | $\lambda$ is a simple eigenvalue of $T_1$ | PR168.2(ii), (iii), PR168.3(i) |
| (P) and a **uniform unit gap** along a sequence | Assumed in one direction of the equivalence, not derived | PR168.3(ii) |
| **(Z)** | A sequence of class (P) in which some powers of the normalised transfers approach projections $\Pi_p$ of fixed ranks $N_p$ that commute with the transfers | PR168.4(i). With $N_1=1$, PR168.4(ii), (iii). A simple unit top at each finite size does not give $N_1=1$ |
| **Rule (R)** | A local face $G\ge0$ with $S(G)=G$ on a symmetrically self-dual strand $u$, where $uu$ contains $1$ and generates $\mathcal C$, on even rings. Where its transfer is not zero it is of class (P) by PR168.1 | PR168.6, PR168.8(i) |
| (R), (Z), $N_1=1$ and the overlap (9) | A uniform positive overlap with the vacuum on slightly more than half of all late rings. No heat bound | PR168.7 |
| **(H)** | (R), a nonzero transfer at some even size at least four, and $\varepsilon_l\le E$ for $l\in2\mathcal O$, for one doubling orbit $\mathcal O=\{\nu2^k\}$ with $\nu\ge4$ even | PR168.8(ii), where also $\Gamma(e)<2$ is assumed. PR168.10, each part with its own test, at one size in (i) and along the orbit in (ii), (iii) |
| (H) and a **simple unit ground** in the limit | $N_1=1$ for one closed limit at one scale. (H) does not imply it | PR168.9 |
| **Joint gap** | The conclusion that is wanted. It is never derived without a further strict inequality | Equivalent forms in PR168.3(ii), PR168.10(ii) |

## Outputs

| Output | Statement |
|---|---|
| [PR168.0](algebra.md#2-local-rules-are-of-class-p) | Rectangular covariance of the bend and cyclic translates of proper words on rings with $N\ge2$ strands. A form of A1 |
| [PR168.1](algebra.md#2-local-rules-are-of-class-p) | Nonzero transfers of rules (R) on $n$ cells, $n\ge2$ even, are of class (P) on the half word $u^n$. So are nonzero compressions by an isometry on the half |
| [PR168.2](algebra.md#3-theorem-a-separation-at-one-size) | $\lVert T_1\rVert=\lambda$. For a simple unit top, $1-s^2\le2(1-\lambda^{-1}\langle\xi,T_p\xi\rangle)/(1-\lambda_2/\lambda)$ for the overlap $s$ of the vacuum with $\lvert\xi^*\rvert$. If a half-ring word of norm one has expectations in the lowest charged vector and the vacuum that differ by $\delta$, then $1-\lVert T_p\rVert/\lambda\ge\frac{\delta^2}8(1-\lambda_2/\lambda)$ |
| [PR168.3](algebra.md#3-theorem-a-separation-at-one-size) | The uniform joint gap holds if and only if the uniform **unit** gap holds and $\limsup_n\max_{p\ne1}\Pi^{(n)}_p(Kn)<1$ for one integer $K\ge1$, where $\Pi^{(n)}_p(k)$ is the pair number of the charge $p$ after $k$ steps |
| [PR168.4](algebra.md#4-theorem-b-the-zero-spaces-form-an-algebra-in-the-centre) | Under (Z), $\bigoplus_pN_pp$ carries a C\*-algebra object of $Z(\mathcal C)$ with neutral part of dimension $N_1$. For $N_1=1$ it is a connected Q-system up to equivalence, and each zero vector is $x_\xi\,\iota(\rho)$ with a limit operation $x_\xi$ on the half. The operator $L_\xi$ that it defines commutes with the limit projection $\Pi$ of the chosen powers, on every charged input |
| [PR168.5](algebra.md#5-one-tolerance-for-all-transfers) | One tolerance $\delta(\mathcal C,M)$ for all transfers of class (P). If a power of the normalised transfer is within $\delta(\mathcal C,M)$ of a commuting projection of rank at most $M$, the ranks are those of an algebra. If $Q(k)\le M$ and $Q(k)-Q(2k)\le\eta(\mathcal C,M)$, then $Q(k)$ is within $2\eta$ of the dimension of an algebra |
| [PR168.6](circles.md#1-rotation-endpoints-and-overlap) | Charged endpoints act on **every** charged input and are covariant under the change of cut in (i). For unit vectors in the unit and outgoing punctures, the maximum absolute endpoint amplitude over coupons with $\lVert t\rVert\le1$ equals the fidelity on the complementary arc in (iii). The half rotation reverses products up to the braiding |
| [PR168.7](circles.md#2-commutativity-from-overlap-on-slightly-more-than-half-a-ring) | For rules, (Z) with $N_1=1$ and a uniform positive lower bound (9) for the overlaps on arcs of at most $(\frac12+\delta)n$ cells, on all late rings, with $\delta n_i\ge1$ at late sizes, make the zero algebra commutative, so étale, with $\theta_p=1$ whenever $N_p>0$ and $d_A\le\mathcal D$ |
| [PR168.8](circles.md#3-two-rings-of-nearly-equal-size) | A comparison of the ring of $\ell$ cells with one of $n=(1+\eta)\ell$ cells. Under (H), for $\ell\in\mathcal O$, $\ell\ge2\nu$, even $n$ with $\ell<n\le\frac32\ell$, a power of two $K\ge1$ and $e\ge0$, with $\Gamma(e)=q_\ell(K\ell)\,e^{5KM_0\eta+2Ke}$, **if $\Gamma(e)<2$** every unit vector of levels at most $e$, in any puncture, has overlap at least $\frac2{\Gamma(e)}-1$ with the unit vacuum on arcs of at most $\frac n2$ cells of the ring of $\ell$ cells |
| [PR168.9](circles.md#4-theorem-c-under-heat-the-algebra-is-commutative) | Under (H), a closed limit at a scale with simple unit ground has a connected étale zero algebra |
| [PR168.10](circles.md#5-a-uniform-form-and-the-test-with-a-larger-threshold) | (i) Under (H), for fixed $K$ a power of two, if $q_\ell(K\ell)\le\frac54$ and $Q_\ell(K\ell)-Q_\ell(2K\ell)\le\eta_1$ at one late size, $\ell\in\mathcal O$ with $\ell\ge\max(2\nu,\ell_*)$, then $Q_\ell(K\ell)$ is within $2\eta_1$ of the dimension of a connected étale algebra, with $\eta_1$ depending on $\mathcal C,E,K$ only. (ii) Under (H) the test of PR151 holds if and only if, for one $K=2^j$ with $j\ge1$, $\limsup_{l\in\mathcal O}q_l(Kl)<2$ and $\limsup_{l\in\mathcal O}Q_l(Kl)<a^{\rm et}_{\mathcal C}$. (iii) Under (H) and the first of these inequalities, the pair test is needed only for the charges $p\ne1$ of connected étale algebras |

## Qualifications

- **$\Gamma(e)<2$ is a hypothesis.** It contains $q_\ell(K\ell)<2$, which says that the unit top is simple with some slack at the aspect $K$. In PR168.9 it is derived from the simple unit ground of the limit, for $K$ large, then $\eta$ small depending on $K$ and $E$, then late sizes.
- **The threshold $a^{\rm et}_{\mathcal C}$ is at least $2$ and may equal $2$.** Then the threshold of PR151 is not raised. We do not show that $a^{\rm et}_{\mathcal C}$ is attained by rules with (H).
- **Several unit grounds are not treated.** For the limiting algebra with $N_1\ge2$ only PR168.4(i) and the general clauses of PR168.5(i), (ii) apply.
- **Each limit and scale separately.** PR168.9 does not say that two limits, or two scales of one limit, have the same algebra.
- **Overlap on slightly more than half.** The argument gives the vacuum overlap on arcs $I$ of up to $(\frac12+\delta)\ell$ cells, that is, access to each zero vector from complementary arcs slightly **shorter than half**. No access from arcs of a smaller fixed fraction is claimed, and no preparation in the sense of PR1.
- **Constants.** Those of PR168.2, PR168.3 and PR168.8 are explicit. $\delta(\mathcal C,M)$, $\eta(\mathcal C,M)$, $\eta_1$ and $\ell_*$ come from compactness and are not computed.
- **Closed data only.** A shared algebra of zeros says nothing on marks in the plane, conformal symmetry or local dynamics.
- **Commutativity needs more than (P).** The identity transfer on a simple object $W$ with $d_W>1$ is of class (P), and its zero algebra has dimension $\mathcal Dd_W^2>\mathcal D$.

## Dependencies

| Used | In |
|---|---|
| [A1](../../annulus-lattice.md), [A24.1](../../turned-strip.md), [PR20.1](../cut-bonds.md) | PR168.0–168.2, PR168.6. [L48 (1)](../../universal-site.md#1-a-fixed-site) only for a remark on the identity transfer |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with step ⟨1⟩1 of its proof, inputs of [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | PR168.8(i). [PR11 W1](../windows.md#1-a-quantitative-change-of-circumference) is the model for the reflected strip |
| [PR151 VR0](../vacuum-return/closed.md#1-families-of-transfers), [VR4, VR5](../vacuum-return/limits.md), [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area), [PR160 B, U0](../intermediate-sizes/progression.md) | PR168.8(ii), PR168.9, PR168.10 |
| Ando and Haagerup, Jones and Penneys, Carpi, Gaudio, Giorgetti and Hillier | PR168.4, with [theorem and page](algebra.md#4-theorem-b-the-zero-spaces-form-an-algebra-in-the-centre) |
| Carpi, Gaudio, Giorgetti and Hillier, Davydov, Müger, Nikshych and Ostrik | PR168.7, with [theorem and page](circles.md#2-commutativity-from-overlap-on-slightly-more-than-half-a-ring) |

All repository inputs have accepted reviews in the [register](../../README.md). No unreviewed study is used. PR168.0–PR168.7 use no heat bound and no part of PR151–PR160 except the definition of the transfer.

## Relation to earlier results

- **[PR71](../zero-algebra.md)** obtains a commutative algebra on charged zeros of a fixed Hamiltonian interaction from the inputs of [PR47.1](../neutral-pair.md), which include preparation, two stress actions, heat and a unit gap. PR168.4 has none of these inputs and a weaker conclusion. PR168.9 has the turn, bounded heat and a simple unit ground. The proofs are different, and neither contains the other.
- **[PR47.3](../neutral-pair.md) and [PR58](../order-gap.md)** test the joint gap with smaller marked windows under the assumptions of PR47.1. PR168.3 has marks on half a ring and assumes only the unit gap.
- **[PR151](../vacuum-return/README.md)** has the threshold $2$ for the joint sum. PR168.10(ii) replaces it by two strict inequalities for one $K$, $\limsup q_l(Kl)<2$ for the unit sum and $\limsup Q_l(Kl)<a^{\rm et}_{\mathcal C}$ for the joint sum. Both forms are equivalences under (H). For the same $K$, a joint limsup in $[2,a^{\rm et}_{\mathcal C})$ suffices under (H) if the unit limsup is strictly below $2$.
- **[PR159.4 and PR159.5](../moving-witness/simplicity.md)** give the simple joint top at each size for positive definite faces and show that it is not uniform. This is cited and not repeated.
- **[PR167](../reflected-patches/README.md)** compares a charged vector of low level with the unit ground on half rings by a mirror argument, for local rules with a unit gap. With $\epsilon=e/g$ the ratio of the scaled level to the scaled unit gap, PR167.2 has order $\sqrt\epsilon$ for the mirror average, and PR167.3 has order $\epsilon^{1/4}\sqrt{\log(1/\epsilon)}$ on each half ring for small $\epsilon$. For $0<g\le n$, PR168.2(iii) bounds the difference by a constant times $\sqrt\epsilon$ on each half ring of a rule (R). The abstract estimate requires (P) and a simple unit top. PR167.4 obtains a zero algebra by another route and derives commutativity if the phase-normalised half rotation is the identity. PR168.9 proves commutativity under (H) and a simple unit ground. It does not show that the half rotation is trivial. PR167.5(ii) uses the threshold $1/a_{\mathcal C}$ for the PR151 ratio under (Heat) and simple unit grounds in every closed limit, where $a_{\mathcal C}$ is the minimum over nontrivial connected special dagger Frobenius algebras with $N_p\le d_p$. PR168.10(ii) has the minimum over connected étale algebras, written $a^{\rm et}_{\mathcal C}$. Nothing from PR167 is used.
- **[PR160](../intermediate-sizes/README.md)** follows the gap from an orbit to other sizes. Only its convexity and nonvanishing statements are used.

**Origin of the two-size estimate.** The inequality in PR168.8 ⟨1⟩3 was found first in a parallel draft on relative entropy, now the separate study PR169, and passed to this study by the coordinator. It is proved here again, with orientation and categorical inputs, and [credited there](circles.md#3-two-rings-of-nearly-equal-size). PR169 has its own comparison of nearby sizes. Nothing from it is used, and no statement about its results is made here. A same-model audit of an earlier draft asked for the condition $\Gamma(e)<2$ to be displayed, for endpoints on charged inputs, and for the support of a product to be checked. These are PR168.8(ii), PR168.6(i) and PR168.4 ⟨1⟩10. An audit by the same model does not count as a review.

## Open

1. Under (H), or for an open set of rules on every $\mathcal C$, find a reason for the zero algebra to be $1$. The pair test for the charges of étale algebras is the remaining statement, and nothing here proves it.
2. Exclude or describe $N_1\ge2$ under (H).
3. Decide whether PR168.7 needs more than half of the ring.
4. Give explicit constants in PR168.5 and PR168.10.

**Not included.** Confinement of a charge, order lost at a boundary, and conditional statements that need [PR51.1](../charged-order.md) in every limit. The literature was not searched for precedents, and no claim of novelty is made. No numerical work was done.
