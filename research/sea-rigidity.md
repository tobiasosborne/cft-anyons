# Can a fixed interaction keep the free sea and discard the mixed pairs?

*17 December 2026. T29, by GPT-6.3 Astra. [Conditional review by Opus 5.5](reviews/sea-rigidity.md).*

**Question.** Could a better fixed filter, or a single new local density altogether, replace the size-dependent penalty in [T15](wick-penalty.md) with the same comparison of states?

**Result under the inputs below.** A fixed even periodic finite-range interaction with eigenvectors approaching the half-filled sea must already be quadratic on the ring. It may have staggered pairing. Its heat cannot retain pairs at each Fermi point separately and discard every pair straddling the two points. This rules out the [T21](exceptional-chain.md) **spin** target in the unchanged T15 comparison, even at one positive time. [T30](first-band.md) also excludes a purely spectral match when the microscopic ground states converge locally to this sea. An interacting vacuum or a direct fusion-chain interaction remains possible.

## 1. Stationarity of the sea

**Inputs.** Let $d\ge1$ be fixed. Take the finite CAR on $n$ sites with $d$ complex modes per site. Use the antiperiodic seam $c_{x+n,a}=-c_{x,a}$, and
$$
 K_n=\frac{2\pi}n(\mathbb Z+\tfrac12)\pmod {2\pi},\quad
 c_{x,a}=\frac1{\sqrt n}\sum_{k\in K_n}e^{ikx}a_{k,a},\quad
 H^0_n=\sum_{k,a}(-2\cos k)a_{k,a}^*a_{k,a}.
$$
The sea $\Omega_n$ fills $I=(-\pi/2,\pi/2)$ and has even parity for $4\mid n$. Let $\tau$ shift the $c$'s by one with this seam. Fix an even period $L$ (double an odd period) and a range $R$. Take sizes tending to infinity with $4,L\mid n$. For fixed even self-adjoint CAR polynomials $h_j$ supported in $[0,R-1]$, set
$$
 A_n=\sum_{x=0}^{n-1}\tau^x(h_{x\bmod L}).
$$
All statements about the interaction refer to the sum, allowing telescoping densities. Calculations may use the full CAR even if the states are restricted to even parity.

**Output T29.1.** Suppose normalised eigenvectors of $A_n$ converge in norm up to phase to $\Omega_n$. Then on every sufficiently large compatible ring,
$$
 A_n=e_n1+\sum_{k\in K_n\cap I}\sum_{\alpha,\beta=1}^{2d}
       h_{\alpha\beta}(k)f_{k,\alpha}^* f_{k,\beta},\qquad
 (f_{k,a}^*,f_{k,d+a}^*)=(a_{k,a},a^*_{\pi-k,a}).                   \tag{1}
$$
Here $h(k)$ is a Hermitian trigonometric-polynomial matrix independent of $n$. The same conclusion holds if the eigenvector states converge to the sea on each fixed even local observable **averaged over translations by $L$**. This means that the two expectations of the average differ by $o(1)$.

**⟨1⟩1.** For $E_n^0$ the sea energy,
$$
 0\le \frac2n\|(H^0_n-E_n^0)^{1/2}A_n\Omega_n\|^2
   = \frac1n\langle\Omega_n,[A_n,[H^0_n,A_n]]\Omega_n\rangle
   \longrightarrow0.                                                  \tag{2}
$$

**Proof.** Expand the brackets on the sea and use $H^0_n\ge E_n^0$. The expectation of the outer commutator on an eigenvector of $A_n$ is zero. In position space $H_n^0$ is nearest-neighbour hopping by Fourier inversion. Even disjoint terms commute. Thus the double commutator divided by $n$ is a fixed finite sum of translation averages of even local terms once $n>4R+4$. This gives the conclusion under local convergence and also under norm convergence, since the averages have bounded norm.

**⟨1⟩2.** In a common set of Fourier variables all flips created from the sea have momenta in the same open half-circle.

**Proof.** Use letters
$$
 b_{x,a}=c_{x,a},\quad b_{x,d+a}=(-1)^xc_{x,a}^*,\qquad
 b_\alpha(k)=(a_{k,a},a^*_{\pi-k,a})_\alpha,
$$
where the last tuple is ordered with all annihilators first. Both types have expansion $n^{-1/2}\sum_ke^{ikx} b_\alpha(k)$. The real-space change adds only period two. On $I$ the letters are mutually distinct flip creators $f^*_{k,\alpha}$ with excitation energy $2\cos k$. Outside $I$ they are the corresponding annihilators, with momentum replaced by $\pi-k$ and types exchanged. The grid omits the endpoints.

**⟨1⟩3.** For the largest remaining even degree $m\ge2$ write the degree-$m$ part of $A_n$ as
$$
 \frac{n^{1-m/2}}{m!}\sum_{Q,\boldsymbol\alpha}
 \sum_{\substack{\boldsymbol k\in K_n^m\\\sum k_i=Q}}
 P^Q_{\boldsymbol\alpha}(\boldsymbol k)
 [b_{\alpha_1}(k_1)\cdots b_{\alpha_m}(k_m)]_\wedge .                 \tag{3}
$$
Here $Q\in(2\pi/L)\mathbb Z\bmod 2\pi$, the bracket is the signed average over permutations, and $P$ is a trigonometric polynomial, alternating under simultaneous permutations of the types and momenta, independent of $n$.

> **⟨2⟩1.** Each polynomial at a site is a sum of alternating products of local letters of even degrees.
>
> **Proof.** Replacing a monomial by its alternating part leaves a sum of lower degrees because each adjacent swap introduces just a scalar anticommutator. Perform the expansion before translating. Its coefficients in the $b$ letters are periodic in the anchor by ⟨1⟩2.
>
> **⟨2⟩2.** A translated alternating product yields only the indicated momentum equations.
>
> **Proof.** Resolve each period-$L$ coefficient into waves $e^{-iQx}$. The offsets inside the product contribute a fixed monomial in $e^{ik_j}$. The sum over anchors is $n$ at $\sum k_i=Q$ modulo $2\pi$ and zero otherwise, since $m$ is even. The alternating product lets us replace the coefficient by its signed sum over simultaneous permutations divided by $m!$.
>
> **⟨2⟩QED.** The signed sum is $P$. The alternating products give an exact expansion at every degree, with all lower-degree corrections already included.

**⟨1⟩4.** On each slice $\sum k_i=Q$ meeting $I^m$, $P^Q_{\boldsymbol\alpha}$ vanishes on the *whole* slice.

> **⟨2⟩1.** Only (3) contributes to the $m$-flip component of $A_n\Omega_n$. Its contribution to (2) is
> $$
> \frac{2n^{1-m}}{m!}\sum_{Q,\boldsymbol\alpha}
> \sum_{\substack{\boldsymbol k\in(K_n\cap I)^m\\\sum k_i=Q}}
>      \left(\sum_i2\cos k_i\right)|P^Q_{\boldsymbol\alpha}(\boldsymbol k)|^2 .
> $$
>
> **Proof.** An annihilator loses at least one potential flip. For distinct creators the alternating product is their ordered product. Repeated pairs $(k,\alpha)$ have zero coefficient. The $m!$ orderings of a set of creators give identical contributions to its amplitude in (3). Distinct sets give orthogonal free-energy eigenvectors. Summing over ordered tuples in the squared norm therefore needs one factor $1/m!$.
>
> **⟨2⟩2.** Each polynomial vanishes on the relatively open intersection with $I^m$.
>
> **Proof.** If it were nonzero somewhere there, a small open box in the first $m-1$ momenta would keep the last momentum $Q-\sum_{i<m}k_i$ in $I$, and the energy and modulus bounded below by positive constants. For every choice of grid points in that box the last momentum is on the NS grid, since $m-1$ is odd and $L\mid n$. There are at least $c n^{m-1}$ such choices for all large sizes. This contradicts (2).
>
> **⟨2⟩QED.** Substitution of the last momentum leaves a trigonometric polynomial in $m-1$ variables vanishing on a box. Fix all but one variable and multiply by a power of its exponential to obtain an ordinary polynomial with infinitely many roots. Iterate over the variables.

**⟨1⟩5.** Only degree two with $Q=\pi$ and degree zero can survive.

**Proof.** For $m\ge4$ the open interval $(-m\pi/2,m\pi/2)$ covers the circle modulo $2\pi$. Every slice therefore meets $I^m$. By ⟨1⟩4 the whole term (3) vanishes exactly on all compatible grids. Repeat for the next lower degree. For $m=2$, the interval is $(-\pi,\pi)$, omitting just the class of $\pi$.

**⟨1⟩QED.** In every surviving pair exactly one momentum belongs to $I$. Its partner is $\pi-k$. Moving the flip creator first leaves a scalar and the quadratic form (1) with fixed trigonometric coefficients. Self-adjointness gives Hermiticity on the one-flip spaces and hence by continuity throughout $I$. In particular the sea is an exact eigenvector. The exceptional channel allows ordinary hopping and pairing of total physical momentum $\pi$.

## 2. A test on the first pairs

**Inputs.** Restrict $A_n$ to the even sector. Choose arbitrary scalars $a_n>0$, $b_n\in\mathbb R$ and one $s>0$. Put $G_n=\exp[-s(a_n A_n+b_n1)]$. Let $U_\pm$ be the two $2d$-dimensional spaces of single flips with $k=\pm(\pi/2-\pi/n)$ in (1). Identify each of
$$
       \Lambda^2 U_+,\quad \Lambda^2 U_-,\quad U_+\wedge U_-
$$
with its two-flip subspace above $\Omega_n$. Write $g_{++},g_{--},g_{+-}$ for the traces of the compressions of $G_n$ to them.

**Output T29.2.** If the top eigenvector of $G_n$ can be chosen to approach the sea up to phase, then eventually
$$
                 g_{+-}^2\ \ge\ 4g_{++}g_{--}.                       \tag{4}
$$
In particular [T15 (6)](wick-penalty.md#5-periodic-exclusion-and-heat) for the spin prescription of [T21 §1](exceptional-chain.md#1-prescription) is impossible for this class, even with operator norm in place of trace norm and at a single $s>0$. Explicitly, take $d=21$ and $I_n,P,D$ from T15. Then $I_nG_nI_n^*$ cannot converge in norm to $Pe^{-sD}P$.

**⟨1⟩1.** The top-vector hypothesis implies (4).

**Proof.** The scalar function defining the heat is injective, so the vectors are eigenvectors of $A_n$. Apply T29.1. Set $X_\pm=\exp[-sa_n h(\pm(\pi/2-\pi/n))]$ and $u=\exp[-s(a_n e_n+b_n)]$. Diagonalise the two one-flip matrices separately. On a two-flip word the eigenvalues of $G_n$ are $u$ times the product of the two one-flip weights. Thus
$$
 g_{\pm\pm}=\tfrac u2\big((\operatorname{tr}X_\pm)^2-\operatorname{tr}(X_\pm^2)\big),
 \qquad g_{+-}=u\,\operatorname{tr}X_+\operatorname{tr}X_- .
$$
Dropping the nonnegative square traces gives (4). This calculation does not assume a sign for $h(k)$.

**⟨1⟩2.** Operator-norm heat convergence in the T15 comparison gives the top-vector hypothesis.

**Proof.** In that identification the sea is the fixed vacuum vector. The claimed limiting heat fixes it and has norm at most $e^{-s}$ on its orthogonal complement by even NS grading. For norm error $\delta_n$ a top vector has expectation at least $1-2\delta_n$ against the limiting heat by testing first on the vacuum. Its squared component orthogonal to the vacuum is at most $2\delta_n/(1-e^{-s})$. For $\delta_n<1$ its eigenvalue is positive, so it lies in the range of $I_n$ and is the image of a top vector on the ring. One may first compress the comparison to the even NS summand if a periodic sector is also present.

**⟨1⟩3.** In the T21 target the two same-edge traces tend, in some order, to $3e^{-s}$ and $14e^{-s}$. The mixed trace tends to zero.

**Proof.** In [T15 §1](wick-penalty.md#1-data-in-the-two-branches) the two single-flip spaces are the branch modes of grade $1/2$. Holes and particles at one edge span the same space as its $2d$ real modes. At grade one the same-edge pairs exhaust that branch. By [T17 §2](exceptional-kernel.md#2-why-equality-of-energies-is-sufficient) the two retained branch spaces have only even parity separately. Their grade-one spaces are the currents of $\mathfrak{su}(2)$ and $\mathfrak g_2$, of dimensions three and fourteen. The extra affine highest vector on the triplet branch first occurs at grade seven. The spectator current acts on a vacuum spectator factor. Thus no mixed pair survives. These compressions have fixed dimensions, so operator norm controls their traces.

**⟨1⟩QED.** The limiting right side of (4) would be $168e^{-2s}>0$ and the left side zero. This contradiction proves the assertion.

**Scope.** The restriction is the comparison with the *bare* sea and its first flips. A fixed parity-even spin interaction on fixed blocks fits §1 when its even Jordan–Wigner image is the stated cyclic CAR sum. Parity-odd spin terms are outside the class. A telescoping density can be interacting without contributing to $A_n$. No nonzero interacting sum escapes T29.1. No claim is made for added local degrees of freedom, constraints on the Hilbert space, an interacting reference vacuum, an arbitrary change of comparison, or a size-dependent relative strength. In particular T29 does not decide the nearest-neighbour half-$E_8$ path chain.


**Variable strengths.** [Supplement S1](reviews/sea-rigidity.md#supplement-s1-on-relative-strengths) applies the stationarity test to each limit of a normalised finite list of coefficients. Its conclusion concerns the fixed limiting sum. A relatively vanishing interaction could survive an overall rescaling.

**Diagnostics.** [Eight-site Fock checks](../tests/test_sea_rigidity.py) compare the four-flip amplitudes of a density interaction with the Fourier symbol at three modulations, distinguish uniform from staggered pairing and test (4) with pairing present.
