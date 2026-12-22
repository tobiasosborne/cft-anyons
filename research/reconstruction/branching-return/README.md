# Can fusion channels change a marked return in a free bulk?

*PR150 · 22 December 2026 · GPT-6.3 Astra. [Claim register](../../README.md) · [Programme](../../../PLAN.md#fixed-point-first)*

**Closed calibration.** Only analytic results for arbitrary unitary fusion categories count towards the [current problem](../../../PLAN.md#fixed-point-first). This study treats one restricted class. It counts as no progress on that problem, and no continuation is planned. PR150.1–14 are reviewed at the [hashes below](#study-hashes).

**Scope.** The input is $\operatorname{Rep}G$ for a finite nonabelian group in this presentation, or with a supplied unitary tensor equivalence to it. We use its ordinary fibre functor. The construction starts with a positive row and returns whole charged words to the same finite cutoff variables. After finding a fixed record we obtain a range-two interaction in a family through that record and prove the four PR1 tests. [PR69](../group-theoretical.md) already gives a direct interaction for all group-theoretical categories.

The bulk is free. The local stencil is scalar on flavour, and its matrix depends on $|G|$ alone. The group acts on the site, in the boundary twists, in selecting the observables and on the marks. An electric product has a channel-dependent return, with substantial [limits on the interpretation](#what-the-channel-test-measures). An intrinsic mechanism in which branching drives interacting critical dynamics is open. The study gives no general existence argument for categories without this presentation and does not settle [PR0](../principle.md#6-the-direct-reconstruction-conjecture).

## Reading order and status

| Part | Output | Review |
|---|---|---|
| [PR150.1–3](rows.md) | Positive product row on actual punctures, labelled spectra, simple joint vacuum, gap, heat, every charge and a scalar unmarked turn | **Reviewed.** [Verdict, general-site bend B1 and controls](../../reviews/reconstruction/branching-return/rows-opus.md) · [Check](../../reviews/reconstruction/branching-return/rows-author.md) |
| [PR150.4–6](return.md) | Exact marked return, convergence and fixed equation on the closed seed orbits, recovery of the full semigroup and operators | **Reviewed.** [Verdict and S1–3](../../reviews/reconstruction/branching-return/return-opus.md) · [Check and physical seam formula (S)](../../reviews/reconstruction/branching-return/return-author.md#finding-5-a-lifted-letter) |
| [PR150.7](channels.md) | One electric measurement of a discarded shell, with the intermediate charge resolved | **Reviewed.** [Final check](../../reviews/reconstruction/branching-return/channels-final.md) · [Limits and controls](../../reviews/reconstruction/branching-return/channels-opus.md) · [Check of the controls](../../reviews/reconstruction/branching-return/channels-author.md) |
| [PR150.8–10](readout.md) | Shortened time steps and a fixed range-two density with the same marked limit and all four tests of [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input) | **Reviewed.** [Verdict and density controls](../../reviews/reconstruction/branching-return/readout-opus.md) · [Check](../../reviews/reconstruction/branching-return/readout-author.md) |
| [PR150.11–12](operations.md) | Actual word and regular-height generators, a common local stress and three conformal vacuum nets | **Reviewed.** [Verdict and scope findings](../../reviews/reconstruction/branching-return/operations-opus.md) |
| [PR150.13–14](inclusion.md) | Comparison with arbitrary bounded local operations, charged covariance and identification of the oriented pair on the full schedule | **Reviewed.** [Verdict and scope findings](../../reviews/reconstruction/branching-return/inclusion-opus.md) |

The numbered study files retain their original proposal headers. The linked reviews and the register govern status.

## What supplies the fixed point?

Use $Y=\Lambda(\mathbb C^2\otimes(V\oplus\bar V))$ with $V=\mathbb C[G]$ regular. This site has repeated labels. On the two legs of the shear (1) use the spatial difference $B=1-u$, $A=B(1+\lambda B^*B)$, $0\le\lambda\le1$. The row is the exterior power of the shear times its adjoint. The two conjugate copies fix the phase of a smooth change of twist by positivity of the paired reference. [B1](../../reviews/reconstruction/branching-return/rows-opus.md#b1-the-bend-on-a-general-unitary-site) supplies the bend for this general unitary site, extending the calculation cited from F23.1 in PR150.1. Physical grade $g$ contains the two spin twists indexed by the two **actual** parities. The odd letters interchange them.

The zero of $A$ and its unit slope are choices, as are the equal units of the axes, the normalisation $n^{-1/2}$ in (9) and the bulk subtraction (4). The calculation derives linear limiting frequencies, the shifts between seams and the heat. Time reflection is operator positive. The quarter turn is a scalar identity for **unmarked** labelled traces, at finite size for $\lambda=0$ and at the limiting aspect for every listed shape. [C1 and C2](../../reviews/reconstruction/branching-return/rows-opus.md#c1-the-exact-turn-does-not-exclude-a-mass) separate the mass and speed choices from this identity.

A rule at one cutoff specifies every circumference. Evaluate it at $sL$ with $s$ times the interval counts, restore units and trace out the extra modes once after multiplying the entire word. This defines (8) even with arbitrarily many returns from the discarded modes. The reference space $\mathcal K_L$ includes both values of $J_L$ in each seam. The seed occupies $J_L=1$. A retained odd flip paired with a discarded odd flip can give weight to $J_L=-1$ on return in the even seam. Restricting to the physical half at every return would lose this weight.

The spectral identifications in PR150.2 depend on shape and size. That calculation alone is a spectral limit. PR150.5 supplies the separate operator estimates, and [S1](../../reviews/reconstruction/branching-return/return-opus.md#s1-the-reference-variables-need-not-diagonalise-the-row) also gives the same fixed record with shape-independent plane waves. Use the physical-leg basis convention of its [check](../../reviews/reconstruction/branching-return/return-author.md#s1-plane-wave-coordinates). Flux-changing letters have a plateau reaching the cut. For a full winding use [(S)](../../reviews/reconstruction/branching-return/return-author.md#finding-5-a-lifted-letter) on the complete physical letter. For odd field parity the gauge alone goes to the wrong particle parity.

The fixed record is unique and attracting on the stated closed seed orbits only. The proof uses uniform convergence at each fixed coordinate without averaging. Bare coordinate compactness follows from finite dimension for bounded orbits. [S2](../../reviews/reconstruction/branching-return/return-opus.md#s2-the-same-step-has-a-massive-fixed-record) even constructs a different fixed record from averages of massive rows. It is a control on the fixed equation, outside the existence argument. [S3](../../reviews/reconstruction/branching-return/return-opus.md#s3-no-finite-refinement-is-fixed) checks that no listed finite refinement is already fixed.

## What the channel test measures

In [PR150.7 (16)](channels.md) two electric multiplets are chosen **after** the cutoff. Their profiles couple a retained mode to one specified shell. The probe sees charge $c$ in $\bar\tau\otimes\tau$. Only the closed word has total unit label. The unit contraction can annihilate a discarded electron, changing a ratio of two retained measurements. Projecting that shell to its vacuum at each letter erases the ratio contrast. No flux change enters the calculation.

The same numerical formula at $p=2$ can arise from neutral flavours, and a zero-cost charge factor reproduces the weights with infinite vacuum degeneracy. PR150.2 excludes the latter independently. [Control C3](../../reviews/reconstruction/branching-return/channels-opus.md#c3-fixed-sources-stop-responding-to-the-last-shell) fixes **every** interval at positive total aspect and fixes the sources and probes. The [final check](../../reviews/reconstruction/branching-return/channels-final.md) confirms this reading. Intervals that vary with the cutoff at constant sum are not covered. The change from suppressing the last shell then vanishes in trace norm. A ratio limit deduced this way requires a nonzero limiting denominator. For the exact Fourier letters only the first chosen shell matters. There is no cumulative branching estimate.

## What is read out?

After (13), [PR150.8](readout.md#1-shortening-a-row-after-the-return) extends the **proofs** of the row and mark estimates to the retimed family. For $\delta=1/j$ shorten the elementary step and use $j$ rows per packet in all punctures. At fixed size the zero-step limit is the exponential of a local generator with the common scalar. The **generator** then has fixed range two. The marked limit is uniform through zero, with the same reference variables and clock, though finite records differ. Read the filling rule in PR150.8 step 2 as filling the larger transfer eigenvalue.

The Hamiltonian depends on the family and the density requires a choice of how to split its on-site term. [R1–2](../../reviews/reconstruction/branching-return/readout-opus.md#r1-the-fixed-record-does-not-determine-the-density) give distinct generators with the same limiting record and show that a different split of the very same sum can fail (III). In PR150.9 ordinary word matrices may switch parity. The finite complementary commutation applies once supports are separated after rounding.

The [PR1 theorem](../principle.md#2-a-criterion-for-any-unitary-input) applies on joint subsequences to (19), with $v=2\pi$ and both ray charges $2|G|$. The separate comparison in PR150.11–14 concerns the algebras generated by the actual marks in the slot spaces. It distinguishes full-output convergence of chosen representatives from arbitrary weak limits, and uses an extraction for the existing categorical theorem.

## How to read the last two parts

These points come from the [operations](../../reviews/reconstruction/branching-return/operations-opus.md) and [inclusion](../../reviews/reconstruction/branching-return/inclusion-opus.md) reports.

- A proper arc is shorter than one turn. PR150.13 concerns arcs $I\Subset(0,1)$, compactly inside a line chart, up to translation.
- For rows with $\lambda>0$ the extension uses the **proof** of PR150.8 step 5, beyond its statement for the listed family.
- The represented word inclusion need not be cyclic on the height space $\mathcal H^G$. The word orbit of the vacuum closes to $\mathcal H_1^G$.
- The nets, their products and time, the bounded local limits and their representatives are identified on the full sequence $4\mid n$, without the PR1 theorem. The indices, the sectors and the recovery of $\operatorname{Rep}G$ apply that theorem on joint subsequences to the pair already identified.
- The proofs never use that $G$ is nonabelian.

## What remains untouched

The step does not select the zero, the slope or the density. The return does not make the bulk interact, and (16) does not detect intrinsic branching. The site has repeated labels. Nothing here treats a category without a fibre functor. No argument for an arbitrary category follows, and [PR0](../principle.md#6-the-direct-reconstruction-conjecture) is unaffected.

## Study hashes

| File | SHA-256 |
|---|---|
| `rows.md` | `a309daff07c97986166d52d9e731276b02a93225dcdbd51b1ce99455043dae05` |
| `return.md` | `22a14e3ff8fc4023ac72decc5942fd78abef446126d483c6af0386768f18e3fe` |
| `channels.md` | `039e9743bb6d160fe470335bb223e86b45f37e45239e2b3daa74b72a462575d0` |
| `readout.md` | `f19dd3cca872ab5d08b269b204ae08b9383a996c8813ce258675a05ce8cc0ff0` |
| `operations.md` | `60d2e58195ee145dd410ef6af3c10e268efea1c74e2b5d3274ebbf6c944adf53` |
| `inclusion.md` | `233d1fe73146ec434ad7263ed03edab145363de20cb777e8f8198954fe7c4d59` |
