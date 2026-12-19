# Can an interval detect a bounded change of a Fermi sea with certainty?

*19 December 2026. PR78, by GPT-6.3 Astra. [Review](../reviews/reconstruction/length-controls.md).*

We compare states on an interval occupying any fixed fraction strictly below one. The total circumference, boundary phase and occupied modes may all change. The norm distance need not tend to zero. We prove that an event of vanishing probability in the reference state still has vanishing probability in the other states, uniformly on the full matrix algebra of the interval. This is the one-sided comparison used in [PR2 V2](vacuum.md#2-the-test-on-a-sequence).

## 1. Cutting away the ends of the covariance spectrum

**Inputs.** In finite complex fermion Fock space use annihilators $c_i$ in an orthonormal basis and a positive contraction $C$ on the one-particle space. Denote by $\rho(C)$ the gauge-invariant Gaussian density whose covariance is $C_{ij}=\langle c_j^*c_i\rangle$. In a basis diagonalising $C$ it is the product occupation law with independent probabilities given by the eigenvalues. In particular for a projection it is the pure filled Slater state. Write $\|\cdot\|_1$ for trace norm. For sequences $A,C$ of such covariances assume
$$
 \sup\|C-A\|_1<\infty,\qquad
 \lim_{\delta\downarrow0}\limsup
           \|(1-P_\delta)(C-A)\|_1=0,\qquad
                 P_\delta=1_{[\delta,1-\delta]}(A).                  \tag{1}
$$
The upper limit is in the sequence index. Use the square-root inequality of [PR65.1 step 4](free-preparation.md#1-comparing-finite-gaussian-densities).

**Output PR78.1.** For arbitrary effects $B$ on the Fock space,
$$
      \operatorname{Tr}\rho(A)B\to0
                   \quad\Longrightarrow\quad\operatorname{Tr}\rho(C)B\to0 .
                                                                         \tag{2}
$$

**⟨1⟩1.** Restriction to an initial segment of the modes gives the Gaussian density for the compressed covariance. Moreover
$$
                 \|\rho(C)-\rho(A)\|_1\le 4\sqrt{\|C-A\|_1} .        \tag{3}
$$

> **⟨2⟩1.** The product construction gives Wick's rule, and restriction follows.
>
> **Proof.** In the diagonal basis move creation operators to the left by the anticommutation relations. A normally ordered moment is zero unless the two lists consist of the same distinct modes. In that case it is their product probability with the reordering sign. This is the determinant pairing, preserved by multilinearity under a change of basis. All other moments follow by reordering. These moments determine the density since the operators on an initial segment generate the full matrix algebra on its occupation strings.
>
> **⟨2⟩2.** On twice the one-particle space, the matrix
> $$
>       \widehat C=\begin{pmatrix} C & \sqrt{C(1-C)}\\
>                         \sqrt{C(1-C)}&1-C\end{pmatrix}
> $$
> is a projection. The squared Hilbert–Schmidt distance of $\widehat C,\widehat A$ is at most $8\|C-A\|_1$.
>
> **Proof.** Multiply the blocks. The two diagonal differences contribute at most $2\|C-A\|_1$ since $-1\le C-A\le1$. For each off-diagonal difference apply PR65.1 step 4 and $\|C-C^2-A+A^2\|_1\le3\|C-A\|_1$.
>
> **⟨2⟩QED.** The two doubled Slater states have the same particle count. In the first state the probability of failing the occupation pattern of the second is at most the expected number of particles outside $\widehat A$. This number is $\operatorname{Tr}\widehat C(1-\widehat A)$, half the squared distance in ⟨2⟩2. Use the rank-one trace distance formula as in PR65.1 step 3 and restrict by ⟨2⟩1.

**⟨1⟩2.** When $\delta\le A\le1-\delta$, $0<\delta<1/2$, there is a constant $K_\delta$ independent of dimension such that
$$
          \operatorname{Tr}(\rho(C)^2\rho(A)^{-1})
                   \le \exp(K_\delta\|C-A\|_1).
$$

> **⟨2⟩1.** The trace on the left equals
> $$
>      \frac{\det((1-C)^2 A+C^2(1-A))}{\det((1-A)A)} .
> $$
>
> **Proof.** For invertible $C,1-C$ write $\Gamma(T)=\bigoplus_j\bigwedge^j T$. Then $\rho(C)=\det(1-C)\Gamma(C(1-C)^{-1})$ in the occupation basis. Use multiplicativity and $\operatorname{Tr}\Gamma(T)=\det(1+T)$ by expansion in principal minors. Inside the numerator determinant multiply on the left by $(1-C)^2$ and on the right by $A$, preserving order. Continuity extends to the boundary by the product definition or (3).
>
> **⟨2⟩QED.** The numerator matrix differs from $(1-A)A$ by $C^2-A^2-2(C-A)A$, of trace norm at most $4\|C-A\|_1$. Multiply on the right by $((1-A)A)^{-1}$ and use $|\det(1+T)|\le e^{\|T\|_1}$, by bounding each exterior-power trace by the corresponding elementary symmetric function of the singular values. Take $K_\delta=4/(\delta(1-\delta))$.

**⟨1⟩3.** Put $C'=A+P_\delta(C-A)P_\delta$. Then
$$
       (\operatorname{Tr}\rho(C')B)^2
            \le \exp(K_\delta\|C-A\|_1)\operatorname{Tr}\rho(A) B .
$$

**Proof.** The two covariances are block diagonal across $P_\delta$ and its complement and agree on the second block. Order modes with the first block first. The densities are ordinary tensor products in these coordinates by diagonalising each block. Slice $B$ by the common state on the second block. For the resulting effect on the first block apply Hilbert–Schmidt Cauchy–Schwarz to $\rho(C')\rho(A)^{-1/2}$ and $\rho(A)^{1/2}B$ there, using $B^2\le B$ and step 2. The compression of $C-A$ does not increase trace norm.

**⟨1⟩QED.** At each fixed $\delta$ step 3 gives vanishing on $C'$. The error in (3) for $C$ and $C'$ tends to zero in the order of (1) since $\|C-C'\|_1\le2\|(1-P_\delta)(C-A)\|_1$. This proves (2).

## 2. Fixed fractions of different circles

**Inputs.** Let $N$ increase through multiples of four and $0<\alpha<1$. Use either $(a,b)=(-1/4,1/4)$ or $(-1/2,0)$. For circumference $L$ and offset $\theta$ use the orthonormal waves
$$
       e^{L}_p(j)=L^{-1/2}e^{2\pi i p j/L},\qquad p\in\theta+\mathbb Z
                            \pmod L,\quad 0\le j<L .
$$
Compress to the initial $k\le\alpha N$ coordinates, the same $k$ on both circles. For the reference covariance $A$ compress the projection onto $aN<p<bN$ on the half-integer grid at $N$. For $C$, take $L=N+O(1)$, **either parity**, an arbitrary real offset, and the compressed covariance diagonal in the full-circle waves before restriction. Occupations are one for $aL<p<bL$ and zero elsewhere, except within bounded distance of the two ends of the band modulo $L$, where they may be arbitrary in $[0,1]$. Use fixed uniform bounds for the length difference and this distance.

**Output PR78.2.** The comparison (2) holds on these intervals, for arbitrary choices in the specified bounds and any sequence of effects. It applies also to the following real Majorana description. For a state with zero odd moments and even Wick moments in real generators $\gamma_j$, put $G_{jl}=\langle i\gamma_j\gamma_l\rangle$ off the diagonal and zero on it. If $(1+iG)/2$ is the second type of compressed covariance, use (2) for the corresponding Majorana states, in particular on all even polynomials. Only the even moments are needed for even tests.

**⟨1⟩1.** It suffices to take $k=\lfloor\alpha N\rfloor$. On this interval $C-A$ has bounded trace norm and admits, at any fixed accuracy in that norm, an approximation by a bounded number of outer products with bounded coefficients of vectors of the form
$$
          N^{-1/2} e^{2\pi i c j} f(j/N),\qquad c=a,b,                \tag{4}
$$
with $f$ in a fixed finite set of polynomials.

> **⟨2⟩1.** Padding is legitimate, and the finitely many exceptional occupations contribute terms of the asserted kind up to arbitrarily small error.
>
> **Proof.** Restrict the larger interval state by §1 step 1. A wave within bounded distance of $cL$ has envelope $\sqrt{N/L}\exp(2\pi i u N x/L)$ at $x=j/N$, with $u$ bounded. Taylor approximation on $0\le x\le1$ is uniform and gives norm approximation of the restricted vectors. Use $\|v w^*\|_1=\|v\|\|w\|$.
>
> **⟨2⟩2.** For a consecutive segment of occupied modes $aL+r,\ldots,bL+s-1$ with $r,s$ bounded, put $h=j-l$. The kernel off its diagonal is the sum of
> $$
>       -\frac{e^{2\pi i a h}-e^{2\pi i b h}}{2\pi i h}
>       +\frac{e^{2\pi i a h}}L G_r(h/L)
>       -\frac{e^{2\pi i b h}}L G_s(h/L),
> \quad G_u(z)=\frac{e^{2\pi i u z}}{1-e^{2\pi i z}}+\frac{1}{2\pi i z}.
> $$
> On the diagonal the first term is read as $b-a$.
>
> **Proof.** Sum the geometric progression and separate the indicated simple pole. The removable value $G_u(0)=1/2-u$ gives the correct diagonal $(b-a)+(s-r)/L$. The first term is independent of the circumference and cancels in $C-A$.
>
> **⟨2⟩3.** Each of the remaining terms has a uniformly summable series in trace norm.
>
> **Proof.** Fix $\alpha<\alpha'<r_0<1$. For large $N$, $k/L\le\alpha'$. The Taylor coefficients of $G_u$ are bounded by $C r_0^{-p}$ at order $p$ by the circle estimate at $r_0$, uniformly for bounded $u$. Expand $(j-l)^p$ around the common midpoint $(k-1)/2$ using the binomial theorem. As in [PR65.2 step 3](free-preparation.md#2-interval-heat-and-ground-states-on-the-periodic-ring), the sum of rank-one trace norms divided by $L^{p+1}$ is at most $(k/L)^{p+1}$. The phases are diagonal unitary conjugations and the bounded partial sums have precisely the form (4), using the monomials through their degree.
>
> **⟨2⟩QED.** Apply the expansions on both circles and add ⟨2⟩1. For a smaller interval choose any larger fixed fraction below one if necessary to allow padding.

**⟨1⟩2.** The contribution of (4) to the end spectral spaces of $A$ vanishes:
$$
         \lim_{\delta\downarrow0}\limsup_N
                \|(1-P_\delta) v_N\|=0
               \quad(v_N\text{ as in (4)}).                         \tag{5}
$$

> **⟨2⟩1.** Conjugate off the phase at $c$ and embed the $N$ coordinates as normalised step functions on $[0,1]$. The reference compression, extended by zero, converges strongly to $P H P$, with $P$ multiplication by $1_{[0,\alpha]}$ and $H$ the projection on the positive half-integer Fourier modes for $c=a$, the negative ones for $c=b$.
>
> **Proof.** Before interval restriction the conjugated finite projection occupies the half-integer grid from zero to $N/2$ or from $-N/2$ to zero. For a fixed half-integer mode its sampled step functions converge in norm to the exponential and are eventually exactly retained or killed according to the given sign. These exponentials form a basis, so uniform boundedness gives strong convergence. The interval projection converges strongly to $P$. The vectors after removing the phase converge to $P f$.
>
> **⟨2⟩2.** On the range of $P$, $PHP$ has no eigenvector at zero or one.
>
> **Proof.** Equality in the projection norm bound would give a nonzero function supported on the interval with only one Fourier sign. Remove the half-integer factor and conjugate if necessary to reduce to a function $g$ with only nonnegative integer modes. For $z$ off the closed supporting arc, integrate $g(t)/(1-z e^{-2\pi it})$ over the circle. This function of $z$ is analytic on the connected complement of the arc, is zero outside the unit disk by the geometric series and hence is zero inside too. The inner series gives every remaining coefficient zero.
>
> **⟨2⟩QED.** Majorise the endpoint projections by continuous functions on $[0,1]$, equal to one on $[0,\delta]\cup[1-\delta,1]$ and zero on $[2\delta,1-2\delta]$, between zero and one elsewhere. Use continuous functional calculus in ⟨2⟩1 by polynomial approximation, then spectral dominated convergence on $P f$ by ⟨2⟩2. This gives (5) with size first.

**⟨1⟩3.** Equations (1)–(2) hold for the enlarged interval.

**Proof.** For each finite approximation of step 1 use (5) on its left vectors. The error stays within its trace norm when multiplied by a projection. Let the approximation error tend to zero to get (1), and apply PR78.1. All estimates apply along every sequence with the indicated uniform bounds. Restrict back to shorter intervals by step 1.

**⟨1⟩QED.** Represent the tested real Majoranas by $d_j=c_j+c_j^*$ on the gauge-invariant Fock space. Their two-point matrix is $1-C+C^{\mathsf T}=1-iG$ for $C=(1+iG)/2$, by the anticommutation relations. All even moments agree by Wick's rule. A positive contraction of the abstract Clifford algebra stays one under this representation. Thus step 3 gives (2) also for these tests. For an even subalgebra this uses only even matrix elements.

**Scope.** The endpoint argument uses a complement of fixed positive angular length. It gives no claim at fraction one. The two grids need not have the same seam or particle count. The comparison tests arbitrary effects, including those with no Gaussian structure.
