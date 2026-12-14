# One cell as two edges

*14 December 2026. [Independent review and scope](reviews/two-edges.md).*

**Question.** The minimal generating site $Y=1\oplus x$ of half-$E_8$ ([generator.md](generator.md) H10) is $u\otimes u$ for the odd fundamental object $u$ of the full $E_8$ category. Does this splitting of each cell into two edges single out a nearest-neighbour density among the 12 couplings of [densities.md](densities.md) H11? Can the boundary term be read off from $Y$ with a canonical algebra structure?

**Answer in brief.** The extension supplies a multiplication on the site. [Associativity](multiplication.md) then determines it up to site gauge. Resolving each cell into two $u$ steps identifies the cyclic path space of $N$ cells unitarily with the even-based cyclic paths of $2N$ steps on the $E_8$ graph. The operators $U=d\,p_1$ on adjacent $u$ factors satisfy the Temperley–Lieb relations with loop value $d=2\cos(\pi/30)$, the seam included. Inside a cell $U$ is $d$ times the vacancy projection. Across a boundary it is a genuine two-cell morphism of rank $(1,1,0)$. Averaging the internal terms gives a density whose sum is the uniform Temperley–Lieb chain (H12). The boundary projection is $m^*m/d$ for the canonical algebra $u\otimes\bar u$, and its blocks are explicit up to gauge (H13).

## 1. Setting and what is inherited

Let $\mathcal B_A$ be the unitary $E_8$ fusion category and $\mathcal C$ its even part, half-$E_8$, both as in [half-e8.md](half-e8.md) §1. Put $u=F_A(V_1)$, a self-dual odd simple with $d_u=d=[2]=2\cos(\pi/30)$. Tensoring with $u$ is the adjacency of the $E_8$ graph, and $u\otimes u\cong1\oplus x$ (H1). So $Y=u\otimes u$ is the site of H10, and its vacancy is the unit summand. Since $\mathcal C$ is a full subcategory, $\mathrm{End}_{\mathcal C}(Y^{\otimes k})=\mathrm{End}_{\mathcal B_A}(Y^{\otimes k})$.

The cyclic path space $\mathcal H_N$ and the unital $*$-homomorphisms $T\mapsto T_q$ for blocks on arcs of cells are those of [virasoro.md §5](virasoro.md), as used in [densities.md](densities.md) §1. Fix a cap $\eta^*\colon u\otimes u\to1$ with $\eta^*\eta=d$. Write $p_1=\eta\eta^*/d$ and $U=d\,p_1=\eta\eta^*$. The category is not strict. By Mac Lane coherence we compute in a strictification, and every statement below is invariant under the associators.

## 2. Results

**H12 (two edges).**

1. *Paths.* For simple even $a,c$ the map $\bigoplus_b\mathrm{Hom}(b,a\otimes u)\otimes\mathrm{Hom}(c,b\otimes u)\to\mathrm{Hom}(c,a\otimes Y)$, $f\otimes g\mapsto(f\otimes1_u)g$, is unitary. Each summand is $\mathbb C$ or $0$. Hence $\mathcal H_N$ is unitarily the span of closed walks of length $2N$ on the $E_8$ graph with even vertices at even times.
2. *Temperley–Lieb.* Let $U_k$ act on the consecutive $u$ steps $k,k+1$ of the cyclic path, for $k\in\mathbb Z/2N$. Then $U_k^*=U_k$, $U_k^2=dU_k$, $U_kU_{k\pm1}U_k=U_k$ and $U_kU_l=U_lU_k$ for non-adjacent $k,l$, on all of $\mathcal H_N$ for $N\ge3$.
3. *Cells.* $U_{2j-1}=d\,v_j$, where $v_j$ is the vacancy projection of cell $j$, an identity in $\mathrm{End}_{\mathcal C}(Y)$. The operator $U_{2j}$ is the middle cap-cup $1_u\otimes\eta\eta^*\otimes1_u$, a morphism of $\mathrm{End}_{\mathcal C}(Y^{\otimes2})\cong M_2\oplus M_3\oplus\mathbb C$ of ranks $(1,1,0)$ in the channels $1,x,y$. It is not a product of one-cell morphisms.
4. *Density.* For real $\alpha$ put $h=\alpha\big(U_{\rm mid}+\tfrac d2(v\otimes1+1\otimes v)\big)\in\mathrm{End}_{\mathcal C}(Y^{\otimes2})$. Then $\sum_{j\in\mathbb Z/N}h_j=\alpha\sum_{k\in\mathbb Z/2N}U_k$.

*Proof.* (1) For $f,f'$ with simple domains $b,b'$ we have $f^*f'=\delta_{bb'}\langle f,f'\rangle1_b$ by Schur. So $\big((f\otimes1)g\big)^*(f'\otimes1)g'=\delta_{bb'}\langle f,f'\rangle\,g^*g'$, and the map is isometric. Both sides have dimension $\sum_bN_{au}^bN_{bu}^c$, so it is onto. Multiplicities are $0$ or $1$ because the graph is simple.

(2) Rigidity makes $\mathrm{Hom}(1,u\otimes u)$ one-dimensional, so $(1_u\otimes\eta^*)(\eta\otimes1_u)=\kappa1_u$ for a scalar $\kappa$. Its adjoint is $(\eta^*\otimes1_u)(1_u\otimes\eta)=\bar\kappa1_u$. Then
$$U_1U_2U_1=(\eta\otimes1)\,\bar\kappa\kappa\,(\eta^*\otimes1)=|\kappa|^2U_1 .$$
The two standard conjugate coevaluations for the self-dual simple $u$ both have norm $\sqrt d$, hence each differs from $\eta$ by a phase. The conjugate equations give $|\kappa|=1$. Contracting the middle strands of $\eta\otimes\eta$ gives both $\kappa\eta$ and $\bar\kappa\eta$, so $\kappa=\nu_u=\pm1$. The sign $\nu_u$ enters twice and cancels, whatever its value. The mirror relation is the same computation. $U^2=(\eta^*\eta)U=dU$ is immediate, and non-adjacent $U_k$ act on disjoint factors. The adjacent relations use at most three consecutive fine steps. Compose the path through that arc, act by the displayed identity, and resolve again. Distant commutation follows by composing separately on two disjoint pairs of steps with the endpoints held fixed. This works also across the seam. This is where $N\ge3$ is used.

(3) The vacancy is the image of $\eta$, so $v=\eta\eta^*/d$. The range of $1_u\otimes p_1\otimes1_u$ is $u\otimes1\otimes u\cong Y=1\oplus x$. It therefore has rank one in the channels $1$ and $x$ and zero in $y$. Products of one-cell morphisms span a commutative algebra containing $v\otimes1$. Put $P=U_{\rm mid}/d$. If $P$ commuted with $v\otimes1$, item 2 would give $(v\otimes1)P=P/d^2$, impossible for a nonzero projection $P$ and $d>1$.

(4) The terms $U_{2j}$ appear once. Each $U_{2j+1}=d\,v_{j+1}$ appears with weight $\tfrac12$ in $h_j$ and in $h_{j+1}$. $\square$

In the positive walk basis constructed in [H14](parity.md), $U_k$ is the operator of Pasquier with entries $\delta_{w,w'}\sqrt{d_cd_{c'}}/d_w$, where $c,c'$ are the vertices at time $k$ and $w=w'$ the common vertices at times $k\pm1$. This is an equality of operators on $\mathcal H_N$ after the identification of item 1. The equalities $U_{2j-1}=d\,v_j$ and $U_{2j}=1\otimes\eta\eta^*\otimes1$ hold in $\mathcal C$. The single step translation of the walk space exchanges even-based and odd-based walks, so it is not an operator on $\mathcal H_N$. The [parity argument](parity.md) implements the shift of the generators inside the even sector.

**H13 (the boundary projection).** Let $m=1_u\otimes\eta^*\otimes1_u\colon Y\otimes Y\to Y$.

1. $(Y,m,\nu_u\eta)$ is a Q-system with $mm^*=d\,1_Y$, and $U_{\rm mid}=m^*m$. So the boundary projection is $m^*m/d$.
2. Up to a diagonal unitary in each block, in the cell bases $(00,\ xx)$ of the channel $1$ and $(x0,\ 0x,\ xx)$ of the channel $x$,
$$\frac{m^*m}d\Big|_1=\frac1{d^2}\begin{pmatrix}1&\sqrt{d^2-1}\\\sqrt{d^2-1}&d^2-1\end{pmatrix},\qquad \frac{m^*m}d\Big|_x=\frac1{d^2}\begin{pmatrix}1&1&s\\1&1&s\\s&s&s^2\end{pmatrix},$$
with $s=\sqrt{d^2-2}$ and zero in the channel $y$. Here $d^2=d_Y=1+[3]$.
3. Two Q-system structures on $Y$ related by a unitary algebra isomorphism give boundary projections conjugate by a site gauge $\phi\otimes\phi$ with $\phi$ unitary in $\mathrm{End}(Y)$.

*Proof.* (1) $m(m\otimes1)$ and $m(1\otimes m)$ both cap the two inner pairs. The unit law is the zigzag, which returns $\nu_u$, so the unit is $\nu_u\eta$. Next $mm^*=(\eta^*\eta)1_Y=d1_Y$, and $m^*m=1\otimes\eta\eta^*\otimes1$. The Frobenius identities $(m\otimes1)(1\otimes m^*)=m^*m=(1\otimes m)(m^*\otimes1)$ follow by inserting one middle cup and removing the other middle pair, in either order.

(2) By H12.3 the projection $P=m^*m/d$ is $rr^*$ on each nonzero block, with $r$ a unit vector. Item 2 of H12 gives $PU_{\rm left}P=P/d$, so $P(v\otimes1)P=P/d^2$. Hence $\langle r,(v\otimes1)r\rangle=1/d^2$, and likewise for $1\otimes v$. In the channel $1$ only $00$ has a vacant first cell. In the channel $x$ only $0x$ has a vacant first cell and only $x0$ a vacant second cell. The last coordinate is fixed by $\|r\|=1$. The squared coordinate moduli are $1/d^2$, $1-1/d^2$ and $1/d^2$, $1/d^2$, $1-2/d^2$, all positive since $d^2\approx3.956$. A rank-one projection with these squared moduli is unique up to the phases of the basis vectors.

(3) If $\phi\colon Y\to Y$ is an algebra isomorphism of Q-systems and unitary, then $m'=\phi m(\phi^*\otimes\phi^*)$ and $m'^*m'=(\phi\otimes\phi)m^*m(\phi\otimes\phi)^*$. $\square$

## 3. Scope

- The extension supplies an algebra structure on $Y$ without adding a site label. [H15](multiplication.md) proves uniqueness up to site gauge of the normalised multiplication, leaving uniqueness of the graded extension open.
- The choice of the uniform Temperley–Lieb sum picks one line in the 12-dimensional space of [H11](densities.md). The sign, criticality and continuum theory are separate questions. The symmetric assignment of internal terms to bonds is an extra convention. It changes the nonzero modes even though the sum stays fixed.
- The [current identities](flux.md) apply for both signs. The [height model](ade.md) gives a comparator for the negative sign. The calculation does not use a central lift of $Y$.

## Diagnostics

[Exact tests on closed walks](../tests/test_flux.py) check the relations in a diagonally similar path basis, including the seam. They check selected paths only.
