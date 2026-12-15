# What does a non-central flux puncture of the exterior-site ring converge to?

*15 December 2026. W61. Opus 5.5, reviewed with repairs by GPT-6.3 Astra. [Review file](reviews/equivariant-flux.md).*

**Question.** [W59](equivariant-charges.md) treated the central punctures $(z^a,\rho)$ of $Z(\operatorname{Rep}G)$ on the [W50](symmetry-hopping.md) ring. Put an arbitrary simple object $(g,\pi)$ of the centre at the [A1](annulus-lattice.md) puncture instead, with $g\in G$ and $\pi$ an irreducible of the centraliser $C=C_G(g)$. What seam does the puncture see? Is A1's positivity hypothesis true with the common vacuum subtraction? What are the eigenmodes, the scaled energies and the labelled heat characters, and in what sense do they converge? Which punctures become indistinguishable?

**Answer in brief.** On the fibre over $g$ the A1 rotation is postcomposition on $\operatorname{Hom}_C(\pi,\mathcal F_n)$ with the second quantisation of a one-body shift carrying no group element on interior links and the seam matrix $S=(-1)^{a+1}V(g)$ on the link from the last site to the first, where $\pi(z)=(-1)^a$. The positive $U$ moves the last cell to the front and applies $g$ to it. Then $U^n=\pi(g)=\theta_{(g,\pi)}$. The A2 Hamiltonian is the free hopping Hamiltonian $H_{S,n}$ with that seam. Its eigenmodes are an NS sea shifted on each eigenline of $S$ by $\alpha_j\in(-\tfrac12,\tfrac12]$, with $e^{2\pi i\alpha_j}=(-1)^a\times$ eigenvalue of $V(g)$. The ground energy of each flavour is $-2\cos(2\pi\alpha_j/n)\csc(\pi/n)$. Hence $H_{S,n}\ge E_n$ for every puncture, so A1's hypothesis holds with $c_z=0$. The scaled cost of the shifted sea is $\alpha_j^2$ per complex flavour, both chiralities together. With the centraliser projection the heat operators with a rotation converge in trace norm after a mode-label identification. At matching finite and continuum angles the absolute error is $O_\beta(n^{-2})$. The limiting spins lie in $s_{(g,\pi)}+\mathbb Z$, and the filled seas carry a lattice momentum that drops out for rotation counts in $4h\mathbb Z$. At three sample points the 22 punctures gave 13 numerically distinct traces for $D_8$ and 10 for $Q_8$. Some coincident pairs are proved inequivalent as sectors by W59.4. For twisted punctures neither the limiting representation nor its DHR status is established.

## 1. Setting

Keep the W50 setup with $G$ finite, $V$ faithful irreducible unitary of dimension $d$, $z\in Z(G)$ an involution with $z|_V=-1$, $h=\operatorname{ord}\det V$, $Y=\Lambda^*V$, $n\in4h\mathbb Z$. Use the ordered identification $Y^{\otimes n}=\mathcal F_n=\Lambda^*(\mathbb C^n\otimes V)$, the bond $B$ and $E_n=-2d\csc(\pi/n)$, $K=\frac n{4\pi}(H-E_n)$ as in W59 §1.

**Puncture.** Fix $g$, $C=C_G(g)$ and an irreducible $\pi$ of $C$ on $W$. Since $z\in C$ is central, $\pi(z)=(-1)^a$, and $g$ is central in $C$, so $\pi(g)$ is a scalar. Let $a_{(g,\pi)}=\operatorname{Ind}_C^GW=\bigoplus_{k\in g^G}a_k$, with $a_g=W$ and $x\,a_k=a_{xkx^{-1}}$. The half-braiding is
$$e_B(v\otimes b)=k\,b\otimes v\qquad(v\in a_k).$$
It is natural in $B$, multiplicative and $G$-equivariant because $x(kb)\otimes xv=(xkx^{-1})(xb)\otimes xv$. This is the convention for the label $(g,\pi)$ used throughout. The opposite convention $k^{-1}$ relabels the puncture $(g^{-1},\pi)$ and inverts the twist. The centraliser representation still matters for the character.

**Fibre.** Frobenius reciprocity, $f\mapsto f|_{a_g}$, is a bijection $K_{(g,\pi),n}=\operatorname{Hom}_G(a,\mathcal F_n)\to\operatorname{Hom}_C(\pi,\mathcal F_n)$. The A1 form $\operatorname{Tr}_a(f^*f')$ becomes $|g^G|\operatorname{Tr}_W(\phi^*\phi')$, since $G$ permutes the fibres unitarily. On $\operatorname{Hom}_C(\pi,\mathcal F_n)$ only degrees $p\equiv a$ mod 2 occur, because $z\in C$ acts by $(-1)^p$ on $\mathcal F_n$ and by $(-1)^a$ on $W$.

## 2. Results

**W61.1 (seam).** On $\operatorname{Hom}_C(\pi,\mathcal F_n)$ the operator $L_Y$ is postcomposition with "move the first cell to the end and apply $g^{-1}$ to it". The positive rotation $U=L_Y^{-1}$ is postcomposition with "move the last cell to the front and apply $g$", and equals
$$U=\Gamma(u_S),\qquad u_S(e_j\otimes v)=e_{j+1}\otimes v\ (j<n-1),\quad u_S(e_{n-1}\otimes v)=e_0\otimes Sv,\qquad S=(-1)^{a+1}V(g).$$
Moreover $U^n=\pi(g)=\theta_{(g,\pi)}$. The A2 Hamiltonian from the W50 bond is postcomposition with $H_{S,n}=d\Gamma\big(-(u_S+u_S^*)\big)$. The A2 arc algebras are $\Gamma(u_S)^j\big(\operatorname{End}_G(Y^{\otimes m})\otimes1\big)\Gamma(u_S)^{-j}$.

*Proof.* Use W59's standard duals $R_Y=\sum_m\bar e_m\otimes e_m$ and $\mathrm{ev}=R_Y^*$, and write $f(v)=\sum_le_l\otimes w_l(v)$ for $v\in a_k$. In A1's formula $(1\otimes R_Y)v=\sum_mv\otimes\bar e_m\otimes e_m$. The half-braiding gives $\sum_mk\bar e_m\otimes v\otimes e_m$. Invariance of $\mathrm{ev}$ gives $\mathrm{ev}(k\bar e_m\otimes e_l)=\mathrm{ev}(\bar e_m\otimes k^{-1}e_l)$. Summing over $m$,
$$L_Yf(v)=\sum_lw_l(v)\otimes k^{-1}e_l .$$
On $a_g$ this is the first claim, and inverting gives the claim for $U$. The operator commutes with $C$ because $C$ commutes with $g$ and with cyclic shifts, so it preserves $\operatorname{Hom}_C(\pi,\mathcal F_n)$.

*Exterior form.* Let $T_S$ be the tensor rotation moving the last cell, of degree $r$, to the front and applying $\Lambda^r(S)$. $\Gamma(u_S)$ maps an ordered wedge to the same wedge with the last $r$ factors moved through $S$ to site $0$. They must then be reordered past the other $p-r$ factors, so $\Gamma(u_S)=(-1)^{r(p-r)}T_S$. Since $(-1)^{r(p-r)}=(-1)^{r(p+1)}$ and $p\equiv a$ on the fibre, $T_{V(g)}=\Lambda^r\big((-1)^{a+1}\big)\Gamma(u_{V(g)})=\Gamma(u_S)$. For $S=-1$ this is W59.1.

*Full turn.* $u_S^n=1_{\mathbb C^n}\otimes S$, so $U^n=\Gamma(1\otimes S)=\Lambda^p(S)=(-1)^{(a+1)p}\Lambda^p(V(g))$. This equals $g$ acting on $\mathcal F_n$ because $p\equiv a$. Postcomposition by $g$ on a $C$-map from $\pi$ is precomposition by $\pi(g)$, a scalar. A1 gives $U^n=\theta$, so $\theta_{(g,\pi)}=\pi(g)$ in A1's conventions.

*Hamiltonian.* $B$ is even and quadratic, $B=d\Gamma(b)$ with $b=-(|1\rangle\langle0|+|0\rangle\langle1|)\otimes1_V$. So $U^jB_1U^{-j}=d\Gamma(u_S^jbu_S^{-j})$, and $\sum_ju_S^j(|1\rangle\langle0|\otimes1)u_S^{-j}=u_S\sum_jP_j=u_S$ with $P_j$ the projection onto site $j$. The arc algebras follow from A2 item 1. $\square$

The seam matrix is $V(g)$ up to the scalar $(-1)^{a+1}$. No group element sits on interior links.

**W61.2 (modes, common subtraction, positivity).** Diagonalise $S$ with eigenvalues $-e^{2\pi i\alpha_j}$, $\alpha_j\in(-\frac12,\frac12]$, $j=1,\dots,d$. Equivalently $e^{2\pi i\alpha_j}=(-1)^a\nu_j$ for the eigenvalues $\nu_j$ of $V(g)$. Use $e_k(y)=n^{-1/2}e^{-iky}$, so $u_S$ has eigenvalue $e^{ik}$. This $k$ is the negative of the positive-exponent Fourier coordinate in W42. The modes are $e_k\otimes f_j$ with
$$k\in\tfrac{2\pi}n\big(\mathbb Z+\tfrac12+\alpha_j\big),\qquad\varepsilon(k)=-2\cos k .$$
Write $k=\pm\frac\pi2+\frac{2\pi t}n$ with $t\in\mathbb Z+\frac12+\alpha_j$, assigning $k\in[0,\pi)$ to $+$ and $k\in[-\pi,0)$ to $-$.

1. The **shifted sea** $\Omega_{S,n}$ fills, in each flavour, the $n/2$ modes obtained from the NS sea $|k|<\pi/2$ by $k\mapsto k+2\pi\alpha_j/n$. It is a ground state of $H_{S,n}$ on $\mathcal F_n$, unique unless some $\alpha_j=\frac12$, and
$$\min\operatorname{spec}H_{S,n}=\sum_jE(\alpha_j),\qquad E(\alpha)=-2\cos\!\big(\tfrac{2\pi\alpha}n\big)\csc\tfrac\pi n .$$
2. For every puncture, $H_{(g,\pi),n}\ge\sum_jE(\alpha_j)\ge E_n=E_{{\rm vac},n}$. A1's hypothesis $D_{z,N}\ge-c_z$ holds with $c_z=0$, with the one subtraction $E_n$ for all charges and twists. Explicitly
$$K_{(g,\pi),n}\ \ge\ \sum_jc_n(\alpha_j),\qquad c_n(\alpha)=\frac n\pi\,\frac{\sin^2(\pi\alpha/n)}{\sin(\pi/n)}\ \in\Big[\tfrac4{\pi^2}\alpha^2,\ \tfrac\pi2\alpha^2\Big],\qquad c_n(\alpha)\to\alpha^2 .$$
3. Relative to the shifted sea, exciting a mode with offset $t$ costs $2\sin(2\pi|t|/n)$, scaled $\varepsilon_n(t)=\frac n{2\pi}\sin\frac{2\pi|t|}n\in[\frac2\pi|t|,|t|]$. Particles near $+\frac\pi2$ have $t>0$ and holes there have $t<0$, and the roles reverse at $-\frac\pi2$. If $\alpha_j=\frac12$ there are two zero modes at $\pm\frac\pi2$, with $t=0$. The shifted sea fills the one at $+\frac\pi2$.
4. $C$ fixes the shifted sea. The lowest scaled level of $\operatorname{Hom}_C(\pi,\mathcal F_n)$ converges to $\Delta_{(g,\pi)}=\sum_j\alpha_j^2+\min\{\sum|t|\}$, the minimum taken over finite excitation patterns whose $C$-span contains $\pi$.

*Proof.* $u_S^n=1\otimes S$, so on the $\alpha_j$-eigenline $e^{ikn}=-e^{2\pi i\alpha_j}$, which gives the modes. Since $n\in4\mathbb Z$ the NS momenta in $(-\frac\pi2,\frac\pi2)$ are $\frac{2\pi}n(m+\frac12)$ for $-\frac n4\le m<\frac n4$. After the shift they lie in $[-\frac\pi2+\frac{2\pi}n(\frac12+\alpha),\ \frac\pi2-\frac{2\pi}n(\frac12-\alpha)]$. The neighbouring modes lie outside $[-\frac\pi2,\frac\pi2]$, or on its boundary when $\alpha=\frac12$. So every strictly negative mode is filled and no positive one is. The geometric sum of $e^{ik}$ over $n/2$ consecutive modes is $e^{2\pi i\alpha/n}/\sin(\pi/n)$, which gives $E(\alpha)$. Then $E(\alpha)-E(0)=2(1-\cos\frac{2\pi\alpha}n)/\sin\frac\pi n\ge0$, and the bounds on $c_n$ follow from $\frac2\pi x\le\sin x\le x$ on $[0,\frac\pi2]$. Postcomposition restricts to a subspace of $\mathcal F_n$, as in W59.2, so the minimum there is at least the global one. Item 3 is $|{-2\cos(\pm\frac\pi2+\frac{2\pi t}n)}|=2|\sin\frac{2\pi t}n|$.

For item 4, $c\in C$ commutes with $S$. In a joint eigenbasis with eigenvalues $\mu_j(c)$ of $V(c)$, $c$ multiplies $\Omega_{S,n}$ by $\prod_j\mu_j^{n/2}=\det V(c)^{n/2}=1$, since $h\mid n/2$. Every $\pi$ occurs among finite excitations. The restriction of $V$ to $C$ is faithful, so its tensor powers contain every simple by the coefficient argument of W59 §1. One can realise each power with distinct positive-energy particle indices, using the direct sum of the $S$-eigenspaces at each chosen index. Low configurations involve only $|t|\le\frac\pi2(\Delta+1)$, as in W59.2. $\square$

Each flavour contributes $\alpha_j^2/2$ to each chirality. For $\alpha_j=\pm\frac14$ this is $\frac1{32}$ per chirality and flavour. For $\alpha_j=\frac12$ it is $\frac18$, the Ramond value of one complex fermion.

**W61.3 (labelled heat characters, spin).** Let $\chi_\pi$ be the character of $\pi$, and for $c\in C$ let $(\alpha_j,\mu_j(c))$ be joint eigenvalues of $(S,V(c))$. Then for $l\in\mathbb Z$, $\beta>0$,
$$Z_n(\beta,l):=\operatorname{Tr}_{\operatorname{Hom}_C(\pi,\mathcal F_n)}e^{-\beta K}U^l=\frac1{|C|}\sum_{c\in C}\overline{\chi_\pi(c)}\;e^{\frac{\beta n}{4\pi}E_n}\det\!\Big(1+V(c)\,e^{-\frac{\beta n}{4\pi}h_S}u_S^{\,l}\Big),$$
with $h_S=-(u_S+u_S^*)$. Let $n\to\infty$ along $n\in4h\mathbb Z$ with $l_n\in4h\mathbb Z$ and $2\pi l_n/n\to\varphi$. Put $q_R=e^{-\beta+i\varphi}$ and $q_L=e^{-\beta-i\varphi}$, taking powers by the displayed exponents. The subscripts refer to the positive and negative rotation exponents here. In the convention of W25 the right-moving branch has negative rotation exponent. In these products $\mathbb N=\{0,1,\dots\}$. Then $Z_n\to Z_{(g,\pi)}$, where
$$Z_{(g,\pi)}=\frac1{|C|}\sum_{c\in C}\overline{\chi_\pi(c)}\prod_{j=1}^d(q_Rq_L)^{\alpha_j^2/2}\!\!\prod_{r\in\frac12+\alpha_j+\mathbb N}\!\!(1+\mu_jq_R^{\,r})(1+\mu_j^{-1}q_L^{\,r})\!\!\prod_{r\in\frac12-\alpha_j+\mathbb N}\!\!(1+\mu_j^{-1}q_R^{\,r})(1+\mu_jq_L^{\,r}).$$
The spin $h-\bar h$ of every state lies in $s+\mathbb Z$, with $e^{2\pi is}=\pi(g)$. At finite $n$ the eigenvalue of $U$ on an excitation of the shifted sea is
$$e^{i\pi\sum_j\alpha_j}\; i^{\,N_+-N_-}\;e^{2\pi i\,s_{\rm exc}/n}.$$
Here $N_\pm$ is the net particle number added at $\pm\frac\pi2$, and $s_{\rm exc}$ is the signed sum of offsets, which becomes $h-\bar h$ in the limit. The first factor is an overall translation of the filled seas. Its $n$th power is $\big((-1)^{ad}\det V(g)\big)^{n/2}=1$, so $U^n=e^{2\pi is_{\rm exc}}=\pi(g)$.

*Proof.* Decompose $\mathcal F_n=\bigoplus_\sigma\operatorname{Hom}_C(\sigma,\mathcal F_n)\otimes\sigma$. The operator $e^{-\beta K}U^l$ commutes with $C$ and acts on the first factor. Orthogonality of characters gives the projection formula. The trace does not depend on the A1 normalisation $|g^G|$. Then $\operatorname{Tr}\Lambda(A)=\det(1+A)$, with $V(c)$, $u_S$ and $h_S$ commuting. In the joint eigenbasis the determinant is $\prod_{\rm modes}(1+\mu e^{ilk}e^{-\beta n\varepsilon(k)/4\pi})$. Factor $x(1+x^{-1})$ out of every mode of the shifted sea. The prefactor is
$$\det V(c)^{n/2}\,e^{il\pi\sum\alpha_j}\,e^{-\beta\sum_jc_n(\alpha_j)},$$
because the NS momenta sum to $0$ and the shift adds $\pi\alpha_j$ per flavour. The determinant factor is $1$. Also $e^{2\pi i\sum\alpha_j}=\det(-S)=(-1)^{ad}\det V(g)$, whose $l/2$-th power is $1$ for $l\in4h\mathbb Z$. The remaining factors are $(1+\mu^{\pm1}e^{\pm il\pi/2}e^{\pm i\,2\pi lt/n}e^{-\beta\varepsilon_n(t)})$ with the particle and hole assignments of W61.2.3, and $e^{\pm il\pi/2}=1$. Each converges to the stated factor. Keep the finitely many zero-mode factors separately, since some may vanish. For the other factors the deviations from one are bounded by $e^{-(2\beta/\pi)|t|}$, summable uniformly in $n$. Expanding the products or telescoping proves convergence, and $C$ is finite. The spin statement is the eigenvalue computation for $\Gamma(u_S)$ on wedges of eigenvectors, together with $4\mid n$ and $h\mid\frac n2$. Combined with $U^n=\pi(g)$ from W61.1, it gives $e^{2\pi is_{\rm exc}}=\pi(g)$ on the whole puncture space. $\square$

Without the size restrictions the sea and its centraliser character require a fresh choice. No assertion about those sizes is used here.

**W61.4 (trace-norm convergence on a mode-labelled space).** Let $\mathcal H_S$ be the Fock space over the limiting modes $(\pm,t,w)$, with $t$ in the sets of W61.3 and $w$ in the eigenspaces $W_\alpha$ of $S$. The vacuum is the limiting shifted sea, $C$ acts by $W_\alpha$ on particle indices and its dual on hole indices, $K_\infty=\sum\alpha_j^2+\sum|t|$ is the number operator weighted by $|t|$, and $P_\infty$ is the signed offset sum. Send each mode of $u_S$ to its label and the shifted sea to the vacuum. This defines a $C$-equivariant isometry $J_n\colon\mathcal F_n\to\mathcal H_S$ that maps occupation bases to occupation bases. Along $l_n$ as in W61.3,
$$\big\|J_ne^{-\beta K_n}U^{l_n}J_n^*-e^{-\beta K_\infty}e^{i\varphi P_\infty}\big\|_1\to0,$$
also after restricting to $\operatorname{Hom}_C(\pi,\cdot)$.

*Proof.* Both operators are diagonal in the same basis, and $J_n$ is defined basis-free on eigenspaces. Their eigenvalues converge pointwise by W61.2–3. Each configuration is dominated by $\prod e^{-(2\beta/\pi)|t|}$, which is summable, and configurations outside the range of $J_n$ have weight that tends to $0$. The $C$-projections commute with everything. $\square$

For a rate compare at the same angle $\varphi_n=2\pi l_n/n$. The energy errors on finite modes are bounded by $C n^{-2}(1+\sum |t|^3)$, by the Taylor remainder for the sea cost and sine. The mean-value bound for the exponential supplies the additional summable factor $\beta\exp[-(2\beta/\pi)\sum|t|]$. Omitted labels contain a mode with $|t|\ge n/4$, so half the heat bounds their contribution by an exponential in $-n$, times a convergent product. The common-angle trace-norm error is $O_\beta(n^{-2})$. At a prescribed angle $\varphi$ there is an additional $O_\beta(|\varphi_n-\varphi|)$ by the summable first moment of $|P_\infty|$. This is an absolute estimate.

The map $J_n$ is a spectral identification only. It is not built from the W50 vector step and is not known to transport arc algebras. For central flux it does not replace W59.3.

## 3. The examples $D_8$ and $Q_8$

Take $d=2$, $z=-1$, with $V$ as in W50. For $D_8$ the flux $r$ (rotation by a quarter turn) has $C=\langle r\rangle$, $\nu=\pm i$ and $\alpha=\pm\frac14$. The flux $s$ (reflection) has $C=\{1,s,z,sz\}$, $\nu=\pm1$ and $\alpha=\{0,\frac12\}$, one NS and one Ramond flavour. For $Q_8$ each of the fluxes $i$, $j$ and $k$ has $\nu=\pm i$. In both groups the central fluxes $1$ and $z$ give $\alpha=0$ or $\frac12$ according to $a$, the four cases of W59.1. Lowest levels $(h,\bar h)$ with multiplicity, from the finite-mode expansion of $Z_{(g,\pi)}$:

| puncture | $\theta$ | $\alpha$ | lowest $(h,\bar h)$ |
|---|---|---|---|
| $(r,\ \pi(r)=1)$ | $1$ | $\pm\frac14$ | $(\frac1{16},\frac1{16})$ |
| $(r,\ \pi(r)=\pm i)$ | $\pm i$ | $\pm\frac14$ | $(\frac5{16},\frac1{16})\times2$ or mirror |
| $(r,\ \pi(r)=-1)$ | $-1$ | $\pm\frac14$ | $(\frac1{16},\frac9{16}),(\frac9{16},\frac1{16})$ |
| $D_8$ with $(s,\ \pi(s)=1)$ | $1$ | $0,\frac12$ | $(\frac18,\frac18)\times2$ |
| $D_8$ with $(s,\ \pi(s)=-1)$ | $-1$ | $0,\frac12$ | $(\frac18,\frac58)\times4,(\frac58,\frac18)\times4$ |
| $(1,V)$, Ramond | $1$ | $\frac12,\frac12$ | $(\frac14,\frac14)\times4$ |
| $(z,V)$, W59 charge | $-1$ | $0,0$ | $(\frac12,0)\times2,(0,\frac12)\times2$ |

The $(r,\cdot)$ rows hold for $Q_8$ with $r$ replaced by $i$, $j$ or $k$. Every spin satisfies $h-\bar h\in s_\theta+\mathbb Z$.

**Reflection check.** The relevant sign in the two reflection rows is $\pi(s)$. For a fixed parity $a$, one flavour is periodic and carries $s$-sign $(-1)^{a+1}$, the other is antiperiodic with sign $(-1)^a$. Thus on the required parity the $s$-sign is precisely the parity of the number of antiperiodic flips. The two periodic zero modes give two ways to arrange either residual parity at zero cost. For $\pi(s)=-1$ one antiperiodic flip is required, with particle and hole choices in each chirality. This also shows that changing $\pi(z)$ at fixed $\pi(s)$ preserves the entire limiting labelled character. In either case the nonzero frequencies are one antiperiodic and one periodic tower, and the zero-mode multiplicity corrects the remaining parity.

**Character diagnostics.** The sampled counts are in §7. Equality of character values at finitely many points is insufficient to identify the functions.

**As sectors.** Coincidence of characters does not identify sectors. The central NS pairs, such as $(1,\chi)$ and $(1,\chi')$, have equal labelled characters. W59.4 nevertheless proves them inequivalent representations of the fixed-point net, as different isotypic components. The automorphism-related twisted classes are exchanged by $\operatorname{Ad}\Gamma(1\otimes u)$ with $u\in N_{U(V)}(V(G))$. This preserves the observable algebra but is an automorphism of it, not an intertwiner. Whether such classes are equivalent sectors, and what explains the $D_8$ coincidences within flux $s$, is not decided here. A different $\theta$ is the one invariant checked to separate punctures at every finite $n$, since $U^n=\theta$.

## 4. Scope

- *Proved here.* W61.1–W61.4 under the W50 hypotheses, for every simple object of $Z(\operatorname{Rep}G)$. W59.1–2 are recovered at $g=z^a$, where $S=-1$.
- *Not proved.* No vector step or arc transport is given for twisted punctures, and so there is no operator-algebraic limit of the A2 arc representations. There is no identification of the limit as a representation of the W50 net, no DHR localisation, transport, fusion or braiding, and no claim that these give $g$-twisted sectors of the orbifold. A heuristic says that $g$ acts trivially on invariant observables beyond the seam. It has not been checked.

## 5. Open

- Build an equivariant vector step for the shifted sea and transport the A2 arc algebras, as W59.3 does for $S=-1$. The detail cells must carry $\det$-trivial filled pairs. The shifted sea's lattice momentum $\pi\sum\alpha_j$ must be compatible with the doubling.
- Decide equivalence of the automorphism-related classes as representations of $\mathcal A_G$, and whether the twisted limits are DHR, solitonic or neither.

## 6. References

- [A1, A2](annulus-lattice.md): $L_Y$, $U^N=\theta$, arc algebras, the hypothesis $D_{z,N}\ge-c_z$.
- [W50](symmetry-hopping.md) item 1 and [W59](equivariant-charges.md) §§1–2: the ordered identification, the sign $(-1)^{r(p-r)}$ and the central case.
- Standard facts used without source check: Frobenius reciprocity, $\operatorname{Tr}\Lambda(A)=\det(1+A)$, and the description of simple objects of $Z(\operatorname{Rep}G)$ as pairs (class, irreducible of the centraliser).

## 7. Diagnostics

The [tests](../tests/test_equivariant_flux.py) use $D_8$ and $Q_8$ with $d=2$.

- **Literal A1 seam.** For all 22 punctures of each group at $n=2,3$, A1's $L_Y$ is computed from $R_Y$, $e$ and $\mathrm{ev}$ on $\operatorname{Ind}_C^G\pi$ with the full $G$-equivariant Hom space. On the $g$-fibre it agrees with $\Gamma(u_S)^{-1}$ in the Jordan–Wigner basis, and $L_Y^n=\theta^{-1}$ there. This closes, for these groups, the gap noted in W59's writer's check.
- **Positivity.** At $n=8$ the numerically enumerated sector spectra, from joint mode enumeration with centraliser projection, satisfy $\min K\ge\sum c_n(\alpha_j)\ge0$.
- **Sea cost.** $c_n(\alpha)\to\alpha^2$.
- **Characters.** At $n=2048$ the finite traces agree with $Z_{(g,\pi)}$ to relative error below $2\times10^{-4}$ for $l=0$ and $l=n/8$. The absolute bound is proved in W61.4.
- **Full turn.** The finite identity $\operatorname{Tr}e^{-\beta K}U^n=\theta\operatorname{Tr}e^{-\beta K}$ holds, and $Z(\beta,\varphi+2\pi)=\theta Z(\beta,\varphi)$.
- **Coincidences.** The class counts are 13 and 11 for $D_8$, and 10 and 8 for $Q_8$, each at three sample points to relative precision $10^{-10}$. This sampling is evidence for equality, not a proof. The lowest-level table comes from a scratch expansion and is not in the test file.
