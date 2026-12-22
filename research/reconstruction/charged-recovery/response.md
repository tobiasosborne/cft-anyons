# Does a charge-sensitive response show that the branch term takes part?

*22 December 2026. PR137, §§13–14, by Claude Opus 5.6. Review status is in the [guide](README.md#status) · [Survival](survival.md) · [Vacuum component](component.md)*

[PR122 §5](../clock/astra-followup.md#5-a-universal-charged-response-with-positive-heat-on-both-sides) proposes test (R5.3). It asks whether a chosen part $B$ of the interaction, for example its genuine fusion branch, has a first-harmonic response against the energy that depends on the puncture. The aim is to rule out a neutral critical factor next to inert fusion degrees of freedom.

**Result.** The survival clause of (R5.3) follows from (H) and (G). Its verdict is a statement about one designated part of one designated density. If the part may be chosen freely, a multiple of the energy density can be moved into it. Under (H), (G) and (R5.2), at a fixed nonunit label and time on a sequence where both discrepancy limits in PR137.11(c) exist and are finite, any part can be made to pass or to fail. If the part is fixed in advance, as the projection of the given density onto named fusion matrix entries, this freedom is absent and the test keeps the meaning described below. No implication between it and PR1 is proved in either direction. An exact split whose fusion factor has escaping charged eigenvalues of some fixed rank is already excluded by (H) and (G). For an exact spin–fusion split satisfying (H) and (G), the fusion factor alone carries every charge, and each fixed-rank eigenvalue in every nonunit puncture is bounded uniformly at late sizes.

## 13. The proposed test

**Inputs.** The setting of [§1](survival.md#1-setting) with density $h$ and first harmonics $E_{m,n}$, $m=\pm1$. For a finite-range Hermitian translation-invariant word density $b$ let $B_{m,n}$ be its harmonics with the same scaling. Let $C_{z,n}(t;E,B)$ be the normalised correlation of PR122 §5, which is real-linear in $B$, and put
$$
 \Delta_{z,n}(b)=C_{z,n}(t;E,B)-C_{1,n}(t;E,B)
$$
at one fixed $t>0$. Where stated, assume the conclusion of PR122 R5

- (R5.2) at this $t$: $\liminf_n\min_{z\ne1}\Delta_{z,n}(h)\ge\delta$ with $\delta>0$. PR122 gives $\delta=vg/\sinh(tv)$ for large $t$ under all of PR1 §2.

**Output PR137.11.** (a) Under (H) and (G) with $\mathcal C$ nontrivial, $\liminf_nZ_{z,n}(2t)>0$ for every $z$ and $t>0$.

(b) (Supplement [C3](../../reviews/reconstruction/clock/positive-turn-confinement.md#5-two-facts-about-the-charged-test-of-pr122-5-and-10) to the PR122 review, repeated for use below.) Assume (R5.2). If $h=\sum_{i=1}^rh^{(i)}$ with densities as above, then for each $z\ne1$ and every late $n$ some $i$ has $|\Delta_{z,n}(h^{(i)})|\ge\delta/(2r)$.

(c) Assume (H), (G) and (R5.2). Let $b$ be a density and $z\ne1$, and pass to sizes on which $\Delta_{z,n}(b)$ and $\Delta_{z,n}(h)$ converge to finite limits. Say that a density $b'$ passes (R5.3) at $z$ and $t$ on these sizes if both $\liminf_nZ_{z,n}(2t)>0$ and $\lim_n|\Delta_{z,n}(b')|>0$. The further tail criterion that PR122 suggests for physical outputs is not included. Then $b+ch$ passes for every real $c$ except exactly one, and fails for that one.

**⟨1⟩1.** (a) holds.

**Proof.** By PR137.4(a) the lowest energy in each puncture is at most some $\Lambda$ at late sizes, so $Z_{z,n}(2t)\ge e^{-2t\Lambda}$.

**⟨1⟩2.** (b) holds.

**Proof.** The scalar subtraction does not enter the harmonics $m=\pm1$. Linearity gives $\sum_i\Delta_{z,n}(h^{(i)})=\Delta_{z,n}(h)\ge\delta/2$ at late sizes.

**⟨1⟩3.** (c) holds.

**Proof.** The limit of $\Delta_{z,n}(b+ch)$ is $\lim\Delta_{z,n}(b)+c\lim\Delta_{z,n}(h)$ and the last limit is at least $\delta>0$. This affine function of $c$ has exactly one zero. The heat clause holds for every $c$ by (a), since the Hamiltonian is not changed.

**⟨1⟩QED.** The output follows.

**Proof.** Combine ⟨1⟩1–3.

**Reading when the split may be changed.** The decompositions $h=b+(h-b)$ and $h=(b+ch)+(h-b-ch)$ describe the same interaction. Take an exact split $h=h_{\rm s}+h_{\rm c}$ into a spin and a fusion factor with the covariance of PR122 R6. The fusion factor may be active. Under the inputs of (c), $b=h_{\rm s}$ fails (R5.3) and $b=h_{\rm s}+ch$ passes for every $c\ne0$. The changed part contains $ch_{\rm c}$, so this does not contradict R6, which concerns insertions in the spin factor only. Conversely, given a part that passes at $z$, subtracting the right multiple of $h$ makes it fail there at the given $t$ and on the given sizes. With an unrestricted split, a pass or a fail of the discrepancy test can be obtained by changing the measured part at that label and time. By (b), for each $z$ some part of any finite split has a signal on a subsequence of sizes, and by (c) some choices of a part have none. The index in (b) may change with the size and the label.

**Reading for a designated part.** Let $\Pi$ be a fixed linear projection on densities of a fixed diameter that preserves Hermitian densities, chosen from the categorical data, for example onto the matrix entries of $\operatorname{End}(Y\otimes Y)$ with a named fusion vertex between occupied labels. Put $b=\Pi h$. Then $b+ch$ is not $\Pi h$ for $c\ne0$, so (c) does not apply to this test. What a verdict then means is the following.

- *Pass at $z$.* The named entries have a first harmonic whose overlap with the energy, at time $t$, differs between the puncture $z$ and the unit. In particular the interaction does not split exactly, with the covariance of PR122 R6, so that $\Pi h$ acts in the spin factor alone. A split in which $\Pi h$ also acts on the fusion factor is not excluded. A pass does not show (I), (II), (III) or that the named entries cause survival.
- *Fail at $z$.* Under the inputs of (c) the heat clause holds, so failure means $\Delta_{z,n}(\Pi h)\to0$ on the selected sizes. By (R5.2) and linearity $(1-\Pi)h$ then carries a signal of at least $\delta/2$ at late sizes. This does not show that the named entries are inert.
- *The density.* $\Pi$ acts on densities and not on Hamiltonians. Adding a lattice divergence $k_{j+1}-k_j$ to $h$ leaves the Hamiltonian unchanged. It adds $n(e^{-2\pi im/n}-1)\sum_je^{2\pi imj/n}k_j$ to the scaled harmonic, which need not vanish, and it can change $\Pi h$. Blocking cells regroups the same unscaled sum on compatible sizes. It changes the number of cells, so the time unit has to be carried over, and it also changes the densities. The density, the cell and the time unit must therefore be part of the statement of the test. For the total energy PR1 takes one density as an input to (II) and (III). It does not assert that this density is unique.

PR122 states the test for a given branch part and claims no sufficiency. PR137.11 agrees with that scope and records what is lost if the part is left open.

**A version without the first freedom.** For those $z\ne1$ and $t$ for which both limits exist and the denominator is not zero, consider the ratio $\rho_z(t;b)=\lim\Delta_{z,n}(b)/\lim\Delta_{z,n}(h)$ as a function of these $z$ and $t$. By linearity $\rho_z(t;b+ch)=\rho_z(t;b)+c$. So whether $\rho$ is constant does not depend on $c$. It is constant when $b$ is a multiple of $h$ plus a density with $\Delta=0$, in particular for $h_{\rm s}$ in the exact decomposition of PR122 R6. A nonconstant $\rho$ therefore shows that $b$ is not of this form in any exact splitting of PR122 R6. It does not exclude an exact splitting of the Hamiltonian in which $b$ also acts on the fusion factor. I have not shown that $\rho$ is nonconstant for any interaction, that PR1 implies it, or that it is stable under adding lattice divergences to $b$.

## 14. A neutral factor cannot stand in for the fusion factor

**Inputs.** Let the site be $Y=\mathbb C^r\otimes Y_{\rm c}$ with $Y_{\rm c}\ni1$ generating a nontrivial $\mathcal C$. Let $h=h_{\rm s}\otimes1+1\otimes h_{\rm c}$, where $h_{\rm s}$ is a finite-range Hermitian translation-invariant density on the ordinary spin chain with site $\mathbb C^r$ and $h_{\rm c}$ is a word density on $Y_{\rm c}$. Suppose the scaled energy $D_n$ of $h$ satisfies (H) and (G).

**Output PR137.12.** The scaled energy $D_{{\rm c},n}$ of $h_{\rm c}$ alone, with its own unit ground subtraction, satisfies (H) and (G) with the same constants. So all outputs of [PR137.4](survival.md#5-every-charge-survives-with-a-local-preparation), [PR137.8](component.md#9-preparation-and-the-hidden-part) and [PR137.9](component.md#10-unitary-charged-operations-on-the-reachable-space) hold for the fusion factor alone. In particular, for each $k$ the $k$th eigenvalue of every nonunit puncture of $D_{{\rm c},n}$ is bounded uniformly at late sizes.

**⟨1⟩1.** $K_{z,n}=(\mathbb C^r)^{\otimes n}\otimes K_{{\rm c},z,n}$ and $D_n=D_{{\rm s},n}\otimes1+1\otimes D_{{\rm c},n}$ with $D_{{\rm s},n}\ge0$ of bottom zero and $D_{{\rm c},n}$ of bottom zero on the unit puncture.

**Proof.** The multiplicity space of the site factors out of every Hom space, and half-braidings act trivially on it. So shifts and words act as stated in every puncture. The unit ground energy of the sum is the sum of the two ground energies.

**⟨1⟩QED.** The output follows.

**Proof.** Let $\Omega_{\rm s}$ be a ground vector of $D_{{\rm s},n}$. On $\Omega_{\rm s}\otimes K_{{\rm c},n}$ the operator $D_n$ is $1\otimes D_{{\rm c},n}$, and $\Omega_n$ is a multiple of $\Omega_{\rm s}\otimes\Omega_{{\rm c},n}$ by (G). Restriction of (G) and nonnegativity to this invariant subspace gives (G) for $D_{{\rm c},n}$. Its heat trace is at most that of $D_n$, which gives (H). Apply the cited outputs to the site $Y_{\rm c}$ and density $h_{\rm c}$.

So if the whole chain satisfies (H) and (G), its fusion factor cannot be a gapped chain whose charged eigenvalues of some fixed rank escape. A critical spin factor next to a fusion factor with low-energy charged dynamics of its own remains allowed. So under (H) a test of the joint gap already excludes such an escaping factor in an exact split. For an approximate splitting the two tests are not compared here.

**Scope.** PR137.12 treats exact tensor splittings of site and interaction, and what is unitarily equivalent to one by local conjugations preserving the hypotheses. It says nothing about approximate splittings. For those PR137.4 still applies to the full interaction and gives survival of all charges, without saying which term causes it. PR137.11 does not dispute (R5.1)–(R5.2), which concern the total energy.
