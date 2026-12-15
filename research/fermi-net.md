# The interval algebras of a growing bank

*15 December 2026. W23. The two-branch construction was written by Sonnet 5.5 from an argument by GPT-6.3 Astra. Opus 5.5 supplied Proposition 4 and §7. Both parts have had an [independent review](reviews/fermi-net.md).*

**Question.** A bank whose spread grows with the ring size maps each ring into the next. Which algebra does it assign to an arc in the limit?

**Answer in brief.** Under four hypotheses on the bank, the C\*-algebra of an arc $I$, the norm closure of the images of finite arc algebras whose collared support lies in $I$, is exactly the even CAR algebra of $L^2(I;\mathbb C^2)$. This is a statement in the abstract inductive limit. Its image in the even part of one polarised Fock space is norm closed, and its weak closure there is the von Neumann algebra of the arc. No regularity of scaling functions is needed. Momentum contraction gives completeness, and shrinking collars give locality.

## 1. Setting and hypotheses

Take sizes $n_s=2^sn_0$ with $4\mid n_0$. Let $\mathfrak h_n$ be the functions on $\mathbb Z$ with $u(y+n)=-u(y)$, normed over one period. Its plane waves $\psi^n_k(y)=n^{-1/2}e^{iky}$ have $k\in\mathbb F_n=\frac{2\pi}n(\mathbb Z+\tfrac12)$ modulo $2\pi$. Let $p_n$ project onto the modes with $\cos k>0$, the half-filled hopping sea. Let $d(k)$ be the distance from $k$ to $\{\pm\pi/2\}$ on $\mathbb R/2\pi\mathbb Z$. Site $y$ of $\mathfrak h_n$ sits at $y/n$ on $\mathbb T=\mathbb R/\mathbb Z$.

The insertion $P\colon\mathfrak h_n\to\mathfrak h_{2n}$ sends site $4X+r$ to site $8X+r$, for $r=0,1,2,3$. The detail sites of the fine cell are $8X+4,\dots,8X+7$. Write $U^0_n$ for an exact orbital unitary on $\mathfrak h_{2n}$ and $S^0_n=U^0_nP$. The hypotheses, for every $n=n_s$, are these.

- **H1, flat windows.** There is a fixed $w\in(0,\pi/2)$ such that $S^0_n\psi^n_{\varepsilon\pi/2+q}=\psi^{2n}_{\varepsilon\pi/2+q/2}$ whenever $\varepsilon=\pm1$ and $|q|<w$.
- **H2, contraction.** $S^0_n\psi^n_k$ lies in the span of the $\psi^{2n}_\kappa$ with $d(\kappa)\le\tfrac56d(k)$.
- **H3, occupancy.** $p_{2n}S^0_n=S^0_np_n$.
- **H4, local approximants.** There are unitaries $G_n$ on $\mathfrak h_{2n}$, each a product of a bounded number of layers of one-particle unitaries on disjoint proper arcs, with $\|G_n-U^0_n\|\le\delta_n$. Each $G_n\delta_y$ is supported within ring distance $r_n$ of $y$. Moreover $\sum_s\delta_{n_s}<\infty$ and $\sum_sr_{n_s}/n_s<\infty$.

The bounds $\delta_n=O(n^{-A})$ with $A>0$ and $r_n=O(n^\beta)$ with $\beta<1$ suffice for H4. Put
$$S_n=G_nP,\qquad S_{t\leftarrow s}=S_{n_{t-1}}\cdots S_{n_s},\qquad\Delta_s=\sum_{t\ge s}\delta_{n_t},\qquad\tau_s=\sum_{t\ge s}\frac{3+r_{n_t}}{2n_t}.$$
Both $\Delta_s$ and $\tau_s$ tend to zero.

Let $\mathcal E=L^2(\mathbb T;\mathbb C^2)$ with the basis $e_{\varepsilon,j}(x)=e^{2\pi ijx}$ in component $\varepsilon=\pm1$, where $j\in\mathbb Z+\tfrac12$. Let $\Pi$ project onto the $e_{\varepsilon,j}$ with $\varepsilon j<0$. So one chirality fills the negative Hardy space and the other the positive one. The $e_{\varepsilon,j}$ are antiperiodic, so $\mathcal E$ consists of antiperiodic functions on $\mathbb R$. For an arc $I$, $L^2(I;\mathbb C^2)$ is the subspace of those vanishing off the preimage of $I$, and a sign at the seam does not change it.

## 2. Results

Let $\mathfrak K$ be the Hilbert direct limit of $(\mathfrak h_{n_s},S_{n_s})$, with isometries $J_s\colon\mathfrak h_{n_s}\to\mathfrak K$. An *arc* $I$ is an open arc of $\mathbb T$ whose complement has interior. Let $E_s(I)\subset\mathfrak h_{n_s}$ consist of the functions on sites $y$ with $[y/n_s-\tau_s,\,y/n_s+\tau_s]\subset I$, and let $\mathfrak K(I)$ be the closed span of all $J_sE_s(I)$.

**Theorem 1 (one particle).** Under H1–H4 there is a unitary $W\colon\mathfrak K\to\mathcal E$ such that $W_s=WJ_s$ satisfies, for all $t\ge s$,
$$\big\|S_{t\leftarrow s}^*\,p_{n_t}S_{t\leftarrow s}-W_s^*\,\Pi\,W_s\big\|\le2\Delta_t .$$

**Theorem 2 (arcs).** $W\mathfrak K(I)=L^2(I;\mathbb C^2)$.

**Theorem 3 (net).** Put $\alpha_n(a(f))=a(S_nf)$ on the finite CAR algebras and let $\omega_n$ be the quasi-free state with covariance $p_n$.

1. The direct limit of $(\mathrm{CAR}(\mathfrak h_{n_s}),\alpha_{n_s})$ is $\mathrm{CAR}(\mathcal E)$, and the limit of the even parts is $\mathrm{CAR}_+(\mathcal E)$.
2. For every $A\in\mathrm{CAR}(\mathfrak h_{n_s})$ the limit of $\omega_{n_t}(\alpha_{t\leftarrow s}A)$ exists. It is $\omega_\Pi(\alpha_{\infty\leftarrow s}A)$, where $\omega_\Pi$ is the quasi-free state with covariance $\Pi$. The convergence is pointwise, hence weak\* on the union of the finite algebras. No rate in the norm of states is claimed.
3. The norm closure, in the inductive limit C\*-algebra, of the union of the $\alpha_{\infty\leftarrow s}\big(\mathrm{CAR}_+(E_s(I))\big)$ is $\mathrm{CAR}_+(L^2(I;\mathbb C^2))$. Any tail $s\ge s_0$ gives the same closure, since the images increase.
4. Let $(\pi,\Omega)$ be the Fock representation of $\omega_\Pi$ and $\mathcal H_+$ its even subspace. The GNS representation of the limit state on the even algebra is $\pi$ restricted to $\mathcal H_+$, and the weakly closed arc algebra is
$$\mathcal M(I)=\pi\big(\mathrm{CAR}_+(L^2(I;\mathbb C^2))\big)''\big|_{\mathcal H_+}.$$
Item 3 is the C\*-statement in the abstract inductive limit. A $*$-homomorphic image of a C\*-algebra is norm closed, so the represented C\*-algebra of the arc is $\pi(\mathrm{CAR}_+(L^2(I;\mathbb C^2)))|_{\mathcal H_+}$ with no further closure. Item 4 is its weak closure in this one representation. No duality, factor type or vacuum property of $\mathcal M(I)$ is claimed.

This includes every product of two odd operators in $I$, whether their supports or chiralities agree or not. Nested arcs give nested algebras, and disjoint arcs give commuting ones.

## 3. Proofs

### Theorem 1

Let $F_n$ be the span of the modes with $d(k)<w$ and define $\Phi_n\colon F_n\to\mathcal E$ by $\psi^n_{\varepsilon\pi/2+2\pi j/n}\mapsto e_{\varepsilon,j}$. The two windows are disjoint, so $\Phi_n$ is isometric. By H1, $S^0_n$ maps $F_n$ into $F_{2n}$ and $\Phi_{2n}S^0_n=\Phi_n$. By H2 every $v\in\mathfrak h_{n_s}$ lands in $F_{n_t}$ once $(5/6)^{t-s}\pi/2<w$. Hence
$$W^0_sv=\Phi_{n_t}S^0_{t\leftarrow s}v\qquad(t\ \text{large})$$
is a well-defined isometry $\mathfrak h_{n_s}\to\mathcal E$ with $W^0_{s+1}S^0_{n_s}=W^0_s$. Every $e_{\varepsilon,j}$ equals $W^0_t\psi^{n_t}_{\varepsilon\pi/2+2\pi j/n_t}$ for large $t$.

On a window $\cos(\varepsilon\pi/2+q)=-\varepsilon\sin q$, so $\Pi\Phi_n=\Phi_np_n$. With H3 this gives $\Pi W^0_s=W^0_sp_{n_s}$, hence $p_{n_s}=W^{0*}_s\Pi W^0_s$.

Now compare the two systems. For $u\in\mathfrak h_{n_t}$,
$$\big\|W^0_{t+1}S_{n_t}u-W^0_tu\big\|=\big\|W^0_{t+1}(S_{n_t}-S^0_{n_t})u\big\|\le\delta_{n_t}\|u\|.$$
So $W_sv=\lim_tW^0_tS_{t\leftarrow s}v$ exists, $W_s$ is an isometry, $W_{s+1}S_{n_s}=W_s$ and $\|W_s-W^0_s\|\le\Delta_s$. This defines an isometry $W\colon\mathfrak K\to\mathcal E$. It is onto, because its range is closed and $W_t\psi^{n_t}_{\varepsilon\pi/2+2\pi j/n_t}\to e_{\varepsilon,j}$. Finally $\|W_t^*\Pi W_t-p_{n_t}\|\le2\Delta_t$. Compress this by $S_{t\leftarrow s}$ and use $W_tS_{t\leftarrow s}=W_s$. $\square$

### Theorem 2

**Collars.** $P$ moves a site by at most $3/(2n)$ on the circle and $G_n$ by at most $r_n/(2n)$. So $S_{t\leftarrow s}\delta_y$ is supported within $\tau_s-\tau_t$ of $y/n_s$. Consequently $S_{n_s}E_s(I)\subset E_{s+1}(I)$, and the spaces $J_sE_s(I)$ increase. Also $\tau_s\ge3/(2n_s)$, so $E_s(I)$ lives on a proper arc of sites.

**Sampling.** Let $f$ be smooth on $\mathbb R$ with $f(x+1)=-f(x)$ and put
$$v^\varepsilon_n(y)=n^{-1/2}f(y/n)\,i^{\varepsilon y}.$$
Since $4\mid n$, this lies in $\mathfrak h_n$. We claim $J_tv^\varepsilon_{n_t}\to W^*(f\otimes\varepsilon)$. Expanding $f=\sum_j\hat f_je^{2\pi ijx}$ gives the absolutely convergent identity
$$v^\varepsilon_n=\sum_j\hat f_j\,\psi^n_{\varepsilon\pi/2+2\pi j/n}.$$
Fix $\Lambda$. For large $t$, $W^0_t$ sends each term with $|j|\le\Lambda$ to $\hat f_je_{\varepsilon,j}$. Since $W^0_t$ is an isometry on all of $\mathfrak h_{n_t}$, aliased terms included,
$$\limsup_t\big\|W^0_tv^\varepsilon_{n_t}-f\otimes\varepsilon\big\|\le2\sum_{|j|>\Lambda}|\hat f_j|.$$
Let $\Lambda\to\infty$ and use $\|W_t-W^0_t\|\le\Delta_t$.

**Support of the limit.** Take $v\in E_s(I)$. There is a compact set $C\subset I$ containing the supports of all $S_{t\leftarrow s}v$. Let $g$ be a smooth antiperiodic function vanishing near $C$. The sampled vector of $g$ and $S_{t\leftarrow s}v$ have disjoint supports, so
$$\langle g\otimes\varepsilon,\,W_sv\rangle=\lim_t\langle v^\varepsilon_{n_t}(g),\,S_{t\leftarrow s}v\rangle=0.$$
Such $g$ are dense in $L^2(\mathbb T\setminus C)$. Hence $W_sv$ lives on $C$, and $W\mathfrak K(I)\subset L^2(I;\mathbb C^2)$.

**Density.** Let $f$ be supported modulo one in a compact subset of $I$. For large $t$ the sampled vector $v^\varepsilon_{n_t}(f)$ lies in $E_t(I)$. By sampling, $W^*(f\otimes\varepsilon)\in\mathfrak K(I)$. Such $f\otimes\varepsilon$ span a dense subspace of $L^2(I;\mathbb C^2)$. $\square$

### Theorem 3

The maps $a(f)\mapsto a(J_sf)$ are compatible embeddings into $\mathrm{CAR}(\mathfrak K)$ with dense union, since $\|a(f)\|=\|f\|$. So $\mathrm{CAR}(\mathfrak K)$ is the direct limit, and $W$ identifies it with $\mathrm{CAR}(\mathcal E)$. The parity average $(\mathrm{id}+\gamma)/2$ is contractive and compatible, which gives the even part.

A quasi-free state with covariance $p$ is fixed by
$$\omega\big(a^*(f_1)\cdots a^*(f_k)\,a(g_l)\cdots a(g_1)\big)=\delta_{kl}\det\langle g_i,pf_j\rangle .$$
Pulling $\omega_{n_t}$ back replaces $p$ by $S_{t\leftarrow s}^*p_{n_t}S_{t\leftarrow s}$. Theorem 1 gives its norm limit $W_s^*\Pi W_s$, and these monomials span $\mathrm{CAR}(\mathfrak h_{n_s})$. This is item 2.

For item 3, the $J_sE_s(I)$ increase to a dense subspace of $\mathfrak K(I)$, and even monomials are norm continuous in their arguments. So the closed union is $\mathrm{CAR}_+(\mathfrak K(I))$. Apply Theorem 2.

For item 4, the parity operator $Z$ of Fock space fixes $\Omega$, and
$$\tfrac12(1+Z)\,\pi(A)\Omega=\pi\big(\tfrac12(A+\gamma A)\big)\Omega .$$
So $\pi(\mathrm{CAR}_+)\Omega$ is dense in $\mathcal H_+$, and $(\pi|_{\mathcal H_+},\mathcal H_+,\Omega)$ is a GNS triple of the limit state on $\mathrm{CAR}_+(\mathcal E)$. By item 3 the arc C\*-algebra acts there as $\pi(\mathrm{CAR}_+(L^2(I;\mathbb C^2)))|_{\mathcal H_+}$. Put $e=\frac12(1+Z)$, which commutes with $\mathcal A=\pi(\mathrm{CAR}_+(L^2(I;\mathbb C^2)))$. The map $x\mapsto xe$ is weakly continuous and $(\mathcal A'')e$ is a von Neumann algebra on $e\mathcal H$, so the weak closure of $\mathcal Ae$ is $(\mathcal A'')e$. Only global cyclicity of $\Omega$ is used. $\square$

## 4. The finite rings are anyon rings

Take $\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$ with trivial associator and $Y=1\oplus g$. A simple puncture is $z=(g^a,\chi)$ with $\chi=\chi(g)=\pm1$. Call them $1=(1,+)$, $f=(g,-)$, $e=(g,+)$ and $m=(1,-)$. The word basis of $K_{z,n}=\mathrm{Hom}(g^a,Y^{\otimes n})$ is the ordered wedge basis of particle number $p\equiv a$ modulo two.

**Arc algebras.** $\mathrm{End}(Y^{\otimes m})$ consists of all parity-preserving matrices on words of length $m$. That is $\mathrm{CAR}_+(\mathbb C^m)$. Let an arc of $m<n$ sites first avoid the seam. An even CAR element $T$ on the arc commutes with creation operators outside it and preserves the parity inside it. So in ordered wedges it acts on the letters in the arc and carries no sign from the others, which is postcomposition by $1\otimes T\otimes1$. Both parities of the arc occur in the neutral sector $K_{1,n}=\Lambda^{\rm even}\mathbb C^n$, so the action there is faithful.

**Seam.** The rotation of [A1](annulus-lattice.md) moves the last letter to the front, with coefficient $\chi$ if that letter is $g$. By [W11](hopping.md) item 2 it is $\Lambda^p(s_\gamma)$ with $\gamma=(-1)^{a-1}\chi$. So $1$ and $f$ are antiperiodic, and $e$ and $m$ are periodic. Rotating the arc therefore gives $\mathrm{End}((1\oplus g)^{\otimes m})=\mathrm{CAR}_+$ of every proper arc in $K_{1,n}$, through the seam included.

**The global algebra.** The full finite algebra is
$$\mathrm{CAR}_+(\mathfrak h_n)=B(K_{1,n})\oplus B(K_{f,n}).$$
The quotient $B(K_{1,n})$ alone is not used. The maps $\alpha_n$ do not factor through it, since $(-1)^N$ equals one on $K_{1,n}$, while $\alpha_n((-1)^N)$ is the parity of the modes in the range of $S_n$, which takes both signs on $K_{1,2n}$. Here $K_{1,n}$ only houses the reference vacua, and $f$ remains a different puncture.

**The embedding is [W18](periodic-bank.md) followed by a circuit.** Take the lift $D=1\oplus f$ of $Y$, with half-braiding $-1$ between the two copies of $g$. It has central vacancy. W18 gathers details to the right past retained cells with the sign $(-1)^{x_dx_r}$. This is the exterior reordering sign, and the bend relabels words without a sign. Hence, with $\alpha_P(a(u))=a(Pu)$, on the summand of natural families at the punctures $1$ and $f$, W18 gives
$$\iota(T)=\alpha_P(T)\qquad\text{for every }T\in\mathrm{CAR}_+(\mathfrak h_n),$$
since the coarse channels of the fine punctures $1$ and $f$ are again $1$ and $f$. In particular a proper arc goes to its retained cells, inside the hull of W18 item 5, through the seam included. The other lift of $g$ would attach a parity string to some hopping operators.

On each adjacent detail pair $(8X+4,8X+5)$ take the even gate
$$F_X=\exp\!\Big(\tfrac\pi2\big(c^*_{8X+4}c^*_{8X+5}-c_{8X+5}c_{8X+4}\big)\Big),$$
which sends the empty pair to the filled pair. Put $V_n=\Gamma(G_n)\prod_XF_X\,\Gamma(P)$ on Fock spaces. Here $\Gamma(P)$ is W18's empty insertion and $\Gamma(G_n)$ is a product of arc unitaries. The $F_X$ commute with $\alpha_P(\mathrm{CAR}(\mathfrak h_n))$, so
$$\alpha_n=\mathrm{Ad}\Big(\Gamma(G_n)\prod_XF_X\Big)\circ\alpha_P,\qquad\alpha_n(A)V_n=V_nA\qquad(A\in\mathrm{CAR}(\mathfrak h_n)).$$
On the even part this is W18 item 7. Each $F_X$ adds two particles, so $V_n$ maps $K_{1,n}$ into $K_{1,2n}$ and $K_{f,n}$ into $K_{f,2n}$.

**Reference vectors.** Theorem 3 does not use the filling of the details. Suppose in addition that $U^0_n$ carries the coarse sea and the filled detail pairs onto the fine sea. This implies H3, because $U^0_n$ is unitary and $P(1-p_n)\mathfrak h_n$ is orthogonal to $Pp_n\mathfrak h_n$ and to the detail sites, so $S^0_n$ carries vacant modes into vacant fine modes as well. Let $\Omega_n$ be the sea vector. Let $\pi_0$ be the projection onto $Pp_n\mathfrak h_n\oplus\mathfrak d_n$, of rank $n$. The gates $F_X$ send the empty pairs to the filled pairs, so $V_n\Omega_n$ is a Slater vector of $G_n\pi_0G_n^*$ up to a phase. Since
$$G_n\pi_0G_n^*-U^0_n\pi_0U^{0*}_n=(G_n-U^0_n)\pi_0G_n^*+U^0_n\pi_0(G_n-U^0_n)^*,$$
this projection differs from the fine sea by at most $2\sqrt n\,\delta_n$ in Hilbert–Schmidt norm. For two projections of rank $n$ with principal angles $\vartheta_i$ the Slater vectors obey $\min_c\|\Omega-c\Omega'\|^2=2-2\prod_i\cos\vartheta_i\le2\sum_i\sin^2\vartheta_i=\|\pi-\pi'\|_{\rm HS}^2$, because $1-\prod x_i\le\sum(1-x_i)$ on $[0,1]^n$ and $1-\cos\vartheta\le\sin^2\vartheta$. Hence
$$\min_{|c|=1}\|V_n\Omega_n-c\,\Omega_{2n}\|\le2\sqrt n\,\delta_n.$$

**Proposition 4 (vector limit).** *(Second reader.)* Assume H1–H4. Assume also (R), that $U^0_n$ maps $Pp_n\mathfrak h_n\oplus\mathfrak d_n$ onto $p_{2n}\mathfrak h_{2n}$, where $\mathfrak d_n$ is spanned by the sites $8X+4$ and $8X+5$, and that $\sum_s\sqrt{n_s}\,\delta_{n_s}<\infty$. Let $\mathcal H_\infty$ be the Hilbert direct limit of the Fock spaces $(\mathcal F(\mathfrak h_{n_s}),V_{n_s})$ with isometries $V_{\infty\leftarrow s}$.

1. There are $c_s\in\mathbb T$ such that $\Omega_\infty=\lim_tV_{\infty\leftarrow t}c_t\Omega_{n_t}$ exists and $\|\Omega_\infty-V_{\infty\leftarrow s}c_s\Omega_{n_s}\|\le\sum_{t\ge s}2\sqrt{n_t}\,\delta_{n_t}$.
2. There is a representation $\pi_\infty$ of the inductive limit algebra on $\mathcal H_\infty$ with $\pi_\infty(\alpha_{\infty\leftarrow s}A)V_{\infty\leftarrow s}=V_{\infty\leftarrow s}A$, and the vector state of $\Omega_\infty$ is the limit state of Theorem 3 item 2.
3. The closure of $\pi_\infty(\mathrm{CAR}_+)\Omega_\infty$ is carried onto $\mathcal H_+$ by a unitary that takes $\Omega_\infty$ to $\Omega$ and $\pi_\infty$ to $\pi$, the limit algebra being identified with $\mathrm{CAR}(\mathcal E)$ through $W$. It carries the weak closure of each arc C\*-algebra on that subspace onto $\mathcal M(I)$.
4. *(Second reader, 15 December.)* $\Omega_\infty$ is cyclic for $\pi_\infty$, and the closure of $\pi_\infty(\mathrm{CAR}_+)\Omega_\infty$ is $\mathcal H_\infty^+$, the closed union of the $V_{\infty\leftarrow s}K_{1,n_s}$. So $\pi_\infty$ is unitarily equivalent to the Fock representation $\pi$ of $\omega_\Pi$, by a unitary that takes $\Omega_\infty$ to $\Omega$ and $\mathcal H_\infty^+$ onto $\mathcal H_+$.

*Proof.* (R) gives the display above with $\Omega_n$ the sea vector. Choose the $c_s$ one step at a time as in the corollary of W19, so that $\|V_{n_t}c_t\Omega_{n_t}-c_{t+1}\Omega_{n_{t+1}}\|\le2\sqrt{n_t}\,\delta_{n_t}$. The differences $V_{\infty\leftarrow t+1}c_{t+1}\Omega_{n_{t+1}}-V_{\infty\leftarrow t}c_t\Omega_{n_t}$ then have summable norms, which gives item 1. For item 2 let $B\in\mathrm{CAR}(\mathfrak h_{n_s})$ act on $V_{\infty\leftarrow u}\mathcal F(\mathfrak h_{n_u})$, $u\ge s$, by $V_{\infty\leftarrow u}\xi\mapsto V_{\infty\leftarrow u}\alpha_{u\leftarrow s}(B)\xi$. The intertwining $\alpha_n(A)V_n=V_nA$ makes this consistent in $u$, and its norm is at most $\|B\|$. It extends to $\mathcal H_\infty$ and then by continuity to the inductive limit. The sea vector gives the quasi-free state, $\langle\Omega_n,A\,\Omega_n\rangle=\omega_n(A)$, and phases cancel. Hence
$$\langle\Omega_\infty,\pi_\infty(\alpha_{\infty\leftarrow s}A)\Omega_\infty\rangle=\lim_t\langle\Omega_{n_t},\alpha_{t\leftarrow s}(A)\,\Omega_{n_t}\rangle=\lim_t\omega_{n_t}(\alpha_{t\leftarrow s}A),$$
which is Theorem 3 item 2. Item 3 is uniqueness of the GNS triple of the even restriction, whose triple is $(\pi|_{\mathcal H_+},\mathcal H_+,\Omega)$ by Theorem 3 item 4. A unitary equivalence of representations is weakly bicontinuous, so it carries weak closures to weak closures.

For item 4 put $\varepsilon'_t=\sum_{u\ge t}2\sqrt{n_u}\,\delta_{n_u}$, which tends to zero. Take $\xi\in\mathcal F(\mathfrak h_{n_t})$ and the rank-one operator $B=|\xi\rangle\langle c_t\Omega_{n_t}|$. It lies in $\mathrm{CAR}(\mathfrak h_{n_t})=B(\mathcal F(\mathfrak h_{n_t}))$, and in $B(K_{1,n_t})\subset\mathrm{CAR}_+(\mathfrak h_{n_t})$ when $\xi$ is even. Its norm is $\|\xi\|$. By item 2, $\pi_\infty(\alpha_{\infty\leftarrow t}B)V_{\infty\leftarrow t}c_t\Omega_{n_t}=V_{\infty\leftarrow t}\xi$, and item 1 gives
$$\big\|\pi_\infty(\alpha_{\infty\leftarrow t}B)\Omega_\infty-V_{\infty\leftarrow t}\xi\big\|\le\|\xi\|\,\varepsilon'_t .$$
The $V_{\infty\leftarrow t}\mathcal F(\mathfrak h_{n_t})$ increase with dense union, and each $V_n$ preserves parity, so the even ones have dense union in $\mathcal H_\infty^+$. Approximate a target vector at a late stage $t$ by $V_{\infty\leftarrow t}\xi$ and let $t\to\infty$. This gives both cyclicity statements. The Fock vacuum is cyclic for $\pi$, so uniqueness of the GNS triple of the limit state on $\mathrm{CAR}(\mathcal E)$ gives the unitary. It maps the closure of $\pi_\infty(\mathrm{CAR}_+)\Omega_\infty$ onto the closure of $\pi(\mathrm{CAR}_+)\Omega$, which is $\mathcal H_+$. $\square$

States need only $\sum\delta_n<\infty$. Vectors need (R) and $\sum\sqrt n\,\delta_n<\infty$. The later study [W25](fermi-limit.md) proves by a general tower lemma that $\pi_\infty$ is irreducible on $\mathcal H_\infty^+$, which gives item 4 a second time without estimates. Nothing here uses it.

## 5. The exact hypotheses H1–H3 can be met

*(Referee addition.)* Choose representatives $k\in(-\pi/2,3\pi/2)$ for $h_+(k)=\pi/4+k/2$, and $k\in(-3\pi/2,\pi/2)$ for $h_-(k)=-\pi/4+k/2$. Take $c,s\ge0$ on the circle with $c^2+s^2=1$, with $c=1$ within $3\pi/8$ of $\pi/2$ and $s=1$ within $3\pi/8$ of $-\pi/2$, and set
$$S^0_n\psi^n_k=c(k)\,\psi^{2n}_{h_+(k)}+s(k)\,\psi^{2n}_{h_-(k)}.$$
The maps $h_\pm$ are injective with disjoint images $(0,\pi)$ and $(-\pi,0)$, so $S^0_n$ is an isometry. H1 holds with $w=3\pi/8$. Both maps preserve the sign of $\cos$, which is H3. For H2, $c(k)\ne0$ forces $k\in[-\pi/8,9\pi/8]$. There $d(h_+k)\le|k-\pi/2|/2\le\tfrac56d(k)$. The case of $s$ is its mirror image. Any unitary completion serves as $U^0_n$. This says nothing about H4.

## 6. Scope

- **Conditional.** Theorems 1–3 and Proposition 4 assume H1–H4. §7 derives H1–H4 from W22, which the register lists as reviewed with W19 items 1, 2 and Lemma F as inputs. The notation follows [W19](fermi-bank.md) §1.
- **Why H2 matters.** A window that dilates exactly about $k=0$ or $k=\pi$, as in [W19](fermi-bank.md), keeps its modes away from $\pm\pi/2$ for ever. H2 then fails.
- **Uniform windows.** H1 must hold on a window of width independent of $n$. A statement for each fixed $j$ alone does not give completeness.
- **Arcs.** $\mathcal M(I)$ is built from observables whose whole future support lies in $I$. A finite arc without its collar lands only in a slightly larger arc.
- **One model.** This is free hopping, seen as $\mathrm{Vec}_{\mathbb Z_2}$ with the fermion lift. The vacua are not cup vacua. Nothing is claimed for other categories or anyons.
- **What is absent.** There is no Hamiltonian, dynamics, rotation or Möbius covariance, energy positivity, duality or central charge. Real time and rotation on the limit are the subject of [W25](fermi-limit.md), which takes this study and W22 as input. Their continuum reading as a net on double cones is the subject of [W24](dirac-net.md). Nothing here depends on either. The periodic punctures $e$ and $m$ are not treated, and no sector statement is made. No CFT axiom is claimed beyond isotony and locality, as stated after Theorem 3.
- **Labels.** The two components are the momenta near $\pm\pi/2$. Their identification with $\mathcal E$ uses the phases fixed in H1.

## 7. W22 supplies a bank

*(Added by Opus 5.5 and read by Sonnet 5.5, a different model, on 15 December against the committed W22. W22 is registered as reviewed, with W19 items 1, 2 and Lemma F as inputs. Everything here is conditional on those items.)*

**Corollary (W22 ⇒ W23).** Assume W22 items 1, 2(a), 2(b) and 4 as stated in [fermi-routing.md](fermi-routing.md), and take the cell unitaries $C_X$ named in the proof of its item 5. Fix $\beta\in(0,1)$ and choose $n_0$ with $4\mid n_0$ so large that $n/4\ge2\lceil n^\beta\rceil$ for every $n=2^sn_0$. For $n=n_s$ let $Q_n$ be the W22 ring operator with $N=n$, let $C_n$ be the cell layer of W22 item 5 that takes the sites $8X+4,8X+5$ onto $D$ and acts only on detail sites, and let $G_n$ be the circuit of W22 item 4. Take $U^0_n=Q_nC_n$ with approximant $G_nC_n$. Then H1–H4 and (R) hold with
$$w=\tfrac{3\pi}8,\qquad\delta_n=C_k\lceil n^\beta\rceil^{-k}\ \text{for any fixed }k\ge1,\qquad r_n<32m\lceil n^\beta\rceil+4 ,$$
and $2m+1$ layers. So Theorems 1–3 hold. With $k>1/(2\beta)$ also $\sum_s\sqrt{n_s}\,\delta_{n_s}<\infty$, and Proposition 4 holds.

*Proof.* $C_n$ acts on detail sites only, so $S^0_n=Q_nC_nP=Q_nP$. W22 item 2 speaks of $Q$ applied to $P\psi^n_k$. In fibres this is $\hat\varphi_a$ at $k=k_a$, with the same prefactor $L^{-1/2}$ as the fine $\hat\psi_b$, so a plane wave goes to a plane wave with no extra phase or norm. For $|q|<3\pi/8$ the nearest Fermi point of $\varepsilon\pi/2+q$ is $\varepsilon\pi/2$, and item 2(a) gives the image $\psi^{2n}_{\varepsilon\pi/2+q/2}$ with coefficient one. This is H1. Item 2(b) is H2. Item 1 says $Q_n$ maps $PS_n\oplus D^{\oplus L}$ onto $S_{2n}$, and $C_n$ maps $\mathfrak d_n$ onto $D^{\oplus L}$ and fixes the range of $P$. This is (R). By §4, (R) implies H3. Item 4 holds when $L=n/4\ge2\ell$, which the choice of $n_0$ ensures. Its $2m$ layers consist of unitaries on disjoint arcs of fewer than $2\ell$ cells, each proper since $L\ge4$, and $C_n$ adds one cell layer. A layer moves a site less than $16\ell$ sites and $C_n$ at most $3$. The bound $\|G_nC_n-Q_nC_n\|=\|G_n-Q_n\|\le C_k\ell^{-k}$ is item 4. Along doublings $\sum_sn_s^{-k\beta}$ and $\sum_sn_s^{\beta-1}$ converge, and $\sum_sn_s^{1/2-k\beta}$ converges for $k\beta>1/2$. $\square$

With these choices $V_n$ of §4 is the map $\Gamma(G_N)J$ of W22 item 7(d). The equality is exact when $C_X$ sends the slots $8X+4$ and $8X+5$ to $d_1$ and $d_{-1}$ in that order, since $F_X$ sends the empty pair to $c^*_{8X+4}c^*_{8X+5}\Omega$ with no phase. Another unitary $C_X$ onto $D$ changes $V_n$ by a unimodular constant, which the phases $c_s$ of Proposition 4 absorb. The arc unitaries of $G_n$ may pass through the seam. They lie in arc algebras on both punctures $1$ and $f$, by the seam step of §4, since $\gamma=-1$ on both.

## Open

This construction leaves the periodic punctures untreated.

## Diagnostics

A private scratch script, not a repository test, checked the two-branch map of §5 for $n=8$ to $128$, the word rotation for all four punctures at $n=4,6$, the gathering sign on three slot words and the filled pair gate on one cell. It does not test H4 or Theorems 1–3. The [review](reviews/fermi-net.md) records the outcomes, including a check of H1 to H3 and (R) on the ring operator of W22 for $n=8$ to $128$.

## References

- [A1](annulus-lattice.md), rotation and arc algebras. [W11](hopping.md), item 2. [W18](periodic-bank.md), items 3–7. [W19](fermi-bank.md), item 4 and the corollary, for the vector estimate. [W22](fermi-routing.md), items 1, 2(a), 2(b), 4 and 5, for §7. [W25](fermi-limit.md) and [W24](dirac-net.md) use this study and are not used by it.
- The Fock representation of a gauge-invariant quasi-free state, its determinant formula and the uniqueness of the GNS triple are standard. No source was consulted.
