# Do the interacting Ising traces share one bulk term, uniformly in the ring size?

*20 December 2026. PR111.5–PR111.6. Sections 1–7 by GPT-6.3 Astra. Short answer, §8 and scope by Opus 5.5. Continues [PR111.1–PR111.4](ising-quartic.md). [First review](../reviews/reconstruction/ising-trace.md), [second review](../reviews/reconstruction/ising-trace-second.md).*

**Short answer.** Yes, for the chain $h_0+\lambda q$ of PR111 at small coupling. At inverse temperature $un$ on a ring of $n$ cells, with $u$ fixed, the logarithms of the three nonzero traces differ from their free values by one common bulk term and an error $O(|\lambda|)$ that does not grow with $n$. This is estimate (T) of PR111. With the trace criterion there it gives a joint gap of at least $g$ on all four punctures, on every even ring, for every $g<\pi/4$. The coupling interval depends on $g$ and is not computed. One fixed density, one ground subtraction and one time scale are used. The proof uses no external constructive theorem.

The free finite-ring inputs are [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components) and [PR95 §4](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width), (11), (13) and step ⟨1⟩1. [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring) fixes the puncture and scaling conventions.

**Inputs.** Let $n$ be even, $L=4n$, $\beta=un$, $A=L\beta$ and $d=\min(L,\beta)$. On the full irreducible Clifford space of the seam $\varepsilon$, take $\{\gamma_x,\gamma_y\}=2\delta_{xy}$ in one period, $\gamma_{x+L}=\varepsilon\gamma_x$, and parity $P$ of F7.1. Put
$$
 S_n(\lambda)=\sum_{x=0}^{L-1}\left(-i\gamma_x\gamma_{x+1}
       +\lambda\gamma_x\gamma_{x+1}\gamma_{x+2}\gamma_{x+3}\right).
$$
Write $F_{\varepsilon,\eta}(\beta;\lambda)=\operatorname{Tr}_\varepsilon(U_\eta e^{-\beta S_n(\lambda)})$, $U_A=1$, $U_P=P$. Denote the time sign by $\tau=-1$ for $A$, $+1$ for $P$. Use only $(-,A),(-,P),(+,A)$.

**Output PR111.5 (estimate (T)).** There is a single analytic germ $B$ at zero, $B(0)=0$. For every $s>0$ there are $\lambda_s>0$, $C_s<\infty$ and an even $N_s$ such that for $u=s,2s$, every even $n\ge N_s$, all three traces and all complex $|\lambda|<\lambda_s$ the traces are nonzero and the log from zero satisfies
$$
 \left|\log\frac{F_{\varepsilon,\eta}(un;\lambda)}
                       {F_{\varepsilon,\eta}(un;0)}-A B(\lambda)\right|
 \le C_s|\lambda|.
 \tag{T}
$$
**Method.** After integrating a shell, smooth *every remaining leg* by a Fourier multiplier identically one on the remaining covariance. This implements the Taylor gains in a norm with just four position moments, even after arbitrarily many steps. Extract jets only on the plane. On a torus allow the entire error to grow by the engineering factor for an unsubtracted quadratic. A fourth power from the first winding more than pays for this growth. Any power above two would do, and at two a factor $\log n$ would appear. Regroup the Gaussian determinants before estimating their finite-size corrections.

## 1. Free expansion

**Inputs.** The inputs of (T), $L\ge8$, the three boundary conditions and F7.1. On $G=\mathbb Z\times\mathbb R$ use counting times Lebesgue measure and $|z|=|x|+|t|$ for $z=(x,t)$. On the torus use one period of each measure. Its period group is $\Lambda=L\mathbb Z\times\beta\mathbb Z$, with character $\xi(aL,b\beta)=\varepsilon^a\tau^b$. Fourier inversion uses $e^{i(kx+\omega t)}$ and $dk\,d\omega/(2\pi)^2$ on the momentum circle times the line, or $A^{-1}\sum$ over $e^{ikL}=\varepsilon$, $e^{i\omega\beta}=\tau$. In spatial sums take one momentum period. Write
$$
 D(k,\omega)=(i\omega+4\sin k)/2.
$$
A Grassmann expectation with skew covariance $C$ means Wick pairing by $C(z_i-z_j)$, equivalently a Pfaffian in the order of the fields. Odd moments vanish.

**Output.** The Taylor series at zero of the trace ratio is Wick evaluation of $\exp V$ with multiplier $D^{-1}$ and
$$
 V=-\lambda\int dz\,\psi(z)\psi(z+(1,0))\psi(z+(2,0))\psi(z+(3,0)).
 \tag{1}
$$
All fields extend by $\xi$. Use midpoint values at jumps. Here $\int dz$ in (1) is over one period. The plane input is the translation-invariant kernel with the same offsets and coefficient.

**⟨1⟩1.** Each free denominator trace is nonzero and the allowed momenta avoid both singularities.

**Proof.** By F7.1 the NS free ground is even and all its increments are positive, so the parity trace is its ground Boltzmann factor times a product of strictly positive $1-e^{-\beta E}$. Ordinary traces are positive. At least one direction is antiperiodic, and both spatial nodes $0,\pi$ lie on the periodic grid because $L$ is even.

**⟨1⟩2.** Free time-ordered strings have the Wick rule, including the signed trace.

**Proof.** Use the F7.1 mode basis. For a creation or annihilation operator $a$ with $[S_n(0),a]=e a$, moving $a$ from the left to the right of an odd list of linear fields produces the alternating sum of anticommutators and a negative last term. Cycling that last term back to the left in the trace gives the factor $\sigma e^{\beta e}$ with $\sigma=1$ for $A$ and $-1$ for $P$. Thus the recursion divides each anticommutator by $1+\sigma e^{\beta e}$, precisely the two-field expectation by the same calculation. The denominators are nonzero by step 1 and the absence of a signed periodic-space case. The periodic zero directions have $e=0$ in the ordinary trace. Use linearity after ordering the times with the permutation sign. Odd strings have zero trace by parity.

**⟨1⟩3.** The ordered two-field function has multiplier $D^{-1}$.

**Proof.** The commutator with $\gamma_x$ is $2i(\gamma_{x+1}-\gamma_{x-1})$. Thus in spatial Fourier variables the ordered function satisfies $(\partial_t+4\sin k)C=2\delta(t)$ on a period, the jump coming from the CAR. Cycling the odd field past the other field in the ordered trace gives the sign $-\sigma=\tau$. Fourier transformation gives the assertion by step 1. At coincident times only equal spatial indices modulo the period have a jump.

**⟨1⟩4 (QED).** Equation (1) gives the Taylor series.

**Proof.** Iterating the integral equation for $e^{tS_n(0)}e^{-tS_n(\lambda)}$ gives the ordered integrals. Each vertex is even, so symmetrising the vertex times gives $1/m!$ at order $m$. Equal times of distinct vertices form a null set. Within one vertex the four indices are distinct modulo $L$, so step 3 gives the correct contractions. Apply step 2.

## 2. Scales and covariance bounds

**Inputs.** Section 1. Fix a small absolute $r_0$ with $8r_0<\pi/2$. Let $\chi$ be a real even radial $C^\infty$ cutoff on the Euclidean two-plane, equal to one on the unit ball, zero beyond radius two and between zero and one. For $0<r\le 2r_0$ let $\chi_r$ be the sum of its copies in $(q/r,\omega/r)$ about $k=\nu+q$ for $\nu=0,\pi$. For $0<r\le r_0$ put $P_r=\chi_{2r}$, also denoting convolution by this symbol by $P_r$. This operator is unrelated to parity. Near either node, through radius $4r_0$, use the jet
$$
 Z(k,\omega)=a i\omega+b\,\varsigma_\nu q,\qquad
 \varsigma_0=1,\quad \varsigma_\pi=-1,\qquad |Z|=|a|+|b|.
$$
It is only needed on these patches. Choose a fixed $z_*>0$ so $|Z|\le 2z_*$ implies $|Z(k,\omega)/D(k,\omega)|\le 1/2$ there away from the node, possible by the sine bound. Define
$$
 C_r(Z)=\frac{\chi_r}{D-\chi_r Z},\qquad
 H=D^{-1}(1-\chi_{r_0}),\qquad
 G_r(Z)=C_r(Z)-C_{\delta r}(Z),\quad 0<\delta<1/4 .
 \tag{2}
$$
These are multipliers or their kernels. Use scale $r=1$ for $H$. On a torus a shell is used only if $\delta r\,d\ge1$, and $H$ only if $r_0 d\ge1$. Plane values for $G_r$ in the inner hole are zero. Write $C$ for $H$ or $G_r(Z)$, and $C^T$ for the torus version.

**Output.** Write $K$ for a constant independent of $\delta$, and $K_\delta,K_{\delta,M}$ for constants allowed to depend on their subscripts. All may depend on the fixed cutoffs. The following bounds hold.
$$
 \begin{split}
 C^T(z)&=\sum_{\ell\in\Lambda}\xi(\ell)C(z+\ell),\\
 |C(z)|&\le K_{\delta,M}r(1+r|z|)^{-M}\quad(M\ge0),\\
 \int_G (1+r|z|)^4 |C(z)|\,dz&\le K_\delta/r,\\
 |C^T(z)-C(z)|&\le K_\delta r (rd)^{-4}(1+r|z|)^4
                  \quad(z\in G).
 \end{split} \tag{3}
$$
The torus unweighted integral is at most $K_\delta/r$. For any finite list of points, either covariance, any real unit vectors $v_i$ and $0\le t\le1$, every principal Pfaffian on $2p$ indices of the matrix
$$
 (v_i,v_j)\big[(1-t)C(z_i-z_j)+t C^T(z_i-z_j)\big]
$$
is bounded by $(K\sqrt r)^{2p}$. Here $K$ is independent of $\delta$, periods, twists and $Z$ in the given ball. In (9) below the $K$ in numerical factors always denotes this constant, distinct from a list of output kernels. The estimates for $H$ have no $\delta$ dependence.

**⟨1⟩1.** On a shell the multiplier has absolute Fourier integral or normalised sum at most $K_1 r$ uniformly in $\delta$.

**Proof.** In each patch use annuli of radii $R$ decreasing by halves from $2r$ down to $\delta r$ up to a factor two. The multiplier vanishes below $\delta r$ and is bounded by $c/R$ on each annulus. A ball of radius $R$ contains at most $c(1+LR)(1+\beta R)\le c' A R^2$ grid points here. The plane measure has the analogous bound. On the torus each annulus has $Rd\ge1$ up to a factor two, since $\delta rd\ge1$, so $c'$ does not depend on $\delta$. Sum $cR$ geometrically.

**⟨1⟩2.** The image formula, pointwise decay and plane and torus integral bounds hold.

**Proof.** Use the disjoint momentum patches in (2) for the shell. For the high covariance first separate its jump.

> **⟨2⟩1.** The shell has these bounds.
>
> **Proof.** On rescaling each patch by $r$, the multiplier times $r$ has compact support away from the origin with derivatives of every fixed order bounded in terms of $\delta$. This follows by differentiation of (2) and the denominator bound. Integrate by parts in both variables, retaining the node phase. This gives the pointwise estimate, hence the weighted integral by summation and integration, using $r\le1$. In detail, the sum-integral of $(1+r|z|)^{-4}$ is at most $c/r^2$ by integrating first in time and bounding the spatial sum by its value at zero plus an integral. Take $M=8$. The signed image sum has exactly the required Fourier coefficients by unfolding one period.
>
> **⟨2⟩2.** The high covariance has these bounds, with the prescribed midpoint convention.
>
> **Proof.** Subtract $J(x,t)=\mathbf1_{x=0}\operatorname{sgn}(t)e^{-|t|}$, with $\operatorname{sgn}(0)=0$. Its multiplier is $-2i\omega/(1+\omega^2)$. The difference $H-J$ is smooth in momentum, vanishes in its potentially singular part near the nodes and has all fixed momentum derivatives $O((1+|\omega|)^{-2})$ at large frequency. Indeed the common $2/(i\omega)$ term cancels, including after spatial derivatives. Thus its absolute Fourier integral and normalised sums are bounded independently of periods for $d\ge1$. Integration by parts gives any power of decay. The image formula holds for the continuous remainder by its coefficients and for $J$ by summing the exponential translates with midpoint values. Equivalently, adding back $C_{r_0}(0)$ on the torus gives the piecewise continuous solution of §1 step 3 with those coefficients and midpoint values.
>
> **⟨2⟩3 (QED).** Both integral bounds follow.
>
> **Proof.** Apply substeps 1–2 and integrate the absolute images over one period for the unweighted torus bound.

**⟨1⟩3.** The last line of (3) holds on all lifts.

**Proof.** For $|z|<d/2$ sum the nonzero images by step 2 with $M=6$, using $|z+\ell|\ge d(|a|+|b|)/2$ for $\ell=(aL,b\beta)\ne0$. For $|z|\ge d/2$ use $|C|+|C^T|\le c_\delta r$ by uniform summation on the separated image grid and $(1+r|z|)/(rd)\ge1/2$.

**⟨1⟩4.** For each covariance separately the stated Pfaffian bound holds.

**Proof.** Combine the Fourier estimate of step 1 with the jump decomposition of step 2.

> **⟨2⟩1.** A skew matrix represented by pairings of two lists of vectors with norms at most $B$ has Pfaffians bounded by $B^{2p}$ on $2p$ indices.
>
> **Proof.** Its determinant is the pairing of the two exterior products, each of norm at most $B^{2p}$ by successive orthogonal projections. Take the square root in modulus, using $\operatorname{Pf}^2=\det$ (immediate on skew two-by-two blocks and by alternating change of basis, then continuity). The factors $(v_i,v_j)$ enter by tensoring. Splitting a Fourier multiplier into two square roots of its modulus and a phase supplies these lists with squared norms bounded by its absolute Fourier integral or sum. This handles the shell by step 1 and the high remainder by step 2.
>
> **⟨2⟩2.** The direct term of $J$ has Pfaffian bound one.
>
> **Proof.** Use real unit vectors
> $$
> w_i=v_i\otimes e_{x_i}\otimes
> \big(\sqrt2\,e^{-(t_i-y)}\mathbf1_{y\le t_i}\big)
> $$
> with the last factor in $L^2(dy)$. Their scalar products give the kernel without the sign. On the exterior space of their span the sum of creation by $w_i$ and its adjoint is self-adjoint with square one. The vacuum expectation of their product in decreasing time order is the ordered Pfaffian of the upper triangular pairings, by moving the leftmost annihilator to the right using the CAR. Including the ordering sign gives exactly the desired Pfaffian at distinct times. Average over independent uniform orders of ties within each tie class. In each pairing the comparisons within disjoint tied pairs have independent fair signs by transposing their labels, so the average gives the midpoint Pfaffian. The operator norm bound survives averaging.
>
> **⟨2⟩3.** Periodising $J$ adds a bounded Gram term on representatives.
>
> **Proof.** For $0\le t_i,t_j<\beta$, $0\le x_i,x_j<L$, the extra kernel is
> $$
> \mathbf1_{x_i=x_j}\frac{\tau}{1-\tau e^{-\beta}}
> \left(e^{-t_i}e^{-(\beta-t_j)}-e^{-(\beta-t_i)}e^{-t_j}\right).
> $$
> Each product has bounded factors. On other lifts conjugate by diagonal signs. Apply substep 1.
>
> **⟨2⟩4 (QED).** The bounds combine with an absolute constant.
>
> **Proof.** The Pfaffian of a sum expands over even subsets, assigning the indices of each summand to its own principal Pfaffian with permutation sign, by the pairing definition. Bounds $B_i$ per index therefore add. Apply substeps 1–3.

**⟨1⟩5 (QED).** Equations (3) and the interpolated bound hold.

**Proof.** Use steps 2–3 and the subset expansion in step 4, with per-index factors $\sqrt{1-t}$ and $\sqrt t$ for the two terms. Enlarge $K$ once.

## 3. Kernels and one connected integration

**Conventions.** A translation-invariant even interaction $W$ without scalar is a list of complex Borel measures in relative positions, with positive even arities $b$. There are no arity factorials. Its term is
$$
 \int dz\int W_b(dy_2\cdots dy_b)\prod_{i=1}^b\psi(z+y_i),\qquad y_1=0.
 \tag{4}
$$
In the plane this denotes the translation-invariant kernel, with a formal integral over the anchor. To antisymmetrise, average the signed permutations, translating the new first point to zero. On the torus offsets are reduced to $[0,L)\times[0,\beta)$ with a factor $\xi$ for every removed period of each field. Shifting the whole list by a period has sign one. Thus one may always reanchor at any point by translating the base, reducing the new offsets and including these signs. Use antisymmetrised kernels throughout. For a plane kernel $\Pi W$ means pushing the relative measures to these representatives with these signs. A scalar is a density, integrated to $A$ times itself on the torus. Set $\Pi f=f$ for scalars.

For $0<r\le1$, $h>0$, $m=0,4$, define
$$
 |W_b|_{r,m}=\int(1+r\,\operatorname{diam}\{0,y_2,\ldots,y_b\})^m\,d|W_b|,
 \qquad
 \|W\|_{r,h,m}=\sum_{b\ge2,\ b\ {\rm even}} h^b r^{b/2-2}|W_b|_{r,m}.
 \tag{5}
$$
The diameter is the maximum pair distance in the norm of §1. On the torus use only $m=0$. Reanchoring and antisymmetrisation cost at most one, as does $\Pi$ from the plane to the unweighted torus. For a pair $(f,W)$ use the sum norm $r^{-2}|f|+\|W\|_{r,h,m}$, denoted by the same notation. These norms refer to measures, even when restriction of the fields to a momentum band would make the representing kernels nonunique.

For $C$ of §2 define
$$
 (f,K)=\mathcal T_C(W)=\log\mathbb E_C \exp W(\psi+\zeta)
 \tag{6}
$$
where $\zeta$ is contracted, and extract the scalar per unit volume. More precisely use the connected coefficients below, which define (6) on the plane as well. On either space before antisymmetrising, translate the first surviving field to the anchor or, for a scalar, fix the base of vertex 1 to zero. For a nonscalar one can also fix that base to zero and output the offsets from the first surviving field, since the base translation integrates out. There are an even number of external fields.

**Inputs.** Section 2, (4)–(6). Choose $h$ sufficiently large, independently of $\delta$, as in step 3 below. Let $w=\|W\|_{r,h,4}$ in the plane, or use index 0 on the torus.

**Output.** For $w\le b_\delta$ with some $b_\delta>0$, (6) converges absolutely in the indicated coefficient norms after the Pfaffian grouping, with
$$
 \|\mathcal T_C(W)\|_{r,1,4}\le c w+c_\delta w^2.
 \tag{7}
$$
The same holds with $C^T$ and index 0 on the torus. The plane bound applies without a torus scale restriction. The Lipschitz bound in these pairs of norms on a ball of radius $b\le b_\delta$ is $c+c_\delta b$, with $c$ independent of $\delta$. For a plane input,
$$
 \|\mathcal T_{C^T}(\Pi W)-\Pi\mathcal T_C(W)\|_{r,1,0}
 \le c_\delta (rd)^{-4} w .
 \tag{8}
$$
All statements include the high step with its scale $1$. The maps are holomorphic in their small inputs, also in $Z$ inside the given ball. Integrals defining measures mean pushforwards, equivalently integration against bounded Borel tests on the outgoing relative positions. Estimates in total variation follow by integrating absolute values before pushforward.

**⟨1⟩1.** At order $m\ge1$ in the vertices, the following connected rule gives the formal log on the torus, first for finite arities. Its extension by summation is justified in step 3.

**Proof.** Expand (6) by pairings, then group the connected ones using random priorities on their edges.

> **⟨2⟩1.** Give the $m$ labelled vertices arities $b_i$, select external fields, and keep only pairings of the remaining fields connecting the vertices. Use the Wick signs and the factor $1/m!$.
>
> **Proof.** Each pairing splits uniquely into its connected components. Each component has even external degree, since it is made of even vertices with pairs deleted. Rearranging whole vertices and multiplying components therefore gives the exponential series with its set-partition factors. Taking the formal logarithm keeps exactly connected pairings.
>
> **⟨2⟩2.** Sum over labelled spanning trees and choices of one pair of distinct available legs per tree edge, each joining its incident vertices. Use a covariance per tree edge. Integrate independent uniform numbers $p_e$ in $[0,1]$ for the tree edges and take a single Pfaffian for the remaining internal legs, multiplying its entries from vertices $i,j$ by $t_{ij}=\min_{e\in[i,j]}p_e$ on the tree path, $t_{ii}=1$. Use the sign for extracting the external fields and tree pairs in a fixed order. For $m=1$ the tree is empty.
>
> **Proof.** For any fixed connected pairing give all its edges independent continuous uniform priorities. In decreasing priority order retain edges joining different components. A given spanning tree results precisely when each other edge ranks below every edge of its tree path. Necessity follows from the path already retained at rejection. For sufficiency, each non-tree edge encounters its path already processed, and tree edges cannot form cycles among themselves. Loops are always rejected. Conditioning on the tree priorities gives the product of path minima over the remaining pairs. Summing these probabilities over trees gives one. For a fixed tree and chosen legs the remaining signed pairings are exactly the stated Pfaffian by multilinearity of Wick expansion.
>
> **⟨2⟩3 (QED).** The remaining Pfaffian satisfies §2 with the same $K$.
>
> **Proof.** The matrix of path minima is the integral from zero to one of the block indicators of connectivity using edges with $p_e\ge t$. Each indicator is a Gram matrix of real unit vectors. Use the corresponding direct integral of vectors and repeat the vertex vector for each leg. Apply §2 to substep 2.

**⟨1⟩2.** For fixed choices in step 1 with $b$ external fields, put $D_0=\sum_i b_i$, $\ell=(D_0-b)/2$. The bound before the combinatorial sums and $1/m!$, including the outgoing power of $r$, is at most
$$
 r^{b/2-2}(K_\delta/r)^{m-1}(K\sqrt r)^{2(\ell-m+1)}
   \prod_i |W_{b_i}|_{r,4}.
 \tag{9}
$$
For torus inputs replace 4 by 0.

**Proof.** The outgoing diameter is bounded by the sum of input diameters and the lengths of the tree lines, by following the unique path between the vertices of any two external points. Thus the fourth-power weight is bounded by the product of the corresponding weights. For fixed input offsets, change the $m-1$ nonroot base variables to the tree displacements, successively along the tree. Each costs the weighted integral in (3). On the torus use the same change modulo periods and the unweighted integral. Take the Pfaffian supremum in step 1. This also applies to a scalar with $b=0$. The total exponent of $r$ in (9) is $D_0/2-2m$, exactly the sum of the incoming exponents.

**⟨1⟩3.** Inequality (7) and the Lipschitz estimates follow with the stated order of constants.

**Proof.** Count the choices in (9) with an arity weight that also leaves room for a marked pair.

> **⟨2⟩1.** Apart from the tree integral constants $K_\delta^{m-1}$ the combinatorial factors and the Pfaffian constant in (9) cost at most $c_0^{D_0}$ after division by $m!$ for an absolute $c_0$.
>
> **Proof.** The external choices cost at most $2^{D_0}$. Root at vertex 1. The outgoing leg towards the parent of each nonroot has at most $b_i$ choices, and the receiving leg can be any of the $D_0$ legs, which already specifies its vertex. Dropping restrictions gives at most $\prod_i b_i\,D_0^{m-1}$. Use $\prod_i b_i\le 2^{D_0}$, $D_0^{m-1}/m!\le e^{D_0}$ and $\max(1,K)^{D_0}$ for the Pfaffian. These estimates also cover $m=1$.
>
> **⟨2⟩2.** Fix $h\ge 4c_0$ (enlarge $c_0$ to at least one). Summing at order $m$ costs at most $K_\delta^{m-1} w^m$.
>
> **Proof.** Insert the incoming powers $h^{b_i}$ into (9) by substep 1. The independent sums of the resulting arity norms give $w^m$. There remains a reserve factor $4^{-D_0}$, which also absorbs any fixed polynomial in $D_0$ up to a constant.
>
> **⟨2⟩3 (QED).** Take $b_\delta$ small enough that the geometric series and its derivative converge.
>
> **Proof.** Sum substep 2. In a difference of two evaluations replace one input by its difference in turn and bound the other $m-1$ by the ball radius. The term $m=1$ has no tree integral cost, giving an absolute linear bound. Uniform sums of these multilinear expressions give analyticity. For parameter dependence on $Z$ use (2), its convergent local power series on compact subballs and the integrable bounds from §2, or integrate the Cauchy formula for the terms against those bounds.

**⟨1⟩4.** For data $\Pi W$ the torus tree expression equals the projection of the plane tree expression with only the remaining Pfaffian evaluated with $C^T$ on the lifts.

**Proof.** Apply the image formula (3) on the chosen tree and the character rule of (4) at its vertices.

> **⟨2⟩1.** Keep all offsets of each input in their original plane coordinates. Fix the base of vertex 1 and lift every other base along the tree.
>
> **Proof.** Using unreduced offsets implements exactly the signs of $\Pi$ by the field and contraction boundary conditions. Expand the tree lines only into their signed images from (3). There is a bijection between edge image choices and periods $\ell_i$ added to the bases, with $\ell_1=0$, since the edge differences $\ell_i-\ell_j$ determine the lifts on a tree. The sums and base integrations unfold to the plane.
>
> **⟨2⟩2.** All extra signs cancel before reduction of the output.
>
> **Proof.** For a vertex $i$ the tree image signs give $\xi(\ell_i)$ per incident tree leg. Changing the other torus contractions and surviving fields to the lifted bases gives that same factor per remaining leg, using the row and column signs in the Pfaffian. The power is $b_i$, even, term by term in the Pfaffian. Reducing the lifted output after reanchoring is exactly $\Pi$. Explicitly, if the $b>0$ surviving legs acquire periods $a_1,\ldots,a_b$, their reduction sign changes by $\prod_{i=2}^b\xi(a_i-a_1)=\prod_{i=1}^b\xi(a_i)$ since $b$ is even. This includes the sign of the new anchor. For a scalar there is no reduction.
>
> **⟨2⟩3 (QED).** This equality holds for the representing measures.
>
> **Proof.** Substeps 1–2 hold with any bounded test of the reduced external offsets and their reduction signs, before antisymmetrisation. Absolute integration follows from (9) and the lifted Pfaffian bound of §2. Reanchoring and signed permutation averaging commute with reduction because each list has even length.

**⟨1⟩5 (QED).** The comparison (8) holds.

**Proof.** Use step 4, then estimate the remaining difference by the interpolated bound of §2.

> **⟨2⟩1.** In the lifted expression one may bound the difference of Pfaffians by marking a single remaining pair.
>
> **Proof.** Interpolate as in §2 and integrate the derivative from zero to one. The derivative is the signed sum over pairs of the entry difference times the principal Pfaffian with those two indices removed, directly by the pairing expansion. The interpolation factors $t_{ij}$ have modulus at most one. For an empty Pfaffian the difference vanishes.
>
> **⟨2⟩2.** The marked displacement $z$ costs a factor $c_\delta (rd)^{-4}$ in (9) with an unweighted output.
>
> **Proof.** The minor has bound $(K\sqrt r)^{2(p-1)}$ for an original list of $2p$ legs, so an extra factor of $r$ must come from the marked entry. Use the last bound of (3) for the entry difference. The factor $(1+r|z|)^4$ is at most the product of the fourth-power weights on the unique tree path, including the endpoint and intermediate vertex diameters. At the same vertex use just that diameter. Apply step 2 with no other outgoing weight. This argument covers a line across a seam even when its lifted displacement is large.
>
> **⟨2⟩3 (QED).** Sum the bounds.
>
> **Proof.** The choices of a marked pair cost at most $D_0^2$, covered by the reserve in step 3. Apply steps 3–4 to substeps 1–2. In particular no expansion of all winding choices for the Pfaffian is used.

## 4. Localisation by smoothing external fields

**Inputs.** Plane kernels $K$ of (4), index 4 in (5), invariant under $\psi(x,t)\mapsto(-1)^x\psi(-x,t)$. Fix $h$ from §3, $0<r\le1$ and $R=\alpha r\le r_0$ with $\alpha\le1$. Write $\mathcal P_R K$ for substitution of $P_R\psi$ on all legs. Write the quadratic in the convention
$$
 \tfrac12\int dz\,\psi(z)\int M(dy)\psi(z-y),\qquad M(dy)=2K_2(d(-y)).
$$
The Fourier multiplier of the operator between the two fields is $\widehat M$. Let $J(K)$ denote its first Taylor jet on the two patches, and let $\mathcal Q_R(J)$ be the quadratic with multiplier $P_R^2 J$. Put $\mathcal R_R K=\mathcal P_R K-\mathcal Q_R(J(K))$.

**Output.** The jet is of the form in §2. There are constants $c_h<\infty$ and $\alpha_h>0$, independent of the scales, such that for $0<\alpha\le\alpha_h$,
$$
 \begin{split}
 |J(K)| &\le c_h\|K\|_{r,1,4},\\
 \|\mathcal R_R K\|_{R,h,4}&\le c_h\alpha\|K\|_{r,1,4},\\
 \|\mathcal P_R E\|_{R,h,0}&\le c_h\alpha^{-1}\|E\|_{r,1,0}
                     \quad\text{for arbitrary torus kernels }E .
 \end{split} \tag{10}
$$
Smoothing on the torus commutes with $\Pi$. The bare interaction and the plane operations preserve the required symmetry.

**⟨1⟩1.** There are precisely the two indicated possible coefficients of the first jet.

**Proof.** Translation by one Majorana position is built into (4). A quadratic has one momentum and its negative, hence no $0,\pi$ mixing. Antisymmetry gives $\widehat M(k,\omega)=-\widehat M(-k,-\omega)$ and thus zero values at both nodes. Staggered reflection gives $\widehat M(k,\omega)=\widehat M(\pi-k,\omega)$, so the time slopes agree and space slopes are opposite. Their moduli are bounded by $c\int |y|\,d|K_2|\le c r^{-1}|K_2|_{r,4}$. The bare interaction has this symmetry since the staggering exponent is $4x+6$ and reversing four fields is even. Each covariance in (2) is invariant by its symbol, as are the cutoffs. Changing variables in each connected expression thus preserves the symmetry, as does the indicated jet subtraction. All operations retain translations and even degree.

**⟨1⟩2.** For a plane kernel the crude arity bound is
$$
 |(\mathcal P_R K)_b|_{R,4}\le B_0^b |K_b|_{r,4}
 \tag{11}
$$
with absolute $B_0$. The same bound holds without weights on the torus.

**Proof.** The leg kernel on the plane is a sum of $e^{i\nu x}p_R(x,t)$, $\nu=0,\pi$, with $p_R(z)=R^2 p(Rz)$ for a fixed smooth rapidly decreasing function on $\mathbb R^2$, by Fourier inversion. For its derivatives of orders $j=0,1,2$ the absolute integral on $G$ with weight $(1+R|z|)^4$, also when evaluated at a fractional spatial translate with the weight centred there, is at most $c_j R^j$. Indeed bound by $c R^{2+j}(1+R|z|)^{-8}$ and sum and integrate, uniformly in the translate. An outgoing distance is at most the initial diameter plus the sum of leg displacements. Use the product of those weights as in §3 step 2. On the torus take the absolute integrals of the periodised leg kernels. Unfolding each convolution shows $\mathcal P_R\Pi=\Pi\mathcal P_R$ by the character rule.

**⟨1⟩3.** For arity four one can multiply the right side of (11) by $c\alpha$.

**Proof.** Use step 2 and exterior antisymmetry before integration over the four incoming offsets.

> **⟨2⟩1.** At a fixed base and fixed offsets, expand the four leg kernels into their two node terms. In each term keep the node phases unchanged and replace the centres of all four smooth envelopes by the common base. The resulting contribution is zero after antisymmetrisation.
>
> **Proof.** At least two of the four node labels coincide. After stripping off constant phases depending on the input offsets, those two output functions are identical. Their exterior product vanishes. This reasoning is before integrating the base and is valid for each set of input offsets separately.
>
> **⟨2⟩2.** With $D_y=\operatorname{diam}\{0,y_2,y_3,y_4\}$ the difference costs at most $c\alpha(1+rD_y)^4$ in the outgoing fourth-moment integral at fixed input offsets.
>
> **Proof.** For $RD_y\le1$, telescope the four envelope replacements. Integrate the derivative along each straight displacement in $\mathbb R^2$ using step 2, for a bound $c RD_y$ since all intermediate centres are within scaled distance one of the base. This is at most $c\alpha(1+rD_y)^4$. For $RD_y>1$, bound the terms separately by $c(1+RD_y)^4\le 16c\alpha^4(1+rD_y)^4$. In both cases the diameter weight is translation invariant, so one can integrate all leg displacements before reanchoring.
>
> **⟨2⟩3 (QED).** Integrate substep 2 against $d|K_4|$ and use substep 1.
>
> **Proof.** There are only sixteen node assignments and reanchoring costs one. Only one derivative gain is required here.

**⟨1⟩4.** For arity two after jet subtraction the bound is
$$
 |(\mathcal R_R K)_2|_{R,4}\le c\alpha^2 |K_2|_{r,4}.
$$

**Proof.** On each patch the smoothed multiplier is $P_R^2\widehat M$. The square cutoff has the same envelope estimates as in step 2, say with envelope $p'_R$ where the prime denotes a different function. After removing the node phase in the output, the inverse transform of the remainder integrates
$$
 e^{-i\nu y_x}\left[p'_R(z-y)-p'_R(z)+y\cdot\nabla p'_R(z)\right]
$$
against $M(dy)$. This is precisely subtraction of the constant (zero after integration) and the two linear terms. If $R|y|\le1$, Taylor's integral formula and step 2 give a fourth-moment integral bounded by $c(R|y|)^2$. Otherwise use $c((1+R|y|)^4+1+R|y|)$ by separate bounds. Both are at most $c'\alpha^2(1+r|y|)^4$. Reinsert the two phases and the factor $1/2$. This split for long displacements avoids a requirement for higher incoming moments.

**⟨1⟩5 (QED).** The three inequalities of (10) follow.

**Proof.** Use step 1 for the jet. At arities two and four the factors from changing scale in (5) are $\alpha^{-1}$ and $1$, so steps 3–4 give the required $\alpha$. For $b\ge6$ the bound in step 2 costs $\alpha^{-2}(h B_0\sqrt\alpha)^b\le(hB_0)^6\alpha$ after taking $hB_0\sqrt{\alpha_h}\le1$. For the torus use step 2 from $b=2$ on, which costs at most $(hB_0)^2\alpha^{-1}$. These bounds apply to the sum norm by arity.

## 5. Exact recursion with plane jets

**Inputs.** Sections 1–4. Take $r_j=r_0\delta^j$, $j\ge0$. On a torus with $r_0 d\ge1$ let $J_*$ be the largest index with $r_{J_*}d\ge1$. Thus
$$
 1\le r_{J_*}d<1/\delta .
 \tag{12}
$$
Run the plane recursion indefinitely. Denote the scalar and nonscalar outputs of §3 by $(f,K)$ on the plane and $(f^T,K^T)$ on the torus. The following definitions prescribe all updates, with the superscript $T$ indicating the chosen periods and character.

* For the high step use $(f_{-1},K)=\mathcal T_H(V)$ and $(f^T_{-1},K^T)=\mathcal T_{H^T}(\Pi V)$, $Z_{-1}=0$, and output index $i=0$.
* For a shell at $r=r_j$ use $(f_j,K)=\mathcal T_{G_r(Z_j)}(W_j)$ and $(f_j^T,K^T)=\mathcal T_{G_r^T(Z_j)}(\Pi W_j+E_j)$, with output index $i=j+1$. On the torus take $j<J_*$.
* In either case set $R=r_i$ and put
$$
 Z_i=Z_{i-1}+J(K),\qquad
 W_i=\mathcal R_R K,\qquad
 E_i=\mathcal P_R(K^T-\Pi K).
 \tag{13}
$$
Here $E_i$ is only on a torus. Define the Gaussian log density
$$
 U_r^T(Z)=\frac{1}{2A}\sum_{k,\omega}\log(1-\chi_r Z/D).
 \tag{14}
$$
The summand is zero off the cutoff, and the branch is the Taylor branch.

**Output.** As a formal series about $\lambda=0$ the log ratio in (T) is
$$
 \begin{split}
 &A\sum_{j=-1}^{J_*-1} f_j^T
   + A\sum_{i=0}^{J_*}\big[U_{r_i}^T(Z_i)-U_{r_i}^T(Z_{i-1})\big]
   + L_{\rm end}^T,\\
 &L_{\rm end}^T=\log\mathbb E_{C_{r_{J_*}}^T(Z_{J_*})}
                      \exp(\Pi W_{J_*}+E_{J_*}).
 \end{split} \tag{15}
$$
In particular, no torus derivative at a momentum absent from the grid is used.

**⟨1⟩1.** A covariance decomposition into a sum is implemented by integrating successively over independent Grassmann fields. A quadratic $\tfrac12\psi M\psi$ in the exponent changes a finite nonsingular covariance $C$ to $(C^{-1}-M)^{-1}$ and gives scalar $\det(1-CM)^{1/2}$ with value one at $M=0$.

**Proof.** Expand Wick pairings and colour each pair by its covariance summand for the first identity. For the second, take the top exterior coefficient against $\exp(-\tfrac12\psi C^{-1}\psi)$ and divide by its top coefficient. This gives covariance $C$ and its Wick rule by reduction to independent skew two-by-two blocks, where the normalised two-field coefficient is the off-diagonal entry of $C$. The added exponent replaces $C^{-1}$ by $C^{-1}-M$. The ratio of top coefficients is the ratio of Pfaffians of the two negative inverse matrices. Squaring gives the determinant and the constant fixes the branch. For a band covariance restrict to the Fourier subspace where the cutoff is nonzero, paired under momentum negation. No allowed momentum is its own negative, since $\omega=0$ is absent in antiperiodic time and $k=0,\pi$ are absent in antiperiodic space. The bilinear pairing there is nondegenerate, and the multiplier is invertible there, so the calculation applies in any basis for that subspace with the corresponding dual pairing.

**⟨1⟩2.** At each step the remaining covariance before the quadratic update is $C_R^T(Z_{i-1})$ and the remaining interaction can be replaced by $\mathcal P_R K^T$.

**Proof.** Initially split $D^{-1}=H+C_{r_0}(0)$. At a shell split by (2). Apply step 1 and §3 to the first summand. The field of the second summand has frequencies only where $P_R=1$. Substitution on each of its legs is therefore exact. The high field requires only the coefficientwise Wick rule of §1, since at a fixed order in (1) there are finitely many fields and all contractions are bounded for fixed periods.

**⟨1⟩3.** The quadratic removed at this step gives $A[U_R^T(Z_i)-U_R^T(Z_{i-1})]$ and changes the covariance to $C_R^T(Z_i)$.

**Proof.** By (13) and §4 step 2,
$$
 \mathcal P_R K^T=\Pi W_i+E_i+\Pi\mathcal Q_R(J(K)).
$$
The last multiplier on the remaining band is $J(K)$ since $P_R=1$ there. Apply step 1. In the convention $\psi(z)=A^{-1/2}\sum_p e^{ipz}\psi_p$, the covariance matrix is $C(p)\mathbf1_{p'=-p}$ and the quadratic matrix is $M(p')\mathbf1_{p=-p'}$. Thus their product $CM$ is diagonal with multiplier $\chi_R J(K)/(D-\chi_R Z_{i-1})$. Consequently $1-CM$ has multiplier $(1-\chi_R Z_i/D)/(1-\chi_R Z_{i-1}/D)$, giving (14) with the stated difference of logs. The inverse changes by the indicated jet. This calculation uses the same shift of inverse covariance on each torus.

**⟨1⟩4 (QED).** Formula (15) holds.

**Proof.** Iterate steps 2–3 starting with §1, retaining every connected scalar and every quadratic normalisation. At $J_*$ leave the last expectation intact. For an empty remaining band the expectation has just its scalar and the empty determinant is one. The zeroth-order interactions and jets vanish, so each log is the formal branch at one. Each coefficient of (13) has finite arity at fixed perturbative order by (1) and contraction, and the integrations are finite by §§2–4.

## 6. Uniform induction

**Inputs.** The recursion of §5, constants of §§2–4. Write
$$
 w_j=\|W_j\|_{r_j,h,4},\quad e_j=\|E_j\|_{r_j,h,0},
 \quad t_j=(r_j d)^{-4}.
$$
The last two quantities are used only for $0\le j\le J_*$. A bare constant $c$ below can depend on $r_0,h$ and the fixed cutoffs but is independent of $\delta$, periods and signs. A subscript $\delta$ allows dependence on the chosen ratio.

**Output.** For a fixed choice of cutoffs and $\delta$ independent of $s$ there exist $M_0,M_1,M_2<\infty$ and $\lambda_*>0$ such that throughout $|\lambda|<\lambda_*$,
$$
 \begin{split}
 w_j&\le M_0|\lambda|\,2^{-j},\qquad
 |Z_j|\le M_1|\lambda|\le z_*,\\
 e_j&\le M_2|\lambda|\,t_j,\\
 |f_j|&\le c_\delta|\lambda| r_j^2,\qquad
 |f_j^T-f_j|\le c_\delta|\lambda| r_j^2 t_j .
 \end{split} \tag{16}
$$
Use the scalar inequalities at available steps only, with $r_{-1}=1$, $t_{-1}=d^{-4}$ for the high step. The kernels, jets and scalar densities are analytic in $\lambda$. The plane kinetic increments from shells are absolutely summable.

**⟨1⟩1.** The high step satisfies
$$
 |f_{-1}|+w_0+|Z_0|\le c_{\rm in}|\lambda|,\qquad
 |f_{-1}^T-f_{-1}|+e_0\le c_{\rm in}|\lambda|d^{-4}
 \tag{17}
$$
on a fixed small disc.

**Proof.** The input (1) has only arity four and diameter three. Apply §3 at scale 1. For clarity about the order of choices, the outgoing norm at that step can have any fixed leg weight $a_0\ge1$ in place of 1. At order $m$ the extra factor is bounded by $a_0^{4m}$, absorbed by decreasing the initial disc. This applies to (8) too. Take $a_0\ge hB_0$ with $B_0$ of §4. Use (11) and the bounded scale change $r_0^{b/2-2}\le r_0^{-1}$, and the jet estimate of §4 step 1. For the smoothed jet itself the quadratic multiplier $P_{r_0}^2 J(K)$ has weighted integral in position at most $c r_0|J(K)|$ by the derivative estimate of §4 step 2. Thus (17) needs no small-ratio assumption on $r_0$ relative to $h$.

**⟨1⟩2.** Suppose $|Z_j|\le z_*$, $w_j+e_j\le b_\delta$ (omit $e_j$ beyond the torus steps), and $\delta\le\alpha_h$. At a shell the following bounds hold with a common enlarged $c$ and $c_\delta$:
$$
 \begin{split}
 w_{j+1}&\le (c\delta+c_\delta w_j)w_j,\\
 |Z_{j+1}-Z_j|+r_j^{-2}|f_j|&\le(c+c_\delta w_j)w_j,\\
 e_{j+1}&\le \delta^{-1}\big[(c+c_\delta(w_j+e_j))e_j
                                  +c_\delta t_j w_j\big],\\
 r_j^{-2}|f_j^T-f_j|&\le (c+c_\delta(w_j+e_j))e_j+c_\delta t_j w_j .
 \end{split} \tag{18}
$$

**Proof.** For the plane use (7) then the first two bounds of (10). On the torus first change the input from $\Pi W_j+E_j$ to $\Pi W_j$ at fixed covariance using the Lipschitz bound in §3. Next use (8), which compares precisely that covariance to the plane since both use $Z_j$. Project the nonscalar difference by the last bound of (10). There is no jet subtraction from the error. The terms linear in $w_j$ or in $e_j$ without a winding factor use only the absolute linear bound of §3. In particular a $\delta$-dependent tree integral never enters those coefficients.

**⟨1⟩3.** One can close (18) for arbitrarily many steps with the same constants.

**Proof.** First fix the ratio from the linear terms in step 2. Then use (17) to start the induction in the smaller ball.

> **⟨2⟩1.** Fix $\delta<\min(1/4,\alpha_h)$ so $c\delta\le1/4$ and $(c+1)\delta^3\le1/2$. Choose $b\le b_\delta$ with $c_\delta b\le1/4$.
>
> **Proof.** The constants $c,h,\alpha_h$ were fixed independently of $\delta$. Then $c_\delta$ is finite, by §§2–4.
>
> **⟨2⟩2.** Choose $M_0\ge c_{\rm in}$, $M_1\ge c_{\rm in}+2(c+1)M_0$ and $M_2\ge\max(c_{\rm in},2\delta^3 c_\delta M_0)$. Shrink the disc of (17) so $(M_0+M_2)\lambda_*\le b$ and $M_1\lambda_*\le z_*$. Then the first three bounds of (16) propagate.
>
> **Proof.** Initially use (17) and $r_0\le1$. Under the inductive bounds we have $t_j\le1$ and hence the ball condition. The first line of (18) contracts by at least a factor two, and summing the second from the initial step bounds all jets by $M_1|\lambda|$. Since $t_{j+1}=\delta^{-4}t_j$, the third gives
> $$
> e_{j+1}\le|\lambda|t_{j+1}\delta^3
>        \big[(c+1)M_2+c_\delta M_0\big]\le M_2|\lambda|t_{j+1}.
> $$
> This induction uses no terminal condition on the plane.
>
> **⟨2⟩3 (QED).** All induced kernels are analytic and $\sum_{j\ge0}|Z_{j+1}-Z_j|\le 2(c+1)M_0|\lambda|$.
>
> **Proof.** Use the second line of (18) with substep 2. The bounds put the input at every finite step inside the convergence region of §3. Composition and the bounded linear operations in §4 give analyticity. If needed take a smaller open disc so every ball inequality is strict.

**⟨1⟩4 (QED).** Inequalities (16) hold.

**Proof.** Apply step 3 to the scalar lines of (18) and use (17). The constants work simultaneously for both time signs, the two space signs in the three traces and all periods satisfying the scale conditions.

## 7. Scalar comparison and terminal block

**Inputs.** Sections 5–6 and fixed $s>0$, $u=s,2s$. Constants indexed by $s$ may also depend on all the fixed choices of §6. Let $U_r(Z)$ be (14) with the normalised sum replaced by the plane Fourier integral, including the factor $1/2$. Ignore the two points of measure zero. Define
$$
 D_j^{\rm sc}=U_{r_j}(Z_j)-U_{r_{j+1}}(Z_j),\qquad
 D_j^{T,\rm sc}=U_{r_j}^T(Z_j)-U_{r_{j+1}}^T(Z_j).
$$

**Output.** The function
$$
 B(\lambda)=f_{-1}+\sum_{j\ge0}\big(f_j+D_j^{\rm sc}\big)
 \tag{19}
$$
is analytic on the disc of §6 and gives (T).

**⟨1⟩1.** The entire Gaussian sum in (15), divided by $A$, equals
$$
 \sum_{j=0}^{J_*-1}D_j^{T,\rm sc}+U_{r_{J_*}}^T(Z_{J_*}).
 \tag{20}
$$

**Proof.** Group equal jets in the two finite sums in (15) and use $U_{r_0}^T(0)=0$. This grouping removes the angular singularity at the nodes from each shell comparison.

**⟨1⟩2.** On the plane for every $j\ge0$, and on the torus for $j<J_*$,
$$
 |D_j^{\rm sc}|\le c_\delta|\lambda| r_j^2,\qquad
 |D_j^{T,\rm sc}-D_j^{\rm sc}|
 \le c_\delta|\lambda| r_j^2(r_j d)^{-4}.
 \tag{21}
$$

**Proof.** The difference of the log symbols with the same $Z_j$ vanishes for radius $\le\delta r_j$ and outside radius $2r_j$ in both patches. In rescaled coordinates it is smooth with every fixed derivative bounded by $c_{\delta,M}|Z_j|$, by (2), the jet bound and the convergent logarithm on $|\,\chi_r Z_j/D\,|\le1/2$. Its inverse transform is bounded by $c_{\delta,M}|\lambda|r_j^2(1+r_j|z|)^{-M}$ by integration by parts. The plane integral is the value at zero. The normalised grid sum is the signed periodisation at zero by unfolding Fourier coefficients as in §2. Sum the nonzero images with $M=6$. This handles the Gaussian normalisation in periodic time as well.

**⟨1⟩3.** For $r=r_{J_*}$, both $A U_r^T(Z_{J_*})$ and $L_{\rm end}^T$ are analytic and bounded by $c_s|\lambda|$ on a common sufficiently small disc independent of $n$.

**Proof.** Use (12) to evaluate the last expectation directly in a uniformly finite exterior algebra.

> **⟨2⟩1.** The remaining covariance has at most $m_s<\infty$ Fourier modes, and its symbol is bounded by $c_s/r$.
>
> **Proof.** We have $A/d^2=\max(L,\beta)/d\le c_s$, so (12) bounds $(1+Lr)(1+\beta r)$ by a constant depending on $s$. This controls the number of grid points in the two supports. In NS the spatial distance from either node is at least $\pi/L$. For periodic space the time grid has $|\omega|\ge\pi/\beta$, including at each spatial zero. In either case the distance in the patches is at least $\pi/\max(L,\beta)\ge c_s' r$ for a positive $c_s'$ by (12). Apply the denominator bound of §2. The same count, $|\chi_r Z_{J_*}/D|\le c|Z_{J_*}|$ and $|Z_{J_*}|\le M_1|\lambda|$ give the claimed bound on $A U_r^T$.
>
> **⟨2⟩2.** The last expectation in (15) differs from one by at most $c_s|\lambda|$.
>
> **Proof.** Use independent exterior generators $\theta_p$ for the remaining grid labels $p=(k,\omega)$, with
> $$
> \psi(z)=\sqrt r\sum_p e^{ipz}\theta_p,\qquad
> \mathbb E(\theta_p\theta_{p'})=\mathbf1_{p'=-p}\,
>              C_r(Z_{J_*})(p)/(Ar).
> $$
> This gives the prescribed covariance. Each pairing entry is bounded by $c_s$ since $Ar^2\ge1$. Use the sum of absolute coefficients in the ordered exterior basis, a submultiplicative norm by the multiplication rule. There are no terms of degree greater than $m_s$. For $W=\Pi W_{J_*}+E_{J_*}$ its exterior norm is at most
> $$
> A\sum_{2\le b\le m_s} m_s^b r^{b/2}|W_b|_{r,0}
> \le c_s Ar^2\|W\|_{r,h,0}\le c_s'|\lambda|
> $$
> by (12) and (16). Wick evaluation is bounded in this finite-dimensional norm by the maximum over $2p\le m_s$ of the number of pairings times $c_s^p$, including the scalar. Apply the exponential series to the nonscalar interaction.
>
> **⟨2⟩3 (QED).** The claimed log bounds hold.
>
> **Proof.** Take the coupling disc small enough that the error in substep 2 is below $1/2$, and use the analytic logarithm there. No diagonalisation of an interacting block is required.

**⟨1⟩4.** Formula (19) is independent of aspect ratio and spin structure, and (15) differs from $A B(\lambda)$ by at most $C_s|\lambda|$ on this disc.

**Proof.** Sum the plane and comparison estimates of §6 and step 2, using (20) for the normalisations.

> **⟨2⟩1.** The plane sum converges normally and its missing tail from $J_*$ costs $O_s(|\lambda|)$ after multiplication by $A$.
>
> **Proof.** Use (16), (21) and $\sum_{j\ge J_*}r_j^2=r_{J_*}^2/(1-\delta^2)$. Equation (12) bounds $A r_{J_*}^2$. The plane recursion has no $s,n$ or sign input. All terms vanish at $\lambda=0$.
>
> **⟨2⟩2.** The accumulated comparison errors cost $O_s(|\lambda|)$.
>
> **Proof.** For the high term use (17) and $A d^{-4}\le c_s$ for $d\ge1$. For the other terms use (16), (21) and
> $$
> A\sum_{j=0}^{J_*-1}r_j^2(r_j d)^{-4}
>   =\frac{A}{d^2}\sum_{j=0}^{J_*-1}(r_j d)^{-2}
>   \le \frac{A/d^2}{1-\delta^2}.
> $$
> In the last bound start at the smallest retained radius and sum backwards. It also covers an empty sum.
>
> **⟨2⟩3 (QED).** The comparison follows.
>
> **Proof.** Combine substeps 1–2 and steps 1 and 3. Every determinant contribution is in (20), including the last term there.

**⟨1⟩5 (QED).** The full complex statement (T) follows with a nonvanishing trace on the disc.

**Proof.** Fix $s$, use the universal $r_0,\chi,h,\delta$ chosen as in §§2–6, take $\lambda_s>0$ within the discs of §6 and step 3 simultaneously for the two values of $u$, then choose even $N_s\ge2$ so $r_0\min(4,s)N_s\ge1$. Choose $C_s$ to dominate the bounds in step 4 for both $u$ and all three spin structures. For each allowed $n$ the right side of (15) is analytic on this disc by §§3–6 and step 3. Its exponential and the finite matrix trace ratio have identical Taylor coefficients by §§1 and 5, so they agree on the disc by analytic uniqueness. The exponential has no zeros. The right side vanishes at zero and is therefore the desired branch. Apply step 4.

## 8. The uniform gap

**Inputs.** PR111.5, and PR111.2 and PR111.4 of the [companion study](ising-quartic.md), with $D_n(h_\lambda)=n(S_n(\lambda)-e_n)$ and $e_n$ the lowest energy in $\mathrm{NS}_+$. The coupling is real.

**Output PR111.6.** For every $0<g<\pi/4$ there is $\lambda_0(g)>0$ such that for every real $|\lambda|\le\lambda_0(g)$ and every even $n\ge2$ the operator $D_n(h_\lambda)$ on the four punctures together has a simple zero in $\mathrm{NS}_+$, and all its other eigenvalues are at least $g$. The bottoms of the other three punctures are bounded above uniformly in $n$ and $\lambda$. No uniform $g>\pi/4$ is possible, already at $\lambda=0$.

**⟨1⟩1.** $B(\lambda)$ is real for real $|\lambda|<\lambda_s$.

**Proof.** For real $\lambda$ the traces are real, since $S_n(\lambda)$ and $P$ are commuting Hermitian matrices. By PR111.5 they do not vanish on the segment from zero, so their ratios to the free values stay positive and the logarithm from zero is real. Take imaginary parts in (T). Then $A|\operatorname{Im}B(\lambda)|\le C_s|\lambda|$ for all even $n\ge N_s$, and $A=4un^2$ is unbounded.

**⟨1⟩2.** The inputs of PR111.4 hold.

**Proof.** Fix $g$ and then $s\ge s_0(g)$ as there. PR111.5 at this $s$ gives (T) at $u=s$ and $2s$ for the three traces, with $un\cdot4n=A$. Step 1 gives the reality of $B$.

**⟨1⟩3.** The claim holds for all even $n\ge n_0$, with some $n_0$ depending on $g$.

**Proof.** Apply PR111.4.

**⟨1⟩4.** At $\lambda=0$ every even $n\ge2$ has a simple zero in $\mathrm{NS}_+$ and all other joint levels above $\pi/4$.

**Proof.** By PR95 (13) the two R bottoms are $2n\tan(\pi/8n)>\pi/4$. The lowest NS increment is $4n\sin(\pi/4n)\ge8\sin(\pi/8)>\pi/4$, since $x^{-1}\sin x$ decreases on $(0,\pi/8]$. Every other level adds further nonnegative increments, and the zero of $\mathrm{NS}_+$ is simple because all NS increments are positive.

**⟨1⟩QED.**

**Proof.** Only finitely many even $n<n_0$ remain. For each of them the ordered eigenvalues in each puncture are continuous in $\lambda$. By step 4 the claim, with the upper bounds on the bottoms, holds at that size for small $|\lambda|$. Shrink $\lambda_0(g)$ finitely often and use step 3. The last sentence of the Output follows from $2n\tan(\pi/8n)\to\pi/4$.

## Scope

This is stability of one family in which a symmetry forbids a quadratic mass term. It is not an interacting version of the [repair theorem](../../PLAN.md#small-implies-near). The aspect ratio $s$ is fixed before the coupling interval, and the constants may degenerate as $s\to0$ or $s\to\infty$. So the heat bound of PR1 for small $s$ is not proved here, nor are preparation (I), the energy modes (II), the wave test (III), an effective speed or any refinement map. No value of $\lambda_0(g)$ is computed. The [companion study](ising-quartic.md#references) lists the nearest published results.
