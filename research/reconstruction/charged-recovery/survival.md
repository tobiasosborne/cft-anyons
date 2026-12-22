# Do a joint gap and bounded heat make every charge survive?

*22 December 2026. PR137, §§1–6, by Claude Opus 5.6. Review status is in the [guide](README.md#status) · [Vacuum component](component.md) · [Response test](response.md)*

[PR59](../order-quantization.md) derives survival of every puncture from the joint gap, heat growth and the preparation condition (I). Here (I) is removed and only the heat bound (H) and the joint gap (G) of §1 remain. The same estimate gives more than a spectral statement. In every open arc, for every simple central charge, a bounded endpoint acting on the ground vector keeps a fixed amount of norm at bounded scaled energy.

**Mechanism.** An operation that carries charge $p$ and shrinks to a point sends the ground vector to energy zero, whether or not states exist that no local operation can prepare. The joint gap then says that a nontrivial shrinking charge has no vacuum output. The heat bound (H) is used throughout to pass to these limits. So two small windows share no charged order. By the finite sum rule the two large complementary windows share all of it. A finite inequality shows that the full amount of order cannot be reached if even one charge is missing from the vacuum expectation. Locality removes the heat between the two windows and turns that expectation into a bounded-energy state.

## 1. Setting

Use the data of [PR1 §1](../principle.md#1-the-underlying-data) for a unitary fusion category $\mathcal C$, a generating site $Y\ni1$, one fixed finite-range Hermitian translation-invariant word interaction and an unbounded size schedule. In particular $D_n=n(S_n-e_n1)$ uses one subtraction in all punctures and $\Omega_n$ is a unit ground in the unit copy. Write $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$, so $\sum_pd_p^2=\mathcal D^2$ over simple $p\in\mathcal Z=Z(\mathcal C)$. The hypotheses used are

- **(H)** $D_n\ge0$ on $K_n=\bigoplus_pK_{p,n}$ and $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le Cs^{-p_0}$ for $0<s\le1$,
- **(G$_1$)** $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ on the **unit** copy $K_{1,n}$ for a fixed $g>0$,
- **(G)** the same inequality on the whole joint space $K_n$.

(G) contains (G$_1$) and nonnegativity. Constants are uniform over all sufficiently large allowed $n$. Lengths are angular, on a circle of length one. "Late" means for all sufficiently large allowed $n$. An arc of cells is obtained from an angular arc by rounding its ends.

**Common extraction.** Every sequence of allowed sizes tending to infinity has a subsequence with the following structure. All of it is preserved by further selection.

- (E1) The ordered heat comparison of [L83.3 ⟨1⟩1](../../local-time-limit.md), with $\Omega_n$ first in the unit copy, at every positive time. Write $H=\bigoplus_pH_p$, $D=\bigoplus_pD_p$, $\Omega$, and $f_{p,l}$, $E_{p,l}$ for ordered eigenvectors and energies. Zero spaces are allowed. Energies have finite multiplicity and, on each infinite-dimensional $H_p$, tend to infinity. A vector or operator at size $n$ is compared through the ordered bases.
- (E2) The joint inner net $\mathcal A(I)$ of L83.3 (5) from the word algebras $\mathcal A_n(I)$ acting on all punctures, with the propagation inclusion L83.3 (6).
- (E3) Under (G$_1$), the spatial motion $V(x)=\bigoplus_pV_p(x)$ of [A58.2](../../spatial-lift.md#2-a-lift-to-the-real-line), divided by the character of $\Omega$ common to all punctures. It commutes with $D$, fixes $\Omega$ and moves $\mathcal A(I)$ to $\mathcal A(I+x)$. It is implemented on physical inputs, with adjoints, by lattice shifts of $j_n(x)$ cells with $j_n(x)/n\to x$, multiplied by scalars common to all punctures.

(E1) needs only (H). (E2) uses in addition the fixed range, the $O(n)$ norm per scaled term and bounded overlap. (E3) needs only (E1), the shifts of [A1–A2](../../annulus-lattice.md#2-results) and the invariant ground line, which (G$_1$) supplies. **No preparation test enters.** V4 of PR2 quotes the same extraction under (V), and this study does not use its separation statement.

**Chart convention.** Shifted columns are always read in one lifted chart. Let $U_{p,n}$ be the lattice shift by one cell and $U_{1,n}\Omega_n=\lambda_n\Omega_n$. For a lift $j$ the normalised shift is $\lambda_n^{-j}U_{p,n}^{\,j}$ in every puncture, so the shifted column of a coupon is $\lambda_n^{-j}U_{p,n}^{\,j}B_p(u)\Omega_n$ and its conjugate column uses the same scalar. For the lifts $j=j_n(x)$ selected in (E3) its limit is $V_p(x)$. A full turn may multiply a charged column by a power of its twist, so two supports that enter one exchange are kept in the same lift. If the cut used at a given arc differs from the one in the ordered comparison, coupons and their conjugates are first carried to the common cut by the exact recuts of A1 and A54.2 ⟨1⟩4, and limits are taken afterwards. No convergence of recutting unitaries is used.

For $u:Fp\,X\to X$ on a word $X$ of consecutive cells, $B_p(u):K_{1,n}\to K_{p,n}$ is the endpoint of [A54.2](../../arc-fields.md#2-a-local-coupon-and-its-conjugate) and $u^\sharp$ its conjugate coupon. For $p=1$, $B_1(u)$ is the word action of $u$ and $u^\sharp=u^*$. Let $\omega_p$ be the scalar twist of $p$.

## 2. What a charge concentrated at a point does to the vacuum

**Inputs.** (H), (G$_1$) and a common extraction. A simple $p$, a point $o$ and closed arcs $W_k$ centred at $o$ with radii $r_k\to0$. A constant $c$. For each $k$, along some subsequence of the extraction, coupons $u_{k,n}$ on words of cells inside $W_k$ with $\|u_{k,n}\|\le c$. Assume that the compressions of $B_p(u_{k,n})$ and of $B_{\bar p}(u_{k,n}^\sharp)$ to the comparison spaces converge weakly to $B_k:H_1\to H_p$ and $C_k:H_1\to H_{\bar p}$, and that $B_k\to B$ weakly.

**Output PR137.1.** $D_pB\Omega=0$. Hence $B\Omega\in\mathbb C\Omega$ if $p=1$. Under (G), $B\Omega=0$ if $p\ne1$.

This is the vacuum part of [G2](../puncture.md#2-operators-localised-at-a-point). G2 assumes that the vacuum separates local algebras and concludes $B=0$. Here nothing is claimed about $B$ on other inputs.

**⟨1⟩1.** After a subsequence in $k$, $C_k\to C$ weakly for some bounded $C$.

**Proof.** $\|B_{\bar p}(u^\sharp)\|\le\sqrt{d_p}\,\|u^\sharp\|\le d_p\|u\|$ by A54.2. Bounded sets of operators between separable Hilbert spaces are weakly sequentially compact.

**⟨1⟩2.** Let $\phi\ge0$ be smooth, even, of integral one and supported in $[-\tau,\tau]$, with $\widehat\phi(x)=\int\phi(r)e^{irx}dr$. Put $u_k^\phi=\widehat\phi(D_p)B_k\Omega$ and $w_k^\phi=\widehat\phi(D_{\bar p})C_k\Omega$. There are $\epsilon>0$ and a speed $v<\infty$, independent of $k$ and $\phi$, such that
$$
 \langle u_k^\phi,e^{itD_p}V_p(s)u_k^\phi\rangle
   =\omega_{\bar p}\langle w_k^\phi,e^{-itD_{\bar p}}V_{\bar p}(-s)w_k^\phi\rangle
   \qquad\text{if } v|t|+2v\tau+2r_k<s<\epsilon .                     \tag{1}
$$

> **⟨2⟩1.** At fixed $k,\phi$ put $\bar B_n=\int\phi(r)e^{irD_{p,n}}B_p(u_{k,n})e^{-irD_{1,n}}dr$ and define $\bar C_n$ in the same way from $B_{\bar p}(u_{k,n}^\sharp)$. Then $\bar B_n\Omega_n\to u_k^\phi$ and $\bar C_n\Omega_n\to w_k^\phi$ in the norm of the common output space.
>
> **Proof.** [L60 §3](../../thermal-probes.md) applies to bounded weakly convergent operators between sectors with trace-norm heat convergence. It gives convergence on physical inputs to $\int\phi(r)e^{irD_p}B_ke^{-irD_1}dr$, and $D_1\Omega=0$. If $H_p=0$, the Fourier multiplier in that proof tends to zero in norm because the bottom of $D_{p,n}$ tends to infinity.
>
> **⟨2⟩2.** For every $\delta>0$ there are coupons $x_n$ on the arc of radius $r_k+v\tau+\delta$ about $o$, bounded in $n$, with $\|\bar B_n-B_p(x_n)\|+\|\bar C_n-B_{\bar p}(x_n^\sharp)\|\to0$.
>
> **Proof.** Extend the coupon to the larger arc by A54.2 ⟨1⟩4 and replace the evolution by the one generated by the interactions inside it. The errors vanish by [V3 ⟨1⟩4](../vacuum.md#3-what-to-measure-in-a-fusion-chain), for any speed $v$ strictly above the bound of [L83.2](../../local-time-limit.md). The restricted evolution conjugates the coupon by a word unitary and conjugates its partner accordingly by A54.2 ⟨1⟩QED. The real kernel $\phi$ respects the antilinear map $\sharp$.
>
> **⟨2⟩3.** Let $s,t$ be as in (1). For small $\delta$ there are bounded coupons $x_n'$ on an arc strictly to the right of the support of $x_n$, in one common chart, with
> $$
>  B_p(x_n')\Omega_n\to e^{itD_p}V_p(s)u_k^\phi,\qquad
>  B_{\bar p}(x_n'^\sharp)\Omega_n\to e^{itD_{\bar p}}V_{\bar p}(s)w_k^\phi .
> $$
>
> **Proof.** Shift $x_n$ by $j_n(s)$ cells and evolve it for time $t$ by interactions in an arc larger by $v|t|+\delta$. The two centres are at distance $s+o(1)$, and the radii add to at most $2r_k+2v\tau+v|t|+3\delta$. This is below $s$ for small $\delta$. With $\epsilon<1/4$ and the cut placed at distance at least $1/4$ to the left of $o$, both arcs lie in the chart. A shift inside the chart carries $B_p(x)$ to the endpoint of the shifted coupon, and likewise the conjugate, by A54.2 ⟨1⟩4. By (E3), $D_{1,n}\Omega_n=0$ and the invariant ground line, the shift and the evolution act on the vectors of ⟨2⟩1 as stated. The scalar $\lambda_n^{-j}$ of the chart convention is common to $1$, $p$ and $\bar p$ and cancels between source and target. The lift is the one with $j_n(s)/n\to s\in(0,\epsilon)$. Use ⟨2⟩2 for the errors.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** [A57.1 (1)](../../endpoint-exchange.md#1-the-exchange-on-an-ordered-arc) with the left coupon $x_n$ and the right coupon $x_n'$ gives $B_p(x_n)^*B_p(x_n')=\omega_{\bar p}B_{\bar p}(x_n'^\sharp)^*B_{\bar p}(x_n^\sharp)$. Take the expectation in $\Omega_n$ and pass to the limit in the inner products of the norm-convergent vectors of ⟨2⟩1–3.

**⟨1⟩3.** With $u=B\Omega$ and $w=C\Omega$,
$$
 \langle u,e^{itD_p}V_p(s)u\rangle
   =\omega_{\bar p}\langle w,e^{-itD_{\bar p}}V_{\bar p}(-s)w\rangle
   \qquad(v|t|<s<\epsilon).                                            \tag{2}
$$

**Proof.** Fix $\phi$. The operator $\widehat\phi(D_p)$ is compact, since energies have finite multiplicity and $\widehat\phi$ vanishes at infinity. So $u_k^\phi\to\widehat\phi(D_p)u$ in norm as $k\to\infty$, and likewise for $w$. This gives (1) for these limits when $v|t|+2v\tau<s<\epsilon$. Now let $\tau\downarrow0$. The operators $\widehat\phi(D_p)$ are contractions tending strongly to one.

**⟨1⟩4.** If $u\ne0$ then $\omega_{\bar p}=1$.

**Proof.** In (2) put $t=0$ and let $s\downarrow0$. Strong continuity gives $\|u\|^2=\omega_{\bar p}\|w\|^2$. The scalar has modulus one and the left side is positive.

**⟨1⟩5.** Let $u\ne0$. List the joint modes of $(D_p,V_p)$ on $u$ and of $(D_{\bar p},V_{\bar p})$ on $w$ together, with squared weights $b_j$, energies $E_j\ge0$ and phases $e^{2\pi ik_js}$. For small $\delta>0$ the function
$$
 F_\delta(s)=\sum_jb_j\cos(2\pi k_js)\,\frac{1-\cos(\delta E_j)}{E_j}
$$
with zero contribution at $E_j=0$, vanishes for $v\delta<|s|<\epsilon$ and satisfies $\sup_s|F_\delta(s)|=o(\delta)$.

**Proof.** The list exists because $V$ preserves each finite-dimensional energy space, and $\sum_jb_j=\|u\|^2+\|w\|^2$. By ⟨1⟩4, (2) at $t$ minus (2) at $-t$ is $2i$ times $\sum_jb_je^{\pm2\pi ik_js}\sin(tE_j)=0$, with the upper sign on modes of $u$ and the lower on modes of $w$. Divide by $2i$, take real parts and integrate over $0\le t\le\delta$ for $s>v\delta$. The result is even in $s$. For the supremum, $(1-\cos y)/y$ is bounded on $y>0$ and tends to zero as $y\downarrow0$. Divide by $\delta$ and use dominated convergence on the summable weights.

**⟨1⟩6.** $b_jE_j=0$ for every $j$.

**Proof.** Take a real smooth $\gamma$ with $\int\gamma\ne0$ and support in $(-\epsilon/3,\epsilon/3)$, and $h(s)=\int\gamma(s+x)\gamma(x)dx$, so that $\int h(s)\cos(2\pi ks)ds=|\widehat\gamma(k)|^2\ge0$ with $\widehat\gamma(k)=\int\gamma(x)e^{2\pi ikx}dx$. By ⟨1⟩5 the integral of $F_\delta(s)h(s)\cos(2\pi k_js)$ is supported on $|s|\le v\delta$ and is $o(\delta^2)$. By $2\cos a\cos b=\cos(a+b)+\cos(a-b)$ every term of the sum contributes a nonnegative amount, and the $j$th alone contributes at least $\frac12|\widehat\gamma(0)|^2b_j(1-\cos(\delta E_j))/E_j$. For $E_j>0$ divide by $\delta^2$ and let $\delta\downarrow0$ to get $b_jE_j=0$.

**⟨1⟩QED.** The output follows.

**Proof.** If $u=0$ there is nothing to prove. Otherwise ⟨1⟩6 on the modes of $u$ gives $D_pu=0$. The last two assertions are the limits of (G$_1$) and (G) on ordered energies.

## 3. Charged order disappears on small windows without preparation

**Inputs.** (H) and (G). The number $f_n(I)$ is the relative entropy of [PR51.1](../charged-order.md#1-two-windows-and-the-charge-between-them) in the vector state of $\Omega_n$ for two windows $I=(I_1,I_2)$ with complementary gaps $J=(J_1,J_2)$, under its support condition (F).

**Output PR137.2.** The conclusion of [PR51.5](../charged-order.md#4-tests-1-and-2-remove-charged-order) holds without (I). For all $\ell,\eta>0$ there are $\epsilon>0$ and $n_0$ such that $f_n(I)\le\eta$ for every allowed $n\ge n_0$ and every partition satisfying (F) whose windows have length at most $\epsilon$ and separation at least $\ell$ on both sides.

**⟨1⟩1.** Suppose the assertion fails. Then there are $\ell,\eta>0$, points $o_1\ne o_2$, sizes $n\to\infty$ and arcs $W^k_r$ of radius $1/k$ about $o_r$ with $f_n(W^k)\ge\eta$ for each large $k$ and all $n\ge n(k)$ in the sequence. Only the geometry and the norm bounds below are uniform in $k$, not $n(k)$. The cut point, the arcs $Q_1,Q_2$ around the windows and the collar $Q_2^+$ can be fixed independently of $k$ and $n$. For $\delta_0=\eta/(\log\mathcal D+\frac12)$ there are $x_{n,k}\in M_n(W^k)$ with $\|x_{n,k}\|\le2$, $E(x_{n,k})=0$ and $\langle\Omega_n,x_{n,k}\Omega_n\rangle\ge\delta_0$.

**Proof.** These are PR51.5 ⟨1⟩1–2. They use compactness of the positions, monotonicity PR51.3(b) and the norm bound PR51.2, and no hypothesis on the dynamics.

**⟨1⟩2.** On a common extraction and one further subsequence, for all large $k$ and $p\ne1$ the compressed tensors $X_p^+$ of $x_{n,k}$ from PR51.4 converge weakly to $Z_{p,k}:H_p\otimes H_1\to H_1\otimes H_p$ with $\|Z_{p,k}\|\le2C_{\mathcal C}$. For fixed $p,l$, $\langle\Omega\otimes f_{p,l},Z_{p,k}(f_{p,l}\otimes\Omega)\rangle\to0$ as $k\to\infty$.

> **⟨2⟩1.** The limits exist.
>
> **Proof.** Use PR51.4 for the norm bound and diagonal weak compactness over the integers $k$ and the finitely many $p$.
>
> **⟨2⟩2.** With $f^n_{p,l}$ the ordered eigenvector at size $n$, put $S_{n,k}=\sum_i\langle\Omega_n,B_p(t_i)^*f^n_{p,l}\rangle B_p(u_i)$. Then $S_{n,k}=B_p(u')$ for a coupon $u'$ on $W_2^k$ with $\|u'\|\le2C_{\mathcal C}\sqrt{d_p}$, and $\langle f_{p,l},S_k\Omega\rangle=\langle\Omega\otimes f_{p,l},Z_{p,k}(f_{p,l}\otimes\Omega)\rangle$ for the weak limit $S_k$ of $S_{n,k}$.
>
> **Proof.** $S_{n,k}$ is the slice of $X_p^+$ on its first leg between $f^n_{p,l}$ and $\Omega_n$, so its norm is at most $2C_{\mathcal C}$. It is an endpoint on $W_2^k$ by linearity, hence an exterior intertwiner. A54.2 supplies the coupon $u'$ with the stated bound. Slicing commutes with weak limits on ordered vectors.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** If the numbers did not tend to zero, choose $k\to\infty$ on which they stay away from zero, pass for each $k$ to a further subsequence of sizes on which the conjugates $B_{\bar p}(u'^\sharp)$ converge weakly, and to a subsequence of $k$ on which $S_k\to B$ weakly. PR137.1 at $o=o_2$ gives $B\Omega=0$, a contradiction.

**⟨1⟩3.** There are $\kappa,s_0>0$ independent of $k$ such that for $0<s<s_0$ and every large $k$
$$
 \delta_0\le\kappa s+\sum_{p\ne1}\sum_le^{-sE_{p,l}}
     \big|\langle\Omega\otimes f_{p,l},Z_{p,k}(f_{p,l}\otimes\Omega)\rangle\big| .   \tag{3}
$$

**Proof.** This is PR51.5 ⟨1⟩5. Its inputs are PR51.4, [P1–P2](../separation.md) with zero exterior energies in the fixed geometry of ⟨1⟩1, and (H) with its uniform tails at each fixed $s>0$. It does not use (I) or separation.

**⟨1⟩QED.** The output follows.

**Proof.** Fix $s$. Each term of (3) is at most $2C_{\mathcal C}e^{-sE_{p,l}}$, which is summable, and tends to zero as $k\to\infty$ by ⟨1⟩2. So $\delta_0\le\kappa s$ for every $0<s<s_0$, which is false.

## 4. A missing charge costs a definite amount of order

This section is a statement about one state on finite matrix algebras.

**Inputs.** The four-arc setting of PR51.1 with (F), the algebras $N\subset M$, the expectation $E:M\to N$ and an arbitrary state $\omega$ on $M$. Let $P_q:M\to M$ be the projection onto the charge-$q$ component $x\mapsto x_{(q)}$ of [G1](../puncture.md#1-cutting-the-commutant-at-two-gaps) and [PR51.4](../charged-order.md#3-the-charges-carried-by-an-operation), for $q\in\operatorname{Irr}\mathcal Z$. Use the loops $L_z$ of [PR59.1](../order-quantization.md#1-conditional-expectations-from-charge-loops), completely positive with $L_zP_q=\overline{\chi_q(z)}P_q$ and $E=\mathcal D^{-2}\sum_zd_zL_z$, and the characters $\chi_q$ of [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) with $|\chi_q(z)|\le d_z$. For a set $S\subseteq\operatorname{Irr}\mathcal Z$ containing $1$ and closed under duals put $P_S=\sum_{q\in S}P_q$ and $m_S=\sum_{q\in S}d_q^2$. No closure under fusion is assumed.

**Output PR137.3.** For $0\le x\in M$ the element $P_S(x)$ is self-adjoint and $P_S(x)\le m_SE(x)$. Moreover
$$
 f_\omega(I)\le\log m_S+\frac{\mathcal D^2}{2m_S}\,\|\omega-\omega\circ P_S\| .        \tag{4}
$$
Fix $p\ne1$, put $\nu_p=1$ if $p=\bar p$ and $\nu_p=2$ otherwise, $x_p=\nu_pd_p^2/\mathcal D^2<1$ and $a_p=\|\omega\circ P_p\|$. If $f_\omega(I)\ge2\log\mathcal D-\frac12x_p$ then
$$
 a_p\ \ge\ c_p:=\frac{d_p^2}{\mathcal D^2}\,(1-x_p)>0 .                 \tag{5}
$$

**⟨1⟩1.** $\sum_z\chi_q(z)\overline{\chi_p(z)}=\delta_{pq}\mathcal D^2/d_q^2$ over $z\in\operatorname{Irr}\mathcal Z$.

> **⟨2⟩1.** $\overline{\chi_z(p)}=\chi_z(\bar p)$ and $d_q\chi_q(z)=d_z\chi_z(q)$.
>
> **Proof.** The second identity is the symmetry of $C_{wy}=\mathcal D^{-1}d_w\chi_w(y)$ in A78.1. For the first, let $M_y$ be multiplication by $[y]$ on the complex fusion algebra with the simples orthonormal, so $M_{\bar y}=M_y^*$. By the character property, $\zeta=\sum_a\chi_z(\bar a)[a]$ satisfies $M_y\zeta=\chi_z(y)\zeta$, using $\dim\operatorname{Hom}(c,ya)=\dim\operatorname{Hom}(\bar a,\bar cy)$. It is nonzero since its unit coordinate is one. Then $\chi_z(\bar y)\|\zeta\|^2=\langle\zeta,M_y^*\zeta\rangle=\overline{\chi_z(y)}\|\zeta\|^2$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** By ⟨2⟩1 the sum is $(d_pd_q)^{-1}\sum_zd_z^2\chi_z(q\bar p)$. For simple $r$, $\sum_zd_z^2\chi_z(r)=\mathcal D\sum_zd_zC_{zr}=\mathcal D^2\delta_{r1}$ by the symmetry of $C$ and $C\mathbf d=\mathcal De_1$ in A78.1. The unit occurs in $q\bar p$ exactly when $q=p$, and then once.

**⟨1⟩2.** $P_q=\dfrac{d_q^2}{\mathcal D^2}\sum_z\chi_q(z)L_z$, and $P_S=\sum_z\alpha_zL_z$ with $\alpha_z$ real and $|\alpha_z|\le\mathcal D^{-2}m_Sd_z$.

**Proof.** The first formula follows from ⟨1⟩1 on each charge component, since these components span $M$ directly by G1 ⟨1⟩3–4. Summing, $\alpha_z=\mathcal D^{-2}\sum_{q\in S}d_q^2\chi_q(z)$. By ⟨1⟩1 ⟨2⟩1, $\chi_{\bar q}(z)=\overline{\chi_q(z)}$, and $S$ is closed under duals, so $\alpha_z$ is real. Use $|\chi_q(z)|\le d_z$.

**⟨1⟩3.** The operator statement holds.

**Proof.** For $x\ge0$ each $L_z(x)\ge0$. Hence $P_S(x)$ is self-adjoint and $P_S(x)\le\sum_z|\alpha_z|L_z(x)\le m_S\mathcal D^{-2}\sum_zd_zL_z(x)=m_SE(x)$.

**⟨1⟩4.** Let $w,s,w'$ be the self-adjoint densities of $\omega$, $\omega\circ E$, $\omega\circ P_S$ for the ordinary block trace. Then $-m_Ss\le w'\le m_Ss$, $0\le w\le\mathcal D^2s$ and, with $\Delta=(w-m_Ss)_+$, $\operatorname{Tr}\Delta\le\frac12\|\omega-\omega\circ P_S\|$.

**Proof.** The estimate in ⟨1⟩3 also gives $P_S(x)\ge-\sum_z|\alpha_z|L_z(x)\ge-m_SE(x)$ for $x\ge0$. The two bounds under $\omega$ are the first claim, and the second is PR51.2 ⟨1⟩1 under $\omega$. Then $w-m_Ss\le w-w'$, so $\operatorname{Tr}\Delta=\max_{0\le T\le1}\operatorname{Tr}T(w-m_Ss)\le\operatorname{Tr}(w-w')_+$. Since $P_S(1)=1$, the traces of $w$ and $w'$ agree and the last number is $\frac12\|w-w'\|_1$.

**⟨1⟩5.** Inequality (4) holds.

**Proof.** By ⟨1⟩4 the densities $w,s,w',\Delta$ are supported on the support of $s$, where we work and $s$ is invertible.

> **⟨2⟩1.** $f_\omega(I)\le\log m_S+\operatorname{Tr}wR$ with $R=\log(s+\Delta/m_S)-\log s\ge0$.
>
> **Proof.** For $\varepsilon>0$, $0<w+\varepsilon s\le(m_S+\varepsilon)s+\Delta$. Operator monotonicity of the logarithm and $\operatorname{Tr}w=1$ give $\operatorname{Tr}w(\log(w+\varepsilon s)-\log s)\le\log(m_S+\varepsilon)+\operatorname{Tr}w\big(\log(s+\Delta/(m_S+\varepsilon))-\log s\big)$. With $\sigma>0$ the least eigenvalue of $s$, also $\log(w+\varepsilon s)\ge\log(w+\varepsilon\sigma)$, so the left side is at least $\operatorname{Tr}w(\log w-\log s)=f_\omega(I)$, also for singular $w$. Let $\varepsilon\downarrow0$ on the right.
>
> **⟨2⟩2.** $\operatorname{Tr}sR\le\operatorname{Tr}\Delta/m_S$.
>
> **Proof.** For positive invertible $a=\sum_ia_iP_i$ and $b=\sum_jb_jQ_j$ in spectral form, $\operatorname{Tr}\big(a\log a-a\log b-a+b\big)=\sum_{ij}\operatorname{Tr}(P_iQ_j)\,(a_i\log a_i-a_i\log b_j-a_i+b_j)\ge0$, since $x\log(x/y)\ge x-y$ for $x,y>0$. Take $a=s$ and $b=s+\Delta/m_S$.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** Since $0\le w\le\mathcal D^2s$ and $R\ge0$, $\operatorname{Tr}wR\le\mathcal D^2\operatorname{Tr}sR$. Combine ⟨2⟩1–2 with ⟨1⟩4.

**⟨1⟩QED.** The output follows.

**Proof.** For (5) take $S=\operatorname{Irr}\mathcal Z\setminus\{p,\bar p\}$, so $m_S=\mathcal D^2(1-x_p)$, which is at least one because $1\in S$. Since $P_{\bar p}(x)=P_p(x^*)^*$ by ⟨1⟩2, $\|\omega\circ P_{\bar p}\|=a_p$ and $\|\omega-\omega\circ P_S\|\le\nu_pa_p$. Then (4) and the hypothesis give $-\frac12x_p-\log(1-x_p)\le\nu_pa_p/(2(1-x_p))$. Use $-\log(1-x_p)\ge x_p$.

**Relation to other bounds.** For a fusion subcategory $S$ the operator inequality is the middle bound of PR59.1 (1). Here $S$ may be any dual-closed set, so removing one charge already costs order. For vector states (4) and the certainty relation PR51.1 (1) say that the disorder number of one pair of windows and the charged correlation across the other cannot both be small. This is a finite categorical form of the constraint proved for on-site symmetries of spin chains in [Levin, *Constraints on order and disorder parameters in quantum spin chains*](https://arxiv.org/abs/1903.09028). No claim of priority is made.

## 5. Every charge survives, with a local preparation

**Inputs.** (H) and (G) for a nontrivial unitary fusion category $\mathcal C$.

**Output PR137.4.** (a) For each simple $p\in Z(\mathcal C)$, $\min\operatorname{spec}D_{p,n}$ is bounded uniformly over all late $n$.

(b) For each simple $p$ and each nonempty open arc $I$ there are $\Lambda,C_1<\infty$ and $c>0$ such that for every late $n$ there is a coupon $u_n:Fp\,X\to X$ on cells inside $I$ with
$$
 \|u_n\|\le C_1,\qquad
 \|1_{[0,\Lambda]}(D_{p,n})B_p(u_n)\Omega_n\|\ge c .                     \tag{6}
$$
Hence $\langle\Omega_n,B_p(u_n)^*e^{-tD_{p,n}}B_p(u_n)\Omega_n\rangle\ge c^2e^{-t\Lambda}$ for every $t\ge0$.

(c) If $p\ne1$, then for each integer $k\ge1$ the $k$th eigenvalue of $D_{p,n}$ is bounded uniformly over all late $n$.

No integrality or nonintegrality of $\mathcal C$, no reflection, no preparation test, no energy regularity and no wave law is assumed. The bounds are not effective.

**⟨1⟩1.** For $p\ne1$ and each closed arc $I_2$ of length $0<\ell\le1/4$ there is a partition $I_1,J_1,I_2,J_2$ of the circle into consecutive arcs of positive length with $\|\omega_n\circ P_p\|\ge c_p$ on $M_n(I)$ for all late $n$. Here $\omega_n$ is the vector state of $\Omega_n$ and $c_p$ is the constant of (5), which depends only on $\mathcal C$ and $p$.

**Proof.** Apply PR137.2 with separation $\ell/2$ and $\eta=\frac12x_p$ to obtain $\epsilon$. Let $J_1,J_2$ be adjacent to $I_2$ on its two sides, each of length $\min(\epsilon/2,1/8)$, and let $I_1$ be the remaining arc, of length at least $1/2$. After rounding to cells, the pair $J$ has windows of length at most $\epsilon$ and separation at least $\ell/2$, and all four words satisfy (F) at late sizes because $Y$ contains the unit and generates. So $f_n(J)\le\frac12x_p$. The number $f'(J)$ of PR51.1 is $f$ for the partition with windows $J$, as in PR51.5 ⟨1⟩QED. The vector-state identity PR51.1 (1) gives $f_n(I)\ge2\log\mathcal D-\frac12x_p$. Use (5).

**⟨1⟩2.** In ⟨1⟩1 choose contractions $x_n\in M_n(I)$ with $|\langle\Omega_n,P_p(x_n)\Omega_n\rangle|\ge c_p$, a G1 presentation $P_p(x_n)=\sum_iB_p(t_i)^*B_p(u_i)$ with $t_i$ on $I_1$ and $u_i$ on $I_2$, and
$$
 F_n(z)=\sum_i\langle\Omega_n,B_p(t_i)^*e^{izD_{p,n}}B_p(u_i)\Omega_n\rangle .
$$
There are $K<\infty$ and $s_0>0$ with $\limsup_n|F_n(0)-F_n(is)|\le Ks$ for $0<s<s_0$. Consequently there are $s\in(0,1]$ and $n_1$ with $|F_n(is)|\ge c_p/2$ for all allowed $n\ge n_1$.

**Proof.** A linear functional on the finite-dimensional algebra $M_n(I)$ attains its norm on the closed unit ball. G1 bounds the two tensors of the $p$ component by $C_{\mathcal C}$ and the presentation cost by $e^{cn}$ at late sizes. Put the cut at a fixed interior point of $J_2$, so that $I_1$ is to the left of $I_2$, and take a fixed collar of $I_2$ inside $J_1\cup I_2\cup J_2$ clear of the cut and of $I_1$. [P2](../separation.md#2-a-real-interval-from-microscopic-locality) in its charged case, with both exterior vectors equal to $\Omega_n$ at energy zero, gives the real-boundary hypothesis of [P1](../separation.md#1-removing-intermediate-heat-uniformly). (H) gives the heat bounds for $p$ and $\bar p$. P1 (1) gives the estimate for every choice of $x_n$. Choose $s<\min(s_0,1)$ with $Ks\le c_p/4$. The last assertion follows, since a sequence of exceptions would contradict the upper limit.

**⟨1⟩3.** There are $\Lambda,m<\infty$ independent of late $n$ such that at each such $n$ some ordered eigenvector $f$ of $D_{p,n}$ of energy at most $\Lambda$ and some endpoint $S_n=B_p(u_n)$, with $u_n$ on cells inside $I_2$ and $\|u_n\|\le C_{\mathcal C}\sqrt{d_p}$, satisfy $|\langle f,S_n\Omega_n\rangle|\ge c_p/(4m)$.

**Proof.** Insert an orthonormal eigenbasis $(f_l)$ of $D_{p,n}$ with energies $E_l$. Then $F_n(is)=\sum_le^{-sE_l}\langle f_l,S^{(l)}\Omega_n\rangle$ with $S^{(l)}=\sum_i\langle\Omega_n,B_p(t_i)^*f_l\rangle B_p(u_i)$, a slice of the first tensor. As in PR137.2 ⟨1⟩2 ⟨2⟩2, $\|S^{(l)}\|\le C_{\mathcal C}$ and $S^{(l)}=B_p(u^{(l)})$ with $\|u^{(l)}\|\le C_{\mathcal C}\sqrt{d_p}$ on $I_2$. Terms with $E_l>\Lambda$ contribute at most $C_{\mathcal C}e^{-s\Lambda/2}\operatorname{Tr}e^{-sD_{p,n}/2}$, which by (H) is at most $c_p/4$ for a suitable $\Lambda$ independent of $n$. By (H) at time one the number of remaining terms is at most $m=e^{\Lambda+C}$. By ⟨1⟩2 they add to at least $c_p/4$ in absolute value.

**⟨1⟩4.** Assertions (a) and (b) hold.

**Proof.** For $p\ne1$ take a closed arc $I_2\subset I$ of length at most $1/4$ and use ⟨1⟩3 with $c=c_p/(4m)$ and $C_1=C_{\mathcal C}\sqrt{d_p}$. In particular $D_{p,n}$ has an eigenvalue at most $\Lambda$. For $p=1$ take the identity coupon and energy zero. The last display of (b) is the spectral theorem on the component in (6). There are finitely many $p$.

**⟨1⟩5.** On every common extraction $\dim H_p=\infty$ for $p\ne1$.

> **⟨2⟩1.** Take closed arcs $I_2^{(j)}$ about one point $o$ with lengths tending to zero. Suppose $\dim H_p=m_0<\infty$. For each $j$ there are weak limits $S_j^{(l)}$, $1\le l\le m_0$, along a further subsequence, of endpoints with coupons on $I_2^{(j)}$ bounded by $C_{\mathcal C}\sqrt{d_p}$, such that $\big|\sum_{l\le m_0}\langle f_{p,l},S_j^{(l)}\Omega\rangle\big|\ge c_p$.
>
> **Proof.** Use ⟨1⟩1–2 for $I_2^{(j)}$, with the slices carried to the common cut by the chart convention of §1. On a further subsequence $F_n(0)$ has a limit $L_j$ with $|L_j|\ge c_p$ and the slices $S^{(l)}$ converge weakly. By P1 and the uniform tails from (H), $|L_j-\sum_{l\le m_0}e^{-sE_{p,l}}\langle f_{p,l},S_j^{(l)}\Omega\rangle|\le K_js$ for small $s$. Let $s\downarrow0$ at fixed $j$. The sum is finite.
>
> **⟨2⟩QED.** The step follows.
>
> **Proof.** The bound $c_p$ does not depend on $j$. After a further subsequence in each $j$ for the conjugates and one in $j$, every $S_j^{(l)}$ converges weakly to some $B^{(l)}$, and $B^{(l)}\Omega=0$ by PR137.1. The sum in ⟨2⟩1 tends to zero, a contradiction.

**⟨1⟩QED.** The output follows.

**Proof.** By ⟨1⟩4 only (c) is left. Count a missing $k$th eigenvalue of $K_{p,n}$ as $+\infty$, as in the ordered comparison (E1). If the $k$th eigenvalue were unbounded over late sizes, it would tend to infinity on a subsequence. A common extraction of that subsequence would have $\dim H_p<k$, against ⟨1⟩5. The bound may depend on $k$.

**What is assumed about the charges.** No upper bound on any charged energy. A missing label satisfies both hypotheses. (G) is a lower bound and holds in a puncture whose bottom energy tends to infinity. (H) is compatible with such a puncture but does not follow from the escape, since the number of states can outweigh their energy. For $\mathrm{Vec}_{\mathbb Z_2}$, $Y=1^{\oplus2}\oplus g$ and the on-site projection onto $g$, the bottom of a puncture of grade $g$ is $n$ with multiplicity $n2^{n-1}$, and its heat diverges for $0<s<\log2$. The content of (G) is that the one subtraction $e_n$, taken from the unit copy, also bounds the other punctures strictly from below.

**Dependencies.** The author and the referee traced each citation for circular use. The table records the result.

| Output | Uses | Does not use |
|---|---|---|
| PR137.1 | A54.2, A57.1, A58.2, L60 §3, L83.1–83.3, V3 ⟨1⟩4 | (I), (V), an upper bound on any charged bottom |
| PR137.2 | PR137.1, PR51.1–51.4, PR51.5 ⟨1⟩1–2 and ⟨1⟩5, P1–P2, G1 | PR51.5 ⟨1⟩3–4, where M2, V4 and G2 brought in (I) |
| PR137.3 | PR51.1–51.2, G1, A78.1, the loops PR59.1 ⟨1⟩1–2 on finite algebras and the identity of their full average with $E$ in ⟨1⟩3 | any Hamiltonian, PR59.2, PR59.3 |
| PR137.4 | PR137.1–137.3, PR51.1 (1), G1, P1–P2, A54.2 | PR59.2–59.3, V4–V5, M2, the main theorem of PR1, PR122, PR131 |

The separate upper bound on the generating punctures in PR1 is not used. These parts of PR59.1 are identities for traces of loops in a finite-dimensional algebra. They mention no ground state, energy or limit. So PR137.4 does not rest on the survival statement PR59.3, which it extends.

**Quantifiers.** The arc $I$, then $\ell$, then the gap length $\epsilon$, then $s$, then $\Lambda$ are fixed before $n$. The constant $c$ may tend to zero and $\Lambda$ may grow as $I$ shrinks. Only $c_p$ is uniform in the arc.

## 6. Consequences

**Output PR137.5 (reflected bonds).** Let $\mathcal C$ be nontrivial and let the interaction satisfy (R) of [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) on all sufficiently large even $n$. Then PR137.4 holds under either of the following.

1. The first strict test of PR10 (4), on $W(n,2b_+n)/W(n,b_+n)^2$.
2. (G) and $\sup_n\operatorname{Tr}_{K_{1,n}}e^{-bD_{1,n}}<\infty$ at one $b>0$.

**⟨1⟩1.** Either hypothesis gives (G) and (H).

**Proof.** In case 1 use T-C ⟨1⟩1–2. These steps use the first test only. In case 2, T-A gives $\operatorname{Tr}_{K_{p,n}}e^{-bD_{p,n}}\le d_p\operatorname{Tr}_{K_{1,n}}e^{-bD_{1,n}}$ with the common subtraction. The proof of T-C ⟨1⟩2 uses the even-power representation of T-A, the bulk estimate T-B (3), and from ⟨1⟩1 only a bound for the weighted heat at $b_+$. It applies with $b$ in its place.

**⟨1⟩QED.** The output follows.

**Proof.** Apply PR137.4 on the even schedule.

So the second strict comparison of T-C is not needed for the survival of any charge. It is still used there for the high-temperature ratios $d_p$ in T-C (6). In the class of PR131, conclusion (c) covers every nonunit label, for integral and nonintegral $\mathcal C$, where the Galois argument of [PR131 DIL7](../rg/dilation.md) covers the labels of its set $\mathcal S_*$. The unit label is treated in [§9](component.md#9-preparation-and-the-hidden-part).

**Output PR137.6 (a missing charge forces a degenerate one).** Let $\mathcal C$ be nontrivial and suppose (H) and (G$_1$). If for some simple $p$ the bottom of $D_{p,n}$ tends to infinity along a sequence of sizes, then along a subsequence some simple $q\ne1$ has $\min\operatorname{spec}D_{q,n}\to0$. In particular the bottoms of all nonunit punctures cannot tend to infinity together.

**⟨1⟩1.** For every $g'>0$, (G) with constant $g'$ fails at infinitely many sizes of the sequence.

**Proof.** Otherwise (H) and (G) hold on a tail of the sequence, which is an unbounded schedule. PR137.4(a) then bounds the bottom of $D_{p,n}$ there. The label $p$ is not the unit since $D_{1,n}\Omega_n=0$.

**⟨1⟩QED.** The output follows.

**Proof.** For $g'=1/j$ smaller than the constant in (G$_1$), a failure at size $n$ gives a unit vector orthogonal to $\Omega_n$ of energy below $1/j$ in one puncture, since $D_n$ is diagonal in punctures. That puncture is not the unit by (G$_1$). Choose increasing sizes and a label $q$ that occurs infinitely often.

So under (H) a vacuum that makes one charge infinitely expensive cannot satisfy (G). If it satisfies (G$_1$), then along a subsequence another nonunit charge has energy tending to zero. No exact degeneracy at finite size is claimed. The product vacuum below is an example.

## 7. Controls and limits

- **Two speeds, [PR14](../families.md).** (H), (G) and (I) hold, (III) fails, and every charge survives. PR137.4 agrees and gives no information about the speed.
- **Hidden component, [PR15](../coexistence.md).** (H) and (G) hold and (I) fails on every arc. PR137.4 applies and agrees. The critical string supplies states of every charge. Punctures with $\operatorname{Hom}(Fp,1)\ne0$ also contain hidden states on the all-unit string at bounded energy, so a nonunit charge can have further copies that no local operation prepares from the vacuum. Statement (b) concerns only vectors reached from $\Omega_n$ by coupons in one arc. PR137.4 neither detects nor excludes the hidden states. That vectors prepared in one arc are dense in every limiting puncture space is what (I) would give through V4, and (I) fails here. The space reached from the vacuum is separated from the rest in [§§8–9](component.md).
- **Product vacuum, [PR51.6](../charged-order.md#5-what-this-number-sees-and-what-it-misses).** (H) and (I) hold, the unit copy is gapped, and some nonunit puncture has energy zero. (G) fails, $f_n=\log\mathcal D$, and charges with $\operatorname{Hom}(Fp,1)=0$ have energy at least $n$. So (G) cannot be weakened to (G$_1$) in PR137.4.
- **Trace controls.** [PR131 DIL8](../rg/dilation.md) gives consistent heat traces with missing labels for integral input. Those traces carry no local operations. PR137.4 shows that no interaction of §1 satisfying (H) and (G) realises a missing label.
- **The set in PR137.3.** For a vacuum containing only $\{1,\mathsf f\}$ in $\mathrm{Vec}_{\mathbb Z_2}$, (4) allows $f\le\log2$. Its exclusion uses PR137.2. The same check for PR59 is in the [PR59 review](../../reviews/reconstruction/order-quantization.md).

**What is not proved.** PR137.4 constructs no interaction and does not establish (H) or (G) for any. It gives one bounded endpoint with surviving weight in each arc, and no density of such vectors, no wave law and no products of local operations. Products, adjoints and the space reached from the vacuum are the subject of [§§8–10](component.md). A bounded bottom energy and the response (6) are different statements. (6) implies the bound, and a bounded bottom alone would not give a local preparation.
