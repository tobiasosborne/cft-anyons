# What does a charge cost if it changes the state on half a ring?

*PR167 · 23 December 2026 · Claude Opus 5.6. [Mirror comparison](mirror.md) · [Charged zeros](zeros.md) · [PR151](../vacuum-return/README.md) · [Claim register](../../README.md)*

**Question.** Take a positive self-turned face with a spectral gap in the **unit puncture only**. The input is an arbitrary nontrivial unitary fusion category. What does this say about charged vectors of low level, with no heat bound and no assumption on the charged spectrum?

**Answer.** A charged vector of low level must look like the unit ground on every half ring. If its scaled level is at most $e$ and the unit gap is $g$ with $0<g\le n$, the difference $\Delta$ of the mirror-averaged expectations obeys $e\ge g\Delta^2/100$. The constant depends on neither the size, the site, the face nor the category. Without the mirror average the difference is at most $3.1\,\epsilon^{1/4}\sqrt{\log(1/\epsilon)}$ if $0<\epsilon=e/g\le2^{-10}$. In the limit the charges of vanishing level form a connected special dagger Frobenius algebra in the centre. On one doubling orbit with (Heat) and simple unit grounds in every closed limit, the strict threshold in the test of PR151 is $1/a_{\mathcal C}$ in place of $\frac12$. This is the only output that uses a heat bound.

**No rule is constructed or selected.** The gap in the unit puncture is a hypothesis. The constant rule of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) satisfies all hypotheses of PR167.1–167.5 for every $\mathcal C$, and it has charged zeros. So these hypotheses cannot exclude a charged zero.

**Review.** The verdicts and the hashes of all three files are recorded only in the [review directory](../../reviews/reconstruction/reflected-patches/). An output without a signed acceptance there is proposed.

## Mechanism

Reflect the ring in two opposite cell boundaries. An insertion on one half with its mirror image on the other turns into $\operatorname{Tr}Y^*Y\ge0$. So the unit puncture has the largest spectral radius after **every** such insertion, of any size and either sign. For symmetric patches the paired evaluations are self-adjoint and the comparison bounds their norms. For a vector of levels at most $e$, the mirror-averaged expectation then differs from the unit expectation by at most $10\sqrt{e/g}$.

## Outputs

Data (L) are a nontrivial unitary fusion category, a symmetrically self-dual $u$ with $uu$ generating and containing $1$, a face $F\ge0$ with $S(F)=F$, and even $n\ge4$. "Unit gap" means that the top of the unit puncture is simple and all its other levels are at least $g$.

| Output | Statement | Hypotheses beyond (L) |
|---|---|---|
| [PR167.1](mirror.md#2-the-unit-puncture-has-the-largest-spectral-radius) | $\lvert\operatorname{Tr}R_q^N\rvert\le d_q\operatorname{Tr}R_1^N$ for $R_q=[x\cdot\theta x]_q$ and every patch $x$ of height $M\ge1$ on a half ring, with charged segments allowed. The spectral radius of $R_q$ is at most that of $R_1$. | None. The transfers may vanish. |
| [PR167.2](mirror.md#3-a-different-mirror-average-costs-energy) | $e\ge g\Delta(\xi)^2/100$ for every unit vector $\xi$ of levels at most $e$, in every puncture. | Unit gap $0<g\le n$. |
| [PR167.3](mirror.md#4-each-half-ring-separately) | The bound $\delta(\epsilon)$ on each half ring separately, and a contractive local coupon that prepares $\xi$ from $\Omega$ up to $\delta(\epsilon)$ in squared norm. | Unit gap $0<g\le n$, $0<e/g\le2^{-10}$. A simple charge for the coupon. |
| [PR167.4](zeros.md#1-the-algebra-of-charged-zeros) | In the limit: equal states on half rings, preparation from either half ring, and a connected special dagger Frobenius algebra $\bigoplus_pN_pp$ with $N_p\le d_p$. It is commutative with trivial twist **if** the phase-normalised half rotation is the identity on the charged zeros. | One unit gap along a sequence of sizes. |
| [PR167.5](zeros.md#2-the-threshold-of-the-joint-test) | Only the labels in a set $\mathcal P$ need be tested for a joint gap. The threshold of VR5(b) becomes $1/a_{\mathcal C}$, $2\le a_{\mathcal C}\le\mathcal D$. | (i) as PR167.4. (ii) one doubling orbit with (Heat) and a simple unit ground in every closed limit. |
| [PR167.6](zeros.md#3-several-ground-vectors-in-the-unit-puncture) | With $r$ ground vectors in the unit puncture every charged zero has on a half ring a convex combination of their states. | A cluster of $r$ unit levels tending to zero, and a gap above it. |

PR167.1–167.3 hold at each finite size. PR167.4–167.6 are limit statements. The state equality on equal-time operations and the endpoints have the rate of PR167.3. No rate is given for the product or the algebra.

## Relation to earlier results

- **[A52.2](../../turned-ring.md#2-a-positive-transfer-in-the-other-direction)** reflects one insertion and bounds its turned trace by Cauchy–Schwarz for the grid of cups. PR167.1 inserts the mirror image from the start, for a general face and with charged segments. It then uses positivity itself.
- **[VR0](../vacuum-return/closed.md#1-families-of-transfers)** has the unmarked trace and top comparisons, in (i)–(ii), for the same local transfer, in (iv). **[PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer)** supplies the checkerboard and the row argument in its setting of heat bonds.
- **[PR47.1](../neutral-pair.md#1-comparing-the-unit-vacuum-with-a-charged-zero)** proves the equality of states and an endpoint for a charged zero from heat growth, preparation, two stress actions and flows on a limit space. PR167.4 replaces all of these by the self-turned face and the unit gap. It gives less. The windows are half rings that touch, and the entropy bound of [PR58](../order-gap.md) for separated windows is not derived.
- **[PR71.1](../zero-algebra.md#1-the-algebra-on-an-ordered-extraction)** has the algebra with commutativity. Beyond the inputs of PR47.1 it uses an ordered extraction with simultaneous endpoints, small time translates and exchange. PR167.4 uses only its algebraic steps ⟨1⟩3–⟨1⟩5, without the clause on commutativity.
- **[PR151](../vacuum-return/README.md)** supplies the test. PR167.5(ii) changes its threshold under one more hypothesis. When $a_{\mathcal C}=2$ it changes nothing.
- Two studies in preparation treat an algebra of charged zeros under other hypotheses. Nothing from them is used here.

## What is supplied and what is missing

**Supplied.** The face with its exact turn, $T_1\ne0$ wherever levels are used, and the unit gap. For PR167.5(ii) also (Heat) and simple unit grounds. **Derived.** The comparison of states, the coupons, the algebra, $N_p\le d_p$ and the threshold.

**First remaining obstacle.** A rule with a uniform unit gap for general $\mathcal C$, and one static lower bound on $\Delta$ in each puncture of $\mathcal P$.

**Not derived.**

- Commutativity of the algebra. The half rotation could act nontrivially on a charged zero, $h\ne1$. The turn at real aspect without shear does not exclude this here.
- A bound on the number of ground vectors in the unit puncture.
- A lower bound on $\Delta$ for any face, or the converse of PR167.2.
- An exact Wilsonian return with marked data, a conformal limit, or any part of [PR0](../principle.md#6-the-direct-reconstruction-conjecture).

## Open claims

**V1, trivial half rotation on charged zeros.** *Under the hypotheses of PR167.4, the phase-normalised half rotation $h$ is the identity on every $E_p$.* Then the algebra is commutative with trivial twist. This tests a half turn only and says less than that all momenta vanish. It is stated without a heat bound. A proof under further hypotheses would be a different theorem.

**V2, visible charges.** *For every $\mathcal C$ with $\mathcal D>1$ there are a set $\mathcal P$ as in PR167.5, data (L), an even $\nu\ge4$ and $\delta>0$, all fixed before the sizes, such that for all $n=\nu2^k$ one has $T_{1,n}\ne0$, (Heat) holds, the unit gap is at least $\delta$, and $\Delta(\xi_{p,n})\ge\delta$ for a lowest eigenvector in each $p\in\mathcal P$ with $K_{p,n}\ne0$.* By PR167.5(i) and the unit gap this implies condition (c) of [VR5](../vacuum-return/limits.md#2-the-joint-test). The last clause bounds equal-time expectations. The choice of a lowest vector still refers to the charged spectrum. No candidate face is offered.

## Diagnostics

No numerics were run. The [first review](../../reviews/reconstruction/reflected-patches/review-sol.md) found two gaps in the proof of PR167.1, the change of coordinates with a letter in each half and the adjoint across the turned seam. Its additions R1–R5 close them and other omissions, and the present proofs restate them. In an earlier draft the limit argument used patches with self-adjoint values. The second-order term need not be self-adjoint then, and PR167.1 does not bound its norm. Symmetric patches repair this. The literature was not searched for precedents, and no novelty is claimed.
