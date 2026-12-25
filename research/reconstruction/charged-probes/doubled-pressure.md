# Can loss of the joint gap be seen in a fixed local pressure?

*25 December 2026 · GPT-6.3 Astra · DPk1–DPk2*

**Question.** Suppose the vacuum in the unit puncture is simple with a uniform gap, heat is bounded, and the joint gap fails. Can one choose a finite local perturbation, before taking the thermodynamic limit, that sees the failure? On the ordinary doubled system of PR181 the answer below is yes. The pressure jump per block can be taken arbitrarily close to one. The field size may grow with the required accuracy.

[PR178 PK4](../../../research/reconstruction/pressure-kink/proof.md#6-pk4-the-kink-at-zero-field) gives a pressure kink for coexisting **neutral** vacua under exponential collapse. We use its pressure argument for an ordinary checkerboard. Instead of the exponential estimates, we use two comparisons on a fixed tiling, uniform at all larger multiples. These come from PR181 applied to a **charged** obstruction.

## 1. A fixed local field

**Inputs.** An arbitrary nontrivial unitary fusion category $\mathcal C$, a symmetrically self-dual $u$ with $1\subset uu$ generating, and one face $F\ge0$, $S(F)=F$ in $\operatorname{End}(uu)$. Use [PR181 §1](../../../research/reconstruction/charged-persistence/persistence.md) and its (H). At every even $n\ge n_0$ the joint maximum $\lambda_n$ is positive, $Q_n(n/2)\le Q_*$ and the unit ground is simple with all other unit levels at least $\Delta>0$. Assume
$$
 \liminf_{n\to\infty,\ n\ {\rm even}} e_n(F)=0
$$
for the least nonunit scaled level.

Use the [AT2](../../../research/reconstruction/charged-persistence/lift.md) ordinary positive self-turned face $G$ on $V\otimes V$, its unnormalised scalar sandwich $S_n$ on $V^{\otimes 2n}$ and top vector $\omega_n=I_n(\Omega_n\otimes\bar\Omega_n)$ of norm one, where $\Omega_n$ is a unit top vector in the unit puncture. Put $T_n=S_n/\lambda_n^2$ of norm one. The scalar shift fixes $\omega_n$. Use $f=\lim_n n^{-1}\log\lambda_n$ from PR181 A. In the following, $N$ counts blocks of $b$ cells and $n=Nb$ counts cells.

**Output DPk1.** There are $a>0$, even $b_i\to\infty$, and orthogonal projections $P_i$ on blocks of $b_i$ cells, each fixed by the spatial mirror of PR181 G, with the following property. For $b=b_i$, $4\mid N$ and late $i$, denote the translates to the $N$ consecutive disjoint blocks by $P^{(r)}$, $0\le r<N$. Then, with an error $\tau_i\to0$ independent of $N$,
$$
 a\le\langle\omega_n,P^{(0)}\omega_n\rangle\le1-a,\qquad
 \|(1-T_n^n)P^{(0)}\omega_n\|\le\tau_i,\qquad
 \|(P^{(r)}-P^{(0)})\omega_n\|\le\tau_i.                       \tag{1}
$$

**⟨1⟩1.** The first two bounds and the mirror property hold.

**Proof.** Choose even $l_i\to\infty$ with $e_{l_i}\to0$ and extract a fixed nonunit minimising charge. Apply PR181 H to this face with $n_i=l_i$ and auxiliary sizes $N_i=l_i^2$. No lower bound is required at the latter sizes. PR181 I and J yield $m_i=4b_i$, projections and the first two bounds at every multiple of $m_i$, with $a=c/2$ from J (13). Output I ⟨1⟩4 fixes the chosen label under the mirror eventually. By translation invariance we may take the chosen block to be the first. Keep its placement within each block.

**⟨1⟩2.** For $P=P^{(0)}$ and $Q=P^{(r)}$ at distinct blocks we have
$$
 \frac{\operatorname{Tr}\big(T_n^{2n}(P-Q)^2\big)}
      {\operatorname{Tr}T_n^{2n}}\le \frac{B(\epsilon_i)}2 ,
$$
where $B(\epsilon_i)\to0$ as in [AT6](../../../research/reconstruction/charged-persistence/contour.md).

**Proof.** Use AT6 with the singleton of the selected projection on the $N$ by $2N$ block torus of PR181 I ⟨1⟩2–3. Sum all sites other than the two indicated blocks at one time. Their colours give the product $(2P-1)(2Q-1)$. The disjoint projections commute, so one minus this product is $2(P-Q)^2$. Trace normalisation cancels the top power. The trace on the left is nonnegative by positivity. AT6 supplies the claimed upper bound.

**⟨1⟩3. QED.**

**Proof.** In an orthonormal eigenbasis containing $\omega_n$ the numerator in step 2 dominates $\|(P-Q)\omega_n\|^2$. The denominator is at most $Q_*^2$ by PR181 I ⟨1⟩1. Take the larger of the step 1 error and $Q_*\sqrt{B(\epsilon_i)/2}$. Equality of the two projections for $r=0$ handles the omitted case.

## 2. Response of the doubled system

**Inputs.** As in §1. For a fixed even $b\ge4$ and a fixed mirror-invariant orthogonal projection $P$ on one block, set
$$
 A_N=\sum_{r=0}^{N-1} P^{(r)},\qquad
 \phi_N(t)=\frac1N\log\| S_{Nb}^{b/2} e^{tA_N} S_{Nb}^{b/2}\|,\qquad
 \phi(t)=\lim_{N\to\infty,\ N\ {\rm even}}\phi_N(t).
$$

**Output DPk2.** The limit exists, is convex, has all slopes in $[0,1]$ and $\phi(0)=2fb^2$. For any $0<\epsilon<1$ there is a fixed $b,P$ as above for which
$$
 (1-\epsilon/2)t\le\phi(t)-\phi(0)\le t\quad(t>0),\qquad
 (\epsilon/2)t\le\phi(t)-\phi(0)\le0\quad(t<0).                  \tag{2}
$$
In particular $\phi'(0+)-\phi'(0-)\ge1-\epsilon$.

**⟨1⟩1.** The pressure exists and has the claimed convexity, bounds on slopes and value at zero.

**Proof.** We give the scalar version of PR178 PK4(i), checking the two strip boundaries.

> **⟨2⟩1.** For $h\ge1$ integral let $Z(N,h)$ be the trace of the $h$th power of the positive matrix inside the norm. At each fixed $h$,
> $$
> Z(N+N',h)\le Z(N,h)Z(N',h)\qquad(N,N'\ge4\text{ even}).
> $$
>
> **Proof.** The mark at one time is the product of $e^{tP}$ over blocks since the block projections commute. In the spatial reading one block of width $b$ and time height $bh$ is a single strip. By PR181 G ⟨1⟩3 the same split square roots are used at the left and right boundaries and its adjoint is the reflected strip. The mark is inserted between inside half layers and is fixed by the mirror for real $t$. Thus the strip is a Hermitian matrix $Y$ independent of $N$ and the ordinary trace equals $\operatorname{Tr}Y^N$. For even exponents all terms in its eigenvalue sum are nonnegative. The diagonal terms of the product of the two sums give the inequality.
>
> **⟨2⟩2.** The function $\phi$ exists with $\phi(0)=2fb^2$.
>
> **Proof.** The sandwich is positive and nonzero for all large even $N$ by (H). Restrict to those sizes in the preceding inequality. Take logarithms, divide by $h$ and let $h\to\infty$ to get subadditivity of $N\phi_N(t)$. At $t=0$ one has $\phi_N(0)=2b\log\lambda_{Nb}/N$. For each real $t$,
> $\min(0,t)\le\phi_N(t)-\phi_N(0)\le\max(0,t)$ since $0\le A_N\le N$. For any sufficiently large fixed even $L$, divide a large even $N$ into copies of $L$ and a bounded even remainder above the starting threshold. Subadditivity gives $\limsup_N\phi_N(t)\le\phi_L(t)$, hence convergence to the infimum over these $L$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The logarithms of the positive Rayleigh quotients divided by $N$ are logarithms of positive weighted sums of exponentials divided by $N$, with exponents between $0$ and $N$. Their first derivatives are weighted means of the exponents divided by $N$, their second derivatives are variances divided by $N$. Convexity and the slope bounds pass to the supremum and then to the limit. Use ⟨2⟩2 for the value at zero.

**⟨1⟩2.** Take $b=b_i$, $P=P_i$ and $4\mid N$. For $Q=P^{(0)}$ or $1-P^{(0)}$, let $\xi=Q\omega_n/\|Q\omega_n\|$ and $z=T_n^{b/2}\xi$. Put $\rho=\tau_i/\sqrt a$. Then $\|z-\xi\|\le\rho$. If $\rho<1/2$, for $\zeta=z/\|z\|$,
$$
 \frac1N\langle\zeta,A_N\zeta\rangle
 \begin{cases}
 \ge 1-\rho-4\rho & (Q=P^{(0)}),\\
 \le \rho+4\rho   & (Q=1-P^{(0)}).
 \end{cases}
$$

**Proof.** By (1) both choices give $\|Q\omega_n\|\ge\sqrt a$ and $\|(1-T_n^n)Q\omega_n\|\le\tau_i$, since $T_n\omega_n=\omega_n$. As $b/2\le n$, positive functional calculus gives the stated bound on $\|z-\xi\|$. By (1) and commutation of $Q$ with each difference, $\|(P^{(r)}-P^{(0)})\xi\|\le\rho$. Thus the mean expectation in $\xi$ differs by at most $\rho$ from one or zero respectively. Since $\|\zeta-\xi\|\le2\rho$ and the average is a contraction, its expectation changes by at most $4\rho$.

**⟨1⟩3.** For both choices and all $t\in\mathbb R$,
$$
 \phi_N(t)\ge\phi_N(0)+\frac{2\log(1-\rho)}{N}
                     +\frac tN\langle\zeta,A_N\zeta\rangle .
$$

**Proof.** Evaluate the norm on $\xi$. After dividing out the unmarked top power this gives $\langle z,e^{tA_N}z\rangle$. Its value is at least $(1-\rho)^2\exp(t\langle\zeta,A_N\zeta\rangle)$ by convexity of the exponential in the spectral probability measure of $\zeta$.

**⟨1⟩4. QED.**

**Proof.** Fix $i$ so large that $5\rho\le\epsilon/2$ and step 2 applies. Take the first vector for $t>0$ and the second for $t<0$. Send $N$ through multiples of four to infinity at this fixed field. Steps 1–3 give (2), and the one-sided derivatives follow by convexity. The error term in step 3 vanishes even at fixed $i$.

**Limits.** This is a fixed perturbation of a doubled scalar checkerboard. It need not give a perturbation within the self-turned cone of the original category. The jump is per block and may become small per original cell and period. No uniform bound on the block width, converse to the kink assertion, choice of rule or fixed point is proved.
