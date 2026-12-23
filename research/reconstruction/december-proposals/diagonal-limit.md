# Do square tori and diagonal tori give the same plane functional?

*PR182, DL0–DL9 · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). Every proof here is **proposed and unreviewed**. No novelty is claimed and the literature was not searched. No particular category is treated.*

**Question.** [PR179](../stretch-field/README.md) (LD0–LD6, proposed) needs one plane functional that is reflection positive along both axes **and** both diagonals, hypothesis (P). A square torus supplies the axis reflections. Read along a diagonal it carries a half rotation, so the diagonal reflections are not visible on it. Can (P) be derived from one self-turned local face with bounded heat?

**Answer.** Yes. **For every face $F>0$, $S(F)=F$, with the heat bound of PR151 on one orbit, every limit of the ordinary square-torus functionals satisfies (P), and so does every limit of the diagonal ones.** No joint gap, plane limit, scaling limit or nonzero stress is supplied. The two limits need not be equal. Both are averages of *phases*, each phase has all four reflections, and the limits agree if there is one phase.

**Key insight.** Two facts remove the half rotation.
1. *A mark of negligible size and bounded norm has a constant pair function.* On the unit torus this function is bounded up to coincidence and has bounded holomorphic extensions in each of $t$, $x$, $t+x$, $t-x$. Together with the quarter turn and positivity in **one** direction this forces it to be constant (DL2). So such marks become central: they commute with the generator, with translations and with each other (DL3).
2. *For central marks a reflection inequality is an operator inequality.* It concerns the eigenvalues of $\widehat A^*\widehat A$ in the diagonal reading. A twist in the trace changes weights and not eigenvalues. Comparing the two readings identifies the eigenvalues (DL4).

| Label | Output | Hypotheses |
|---|---|---|
| DL1 | One bound for two small marks in all four readings, up to coincidence | (H) |
| DL2 | Analytic lemma: a bounded pair function is constant | function theory only |
| DL3 | Small marks are central in every limit | (H) |
| DL4 | **All four reflections for both kinds of tori.** Turn-odd small marks vanish in every phase | (H) |
| DL5 | Uniform version in the size and the face. When the two limits agree. What a joint gap adds | (H), and as stated |
| DL6 | Turn-odd pairs decay uniformly up to the scale of the circle, without a rate | (H) |
| DL7 | Finite size, explicit constants: the deficit is $\ge0$ on one torus and $\le5c_1W$ on the other | $F>0$, $S(F)=F$, no heat |
| DL8 | What is still missing for a stress tensor on the circle, as one inequality | (D), supplied |

**Fixed separation and intermediate scales.** DL4 is about marks at separation $o(n)$ with error $o(1)$ as $n\to\infty$. For a stress tensor at the scale of the circle one needs errors $o(r^{-4})$ at $r\sim n$. DL4 does not give that. DL8 isolates it.

## 0. Setting

**Hypothesis (H).** $\mathcal C$ is a nontrivial unitary fusion category, $u$ is symmetrically self-dual as in (L) of [PR166 §1](../diagonal-propagation/lattice.md), $F\in\operatorname{End}(uu)$, $F>0$, $S(F)=F$, and (Sq) of PR166 holds on one orbit $\mathcal N=\{\nu2^k\}$ with constant $Q$. By PR166 DP3 (Sq) is the heat bound of PR151. As there, $F$ is multiplied by a scalar so that $f=\lim\Lambda_n/n=0$.

**Lattice.** Vertices $(\xi,\eta)\in\mathbb Z^2$ carry $F$. Put $t=\frac{\xi+\eta}2$, $x=\frac{\xi-\eta}2$. The *level* of a vertex is $\xi+\eta$. The *centre* is $c_0=(\frac12,\frac12)$. The dihedral group of the square about $c_0$ preserves the lattice. $\theta_\xi,\theta_\eta$ reflect in the bond lines $\xi=\frac12$, $\eta=\frac12$, and $\theta_t,\theta_x$ in the vertex lines $\xi+\eta=1$, $\xi=\eta$. They are antilinear on marks and take adjoints of coupons. $\mathsf R$ is the rotation by $90°$, linear with $\mathsf R^4=1$. One has $\theta\mathsf R=\mathsf R^{-1}\theta$ for each reflection, $\theta_\xi=\theta_t\mathsf R^{\pm1}$ for one choice of sign, and $\theta_x=\mathsf R\theta_t\mathsf R^{-1}$, $\theta_\eta=\mathsf R\theta_\xi\mathsf R^{-1}$. The network is invariant under all of them since $F=F^*$, $S(F)=F$.

**Tori.** $\mathbb T^{\rm a}_n=\mathbb Z^2/\langle(n,n),(n,-n)\rangle$ has periods $n$ in $t$ and in $x$. $\mathbb T^{\rm d}_l=\mathbb Z^2/\langle(l,0),(0,l)\rangle$.

**Transfers.** $T_n$ acts over one unit of $t$ on a ring of $n$ cells, cut between the factors $F^{1/2}$ of the vertices of odd level. Its traces of powers are those of PR166, by cyclicity. $T_n>0$. $R_l=R_l^*$ is one row $\xi=$ const on a ring of $l$ strands. $a(\ell,s)=\operatorname{Tr}T_\ell^s$ and $d(k,l)=\operatorname{Tr}R_l^k$ over all punctures.

**Functionals.** For a pair of cycles of a torus let $\operatorname{Tr}_p$ be the trace on puncture $p$, $m_p=\delta_{p1}+d_p/\mathcal D>0$, and
$$
 L=\sum_pm_p\operatorname{Tr}_p .
$$
Use the $t$ reading on $\mathbb T^{\rm a}_n$ and the $\xi$ reading on $\mathbb T^{\rm d}_l$. Let $\omega^{\rm a}_n$, $\omega^{\rm d}_l$ be $L$ divided by its value $Z$ on the network without marks.

**Imported.** (I1) PR166 DP3: $1\le\|T_n\|^n\le Q$ on $\mathcal N$, $a(\ell,s)\le C(h)$ for even $\ell\ge\nu$, real $s\ge\nu$, $h\le\ell/s\le1/h$, and $a(\ell,m)\le c_1(\mathcal C)a(m,\ell)$ for even $\ell,m\ge4$. (I2) PR166 Lemma R: (a) a change of the basis of cycles multiplies the vector of puncture traces by an invertible matrix that depends on $\mathcal C$ and the basis. Adding a multiple of the space cycle to the time cycle multiplies the entry $p$ by a power of the phase $\theta_p$. (b) $\theta_\xi$ gives adjoints in the $\xi$ reading. (c) $d(k,l)\le C(h)$ for even $k,l\ge2\nu$, $h\le k/l\le1/h$. (I3) [A52.1](../../turned-ring.md), [A60.1](../../cup-pressure.md) (1) and $|C_{pq}|\le d_pd_q/\mathcal D$ from [A78.1](../../present-dimensions.md). (I4) [PR149 PL1](../transfer-readout/plane.md), Lemma T and the moment argument ⟨1⟩4 ⟨2⟩2. $K$ denotes constants depending on $\mathcal C$, $Q$ only.

**Small marks.** $K_k=\{-k+1,\dots,k\}^2$ is the *diamond* of size $k$ about $c_0$. $\mathfrak M_k$ is the space of morphisms with the $8k$ boundary legs of $K_k$, placed instead of the vertices of $K_k$. Filling with $F$ embeds $\mathfrak M_k\subset\mathfrak M_{k+1}$. $\mathfrak M=\bigcup\mathfrak M_k$ contains every finite lattice mark. A *small mark* is a sequence $Y=(Y_n)$ of the form $\sum_{j\le J}a_j\prod_{i\le I}Y_{ji}(v_{ji}^{(n)})$. Here $J,I,a_j$ and $Y_{ji}\in\mathfrak M$ are fixed, $(v)$ is translation by $v\in\mathbb Z^2$, the diamonds in one product are disjoint, and $|v^{(n)}_{ji}|\le\rho_n$ with $\rho_n/n\to0$. $\mathfrak S\supset\mathfrak M$ is the space of small marks. It is preserved by $\mathsf R$ and the reflections.

**Lemma M (marks are coupons).** *For $Y\in\mathfrak M_k$ let $P_+$ be the part of the diamond above level $1$, in its order, times $F^{1/2}$ at its vertices of level $1$, and $P_-$ the adjoint of the same part for the lower half. Put $\widehat Y=P_+^{-1}YP_-^{-1}\in\operatorname{End}(u^{4k})$. A network with marks $Y_i(v_i)$ on disjoint diamonds is the ordered product of the operators $S_j=\Gamma_{j}^{1/2}\Gamma_{j-1}^{1/2}$, $\Gamma_j$ the product of the $F$ on level $j$, with $\widehat Y_i$ inserted between $S_{j_i+1}$ and $S_{j_i}$ on the strands of its diamond, $j_i$ the level of its centre. $(\theta_tY)^\wedge=\widehat Y^*$.*

**Proof.** $P_\pm$ are invertible because $F>0$. The insertion $\widehat Y_i$ lies in the disk of its diamond, and there the diagram reads $P_+\widehat Y_iP_-=Y_i$. The disks are disjoint. $\theta_t$ exchanges $P_+$ and $P_-^*$ and reverses the order.

Put $N(Y)=\max_j\|(\mathsf R^jY)^\wedge\|$ for $Y\in\mathfrak M$ and $N(Y)=\sum_j|a_j|\prod_iN(Y_{ji})$ for a small mark as written. $N$ is invariant under $\mathsf R$ and the reflections and does not depend on $n$.

**Lemma DL0.** *(i) $L\circ\mathsf R=L$ on marked networks on both tori. $L$ is positive for $\theta_t,\theta_x$ on $\mathbb T^{\rm a}_n$ and for $\theta_\xi,\theta_\eta$ on $\mathbb T^{\rm d}_l$, $l$ even. Both are invariant under all lattice translations.*

*(ii) $\|R_l\|\ge1$ for $l\in\mathcal N$. So $Z\ge1$ on $\mathbb T^{\rm a}_n$ and $\mathbb T^{\rm d}_n$, $n\in\mathcal N$. Also $Z\le K$ there for $n\ge2\nu$.*

*(iii) Let $Y\in\mathfrak S$ lie in a box of $w$ rows $\xi=$ const, $w$ even, and let $\check Y$ be the operator of this strip on a ring of $2n$ strands, $n\in\mathcal N$. If $n>w$ then $\|\check Y\|\le N(Y)\,Q^{w/n}$. In the $t$ reading the strip $G(Y)$ of $\tau$ units of time has $\|G(Y)\|\le N(Y)Q^{\tau/n}$ on $n$ cells.*

**⟨1⟩1.** (i) holds.

**Proof.** Let $f,g$ be the vectors of traces of one diagram in the two readings that differ by the quarter turn. By A60.1 $g_1=\mathcal D^{-1}\sum d_pf_p$ and $\mathcal D^{-1}\sum d_pg_p=f_1$. Add. The network is invariant, so $L(\mathsf RA)=L(A)$. $\theta_t$ on $\mathbb T^{\rm a}_n$ fixes two vertex lines. Cut their vertices as $F^{1/2}F^{1/2}$. Then $L(\theta_t(A)A)=\sum m_p\operatorname{Tr}_p(G_A^*G_A)\ge0$. $\theta_\xi$ on $\mathbb T^{\rm d}_l$ fixes two bond lines. Use (I2)(b). For $\theta_x,\theta_\eta$ use $\mathsf R$. Translations preserve the diagram and the cycles.

**⟨1⟩2.** (ii) holds.

**Proof.** $Z\ge m_1\operatorname{Tr}_1T_n^n\ge\|T_n\|^n\ge1$ on $\mathbb T^{\rm a}_n$, since the norm is attained in the unit puncture by PR151 VR0(ii). By (I3) $\operatorname{Tr}_vR_l^k=\sum_qC_{vq}\operatorname{Tr}_qR_k^l$ for even $k,l$. As in PR166 DP3 ⟨1⟩1, this gives $\|R_l\|=\|R_l|_{v=1}\|$ and $\|R_{2l}\|\le\|R_l\|^2$. So $\frac1l\log\|R_l\|$ is nonincreasing along $\mathcal N$. In the $\xi$ reading $\mathbb T^{\rm a}_n$ has $n$ rows on $2n$ strands, closed with a unitary translation. By (I2)(a) $1\le Z\le K\dim_n\|R_{2n}\|^n$ with $\dim_n\le e^{K'n}$. So $\log\|R_{2n}\|\ge-K''$, the limit of $\frac1l\log\|R_l\|$ is $\ge0$, and every term is. On $\mathbb T^{\rm d}_n$, $Z\ge m_1\operatorname{Tr}_1R_n^n\ge\|R_n\|^n\ge1$. The upper bounds are (I1) and (I2)(c).

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** Let $K'$ be a multiple of $w$ and $2kw=2nK'$. Then $\|\check Y\|^{2k}\le\operatorname{Tr}(\check Y^*\check Y)^k$, and the right side is $\sum_v\operatorname{Tr}_v$ of the network on $\mathbb Z^2/\langle(2nK',0),(0,2n)\rangle$ with $2k$ marks, alternately $Y$ and $\theta_\xi Y$, one in each of the successive strips.
>
> **Proof.** (I2)(b).
>
> **⟨2⟩2.** It is at most $K\,N(Y)^{2k}\,a(2nK',n)$, with $K$ independent of $K'$.
>
> **Proof.** In coordinates $(t,x)$ the periods are $(nK',nK')$ and $(n,-n)$. So the $t$ reading has the space cycle $(0,2nK')$, that is $2nK'$ cells, and the time cycle $(n,-n)$, that is time $n$ closed with a translation. The change of basis is one quarter turn after adding $K'$ times the space cycle to the time cycle. Its matrix has entries at most $d_pd_q/\mathcal D$ in modulus, by (I2)(a) and (I3). Expand each mark into its terms. The diamonds in one term are disjoint. By Lemma M each term is a trace of $2n$ factors $S_j$ and coupons, with coupons at one level on disjoint strands. $S_jS_j^*$ is unitarily equivalent to $T$ up to the choice of odd or even levels, so $\|S_j\|_{2n}^{2n}=\operatorname{Tr}T^n$ in each puncture. Use Hölder's inequality.
>
> **⟨2⟩3.** $a(2nK',n)\le c_1a(n,2nK')\le c_1Q\,\|T_n\|^{2nK'-n}\le c_1Q^{2K'}$.
>
> **Proof.** (I1), with $\|T_n\|^n\le Q$ and $a(n,n)\le Q$.
>
> **⟨2⟩QED.** Take the root of order $2k=2nK'/w$ and let $K'\to\infty$. For $G(Y)$ use $\|S_j\|=\|T_n\|^{1/2}$ and Lemma M.

**⟨1⟩QED.** Steps 1–3.

The bound (iii) for the diagonal strip has no loss at small $w$. This is what PR166 Lemma S does not give, since its constant depends on the margin.

## 1. DL1. Two small marks in four readings

**Main and secondary coordinates.** On $\mathbb T^{\rm a}_n$ put $(\tau,\sigma)=(t,x)/n$. On $\mathbb T^{\rm d}_n$ put $(\tau,\sigma)=(\xi,\eta)/n$. In both cases the torus becomes $\mathbb T=(\mathbb R/\mathbb Z)^2$, and the other two lattice directions are $\alpha=\tau+\sigma$, $\beta=\tau-\sigma$, equal to $(\xi,\eta)/n$ and to $(2t,2x)/n$. $\mathsf r$ is the rotation of $\mathbb T$ by $90°$. *Admissible* displacements are those with $t,x\in\mathbb Z$ on $\mathbb T^{\rm a}_n$ and those with $\xi,\eta\in2\mathbb Z$ on $\mathbb T^{\rm d}_n$. Fix a free ultrafilter $\mathcal U$ on $\{n\in\mathcal N\}$. All limits in $n$ are along $\mathcal U$.

**(R4)** *for a continuous $f:\mathbb T\setminus0\to\mathbb C$ and $C<\infty$: for every fixed real value of $\sigma$ the function $\tau\mapsto f$ extends from each interval $(m,m+1)$ to a holomorphic function on the vertical strip over it, bounded by $C$. The same holds with $\tau,\sigma$ exchanged, and for the pair $\alpha,\beta$.*

**Proposition DL1.** *Let $Y,Y'\in\mathfrak S$ and let $f_n(v)=\omega_n(Y\,Y'(v))$ on $\mathbb T^{\rm a}_n$ or on $\mathbb T^{\rm d}_n$, $v$ admissible and larger than the boxes. Then $f_n(v_n)$ converges whenever $v_n/n\to z\ne0$, to a function $f(z)$ with (R4) and $C=K\,N(Y)N(Y')$.*

*If $Y=\theta Y'$ with $\theta=\theta_t$ on $\mathbb T^{\rm a}$, $\theta=\theta_\xi$ on $\mathbb T^{\rm d}$, then there is a positive measure $\mu$ on $\mathbb R^2$ of mass at most $C$ with*
$$
 f(\tau,\sigma)=\int e^{-\tau E+i\sigma p}\,d\mu(E,p)\qquad(0<\tau<1).                                    \tag{1}
$$

**⟨1⟩1.** At size $n$, in each of the four readings, a step of the displacement in that direction at fixed transverse coordinate extends holomorphically to a strip which tends to the one in (R4), with bound $C$.

**Proof.** Main reading of $\mathbb T^{\rm a}_n$: with strips of $\tau_n=o(n)$ units $f_n=\frac1Z\sum m_p\operatorname{Tr}_p(T^{n-t-\tau_n}G(Y)T^{t-\tau_n}G(Y')_x)$ up to the order of the two marks. Replace $t$ by a complex number. By DL0(iii), (ii) and Hölder's inequality the modulus is at most $KN(Y)N(Y')Q^{2\tau_n/n}a(n,n-2\tau_n)$. Use (I1). In the $\xi$ reading there are $n$ rows on $2n$ strands. With strips of $w=o(n)$ rows one has terms $R^{g}\check YR^{g'}\check Y'$ with $g+g'=n-2w$. A step of $\xi$ by $2$ replaces $R^{g}$ by $R^{g}|R|^{2}$. So write $R^g=\operatorname{sgn}(R)^g|R|^g$ and let the exponent of $|R|$ be complex. The bound is $KN(Y)N(Y')\operatorname{Tr}|R_{2n}|^{n-2w}$, by (I2)(a), the unitarity of the closing translation, and DL0(iii). Use (I2)(c). The $x$ and $\eta$ readings follow by $\mathsf R$. On $\mathbb T^{\rm d}_n$ the $\xi$ reading has $n$ rows on $n$ strands and DL0(iii) is used with $n/2$. The $t$ reading has $n$ cells and time $n/2$, closed with a translation by $n/2$ cells. Use $a(n,\frac n2-2\tau_n)\le K$.

**⟨1⟩2.** On $\{|z|\ge\delta\}$ the $f_n$ change by at most $K_\delta C/n$ in a minimal admissible step. So $f$ exists, is continuous and has (R4).

**Proof.** Where a coordinate among $\tau,\sigma,\alpha,\beta$ stays away from $\mathbb Z$, Cauchy's estimate bounds the step in it. If $\tau,\sigma\notin\mathbb Z$ these two steps generate all. If $\tau\in\mathbb Z$ then $\sigma\notin\mathbb Z$ and $\alpha,\beta\notin\mathbb Z$, and the three steps in $\sigma,\alpha,\beta$ generate all admissible ones. The case $\sigma\in\mathbb Z$ is the same. These cases cover $\mathbb T\setminus0$. Bounded holomorphic functions on a strip converge locally uniformly along $\mathcal U$.

**⟨1⟩3.** (1) holds.

> **⟨2⟩1.** At size $n$ and $0<\tau<1$, $f_n=\int e^{-\tau E+i\sigma p}d\mu_n$ with $\mu_n\ge0$ and $|p|\le\pi n$.
>
> **Proof.** Diagonalise the transfer together with translations of the ring. On $\mathbb T^{\rm a}$ let $T_n$ have eigenvalues $e^{-E_i/n}$. The coefficient of the pair $(i,j)$ is $\frac{m_i}Z|G(Y')_{ij}|^2$ times powers of the two eigenvalues, and depends on $\tau$ as $e^{-\tau(E_j-E_i)}$. On $\mathbb T^{\rm d}$ the gaps are even for admissible $v$ and strips with an even number of rows. So only $R^2\ge0$ enters, and eigenvalue $0$ contributes nothing. Translations by one cell, or by two strands, give phases $e^{ip\sigma}$ with $|p|\le\pi n$.
>
> **⟨2⟩QED.** Fix $\tau_0\in(0,1)$. The measures $e^{-\tau_0E}\mu_n$ have mass at most $C$ and bounded exponential moments in $E$ of both signs by ⟨1⟩1. Their characteristic functions in $p$ converge to a function continuous at $\sigma=0$. For $|p|\le\pi n$ the average of $1-\cos\frac{pj}n$ over $0\le j<\delta n$ is bounded below if $|p|\ge K/\delta$. So the measures are tight. A limit gives (1) for $0<\tau<1$, first at $\tau_0$ and then at all $\tau$ by the exponential moments. Fatou's lemma as $\tau\to0$ on $E\ge0$ and $\tau\to1$ on $E<0$ gives finite mass. The bound on the mass follows from $f(\tau,0)\le C$ as $\tau\to0$.

**⟨1⟩QED.** Steps 1–3.

## 2. DL2. A bounded pair function is constant

**Lemma DL2.** *Let $f:\mathbb T\setminus0\to\mathbb C$ be continuous with (R4), constant $C$, and (1) with $\mu\ge0$ finite.*

*(i) If $f(\mathsf rz)=f(z)$ for all $z$, then $f$ is constant.*

*(ii) If $f(\mathsf rz)=-f(z)$ for all $z$, then $f=0$.*

$K$ is now an absolute constant and $t,x$ stand for $\tau,\sigma$. The proof has three parts. Near $0$ the function is almost invariant under **all** rotations. Then it almost solves a radial wave inequality. Boundedness at $0$ leaves only the constant.

**⟨1⟩1.** For $0<r\le\frac1{2\pi}$ the function $G_r(\varphi)=f(r\cos\varphi,r\sin\varphi)$ extends holomorphically to $|\operatorname{Im}\varphi|<\chi_r:=\frac12\log\frac1{\pi r}$, with period $2\pi$ and bound $C$. Its Fourier coefficients satisfy $|c_k(r)|\le C(\pi r)^{|k|/2}$.

> **⟨2⟩1.** Let $h$ be continuous on $(0,1)^2$ and extend in each variable, at fixed real values of the other, to the strip $0<\operatorname{Re}\zeta<1$ with bound $C$. Then $h$ extends holomorphically with bound $C$ to the set $\tan\chi(\zeta_1)\tan\chi(\zeta_2)<1$, where $\tan\chi(\zeta)=\frac{\sinh\pi|\operatorname{Im}\zeta|}{\sin\pi\operatorname{Re}\zeta}$.
>
> **Proof.** This is [PR166 DP1](../diagonal-propagation/propagation.md) with $G=1$, a consequence of Lemma T of (I4).
>
> **⟨2⟩2.** If $\pi\operatorname{Re}\zeta,\pi|\operatorname{Im}\zeta|\le1$, then $\tan\chi(\zeta)\le\frac{|\operatorname{Im}\zeta|}{\operatorname{Re}\zeta}\,e^{\pi^2|\zeta|^2/4}$.
>
> **Proof.** For $0<y,y'\le1$, $\frac{\sinh y}y\le1+\frac{y^2}5$ and $\frac{\sin y'}{y'}\ge1-\frac{y'^2}6$. The quotient is at most $1+\frac{y^2+y'^2}4$.
>
> **⟨2⟩3.** Let $\zeta_1=\varrho\cos\psi$, $\zeta_2=\varrho\sin\psi$, $0<\operatorname{Re}\psi<\frac\pi2$, $\operatorname{Im}\psi=\chi$, $\varrho\le\sqrt2r$. If $\cosh^2\chi\le\frac1{\pi r}$, then $(\zeta_1,\zeta_2)$ lies in the set of ⟨2⟩1.
>
> **Proof.** The quotients $|\operatorname{Im}\zeta_i|/\operatorname{Re}\zeta_i$ are $\tan(\operatorname{Re}\psi)\tanh|\chi|$ and $\cot(\operatorname{Re}\psi)\tanh|\chi|$. Moreover $|\zeta_1|^2+|\zeta_2|^2=\varrho^2\cosh2\chi\le4r^2\cosh^2\chi$. The product in ⟨2⟩1 is at most $\tanh^2\chi\,\exp(\pi^2r^2\cosh^2\chi)<\exp(-\cosh^{-2}\chi+\pi^2r^2\cosh^2\chi)\le1$. Here $|\zeta_i|\le\sqrt2r\cosh\chi\le\sqrt{2r/\pi}\le\frac1\pi$.
>
> **⟨2⟩QED.** Apply ⟨2⟩1 in each of the four quadrants of the frame $(t,x)$ with $\varrho=r$, and in the four quadrants of the frame $(\alpha,\beta)$ with $\varrho=\sqrt2r$. The latter are turned by $45°$. The eight open sectors cover all real parts of $\varphi$, and the extensions agree on overlaps because they agree at real $\varphi$. Since $\cosh^2\chi\le e^{2|\chi|}$, the condition holds for $|\chi|<\chi_r$. Shift the contour of $c_k$ to $\operatorname{Im}\varphi=\mp\chi_r$.

**⟨1⟩2.** (ii) holds.

**Proof.** $G_r(\varphi+\frac\pi2)=-G_r(\varphi)$, so only $k\equiv2$ modulo $4$ occurs and $|G_r|\le KCr$. So $f(t,0)=\int e^{-tE}d\mu\to0$ as $t\to0$. By Fatou's lemma $\mu=0$. So $f=0$ for $0<t<1$, and everywhere by continuity.

From here on assume (i).

**⟨1⟩3.** Let $h(t)=f(t,0)$, $h(0)=\lim_{t\to0}h(t)=\mu(\mathbb R^2)$ and $a(t)=h(0)-h(t)$. Then $a$ is concave on $[0,1]$, $a(0)=0$, $a(1-t)=a(t)\ge0$, so $a$ is nondecreasing on $[0,\frac12]$ and $a(t)\ge2t\,a(\frac12)$ there. For $0<x\le\frac12$
$$
 a(x)=\int(1-\cos xp)\,d\mu,\qquad \int\min(1,x^2p^2)\,d\mu\le7\,a(x).                                     \tag{2}
$$

**Proof.** $h$ is convex by (1), and the limit at $0$ is monotone convergence on $E\ge0$ and dominated convergence on $E<0$. $f(-z)=f(\mathsf r^2z)=f(z)$ gives the symmetry. For $x\ne0$, $f(0,x)=\lim_{t\to0}f(t,x)=\int e^{ixp}d\mu$, and $f(0,x)=f(x,0)=h(x)$ by the turn. This is the first formula. Average it over $(0,x)$, with $a$ nondecreasing, and use $1-\frac{\sin y}y\ge0.15\min(1,y^2)$.

**⟨1⟩4.** For $0<t\le\frac1{2\pi}$
$$
 h''(t)+\frac{h'(t)}t=\int(E^2-p^2)e^{-tE}d\mu+\epsilon(t),\qquad|\epsilon|\le KC .
$$

**Proof.** By ⟨1⟩1 $f$ is real analytic off $0$. At $(t,0)$ the Laplace operator is $\int(E^2-p^2)e^{-tE}d\mu$ in the coordinates $(t,x)$ and $h''+\frac{h'}t+\frac1{t^2}G_t''(0)$ in polar ones. Only $k\in4\mathbb Z$ occurs, so $|G_t''(0)|\le\sum_{|k|\ge4}k^2C(\pi t)^{|k|/2}\le KCt^2$.

**⟨1⟩5.** For $0<s\le0.15$, $\displaystyle\int_{0\le E<|p|}e^{s(|p|-E)-5s^3|p|}\,d\mu\le2C$.

**Proof.** At fixed $s$ the function $x\mapsto f(s,x)$ is holomorphic with bound $C$ on $|x|<se^{-5s^2}$. Use ⟨1⟩1 ⟨2⟩1 in the frame $(\alpha,\beta)=(s+x,s-x)$ and ⟨2⟩2. With $u'=\operatorname{Re}x$, $v=|\operatorname{Im}x|$ the product is at most $\frac{v^2}{s^2-u'^2}e^{\pi^2(s^2+|x|^2)/2}\le\frac{|x|^2}{s^2}e^{10s^2}<1$. By the moment argument of (I4) $\int e^{-sE}\cosh(yp)d\mu\le C$ for $y<se^{-5s^2}$, hence for $y=s(1-5s^2)$. On the domain of integration $e^{-sE}\cosh(yp)\ge\frac12e^{-sE+y|p|}$.

**⟨1⟩6.** Put $\ell(t)=6\log\frac1t$. For small $t$, $\displaystyle N(t):=\int_{|p|>|E|}(p^2-E^2)e^{-tE}d\mu\le K(Ca(t))^{1/2}t^{-4/3}\ell(t)^{1/3}+C$.

> **⟨2⟩1.** With $q=|p|-E$, $N(t)\le4\int_{0\le E<|p|}|p|\,q\,e^{-t|p|+tq}d\mu$.
>
> **Proof.** $f(1-t,-x)=f(t,x)$ and uniqueness of the transforms give $d\mu(-E,-p)=e^{-E}d\mu(E,p)$. So for $t\le\frac12$ the part $E<0$ is at most the part $E>0$. Use $p^2-E^2\le2|p|q$.
>
> **⟨2⟩2.** The part $|p|\le\ell/t$ is at most $K(Ca(t))^{1/2}t^{-1}(\ell/t)^{1/3}$.
>
> **Proof.** Put $s=(t/\ell)^{1/3}$, so $5s^3|p|\le5$ and $4t\le s$ for small $t$. By Cauchy–Schwarz the part is at most
> $$
>  4\Big(\int(|p|e^{-t|p|})^2d\mu\Big)^{1/2}\Big(\int_{|p|\le\ell/t,\ 0\le E<|p|}q^2e^{2tq}d\mu\Big)^{1/2}.
> $$
> The first integrand is at most $t^{-2}\min(1,t^2p^2)$. Use (2). In the second $q^2e^{2tq}\le q^2e^{sq/2}\le\frac3{s^2}e^{sq}$. Use ⟨1⟩5.
>
> **⟨2⟩3.** The part $|p|>\ell/t$ is at most $C$ for small $t$.
>
> **Proof.** $qe^{tq}\le\frac1{et}e^{2tq}$. Use ⟨1⟩5 with $s=2t$, where $40t^3|p|\le\frac12t|p|$. The part is at most $\frac4{et}\cdot2C\cdot\sup_{|p|>\ell/t}|p|e^{-t|p|/2}=\frac{8C}{et}\cdot\frac\ell te^{-\ell/2}=\frac{8C}e\,t\,\ell(t)$.
>
> **⟨2⟩QED.** Add.

**⟨1⟩7.** $a(t)\le KC\big(t^{4/3}\ell(t)^{2/3}+t^2\big)$ for small $t$.

> **⟨2⟩1.** $(ta')'\le tN(t)+KCt$.
>
> **Proof.** $(ta')'=-t(h''+\frac{h'}t)$. Use ⟨1⟩4 and $\int(E^2-p^2)e^{-tE}d\mu\ge-N(t)$.
>
> **⟨2⟩2.** $ta'(t)\le K(Ca(t))^{1/2}t^{2/3}\ell(t)^{1/3}+KCt^2$.
>
> **Proof.** Integrate from $\varepsilon$ to $t$ and let $\varepsilon\to0$. Since $a$ is concave with $a(0)=0$, $\varepsilon a'(\varepsilon)\le a(\varepsilon)\to0$. Insert ⟨1⟩6 and use that $a$ is nondecreasing and $\int_0^ts^{-1/3}\ell^{1/3}ds\le Kt^{2/3}\ell(t)^{1/3}$.
>
> **⟨2⟩QED.** Divide by $t$ and integrate from $0$ to $t$. This gives $a\le K(Ca)^{1/2}t^{2/3}\ell^{1/3}+KCt^2$. From $y\le Ay^{1/2}+B$ follows $y\le A^2+2B$.

**⟨1⟩QED.** By ⟨1⟩3 and ⟨1⟩7, $2t\,a(\frac12)\le o(t)$. So $a(\frac12)=0$ and $a=0$ on $[0,\frac12]$. Then (2) gives $p=0$ almost everywhere, and $h''=0$ gives $E=0$. So $f=\mu(\mathbb R^2)$ for $0<t<1$, and everywhere by continuity. This is (i). (ii) is ⟨1⟩2.

**Why each hypothesis is there.** On the plane $e^{-r}$ is bounded, invariant under all rotations and has bounded extensions in every direction. It has no representation (1). Without boundedness at $0$ the function $\log\frac1r$ is not excluded. The estimate ⟨1⟩7 has a margin: the exponent $\frac43$ need only exceed $1$. Positivity is used in **one** direction only.

## 3. DL3. Small marks become central

**Limit spaces.** *Frame* $\mathsf t_n$: the operator $T_n$ on $n$ cells, with $\mathbb T^{\rm a}_n$ as its own torus. *Frame* $\mathsf x_n$: the operator $R_n^2$ on $n$ strands, with $\mathbb T^{\rm d}_n$. In a frame let $e_i^{(n)}$ be joint eigenvectors of the transfer, of the translations by one cell or by two strands, and of the punctures. Write the eigenvalues of $T_n$ as $e^{-E_i^{(n)}/n}$ and those of $R_n^2$ as $e^{-2E_i^{(n)}/n}$, with $E=\infty$ for eigenvalue $0$, in increasing order. Put $E_i=\lim E_i^{(n)}$, $\mathcal H=\ell^2\{i:E_i<\infty\}$, $De_i=E_ie_i$, and for a bounded sequence of operators $B_n$ that preserve the punctures $\pi(B)_{ij}=\lim\langle e_i^{(n)},B_ne_j^{(n)}\rangle$. For $Y\in\mathfrak S$ let $\pi(Y)$ be $\pi$ of its strips $G(Y)$ or $\check Y$, symmetric about $c_0$, of an even number $o(n)$ of levels or rows.

By (I1), (I2)(c) and DL0(ii), $E_i^{(n)}\ge-K$ and $e^{-bE_i^{(n)}}\le K(b)\,i^{-2}$ for large $n$. As in PR166 DP5 ⟨1⟩2 the traces of words in bounded sequences with powers of the transfer of total order $s_kn$, $s_k>0$, between them converge to the traces of the words in $\pi(B)$ and $e^{-s_kD}$. $\|\pi(B)\|\le\lim\|B_n\|$ and $\pi(B^*)=\pi(B)^*$. If $B_n\ge0$ then $\pi(B)\ge0$. The strips may be widened by $o(n)$ without changing $\pi(Y)$.

**Proposition DL3.** *In each frame and for all $Y,Y'\in\mathfrak S$: $[D,\pi(Y)]=0$. $\pi(Y(v^{(n)}))=\pi(Y)$ for every sequence of translations $v^{(n)}$ of the ring by cells, respectively by even numbers of strands. $[\pi(Y),\pi(Y')]=0$. If $\mathsf RY=\pm iY$ then $\pi(Y)=0$.*

**⟨1⟩1.** Let $\theta$ be $\theta_t$ or $\theta_\xi$ according to the frame. If $\mathsf RY=\zeta Y$, $\zeta^4=1$, and $f$ is the limit of DL1 for the pair $\theta Y,Y$, then $f(\mathsf rz)=\zeta^2f(z)$.

**Proof.** $\mathsf R\theta Y=\theta\mathsf R^{-1}Y=\theta(\zeta^{-1}Y)=\zeta\,\theta Y$. DL0(i) gives $\omega_n(\theta Y\,Y(v))=\zeta^2\omega_n(\theta Y\,Y(\mathsf rv))$, and $\zeta^2=\zeta^{-2}$.

**⟨1⟩2.** For such $Y$ the operator $\pi(Y)$ commutes with $D$ and is invariant under the translations, and it vanishes for $\zeta=\pm i$.

**Proof.** By DL1 and DL2 $f$ is constant, and zero for $\zeta=\pm i$. For $0<\tau<1$
$$
 f(\tau,0)=\tfrac1Z\operatorname{Tr}\big(m\,e^{-(1-\tau)D}\pi(Y)^*e^{-\tau D}\pi(Y)\big)=\tfrac1Z\sum_{ij}m\,e^{-(1-\tau)E_j-\tau E_i}|\pi(Y)_{ij}|^2 .
$$
The second derivative in $\tau$ vanishes, so $\pi(Y)_{ij}=0$ unless $E_i=E_j$. If $f=0$ all entries vanish. For a sequence of translations with $v^{(n)}/n\to\sigma$, $\|e^{-\tau D/2}(\pi(Y(v))-\pi(Y))\,m^{1/2}e^{-(1-\tau)D/2}\|_2^2=Z\,(2f(\tau,0)-2\operatorname{Re}f(\tau,\sigma))=0$.

**⟨1⟩3.** The first two claims and the last hold on $\mathfrak S$.

**Proof.** $Y=\frac14\sum_\zeta\sum_j\zeta^{-j}\mathsf R^jY$ and each term is in $\mathfrak S$.

**⟨1⟩4.** $\pi(Y)$ and $\pi(Y')$ commute.

> **⟨2⟩1.** For $Y_1,\dots,Y_k\in\mathfrak S$ at positions with distinct limits $\tau_i$ and distinct limits $\sigma_i$, the limit of $\omega_n(\prod Y_i(v_i))$ is $\frac1Z\operatorname{Tr}(m\,e^{-D}\pi(Y_{\kappa(1)})\cdots\pi(Y_{\kappa(k)}))$, where $\kappa$ is the order of the $\tau_i$. It depends on the positions through the cyclic order of the $\tau_i$ only.
>
> **Proof.** Convergence of words, and step 3.
>
> **⟨2⟩2.** It depends on the cyclic order of the $\sigma_i$ only.
>
> **Proof.** Apply ⟨2⟩1 to $\mathsf R$ of the configuration, by DL0(i).
>
> **⟨2⟩3.** $\operatorname{Tr}(m\,e^{-D}\pi(Y_{\kappa(1)})\cdots\pi(Y_{\kappa(k)}))$ does not depend on $\kappa$.
>
> **Proof.** The two orders can be prescribed independently.
>
> **⟨2⟩QED.** Let $A=[\pi(Y),\pi(Y')]$. $A^*A$ is a sum of four orders of $\pi(Y)^*,\pi(Y')^*,\pi(Y),\pi(Y')$ with signs $+,-,-,+$, and $\pi(Y)^*=\pi(\theta Y)$. So $\operatorname{Tr}(me^{-D}A^*A)=0$ and $A=0$.

**⟨1⟩QED.** Steps 2–4.

**Phases.** The $\pi(Y)$ of one frame form a commuting family of normal operators, closed under adjoints. They commute with $D$, whose eigenspaces are finite dimensional, and with the punctures. So $\mathcal H$ has a basis of joint eigenvectors, and each defines a linear functional $z:\mathfrak S\to\mathbb C$, $\pi(Y)e=z(Y)e$, $|z(Y)|\le N(Y)$. Let $\Sigma_{\mathsf t}(n)$ and $\Sigma_{\mathsf x}(n)$ be the sets of these functionals, the *phases*, in the frames $\mathsf t_n$ and $\mathsf x_n$. (The argument $n$ records the ring and the ultrafilter. $\Sigma_{\mathsf x}(2n)$ refers to $R_{2n}$.) By adjoints
$$
 z(\theta_tY)=\overline{z(Y)}\ \ (z\in\Sigma_{\mathsf t}),\qquad z(\theta_\xi Y)=\overline{z(Y)}\ \ (z\in\Sigma_{\mathsf x}).               \tag{3}
$$

## 4. DL4. All four reflections

**Theorem DL4.** *Assume (H). Let $\mathcal U$ be any free ultrafilter on $\mathcal N$ and*
$$
 \omega^{\rm a}_\infty=\lim_{\mathcal U}\omega^{\rm a}_n,\qquad\omega^{\rm d}_\infty=\lim_{\mathcal U}\omega^{\rm d}_n\qquad\text{on }\mathfrak S .
$$
*(i) $\omega^{\rm a}_\infty=\sum_iw_iz_i$ and $\omega^{\rm d}_\infty=\sum_jw'_jz'_j$ with weights $w_i,w'_j>0$ of sum one, $\{z_i\}=\Sigma_{\mathsf t}(n)\subset\Sigma_{\mathsf x}(2n)$ and $\{z'_j\}=\Sigma_{\mathsf x}(n)\subset\Sigma_{\mathsf t}(n)$.*

*(ii) Each phase $z$ in these sets satisfies $z(\theta_e(A)A)\ge0$ for all four $e\in\{t,x,\xi,\eta\}$ and each $A\in\mathfrak S$ on one side of the line of $\theta_e$, and $z\circ\mathsf R=z$. So $z(Y)=0$ if $\mathsf RY=\zeta Y$ with $\zeta\ne1$.*

*(iii) $\omega^{\rm a}_\infty$ and $\omega^{\rm d}_\infty$ restricted to $\mathfrak M$ satisfy hypothesis (P) of PR179: translation invariance, the four reflection inequalities at all lines of that hypothesis, and $|\omega(Y_0Y_v)|\le N(Y)^2$ for disjoint diamonds.*

**⟨1⟩1.** Let $Y_1,\dots,Y_k\in\mathfrak S$ be placed at positions in $(2\mathbb Z)^2$ whose four coordinates have pairwise distinct limits, on $\mathbb T^{\rm a}_n$. Then
$$
 \lim_{\mathcal U}\omega^{\rm a}_n\Big(\prod_kY_k(v_k)\Big)=\sum_iw_i\prod_kz_i(Y_k)=\sum_jw''_j\prod_kz''_j(Y_k)                       \tag{4}
$$
*with $w_i>0$ and $z_i$ running through $\Sigma_{\mathsf t}(n)$ with all its elements, and with $z''_j\in\Sigma_{\mathsf x}(2n)$, $w''_j\in\mathbb C$, $\sum|w''_j|<\infty$.*

**Proof.** The first equality is DL3 ⟨1⟩4 ⟨2⟩1 in a joint eigenbasis, with $w_i=\frac{m}Ze^{-E_i}$. In the $\xi$ reading $\mathbb T^{\rm a}_n$ has $n$ rows on $2n$ strands. By (I2)(a) $\omega^{\rm a}_n=\frac1Z\sum_vM_v\operatorname{Tr}_v(h\,\cdot\,)$ with constants $M_v$ and $h$ the translation by $n$ strands. All gaps are even. In the frame $\mathsf x_{2n}$ let $\mathbf h=\lim h$ on eigenvectors. It is diagonal and commutes with $D$, and $\mathbf h\pi(Y)\mathbf h^*=\pi(Y)$ by DL3. So $D,\mathbf h$, the punctures and all $\pi(Y)$ have a joint eigenbasis, and $w''_j=\frac{M_v}Z\mathbf h_je^{-E_j/2}$.

**⟨1⟩2.** Likewise on $\mathbb T^{\rm d}_n$, with $w'_j>0$, $z'_j$ running through $\Sigma_{\mathsf x}(n)$, and complex weights on $\Sigma_{\mathsf t}(n)$.

**Proof.** The $\xi$ reading is the own torus of the frame $\mathsf x_n$. In the $t$ reading $\mathbb T^{\rm d}_n$ has $n$ cells and time $\frac n2$, closed with the translation by $\frac n2$ cells.

**⟨1⟩3.** Each $z_i$ equals some $z''_j$ on $\mathfrak S$, and each $z'_j$ equals some element of $\Sigma_{\mathsf t}(n)$. These functionals vanish on every $Y$ with $\mathsf RY=\zeta Y$, $\zeta\ne1$.

> **⟨2⟩1.** Let $\mathfrak S_\pm=\{Y:\theta_tY=Y,\ \mathsf RY=\pm Y\}$. Then $\theta_\xi Y=\pm Y$ on $\mathfrak S_\pm$. $\mathfrak S$ is the sum of $\mathfrak S_\pm$, $i\mathfrak S_\pm$ and the eigenspaces of $\mathsf R$ for $\pm i$.
>
> **Proof.** $\theta_\xi=\theta_t\mathsf R^{\pm1}$. On the eigenspaces for $\zeta=\pm1$, $\theta_t$ commutes with $\mathsf R$.
>
> **⟨2⟩2.** Elements of $\Sigma_{\mathsf t}$ are real on $\mathfrak S_+$ and on $\mathfrak S_-$. Elements of $\Sigma_{\mathsf x}$ are real on $\mathfrak S_+$ and imaginary on $\mathfrak S_-$. Both vanish on the eigenspaces for $\pm i$.
>
> **Proof.** (3), ⟨2⟩1 and DL3.
>
> **⟨2⟩3.** Let $\Psi(z)$ be the family of the numbers $z(Y)$, $Y\in\mathfrak S_+$, and $z(X)z(X')$, $X,X'\in\mathfrak S_-$. The two measures $\sum w_i\delta_{\Psi(z_i)}$ and $\sum w''_j\delta_{\Psi(z''_j)}$ are equal.
>
> **Proof.** By ⟨2⟩2 all these numbers are real, and they are bounded by $N$. So both measures live on a product of compact real intervals. By (4) they give the same integral to every polynomial in finitely many coordinates. Use the Stone–Weierstrass theorem.
>
> **⟨2⟩QED.** The first measure has positive mass at $\Psi(z_i)$. So $\Psi(z''_j)=\Psi(z_i)$ for some $j$. For $X\in\mathfrak S_-$, $z_i(X)^2\ge0$ and $z''_j(X)^2\le0$ are equal, hence both vanish. So $z_i=z''_j$ on $\mathfrak S_+$, on $\mathfrak S_-$ and on the eigenspaces for $\pm i$, and ⟨2⟩1 applies. For $z'_j$ use step 2 in the same way, with the roles of the frames exchanged.

**⟨1⟩4.** (ii) holds.

**Proof.** By step 3, $z\circ\mathsf R=z$. $z$ is an eigenvalue functional in a frame $\mathsf t$. For $A$ on one side of the line of $\theta_t$ the strip of $\theta_t(A)A$ symmetric about this line is $G^*G$ with $G$ the half strip, cut at the vertices between the factors $F^{1/2}$. So $\pi(\theta_t(A)A)\ge0$ and $z(\theta_t(A)A)\ge0$. $z$ is also an eigenvalue functional in a frame $\mathsf x$, where the strip of $\theta_\xi(A)A$ is $\check A^*\check A$. For $\theta_x$, $\theta_\eta$ use $\mathsf R$. If $\mathsf RY=\zeta Y$ then $z(Y)=\zeta z(Y)$.

**⟨1⟩QED.** (i) is (4) and step 2 with $k=1$, and step 3. For (iii), positivity passes from the phases to the averages at the lines through $c_0$. By DL0(i) both functionals are invariant under all lattice translations. These carry $\xi=\frac12$ to all bond lines and $\xi+\eta=1$ to all vertex lines. The bound is Lemma M with Hölder's inequality as in DL0 ⟨1⟩3 ⟨2⟩2 on $\mathbb T^{\rm a}_n$. On $\mathbb T^{\rm d}_n$ use $|z'_j(Y)|\le N(Y)$ for the small mark $Y_0Y_v$.

**What happened to the half rotation.** On $\mathbb T^{\rm a}_n$ at finite size $\omega^{\rm a}_n(\theta_\xi(A)A)$ is a trace of $h\,\check A^*\check A\,R^{n-w}$ and can have terms of the wrong sign. In the limit $\pi(\check A^*\check A)\ge0$ is a multiple of one on each phase, and the total weight $\sum_{j:z''_j=z}w''_j$ of a phase equals its weight in the untwisted reading, which is positive.

**Corollary DL4.1.** *LD0 and, if they are accepted, LD2–LD4 of the draft of PR179 hold for $\omega^{\rm a}_\infty$ and $\omega^{\rm d}_\infty$ under (H), for every block mark $X$ with its signs (1), with $c_1\le N(X)^2$. In particular the scaling limit $\beta\cos4\varphi/r^4$ of the plane pair function exists, with $\beta\ge0$. $\beta=0$ is allowed.*

**Proof.** DL4(iii) is hypothesis (P) there. A $2\times2$ block is the diamond $K_1$.

## 5. DL5. Uniformity, agreement and the joint gap

**Corollary DL5.** *(i) (Uniform.) Given $\mathcal C,u,\nu,Q,k,c>0$ and $\varepsilon>0$ there is $n_0$ such that for every $F$ with $c\le F\le c^{-1}$, $S(F)=F$ and (Sq) with constant $Q$ on $\{\nu2^j\}$, every $n\ge n_0$ in this orbit, every $e\in\{t,x,\xi,\eta\}$ and every $A\in\mathfrak M_k$ on one side of the line of $\theta_e$,*
$$
 \omega_n(\theta_e(A)A)\ge-\varepsilon\,\|A\|^2\qquad\text{for }\omega_n=\omega^{\rm a}_n\text{ and }\omega_n=\omega^{\rm d}_n .
$$

*(ii) (One phase.) The vector $Z^z_p=\operatorname{Tr}(e^{-D}P_z)|_{\mathcal H_p}$ of a phase $z\in\Sigma_{\mathsf t}(n)$, $P_z$ its projection, satisfies $Z^z=CZ^z$. So every phase occurs in the unit puncture. If the $\pi(Y)$, $Y\in\mathfrak M$, are scalars on $\mathcal H_1$, there is one phase on $\mathfrak M$ and $\omega^{\rm a}_\infty=\omega^{\rm d}_\infty$ on $\mathfrak M$.*

*(iii) (Joint gap.) Let the least eigenvalue of $D$ in the frame $\mathsf t_n$ be simple over all punctures, and let $\Omega_n$ be the top unit vector of $T_n$. Then $\langle\Omega_n,G(Y)\Omega_n\rangle\to z_1(Y)$ for one phase $z_1$, and $z_1$ on $\mathfrak M$ satisfies (P).*

**⟨1⟩1.** (i) holds.

**Proof.** Otherwise there are faces $F_j$ and sizes $n_j\to\infty$ that violate it with $\|A_j\|=1$ and one $e$. The scalars that normalise $f$ are bounded in terms of $c$, so $N$ is uniformly bounded on the unit ball of $\mathfrak M_k$, which is compact. Take an ultrafilter in $j$. DL0–DL4 use only the bounds by $\mathcal C,Q,\nu,N$ and the sizes $n_j$, $2n_j$, $n_j/2$ of the same face. They apply to the sequence and contradict DL4.

**⟨1⟩2.** (ii) holds.

**Proof.** By A52.1 and the invariance of the network $\operatorname{Tr}_p(\mathsf R\,\cdot)=\sum_qC_{pq}\operatorname{Tr}_q(\cdot)$ on $\mathbb T^{\rm a}_n$. Take limits of words as in (4). As $z\circ\mathsf R=z$, and polynomials in the real numbers $z(Y)$, $Y\in\mathfrak S_+$, separate the phases, the coefficient of $z$ gives $Z^z_p=\sum_qC_{pq}Z^z_q$. The first row is $Z^z_1=\mathcal D^{-1}\sum_qd_qZ^z_q>0$. If there is one functional on $\mathfrak M$ in $\Sigma_{\mathsf t}(n)$, both limits equal it by DL4(i).

**⟨1⟩3.** (iii) holds.

**Proof.** $\langle\Omega_n,G(Y)\Omega_n\rangle\to\pi(Y)_{11}$, and $e_1$ is a joint eigenvector because its eigenspace has dimension one. DL4(ii) gives the four reflections at the lines through $c_0$. For large $n$ the top eigenvalue of $T_n$ is simple, so the functional is the limit $m\to\infty$ of the traces on $n$ cells and time $m$ even. These are invariant under all lattice translations.

**⟨1⟩QED.** Steps 1–3.

**Reading.** The joint gap is **not** needed for (P). It selects one pure phase. It does not by itself make $\omega^{\rm a}_\infty=\omega^{\rm d}_\infty$: a second phase with a larger least energy would still have positive weight on $\mathbb T^{\rm a}_n$. I have not excluded this from (H) and a simple joint ground, and I give no example of it. For (P) it does not matter.

## 6. DL6. Turn-odd pairs decay at all scales

**Theorem DL6.** *Assume (H). Let $X\in\mathfrak M$ with $\theta_tX=X$ and $\mathsf RX=-X$. For every $\varepsilon>0$ there are $r_0,n_0$ with $|\omega^{\rm a}_n(X_0X_v)|\le\varepsilon$ for all $n\ge n_0$ in $\mathcal N$ and all $v\in(2\mathbb Z)^2$ whose distance from $0$ on $\mathbb T^{\rm a}_n$ is at least $r_0$.*

**⟨1⟩1.** If not, there are an ultrafilter and $v_n$ with $r_n=|v_n|\to\infty$ and $|\omega^{\rm a}_n(X_0X_{v_n})|>\varepsilon$, and $r_n/n$ has a limit $\varrho$.

**Proof.** The distance on $\mathbb T^{\rm a}_n$ is bounded by $Kn$, so $n\to\infty$. Compactness.

**⟨1⟩2.** $\varrho=0$.

**Proof.** If $\varrho>0$ the limit is the value of DL1 at a point $z\ne0$. It is constant by DL2, and equal to $\frac1Z\operatorname{Tr}(me^{-D}\pi(X)^2)=0$ by DL4(ii).

**⟨1⟩3.** $g(\zeta)=\lim\omega^{\rm a}_n(X_0X_{v})$, $v/r_n\to\zeta\in\mathbb R^2\setminus0$, exists, is continuous and depends on $|\zeta|$ only.

**Proof.** DL1 ⟨1⟩1 in units of $r_n$ gives strips of width $n/r_n\to\infty$. So for each of the four coordinates, at fixed real value of the transverse one, $g$ extends to a holomorphic function on each open half plane, bounded by $C$. The continuity is DL1 ⟨1⟩2. By Lemma T of (I4) in logarithmic variables, $g$ extends in each quadrant of both frames to $|\arg\zeta_1|+|\arg\zeta_2|<\frac\pi2$ with bound $C$. For $\zeta_1=\varrho'\cos\psi$, $\zeta_2=\varrho'\sin\psi$, $0<\operatorname{Re}\psi<\frac\pi2$, the product of the tangents of the arguments is $\tanh^2\operatorname{Im}\psi<1$. So $\varphi\mapsto g(\varrho'e^{i\varphi})$ is entire and bounded. Use Liouville's theorem.

**⟨1⟩4.** $g\ge0$ on the $t$ axis and $g\le0$ on the $\xi$ axis.

**Proof.** The first is DL0(i) for $\theta_t$, with $\theta_tX=X$. For the second let $A_n=X(s_n,0)$ with $2s_n/r_n\to\varrho'$. $\theta_\xi X=-X$, so $\theta_\xi(A_n)A_n=-X(-s_n,0)X(s_n,0)$. This is a small mark since $r_n/n\to0$. By DL4 $\lim\omega^{\rm a}_n(\theta_\xi(A_n)A_n)\ge0$.

**⟨1⟩QED.** By steps 3 and 4 $g=0$, against step 1.

This is where small marks with $\rho_n\to\infty$ are used. DL4 holds at every scale $o(n)$, not only at fixed separation. There is no rate. For turn-even marks the value at scale $r$, $1\ll r\ll n$, is **not** shown to be the same for all such $r$. A profile like $1-\frac{\log r}{\log n}$ passes all tests above.

## 7. DL7. Each torus has one half of the deficit bound

Here heat is not used. $X$ is a block mark in $\mathfrak M_1$ with $\theta_tX=X$, $\mathsf RX=-X$. Let $M=\frac n2$ be even. Block displacements are $2(\xi,\eta)$, now with $(\xi,\eta)\in\mathbb Z^2$. Put $c^\bullet(\xi,\eta)=\operatorname{Re}\omega^\bullet_n(X_0X_{2(\xi,\eta)})$, $c^\bullet(0)=0$, $\bullet\in\{{\rm a},{\rm d}\}$, $A=\{\xi+\eta\text{ even}\}$, $W(k)=2-\cos p-\cos q$ and
$$
 D^\bullet_n(k)=\sum_{z\in A}c^\bullet(z)\big(1-\cos k\cdot z\big),\qquad k=(p,q),
$$
the sum over one period of the torus, $k$ in its dual lattice.

**Proposition DL7.** *(i) $D^{\rm a}_n(k)\ge0$ for all $k$ with $p\pm q\in\frac{2\pi}M\mathbb Z$.*

*(ii) $D^{\rm d}_n(k)\le5\,c_1^{\rm d}\,W(k)$ for all $k\in\frac{2\pi}M\mathbb Z^2$ with $|p|,|q|\le\frac\pi2$, where $c_1^{\rm d}=-c^{\rm d}(1,0)\ge0$.*

**⟨1⟩1.** (i) holds.

**Proof.** On $A$ use $t=\frac{\xi+\eta}2,x=\frac{\xi-\eta}2\in\mathbb Z/M$ and $\omega=p+q$, $p'=p-q$. For $1\le j\le M-1$, $C_j(p')=\sum_xc^{\rm a}(j,x)e^{ip'x}\ge0$ by positivity for $\theta_t$, translation invariance in $x$ and $\theta_tX=X$. Put $V(\omega,p')=\sum_Ac^{\rm a}\cos k\cdot z$. Then $V(0,p')-V(\omega,p')=\sum_jC_j(p')(1-\cos\omega j)\ge0$. By $\mathsf R$ and the reflections $V(0,p')=V(p',0)\le V(0,0)$.

**⟨1⟩2.** For $q\in\frac{2\pi}M\mathbb Z$ and $1\le\xi\le M-1$, $s_q(\xi):=-\sum_\eta c^{\rm d}(\xi,\eta)e^{iq\eta}=\int_{[0,1]}\frac12(r^{\xi-1}+r^{M-\xi-1})d\mu_q(r)$ with $\mu_q\ge0$.

**Proof.** One row of blocks is $R_n^2\ge0$, and the row with one $X$ is anti-Hermitian since $\theta_\xi X=-X$. So $s_q(\xi)=\sum b_{ij}\lambda_i^{M-\xi-1}\lambda_j^{\xi-1}$ with $b_{ij}\ge0$ and $\lambda_i$ the eigenvalues of $R_n^2$. A term is a positive multiple of $r^{\xi-1}$ or of $r^{M-\xi-1}$, $r\le1$ the ratio of the two eigenvalues. Symmetrise by $s_q(\xi)=s_q(M-\xi)$, which follows from $\theta_\xi$.

**⟨1⟩3.** With $\hat v(p,q)=\sum c^{\rm d}(z)\cos k\cdot z$: $\hat v(p,q)\ge\hat v(0,q)$, and $\hat v(\pi,q)-\hat v(\pi+p,q)\le2(1-\cos p)\,s_q(1)$ for $|p|\le\frac\pi2$.

**Proof.** The first difference is $\sum_\xi(1-\cos p\xi)s_q(\xi)\ge0$. The second is $\sum_{\xi=1}^{M-1}(-1)^{\xi+1}(1-\cos p\xi)s_q(\xi)=\int H_r(p)d\mu_q$. Here $M$ is even, so both terms of step 2 give
$$
 H_r(p)=\sum_{\xi=1}^{M-1}(-1)^{\xi+1}r^{\xi-1}(1-\cos p\xi)=\frac{(1-r)(1-\cos p)\,(1-r^M)}{(1+r)(1+r^2+2r\cos p)} .
$$
For $\cos p\ge0$ this is at most $1-\cos p$. Finally $s_q(1)\ge\frac12\mu_q([0,1])$.

**⟨1⟩4.** $s_q(1)\le5c_1^{\rm d}$ if $|q-\pi|\le\frac\pi2$.

**Proof.** Let $\varsigma=\pm1$. Positivity for the sum of $X$ and $\varsigma$ times its neighbour in $\eta$ gives as in step 2 $-c^{\rm d}(m,0)-\varsigma c^{\rm d}(m,1)=\int\frac12(r^{m-1}+r^{M-m-1})d\rho_\varsigma$, $\rho_\varsigma\ge0$. By symmetry $c^{\rm d}(1,m)=c^{\rm d}(m,1)$. So
$$
 s_q(1)=c_1^{\rm d}-\sum_{m=1}^{M-1}c^{\rm d}(m,1)\cos qm=c_1^{\rm d}+\tfrac12\int\operatorname{Re}\frac{e^{iq}-r^{M-1}}{1-re^{iq}}\,d(\rho_+-\rho_-) .
$$
For $\cos q\le0$ the fraction has modulus at most $2$. At $m=1$, $\frac12(\rho_++\rho_-)([0,1])\le-2c^{\rm d}(1,0)=2c^{\rm d}_1$.

**⟨1⟩QED.** Let $\mathsf Q=(\pi,\pi)$. $D^{\rm d}_n(k)=\frac12[(\hat v(\mathsf Q)-\hat v(\mathsf Q+k))-(\hat v(k)-\hat v(0))]$. The second bracket is $\ge0$ by step 3 in both variables. The first is at most $10c_1^{\rm d}W(k)$ by steps 3 and 4, first with $q'=\pi$ and then, with the variables exchanged, at $\pi+p$.

So both halves of LD2 hold at **every finite size** with explicit constants, on two different tori. What is missing on the circle is a comparison of these tori at wavelength of order $n$.

## 8. DL8. The remaining inequality

**(D)** *There is $B$ with $D^{\rm a}_n(k)\le B\,(|k|^2+n^{-2})$ for all $n\in\mathcal N$ and all $k$ with $p\pm q\in\frac{2\pi}M\mathbb Z$, $|p\pm q|\le\pi$.*

**Proposition DL8.** *Assume (D). In the notation of DL7 let $1\le j\le\frac M2$, $\phi:\mathbb Z/M\to\mathbb R$ and $\nabla\phi(x)=\phi(x+1)-\phi(x)$. Then with an absolute constant $K$*
$$
 0\le\sum_{x,x'}\phi(x)\phi(x')\,c^{\rm a}(j,x'-x)\le\frac{KB}j\Big(\frac{\|\phi\|_2^2}{j^2}+\|\nabla\phi\|_2^2\Big).
$$
*For $\phi=n\,\mathsf f(\cdot/M)$, $\mathsf f\in C^1(\mathbb R/\mathbb Z)$, and $j\ge\delta M$ the right side is bounded uniformly in $n$. So the vectors of the smeared stretch $n\sum_x\mathsf f(x/M)X_{(0,x)}$ after a heat factor are bounded in the reflected Hilbert–Schmidt norm on the circle.*

**⟨1⟩1.** $C_j(p')\le\frac{KB}j(j^{-2}+p'^2)$ for $1\le j\le\frac M2$, $|p'|\le\pi$.

**Proof.** $C_j(p')$ is nonincreasing in $1\le j\le\frac M2$, as a convex symmetric function of $j$. Let $\omega=\frac{2\pi}M\lfloor\frac M{2j}\rfloor\in(\frac\pi{2j},\frac\pi j]$. For $i\le j$, $1-\cos\omega i\ge\frac2{\pi^2}\omega^2i^2$, so $\sum_{i\le j}(1-\cos\omega i)\ge\frac j6$. By DL7 ⟨1⟩1 $\frac j6C_j(p')\le V(0,p')-V(\omega,p')\le V(0,0)-V(\omega,p')=D^{\rm a}_n$ at $(\omega,p')$. Use (D) and $n^{-1}\le j^{-1}$.

**⟨1⟩QED.** Expand $\phi$ in the momenta $p'\in\frac{2\pi}M\mathbb Z$ and use $|p'|\le\frac\pi2|1-e^{ip'}|$. For the last claim $\|\phi\|_2^2\le Kn^3$ and $\|\nabla\phi\|_2^2\le Kn$.

(D) is **supplied** here and is not derived from (H). By DL7(ii) it would follow from
$$
 D^{\rm a}_n(k)-D^{\rm d}_n(k)\le B'\,(|k|^2+n^{-2})
$$
at the common momenta $k\in\frac{2\pi}M\mathbb Z^2$, together with the same estimate at the other momenta of $\mathbb T^{\rm a}_n$.

## 9. What is supplied, derived and open

| Supplied | Derived |
|---|---|
| $\mathcal C$ nontrivial unitary fusion, $F>0$, $S(F)=F$, (Sq) on one orbit | Small marks are central in every limit. All phases, and both torus limits, have all four reflections. (P) for both. Turn-odd pairs tend to zero uniformly at all scales |
| in addition a simple joint ground | One pure phase with (P), from the cylinder ground |
| scalars $\pi(Y)$ on $\mathcal H_1$ | $\omega^{\rm a}_\infty=\omega^{\rm d}_\infty$ on fixed marks |
| $F>0$, $S(F)=F$ only | DL7 at every even $M$ |
| (D) | The local stretch has weight two on the circle, as a bound |

**Size and depth.** DL0–DL2 have constants depending on $\mathcal C,Q,N$ only. DL3–DL6 pass to an ultrafilter limit. DL5(i) and DL6 are uniform in the size, and DL5(i) in the face, but $n_0$ and $r_0$ are not explicit. Nothing depends on multiplicities, a fibre functor, integrality or a braiding of $\mathcal C$.

**What fails or was not used.**
- *A sign at finite size.* $\omega^{\rm a}_n(\theta_\xi(A)A)\ge0$ is not claimed for finite $n$. The error is $o(1)$ without a rate. The estimates of DL2 on a finite torus would at best control the change per octave, and the profile after DL6 suggests that they cannot do better than $1/\log n$ for turn-even marks.
- *Closing the tori under reading.* As LD6 observed, a square read diagonally and made positive becomes a rectangle of twice the aspect, and so on. The bounds of (I1) grow with the aspect. DL4 needs only two frames, because it compares eigenvalues and not traces.
- *PR166 DP4 alone.* Its constants depend on the separation of the marks and grow like $Q^{1/\delta}$. They do not give DL2's bound up to coincidence. DL0(iii) replaces them for small marks.
- *$F\ge0$ with a kernel.* Lemma M needs $F>0$. That case is not covered.

**What is not claimed.** No face with (Sq) and a nontrivial limit is exhibited. No fixed point, no conformal covariance, no nonzero $\beta$. A phase is a functional on marks of size $o(n)$. The $\pi(Y)$ for marks of macroscopic arcs are not central and are not treated. Charged marks, (TC), marked returns and PR0 are not addressed. (Sq) for one face remains the leading unknown of the programme.

**First remaining obstacle.** (D): the comparison of the two tori at wavelength $\sim n$ with error $n^{-2}$, which is the next order after DL4.

**Conjecture DL9 (one constant for the stretch on the circle).** *Under (H) there is $B=B(\mathcal C,Q)$ with*
$$
 0\le D^{\rm a}_n(k)\le B\,N(X)^2(|k|^2+n^{-2})\qquad\text{for all }n\in\mathcal N,\ k,\text{ and block marks }X\text{ with }\theta_tX=X,\ \mathsf RX=-X .
$$
The lower bound is DL7(i). The upper bound would be refuted by faces with one $Q$ and modes $k_n$ with $D^{\rm a}_n(k_n)/(|k_n|^2+n^{-2})\to\infty$. By DL6 and DL4.1 this could only come from pairs at separations that grow with $n$, where the $\omega^{\rm a}_n$ pair function exceeds its plane limit. A route to test: repeat ⟨1⟩1–⟨1⟩7 of DL2 with $f$ replaced by $n^{\gamma}\omega^{\rm a}_n(X_0X_v)$ and raise $\gamma$ step by step, using that a turn-odd pair has almost opposite signs on the two axes at scale $o(n)$. The threshold $\Delta<2$ of PR149 PL4(i) suggests that nothing stops this before $\gamma=4$. I have not carried it out.

**What to check or prove first.** (a) Referee DL2 on its own. It uses no category. Steps ⟨1⟩1, ⟨1⟩5 and ⟨1⟩6 carry the risk. (b) Referee DL0(iii) and DL4 ⟨1⟩3. (c) Conjecture DL9. (d) A lower bound on $\beta$ from $\kappa_n$ of PR156, which is where a nontrivial limit enters.

**Dependencies.** PR151 VR0, PR166 DP1, DP3, Lemma R and the method of DP5 ⟨1⟩2, PR149 Lemma T and PL1 ⟨1⟩4 ⟨2⟩2, A52.1, A60.1, A78.1, and an earlier draft of PR179 (proposed) for the statement of (P) and in DL4.1 only. Standard facts: Hölder's inequality for Schatten norms, Cauchy's estimates, Montel's and Liouville's theorems, continuity theorem for characteristic functions, Stone–Weierstrass, spectral theorem. No external paper is cited.

## 10. Frozen state and unchecked points

*Frozen on 23 December 2026. All of DL0–DL8 is a first written draft. It was not re-read as a whole after writing, not checked by a second model, and no diagnostic was run. DL9 is a conjecture.*

**The puncture at $0$ in DL2.** The lemma does not assume that $f$ is defined or continuous at $0$. It assumes one bound $C$ in (R4) on all four families of strips **up to their edges**, including the lines through $0$, and a representation (1) with finite mass. The existence of $\lim_{t\to0}f(t,0)$ is derived from (1). A bound that grows as the edge is approached, as in PR166 DP4, is not enough.

**Bounded marks of support $o(n)$.** DL1 covers them as defined in §0: a fixed number of factors from fixed $\mathfrak M_k$, disjoint diamonds, fixed coefficients. The limit $n\to\infty$ is taken at displacements of order $n$, so the boxes shrink to the puncture. An arbitrary operator with support $o(n)$ and bounded norm in the $t$ reading is **not** covered, because DL0(iii) needs the bound $N$ in all rotated readings.

**Points that a referee should check first.**
1. DL2 ⟨1⟩1 (domain in the angle), ⟨1⟩5 and ⟨1⟩6 (constants, and the restriction to small $t$).
2. DL0(iii): the change of basis with $K'$ twists, and Lemma M for many marks on the long torus.
3. DL1 ⟨1⟩2–⟨1⟩3: equicontinuity near the lines $\tau,\sigma\in\mathbb Z$, tightness in $p$, and the bound on the mass of $\mu$.
4. DL4 ⟨1⟩1 and ⟨1⟩3: absolute convergence with the twist $\mathbf h$, and the comparison of measures.
5. DL5(i): the claim that every step is uniform in the face.
6. DL7 ⟨1⟩3–⟨1⟩4: the closed form of $H_r$ and the constant $5$.
7. DL4.1 depends on the draft of PR179, which is itself proposed.
