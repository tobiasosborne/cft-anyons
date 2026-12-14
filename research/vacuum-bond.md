# A vacuum-channel penalty kills the nonzero modes

*14 December 2026. [Independent review and scope](reviews/vacuum-bond.md).*

**Question.** Let a positive nearest-neighbour Hamiltonian on the cyclic path space of one copy of each simple act only through the total-unit block of $\mathrm{End}_{\mathcal C}(X^{\otimes2})$. Can R1 of [virasoro.md](virasoro.md) then give a positive central charge from a ground vector?

## 1. Setting

Let $\mathcal C$ be a nontrivial unitary fusion category, $X=\bigoplus_{b\in\mathrm{Irr}}b$ with the unit as vacancy, and $\mathcal H_N$ the cyclic path space of [virasoro.md §5](virasoro.md), including $T\mapsto T_j$ and the vertex decomposition $\mathrm{Hom}(a_{j+1},a_j\otimes X)=\bigoplus_b\mathrm{Hom}(a_{j+1},a_j\otimes b)$ into **site labels** $b_j$. The **unit block** is $\mathrm{span}\{vw^*:v,w\in\mathrm{Hom}(1,X\otimes X)\}$. It contains every rank-one cup. Take $e_j=(T^{(j)})_j$ with $0\le T^{(j)}$ in the unit block and $\|T^{(j)}\|\le K$. Put $H_N=\sum_je_j$, and
$$\ell^s_j=\tfrac N{2\pi}\big(\alpha e_j+s\beta\,i[e_j,e_{j+1}]\big),\qquad L^s_{m,N}=\sum_j\omega^{smj}\ell^s_j+\delta_{m,0}a^s_N .$$
Then (L) holds with $R=2$, as in [virasoro.md §5](virasoro.md).

## 2. The two-step colouring argument

**R6.** On the full cyclic path space the minimum of $H_N$ is zero whenever $4\mid N$. With three or more simple labels this holds for every $N\ge3$, in particular for half-$E_8$. Every ground vector is killed by every nonzero mode.

*Proof.* A bond with outer path labels $a_j,a_{j+2}$ can see a vacuum fusion channel only through
$$\mathrm{Hom}(a_{j+2},a_j\otimes1).$$
This space vanishes unless the two labels agree. So it suffices to colour the path vertices so that $a_j\ne a_{j+2}$ around the ring. Every colouring is realised. The edge from $a$ to $b$ has a nonzero vector because $X$ contains a summand of $\bar a\otimes b$ and hence $b\subset a\otimes X$.

The graph of the step $j\mapsto j+2$ is a union of cycles. Three colours always suffice. If $4\mid N$, the two cycles have even length and two colours suffice. This argument includes the seam.

The chosen sector has energy zero. Positivity now gives, for *every* ground vector,
$$0=\langle\psi,H_N\psi\rangle=\sum_j\|e_j^{1/2}\psi\|^2.$$
Thus $e_j\psi=0$ for every $j$. Both products in the energy current also annihilate $\psi$. Only the scalar mode-zero shifts remain. $\square$

## 3. Consequence for the continuum modes

Assume [R1](virasoro.md) on an infinite subsequence of the sizes above. Let exact unit ground vectors $\psi_N$ have a nonzero weak limit $J_N\psi_N\rightharpoonup\Omega\in\mathcal D$. Then $c^+=c^-=0$.

For $m\ne0$, pair against any $\eta\in\mathcal D$. The adjoint mode applied to the common lift $\Lambda_N\eta$ converges in norm after applying $J_N$. Consequently
$$\langle\eta,L_m^s\Omega\rangle
=\lim_N\langle J_NL^s_{-m,N}\Lambda_N\eta,J_N\psi_N\rangle=0.$$
The last equality uses the exact annihilation just proved. Density gives $L_m^s\Omega=0$. Now the bracket of modes $1,-1$ gives $L_0^s\Omega=0$, and that of $2,-2$ gives $c^s\Omega/2=0$.

## 4. A small half-$E_8$ site (R6$'$)

Take $Y=1\oplus x$ on the path space of [densities.md §1](densities.md). By [generator.md H10](generator.md) $Y^{\otimes2}=2\cdot1+3x+y$, so $\mathrm{End}(Y^{\otimes2})=M_2\oplus M_3\oplus\mathbb C$ with blocks $1,x,y$. Write $0$ for the vacancy, so the $x$-block is spanned by $x0,0x,xx\to x$. Let $(M_x)_{ac}=N_{ax}^c$.

**R6$'$.** Let $e_j=T^{(j)}_j$ with $0\le T^{(j)}$ uniformly bounded.

(a) If every $T^{(j)}$ vanishes on the whole $x$-block, with arbitrary penalties on the $1$ and $y$ blocks, then for every $N\ge3$ the common kernel has dimension at least $\sum_w\mathrm{Tr}\,M_x^{m_w}\ge p_N$. Here $w$ runs over the $p_N=p_{N-2}+p_{N-3}$ tile words below, with $p_0=1,p_1=0,p_2=1$.

(b) If every $T^{(j)}$ vanishes on the unit block, the all-vacancy vectors are common zero vectors.

In both cases $\min H_N=0$ and every ground vector is killed by every $e_j$, hence by every current term and nonzero mode (§2). Under the hypotheses of §3 we obtain $c^\pm=0$.

*Proof.* Site labels $b_j\in\{0,x\}$ give a word, and its summand of $\mathcal H_N$ is $\bigoplus_a\mathrm{Hom}(a,a\otimes\text{word})$. A bond acts by $F\mapsto(1\otimes T)F$. If its letters are $(0,x)$ or $(x,0)$, then $F$ factors through an isometry $u\colon x\to Y^{\otimes2}$, and $(1\otimes T)F=0$ when $T$ kills $x0$ and $0x$.

(a) Cut the ring and write $N$ as an ordered sum of $2$s and $3$s, using tiles $x0$ and $xx0$. The seam has letters $(0,x)$. Every bond except the $xx$ pair within each $xx0$ tile has exactly one vacancy. Let $\iota\colon x\to x\otimes x\subset Y^{\otimes2}$ be an isometry, which exists as $x\subset x^{\otimes2}$. Then $T\iota=0$. For $m$ tiles and $G\in\bigoplus_a\mathrm{Hom}(a,a\otimes x^{\otimes m})$ put $F=(1\otimes\tau_1\otimes\dots\otimes\tau_m)G$ with $\tau_k=x\mapsto x\otimes0$ or $\iota\otimes0$. This is injective in $G$ and annihilated by every bond. Positions of $0$ decode the composition, so different words are orthogonal. Each contributes $\mathrm{Tr}\,M_x^m\ge1$, as $x\subset x^{\otimes k}$ for $k\ge2$.

(b) In the word $0^N$ every bond sees only the unit block.

Positivity gives $\langle\psi,H_N\psi\rangle=\sum_j\|e_j^{1/2}\psi\|^2$, so ground vectors lie in every $\ker e_j$. $\square$

*Remarks.* For even $N$ the words $(x0)^{N/2}$ and $(0x)^{N/2}$ need only $Tx0=T0x=0$ and give at least $\mathrm{Tr}\,M_x^{N/2}$ zero vectors. A density may first be shifted by its lowest eigenvalue, since a constant contributes only at zero for any fixed mode number once $N$ is large enough. Adding a lattice divergence is excluded ([densities.md §6](densities.md)).

## 5. Scope

For half-$E_8$ with the site $X$, R6 rules out every positive penalty supported only on the $M_4$ block of the two-cell algebra in this test, regardless of the choice of a cup or its basis. It applies to the complete cyclic path space. The statement leaves open the opposite sign, other charge blocks, different modes and sector restrictions excluding the zero-energy vectors. R6$'$ concerns $Y$ only.

The last step needs a nonzero weak vector limit on the mode domain. Convergence of states on local observables alone does not supply one. No statement about criticality in a different representation follows.
