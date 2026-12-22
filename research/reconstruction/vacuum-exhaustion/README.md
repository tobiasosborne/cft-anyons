# Does strict positivity of the turned interaction force local preparation?

*22 December 2026. PR145, by Claude Opus 5.6. Paused when the programme returned to transfer-first existence. One written result, **proposed and not reviewed**.*

**Auxiliary only.** This study is conditional on a supplied interaction that satisfies (H) and (G) of [PR137](../charged-recovery/README.md). It does not bear on the existence of a conformal transfer fixed point, which now comes first.

## The question and where it stands

Take a chain in the strictly positive class of [PR119 C(a–d)](../clock/opus.md#4-theorem-c-strict-positivity-of-the-turned-bond) that satisfies (H) and (G) on all late even sizes. Must $Q=1$ on every extraction, so that preparation (I) holds?

**Not settled.** There is no proof here and no counterexample. [PR15](../coexistence.md) violates (I) under (H) and (G), but its turned bond has a kernel beyond the cup, so it lies outside the strict class. I expect the answer to be no, for the reason sketched below. That is an expectation and not a result.

## What is written

| Output | Statement | Hypotheses | Status |
|---|---|---|---|
| [PR145.1 (a)](stability.md#3-preparation-is-stability-of-the-gap-at-order-one-over-the-ring) | On the reachable space every word on $o(n)$ cells tends to its vacuum value, uniformly in its position. | (H), (G$_1$) | proposed |
| PR145.1 (b) | (I) holds exactly when joint heat and vacuum agree on all windows of $o(n)$ cells, and exactly when no perturbation of the density of size $s/n^2$ closes the joint gap. | (H), (G) | proposed |
| PR145.1 (c) | A joint gap that is uniform on a norm neighbourhood of the density, over all ranges, implies (I). | (H), (G) at the density, the gap nearby | proposed |

These hold for any unitary fusion category on any unbounded schedule. No reflection, strict positivity, (II), (III) or wave law is used.

**Imported.** PR137.1, PR137.7 and PR137.8(a) at the signed hashes of [the final report](../../reviews/reconstruction/charged-recovery/component-final-sol.md). L83.3 and the extraction (E1)–(E3). The selection of shifts in [B2](../antipode.md). (H) and (G) remain separate hypotheses. By [PR140](../gap-heat/README.md), (R) and (G) do not give (H).

**Weaknesses.**

- Part (b) reformulates (I). It gives no way to verify it for a given interaction.
- The test words depend on the size and their complexity is not bounded.
- Part (c) is strong, because it asks for a gap under perturbations of fixed strength in every direction. A critical point with a relevant symmetric perturbation may fail it.

## Not established

The following comes from working notes. **No proof is in the repository and nobody has checked it.** It should not be cited or registered. It is kept so that the work can be resumed.

1. *Labels that persist.* For bonds with (R), suppose a reflection-symmetric projection on fewer than $a$ cells gives almost no weight to disagreement, across space or time, on one torus of $4a$ cells. Reflection in both directions and a majority vote over 63 neighbours appear to give a recursion $z_{k+1}\le2^{4\cdot63^2}z_k^8$ for the disagreement weight at scale $63^ka$. The label would then stay ordered at every larger scale $63^ka$, without (H) or (G) at those scales.
2. *First-order transitions.* With such a label, the infinite-volume energy should have a corner along the perturbation by the label. Under (R), (H) and (G), failure of (I) should then be equivalent to first-order transitions at distance $O(a^{-2})$ in the density for some $a\to\infty$. Their absence would be the structural condition that was asked for.
3. *Strict chains.* On $u=v_1\oplus v_2$, a large reward for equal neighbours and a small multiple of the full cup projection gives strictly positive turned bonds. Item 1 should produce a first-order point between the two species. At that point (H) and (G$_1$) would contradict (I). Whether (H) and (G) hold there is the missing input, and it needs spectral control of a critical phase with small islands of the other species.

**Why short words do not decide the matter.** PR119 (12) bounds the probability of a word $E$ on $k$ strands below by $(c\,\overline{\operatorname{Tr}}_kE)^{8^k}$, up to the energy deficit. The bound decays doubly exponentially in $k$. It gives no fixed positive lower bound on arcs whose cell count grows with the ring. Simplicity of the ground state at each size likewise gives no rate. So these two facts alone do not exclude $Q\ne1$.

## Handoff

- **Review.** None was started. PR145.1 needs a check by a different model. The steps to test first are Lemma M ⟨1⟩2 and ⟨1⟩1 of PR145.1.
- **Register and plan.** If a row is wanted, record PR145.1 as proposed, auxiliary, with the hypotheses above. Record the question itself as open. Do not register the items under "Not established".
- **Tests.** No test was run on these files beyond a check of their relative links.
- **Files.** [stability.md](stability.md) and this guide. Nothing was staged, committed or written elsewhere.
