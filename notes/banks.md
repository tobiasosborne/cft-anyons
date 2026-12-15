# Can a larger wavelet carry the vacuum?

*Reading note, 14 December 2026*

Refine $N$ cells to $M$ cells by a unitary bank and fill the new cells with a detail. Can the bank carry the vacuum of the negative cup ring at size $N$ to the vacuum at size $M$? Kinematics cannot say no, and free hopping can say yes exactly. For the cup vacuum, locality bites. A bank of bounded spread with an empty detail misses the vacuum by a fixed amount, however it is dressed by pair gates of fixed depth. The example is half-$E_8$ with $Y=1\oplus x$, as in the [overview](overview.html). Status labels live in the [register](../research/README.md) and are not repeated here.

## Any ratio, any positions

For an isometry $S\colonℂ^N\toℂ^M$ and a site $Y=1\oplus B$ with vacancy, set
$$V_S=\sum_{J,J'}\det(S_{J'J})\,\iota_{J'}\iota_J^*,$$
where $\iota_J$ occupies the cells $J$ and leaves the others vacant. Cauchy–Binet gives
$$V_{S'S}=V_{S'}V_S,\qquad V_{S^*}=V_S^*.$$
So every $N\le M$ is allowed, particle number is kept and no crossing is needed, since particles never pass each other ([W10](../research/anyon-bank.md)). If each column of $S$ lies within $r$ of an anchor, [W9](../research/rectangular.md) completes $S$ to a unitary on the chain by Gram–Schmidt on $1-SS^*$. Each coarse slot moves by at most $r$ and the bandwidth is at most $2r$.

Take $N=2$, $M=3$ and columns $s_1=(1,1,0)/\sqrt2$, $s_2=(-1,1,2)/\sqrt6$. All three $2\times2$ minors equal $1/\sqrt3$, so two coarse particles become the uniform superposition over the three fine pairs. The vector $w=(1,-1,1)/\sqrt3$ completes $S$ to an orthogonal matrix. In half-$E_8$ with total charge $x$ the coarse space has dimension 3 and the fine space dimension 9. One particle moves by $S$, two by $(1,1,1)^{\top}/\sqrt3$ tensored with the line $\operatorname{Hom}(x,x\otimes x)$, and six dimensions have no coarse source.

## One crossing is a half-braiding

Interleaving a detail $D$ needs it to cross retained cells. Let $c\colon D\otimes Y\to Y\otimes D$ be one unitary crossing, moved past $n$ cells as $c_n$. Suppose the detail passes an empty cell trivially, and let $b$ be the least power of $Y$ containing every simple. If padding is stable at $b+1$ cells, meaning
$$c_n^*(T\otimes1_D)c_n=1_D\otimes T\qquad(n=b+1),$$
then $c$ is the $Y$-component of a unique unitary half-braiding on $D$, and conversely ([W13](../research/crossing.md)). The mechanism is a frame. Choose isometries $g_k\colon B\to Y^{\otimes b}$ with $\sum_kg_k^*g_k=1$ and put
$$e_B=\sum_k(g_k^*\otimes1)\,c_b\,(1\otimes g_k).$$
Padding makes $e_B$ frame-independent, natural and multiplicative. Padding at $b$ cells is not enough, as $\operatorname{Vec}_{ℤ_k}$ shows. This concerns one crossing only.

Half-$E_8$ admits no braiding, so the crossing comes from the quantum double. The site lifts to the centre in exactly one way, as $1\oplus(2,1)$ ([H10](../research/generator.md)), and exactly one crossing passes. This lifts one site and does not make the double the input, which stays half-$E_8$.

## Every size on one schedule

[W15](../research/all-scales.md) fixes one breadth-first schedule of Legendre scaling slots and detail slots. Maps for every $N\le M$ then compose exactly along it, not only on a doubling tower. A coarse support keeps its descendant leaves and spreads to at most $2M|H|+k$ slots. For $N\ge k$ the details have $k$ vanishing moments and
$$\| f-P_{V_N}f\|\le\| f^{(k)}\|_\infty\,(2k/N)^k/k!.$$
This is kinematics only, and the slots are coefficient sites in leaves rather than a uniform grid. The [interactive plate](wavelets.html) shows the simpler four-tap case.

## Free hopping

[W11](../research/hopping.md) treats a ring around a central puncture. Exterior powers of scalar isometries intertwine hopping with error at most $p$ times the one-body error, and a nested Fourier injection carries low Laplacian modes with energy error $O(n^{-2})$ at fixed $p$. These maps are global and keep the count.

[W12](../research/filled-details.md) appends a filled neutral detail. Free ground vectors transfer exactly if and only if
$$Q(S_N\oplus D)=S_M,$$
and otherwise, with principal angles $\theta_k$ between the two spaces,
$$\operatorname{dist}(Vg,G_M)^2=1-\prod_k\cos^2\theta_k.$$
Operator-norm smallness of the projection difference does not suffice. The Hamiltonian is label-blind and free. The detail needs a neutral word, so half-$E_8$ excludes steps adding one particle. The exact case is the unscaled open chain at $M=2N+1$. No interacting chain is treated.

## The best detail for a fixed unitary

Let $F$ be any unitary of $Y^{\otimes M}$, read as $Y^{\otimes N}\otimes Y^{\otimes K}\to Y^{\otimes M}$, with vacua $\Omega_N$, $\Omega_M$ and a neutral detail $\eta$. Then
$$\Omega_M^*F(\Omega_N\otimes\eta)=v_F^*\eta,$$
where
$$v_F=(\Omega_N^*\otimes1)F^*\Omega_M.$$
Cauchy–Schwarz makes $\eta=v_F/\| v_F\|$ optimal, with squared overlap $s_F=\| v_F\|^2$, the fine vacuum weight on the image of the coarse vacuum projection ([W14](../research/wavelet-vacuum.md)). Summable $\sqrt{1-s_{F_j}}$ gives a norm-convergent tower. Yet some unitary matches any two unit vectors, so only locality of $F$ can decide.

## Pairs and their density

A number-preserving bank fails, since the vacuum's occupied fraction cannot halve on doubling ([A7](../research/annulus-vacuum.md)). So let details create pairs. With $\varepsilon=i\otimes i$ and an occupied neutral pair $\beta\colon1\to Y\otimes Y$, the unitary morphism $R$ with
$$R\varepsilon=\cos\theta\,\varepsilon+e^{i\varphi}\sin\theta\,\beta$$
keeps charge and needs no braiding. Applied to $P$ adjacent detail pairs before a number-preserving bank, it adds $2\,\operatorname{Bin}(P,\sin^2\theta)$ particles whatever the input ([W16](../research/pair-wavelet.md)). Gates after the bank also act on occupied cells, and no layer raises the count on every vector.

The angle must satisfy $\sin^2\theta=(M\nu_M-N\nu_N)/2P$, with $\nu_N$ the vacuum's occupied fraction. The chain fixes it ([W16′](../research/pair-density.md)). The top eigenvalue $a_N$ of the open cup sum obeys $a_N+a_M\le a_{N+M}\le a_N+a_M+d$, so $\nu_N\to\nu_\infty=1-e/2d$ with $e=\lim a_N/N$ and
$$\nu_\infty\in\big[\tfrac12(1-d^{-1}),\,\tfrac12(1-d^{-2})\big].$$
For half-$E_8$ this gives $\theta\in[29.9^\circ,37.7^\circ]$. Matching the mean count is necessary only.

## A surviving local annihilator

Let $V=WJ_0$, where $J_0$ inserts vacancies at the detail cells and $W$ is a product of layers of unitaries on arcs of bounded width. Arcs may cross the seam of the ring. For a detail cell $c$ put $Q=W(1-ii^*)_cW^*$. This is a nonzero projection on an arc of $\ell$ cells with $QV=0$. The vacuum, however, is uniformly faithful ([W17](../research/faithful.md)). On every arc of $k$ strands, for every $q\ge0$,
$$\langle\Omega,q\,\Omega\rangle\ge\kappa_k\operatorname{Tr}q,$$
where
$$\kappa_k=\big(\tfrac23d^{-k-6/5}\big)^{2\cdot8^k}.$$
Hence $\|\varphi-\Omega_M\|^2\ge\kappa_{2\ell}$ for every unit $\varphi$ in the range of $V$, once $2\ell\le M$. A two-layer W10 bank with window radius $r$ has $\ell\le12r-2$, and a W16 pair bank over a bank of bandwidth $R$ has $\ell\le6R$. A norm error $N^{-\beta}$ forces $\ell\ge(\tfrac1{2\log8}-o(1))\log\log N$.

The mechanism is a descent in strands. Cut the ring into mirror halves. The vacuum becomes a positive operator $X$ of Hilbert–Schmidt norm one, and the Hamiltonian becomes
$$LZ=hZ+Zh+d\,(E_L+E_R)Z,$$
where $h$ sums the internal cups and $E_L,E_R$ trace out an end strand. Let a positive contraction $q$ on $k$ strands have $\| qX\|_2=\varepsilon$. Pair the eigenvalue equation with $q\,E_kX\,q$. Positivity discards the $E_R$ term, and the Pimsner–Popa bounds $E_LX\ge d^{-2}X$ and $E_kX\ge d^{-2(k-1)}E_LX$ give
$$\| q\,E_L(X)\,q\|_2^2\le2(1+4k)\,d^{2k-2}\varepsilon.$$
The eigenvalue of order $N$ cancels, because cups beyond the arc lie in the range of $E_k$. So $E_L(q)$, a contraction on $k-1$ strands, nearly annihilates $X$, with $\| E_L(q)X\|_2\le C_k\varepsilon^{1/8}$. After $k$ steps only the scalar $d^{-k}\operatorname{Tr}q$ remains.

A [second proof](../research/seam-derivatives.md) uses the left seam cup at $k$ ordered imaginary times. The derivative of order $j-1$ of its boundary map first reaches strand $j$. Together these maps can trace out all $k$ strands. For $d>1$ this gives a lower bound of $\exp(-C_d k^2\log(k+1))$ times the trace, with a constant independent of the ring. At polynomial accuracy the spread must therefore grow at least as fast as a constant times $\sqrt{\log N/\log(\log N)}$. The [golden chain](tricritical.html#what-about-the-golden-chain) is one example.

When a fixed positive fraction of the $M$ cells are new, the [conditional estimate](../research/seam-conditioning.md) forces this order of spread even for a fixed positive squared overlap. Choose disjoint arcs around many inserted details. Each test is passed by every image vector. In the vacuum, even conditional on passing earlier tests, the next one has a quantitative chance to fail. At bounded spread the vacuum weight of the entire image is at most $M^{-1+o(1)}$.

## Around the seam

[W18](../research/periodic-bank.md) asks for one embedding of coarse observables into fine ones on a ring with a central puncture, for any cyclic choice of retained cells and details and wherever the ring is cut. Gather the details to the right with the half-braiding of the central lift $D$ of $Y$ and bend $E=D^{\otimes K}$ into the source. A fine sector $z$ then acts as a coarse puncture $z\otimes\bar E$, which splits into the coarse sectors $w$ with $z\subset w\otimes E$. The embedding $\iota$ is a unital injective $*$-homomorphism on natural families, the algebra of all punctures at once. It does not map one sector into one sector and it does not keep the sector label. No braiding of the input category is used.

Moving a retained cell across the cut changes nothing. Moving a detail across it changes the identification of vectors by a unitary automorphism $\chi$ of $z\otimes\bar E$ in the centre, and natural families commute with $\chi$. So the algebra of all punctures is kept, local observables do not depend on the cut, and a coarse arc, through the seam if need be, lands in the fine arc of its retained cells and the details between them. Vectors do depend on the cut. After a full turn $\chi$ acts on channel $w$ of a simple $z$ as the scalar $\omega_w/\omega_z$ in the convention of [A1](../research/annulus-lattice.md), and the opposite convention inverts it. A cyclic circuit of arc unitaries, seam included, keeps all of this, with the arc enlarged by $g-1$ cells per layer and side. Rotations are not carried to rotations, and periodic words give only conjugation covariance.

This is kinematics, with no Hamiltonian, vacuum or limit. It does not reopen W17. An empty detail pushed through a bounded circuit is again of the form $V=WJ_0$ above, so for the negative cup vacuum in the sector $z=1$ the image stays at a distance at least $\kappa_{2\ell}$ from $\Omega_M$ under the hypotheses of W17.

## What is not claimed

The theorem concerns a local annihilator of the image. A bank on the line, a periodic bank or a circuit through the seam is covered whenever its annihilator lies on one arc of the allowed length. A detail prepared from empty cells by such a circuit is covered too. The estimate leaves open the sufficient spread, arbitrary entangled details of full rank, nonlocal detail columns, weak convergence on fixed observables, other representations, heat collars and charge sectors other than the unit. The vacua are those of the periodic ring and the seam terms are essential. Open-chain vacua and continuum dynamics require separate arguments.

*Diagnostics.* For the spin-$\tfrac12$ ring the least eigenvalue of the vacuum density on two strands was $0.0943$, $0.0979$, $0.0995$ at $N=3,4,5$, far above $\kappa_2\approx10^{-146}$, probably an artefact of the eighth roots. For half-$E_8$ open-chain numbers suggest $\nu_\infty\approx0.306$, an extrapolation.

*Open.* A bank of bounded spread with defect tending to zero through an entangled detail, a realistic constant and the sectors $z\ne1$.
