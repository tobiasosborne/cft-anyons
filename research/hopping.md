# Hopping on the punctured ring

*14 December 2026. [Independent review](reviews/hopping.md). Argument by GPT-6.3 Astra, refereed, repaired and written up by Opus 5.5, reread by a second Opus pass and by Sonnet 5.5. Registered as W11.*

**Question.** Hard-core particles of one occupied summand hop on a ring around a central puncture. Does the rotation of [A1](annulus-lattice.md) make nearest-neighbour hopping an exactly free problem sector by sector, and does that give wavelet maps between rings of any sizes $N\le M$ with controlled error? Is a braiding needed?

**Answer in brief.** Yes (W11). The rotation moves positions one step and leaves the fusion word alone, except that a particle leaving the last slot bends round the puncture. That bend $C$ obeys $C^p=\theta_z$. On each eigenspace of $C$ the rotation is the $p$th exterior power of a one-site shift with seam factor $\gamma=(-1)^{p-1}\lambda$, and any oriented hopping is $d\Gamma_p$ of a twisted one-body matrix. So exterior powers of scalar isometries, chosen per twist, give composable isometries between ring sizes with error at most $p$ times the one-body error. They are Hilbert-space maps, not local refinements. For the rescaled lattice Laplacian $n^2(2-s_\gamma-s_\gamma^*)$ an explicit nested Fourier injection, which is global, carries low modes and filled lowest orbitals exactly, with energies converging at rate $n^{-2}$ at fixed $p$. Only the half-braiding of the puncture enters, at the periodic seam. No braiding of $\mathcal C$ is used.

## 1. Setting

Take $\mathcal C$, the standard solutions (S), the puncture $z=(a,e)$, the bend $L_X$ and $U=L_Y^{-1}$ exactly as in §1 of [A1](annulus-lattice.md). Let $Y=1\oplus B$ for a nonzero object $B$, with isometries $i_0\colon1\to Y$, $i_B\colon B\to Y$ and $i_0i_0^*+i_Bi_B^*=1_Y$. Put
$$K_{z,n}=\mathrm{Hom}(a,Y^{\otimes n}),\qquad M_p=\mathrm{Hom}(a,B^{\otimes p}),\qquad\langle f,g\rangle=\mathrm{Tr}_a(f^*g).$$
The case $a=1$, $e=1$ is the ordinary ring. For $J=\{j_1<\dots<j_p\}\subset\{1,\dots,n\}$ let $\iota_J\colon B^{\otimes p}\to Y^{\otimes n}$ place $i_B$ at $J$ and $i_0$ elsewhere. The $\iota_J$ are isometries with orthogonal ranges summing to $1$, so
$$K_{z,n}\cong\bigoplus_{p=0}^n\Lambda^p\mathbb C^n\otimes M_p,\qquad\iota_Jm\leftrightarrow e_{j_1}\wedge\dots\wedge e_{j_p}\otimes m .$$
This records ordered positions. No statistics is attached to the word $m$, which is inert as in [W10](anyon-bank.md). Define the *right bend* $C_{z,p}=L_B^{-1}$ on $M_p=\mathrm{Hom}(a,B\cdot B^{\otimes(p-1)})=\mathrm{Hom}(a,B^{\otimes(p-1)}\cdot B)$.

For $\gamma\in U(1)$ let $s_\gamma$ on $\mathbb C^n$ be $s_\gamma e_j=e_{j+1}$ for $j<n$ and $s_\gamma e_n=\gamma e_1$. For a one-body $h$ let $d\Gamma_p(h)$ be its second quantisation on $\Lambda^p\mathbb C^n$.

## 2. Results

**W11.** Let $z$ be simple with $\theta_z=\omega_z1_a$, and $n\ge1$.

1. *Rotation.* $U(\iota_Jm)=\iota_{J+1}m$ if $n\notin J$, and $U(\iota_Jm)=\iota_{\{1\}\cup(J\setminus n)+1}\,C_{z,p}m$ if $n\in J$. Each $C_{z,p}$ is unitary with $C_{z,p}^p=\omega_z$, so $M_p=\bigoplus_{\lambda^p=\omega_z}M_{p,\lambda}$. On $p=0$, $U=1$, and $\omega_z=1$ whenever $M_0=\mathrm{Hom}(a,1)\ne0$.
2. *Blocks.* On $\Lambda^p\mathbb C^n\otimes M_{p,\lambda}$, $p\ge1$, $U=\Lambda^p(s_\gamma)\otimes1$ with $\gamma=(-1)^{p-1}\lambda$. Then $\gamma^p=\omega_z$, and a wedge of $s_\gamma$-eigenvectors with labels $q_i\in\alpha+\mathbb Z$, $e^{2\pi i\alpha}=\gamma$, has $U$-eigenvalue $e^{2\pi i\sum q_i/n}$ with $\sum q_i\in s_z+\mathbb Z$.
3. *Hopping.* Let $n\ge2$, $t_1,\dots,t_n\in\mathbb C$ and $v_1,\dots,v_n\in\mathbb R$. Let $b(t)=t\,(i_0\otimes i_B)(i_B\otimes i_0)^*+\bar t\,(i_B\otimes i_0)(i_0\otimes i_B)^*\in\mathrm{End}(Y^{\otimes2})$ and $\nu=i_Bi_B^*$. Put $H=\sum_{j=1}^nU^{j-1}(b(t_j)\otimes1)U^{1-j}+\sum_jv_j\nu_j$. On every block $(p,\lambda)$,
$$H=d\Gamma_p(h_n^\gamma)\otimes1,\qquad h_n^\gamma=\sum_jv_j|j\rangle\langle j|+\sum_{j<n}\big(t_j|j{+}1\rangle\langle j|+\text{h.c.}\big)+\big(\gamma t_n|1\rangle\langle n|+\text{h.c.}\big).$$
The terms with $j<n$ are plain postcompositions. The seam term is the transported gate. At $n=2$ the bond $(1,2)$ and the seam bond act on the same pair and the displayed entries add.
4. *Isometries between sizes.* Let $1\le N\le M$ and pick for each $\gamma$ a scalar isometry $S_\gamma\colon\mathbb C^N\to\mathbb C^M$. Put $V=\bigoplus_{p\le N,\lambda}\Lambda^pS_{\gamma(p,\lambda)}\otimes1_{M_{p,\lambda}}$ and $V=1$ on $p=0$. Then $V\colon K_{z,N}\to K_{z,M}$ is an isometry, composites of such maps are again of this form with $S$ composed per twist, and
$$K_{z,M}\ominus VK_{z,N}=\bigoplus_{p\le N,\lambda}\big(\Lambda^p\mathbb C^M\ominus\Lambda^pS_\gamma\mathbb C^N\big)\otimes M_{p,\lambda}\ \oplus\bigoplus_{N<p\le M}\Lambda^p\mathbb C^M\otimes M_p .$$
With $H_n$ as in item 3 and $D_\gamma=h_M^\gamma S_\gamma-S_\gamma h_N^\gamma$, on block $(p,\lambda)$
$$\|H_MV-VH_N\|\le p\,\|D_\gamma\|,\qquad\|e^{-itH_M}V-Ve^{-itH_N}\|\le|t|\,p\,\|D_\gamma\| .$$
5. *Laplacian.* Take $h_n^\gamma=n^2(2-s_\gamma-s_\gamma^*)$, that is $t_j=-n^2$ and $v_j=2n^2$. Fix $\alpha$ with $e^{2\pi i\alpha}=\gamma$ and put $\varphi^{(n)}_q(j)=n^{-1/2}e^{-2\pi iqj/n}$ for $q\in\alpha+\mathbb Z$. Then $h_n^\gamma\varphi_q^{(n)}=\varepsilon_n(q)\varphi_q^{(n)}$ with $\varepsilon_n(q)=4n^2\sin^2(\pi q/n)$, and $\varphi_{q+n}=\varphi_q$. Let $W_n=(\alpha+\mathbb Z)\cap(-n/2,n/2]$, which breaks the tie at $\pm n/2$ towards $+n/2$. Define $S_\gamma\varphi^{(N)}_q=\varphi^{(M)}_q$ for $q\in W_N$.
   - (a) $S_\gamma$ is an isometry and $S^{L\leftarrow M}S^{M\leftarrow N}=S^{L\leftarrow N}$.
   - (b) $V(\wedge_i\varphi^{(N)}_{q_i}\otimes m)=\wedge_i\varphi^{(M)}_{q_i}\otimes m$, with energies $E_n=\sum_i\varepsilon_n(q_i)$ obeying $0\le4\pi^2\sum_iq_i^2-E_n\le\frac{4\pi^4}{3n^2}\sum_iq_i^4$. On wedges of modes with $|q_i|\le Q$, $\|H_MV-VH_N\|\le\frac{4\pi^4}3\,p\,Q^4/N^2$, and the Duhamel bound gains the factor $|t|$.
   - (c) The ground space of block $(p,\lambda)$ at size $n>p$ is spanned by wedges of the $p$ labels of least $|q|$, tensored with all of $M_{p,\lambda}$. Dimensions below count the $\Lambda^p$ factor only. At $n=p$ the block is one line. For $n>p$ it is one line unless $\alpha\equiv0$ with $p$ even or $\alpha\equiv\tfrac12$ with $p$ odd, where it is two-dimensional. For $p<N$, $V$ maps the ground space at $N$ onto that at $M$. For $p=N$ it maps the single filled vector into the ground space at $M$.
   - (d) At fixed $p$ the block ground energies converge to $4\pi^2\min\sum q_i^2$ at rate $n^{-2}$. Over the finitely many $\lambda$, for $n$ large every minimising $\lambda$ at size $n$ is a minimiser of the limit.
6. *Gapped bands.* Let $h_N,h_M$ be self-adjoint with spectral projections $P_N,P_M$ onto their lowest $r$ eigenvalues, of rank $r$ and separated by a gap from the rest (no gap needed at $r=N$). If $S$ is an isometry with $SP_N\mathbb C^N=P_M\mathbb C^M$, then $\Lambda^rS$ maps the ground line of $d\Gamma_r(h_N)$ onto that of $d\Gamma_r(h_M)$.

## 3. Proofs

**Step 1 (naturality).** Step 2 of A1 uses (T) for a general morphism $S\colon X'\to X$, with $S^\vee\colon\bar X\to\bar X'$. The same three moves give $L_X((S\otimes T)f)=(T\otimes S)L_{X'}f$ for $f\colon a\to X'V'$, $T\colon V'\to V$. With $X=1$, $L_1=1$.

**Step 2 (item 1).** Write $\iota_J=i_y\otimes\iota_{J'}$ by the first slot. Step 1 gives $L_Y(\iota_Jm)=(\iota_{J'}\otimes i_y)L_ym$, which is $(\iota_{J'}\otimes i_0)m$ if the first slot is empty and $(\iota_{J'}\otimes i_B)L_Bm$ if it is occupied. Inverting gives item 1. A1.1 makes $C$ unitary. A1.3 and A1.4 give $L_B^p=L_{B^{\otimes p}}=\theta_z^{-1}$ on $M_p$. On $p=0$ the rotation only permutes vacancies, and A1.4 with $X=1$ reads $f=f\theta_z$.

**Step 3 (item 2).** If $j_p<n$, $\Lambda^ps_\gamma$ shifts every factor. If $j_p=n$,
$$\Lambda^ps_\gamma\,(e_{j_1}\wedge\dots\wedge e_n)=e_{j_1+1}\wedge\dots\wedge e_{j_{p-1}+1}\wedge\gamma e_1=(-1)^{p-1}\gamma\,e_1\wedge e_{j_1+1}\wedge\dots\wedge e_{j_{p-1}+1},$$
which matches $\lambda$. Then $\gamma^p=(-1)^{p(p-1)}\lambda^p=\omega_z$. The eigenvectors of $s_\gamma$ have eigenvalues $\mu$ with $\mu^n=\gamma$, so $\mu=e^{2\pi iq/n}$ with $q\in\alpha+\mathbb Z$, and $p\alpha\in s_z+\mathbb Z$ by $\gamma^p=\omega_z$. At full occupation $p=n$ the block is $\Lambda^n\mathbb C^n$ and $\det s_\gamma=(-1)^{n-1}\gamma=\lambda$.

**Step 4 (item 3).** $b(t)$ on slots $1,2$ moves a lone particle into the adjacent vacancy and kills a pair. It keeps $J$ ordered and $m$ fixed. So it is $d\Gamma_p(t|2\rangle\langle1|+\text{h.c.})\otimes1$, and on a pair both sides vanish since $e_2\wedge e_2=0$. The number $\nu_j$ is $d\Gamma_p(|j\rangle\langle j|)$. Since $\mathrm{Ad}\,\Lambda^p(s)\,d\Gamma_p(x)=d\Gamma_p(sxs^*)$, term $j$ is $d\Gamma_p$ of $s_\gamma^{j-1}(t_j|2\rangle\langle1|+\text{h.c.})s_\gamma^{1-j}$. For $j<n$ no wrap occurs, which is A2.1. For $j=n$, $s_\gamma^{n-1}e_1=e_n$ and $s_\gamma^{n-1}e_2=\gamma e_1$, giving $\gamma t_n|1\rangle\langle n|$. For $n\ge3$ the $n$ bonds are distinct. At $n=2$ the two bonds share a pair, and since $d\Gamma_p$ is linear the entries add, which is what the displayed $h_2^\gamma$ records.

**Step 5 (item 4).** $\Lambda^p$ of an isometry is an isometry, and blocks are orthogonal and labelled by the same $(p,\lambda)$ for every size, because $M_p$ and $C_{z,p}$ do not depend on $n$. This gives composition and the complement, where $\Lambda^p\mathbb C^N=0$ for $p>N$. On $\Lambda^p$ the difference $d\Gamma_p(h_M)\Lambda^pS-\Lambda^pS\,d\Gamma_p(h_N)$ is the restriction of $\sum_iS^{\otimes(i-1)}\otimes D\otimes S^{\otimes(p-i)}$, a sum of $p$ terms of norm at most $\|D\|$. Duhamel reads $e^{-itH_M}V-Ve^{-itH_N}=-i\int_0^te^{-i(t-\tau)H_M}(H_MV-VH_N)e^{-i\tau H_N}d\tau$.

**Step 6 (item 5).** The eigen-equation is that of $s_\gamma$ with $\mu=e^{2\pi iq/n}$. $W_n$ has $n$ points with distinct $q$ mod $n$, so $\{\varphi_q\}_{q\in W_n}$ is an orthonormal eigenbasis. $W_N\subset W_M$ gives (a). For $x=\pi|q|/n$, $x^2-x^4/3\le\sin^2x\le x^2$ gives the bound in (b), and for $N\le M$ both energies lie in $[4\pi^2q^2-\frac{4\pi^4q^4}{3N^2},4\pi^2q^2]$. The operator is diagonal on such wedges. For (c), $\varepsilon_n$ increases in $|q|$ on $W_n$, and $W_n$ consists of the $n$ labels of least $|q|$. A tie $\pm q^*$ in the top shell needs $\alpha\in\{0,\tfrac12\}+\mathbb Z$ and the stated parity. If $|q^*|=N/2$ then $N-1$ labels lie strictly below, so $p=N$. Otherwise both tied labels lie in $W_N$, and they are also the lowest labels at $M$. For (d) the error $\frac{4\pi^4}{3n^2}pQ_p^4$, $Q_p\le(p+1)/2$, eventually falls below half the gap between limiting values. $\square$

**Step 7 (item 6).** $\Lambda^r(P\mathbb C)$ is one line spanned by the filled band, the unique ground line of $d\Gamma_r(h)$ by the gap. $\Lambda^rS$ maps $\Lambda^r(P_N\mathbb C^N)$ onto $\Lambda^r(P_M\mathbb C^M)$. $\square$

## 4. Scope

- *Braiding.* None of $\mathcal C$ is used. On the ordinary ring $a=1$, $C_{1,p}$ is the plain cyclic rotation of $\mathrm{Hom}(1,B^{\otimes p})$ with $C^p=1$. Even then $\gamma=-1$ occurs for even $p$ and $\lambda=1$, the ordering sign of hard-core particles. The puncture needs only its half-braiding.
- *Hilbert map versus local refinement.* $V$ is a blockwise isometry. It intertwines one-body hopping, not the local algebra. Operators that act on fusion channels of adjacent occupied sites are not carried along, and the Fourier injection is a global map whose kernel decays only like a Dirichlet kernel, so no locality of $V$ and no bounded-spread unital $\alpha$ with $\alpha(A)V=VA$ is claimed. Choosing $S_\gamma$ per block ties the image of a local operator to the global label $\lambda$. We expect, without proof, that local $S_\gamma$ give a local $V$ only if they agree away from the seam.
- *Three different strand moves.* (i) The periodic seam of item 1 bends one strand round the puncture and uses the half-braiding $e$ of $z$, which is part of the input. (ii) The isometries of item 4 keep positions in order and move no strand past another. (iii) A local refinement that moves a detail strand past retained sites needs a crossing. By [W13](crossing.md) a crossing with vacant passage and stable padding is exactly the $Y$-component of a unique half-braiding on the detail object, so the detail must lift to $Z(\mathcal C)$ and no braiding of $\mathcal C$ is required. W13 does not say that a local unital refinement compatible with hopping exists. [W3](four-tap.md) uses a braid, which W13 shows is more than needed for one crossing.
- *Not the cup ground.* $V$ preserves the occupied count. By [A7](annulus-vacuum.md) no such map carries the negative cup ground state of [G3](vacuum-circle.md) or [G5](alternating.md) near itself on doubling. Those Hamiltonians change occupation and act on words, so they are not of the form of item 3. W11 concerns the free hopping model only.
- *Units.* $h_n^\gamma$ is plain hopping $-\tau(s+s^*)+2\tau$ rescaled by $n^2/\tau$, lattice spacing $1/n$. Its limit is $-\partial_x^2$ on the twisted circle with spectrum $(2\pi q)^2$, which is quadratic and has no velocity. The linear normalisation $\frac N{2\pi v}(H-E)$ of A2 needs Fermi points at density $p\propto n$, with $v_F=2\tau\sin k_F$ in lattice units. Count-preserving $V$ cannot map such sectors between sizes, and item 5 does not cover them.
- *Ground across $p$.* $h_n^\gamma\ge0$, so the global ground energy is $0$, attained at $p=0$ and at $p=1$ when $\omega_z=1$. This is the empty gas, not a CFT vacuum.
- *Localisation.* Item 6 is exact but $S$ is built from eigenvectors. It is local only when the band has localised Wannier functions, which is not shown. Equal rank $r$ at both sizes is essential.
- *Half-$E_8$.* For $Y=1\oplus x$ and $z=(12,1)$, $\omega_z=e^{4\pi i/5}$ in the orientation of [H6](half-e8-channel.md), so every $\gamma$ satisfies $\gamma^p=e^{4\pi i/5}$. Which $\lambda$ occur needs the spectrum of $C_{z,p}$ on $\mathrm{Hom}(12,x^{\otimes p})$, not computed here.

## Diagnostics

`tests/test_rectangular.py`, class `Seam`, checks in exact arithmetic for $L=5$, every $p\le5$ and $\lambda=\pm1$ that the cyclic ordered-label shift with wrap weight $\lambda$ equals $\Lambda^p(s_\gamma)$ exactly when $\gamma=(-1)^{p-1}\lambda$, and that the unsigned twist $\gamma=\lambda$ fails for even $p$. This checks item 2 on a scalar model of the seam. It does not use $C_{z,p}$, and nothing here tests a category.

## Open

- The spectrum and multiplicities of $C_{z,p}$ for half-$E_8$.
- Whether any local unital refinement compatible with hopping exists. By W13 its detail crossings would need half-braidings on the details, not a braiding of $\mathcal C$.
- Finite density, where $p$ grows with $n$.

## References

- [A1, A2](annulus-lattice.md) items 1–4 and A2.1, with [NS] and [Penneys] cited there.
- [W3](four-tap.md) Lemma 1 for the exterior power of gates on the line, [W7](lift.md) for $\Gamma^{\rm ord}$, [W13](crossing.md) for detail crossings.
- [A7](annulus-vacuum.md) item 2 for count-preserving maps.
- Second quantisation on $\Lambda^p$, Duhamel's formula and the Taylor bounds for $\sin$ are standard. No source was consulted.
