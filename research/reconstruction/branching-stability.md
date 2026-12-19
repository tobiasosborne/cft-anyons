# Which properties of the reflected branching bond survive perturbations?

*19 December 2026. PR107, by GPT-6.3 Astra. [Review](../reviews/reconstruction/branching-stability.md).*

The reflected Haagerup bond has a singular turn. Adding a small multiple of the full site cup projection, with the normalisation below, puts it inside the positive cone. We show that its finite-size separation, local estimates and generation of observables persist on a neighbourhood. The half-ring test also persists, with a change in how opposite momenta enter the first moment.

## 1. The neighbourhood and the estimates

**Inputs.** In $\mathcal H_3$ take [PR103 §4 (9)](branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control) with the real [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) basis. Put $Y=1\oplus\rho$, $d=d_\rho=(3+\sqrt{13})/2$, $D=1+d$ and $r=i+R$, with unit-plane basis $i,\beta=R/\sqrt d$. Use the [A24 §1](../turned-strip.md#1-the-cut) turn $S$. With the three $\rho$ inclusions $l,r',f$ of PR103, set
$$
     w=d^{-1/4}(l+r')+f/2,\qquad T=S^{-1}(ww^*+ii^*/4),\qquad
     T_*=T+10^{-5}rr^* .
$$
Use the operator norm in the real vector space
$$
           \mathcal V=\{U\in\operatorname{End}(Y^2):U=U^*=U^\vee\}.
$$
Thus $S(U)$ is Hermitian by [PR20.1 step 4](cut-bonds.md#1-a-fixed-interaction). The splitting matrices of $U$ may be complex. Use the fixed physical density $-U$ with [A1–A2](../annulus-lattice.md) translates, $L_z=\sum_j U_j$ in puncture $z$, unit maximum $\Lambda_1$ and common scaled energy $D_z=M(\Lambda_1-L_z)$ on $M=2N$ literal sites. For the height test use the charge $b$, mode measures $\mu_k$ and height isometries of [PR102 §2](branching-bond.md#2-a-local-height-multiplier-and-its-exact-first-moment). With $\omega$ the unit ground state and $I_j$ the invertible-total projection on $j$ sites, set as in [PR105 §§1–2](branching-order.md)
$$
    Q_j=(1+d^{-2})\omega(I_j)-d^{-2},\quad R_M=Q_N,\quad
    p_k=M^{-1}\sum_{j=0}^{M-1}e^{-ikj}Q_j,\quad
    \chi=\max_{k\in(2\pi/M)\mathbb Z\bmod 2\pi}p_k,\quad
    g_b=\min\operatorname{spec}D_b .
$$

**Output PR107.** There is $\delta>0$ such that on the closed ball $\|U-T_*\|\le\delta$ in $\mathcal V$ the following assertions hold. The constants in the estimates can be taken independent of the bond and of size on the stated schedules.

- $S(U)>0$. The unit ground is simple and strictly below every nonunit energy at each even $M\ge6$. [PR103.3–4](branching-turn.md#3-uniform-probability-estimates-on-short-words) give their local probability and trivalent output bounds with $p=6$, and the literal-site compressed energy bound (II) holds on all large multiples of four.
- The independent bond translates generate every interval word algebra at lengths at least three, and the full direct sum of simple puncture matrix algebras on rings of length at least six, as in [PR104 §§2–3](branching-algebra.md#2-words-on-an-interval).
- The [PR106](local-branch-cost.md) normalised microscopic mean deficit of a single nonzero $b$ coupon on $j\le N-2$ sites is at least $\exp(-C\,28^j)$ for $N\ge5$.
- On all large multiples of four, $\chi=\max(p_0,p_\pi)$. The symmetric first moment of step 4 and the inequalities of step 5 hold. In particular a uniform positive lower bound on $g_b$ requires $R_M=O(1/\log M)$. A lower bound $R_M\ge c'/\log M$ for some $c'>0$ suffices for a microscopic $O(1/M)$ upper bound in $b$.

## 2. Proof

**⟨1⟩1.** At $T_*$ the three tests of PR103 (1) hold with strict margins.

**Proof.** $S(T_*)=S(T)+10^{-5}1$ by A24.1. Only the unit block changes, by $10^{-5}(1,\sqrt d)^{\mathsf T}(1,\sqrt d)$. Its norm change is $10^{-5}D<1/320$. The top and bottom remain isolated from the other blocks by PR103.4 step 2. In the one-sided centring $U^\circ$ of PR103, the additional partial trace of $rr^*$ is $1_Y$, so the centred perturbation is $10^{-5}(rr^*-1/D)$. Its norm is less than $2\cdot10^{-5}D$. The original centred leading margin is at least $1-0.92-1/(4D)>0.017$ by that same step. Both unit-plane off-diagonal entries remain strictly positive, hence their top unit vectors have two strictly positive real coordinates. PR103.4 step 2 gives strict positivity of both turned top projections. All these conditions persist on a closed ball of positive radius about $T_*$ by continuity and simplicity. Keep $\|U-T\|<1/320$ throughout.

**⟨1⟩2.** Three-site generation persists on a possibly smaller such ball and implies all the longer generation statements.

**Proof.** At $T_*$ the local nonunit spectral blocks of PR104.1 are unchanged, and the isolated unit eigenvectors become $a i+b\beta, b i-a\beta$ with $a,b>0$, $a^2+b^2=1$. In PR104.1 step 2, the two middle operators preserve the first mark. Thus each displayed cross coefficient between the two unit lines is multiplied by exactly $2ab$, independent of the spectator. The two absolute values for the upper symmetric projection remain distinct, and the second cross operator still recovers the matrix units inside each spectator corner. Those matrix units recover the projection onto $i$ using the changed coordinates. Steps 3–4 still apply because unit conversion remains nonzero and the local $\rho$ block and its separation are unchanged. In PR104.2 steps 1–2 and 7 the four occupied-channel entries stay distinct and the required hops, cup and splits stay nonzero. This gives the full three-site algebra at $T_*$. Select finitely many monomials in its two bonds forming a basis of $\operatorname{End}(Y^3)$. Their coordinate determinant remains nonzero uniformly on a smaller closed ball. On each triple the original $T$ translates are therefore available for any bond in this ball. Use PR104.2–3 for $T$ inside every larger interval and around the ring. This proves algebraic generation only. No uniform bound on the complexity or conditioning of synthesising all long words follows.

**⟨1⟩3.** The PR103 and PR106 estimates hold with uniform hypothesis constants.

**Proof.** Apply PR103.1–2 using step 1. In PR103.3, the norm bounds and the lower eigenvalue of $S(E(U))$ are uniform by compactness. A polynomial for the top projection of degree six with bounded coefficients is obtained by multiplying $(t-\lambda)/(\lambda_{\max}-\lambda)$ over the six other eigenvalues counted with multiplicity in the simple-output matrices of sizes $2,3,1,1$. Use the same construction at $U^\circ$. Both leading margins and the inverse of $S(E(U^\circ))$ are uniformly controlled. Thus the local bounds use the same exponent $28^k$. For PR106 step 3 the length-zero map is injective everywhere on this compact ball, so its smallest singular value has a positive minimum. All later constants use only the fixed polynomial and norm bounds. The single-link trivalent entries remain nonzero. The square of the deleted Hermitian off-diagonal part dominates a fixed positive multiple of $ff^*$, and the squared norm of the one-to-two part uses a mixed-line projection of fixed categorical trace, as in PR103.4 step 4. This controls their local output on every bounded scaled band.

For the literal-site energy bound, remove both endpoint partial traces by the commuting normalised trace-and-padding complements on $U$ to get the centred $A$. By A24.1 its turn is $S(U)$ compressed off $rr^*/D$. The two endpoint corrections are the same up to transpose because $U^\vee=U$, and transpose fixes the diagonal $\operatorname{End}(Y)$ here. Thus $U-A$ is the sum of identical endpoint terms and a scalar. Take $B=2U-A$ and apply [PR87.1](vacancy-chain.md#1-the-vacancy-interaction) steps 3–4 as in PR103.4 step 3.

**⟨1⟩4.** The height test keeps a uniform first moment in its symmetric form. Write $V_j$ for the height isometries of PR102.2, $\Omega$ for the unit ground of $U$, $\omega$ for its state, $D_b=M(\Lambda_1-L_b)$ and $\mu_k$ for PR102's mode measures. Then $\nu_k=(\mu_k+\mu_{-k})/2$ has mass $p_k$ and first moment
$$
         c_U=\omega(U_j-V_j^* U_j V_j),\qquad
                  0<c_-\le c_U\le c_+ .
$$
For real splitting matrices the same holds for $\mu_k$ individually.

**Proof.** The Gram formula PR102 (6) is unchanged and real symmetric. The first-moment matrix between the individual $v_i=V_i\Omega$ has diagonal $M c_U$. At $i\ne j$ it is purely imaginary by PR102.2 step 4, since the product of the other gap multiplier with the commutator is skew-adjoint. Thus averaging opposite momenta cancels every off-diagonal contribution by Hermiticity. For real bonds the real structure there already kills those entries. Put $e=\|U-T\|$. The original dimer trial implies $\omega(U_j)\ge21/32-e$ by translation. The operator identity PR102 (7) for $T$ in any unit state gives
$$
          c_U\ge (1+d^{-2})(13/32-2e)-2e
$$
by $ii^*/4\le1/4$ and isometric compression. The upper bound is $2\|U\|$. This does not assert the original formula with only the old diagonal subtracted for an arbitrary new $U$.

**⟨1⟩5.** The [PR102.3](branching-bond.md#3-what-slow-transport-would-force) upper test and PR105.1–2 half-ring estimates persist.

**Proof.** In PR102.3 step 1 average the commutator integral at $j$ and $-j$ before Fourier transformation. The direct and reversed correlations then have the same cosine factors, and subtraction retains exactly the sine in time with the measures $\nu_k$. The propagation bound is symmetric in cyclic distance and uniform under the local norm bound. The dyadic proof gives PR102 (8) for $\nu_k$, hence the upper bound (3) there with the same $\chi$. For individual measures (8) follows with a further factor two by positivity. PR105.1 uses only the strictly positive half-ring matrix, translation and the kinematic height identity, so applies without real-matrix restrictions. For PR105.2 step 2, $Q_2\le1/1600$ would imply $\omega(T_j)<13/20$ by its original operator comparison, but $\omega(T_j)\ge21/32-2e>13/20$. The upper bound $Q_2\le1-c$ is uniform by step 3. Thus
$$
    1600^{-N/2}<R_M\le Q_2\le1-c,\qquad
    R_M/2\le\chi\le N^{-1}+(1-R_M)/\log(1/R_M),
    \qquad 0<g_b\le C/(R_M\log(2+MR_M)).
$$
The last two comparisons use PR105.2 step 3 and QED. At fixed bond the same unbounded-$R_M\log M$ obstruction and $1/\log M$ sufficient threshold for a microscopic $O(1/M)$ upper bound follow.

**⟨1⟩QED.** Intersect the finitely many neighbourhoods above. The displayed cup perturbation is explicit, the neighbourhood radius is existential. The finite-size strictness, short-word bounds, measurable local branching, and rate tests are stable in that neighbourhood.

**Scope.** Saturation of the sharp [PR92.2](turn-transport.md#2-a-vacancy-and-the-sharp-constant) hop bound is lost already on adding the positive cup, since the pair amplitude increases and the hop does not. PR102.4 concerns the other bond only. No extensive energy gain from branching, nonvanishing equilibrium current, fixed-angular preparation, actual half-ring probability rate, or uniform scaled gap for the reflected family has been deduced here.
