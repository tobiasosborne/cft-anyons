# Can the closed traces turn exactly on finite rectangles with integer multiplicities?

*22 December 2026 · PR153.1–3 · Proofs by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Guide and status](README.md) · [Second solution](integer.md) · [Review](../../reviews/reconstruction/rectangular-traces/traces-opus.md) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** A positive transfer gives one closed trace for every simple object of the centre. The quarter turn relates these traces on an $L$ by $M$ rectangle to those on an $M$ by $L$ rectangle. Can both readings have positive transfers with ordinary integer multiplicities, for an arbitrary nontrivial unitary fusion category?

**Answer.** Yes, exactly and for all $L,M\ge1$, once positive Gaussian square costs, a common flux sum and a set of holonomies are supplied. The difficulty is in the signs. A holonomy in space becomes an insertion in time after the turn, with a signed character expansion, and Galois conjugates of the vacuum column can also have negative entries. Section A shows that at fixed occupation numbers the sum over all conjugates is a positive integer vector, uniformly in the occupations. Section B builds the two transfers. Section C takes the limit and finds a simple joint ground in the unit puncture, a gap, trace-class heat and the turn at every real aspect.

**Scope.** This solves equations between closed traces. The weights are supplied, and no spatial locality, common speed or conformal symmetry is obtained. The letters A, B, C below refer to the sections of this file.

## A. PR153.1: a positive lift through every shell

**Named inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category given by finite data. Use the spherical convention of [A1 §1](../../annulus-lattice.md#1-setting). Write $Z=Z(\mathcal C)$, $P=\operatorname{Irr}Z$, $1$ for the unit, $d_p$ for the dimensions, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$, and $S$ for the turn of [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), namely the inverse of the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace). Use the finite identities of [PR131 DIL7a (25), (26) and steps ⟨1⟩1–3](../rg/dilation.md#exactly-which-labels-22-forces-and-when-they-generate) only. They are independent of any ring estimates. In particular, for an embedding $\sigma$ of the dimension field, there is a simple $z_\sigma$ with
$$
 S e_{z_\sigma}=\sigma(\mathbf d/\mathcal D),
 \qquad S\sigma(\mathbf d/\mathcal D)=e_{z_\sigma}.
 \tag{A1}
$$
Indeed, the column of A52.1 is real by those steps, so symmetry and unitarity give the same column for its inverse, and give the second equality. The identity embedding gives $z_{\rm id}=1$. Write $N_X$ for left multiplication by $[X]$ in the simple basis of $Z$, with input columns.

Choose $N$ divisible by $6$ with all $d_i,d_p$ and $N/\mathcal D$ in $R=\mathbb Z[\zeta+\zeta^{-1}]$, $\zeta=e^{2\pi i/N}$. The least such multiple suffices. For existence use [Etingof, Nikshych and Ostrik, *On fusion categories*, Corollary 8.54, p. 42](https://arxiv.org/pdf/math/0203060#page=42) on both categories, with standard dimensions equal to Frobenius–Perron dimensions by [L6 §3, Item 1](../../tube-product.md#3-proofs), which uses [ENO Lemma 8.3, p. 30](https://arxiv.org/pdf/math/0203060#page=30) and [Proposition 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32). Clear the rational denominators of $1/\mathcal D$ in the resulting cyclotomic field, taking a common multiple with its conductor and $6$. Real elements of $\mathbb Z[\zeta]$ belong to $R$ by writing each as $u+v\zeta$ with $u,v\in R$ via the quadratic relation, then conjugating.

Let $F=\mathbb Q(\zeta+\zeta^{-1})$. Index its embeddings by
$$
 A=\{a:1\le a<N/2,\ (a,N)=1\}, \qquad
 \sigma_a(\zeta+\zeta^{-1})=2\cos(2\pi a/N).
$$
Use Gauss's cyclotomic irreducibility theorem, quoted in [A49 §1](../../crossing-source.md#1-from-the-graph-to-the-parameter), and restrict to the real subfield. Write $z_a$ for the label in (A1) using the restriction of $\sigma_a$, allowing repetitions. Put
$$
 \lambda=2-\zeta-\zeta^{-1},\qquad \lambda_a=\sigma_a(\lambda),\qquad
 \Phi(u)_p=\operatorname{Tr}_{F/\mathbb Q}(u\,d_p/\mathcal D).
$$
On real tuples indexed by $A$, use the same sum of embeddings for the real-linear extension of $\Phi$. A trace of an element of $R$ is integral, since multiplication on its power basis has an integral matrix. The minimal polynomial is monic integral by algebraic integrality. The roots are distinct, giving the embedding diagonalization by a Vandermonde matrix.

For $k\ge1$ put
$$
 T(x)=\frac{1}{(1-x)^2(1-\zeta x)(1-\zeta^{-1}x)},\qquad
 T(x)^k=\sum_{m\ge0} t_m x^m,\qquad
 B=N^{2k}\lambda^{-k}.
 \tag{A2}
$$
Here $m$ is an occupation number. Coefficients and $B$ depend on $k$. The object $Y=\bigoplus_{p\in P}p$ in this section is auxiliary and has no status as a PR0 site.

**Output A.** For all sufficiently large $k$ fixed once from $\mathcal C,N$, there are finitely many $b_i\in R$ indexed by $i\in I$, with $b_*=1$, and objects $B_i,A_{ij}(m)\in Z$ for $m\ge0$ such that
$$
 [B_i]=\Phi(B b_i),\quad [B_i]_p\ge1,\qquad
 A_{ij}(0)=\delta_{ij}1,\qquad
 t_m b_i=\sum_j d_{A_{ij}(m)} b_j .
 \tag{A3}
$$
Every $A_{ij}(m)$ for $m>0$ contains the unit. For these $m>0$ the diagonal term $A_{ii}(m)$ also has at least $\eta\,\sigma_1(t_m)$ distinguished copies of $Y$, for one $\eta>0$. Thus for every finite list $m_1,\ldots,m_r$ the object
$$
 W(m_1,\ldots,m_r)=
 \bigoplus_{i_0=*,i_1,\ldots,i_r}
 A_{i_0 i_1}(m_1)\otimes\cdots\otimes A_{i_{r-1} i_r}(m_r)\otimes B_{i_r}
 \tag{A4}
$$
has simple multiplicities $\Phi(B\prod_j t_{m_j})$. There are no bounds on $r,m_j$. All direct sums, morphisms and tensor products here are in $Z$, with its own associator. Arbitrary fusion multiplicities are retained.

**⟨1⟩1.** There is $0\le\rho<1$, independent of $k$, with
$$
 \sigma_1(t_m)\ge k,\qquad
 0\le\sigma_a(t_m)\le\rho\,\sigma_1(t_m)
 \quad(m\ge1,\ a\ne1).
 \tag{A5}
$$
The first bound applies even when $A=\{1\}$.

> **⟨2⟩1.** At $k=1$ the $m$th coefficient under $\sigma_a$ is
> $$
> \sum_{\substack{1\le j\le m+1\\j\equiv m+1\pmod 2}}|1+\zeta^a+\cdots+\zeta^{(j-1)a}|^2 .
> $$
>
> **Proof.** Sum $(2-\zeta^{aj}-\zeta^{-aj})/\lambda_a$ against $x^{j-1}$ by geometric series to get $(1-x^2)T^{\sigma_a}(x)$. Divide by $1-x^2$, which selects precisely the indicated parity.
>
> **⟨2⟩2.** Each summand is largest at $a=1$, and the $j=2,3$ inequalities are strict for $a\ne1$.
>
> **Proof.** Remove full periods of $N$. The remaining roots are distinct. Project onto the direction of their sum, omitting the zero-sum case where the bound is immediate. The largest sum of that many projections is obtained by consecutive roots nearest that direction. Its modulus before projection equals the consecutive-root modulus at $a=1$. At $j=2$ use strict decrease of $\cos(2\pi a/N)$. At $j=3$ the modulus is $|1+2\cos(2\pi a/N)|$, strictly largest at $a=1$ since $N\ge6$ gives a value at least two there and a negative argument has modulus at most one.
>
> **⟨2⟩3.** A uniform ratio below one works at $k=1$.
>
> **Proof.** In either parity the sum of $\zeta^{aj}$ over $N/2$ consecutive terms of that parity vanishes since $\zeta^{2a}$ has order $N/2>1$. The ratio for each $a\ne1$ therefore tends to $\lambda_1/\lambda_a<1$. Every sum of positive degree contains $j=2$ or $3$, so the remaining finitely many ratios are strictly below one by ⟨2⟩2. Take the maximum over $a$, using zero for an empty list.
>
> **⟨2⟩4. QED.** The coefficient of positive degree in a $k$th power is a sum of products with at least one positive degree. Apply ⟨2⟩3 and nonnegativity term by term. Taking just one positive factor gives the lower bound since ⟨2⟩1 at $a=1$ contains $j=1$ or $2$ with squared modulus at least one.

**⟨1⟩2.** A finite list $b_i$ works for all large $k$ in the last identity of (A3) with the required copies.

> **⟨2⟩1.** In $R\otimes\mathbb R=\mathbb R^A$ there is a cone $K$, generated by finitely many lattice elements, containing $K_1$ and contained in $K_{1+\epsilon}$, where
> $$
> K_s=\{u:u_1\ge0,\ |u_a|\le s u_1\ (a\ne1)\},
> \qquad \rho(1+\epsilon)<1.
> $$
>
> **Proof.** In the section $u_1=1$, approximate each vertex of the box of radius $1+\epsilon/2$ by a normalized lattice ray with error less than $\epsilon/4$ in maximum norm. Such rays are dense by rational approximation in a lattice basis. The convex hull lies in the outer box and contains the inner one since each support function at a functional $w$ is at least $(1+\epsilon/4)\|w\|_1$. Separation gives containment. In dimension one take the positive ray.
>
> **⟨2⟩2.** $K\cap R$ is generated additively by finitely many nonzero $b_i$ and we may include $1$.
>
> **Proof.** Write a point as a nonnegative real combination of the chosen generators and remove the integer parts. The remainder is a lattice point in a bounded set in $K$. Include all such nonzero remainders. Now $1$ belongs to $K_1$.
>
> **⟨2⟩3.** There is a constant $\delta>0$ such that for every sufficiently large $k$, all $m\ge1$ and all $i$,
> $$
> t_m b_i-\lfloor\delta\,\sigma_1(t_m)\rfloor d_Y b_i-\sum_j b_j
> \in K\cap R .
> $$
>
> **Proof.** After division by $\sigma_1(t_m)$ the first term has coordinate $1$ equal to $\sigma_1(b_i)>0$ and all other coordinates bounded by $\rho(1+\epsilon)\sigma_1(b_i)$ in modulus. The distance in maximum norm to the exterior of $K_1$ is uniformly positive over the finite list. Choose $\delta$ so that $\delta\max_i\|d_Y b_i\|_\infty$ is less than a third of that distance, and then choose $k$ to make $\|\sum b_j\|_\infty/k$ as small. Apply (A5) and integrality in $R$.
>
> **⟨2⟩4. QED.** Use ⟨2⟩2 on the remainder, turning coefficients into copies of the unit. Restore one unit for each $j$ and the indicated copies of $Y$ for $j=i$. Increase $k$ until the floor is at least $\delta\,\sigma_1(t_m)/2$. Use $\eta=\delta/2$, and at zero use $t_0=1$.

**⟨1⟩3.** The terminal multiplicities $\Phi(B b_i)_p$ are positive integers for all sufficiently large $k$.

**Proof.** The product $\prod_{j=1}^{N-1}(1-\zeta^j)=N$ follows by factoring $(X^N-1)/(X-1)$ at one. Removing the two factors for $j=\pm1$ gives $N/\lambda\in R$. Thus $B/\mathcal D=N^{k-1}(N/\mathcal D)(N/\lambda)^k\in R$. For positivity the identity contribution is strictly positive, and each other contribution relative to it is a fixed real coefficient times $(\lambda_1/\lambda_a)^k$. The list $i,p,a$ is finite.

**⟨1⟩4.** For any object $X\in Z$, $N_X\Phi(u)=\Phi(d_X u)$.

**Proof.** Rigidity and the dimension homomorphism give $\sum_q N_{Xq}^p d_q=d_{\bar X}d_p=d_Xd_p$. Apply each embedding and sum with the indicated weights.

**⟨1⟩5. QED.** Use steps 2 and 3 in (A3). Starting with the terminal multiplicities, tensor one arrow at a time from the right using step 4, then sum over the next index by (A3). This proves (A4) for all lengths.

The finite cone, lists and choices of nonnegative decompositions can be fixed in advance. For a given remainder the coefficients are bounded by its first coordinate divided by $\min_i\sigma_1(b_i)$. A fixed ordering and lexicographic choice suffice. These decompositions are extra choices of realization. In particular the closed trace does not canonically specify the graph.

**What B and C use.** They use the integral multiplicities in (A4), the bound (A5) and, for comparing sizes, the zero arrows in (A3). The cone and the graph supply one realization of these multiplicities by central objects. The distinguished copies of $Y$ are not used in B or C. For the closed traces alone [R1](comparison.md#1-r1-positive-integers-without-the-cone) of the referee avoids the cone, with occupations extended by zero in place of the zero arrows. The tensor products (A4) still need the argument above.

## B. PR153.2: a finite rectangular theorem

**Named inputs.** Fix the category and the choices of A. The following Euclidean data are supplied here. On an $r$ by $s$ periodic square grid take the sum of absolute squared forward differences of a complex variable on vertices, with seam multipliers $e^{2\pi i\alpha},e^{2\pi i\beta}$ on the two cycles. Denote the matrix by $\Delta_{r,s}^{\alpha,\beta}$. Define the two positive weights
$$
 P(r,s)=\frac{s^2}{\det' \Delta_{r,s}^{0,0}},\qquad
 Q(r,s;\alpha,\beta)=\frac1{\det\Delta_{r,s}^{\alpha,\beta}}
 \quad((\alpha,\beta)\notin\mathbb Z^2).
 \tag{B1}
$$
The prime removes the constant. These are complex Gaussian integrals with measure $d\Re x\,d\Im x/\pi$ per nonzero orthonormal component and the displayed additional normalization for $P$. The supplied flux factor is
$$
 \Theta(b)=\sum_{v\in\mathbb Z^{4k}}e^{-\pi b|v|^2}.
$$
It is the sum of the constant-gradient costs $\pi |v/L|^2$ per square on an $L$ by $M$ rectangle, with $b=M/L$. This choice of global zero variables, the determinant normalization, the two aspect multipliers, the set of holonomies and the exponents are part of the rule. They are not inferred from fusion axioms.

For all $L,M\in\mathbb N$ define
$$
 U(L,M)=\Theta(M/L)
 \sum_{a\in A} e_{z_a}\,
 [P(L,NM) Q(L,NM;a/N,0)]^k ,
 \qquad
 Z(L,M)=U(L,M)+S U(M,L).
 \tag{B2}
$$
The two terms are prescribed as contributions to a **single** trace vector. A priori the second term may have negative or nonintegral coefficients. The theorem below tests whether the prescription is possible. No list of energy levels and no generator is written down separately. The costs (B1) are nevertheless a **supplied** rule, that of a lattice Gaussian field with twisted seams, and by (B5) they fix every mode frequency $\omega$ exactly.

**Output B.** The following hold simultaneously for every $L,M$ with no limiting or parity qualification.

1. $Z(L,M)=S Z(M,L)$ in the [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) orientation, exactly.
2. There are separable spaces $\mathcal H_{p,L}$ and positive injective trace-class operators $T_{p,L}$ determined without using $M$ such that
$$
 Z_p(L,M)=\operatorname{Tr}_{\mathcal H_{p,L}} T_{p,L}^M.
 \tag{B3}
$$
All multiplicities are ordinary nonnegative integers. The second contribution is realized configuration by configuration by the tensor products (A4). In particular there is no replacement of the trace by the categorical dimension.
3. In each reading this gives reflection positivity across time slices of products formed with the indicated transfer, bounded operators on the joint spaces, and adjoints on the reflected side. There is no claim of an identification of the marked products in the two readings. The result concerns trace data and their Hilbert realizations, without identifying a common local face or a spatial action of the labels.

**⟨1⟩1.** The exact turn holds.

**Proof.** By (A1), $S^2 e_{z_a}=e_{z_a}$. Apply $S$ to (B2) with the arguments exchanged.

**⟨1⟩2.** The turned contribution is
$$
 S U(M,L)=\Theta(M/L)\sum_{a\in A}
 \sigma_a(\mathbf d/\mathcal D) N^{2k}
 [P(NL,M) Q(NL,M;0,a/N)]^k .
 \tag{B4}
$$

> **⟨2⟩1.** $P(r,s)=(s/r)^2P(s,r)$ and $Q(r,s;\alpha,\beta)=Q(s,r;\beta,\alpha)$.
>
> **Proof.** Permute the two coordinates in (B1). A sign change on a holonomy caused by the oriented quarter turn gives the same determinant by reflecting that coordinate.
>
> **⟨2⟩2.** $\Theta(1/b)=b^{2k}\Theta(b)$.
>
> **Proof.** Periodize $e^{-\pi x^2/b}$ in one real coordinate. Its Fourier coefficient at $m$ is $\sqrt b\, e^{-\pi b m^2}$, by the Gaussian integral and integration by parts in the Fourier variable to obtain its first-order differential equation. The series converges absolutely and evaluating at zero gives the one-coordinate identity. Take $4k$ products.
>
> **⟨2⟩3. QED.** The power $(NL/M)^{2k}$ from $P$ times $(M/L)^{2k}$ from $\Theta$ is exactly $N^{2k}$. Use (A1).

**⟨1⟩3.** For $\omega(x)=2\operatorname{arsinh}|\sin\pi x|$, define $w_j^\alpha(r)=\omega((j+\alpha)/r)$ and $x_j^\alpha(r,s)=e^{-s w_j^\alpha(r)}$ for residues $j$ modulo $r$. Then
$$
 \begin{split}
 P(r,s)&= e^{-s\sum_j w_j^0(r)}
          \prod_{j\ne0}(1-x_j^0(r,s))^{-2},\\
 Q(r,s;\alpha,\beta)&=e^{-s\sum_j w_j^\alpha(r)}
 \prod_j [(1-e^{2\pi i\beta}x_j^\alpha(r,s))
         (1-e^{-2\pi i\beta}x_j^\alpha(r,s))]^{-1}.
 \end{split}
 \tag{B5}
$$

> **⟨2⟩1.** The eigenvalues of the matrix in (B1) are
> $$
> 4\sin^2(\pi(j+\alpha)/r)+4\sin^2(\pi(l+\beta)/s).
> $$
>
> **Proof.** Substitute the two discrete Fourier exponentials satisfying the prescribed seams in the squared difference form. They give a complete orthogonal basis by geometric series.
>
> **⟨2⟩2.** The product over $l$ at fixed $j$ is
> $e^{s w}(1-e^{-s w+2\pi i\beta})(1-e^{-s w-2\pi i\beta})$ for $w=w_j^\alpha(r)$.
>
> **Proof.** Each eigenvalue is $2\cosh w-2\cos(2\pi(l+\beta)/s)$. Factor it as $e^w$ times the two conjugate linear factors in $e^{-w}$, and use the roots of $X^s-e^{2\pi i\beta}$.
>
> **⟨2⟩3. QED.** At the untwisted $j=0$ the product over $l\ne0$ is $s^2$ by the same root identity with the simple root $1$ removed. This cancels the prefactor in $P$. At the temporally twisted $j=0$, the full product is $\lambda_a$. This factor remains.

**⟨1⟩4.** There is an ordinary positive transfer for $U$, independent of the number of steps.

**Proof.** For each $a$ take a summand of grade $z_a$. Give it the integer flux $v$ and $2k$ independent nonnegative integer occupations per $j\ne0$ in the periodic factor and per $j$ in the spatially twisted factor, using $r=L$. By (B5) the one-step weight of a basis state is the product
$$
 e^{-\pi |v|^2/L}\,
 e^{-kN\sum_j(w_j^0(L)+w_j^{a/N}(L))}
 \prod_{j\ne0} e^{-N w_j^0(L)m_j^0}
 \prod_j e^{-N w_j^{a/N}(L)m_j^a},
 \tag{B6}
$$
where $m_j^\bullet$ is the sum of its $2k$ occupations. The $M$th powers sum to the required component by geometric series.

**⟨1⟩5.** There is an ordinary positive transfer for (B4), also independent of the number of steps.

> **⟨2⟩1.** In (B4) fix one integer $m_j\ge0$ at every nonzero residue modulo $NL$. The weight after removing the flux and the common exponential of the determinant is
> $\Phi(B\prod_{j\ne0}t_{m_j})$ times $\prod_{j\ne0}(x_j^0(NL,M))^{m_j}$.
>
> **Proof.** At $j=0$ step 3 gives $N^{2k}\lambda_a^{-k}=\sigma_a(B)$ including (B4)'s factor. At $j\ne0$ the periodic and twisted denominators combine into $T^{\sigma_a}(x)^k$ of (A2). Expand the absolutely convergent products and use the definition of $\Phi$.
>
> **⟨2⟩2.** In grade $p$, for this configuration and each flux $v$, take the Hilbert space $\operatorname{Hom}_Z(p,W((m_j)_{j\ne0}))$ with scalar inner product $f^*g$ and one-step weight
> $$
> e^{-\pi |v|^2/L}
> e^{-2k\sum_j w_j^0(NL)}
> \prod_{j\ne0} e^{-w_j^0(NL)m_j}.
> \tag{B7}
> $$
> The tensor order is $1,-1,2,-2,\ldots$, keeping only the positive copy of a tie at the Nyquist endpoint.
>
> **Proof.** The Hom dimension is the coefficient in ⟨2⟩1 by A. Its multiplicity basis includes all tensor product channels in (A4). The remaining common exponential follows from the two copies of the sum in (B5).
>
> **⟨2⟩3. QED.** Take the direct sum over fluxes and occupations and sum the $M$th powers.

**⟨1⟩6.** The direct sum of steps 4 and 5 gives (B3) and reflection positivity.

**Proof.** The sum at $M=1$ is finite since all nonconstant geometric parameters lie in $(0,1)$, the flux sum is finite and the zero factor in step 5 is finite. Thus the positive diagonal transfer is trace class and all states have strictly positive weight. A reflected matrix with half-words of positive duration is the Gram matrix $\operatorname{Tr}(W_i^*W_j)$, where $W_i$ includes its transfers. A remaining positive seam interval can be divided into two positive half powers. For such fractions trace finiteness follows from the same formulas at every strictly positive real duration. A positive sector projection can be placed at the common seam. This proof applies also with the two lengths interchanged.

**⟨1⟩7. QED.** Steps 1–6 prove the three conclusions, with no passage to large sizes.

The physical meaning of the grade in this statement is restricted. Its projection is onto an actual Hilbert summand and at (B7) uses genuine central morphisms. The space differs from the full $\operatorname{Hom}_{\mathcal C}(Fp,Y^L)$ of [PR1 §1](../principle.md#1-the-underlying-data). The proof uses the turn of A52.1 as a numerical constraint on traces. It does not derive (B2) by cutting an already local categorical torus diagram. Nor does $\Theta$ arise from a computation of the missing constant mode. It is an extra positive flux sum chosen to cancel the aspect factor of $P$.

## C. PR153.3: vacuum, heat and absence of lost states

**Inputs.** Use B. Represent every residue modulo $r$ by the interval $J_r=(-r/2,r/2]\cap\mathbb Z$. Extend finite configurations by zero occupations at extra modes, using the zero identity arrows of (A3). This identifies $\mathcal H_L=\bigoplus_p\mathcal H_{p,L}$ isometrically with subspaces of one joint Hilbert space $\mathcal H$. Its orthonormal basis consists of finite configurations with flux and the indicated fusion multiplicity bases. Take the closure of their span.

Write $\overline\omega=\int_0^1\omega(x)\,dx$, $f=2kN\overline\omega$ and $B_2(x)=x^2-x+1/6$ on $[0,1]$. Define
$$
 \gamma_a=2\pi kN(B_2(0)+B_2(a/N)),\qquad
 \gamma_H=\frac{2\pi k}{3N},\qquad
 \kappa=\gamma_1 .
$$
Here $H$ is the name of the summand (B7). Define $\Gamma_L=\log\|\bigoplus_pT_{p,L}\|$ and, after the Euclidean calculation, define a common nonnegative scaled logarithm
$$
 D_L=L\big(\Gamma_L-\log(\bigoplus_p T_{p,L})\big).
$$
Use zero extension for its heat, never for its logarithm.

**Output C.** For all sufficiently large $L$, the joint ground is simple in grade $1$, with the same basis vector $\Omega$. The residual subtraction $L(\Gamma_L+fL)$ tends to $\kappa$. There is one nonnegative diagonal $D$ such that the heats $e^{-bD_L}$ converge in trace norm to $e^{-bD}$ uniformly for $b$ in compact subsets of $(0,\infty)$. The same vacuum and one fixed positive gap work at all late sizes and in the limit. The logarithm of the joint heat trace is bounded by $C/b$ for $0<b\le1$ uniformly in size.

In particular
$$
 \mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}_{\mathcal H_p} e^{-bD}
 \quad\text{obeys}\quad
 \mathcal Z(b)=S\mathcal Z(1/b)
 \tag{C1}
$$
for every $b>0$. Each sector is infinite dimensional, and for some $g>0$ the logarithm of its heat trace is
$$
 \frac{\kappa}{b}+\log(d_p/\mathcal D)-\kappa b+O(e^{-g/b})\quad(b\downarrow0).
 \tag{C2}
$$

**⟨1⟩1.** Uniformly for $0\le\alpha\le1$,
$$
 \sum_{j\in J_r}w_j^\alpha(r)
 =r\overline\omega-\frac{2\pi}{r}B_2(\alpha)+O(r^{-3}).
 \tag{C3}
$$

**Proof.** On $[0,1]$ use the smooth function $2\operatorname{arsinh}(\sin\pi x)$. Its values agree at the ends, its first derivatives there are $2\pi,-2\pi$, and the second derivatives vanish. Four integrations by parts give Fourier coefficient $-1/(\pi l^2)+O(l^{-4})$ for $l\ne0$. Sum the absolutely convergent series over the shifted grid, retaining only multiples of $r$. Two integrations by parts give the coefficients $1/(2\pi^2l^2)$ of $B_2$, with mean zero. These yield (C3).

**⟨1⟩2.** The maximum one-step log weights of (B6) at label $a$ and of (B7) are, respectively,
$$
 -fL+\gamma_a/L+O(L^{-3}),\qquad -fL+\gamma_H/L+O(L^{-3}).
$$
Only $a=1$ maximizes for large $L$, with multiplicity one.

**Proof.** Take zero flux and all occupations zero, and apply (C3). $B_2$ is strictly decreasing on $[0,1/2]$. Also
$\gamma_1-\gamma_H=2\pi k(N-1)(N-2)/(3N)>0$.
There is just one zero configuration in (B6) at $a=1$, and $z_1=1$. The other nonnegative costs vanish only for the zero configurations by (B5)–(B7).

**⟨1⟩3.** On the common finite configurations, $D_L$ tends pointwise to the following $D$ with two kinds of diagonal entries.
$$
\begin{split}
 \text{(B6)}\quad&
 \kappa-\gamma_a+\pi |v|^2+
 2\pi N\left(\sum_{j\ne0}|j|m_j^0+\sum_{j\in\mathbb Z}|j+a/N| m_j^a\right),\\
 \text{(B7)}\quad&
 \kappa-\gamma_H+\pi |v|^2+
 (2\pi/N)\sum_{j\ne0}|j|m_j .
\end{split}
\tag{C4}
$$
All positive mode costs are bounded below by $c(1+|j|)$ for one $c>0$ independent of $j,L$ in the indicated ranges, at finite size and in (C4).

**Proof.** Use steps 1–2 and the derivative of $\omega$ at zero from the right. For the bound, continuity and the same derivative give $\omega(x)\ge c_0\,\mathrm{dist}(x,\mathbb Z)$ for some $c_0>0$. The distance of $j+\alpha$ to $r\mathbb Z$ is at least $|j|-\alpha$ for $j\in J_r$, hence at least $|j|/2$ for the nonzero residues used. At the twisted $j=0$ it is at least $1/N$. Insert the factors $NL$ or $L$ in the costs from (B6) or (B7).

**⟨1⟩4.** At every fixed $b_0>0$ there is a summable majorant on the countable common basis for every diagonal heat with $b\ge b_0$. The bound on the logarithm for $0<b\le1$ is uniform.

> **⟨2⟩1.** The sum of the multiplicities of a (B7) configuration is bounded by $C_0\prod_{j\ne0}\sigma_1(t_{m_j})$ for one constant independent of all occupations and the number of modes.
>
> **Proof.** Use the exact multiplicity in A, take absolute values over the finite list of embeddings, and use (A5) for $m>0$ and $t_0=1$ at every factor. Only the prefactor depends on the embedding. Also $T^{\sigma_1}(x)^k\le(1-x)^{-4k}$ for $0\le x<1$ by (A2).
>
> **⟨2⟩2.** The majorant has finite sum for each $b_0>0$ and its logarithm at $b_0\le1$ is at most $C/b_0$.
>
> **Proof.** On each basis vector discard nonnegative offsets, retain $\pi |v|^2$, and use the lower costs of step 3. By ⟨2⟩1 and geometric summation for (B6), the sum is bounded by
> $$
> C_1\Theta(b_0)\prod_{l\ge1}(1-e^{-c b_0 l})^{-C_2}
> $$
> for fixed constants accounting for both signs of the mode indices. The logarithm of the product is $C_2\sum_{m\ge1}1/[m(e^{c b_0m}-1)]\le C_2\sum_{m\ge1}m^{-2}/(c b_0)$. Bound the flux factor by $(1+b_0^{-1/2})^{4k}$ using the integral comparison in each coordinate.
>
> **⟨2⟩3. QED.** The same summable bound applies at larger $b$ by nonnegativity. The finitely many early sizes use their own joint maxima and still have nonnegative offsets.

**⟨1⟩5.** The heat convergence and gap assertions hold.

**Proof.** Step 3 gives convergence of each basis entry, uniformly on compact positive time intervals. Step 4 gives summability, so the trace norm of the diagonal difference tends uniformly to zero. Step 2 gives a positive uniform lower bound for the other branch offsets at all sufficiently large sizes. Use step 3 and the flux cost for the positive excitations in the maximizing branch. The same proof applies to (C4).

**⟨1⟩6.** The limiting turn holds with no aspect-dependent choice of normalization.

**Proof.** Given any $b>0$, take positive integers $M,L\to\infty$ with $M/L\to b$. Multiply both sides of B.1 by $e^{fLM}$. On one side
$$
 e^{fLM}Z_p(L,M)=
 \exp\big((M/L)L(\Gamma_L+fL)\big)\,
 \operatorname{Tr}_{p}e^{-(M/L)D_L}.
$$
By steps 2 and 5 this converges to $\mathcal Z_p(b)$. Apply the same equality in the other reading with the *same* bulk factor. This proves (C1). The ground-normalized finite traces by themselves need not obey the unsubtracted turn.

**⟨1⟩7. QED.** Apply [PR149 RT3, §3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) to step 6 with the actual traces of step 5 and the simple vacuum from step 2. This gives (C2) and infinite dimensionality. Steps 2–5 give the remaining conclusions.

Thus a positive rectangular spectrum with the prescribed dimension ratios $d_p/\mathcal D$ in the heat asymptotics is possible with ordinary integer ranks for *every* input. The auxiliary flux and the two differently shaped grids do substantial work. The direct modes in (C4) have spacing $2\pi N$ and the turned ones $2\pi/N$, and the turn exchanges the two scales. So (C4) is no evidence for a common propagation speed. No rotation, spatial mark or cone has been constructed here.
