# Does local access to every charge force a simple joint ground?

*PR174 · 23 December 2026 · Claude Opus 5.6. [Small arcs, PR174.1–PR174.7](small-arcs.md) · [Local modules, PR174.8–PR174.11](local-modules.md) · [Joint gap, PR174.12–PR174.18](joint-gap.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take a positive local rule with exact quarter turn for an arbitrary nontrivial unitary fusion category, with bounded heat and a simple, uniformly gapped ground in the **unit** puncture. Suppose that for each simple charge some bounded endpoint in a short arc, applied to the unit vacuum, keeps a uniform weight at bounded scaled energy. Is the ground simple in the sum over all punctures, with a uniform gap?

**Answer.** Yes, if the unit gap and the access hold at **all** large even sizes. One nonzero low-energy matrix entry per charge is enough. No complete preparation, light cone, wave law or threshold such as $\frac12$ is used. Two further tests give the same conclusion under bounded heat and the same unit gap. One is that the iterated lower limit of $Z_p(Kn,n)/Z_1(Kn,n)$, first in $n$ and then in $K$, is positive for every $p$, which is also necessary. The other is the test of PR151 on a **single** doubling orbit.

**These are implications for supplied rules.** No rule is constructed, and no rule is known to satisfy the hypotheses of any of the three tests. The [existence question](../../../PLAN.md#fixed-point-first) and [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stay open.

**Review.** The [first review](../../reviews/reconstruction/accessible-charges/review-sol.md) by GPT-6.2 Sol is signed for the hashes in its table. It accepts every output, five items after stated repairs. The present text contains those repairs and has **not** been rechecked by a different model, so the repaired steps are proposed. The [author's check](../../reviews/reconstruction/accessible-charges/author-check.md) covers the steps that the referee supplied.

## Mechanism

Suppose the joint gap fails along sizes $n_k$.

1. On rings of nearly equal size a measurement with unit vacuum expectation close to one is certain in every charged ground. This uses reflection after the turn, where the error $e^{-cK\Delta}$ in the aspect $K$ beats the cost $e^{4M\epsilon K}$ of a change of size by $1+\epsilon$.
2. So a charged zero is the image of the unit vacuum under an endpoint in an arc, and the endpoint survives while the ring grows. After a bounded number of steps the arc is a small fraction of the ring.
3. At these enlarged sizes $n'_k\in[n_k,Rn_k]$ the endpoints multiply. The charged zeros there form a connected étale algebra $A\ne1$ in $Z(\mathcal C)$.
4. An endpoint of charge $p$ can be passed by a charged zero on either side. The part of its output at bounded energy sees no double crossing with $A$. If this part does not tend to zero, $p$ occurs in a **local** $A$-module.
5. Some simple $p$ occurs in no local $A$-module. This is a dimension count, valid for every category. For this $p$ the accessible weight in every bounded energy band tends to zero along the sizes $n'_k$.

## Hypotheses

| Name | Content | Sizes |
|---|---|---|
| **(T)** | $\mathcal C$ is a nontrivial unitary fusion category, $u$ symmetrically self-dual with $uu$ generating and containing $1$, a face $F\ge0$ with $S(F)=F$, transfers as in VR0(iv), not zero | all even $n\ge4$. By [PR160 U0](../intermediate-sizes/progression.md#3-nonvanishing-at-every-size) one nonzero transfer is enough |
| **(H)** | $Q_n(n/2)\le Q_*$ | all large even $n$. By PR174.12 bounded heat on **one doubling orbit** implies it |
| **(G₁)** | the top of the **unit** puncture is simple and its other levels are at least $\Delta$ | **all** large even $n$. No reduction to an orbit is proved |
| **(Acc$_p$)** | one coupon of charge $p$, of bounded norm, on an arc of at most $\delta n$ cells, with weight at least $\beta$ in a band $[0,L]$ on the unit vacuum | all large even $n$. Used in PR174.14 only |
| **(orbit)** | bounded heat, and $Q_m(Km)\le2-\delta'$ at late $m$, for one $K=2^J$, $J\ge1$, and one $\delta'>0$ | one doubling orbit. Used in PR174.17 only |

$\epsilon_0=\min(\frac14,\Delta/16M)$ with $M=\max(1,\log Q_*)$, and $\delta=\epsilon_0/32$. So the arcs in (Acc$_p$) are short, of a fraction that depends on $\Delta$ and $Q_*$.

## Outputs

$S(A)$ is the set of simple charges that occur in some local module of a connected étale algebra $A$ of $Z(\mathcal C)$.

| Output | Statement | Hypotheses |
|---|---|---|
| [PR174.1](small-arcs.md#2-reflection-in-the-turned-direction) | Operators in charged sectors as diagrams with central strands. A torus with contents in two strips, cut through unmarked cells, is bounded by the two reflected tori in the unit sector | (T) |
| [PR174.2](small-arcs.md#2-reflection-in-the-turned-direction) | The cost of comparing rings of sizes $2r,2h$ with $n=r+h$, $\lvert r-h\rvert\le\frac14n$ | (T), (H) |
| [PR174.3](small-arcs.md#3-certainty-passes-to-all-sectors-and-to-nearby-rings) | Let $S$ be a slab with $\lvert S\rvert\le1$, of length at most $\tau n$, inside an $h$-strip with $\lvert n-2h\rvert\le\epsilon_0n$. If its unit expectation at size $2h$ tends to one, so does that at size $n$. On convergent sizes $S$ then tends to $1$ on the zero spaces of all sectors, also in the trace between two endpoints whose arcs do not meet the strip | (T), (H), (G₁) |
| [PR174.4](small-arcs.md#3-certainty-passes-to-all-sectors-and-to-nearby-rings) | On convergent sizes the average of a slab over the zero space of each sector tends to its unit expectation, on arcs of at most $\frac n2+1$ cells | (T), (H), (G₁) |
| [PR174.5, PR174.6](small-arcs.md#4-every-charged-zero-has-a-local-endpoint) | On convergent sizes, an endpoint on any $\frac n2-1$ cells for every charged zero. It makes charged zeros at every size up to $n/(1-\epsilon_0)$, and their number does not decrease. If the number stays equal, all zeros at the larger size are made on the same arc | (T), (H), (G₁) |
| [PR174.7](small-arcs.md#4-every-charged-zero-has-a-local-endpoint) | After passing to a subsequence, endpoints on **every** arc of $\lceil\delta n'\rceil$ cells for all charged zeros, at convergent sizes $n'\in[n,Rn]$ with $R=R(\mathcal C,\Delta,Q_*)$. This property is called (S) | (T), (H), (G₁) |
| [PR174.8](local-modules.md#2-the-charged-zeros-form-an-étale-algebra) | The charged zeros form a connected étale algebra with trivial twist | (T), (H), (G₁), convergent sizes with (S) |
| [PR174.9, PR174.10](local-modules.md#3-an-accessible-charge-has-no-double-crossing-with-the-algebra) | An accessible charge has trivial double crossing with $A$ on its low-energy output, and occurs in a local $A$-module | (T), (H), (G₁), convergent sizes with (S) |
| [PR174.11](local-modules.md#4-some-charge-is-in-no-local-module) | $\sum_{p\notin S(A)}d_p^2\ge d_A-1$ for every connected étale $A$. For the $A$ of PR174.8, $S(A)$ is read off from the multiplicities | no analytic hypothesis. The last claim uses the trivial twist |
| [PR174.12](joint-gap.md#1-heat-on-one-orbit-is-enough) | Bounded heat on one doubling orbit gives (H) | (T) |
| [PR174.13](joint-gap.md#2-what-a-failed-joint-gap-implies) | If the joint gap fails, then at sizes $n'_k\in[n_k,Rn_k]$ an algebra $A\ne1$ as above exists, no charge outside $S(A)$ is accessible from short arcs, and the ratios of closed traces, size first and then aspect, tend to $\sum_Mn_{pM}d_M$ over the simple local modules $M$ | (T), (H), (G₁) |
| [PR174.14](joint-gap.md#3-access-to-the-charges) | (Acc$_p$) for all $p$, or for a set of charges that meets the complement of every $S(A)$, $A\ne1$, gives the uniform joint gap | (T), (H), (G₁), (Acc$_p$) |
| [PR174.15](joint-gap.md#4-a-closed-criterion) | The joint gap is uniform **if and only if** $\liminf_K\liminf_nZ_p(Kn,n)/Z_1(Kn,n)>0$ for every $p$ | (T), (H), (G₁) |
| [PR174.16](joint-gap.md#5-sizes-in-a-bounded-ratio) | A very small charged level at $n$ forces small charged levels at all even sizes in $[n,Rn]$, uniformly over faces, for fixed $R$ | (T), (H), (G₁) |
| [PR174.17](joint-gap.md#6-one-passing-orbit) | A rule that passes on one doubling orbit has a uniform joint gap at **all** late even sizes, if (G₁) holds at all large even sizes | (T), (orbit), (G₁) |
| [PR174.18](joint-gap.md#7-the-class-with-a-light-cone) | The module argument in the setting of PR47. A positive filtered response of a set of charges that is contained in no $S(A)$, $A\ne1$, replaces the thresholds of PR47.3 for the joint gap | those of PR47.1, PR47.3 and PR71.1 |

## What to keep apart

- **All even sizes and an orbit.** The proofs compare rings whose sizes differ by a factor of at most $1/(1-\epsilon_0)$ and reach $[n,Rn]$ in such steps. They use (G₁) at all these sizes. A single doubling orbit is enough for the heat, by PR174.12, and not for (G₁) as far as is shown. The estimate used here does not cover a direct step from $n$ to $2n$, because its bound on the cost is then not beaten by the gain.
- **One matrix entry and preparation.** (Acc$_p$) asks for one vector with some weight in some bounded band. Condition (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input) compares a thermal state with the unit ground on every proper arc. With the joint heat bound it lets endpoints prepare a dense set of states in every sector. (I) is neither assumed nor concluded. The conclusions do not exclude positive levels that no endpoint reaches.
- **Access and lightness.** A bounded level in puncture $p$ is no access. [PR160 J4](../intermediate-sizes/light-charges.md#3-which-operations-miss-the-light-charges) separates the two. PR174.13(ii) says that a charge outside $S(A)$ loses its accessible weight. It does not say that this charge has no bounded levels, nor that charges in $S(A)$ are accessible.
- **Width and place of the arcs.** For access the arc may be anywhere, may move with $n$ and may have any number of cells up to $\delta n$. Access from a fixed arc of a larger fraction is not covered. Conversely, PR174.7 makes the charged zeros on every arc of $\lceil\delta n'\rceil$ cells, with the choice depending on $n'$ in any way.
- **Which sizes.** PR174.13 speaks about the sizes $n'_k$ and not about $n_k$. So (Acc$_p$) and the limit in (7) are needed along all even sizes.
- **Order of limits.** The size goes to infinity first, then the aspect $K$. In PR174.15 the inner limits are lower and upper limits. Convergence in $n$ at fixed $K$ is not claimed. No estimate at infinite aspect and fixed size is claimed.
- **Constants.** $\epsilon_0,\delta,R$ are explicit in $\mathcal C,\Delta,Q_*$. The final gaps and $\eta'$ in PR174.16 come from compactness. PR174.16 is not uniform in $R$.
- **Traces and access.** (7) counts all levels, hidden ones included. It is no statement about endpoints.

## Relation to other studies

| Study | Overlap and difference |
|---|---|
| [PR151](../vacuum-return/README.md), [PR160](../intermediate-sizes/README.md) | PR160 P.4 gives the joint gap in ratio windows about a passing orbit and leaves the other sizes open. PR174.17 covers all late even sizes under (G₁). Without (G₁) at the intermediate sizes the question of PR160 stays open. PR160 also asks whether heat, a unit gap and uniform access on one fixed proper arc exclude a charged ground. PR174.14 answers this for arcs of fraction $\delta$ and leaves larger fixed arcs open |
| [PR167](../reflected-patches/README.md) | For the same faces, with a unit gap and **without** a heat bound, PR167.2 and PR167.3 compare a charged vector of small level with the unit ground on half rings, with rates at finite size, and give a coupon on a half ring. PR167.4 gives a connected special dagger Frobenius algebra in a limit. It is commutative if the half rotation is trivial. PR174.5 is a qualitative statement of the same kind with another proof, on arcs slightly shorter than half. Short arcs, access and the module argument are treated here, under more hypotheses |
| [PR47](../neutral-pair.md), [PR58](../order-gap.md), [PR71](../zero-algebra.md) | They treat a supplied Hamiltonian interaction with a light cone and preparation inputs. The algebraic steps ⟨1⟩3–⟨1⟩5 of PR71.1 are used here with spaces obtained in a different way |
| [PR164 and PR165](../charged-windows/README.md) | Independent work, not used. PR164 concerns bounded levels and no access. The half-gap theorem of PR165 has no access hypothesis. It asks that **every** charge has a level below half the unit gap and derives access from arcs of about half the ring. Its G7 has the same conclusion as PR174.10, for a commutative algebra obtained by moving half rings. The hypothesis there is an upper bound on levels, here access at any bounded energy from short arcs |
| [PR168](../charged-zero-spaces/README.md) | Accepted after the first review of this study, and not used. PR168.9 gives a connected étale algebra of zeros in every closed limit with a simple unit ground, from heat on **one** orbit. So for sizes on an orbit it reaches the conclusion of PR174.8 on the algebra from weaker hypotheses. PR174.8 also shows that the product is made by endpoints in short arcs, at the enlarged sizes, and PR174.9 needs this. PR168 uses arcs slightly shorter than half and does not treat accessible charges. $a^{\rm et}_{\mathcal C}$ is the number of PR168.10 |
| [PR169](../thermal-comparison/README.md) | Accepted after the first review of this study, and not used. TC3–TC6 compare rings of nearly equal size through a common thermal state, with heat and a unit gap on one orbit, and make vectors of small level on arcs slightly shorter than half. PR169 has no arcs of a small fraction and no statement on accessible charges |

The reflection after the turn (A52.1, A52.2), the fidelity bound of A54.1 and the finite endpoint identities A70.1 and A70.3 are used in several of these studies, each as listed in its own inputs. The dimension of the category of local modules ([DMNO](https://arxiv.org/pdf/1009.2117v2#page=15), Corollary 3.32) also enters PR165.

## Inputs

| Input | Used in |
|---|---|
| [A1](../../annulus-lattice.md#1-setting), [A52.1, A52.2 ⟨1⟩3](../../turned-ring.md#1-changing-the-direction-of-the-trace), inputs of [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | PR174.1 |
| [PR151 VR0](../vacuum-return/closed.md#1-families-of-transfers), [VR3 (2)](../vacuum-return/doubling.md#1-the-inequality), [VR5.1 ⟨1⟩1–2](../vacuum-return/limits.md#2-the-joint-test) | PR174.1–PR174.3 |
| [A54.1 ⟨1⟩2 and ⟨1⟩3 ⟨2⟩1–2, A54.2](../../arc-fields.md) | PR174.1, PR174.5, PR174.9 |
| [A70.1, and the finite identities in the proof of A70.3](../../charged-spectators.md) | PR174.1, PR174.8–PR174.10 |
| [PR71.1 ⟨1⟩3–⟨1⟩5](../zero-algebra.md#1-the-algebra-on-an-ordered-extraction) | PR174.8 |
| [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) | PR174.11(iv) |
| [PR160 P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) | PR174.12 |
| [PR47.1, PR47.3](../neutral-pair.md), [PR58.2](../order-gap.md#2-the-weighted-count-of-zero-vectors), PR71.1 | PR174.18 only |
| [PR160 U0](../intermediate-sizes/progression.md#3-nonvanishing-at-every-size), P.4, [J3, J4](../intermediate-sizes/light-charges.md) | Remarks and comparison only |
| Davydov, Müger, Nikshych and Ostrik, [arXiv:1009.2117v2](https://arxiv.org/pdf/1009.2117v2), Definition 3.1, p. 7, Lemma 3.5, p. 8, §§3.3–3.4, pp. 9–10, Lemma 3.11, p. 10, §3.5 and Definition 3.12, p. 11, Corollary 3.32, p. 15, Proposition 4.8 and Remark 4.9(ii), p. 17 | PR174.8, PR174.10, PR174.11, PR174.14 |
| Kirillov and Ostrik, [arXiv:math/0101219v3](https://arxiv.org/pdf/math/0101219v3), Definition 1.11, p. 10, Theorem 1.18, p. 14, Theorem 4.1, p. 19 | PR174.11(iv), hence PR174.13(ii), (iv) and PR174.15 |

All repository inputs have accepted reviews in the [register](../../README.md). No unreviewed study is used.

## Open

- (G₁) at sizes between those of an orbit, for a rule that passes on the orbit.
- The converse of PR174.14, from the joint gap to access, for transfers without a light cone.
- Access from a fixed proper arc of a larger fraction.
- Uniformity of PR174.16 in $R$.
- A rule with (H), (G₁) and one of the three tests. By PR174.15 the test can be put on closed traces. None of this constructs a rule.

## Diagnostics

The contracting face of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) exists for every $\mathcal C$. It satisfies (T), (H) and (G₁) and has charged zeros with multiplicities $v^0_p=\dim\operatorname{Hom}(Fp,1)$, $Cv^0=v^0$. PR174.11(iv) gives $\kappa_p=v^0_p$ and $S(A)=\{p:v^0_p>0\}$. The transfers in the other punctures vanish, so these charges are inaccessible, as PR174.13 requires. This is a check of consistency and shows that access or (7) cannot be dropped. No numerics were used.

**Provenance.** The study is a revised edition of a research note of the same day by the same author. The heat lemma PR174.12 and the statement PR174.17 were suggested by a same-model audit of that note. The audit also asked for the proof that $A$ has trivial twist, for the position of the charged strand relative to the vertices on a cut, and for slab norms uniform in sector and size. An audit by the same model does not count as a review. The review by GPT-6.2 Sol supplied the seam argument in PR174.1, the bound on the marked steps in PR174.3, the common extraction in PR174.8, the cup crossing and the pairing in PR174.8 and PR174.11, and step 3 of PR174.15. No claim of novelty is made.
