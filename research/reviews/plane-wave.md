# Independent review of R60

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [plane-wave.md](../plane-wave.md) at SHA-256 `d2bcae08ad01893ea04406041991e44fb27b9cc738622097920baa08707d1ee1`.*

**Verdict.** R60.1 is accepted on this revision as stated. It is conditional on the support hypothesis (1), on A87.2, on R57.1 and R32.2 with the inputs recorded in their reviews, and on L83.2. Through A87.2 it carries A44 (R) via A49 for $1<d<2$. It does not use R47–R50 or R53.2. The only use of A60 is through A61–A62 inside A87.2, as for A84.2 and A66. No numbered step needs repair. I tried to break the localisation of the wave error, the transfer of a bounded function of it through A87.2, the differentiation at $a=0$ and the spectral tails. No step fails. The output holds along the sizes $l=rN$ for the given sequence $N$, not along all sizes.

## Findings by step

- **⟨1⟩1.** Accepted. With $H_{M,N}\Omega_M=0$ one has $Y^M(f,t)\Omega_M=2\cos(tH_{M,N})X^M(f)\Omega_M-X^M(f_t+f_{-t})\Omega_M$, and $\widehat{f_{\pm t}}(p)=e^{\mp ipt}\widehat f(p)$. Each of the three terms of the squared norm is an instance of R57.1 (3) with a bounded continuous multiplier, and the sum is $4\int|\widehat f|^2(\cos te-\cos tp)^2\,d\nu$. This vanishes on the support (1).
- **⟨1⟩2 ⟨2⟩1.** Accepted. The ground subtraction in $X^q$ commutes with conjugation, so the scalar in $Y^q$ is $\lambda_0N(\Lambda_q/q)\sum_j g_R(x_j)$ with $g=2f-f_t-f_{-t}$. The sampled periodisation equals $\sum_{j\in\mathbb Z}g(2\pi j/N)=N\sum_b\widehat g(bN)$ by Poisson summation with spacing $2\pi/N$ and the convention of R57. The $b=0$ term vanishes because $\widehat g(0)=0$. The rest is $O(N^{-\infty})$ and $\Lambda_q/q$ is bounded.
- **⟨1⟩2 ⟨2⟩2.** Accepted. The interaction picture identity bounds the difference of the full and restricted evolutions by the time integral of commutators of the omitted terms with the restricted evolute. Only the boundedly many omitted terms meeting the segment contribute, so the bound is independent of $M$. L83.2 with $a_N=1/N$ gives an $e^{-cN}$ factor for $|t|$ below a fixed multiple of the clearance. With $\|X^q(f)\|=O(N^2)$ the error is $O(N^3e^{-cN})$.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. The restricted generator and $X^q(f)$ minus its scalar are the same element of the finite diagram algebra on both rings, so their exponentials and conjugates are too. For real $f$ the word $Y_{\rm loc}$ is self-adjoint. Its support has length below $\pi r$, which is less than half of the circumference $2\pi r$ of the short ring.
- **⟨1⟩3.** Accepted. $(1-\cos(aY_{\rm loc}))/2$ is a positive contraction in the coupon algebra, and its ground expectation equals $\tfrac14\|(e^{iaY_{\rm loc}}-1)\Omega\|^2\le\tfrac14a^2\|Y_{\rm loc}\Omega\|^2$. On the long ring this tends to zero by step 1 and the norm approximation of step 2. A87.2 applies with $n=l=rN$, $m_n=M$ and $M/l\to\infty$, after a common translation to centre the support. The arc fraction is fixed and below one half. The replacement of $Y_{\rm loc}$ by $Y^l(f,t)$ costs at most $|a|\|Y_{\rm loc}-Y^l\|\to0$.
- **⟨1⟩4 ⟨2⟩1.** Accepted. On the $l$ ring, R57.1 (5) with $R=r$ gives $X^l(f)=r^{-2}\sum_mF_N(m/r)E_{m,l}$ over the principal range $|m|\le rN/2$, where $F_N$ is rapidly decreasing uniformly in $N$. Only $m=0$ carries the subtraction, and $E_{0,l}=H_{l,l}$. R32.2 (3) gives $\|(1+H_{l,l})^{1/2}E_{m,l}\Pi_K\|\le C_K(1+|m|)^2$ uniformly in $l\ge6$. The evolution by $e^{itH_{l,l}/r}$ commutes with $\Pi_K$ and with $(1+H_{l,l})^{1/2}$.
- **⟨1⟩4 ⟨2⟩2.** Accepted. See Lemma R1 below for the inequality. With $\|Y\Omega_l\|\le C$ from ⟨2⟩1 at $K=0$, dividing by $|a|$ gives $\|\Pi_KY\Omega_l\|\le|a|^{-1}\|(e^{iaY}-1)\Omega_l\|+\tfrac12|a|C_KC$. Step 3 kills the first term in the size limit, then $a\to0$.
- **⟨1⟩4 ⟨2⟩QED.** Accepted. $\|(1-\Pi_K)Y\Omega_l\|\le(1+K)^{-1/2}\|(1+H_{l,l})^{1/2}Y\Omega_l\|$, uniformly in size.
- **⟨1⟩5.** Accepted. With $g(x)=e^{imx/r}$ on the circle of length $2\pi r$ one has $X^l(g)=\lambda_0N\sum_je^{2\pi imj/l}(h_j+\Lambda_l/l)=E_{m,l}/r$ and $g(\cdot\mp t)=e^{\mp imt/r}g$. Since $H_{l,N}=H_{l,l}/r$, $Y^l(g,t)\Omega_l=(2/r)(\cos(tH_{l,l}/r)-\cos(tm/r))E_{m,l}\Omega_l$. A smooth partition into at least five pieces of length below $\pi r/2$, split into real and imaginary parts, and linearity of $Y^l$ in $f$ give (4).
- **⟨1⟩QED.** Accepted. R57.1 (4) at the $l$ ring bounds the mass and first moment of the spectral measure of $E_{m,l}\Omega_l$, so the family is tight. Each cluster measure $\sigma$ satisfies $\int(\cos(tu/r)-\cos(tm/r))^2d\sigma=0$ on a dense set of $t$ in an interval about zero, hence on the interval by continuity in $t$. Comparing second derivatives at $t=0$ gives $u^2=m^2$ on the support, so $u=|m|$. The multiplier $(e^{-t_0u}-e^{-t_0|m|})^2$ is bounded and continuous and vanishes there. The squared norm in (3) is exactly the left side of R33 (1) at size $l$ with $\lambda=\lambda_0$. The reference $\Lambda_l$ is the unit maximum of A48 §2 ⟨1⟩1, so $H_{l,l}$ is the R33 energy at $\lambda_0$.

## Supplementary verification

**Lemma R1.** *Inputs.* A self-adjoint matrix $Y$ on a finite-dimensional Hilbert space, vectors $\xi,\Omega$ and real $a$. *Output.* $|\langle\xi,(e^{iaY}-1-iaY)\Omega\rangle|\le\tfrac12a^2\|Y\xi\|\|Y\Omega\|$.

⟨1⟩1. For real $x\ne0$ put $k(x)=(e^{iax}-1-iax)/x^2$ and $k(0)=-a^2/2$. Then $|k(x)|\le a^2/2$ and $e^{iax}-1-iax=x\,k(x)\,x$.
**Proof.** $e^{iax}-1-iax=-x^2\int_0^a\int_0^s e^{iux}\,du\,ds$, whose double integral has modulus at most $a^2/2$.

⟨1⟩2. $\langle\xi,(e^{iaY}-1-iaY)\Omega\rangle=\langle Y\xi,k(Y)Y\Omega\rangle$.
**Proof.** Spectral calculus for $Y$ and ⟨1⟩1, using $Y^*=Y$.

⟨1⟩3. QED.
**Proof.** Cauchy–Schwarz and $\|k(Y)\|\le a^2/2$ from ⟨1⟩1.

## Diagnostic

No numerical checks were run.

## Scope of acceptance

R60.1 is accepted for the diagram unit puncture with $1<d=2\cos\gamma<2$, any fixed integer $r\ge1$ and the rings of $l=rN$ cells, where $N$ runs along a sequence with $M/N\to\infty$ and $\nu_{M,N}\to\nu$ satisfying (1). The conclusion is R33 (1) at $\lambda_0$ on that sequence of sizes. It does not give R33 (1) along unrelated sizes, and it leaves (1) itself open. Nothing is rejected.
