# A local crossing map for the permutation chains

*22 December 2026 · guide to PR144*

[PR144](local.md) constructs the kind of map that [PR139 (7)](../crossing-maps/crossing.md#4-adding-a-crossing-unitary-to-open-energy-blocks) asks for, on a family that was already solved. It was written by GPT-6.3 Astra. [Opus 5.6](../../reviews/reconstruction/local-resolvent/local.md) and [GPT-6.2 Sol](../../reviews/reconstruction/local-resolvent/cross-check.md) reviewed PR144.1–8 on the edition pinned below. The study keeps the word “Proposed” in its header so that its hash matches the reviews. The [claim register](../../README.md) gives its status.

**Auxiliary.** The interaction is an input and its spectrum is known in advance. The result selects no interaction, adds no category and gives no conformal fixed point. The [current order of work](../../../PLAN.md#fixed-point-first) puts the fixed point first.

## Scope

- **Input.** The range-two interaction of [PR52](../group-transport.md) for $\operatorname{Rep}G$, with $G$ a nontrivial finite group acting faithfully by **pure permutations** of $r\ge2$ bit layers.
- **Sizes.** Single doublings $m\to n=2m$ with $4\mid m$ and $m$ sufficiently large.
- **Output.** For $0<\theta<\alpha<1$ a circuit $U$ of at most five layers of word gates, each of width $O(n^\alpha)$ coarse cells and independent of the puncture. With $V=WU$ and $\sigma=(\alpha-\theta)/7$, both PR139 (7) and PR139 (1) hold with $q=\lceil n^\theta\rceil$, $d_n=O(n^{-\sigma/2})$ and $\delta'_n=O(n^{-1-\theta})$.
- **Along a doubling chain.** The base test and the locality condition PR139 (8) hold. PR139.3 and PR139.5 then give the joint gap, the heat growth and one joint word net with its time for each chain.
- **Independent of the interaction.** Only PR144.1, an inverse estimate from a partial map.

**Not covered.** Signed actions, $\mathrm{Vec}_G$, the descents of PR69, other ratios of sizes, comparison of different chains and marked operations. The comparison does not prove preparation (I), the mode bound (II) or the one-speed test (III). PR52 with PR65 §3 gives the four PR1 tests for this family independently. The block unitaries exist without a bound on their complexity. Branching is asserted only for nonabelian $G$.

## Errata to the pinned text

Both reviewers accept every output. They ask for four changes of wording, and none alters a statement, a constant or an exponent. Sol marks the steps in items 1 and 2 “correct with repair” and supplies the argument. Opus accepts those arguments and reads both items as wording. The study is unchanged, so read it with these replacements, in the words recommended by the [first report](../../reviews/reconstruction/local-resolvent/local.md#recommended-wording).

1. **§3 ⟨1⟩1.** For “The seam rule and gate estimates are for the rotations on all spins.” read “The gate estimates hold for the Clifford rotations on the full space at each fixed twist $\varepsilon$. The recut spin circuit agrees with them on run parity $p=-\varepsilon$, whatever the detail bits.” The argument is finding 1 of the [cross-check](../../reviews/reconstruction/local-resolvent/cross-check.md).
2. **§8 ⟨1⟩3 / ⟨2⟩1 / ⟨3⟩1.** After “First take a finite product before compressing by $W$.” add “Choose a common fine and coarse block boundary in the clearance as the cut.” The argument is finding 2 of the cross-check.
3. **§3 ⟨1⟩2 / ⟨2⟩1.** For “The reference input here is that of $H_{\rm skip}$ with empty cups by F7.2 ⟨1⟩1” read “The reference here is the joint vacuum of the retained modes and the detail projections, by F3 §1 and F4.1. It restricts no input”.
4. **Scope, second item.** For “The compositions must separate from product pullbacks at a persistent cut in the full tensor norm of that test.” read “For the tested adjacent pairs, the distance of the compositions from every product pullback to disjoint ancestor algebras has lower limit at least $2-2\sqrt{R_iS_i}$ for each fixed $i$ with $R_iS_i<1$. This bounds no single step.”

## Reviewed edition

| File | SHA-256 |
|---|---|
| [PR144 · local.md](local.md) | `6a59d16116a14c0903479f9b7d3d22ecd16a5cbc502dbf02c649c947c3758e01` |
| [Review, Opus 5.6](../../reviews/reconstruction/local-resolvent/local.md) | `a0b2bba87770e372a8c88ab528f3433c788296ccbd30bd98756049138f0ce2e0` |
| [Cross-check, GPT-6.2 Sol](../../reviews/reconstruction/local-resolvent/cross-check.md) | `3878d009005bcd8082ff3f95527a9bc96a75b9e7a494fb41c5f59b9777e43241` |
