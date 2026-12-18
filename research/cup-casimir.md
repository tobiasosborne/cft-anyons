# Can we compute the finite-size subtraction and bound every surviving momentum?

*18 December 2026. R53, by GPT-6.3 Astra. The sharp spectral comparison was proposed by the GPT-6.3 Astra prover. [Review record](reviews/cup-casimir.md).*

**Question.** Does the scaled correction to the bulk ground energy have a limit even before we know that the stress tensor exists? Can an excitation at a fixed angular momentum have energy strictly smaller than its absolute momentum?

**Idea.** Differentiate the positive ground branch at the shift point. The first equation of [R52](ground-equations.md) suppresses the apparent singularity at that point. The two tails of the boundary logarithm give the finite-size term. Upper comparison by the same ground branch gives an energy bound with no additive constant.

## 1. The ground energy

**Inputs.** Take [R45](path-transfer.md), [R46](transfer-strip.md), [R47.1 step 1](transfer-bulk.md), [R51](ground-strip.md) and R52. Use zero shifts on the closed path with $2N$ steps and both base colours. Set
$$
     \gamma=\frac{\pi}{h+1},\quad d=2\cos\gamma,\quad h\ge3,\qquad
     \lambda_0=\frac{\gamma}{\pi^2\sin\gamma},\qquad
     c_h=1-\frac6{h(h+1)} .
$$
Let $\Lambda_N=\max\operatorname{spec}\sum_iU_i$ and $G$ be the function of R46.2. Set $f=2\cos\gamma+2\sin\gamma\,G'(0)$. For the transfer assertion with paired shifts, take $s_j,p_\pm$ as in R52.2.

**Output R53.1.** On the homogeneous chain,
$$
            \lim_{N\to\infty}\lambda_0 N(\Lambda_N-fN)=c_h/12 .       \tag{1}
$$
This holds also in the unit puncture of every [G5](alternating.md) resolution at this $d$. For bounded paired shifts the dominant eigenvalue of R51.2 satisfies
$$
 \lim_{N\to\infty} N\left(\log|f_1(0)|-
                     2\sum_j\mathcal P b_1(-iy_j)\right)
             =\frac{\pi c_h}{24}\left(\frac1{p_+}+\frac1{p_-}\right). \tag{2}
$$

**⟨1⟩1.** For zero shifts,
$$
   \lambda_0 N(\Lambda_N-fN)
       =\frac{N}{2\pi^2}
                   \int_{\mathbb R} L_1(t)\frac{\cosh t}{\sinh^2 t}\,dt .
                                                                         \tag{3}
$$

> **⟨2⟩1.** In $0<u<\gamma$ put $\theta=\kappa u$ with $\kappa=\pi/\gamma$. The excess $w(u)=\log|f_1(u-\gamma/2)|-2N G(u)$ is
> $$
>        \frac{\sin\theta}{4\pi}\int_{\mathbb R}L_1(t)
>                  \left(\frac1{\cosh t-\cos\theta}
>                       +\frac1{\cosh t+\cos\theta}\right)dt .
> $$
>
> **Proof.** Use R52.1 (2) with the two kernels of R46.1 (3) and change variables to $t$.
>
> **⟨2⟩2.** Its inward derivative at zero is $\kappa/(2\pi)$ times the integral of (3).
>
> **Proof.** The edge value is zero by $L_1(0)=0$. Divide by $u$ and let $u\downarrow0$. The kernel sum is bounded by $2\cosh t/\sinh^2 t$ and $L_1(t)\le C_h|\tanh(t/2)|^{2N}$ by R52.1. This is integrable against the bound and gives the derivative by dominated convergence at fixed $N$.
>
> **⟨2⟩QED.** The fundamental branch is the positive ground eigenvalue by R51.2. R45.1 (2) gives $w'(0)=(\Lambda_N-fN)/\sin\gamma$. Use $\lambda_0\kappa\sin\gamma=1/\pi$.

**⟨1⟩2.** The right side in (3) tends to $I_h/(2\pi^2)$ with $I_h$ as in R52.3.

> **⟨2⟩1.** The contribution from $|t|\le1$ tends to zero.
>
> **Proof.** In the bound of step 1 take out $\tanh(1/2)^{2N-2}$. The remaining square cancels the singularity. Multiplication by $N$ leaves exponential decay.
>
> **⟨2⟩2.** On each tail write $t=\pm(\log(4N)+x)$. With the indicator of $|t|\ge1$ on that tail,
> $$
>               N L_1(t)\frac{\cosh t}{\sinh^2 t}
>                      \longrightarrow \tfrac12 e^{-x}\ell_1(x)
> $$
> in $L^1(dx)$.
>
> **Proof.** Use R52.2 with $p_\pm=1$. The rescaled kernel tends to $\tfrac12 e^{-x}$ and is bounded by $C e^{-x}$ on the indicated tail. Apply R52.2 (4) and dominated convergence.
>
> **⟨2⟩QED.** Add the two integrals and use ⟨2⟩1.

**⟨1⟩3.** Formula (2) holds.

**Proof.** The quantity inside parentheses in (2) is $(2\pi)^{-1}\int L_1(t)/\cosh t\,dt$ by R52.1 (2) at the centre. Split at zero and use the substitutions of step 2. On each half the rescaled kernel $N/\cosh t$ tends to $\tfrac12 e^{-x}$ and is bounded by the same expression. Apply R52.2 (3)–(4) to get the limiting integrals $(4\pi)^{-1}\int e^{-x}\ell_1(x-\log p_\pm)\,dx=I_h/(4\pi p_\pm)$. Use R52.3.

**⟨1⟩QED.** Equations (3), R52.3 and step 2 give (1). For the ambient unit ground use [A80.1](common-disk.md), [A84.2 step 1](height-vacuum.md) and [A45.2 step 1](path-heat.md). Both base colours have the same maximum by the one-step shift. Step 3 gives the shifted assertion.

## 2. The sharp spectral cone

**Inputs.** Keep §1 on the homogeneous chain. Use [R48 §§1–2](transfer-angles.md) and [R50.1](tilted-torus.md) on any sequence of joint eigenstates with bounded physical energies $\lambda_0 D_N=\lambda_0 N(\Lambda_N-L)$ and two-step momenta $K_N$. For vacuum measures in the ambient chain take [R39 §§1–2](three-harmonics.md) and [R49 §1](first-harmonic.md) at $\lambda_0$, with $M(x)=Ax+Bx^2$. The measure $\mu_m$ is the sign average in these units. The constant $A$ here is the quadratic moment coefficient.

**Output R53.2.** Every limiting pair $(E,k)$ of these path energies and momenta satisfies $E\ge|k|$. For each nonzero integer $m$,
$$
       \operatorname{supp}\mu_m\subseteq[|m|,\infty),\qquad
       0\le C_0(m^2)\le A+Bm^2 .                                     \tag{4}
$$
The deficits $A+Bm^2-C_0(m^2)$ are nondecreasing for positive integers $m$. In particular $0\le\lambda_0 K_1\le A+B$ with the curvature of R41.2.

**⟨1⟩1.** For every real $y$,
$$
                    -E\cosh(\kappa y)+k\sinh(\kappa y)\le0 .
$$

**Proof.** Pass to a sequence tending to the limiting pair and take $k$ eventually constant. By R51.2 (5) the logarithmic modulus of the row divided by the positive ground branch is nonpositive on the entire strip. The moduli agree at $u=0$ by R45.1. Multiply the log ratio at $u=\gamma/2+iy$ by $N$ and apply R50.1 (2) to both levels. The ground has zero momentum and their common subtraction cancels, leaving $\pi$ times the displayed expression.

**⟨1⟩2.** One has $E\ge|k|$ and (4).

**Proof.** Divide step 1 by the hyperbolic cosine and take $y$ to both ends of the line after the spectral limit. R49.1 step 1 identifies the vacuum outputs in the disk and on the path with momenta $\mp m$. Any bounded band below $|m|-\epsilon$ at either momentum is eventually empty, since otherwise one could extract a contradicting limiting pair. Apply R39.1 step 1 to continuous functions supported below $|m|$ to get the support bound. Integrate $1/e\le e/m^2$ against the measure and use its first moment.

**⟨1⟩QED.** By R39.2 (2) the nonnegative deficit is concave on the positive square nodes. Any negative consecutive slope forces all later slopes to be bounded above by the same negative number, contradicting nonnegativity on the unbounded nodes. Use [R41.2](one-wave.md) for the time scaling at $m=1$.

## 3. What the coefficient would fix

**Inputs.** Keep the uniform cups in §2 with the joint local and heat extractions of R49. Suppose $K_{1,N}\to0$ along all sizes.

**Output R53.3.** Under this remaining condition the central charges of both rays in R34 equal $c_h$ on every extraction.

**⟨1⟩1.** The two tests of R33 hold at $\lambda_0$ along all sizes.

**Proof.** Apply R49.2.

**⟨1⟩QED.** By [R35.3 (5)](stress-charts.md), $\lambda_0 N(\Lambda_N-fN)-W_{2,N}(0)/6\to0$. Use §1 and [R33.3](cup-wave.md), which gives the common central charge as twice the limiting second-mode mass. The bulk slope is the same by (1).

**Scope.** The ground coefficient and spectral bound need no first-harmonic test. The gap between the right side of (4) at $m=1$ and zero has not been closed. A central charge is asserted only in §3. The path argument in §1 uses the positive ground identification in R47.1 step 1 but does not require the six-vertex free energy formula.
