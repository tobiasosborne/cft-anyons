# Can the lightest charge leave the vacuum on a larger ring?

*PR181 · 25 December 2026 · proofs by GPT-6.3 Astra. [Reviews and hashes](../../reviews/reconstruction/charged-persistence/provenance.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#selecting-the-vacuum) · [Claim register](../../README.md)*

**Reviewed.** [The proof of AC-T](persistence.md) and its consequence for one rule were [accepted on 25 December](../../reviews/reconstruction/charged-persistence/persistence-opus.md). The argument uses the earlier AT1–AT9 and replaces [the unfinished assembly](assembly.md). The latter remains unreviewed. The proof files keep their submitted headers so that their hashes match the reports.

**Question.** Take a positive self-turned rule for an arbitrary nontrivial unitary fusion category, with bounded heat and a simple unit ground with a uniform gap, at all large even sizes. Suppose that some charge is very light on one large ring. Must some charge be light on every larger ring?

## Persistence of the least nonunit level

Fix a nontrivial unitary fusion category $\mathcal C$, a symmetrically self-dual $u$ with $1\subset uu$ generating, an even $n_0\ge4$, $\Delta>0$ and $1\le Q_*<\infty$. Consider all $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$ whose transfers $T_{p,n}$ of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) satisfy, at **all** even $n\ge n_0$,

- $T_n\ne0$ and $Q_n(n/2)\le Q_*$, which is bounded heat,
- a simple top in the unit puncture, with every other unit level at least $\Delta$.

Let $e_n(F)$ be the least scaled level over all nonunit punctures.

> **Theorem AC-T.** For every $\eta_1>0$ there are $\eta_0\in(0,\eta_1]$ and $n_1$, which depend on $\mathcal C,u,n_0,\Delta,Q_*,\eta_1$ only, such that for each of these $F$ and all even $N\ge n\ge n_1$
> $$e_n(F)\le\eta_0\quad\Longrightarrow\quad e_N(F)\le\eta_1 .$$

Equivalently, if $e_{n_i}(F_i)\to0$ along $n_i\to\infty$ in this class, then $e_{N_i}(F_i)\to0$ for all even $N_i\ge n_i$. The same face is used at $n_i$ and at $N_i$.

**Consequence for one rule.** Under these hypotheses, a uniform joint gap at arbitrarily large even sizes gives a uniform joint gap at every sufficiently large even size. The charge realising the minimum may change. The proof gives no rate. It does not construct a face, prove a neutral gap, or exclude a charge that stays at the vacuum forever.

**Which sizes matter.** [PR160, output P](../intermediate-sizes/progression.md) propagates heat from one passing doubling orbit to all large even sizes. Its gap conclusion covers only neighbourhoods of the orbit. To use the consequence here one still needs the neutral gap between them. The estimates on the past of each witness in [PR177 PW3](../prefix-witness/certificate.md) also fall short of the hypotheses here.

## How the proof compares arbitrarily different sizes

1. A charged state near zero is made almost exactly by a contraction on half the ring. A folded trace estimate transports that contraction to rings within any fixed size ratio. Padding on the exterior side preserves the map. This keeps the original charge in that range. [Outputs A–F](persistence.md#2-scalar-bounds-on-the-full-schedule)
2. Choose a ratio tending to infinity sufficiently slowly. The contraction now occupies a vanishing fraction of an intermediate ring. Pairing it with its conjugate gives an ordinary local mark on a single scalar checkerboard. [AT1–AT4](lift.md) · [Output H](persistence.md#7-from-one-light-charge-to-a-small-scalar-mark)
3. On this ring the mark gives a local projection with small amplitudes for neighbouring blocks that disagree. A contour estimate keeps its action on the vacuum nearly stationary on **every multiple** of the ring. [AT8–AT9](points.md) · [AT5–AT7](contour.md) · [Output I](persistence.md#8-uniform-stationarity-on-the-multiples)
4. For the probability $p$ of this projection, $p(c-p)\le o(1)$ uniformly on those multiples, with $c>0$ depending only on the category. The same holds for $1-p$. A first drop below $c/2$ would therefore give a probability tending to zero. One neutral word measures it on both that multiple and its predecessor. Their ratio is at most two, so the comparison of step 1 would force the preceding probability to vanish too. This avoids accumulating comparison errors. [Output J](persistence.md#9-keeping-both-probabilities-positive)
5. The projection now gives a second low direction at every multiple. The last multiple below the target size is within a factor two of it. One further bounded comparison gives the assertion. [Conclusion](persistence.md#10-assembly-for-arbitrary-ratios)

## Status by output

| Output | Statement | Status |
|---|---|---|
| [AT1–AT2](lift.md) | The doubled transfer of any $F\ge0$, $S(F)=F$, is up to zero eigenvalues the transfer of one scalar face $G\ge0$, $S(G)=G$, which does not depend on the size | **Accepted** at the hash of `lift.md`, for every unitary fusion category. AT2 with the addition R1 of the [first report](../../reviews/reconstruction/charged-persistence/lift-review.md), which the author has checked |
| [AT3–AT4](lift.md#3-local-operations-and-the-neutral-expectation) | Local operators of the scalar chain correspond to tuples of neutral coupons, with an expectation bounded below by a constant independent of the size. A charged coupon becomes a bounded local mark | **Accepted** for segments of $1\le k<n$ whole cells |
| [AT5–AT7](contour.md) | If all mixed tiles on one torus have small amplitude, two distant blocks agree with probability near one, and the marked top vector is nearly stationary, uniformly in the size of the ring. Weights may be complex | **Accepted** at the hash of `contour.md`, as implications for an ordinary scalar checkerboard. The reports add details on the reflected strips. The [index correction](../../reviews/reconstruction/charged-persistence/author-check.md) was checked in [output G](persistence.md#6-check-of-the-scalar-reflection-and-indices) |
| [AT8](points.md#2-two-point-limits) | A bounded Hermitian mark on $o(m_i)$ cells, even or odd under the mirror, converges on bounded levels to an operator that commutes with the generator, along a subsequence | **Accepted** at the hash of `points.md`, for scalar self-turned gates with bounded heat |
| [AT9](points.md#3-spectral-bins-on-small-blocks) | From a mark with a nonzero low matrix element, three local projections whose mixed tiles tend to zero | **Accepted**, for the invariant top vector at size $m_i$ **only**. The comparison with larger rings is part of the assembly |
| [A–J, G′ and AC-T](persistence.md) | The comparisons of sizes, the projection estimate on all multiples and the joint gap consequence | **Accepted** at the [signed hash](../../reviews/reconstruction/charged-persistence/persistence-opus.md) |
| [Original AT10–AT12](assembly.md) | Previous attempt at the assembly | Unfinished, superseded and unused |

**Reading the pinned text.** The symbol $P$ denotes an endpoint contraction in §§3–5 and a scalar projection in §§8–9. The trace inequality G′ with contractions and the mirror check in §8 ⟨1⟩4 adapt H and R3 of the [second contour report](../../reviews/reconstruction/charged-persistence/contour-review-2.md). The mirror check is independent of the conclusion AC-T. Other supplementary arguments keep their separate [review status](../../reviews/reconstruction/charged-persistence/provenance.md).

## Limits

- The lift applies to every self-turned positive face, including those that fail the joint test. It selects nothing.
- $G$ is not strictly positive for a nontrivial category. Results that need $G>0$ do not apply to it.
- The mark in AT4 is quadratic in the coupon. It is no local operator for a single charged endpoint.
- AT5–AT7 give no gap and no second vacuum by themselves. Output I also checks that the selected label is eventually fixed by the mirror.
- No rate, heat bound, neutral gap, marked return, fixed point or part of [PR0](../principle.md#6-the-direct-reconstruction-conjecture) follows.

**Names in the files.** The four earlier texts are kept byte for byte, so that the signed hashes apply. They refer to one another by their working names `astra-pr151-trap-lift.md`, `-peierls.md`, `-points.md` and `-assembly.md`, here `lift.md`, `contour.md`, `points.md` and `assembly.md`. *AC-T in the separate accessibility proposal* is the theorem above. *J1* is in [PR160](../intermediate-sizes/light-charges.md), and *DS7* is an unpublished remark that no step uses.
