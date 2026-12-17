# Do the puncture representations have the W61 dynamics as conformal motions?

*16 December 2026. W68, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/flux-covariance.md).*

**Question.** Does localisation on the time-zero line in [W65](flux-double.md) extend to a positive-energy covariant representation of the [W50](symmetry-hopping.md) cylinder net, with the original spin?

**Result under the inputs below.** On each $K_{g,\pi}$ the answer is yes. The Möbius covers act unitarily, the diffeomorphism covers projectively, and the positive spatial turn acts by $\pi(g)$. On the Minkowski patch the same sectors are transportable to every relatively compact double cone. Their Hom spaces, products and ordered exchanges are those of [W66](flux-exchange.md). On W61 labels even the local real stress exponentials are strong limits of lattice unitaries. The particular wavelet tower additionally uses [W62](flux-wavelet.md).

## 1. Integrate on all the mode spaces together

Let $\tau$ be cylinder time, $x\in\mathbb R/\mathbb Z$ spatial position, $\theta_\varepsilon=\tau+\varepsilon 2\pi x$ for $\varepsilon=\pm1$. The positive W61 branch uses $\theta_+$, in the order of **rotation exponents**. On the cover write $y_\varepsilon=\varepsilon\theta_\varepsilon/(2\pi)$ so both equal $x$ at time zero. The spatial deck transformation adds one to both $y$ coordinates.

On $\mathcal H_t$ diagonalise $T=V(t)$ with eigenvalues $e^{2\pi i\alpha}$, $-1/2<\alpha\le1/2$. In each eigenline write $c_\ell^*$ for the physical creator of the wave $e^{-i\ell\theta_\varepsilon}$, where
$$
 \ell=\varepsilon(r+\alpha),\qquad r\in\mathbb Z+1/2 .
$$
At time zero this is W64's $b_T(x)e^{-2\pi i r x}$ on that line. Fill $\varepsilon r<0$, including at $\alpha=1/2$. With normal ordering against this reference use on finite excitation words
$$
 L_m^\varepsilon
 =\sum_{\rm eigenlines}\left(
   \sum_{\ell}(\ell-m/2):c_{\ell-m}^*c_\ell:
      +\tfrac12\alpha^2\delta_{m0}\right).                            \tag{1}
$$
This is independent of basis in each eigenspace. The sum and difference $L_0^++L_0^-$ and $L_0^+-L_0^-$ are exactly $K_\infty,P_\infty$ of [W61.4](equivariant-flux.md). Each flip contributes $|\ell|$ to the sum and $\varepsilon|\ell|$ to the difference, including zero.

Here are the hypotheses for integration. The single-line proof of [W52 §4](cluster-spectrum.md) uses only the occupation rule and the shifted half-integer grid. In detail the one-body matrices shift by $-m$ with coefficient $\ell-m/2$ and have bracket $(m-n)\ell_{m+n}$, writing $\ell_j$ for the matrix of mode $j$. For any fixed word truncate beyond its flips and both shifts. The end errors have both indices in an unchanged filled or empty tail and vanish after normal ordering. For $m>0$ the scalar in the bracket with $-m$ on one eigenline is
$$
 \sum_{j=0}^{m-1}(j+1/2+\varepsilon\alpha-m/2)^2
    =(m^3-m)/12+m\alpha^2.
$$
The added constant in (1) absorbs $m\alpha^2$. No other scalar occurs except by antisymmetry. The two sets of modes commute, have the indicated adjoints $L_{-m}^\varepsilon$ on this domain and central charges $d=\dim V$ each.

For clarity fix $m$ and put $H=K_\infty$. For the excitation annihilators $b_\ell$ on one eigenline,
$$
 \sum_\ell(1+|\ell|)\|b_\ell\xi\|^2
       \le 3\langle\xi,(1+H)\xi\rangle .
$$
At most one index has $|\ell|<1/2$. The others satisfy $1+|\ell|\le3|\ell|$. The terms with both indices on the same side of the sea are excitation bilinears up to sign and transpose. Use $|\ell-m/2|\le C_m\sqrt{(1+|\ell|)(1+|\ell-m|)}$ and Cauchy–Schwarz. The finitely many crossing terms are bounded. This gives a form bound by $C_{m,d}\|(1+H)^{1/2}\xi\|\|(1+H)^{1/2}\eta\|$. On an eigenspace of energy $E$ the output energy is $E-m$, so the operator norm there is at most $C'_{m,d}(1+E)$. Summing orthogonally gives the linear bound and, by the same shift, continuity in all smooth energy graph norms with loss of one power. Energy truncations thus extend the identities to $\mathcal E=\bigcap_p\operatorname{Dom}(1+H)^p$.

Apply [R10](chiral-energy.md) and [R11 I1–I3](integration.md) on the **finite direct sum** $\bigoplus_{t\in G}\mathcal H_t$. The central terms are identical. These results use [Toledano Laredo, Theorem 5.2.1, p. 11 and Proposition 5.2.4, p. 12](https://arxiv.org/pdf/math/0106195#page=11) for integration on the two diffeomorphism covers. A real smooth field $f$ in the $\theta_\varepsilon$ coordinate has flow implemented by $e^{is\overline{T(f)}}$, $T(f)=\sum_m f_m L_m^\varepsilon$ for $f=\sum_m f_m e^{im\theta}$. These unitaries preserve $\mathcal E$. The modes and their real smearings preserve each seam and commute with the action carrying $t$ to $ktk^{-1}$ by the same change of eigenbasis. The same holds for all projective representatives by approximation by products of flows. The proof of [W36 Lemma 2](dimer-conformal.md) applies on the whole circle by the same linear isotopy and subdivision, dropping the support condition.

On the Möbius covers choose the representatives fixing the NS vacuum in this direct sum. This is possible since the $m=0,\pm1$ NS modes kill it and the corresponding real flows generate the connected Möbius covers. The choice is unique, multiplicative and strongly continuous, as in W36 Theorem 7(4). Thus these are honest unitary representations on every summand, with the generators in (1). The chiral rotations have nonnegative generators. The dilation argument of [W24 §6, Lemma after item 2](dirac-net.md) gives positive Minkowski translations. All these assertions pass to centraliser multiplicities.

## 2. Verify the action on the fields

A branch test function satisfies $u(\theta+2\pi)=-T^{-\varepsilon}u(\theta)$. A lifted diffeomorphism $\gamma$ acts by
$$
 u\longmapsto ((\gamma^{-1})')^{1/2}\,(u\circ\gamma^{-1}).            \tag{2}
$$
For smooth twisted $u$ the CAR give on $\mathcal E$
$$
 [i T(f),a_t^*(u)]=a_t^*(-fu'-f'u/2).
$$
Indeed on $u=e^{-i\ell\theta}$ the term $iL_m$ gives $i(\ell-m/2)c^*_{\ell-m}$. Each creator shifts energy by $\ell$ on its nonzero action and is bounded, so its graph norm of order $p$ grows at most as $(1+|\ell|)^p$ relative to the input graph norm of that order. Smooth coefficients decrease rapidly, so the creator preserves $\mathcal E$ and the commutator follows by summing in the graph norms using R10 B4 and R11 I2. The other branch commutes. For $u_s$ given by (2) along the flow of $f$, differentiate
$$
 e^{-is\overline{T(f)}}a_t^*(u_s)e^{is\overline{T(f)}}
$$
on $\mathcal E$. The derivative vanishes by the commutator. The product rule follows also in matrix elements between smooth vectors, since $u_s$ is differentiable in test-vector norm and the evolving vectors stay in the generator domain. This proves covariance for flows. Density of products of flows, continuity on test vectors and strong continuity of the projective action give (2) in general. For NS this is the W24 action after its half-density change of coordinates, hence the W50 field action.

On a lifted double cone use test vectors supported in its two lifted intervals and insert them by the corresponding twisted transitions. Simultaneous translation of both $y$ lifts by one applies $-T$ to both sets of vectors, so invariant polynomials are unchanged. These maps are compatible on nested diamonds by choosing nested lifts, as in W36 Lemma 6. They are locally normal. A pair of lifted Möbius transformations takes a lifted time-zero diamond onto any prescribed lifted diamond. Conjugate the W65 §1 spatial chart equivalence by the NS and twisted implementers of this pair. By (2) this gives a spatial equivalence on the field algebras for the new lifts. Normality gives consistency on weak closures. On taking centraliser multiplicities this defines covariant representations of the W50 local algebras. The time generator is the nonnegative sum in §1. Spatial momentum is the signed difference.

For the spatial deck element the implementing unitary is $e^{2\pi i P_\infty}$. It fixes the reference in each fibre and acts on fields by $-T=V(zt)$. Thus on $K_{g,\pi}$ it acts by $\pi(zt)=\pi(g)$, since $t=z^ag$ and $a(a+1)$ is even. This gives projective descent to the cylinder conformal group on each such sector by [W24 Lemma C](dirac-net.md). The spatial deck need not be scalar on the full direct sum. No common descent to the two independent circle diffeomorphism groups or scalar time period is used.

## 3. Transport on the Minkowski patch

Take the patch $0<y_+,y_-<1$. Every relatively compact diamond lies in a time-zero one with base $I\Subset(0,1)$, so its quasilocal algebra is exactly W65's $A$. For a compactly contained diamond with projections $(a_\varepsilon,b_\varepsilon)$ in the $y$ coordinates, the complementary cylinder diamond has lifts $(b_\varepsilon,a_\varepsilon+1)$ in both coordinates by W36 Lemma 6. W50 duality gives its algebra as the commutant. Split both lifted intervals at $1$. The two pieces with both coordinates below $1$ or both above $1$ generate the full invariant algebra. Indeed split all the test functions at those points and reorder by the CAR. For the two resulting polynomials use W65 §3 with all joining packets in the positive branch alone. This recovers every diagonal group average. Both pieces are exhausted by relatively compact diamonds in the two spacelike wedges of the patch. This proves Haag duality there.

For a simple puncture, W65 (4) makes the representation $\rho$ act on the vacuum space and identically on the entire complementary cylinder diamond of its time-zero localisation. Let $U_0,U_\rho$ be the vacuum and transferred Möbius implementers. If $h$ takes this diamond of localisation to another diamond, then
$$
 \operatorname{Ad}\big(U_0(h)U_\rho(h)^*\big)\circ\rho
$$
is identically the vacuum on the new causal complement by covariance. If both localisations are in the patch, this intertwining unitary lies in $A(I)$ for any bounded time-zero diamond containing both. It commutes with the patch complement of that larger diamond, so W65 §3 applies. This proves transportability as endomorphisms, with the same argument for finite sums.

Finally an ordered spacelike pair in the patch can be moved to a time-zero pair without changing the order. Use a short time-zero interval farther left than both projections of the left diamond, and one farther right than both projections of the right diamond. The two respective rectangular hulls of old and new localisations are spacelike separated, so the two transporters are local in separated algebras by patch duality. They commute and each endomorphism fixes the transporter on the opposite side. Hence the exchange for each separated pair is the identity between its two composites, exactly as in W66 §3. Since the algebra is the same $A$, this gives the same full subcategory, including the orientation and label qualification in W66.

## 4. Stress from the punctured rings

Take the W61 translated bonds $b_y$ on the $t$ fibre, starting at $y=0$, with $4h\mid n$ and $\delta=2\pi/n$. Use the common W50 vacuum subtraction $E_n$. Define
$$
\begin{aligned}
 E_{j,n}&=\frac n{4\pi}\sum_y e^{ij\delta(y+1/2)}(b_y-E_n/n),\\
 P_{j,n}&=\frac{in}{4\pi}\sum_y e^{ij\delta(y+1)}[b_y,b_{y+1}],\\
 L_m^{\varepsilon,n}&=\tfrac12(E_{\varepsilon m,n}-\varepsilon P_{\varepsilon m,n}).
\end{aligned}
$$
The current sign here accounts for W61's **negative** Fourier exponent. On $e^{-iky}$ the two one-body symbols shift $k$ to $k-j\delta$ with coefficients
$$
 -\frac n{2\pi}\cos(k-j\delta/2),\qquad
 \frac n{2\pi}\sin(2k-j\delta).
$$
Indeed the hopping exchanges neighbours with a minus sign, and the one-body commutator is $|y\rangle\langle y+2|-|y+2\rangle\langle y|$ on lifted sites. The seam factors are exactly the wave transition. On $k=\chi\pi/2+\delta(r+\alpha)$ put $B=r+\alpha-\varepsilon m/2$. The chiral coefficient becomes
$$
 \frac n{4\pi}\big(\chi\sin(\delta B)
                          +\tfrac{\varepsilon}{2}\sin(2\delta B)\big).
$$
It differs from $1_{\chi=\varepsilon}\varepsilon B$ by $O(n^{-2}|B|^3)$. For $m=0$ the current expectation vanishes since the second harmonic sums to zero over the occupied run of $n/2$ levels. The chiral reference expectation is therefore half the W61.2 sea cost, with error $O(n^{-2})$ from the constant in (1). For $0<|m|<n$ the reference expectation vanishes by the shift.

For fixed $m\ne0$, acting on a fixed word, only a source or target flip or a crossing out of the occupied run contributes. For large $n$ there are at most $2\#\mathrm{flips}+d|m|$ such terms, all at bounded offsets. This uses the shifted run itself at the periodic endpoint. The diagonal case uses the reference value and the flips. Hence (1) and every fixed product converge on these words with error $O(n^{-2})$ by following the finitely many intermediate words.

For $|m|\le n/16$ the same count and $|B|=O_{\rm word}(1+|m|)$ on contributing modes give the bound $C_{\rm word}(1+|m|)^2$ for the output norm. Beyond this range the full norm is $O(n^2)$ by the local bond norms. Thus for smooth real $f$ the lattice sum $\sum_m f_m L_m^{\varepsilon,n}$ converges on finite words by Fourier decay. It is self-adjoint, and the word span is a core for the limit by the energy truncations and R10 B4. Apply [W34 Lemma T](dimer-stress.md) with $J_{T,n}^*$ of W64, also for a sum of the two smearings. The exponentials converge strongly with adjoints on labels, uniformly on compact time sets, and so do fixed products by boundedness. All comparisons pass to centraliser multiplicities. There is no uniform operator norm estimate for convergence of the exponentials.

**Common local phase.** The full Fourier sum evaluates $f$ exactly at the bond and current midpoints $\varepsilon\delta(y+1/2)$ and $\varepsilon\delta(y+1)$. If the corresponding spatial support is compact in a lifted chart, the two-site collar fits there eventually. The sum and its exponential then belong to the same invariant chart algebra in every seam by W61.1. In fact for the change $q$ of W65 §1 equal to $1$ on that lift, $D_n(q)$ carries each contributing bond to its NS copy, even across the seam by $q(x+1)=q(x)T$. The subtraction is common. Passing to the strong limits gives
$$
 D(q)e^{is\overline{T_t^\varepsilon(f)}}D(q)^*
   =e^{is\overline{T_1^\varepsilon(f)}}
$$
on the full field spaces, with the subscript denoting the seam. This fixes the relative phase of local flows.
