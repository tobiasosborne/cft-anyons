# 1. A category acting on a holomorphic net

**Angle.** Prove the [action form UR0′](../conjecture.md#1-statements) directly. For every unitary fusion category $\mathcal C$ find a holomorphic net $\mathcal B$ and a local, covariant, vacuum-preserving action of $\mathcal C$ on it, given by conditional expectations $E_I:\mathcal B(I)\to\mathcal A(I)$ or by a hypergroup of completely positive maps, whose fixed-point net has $Z(\mathcal C)$ as its sectors.

**Why it might work.** For a finite group the untwisted case needs nothing but the group. Embed it in a symmetric group and take the permutation orbifold of a tensor power of any holomorphic net. Seek the analogue of that embedding and of the permutation action for a fusion category, for instance through its weak Hopf algebra or its tube algebra. Finite-index subnets of completely rational nets inherit complete rationality, so on the net side rationality is not the difficulty.

**Hard point.** A non-invertible symmetry does not act by automorphisms. A finite-dimensional Hopf algebra acting on a commutative domain acts through a group, so the action has to be by maps that are not multiplicative. The associator has to be realised exactly. No shortcut through an anomaly-free case is known.

**Decisive first question.** Characterise the Möbius-invariant projections on the vacuum space of a holomorphic net that come from finite-index subnets, and decide whether one with dual category $\mathcal C$ can be produced uniformly in $\mathcal C$ for some family of hosts. A monotonicity lemma is expected and worth proving first. If $\mathcal C$ embeds, up to Morita equivalence, in a category that acts, then $\mathcal C$ acts.

**Starting points.** Bischoff, generalised orbifold construction for conformal nets (arXiv:1608.00253). Longo, conformal subnets and intermediate subfactors (arXiv:math/0102196). Longo–Xu and Kac–Longo–Xu on permutation orbifolds. Evans–Gannon on twisted group doubles (arXiv:1804.11145). Etingof–Walton on Hopf actions on commutative domains (arXiv:1301.4161). Doplicher–Piacitelli, any compact group is a gauge group (arXiv:hep-th/0204230). In this repository [L50](../../chiral-groups.md).

Starting points are named from memory and are unverified. Read the source before any use, as the [brief](../BRIEF.md#rules-of-proof) requires. Write only in `fable/` or `opus/` of this folder.

**After the first wave.** By the [digest](../digest/01-holomorphic-host.md), which is unreviewed like the drafts it describes: the drafts claim a characterisation of the projections that come from subnets, with the clause on finite index waiting for a citation, and the monotonicity lemma in full. Whether a projection with dual category $\mathcal C$ can be produced uniformly is not answered. A claimed obstruction excludes every construction that computes the action on two separated intervals inside the algebra they generate.
