# Spin and degeneracy of free hopping round a puncture

*15 December 2026. W26. The proof idea is from the coordinating agent's brief. Opus 5.5 checked the sources, tried to break the argument, repaired it and wrote this study. A second review by Sonnet 5.5 is in the [review](reviews/hopping-spin.md). It rechecked the cited pages of Ng and Schauenburg and the spin arithmetic, weakened the claim that every root occurs and renamed the embeddings $\Xi_n$ to free the letter $J$ for the spin.*

**Question.** In free hopping on $Y=1\oplus B$ round a central puncture ([W11](hopping.md)), the fusion word is inert and only the bend $C$ of the word feels the rotation. How are the eigenvalues of $C$ distributed, and what does this do to the rescaled spectrum and to any scaling limit of the heat?

**Answer in brief.** Every $p$th root of $\theta_z$ is an eigenvalue of $C$ of multiplicity $\dim M_p/p+O_{\mathcal C}(d^{p/2})$, uniformly in the puncture, the root and $p$. So a root is guaranteed to occur once $\dim M_p/p$ exceeds the error. This holds for every root, every puncture and all large $p$ in half-$E_8$, and is not claimed for small $p$ or for other categories. The traces of $C$ are equivariant indicators of Ng and Schauenburg, and their modular equivariance reduces each one to a fusion count of length $\gcd(p,r)\le p/2$. At half filling a twist of the Fermi sea then gives every fixed spin a rescaled energy of order $J^2/p^2$ with multiplicity $m_{\lambda_J}$, exponential in $p$ whenever $\dim M_p\ge\kappa d^p$ as in half-$E_8$. So no isometric embedding into one Hilbert space carries the heat in norm on the full spaces to a heat with finite low-energy multiplicity. Where such vectors survive in norm with heat and rotation linked, a limit with positive chiral energies forces spin zero. These statements concern the free hopping dynamics only.

## 1. Setting

Take $\mathcal C$, (S), the simple puncture $z=(a,e)\in Z(\mathcal C)$, the bend $L_X$ and $U=L_Y^{-1}$ as in [A1](annulus-lattice.md). Let $B$ be a simple self-dual object with $d=d_B>1$ and $Y=1\oplus B$. Put $M_p=\mathrm{Hom}(a,B^{\otimes p})$ and $C=C_{z,p}=L_B^{-1}$ on $M_p$, so $C^p=\theta_z=e^{2\pi is_z}$ by W11.1. For $\lambda^p=\theta_z$ let $m_\lambda=\dim\ker(C-\lambda)$.

Let $X_k$, $k\in\hat\Gamma$, be the simple objects of $Z(\mathcal C)$ with dimensions $d_k$, and put $D_{\mathcal C}=\sum_kd_k$, $\dim\mathcal C=\sum_cd_c^2$ over simples of $\mathcal C$ and $N_k(V)=\dim\mathrm{Hom}(F X_k,V)$. Let $\rho$ be the canonical modular representation of $Z(\mathcal C)$, with $s\mapsto S/\dim\mathcal C$ and $t\mapsto T$ acting on the Grothendieck algebra by $s[X_j]=\frac1{\dim\mathcal C}\sum_iS_{ij}[X_i]$ and $t[X_j]=\omega_j[X_j]$ ([NS](https://arxiv.org/pdf/0806.2493v3#page=8), p. 8 and (5.1) on [p. 20](https://arxiv.org/pdf/0806.2493v3#page=20)). Write $\rho(g)[X_j]=\sum_i\rho(g)_{ij}[X_i]$ and $\tilde g=jgj^{-1}$ with $j=\mathrm{diag}(1,-1)$ ((5.2), p. 20). Put $c_{\mathcal C}=\sup_{g,i,j}|\rho(g)_{ij}|$.

For hopping take W11.3 with $t_j=-1$ and $v_j=0$, so $H=d\Gamma_p(h)\otimes1$ on each block $(p,\lambda)$ with $h=-(s_\gamma+s_\gamma^*)$ and $\gamma=(-1)^{p-1}\lambda$. Let $n=4L$ and put
$$E_n=-2\csc\frac\pi n,\qquad K_n=\frac n{4\pi}(H-E_n).$$
This is $D_{z,n}$ of A2 with velocity $v=2$ whenever $E_n$ is the neutral ground energy (item 5c).

## 2. Results

**W26.** Under §1, with $p\ge1$ and $z$ simple, the following hold.

1. *Traces.* For $r\in\mathbb Z$ let $h=\gcd(p,r)$, with $h=p$ at $r=0$, and let $g\in SL_2(\mathbb Z)$ have first row $(p/h,r/h)$. Then
$$\mathrm{Tr}\,C^{-r}=\nu^z_{p,r}(B)=\sum_k\rho(\tilde g)_{kz}\,N_k(B^{\otimes h}).$$
2. *Exact count.* $m_\lambda=\frac1p\sum_{r=0}^{p-1}\lambda^r\,\mathrm{Tr}\,C^{-r}$.
3. *Equidistribution.* $c_{\mathcal C}<\infty$, and for every $z$, $p$ and $\lambda$ with $\lambda^p=\theta_z$
$$\Big|m_\lambda-\frac{\dim M_p}p\Big|\le c_{\mathcal C}D_{\mathcal C}\Big(\epsilon_p\frac{d^{p/2}}p+d^{p/3}\Big),\qquad\epsilon_p=\tfrac{1+(-1)^p}2 .$$
4. *Size.* $\dim M_p\le d_z d^p$. For even $p$, $\dim\mathrm{Hom}(1,B^{\otimes p})\ge d^p/\dim\mathcal C$. If $M_r\ne0$ then $\dim M_{r+2i}\ge d^{2i}/\dim\mathcal C$ for all $i\ge0$. For half-$E_8$ with $B=x$, $\dim M_p\ge d^{p-4}/\dim\mathcal C$ for every simple $z$ of the centre and every $p\ge4$. With item 3, $m_\lambda\ge1$ whenever $\dim M_p>c_{\mathcal C}D_{\mathcal C}(\epsilon_pd^{p/2}+p\,d^{p/3})$. For half-$E_8$ this holds for every simple $z$ and every $\lambda$ once $p\ge p_0(\mathcal C)$, with $p_0$ depending on $\mathcal C$ alone.
5. *Hopping.* Let $n=4L$, $p=n/2$, $J\in s_z+\mathbb Z$ and $\lambda_J=e^{2\pi iJ/p}$, so $\gamma=-\lambda_J$.
   - (a) $H\ge E_n$ on $K_{z,n}$ for every simple $z$, every occupation and every block.
   - (b) Let $\Phi_J=\bigwedge_{t=-p/2}^{p/2-1}\varphi_{q_t}$ with $q_t=t+\frac12+\frac Jp$. Every $\Phi_J\otimes m$ with $m\in M_{p,\lambda_J}$ obeys $U=e^{2\pi iJ/n}$, $H=-2\csc\frac\pi n\cos\frac{2\pi J}{pn}$ and
$$K_n=\frac n\pi\csc\frac\pi n\,\sin^2\frac{2\pi J}{n^2}\in\Big[0,\frac{2\pi J^2}{n^2}\Big],\qquad n^2K_n\to4J^2 .$$
     These vectors span a space of dimension $m_{\lambda_J}$.
   - (c) $H=E_n$ occurs only if $\theta_z=1$, only in block $(n/2,1)$ and only on $\Phi_0\otimes M_{n/2,1}$. For neutral $z$ the ground energy is $E_n$ exactly when $m_1\ne0$ at $p=n/2$, and then the ground space has dimension $m_1=\frac1p\sum_{r<p}\nu_{p,r}(B)$.
6. *No norm limit on the full spaces.* Suppose $m_{\lambda_J}\to\infty$ along $p=n/2$ for some $J\in s_z+\mathbb Z$. This holds for every $J$ whenever $\dim M_p\ge\kappa d^p$ along even $p$, in particular for every $z$ in half-$E_8$. Let $\Xi_n\colon K_{z,n}\to\mathcal H$ be isometries and $T\ge0$ a contraction on $\mathcal H$ whose spectral projection on $(\nu,1]$ has finite rank for some $\nu<1$. Then for every $t>0$
$$\liminf_n\big\|\Xi_n^*T\Xi_n-e^{-tK_n}\big\|\ge1-\nu .$$
   If $T$ is compact the distance tends to $1$. The same holds for $\|\Xi_ne^{-tK_n}\Xi_n^*-P_nTP_n\|$ with $P_n=\Xi_n\Xi_n^*$, which has the same norm.
7. *Nonzero spin does not survive.* Let $D,P$ be commuting self-adjoint operators on $\mathcal H$ with $D\ge|P|$, that is $L_0=\frac12(D+P)\ge0$ and $\bar L_0=\frac12(D-P)\ge0$. Suppose that for one $t>0$, $\Xi_ne^{-tK_n}\Xi_n^*\to e^{-tD}$ weakly, and for one sequence of integers $l_n$ with $2\pi l_n/n\to\phi$, $\Xi_nU^{l_n}\Xi_n^*\to e^{i\phi P}$ weakly. Let $\psi_n\in K_{z,n}$ be unit vectors with $U\psi_n=e^{2\pi iJ/n}\psi_n$ and $\langle\psi_n,K_n\psi_n\rangle\to0$. If $e^{i\phi J}\ne1$ then no subsequence of $\Xi_n\psi_n$ converges in norm.

## 3. Proofs

**Step 1 (item 1).** Step 4 of A1 identifies $L_X$ with $E^{(m,1)}_{z,X}$ of [NS, p. 10](https://arxiv.org/pdf/0806.2493v3#page=10). With $X=B$ and $m=p$, Lemma 2.5, (2.4) on [p. 11](https://arxiv.org/pdf/0806.2493v3#page=11), gives $E^{(p,l)}=(E^{(p,1)})^l$ for all $l\in\mathbb Z$ since $p\ne0$. So $C^{-r}=L_B^r=E^{(p,r)}_{z,B}$, and by (2.1) on p. 10 and Definition 5.1 on [p. 20](https://arxiv.org/pdf/0806.2493v3#page=20) its trace is $\nu^z_{p,r}(B)=I_B((p,r),[z])$. Now $(p,r)=(h,0)g$, and Theorem 5.4 on [p. 21](https://arxiv.org/pdf/0806.2493v3#page=21) gives $I_B((h,0)g,[z])=I_B((h,0),\tilde g[z])$, which is linear in the second slot. Finally $E^{(h,0)}_{w,B}$ is the identity, because $D_{w,0}$ and $J_{h,0}$ are built from $\mathrm{db}_0$ and $\mathrm{ev}_0$ (pp. [9](https://arxiv.org/pdf/0806.2493v3#page=9)–10). So $I_B((h,0),[X_k])=N_k(B^{\otimes h})$. The same follows from Lemma 5.3(ii) on p. 20 and $\nu^X_{1,0}(V)=\dim\mathrm{Hom}(X,V)$ in the proof of Corollary 5.5 on [p. 23](https://arxiv.org/pdf/0806.2493v3#page=23). NS work over an algebraically closed field of characteristic zero (§1.3, [p. 6](https://arxiv.org/pdf/0806.2493v3#page=6)), here $\mathbb C$. $\square$

**Step 2 (item 2).** On the $\mu$-eigenspace of $C$ the operator $\frac1p\sum_{r<p}\lambda^rC^{-r}$ is $\frac1p\sum_{r<p}(\lambda/\mu)^r$. Since $\mu^p=\lambda^p=\theta_z$ the ratio is a $p$th root of unity, so this is $1$ if $\mu=\lambda$ and $0$ otherwise. Take the trace. $\square$

**Step 3 (item 3).** By Theorem 6.7 on [p. 29](https://arxiv.org/pdf/0806.2493v3#page=29) the kernel of $\rho$ contains $\Gamma(N)$, $N$ the Frobenius–Schur exponent. So the image of $\rho$ is a quotient of $SL_2(\mathbb Z/N)$, finite, and $c_{\mathcal C}<\infty$. For a simple $c$ of $\mathcal C$, $d_V\ge N_c(V)d_c$ and $d_c\ge1$, so for $Fw=\bigoplus_cn_cc$
$$\dim\mathrm{Hom}(Fw,V)=\sum_cn_cN_c(V)\le d_V\sum_cn_c\le d_wd_V .$$
Item 1 then gives $|\mathrm{Tr}\,C^{-r}|\le c_{\mathcal C}D_{\mathcal C}\,d^{\gcd(p,r)}$. The term $r=0$ is $\dim M_p$. For $0<r<p$ write $\gcd(p,r)=p/e$ with $e\ge2$ and $e\mid p$. Exactly $\varphi(e)$ such $r$ have this gcd, $e=2$ occurs only for even $p$ with $\varphi(2)=1$, and $\sum_{e\mid p}\varphi(e)=p$. Hence $\sum_{0<r<p}d^{\gcd(p,r)}\le\epsilon_pd^{p/2}+p\,d^{p/3}$. Divide by $p$ and use item 2. $\square$

**Step 4 (item 4).** The upper bound is the display of Step 3 with $V=B^{\otimes p}$. Since $B$ is self-dual, $\mathrm{Hom}(1,B^{\otimes q}B^{\otimes q})\cong\mathrm{End}(B^{\otimes q})$, of dimension $\sum_cN_c(B^{\otimes q})^2$. By Cauchy–Schwarz $d^q=\sum_cN_c(B^{\otimes q})d_c\le(\sum_cN_c^2)^{1/2}(\dim\mathcal C)^{1/2}$, which gives the even bound. For padding, the map $f\otimes g\mapsto f\otimes g$ from $M_r\otimes\mathrm{Hom}(1,B^{\otimes2i})$ to $M_{r+2i}$ is injective. Indeed, if $g_1,\dots,g_l$ are independent, pick $g_j'\colon B^{\otimes2i}\to1$ with $g_j'g_l=\delta_{jl}$, possible since the trace form is nondegenerate, and apply $1\otimes g_j'$. For half-$E_8$, $x^3=1+3x+3y+t$ contains every simple, and $x\subset x^2$ gives $x^{\otimes(q-1)}\subset x^{\otimes q}$ for $q\ge2$. Take a simple $c\subset a$, so $c\subset x^{\otimes3}$. Padding by $q=p-3$ gives $\dim M_p\ge\dim\mathrm{Hom}(1,x^{\otimes q})$, which is at least $d^{q}/\dim\mathcal C$ for even $q$ and at least $d^{q-1}/\dim\mathcal C$ for odd $q\ge3$. At $p=4$, $x^{\otimes4}$ contains every simple, so $\dim M_4\ge1$. $\square$

**Step 5 (item 5).** By W11.5, $s_\gamma\varphi_q=e^{2\pi iq/n}\varphi_q$ for $q\in\alpha+\mathbb Z$ with $e^{2\pi i\alpha}=\gamma$, so $h\varphi_q=-2\cos(2\pi q/n)\varphi_q$. Since $p$ is even, $\gamma=-\lambda_J=e^{2\pi i(\frac12+J/p)}$ and the $q_t$ are $p$ labels in $\alpha+\mathbb Z$, distinct mod $n$. Write $q_t=u+J/p$ with $u$ running over the half-integers in $(-p/2,p/2)$. Then $\sum q_t=J$, and W11.2 gives $U=e^{2\pi iJ/n}$. Further
$$\sum_te^{2\pi iq_t/n}=e^{2\pi iJ/(pn)}\sum_ue^{2\pi iu/n}=e^{2\pi iJ/(pn)}\frac{\sin(\pi p/n)}{\sin(\pi/n)}=e^{2\pi iJ/(pn)}\csc\frac\pi n,$$
since $p/n=\frac12$. This is the energy in (b). Then $1-\cos x=2\sin^2\frac x2$ with $x=4\pi J/n^2$ gives $K_n$, and $\sin y\ge2y/\pi$ on $[0,\pi/2]$ gives $\csc\frac\pi n\le\frac n2$ and the upper bound.

For (a), take any block $(p',\lambda)$ and any set $Q$ of $p'$ labels. Its energy is $-2\,\mathrm{Re}\,w$ with $w=\sum_{q\in Q}v_q$ and $v_q=e^{2\pi iq/n}$. Let $\hat u=w/|w|$ if $w\ne0$. Then $|w|=\sum_Q\mathrm{Re}(\bar{\hat u}v_q)\le\sum_{\rm all}(\mathrm{Re}\,\bar{\hat u}v_q)_+$. The $n$ points $v_q$ are equally spaced and $n$ is even, so they form $n/2$ antipodal pairs. Hence the positive part comes from $n/2$ consecutive points, up to points with zero projection. Their sum is $e^{i\psi}\csc\frac\pi n$ with $\psi$ the mid-angle of the arc, so $|w|\le\csc\frac\pi n$ and $-2\,\mathrm{Re}\,w\ge E_n$. The empty block has $H=0$.

For (c), equality forces $\psi=\arg\hat u$, $Q$ equal to the arc and $\hat u=1$. The points then sit at angles $\pm\frac\pi n,\pm\frac{3\pi}n,\dots$, none on the boundary, so $\gamma=-1$, $p'=n/2$ and $Q$ is the symmetric half-integer set. Then $\lambda=(-1)^{p'-1}\gamma=1$ since $n/2$ is even, and $\theta_z=\gamma^{p'}=1$. Item 2 at $\lambda=1$ gives the dimension. $\square$

**Step 6 (item 6).** Let $\mu_k(\cdot)$ list eigenvalues in decreasing order with multiplicity, extended by min–max. By (b), $e^{-tK_n}$ has at least $R_n=m_{\lambda_J}$ eigenvalues at least $e^{-2\pi tJ^2/n^2}$. Let $R$ be the rank of the spectral projection of $T$ on $(\nu,1]$, so $\mu_{R+1}(T)\le\nu$. For an isometry, min–max gives $\mu_k(\Xi_n^*T\Xi_n)\le\mu_k(T)$. Once $R_n>R$, Weyl's inequality $|\mu_k(A)-\mu_k(A')|\le\|A-A'\|$ on $K_{z,n}$ gives
$$\|\Xi_n^*T\Xi_n-e^{-tK_n}\|\ge e^{-2\pi tJ^2/n^2}-\nu .$$
If $T$ is compact every $\nu>0$ is allowed, and the distance of two positive contractions is at most $1$. Finally $\|\Xi_nA\Xi_n^*\|=\|A\|$ for an isometry, and $\Xi_n(e^{-tK_n}-\Xi_n^*T\Xi_n)\Xi_n^*=\Xi_ne^{-tK_n}\Xi_n^*-P_nTP_n$. For half-$E_8$, items 3 and 4 give $m_{\lambda_J}\ge\frac{2d^{n/2-4}}{n\dim\mathcal C}-c_{\mathcal C}D_{\mathcal C}(d^{n/4}+d^{n/6})\to\infty$. $\square$

**Step 7 (item 7).** Suppose $\Xi_n\psi_n\to\psi$ along a subsequence, so $\|\psi\|=1$. Then $\|\Xi_n^*\psi-\psi_n\|=\|\Xi_n^*(\psi-\Xi_n\psi_n)\|\to0$. For contractions $X_n$ on $K_{z,n}$ this gives $\langle\psi,\Xi_nX_n\Xi_n^*\psi\rangle-\langle\psi_n,X_n\psi_n\rangle\to0$. With $X_n=e^{-tK_n}$, Jensen's inequality for the convex function $e^{-tx}$ gives $1\ge\langle\psi_n,e^{-tK_n}\psi_n\rangle\ge e^{-t\langle\psi_n,K_n\psi_n\rangle}\to1$, so $\langle\psi,e^{-tD}\psi\rangle=1$. As $e^{-tD}$ is a contraction, $e^{-tD}\psi=\psi$ and $D\psi=0$. The joint spectral measure of $\psi$ lies in $\{D=0\}\cap\{D\ge|P|\}=\{(0,0)\}$, so $P\psi=0$ and $\langle\psi,e^{i\phi P}\psi\rangle=1$. With $X_n=U^{l_n}$ the same limit equals $\lim e^{2\pi il_nJ/n}=e^{i\phi J}\ne1$, a contradiction. $\square$

## 4. Scope

- *Occurrence of a root.* Items 3 and 4 give $m_\lambda\ge1$ only where the lower bound beats the error. For small $p$, for a puncture with $M_p=0$ for all $p$ of one parity, as can happen when $B$ lies in a graded component, and for categories without a lower bound, occurrence of a given root is not claimed.
- *Strong convergence is not excluded.* Item 6 is about norm convergence on the whole of $K_{z,n}$. Strong or weak limits do not see packets that escape. If part of $\Xi_n$ maps into $\overline{\rm span}\{e_k\colon k\ge N_n\}$ for an orthonormal basis of a separable $\mathcal H$ and $N_n\to\infty$, that part contributes nothing to any strong limit of $\Xi_nX_n\Xi_n^*$ with $\sup\|X_n\|<\infty$. So exponentially many near-zero vectors can be parked there. This is the mechanism of lost heat in [W21](fermi-dynamics.md).
- *Hypotheses of item 6.* Only the target heat is constrained, by a finite-rank projection near $1$. A limit with an infinitely degenerate vacuum, or no compactness, is not excluded. Approximate isometries reduce to isometries by polar decomposition at cost $O(\|\Xi_n^*\Xi_n-1\|)$. No coherence between different $\Xi_n$ is assumed.
- *Hypotheses of item 7.* One heat time and one rotation angle with $e^{i\phi J}\ne1$ suffice. Both limits are weak. Positivity $D\ge|P|$ is an assumption on the limit, not proved for any lattice model. Item 7 says nothing about spin zero, and it does not require every puncture, or every vector, to survive.
- *Selected subsectors.* Compressing to subspaces of bounded dimension, for instance one vector per block, avoids item 6. Item 7 still applies to every surviving vector of nonzero spin.
- *Other dynamics.* Everything here is for the free hopping $H$ of W11.3, which never reads the fusion word. Terms acting on words, the cup Hamiltonians of [G3](vacuum-circle.md) and [G5](alternating.md), and inhomogeneous couplings are not covered. The mechanism is the inert multiplicity $M_{p,\lambda}$, which the twist $\lambda_J$ splits only at energy $J^2/p^2$.
- *Comparison with $d=1$.* For an invertible $B$, $\dim M_p\le1$ and there is no degeneracy. This is the setting of [W22](fermi-routing.md), where the heat converges in norm on the full limit. W26 shows that this cannot persist when $d>1$ under the same dynamics.
- *Annulus.* With the bond $b(-1)$ and $v=2$, $K_n$ is $D_{z,n}$ of A2 when the neutral ground energy is $E_n$. Then $\mathrm{Tr}\,e^{-tK_n}\ge m_{\lambda_J}e^{-2\pi tJ^2/n^2}\to\infty$ for every $t>0$, so the annulus traces of this dynamics diverge. The tests of [A3](annulus-test.md) and [A6](annulus-fields.md) use fixed finite columns and are untouched. A prepared vector of nonzero spin may pass a two-width survival test at finite $n$, but by item 7 such low-energy weight cannot persist in norm in a limit that satisfies the hypotheses of item 7. So for this dynamics a pass at nonzero spin would not carry over to such a limit.
- *Orientation.* If $L_B$ were $E^{(p,-1)}$ instead, $r$ would become $-r$ on the right of item 1. Items 2–7 would be unchanged.
- *Unitarity.* For unitary $\mathcal C$ one expects $\rho$ to be unitary, giving $c_{\mathcal C}\le1$. No source was checked for this and it is not used.

## Diagnostics

Scratch scripts, not committed.

- *Item 1 on $\mathrm{Rep}(S_3)$.* $B$ is the two-dimensional irrep, $d=2$. The eight simples $(k,\pi)$ of $Z(\mathrm{Rep}\,S_3)$ were realised as $\mathrm{Hom}_{C(k)}(\pi,V^{\otimes p})$ with the bend given by the cyclic shift composed with $k^{\pm1}$ on the moved strand. The modular data came from the standard $D(G)$ formulas, with $(ST)^3=S^2$ and $S^4=1$ confirmed. For all eight $z$, $p\le7$ and $0\le r<p$, the trace formula of item 1 matched the direct traces to rounding for one consistent orientation and failed for the other.
- *Items 2–3.* For the same data and $p\le12$, every $m_\lambda$ from item 2 was a nonnegative integer and $\sum_\lambda m_\lambda=\dim M_p$. The image of $\rho$ has 72 elements and $c_{\mathcal C}=1$, $D_{\mathcal C}=16$. The largest deviation $|m_\lambda-\dim M_p/p|$ was $7.08$ at $p=12$, against the bound $341$.
- *Item 4.* For half-$E_8$, $x^{\otimes3}=(1,3,3,1)$ in the basis $(1,x,y,t)$ and $\dim\mathrm{Hom}(1,x^{\otimes p})\,\dim\mathcal C/d^p\to1$, already $1.0002$ at $p=12$.
- *Item 5.* For $n=8,12,16$ and $\alpha$ on a grid of 401 points, the least sum of one-body energies over all subsets is at least $E_n$, with equality only at $\alpha=\frac12$ and $n/2$ particles. For $s_z\in\{0,0.4,0.6\}$ and $m\in\{-1,0,1,2\}$ the filled vectors are eigenvectors with the energies and rotation phases of (b).

The orbital calculations do not test items 6 and 7.

### Exact check on the running example

The [integer regression](../tests/test_half_e8.py) uses the [branching table](half-e8-lifts.md) and [twists](half-e8-channel.md). For $h\mid p$ the neutral trace $\mathrm{Tr}\,C^{-h}$ is the indicator $\nu_{p/h}(x^h)$ by [Ng–Schauenburg, Proposition 2.8](https://arxiv.org/pdf/0806.2493v3#page=12). Their [indicator formula, Theorem 4.1](https://arxiv.org/pdf/math/0601012v3#page=10) evaluates this as
$$\frac{1}{\dim\mathcal C}\sum_z d_z\,\theta_z^{p/h}\,\dim\mathrm{Hom}(Fz,x^h).$$
The test clears the denominator and works modulo the thirtieth cyclotomic polynomial. At $p=4$ the traces for $h=1,2,4$ are $1,3,3$. At $p=8$ the traces for $h=1,2,4,8$ are $1,3,23,167$. Powers with the same gcd give Galois conjugates of these integers and hence agree. Item 2 gives the multiplicities of $+1,-1$ as $(2,1)$ and $(25,24)$. In particular the neutral free ground ranks on eight and sixteen sites are $2$ and $25$. These counts assume the stated double data.

## Open

- Explicit multiplicities for other punctures and spin labels of half-$E_8$.
- The [paired Hamiltonian](dimer-spectrum.md) lifts the neutral degeneracy. What happens to nontrivial punctures under an interaction?
- A version of item 7 at spin zero, bounding how many orthonormal ground vectors can survive.

## References

- [NS] S.-H. Ng and P. Schauenburg, *Congruence subgroups and generalized Frobenius–Schur indicators*, [arXiv:0806.2493v3](https://arxiv.org/pdf/0806.2493v3). Canonical modular representation on [p. 8](https://arxiv.org/pdf/0806.2493v3#page=8). $D_{X,l}$, $J_{m,l}$ on [p. 9](https://arxiv.org/pdf/0806.2493v3#page=9). $E^{(m,l)}_{X,V}$ and (2.1) on [p. 10](https://arxiv.org/pdf/0806.2493v3#page=10). Lemma 2.5, (2.4) on [p. 11](https://arxiv.org/pdf/0806.2493v3#page=11). Lemma 2.7, (2.6) and Proposition 2.8 on [p. 12](https://arxiv.org/pdf/0806.2493v3#page=12). Definition 5.1, (5.1)–(5.3) and Lemma 5.3 on [p. 20](https://arxiv.org/pdf/0806.2493v3#page=20). Theorem 5.4 on [p. 21](https://arxiv.org/pdf/0806.2493v3#page=21). Corollary 5.5 on [p. 23](https://arxiv.org/pdf/0806.2493v3#page=23). Theorem 6.7 on [p. 29](https://arxiv.org/pdf/0806.2493v3#page=29).
- [A1, A2](annulus-lattice.md), with the identification $L_X=E^{(m,1)}$ in Step 4 of A1. [W11](hopping.md) items 1–3 and 5.
- [W21](fermi-dynamics.md), [W22](fermi-routing.md), [A3, A4](annulus-test.md).
- Min–max, Weyl's inequality, Jensen's inequality and Cauchy–Schwarz are standard. No source was consulted.
