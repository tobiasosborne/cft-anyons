# A finite-data annular prescription for the Haagerup double

*16 December 2026. HJ4, by GPT-6.3 Astra. [Conditional review by Gemini 4 Neon](reviews/haagerup-annulus.md).*

**Question.** Can we reach the chiral $c=8$ target with all its charges on actual fusion rings, despite the rigid low-weight obstructions in [HJ1](haagerup-current-test.md), [HJ2](haagerup-majorana.md) and [HJ3](haagerup-primes.md)?

**Result under the inputs below.** Take the finite algebraic data of the Haagerup algebra $S$ below, in addition to the category and its labelled centre. Subject to the cited continuum results, there is a uniform prescription for one cyclic local interaction at each size on blocks of $1\oplus\rho$ in $\mathcal H_3$. In the twelve simple annular spaces it gives the twelve irreducible chiral heat operators and bare rotations in the limit. The simultaneous algebra of bounded local observables on energy labels is precisely the diagonal representation of the net of $S$. The model uses a growing block size and potentially very sparse sizes. The prescription is an inverse construction with additional input. It presupposes the continuum theorems and proves a lattice realisation in the sense of [L17](net-annulus.md).

## 1. Imported results and finite data

We use the following results of Cédric Arhancet as **external preprint inputs**, including the exact computer-assisted claims. See [HJ9](haagerup-replay.md) for a subsequent partial replay of the supplied computations. The analytic theorems remain external. The application is also conditional on the general studies L14–L20, which have their own review statuses. The numbering in III refers to the linked Hexagon version v1.

- [I, §10.5, Theorems 10.9–10.10, pp. 32–34](https://arxiv.org/pdf/2611.01618v2#page=32) gives the weight-one and weight-two generators and unitary structure of the conformal subalgebra $S\subset V_{E_6\oplus A_2}$. Its two current levels are $(3,13)$. The generator spaces are defined over $\mathbb Q(\sqrt{13},\sqrt{-3})$ in lattice coordinates. The character in the PCT involution there has algebraic values on a lattice basis.
- [III, Theorems 2.1–2.2, pp. 5–6](https://hexagonmath.org/pdf/2611.00164v1#page=5) collects strong generation through weight three, strong rationality, the twelve modules and $\dim A(S)=36625$. The first positive weight dimensions in the vacuum are $6,120,956,6010$. See also [I, Theorem 10.21](https://arxiv.org/pdf/2611.01618v2#page=40).
- [III, Theorem 3.1, pp. 7–8](https://hexagonmath.org/pdf/2611.00164v1#page=7) and [Theorem 6.1, p. 25](https://hexagonmath.org/pdf/2611.00164v1#page=25) give the completely rational conformal net and braided identification with $Z(\mathcal H_3)$. Use the Connes-fusion braiding compared to the VOA braiding in III, Theorems 5.1(2) and 6.1(2), so that $\theta_X=e^{2\pi i h_X}$ as required by L17. The possible reversal in [III, Remark 5.2](https://hexagonmath.org/pdf/2611.00164v1#page=24) cannot simply be ignored when labelling bare rotations. [III, Proposition 4.8, p. 14](https://hexagonmath.org/pdf/2611.00164v1#page=14) gives thermal trace class in every sector. Complete rationality supplies split and strong additivity. Localisation and Haag duality are as in [L16 §1](net-matrices.md).
- [III, §5.1 and Theorem 5.1, pp. 22–23](https://hexagonmath.org/pdf/2611.00164v1#page=23), applied via its Theorem 6.1, gives unitarity, strong integrability of every unitary module, the comparison of the closed smearings, and twist matching. Strong locality is also covered by [II, Theorem 4.5](https://arxiv.org/pdf/2611.03560v2#page=23).

One can give the finite subspaces of lattice states in weights one and two, the lattice cocycle and the unitary structure as data in place of a table of singular products. Take the PCT-stable quasi-primary complements to the derivatives through weight three. They admit algebraic Hermitian bases by taking real and imaginary parts for the involution $a\mapsto(-1)^{d_a}\mathrm{PCT}(a)$ and applying finite algebraic linear algebra. Include the conformal vector. These fields strongly generate by the cited theorem and the orthogonal decomposition into derivatives and $\ker L_1$. To obtain the weight-three space from the two given spaces, enumerate iterated mode words of the given generators at that weight until their span has the known dimension $956$. The same procedure is available for any needed low weight with known dimension. All operations on fixed finite lattice states are finite at a specified mode by the Heisenberg and lattice exponential formulas. For the singular products one needs only weights through five. At each such weight enumerate all strong spanning words of that weight and solve for the product in their span in the ambient lattice coordinates. This works also at weight five without its dimension.

The [top-space table in I, Table 2, p. 24, case II](https://arxiv.org/pdf/2611.01618v2#page=24) and III, Theorem 2.2 give the following checks, in the order $0,b,a,c_0,c_1,c_2,d_1,\ldots,d_6$:
$$
 \begin{split}
 h&=(0,1,1,1,1/3,2/3,6/13,11/13,15/13,5/13,7/13,8/13),\\
 r&=(1,80,81,81,3,27,7,42,119,5,13,14),\qquad \sum r_i^2=36625 .
 \end{split}
$$
In particular the lowest energy and the dimension distinguish all except the two blocks $a,c_0$. Even the horizontal actions on these two tops coincide up to equivalence. Give the matching with the chosen braided equivalence, including this pair. One must not infer that either order is valid merely because the twists coincide. For a concrete interface give a word combination in Zhu's algebra with distinct specified top data for the two blocks, together with the bit assigning the first result to an intrinsic name. Compute its action on the algebraic tops produced by [L20](net-algebraic.md), independent of the order in which the search found them. For example, the eigenvalue of $o(\omega_2)$ on the $H''_0=6$ line in [HJ5](haagerup-tops.md) supplies such data. Alternatively one can give a central primitive idempotent as a word combination and specify its label. Computing the unordered pair of idempotents alone leaves the bit open.

## 2. Linear energy estimate for the actual generators

For [L19](net-resolvents.md) we use only the Hermitian quasi-primaries through weight **two**. They generate as a vertex algebra by the construction of $S$. The energy estimate can be proved in the ambient lattice vacuum. Write $D=L_0$, take a homogeneous vector $\xi$ of energy $E$ and use the scalar product of I, Theorem 10.10.

For a fixed Hermitian weight-one current $J$,
$$
       \sum_{p\ge0}\|J_p\xi\|^2\le C(E+1)\|\xi\|^2 .                   \tag{1}
$$
Indeed for a Cartan current this follows from the lattice energy $\|\lambda\|^2/2$ on momentum $\lambda$ and the sum of oscillator number energies. The character change of scalar product is constant on each momentum space. The complex span of unitary rotations of Cartan currents by Hermitian current zero modes contains all currents. To see it, the rotations preserve each grade and their action on currents is the finite-dimensional adjoint action by the zero-mode commutator. Differentiating within their finite-dimensional span gives brackets with all weight-one currents by complex linearity. Bracketing with a Cartan element nonorthogonal to a given root gives that root current. All weight-one states are Cartan or root combinations. Thus (1) follows by a finite linear combination and Cauchy–Schwarz. Also $[J_p,J_{-p}]=p\|J\|^2 1$ for $p>0$, so each mode of either sign has norm at most $C'(E+1+|p|)^{1/2}$ on this grade.

The root currents generate the lattice momentum states together with the Cartan currents. Indeed the leading term of the product with the exponential of a simple root or its negative gives a nonzero multiple of the exponential of the sum. The lattice is generated by its roots. The Heisenberg creation modes give all oscillators. Sorting the current words by the current commutator shows that weight two is spanned by current derivatives and normal products. This also follows from the ambient affine description in [I, p. 25](https://arxiv.org/pdf/2611.01618v2#page=25).

For a normal product of Hermitian currents $A,B$ the energy mode $m$ is
$$
          \sum_{p<0} A_p B_{m-p}+\sum_{p\ge0} B_{m-p} A_p .
$$
Test against a unit vector of grade $E-m$ when that grade exists. In the first sum move $A_p$ to the bra, and in the second move $B_{m-p}$ to the bra. Except for $m<p<0$ in the first sum or $0\le p<m$ in the second, the two modes applied to the bra and ket have nonnegative indices. Thus (1) and Cauchy–Schwarz bound each regular sum in absolute value by $C\sqrt{E+1}\sqrt{E-m+1}\|\xi\|$. There are at most $|m|$ exceptions, each bounded by $C(E+1+2|m|)\|\xi\|$ by the single-mode estimates. Derivatives have just a linear mode factor. Different input grades have orthogonal output grades at fixed $m$. Consequently for each of the chosen generators,
$$
             \|a_m\xi\|\le C_a(1+|m|)^2\|(1+D)\xi\|
$$
on all finite sums of grades. Conformality and the inherited norm restrict the estimate to $S$. No assertion that an arbitrary weight-three mode satisfies a linear bound is needed.

## 3. The homogeneous chain

Give the unitary fusion data of $\mathcal H_3$, including its associator and central crossings. Use $Y=c=1\oplus\rho$. By [the fusion rules (1), p. 1](https://arxiv.org/pdf/2610.14441#page=1), $\rho^2=1+\rho+\alpha\rho+\alpha^2\rho$ and $\alpha^3=1$. The square of $Y$ therefore has at least two unit copies and its cube contains all six simples. The fusion ring alone does not distinguish the required associator.

Apply L20 with the dimension and products above. L19 and §2 give computable bounded matrix entries simultaneously in the twelve sectors. Apply the finite tests of [L18](net-search.md) at accuracy $1/m$ with $t_X=h_X$. They terminate by the continuum facts of §1 and [L16](net-matrices.md). Use a large integer for the complementary energy in L18, for example $(n+nd+2+\max_X\lceil h_{X,M_X}\rceil)^2$ where $d$ is the coarse dimension. The bounds on all finite matrices can thus be chosen algebraically. Choose the [L15](sparse-sweep.md) size $N=nR$ increasing and satisfying its three inequalities. The local interaction is [L14 (2)](mobile-sweep.md) with the restricted clock of L15 and its last-head matrices, using $s_N=N^2$. The terms are determined without choosing a continuum split factor, a charge localiser or an infinite-dimensional matrix as additional input.

By L17 and L18 the same term and its translates work for every actual puncture $X^\vee$ on
$$
     \operatorname{Hom}_{\mathcal H_3}
      \big(F(X^\vee),(Y^{\otimes m_N})^{\otimes N}\big).
$$
The interaction range is at most $2m_N=O(\log N)$ in the original slots. The norms grow at most polynomially in $N$. The full positive-time heat converges in trace norm on the comparisons, with all multiplicities, and real time and sampled bare block rotations converge on energy labels. The products and all common bounded local limits of [L17 §§3–4](net-annulus.md) give the chiral net and the stated sector actions. This recovers the weight-two $(1,7)$ multiplet as part of the limiting theory without embedding it in an unextended quadratic fermion kernel.

**Limits.** The continuum identification and the sector matching are imported. There is no practical size bound from the search, no fixed translation period in original slots, and no implication for a natural nearest-neighbour $\rho$ chain. The proof does not provide a local refinement circuit for all microscopic states or compute a lattice exchange matrix independently of the given equivalence. The existence of finite certificates in the cited preprints and the validity of L7–L8, L10 and L14–L20 are separate review questions.
