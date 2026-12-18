# Can three vacuum harmonics certify all the others?

*18 December 2026. R39. The GPT-6.3 Astra prover found the divided-difference argument. The GPT-6.3 Astra coordinator replaced the third-moment step by concavity and developed the disk criterion. [Review record](reviews/three-harmonics.md).*

**Question.** The wave test of [R33](cup-wave.md) asks for one limit at each integer momentum. How many of those limits are independent?

**Idea.** Locality in real time fixes a polynomial in the squared momentum. Reflection after exchanging space and imaginary time gives inequalities for divided differences in that same variable. On three harmonics a wave saturates the static inequality. For the other harmonics the dynamic inequality and concavity then squeeze the energy distribution to one point.

## 1. The limiting first moment

**Inputs.** Use [R32 §§1–2](cup-mode-bound.md), with the uniform cups and buffered crossing assumptions of [A48 §§2–3](charged-heat.md). Take the further extraction with full energy-mode limits there. Use $H_N=\lambda D_N$, $E_{m,N}$, $H$, $E_m$ and the vacuum $\Omega$ of R33 §1, $\lambda>0$, **without** its tests. For each integer $m$ define a positive measure on the energy half-line by
$$
      \mu_m(B)=\tfrac12\sum_{\sigma=\pm1}
                \|1_B(H)E_{\sigma m}\Omega\|^2 .
$$
For $x=m^2$ put
$$
       M(x)=\int e\,d\mu_m(e),\qquad
       C_s(x)=\int\frac{e}{e^2+s^2}\,d\mu_m(e)\quad(s\ge0).
$$
At $s=0$ use the inverse on positive energies. The finite measures using $H_N,E_{\sigma m,N},\Omega_N$ are denoted by $\mu_{m,N}$.

**Output R39.1.** There are real constants $A,B$ such that
$$
                    M(x)=Ax+Bx^2                                     \tag{1}
$$
on the squares. This concerns the first moment **after** the norm limit. It does not identify it with the limit of finite first moments.

**⟨1⟩1.** $\mu_0=0$. Each fixed $\mu_{m,N}$ at all sufficiently large $N$ and its limit are supported above a common strictly positive gap. At fixed $m$ the integrals of bounded continuous functions converge. Also $M(m^2)\le C(1+|m|)^4$.

**Proof.** $E_{0,N}\Omega_N=0$. For fixed nonzero $m$, translation by a cell multiplies the vacuum output by a nontrivial character for $N>|m|$, by [A2](annulus-lattice.md) and vacuum invariance. Apply A48.2–3 for simplicity, the gap and ordered energy convergence, and R32.2 for full norm convergence. Bounded continuous multipliers converge first on finite coordinate lists and then on these outputs by the norm bounds. Truncate the energy weight from above, apply R32.2 (3) and pass to the supremum for the first moment.

**⟨1⟩2.** On the spatial circle the distribution with Fourier coefficients $\int\sin(te)\,d\mu_m(e)$ vanishes against each smooth test supported away from zero for all sufficiently small $|t|$ depending on the support.

> **⟨2⟩1.** For real smooth functions $f,g$ on the circle in turns with separated supports the limiting vacuum expectation of the commutator of the energy smeared with $f$ at time $t$ and that with $g$ at time zero vanishes for sufficiently small $|t|$.
>
> **Proof.** Use the finite smearing $\sum_m\widehat f_m E_{m,N}$. Apart from a scalar it is supported within two cells of the support of $f$ and has norm $O_f(N^2)$. The exponential estimate of [L83.2 step 2 and QED](local-time-limit.md) approximates its evolution inside a disjoint collar with error bounded by a polynomial times an exponentially small factor. Multiply by the polynomial bound for the other smearing. The vacuum expectations pass to the limit by pairing the two evolved and unevolved outputs. Use step 1 and R32.2 for the finite coordinates and rapid Fourier decay for uniform tails.
>
> **⟨2⟩2.** For even $f,g$ the resulting commutator expectation is
> $$
>            -2i\sum_m\widehat f_m\widehat g_m
>                                  \int\sin(te)\,d\mu_m(e).
> $$
>
> **Proof.** At fixed indices the finite vacuum pairing of two output modes vanishes unless the indices agree modulo $N$ by translation. The limit therefore pairs equal indices. The two orders use opposite signs of time. Evenness averages the two momentum signs, giving the formula by the summable tails of ⟨2⟩1.
>
> **⟨2⟩QED.** The coefficients are even, so take the even part of the test as $g$. Take for $f$ even nonnegative smooth approximate identities at zero with integral one. Keep a fixed positive clearance from $\operatorname{supp}g$ throughout, so the range of short times is common. Their coefficients are bounded by one and tend to one at each mode. Use ⟨2⟩2 and step 1.

**⟨1⟩QED.** Differentiate the pairing in step 2 once at zero using $|\sin(te)/t|\le e$ and step 1. The distribution with coefficients $M(m^2)$ is supported at zero. Its action is bounded by the supremum norms through six derivatives by the growth bound and summation of Fourier coefficients. If those six derivatives and the value vanish at zero, multiply the test by a cutoff equal to one near zero and supported within distance $\epsilon$, with derivatives of order $j$ bounded by $C_j\epsilon^{-j}$. Taylor's formula makes the product tend to zero in the six norms and the value norm. The distribution thus depends only on this finite jet. Its coefficients are polynomial in $m$, even, of degree at most four by growth and zero at zero by step 1. This gives (1).

## 2. Positive divided differences

**Inputs.** Keep §1. For distinct nodes put
$$
      [x_0,\ldots,x_k]F=
          \sum_{j=0}^k F(x_j)\Big/\prod_{i\ne j}(x_j-x_i).
$$
This is the leading coefficient of the degree at most $k$ interpolation polynomial by the Lagrange formula.

**Output R39.2.** On positive square nodes,
$$
                   [x_0,x_1,x_2]C_0\ge0.                              \tag{2}
$$
For each $s>0$ on nonnegative square nodes,
$$
          [x_0,x_1,x_2,x_3,x_4]\big((x+s^2)^2 C_s(x)\big)\ge0.         \tag{3}
$$
In (2) if equality holds for one triple, it holds for every triple. In (3) the same holds between five-node lists **both containing zero** at the same $s$.

**⟨1⟩1.** At fixed $N$, time circumference $T>0$, time mesh with $L$ rows and frequency $2\pi k/T$, consider the mesh version of the cosine susceptibility $\chi_h(p,k)$ in R32.1. Use the same dimension weights and the exact continuous-time real centering at this $N,T$. Put
$$
      p=2\pi m/N,\qquad X=N^2\sin^2(\pi m/N)/\pi^2 .
$$
As a function of $X$ on this finite list the mesh expression has the form
$$
                 a+bX+\sum_{\alpha>0}\frac{w_\alpha}{X+\alpha}
                                 +w_*1_{\{X=0\}},                     \tag{4}
$$
with finitely many $w_\alpha,w_*\ge0$. There is no sign condition on $a,b$.

> **⟨2⟩1.** At spatial separations $2\le r\le N-2$ the inverse Fourier coefficients are nonnegative sums of functions $z^r+z^{N-r}$ with $0<z\le1$ and weights independent of $r$.
>
> **Proof.** Use the grid of [A52.2](turned-ring.md) with $h=T/L$ there, and the change of reading of [A60.1](cup-pressure.md). The insertion $h_j$ minus its scalar is on two cells and is fixed by the reflected adjoint. Its middle bond is invariant and its two outer terms interchange, by the cup reflection of R32.1 step 4 ⟨2⟩1. Use the cell-centred columns and one turned seam avoiding the row cuts. If $B_\ell$ is this two-column strip at cut $\ell$, put $B_*=\sum_{\ell=0}^{L-1}e^{2\pi i k\ell/L}B_\ell$. At these separations use the two-insertion mesh sum of R32.1 step 4, now with strip width two. It averages
> $$
>             \frac{T}{L^2}\,
>             \frac{\operatorname{Tr}(B_*^*R^{r-2}B_*R^{N-r-2})}
>                  {\operatorname{Tr}R^N}
> $$
> over both signs of $k$ and $r\leftrightarrow N-r$. Here $R$ is the strictly positive turned unit transfer. This expression follows by expanding the two cut sums, with the adjoint keeping the original insertion time as in A52.2 step 3. In an eigenbasis of $R$ the factors depending on $r$ are $\rho^{r-2}\sigma^{N-r-2}$ and their reversals, with the same nonnegative squared entry weight for each pair. Absorb the positive constants, taking $z$ to be the smaller eigenvalue divided by the larger.
>
> **⟨2⟩2.** The mesh sum in ⟨2⟩1 uses the usual ordered products at the three remaining offsets, averaging the two orders on coincident cuts. These offsets only affect $a,b$ in (4).
>
> **Proof.** Use the even part in the spatial offset, equivalently both signs of $p$ in R32.1. The mesh expressions may also be replaced by their real parts throughout, since ⟨2⟩1 is real and the continuous-time susceptibility is real. Extend each function of ⟨2⟩1 to all $0\le r<N$. The remaining difference at $0,\pm1$ transforms to an affine function of $\cos p$ and hence of $X$.
>
> **⟨2⟩QED.** The discrete Fourier transform of the extended function at $z<1$ is
> $$
>             \frac{(1-z^N)(1-z^2)}
>                        {(1-z)^2+4z\sin^2(\pi m/N)}
> $$
> by two geometric sums. At $z=1$ it is a nonnegative multiple of the indicator of zero momentum. Use ⟨2⟩2.

**⟨1⟩2.** The assertions (2)–(3) hold for (4) at the corresponding distinct finite nodes $X_j$, including bounds between the two divided differences on any two fixed lists of the specified kind by constant multiples of one another, uniformly for large $N$ and all $L,T,k$.

**Proof.** The affine part drops out in both differences. A unit pole contributes $1/\prod_{j=0}^2(X_j+\alpha)$ to (2) and $(s^2-\alpha)^2/\prod_{j=0}^4(X_j+\alpha)$ to (3), by polynomial division and the elementary divided difference of a reciprocal. The latter follows by interpolating the reciprocal, multiplying by $X+\alpha$ and evaluating the error polynomial at $-\alpha$. For a fixed positive square the node tends to that square. Ratios of the positive-node factors between lists are therefore bounded above and below uniformly for all $\alpha>0$, and the zero factors for lists containing zero cancel. The indicator in (3) contributes $s^4$ divided by the product of the four positive nodes, again with comparable coefficients. Sum with the nonnegative weights in (4).

**⟨1⟩3.** For each fixed sufficiently large $N$, first send $L\to\infty$ at fixed $T,k$, then $T\to\infty$ with $2\pi k/T\to s/(\lambda N)$, taking $k=0$ at $s=0$. The limit of (4) multiplied by $\lambda N^2/2$ equals $\int e/(e^2+s^2)\,d\mu_{m,N}(e)$ on the chosen fixed indices.

**Proof.** At fixed volume the row powers converge uniformly through $L$ steps to the continuous-time evolutions and the cut sums are Riemann sums by R32.1 step 4 ⟨2⟩3. Terms on coincident cuts have total weight $T/L$ and bounded insertions for this limit. For the cold limit use R32.1 step 1 with $T$ in place of $N$ as time length. The simple joint ground has limiting weight one. Excited diagonal weights vanish even after multiplication by $T$. At zero momentum the centred observable is the centred Hamiltonian, with vanishing ground diagonal contribution even at frequency zero by the finite gap. At fixed nonzero momentum the expectation vanishes by translation. Each ground to excited pair and its reverse together give twice the sign-averaged squared matrix element of the unscaled mode times
$$
            \frac1N\frac{\Delta}{\Delta^2+(s/(\lambda N))^2},
                  \qquad e=\lambda N\Delta .
$$
The mode in R33 has an additional factor $\lambda N$, giving the stated multiplier.

**⟨1⟩QED.** Take step 3 at each size and then the size limit. By §1 step 1 the bounded multipliers converge in the integrals, using the common gap for $s=0$. All fixed nodes are distinct at large size and converge to the indicated squares. The inequalities and comparison constants of step 2 pass through these limits.

## 3. Propagation from three frequencies

**Inputs.** In §§1–2 assume that for three distinct positive integers $m$ the measure $\mu_m$ is supported on $\{m\}$. A zero measure qualifies.

**Output R39.3.** Every positive integer has the same support property. In particular for the physical conformal conclusion of [R34](cup-conformal.md), the additional vacuum tests in R33 can be restricted to
$$
     E_{\pm1,N}\Omega_N\longrightarrow0\ \text{in norm},\qquad
     \|(e^{-tH_N}-e^{-tm})E_{\pm m,N}\Omega_N\|\longrightarrow0
                      \quad(m=2,3)                                    \tag{5}
$$
for **one** fixed $t>0$. These tests only depend on the loop value, size and choice of time units.

**⟨1⟩1.** At every positive square $x$, $C_0(x)=M(x)/x$.

**Proof.** On the three tested nodes the equality follows from the support. Its right side is affine by (1). Thus (2) is an equality on this triple and hence on all triples by §2. Interpolate through two tested nodes.

**⟨1⟩2.** For $s>0$ and positive square $x=m^2$,
$$
                        C_s(x)\le M(x)/(x+s^2).                       \tag{6}
$$
Equality at this $s$ forces the support property.

**Proof.** If $M(x)=0$, use the gap. Otherwise use the probability measure $e\,d\mu_m(e)/M(x)$. By step 1 the mean of $u=1/e^2$ is $1/x$. The function $u\mapsto u/(1+s^2u)$ is strictly concave on $[0,\infty)$. Jensen's inequality gives (6) and equality forces $e=m$ almost surely.

**⟨1⟩3.** Equality holds in (6) on every square above the three tested nodes.

**Proof.** Use (3) on zero, the three tested nodes and the larger square $x$. Subtract the cubic polynomial $(x+s^2)M(x)$ inside the divided difference, which has no effect. The values at the first four nodes are zero. The denominator of the last value is positive, giving the reverse inequality to (6).

**⟨1⟩4.** Every positive integer has the support property.

**Proof.** Fix any $s>0$. Step 3 gives one equality in (3) on a list containing zero. By §2 use zero, the three tested nodes and any remaining positive square. The same polynomial subtraction forces the only remaining value to vanish. Apply step 2.

**⟨1⟩5.** The finite squared norms in (5) are determined by $d,N,\lambda,t$ alone.

**Proof.** By [G5](alternating.md), [G4](graph-circle.md) and [A45.2 step 1](path-heat.md), the unit ground lies in the span of noncrossing disk pairings. Their Gram matrix is $d$ to the number of glued loops and the action of each cup is the reconnection of [G3 §2](vacuum-circle.md). Quotient the formal pairing span by the kernel of this Gram matrix. The resulting matrices of the cup sum, its Fourier modes and its exponential at any fixed size are identical for every such realisation. The sum has the same maximum on this span and the same simple ground line. All vectors in (5) stay in the span.

**⟨1⟩QED.** The first condition in (5) gives the zero measure at index one. R33.1 step 1 at each sign gives the two other support conditions. Step 4 applies, and the sum of two positive measures supported on a singleton forces the support for each sign. R33.1 step 1 now gives all the wave tests. Use R33.3 and R34 under their remaining inputs. Step 5 gives the independence.

**Scope.** The argument reduces a countable family of questions to three harmonics. It supplies no limit in (5). The first moment in (1) is obtained by differentiating a limiting commutator. Differentiating before taking the limit would require control of an escaping energy moment, precisely the issue in [R21](flux-obstruction.md).
