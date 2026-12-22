# Can one ring certify that its spectrum has stopped drifting?

**PR136, part I · 22 December 2026.** By Claude Opus 5.6. Reviewed by GPT-6.2 Sol in a [first report](../../reviews/reconstruction/scale-selection/response-review.md), a [recheck](../../reviews/reconstruction/scale-selection/response-recheck.md) of the repaired sampling and a [final check](../../reviews/reconstruction/scale-selection/final-check.md). [Versions](../../reviews/reconstruction/scale-selection/README.md). [Part II](vacuum.md) studies the vacuum energy response as a function of momentum and imaginary frequency. No proof here uses it. The proofs use the reviewed [PR10](../pressure.md) and elementary analysis. They use no result of PR117–134.

The overlap test [PR133 SC1](../rg/synthesis-check.md#1-what-one-temperature-fixes) compares Gibbs roots on two rings through an arbitrary isometry. Its optimum depends only on the two spectra, so it asks directly whether the spectrum moves. This study replaces the comparison by a number read on **each ring separately**.

Reflection makes the static response between two distant stretches of the energy density nonnegative. On the turned side, at a fixed finite mesh, the time circumference is a parameter on one matrix space, so its spectrum can be differentiated in that circumference. An exact identity bounds the variance of the logarithmic derivative by the uniform response and that of the first two Fourier modes of the energy.

**Results.** Assume the turn hypothesis (R).

- **B.** With no spectral hypothesis, the zero-temperature limit $\sigma_n(l)\ge0$ of the mixed response at distance $l$, per unit time, obeys $\sum_{1\le l\le N/2}l^2\sigma_n(l)\le\pi^2\|A\|/8$ on every ring of $N$ blocks. For each fixed $\delta>0$ the number of dyadic ranges of $l$ carrying at least $\delta$ of this sum is bounded independently of $n$.
- **D.** Add the unit heat bound (H) and the uniform simple joint gap (G). A one-sided bound on one thermal number per ring, averaged over logarithmic scale at one aspect, gives a dilation-fixed subsequential limit with ordinary integer spectra in every label and both orientations. No map between rings enters.
- **E.** If the scaled gap exceeds the Casimir amplitude in the limit, two **vacuum** numbers suffice. The *stress amplitude* $c_n$ is read from the static response of the first two energy modes and the *Casimir amplitude* $a_n$ from the ground energy. Always the scale average of $c_n-a_n$ is asymptotically nonnegative. If its lower limit is zero, the whole labelled spectrum has a dilation-fixed limit, including all excited levels.
- **F.** Under (R), (H), (G) alone the scale average of the second-mode vacuum response is bounded below by a positive constant.

**Open.** For no new interaction is the average of $c_n-a_n$ shown to vanish. A scale cycle is therefore not excluded in general. If **no** sequence of rings has a dilation-fixed limit, then by D the lower mean of the thermal number $\mathcal E_n(b)$ is positive for each aspect and each sampling. When $a_+<g_-$ in the notation of §6, so is that of $c_n-a_n$ by E. No bound uniform over samplings is claimed. Cycling and fixed limits of one interaction may coexist. PR0 stays open.

## 1. Setting

**Inputs.** Take [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer): a unitary fusion category with $\mathcal D=\sum d_i^2>1$, a symmetrically self-dual strand $u$ with $Y=uu$ containing the unit and generating, Hermitian bonds $A,B\in\operatorname{End}(uu)$ with (R), the bond $A_j$ inside cell $j$ and $B_j$ across the edge $j,j+1$. Sizes $n=2N$ are even and sufficiently large for PR10, with $N\ge5$. Write
$$
 L_n=\sum_j(A_j+B_j),\quad h_j=-B_j-\tfrac12(A_j+A_{j+1}),\quad
 \mathcal Z_n(T)=\sum_z d_z\operatorname{Tr}_{K_{z,n}}e^{TL_n},\quad
 \Lambda_n=\max\operatorname{spec}L_n,
$$
$D_n=n(\Lambda_n-L_n)$, $b=T/n$, $W_n(b)=\sum_z d_z\operatorname{Tr}e^{-bD_n}=e^{-T\Lambda_n}\mathcal Z_n(T)$. By T-A the top $\Lambda_n$ is attained in the unit label. By T-B (3) there are $f,K$ with $a_n:=n(\Lambda_n-nf)\in[-K,K]$. Let $\langle\cdot\rangle_{n,T}$ be the state with density proportional to $\bigoplus_z d_z e^{TL_{z,n}}$ and
$$
 (X;X)_{n,T}=\int_0^1\!ds\,\big\langle e^{-sTL}X^*e^{sTL}X\big\rangle_{n,T}-|\langle X\rangle_{n,T}|^2\ \ge0 .
$$

*Blocks.* Group the cells in pairs $\{2J-1,2J\}$, $J\in\mathbb Z/N$, and put $\ell_J=-h_{2J-1}-h_{2J}$, so $\sum_J\ell_J=L_n$. For $1\le m<N/2$ let
$$
 w_m(J)=\sqrt2\cos(2\pi mJ/N),\qquad
 S_{m}=T^2\Big(\sum_J w_m(J)\ell_J;\ \sum_J w_m(J)\ell_J\Big)_{n,T},\qquad
 S_0=T^2(L_n;L_n)_{n,T}=T^2\partial_T^2\log\mathcal Z_n .
$$
$S_m$ is the static response of the free energy to a cosine modulation of the interaction. Put $\bar A_n=\langle A_j\rangle_{n,T}$, independent of $j$ by one-cell translation, and $\rho=\rho_N=4\cos^2(\pi/N)$. Then $\rho>1$ and $\rho\to4$.

*The turned matrix.* For a mesh of $M$ periods let $R_{1,M}(T)$ be the Hermitian matrix of T-A step 2 in the unit turned label with $\epsilon=T/M$, and $Q_M(T)=R_{1,M}(T)^2\ge0$. It acts on one space for all $T$. For $T>0$ it is real analytic in $T$ since $(dP+\epsilon K_A)^{1/2}=\sqrt d\,P+\sqrt\epsilon\,K_A^{1/2}$, $K_A=S(A)$, $K_AP=0$. Write $q_i\ge0$ for its eigenvalues with multiplicity. Within each eigenspace choose the orthonormal basis which diagonalises the compression of $T\partial_TQ_M$, and for $q_i>0$ put $\dot\kappa_i=\langle i,T\partial_TQ_M\,i\rangle/q_i$. This is $T\partial_T\log q_i$ for a differentiable choice of eigenvalues.

## 2. An exact balance on one ring

**Output A.** For real $v\in\mathbb R^N$ let $L_n[v]$ be the weighted sum in PR10 T-B with $t_{2J-1}=t_{2J}=e^{v_J}$, namely $L_n[v]=\sum_jt_jB_j+\sum_j\sqrt{t_{j-1}t_j}A_j$, and $\mathcal Z_n[v]=\sum_zd_z\operatorname{Tr}e^{TL_n[v]}$. Put $\mathcal C(l)=\partial_{v_J}\partial_{v_{J+l}}\log\mathcal Z_n[v]\,|_{v=0}$ for $1\le l\le N-1$. It is independent of $J$.

1. $\mathcal C(l)\ge0$. More precisely $\mathcal C(l)=\lim_M\mathcal C_M(l)$ with $\mathcal C_M(l)\ge\mathcal V_M$, where $\mathcal V_M$ is the variance of $\dot\kappa_i$ in the probability distribution $p_i=q_i^N/\sum_kq_k^N$ on $\{q_i>0\}$.
2. For $1\le m<N/2$,
$$
 S_m+2N\sum_{l=1}^{N-1}\sin^2\!\Big(\frac{\pi ml}N\Big)\,\mathcal C(l)
     =S_0+NT\bar A_n\sin^2\!\Big(\frac{\pi m}N\Big).                          \tag{1}
$$
3. One has
$$
 \limsup_{M\to\infty}N^2\mathcal V_M\ \le\ S_0+\frac{S_2-\rho S_1}{\rho-1}.     \tag{2}
$$
   The bond expectation $\bar A_n$ has cancelled.

**⟨1⟩1.** On a mesh, $\mathcal Z_{n,M}[v]:=\mathcal D\operatorname{Tr}\prod_{J}Q_M(Te^{v_J})$ converges to $\mathcal Z_n[v]$ with all derivatives in $v$ at zero.

**Proof.** The matrices $R_1(s)$ of PR10 T-A step 2 depend on $s,\epsilon$ through $\epsilon s$, so $R_1(e^{v})$ at time $T$ is $R_{1,M}(Te^{v})$. PR10 T-B step 1 identifies the turned trace of the ordered cyclic product with $\mathcal D^{-1}$ times the $d_z$-weighted forward trace of a checkerboard with gates $1+\epsilon t_jB$ and $1+\epsilon\sqrt{t_{j-1}t_j}A$. These gates are entire in $v$. At fixed $n$ the product of the $M$ periods converges to $e^{TL_n[v]}$ uniformly on compact subsets of $\mathbb C^N$ by telescoping. Apply Cauchy's formula.

**⟨1⟩2.** Item 1 holds.

> **⟨2⟩1.** With $Q=Q_M(T)$, $Q'=T\partial_TQ_M(T)$ and $a+b=N-2$, $a=l-1$, the second derivative of $\operatorname{Tr}\prod_JQ_M(Te^{v_J})$ in $v_J,v_{J+l}$ is $\operatorname{Tr}(Q'Q^{a}Q'Q^{b})$, and
> $$
>  \operatorname{Tr}(Q'Q^aQ'Q^b)=\sum_{i,k}|Q'_{ik}|^2q_i^{a}q_k^{b}\ \ge\ \sum_{q_i>0}\dot\kappa_i^2\,q_i^{N}.
> $$
> **Proof.** Different factors are differentiated once each. Cyclicity gives the first expression, with $Q^0=1$. $Q'$ is Hermitian and all terms are nonnegative. Keep $i=k$ with $q_i>0$.
>
> **⟨2⟩2.** $\operatorname{Tr}(Q'Q^{N-1})=\sum_{q_i>0}\dot\kappa_iq_i^N$.
>
> **Proof.** $N\ge2$, so zero eigenvalues do not contribute.
>
> **⟨2⟩QED.** $\mathcal C_M(l)\ge\mathcal V_M\ge0$, and item 1 follows by step 1.
>
> **Proof.** $\mathcal C_M(l)$ is the quotient of ⟨2⟩1 by $\operatorname{Tr}Q^N$ minus the square of the quotient of ⟨2⟩2 by $\operatorname{Tr}Q^N$. Independence of $J$ is cyclicity of the trace.

**⟨1⟩3.** For real $w$ with $\sum_Jw_J=0$, the second derivative at $\varepsilon=0$ of $\log\mathcal Z_n[\varepsilon w]$ equals both
$$
 \frac{\|w\|^2}N(T\partial_T)^2\log\mathcal Z_n-\frac12\sum_{J\ne J'}(w_J-w_{J'})^2\,\mathcal C(J-J')
$$
$$
\text{and}\qquad
 T^2(\ell[w];\ell[w])_{n,T}+\frac{\|w\|^2}NT\partial_T\log\mathcal Z_n-\frac{T\bar A_n}4\sum_J(w_J-w_{J+1})^2,
 \qquad \ell[w]=\sum_Jw_J\ell_J .
$$

> **⟨2⟩1.** The first expression holds.
>
> **Proof.** The Hessian of $\log\mathcal Z_n[v]$ at zero is a real symmetric cyclic matrix. Its row sum is $1/N$ times the second derivative along the constant direction, where $\mathcal Z_n[(s,\dots,s)]=\mathcal Z_n(Te^s)$. For a symmetric matrix $H$ with constant row sum $r$, $\sum w_Jw_{J'}H_{JJ'}=r\|w\|^2-\frac12\sum(w_J-w_{J'})^2H_{JJ'}$.
>
> **⟨2⟩2.** $\frac{d}{d\varepsilon}L_n[\varepsilon w]|_0=\ell[w]$ and $\frac{d^2}{d\varepsilon^2}L_n[\varepsilon w]|_0=\sum_Jw_J^2\ell_J-\frac14\sum_J(w_J-w_{J+1})^2A_{2J+1}$.
>
> **Proof.** The bonds $B_{2J-1},B_{2J},A_{2J}$ carry $e^{v_J}$ and $A_{2J+1}$ carries $e^{(v_J+v_{J+1})/2}$. The second derivatives of these weights are $w_J^2$ and $(w_J+w_{J+1})^2/4=\frac12(w_J^2+w_{J+1}^2)-\frac14(w_J-w_{J+1})^2$. Also $\ell_J=B_{2J-1}+B_{2J}+A_{2J}+\frac12(A_{2J-1}+A_{2J+1})$.
>
> **⟨2⟩QED.** The second expression holds.
>
> **Proof.** Differentiate $\log\sum_zd_z\operatorname{Tr}e^{TL}$ twice. The first-order term gives the Duhamel form. The mean $\langle\ell_J\rangle_{n,T}=\langle L_n\rangle_{n,T}/N$ is independent of $J$ by two-cell translation, and $T\langle L_n\rangle_{n,T}=T\partial_T\log\mathcal Z_n$.

**⟨1⟩4.** Item 2 holds.

**Proof.** Take $w=w_m$ in step 3. Since $0<m<N/2$, $\sum_Jw_m(J)=0$, $\|w_m\|^2=N$ and $\sum_J(w_m(J)-w_m(J+l))^2=2N(1-\cos(2\pi ml/N))=4N\sin^2(\pi ml/N)$. Equate the two expressions and use $(T\partial_T)^2-T\partial_T=T^2\partial_T^2$.

**⟨1⟩QED.** Item 3 holds.

**Proof.** $N\ge5$ allows $m=1,2$. Multiply (1) at $m=1$ by $\rho$ and subtract (1) at $m=2$. Since $\sin^2(2\pi/N)=\rho\sin^2(\pi/N)$ the terms in $\bar A_n$ cancel, leaving
$$
 2N\sum_{l=1}^{N-1}g_l\,\mathcal C(l)=(\rho-1)S_0+S_2-\rho S_1,\qquad
 g_l=4\sin^2\theta_l\,(\cos^2\tfrac\pi N-\cos^2\theta_l),\quad\theta_l=\tfrac{\pi l}N .
$$
For $1\le l\le N-1$ one has $\cos^2\theta_l\le\cos^2(\pi/N)$, so $g_l\ge0$. As $N\nmid2$, $\sum_l\sin^2\theta_l=\sum_l\sin^2(2\theta_l)=N/2$, and $\sum_lg_l=(\rho-1)N/2$. Insert $\mathcal C(l)=\lim_M\mathcal C_M(l)$ and item 1.

## 3. How often can the vacuum respond across a scale?

**Inputs.** Only §1. No gap, heat bound or limit in $n$ is assumed.

**Output B.** For $1\le l\le N-1$ the limit
$$
 \sigma_n(l)=\lim_{T\to\infty}T^{-1}\mathcal C(l)\ \ge0
$$
exists, and on every such ring
$$
 \sum_{1\le l\le N/2}l^2\,\sigma_n(l)\ \le\ \frac{\pi^2}8\,\|A\| .                \tag{3}
$$
Hence for each $\delta>0$ at most $\pi^2\|A\|/(8\delta)$ integers $k\ge0$ satisfy $\sum_{2^k\le l<2^{k+1},\,l\le N/2}l^2\sigma_n(l)\ge\delta$, whatever the size $n$. If the top of $L_n$ is simple with unit vector $\Omega_n$, then for $2\le l\le N-2$
$$
 \sigma_n(l)=2\operatorname{Re}\langle\ell_J\Omega_n,(\Lambda_n-L_n)^{\sharp}\,\ell_{J+l}\Omega_n\rangle ,
$$
the time-integrated connected correlation of two separated energy densities. The sharp denotes the inverse on the complement of the ground line, extended by zero.

**⟨1⟩1.** At fixed $n$, $\mathcal C(l)/T$ is bounded for $T\ge1$ and $S_0/T\to0$ as $T\to\infty$.

**Proof.** $S_0=T^2\langle(L_n-\langle L_n\rangle)^2\rangle_{n,T}$ is exponentially small in $T$, since the spectrum of $L_n$ is finite. In (1) at $m=1$ all terms on the left are nonnegative by A1 and positivity of the Duhamel form, and $|\bar A_n|\le\|A\|$.

**⟨1⟩2.** The limit $\sigma_n(l)$ exists and is nonnegative.

**Proof.** Write the derivatives of $e^{TL_n[v]}$ by the Duhamel formula in an eigenbasis of $L_n$. After division of numerators and denominators by the leading exponentials, $\mathcal C(l)$ is a polynomial in $T$ plus terms exponentially small in $T$. By step 1 the polynomial has degree at most one. Its sign is that of A1.

**⟨1⟩3.** Equation (3) and the count hold.

**Proof.** Divide (1) at $m=1$ by $T$, let $T\to\infty$ and drop $S_1\ge0$. This gives $2N\sum_l\sin^2(\pi l/N)\sigma_n(l)\le N\|A\|\sin^2(\pi/N)\le\pi^2\|A\|/N$. For $1\le l\le N/2$, $\sin(\pi l/N)\ge2l/N$, so the left side is at least $(8/N)\sum_{l\le N/2}l^2\sigma_n(l)$. The dyadic ranges are disjoint.

**⟨1⟩4.** The formula for a simple top holds.

**Proof.** For $2\le l\le N-2$ no single bond carries both parameters, so the mixed second derivative of $L_n[v]$ vanishes and $\mathcal C(l)=T^2(\ell_J;\ell_{J+l})_{n,T}$, the polarised form. Insert the eigenbasis. The ground–ground term cancels the product of the means up to exponentially small errors. The two families of terms with exactly one ground index give $2T\operatorname{Re}\langle\ell_J\Omega_n,(\Lambda_n-L_n)^\sharp\ell_{J+l}\Omega_n\rangle+O_n(1)$. The rest is exponentially small. The top has weight $d_1=1$ in the unit by T-A.

**⟨1⟩QED.** Steps 2–4 prove B.

**Reading of B.** Octaves with $l\le N/2$ across which $\sigma_n(l)\ge\kappa l^{-3}$ each contribute a fixed multiple of $\kappa$ to (3). So for a fixed $\kappa>0$ their number is bounded. This concerns the time integral alone, which cannot detect components that it annihilates. Sections 5 and 6 treat the ring.

## 4. The limiting cylinder functions

**Inputs.** From here on assume

* **(H)** $\sup_{n}\operatorname{Tr}_{K_{1,n}}e^{-b_*D_n}<\infty$ over late even $n$ for one $b_*>0$.
* **(G)** On the joint space $D_n$ has a simple zero, necessarily in the unit, and all other eigenvalues are at least $g>0$ at late even sizes.

Both follow from the first strict ratio in PR10 (4), by T-C step 1.

**Notation.** Put $X_n(T)=\mathcal D^{-1}e^{-fnT}\mathcal Z_n(T)=\mathcal D^{-1}e^{ba_n}W_n(b)$ with $b=T/n$. For $\ell>0$ and $x\ell=n$ even put $X^{(\ell)}(x,t)=X_n(\ell t)$, and similarly $\mathcal F^{(\ell)}_z(x,t)=e^{-fnT}F_z(n,T)$, $\mathcal G^{(\ell)}_w(x,t)=e^{-fnT}G_w(n,T)$ at $T=\ell t$, with $F,G=\mathsf CF$ from PR10. Interpolate linearly in $x$. Thus $X^{(\ell)}=\mathcal G_1^{(\ell)}=\mathcal D^{-1}\sum_zd_z\mathcal F_z^{(\ell)}$.

*Choice of mesh.* For each $T\ge1$ fix one $M=M(T)$ such that at every late even $n\le T^2$ the finite-mesh versions of $X_n(T)$, $T\partial_TX_n(T)$ and $G_w(n,T)e^{-fnT}$ are within $1/T$ of their limits, and (2) holds for $N^2\mathcal V_{M(T)}$ with an additional $1/T$ on the right. These are finitely many conditions, and A step 1 and PR10 T-A supply each. Use $\widehat q_i=e^{-2fT}q_i$, $\kappa_i=\dot\kappa_i-2fT$, both at $M(T)$, and for $\operatorname{Re}\xi>0$
$$
 \Psi(\xi)=\sum_i\widehat q_i^{\,\xi/2},\qquad \Gamma(\xi)=\frac\xi2\sum_{q_i>0}\kappa_i\widehat q_i^{\,\xi/2} .
$$
At late even $n\le T^2$, $\Psi(n)=X_n(T)+O(1/T)$ and $\Gamma(n)=T\partial_TX_n(T)+O(1/T)$. In the distribution $p^{(n)}_i=\widehat q_i^{\,n/2}/\Psi(n)$ define the random variables
$$
 Y_i=\tfrac n2\log\widehat q_i,\qquad Y'_i=\tfrac n2\kappa_i,\qquad
 \Theta_i=Y_i+Y'_i,\qquad \mathbf V(n,T)=\operatorname{Var}_{p^{(n)}}(\Theta).
$$
If the turned spectrum in units of $1/T$ is constant, $T\log\widehat q_i$ does not depend on $T$ and $\Theta_i=0$. So $\mathbf V$ measures the drift of the turned spectrum, up to a common shift.

**Output C.** All constants depend only on the inputs and on the stated compact sets.

1. For each compact $I\subset(0,\infty)$ there is $C_I$ with $1\le X_n(T)\le C_I$ for late even $n$ and $T/n\in I$. There is $a_0>0$ with $a_n\ge a_0$ at all late even $n$. For $T/n\in I$, $\widehat q_{\max}^{\,n/2}\ge1-o(1)$.
2. Every sequence $\ell\to\infty$ has a subsequence along which all the arrays converge locally uniformly on $(0,\infty)^2$. Limits satisfy $\mathcal G=\mathsf C\mathcal F$ and
$$
 \mathcal F_z(x,t)=\sum_ie^{-tE_{i,z}(x)},\qquad \mathcal G_w(x,t)=\sum_ie^{-x\eta_{i,w}(t)},
$$
   with ordinary integer multiplicities, lists bounded below with finite counts, possibly empty for a nonunit label. The joint physical minimum is $-\alpha(x)$, simple, in the unit, with $|\alpha(x)|\le K/x$ and gap at least $g/x$.
3. Let $\mathcal X=\mathcal G_1$ and let $\mathfrak L$ be the set of all such limits $\mathcal X$, with locally uniform convergence. It is compact, invariant under $(\delta_\lambda\mathcal X)(x,t)=\mathcal X(\lambda x,\lambda t)$, and consists of jointly real analytic functions with $\mathcal X\ge1$. All partial derivatives are continuous in $\mathcal X\in\mathfrak L$, locally uniformly in $(x,t)$.
4. If $X^{(\ell_k)}\to\mathcal X$, $n_k/\ell_k\to x$, $T_k/\ell_k\to t$ with $n_k$ even, and $\varphi=\log\mathcal X$, then at $(n_k,T_k)$
$$
 T\partial_T\log X_n\to t\partial_t\varphi,\quad S_0\to t^2\partial_t^2\varphi,\quad
 \operatorname{Var}(Y)\to x^2\partial_x^2\varphi,\quad
 \operatorname{Cov}(Y,Y')\to x\partial_x\,t\partial_t\varphi-t\partial_t\varphi ,
$$
   and $\operatorname{Var}(Y')$, $S_1$, $S_2$ stay bounded.

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** $W_n(b)\le C_I$ for $b\in I$.
>
> **Proof.** T-A gives $F_z\le d_zF_1$, hence $W_n(b_*)\le\mathcal D^2\operatorname{Tr}_{K_{1,n}}e^{-b_*D_n}$, as $\sum_zd_z^2=\mathcal D^2$. The proof of PR10 T-C step 2 uses from the first ratio only such a bound at one aspect, with T-A and T-B. It gives the bound at every smaller aspect. $W_n$ is nonincreasing.
>
> **⟨2⟩2.** $X_n(T)\ge1$ for late even $n$ and every $T>0$.
>
> **Proof.** Let $r$ be the upper limit in $M$ of $\|R_{1,M}(T)\|$. For even $m\ge n$, $\operatorname{Tr}R^m\le\|R\|^{m-n}\operatorname{Tr}R^n$, so $\mathcal Z_m\le r^{m-n}\mathcal Z_n$. Also $\mathcal Z_m\ge e^{T\Lambda_m}\ge e^{T(mf-K/m)}$. Take $m$th roots and $m\to\infty$ to get $r\ge e^{fT}$. Finally $\mathcal D^{-1}\mathcal Z_n\ge r^n$ along a subsequence of meshes.
>
> **⟨2⟩3.** $a_n\ge a_0>0$.
>
> **Proof.** By ⟨2⟩2, $ba_n\ge\log(\mathcal D/W_n(b))$. By (G) and ⟨2⟩1, $W_n(b)\le1+C_{\{b_*\}}e^{-(b-b_*)g}$ for $b\ge b_*$. Fix $b$ with the right side at most $\sqrt{\mathcal D}$ and use $\mathcal D>1$.
>
> **⟨2⟩QED.** The bound on the largest eigenvalue holds.
>
> **Proof.** Let $m$ be the largest even integer at most $T^2$. Then $1-1/T\le\Psi(m)\le\widehat q_{\max}^{\,(m-n)/2}\Psi(n)$ with $\Psi(n)\le C_I+1$. Raise to the power $n/(m-n)=O(1/T)$.

**⟨1⟩2.** The arrays are uniformly bounded and equicontinuous on compact subsets of $(0,\infty)^2$ for late $\ell$.

**Proof.** $F_z\le d_zF_1\le d_z\mathcal D\cdot\mathcal D^{-1}\mathcal Z_n$ and $G_w\le d_wG_1$ by T-A, so step 1 bounds all arrays. At fixed even $n$ the function $T\mapsto e^{-fnT}F_z(n,T)$ is entire and bounded in modulus by its value at $\operatorname{Re}T$. Cauchy's estimate on a disc of radius a fixed fraction of $T$ bounds $T\partial_T$. At fixed $T$ the sequence $n\mapsto e^{-fnT}G_w(n,T)$ is a limit of $\sum_i(e^{-fT}|r_i|)^n$ with $r_i$ the eigenvalues of $R_{w,M}$, hence convex on even $n$. A convex function bounded on a larger interval has bounded secant slopes inside. Apply $\mathsf C^{-1}$ for $\mathcal F_z$.

**⟨1⟩3.** Item 2 holds.

> **⟨2⟩1.** Subsequences converge, with $\mathcal G=\mathsf C\mathcal F$, and $\mathcal F_z$ has the stated list at each $x$.
>
> **Proof.** Use step 2 and Arzelà–Ascoli. Fix $x$, take even $n_\ell$ with $n_\ell/\ell\to x$. The numbers $E=\ell(n_\ell f-\lambda)$ for eigenvalues $\lambda$ of $L_{z,n_\ell}$ satisfy $\sum e^{-tE}=\mathcal F^{(\ell)}_z(n_\ell/\ell,t)$ and $E\ge-(\ell/n_\ell)a_{n_\ell}$. Their number below $E'$ is at most $e^{tE'}\mathcal F_z^{(\ell)}$, and the part of the sum over $E>E'$ is at most $e^{-tE'/2}\mathcal F_z^{(\ell)}(n_\ell/\ell,t/2)$. Extract the ordered coordinates and pass to the limit. In the joint list the minimum is $-(\ell/n_\ell)a_{n_\ell}$, simple in the unit, and other entries exceed it by at least $(\ell/n_\ell)g$.
>
> **⟨2⟩QED.** The turned lists exist.
>
> **Proof.** Fix $t$ and $T=\ell t$. Put $\eta=-\ell\log(e^{-fT}|r_i|)$ for the nonzero eigenvalues $r_i$ of $R_{w,M(T)}(T)$. By the choice of mesh $\sum e^{-x\eta}$ is within $1/T$ of $\mathcal G_w^{(\ell)}(x,t)$ at the points $x=n/\ell$, $n$ even, whose spacing tends to zero. It is convex in $x$, so it converges for every $x>0$. Its values bound each $\eta$ below and give uniform counts and tails as in ⟨2⟩1. Extract the ordered coordinates.

**⟨1⟩4.** Item 3 holds.

> **⟨2⟩1.** For $\mathcal X\in\mathfrak L$ and fixed $t$, $x\mapsto\mathcal X(x,t)$ extends holomorphically to $\operatorname{Re}x>0$ with $|\mathcal X(x,t)|\le\mathcal X(\operatorname{Re}x,t)$, and the same holds with the variables exchanged.
>
> **Proof.** Use the two exponential sums of item 2, with positive coefficients.
>
> **⟨2⟩2.** On a compact rectangle the functions in $\mathfrak L$ extend to one complex neighbourhood in both variables, holomorphically and uniformly bounded.
>
> **Proof.** Map the rectangle affinely to $[-1,1]^2$. By ⟨2⟩1 and step 1 there are $r>1$ and a bound $B$ such that in each variable separately, the other being fixed and real, the function is holomorphic with modulus at most $B$ in the ellipse with foci $\pm1$ and semiaxis sum $r$. Its Chebyshev coefficients satisfy $|c_{jk}|\le4B\min(r^{-j},r^{-k})\le4Br^{-(j+k)/2}$. The double Chebyshev series converges uniformly on the product of the ellipses with semiaxis sum $r^{1/4}$ and represents the continuous function on the square.
>
> **⟨2⟩QED.** The item follows.
>
> **Proof.** A diagonal argument shows that $\mathfrak L$ is closed, and step 2 bounds it in a compact set. $\delta_\lambda$ replaces $\ell$ by $\lambda\ell$. $\mathcal X\ge1$ by item 1. Locally uniform convergence of the uniformly bounded holomorphic extensions gives convergence of derivatives.

**⟨1⟩5.** Item 4 holds.

> **⟨2⟩1.** The first two limits hold and $S_1,S_2,\operatorname{Var}(Y')$ are bounded.
>
> **Proof.** At fixed even $n$, $X_n$ is entire in $T$ and bounded on complex discs of radius a fixed fraction of $T$ as in step 2, so $T$-derivatives converge to those of $\mathcal X(x,\cdot)$. A linear term $fnT$ does not affect $S_0=T^2\partial_T^2\log\mathcal Z_n$. In (1) all terms on the left are nonnegative, so $0\le S_m\le S_0+NT\|A\|\sin^2(\pi m/N)$, bounded for $m=1,2$. Subtracting a constant and multiplying by $N=n/2$, $\operatorname{Var}(Y')=N^2\mathcal V_{M(T)}$, which is bounded by (2).
>
> **⟨2⟩2.** At $T=T_k$ the functions $\xi\mapsto\Psi(\ell_k\xi)$ and $\xi\mapsto\Gamma(\ell_k\xi)$ converge locally uniformly on $\operatorname{Re}\xi>0$ to $\mathcal X(\xi,t)$ and $(t\partial_t\mathcal X)(\xi,t)$.
>
> **Proof.** $|\Psi(\ell_k\xi)|\le\Psi(\ell_k\operatorname{Re}\xi)$, which is bounded on compact sets by log convexity in the real variable and the values at even integers. Let $\operatorname{Re}\xi\ge\xi_0$ and take $n_1$ even with $n_1/\ell_k\to\xi_0$. By Cauchy–Schwarz
> $$
>  \sum|\kappa_i|\,\widehat q_i^{\,\ell_k\operatorname{Re}\xi/2}\le
>  \Big(\sum\kappa_i^2\widehat q_i^{\,n_1/2}\Big)^{1/2}\Psi(2\ell_k\operatorname{Re}\xi-n_1)^{1/2}.
> $$
> The first factor times $n_1/2$ is bounded, since the mean of $Y'$ at size $n_1$ is $\Gamma(n_1)/\Psi(n_1)$, which is bounded, and its variance is bounded by ⟨2⟩1 at $(n_1,T_k)$. Hence both families are normal. Their limits at the points $n/\ell_k$, $n$ even, are those stated, by the choice of mesh, ⟨2⟩1 at the sizes $n$, and continuity. These points become dense in $(0,\infty)$, which determines the holomorphic limits.
>
> **⟨2⟩QED.** The last two limits hold.
>
> **Proof.** At $\xi=n$, $\operatorname{Var}(Y)=(\xi\partial_\xi)^2\log\Psi-\xi\partial_\xi\log\Psi=\xi^2\partial_\xi^2\log\Psi$. Also $\xi\Gamma'(\xi)=\Gamma(\xi)+\Psi(\xi)\,\mathbb E(YY')$, $\mathbb E(Y')=\Gamma/\Psi$ and $\mathbb E(Y)=\xi\Psi'/\Psi$. So $\operatorname{Cov}(Y,Y')=\xi\partial_\xi(\Gamma/\Psi)-\Gamma/\Psi$. Derivatives converge by ⟨2⟩2, with $\Gamma/\Psi\to t\partial_t\varphi$.

**⟨1⟩QED.** Steps 1 and 3–5 give items 1–4.

## 5. A scalar test at one aspect

**Notation.** Let $\mathbb D=x\partial_x+t\partial_t$. For late even $n$ and $T=bn$ put
$$
 \mathcal E_n(b)=\frac{S_2-\rho S_1}{\rho-1}-2\,T\partial_T\log X_n(T)
   =\frac{S_2-\rho S_1}{\rho-1}-2b\,\big(a_n-\langle D_n\rangle_{n,bn}\big).      \tag{4}
$$
It is determined by the jointly weighted free energy of the single ring $n$, its response to modulation in the first two modes, and the bulk constant $f$. *Sampling.* Fix an even $d\ge2$ and windows $[A_j,B_j]$ with integers $1\le A_j<B_j$ and $\log(B_j/A_j)\to\infty$. Then $\sum_{n\in d\mathbb N\cap[A_j,B_j]}1/n=d^{-1}\log(B_j/A_j)+O(1)\to\infty$, so any fixed finite set of sizes and any end of fixed logarithmic width has vanishing weight. Let $\mathbb E_j$ be the average over $n\in d\mathbb N\cap[A_j,B_j]$ with weights proportional to $1/n$, omitting a fixed finite set of early sizes.

**Output D.** Assume (R), (H), (G) and fix $b>0$.

1. $\limsup_j\mathbb E_j\big[\mathbf V(n,bn)-\mathcal E_n(b)\big]\le0$. In particular $\liminf_j\mathbb E_j\mathcal E_n(b)\ge0$ always.
2. Suppose
$$
 \boxed{\ \liminf_j\ \mathbb E_j\,\mathcal E_n(b)\ \le\ 0\ }                         \tag{5}
$$
   for this one $b$, or only $\liminf_j\mathbb E_j\mathbf V(n,bn)=0$. Then there are $\ell_h\to\infty$ along which the arrays of §4 converge to a simultaneously dilation-fixed limit,
$$
 \mathcal F_z(\lambda x,\lambda t)=\mathcal F_z(x,t),\quad
 \mathcal G_w(\lambda x,\lambda t)=\mathcal G_w(x,t),\quad \alpha(x)=a/x,\quad a\ge a_0>0
$$
   for all $\lambda>0$ and all physical and turned labels. So $xE_{i,z}(x)$ and $t\eta_{i,w}(t)$ are constants with ordinary integer multiplicities.

**⟨1⟩1.** If $X^{(\ell_k)}\to\mathcal X$, $n_k/\ell_k\to x$ and $T_k/\ell_k\to t$, then with $\mathcal E$ evaluated at $(n_k,T_k)$,
$$
 \limsup_k\big[\mathbf V(n_k,T_k)-\mathcal E\big]\le(\mathbb D^2-\mathbb D)\varphi(x,t).
$$

**Proof.** By (2) for the chosen mesh, $\operatorname{Var}(Y')\le S_0+(S_2-\rho S_1)/(\rho-1)+1/T$. Expand $\mathbf V=\operatorname{Var}(Y')+2\operatorname{Cov}(Y,Y')+\operatorname{Var}(Y)$ and use C4. The limit of $\mathbf V-\mathcal E$ is at most
$$
 t^2\partial_t^2\varphi+2x\partial_xt\partial_t\varphi-2t\partial_t\varphi+x^2\partial_x^2\varphi+2t\partial_t\varphi ,
$$
and $\mathbb D^2-\mathbb D=x^2\partial_x^2+t^2\partial_t^2+2x\partial_xt\partial_t$.

**⟨1⟩2.** Item 1 holds.

> **⟨2⟩1.** Let $d_{\mathfrak L}$ metrise locally uniform convergence. For late even $n$ choose $\mathcal X_n\in\mathfrak L$ nearest to $X^{(n)}$. Then $d_{\mathfrak L}(X^{(n)},\mathcal X_n)\to0$, and $d_{\mathfrak L}(\mathcal X_{n'},\delta_{\lambda}\mathcal X_n)\to0$ whenever $n\to\infty$ and $n'/n-\lambda\to0$ with $\lambda\in[1,e]$.
>
> **Proof.** By C2 every subsequence has a further one with $X^{(n)}\to\mathcal X\in\mathfrak L$. At mesh points $X^{(n')}(x,t)=X^{(n)}(xn'/n,tn'/n)$. Use equicontinuity.
>
> **⟨2⟩2.** For continuous $\Phi:\mathfrak L\to\mathbb R$ and $\sigma\in[0,1]$, $\mathbb E_j[\Phi(\delta_{e^\sigma}\mathcal X_n)-\Phi(\mathcal X_n)]\to0$, uniformly in $\sigma$.
>
> **Proof.** By ⟨2⟩1 and uniform continuity, replace $\Phi(\delta_{e^\sigma}\mathcal X_n)$ by $\Phi(\mathcal X_{n'})$ with $n'$ the element of $d\mathbb N$ nearest $e^\sigma n$, at cost $o(1)$ uniformly in $\sigma$. The function $s\mapsto\Phi(\mathcal X_{n(s)})$, $n(s)$ nearest to $e^s$, is bounded with oscillation over $|s-s'|\le\epsilon$ at most $\omega(\epsilon)+o(1)$. Since $\log((n+d/2)/(n-d/2))=d/n+O_d(n^{-3})$, the normalised harmonic sums differ from its averages over $[\log A_j,\log B_j]$ by $o(1)$. A shift by $\sigma\le1$ changes such an average by $O(1/\log(B_j/A_j))$.
>
> **⟨2⟩3.** $\mathbb E_j\,(\mathbb D^2-\mathbb D)\varphi_n(1,b)\to0$, where $\varphi_n=\log\mathcal X_n$.
>
> **Proof.** Put $P(\mathcal X)=\varphi(1,b)$, $P_1(\mathcal X)=\mathbb D\varphi(1,b)$, $P_2(\mathcal X)=(\mathbb D^2-\mathbb D)\varphi(1,b)$, continuous by C3. Since $\frac d{d\sigma}P(\delta_{e^\sigma}\mathcal X)=P_1(\delta_{e^\sigma}\mathcal X)$, and similarly for $P_1$,
> $$
>  \int_0^1P_2(\delta_{e^\sigma}\mathcal X)\,d\sigma=P_1(\delta_e\mathcal X)-P_1(\mathcal X)-P(\delta_e\mathcal X)+P(\mathcal X).
> $$
> Average over $n$. By ⟨2⟩2 the left side is $\mathbb E_jP_2(\mathcal X_n)+o(1)$ and the right side is $o(1)$.
>
> **⟨2⟩QED.** Item 1 follows.
>
> **Proof.** By step 1, ⟨2⟩1 and compactness, $\mathbf V(n,bn)-\mathcal E_n(b)\le P_2(\mathcal X_n)+o(1)$ uniformly over late $n$. Use ⟨2⟩3 and $\mathbf V\ge0$.

**⟨1⟩3.** Under the hypothesis of item 2 there is $\ell_h\to\infty$ with $X^{(\ell_h)}\to\mathcal X=e^\varphi\in\mathfrak L$, all arrays convergent, such that for every $t>0$ there are even $n_h$ with $n_h/\ell_h\to t/b$ and $\mathbf V(n_h,bn_h)\to0$.

> **⟨2⟩1.** On a subsequence of windows $\mathbb E_j\mathbf V(n,bn)\to0$. For each integer $h\ge1$ there is $\ell_h\ge h$ with $\sum_{n\in d\mathbb N\cap[\ell_he^{-h},\ell_he^h]}n^{-1}\mathbf V(n,bn)\le1/h$.
>
> **Proof.** The first claim is item 1. $\mathbf V$ is bounded by C4. Average the displayed sum over $\ell\in d\mathbb N\cap[A_je^h,B_je^{-h}]$ with weights $1/\ell$ normalised. Exchanging sums bounds the average by $C_h\,\mathbb E_j\mathbf V$. The weight of $\ell<h$ and of early sizes vanishes as $j\to\infty$.
>
> **⟨2⟩QED.** Pass to a convergent subsequence by C2.
>
> **Proof.** For $t>0$ and $\epsilon>0$ the elements of $d\mathbb N$ in $\ell_h(t/b)[1,e^\epsilon]$ have total weight $\sum1/n\to\epsilon/d>0$. So the least value of $\mathbf V(n,bn)$ on them tends to zero. Let $\epsilon\to0$ slowly.

**⟨1⟩4.** For $t>0$ and $x>t/b$ one has $x\partial_x\mathbb D\varphi=\mathbb D\varphi$ at $(x,t)$.

> **⟨2⟩1.** With $n_h$ from step 3, $T_h=bn_h$ and even $n'_h$ with $n'_h/\ell_h\to x$, $\mathbf V(n'_h,T_h)\to0$.
>
> **Proof.** The numbers $\theta_i=\frac12(\log\widehat q_i+\kappa_i)$ depend on $T$ only, and $\mathbf V(n,T)=n^2\operatorname{Var}_{p^{(n)}}(\theta)$. Bound the variance in $p^{(n')}$ by the second moment about the mean in $p^{(n)}$. For $n'\ge n$,
> $$
>  \frac{p^{(n')}_i}{p^{(n)}_i}=\widehat q_i^{\,(n'-n)/2}\frac{\Psi(n)}{\Psi(n')}\le\frac{\Psi(n)}{\widehat q_{\max}^{\,n/2}}\le C,
> $$
> using $\Psi(n')\ge\widehat q_{\max}^{\,n'/2}$ and C1. So $\mathbf V(n',T)\le C(n'/n)^2\mathbf V(n,T)$.
>
> **⟨2⟩QED.** The equation holds.
>
> **Proof.** By Cauchy–Schwarz $\operatorname{Cov}(\Theta,Y)^2\le\mathbf V\operatorname{Var}(Y)\to0$ at $(n'_h,T_h)$. By C4 the covariance tends to $x\partial_xt\partial_t\varphi-t\partial_t\varphi+x^2\partial_x^2\varphi=x\partial_x\mathbb D\varphi-\mathbb D\varphi$.

**⟨1⟩5.** There is a continuous $\gamma$ with $\mathbb D\varphi(x,t)=x\gamma(t)$ on $(0,\infty)^2$. For each $\lambda>0$ there is $\beta_\lambda$ with $\mathcal X(\lambda x,\lambda t)=e^{x\beta_\lambda(t)}\mathcal X(x,t)$.

**Proof.** $\varphi$ is jointly real analytic by C3 and the equation of step 4 holds on a nonempty open set, so it holds everywhere. Thus $\partial_x(\mathbb D\varphi/x)=0$. Integrate $\frac{d}{d\log s}\varphi(sx,st)=sx\,\gamma(st)$ from $1$ to $\lambda$.

**⟨1⟩6.** $\mathcal X$ is dilation-fixed and $\alpha(x)=a/x$.

> **⟨2⟩1.** Let $\mathcal P=\{\sum_zd_zm_z:0\ne m\in\mathbb Z_{\ge0}^{\operatorname{Irr}Z(\mathcal C)}\}$, a countable set. For fixed $x$, $\mathcal D\mathcal X(x,t)$ and $\mathcal D\mathcal X(\lambda x,\lambda t)$ are Dirichlet series in $t$ with coefficients in $\mathcal P$ at distinct exponents. Their leading terms are $e^{t\alpha(x)}$ and $e^{t\lambda\alpha(\lambda x)}$, with coefficient one.
>
> **Proof.** C2 and $\mathcal D\mathcal X=\sum_zd_z\mathcal F_z$. The least joint exponent is simple and in the unit, with $d_1=1$.
>
> **⟨2⟩2.** $\lambda\alpha(\lambda x)=\alpha(x)$.
>
> **Proof.** Put $\delta(x)=\lambda\alpha(\lambda x)-\alpha(x)$. By step 5 and ⟨2⟩1, $x\beta_\lambda(t)=t\delta(x)+o(1)$ as $t\to\infty$ at fixed $x$. Hence $\delta(x)/x=\lim_t\beta_\lambda(t)/t$ does not depend on $x$. Since $|\delta(x)|\le2K/x$, letting $x\to\infty$ gives zero.
>
> **⟨2⟩3.** $\beta_\lambda\equiv0$.
>
> **Proof.** By ⟨2⟩1–2 the ratio $e^{x\beta_\lambda(t)}$ tends to one as $t\to\infty$. If the two series differ at $x$, then subtracting at the least differing exponent and dividing by the common leading term gives $e^{x\beta_\lambda(t)}-1\sim r_xe^{-\kappa_xt}$ with $\kappa_x>0$ and $0\ne r_x\in(\mathcal P\cup\{0\})-(\mathcal P\cup\{0\})$. Tails are controlled by the convergent sums at $t=1$. If $\beta_\lambda\not\equiv0$ the series differ at every $x>0$. From $e^{x\beta_\lambda}=(e^{\beta_\lambda})^x$ one gets $r_x=xr_1$ for all real $x>0$, an uncountable set of values in a countable set.
>
> **⟨2⟩QED.** The claim holds for the arbitrary $\lambda$. The constant is $a=\alpha(1)\ge a_0$ by C1.

**⟨1⟩7.** Each $\mathcal F_z$ and each $\mathcal G_w$ is dilation-fixed.

**Proof.** By step 6 the function $\mathcal D\mathcal X(x,x\tau)=\sum_zd_z\sum_ie^{-\tau xE_{i,z}(x)}$ of $\tau$ does not depend on $x$. By uniqueness of Dirichlet series the distinct values of $xE_{i,z}(x)$ over all $z$ form a fixed list $e_1<e_2<\cdots$ and $\sum_zd_zm_{z,j}(x)$ is constant for each $j$, where $m_{z,j}(x)$ is the multiplicity of $e_j$ in label $z$. Suppose $m_{z,i}$ is constant for $i<j$. Then $e^{\tau e_j}\big[\mathcal F_z(x,x\tau)-\sum_{i<j}m_{z,i}e^{-\tau e_i}\big]$ is continuous in $x$ and tends to $m_{z,j}(x)$ as $\tau\to\infty$, with error at most $\mathcal D\mathcal X(1,1)e^{e_j}e^{-(\tau-1)(e_{j+1}-e_j)}$ for $\tau\ge1$, uniformly in $x$. So $m_{z,j}$ is continuous and integer-valued, hence constant. This proves the claim for $\mathcal F_z$. Apply $\mathsf C$ for $\mathcal G_w$.

**⟨1⟩QED.** Step 2 is item 1. Steps 3–7 prove item 2. The lists in both orientations are constant after multiplication by $x$ or $t$ by uniqueness of the exponents.

**Corollary D′ (the two-ring overlap).** On the subsequence of windows in step 3, let $V_{n,q}:K_{1,n}\to K_{1,qn}$, $q=2,3$, send an ordered energy eigenbasis to the initial part of one on the larger ring. With $B_n$ the normalised unit Gibbs root of [PR133 §1](../rg/synthesis-check.md#1-what-one-temperature-fixes) at any fixed aspect $\beta>0$, $\mathbb E_j\big[1-\operatorname{Tr}(B_nV_{n,q}^*B_{qn}V_{n,q})\big]\to0$.

**⟨1⟩1.** For each $h$, the fraction by harmonic weight of $\ell$ in the window with $\sum_{n\in d\mathbb N\cap[\ell e^{-h},\ell e^h]}n^{-1}\mathbf V(n,bn)>1/h$ tends to zero.

**Proof.** The average bound in D step 3 ⟨2⟩1 and Markov's inequality.

**⟨1⟩QED.** The claim holds.

**Proof.** The loss lies in $[0,1]$. If its averages did not tend to zero, step 1 would give sizes $\ell_h\to\infty$ satisfying the bound in D step 3 ⟨2⟩1 with loss at least some $\delta>0$. By D steps 3–7 a subsequence of these $\ell_h$ has a dilation-fixed limit. The ordered unit lists of $D_n$ at $n=\ell_h$ and $q\ell_h$ then have the same coordinate limits, with heat tails uniformly small by C1. So $\operatorname{Tr}(B_nV^*B_{qn}V)=\sum_i e^{-\beta(\lambda_i+\lambda'_i)/2}(Z_nZ_{qn})^{-1/2}\to1$, a contradiction.

## 6. Two vacuum numbers

**Notation.** Let $\Omega_n$ be the unit ground vector. Put $E_n(w)=n\sum_Jw_J(h_{2J-1}+h_{2J})=-n\,\ell[w]$ and
$$
 s_{m,n}=\big\|D_n^{-1/2}E_n(w_m)\Omega_n\big\|^2,\qquad
 \boxed{\ c_n=\frac{s_{2,n}-\rho_Ns_{1,n}}{\rho_N-1}\ },\qquad a_n=n(\Lambda_n-nf).
$$
$E_n(w_m)\Omega_n$ is orthogonal to $\Omega_n$ by translation. Up to a factor, $s_{m,n}$ is the second-order lowering of the ground energy when the interaction is modulated by $1+\varepsilon w_m$. Call $c_n$ the stress amplitude and $a_n$ the Casimir amplitude of the ring.

**Output E.** Assume (R), (H), (G). Put $g_-=\liminf_n(\text{second joint eigenvalue of }D_n)$, $a_+=\limsup_na_n$ over even sizes.

1. For every $0<g'<g_-$ there is $C$ with, for all $b\ge1$ and all $n\ge n_0(g')$,
$$
 \big|\mathcal E_n(b)-2b(c_n-a_n)\big|\le C(1+b)e^{-g'b} .                          \tag{6}
$$
2. For every sampling, $\liminf_j\mathbb E_j(c_n-a_n)\ge0$.
3. If $a_+<g_-$ and
$$
 \boxed{\ \liminf_j\ \mathbb E_j\,(c_n-a_n)\ \le\ 0\ }                               \tag{7}
$$
   then the conclusion of D2 holds, in all physical and turned labels and at all levels.

**⟨1⟩1.** There are $\kappa,C_1$, independent of $n$, with $\pm E_n(w_m)\le\kappa(D_n+C_1)$ for $m=1,2$ on the joint space.

**Proof.** Put $t_{2J-1}=t_{2J}=1+\varepsilon w_m(J)$ with $|\varepsilon|=1/(2\sqrt2)$ in PR10 (2). The mean is one and $t_j\ge1/2$. The left side is $D_n+\varepsilon E_n(w_m)$. On the right $(\sqrt{t_j}-\sqrt{t_{j-1}})^2\le\frac12(t_j-t_{j-1})^2$, and $n\sum_J(w_m(J)-w_m(J-1))^2=8N^2\sin^2(\pi m/N)\le8\pi^2m^2$. Use both signs.

**⟨1⟩2.** Item 1 holds.

> **⟨2⟩1.** For $b\ge1$, $S_m=\mathcal N_m''(0)/\mathcal N_m(0)$ with $\mathcal N_m(\varepsilon)=\sum_zd_z\operatorname{Tr}e^{-b(D_n+\varepsilon E_n(w_m))}$, and with $Q_0=1-|\Omega_n\rangle\langle\Omega_n|$
> $$
>  \mathcal N_m''(0)=2b\,\big\langle E_n(w_m)\Omega_n,\,D_n^{-1}(1-e^{-bD_n})E_n(w_m)\Omega_n\big\rangle+\mathcal R_m,
> $$
> $\mathcal R_m\ge0$ being the second derivative at zero of $\mathcal N_{Q}(\varepsilon)=\sum_zd_z\operatorname{Tr}_{Q_0K_z}e^{-b(D_n+\varepsilon Q_0E_n(w_m)Q_0)}$.
>
> **Proof.** $T\ell[w]=-bE_n(w)$, whose mean in $\langle\cdot\rangle_{n,T}$ vanishes. Write the second derivative as $b^2\int_0^1ds\sum_zd_z\operatorname{Tr}(e^{-bsD}Ee^{-b(1-s)D}E)$ and split both intermediate sums by $\Omega_n$ and $Q_0$. The ground–ground term vanishes. The two mixed terms are equal and integrate to the first expression, since $d_1=1$.
>
> **⟨2⟩2.** $0\le\mathcal R_m\le Ce^{-g'b}$ for $b\ge1$, uniformly at late sizes.
>
> **Proof.** Let $g'<g''<g_-$. For complex $\varepsilon$ with $\kappa|\varepsilon|\le\eta<1/2$, $|\operatorname{Tr}e^{-b(D+\varepsilon E)}|\le\operatorname{Tr}e^{-b(D+\operatorname{Re}\varepsilon\,E)}$ by the product formula and Hölder's inequality for Schatten norms. Step 1 compressed to $Q_0$ bounds this by $e^{b\eta C_1}\sum_zd_z\operatorname{Tr}_{Q_0K_z}e^{-b(1-\eta)D_n}$. For $b(1-\eta)\ge1$ this is at most $e^{b\eta C_1-(b(1-\eta)-1)g''}W_n(1)$. Choose $\eta$ with $(1-\eta)g''-\eta C_1>g'$ and use Cauchy's estimate at radius $\eta/\kappa$. For the remaining bounded range of $b$ enlarge $C$, using $\mathcal N_Q(\varepsilon)\le e^{b\eta C_1}W_n(b/2)$.
>
> **⟨2⟩3.** $s_{m,n}$ is bounded and $|S_m-2bs_{m,n}|\le C(1+b)e^{-g'b}$.
>
> **Proof.** $1\le\mathcal N_m(0)=W_n(b)\le1+Ce^{-g'b}$. By ⟨2⟩1, $2bs_{m,n}(1-e^{-bg''})\le\mathcal N_m''(0)\le2bs_{m,n}+Ce^{-g'b}$ at late sizes. At $b=1$, C4 bounds $S_m$, hence $s_{m,n}$.
>
> **⟨2⟩QED.** Equation (6) holds.
>
> **Proof.** In (4), $0\le\langle D_n\rangle_{n,bn}\le W_n(b)^{-1}\sum_zd_z\operatorname{Tr}D_ne^{-bD_n}\le Ce^{-g'b}$ for $b\ge1$. Combine with ⟨2⟩3 for $m=1,2$ and $\rho-1\ge\rho_5-1>0$.

**⟨1⟩3.** Item 2 holds.

**Proof.** By D1 and (6), $2b\liminf_j\mathbb E_j(c_n-a_n)\ge-C(1+b)e^{-g'b}$ for every $b\ge1$. Divide by $2b$ and let $b\to\infty$.

**⟨1⟩4.** Item 3 holds.

> **⟨2⟩1.** Fix $a_+<a'<g'<g_-$ and an integer $q\ge1$. For late $n_0\in d\mathbb N$ let $n$ be the element of $d\mathbb N$ nearest $n_0/q$, the smaller in case of a tie, and $T=n_0$. Then
> $$
>  \mathbf V(n_0,n_0)\le C\,q^2e^{qa'}\,\mathbf V(n,n_0),
> $$
> with $C$ independent of $q$ and $n_0\ge n_1(q)$.
>
> **Proof.** By D step 4 ⟨2⟩1, $\mathbf V(n_0,T)\le(n_0/n)^2\Psi(n)\widehat q_{\max}^{\,-n/2}\,\mathbf V(n,T)$ at $T=n_0$, all with one mesh $M(T)$. By C1 and the choice of mesh, $\Psi(n)\widehat q_{\max}^{\,-n/2}\le2X_n(T)=2\mathcal D^{-1}e^{(T/n)a_n}W_n(T/n)$ at late sizes, and $T/n\to q$.
>
> **⟨2⟩2.** On a subsequence of windows independent of $q$, $\limsup_j\mathbb E_j\mathbf V(n,n_0)\le C(1+q)e^{-g'q}$, where $\mathbb E_j$ averages over $n_0$ and $n=n(n_0)$.
>
> **Proof.** Take windows realising (7). By D step 1 and compactness, $\mathbf V(n,n_0)\le\mathcal E(n,n_0)+P_2^{(q)}(\mathcal X_n)+o(1)$, with $P_2^{(q)}(\mathcal X)=(\mathbb D^2-\mathbb D)\varphi(1,q)$ and $n_0/n\to q$. By (6) at aspect $n_0/n=q+O(1/n)$ and boundedness of $c_n-a_n$, $\mathcal E(n,n_0)\le2q(c_n-a_n)+C(1+q)e^{-g'q}+o(1)$. Each $n$ is the image of exactly $q$ values $n_0=qn+O(qd)$, of total weight $n^{-1}(1+O(1/n))$. So for bounded functions of $n$ the average over $n_0$ equals the harmonic average over $n\in[A_j/q,B_j/q]$, and hence over $[A_j,B_j]$, up to $o(1)$. Use (7) and D step 2 ⟨2⟩3.
>
> **⟨2⟩QED.** The conclusion follows.
>
> **Proof.** By the two substeps $\limsup_j\mathbb E_j\mathbf V(n_0,n_0)\le Cq^2(1+q)e^{-(g'-a')q}$ for every $q$ on one subsequence of windows. Let $q\to\infty$. Then D2 applies at aspect one in its second form.

**⟨1⟩QED.** Steps 2–4 prove E.

**Output F.** Under (R), (H), (G), for every sampling $\liminf_j\mathbb E_js_{2,n}\ge3\liminf_j\mathbb E_ja_n\ge3a_0>0$, with $a_0$ from C1. The second energy mode therefore acts nontrivially on the vacuum, in this inverse-energy norm, on average over scales.

**⟨1⟩QED.** The bound holds.

**Proof.** $s_{2,n}=(\rho-1)c_n+\rho s_{1,n}\ge(\rho-1)c_n$ with $\rho-1\to3$ and $c_n$ bounded. Apply E2 and C1.

## 7. What the test means, and what it leaves open

**Comparison with the two-ring tests.** [SC1](../rg/synthesis-check.md#1-what-one-temperature-fixes) and [D2](../rg/dilation-check.md#d2-a-signed-trial-test-using-only-the-physical-unit-ring) need isometries between rings of different sizes. Conditions (5) and (7) need none. They imply the averaged overlap by D′, on the harmonic windows selected there and, for (7), with $a_+<g_-$. Only one direction must be shown, since the opposite inequality is automatic. The averages are over scale. The conclusion concerns an actual limit of actual rings with ordinary integer spectra.

**The gap condition in E.** Suppose that the whole schedule of even sizes has one limit with equal speeds, central charge $c$ on both rays and lowest nonzero scaling dimension $\Delta$ over **all** labels, in the usual normalisation. Then $a_+<g_-$ reads $\Delta>c/12$. This is for orientation. Neither E nor its proof uses it. When the condition fails use the thermal test (5).

**Unequal speeds.** Let two systems with the same $n$ each satisfy §1 with a simple ground, and act on a tensor product with the sum of the interactions. Then $\log\mathcal Z_n[v]$, hence $S_m$, $s_{m,n}$, $c_n$ and $a_n$, are sums. So the test adds over decoupled systems and does not compare their speeds. The gap comparison has to be checked for the product separately, and no passing example with unequal speeds is supplied. The common-speed test of PR1 (III) remains separate work.

**What is not controlled.** Empty nonunit lists are possible. No statement is made about local preparation, limits of energy modes on excited states, a common speed, charged transport, marked operations, or the closed height inclusion. The fixed interaction selected from a category remains to be found.

**The remaining question.** At the common mesh of §4, D reduces the drift to the variance of $\Theta$, the change with $T$ of the turned spectrum in units of $1/T$. *Conjecture.* For a finite-range interaction with (R), (H), (G) the logarithmic mean of $\mathbf V(n,bn)$ vanishes. The condition is sufficient for D2. [Part II](vacuum.md) concerns the vacuum response on most logarithmic scales below the ring size. Relating that response to this finite-mesh Gibbs variance is open and probably needs locality in time. Beyond PR10, (H) and (G), the argument above uses only spectral positivity. The existence of a differentiable continuum turned generator is itself open.

## 8. Diagnostics

These are sanity checks of signs and normalisations. They are not evidence for the open conjecture.

- Identity (1) was compared with full diagonalisation for $\mathcal C=\mathrm{Vec}$, $u=\mathbb C^2$, which lies outside the condition $\mathcal D>1$ of §1 but tests the algebra, on twelve sites, $m=1$, for a uniform and a nonuniform pair $A,B$ with (R). Both sides agree to $5\cdot10^{-5}$, the error of the finite differences used for $\mathcal C(l)$.
- For the free hopping chain, $a_n=0.52360$ and $c_n=0.57344,0.55757,0.53834,0.52892,0.52535,0.52414$ at $N=5,10,20,40,80,160$. Numerically $s_1$ approaches $0.774$ and $s_2$ approaches $4.668$. The combination $c_n$ removes a term proportional to $\sin^2(\pi m/N)$ exactly.
- With bond strengths alternately changed by the factors $1\pm0.02$ one finds $c_n-a_n=0.12,0.18,0.25,0.24,0.13$ at $N=5,10,20,40,80$. The excess is positive at these sizes. (H) and (G) in their joint uniform form are not claimed for this family.
- The spin-half Heisenberg chain on twenty sites has $a_n=0.829$, $c_n=0.929$ and scaled gap $4.36$. This is one finite size.
