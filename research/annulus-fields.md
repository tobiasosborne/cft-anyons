# Annulus tests for a prescribed local field

*14 December 2026. [Independent review](reviews/annulus-fields.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** A lattice family is meant to realise a field of prescribed real weights $h,\bar h\ge0$. Which heat-kernel amplitudes of a local excitation of the lattice vacuum test this, and what do finitely many of them certify?

**Answer in brief.** A point insertion generally contains many energy levels. Even in an exact CFT its projected angular sector carries a hypergeometric tower of global descendants. So a rank-one fit to three widths is wrong unless $h\bar h=0$. Convergence along an arithmetic progression of widths to that tower fixes the whole low-energy spectral measure (A5). Three widths certify weight near $\Delta$, and two widths certify surviving low-energy weight with no target exponent (A6). Neither the uniform norm bound of [G8](construction.md) nor A5 identifies a primary field, a sector or correlation functions.

## 1. The target

On a circle of circumference $2\pi$ let $D=L_0+\bar L_0$ be the vacuum-subtracted energy and $J=L_0-\bar L_0$ the rotation generator. Let $U(\theta)=e^{i\theta J}$ be the rotation through $+\theta$. Put $\Delta=h+\bar h$ and $s=h-\bar h$.

For $h\ge0$ let $|h\rangle$ be a lowest-weight vector of a unitary positive-energy representation of $\mathfrak{sl}_2=\langle L_{-1},L_0,L_1\rangle$, with $L_1|h\rangle=0$, $L_0|h\rangle=h|h\rangle$ and $L_{-1}^*=L_1$. From $[L_1,L_{-1}]=2L_0$, induction gives $L_1L_{-1}^n|h\rangle=n(2h+n-1)L_{-1}^{n-1}|h\rangle$. Hence
$$\Big\|\tfrac1{n!}L_{-1}^n|h\rangle\Big\|^2=a_n(h)=\frac{(2h)_n}{n!},\qquad \sum_na_n(h)x^n=(1-x)^{-2h}\quad(|x|<1),$$
with $(y)_n$ the rising factorial. For $h=0$ every $a_n$ with $n\ge1$ vanishes.

The insertion of the primary at $z=1$ in the fixed plane frame is the translate of the insertion at the origin. Formally it is $v=e^{L_{-1}+\bar L_{-1}}|h,\bar h\rangle=\sum_{n,m}w_{nm}$ with $w_{nm}=L_{-1}^n\bar L_{-1}^m|h,\bar h\rangle/(n!\,m!)$. The $w_{nm}$ are orthogonal with $\|w_{nm}\|^2=a_n(h)a_m(\bar h)$, $Dw_{nm}=(\Delta+n+m)w_{nm}$ and $Jw_{nm}=(s+n-m)w_{nm}$. For $\Delta>0$ the point on the unit circle gives a non-normalisable vector. Adding a collar gives $\|e^{-bD}v\|^2=e^{-2b\Delta}(1-e^{-2b})^{-2\Delta}$ is finite for every $b>0$. For $t>0$,
$$\langle v,e^{-tD}U(\theta)v\rangle=\sum_{n,m\ge0}a_n(h)a_m(\bar h)\,e^{-(\Delta+n+m)t}e^{i(s+n-m)\theta}=e^{-t\Delta}e^{is\theta}(1-q)^{-2h}(1-\bar q)^{-2\bar h},$$
with $q=e^{-t+i\theta}$. This is the familiar plane two-point function, which checks the signs.

The phase $e^{is\theta}$ belongs to the fixed plane frame. Rotating the translated insertion moves it to $e^{i\theta}$ and multiplies it by the spin phase $e^{is\theta}$. In the cylinder frame, where the field carries the factor $z^h\bar z^{\bar h}$, rotation moves the insertion with no phase. Frame choice changes this phase and nothing else. The angular projection $\Pi_s=\frac1{2\pi}\int_0^{2\pi}e^{-is\theta}U(\theta)\,d\theta$ onto $J=s$ is intrinsic. It keeps exactly the terms with $n=m$.
$$F(t)=\langle v,e^{-tD}\Pi_sv\rangle=\sum_{n\ge0}c_ne^{-t(\Delta+2n)},\qquad c_n=a_n(h)a_n(\bar h),$$
which equals $e^{-t\Delta}\,{}_2F_1(2h,2\bar h;1;e^{-2t})$. Since $c_1=4h\bar h$, the tower has a single atom exactly when $h\bar h=0$. Otherwise Cauchy–Schwarz is strict, so $F(b+t_0)^2<F(b)F(b+2t_0)$ for all $b,t_0>0$. A test demanding equality, that is, one state of energy $\Delta$, rejects the exact CFT at every finite collar.

## 2. Lattice data

For each $N$ take a finite-dimensional Hilbert space $\mathcal H_N$, a self-adjoint $D_N\ge0$ and a unitary $U_N$ commuting with $D_N$. Here $D_N$ is the rescaled vacuum-subtracted energy, with circumference $2\pi$ and a prescribed velocity. $U_N$ is the one-cell translation in the positive direction, so it plays the role of $U(2\pi/N)$, and $U_N^N=\vartheta\mathbf 1$ on the sector considered, with $\vartheta=e^{2\pi is}$. Let $\Pi_{s,N}$ be the eigenprojection of $U_N$ for $e^{2\pi is/N}$. It equals $\frac1N\sum_{r=0}^{N-1}e^{-2\pi irs/N}U_N^r$, so it is an exact filter and involves no fit. Let $v_N=N^\Delta Z\Omega_N$ for a fixed local operator $Z$ on the vacuum ring, or a punctured intertwiner into the correct sector with a prescribed renormalisation. Put $V_N=\Pi_{s,N}v_N$, let $\mu_N$ be the spectral measure of $D_N$ in $V_N$, and set
$$M_N(t)=\langle V_N,e^{-tD_N}V_N\rangle=\int e^{-tE}\,d\mu_N(E).$$

$U(2\pi/N)$ has eigenvalue $e^{2\pi is/N}$ exactly on $J\equiv s\bmod N$. So $\Pi_{s,N}$ aliases spin $s$ with $s+kN$. The hypothesis below states convergence after this projection, and therefore tests their combined weight. It cannot resolve the different aliases without an extra hypothesis.

## 3. Results

Fix $b,t_0>0$. Let $\nu_N$ be the image of $e^{-bE}d\mu_N(E)$ under $x=e^{-t_0E}$, a finite positive measure on $(0,1]$. Put $x_n=e^{-t_0(\Delta+2n)}$ and $\nu=A\sum_nc_ne^{-b(\Delta+2n)}\delta_{x_n}$.

**A5.** Suppose that for some $A>0$ and every $j\ge0$
$$M_N(b+jt_0)\to A\,F(b+jt_0).$$
The following hold.

1. $\nu_N\to\nu$ weakly on $[0,1]$.
2. For $0<\varepsilon<2$, $\mu_N((\Delta-\varepsilon,\Delta+\varepsilon))\to A$. Likewise $\mu_N((\Delta+2n-\varepsilon,\Delta+2n+\varepsilon))\to Ac_n$ for each $n$, and $\mu_N([0,E])\to A\sum_{\Delta+2n<E}c_n$ for every $E\notin\Delta+2\mathbb N$.
3. Let $g$ be continuous, $0\le g\le1$, with support in $(\Delta-\varepsilon,\Delta+\varepsilon)$ and $g(\Delta)=1$, and put $\xi_N=g(D_N)V_N$. Then $\|\xi_N\|^2\to A$, $\|(D_N-\Delta)\xi_N\|\to0$, and $\|\xi_N-P_N V_N\|\to0$ if moreover $g=1$ on a neighbourhood of $\Delta$. Here $P_N$ is the spectral projection of $D_N$ for $(\Delta-\varepsilon,\Delta+\varepsilon)$. Each $\xi_N$ lies in the range of $\Pi_{s,N}$.

**A6.** Fix one $N$ and write $M_j=M_N(b+jt_0)$ for $j=0,1,2$ and $\mu=\mu_N$.

1. Let $0<\varepsilon<2$, $q=e^{-t_0\Delta}$ and $X$ the image of $[0,\infty)\cap(\Delta-\varepsilon,\Delta+\varepsilon)$ under $x$. Let $d>0$ be the distance from $q$ to $[0,1]\setminus X$. It is $q-e^{-t_0(\Delta+\varepsilon)}$ if $\varepsilon\ge\Delta$, and otherwise the smaller of this and $e^{-t_0(\Delta-\varepsilon)}-q$. Then
$$\mu((\Delta-\varepsilon,\Delta+\varepsilon))\ \ge\ e^{b\max(0,\Delta-\varepsilon)}\Big[M_0-\frac{M_2-2qM_1+q^2M_0}{d^2}\Big].$$
2. On the exact target $M_j=AF(b+jt_0)$ the bracket is at least $Ae^{-b\Delta}\big[1-(q/d)^2({}_2F_1(2h,2\bar h;1;e^{-2b})-1)\big]$, and ${}_2F_1-1=4h\bar he^{-2b}+O(e^{-4b})$. If each $M_j$ is within $\eta$ of its target, the bracket moves by at most $\eta(1+4/d^2)$.
3. **Survival.** For $\tau>0$ and $E_*>0$,
$$\mu([0,E_*])\ \ge\ \frac{M_N(b+\tau)-e^{-\tau E_*}M_N(b)}{1-e^{-\tau E_*}} .$$
Hence $\liminf_NM_N(b+\tau)>e^{-\tau E_*}\limsup_NM_N(b)$ implies $\liminf_N\mu_N([0,E_*])>0$.

## 4. Proofs

**A5.1.** $\int x^j\,d\nu_N=M_N(b+jt_0)\to\int x^j\,d\nu$. The case $j=0$ bounds the masses. Polynomials are uniformly dense in $C[0,1]$, so $\int\phi\,d\nu_N\to\int\phi\,d\nu$ for every continuous $\phi$. This is determinacy of the Hausdorff moment problem.

**A5.2.** The images of the stated intervals are intervals whose relative boundaries in $[0,1]$ are $\nu$-null, because $0<\varepsilon<2$. Since $\nu(\{0\})=0$, no mass of the heat-weighted measures escapes to infinite energy. This need not hold for the unweighted measures. On each bounded energy interval $e^{bE}$ is bounded and continuous. Weak convergence and $\nu$-null boundaries give the limits, with $c_0=1$.

**A5.3.** $\|\xi_N\|^2=\int g^2e^{bE}d\nu_N$ and $\|(D_N-\Delta)\xi_N\|^2=\int(E-\Delta)^2g^2e^{bE}d\nu_N$. As functions of $x$ both integrands are continuous on $[0,1]$ and vanish near $x=0$. The limits are $A$ and $0$, because the only atom of $\nu$ in the support of $g$ is at $q$. If $g=1$ on $(\Delta-\varepsilon',\Delta+\varepsilon')$, then $\|\xi_N-P_NV_N\|^2\le\mu_N(K)$ with $K=[\Delta-\varepsilon,\Delta-\varepsilon']\cup[\Delta+\varepsilon',\Delta+\varepsilon]$. Since the limiting measure gives $K$ zero mass and $K$ is closed and bounded, $\limsup\mu_N(K)\le0$. Finally $g(D_N)$ commutes with $U_N$. $\square$

**A6.1.** Write $\nu=\nu_N$ for this paragraph. By Chebyshev, $\nu([0,1]\setminus X)\le d^{-2}\int(x-q)^2d\nu=d^{-2}(M_2-2qM_1+q^2M_0)$. On $X$ the energy is at least $\max(0,\Delta-\varepsilon)$, so $e^{bE}\ge e^{b\max(0,\Delta-\varepsilon)}$ there. Then $\mu(W)=\int_Xe^{bE}d\nu\ge e^{b\max(0,\Delta-\varepsilon)}\nu(X)$, where $W=(\Delta-\varepsilon,\Delta+\varepsilon)$.

**A6.2.** The atom $n=0$ sits at $q$, so it contributes $Ae^{-b\Delta}$ to $M_0$ and nothing to the variance. For $n\ge1$, $|x_n-q|\le q$. Sum over $n\ge1$. The second claim holds because $(x-q)^2$ has absolute coefficients $1,2q,q^2$ with $q\le1$.

**A6.3.** For $E>E_*$, $e^{-(b+\tau)E}\le e^{-\tau E_*}e^{-bE}$. Hence $M(b+\tau)-e^{-\tau E_*}M(b)\le\int_{[0,E_*]}e^{-bE}(e^{-\tau E}-e^{-\tau E_*})d\mu\le(1-e^{-\tau E_*})\mu([0,E_*])$. $\square$

## Consequences and limits

- On the exact target, A6.3 holds whenever $E_*>\Delta+\tau^{-1}\log{}_2F_1(2h,2\bar h;1;e^{-2b})$. The bound uses neither $\Delta$ nor $A$, and it applies to any normalisation of $v_N$.
- A6.2 certifies only a fraction $e^{-b\min(\varepsilon,\Delta)}$ of $A$, up to the $O(e^{-2b})$ tower error. Thick collars suppress descendants but cost the factor from the window edge.
- [G8](construction.md) bounds $\|Z\Omega_N\|^2$ below. This is the unprojected, unscaled squared norm, while $M_N(0)=N^{2\Delta}\|\Pi_{s,N}Z\Omega_N\|^2$ for the chosen insertion. A family whose weight sits at energies of order $N$ can satisfy that bound while $M_N(b)\to0$, so G8 alone gives no low-energy weight.
- The tower is the contribution of one field. Lower dimensions in the same projected sector can spoil this limit. Subtracting the mean removes the vacuum. Fields with equal dimensions can mix without being distinguished by these amplitudes.
- A5 concerns a single vector state. It gives neither $L_1\xi=0$ nor Virasoro modes, locality, higher-point functions or an OAR limit. Identifying the limit of $\xi_N$ as a Virasoro primary needs R2 or an equivalent, with its own hypotheses.
- If $U_N$ translates in the negative direction, $s$ becomes $-s$, which exchanges $h$ and $\bar h$.

## References

- The $\mathfrak{sl}_2$ norm and the projection are proved in §1. The identification of $v$ with the insertion at $z=1$ uses translation covariance $\phi(z)=e^{zL_{-1}}\phi(0)e^{-zL_{-1}}$, with the plane conventions of [Di Francesco, Mathieu and Sénéchal, *Conformal Field Theory*, ch. 6](https://doi.org/10.1007/978-1-4612-2256-9). The page has not been checked, and §1 does not depend on it.
- Hausdorff moment determinacy on $[0,1]$ is the density of polynomials in $C[0,1]$.
- [G8](construction.md) and [R2](transport.md).
