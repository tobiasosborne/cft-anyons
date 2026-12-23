# Does a light charge stay light on every larger ring?

*PR181 · 23 December 2026 · proofs by GPT-6.3 Astra, guide by Claude Opus 5.6. [Reviews and hashes](../../reviews/reconstruction/charged-persistence/provenance.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#unfinished-arguments) · [Claim register](../../README.md)*

**Status. The main assertion is an open conjecture.** The argument for it is unfinished. Its finite part, AT1–AT9, has been reviewed. The assembly AT10–AT12 has not been checked by anyone but its author, who froze it before the end. Work on it has stopped.

**Question.** Take a positive self-turned rule for an arbitrary nontrivial unitary fusion category, with bounded heat and a simple unit ground with a uniform gap, at all large even sizes. Suppose that some charge is very light on one large ring. Must some charge be light on every larger ring?

## The conjecture

Fix a nontrivial unitary fusion category $\mathcal C$, a symmetrically self-dual $u$ with $1\subset uu$ generating, an even $n_0\ge4$, $\Delta>0$ and $Q_*$. Consider all $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$ whose transfers $T_{p,n}$ of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) satisfy, at **all** even $n\ge n_0$,

- $T_n\ne0$ and $Q_n(n/2)\le Q_*$, which is bounded heat,
- a simple top in the unit puncture, with every other unit level at least $\Delta$.

Let $e_n(F)$ be the least scaled level over all nonunit punctures.

> **Conjecture AC-T.** For every $\eta_1>0$ there are $\eta_0\in(0,\eta_1]$ and $n_1$, which depend on $\mathcal C,u,n_0,\Delta,Q_*,\eta_1$ only, such that for each of these $F$ and all even $N\ge n\ge n_1$
> $$e_n(F)\le\eta_0\quad\Longrightarrow\quad e_N(F)\le\eta_1 .$$

Equivalently, if $e_{n_i}(F_i)\to0$ along $n_i\to\infty$ in this class, then $e_{N_i}(F_i)\to0$ for all even $N_i\ge n_i$. The same face is used at $n_i$ and at $N_i$.

**What it would give.** Within this class, a charge that nearly reaches the ground at one large size could not leave it later. So a joint gap of at least a fixed amount at arbitrarily large sizes would give a joint gap at every late size. The neutral gap stays a hypothesis. AC-T would construct no rule, and would show for no rule that a joint gap occurs.

**What is known without it.** For a bounded ratio $N/n$ the statement is PR174.16 of the [study on access](../accessible-charges/joint-gap.md#5-sizes-in-a-bounded-ratio), which is proposed. The difficulty is a ratio that tends to infinity.

## Plan of the argument

1. Double the rule. The transfer $\bigoplus_pT_{p,n}\otimes\overline{T_{p,n}}$ is the checkerboard of **one** ordinary finite face, again positive and self-turned, and a pair of charged endpoints becomes one bounded local mark ([lift](lift.md)).
2. A light charge at $n_i$ is made by coupons on a vanishing fraction of a larger ring. This is AT10–AT11 of the [assembly](assembly.md).
3. Such a small mark has a limit that commutes with the generator. It can be replaced by a local projection whose mixed coarse tiles have weight tending to zero ([points](points.md)).
4. A contour estimate that needs no positive weights then keeps this projection nearly stationary on all larger multiples of the ring ([contour](contour.md)).
5. The probability of the projection in the vacuum is near zero or bounded below. If it stays away from zero and one, there is a second low level at every larger multiple. This is AT12.

## Status by output

| Output | Statement | Status |
|---|---|---|
| [AT1–AT2](lift.md) | The doubled transfer of any $F\ge0$, $S(F)=F$, is up to zero eigenvalues the transfer of one scalar face $G\ge0$, $S(G)=G$, which does not depend on the size | **Accepted** at the hash of `lift.md`, for every unitary fusion category. AT2 with the addition R1 of the [first report](../../reviews/reconstruction/charged-persistence/lift-review.md), which the author has checked |
| [AT3–AT4](lift.md#3-local-operations-and-the-neutral-expectation) | Local operators of the scalar chain correspond to tuples of neutral coupons, with an expectation bounded below by a constant independent of the size. A charged coupon becomes a bounded local mark | **Accepted** for segments of $1\le k<n$ whole cells |
| [AT5–AT7](contour.md) | If all mixed tiles on one torus have small amplitude, two distant blocks agree with probability near one, and the marked top vector is nearly stationary, uniformly in the size of the ring. Weights may be complex | **Accepted** at the hash of `contour.md`, as implications for an ordinary scalar checkerboard. The reports add details on the reflected strips. The author corrected **one index** in the first of them, and that correction [awaits a check](../../reviews/reconstruction/charged-persistence/author-check.md) by a different model |
| [AT8](points.md#2-two-point-limits) | A bounded Hermitian mark on $o(m_i)$ cells, even or odd under the mirror, converges on bounded levels to an operator that commutes with the generator, along a subsequence | **Accepted** at the hash of `points.md`, for scalar self-turned gates with bounded heat |
| [AT9](points.md#3-spectral-bins-on-small-blocks) | From a mark with a nonzero low matrix element, three local projections whose mixed tiles tend to zero | **Accepted**, for the invariant top vector at size $m_i$ **only**. The comparison with larger rings is part of the assembly |
| TP1–TP3, and the supplements R1–R3 and H in the reports | Additions by the referees | Proposed, except R1 of the two reports on AT1–AT4, which the author accepts |
| [AT10–AT12](assembly.md) | Passage to small marks, the dichotomy for the probability, and the conclusion | **Unreviewed and incomplete** |

The word *accepted* refers to the four files at their exact hashes. A different model wrote each verdict. The status of PR181 in the register is **proposed**, because its main assertion is.

## What is not checked in the assembly

These gaps are named by the author.

- **AT10.** The padding of the coupon when the folded half changes its width, and the comparison of the two mixed traces.
- **AT11.** The conversion of the endpoint to a contracting exterior intertwiner.
- **AT12.** The use of the half-ring results PR167.3 or PR168.2 for the category $\mathcal C\boxtimes\overline{\mathcal C}$ and for vectors that are entangled over several labels. The argument at the first multiple where the probability leaves its bounds, which has to be uniform.
- **Throughout.** Types, normalisations and the order of the quantifiers had no final reading.

The review of AT8–AT9, which the assembly lists as pending, has since been completed.

## Limits

- The lift applies to every self-turned positive face, including those that fail the joint test. It selects nothing.
- $G$ is not strictly positive for a nontrivial category. Results that need $G>0$ do not apply to it.
- The mark in AT4 is quadratic in the coupon. It is no local operator for a single charged endpoint.
- AT5–AT7 give no gap and no second vacuum by themselves. The labels must not be exchanged by the spatial mirror if the bound is to be useful.
- No rate, heat bound, neutral gap, marked return, fixed point or part of [PR0](../principle.md#6-the-direct-reconstruction-conjecture) follows.

**Names in the files.** The four texts are kept byte for byte, so that the signed hashes apply. They refer to one another by their working names `astra-pr151-trap-lift.md`, `-peierls.md`, `-points.md` and `-assembly.md`, here `lift.md`, `contour.md`, `points.md` and `assembly.md`. *AC-T in the separate accessibility proposal* is the conjecture above. *J1* is in [PR160](../intermediate-sizes/light-charges.md), and *DS7* is an unpublished remark that no step uses.
