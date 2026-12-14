# Doubling the ring moves the vacuum

*14 December 2026. [Independent review](reviews/annulus-vacuum.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** To realise the vacuum as a norm limit of the bare ground vectors, one needs isometries $V_N\colon K_N\to K_{2N}$ that carry the ground vector at one size close to the ground vector at twice the size. The Haar and finite-bank refinements adjoin empty details and then keep the number of occupied cells. Can such a map carry the vacuum of the negative uniform chain to the vacuum?

**Answer in brief.** No (A7). Doubling the ring while keeping the occupied count halves the occupied fraction. The fine vacuum cannot halve it. Adjacent vacancy projections meet at an angle fixed by $d$, so the vacuum keeps an occupied fraction of at least $(1-1/d)/2$ at every size. The dimer state caps it at $(1-1/d^2)/2$. The resulting gap $g=(1-1/d)^2/4$ does not depend on $N$, and a positive contraction that separates two unit vectors by $g$ keeps their overlap away from one.

## 1. Setting

Take either reviewed vacuum circle. In [G3](vacuum-circle.md) put $K_N=\mathrm{Hom}(1,Y^{\otimes N})$ with $N\ge2$. In [G5](alternating.md) let $K_N=\mathcal H_N$ be the periodic path space with $N\ge3$. In both $Y=u\bar u$ and $d=d_u>1$. Strands are indexed by $\mathbb Z/2N$, $L_N=\sum_iU_i$ includes the seam and the Hamiltonian is $-L_N$. Let $\rho_N$ be the top eigenvalue of $L_N$ and $\Omega_N$ a unit eigenvector. It is unique up to phase by G3 item 3, or by [G4](graph-circle.md) item 2 for G5.

Put $p_i=U_i/d$, a projection. For odd $i=2j-1$ it is the vacancy of cell $j$ (G5 item 4). The occupied count and fraction are
$$n_N=\sum_{j=1}^N(1-p_{2j-1}),\qquad \nu_N=n_N/N .$$
The $p_{2j-1}$ commute, so $0\le\nu_N\le1$. For non-simple $u$, *occupied* means orthogonal to the chosen cup.

## 2. Result

**A7.** Let $d>1$, $N$ as above and $g=(1-1/d)^2/4$.

1. *Occupied fraction.* $\langle\Omega_N,\nu_N\Omega_N\rangle=1-\rho_N/(2Nd)$ and
$$\tfrac12\big(1-d^{-1}\big)\le\langle\Omega_N,\nu_N\Omega_N\rangle\le\tfrac12\big(1-d^{-2}\big).$$
2. *Overlap.* Let $M\ge2N$ and let $V\colon K_N\to K_M$ be an isometry with $\langle V\Omega_N,n_MV\Omega_N\rangle\le\langle\Omega_N,n_N\Omega_N\rangle+e$ for some $e\ge0$. Then
$$|\langle\Omega_M,V\Omega_N\rangle|^2\le1-\big(g-e/M\big)_+^2 .$$
If $V^*n_MV=n_N$ the bound is $1-g^2$.
3. *Direct limit.* Let $N_{k+1}\ge2N_k$ and let $V_k\colon K_{N_k}\to K_{N_{k+1}}$ be isometries with $V_k^*nV_k=n$. In the Hilbert direct limit the images $\xi_k$ of the $\Omega_{N_k}$ obey $\|\xi_l-c\,\xi_k\|^2\ge2-2\sqrt{1-g^2}$ for all $l>k$ and $|c|=1$. So no subsequence converges in norm, whatever the phases.
4. *Heat collars.* Let $D_N$, $D_M$ be self-adjoint with $D_N\Omega_N=0=D_M\Omega_M$, let $V$ be as in item 2 with $e=0$ and $X=e^{-bD_M}Ve^{-tD_N}$ for real $b,t$. Then $\|X\Omega_N-\Omega_M\|\ge1-\sqrt{1-g^2}$.

## 3. Proof

**Step 1 (equal bonds).** By G3 item 3, or G4 item 4 for G5, every bond expectation is a Perron pairing in the matching chain. The one-step rotation of matchings commutes with its transfer matrix and so fixes its Perron vectors. Hence $\langle\Omega_N,U_i\Omega_N\rangle=\rho_N/2N$ for every $i$, and $\langle p_i\rangle=\pi_N$ with $\pi_N=\rho_N/(2Nd)$. The identity in item 1 follows.

**Step 2 (lower bound).** For projections $p,q$ let $T=(p\ q)$ map $\mathcal H\oplus\mathcal H$ to $\mathcal H$. Then $TT^*=p+q$ and $T^*T$ has diagonal $p,q$ and off-diagonal $pq,qp$, so $\|p+q\|\le1+\|pq\|$. The relation $U_iU_{i+1}U_i=U_i$ gives $p_ip_{i+1}p_i=d^{-2}p_i$ and $\|p_ip_{i+1}\|^2=\|p_ip_{i+1}p_i\|=d^{-2}$. It holds at the seam by G5 item 3, and for G3 by conjugating with the rotation by one cell, which preserves the shading. Three consecutive strands need $2N\ge4$. Summing $\langle p_i+p_{i+1}\rangle\le1+d^{-1}$ over $i\in\mathbb Z/2N$ gives $\pi_N\le(1+d^{-1})/2$.

**Step 3 (upper bound).** Take the dimer vector $v_0$ of adjacent cups. Then $U_{2j-1}v_0=dv_0$ and $U_{2j}v_0=v_{P'}$, where $P_0\cup P'$ has $N-1$ loops for $N\ge2$. Inner products of disk vectors are $d^{\#\text{loops}}$ in G3, and the same times $\sum_bd_b^2$ in G5 Step 7. So $\langle p_{2j-1}\rangle_{v_0}=1$ and $\langle p_{2j}\rangle_{v_0}=d^{-2}$. Hence $\rho_N\ge N(d+d^{-1})$ and $\pi_N\ge(1+d^{-2})/2$.

**Step 4 (overlap).** For unit $\varphi,\psi$ the operator $\varphi\varphi^*-\psi\psi^*$ has trace zero and rank at most two. Its eigenvalues are $\pm\lambda$ with $2\lambda^2=2-2|\langle\varphi,\psi\rangle|^2$. So $\langle\varphi,A\varphi\rangle-\langle\psi,A\psi\rangle\le\lambda$ whenever $0\le A\le1$. Take $A=\nu_M$, $\varphi=\Omega_M$ and $\psi=V\Omega_N$. Item 1 at size $M$ gives $\langle\nu_M\rangle_\varphi\ge(1-d^{-1})/2$. The hypothesis and item 1 at size $N$ give
$$\langle\nu_M\rangle_\psi\le\frac{N(1-d^{-2})/2+e}{M}\le\frac{1-d^{-2}}4+\frac eM .$$
Since $2(1-d^{-1})-(1-d^{-2})=(1-d^{-1})^2$, the difference is at least $g-e/M$.

**Step 5 (limit and collars).** Composites $W$ of the $V_k$ obey $W^*nW=n$, and $N_l\ge2N_k$. The maps into the direct limit are isometric, so $\|\xi_l-c\xi_k\|^2=2-2\,\mathrm{Re}\,c\langle\Omega_{N_l},W\Omega_{N_k}\rangle$ and item 2 applies. For the collars, $e^{-bD_M}$ is self-adjoint and fixes $\Omega_M$, and $e^{-tD_N}$ fixes $\Omega_N$. So $\langle\Omega_M,X\Omega_N\rangle=\langle\Omega_M,V\Omega_N\rangle$, and $\|X\Omega_N-\Omega_M\|\ge|1-\langle\Omega_M,X\Omega_N\rangle|$. $\square$

## 4. Scope

- *Local form.* Step 4 is an average over fine cells, so some fine cell $j$ has occupation discrepancy at least $g-e/M$. If $V$ intertwines the one-cell rotation of $K_N$ with the two-cell rotation of $K_{2N}$, then $\psi$ is invariant under two-cell shifts and one of two fixed adjacent cells works. This cell shrinks against every fixed coarse scale. So A7 says nothing about pulled-back states on fixed coarse observables.
- *Refinements covered.* The Haar and finite-bank steps of [W1](wavelets.md), [W3](four-tap.md), [W7](lift.md), [K6](fock.md) and [K11](generator.md) adjoin the empty detail and then apply gates and braids that commute with occupancy. A periodic version of such a step would satisfy $V^*nV=n$, and items 2 to 4 would apply. These steps are built on the line and on trees only, and no periodic version is constructed here.
- *Not covered.* The trivial-charge detail is larger than the empty detail (W1). A number-changing intertwiner can create a neutral occupied pair. Overlap tending to one then needs $e\ge gM-o(M)$, so at least $gM$ extra occupied fine cells in expectation. Also untouched are other GNS representations, convergence of pulled-back states as in [OAR](oar.md), and normalised collars $X\Omega_N/\|X\Omega_N\|$, which tend to the vacuum line at fixed $M$ as $b$ grows when $D_M\ge0$ has kernel $\mathbb C\Omega_M$ and the overlap is nonzero.
- Only the negative chain is treated.

## 5. Half-$E_8$

Take $u$ the odd generator of $E_8$, so $Y=1\oplus x$ and $d=2\cos(\pi/30)\approx1.98904$. Item 1 gives $0.2486\le\langle\nu_N\rangle\le0.3736$ and $g\approx0.0618$. So $|\langle\Omega_{2N},V\Omega_N\rangle|^2\le0.9962$ at the sizes in §1 and every count-preserving $V$. A cure needs about $0.124$ extra occupied fine cells per coarse cell.

## Checks

The [exact tests](../tests/test_annulus.py) verify the two-projection inequality, its equality case, the dimer expectations and the arithmetic of the density mismatch. The obstruction does not rely on a numerical extrapolation.

## Open

- A sharp asymptotic gap. If $\langle\nu_N\rangle$ converges to $\nu_\infty$, the discrepancy tends to $\nu_\infty/2$.
- Whether number-changing refinements with a neutral-pair density can achieve overlap tending to one with local maps.

## References

- [G3](vacuum-circle.md) items 1 and 3, [G4](graph-circle.md) items 2 and 4, [G5](alternating.md) items 3 and 4 and Step 7.
- [W1](wavelets.md) for empty and trivial-charge details, [K6](fock.md) for count preservation.
- The two-projection norm bound and the trace-distance bound for pure states are standard. No source was consulted.
