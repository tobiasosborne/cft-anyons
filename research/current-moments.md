# Which coefficient of the first energy moment can escape to high energies?

*18 December 2026. R40, by GPT-6.3 Astra. [Review record](reviews/current-moments.md).*

**Question.** [R21](flux-obstruction.md) detects an escaping energy moment. Can we still obtain any coefficient of the limiting moment from the microscopic commutator?

**Idea.** Use the current. Its spatial average is exactly conserved. The loss of its inverse energy moment is supported at coincident positions by finite propagation. This leaves only a quadratic loss for the current and hence a quartic loss for the energy.

## 1. The loss

**Inputs.** Take [R39 §1](three-harmonics.md) including the conventions there, without any wave hypothesis. Use $x=m^2$, $X_N=N^2\sin^2(\pi m/N)/\pi^2$, the equal-weight average over the two momenta as in R39 and $P_{m,N}=2\pi\lambda^2J_m^{\rm R32}$ from [R33 §1](cup-wave.md). Write $\sigma_{m,N}$ for the measure defined as $\mu_{m,N}$ but using $P_{\pm m,N}$ and **omitting the ground atom**. Set
$$
     M_N(m)=\int e\,d\mu_{m,N}(e),\quad
     C_{s,N}(m)=\int\frac{e}{e^2+s^2}\,d\mu_{m,N}(e),\quad
     Q_{s,N}(m)=\int\frac{e}{e^2+s^2}\,d\sigma_{m,N}(e),
$$
with all integrands zero at zero and $s\ge0$. Use $M(x)=Ax+Bx^2,C_s(x)$ of R39, and
$$
     Q_s(x)=\frac{M(x)-s^2 C_s(x)}x\quad(x>0),\qquad Q_s(0)=0 .
$$

**Output R40.1.** There are bounded real $A_N,B_N$ such that
$$
     M_N(m)=A_N X_N+B_N X_N^2,\qquad
     A_N\longrightarrow A,\qquad \liminf_N B_N\ge B.                  \tag{1}
$$
Along any further extraction $B_N\to B_*$,
$$
             Q_{s,N}(m)\longrightarrow Q_s(x)+(B_*-B)x                \tag{2}
$$
for fixed $m,s$. In particular the loss in $M_N$ at a fixed harmonic tends to $(B_*-B)m^4$ there.

**⟨1⟩1.** The polynomial form and bounded coefficients in (1) hold. For $X_N>0$,
$$
                Q_{s,N}(m)=\frac{M_N(m)-s^2C_{s,N}(m)}{X_N}.
                                                                         \tag{3}
$$
At $X_N=0$ both moments $M_N,Q_{s,N}$ vanish.

**Proof.** $M_N$ is half the vacuum expectation of $[E_{-m,N},[H_N,E_{m,N}]]$ by the two adjoints and zero ground energy. Only offsets of distance at most two between the two Fourier factors enter. Indeed the middle interaction must touch the inner density in the commutator, so their indices differ by at most one by [R14](flux.md). The outer density must fail to commute with at least one of the two, by Jacobi. Evenness gives a quadratic polynomial in $\cos(2\pi m/N)$ vanishing at zero momentum. Use $X_N$ instead and bound its two coefficients by evaluation at $m=1,2$ using [R32.2 (3)](cup-mode-bound.md). The exact continuity equation in R33.1 step 5 gives $X_N d\sigma_{m,N}=e^2d\mu_{m,N}$ on positive energies. At aliases the energy mode is scalar on the vacuum and the total current commutes with energy by R14. The ground is simple by A48.2. These facts give (3) and the assertions at zero.

**⟨1⟩2.** On a subsequence with $A_N\to A_*$ and $B_N\to B_*$ the limit of $Q_{s,N}(m)$ is $Q_s(x)+D_m$, where
$$
             D_m=(A_*-A)+(B_*-B)m^2\quad(m\ne0),\qquad D_0=0 .
$$
The limit has absolute value at most $C(1+m^2)$ uniformly in $s$. Also $Q_s(x)\to0$ at each fixed $x$ as $s\to\infty$.

**Proof.** For positive $x$ apply (3) and R39.1 step 1 with the common gap. By step 1 the finite nonnegative quantities are bounded by $Q_{0,N}(m)\le C(1+m^2)$ also at aliases. On the limiting measures for positive $x$, $x Q_s(x)=\int e^3/(e^2+s^2)\,d\mu_m(e)$ is dominated by the first moment. Apply dominated convergence. Use the zero definitions at $m=0$.

**⟨1⟩3.** The distribution with coefficients $D_m$ is supported at zero.

> **⟨2⟩1.** Let $f,g$ be real smooth even spatial tests with separated supports in turns. For some $\epsilon>0$ depending only on the clearance and the interaction, and every fixed $s>0$,
> $$
> \limsup_N\left|\sum_m\widehat f_m\widehat g_m Q_{s,N}(m)\right|
>                               \le C_{f,g}e^{-s\epsilon}.
> $$
>
> **Proof.** Smear the currents as in R33.2 step 2. Integrate their vacuum commutator against $e^{-st}$ on $t\ge0$, with the first evolved by $H_N$, and divide by $-2i$. As in R39.1 step 2 this gives the displayed sum with congruent indices also paired, since $\int_0^\infty e^{-st}\sin(te)\,dt=e/(e^2+s^2)$. At finite size one may fold both Fourier lists into residues. Concretely, the sum is then $\sum_{m\ {\rm mod}\ N}(\sum_{j\equiv m}\widehat f_j)(\sum_{k\equiv m}\widehat g_k)Q_{s,N}(m)$. Evenness permits the sign average. Terms with $j\ne k$ tend to zero in absolute sum by the bound in step 2 and rapid decay, since at least one index has magnitude $\ge N/2$. For $0\le t\le\epsilon$ the integral tends to zero by [L83.2 step 2 and QED](local-time-limit.md), as the current smearings have norm $O(N^2)$ and fixed clearance. For the remaining times use
> $$
>          \left|\int_\epsilon^\infty e^{-st}\sin(te)\,dt\right|
>                          \le e^{-s\epsilon}/e\qquad(e>0)
> $$
> by integrating the complex exponential. The zero energy contributes nothing. The same absolutely summable estimate with $Q_{0,N}$ bounds the whole remaining pairing by $C_{f,g}e^{-s\epsilon}$.
>
> **⟨2⟩QED.** On the subsequence in step 2 take the size limit in ⟨2⟩1, then send $s$ to infinity by step 2 and summability. This gives zero on separated pairs for the coefficients $D_m$. Use a smooth even approximate identity at zero for $f$ as in R39.1 step 2 to obtain the support assertion.

**⟨1⟩QED.** The full polynomial sequence $(A_*-A)+(B_*-B)m^2$ represents a distribution supported at zero. Its difference from $D_m$ has only a constant Fourier mode. By step 3 that constant distribution is also supported at zero, hence vanishes. Thus $A_*=A$. By lower semicontinuity of the first moment in R39.1 step 1, $D_m\ge0$ at positive indices. This gives $B_*\ge B$. Use boundedness and take all convergent subsequences for (1)–(2).

## 2. A second spatial inequality

**Inputs.** In §1 take $s\ge0$. Use the divided differences of R39 §2 on nonnegative squares. Put
$$
                       G_s(x)=(x+s^2)^2Q_s(x).
$$

**Output R40.2.** One has
$$
    B\ge0,\qquad -B\le A\le0,\qquad
                  [x_0,x_1,x_2,x_3]G_s\le B                          \tag{4}
$$
on every four distinct nonnegative square nodes.

**⟨1⟩1.** On any six distinct nonnegative square nodes the fifth difference of $G_s$ is nonpositive. On any four such nodes the third difference of $Q_0$ is nonpositive.

**Proof.** Repeat R39.2 steps 1–3 with the current. By R32.1 step 4 its three-cell insertion is fixed by the reflected adjoint. The nonnegative spectral sums on $3\le r\le N-3$ now leave the offsets $0,\pm1,\pm2$, giving a polynomial of degree at most two in $X_N$ in place of the affine contact in R39.2 (4). The same cosine transform of each positive exponential pair gives a nonnegative pole weight. Multiplication by $(X_N+s^2)^2$ gives degree at most four for the contact, and each pole contributes
$$
                 -(s^2-\alpha)^2\Big/\prod_{j=0}^5(X_{j,N}+\alpha)
$$
per unit weight to the fifth difference. The indicator at zero contributes a nonpositive term. Without multiplication the third difference also has nonpositive sign. Use the same mesh and cold limits as in R39.2 step 3. The multiplier is now $(2\pi\lambda^2N)^2/(2\lambda)$ for the current normalisation. At zero momentum the centred diagonal term vanishes in the cold limit by the finite gap, including at $s=0$. Thus the finite inequalities apply to $Q_{s,N}$. Use §1 (2) along any converging coefficient extraction. The extra linear term there and its product with the squared factor drop out of the indicated differences.

**⟨1⟩2.** The coefficient inequalities in (4) hold.

**Proof.** Since $M(x)\ge0$ on all squares, $B\ge0$ and $A+B\ge0$. Now $Q_0(x)=A+Bx$ on positive squares, with $Q_0(0)=0$. Its third difference at $0,x_1,x_2,x_3$ for positive distinct remaining nodes is $A/(x_1x_2x_3)$. Use step 1.

**⟨1⟩3.** Every fourth difference of $G_s$ is nonnegative.

**Proof.** One has $0\le Q_s(x)\le Q_0(x)$ by the integral in §1 step 2. Thus $G_s(x)=O_s(1+x^3)$. Append one square $y$ above any given five nodes in step 1 and multiply the fifth difference by $y$. As $y\to\infty$ the appended term tends to zero, and the remaining terms tend to minus the fourth difference.

**⟨1⟩QED.** Append a large square to any four nodes and apply step 3. Multiply the fourth difference by this square. The appended term has upper limit at most $B$ by $Q_s(y)\le A+By$. The remaining terms tend to minus the third difference. This gives (4).

**Scope.** The quadratic coefficient of the first moment is measured without loss. The argument leaves the quartic coefficient free to lose a nonnegative amount. In particular it does not contradict the high-energy obstruction of R21.
