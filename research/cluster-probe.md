# A fixed local probe for the first cluster primaries

*15 December 2026. W56. Argument by GPT-6.3 Astra, checked and written by GPT-6.2 Sol and rederived at integration by GPT-6.3 Astra. [Review](reviews/cluster-probe.md).*

**Question.** Does a fixed microscopic observable see the lowest scalar primaries of the cluster ring, and what is its scaling factor under doubling?

**Result.** A centred projector on the first $q$ sites, gated on full occupation, gives a form limit after multiplication by $n^{1/q^2}$. Its weight is $1/(2q^2)$ in each chiral Ward identity. A sufficient condition for nonzero vacuum transitions to both lowest primary states is $(q-1)\rho^2<1$, satisfied by the half-$E_8$ quartet. Along the wavelet of W55 the scaling factor is $2^{-1/q^2}$, in particular $2^{-1/16}$ for the quartet.

## 1. Local probe and its word coefficient

Use [W51](cluster-gap.md) and [W52](cluster-spectrum.md), with fixed even $q\ge4$ and $4q\mid n$. Thus $\beta\colon1\to B^q$ is a unit cluster, $\zeta=e^{2\pi i/q}$ and the bend basis in band $r$ is the normalisation $\chi_{p,r}$ of $\sum_h\zeta^{rh}C_p^h\beta^{\otimes(p/q)}$, with $0\le h<q$. The chart twist is $u_r\equiv r/q$ in $(-1/2,1/2]$. All labels, their signs and the maps $T_n$ are those of W52. Let $\rho_a$ be the norm of the contraction in (1) of W51 at offset $a$, and $\rho=\max_{0<a<q}\rho_a<1$. Put
$$
b_0=1,\qquad b_h=\rho_{q-h}^2\ (1\le h<q),\qquad c=\frac1q\sum_{h=0}^{q-1}b_h .
$$
The observable $Z_n$ acts only when all sites $0,\ldots,q-1$ are occupied. On those configurations it acts by $\beta\beta^*-c1$ on the first $q$ ordered particles. Equivalently, on the arc it is this morphism on the $B^q$ summand of $Y^q$, extended by zero. In particular it is self-adjoint and $\|Z_n\|\le1$.

Write $w_{p,h}=C_p^h\beta^{\otimes(p/q)}$. For $p\ge2q$, on this unit word the expectation of the first $q$-particle projector is $b_h$. For $h\ne0$, conjugating the test and the vector by $C_p^{q-h}$ puts the test at offset $q-h$ in the aligned product $w_{p,0}$. It then acts inside the first two clusters, with expectation the squared norm of the cap in W51. For $h\ne h'$ an off-diagonal matrix element is $O(e^{-c_0p})$ for some $c_0>0$. Indeed, away from the first $q$ letters and the seam, one can project onto whole clusters of phase $h$, selecting one in each of a disjoint list of pairs of clusters of phase $h'$. There are $p/(2q)-O(1)$ such tests. Their product fixes $w_{p,h}$, commutes with the first-$q$-letter observable, and has norm at most $\rho^{p/(2q)-O(1)}$ on $w_{p,h'}$, by the argument of W51 §2. The same separation bounds the off-diagonal entries of the Gram matrix. Normalisation of the two Fourier vectors now gives, for bra band $r'$ and ket band $r$,
$$
\langle\chi_{p,r'},(\beta\beta^*-c1)\chi_{p,r}\rangle
=B_{r'-r}+O(e^{-c_0p}),\qquad
B_d=\frac1q\sum_{h=0}^{q-1}\zeta^{-dh}b_h-c\,\mathbf 1_{d=0}.
$$
Here and below the morphism on the first $q$ letters is tensored with the identity on the remainder. Thus $B_0=0$ and $|B_{\pm1}|\ge[1-(q-1)\rho^2]/q$. W51 §5 gives $\rho\le3/8$ for the half-$E_8$ quartet, so the bound is strictly positive there.

For unequal particle counts the matrix element of $Z_n$ vanishes. At equal count $p$, its matrix element on two lifted labels is exactly the word coefficient times $\langle R|\prod_{x=0}^{q-1}n_x|S\rangle$, with $|R\rangle,|S\rangle$ the orbital words in the common site wedge. In fact every occupied site configuration on which $Z_n$ acts uses the same first $q$ letters. For equal bands the orbital factor has modulus at most one, so the exponentially small word coefficient gives zero after any fixed power rescaling. Below take $r'\ne r$, set $v=u_{r'}$, $u=u_r$, and let $Q_R$ count right-branch creations minus annihilations in a label. Define
$$
\alpha=v-u+Q_R(\text{bra})-Q_R(\text{ket}).
$$
It is nonintegral and a multiple of $1/q$. The equality of the total counts means that the left-branch charge difference is the opposite of the right-branch charge difference.

## 2. Cauchy overlap for fixed labels

First use increasing wedges. Let $R,S$ also denote their sets of occupied wave indices and write $z_t=e^{2\pi it/n}$ for a wave index $t$. All $z_t$ in each set are distinct, and the two sets are disjoint by their distinct twists. Let $\eta_R=-e^{2\pi iv}$ and $\eta_S=-e^{2\pi iu}$, so $z_t^n$ equals the appropriate $\eta$. The one-body overlap matrix is
$$
O_{\ell s}=\frac{d_0 z_\ell}{n(z_\ell-z_s)}
=\frac{d_0 e^{i\pi(\ell-s)/n}}{2in\sin(\pi(\ell-s)/n)},\qquad d_0=1-\eta_S/\eta_R .
$$
Thus the Cauchy determinant identity gives $\langle R|S\rangle=\det O\ne0$. At the lowest word of fixed right and left charges $Q_R,Q_L$, the occupied indices run from $-n/4+1/2+u-Q_L$ through $n/4-1/2+u+Q_R$ in unit steps, by filling each branch up to its charge edge. The bra run at equal count is the ket run shifted by $\alpha$.

At these two lowest words let $D_\alpha$ multiply site $x$ by $e^{-2\pi i\alpha x/n}$, and write $S$ also for the matrix of occupied ket columns. Then $O=S^*D_\alpha S$. The sine Cauchy determinant gives its absolute log determinant as
$$
f_n(p)=p\log\left|\frac{\sin\pi\alpha}{n\sin(\pi\alpha/n)}\right|
-\sum_{\ell=1}^{p-1}(p-\ell)F_\ell,\qquad
F_\ell=\log\left|1-\frac{\sin^2(\pi\alpha/n)}{\sin^2(\pi\ell/n)}\right|.
$$
The log prefactor without $p$ is $\tfrac12\sum_{\ell=1}^{n-1} F_\ell$. This follows by factoring the numerator in each term as the product of the shifted sines and using the product of the nth roots of unity, equivalently $\prod_{\ell=0}^{n-1}|\sin(\pi(\ell+\alpha)/n)|=2^{1-n}|\sin(\pi\alpha)|$. The symmetry $F_\ell=F_{n-\ell}$ gives
$$
f_n(n/2)=\sum_{\ell<n/2}\ell F_\ell+\frac n4 F_{n/2}.
$$
Also $f_n(p+1)-f_n(p)=\tfrac12\sum_{\ell=1}^{n-1}F_\ell-\sum_{\ell=1}^pF_\ell=O(n^{-2})$ for fixed $p-n/2$, by cancellation except for finitely many $F_\ell$ near $n/2$.

For completeness let $x_{n,\ell}=\sin^2(\pi\alpha/n)/\sin^2(\pi\ell/n)$. For $\ell<n/2$ it is bounded by $C_\alpha/\ell^2$. Outside a fixed initial interval, $F_\ell+x_{n,\ell}=O(x_{n,\ell}^2)$, so the sum of $\ell(F_\ell+x_{n,\ell})$ converges by dominated summation. The initial terms converge because $\alpha$ is nonintegral. After subtracting $\alpha^2\sum_{\ell<n/2}1/\ell$ from $\sum_{\ell<n/2}\ell x_{n,\ell}$, the remaining sum converges to $\alpha^2$ times the integral of $\pi^2x/\sin^2(\pi x)-1/x$ on $[0,1/2]$. The integrand extends continuously at zero, and replacing $\sin^2(\pi\alpha/n)$ by $(\pi\alpha/n)^2$ costs $O(n^{-2}\log n)$. The integral is $1+\log(2/\pi)$. Consequently $n^{\alpha^2}e^{f_n(p)}\to C(\alpha)>0$, with
$$
\log C(\alpha)=
-\alpha^2(1+\gamma_{\rm E}-\log\pi)
+\sum_{\ell\ge1}\ell\left(\log|1-\alpha^2/\ell^2|+\alpha^2/\ell^2\right),
$$
where $\gamma_{\rm E}$ is Euler's constant. When $|\alpha|=1/q$, centre $D_\alpha$ at $(n-1)/2$ by a scalar phase and centre the wave coordinates by diagonal conjugation. The resulting overlap matrix is real, since terms at opposite centred sites pair by complex conjugation. It stays nonsingular on the segment from $0$ to $\alpha$, by Cauchy's identity away from zero and by the identity matrix at zero. Its determinant is therefore positive. The original ground determinant has phase $e^{-i\pi\alpha(n-1)p/n}$. Along $4q\mid n$ this tends to $e^{i\pi\alpha(1/2-Q)}$, where $Q=p-n/2$ is fixed.

Any fixed word is reached from its charge ground by finitely many adjacent level moves into vacancies near the edges. On a branch, list the occupied levels in decreasing order of $\varepsilon j$. At fixed charge the list eventually agrees with the ground's consecutive tail. Since successive levels differ by at least one, the differences from the ground list are weakly decreasing and nonnegative. They form a partition, whose boxes can be added in partition order to give the moves. For one move of a bra level $\ell$ to $\ell+1$, the determinant quotient in the sine Cauchy formula is $e^{i\pi/n}$ times
$$
\prod_{\ell'\in R\setminus\{\ell\}}\frac{\sin(\pi(\ell+1-\ell')/n)}{\sin(\pi(\ell-\ell')/n)}
\prod_{s\in S}\frac{\sin(\pi(\ell-s)/n)}{\sin(\pi(\ell+1-s)/n)} .
$$
The sine ratios over the long unmodified intervals telescope. For the bra interval $a,\ldots,b$ the surviving quotient is $\sin(\pi(\ell+1-a)/n)/\sin(\pi(\ell-b)/n)$. The analogous ket ratio is reciprocal with ket endpoints. At a fixed edge these ratios are of orders $n$ and $n^{-1}$ in some order, and their product has a finite nonzero limit. Each of the remaining finitely many factors has a nonzero limit as well, since near a single edge it is a ratio of sines of fixed nonzero deviations divided by $n$, and opposite-edge differences have magnitude $n/2+O(1)$. The signs are included in these real quotients. Downward moves are handled by inverse quotients, and ket moves by conjugation and exchanging the two sets. Finally the signs of the W52 CAR words relative to increasing wedges are eventually constant. For each fixed flip the number of earlier occupied modes when it acts is eventually constant at the left edge, and equals $n/2$ plus an eventually constant correction at the right. Since $n/2$ is even this settles the parity in both cases.

For distinct bands and equal counts, the rescaled bare orbital overlap $n^{1/q^2}\langle R|S\rangle$ therefore converges on every fixed pair of labels. It has a nonzero limit at $|\alpha|=1/q$ and zero limit otherwise. Here bare overlap means that the two orbital words are paired in the same site wedge, independently of their orthogonal fusion factors.

## 3. Inserting the occupied window

For the common site CAR, put
$$
N_{xy}=\frac{\langle R|a_y^*a_x|S\rangle}{\langle R|S\rangle}
=(SO^{-1}R^*)_{xy},\qquad H(w)=\frac{\prod_{\ell\in R}(w-z_\ell)}{\prod_{s\in S}(w-z_s)} .
$$
The ratio is independent of the two word signs. The Cauchy matrix in §2 shows that $d_0N_{xy}=\sum_s c_s z_s^x$ where $A_y(w)=\sum_s c_s/(w-z_s)$ is the rational interpolant with $A_y(z_\ell)=z_\ell^{-y-1}$. In fact $O=(d_0/n)\operatorname{diag}(z_\ell)((z_\ell-z_s)^{-1})_{\ell s}$, and multiplying $SO^{-1}R^*$ gives precisely that system. For $y\ge0$ the solution is
$$
A_y(w)=\frac{1-H(w)[1/H]_{\le y,0}(w)}{w^{y+1}},
$$
where the bracket denotes the Taylor polynomial at zero. The numerator vanishes through order $y$ at zero, the poles at the $z_s$ are simple, and the function vanishes at infinity. Its interpolating values follow from $H(z_\ell)=0$. This characterises it by nonsingularity of the Cauchy matrix. The coefficient $[w^{-x-1}]A_y$ at infinity is therefore $d_0N_{xy}$.

For fixed integer $k\ne0$ write $p_k=\sum_Rz_\ell^k-\sum_Sz_s^k$. For the ground runs,
$$
p_k=(e^{2\pi i k\alpha/n}-1)\sum_S z_s^k\ \longrightarrow\ 2i\alpha\sin(\pi k/2),
\qquad H(0)=e^{2\pi i p\alpha/n}\longrightarrow e^{i\pi\alpha}.
$$
The first limit is the Riemann sum over $[-1/4,1/4]$ times $2\pi i k\alpha$. A fixed number of adjacent moves changes the power sums by $O(n^{-1})$, and changes the total indices in the phase of $H(0)$ by $O(1)$. For fixed $x,y$, the formula for $A_y$ at infinity uses only finitely many coefficients of $\log(H/H(0))=-\sum_{k\ge1}p_{-k}w^k/k$ at zero and $\log H=-\sum_{k\ge1}p_k w^{-k}/k$ at infinity. Thus the limit of $N_{xy}$ depends only on the bands and $\alpha$.

The occupation ratio is
$$
\frac{\langle R|\prod_{x=0}^{q-1}n_x|S\rangle}{\langle R|S\rangle}
=\det(N_{xy})_{0\le x,y<q}.
$$
Indeed expand $\det(R^*(1+\sum_{x<q}t_x|x\rangle\langle x|)S)/\det O$ by the matrix determinant lemma and take the coefficient of $\prod_x t_x$. In the site exterior basis that coefficient inserts the stated occupation projection. Denote the limit of the determinant by $D_{r',r}(\alpha)$.

For $|\alpha|=1/q$ this limit is nonzero. Evaluate it at the ground runs, since it is independent of the adjacent moves. Rotate $O=S^*D_\alpha S$ by a scalar phase to $O_c$ for which $\operatorname{Re} O_c\ge \cos(\pi\alpha)1$. This holds because the phases of the centred $D_\alpha$ have arguments in $[-\pi|\alpha|,\pi|\alpha|]$. Since $\|O_c\|\le1$,
$$
\operatorname{Re}O_c^{-1}=O_c^{-*}(\operatorname{Re}O_c)O_c^{-1}
\ \ge\ \cos(\pi\alpha)1 .
$$
Writing $A=\{0,\ldots,q-1\}$, the determinant of $N|_A$ has the modulus of $\det(S_A O_c^{-1}S_A^*)$, since the residual scalar and the restriction of $D_\alpha$ are phases. Conjugate the latter matrix by $(S_A S_A^*)^{-1/2}$ and use the real-part bound to obtain
$$
|\det(N|_A)|\ge\cos(\pi\alpha)^q\det(S_A S_A^*) .
$$
The limiting Gram matrix on the right integrates the modes $e^{i x\kappa}$ for $x\in A$ over the filled arc $[-\pi/2,\pi/2]$ with measure $d\kappa/(2\pi)$. It is positive definite because a nonzero trigonometric polynomial cannot vanish on that interval.

Combining §§1–3, the limit form $\mathsf Z(\eta,\xi)=\lim n^{1/q^2}\langle T_n\eta,Z_nT_n\xi\rangle$ exists on the finite span of labels. On equal-count pairs of distinct bands it is the limit bare overlap times $B_{r'-r}D_{r',r}(\alpha)$. Only $|\alpha|=1/q$ can contribute. In particular for $r'=\pm1$ the vacuum transition is
$$
\mathsf Z(\Omega_{r'},\Omega_0)=B_{r'}D_{r',0}(\alpha)e^{i\pi\alpha/2}C(\alpha),\qquad \alpha=u_{r'}=\pm 1/q .
$$
Both transitions are nonzero if $(q-1)\rho^2<1$.

## 4. Ward identity

For a form $\mathsf F$ on the finite labels define
$$
(\mathrm W^\varepsilon_m\mathsf F)(\eta,\xi)
=\mathsf F((L^\varepsilon_{-m}-L^\varepsilon_0)\eta,\xi)
-\mathsf F(\eta,(L^\varepsilon_m-L^\varepsilon_0)\xi).
$$
We use the bare orbital form first, as in [W41](dimer-ward.md) Lemma 1. Fix nonzero $m$, $k=-\varepsilon m$ and $\theta=2\pi/n$. On either lattice band the difference of chiral modes is second quantisation of the difference of the one-body symbols of W52, plus a scalar identical in both bands. When pairing the two site wedges, the scalar cancels. The bra-band symbol minus the ket-band one, with their zero modes subtracted, differs only at the seam. Put $\delta_\eta=\eta_R-\eta_S$ and define
$$
X_E=-\frac{n}{4\pi}(e^{-ik\theta/2}-1)
\big(\overline{\delta_\eta}|0\rangle\langle n-1|+\delta_\eta|n-1\rangle\langle0|\big),
$$
$$
X_P=\frac{in}{8\pi}(e^{-ik\theta}-1)
\big(\delta_\eta|n-2\rangle\langle0|-\overline{\delta_\eta}|0\rangle\langle n-2|\big).
$$
Then the symbol difference is $(X_E+\varepsilon X_P)/2$. The hop into site zero across the seam has coefficient $-\bar\eta$. In the commutator current only the term beginning at $n-2$ survives the subtraction of the zero mode, since the term beginning at $n-1$ has Fourier weight one. Its matrix entry from $0$ to $n-2$ has coefficient $\eta$, as follows by composing the two adjacent hops.

For $\ell=1,2$ the interpolation of §3 gives
$$
N_{n-\ell,0}=\frac{\eta_S}{d_0}[w^\ell]\frac{H(w)}{H(0)},\qquad
N_{0,n-\ell}=\frac{\bar\eta_R}{d_0}[w^{-\ell}]\frac1{H(w)} .
$$
For the first identity expand $A_0=(1-H/H(0))/w$ at zero and use $z_s^{n-\ell}=\eta_S z_s^{-\ell}$. For the other interpolant take $\bar\eta_R$ times $w^{\ell-1}$ minus $H(w)$ times the polynomial part at infinity of $\bar\eta_R w^{\ell-1}/H(w)$. Its values at $z_r$ are $z_r^{-(n-\ell)-1}$, and it decays at infinity with the stated coefficient at $w^{-1}$. The bracketed coefficients in both formulas tend to $2i\alpha$ for $\ell=1$ and $-2\alpha^2$ for $\ell=2$, by the power-sum limits of §3. Since $\overline{\delta_\eta}\eta_S/d_0=-1$ and $\delta_\eta\bar\eta_R/d_0=1$, the limit of $\operatorname{Tr}(X_E N)$ is zero. In $\operatorname{Tr}(X_P N)$ the two length-two terms add, giving $-4\alpha^2$ times the prefactor, which tends to $k/4$. Thus $\operatorname{Tr}((X_E+\varepsilon X_P)N/2)\to m\alpha^2/2$.

At finite $n$, pairing the difference of second-quantised symbols between the two site words gives exactly this trace times their bare overlap. By W52, applying a fixed lattice stress mode to a fixed label gives a linear combination on a fixed finite set of labels with coefficients converging to the corresponding limiting coefficients. We may therefore take limits of the rescaled overlap on every term. This gives $\mathrm W^\varepsilon_m\mathsf G=(m\alpha^2/2)\mathsf G$ on each equal-count pair of distinct bands for the limit bare form $\mathsf G$. The identity for $\mathsf Z$ follows because the limit modes preserve both branch charges, so the multiplier $B_{r'-r}D_{r',r}(\alpha)$ is constant on that sector pair. At $m=0$ the identity is immediate, as it is on bands and charges for which the form vanishes. We obtain
$$
\mathrm W^\varepsilon_m\mathsf Z=\frac{m}{2q^2}\mathsf Z
\qquad(\varepsilon=\pm,\ m\in\mathbb Z).
$$
This is the primary Ward identity at angle zero as a form on finite labels. The actual lattice commutator with $L^{\varepsilon,n}_m-L^{\varepsilon,n}_0$ has the same limit after rescaling, by adjointness and the same finite-label convergence. W52 gives the lowest reference weights $(1/(2q^2),1/(2q^2))$ in the bands $r=\pm1$, and their positive modes annihilate them.

## 5. Doubling

Under the input of [W55](cluster-bank.md) for the doubling isometry $V_n$, its action on each fixed label is $(-i)^{n/4}T_{2n}$ up to an error falling faster than every power of $n^{-1}$. This phase is common across bands and cancels in matrix elements. Since $\|Z_n\|\le1$, we have
$$
n^{1/q^2}\langle T_n\eta,V_n^* Z_{2n} V_n T_n\xi\rangle
\longrightarrow 2^{-1/q^2}\mathsf Z(\eta,\xi).
$$
This is a fixed-label scaling relation for a local microscopic observable compressed along the bank, in the sense of the fixed-label part of [W49](ascending.md). The Ward identity and scaling relation concern forms on the finite-energy core. Constructing a point field or obtaining bounds uniform on growing energy windows requires further estimates.

## References

- [W51](cluster-gap.md) (1), §§2–3 and §5 for the separation and the half-$E_8$ bound. [W52](cluster-spectrum.md) §§1–4 for the label and seam conventions, finite stress actions and weights.
- [W54](cluster-net.md) §4 gives the charge and partition counting used here in elementary form. [W41](dimer-ward.md) Lemma 1 gives the paired-chain seam method. The distinct-twist interpolation above gives the entries for all cluster bands.
- [W55](cluster-bank.md) (1) for the common phase and the doubling limit. [W49](ascending.md) is the paired-chain comparison.

## Diagnostics

The [cluster tests](../tests/test_cluster.py) use the standard plane of the symmetric group on three letters to check the word coefficient, and independent orbital matrices to check the determinant formula and the insertion at both quarter twists. In particular the insertion ratio need not be real. The lower bound in §3 concerns its modulus. These finite checks use no half-$E_8$ crossing data and do not test operator limits.
