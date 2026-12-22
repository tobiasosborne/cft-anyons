# Which property of a local dynamics does the prescribed transfer miss?

*22 December 2026 · PR154.5 · Proof by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Guide and status](README.md) · [The transfer](marks.md) · [The bound used](momentum.md) · [Review](../../reviews/reconstruction/rectangular-traces/spatial-opus.md#5-findings-on-f) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** The transfer of [PR154.2](marks.md) has an exact marked return, the full turn of its closed traces, every charge, duality and a direct cone. Does it propagate at finite speed?

**Answer.** No, at no speed. Its momentum grows at most like the square root of the energy, while [finite propagation](momentum.md) needs momentum proportional to energy somewhere in every high band.

## F. PR154.5: failure of the prescribed spatial rule

**Inputs.** [PR153.4](integer.md), [B and C](marks.md), [E](momentum.md) and [PR149 CR1–CR2, circle §§2–3](../transfer-readout/circle.md#2-exchange-outside-the-cone).

**Output F.** The limit in C violates [(TC)](../transfer-readout/circle.md#1-the-circle-data) for neutral pairs at every finite positive cone constant. Precisely, for every $\kappa>0$ there are a neutral pair on disjoint arcs and data $(r,X,\varepsilon)$ for which the representation (2) of PR149 with this $\kappa$ does not exist. This does not say that every pair fails.

**⟨1⟩1.** On each arbitrarily short arc there is a self-adjoint neutral contraction $A$ with $A\Omega$ a nonzero excited vector.

**Proof.** Exchange the empty vector with a normalized wavefunction of a cup pair $x,\bar x$ supported inside the arc and annihilate the orthogonal complement in the local multiplicity spaces. B realizes this on the joint space. Its output on $\Omega$ is orthogonal to the unique joint ground.

**⟨1⟩2.** If (TC) held with constant $v$ for these operators and their disjoint translates, (7) would vanish on the region in E.

**Proof.** C supplies (C), (Gen) and (3), so CR2 gives irreducibility of arc words. The time-zero pair commutes by B. Apply CR1 with both gaps strictly larger than $v|t|$, choosing the clearance strictly between them and $v|t|$.

**⟨1⟩3. QED.** For any fixed $\alpha>0$ the spectral subspace $\{E\le T,\ |p|>\alpha T\}$ is zero for all sufficiently large $T$ by C step 5. This contradicts E for the short arcs of step 1. The contradiction uses only a nontrivial local vacuum response, so changing the vacuum while keeping this angular bound and those responses cannot repair propagation.

**Consequence.** For every nontrivial unitary fusion category, items 1–4 of the [PR149 readout](../transfer-readout/README.md#the-conditional-readout) and the direct cone (3) in its item 5 can hold together while (TC) fails for neutral pairs at every constant. So (TC) does not follow from them. This uses PR153.4 through C.

## What the failure does and does not say

- With the other hypotheses of E, even one nontrivial neutral response of width below $1/2$ rules out (7) at every finite speed when $\sup\{|p|:(E,p)\text{ in the joint spectrum},\ E\le T\}=o(T)$. This also applies to a changed vacuum whenever those hypotheses hold for it.
- **The empty vacuum is already an obstruction.** The numbered proof above is spectral. With the marks of [B](marks.md#b-pr1541-a-spatial-realization-of-the-marks) and the empty vacuum, (7) fails on every arc of width below $1/2$ and at every speed, for each $D$ that commutes with rotations, fixes the vacuum and has pure point spectrum with finite multiplicities. This is [S1](limits.md#1-s1-the-empty-vacuum). Those spectral properties follow from (C). So no $D$ with (C), (Gen) and (3) has the neutral (TC) at any constant, and a new momentum tail alone would not repair this example. Without the spectral properties the statement is false in general, as an example there shows.
- A shorter check of the same point uses (TC) for neutral–field pairs. The first step of [PR149 CR4](../transfer-readout/circle.md#5-the-energy-density) derives from it, with (C), (Gen) and (3), that the vacuum separates every neutral arc algebra. The empty vacuum does not. This is [repair 2](../../reviews/reconstruction/rectangular-traces/spatial-opus.md#7-repairs) of the referee, confirmed in the [second review](../../reviews/reconstruction/rectangular-traces/limits-sol.md#scope-and-cone-checks).
- **Another vacuum on the same marks.** By [S2](limits.md#2-s2-every-vacuum) no $D$ and no unit vacuum satisfy all inputs of PR149 CR4 together with these marks. S2 does not decide whether (TC) alone can hold for a changed vacuum.
- The failure concerns the marks and the allocation in this example. It is no obstruction to other solutions of the closed equations or to other local marks for the same category.
- Even with (TC) the marked turn, a local energy density with its wave law, conformality, the physical height inclusion and a fixed finite-range interaction would remain open. No conformal fixed point and no case of [PR0](../principle.md#6-the-direct-reconstruction-conjecture) is claimed.
