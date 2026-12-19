# Can wavelet refinement prove a physical gap and heat bound?

*19 December 2026. PR95, by GPT-6.3 Astra. [Review](../reviews/reconstruction/refinement-energy.md).*

**Yes, with a lower bound that includes the discarded degrees of freedom.** In §1 a first-power inequality on a single refinement step propagates a finite list of spectral margins and gives a heat bound at every positive time. No continuum operator or proposed list of limiting energies is required.

For the wave law there is more to prove. Sections 2–3 use a higher moment of the same comparison and the decay under repeated compression of two local words. One word is the microscopic energy density. The other compares its double commutator with a lattice second difference. A finite resonance test removes the first harmonic. For local preparation we give an additional channel condition in the reflection setting. Sections 4–5 verify these hypotheses on all sufficiently large even rings of a blocked Ising chain, with local circuit refinements of growing width.

An isometry carrying a proposed Virasoro action can certify excitations on its image. A separate low-energy sector could escape that image. The test below bounds the energy cost and the number of the omitted states, and checks propagation using the **actual** microscopic sum.

## 1. One refinement step and a finite spectral margin

**Inputs.** Use the [PR1 §1](principle.md#1-the-underlying-data) lattice on a nontrivial unitary fusion category, with fixed site, finite-range Hermitian density $h_j$ and translations, all simple punctures once and common unit ground subtraction. Write $S_n=\sum_j h_j$, $D_n=n(S_n-e_n1)$ on the joint space $K_n$. Take sizes on one infinite schedule. Fix $0<\alpha\le\beta<1$. Every size outside a finite nonempty set of base sizes has a designated smaller scheduled predecessor $m$ with $\alpha n\le m\le\beta n$. A predecessor chain ends in the base set.

For each step take a finite detail space $F_n$ with a nonnegative integer number operator $N_n$ and one zero vector up to scalars, denoted $0_n$ of unit norm. Require, with fixed $A,C$,
$$
               \dim\ker(N_n-l)\le {\lceil An\rceil\choose l}C^l
                                      \qquad(l\ge1).
$$
Allow an isometric analysis map $U_n:K_n\to K_m\otimes F_n$. Require its image to contain $K_m\otimes0_n$, and the synthesis $V_n\xi=U_n^*(\xi\otimes0_n)$ to preserve each puncture. No condition on the labels carried by nonzero details is required. Put
$$
      B_n=D_m\otimes1+\gamma n\,1\otimes N_n ,\qquad \gamma>0 .
$$
For one odd positive integer $p$, assume the finite matrix inequality
$$
       U_n^*(1+B_n)^p U_n\le (1+\epsilon_n)(1+D_n)^p,
      \qquad 0\le\epsilon_n\le L n^{-\delta},\quad\delta>0 .          \tag{1}
$$
In particular **$p=1$ suffices for this section**. Define $a_n=(1+\epsilon_n)^{-1/p}$ and let $r$ be any positive lower bound for the product of the $a_n$ along every predecessor chain, including the empty product. If $n_*$ is the smallest nonbase size, one may take
$$
                  r=\exp\left(-\frac{L n_*^{-\delta}}
                                         {p(1-\beta^\delta)}\right). \tag{2}
$$

**Output PR95.1.** Suppose each base ring has a simple unit zero and all other joint eigenvalues at least $g>0$. With $g_*=\min(g,\gamma n_*)$, require
$$
                         r(1+g_*)>1 .                                \tag{3}
$$
Then the same unit zeros are simple on the whole schedule, the joint gap is at least $r(1+g_*)-1$, and $\log\operatorname{Tr}e^{-sD_n}\le C'/s$ for $0<s\le1$, uniformly. If on each base ring at most $b$ unit eigenvalues are below $w>0$, then at most $b$ unit eigenvalues are below
$$
                        w'=r(1+\min(w,\gamma n_*))-1                 \tag{4}
$$
at every size. The latter assertion will be used with $b=2$. No upper bound on the lowest energy in every puncture follows here.

**⟨1⟩1.** In increasing order the $j$-th eigenvalue of $D_n$ satisfies
$$
                          1+\lambda_j(D_n)\ge a_n(1+\lambda_j(B_n)).
$$

**Proof.** By min–max the eigenvalues of the compression on the left of (1) are at least the corresponding full ones. Use the other inequality in (1) and monotonicity of the odd power on the entire real line. This does not presuppose positivity in the nonunit punctures.

**⟨1⟩2.** The gap and the unit rank assertion hold.

> **⟨2⟩1.** Equation (2) is a valid product bound.
>
> **Proof.** Sum $\log(1+\epsilon_n)\le L n^{-\delta}$ along the chain. Starting with the last nonbase size and reading back, sizes increase by a factor at least $1/\beta$.
>
> **⟨2⟩2.** If the predecessor is nonnegative, the second joint eigenvalue of $B_n$ is at least the smaller of the predecessor gap and $\gamma n$.
>
> **Proof.** Its zero-detail space has exactly the predecessor spectrum. Every remaining level pays $\gamma n$ or more. Apply step 1 and iterate from the base. At a cutoff by the detail cost use $1+\gamma n\ge1+g_*$ and keep the product of factors from that point onward. Even the full product leaves a positive lower bound for the second eigenvalue by (3). Since the unit copy always has a zero by definition, it must be the unique lowest eigenvalue. This proves nonnegativity at each step of the induction.
>
> **⟨2⟩QED.** On the unit input the analysis image lies in the sum of the predecessor unit space with zero detail and the full positive-detail space. Indeed the other zero-detail sectors are orthogonal by the hypothesis on $V_n$. Apply the same min–max argument there to the level above the first $b$ eigenvalues, with absent levels interpreted as $+\infty$. This gives (4).

**⟨1⟩3.** For $Z_n(s)=\operatorname{Tr}e^{-s D_n}$,
$$
              Z_n(s)\le e^{s(1-a_n)}Z_m(a_ns)
                        (1+C e^{-a_ns\gamma n})^{\lceil An\rceil}.
$$

**Proof.** Sum the exponential estimate from step 1. Extending the sum to all indices of $B_n$ only increases it. Use its tensor form and the multiplicity assumption.

**⟨1⟩QED.** Iterate step 3. The scalar log contributions telescope to at most $s$. The final base log trace is bounded by the maximum log dimension of the finitely many base spaces. Each remaining contribution is at most $C_1 n e^{-rs\gamma n}$ at the corresponding size. The intervals $[\beta n,n]$ along a chain are disjoint up to endpoints, and the integral of $e^{-rs\gamma x}$ on each bounds $(1-\beta)n e^{-rs\gamma n}$ from above. Summation gives the uniform $O(1/s)$ bound. A chain covering only powers of two would give this result only on those powers.

## 2. Two local words and propagation

**Inputs.** In §1 assume (1) with $p=11$ and (3). Write $V_{n\leftarrow m}$ for the composition of the synthesis maps with zero details from any ancestor $m$ to $n$, including the identity at $m=n$. Take a constant $v>0$ and use the local word
$$
        R_{j,n}=[S_n,[S_n,h_j]]
             -(v/2\pi)^2(2h_j-h_{j-1}-h_{j+1}).                     \tag{5}
$$
This has bounded range independently of $n$, since disjoint words commute. For $A_{j,n}=h_j$ and $R_{j,n}$ respectively assume
$$
     \operatorname{dist}\left(V_{n\leftarrow m}^* A_{j,n} V_{n\leftarrow m},
                                      \mathbb C1\right)
                         \le C_A(m/n)^s,\qquad s=2,5                \tag{6}
$$
in operator norm, uniformly over sites and ancestor pairs. For $R$ only the unit spaces are needed. This is a decay test on successive compressions of fixed local operators, without energy projections.

Require (4) with $b=2$ and $w'>v$. On each large unit ring assume a unitary or antiunitary symmetry of the energy exchanging opposite shift phases, for instance complex conjugation commuting with a real energy and real shift.

**Output PR95.2.** The physical modes satisfy PR1 (II) and (III) at speed $v$ for any positive heat times. The condition $w'>v$ with the symmetry can be replaced by an eventual interval $[v-\zeta,v+\zeta]$, $\zeta>0$, free of unit eigenvalues in the two first-harmonic shift sectors relative to the ground.

**⟨1⟩1.** Descending a unit vector $\xi$ in $P_n(K)=1_{[0,K]}(D_n)$ by $\xi_l=V_{n\leftarrow l}^*\xi$, at each nonbase level $l$,
$$
        \|(1-V_l V_l^*)\xi_l\|
                        \le C_2(1+K)^{11/2} l^{-11/2}.              \tag{7}
$$

**Proof.** In the expectation on the left of (1) at $l$, the zero-detail term is the predecessor moment $\langle \xi_m,(1+D_m)^{11}\xi_m\rangle$. The other terms are bounded below by $(1+\gamma l)^{11}$ times the squared discarded norm, by nonnegativity from §1 and inclusion of the entire zero-detail space in the analysis image. The accumulated upper factor is at most $r^{-11}$. Start at moment at most $(1+K)^{11}$.

**⟨1⟩2.** For either word in (6),
$$
         \|P_n(K)(A_{j,n}-\langle A_{j,n}\rangle_{\Omega_n})
                         P_n(K)\|\le C_3 ((1+K)/n)^s .              \tag{8}
$$

> **⟨2⟩1.** Stop at an ancestor $b'$ of size at most $C_4(1+K)$ such that every earlier descent step starts at $l>1+K$.
>
> **Proof.** Stop on first reaching size at most $1+K$ or a base size. Use the finite maximum base size in $C_4$.
>
> **⟨2⟩2.** Put $A_l=V_{n\leftarrow l}^* A_{j,n} V_{n\leftarrow l}$ and choose $z$ minimising $\|A_{b'}-z1\|$. Then $\|A_l-z1\|\le3 C_A(l/n)^s$ on the descent.
>
> **Proof.** The best scalar at $l$ remains an approximation with the same error when compressed to $b'$. Compare it there with $z$ by the triangle inequality and apply (6).
>
> **⟨2⟩QED.** Compare matrix entries of $A_l-z1$ on two descended vectors with their entries at the next level. Insert $V_l V_l^*$ on both sides. The error by (7) and ⟨2⟩2 is at most $C_5 (l/n)^s ((1+K)/l)^{11/2}$. These bounds sum to $O(((1+K)/n)^s)$ by geometric separation and $s<11/2$. Add the final norm at $b'$ from (6). The ground belongs to every band, so centring at its expectation at most doubles the result.

**⟨1⟩3.** Test (II) holds. At each fixed $m\ne0$ and $n>|m|$, put $\omega_n=(v n/\pi)|\sin(\pi m/n)|$. Then
$$
    \|P_n(K)(D_n^2-\omega_n^2)E_{m,n}\Omega_n\|
                        \le C_6(1+K)^5/n .                           \tag{9}
$$

**Proof.** The ground expectation of $h_j$ is independent of $j$. For a nonalias use (8) and sum the $n$ terms with factor $n$ in PR1. At zero use $D_n$ and at a nonzero alias the full $O(n^2)$ bound is $O(m^2)$. This proves (II). At a nonalias the vector in (9) before projection is $n^3\sum_j e^{2\pi i m j/n}R_{j,n}\Omega_n$. Indeed commuting $D_n$ twice past the energy mode gives the first term of (5), and the second difference multiplies the harmonic by $4\sin^2(\pi m/n)$. Apply (8) with $s=5$.

**⟨1⟩4.** On the first-harmonic outputs, all energies stay away from $v$.

**Proof.** The ground line's shift phase is fixed by conjugation of the momentum labels under the symmetry, so it is real. At $m=\pm1$ the relative phases $e^{\mp2\pi i/n}$ give two distinct non-ground phases. A nonzero eigenvector below $w'$ there would give a second one at the conjugate phase, in addition to the ground, contrary to (4). Alternatively use the stated exclusion directly.

**⟨1⟩QED.** At any fixed positive damping time sum (9) on unit-width energy slices with the exponential weights. This gives a vanishing damped residual in norm. On the nonnegative axis the quotient $(e^{-t x}-e^{-t\omega_n})/(x^2-\omega_n^2)$, filled in continuously at $\omega_n$, is uniformly bounded for fixed $m\ne0$ since $\omega_n\to v|m|>0$. Test (II) bounds the damped mode output uniformly by the same slice argument. Replace $\omega_n$ by its limit to obtain the first comparison in (III). At the first harmonics step 4 also permits division by $x^2-\omega_n^2$ itself on the output support. This proves the second comparison.

## 3. Shrinking observables

**Inputs.** Keep §2. For $n>L_0$ above the base set, stop at $m=m(n,L_0)$ the first predecessor at most $L_0$. Thus $\alpha L_0<m\le L_0$. For every sequence of effects $A_n$ supported in an initial word of $o(n)$ cells, impose only on the unit spaces
$$
 \lim_{L_0\to\infty}\limsup_{n\to\infty}
        \operatorname{dist}(V_{n\leftarrow m}^* A_n V_{n\leftarrow m},
                                      \mathbb C1)=0 .                 \tag{10}
$$
This compares channels on finite matrices. In particular it tests arbitrary coherent effects, allowing growing supports.

**Output PR95.3.** The unit shrinking-window condition (S) of [PR11 W3](windows.md#3-the-vanishing-window-test) holds at each positive temperature parameter. If the finite hypotheses of [PR48 §2](neutral-tests.md#2-a-criterion-in-the-reflection-setting) hold, including (R), the symmetric density and **all large even sizes**, then the four PR1 conditions follow.

**⟨1⟩1.** At any fixed $K$ the compression of $A_n$ to the unit band is asymptotically scalar.

**Proof.** By (7) the distance of each unit band vector of norm one from its projection onto the composed image is bounded by $C_K L_0^{-11/2}$ by telescoping over the geometrically separated sizes above $L_0$. Use (10) on the image and first take the size limit. The approximating scalars can be bounded by two. Let $L_0$ increase, then use the ground expectation as the scalar at cost at most twice the error.

**⟨1⟩2.** Condition (S) holds.

**Proof.** Translate the tested interval to the initial chart. The simple ground state and the unit heat are invariant. Use step 1 on each bounded band and the uniform trace tail from §1 at half the selected time. This gives vanishing probability differences on all shrinking sequences, the sequential formulation of (S).

**⟨1⟩QED.** The gap and heat of §1 give unit purity above $1/2$ at a sufficiently large fixed inverse temperature by bounding the excited heat by the gap times a smaller-time heat. With the extra reflection and schedule hypotheses apply [PR48.2 step 2, substep 1](neutral-tests.md#2-a-criterion-in-the-reflection-setting) to obtain the full joint (I). [PR59.3](order-quantization.md#3-survival-on-the-full-schedule) now gives the bounded puncture bottoms. Apply §2 for (II) and (III). Without that conversion from (S), a separate proof of (I) is needed here.

## 4. Local circuit calibration and the cost of width

**Inputs.** Use $\mathcal C=\mathrm{Vec}_{\mathbb Z/2}$ with trivial associator. Take $u=1\oplus\psi$, $Y=u^2$ and $n$ even, with $2n$ binary sites or $4n$ Majorana positions. Use [F6.1](../ising-selection.md#1-four-rings-from-one-interaction) and [F7.1](../ising-punctures.md#1-the-dictionary-on-the-four-components) for the Pauli and Majorana conventions. The paired recut is the square of the binary recut by A1. Choose **one** of the following fixed stencils:
$$
\begin{array}{c|cc|c}
     r_0 & a_1&a_3&g(k)=a_1\sin k+a_3\sin(3k)\\ \hline
      1&1&0&\sin k\\
      2&9/8&-1/24&\sin k+\sin^3 k/6 .
\end{array}
$$
Use the actual local words
$$
 \begin{split}
    b_j&=-i\gamma_j(a_1\gamma_{j+1}+a_3\gamma_{j+3}),\qquad
                  \gamma_{4n+j}=\varepsilon\gamma_j,\\
    h_j&=\tfrac12 b_{4j+1}+b_{4j+2}+b_{4j+3}+b_{4j+4}
                                     +\tfrac12 b_{4j+5}.
 \end{split}                                                         \tag{11}
$$
Here $\varepsilon=\pm1$ is the Majorana seam, not a choice of coefficients for the puncture. Use Pauli $Z,X$ as in F6. Each bilinear is a scalar times a product of consecutive Majorana bonds by cancellation. Their signed translates are the same word in the A1 coordinates by F6.1 step 2, so (11) has range at most three paired cells. Its sum is $S_n=\sum_j b_j$ over all $4n$ positions in the last expression.

Take all even sizes from a sufficiently large even $n_0$ on, with base $n_0\le n<2n_0$. For other sizes take $m=2\lfloor n/4\rfloor$, so $n=2m$ or $2m+2$ and $2\le n/m\le3$. Use [W42 items 1–3](../variable-bank.md#2-results), the real bank and index correction of [F3.1–4](../ising-wavelet.md#2-results), and [F4.1](../ising-ring.md#2-results) at sizes $4m,4n$. The one-body circuit error in operator norm on either seam is denoted by $\eta_n$. Use real special-orthogonal blocks as in F3.4. The detail spins begin vacant.

**Output PR95.4.** For $p=1$ or $11$, the resulting analysis satisfies (1) with $\gamma=1$ and
$$
            \epsilon_n\le C_p ( n^{-2r_0}+n^{(p+1)/2}\eta_n )        \tag{12}
$$
when the latter expression tends to zero. A power decay on the right, with $n_0$ sufficiently large, gives the gap, heat and rank estimate of §1 with $w'>v=2\pi$. Width $O((\log n)^2)$ suffices for $\eta_n=O(n^{-A})$ at any fixed $A>0$ in this construction. The estimates below also give a summability version in §5.

**⟨1⟩1.** In fixed twist $\varepsilon$, the two parity spaces together are the full spin space. The scaled energies are sums of the increments
$$
           4n\,g(\pi p'/(2n)),\qquad 0<p'\le n ,
$$
for the two branches of offsets $p'$ of F7.1, with the midpoint once. Use half-integer offsets at $\varepsilon=-1$, positive integers and the extra zero choice at $\varepsilon=1$. The common unit subtraction leaves the respective reference offsets
$$
         0,\qquad
         h_n=2n\left(a_1\tan\frac{\pi}{8n}
                         +a_3\tan\frac{3\pi}{8n}\right)
                            =\frac\pi4+O(n^{-2r_0}).                 \tag{13}
$$

**Proof.** Apply the commutator computation of F7.1 step 1 with additional displacement three. The two positive branches are unchanged because $g(k)>0$ for $0<k<\pi$ and $g(\pi-k)=g(k)$. Each real Fourier plane contributes its increment times occupation minus one half, by expanding the bilinear in the two generators of the plane. The zero directions and ground parities are unchanged. For odd $l=1,3$ the sums of $\sin(l\pi p'/(2n))$ over all positive waves, now counting both branches by one index in $(0,2n)$, are $\csc(l\pi/(4n))$ on the half grid and $\cot(l\pi/(4n))$ on the integer grid by the finite geometric progression. Subtract the unit reference and use $\csc x-\cot x=\tan(x/2)$. In the second stencil $a_1+3a_3=1$ and $a_1+27a_3=0$, giving the improved order by Taylor expansion.

**⟨1⟩2.** The exact bank gives a unitary identification of the full joint spaces with an additional $2(n-m)$ binary details at the coarser scale. On each twist it transports the two references and the periodic zero choice, up to a common phase for that twist. On the input space $N_n$ counts the excited detail bits.

> **⟨2⟩1.** The synthesis with zero details is a common vacancy insertion followed by the real orthogonal bank, and its local circuit replacement preserves the punctures.
>
> **Proof.** Use the layout in groups of four in [F3 §1](../ising-wavelet.md#1-setting). The zero-detail layout on each full spin space is precisely the Majorana insertion of [F7.2 step 1](../ising-punctures.md#2-a-single-physical-step), since each inserted binary site is in $Z=+1$. For the full unitary layout use the ordered exterior reordering of the two sets of site modes, giving the same insertion on empty details. There are $2(n-m)$ additional sites. F3.1 and F4.1 transport the covariances on both seams, including the periodic zero plane. The index correction shifts only entire detail cups. The exact bank is even, and each circuit block acts by a parity-even word on the cells it touches by F7.2 step 2, with the actual signed recut at a wrap. These arguments use the four-strand layout and F3–4 at arbitrary ratios, without requiring the doubling-specific placement in F7.2. The resulting analysis is the inverse unitary on the two full spin spaces. A nonzero detail can change parity.
>
> **⟨2⟩2.** A coarse wave at distance $p'\le3m/4$ from a dispersion zero goes to the wave at the same offset. Every remaining coarse or detail excitation lies after transport in the fine positive waves of offset at least $5m/6$, except for exactly routed coarse modes between these two cutoffs.
>
> **Proof.** By F3 (R1), the gauge in W42 moves the Fermi points to $0,\pi$. In W42 the transition half-width is $m(n-m)/(4n)\le m/6$. Retain as routed **all** coarse offsets strictly below $m-m(n-m)/(4n)$, including the real zero directions. Every such wave routes by W42 item 3. They fill the fine waves below that same offset. Orthogonality puts the entire remainder above it. Positive and negative spaces match by the covariance transport of ⟨2⟩1. This is the two-grid argument of F7.2 step 3 with the stated variable cutoff.
>
> **⟨2⟩QED.** On each fixed twist this identifies products of creators with products of the transported creators. A unit phase common to the full twist space does not affect (1) or any compression within an individual puncture.

**⟨1⟩3.** The exact analysis $U_n^{\rm ex}$ satisfies (1) with $\epsilon_n=O_p(n^{-2r_0})$.

> **⟨2⟩1.** At a routed offset the fine increment is at least the coarse increment. Every remaining fine positive increment is at least $4m\max g$ and at least $n$.
>
> **Proof.** Both stencils have $g(x)/x$ decreasing on $(0,\pi/2]$. For the second, $g'(x)=\cos x(1+\sin^2 x/2)$ and $g''(x)=-3\sin^3(x)/2$. The first is also concave there. This gives the routed comparison. The remaining fine increments are at least
> $$
>             4n\sin(5\pi m/(12n))
>                       \ge 8m\sin(5\pi/24)>4m(7/6)
> $$
> by step 2 and sine concavity. Both maxima are at most $7/6$ and $n\le3m$.
>
> **⟨2⟩2.** Compare on each common block of the routed occupations and the total remaining excitation number.
>
> **Proof.** These blocks reduce both $1+B_n$ and the fine energy in exact bank coordinates, by step 2. On the remaining part of each block the minimum fine cost is at least the maximum coarse cost including the detail penalty, by ⟨2⟩1 times the remaining number. The routed terms are scalar there. The sole possible loss is the reference difference in (13), of order $n^{-2r_0}$ uniformly at these ratios. Both operators are at least one including the added identity. Thus the maximum of $(1+B_n)^p$ on the block is at most $(1+O_p(n^{-2r_0}))$ times the minimum of the other power. No operator monotonicity of the high power is required.
>
> **⟨2⟩QED.** Sum the block inequalities.

**⟨1⟩4.** Replacing the bank by the circuit costs a relative $O_p(n^{(p+1)/2}\eta_n)$ in (1).

> **⟨2⟩1.** Up to an irrelevant phase on each full twist space, $U_n(U_n^{\rm ex})^*=e^K$ with an anti-Hermitian quadratic generator. In the coarse and detail excitation basis its number-preserving and pair matrices have operator norms $O(\eta_n)$ and
> $$
>              \|K(1+B_n)^{-1/2}\|\le C\sqrt n\,\eta_n .
> $$
>
> **Proof.** The near-identity one-body orthogonal map has a real skew logarithm of norm $O(\eta_n)$ by its convergent series, implemented as a quadratic in Majoranas as in [F7.2 QED](../ising-punctures.md#2-a-single-physical-step). The change to excitation coordinates is unitary on the complexified one-body space. Drop the scalar from normal ordering by a phase. The number-preserving part on $k$ excitations has norm $O(k\eta_n)$. For the pair creation matrix $C$ use
> $$
>    \left\|\sum_{i,j} C_{ij}c_i^* c_j^*\big|_{k}\right\|
>                           \le\sqrt{k+2}\,\|C\|_{\rm HS}.
> $$
> Indeed against a unit output vector the list of its annihilations has squared norm $k+2$. For the input the list of creations with the rows of $C$ has squared norm at most $\|C\|_{\rm HS}^2$ by the anticommutation relations. Take adjoints for pair annihilation. Now $\|C\|_{\rm HS}\le C_0\sqrt n\,\|C\|$, $k\le2n$ and $1+B_n\ge c_0(1+k)$ on this sector by the positive minimum increments in step 1, with at most one zero choice. Sum the three number shifts separately.
>
> **⟨2⟩2.** $\|(1+B_n)^{p/2} K(1+B_n)^{-p/2}\|\le C_p n^{(p+1)/2}\eta_n$.
>
> **Proof.** Each term changes at most two occupations of energies $O(n)$ each. Partition $B_n$ into successive bands of width $C_1 n$ exceeding the largest such change. The matrix has only three block diagonals. On the input band starting at zero the possible output powers are bounded by $C_p n^{p/2}$, so use ⟨2⟩1. On higher input bands the ratio of the maximum output weight to the minimum input weight is bounded by a constant depending on $p$. There use $\|K\|=O(n\eta_n)$ by the same number estimates. Take the supremum along each block diagonal.
>
> **⟨2⟩QED.** Exponentiate ⟨2⟩2 in the weighted norm and square. Apply step 3 to the exact analysis on the right. This gives (12).

**⟨1⟩QED.** The base joint gap can be taken as $1/2$ for all large sizes by (13) and the minimum positive increments. In the unit, even half-grid excitations are required. The first pair can use both offsets $1/2$, but any other nonempty list uses total offset at least two with one offset at least $3/2$. Its energy is at least $4n(g(\pi/(4n))+g(3\pi/(4n)))\to4\pi$ by monotonicity on the half interval. Thus at most two unit levels lie below $w=3\pi$. Choose $n_0$ large enough that (2) gives $r\ge0.95$ for a power-decaying error, which suffices in (3) and (4). Complex conjugation exchanges the unit shift phases by the real spin formulas. The range assertion on the circuit follows by [F3.4](../ising-wavelet.md#2-results) with the fixed compact ratio interval and any specified approximation exponent.

## 5. Ascending channels, time and ultraviolet errors

**Inputs.** Keep §4. Use the actual circuit with one-body errors $\eta_l$, per-layer gate widths at most $w_l$ in strand units and the bounded number of layers in §4. For a fixed $p=1$ or $11$, suppose
$$
      \sum_l \left(l^{-2r_0}+l^{(p+1)/2}\eta_l\right)               \tag{14}
$$
has uniformly vanishing tails on predecessor chains. This means the supremum of the sum over steps starting at $l>L_0$ tends to zero as $L_0\to\infty$. Use $p=11$ for the full conclusion below. Throughout, $m$ in $V_{n\leftarrow m}$ can be any ancestor of $n$.

**Output PR95.5.** The gap and heat bounds of §1 hold already at $p=1$ under (14) with the base cutoff chosen sufficiently large. At $p=11$ the actual circuits obey (6) and (10), and both fixed stencils in (11) pass the four PR1 tests. On bounded energy inputs at size $m$, for physical times $|s|\le T$ in the $D$ units,
$$
  \|(e^{isD_n} V_{n\leftarrow m}-V_{n\leftarrow m} e^{isD_m})
                                 P_m(K)\|
       \le C_K T m^{-2r_0}+ C\sum_{l>m} l\eta_l                     \tag{15}
$$
for large $m$, summing only the intervening steps. The word embedding using the insertion and circuit has an angular collar bounded per end by $C\sum_{l>m}(1+w_l)/l$. Width $O((\log l)^2)$ from F3.4 with sufficiently high accuracy works for all these conclusions. The power $2r_0$ in (15) is attained at a fixed low mode by the exact bank.

**⟨1⟩1.** The one-step ascending channels $A\mapsto V_l^* A V_l$ and their exact-bank versions differ on the puncture-diagonal algebra in norm by at most $C l\eta_l$ times distance of $A$ to scalars. The spectral estimates from §§1 and 4 hold with (14).

**Proof.** The unweighted quadratic logarithm in §4 step 4 has norm $O(l\eta_l)$ up to phase on each twist. Thus synthesis with zero details differs by at most that order up to the phases, which commute with all puncture-diagonal matrices. Both channels are unital. For §1 one can replace the power majorant of (1) by (14) and (12), using $r=\exp(-\sup\sum_l\epsilon_l/p)$ from the same product estimate. Taking the base cutoff sufficiently large makes this at least $0.95$. This uniform summability is the only use of a rate for $\epsilon_l$ in the proofs of §§1–3.

**⟨1⟩2.** For the exact compositions the image of the retained real one-body space lies in the span of fine waves with distance at most $C_7 m/n$ in angle to $0$ or $\pi$. The number of these waves is at most $C_8 m$.

**Proof.** During a step from $b$ paired cells to $l$ the angular distance contracts by at least the factor bound $\rho(b/l)<1$ of W42 item 3 after the gauge of F3 (R1), including periodic zero directions by F4.1. On $[1/3,1/2]$ these bounds have maximum strictly below one. Thus after a bounded number of steps every component has relative distance less than $3/4$ of the half-run and routes exactly thereafter, preserving the offset. In those initial steps sizes increase by at most a fixed factor. This proves both estimates, enlarging the constants for shorter compositions. The composed exact map on a full twist space consists of substituting the retained real modes and inserting a pure even Gaussian detail state on their orthogonal complement by §4 step 2.

**⟨1⟩3.** Test (6) holds first for the exact compositions.

> **⟨2⟩1.** The two words are quadratic Majorana expressions up to scalars, of uniformly bounded one-body rank. On the frequency patch of step 2 their skew one-body coefficient matrices have entries bounded by $C n^{-1}(m/n)$ for $h_j$ and $C n^{-1}(m/n)^4$ for $R_{j,n}$.
>
> **Proof.** Locality in (5) gives a bounded number of positions including across a signed seam. Commutators of quadratics are quadratic by the anticommutation relations. To compute the coefficients use inverse Fourier waves with angles $k,l$ on the signed grid. Suppressing phases of modulus one and constant factors, the skew coefficient for $h_j$ is
> $$
>  n^{-1} F(e^{-i(k+l)})
>       \sum_{b\in\{1,3\}} a_b(e^{-ibl}-e^{-ibk}),
> \quad F(z)=\tfrac12 z+z^2+z^3+z^4+\tfrac12 z^5 ,
> $$
> where $b$ ranges over the displacements. Indeed each bond contributes the two possible orders of its coordinates, and (11) gives the five translations. For $R_{j,n}$ multiply by
> $$
>                    16(g(k)+g(l))^2-4\sin^2(2(k+l))                 \tag{16}
> $$
> by §4 step 1 on each field, since translation by one cell is by four Majorana positions and $v=2\pi$. When both angles are near the same zero, the skew difference is $O(m/n)$ and the quadratic Taylor terms in (16) cancel since the two slopes of $g$ are $1,-1$. The remainder there is $O((m/n)^4)$. Near opposite zeros, (16) is $O((m/n)^2)$ and $F$ has a double zero at $-1$. These bounds include the zero plane. At bounded size ratios the same estimates follow by enlarging the constants.
>
> **⟨2⟩2.** After exact compression to $m$, the nonscalar norms are bounded by $C(m/n)^2$ and $C(m/n)^5$ respectively.
>
> **Proof.** Only the two-retained-leg term contributes beyond a scalar. A single detail leg has zero mean, and a term with both legs on the details has scalar expectation. Step 2 and ⟨2⟩1 bound the Hilbert–Schmidt norm of the retained matrix by at most $C m$ times the entry bound. Its rank stays bounded by the original finite support rank. The norm of the corresponding Majorana quadratic is bounded by a fixed multiple of this Hilbert–Schmidt norm, by singular-value decomposition and the norm bound $\|\gamma(u)\|\le\sqrt2\|u\|$ from the anticommutation relations.
>
> **⟨2⟩QED.** The scalar for $h_j$ can be common to both twists. On each full twist space test with its even reference transported by §4 step 2. Translation makes the means the reference energies divided by $n$, hence differing by $h_n/n^2=O(n^{-2})$ by (13). Recentring costs at most twice the within-twist error plus that difference. For $R$ only the unit is required. The exact compressions thus satisfy (6).

**⟨1⟩4.** The circuit compositions also satisfy (6), and their unit channels satisfy (10).

> **⟨2⟩1.** In (6) the additional error compared with step 3 is at most $C n^{-s}\sum_{l>m} l^{s+1}\eta_l$.
>
> **Proof.** Telescope with the exact channels from the fine end down to $l$ before the step being changed, and the actual circuits in the rest. Use step 3 for the distance to scalars of this exact compression, step 1 for the difference and contractivity thereafter. The sum is bounded by (14) at $p=11$ since $s\le5$. This proves (6).
>
> **⟨2⟩2.** For an initial interval of $k$ paired cells, exact compression of any word effect to the full antiperiodic space at $m$ has distance to scalars at most $C m\sqrt{km/n}$.
>
> **Proof.** The word is an even matrix on the initial $2k$ binary sites, hence an even polynomial in the first $4k$ Majoranas by the prefix formulas in F6.1. A retained real unit vector has squared mass on those positions at most $C km/n$ by Cauchy–Schwarz on the at most $C_8m$ normalised Fourier waves of step 2. The Majorana for its outside part commutes with the effect by evenness. Thus the effect commutes with the transported generator up to norm $C\sqrt{km/n}$. Compress back in the full twist space, where the retained Majoranas intertwine on the inserted subspace. Average conjugations by products of the $4m$ generators. Each product costs at most the sum of those errors and the average is scalar since the generators span the full matrix algebra by products.
>
> **⟨2⟩QED.** Restrict ⟨2⟩2 to the unit. At fixed $L_0$ in (10), $m\le L_0$ and $k/n\to0$. Telescoping step 1 on contractions costs at most $C\sum_{l>L_0} l\eta_l$, which tends to zero afterwards. This gives (10).

**⟨1⟩5.** Both stencils pass PR1.

**Proof.** Use steps 1–4 with §2 for the gap, heat, (II) and (III). In the first stencil the two paired heat bonds are
$$
           A=X\otimes X,\qquad
           B=X\otimes X+Z\otimes1+1\otimes Z .
$$
Their symmetric density is (11) by F6.1. The symmetric cup for $u$ is $|00\rangle+|11\rangle$. The turn of $A$ is the positive vector square of $|01\rangle+|10\rangle$, killing that cup by orthogonality. The two one-site terms in $B$ give adjoint contributions on turning, as follows directly by [A24 §1](../turned-strip.md#1-the-cut). Thus the first stencil meets (R) of [PR10](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Apply §3. For the second stencil, the common eigenbasis and ground in §4 step 1 give $D_n^{(2)}\ge c_0 D_n^{(1)}$ for some $c_0>0$ uniformly at large sizes by $g(k)\ge\sin k$ on $[0,\pi]$ and (13). Here superscripts label stencils. The bounded-band preparation implication of PR2 V2 therefore transfers from the first to the second. Use [PR3 M2](overlap.md#2-a-test-on-finite-chains) with the second heat bound for (I), then PR59.3 for all lowest energies. No assumption of (R) for the second stencil enters.

**⟨1⟩6.** The physical time estimate (15) holds, with a matching example for the exact bank.

**Proof.** A bounded band at large $m$ changes only a bounded number of modes at bounded offsets by the linear lower bound on sine and §4 step 1. These route exactly on every step, preserving the occupation labels. The Taylor expansion
$$
       g(k)=k-c_{r_0} k^{2r_0+1}+O(k^{2r_0+3}),\qquad
                    c_1=1/6,\quad c_2=3/40
$$
and (13) give an energy difference at most $C_K m^{-2r_0}$ between sizes $m,n$ on all these labels. Use $|e^{isx}-e^{isy}|\le |s|\,|x-y|$. The actual synthesis differs in norm from the exact composition by at most $C\sum_{l>m} l\eta_l$ after harmless phases per twist by step 1. On the single half-grid excitation at offset $1/2$ in the odd antiperiodic sector there is no reference correction. The leading difference is a nonzero constant times $m^{-2r_0}-n^{-2r_0}$, so for a strict refinement and fixed nonzero time the exact phase error has order $m^{-2r_0}$.

**⟨1⟩QED.** The physical collar uses the unital embedding after insertion as in [F7.2](../ising-punctures.md#2-a-single-physical-step) and [W18 §2](../periodic-bank.md#2-results). The W42 layout moves the retained positions within bounded rounding error of their rescaled locations. Its arc padding plus a bounded number of layers of width $w_l$ costs $C(1+w_l)/l$ per end in angular units. Add these costs over the successive embeddings. F3.4 permits $\eta_l=O(l^{-A})$ for any fixed $A$ at $w_l=O((\log l)^2)$, so all stated tails can vanish. Use step 5 and [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) for the regular heights, physical local operations, products, adjoints, time and recovered inclusion on common subsequences.

## What the wavelet supplies

The two costs have different origins. The error of the bank enters (12), (14) and (15). A shrinking one-step collar alone need not give a vanishing tail in this support estimate. For instance $w_l\sim l/\log l$ makes $w_l/l\to0$ but the sum diverges on a doubling chain. The sine error of the low modes persists even for the exact bank. In this example a change of **fixed local Hamiltonian** improves its order from two to four, preserving both parities and the periodic zero choice. These bounds are sufficient and do not claim optimal widths.

The compressions in (6) are ascending channels in the sense used in multiscale entanglement renormalisation. They need not preserve products. The forward unital embeddings with their physical collars and the implemented limiting operations of PR1 are distinct constructions. The decay exponents here bound two specific local operators modulo scalars. They do not identify a basis of primary fields, prove arbitrary conformal transformations across scales, or prove that a suitable bank exists for a new category. In particular (1) is a substantive inequality on the full finite systems.
