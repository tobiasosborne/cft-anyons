# Can one tune a single mass for every small even Ising interaction?

*20 December 2026. PR112, by GPT-6.3 Astra.*

**Short answer.** Yes, for the three selected traces. One analytic mass correction works on a ball of densities of any fixed range. The Gaussian comparison in the crossover window costs $C_X n^{-\theta}e^{C_X u}$, small even for $u$ up to a sufficiently small multiple of $\log n$. One real bulk density works throughout, including on the massive side and at short scaled times.

[PR111.5](ising-trace.md) supplies the expansion used below. The new conclusions are the tuning (A) in §6, the window (B) and fixed-temperature corollary in §8, the massive estimate (C) in §9 and the heat estimate (D) in §10. Sections 1–8 stand alone. The bulk density in §8 admits a small correction away from criticality. Section 9 fixes this freedom once for all four conclusions.

## 1. Densities, traces and kernels

**Inputs.** Use the site $Y=u^2$ of [PR95 §4](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width), (11) at stencil parameter one, and [PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring). Below $u>0$ denotes scaled inverse temperature. Fix $k\ge2$ and let $E_k$ be the real space of trace-zero Hermitian even words in the first $4k$ Majoranas, with operator norm $|p|$. Write $B_\rho$ for its open ball about zero. Use the same norm on the complexification. Set
$$
 h=h_0+p,\quad S_n(h_0)=-i\sum_{x=0}^{L-1}\gamma_x\gamma_{x+1},\quad
 w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3),\quad
 q_0=\gamma_0\gamma_1\gamma_2\gamma_3 .
$$
Here $n\ge2k$ is even, $L=4n$, $\beta=un$, $A=L\beta$ and $d=\min(L,\beta)$. Use $\gamma_{x+L}=\varepsilon\gamma_x$ and parity $P$ of [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components). The ring energy $S_n(h_0+p)$ is $S_n(h_0)$ plus the sum of the $n$ translates of $p$ by multiples of four Majorana positions, each translate carrying the seam signs of this rule, as in PR108 §1. Write
$$
 F_\sigma(\beta;h)=\operatorname{Tr}_\varepsilon(U_\eta e^{-\beta S_n(h)}),
 \qquad U_A=1,\quad U_P=P,\qquad
 \sigma=(\varepsilon,\eta)\in\Sigma=\{(-,A),(-,P),(+,A)\}.
$$
The omitted R trace with parity inserted can be nonzero.

Use [PR111.5 §1](ising-trace.md#1-free-expansion) for $G=\mathbb Z\times\mathbb R$, $z=(x,t)$, $|z|=|x|+|t|$, the periods $\Lambda$, character $\xi(aL,b\beta)=\varepsilon^a\tau^b$ ($\tau=-1$ for A, $+1$ for P), measures, midpoint convention and Fourier inversion $e^{i(k'x+\omega t)}$. The momentum measure is $dk'\,d\omega/(2\pi)^2$ or $A^{-1}\sum$ over $e^{ik'L}=\varepsilon$, $e^{i\omega\beta}=\tau$. Use the scalar free inverse covariance $(i\omega+4\sin k')/2$ on the whole grid.

**Kernel convention.** In [PR111.5 §3](ising-trace.md#3-kernels-and-one-connected-integration), (4)–(5), carry the class $c=x\bmod4$ of the first field. Thus the anchor is integrated over all $z$ with coefficient $W_{b,c}(dy_2\cdots dy_b)$ on $\prod_i\psi(z+y_i)$, $y_1=0$. All arities $b$ are positive and even. Define
$$
 |W_b|_{r,l}=\sum_{c=0}^3\int(1+r\,\operatorname{diam}\{y_i\})^l\,d|W_{b,c}|,
 \qquad \|W\|_{r,h',l}=\sum_b(h')^b r^{b/2-2}|W_b|_{r,l}.
 \tag{1}
$$
Use $l=4$ on the plane, $l=0$ on the torus. Include $r^{-2}|f|$ for a scalar $f$ per unit area, averaged over the four root classes. As there, $\Pi$ reduces offsets with the individual signs $\xi$ and preserves scalars. Use antisymmetrised measures, with no arity factorial.

**Output PR112.1.** The Taylor series at zero of $F_\sigma(\beta;h)/F_\sigma(\beta;h_0)$ is the free Wick evaluation of $\exp\Pi V$, where $V$ is minus the density $p$ in Grassmann fields translated once per cell and integrated in time. For every fixed $h'$,
$\|V\|_{1,h',4}\le C_{k,h'}|p|$. Projection, reanchoring and antisymmetrisation cost at most one in the indicated norms.

**⟨1⟩1.** Each ordered Clifford monomial has coefficient bounded by $|p|$.

**Proof.** The trace-orthogonality argument of [PR111.1 §1 ⟨1⟩1](ising-quartic.md#1-the-interaction-and-its-exact-symmetries) applies to any support in the $4k$ generators. Each product is unitary, so its coefficient is a normalised trace against a unitary. There are fewer than $2^{4k}$ terms of arities $2,\ldots,4k$, each of diameter at most $4k$. Even products are products of bilinears, so the signed translation rule of PR108 §1 applies term by term.

**⟨1⟩2.** The three kernel operations have the stated norm bounds.

**Proof.** With fixed offsets, moving the first field by $y_i$ sends $c$ to $c+y_{i,x}\bmod4$. This is a permutation and preserves the diameter. More generally the pushforward on the joint class and offset space cannot increase total variation. The reduction signs are those of PR111.5 (4), since $4\mid L$ and shifting an even list by a period costs sign one. Average the signed permutations. These facts and step 1 give the norm bound.

**⟨1⟩3 (QED).** The free expansion holds for complex $p$.

**Proof.** PR111.5 §1 ⟨1⟩1–3 apply unchanged to these free seams, signs and grids, including strict positivity of the three free traces. Iterate the matrix integral equation as in its ⟨1⟩4. Each vertex is even, so symmetrising the vertex times gives $1/m!$ at order $m$. Equal times of distinct vertices form a null set. All indices within one vertex are distinct modulo $L$, so no jump ambiguity remains. Each ordered integral is multilinear in its vertex inputs.

## 2. Two flavours and a complex mass

**Inputs.** Fix the cutoffs of [PR111.5 §2](ising-trace.md#2-scales-and-covariance-bounds) with $8r_0<\pi/2$. In the two patches $k'=\nu+q$, $\nu=0,\pi$, use $\chi_r=\chi((q,\omega)/r)$, $P_r=\chi_{2r}$, and write
$$
 D=(i\omega I+4\sin q\,\sigma_3)/2,\quad \sigma_3=\operatorname{diag}(1,-1),
 \quad Z=i\omega a+qb+i m J,\quad
 J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 [Z]_r=\|a\|+\|b\|+|m|/r .
 \tag{2}
$$
The matrices $a,b$ are complex symmetric. Call them the slopes. A matrix symbol $B$ gives the kernel
$$
 \sum_{\nu,\nu'}e^{i\nu x-i\nu' x'}\int
 e^{i(q(x-x')+\omega(t-t'))} B_{\nu\nu'}(q,\omega)\,d\lambda(q,\omega)
 \tag{3}
$$
with the plane or grid measure of §1, counting the offset once. The two grids coincide in offset. The high field $H$ is the full scalar free covariance times $1-\chi_{r_0}$, retaining all other momenta.

For $0<\delta<1/4$, $r\le r_0$, use
$$
 C_r(Z)=\chi_r(D-\chi_r Z)^{-1},\qquad
 G_r(Z)=C_r(Z)-C_{\delta r}(Z).
 \tag{4}
$$
Define $G_r$ to be zero on $|(q,\omega)|\le\delta r$ **before** evaluating either inverse. The same rule will apply to shell differences of log symbols. Choose a small absolute $z_*>0$. For complex shells assume
$\|a\|+\|b\|\le 2z_*$ and $|m|\le2z_*\delta r$.
For torus shells require $\delta rd\ge1$, for $H$ require $r_0d\ge1$ and use scale one.

**Order of constants.** Fix cutoffs and $z_*$ first. Fix the absolute Pfaffian constant $K_0$ below large enough also for the absolute Fourier bounds specified in step 4. Then fix the leg weight $h'$ in §3 and the ratio $\delta$ in §5. Constants denoted $c$ before that choice are independent of $\delta$, and $c_\delta$ may depend on it. After §5 write $C$ for constants depending only on these choices and $k$. Choose the mass disc width $\lambda$, the transverse radius $\epsilon$, the stopping constant $H_0$ and the working ball in that order in §6, allowing final decreases of the ball for the connected terminal estimates in §§9–10. All precede $X,n,u$ and are independent of depth and of the value of the tuned mass.

**Output PR112.2.** For $C=G_r(Z)$ or $H$, its grid kernel $C^T$ and $z,z'$ on any lifts, one has
$$
\begin{split}
 C^T(z,z')&=\sum_{\ell\in\Lambda}\xi(\ell)C(z,z'+\ell),\\
 |C(z,z')|&\le c_{\delta,M}r(1+r|z-z'|)^{-M},\\
 \sup_z\int (1+r|z-z'|)^4 |C(z,z')|\,dz'&\le c_\delta/r,\\
 |C^T(z,z')-C(z,z')|&\le c_\delta r(rd)^{-4}(1+r|z-z'|)^4 .
\end{split} \tag{5}
$$
The integral bound holds unweighted on the torus. Every principal Pfaffian on $2l$ indices of the interpolated covariance $(1-t)C+tC^T$, entries multiplied by scalar products of arbitrary real unit vectors, is at most $(K_0\sqrt r)^{2l}$ in modulus for $0\le t\le1$. The kernels are skew. For real jet coefficients,
$$
 \overline{C(z,z')}=-C(\bar z,\bar z'),\qquad \bar z=(x,-t).
 \tag{6}
$$
Skewness and (6) hold also for the real terminal covariance wherever defined. The real inverse estimate (7) and the extra grid hypotheses for a terminal Pfaffian bound are in step 4.

**⟨1⟩1.** On $s=|(q,\omega)|\ge\delta r$ in the patches, $\|\chi_R Z D^{-1}\|\le1/2$ for $R=r,\delta r$ and sufficiently small $z_*$.

**Proof.** The sine bound gives $\|D^{-1}\|\le c/s$. Apply the hypotheses in (2). In particular $G_r$ is smooth across the inner boundary, where the two cutoffs agree to all orders. On rescaling by $r$, $r G_r$ has bounded derivatives of each fixed order with constants depending on $\delta$. Skewness follows from $B(-q,-\omega)^t=-B(q,\omega)$ for the symbols. For real coefficients $\overline{B(-q,\omega)}=-B(q,\omega)$, giving (6) by the real node phases. The full scalar high multiplier obeys the corresponding identities with $k'$.

**⟨1⟩2.** Equation (5) holds.

**Proof.** For each matrix entry integrate by parts in (3) using step 1. Sum the four bounds. The phases are periodic under $L$, so unfolding gives the grid coefficients and the image formula. Integrate with $M=8$ and sum the images for the unweighted torus integral. For $|z-z'|<d/2$ sum nonzero images with $M=6$, using distance at least $d(|a|+|b|)/2$ for image $(aL,b\beta)$. Otherwise bound each kernel by $c_\delta r$ by separated summation. For $H$ use PR111.5 §2 ⟨1⟩2 / ⟨2⟩2–3 and ⟨1⟩3 unchanged, with the same midpoint and periods.

**⟨1⟩3.** The Pfaffian constant is independent of $\delta$.

**Proof.** On dyadic annuli of radius $s$ down to $\delta r$ the multiplier has norm at most $c/s$, and the plane measure or normalised count is at most $cs^2$ since $sd\gtrsim1$. Thus the sum of absolute Fourier masses of the four entries is at most $cr$. Split each entry into two square roots of its modulus and a phase, adding the phases in (3) on the appropriate sides. Take the direct sum over entries. PR111.5 §2 ⟨1⟩4 / ⟨2⟩1 applies unchanged to these Gram lists, including tensoring by the unit vectors. Use its ⟨1⟩4–5 for the unchanged high field and the Pfaffian subset expansion for interpolation.

**⟨1⟩4 (QED).** The same absolute Pfaffian constant can be reserved for a real $C_r(Z)$ on the plane or on a grid with $rd\ge1$ and either $|\omega|\ge\pi/d$ throughout or $|m|d\ge1$.

**Proof.** For real coefficients and small slopes,
$$
 \|(D-\chi_r Z)^{-1}\|\le C/(s+\chi_r|m|).
 \tag{7}
$$
Indeed $2\sin q\,\sigma_3-i\chi_r m J$ is Hermitian with square $(4\sin^2q+\chi_r^2 m^2)I$. Adding $i\omega I/2$ gives the bound before the slopes, which cost at most $2z_*s$. On the plane sum the annuli of step 3 to zero. On the grids the annulus count need not hold below $1/d$. In the first case use step 3 down to the last occupied annulus. In the second the disc $s\le1/d$ has normalised count at most $C/d^2$, $\chi_r=1$ and inverse norm at most $Cd$. Apply step 3's Gram argument and allow its interpolation factor in $K_0$. Steps 1–3 give the shell and high assertions.

## 3. Connected integration with four anchor classes

**Inputs.** Let $C$ be a skew covariance with the bounds of §2 at scale $r$, invariant under joint time translations and joint shifts by four. Require the torus kernel to transform by $\xi$ in each variable. Use (1) with $l=4$ on the plane and $l=0$ on the torus. Write
$$
 (f,K)=\mathcal T_C(W)=\log\mathbb E_C\exp W(\psi+\zeta)
$$
for the connected coefficients contracting $\zeta$, with scalar per unit area. Fix the base of vertex 1 successively at $(c,0)$, $0\le c<4$. For an output field list record the first surviving field's class and all offsets from it, summing over root classes. For a scalar average over root classes.

**Output PR112.3.** There is $h'\ge1$ independent of $\delta$ such that with $w=\|W\|_{r,h',l}\le b_\delta$ for some $b_\delta>0$ the connected series converges after Pfaffian grouping and
$$
 \|\mathcal T_C(W)\|_{r,1,l}\le(c+c_\delta w)w,\qquad
 \|\mathcal T_{C^T}(\Pi W)-\Pi\mathcal T_C(W)\|_{r,1,0}
 \le c_\delta(rd)^{-4}\|W\|_{r,h',4}.
 \tag{8}
$$
The first bound includes the torus version. The map has Lipschitz constant $c+c_\delta b$ on the ball of radius $b\le b_\delta$. The second uses the full pair of plane and grid hypotheses. The first alone needs just the Pfaffian and tree integral bounds in that space. The maps are holomorphic for the complex inputs of §§1–2. Reality for Hermitian data means $\overline{W_{b,c}}=(-1)^{b/2}\mathfrak t_*W_{b,c}$, where $\mathfrak t$ reflects all times, including signed reduction on the torus. This holds for $V$ and is preserved by integration with (6), with real scalar.

**⟨1⟩1.** The connected rule is the tree rule of PR111.5 §3 ⟨1⟩1.

**Proof.** That combinatorial identity uses only labelled even vertices and skew pairings, unchanged here. Select external legs and a spanning tree of disjoint internal leg pairs. For $m$ vertices include $1/m!$ and the Wick sign. Each tree line carries $C$. Average the remaining Pfaffian with entries multiplied by the minimum of independent uniform edge numbers on the tree path, one on the diagonal of vertex labels. The path matrix is a Gram matrix of real unit vectors by the connectivity indicators in that step. The prescription for roots follows by integrating the common translation in $4\mathbb Z\times\mathbb R$. At fixed relative positions translating to the new anchor has unit Jacobian. For no external leg the four classes have equal volume $A/4$ on the torus.

**⟨1⟩2.** For fixed choices with $b$ outgoing legs and input arities $b_i$, put $D_0=\sum_i b_i$ and $l'=(D_0-b)/2$. The bound before the combinatorial sums and $1/m!$ is
$$
 r^{b/2-2}(c_\delta/r)^{m-1}(K_0\sqrt r)^{2(l'-m+1)}
             \prod_i |W_{b_i}|_{r,l}.
 \tag{9}
$$

**Proof.** Fix the input classes and offsets, then integrate bases from leaves to root. Each nonroot base restricted to its class costs at most the unrestricted integral bound uniform in the parent endpoint. The outgoing diameter is bounded by the sum of input diameters and tree line lengths, so use the product of their fourth-moment weights on the plane. On the torus use no weights. Take the Pfaffian supremum of §2. Sum the class integrals independently, which gives exactly the class sums in (1). The root average costs at most one. The total scale power is $D_0/2-2m$.

**⟨1⟩3.** The first bound and Lipschitz assertion follow.

**Proof.** PR111.5 §3 ⟨1⟩3 / ⟨2⟩1–2 count the identical choices in (9). In particular $2^{D_0}$ external choices and at most $\prod_i b_i\,D_0^{m-1}$ tree assignments, divided by $m!$ and including the Pfaffian constant, cost at most $c_1^{D_0}$. Take $h'\ge4\max(1,c_1)$. This leaves $4^{-D_0}$ in reserve. The series is dominated order by order by $c_\delta^{m-1}w^m$. Replace one vertex in turn for the difference estimate. The linear term has no tree factor. Take $b_\delta$ strictly inside convergence. Compact subballs give holomorphic sums by the analytic annular multipliers and their integrable derivative bounds in §2. This also proves the first assertion for a single space.

**⟨1⟩4.** For projected plane data the tree lines unfold with all classes unchanged.

**Proof.** Use unrestricted lifts of the input offsets. Expand just the tree lines by (5). As in PR111.5 §3 ⟨1⟩4 / ⟨2⟩1–2, the edge periods determine unique vertex periods with root period zero. The classes are unchanged since $4\mid L$, and joint shifts by periods preserve the plane kernel. At each vertex the tree signs and the changes of signs of all remaining legs multiply to $\xi(\ell_i)^{b_i}=1$. Reduction after moving to the output anchor includes its sign since the surviving list is even. This proves equality against any test of the reduced offsets and the new class. The lifted integrals converge by (9). Only the remaining Pfaffian is now evaluated with the torus covariance on the lifts.

**⟨1⟩5.** The second estimate of (8) holds.

**Proof.** Interpolate this last Pfaffian as in §2. Its derivative marks one pair and leaves a principal minor. Equation (5) for that pair replaces the missing $r$ and supplies $(rd)^{-4}$. The displacement weight is bounded by the product of input diameter weights and line weights along its tree path, using only the vertex diameter for a loop. No output weight is needed. Apply step 2 and absorb at most $D_0^2$ choices by step 3. This is the marked-pair argument of PR111.5 §3 ⟨1⟩5, with uniform endpoint bounds.

**⟨1⟩6 (QED).** Reality is preserved.

**Proof.** Reversal of $b$ distinct Majoranas on taking the adjoint costs $(-1)^{b/2}$. This gives the stated rule on the bare coefficients. Each contracted pair contributes a further minus under conjugation and time reflection by (6). The product sign is $(-1)^{D_0/2+l'}=(-1)^{b/2}$. Reflection preserves the measures on bases, with the same boundary characters on reduction. Apply steps 1–5.

## 4. Localisation on the two patches

**Inputs.** Take a plane $K$ with finite norm (1) at $r,1,4$ for $0<r\le1$. For its quadratic write $\frac12\int dz\,\psi(z)\int M_c(dy)\psi(z-y)$ with $M_c(dy)=2K_{2,c}(d(-y))$. Define
$$
 M_{\nu\nu'}(q,\omega)=\tfrac14\sum_c e^{i(\nu'-\nu)c}
       \int e^{-i((\nu'+q)y_x+\omega y_t)} M_c(dy).
 \tag{10}
$$
Let $\mathcal J K$ be the constant and linear Taylor terms of this matrix at zero. For $R=\lambda r\le r_0$, $\lambda\le1$, substitute $P_R\psi$ on every leg by $\mathcal P_R$. Let $\mathcal Q_R(Z)$ be the quadratic built by (3) with symbol $P_R^2 Z$ and the factor $1/2$. Put $\mathcal R_R K=\mathcal P_R K-\mathcal Q_R(\mathcal J K)$.

**Output PR112.4.** The jet has form (2), real in the sense of real $a,b,m$ for inputs satisfying §3 reality. The operations preserve that reality and $\mathcal P_R\Pi=\Pi\mathcal P_R$ on the respective spaces. For some $\lambda_0>0$ independent of $\delta$ and $0<\lambda\le\lambda_0$,
$$
\begin{split}
 [\mathcal J K]_r&\le c\|K\|_{r,1,4},\qquad \mathcal J\mathcal R_R K=0,\\
 \|\mathcal R_R K\|_{R,h',4}&\le c\lambda\|K\|_{r,1,4},\\
 \|\mathcal P_R E\|_{R,h',0}&\le c\lambda^{-1}\|E\|_{r,1,0}
                 \quad\text{for arbitrary torus }E .
\end{split} \tag{11}
$$
If $W$ has zero jet and has been smoothed to the two patches at $r\le r_0$, the shell integration of $W_2$ alone under §§2–3 produces zero jet and no arity above two.

**⟨1⟩1.** The smoothed quadratic has symbol $P_R^2 M$ in (3).

**Proof.** Apply its middle operator to a plane wave with momentum $\nu'+q$. The coefficient relative to the output wave $\nu+q$ is its class Fourier coefficient (10). The other shifts are multiples of $\pi/2$. Since $8R<\pi/2$, the two outer cutoffs keep only the shifts between $0,\pi$ at identical offset. This also inverts (10) on the retained bands, by the four-class Fourier sum. The envelope cutoff is scalar there. The same calculation holds on each grid.

**⟨1⟩2.** The jet and the first line of (11) have the stated properties.

**Proof.** Antisymmetry gives $M(q,\omega)^t=-M(-q,-\omega)$, so the constant is skew and both derivatives are symmetric. Section 3 reality gives $\overline{M(q,\omega)}=-M(-q,\omega)$ by (10), hence real coefficients in (2). The bound follows from $2\sum_c\int(r^{-1}+|y|)\,d|K_{2,c}|$. Since $P_R=1$ near zero, subtraction kills the whole jet. Reality is preserved by the real time-even leg cutoffs and by (3) for the jet.

**⟨1⟩3.** Smoothing costs at most $B^b$ in the arity measures from $(r,l)$ to $(R,l)$, with an additional factor $c\lambda$ at arity four on the plane.

**Proof.** PR111.5 §4 ⟨1⟩2 uses only the individual convolution kernels. Their two envelopes are $R^2 p'(Rz)$ times node phases, with $p'$ fixed and rapidly decreasing. Derivatives of order $j\le2$ of the envelope have weighted absolute integral at most $c_j R^j$ also for fractional spatial translates, by the same summation of $(1+R|z|)^{-8}$. Integrate the leg displacements before reanchoring, bounding the diameter weight by the product of the original and displacement weights. Use §1 step 2 to sum over classes. Unfolding the signed leg convolutions preserves these classes modulo periods and gives the projection identity. At arity four PR111.5 §4 ⟨1⟩3 / ⟨2⟩1–2 applies unchanged at each fixed base and offsets. Moving all smooth centres to the base while retaining node phases gives a repeated output function among four legs of two flavours, hence zero after antisymmetrisation. At incoming diameter $D_y$ the change costs $cRD_y$ for $RD_y\le1$ and $c(1+RD_y)^4$ otherwise. Both are bounded by $c\lambda(1+rD_y)^4$.

**⟨1⟩4.** At arity two after subtraction the outgoing measure norm is at most $c\lambda^2|K_2|_{r,4}$.

**Proof.** Invert (10) as in step 1 with $P_R^2$. For incoming displacement $y$ and outgoing difference $z$, after extracting phases of modulus one, the envelope for each entry is
$$
 p''_R(z-y)-p''_R(z)+y\cdot\nabla p''_R(z)
$$
where $p''_R$ is the inverse transform of the single square cutoff. The second term subtracts the possibly nonzero constant. The derivative bounds of step 3 give weighted integral $c(R|y|)^2$ for $R|y|\le1$ by Taylor's formula and $c((1+R|y|)^4+1+R|y|)$ otherwise. Both cost at most $c\lambda^2(1+r|y|)^4$. Sum the finitely many classes and entries.

**⟨1⟩5.** The norm bounds in (11) follow.

**Proof.** Multiply the gains at arities two and four by $\lambda^{-1}$ and one respectively and by the fixed leg weights. For $b\ge6$ use $\lambda^{-2}(h' B\sqrt\lambda)^b\le(h' B)^6\lambda$ when $h' B\sqrt{\lambda_0}\le1$. On the torus begin the same crude bound at $b=2$.

**⟨1⟩6 (QED).** A pure quadratic of zero jet as specified regenerates no jet.

**Proof.** A connected graph on $m$ quadratic vertices uses at least $m-1$ pairs, leaving at most two legs. For two legs it is a path since every vertex has degree at most two. A path of positive length has a shell line at the external folded offset, since every vertex preserves that offset between the two low patches and the shell has only those patches. Its multiplier vanishes in the inner hole. This follows also by composing the two-point operators along the path, with absolutely integrable relative kernels by (5) and (1). The single vertex has zero jet by assumption. Sum by §3 within its convergence ball and use steps 1–5.

## 5. The plane flow and the torus error

**Inputs.** Let $r_j=r_0\delta^j$, $j\ge0$. Use $Z_{-1}=0$ and require $r_0 d\ge1$ for any torus flow. At the high step set $(f_{-1},K)=\mathcal T_H(V)$ and $(f^T_{-1},K^T)=\mathcal T_{H^T}(\Pi V)$, with output index $i=0$. At shell $j\ge0$ use
$$
 (f_j,K)=\mathcal T_{G_{r_j}(Z_j)}(W_j),\qquad
 (f_j^T,K^T)=\mathcal T_{G^T_{r_j}(Z_j)}(\Pi W_j+E_j),\qquad i=j+1 .
$$
In either case set
$$
 Z_i=Z_{i-1}+\mathcal J K=(a_i,b_i,m_i),\qquad
 W_i=\mathcal R_{r_i}K,\qquad E_i=\mathcal P_{r_i}(K^T-\Pi K).
 \tag{12}
$$
Run a shell only under §2's complex bounds on $Z_j$ and on the torus only when $r_{j+1}d\ge1$. Write
$$
 \mathfrak w_j=\|W_j\|_{r_j,h',4},\quad v_j=\|(W_j)_{\ge4}\|_{r_j,h',4},
 \quad e_j=\|E_j\|_{r_j,h',0},\quad t_j=(r_jd)^{-4}.
$$
Here $p_{\ge4}$ denotes the Clifford projection to degrees at least four.

**Output PR112.5.** There are a fixed $\delta$, a ball about zero in the complex density space and a constant $C$ such that at every reached index,
$$
\begin{split}
 \mathfrak w_j&\le C|p|2^{-j},\qquad v_j\le C|p_{\ge4}|2^{-j},\qquad
 e_j\le C|p|2^{-j}t_j,\qquad \|a_j\|+\|b_j\|\le C|p|,\\
 [Z_{j+1}-Z_j]_{r_j}&\le C |p_{\ge4}|2^{-j},\\
 |f_j|&\le C|p|r_j^2 2^{-j},\qquad
 |f_j^T-f_j|\le C|p|r_j^2 2^{-j}t_j .
\end{split} \tag{13}
$$
Read the first line at $j\ge0$ and the second and third lines at executed shells. The last line holds for the high step with $r_{-1}=1$. The maps are holomorphic on the open domains of execution and preserve §3 reality. Every $W_j$ has zero jet.

**⟨1⟩1.** On a fixed high-step ball,
$$
 |f_{-1}|+[Z_0]_{r_0}+\mathfrak w_0\le c_{\rm in}|p|,\quad
 v_0\le c_{\rm in}|p_{\ge4}|,\quad
 |f_{-1}^T-f_{-1}|+e_0\le c_{\rm in}|p|d^{-4}.
 \tag{14}
$$

**Proof.** Apply §§1–3 at scale one. Any fixed output leg weight $h_1\ge h' B$ costs at most $h_1^{4km}$ at order $m$ and is absorbed by shrinking the input ball. The marked-pair estimate has the same reserve. Use §4 step 3 and $r_0^{b/2-2}\le r_0^{-1}$, with no small-ratio condition. The smoothed jet has weighted quadratic measure at most $c(|m_0|+r_0(\|a_0\|+\|b_0\|))$ by the square cutoff and its first derivatives. A connected graph of quadratics has at most two surviving legs, including for $H$ with all momenta. Compare to the purely quadratic input by the Lipschitz bound, enlarging the input ball for this estimate by the fixed projection norm before shrinking it.

**⟨1⟩2.** For $\delta\le\lambda_0$ and $\mathfrak w_j+e_j\le b_\delta$ (omit the torus terms off the torus), one has
$$
\begin{split}
 \mathfrak w_{j+1}&\le(c\delta+c_\delta \mathfrak w_j)\mathfrak w_j,\qquad
 v_{j+1}\le(c\delta+c_\delta \mathfrak w_j)v_j,\\
 [Z_{j+1}-Z_j]_{r_j}&\le(c+c_\delta \mathfrak w_j)v_j,\qquad
 r_j^{-2}|f_j|\le(c+c_\delta \mathfrak w_j)\mathfrak w_j,\\
 B_j&=(c+c_\delta(\mathfrak w_j+e_j))e_j+c_\delta t_j \mathfrak w_j,\qquad
 e_{j+1}\le\delta^{-1}B_j,\quad r_j^{-2}|f_j^T-f_j|\le B_j .
\end{split} \tag{15}
$$

**Proof.** Apply (8) and (11). The jet and the arities above two can be estimated by changing $W_j$ to its quadratic part at the **same** covariance, by §4 step 6 and the zero jet from (12). This gives $v_j$ in both places. On the torus first change $\Pi W_j+E_j$ to $\Pi W_j$ by the Lipschitz estimate, then use (8). No jet is removed from this error. Enlarge $c$ to include the fixed smoothing constants. Only the linear no-tree bound occurs in $c$.

**⟨1⟩3.** A fixed ratio closes the simultaneous induction.

> **⟨2⟩1.** Choose $\delta<\min(1/4,\lambda_0)$ with $c\delta\le1/4$ and $2(c+1)\delta^3\le1/2$. Then choose $b\le b_\delta$ with $c_\delta b\le1/4$.
>
> **Proof.** The constants in the first two conditions were fixed before $\delta$. The constants of §3 are finite for the resulting ratio.
>
> **⟨2⟩2.** Choose $M\ge c_{\rm in}$ and $M'\ge\max(c_{\rm in},4\delta^3 c_\delta M)$. On a ball with $(M+M')|p|<b$, $\mathfrak w_j,v_j,e_j$ satisfy the first three estimates of (13) with constants $M,M,M'$ respectively.
>
> **Proof.** Start by (14). At each reached torus scale $t_j\le1$, so (15) applies. Both plane norms contract by at least a factor two. Dividing the bound for $e_{j+1}$ by $|p|2^{-j-1}t_{j+1}$ for $p\ne0$ gives at most $2\delta^3((c+1)M'+c_\delta M)\le M'$. At $p=0$ all terms vanish.
>
> **⟨2⟩3 (QED).** The scalar, increment and slope estimates hold.
>
> **Proof.** Insert substep 2 into (15), sum the slope increments from (14) and use $|p_{\ge4}|\le C_k|p|$. Shrink the ball so the slopes are below $z_*$. Only the mass restriction can stop the plane induction.

**⟨1⟩4 (QED).** Equations (13) and the assertions about these maps hold uniformly in the number of steps.

**Proof.** Use steps 1–3 and compose the holomorphic maps of §§3–4. Their reality assertions apply at each step by (6). The zero jet and patch support follow from (11) and (12).

## 6. The analytic tuning

**Inputs.** Use §5. In this section $\lambda$ is the width of the mass discs. It is unrelated to the smoothing ratio $\lambda$ of §4, which §5 fixed as $\delta$. For a direction $v$ let $m^{(1)}(v)$ be the coefficient of $iJ$ at zero in (10) after leaving two fields of the single plane vertex $V(v)$ and contracting the others by the full free covariance at midpoint. Define $Z^\#(p)=(a(p),b(p),\alpha(p)c_*(p))$.

**Output PR112.6 (A).** On a neighbourhood larger than the working ball $B_\rho$, namely the product of $|v|<\epsilon$ and the high-step $s$-disc in the splitting $p=v+sw_1$ of step 2, there are real analytic $c_*,a,b,\alpha$ with
$$
\begin{split}
 c_*(0)&=0,\qquad c_*(p+t w_1)=c_*(p)+t,\qquad
 dc_*(0)[v]=m^{(1)}(v)/m^{(1)}(w_1),\\
 |c_*|+\|a\|+\|b\|&\le C|p|,\qquad |\alpha+1|\le1/4,\qquad
 m^{(1)}(w_1)=-1,\qquad dc_*(0)[q_0]=8/(3\pi).
\end{split} \tag{16}
$$
The translation law holds when both arguments are in the ball. The slopes are real symmetric. They and $\alpha$ depend only on $p-c_*(p)w_1$, which belongs to the larger domain for $p\in B_\rho$. The tuned density is the unique translate in this product running forever within §2's shell bounds. There is a fixed $H_0\ge1$ such that for every $j$ with $r_j\ge H_0|c_*(p)|$ the flow reaches $j$ and
$$
 [Z_j-Z^\#(p)]_{r_j}\le C\big(|p|2^{-j}+|c_*(p)|\big)\le C\min(|p|,2^{-j}).
 \tag{17}
$$
These finite flows are holomorphic on connected open sets linking $p$ to zero.

**⟨1⟩1.** For a quadratic input the first-order mass is read directly from the vertex. In particular $\partial_s m_0(s w_1)|_{s=0}=-1$.

**Proof.** At first order the only two-leg output of a quadratic is the uncontracted term. In the exponent $iB\psi_x\psi_y$ once per cell contributes $B((-1)^y-(-1)^x)/4$ to the mass by antisymmetrising in (10). For $w_1$ both terms have $B=1$ and even $x$, odd $y$. The same substitution gives diagonal entries $-\sin(\nu+q)$ for this pair of bonds, hence spatial slope $-\sigma_3$.

**⟨1⟩2.** Choose a fixed bounded real linear splitting $p=v+s w_1$ with $v$ in a complement of $\mathbb R w_1$, complexified. There exist $\lambda>0$, $\epsilon>0$ and holomorphic inverses $s=S_j(v,z)$ for $m_j(v+s w_1)=z$ on
$$
 |v|<\epsilon,\qquad |z|<2\lambda r_j,
 \qquad |\partial_z S_j+1|\le1/8.
 \tag{18}
$$
Their images in $(v,s)$ are nested. At each level the whole image admits the next shell.

> **⟨2⟩1.** The high-step inverse exists with $|\partial_z S_0+1|\le1/32$.
>
> **Proof.** By step 1 and (14), on small complex product balls $|\partial_s m_0+1|$ can be made less than $1/64$. Iterate $s\mapsto s+m_0(v+s w_1)-z$ on a closed $s$ disc inside the ball of §5, first fixing the disc, then choosing $0<2\lambda< z_*\delta$ and $|v|<\epsilon$ small enough to map it strictly inside itself. The iterates converge geometrically, locally uniformly, to a holomorphic inverse. Its derivative is the reciprocal of $\partial_s m_0$. The fixed point is unique in the disc.
>
> **⟨2⟩2.** On (18) the next mass has the form $z+g_j(v,z)$ with
> $$
> |g_j|\le C|v|2^{-j}r_j,\qquad
> |\partial_z g_j|\le C |v|2^{-j}/\lambda\quad (|z|\le\lambda r_j)
> $$
> where the restriction is needed only for the derivative.
>
> **Proof.** The slopes obey §5 and $2\lambda<z_*\delta$. Apply (13) on the chart, using $p_{\ge4}=v_{\ge4}$, then the Cauchy estimate inside the doubled disc. Neither constant uses $\epsilon$ or the depth.
>
> **⟨2⟩3.** The next inverse exists with image in $|z|<\lambda r_j$ of the preceding chart.
>
> **Proof.** Decrease $\epsilon$ once so that $C\epsilon/\lambda$ in both estimates of substep 2 is below $1/100$ and $2\delta+C\epsilon/\lambda<1$. For $|z'|<2\lambda r_{j+1}$ iterate $z=z'-g_j(v,z)$ on $|z|\le\lambda r_j$. This is a strict contraction into the interior. Compose the resulting holomorphic inverse with $S_j$. The new derivative multiplies the old one at the preimage by $(1+\partial_z g_j)^{-1}$.
>
> **⟨2⟩4 (QED).** All charts satisfy (18).
>
> **Proof.** Along any inverse path the sum of the derivative errors of the factors relative to one is at most $2\sum_{j\ge0}C\epsilon 2^{-j}/\lambda$. A product of $1+d_i$ differs from one by at most $\exp(\sum|d_i|)-1$. With the initial $1/32$ bound this gives (18), decreasing $\epsilon$ further if needed. The induction uses only the fixed high ball and the smaller transverse radius.

**⟨1⟩3.** The unique infinite small trajectory has $s=s_*(v)$ holomorphic, with
$$
 |S_j(v,0)-s_*(v)|+|m_j(v+s_*(v)w_1)|\le C|v|2^{-j}r_j .
 \tag{19}
$$

> **⟨2⟩1.** The centres converge with this bound on their tails.
>
> **Proof.** For $z'=0$ in step 2 / ⟨2⟩3 the preimage has modulus at most $C|v|2^{-j}r_j$. Use (18) and sum geometrically. Uniform convergence gives a holomorphic limit, zero at $v=0$.
>
> **⟨2⟩2.** Each chart contains $|s-s_*(v)|<\lambda r_j$ after a uniform decrease of $\epsilon$.
>
> **Proof.** The map $S_j(v,z)-S_j(v,0)+z$ vanishes at zero and has derivative bounded by $1/8$. Thus the equation $S_j(v,z)=s$ for $|s-S_j(v,0)|\le5\lambda r_j/4$ is solved by contraction on $|z|\le3\lambda r_j/2$. Apply substep 1. The inverse has Lipschitz constant at most $8/7$ by integrating (18) along chords. This proves (19) and allows every shell at the limit.
>
> **⟨2⟩3 (QED).** Every small infinite trajectory is this one.
>
> **Proof.** For such a trajectory $m_j\to0$ by §2's mass restriction. Summing the increments of (13) backwards gives $|m_j|\le C|v|2^{-j}r_j<\lambda r_j$. It therefore belongs to every chart by high uniqueness and the unique inverses on the smaller discs in step 2. At fixed $v$ their diameters in $s$ tend to zero by (18).

**⟨1⟩4.** Put $c_*(p)=s-s_*(v)$. At $s=s_*(v)$ let $a,b$ be the limiting slopes and let $\alpha=\lim_j\partial_s m_j$. These limits are holomorphic in $v$, and (17) holds.

> **⟨2⟩1.** The limits have tails $O(|v|2^{-j})$ with constants allowed to depend on $\lambda$.
>
> **Proof.** Use (13) for slopes and Cauchy's estimate on the $s$ discs in step 3 for the derivative of each mass increment. Sum the geometric bounds. The reciprocal derivative in (18) gives $|\alpha+1|\le1/4$. The limits are real for real data by §5 and uniqueness of the inverses under conjugation in the Hermitian real form.
>
> **⟨2⟩2.** Take $H_0\ge4/\lambda$ and $|c_*|\le r_j/H_0$. Then along the segment from $s_*(v)$ to $s$ one has
> $$
> \|\partial_s(a_j,b_j)\|+|\partial_s^2 m_j|
> \le C\left(1+|v|\sum_{i<j}2^{-i}/r_i\right)
> \le C(1+|v|2^{-j}/r_j).
> $$
>
> **Proof.** Apply Cauchy's estimate on discs of radius $\lambda r_i/2$ about the segment to the increments in (13). Their suprema are $C|v|2^{-i}$ for slopes and $C|v|2^{-i}r_i$ for mass. Use a closed product neighbourhood strictly inside the ball of (14) to bound the corresponding high-step derivatives. Sum backwards using $2\delta<1$.
>
> **⟨2⟩3 (QED).** Equation (17) follows.
>
> **Proof.** Taylor expand the mass once, using (19), substep 1 for the derivative tail and substep 2 for the remainder. For the slopes use just the first derivative and the tail. Here $|c_*|\le C|p|$ by holomorphy and vanishing at zero, $|v|\le C|p|$, and $|c_*|\le r_j/H_0\le C2^{-j}$. The high-step terms cost $C(|c_*|+|c_*|^2/r_j)\le C'|c_*|$. In the terms carrying $|v|2^{-j}$ use $|c_*|/r_j\le1/H_0$.

**⟨1⟩5.** The derivative in (16) is the stated single-vertex quotient.

> **⟨2⟩1.** At first order the accumulated jet through level $j$ is the single-vertex jet for the full free covariance minus $C_{r_j}(0)$.
>
> **Proof.** Differentiate (12) at zero. Covariance derivatives multiply zero interactions. The high step starts the assertion. A further contraction uses only frequencies where every earlier smoothing is one, also on a neighbourhood of zero for the external jet. A removed quadratic contributes only its already counted jet or a scalar. Colouring each contracted pair by its step therefore gives the Wick rule with covariance $H+\sum_{i<j}G_{r_i}(0)$.
>
> **⟨2⟩2 (QED).** The differential of $c_*$ is as claimed.
>
> **Proof.** The remaining free low covariance has absolute Fourier integral $O(r_j)$ by §2 step 4. Each bare monomial has finitely many pairings at fixed offsets, so $dm_j(0)\to m^{(1)}$, with $w_1$ value $-1$ by step 1. For a transverse $v$ apply (19) to $tv$, divide by $|t|$ and take $t\to0$. This gives
> $$
> |dm_j(0)[v+ds_*(0)[v]w_1]|\le C|v|2^{-j}r_j .
> $$
> Take $j\to\infty$ and use $c_*(v+s w_1)=s-s_*(v)$ on the direct sum.

**⟨1⟩6.** The value on $q_0$ in (16) holds.

**Proof.** For positive integer $l$ the plane equal-time pair at separation $l$ to the right is $-i d_l$ with $d_l=(1-(-1)^l)/(\pi l)$. Integrate the midpoint free multiplier in $\omega$ to get $\operatorname{sgn}(\sin k')$, then take the Fourier coefficient at $-l$. In the vertex $-\psi_0\psi_1\psi_2\psi_3$, the adjacent contractions leave pairs $(2,3),(0,3),(0,1)$ with coefficient $i d_1$, and $(0,3)$ contracted leaves $(1,2)$ with $i d_3$. The distance-two terms vanish. Step 1 gives $m^{(1)}(q_0)=-(3d_1-d_3)/2$.

**⟨1⟩7 (QED).** The domain, translation and uniqueness assertions hold.

**Proof.** The chart images in (18) are open connected sets containing zero by the nonzero derivative and $S_j(0,0)=0$. Step 3 includes the entire segment of step 4 in each required chart. The splitting fixes $v$ under translations by $w_1$. Thus only $c_*$ changes, by the amount translated. Steps 3–6 give (16) and the unique small tuning. First restrict to a ball in the product neighbourhood, then take $\rho$ smaller so every corrected input stays in that ball and $H_0|c_*|\le r_0$ on $B_\rho$. All bounds use only the fixed choices.

## 7. A common scalar and an exact last integral

**Inputs.** Use real $p\in B_\rho$. For a real jet of small slopes set
$$
 L_r(Z)=\tfrac12\log\frac{\det(D-\chi_r Z)}{\det D},\quad
 U_r^T(Z)=\int L_r(Z)\,d\lambda_T,\quad
 G_\sigma(Z;n,u)=F_\sigma(\beta;h_0)\exp(AU_{r_0}^T(Z)).
 \tag{20}
$$
Integrate over the single offset patch of (3), put zero outside support, and use the log continuous from zero jet. For two jets define $\Delta_r(Z,Z')=L_r(Z)-L_r(Z')$. Denote by $D_j^{\rm sc}$ and $D_j^{T,\rm sc}$ the plane integral and grid sum respectively, with their normalised measures, of
$$
 \Delta_{r_j}(Z_j,Z^\#)-\Delta_{r_{j+1}}(Z_j,Z^\#).
 \tag{21}
$$
The plane stop $I$ is the last index with $r_I\ge H_0|c_*|$, or infinity at $c_*=0$. Put
$$
 \mathcal B(p)= f_{-1}+\sum_{0\le j<I}(f_j+D_j^{\rm sc})+B_{\rm last}(p).
 \tag{22}
$$
In §§7–8 allow any one real function $B_{\rm last}$, zero at $I=\infty$ and bounded at finite $I$ by $C_{\rm last}r_I^2 2^{-I}$, with a fixed constant depending only on $k$ and the fixed choices. Zero suffices there. Section 9 specifies the function for simultaneous use. Use $b_n(p)=\mathcal B(p)$ at every size.

On a torus with $r_0 d\ge1$ let $J_d$ be the last index with $r_{J_d}d\ge1$. Stop at $j_*=\min(I,J_d)$ and write $r=r_{j_*}$, $W^T=\Pi W_{j_*}+E_{j_*}$ and
$$
 T_{\rm end}=\mathbb E_{C_r^T(Z_{j_*})}\exp W^T .
$$

**Output PR112.7.** The Gaussian trace is positive and equals the free trace times the product of the determinant ratios over pairs $(q,\omega)\sim(-q,-\omega)$. The real density (22) converges absolutely. There is a real $R_{\rm pre}$ with
$$
\begin{split}
 \frac{F_\sigma(\beta;h_0+p)}
      {G_\sigma(Z^\#;n,u)\exp(A\mathcal B(p))}
 &=\exp\left(R_{\rm pre}+ A\int\Delta_r(Z_{j_*},Z^\#)\,d\lambda_T
       - A\left[\sum_{j_*\le j<I}(f_j+D_j^{\rm sc})+B_{\rm last}\right]\right)
       T_{\rm end},\\
 |R_{\rm pre}|&\le C A r^2 2^{-j_*}(rd)^{-4},\qquad
 |f_j|+|D_j^{\rm sc}|\le C r_j^2 2^{-j}\quad(0\le j<I).
\end{split} \tag{23}
$$
No smallness or positivity of $T_{\rm end}$ is assumed here.

**⟨1⟩1.** The branch in (20) gives the claimed product and positivity.

**Proof.** Write $D-\chi_r Z=i\omega T+H'$ with $T=I/2-\chi_r a>0$ and $H'=2\sin q\,\sigma_3-\chi_r(qb+i mJ)$. The Hermitian matrix $H'$ has opposite-sign eigenvalues unless $q=\chi_r m=0$, when it vanishes. This follows by the square computation of §2 step 4 and the small slope bound. Thus the determinant has real part $\det H'-\omega^2\det T<0$ off the excluded origin. The ratio to $\det D<0$ is in the open right half-plane. It is unchanged by simultaneous negation by skew transpose and conjugates under $\omega\mapsto-\omega$. The grids have both symmetries and no fixed point of simultaneous negation on the patches. Sum principal logs and use positivity in §1.

**⟨1⟩2.** For $j<I$ one has
$$
 |D_j^{\rm sc}|\le C r_j^2 2^{-j},\qquad
 |D_j^{T,\rm sc}-D_j^{\rm sc}|\le C r_j^2 2^{-j}t_j
 \quad(j<j_* \text{ for the second bound}).
 \tag{24}
$$

**Proof.** The difference in (21) vanishes inside $\delta r_j$ and outside $2r_j$. On the annulus both jets and their segment satisfy §2 step 1 by (18), (16) and $H_0\ge4/\lambda$. With the matched jet held fixed between cutoffs, the log can there be defined by the convergent matrix trace series for $\log(I-\chi_R ZD^{-1})$. Differentiate on rescaling by $r_j$ and integrate the first jet derivative along the segment. Every fixed rescaled derivative of (21) is bounded by $C_{\delta,M}[Z_j-Z^\#]_{r_j}\le C_M 2^{-j}$ by (17), with the constant term measured in units of $r_j$. The inverse transform therefore costs $C_M r_j^2 2^{-j}(1+r_j|z|)^{-M}$. The plane value is at zero and the grid value is the signed periodisation there by unfolding. Sum nonzero images with $M=6$. The bounds on $f_j$ and reality follow from §5 and step 1. This proves convergence of (22).

**⟨1⟩3.** Near zero, at any fixed number $l$ of available shells, the formal trace ratio to $F_\sigma(\beta;h_0)$ is
$$
 \exp\left(A\sum_{j=-1}^{l-1} f_j^T+
     A\sum_{j=0}^{l-1}\big[U_{r_j}^T(Z_j)-U_{r_{j+1}}^T(Z_j)\big]\right)
 \exp(A U_{r_l}^T(Z_l))\,\mathbb E_{C_{r_l}^T(Z_l)}
                 \exp(\Pi W_l+E_l).
 \tag{25}
$$

> **⟨2⟩1.** Each step leaves the remaining interaction $\mathcal P_{r_i}K^T$ before the quadratic update.
>
> **Proof.** The Wick colouring identity of PR111.5 §5 ⟨1⟩1 uses only skewness and so applies unchanged. Split the high covariance off the free one, then each shell off the current covariance by (4). In the hole the two inverses agree as formal series on the finite grid. Apply §3. Every remaining leg is supported where $P_{r_i}=1$. The formal coefficients have finite arity by §1, and all integrated contractions exist by §§2–5.
>
> **⟨2⟩2.** The change of Gaussian at index $i$ gives the factor $\exp(A[U_{r_i}^T(Z_i)-U_{r_i}^T(Z_{i-1})])$ and the new covariance $C_{r_i}^T(Z_i)$.
>
> **Proof.** By (12) the removed term is $\Pi\mathcal Q_{r_i}(\mathcal J K)$, whose multiplier on the remaining band is $\mathcal J K$. PR111.5 §5 ⟨1⟩1's finite skew change of Gaussian applies unchanged on the subspace $\chi_{r_i}\ne0$ paired under negation, with the two flavours at each label. With the $A^{-1/2}$ Fourier basis the covariance has blocks $C(p')$ in row $p'$ and column $-p'$, and the exponent matrix has block $\mathcal J K(p')$ in row $-p'$ and column $p'$. Hence the determinant in that identity uses
> $$
> I-\chi_{r_i}(D-\chi_{r_i} Z_{i-1})^{-1}\mathcal J K
> =(D-\chi_{r_i}Z_{i-1})^{-1}(D-\chi_{r_i} Z_i).
> $$
> The inverse covariance shifts by $-\mathcal J K$. The square root takes value one at zero perturbation. This calculation needs no commutation of matrices. The convention is that of PR111.5 §5: the weight $e^{-\frac12\psi^{\mathsf T}A\psi}$ has covariance $\mathbb E(\psi\psi^{\mathsf T})=A^{-1}$, and the covariance and the jet quadratic are both written with the kernel convention (3).
>
> **⟨2⟩3 (QED).** Iterating gives (25).
>
> **Proof.** Start by §1, retaining every connected scalar. Group the two occurrences of each equal jet before evaluating the Gaussian sum. The initial jet is zero and the last occurs once.

**⟨1⟩4.** Identity (25) holds at each real endpoint $p$ with $l=j_*$.

> **⟨2⟩1.** Hold $l,n,u,\sigma$ fixed. The first exponential is holomorphic on the connected complex chart of §6 step 2 for $l$.
>
> **Proof.** All previous steps are admissible by nesting. Use (13) and the annular construction of step 2 for the differences at each $Z_j$ alone.
>
> **⟨2⟩2.** The remaining product has a holomorphic continuation throughout that chart.
>
> **Proof.** On the finite support of $\chi_{r_l}$ with the dual pairing of step 3 / ⟨2⟩2, take the top exterior coefficient of
> $$
> \exp\big(-\tfrac12\psi(C_{r_l}^T(0)^{-1}-Z_l)\psi+\Pi W_l+E_l\big)
> $$
> divided by the free top coefficient. This gives the terminal product near zero by PR111.5 §5 ⟨1⟩1 before division by the changed normalisation. It is polynomial in the restricted interaction and inverse form, so no inverse poles obstruct continuation. The coefficients are holomorphic by (13) and finite Fourier evaluation. Only degrees up to the band dimension contribute. The empty band gives one.
>
> **⟨2⟩3 (QED).** This continuation equals the finite matrix trace ratio and evaluates to (25) at $p$.
>
> **Proof.** Use the matching Taylor series of step 3 and analytic uniqueness on the chart. At the real endpoint the terminal covariance exists by (7). The top-coefficient ratio of the Gaussian alone equals $\exp(AU_{r_l}^T(Z_l))$ by continuity along real jets from zero, using step 1. Divide by this nonzero ratio to recover the normalised expectation. No interacting logarithm has been continued.

**⟨1⟩5 (QED).** The comparison (23) holds.

**Proof.** In (25) subtract $AU_{r_0}^T(Z^\#)$ by telescoping the same jet down to $r$. Subtract (22) and put in $R_{\rm pre}$ exactly the differences $A(f_j^T-f_j)$ for $-1\le j<j_*$ and $A(D_j^{T,\rm sc}-D_j^{\rm sc})$ for $0\le j<j_*$. Apply (13) and (24). The sequence $r_j^2 2^{-j}(r_jd)^{-4}$ decreases by the factor $2\delta^2$ going backwards, and $d^{-4}$ is bounded by a constant times its value at $j_*$. This proves (23), including an empty shell sum.

## 8. The window

**Inputs.** Take (22)–(23) with any allowed $B_{\rm last}$. Put
$$
 \theta=\frac{\log 2}{\log(1/\delta)}\in(0,\tfrac12),\qquad
 y=n|c_*(p)|,\qquad
 \mathcal E_\sigma=\log F_\sigma(un;h_0+p)-A\mathcal B(p)-\log G_\sigma(Z^\#;n,u).
$$
Use the real logarithm when the trace is positive.

**Output PR112.8 (B).** For every $X\ge0$ one may take $C_X=C(1+X)^2$, $\kappa_X=\theta/(2C_X)$, and an even $N_X$ depending only on $k,X$ and the fixed choices. For real $p\in B_\rho$, $y\le X$, even $n\ge N_X$, $\sigma\in\Sigma$ and
$4\le u\le\kappa_X\log n$, the trace is positive and
$$
 |\mathcal E_\sigma|\le C_X n^{-\theta}e^{C_X u}
                   \le C_X n^{-\theta/2}.
 \tag{26}
$$
This includes $u\ge4$ with $u\log u\le\kappa_X\log n$. No coupling radius depends on $X$.

**⟨1⟩1.** With $Q=1+X$ the stop of §7 satisfies
$$
 1/4\le nr\le C Q,\qquad A r^2\le C uQ^2,\qquad
 2^{-j_*}=(r/r_0)^\theta\le C Q^\theta n^{-\theta}.
 \tag{27}
$$

**Proof.** Here $d=4n$. The last scale is the last $r_j\ge\max(1/d,H_0|c_*|)$. Its radius is less than this maximum divided by $\delta$. Use (23). In particular the preterminal error and the entire plane tail there, multiplied by area, cost at most $C uQ^2 2^{-j_*}$ by geometric summation, including the allowed last correction.

**⟨1⟩2.** There are $M\le C u Q^2$ terminal Fourier labels including flavours. Write $s_i$ for the decreasing singular values of the matrix of the terminal covariance in the $A^{-1/2}$ Fourier basis. Then
$$
 s_i\le C u Q^2/(r i),\qquad 1\le i\le M .
 \tag{28}
$$

**Proof.** Each time frequency has at most $C(1+Lr)\le C Q$ labels. There are at most $C(1+\beta r)\le C uQ$ frequencies. Up to the permutation by negation the matrix is block diagonal, so (7) bounds each block by $C/|\omega|$ for nonzero frequency. The $l$-th nonzero frequency in order of modulus has $|\omega|\ge c l/\beta$ counting both signs. The zero frequency occurs only in NS, where $|q|\ge\pi/L$ and its block is bounded by $CL\le C\beta$. Thus the ordered list is dominated by groups of $C Q$ entries of size $C\beta/l$ starting at $l=1$, after enlarging $C$. Use $\beta r\le C uQ$.

**⟨1⟩3.** For any $2l$ terminal point fields, including arbitrary repetitions,
$$
 |\mathbb E(\psi(z_1)\cdots\psi(z_{2l}))|
 \le r^l \exp(CuQ^2).
 \tag{29}
$$

**Proof.** Each evaluation row has norm $\sqrt{M/A}\le C r$ by the actual count $M\le C(1+Lr)(1+\beta r)\le CAr^2$. The pairing matrix is the evaluation matrix times the Fourier covariance times the transpose of the evaluation matrix. Take its determinant on the top exterior power. The two evaluation factors cost at most $(Cr)^{4l}$ by the product of row norms. The middle factor costs at most $\prod_{i=1}^{2l}s_i$, by diagonalising in singular vector bases. For $2l>M$ it vanishes. Take the square root using the Pfaffian identity of PR111.5 §2 ⟨1⟩4 / ⟨2⟩1 and (28). This gives $r^l(CuQ^2)^l/\sqrt{(2l)!}\le r^l e^{CuQ^2}$. The exponential is paid once for the whole field list.

**⟨1⟩4.** For $w=\|W^T\|_{r,h',0}\le C|p|2^{-j_*}$ one has
$$
 |T_{\rm end}-1|\le e^{CuQ^2}\big(e^{Ar^2 w}-1\big)
                 \le C n^{-\theta}e^{C uQ^2}.
 \tag{30}
$$

**Proof.** The norm estimate follows from (13) and $rd\ge1$. In each positive order of the exponential series apply (29) to all vertices together. Per vertex the integrated absolute coefficient including its field powers costs at most $A\sum_b r^{b/2}|W^T_b|_{r,0}\le Ar^2 w$ by (1). Sum with the factorials. Apply $e^x-1\le xe^x$ for $x\ge0$ and (27), absorbing the polynomial in $u,Q$ into the exponential.

**⟨1⟩5.** The grid determinant difference in (23), multiplied by area, costs at most $C n^{-\theta}e^{C uQ^2}$.

**Proof.** On the real segment of the two jets, (7) bounds the inverse by $C\beta$ since every label has $|q|\ge\pi/L$ or $|\omega|\ge\pi/\beta$ and $L\le\beta$. The operator difference is at most $C r 2^{-j_*}$ by (17). Differentiate the log determinant along the segment, taking the trace of the inverse times the change. Sum over at most $C uQ^2$ labels and use (27).

**⟨1⟩6 (QED).** Equation (26) holds.

**Proof.** Enlarge the absolute factor of $C_X$ once to dominate (30) and the sum of steps 1 and 5 and twice (30). Choose $N_X\ge2k$ so $4N_X r_0\ge1$, $C_X N_X^{-\theta/2}<1/2$ and $\kappa_X\log N_X\ge4$. For the stated $u$, (30) is less than $1/2$. By (23) the terminal expectation is real because the original trace and all other factors are real. Hence it is positive and its logarithm costs at most twice (30). Apply (23) and the definition of $\kappa_X$.

### Fixed-temperature corollary

**Inputs.** Take PR112.8, a fixed $u\ge4$ and $X\ge0$.

**Output PR112.8a.** All three traces are positive for sufficiently large even $n$, uniformly on $y\le X$ in $B_\rho$, with $|\mathcal E_\sigma|\le C_{X,u} n^{-\theta}$. In particular this holds on the tuned surface and for $p=\lambda' q_0-cw_1$ with $n|c_*(\lambda' q_0)-c|\le X$ in the working neighbourhood.

**⟨1⟩1 (QED).** Take $n\ge\max(N_X,\exp(u/\kappa_X))$.

**Proof.** Apply (26) and the translation law (16), restricting $\lambda' q_0$ to the larger domain. The same threshold at the largest of finitely many values of $u$ suffices for all of them.

## 9. The massive side

**Inputs.** For finite $I$ put $R=r_I$. Define
$$
 B_{\rm last}(p)=f_{\rm end}+
      \int\Delta_R(Z_I,Z^\#)\,d\lambda_{\rm plane},\qquad
 f_{\rm end}=\text{scalar of }\mathcal T_{C_R(Z_I)}(W_I).
 \tag{31}
$$
At $c_*=0$ keep $B_{\rm last}=0$. In the integral use the half-difference of the two numerator logs with the common denominator cancelled as in (20), extending the difference at zero by continuity.

**Output PR112.9 (C).** With a uniform final restriction of the working ball, (31) is admissible in §7. Using it in (22) preserves §8. For real $p\in B_\rho$, $y\ge Y$ with a threshold depending only on the fixed choices, including $\delta$ and $H_0$, even $n\ge N$, $u=4,8$ and $\sigma\in\Sigma$, the traces are positive and
$$
 |\mathcal E_\sigma|\le C y^{-2}.
 \tag{32}
$$
There is no upper cutoff on $y$ other than the density ball.

**⟨1⟩1.** Both endpoint masses and every intervening mass have the same sign and magnitude between $c R$ and $C R$ for a fixed $c>0$.

**Proof.** The stop satisfies $H_0 |c_*|\le R<H_0 |c_*|/\delta$. Thus $|\alpha c_*|\ge 3\delta R/(4H_0)$ by (16). The mismatch is at most $C|p|R$ by (17). Decrease $\rho$ to make it at most half the lower bound. This argument also applies when $I=0$.

**⟨1⟩2.** The plane terminal covariance satisfies (5) with $r=R$ and constants depending only on the fixed choices, with the torus comparison and interpolated Pfaffian bound when $y\ge Y$, $u=4,8$.

**Proof.** By (7) and step 1 the inverse is bounded by $C/R$ on the disc where $\chi_R=1$. Outside it and on the support use $s\ge R$. The rescaled multiplier $R C_R$ is compactly supported and all fixed derivatives are bounded by differentiating the inverse, since $|m_I|/R\le C$. Use §2 step 2 for decay, images and integral estimates. Choose $Y$ large enough that $Rd\ge1$ and $|m_I|d\ge1$ by step 1 and $d=4n$. Then §2 step 4 gives the reserved Gram bound, including on the plane without this restriction on $y$. Apply the same Pfaffian subset expansion as in §2 step 3. Thus no increase of the previously fixed leg weight is required.

**⟨1⟩3.** The connected scalar exists and
$$
 |f_{\rm end}|\le C R^2 |p|2^{-I},\qquad
 |f_{\rm end}^T-f_{\rm end}|\le C R^2 |p|2^{-I}(Rd)^{-4},
 \qquad T_{\rm end}=\exp(A f_{\rm end}^T)
 \tag{33}
$$
where $f_{\rm end}^T$ uses the terminal torus covariance and $\Pi W_I+E_I$ in the indicated massive range.

**Proof.** In the massive range $r_I d\ge1$ forces $j_*=I$. Apply §3 with step 2 and (13), shrinking $\rho$ for the new tree integral constant. For the difference change the torus input by $E_I$ and then apply (8). For the equality, multiply the terminal interaction by an auxiliary complex number of modulus slightly larger than one within connected convergence. At each fixed torus the Wick evaluation is polynomial in this parameter because only finitely many band generators occur. Its Taylor series at zero is the exponential of the connected scalar series by §3 step 1. Analytic uniqueness gives the equality at one, and §3 gives reality. On the plane only the first estimate is needed to define (31), regardless of the period.

**⟨1⟩4.** The determinant contribution to (31) costs $C R^2 2^{-I}$, and its grid correction costs $C R^2 2^{-I}(Rd)^{-4}$ in the massive range.

**Proof.** On the segment of step 1 differentiate the numerator log as in §8 step 5. The rescaled inverse bounds of step 2 hold on the entire segment. The change of the rescaled form and each fixed derivative costs $C2^{-I}$ by (17). This gives a smooth difference at zero, with the same bounds for the log difference and all fixed rescaled derivatives. Use Fourier integration by parts and the image sum of §7 step 2, now on the whole disc. Reality follows by frequency reflection.

**⟨1⟩5 (QED).** The chosen bulk works in (26) and (32).

**Proof.** Steps 3–4 give the required bound on (31) with a fixed $C_{\rm last}$. In (23) the plane tail sum is empty. Insert (33) and (31). The trace is positive and the error costs at most $C A R^2 2^{-I}(Rd)^{-4}$ by steps 3–4 and (23). Use $A/d^2=u/4\le2$, $Rd\ge4H_0 y$, and take $N\ge2k$ with $4Nr_0\ge1$. This proves (32).

## 10. Short scaled time at criticality

**Inputs.** Use real $p\in B_\rho$ with $c_*(p)=0$ and $\sigma=(\varepsilon,A)$, $\varepsilon=\pm1$. Use (22) with its infinite critical sum.

**Output PR112.10 (D).** For any fixed $K\ge1/r_0$ and $K/n\le u\le4$ one has
$$
 |\log F_{\varepsilon,A}(un;h_0+p)-A\mathcal B(p)-
       \log G_{\varepsilon,A}(Z^\#;n,u)|\le C/u .
 \tag{34}
$$

**⟨1⟩1.** The terminal grid covariance has the Pfaffian bound of §2 and torus integral at most $C/r$.

**Proof.** Choose $K\ge1/r_0$. Then $d=\beta$, $j_*=J_d$ and $1\le r\beta<1/\delta$. All frequencies have $|\omega|\ge\pi/\beta$, so §2 step 4 applies. There are at most $C$ retained time frequencies. At each, the rescaled multiplier $r C_r$ has bounded spatial derivatives in $q/r$ of every fixed order by (7), $|\omega|/r\ge\pi\delta$ and the mass bound from (17). Its spatial inverse transform before periodisation costs at most $C_M(1+r|x-x'|)^{-M}$ by integration by parts. Sum absolute spatial images over a period, costing $C/r$. The $1/\beta$ factor per frequency cancels the time integral. This estimate allows arbitrarily many spatial modes.

**⟨1⟩2.** The terminal logarithm and terminal grid determinant difference, including area, cost at most $C A r^2$.

**Proof.** Apply the single-space scalar assertion of §3 with step 1 and (13), taking the final ball small enough for its fixed tree constant. The finite-band expectation of $\exp(z W^T)$ is polynomial in $z$, and its formal logarithm is the connected scalar series by §3 step 1. The series converges on a disc of radius greater than one, giving equality at one and a real logarithm. For the determinant, every real inverse along the segment has norm at most $C/r$ by (7) and the frequency gap. The change of the form is at most $Cr$ by (17). Sum the differentiated log over at most $C(1+Lr)(1+\beta r)\le C A r^2$ labels.

**⟨1⟩3 (QED).** Equation (34) follows with the same bulk as (26).

**Proof.** The preterminal bound and the critical tail in (23) cost at most $C A r^2$ by $rd\ge1$ and geometric summation. Combine with step 2. Since $A r^2\le \delta^{-2}L/\beta=4\delta^{-2}/u$, this proves the two-sided estimate. All final decreases of $\rho$ depend only on $k$ and fixed choices. The statements of §§6–9 restrict to the same ball.

## Scope and open questions

The estimate compares three selected traces with a cutoff Gaussian. By the minimum in (17) the proof of (24) also gives $|D_j^{\rm sc}|\le Cr_j^2|p|$, so with (13) and §9 steps 3–4 the bulk density satisfies $|\mathcal B(p)|\le C|p|$. This is not used above. It allows arbitrary Hermitian even perturbations of fixed range and makes no reflection assumption. A scalar in the density can be restored by subtracting one quarter of it from $\mathcal B(p)$. The $|c_*|$ term in (17) allows the changing spatial slope already visible in §6 step 1. The proof tunes the infinite-plane mass. It does not impose equality of the two finite R parity bottoms. Matching the Gaussian to a quadratic lattice density, extracting levels and using refinement defects are separate questions. No preparation, energy-mode or common-speed conclusion is made.
