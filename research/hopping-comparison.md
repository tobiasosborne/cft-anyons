# From ordered ranks to adjacent sites

*15 December 2026. W29. Argument by GPT-6.3 Astra, written by Opus 5.5 and checked by Sonnet 5.5. See the [review](reviews/hopping-comparison.md).*

**Question.** Free hopping of [W11](hopping.md) on a half-filled ring moves particles but never changes the word in $M_p$. Suppose a fixed list of positive contractions, acting on $k$ consecutive particle ranks, has a uniform gap above a projection $P_p$ on the word. Does the same list, switched on only where $k$ adjacent sites are all occupied, push every vector outside $P=\bigoplus_p1\otimes P_p$ above the hopping ground energy by an amount that decays at most like a power of $\log n$?

**Answer in brief.** Yes (W29). Write each amplitude as the positive scalar hopping ground state $g$ times a vector $f$. The hopping energy then dominates a Dirichlet form in $f$ weighted by $gg$. Low-energy vectors almost never leave an empty arc of length $R\sim\log n$, by a determinant bound that holds on arbitrary superpositions. On every remaining configuration the particles of $k$ consecutive ranks lie within $kR$ of each other, and they can be slid to $k$ adjacent sites through configurations where $g$ drops by at most a power of $R$. Concavity of the logarithmic potential of the other particles makes the slide favourable on average, and rounding costs only $\log R$ per particle. Telescoping along these short paths transfers the rank gap to the site penalty at the price of a power of $\log n$.

## 1. Setting

Take the ordinary ring $a=1$, $e=1$ of W11 with $Y=1\oplus B$, $n$ sites labelled $0,\dots,n-1$ in the linear order, and $4\mid n$. Let $H$ be the hopping of W11 item 3 with $t_j=-1$ and $v_j=0$. Write a vector of $K_{1,n}=\bigoplus_p\Lambda^p\mathbb C^n\otimes M_p$ as $\psi=\sum_X\iota_X\psi(X)$ with $\psi(X)\in M_p$, where $X=\{x_1<\dots<x_p\}$ runs over ordered position sets. Then $\|\psi\|^2=\sum_X\|\psi(X)\|^2$.

Fix a finite list $\mathcal Q$ of positive contractions $q\in\mathrm{End}(B^{\otimes k})$, $k=k(q)\le k_*$, with $|\mathcal Q|=m$. Let $q^{(i)}$ act on $M_p=\mathrm{Hom}(1,B^{\otimes p})$ by postcomposition on tensor slots $i,\dots,i+k-1$, for $1\le i\le p-k+1$. Put
$$H_{\rm ord}=\sum_{q\in\mathcal Q}\sum_{i=1}^{p-k+1}q^{(i)}\quad\text{on }M_p,\qquad V_{j,q}=1^{\otimes j}\otimes i_B^{\otimes k}\,q\,(i_B^*)^{\otimes k}\otimes1\quad\text{on }Y^{\otimes n},$$
for $0\le j\le n-k$. So $(V_{j,q}\psi)(X)=q^{(r)}\psi(X)$ if $\{j,\dots,j+k-1\}\subset X$ with $x_r=j$, and $0$ otherwise. Let $V\ge V_{\rm lin}=\sum_{q}\sum_jV_{j,q}$ be any positive operator, for instance $V_{\rm lin}$ plus the windows through the seam. Let $P_p$ be projections on $M_p$ and $P=\bigoplus_p1\otimes P_p$, so $(P\psi)(X)=P_p\psi(X)$. Put $E_n=-2\csc(\pi/n)$ and $\Lambda_n=1+\log n$.

## 2. Result

**W29.** Suppose $H_{\rm ord}\ge a(1-P_p)$ on $M_p$ for every $p\ge p_0$, with $a>0$, and $P_p=0$ for $p<p_0$. There are $C_1$ depending only on $k_*$ and $m$, and $n_0$ depending only on $k_*$ and $p_0$, such that for $4\mid n\ge n_0$ and every unit $\psi\in K_{1,n}$
$$\|(1-P)\psi\|^2\le\Big(4+\frac{C_1}{a}\Lambda_n^{D}\Big)\langle\psi,(H-E_n+V)\psi\rangle+\frac2{n^2},\qquad D=k_*^2+11k_*+1 .$$
Nothing depends on $p$, on $\dim M_p$, on the ground degeneracy or on $P_p$ beyond the gap $a$.

**Corollary.** If moreover $P$ commutes with $H$ and $V$, then for $n\ge n_0$
$$(H+V)\big|_{(1-P)K_{1,n}}\ \ge\ E_n+\frac{1-2n^{-2}}{4+C_1a^{-1}\Lambda_n^{D}} .$$
So the unscaled gap above $E_n$ on the complement of $P$ is $\Omega(\Lambda_n^{-D})$, and $n$ times it diverges. This says nothing about how close to $E_n$ the bottom of $H+V$ on $PK_{1,n}$ lies.

## 3. Proof

**Step 0 (the bottom).** On block $(p,\lambda)$, W11 item 3 gives $H=d\Gamma_p(h^\gamma)\otimes1$ with $h^\gamma=-(s_\gamma+s_\gamma^*)$, $\gamma=(-1)^{p-1}\lambda$, and one-body eigenvalues $-2\cos(2\pi q/n)$, $q\in\alpha+\mathbb Z$. The labels with positive cosine form a run of $n/2$ consecutive labels, or of $n/2-1$ when two labels sit at cosine zero. Summing cosines over an arithmetic progression gives $\cos(c)/\sin(\pi/n)$ or $\cot(\pi/n)$, so the sum $\Sigma_\gamma$ of the negative one-body eigenvalues obeys $\Sigma_\gamma\ge E_n$. Every Slater vector with occupied set $S$ has energy $\sum_S\varepsilon\ge\Sigma_\gamma+\sum_{\varepsilon_q<0,\,q\notin S}|\varepsilon_q|$. Hence $H\ge E_n$. The bound is attained on the block $p=n/2$, $\lambda=1$ whenever $M_{n/2,1}\ne0$.

**Lemma 1 (ground-state transform).** Let $S_p=\{-\tfrac{p-1}2,\dots,\tfrac{p-1}2\}$ and $\gamma_0=(-1)^{p-1}$, so $S_p\subset\alpha+\mathbb Z$ with $e^{2\pi i\alpha}=\gamma_0$. With $\varphi_q(x)=n^{-1/2}e^{-2\pi iqx/n}$ and $w_j=e^{-2\pi ix_j/n}$, the Vandermonde identity and $w_l-w_j=-2ie^{-i\pi(x_l+x_j)/n}\sin(\pi(x_l-x_j)/n)$ give
$$\det[\varphi_q(x_j)]_{j,\,q\in S_p}=(-2i)^{p(p-1)/2}n^{-p/2}\,g(X),\qquad g(X)=\prod_{j<l}\sin\frac{\pi(x_l-x_j)}n>0,$$
since the phases $\prod_jw_j^{-(p-1)/2}\prod_{j<l}e^{-i\pi(x_j+x_l)/n}$ cancel. In the ordered basis $\iota_X$ an interior hop has coefficient $-1$, and by W11 Step 3 the seam hop from $X\ni n-1$ to $Y\ni0$ has coefficient $-\gamma(-1)^{p-1}=-\lambda$. So the scalar problem with $\lambda=1$ is the graph operator $A=-\sum_{X\sim Y}$ on all hops, and $g$ is its eigenvector with eigenvalue $e_p=-2\sin(\pi p/n)/\sin(\pi/n)\ge E_n$. On the full $M_p$ the seam coefficient is $-T$ with $T=\bigoplus_\lambda\lambda$ unitary. Put $\psi=gf$. Expanding $\|f(X)-T_{XY}f(Y)\|^2$ and using $\sum_{Y\sim X}g(Y)=-e_pg(X)$,
$$\langle\psi,(H-e_p)\psi\rangle=\sum_{\{X,Y\}}g(X)g(Y)\,\|f(X)-T_{XY}f(Y)\|^2\ \ge\ \sum_{\{X,Y\}\ \rm interior}g(X)g(Y)\,\|f(X)-f(Y)\|^2=:\mathcal D_p(f).$$
Since $e_p\ge E_n$, $\langle\psi_p,(H-E_n)\psi_p\rangle\ge\mathcal D_p(f)$ on each sector $p$.

**Lemma 2 (holes).** Let $R\ge1$ and let $\mathcal B$ be the diagonal projection onto configurations with $R$ consecutive vacant sites somewhere on the ring, the seam included. For $n\ge8$ and every $\psi$,
$$\|\mathcal B\psi\|^2\le2n\,e^{-R/4}\|\psi\|^2+4\langle\psi,(H-E_n)\psi\rangle .$$
*Proof.* Let $Q$ be the spectral projection of $H$ for $[E_n,E_n+\tfrac12)$. By Step 0, $\|(1-Q)\psi\|^2\le2\langle\psi,(H-E_n)\psi\rangle$. On block $(p,\lambda)$, $Q=Q_\gamma\otimes1$, and every Slater vector in the range of $Q_\gamma$ contains all $r$ modes $f_1,\dots,f_r$ with $|q|\le n/8$, since an empty one costs at least $2\cos(\pi/4)>\tfrac12$. The closed interval $[-n/8,n/8]$ has integer length, so $r\ge n/4$. So $Q_\gamma\Lambda^p\mathbb C^n\subset\{f_1\wedge\dots\wedge f_r\wedge\xi:\xi\in\Lambda^{p-r}F^\perp\}$ with $F=\mathrm{span}\,f_i$, and $\|f_1\wedge\dots\wedge f_r\wedge\xi\|=\|\xi\|$. For an arc $A$ of $R$ sites the projection $E_A$ onto vacant $A$ is $\Lambda^p(1-\Pi_A)\otimes1$. Wedging with a decomposable $r$-vector of norm $\nu$ has norm at most $\nu$, so
$$\|E_A(f_1\wedge\dots\wedge f_r\wedge\xi)\|^2\le\det\big(1-K\big)\|\xi\|^2\le e^{-\mathrm{tr}K}\|\xi\|^2,\qquad K=[\langle f_i,\Pi_Af_j\rangle],$$
and $\mathrm{tr}K=\sum_i\sum_{x\in A}|f_i(x)|^2=rR/n\ge R/4$. As $\mathcal B\le\sum_AE_A$ over the $n$ arcs, $\|\mathcal BQ\psi\|^2\le ne^{-R/4}\|\psi\|^2$, and $\|\mathcal B\psi\|^2\le2\|\mathcal BQ\psi\|^2+2\|(1-Q)\psi\|^2$. $\square$

**Lemma 3 (sliding a window).** Let $X$ have every ring gap between consecutive particles at most $R$, let $1\le k\le k_*$, $L=k_*R\le n/2$, and let $x=(x_i,\dots,x_{i+k-1})$ be the positions of $k$ consecutive ranks, inside $I=[x_i,x_{i+k-1}]$ of length at most $L$. There is a path $X=Y_0,\dots,Y_\ell=Z$ of interior hops of these $k$ particles inside $I$, with $\ell\le kL$, ending with the $k$ particles on adjacent sites, such that every $Y_t$ obeys
$$g(Y_t)\ge\kappa\,g(X),\qquad\kappa=\Big(\frac2{\pi L}\Big)^{k^2/2}e^{-k\pi^2(2+\log L)/2}.$$
*Proof.* Pairs of outside particles are untouched. Pairs inside the window have separation between $1$ and $L\le n/2$ before and after, and $2d/n\le\sin(\pi d/n)\le\pi d/n$ there, so they lose at most $(2/\pi L)^{k(k-1)/2}$. The mixed pairs contribute $\sum_mF(y_m)$ with
$$F(t)=\sum_{y\notin I}\log\Big|\sin\frac{\pi(y-t)}n\Big|,\qquad F''(t)=-\frac{\pi^2}{n^2}\sum_{y\notin I}\csc^2\frac{\pi(y-t)}n<0\ \text{ on }I .$$
*Continuous slide.* Let $z_m=\bar x+m-\tfrac{k+1}2$ with $\bar x$ the mean of $x$, and $x(s)=x+s(z-x)$. Then $d=x-z$ is nondecreasing with mean $0$, so $z_1\ge x_1$, $z_k\le x_k$, and $x(s)=z+(1-s)d$ is majorised by $x$. Karamata for the concave $F$ on $I$ gives $\sum F(x_m(s))\ge\sum F(x_m)$.

*Variation of $F'$.* For $t\in I$ use $|\sin(\pi u/n)|\ge2\,\mathrm{dist}(u,n\mathbb Z)/n$. The lattice copies $y+n\mathbb Z$ of the outside particles are distinct integers outside $I$, at most one at each distance $\delta\ge1$ on each side, and $\int_I|t-c|^{-2}dt\le\min(1/\delta,L/\delta^2)$ for a point $c$ at distance $\delta$. So
$$\Lambda:=\sup_{t\in I}|F'(t)-F'(c_I)|\le\int_I|F''|\le\frac{\pi^2}4\cdot2\Big(\sum_{\delta\le L}\frac1\delta+\sum_{\delta>L}\frac L{\delta^2}\Big)\le\frac{\pi^2}2(2+\log L),$$
with $c_I$ the midpoint.

*Rounding.* If $F'(c_I)\ge0$ put $y(s)=\lceil x(s)\rceil$, otherwise $\lfloor x(s)\rfloor$. Consecutive entries of $x(s)$ differ by at least $1$, so $y(s)$ is strictly increasing, it stays in $I$ because the ends of $I$ are integers, and $y(1)$ is $k$ adjacent sites. Each entry moves monotonically, so $y(s)$ changes by unit jumps, at most $L$ per particle. When several jump at once, move the right-movers in decreasing rank, then the left-movers in increasing rank. A right-mover's target is then vacant, since a blocking neighbour must itself move right and has already moved, and symmetrically for left-movers. Every configuration so produced has $0\le y_m-x_m(s_*)\le1$ in the ceiling case at its jump time $s_*$, and the mirror bound in the floor case. Then
$$\sum_mF(y_m)-\sum_mF(x_m(s_*))=\sum_m\int_{x_m(s_*)}^{y_m}F'\ge\sum_m(y_m-x_m(s_*))\big(F'(c_I)-\Lambda\big)\ge-k\Lambda$$
in the ceiling case, and likewise in the floor case. With the continuous slide, $\sum F(y_m)\ge\sum F(x_m)-k\Lambda$. $\square$

**Step 4 (assembly).** Take $R=\lceil12\log n\rceil$ and $n_0$ with $n_0\ge8$, $k_*R\le n/2$ and $n>p_0R$ for $n\ge n_0$. A configuration outside $\mathcal B$ has all gaps at most $R$, so $pR\ge n$ and $p\ge p_0$. Hence
$$\|(1-P)\psi\|^2\le\|\mathcal B\psi\|^2+\sum_{X\notin\mathcal B}\|(1-P_p)\psi(X)\|^2\le\|\mathcal B\psi\|^2+\frac1a\sum_{X\notin\mathcal B}\langle\psi(X),H_{\rm ord}\psi(X)\rangle .$$
For each such $X$ and window $w=(q,i)$ take the path of Lemma 3. Since $q^{1/2}$ is a contraction, Cauchy–Schwarz along the path and $g(X)^2\le\kappa^{-2}g(Y_t)g(Y_{t+1})$, $g(X)^2\le\kappa^{-2}g(Z)^2$ give
$$\langle\psi(X),q^{(i)}\psi(X)\rangle\le2\kappa^{-2}\langle\psi(Z),q^{(i)}\psi(Z)\rangle+2kL\kappa^{-2}\sum_tg(Y_t)g(Y_{t+1})\|f(Y_t)-f(Y_{t+1})\|^2 .$$
In $Z$ the ranks $i,\dots,i+k-1$ sit at sites $j,\dots,j+k-1$ inside $I$, which does not cross the seam, so the first term is $\langle\psi(Z),V_{j,q}\psi(Z)\rangle$. Given $(Z,w)$ the original $X$ differs only in the $k$ window positions, each within $L$ of $z_i$, so at most $(2L+1)^k$ pairs $(X,w)$ share one term. An interior edge moves a particle of known rank $r$, which lies in at most $k$ windows of each $q$. Given the window and an endpoint of the edge, $X$ is again fixed up to $(2L+1)^k$ choices. So each edge is used at most $2mk_*(2L+1)^{k_*}$ times. Summing, with Lemma 1,
$$\sum_{X\notin\mathcal B}\langle\psi(X),H_{\rm ord}\psi(X)\rangle\le2\kappa^{-2}(2L+1)^{k_*}\langle\psi,V_{\rm lin}\psi\rangle+4mk_*^2L(2L+1)^{k_*}\kappa^{-2}\sum_p\mathcal D_p(f_p).$$
Here $\kappa^{-2}\le(\pi L/2)^{k_*^2}e^{2\pi^2k_*}L^{\pi^2k_*}$ and $L=k_*R\le C\Lambda_n$, so both coefficients are at most $C_1\Lambda_n^D$. Lemma 2 gives $\|\mathcal B\psi\|^2\le2n^{-2}+4\langle H-E_n\rangle$, and $V\ge V_{\rm lin}\ge0$, $H-E_n\ge\sum_p\mathcal D_p$. $\square$

*Corollary.* For a unit $\psi$ in the range of $1-P$ the left side is $1$. As $P$ commutes with $H+V$, the bound on the quadratic form is a bound on the restriction. $\square$

## 4. Scope

- *Input.* The gap $H_{\rm ord}\ge a(1-P_p)$ is a hypothesis, and the proof uses nothing else from the word. [W28](dimer-gap.md) item 7 supplies it with $\mathcal Q=\{q_{2b+2}\}$, so $k_*=2b+2$ and $m=1$. Here $P_p$ projects onto $\mathrm{span}\{\eta_p,\zeta_p\}$ for even $p$ and is $0$ for odd $p$, $p_0=\max(b^2-b,2b+3)$ and $a=1-2\varepsilon$, which is at least $1/8$ once $d_B^{\lfloor(b-1)/2\rfloor}\ge25$.
- *Which windows.* Only site windows that do not cross the seam are used. Windows of ranks through the seam, $p$ and $1$, are not in $H_{\rm ord}$. Adding seam windows to $V$ is harmless, and they would be needed only for a gap stated on cyclic rank windows.
- *Reduction.* The corollary needs $P$ to commute with $H$ and $V$, which asks $P_p$ to commute with the seam unitary $T$ and with every $q$ at every site window, including any through the seam. For the W28 input this holds. The span is invariant under the unitary $C$ by W28 item 2, so $P_p$ commutes with $C$ and hence with $T$. Every window term, through the seam or not, is a $C$-conjugate of a translate of $q_{2b+2}$ by W28 Step 12, and kills the span by W28 item 6. For another input the commutation has to be checked.
- *What is not claimed.* No statement about the spectrum of $H+V$ inside $P$, about convergence to a CFT, or about $4\nmid n$, where $E_n$ changes. The power $D$ is not optimised, and the $\log n$ loss may be an artefact of the union bound over holes.
- *Constants.* $C_1$ depends on $k_*$ and $m$, and $n_0$ on $k_*$ and $p_0$. Neither depends on $p$, $n$, $M_p$, $P_p$ or ground degeneracy. The braiding of $\mathcal C$ is not used. The word $M_p$ enters only through $T$, which drops out of $\mathcal D_p$.

## Diagnostics

A scratch script, not committed, checked in floating point that $g$ is an eigenvector of the ordered hopping with seam weight $-1$ and eigenvalue $e_p$ and is its ground state, for $(n,p)\in\{(8,3),(8,4),(9,4),(10,5),(12,6)\}$. It ran the rounded slide of Lemma 3 on random configurations, dense on one side and sparse on the other, for $n$ up to $8000$ and $k\in\{3,4\}$. The worst loss of $\log g$ along a slide was about $2.5$, $5.8$ and $8.1$ for $k=3$ with $R=12,25,40$, and $12.8$ for $k=4$, $R=25$, far inside $\log\kappa^{-1}$. It checked $\det(1-K)\le e^{-R/4}$ for $n\in\{16,32,64,128\}$, $R\le16$ and $\alpha\in\{0,0.3,\tfrac12\}$. These are sanity checks of the three lemmas and prove nothing.

## Open

- Whether the gap on ranks holds with a larger $a$ at smaller $b$. For half-$E_8$ and $Y=1\oplus x$ the proved cases are $b=7$ and $b=11$.
- For the more general list of positive contractions, how sharp is the comparison constant? For cyclic projections the [one-sided Fourier argument](hopping-gap.md) removes the logarithmic loss.
- The same transfer for a nontrivial puncture, where $E_n$ and the seam change.

## References

- [W11](hopping.md) items 1 and 3 and Step 3 for the ordered basis, the blocks and the seam coefficient.
- Karamata's inequality, the Vandermonde determinant, Gram determinants of wedge products and $\det(1-K)\le e^{-\mathrm{tr}K}$ for $0\le K\le1$ are standard. No source was consulted.
