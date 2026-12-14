# One cell as two edges

*14 December 2026. [Independent review and scope](reviews/two-edges.md).*

**Question.** The minimal generating site $Y=1\oplus x$ of half-$E_8$ ([generator.md](generator.md) H10) is $u\otimes u$ for the odd fundamental object $u$ of the full $E_8$ category. Does this splitting of each cell into two edges single out a nearest-neighbour density among the 12 couplings of [densities.md](densities.md) H11? Can the boundary term be read off from $Y$ with a canonical algebra structure?

**Answer in brief.** Yes, conditionally on the extension. Resolving each cell into two $u$ steps identifies the cyclic path space of $N$ cells unitarily with the even-based cyclic paths of $2N$ steps on the $E_8$ graph. The operators $U=d\,p_1$ on adjacent $u$ factors satisfy the Temperley–Lieb relations with loop value $d=2\cos(\pi/30)$, the seam included. Inside a cell $U$ is $d$ times the vacancy projection. Across a boundary it is a genuine two-cell morphism of rank $(1,1,0)$. Averaging the internal terms gives a density whose sum is the uniform Temperley–Lieb chain (H12). The boundary projection is $m^*m/d$ for the canonical algebra $u\otimes\bar u$, and its blocks are explicit up to gauge (H13).

## 1. Setting and what is inherited

Let $\mathcal B_A$ be the unitary $E_8$ fusion category and $\mathcal C$ its even part, half-$E_8$, both as in [half-e8.md](half-e8.md) §1. Put $u=F_A(V_1)$, a self-dual odd simple with $d_u=d=[2]=2\cos(\pi/30)$. Tensoring with $u$ is the adjacency of the $E_8$ graph, and $u\otimes u\cong1\oplus x$ (H1). So $Y=u\otimes u$ is the site of H10, and its vacancy is the unit summand. Since $\mathcal C$ is a full subcategory, $\mathrm{End}_{\mathcal C}(Y^{\otimes k})=\mathrm{End}_{\mathcal B_A}(Y^{\otimes k})$.

The cyclic path space $\mathcal H_N$ and the unital $*$-homomorphisms $T\mapsto T_q$ for blocks on arcs of cells are those of [virasoro.md §5](virasoro.md), as used in [densities.md](densities.md) §1. Fix a cap $\eta^*\colon u\otimes u\to1$ with $\eta^*\eta=d$. Write $p_1=\eta\eta^*/d$ and $U=d\,p_1=\eta\eta^*$. The category is not strict. By Mac Lane coherence we compute in a strictification, and every statement below is invariant under the associators.

## 2. Results

**H12 (two edges).**

1. *Paths.* For simple even $a,c$ the map $\bigoplus_b\mathrm{Hom}(b,a\otimes u)\otimes\mathrm{Hom}(c,b\otimes u)\to\mathrm{Hom}(c,a\otimes Y)$, $f\otimes g\mapsto(f\otimes1_u)g$, is unitary. Each summand is $\mathbb C$ or $0$. Hence $\mathcal H_N$ is unitarily the span of closed walks of length $2N$ on the $E_8$ graph with even vertices at even times.
2. *Temperley–Lieb.* Let $U_k$ act on the $u$ factors $k,k+1$ of $Y^{\otimes N}\cong u^{\otimes2N}$, for $k\in\mathbb Z/2N$. Then $U_k^*=U_k$, $U_k^2=dU_k$, $U_kU_{k\pm1}U_k=U_k$ and $U_kU_l=U_lU_k$ for non-adjacent $k,l$, on all of $\mathcal H_N$ for $N\ge3$.
3. *Cells.* $U_{2j-1}=d\,v_j$, where $v_j$ is the vacancy projection of cell $j$, an identity in $\mathrm{End}_{\mathcal C}(Y)$. The operator $U_{2j}$ is the middle cap-cup $1_u\otimes\eta\eta^*\otimes1_u$, a morphism of $\mathrm{End}_{\mathcal C}(Y^{\otimes2})\cong M_2\oplus M_3\oplus\mathbb C$ of ranks $(1,1,0)$ in the channels $1,x,y$. It is not a product of one-cell morphisms.
4. *Density.* For real $\alpha$ put $h=\alpha\big(U_{\rm mid}+\tfrac d2(v\otimes1+1\otimes v)\big)\in\mathrm{End}_{\mathcal C}(Y^{\otimes2})$. Then $\sum_{j\in\mathbb Z/N}h_j=\alpha\sum_{k\in\mathbb Z/2N}U_k$.

*Proof.* (1) For $f,f'$ into simples $b,b'$ we have $f^*f'=\delta_{bb'}\langle f,f'\rangle1_b$ by Schur. So $\big((f\otimes1)g\big)^*(f'\otimes1)g'=\delta_{bb'}\langle f,f'\rangle\,g^*g'$, and the map is isometric. Both sides have dimension $\sum_bN_{au}^bN_{bu}^c$, so it is onto. Multiplicities are $0$ or $1$ because the graph is simple.

(2) Rigidity makes $\mathrm{Hom}(1,u\otimes u)$ one-dimensional, so $(1_u\otimes\eta^*)(\eta\otimes1_u)=\kappa1_u$ for a scalar $\kappa$. Its adjoint is $(\eta^*\otimes1_u)(1_u\otimes\eta)=\bar\kappa1_u$. Then
$$U_1U_2U_1=(\eta\otimes1)\,\bar\kappa\kappa\,(\eta^*\otimes1)=|\kappa|^2U_1 .$$
Rescaling $\eta$ by a phase leaves $\kappa$ unchanged, and $\kappa=\nu_u$ is the Frobenius–Schur indicator, so $|\kappa|^2=1$. The sign $\nu_u$ enters twice and cancels, whatever its value. The mirror relation is the same computation. $U^2=(\eta^*\eta)U=dU$ is immediate, and non-adjacent $U_k$ act on disjoint factors. Each relation involves at most three adjacent $u$ factors, hence at most three adjacent cells, so it is the image under some $T\mapsto T_q$ of an identity in $\mathrm{End}_{\mathcal C}(Y^{\otimes k})$ with $k\le3$. These maps are $*$-homomorphisms for every arc, including those through the seam. This is where $N\ge3$ is used.

(3) The vacancy is the image of $\eta$, so $v=\eta\eta^*/d$. The range of $1_u\otimes p_1\otimes1_u$ is $u\otimes1\otimes u\cong Y=1\oplus x$. It therefore has rank one in the channels $1$ and $x$ and zero in $y$. Products of one-cell morphisms span a commutative algebra containing $v\otimes1$. Put $P=U_{\rm mid}/d$. If $P$ commuted with $v\otimes1$, item 2 would give $P=d^2(v\otimes1)P$, and multiplying by $v\otimes1$ would give $P=0$.

(4) The terms $U_{2j}$ appear once. Each $U_{2j+1}=d\,v_{j+1}$ appears with weight $\tfrac12$ in $h_j$ and in $h_{j+1}$. $\square$

In the walk basis of item 1, $U_k$ is the operator of Pasquier with entries $\delta_{w,w'}\sqrt{d_cd_{c'}}/d_w$, where $c,c'$ are the vertices at time $k$ and $w=w'$ the common vertices at times $k\pm1$. This is an equality of operators on $\mathcal H_N$ after the identification of item 1. The equalities $U_{2j-1}=d\,v_j$ and $U_{2j}=1\otimes\eta\eta^*\otimes1$ hold in $\mathcal C$. The single step translation of the walk space exchanges even-based and odd-based walks, so it is not an operator on $\mathcal H_N$. Only translation by one cell survives.

**H13 (the boundary projection).** Let $m=1_u\otimes\eta^*\otimes1_u\colon Y\otimes Y\to Y$.

1. $(Y,m,\nu_u\eta)$ is a Q-system with $mm^*=d\,1_Y$, and $U_{\rm mid}=m^*m$. So the boundary projection is $m^*m/d$.
2. Up to a diagonal unitary in each block, in the cell bases $(00,\ xx)$ of the channel $1$ and $(x0,\ 0x,\ xx)$ of the channel $x$,
$$\frac{m^*m}d\Big|_1=\frac1{d^2}\begin{pmatrix}1&\sqrt{d^2-1}\\\sqrt{d^2-1}&d^2-1\end{pmatrix},\qquad \frac{m^*m}d\Big|_x=\frac1{d^2}\begin{pmatrix}1&1&s\\1&1&s\\s&s&s^2\end{pmatrix},$$
with $s=\sqrt{d^2-2}$ and zero in the channel $y$. Here $d^2=d_Y=1+[3]$.
3. Two Q-system structures on $Y$ that are isomorphic as algebras give boundary projections conjugate by a site gauge $\phi\otimes\phi$ with $\phi$ unitary in $\mathrm{End}(Y)$.

*Proof.* (1) $m(m\otimes1)$ and $m(1\otimes m)$ both cap the two inner pairs. The unit law is the zigzag, which returns $\nu_u$, so the unit is $\nu_u\eta$. Next $mm^*=(\eta^*\eta)1_Y=d1_Y$, and $m^*m=1\otimes\eta\eta^*\otimes1$.

(2) By H12.3 the projection $P=m^*m/d$ is $rr^*$ on each nonzero block, with $r$ a unit vector. Item 2 of H12 gives $PU_{\rm left}P=P$, so $P(v\otimes1)P=P/d^2$. Hence $\langle r,(v\otimes1)r\rangle=1/d^2$, and likewise for $1\otimes v$. In the channel $1$ only $00$ has a vacant first cell. In the channel $x$ only $0x$ has a vacant first cell and only $x0$ a vacant second cell. The last coordinate is fixed by $\|r\|=1$. The entries are $1/d^2$, $1-1/d^2$ and $1/d^2$, $1/d^2$, $1-2/d^2$, all positive since $d^2\approx3.956$. A rank-one projection with these squared moduli is unique up to the phases of the basis vectors.

(3) If $\phi\colon Y\to Y$ is an algebra isomorphism of Q-systems and unitary, then $m'=\phi m(\phi^*\otimes\phi^*)$ and $m'^*m'=(\phi\otimes\phi)m^*m(\phi\otimes\phi)^*$. $\square$

## 3. Scope

- *What the extension costs.* H13 recovers the boundary term from $Y$ only once a Q-system on $Y$ is given, here $u\otimes\bar u$. That datum comes from the graded extension $\mathcal B_A\supset\mathcal C$, or equivalently from the module category in which $u$ lives. Nothing here shows that $1\oplus x$ carries a unique Q-system up to isomorphism, or that half-$E_8$ has a unique such extension. The extension adds input data, not a lattice degree of freedom. The resulting ray is fixed only up to site gauge and the scale $\alpha$.
- *One ray, not a theory.* H12 picks one ray in the 12-dimensional space of H11. The sign of $\alpha$, criticality, a gap, the continuum limit and the central charge are not addressed. E8 alone does not fix a CFT here. The symmetric split of the internal terms is a choice among densities with the same Hamiltonian, and by [densities.md](densities.md) §6 it matters for the nonzero modes.
- *Inherited.* H1 and the $E_8$ adjacency from [half-e8.md](half-e8.md), H10 from [generator.md](generator.md), H11 and K13 from [densities.md](densities.md), and the path space with its arc homomorphisms from [virasoro.md §5](virasoro.md). The central lift of $Y$ is not used. Conservation of currents and lattice literature belong to other studies.

## Open

- Whether every Q-system on $1\oplus x$ in half-$E_8$ is isomorphic to $u\otimes\bar u$, and whether a choice-free description of the boundary term exists within $\mathcal C$.
- Whether the analogue for other categories, a site $u\otimes\bar u$ for a generating odd object, gives a uniform prescription.

## Diagnostics

A scratch script, not committed, built the $E_8$ walk space for $N=3,4$ ($73$ and $269$ dimensions) with Pasquier's operators. All Temperley–Lieb relations held to $10^{-14}$ at every bond, the seam included. The two-cell blocks from the unit vertex have ranks $1,1,0$ and diagonals $0.2528,0.7472$ and $0.2528,0.7472,0$ in the walk basis, in agreement with $1/d^2$ and $1-1/d^2$. In the channel $x$ the walk basis differs from the cell basis, because the second cell's vacancy is spread over two walks. This tests the computation and not the scope.
