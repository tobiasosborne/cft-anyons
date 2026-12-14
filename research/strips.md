# Strip semigroups and ordered products of generators

*Status. S1, S2 and S2′ passed [independent review](reviews/strips.md) on 14 December 2026. The estimates are hypotheses. Establishing them for a categorical lattice model remains open.*

## Question

Each mesh carries exact Euclidean strip semigroups and there is no covariance under spatial refinement. What weak compatibility between meshes makes the compressed semigroups converge, produces limiting generators, and makes ordered products of generators converge on a dense set, as one needs to pass to commutators of Koo–Saleur modes? Does control of powers of individual generators suffice? S2 gives a negative answer at order two. It leaves higher orders open.

## 1. Setting and hypotheses

**Data.** Unital $*$-embeddings $\alpha_{m,n}\colon\mathcal A_n\to\mathcal A_m$ with $\alpha_{l,m}\alpha_{m,n}=\alpha_{l,n}$ and states $\rho_n=\rho_m\circ\alpha_{m,n}$. Let $(H_n,\pi_n,\Omega_n)$ be the GNS triple of $\rho_n$. Then $V_{m,n}[a]=[\alpha_{m,n}a]$ is an isometry, $V_{l,m}V_{m,n}=V_{l,n}$, and $H=\varinjlim H_n$ comes with isometries $J_n\colon H_n\to H$ obeying $J_mV_{m,n}=J_n$ and $J_n^*J_n=I$. The projections $P_n=J_nJ_n^*$ increase strongly to $I$. Let $D\subset\bigcup_nJ_nH_n$ be a dense linear subspace. For $\xi\in D$ there is $n(\xi)$ with $\xi\in J_nH_n$ for $n\ge n(\xi)$, and then $\xi_n:=J_n^*\xi$ satisfies $\xi_{n+1}=V_{n+1,n}\xi_n$ and $\|\xi_n\|=\|\xi\|$. For $a\in\mathcal A_k$ and $n\ge k$ the operators $\pi_n(\alpha_{n,k}a)$ define a bounded $\pi(a)$ on $H$ with $\pi(a)J_n=J_n\pi_n(\alpha_{n,k}a)$. Hence $J_n\pi_n(\alpha_{n,k}a)J_n^*=\pi(a)P_n\to\pi(a)$ strongly.

**Strips.** Fix an index set $\mathcal P$ of tested positive profiles. For $p\in\mathcal P$ and each $n$ let $A_{n,p}\ge0$ be self-adjoint on $H_n$ and put $S_{n,p}(t)=e^{-tA_{n,p}}$. Write
$$R_{n,p}(t)=I-S_{n,p}(t),\qquad \Delta_{n,p}(h)=R_{n,p}(h)/h,\qquad X_{n,p}=J_nS_{n,p}(1)J_n^*.$$
Then $0\le R\le I$ and $\Delta_{n,p}(h)=(1-e^{-hA_{n,p}})/h\le A_{n,p}$.

**Hypothesis (M).** For $p\in\mathcal P$ and $\xi\in D$,
$$\sum_{n\ge n(\xi)}\big\|\big(S_{n+1,p}(1)V_{n+1,n}-V_{n+1,n}S_{n,p}(1)\big)\xi_n\big\|<\infty .$$
A sufficient local form takes $h_n=1/N_n$ with $N_n\in\mathbb N$ and writes $T=S_{n+1,p}(h_n)$, $T'=S_{n,p}(h_n)$, $V=V_{n+1,n}$. By the semigroup law and $\|T\|\le1$,
$$\big\|(T^{N_n}V-VT'^{N_n})\xi_n\big\|\le\sum_{r=0}^{N_n-1}\big\|(TV-VT')T'^{\,r}\xi_n\big\|,$$
so summability of the right side over $n$ gives (M).

**Hypothesis ($\mathrm J_K$).** Let $K\ge1$. For every word $w=p_1\cdots p_k$ in $\mathcal P$ of length $1\le k\le K$, every slot $i\le k$, every $\xi\in D$ and every $h=2^{-j}$ with $j\ge0$,
$$\big\|R_{p_1}(\tfrac h2)\cdots R_{p_{i-1}}(\tfrac h2)\,R_{p_i}(\tfrac h2)^2\,R_{p_{i+1}}(h)\cdots R_{p_k}(h)\,\xi_n\big\|\le h^k\,b_{w,i,\xi}(j)$$
for all $n\ge n(\xi)$, with $\sum_jb_{w,i,\xi}(j)<\infty$. The index $n$ is suppressed on $R_{n,p}$. A Hölder bound $\le C\,h^{k+\eta}$ with $\eta>0$ suffices, taking $b(j)=C2^{-j\eta}$. Squared norms here are $\langle\xi_n,W^*W\xi_n\rangle$ with $W$ a product of the $R$'s, so they expand as signed sums of bounded strip amplitudes $\langle\xi_n,S\cdots S\,\xi_n\rangle$ and the hypothesis asserts a cancellation in that sum.

**Optional hypothesis (G).** $\langle\Omega_n,S_{n,p}(1)\Omega_n\rangle\to1$, with $\Omega=J_n\Omega_n\in D$.

## 2. References

- van Luijk, Stottmeister, Werner, [Convergence of dynamics on inductive systems of Banach spaces](https://arxiv.org/abs/2306.16063), for general convergence criteria on inductive systems. Cited for context only. Theorem 27 concerns dynamics on inductive systems. Here the aim is product convergence on specified lifts.
- Osborne and Stottmeister, [Conformal field theory from lattice fermions](https://arxiv.org/abs/2107.13834). Theorem 4.11 gives strong convergence of Koo–Saleur approximants on a common core for free fermions, with the momentum cutoff. See the [source study](oar.md).

## 3. Results

**Lemma L1 (graph).** Let $A\ge0$ be self-adjoint, $h_j\downarrow0$, $x_j\to x$ and $\frac1{h_j}(I-e^{-h_jA})x_j\to y$. Then $x\in\operatorname{Dom}A$ and $Ax=y$.

*Proof.* Put $B_j=(I-e^{-h_jA})/h_j$, a bounded self-adjoint operator. For $z\in\operatorname{Dom}A$ one has $B_jz\to Az$ by dominated convergence, because $0\le(1-e^{-h\lambda})/h\le\lambda$ and the quotient tends to $\lambda$. Hence $\langle z,y\rangle=\lim\langle z,B_jx_j\rangle=\lim\langle B_jz,x_j\rangle=\langle Az,x\rangle$. So $x\in\operatorname{Dom}A^*=\operatorname{Dom}A$ and $Ax=y$. $\square$

**Lemma L2 (secant telescoping).** For any self-adjoint $A\ge0$, with $R(t)=I-e^{-tA}$,
$$\frac{R(h/2)}{h/2}-\frac{R(h)}{h}=\frac{R(h/2)^2}{h}.$$
*Proof.* $R(h)=R(h/2)\big(2I-R(h/2)\big)$. $\square$

Consequently, for a word $w$ and $\xi\in D$, set $h_j=2^{-j}$ and
$$Y_{n,w,j}=\Delta_{p_1}(h_j)\cdots\Delta_{p_k}(h_j)\,\xi_n .$$
Replacing the factors $\Delta_{p_i}(h_j)$ by $\Delta_{p_i}(h_{j+1})$ one slot at a time from left to right, and using L2 in slot $i$ with $\Delta(h/2)=2R(h/2)/h$ on the $i-1$ factors to its left, gives
$$\|Y_{n,w,j+1}-Y_{n,w,j}\|\le\sum_{i=1}^k2^{i-1}b_{w,i,\xi}(j).$$
Hence, uniformly in $n\ge n(\xi)$ and for $j'\ge j$,
$$\|Y_{n,w,j'}-Y_{n,w,j}\|\le E_{w,\xi}(j):=\sum_{i=1}^k2^{i-1}\sum_{\ell\ge j}b_{w,i,\xi}(\ell)\xrightarrow[j\to\infty]{}0 .\tag{T}$$
If all $b_{w,i,\xi}\le b$ then $E\le(2^k-1)\sum_{\ell\ge j}b(\ell)$.

**Theorem S1.** Assume (M) for every $p\in\mathcal P$ and ($\mathrm J_K$). Then the following hold.

1. For every $p$ the limit $X_p=\lim_nX_{n,p}$ exists strongly, with $0\le X_p\le I$ and $\ker X_p=0$. Put $A_p=-\log X_p$, a self-adjoint operator $\ge0$ with $e^{-sA_p}=X_p^s$.
2. For every $\zeta\in H$ and $T>0$,
$$\sup_{0\le s\le T}\|(J_nS_{n,p}(s)J_n^*-e^{-sA_p})\zeta\|\to0,\qquad \sup_{|t|\le T}\|(J_ne^{itA_{n,p}}J_n^*-e^{itA_p})\zeta\|\to0 .$$
3. For every word $w=p_1\cdots p_k$ with $k\le K$ and every $\xi\in D$, $\xi_n\in\operatorname{Dom}(A_{n,p_1}\cdots A_{n,p_k})$ for $n\ge n(\xi)$ and $\xi\in\operatorname{Dom}(A_{p_1}\cdots A_{p_k})$. Moreover $J_nA_{n,p_1}\cdots A_{n,p_k}\xi_n\to A_{p_1}\cdots A_{p_k}\xi$ in norm. Explicitly, with $Y_{w,j}=\lim_nJ_nY_{n,w,j}$ as in Step 5,
$$\|J_nA_{n,w}\xi_n-A_w\xi\|\le2E_{w,\xi}(j)+\|J_nY_{n,w,j}-Y_{w,j}\|,$$
and the last term tends to $0$ as $n\to\infty$ for each fixed $j$.
4. For $a\in\mathcal A_k$ the compressed Heisenberg dynamics converges strongly, $J_ne^{itA_{n,p}}\pi_n(\alpha_{n,k}a)e^{-itA_{n,p}}J_n^*\to e^{itA_p}\pi(a)e^{-itA_p}$, locally uniformly in $t$.
5. Under (G) for $p$, $A_p\Omega=0$.
6. Let $\Lambda_n=\sum_wc_{n,w}A_{n,w}$ and $\Lambda'_n=\sum_{w'}c'_{n,w'}A_{n,w'}$ be finite sums over words of length $\le2$ with $c_{n,w}\to c_w$ and $c'_{n,w'}\to c'_{w'}$. If $K\ge4$ then $J_n[\Lambda_n,\Lambda_n']\xi_n\to\sum c_wc'_{w'}(A_wA_{w'}-A_{w'}A_w)\xi$ for $\xi\in D$.

*Proof.*

*Step 1 (limit of $X$).* For $\xi\in D$ and $n\ge n(\xi)$, $J_{n+1}^*\xi=V\xi_n$ and $J_{n+1}V=J_n$ give
$$(X_{n+1,p}-X_{n,p})\xi=J_{n+1}\big(S_{n+1,p}(1)V-VS_{n,p}(1)\big)\xi_n .$$
By (M) the sequence $X_{n,p}\xi$ is Cauchy. The $X_{n,p}$ are positive contractions and $D$ is dense, so $X_{n,p}\to X_p$ strongly with $0\le X_p\le I$.

*Step 2 (compressed calculus).* Since $J_n^*J_n=I$, $(J_nSJ_n^*)^m=J_nS^mJ_n^*$. So for $f\in C[0,1]$ with $f(0)=0$ one has $J_nf(S_{n,p}(1))J_n^*=f(X_{n,p})$, by uniform polynomial approximation without constant term. Bounded strongly convergent sequences have strongly convergent products, so $f(X_{n,p})\to f(X_p)$ strongly. In particular $J_nS_{n,p}(t)J_n^*=X_{n,p}^t\to X_p^t$ for $t>0$.

*Step 3 (first-order bound and $\ker X_p=0$).* Take $k=1$. By L2, (T) shows $\|\Delta(2^{-j})\xi_n\|\le\|\Delta(1)\xi_n\|+\sum_\ell b(\ell)\le C_\xi$, so $\|R_{n,p}(h)\xi_n\|\le C_\xi h$ for dyadic $h$ and $n\ge n(\xi)$. Since $\|J_nR_{n,p}(h)\xi_n\|=\|(P_n-X_{n,p}^h)\xi\|$, the limit gives $\|(I-X_p^h)\xi\|\le C_\xi h$. Let $Q$ be the projection onto $\ker X_p$. Then $Q(I-X_p^h)=Q$, so $\|Q\xi\|\le C_\xi h\to0$. Thus $Q\xi=0$ on the dense set $D$ and $Q=0$.

*Step 4 (semigroup and unitary convergence).* Let $g$ be continuous on $(0,1]$ with $|g|\le1$. Take $\chi_\delta$ continuous with $\chi_\delta=1$ on $[0,\delta]$, $\chi_\delta=0$ on $[2\delta,1]$ and $0\le\chi_\delta\le1$, and put $\psi_\delta=(1-\chi_\delta)g$ extended by $0$ at $0$, so $\psi_\delta\in C[0,1]$. Then
$$J_ng(S_{n,p}(1))J_n^*=\psi_\delta(X_{n,p})+J_n(\chi_\delta g)(S_{n,p}(1))J_n^*,$$
and the last term has norm on $\zeta$ at most $\|\chi_\delta(X_{n,p})\zeta\|$. Indeed, $|g|\le1$ and $J_n\chi_\delta(S_{n,p}(1))^2J_n^*=\chi_\delta(X_{n,p})^2-(I-P_n)$ by applying Step 2 to $1-\chi_\delta^2$. Because $\ker X_p=0$, $g(X_p)$ is defined and $\|\chi_\delta g(X_p)\zeta\|\le\|\chi_\delta(X_p)\zeta\|$. By Step 2, $\limsup_n\|(J_ng(S_{n,p}(1))J_n^*-g(X_p))\zeta\|\le2\|\chi_\delta(X_p)\zeta\|$, which tends to $0$ as $\delta\downarrow0$ because $\chi_\delta(X_p)\to1_{\{0\}}(X_p)=0$ strongly. For the time families take $g_s(x)=x^s$ with $s\in[0,T]$ and $g_t(x)=x^{-it}$ with $|t|\le T$. The maps $s\mapsto\psi_{\delta}$ and $t\mapsto\psi_\delta$ are norm continuous into $C[0,1]$ because $(1-\chi_\delta)$ vanishes near $0$. Their images are norm compact, so Step 2 holds uniformly over them, while the $\chi_\delta$ term is uniform since $|g|\le1$. At $s=0$ the compressed operator is $P_n\to I$ and the limit is $I$ because $\ker X_p=0$.

*Step 5 (fixed $j$).* Inserting $J_n^*J_n=I$ between factors,
$$J_nY_{n,w,j}=\prod_{i}\Delta^{\rm c}_{n,p_i}(h_j)\,\xi,\qquad \Delta^{\rm c}_{n,p}(h)=J_n\Delta_{n,p}(h)J_n^*=\frac{P_n-X_{n,p}^h}{h}.$$
Each factor has norm $\le1/h$ and converges strongly to $\Delta_p(h)=(I-X_p^h)/h=(1-e^{-hA_p})/h$. So $J_nY_{n,w,j}\to Y_{w,j}:=\Delta_{p_1}(h_j)\cdots\Delta_{p_k}(h_j)\xi$ for each fixed $j$.

*Step 6 (identification as true ordered products).* Letting $n\to\infty$ in (T) gives $\|Y_{w,j'}-Y_{w,j}\|\le E_{w,\xi}(j)$. Fix $n\ge n(\xi)$ and induct on suffixes $s=p_i\cdots p_k$. Note that every suffix is a word of length $\le K$. For $s=p_k$ apply L1 with $A=A_{n,p_k}$, $x_j=\xi_n$ and $y=\lim_jY_{n,s,j}$, which exists by (T). For a longer suffix $s=p_is'$ one has $Y_{n,s,j}=\Delta_{n,p_i}(h_j)Y_{n,s',j}$ with $Y_{n,s',j}\to A_{n,s'}\xi_n$ by the inductive step, so L1 applies with $x_j=Y_{n,s',j}$. This proves $\xi_n\in\operatorname{Dom}A_{n,w}$ and $\|A_{n,w}\xi_n-Y_{n,w,j}\|\le E_{w,\xi}(j)$. The identical induction at the limit, using $Y_{w,j}$ and $A_{p}$, gives $\xi\in\operatorname{Dom}A_w$ and $\|A_w\xi-Y_{w,j}\|\le E_{w,\xi}(j)$. The triangle inequality through $J_nY_{n,w,j}$ and $Y_{w,j}$ yields the bound in item 3, and Step 5 sends its last term to $0$.

*Step 7 (observables and ground).* The compression of a triple product is the product of compressions because $J_n^*J_n=I$, so
$$J_ne^{itA_{n,p}}\pi_n(\alpha_{n,k}a)e^{-itA_{n,p}}J_n^*=\big(J_ne^{itA_{n,p}}J_n^*\big)\,\pi(a)P_n\,\big(J_ne^{-itA_{n,p}}J_n^*\big).$$
Write the three factors as $U_n(t),M_n,U_n(-t)$ with respective limits $U(t),M,U(-t)$. On a vector $\zeta$ the difference is
$$
U_n(t)M_n(U_n(-t)-U(-t))\zeta+
U_n(t)(M_n-M)U(-t)\zeta+
(U_n(t)-U(t))MU(-t)\zeta .
$$
Step 4 bounds the first term uniformly for $|t|\le T$. For the others the two vector families $U(-t)\zeta$ and $MU(-t)\zeta$ are norm compact on that interval. Finite nets and the uniform operator bounds extend strong convergence from each fixed vector to these compact sets, still uniformly in time. Under (G), $\langle\Omega,X_p\Omega\rangle=\lim\langle\Omega_n,S_{n,p}(1)\Omega_n\rangle=1$. Since $X_p\le I$ this forces $X_p\Omega=\Omega$ and hence $A_p\Omega=0$.

*Step 8 (brackets).* Expand $[\Lambda_n,\Lambda_n']\xi_n$ as a finite combination of $A_{n,ww'}\xi_n$ and $A_{n,w'w}\xi_n$ with words of length $\le4$. Item 3 gives each term and the coefficients converge. $\square$

**Proposition S2 (obstruction).** Diagonal control does not suffice. There is an identity refinement with bounded positive Hamiltonians, an exact vacuum, a dense $D$ and two profiles $p\ne q$ for which (M) holds for both and ($\mathrm J_2$) holds for all words in a single profile, yet $[A_{n,p},A_{n,q}]\xi_n$ has no strong limit for some $\xi\in D$.

*Construction.* Let $H$ have orthonormal basis $\Omega,\psi,u_j,v_j$ for $j\ge1$, and let $D$ be the finite span. Put $\mathcal A_n=B(H)$, $\alpha_{m,n}=\mathrm{id}$ and $\rho_n=\langle\Omega,\cdot\,\Omega\rangle$. The GNS space is $H$ itself with $J_n=I$, $P_n=I$ and $\xi_n=\xi$. Write $\varepsilon=2^{-n}$, $u=u_n$, $v=v_n$, $P(z)=|z\rangle\langle z|$ unnormalised, $w=\psi+v-\varepsilon u$ and
$$A=\varepsilon^{-2}P(u)+\varepsilon P(\psi+v),\qquad B=\varepsilon^{-2}P(u+\varepsilon v)+\varepsilon P(w),\qquad H_n(a,b)=aA+bB,\ a,b\ge0 .$$
Profiles are pairs $(a,b)$ and $A_{n,(a,b)}=H_n(a,b)$. All of these annihilate $\Omega$, so $\Omega$ is an exact vacuum.

*Computation.* Using $\langle u,\psi+v\rangle=0$, $\langle u+\varepsilon v,\psi\rangle=0$, $\langle u+\varepsilon v,w\rangle=0$, $\|\psi+v\|^2=2$, $\|w\|^2=2+\varepsilon^2$, $\langle u,w\rangle=-\varepsilon$ and $\langle u+\varepsilon v,\psi+v\rangle=\varepsilon$,
$$A\psi=\varepsilon(\psi+v),\quad B\psi=\varepsilon w,\quad A^2\psi=2\varepsilon^2(\psi+v),\quad B^2\psi=(2+\varepsilon^2)\varepsilon^2w,$$
$$AB\psi=-u+2\varepsilon^2(\psi+v),\qquad BA\psi=u+\varepsilon v+2\varepsilon^2w .$$
The terms in $u$ cancel in the anticommutator, so $H_n^2\psi=a^2A^2\psi+ab(AB+BA)\psi+b^2B^2\psi=O(\varepsilon)$ and $H_n\psi=O(\varepsilon)$. Since $\|H_n\|=O(\varepsilon^{-2})$,
$$\|H_n^{5/2}\psi\|\le\|H_n\|^{1/2}\|H_n^2\psi\|=O(1),\qquad \|H_n^{3/2}\psi\|\le\|H_n\|^{1/2}\|H_n\psi\|=O(1),$$
for fixed $(a,b)$. For fixed $\xi\in D$ and $n$ larger than every $u_j,v_j$ index in its support, $H_n\xi=\langle\psi,\xi\rangle H_n\psi$ and $R(t)\xi=\langle\psi,\xi\rangle R(t)\psi$, because the other basis vectors lie in the kernel of all operators involved.

*Verification of hypotheses.* From $0\le1-e^{-x}\le\min(x,1)$ and $\min(x,1)^m\le x^{m-1/2}$ for $m\ge1$ and $x\ge0$ one gets, for a single profile with $H=H_n(a,b)$ and the spectral calculus,
$$\|R(h/2)^2\psi\|\le(h/2)^{3/2}\|H^{3/2}\psi\|,\qquad \|R(h/2)^2R(h)\psi\|,\ \|R(h/2)R(h/2)^2\psi\|\le h^{5/2}\|H^{5/2}\psi\| .$$
These are the diagonal tests $k=1,2$ with $\eta=\tfrac12$. For the finitely many $n$ meeting the support of a fixed $\xi$, enlarge the constants by the maximum of $\|H_n^{k+1/2}\xi\|$ over those indices. Each $H_n$ is bounded. For (M), $\|(e^{-H_{n+1}}-e^{-H_n})\psi\|\le\|H_{n+1}\psi\|+\|H_n\psi\|=O(2^{-n})$ is summable. Moreover $\|(I-e^{-H_n})\xi\|\le\|H_n\xi\|\to0$, so $X_p=I$ and $A_p=0$ for every profile.

*Failure of the commutator.* $[H_n(1,1),H_n(1,2)]=[A+B,A+2B]=[A,B]$ and
$$[A,B]\psi=AB\psi-BA\psi=-2u-\varepsilon v+2\varepsilon^3u,$$
whose norm tends to $2$ while it tends weakly to $0$. So there is no strong limit. $\square$

**Corollary S2′ (by contrapositive of S1).** In this example ($\mathrm J_2$) must fail for some mixed word in the two profiles, because otherwise item 3 of S1 would make $J_n[A_{n,p},A_{n,q}]\xi_n$ converge. For the single-profile cubic term, put $H=H_n(a,b)$. From the displayed products,
$$H^2\psi=ab\varepsilon v+\varepsilon^2\big(c_1(\psi+v)+c_2w\big),\qquad c_1,c_2=O(1).$$
Since $Bv=\varepsilon^{-1}u+v+\varepsilon w$, we have $Hv=b\varepsilon^{-1}u+O(1)$. Both $H(\psi+v)$ and $Hw$ are $O(\varepsilon^{-1})$, using $Aw=2\varepsilon(\psi+v)-\varepsilon^{-1}u$ and $Bw=\varepsilon(2+\varepsilon^2)w$. Thus $H_n^3\psi=ab^2u_n+O(\varepsilon)$. So $\|H_n^3\psi\|\to ab^2\ne0=\|A_p^3\psi\|$ for $a,b>0$, and ($\mathrm J_3$) fails even for the single profile $(a,b)$. Whether diagonal bounds to every order suffice is left open here.

## 4. Limitations and open claims

- (M) and ($\mathrm J_K$) are hypotheses on the lattice data. They are not verified for any lattice model, in particular not for Levin–Wen strips, and the note does not say how they might be derived from a sewing rule.
- ($\mathrm J_K$) is a uniform-in-$n$ domain regularity of the vectors $\xi_n$ for ordered words in the generators. Diagonal bounds of order two alone are insufficient by S2. The [review](reviews/strips.md) gives a fixed diagonal generator for which convergence holds even though $\mathrm{J}_1$ fails.
- Open. A mechanism that makes the Hölder rate hold for mixed words, for instance a local Euclidean quasi-commutation of strips with different profiles.
- The limit $A_p$ is the unique operator determined by $X_p$. The note does not show that $A_p$ is locally generated, that it depends on $p$ in a controlled way, or that $A_p$ for different $p$ combine to an energy density.
- No invariant core is produced. $A_w\xi$ need not lie in $D$ and the products defined here are only those applied directly to $D$.
- No claim of locality, Haag duality, Virasoro relations, central terms or sector structure. Item 6 gives convergence of bracket expressions on $D$ and nothing more.
- Item 4 concerns compressed conjugation only. It does not say that the limit conjugation preserves a local algebra.
- S2 is a counterexample to sufficiency of diagonal bounds. It claims no geometric locality and no relation to a critical model. Its limit generators vanish.
