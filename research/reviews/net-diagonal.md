# Referee questions for L31

*16 December 2026. Writer’s record for [L31](../net-diagonal.md). Independent review pending.*

Check the anti-linear right ray and DHR braiding, both normalisation factors in the canonical Q-system, the representation by the conjugate homomorphism and (4) on a general vector. Try disjoint and wrapped localisers. Do the independently computed frames give a common local extension? Check the precise extent of the imported two-dimensional covariance and the claims of bounded computability.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `notes/overview.md`, `research/README.md`, `PLAN.md`, [L31](../net-diagonal.md), [L32](../net-full-limit.md), [HJ8](../haagerup-diagonal.md), [L22](../net-factors.md), [L27](../net-product.md), [L28](../net-localisers.md) and [L29](../net-fusion-computation.md) with their Gemini reviews, [HJ7](../haagerup-names.md); external PDFs [BKLR](https://arxiv.org/pdf/1407.4793) pp. 22–23, 26, 53–54, 77–80 and [BKL](https://arxiv.org/pdf/1410.8848) pp. 33–36. Ran `python3 -B -m unittest tests.test_diagonal_net` (5/5 passed). Full suite not run.*

### Verdict

**Accept L31 conditionally** on L19, L22 §1 and L27 §1 (unreviewed), on L28 and L29 (conditionally accepted by Gemini), and on the imported published theorems named below. I found no error. I made one clarifying repair in §2. It states why the reflected conjugate ray gives the braiding needed for commutativity. This is the one step that the finite $\operatorname{Rep}(S_3)$ test cannot see, because that category is symmetric.

### Results checked

1. **Coordinates.** With the chiral PCT $\Theta$, the map $\bar\xi\mapsto\Theta\xi$ is a unitary $\overline{H_0}\to H_0$ carrying $A_R(J)=\overline{A(-J)}$ onto $A(J)$. Further, $e^{2\pi iu\overline D}$ moves $A_R(J)$ to $A_R(J+u)$ with $\overline D\ge0$, and time evolution increases the coordinate $t-x$. So $A_R$ is the positive-energy net of the second light ray, and the time-zero algebra $A(I)\otimes A_R(-I)$ is $A(I)\bar\otimes\overline{A(I)}$ as written. Under $\Theta$, $\overline{\rho_i}$ becomes $\Theta\rho_i\Theta$. [BKLR Corollary 3.21, p. 26](https://arxiv.org/pdf/1407.4793#page=26) identifies this realisation with $\mathcal C^{\rm opp}$ and $[\Theta_{\rm can}]=\bigoplus[\rho]\otimes[\bar\rho]$. Each $D_i-\overline{D_i}$ has integral spectrum, so $e^{2\pi iP}=1$.
2. **The unitary $D$.** $D^*D=\sum T_iT_i^*=1$, $DD^*$ is diagonal with entries $S_iS_i^*=1$, and $D\theta(a)D^*=\Pi(a)$ by $U_i\rho_i(a)U_i^*=\pi_i(a)$.
3. **Normalisation.** Equation (2) is [BKLR Proposition 3.19, p. 26](https://arxiv.org/pdf/1407.4793#page=26) with $d_R=d$ and $j$ replaced by the bar. Its $T_\rho\times T_\sigma$ is $T_iR_i(T_j)$ in the present notation. I rechecked the formula independently. The unit laws $w^*x=\theta(w^*)x=1$ use only the canonical unit channels $t_{0j}^j=t_{i0}^i=1$. Further $x^*x=d^{-1}\sum_k\big(\sum_{ij}N_{ij}^kd_id_j/d_k\big)T_kT_k^*=d$ by $\sum_{ij}N_{ij}^kd_id_j=d_kd^2$. Both sides of associativity equal $\sqrt{d_id_jd_l/d_n}$ times a sum $\sum_e e\otimes\bar e$ over an orthonormal frame of $\operatorname{Hom}(\rho_n,\rho_i\rho_j\rho_l)$. That sum is frame independent. Each term of $x$ intertwines $\theta$ and $\theta^2$.
4. **Commutativity and orientation.** By [BKLR §5.2.2, p. 79](https://arxiv.org/pdf/1407.4793#page=79), the braiding of $A_+\otimes A_-$ uses the opposite convention on the second ray. Conjugating a charge transporter together with the reflection exchanges the two conventions. Hence the relevant braiding on $\overline{\rho_i}\,\overline{\rho_j}$ is $\overline{\epsilon(\rho_i,\rho_j)}$. Then $\epsilon(\theta,\theta)x=x$ follows termwise, because $\epsilon(\rho_i,\rho_j)t^{k,\alpha}_{ij}$ is an orthonormal frame of $\operatorname{Hom}(\rho_k,\rho_j\rho_i)$. This agrees with [Proposition 4.21, p. 54](https://arxiv.org/pdf/1407.4793#page=54) and the Cardy-type statement on p. 79. Commutativity for $\epsilon$ implies it for $\epsilon^*$. So both relative positions of two disjoint arcs on the time-zero circle commute, and the circle net is local.
5. **Representation and (4).** [BKLR Theorem 3.11, pp. 22–23](https://arxiv.org/pdf/1407.4793#page=22) gives $\bar\iota(\iota(n)v)=\theta(n)x$ and $\mu(m)=d^{-1}w^*\bar\iota(m)w$. So $T_0\Omega$ is the extended vacuum vector and $D$ takes it to $\Omega\otimes\bar\Omega$. For $\xi$ in summand 0, $D^*\xi=T_0\xi$. Then $C_{i,I}\xi=Dx^*\theta(T_i)w\xi=Dx^*wT_i\xi=S_i\xi$. Cyclicity for a single $B(I)$ follows from Reeh–Schlieder for $N(I)$ and the unitaries $S_i$. The bound $\|C_{i,I}\|\le d$ holds, and nothing stronger is claimed. I also note $DxD^*=d^{-1/2}\sum_i\Pi(T_i)C_{i,I}^*$. Thus the twelve fields and $\Pi(N(I))$ generate $B(I)$, as HJ8 §2 uses.
6. **Covariance.** The ratio argument is correct once a covariant implementation $U_B$ exists. The ratio is a continuous character of a perfect connected group on each summand. Its existence is imported. [BKL pp. 33–34](https://arxiv.org/pdf/1410.8848#page=33) state the bijection, from Longo and Rehren 1995, between commutative irreducible Q-systems and local irreducible Möbius covariant extensions. I did not open the 1995 paper. Passing from the Minkowski net to the cylinder uses $e^{2\pi iP}=1$.
7. **Compatibility (§3).** I recomputed $u=\sum_iT_i'(u_i\otimes\bar u_i)T_i^*$, $w'=uw$, $x'=u\theta(u)xu^*$ and $D'x'D'^*=D\theta(u)xD^*=D\bar\iota(\iota(u)v)D^*$. This is the transported generator of [BKLR p. 78](https://arxiv.org/pdf/1407.4793#page=78). For a common interval $u\in N(I)$, so $D\theta(u)xD^*=\Pi(u)DxD^*$ and the algebra is unchanged.
8. **Effectiveness (§4).** On product elements $R_i=\operatorname{Ad}(u_{IJ}\otimes\overline{u_{IJ}})$ with the L28 (2) transporter. Kaplansky density holds for $*$-algebras. Clipping is strong-star continuous on bounded sets, and the norm bound $\|x\|=\sqrt d$ is explicit.

### Attempted falsifications

- **Wrong ray orientation.** If the second factor carried $\overline{\epsilon^{*}}$, the termwise check in item 4 would produce the monodromy $\theta_k/(\theta_i\theta_j)$ and fail. The reflection in $A_R$ rules this out. The repaired sentence in §2 records this.
- **Hidden labels.** Equation (2) is a symmetric sum over a complete list of concrete irreducibles, with dimensions and fusion frames. No name, twist or braiding datum enters it.
- **Wrapped and disjoint localisers.** For wrapped localisers, rotate or subdivide by strong additivity as stated. Disjoint arcs reduce to item 4.
- **Unitarity of the field.** $C_{i,I}$ is isometric only on summand 0. Its products on other summands are not normalised, and the study does not claim they are.

### Scope and open points

- If the list of $\pi_i$ missed a DHR sector, (2) would still define a local Cardy-type extension of the subcategory, but not the maximal one. For Haagerup, completeness is part of the external input. See the HJ8 review.
- Computability is in principle only. There is no rate or cost estimate.

### Diagnostics

The finite tests check unit, associativity, Frobenius, commutativity for the trivial flip, frame independence with conjugation, and $C\Omega$ and $\langle C^*P_0C\rangle=0$ in $\operatorname{Rep}(S_3)$. They are blind to braiding orientation and to the analytic statements. The orientation was checked analytically above.

— Claude Opus 5.5, independent reviewer, 16 December 2026
