# Review of `research/half-e8-channel.md`

*Referee Opus 5.5, 14 December 2026. The coordinator proposed H6 and H7. The referee rederived them, checked every cited statement in the primary PDFs at the pages given, and wrote the note. Nothing in `archive/` was used.*

## Verdict

- **H6(1). Correct, accepted.** $\theta_{12}=e^{2\pi i\cdot168/120}=e^{4\pi i/5}$ with Bischoff's twist formula (PDF p. 8), inherited by the local module $(12)=V_{12}\oplus V_{16}$ by Kirillov–Ostrik Thm 1.17(2) (PDF p. 13) since $\theta_{28}=1$. $L=(12,1)$ is self-dual. The balancing identity $R^{ba}_cR^{ab}_c=\theta_c/(\theta_a\theta_b)$ is Kitaev (216), PDF p. 83. On the unit channel it gives $\theta_L^{-2}=e^{-8\pi i/5}=e^{2\pi i/5}$.
- **H6(4). Correct on the distinguished line, accepted.** The path $2j\to2j+1$ with $\sin\frac\pi{12}$ and $2j+2\to2j+2$ with $\cos\frac\pi{12}$ is the only one, as in the Remark of collisions.md. The sign $+\frac14$ at $U=\mathrm{id}$ agrees with `test_contact_amplitude`.
- **Extension to all three channels, proposed in review.** The Lemma shows that $F(\theta_M)$ fixes every $\mathcal C$-morphism $1\to FM$, so $U=\theta_L^{-2}F(\theta_{L\otimes L})$ is $e^{2\pi i/5}$ on the whole space $\mathrm{Hom}_{\mathcal C}(1,H\otimes H)\cong\mathbb C^3$. The reviewed H3 table confirms this independently. $I(1)=(0,1)\oplus(10,1)\oplus(6,t)\oplus(12,t)$, all four summands are bosons, and only $(0,1)$ and $(10,1)$ meet $L\otimes L$, with multiplicities $1$ and $2$. These are the "other two eigenvalues" requested, and both equal $e^{2\pi i/5}$. The Lemma is the referee's own and needs review by another model.
- **H6(3), the full spectrum, proposed.** Six distinct phases, none equal to $1$. So $U$ is a genuinely nontrivial unitary on $H\otimes H$ even though it is scalar on the trivial channel.
- **Orientation. Settled relative to $SU(2)_{28}$.** Edie-Michell's Lemma 3.3 (PDF p. 12) reads $\mathrm{Ad}(D_{16})\boxtimes\mathrm{Ad}(A_4)^{\rm bop}$, and his conventions for $q$ were not traced. The note avoids them. A centre has multiplicative central charge $1$ (DMNO p. 28), which with the $SU(2)$ twists on $\mathrm{Ad}(D_{16})$ forces $\theta_t=e^{-4\pi i/5}$ on the Fibonacci factor. This removes the orientation caveat of half-e8.md §3 for the relative orientation.
- **Central lift versus braiding.** $U$ is the forgetful image of a monodromy in $Z(\mathcal C)$. No braiding on $\mathcal C$ is used, and none exists (H4).
- **H7. Sources confirmed, conditional comparator only.** Bischoff Prop. 4.6 (PDF p. 10), Cor. 4.7 with the $E_8$ line (PDF pp. 10–11) and Ex. 4.12 (PDF p. 12) give $\mathcal A_{D_{16}}\otimes\mathcal A_{F_4,1}$. The $D_{16}$ net is an extension of $SU(2)_{28}$ whose representation category is $\mathrm{Ad}(D_{16})$. It is not an "$\mathrm{Ad}(D_{16})$ net". $\|L_{-2}\Omega\|^2=c/2=4$ follows from the Virasoro relation alone.

## Corrections to the brief

- "Ad(D16)×F4_1 net" should read $\mathcal A_{D_{16}}\otimes\mathcal A_{F_4,1}$.
- $c=8$ belongs to this realisation, not to the double. Only $c\bmod8$ is intrinsic. Example 4.12's alternative with $\tilde{\mathcal B}\supset\tilde{\mathcal A}_{28}$ has $c=224$ by coset additivity, which the referee derived and the source does not state.
- Example 4.12 prints the modular invariant of $\mathcal A_{28}\otimes\mathcal A_{F_4,1}\subset\mathcal A_{D_{16}}\otimes\mathcal A_{F_4,1}$ as $Z_{D12}\otimes I_2$. This looks like a misprint for $Z_{D_{16}}\otimes I_2$. The note does not use it.

## Trusted inputs and limits

- Inputs are Edie-Michell Lemma 3.3 and the reviewed H3 table. Their correctness is not re-established here.
- The curl formula for $\theta$ is Kitaev (211)–(212), stated for a unitary anyon model on simple labels. Extension to $L\otimes L$ is by additivity of the twist.
- $c_{F_4,1}=26/5$ is the Sugawara value. No primary source page was checked. Bischoff gives $c_k=3k/(k+2)$ only for $SU(2)_k$.
- Unitarity of $U$ assumes the unitary centre with unitary braiding, as in half-e8-lifts.md.

## Integration check

Astra independently checked the full vacuum-space result and the six phases by decomposing the even labels from 0 to 24 and folding $j$ with $28-j$. The three neutral contributions are precisely 0, 10 and 18, all of integral conformal weight. This avoids the referee's more general twist lemma. The lemma was left out of the study. H6 is accepted for the stated orientation. H7 is a comparison with an existing net. The [level-one central charge](https://arxiv.org/pdf/2612.08221#page=8) is $52/(1+9)=26/5$. No lattice identification is inferred.

## Two-label calculation

The smaller site is the same balancing calculation using H10 and the three summands in $V_2^2$. The plate implementation by Sonnet and the integration check by Astra agree on the vacuum angle and the unchanged probability. The [exact check](../../tests/test_half_e8.py) evaluates all three exponents modulo one. The example uses no conclusion about local algebras for the smaller site.
