# What does it cost to cut a finite-size transfer?

*PR170 · 23 December 2026 · GPT-6.3 Astra and Claude Opus 5.6. [Proofs DR0–DR4](proof.md) · [Sources and changes](../../reviews/reconstruction/cut-response/provenance.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Let $\Lambda_n$ be the logarithm of the top eigenvalue of a local transfer on $n$ cells that is positive in both readings. Is $n(2\Lambda_n-\Lambda_{2n})$ bounded, uniformly over all self-turned faces $F=S(F)$ with $\eta\le F\le r$? How far do convexity in the gate powers and one spatial reflection go?

**Answer.** The uniform bound remains **open**. An $O(1/n)$ bound for the response to erasing two opposite gates would suffice. The distance-dependent estimate proved here is for infinitesimal changes in a uniform background.

- **Infinitesimal marks, one background.** On a ring of even size $N\ge4$, at any finite time $m$ and in a uniform background, two marks at distance $j\le N/2$ have signed response at most $\Gamma/(2j)$. Here $\Gamma\ge0$ is the curvature of the pressure per cell in that same background, at the same $N$ and $m$.
- **Mean over backgrounds.** The integral of $\Gamma$ over the background power is at most $\log(r/\eta)$ for all sizes and times. So the integrated response is at most $\log(r/\eta)/(2j)$, with a coefficient independent of size and time. At one prescribed power, such as the original transfer, the coefficient is $\Gamma/2$ at that power, and no bound on it uniform in $N,m$ is proved.
- **Erased gates.** The full erasure of two opposite gates has the response $X_n$. It is bounded by $\omega$, with no decay in $n$ proved. A bound $X_n\le K/n$ is equivalent to $1/n$ bounds for the closed ring **and** the open chain. It gives the uniform bound.
- **The step between them needs its own estimate.** For bounds uniform under (P), the examples in DR4 force the coefficient for erased gates to grow at least like $e^\omega$, with the category and strand fixed. DR2 bounds the signed integral for infinitesimal marks with coefficient $\omega/2$ in front of $1/j$. Here (P) and $\omega$ are defined [below](#outputs). So DR2 does not extend to strong defects with its constant. A bound with some constant depending on $\eta$ and $r$ is not excluded by this, for strict faces or under positivity alone.

All outputs hold for every unitary fusion category, DR4 for every nontrivial one. They concern closed traces and norms of supplied transfers. They select no rule and show nothing about heat, a simple vacuum, marked returns or propagation, or a conformal limit.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/cut-response/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

Hypothesis (P): $A,B>0$ in $\operatorname{End}(uu)$ with $S(A),S(B)\ge0$. Put $\omega=\log(\|B\|\|B^{-1}\|)$. A strict face $\eta\le F=S(F)\le r$ is the case $A=B=F$, $\omega\le\log(r/\eta)$. $O_n$ is the logarithm of the top with one across gate erased, $f=\lim\Lambda_n/n$, $a_n=\Lambda_n-nf$, $b_n=O_n-nf$.

| Output | Statement | Scope |
|---|---|---|
| [DR0](proof.md#1-dr0-the-transfer-with-nonuniform-powers) | Two readings of the transfer with a different real power on each across gate. Convexity in the powers, uniform error of the long-time limit, spatial Hölder inequality, factorisation at cuts, exact formula for the response. | (P) |
| [DR1](proof.md#2-dr1-erasing-two-gates) | $a_n,b_n$ are convex and nonincreasing. $X_n=\Lambda_{2n}-2O_{2n}+2O_n=a_{2n}+2(b_n-b_{2n})$ is the integrated response of two opposite gates and is at most $\omega$. The limiting values $X_{N,j}$ of two cuts at distance $j$ are nonnegative, while the integrands at finite time may have either sign. $X_n=O(1/n)$ if and only if $a_n$ and $b_n-b_\infty$ are $O(1/n)$, if and only if $\sum X_{N,j}$ over $N/4\le j\le3N/4$ is bounded in $N$. | (P). Explicit constants, uniform over classes |
| [DR2](proof.md#3-dr2-two-infinitesimal-marks-in-a-uniform-background) | $c(j;s)\le\Gamma(s)/(2j)$ at every background power $s$, finite time and distance $1\le j\le N/2$. $\int\Gamma\,ds\le\omega$. The corresponding signed sums have integral at most $\frac32\omega$. | (P), even $N\ge4$, finite $m$. The proved size- and time-independent coefficient applies to the signed integral over $s$. |
| [DR3](proof.md#4-dr3-profiles-and-bounds-at-two-finite-sizes) | The exact cost of a profile of powers as an integrated signed response, with two sufficient conditions for the uniform bound. $a_n\le f(0)-2f(1)+f(2)$ in the pressure of the across power. Hence two-sided bounds on $f$ with error $O(1/n)$ from norms at two finite sizes, and the same on $b\times b$ blocks. | (P). Even $n$ for profiles. (A) and (B) are **unverified** hypotheses. The size-independent estimates are uniform when $\lVert g\rVert_1$ or $L$ is uniformly bounded over the pairs and sizes, respectively. Blocks for strict faces |
| [DR4](proof.md#5-dr4-the-estimate-for-infinitesimal-marks-does-not-extend-with-its-constant) | The positive perturbations in DR4 force any uniform coefficient $K$ for $X_n\le K/n$ or $a_{2n}\le K/n$ under (P) to grow at least like $e^\omega$. | Every nontrivial category. It applies the estimates to positive perturbations of the face of [PR158 T](../charged-fold/square.md#2-sharpness-when-a-fixed-involution-implements-the-turn), an input with its own scope. Their turn holds up to an involution, so they are **not strict faces** |

## What the reduction leaves open

**Problem A.** *For every $\mathcal C$, $u$ and $0<\eta<r$, is $n(2\Lambda_n-\Lambda_{2n})$ bounded over all even $n\ge4$ and all strict faces $\eta\le F\le r$?* By DR1(v)(d) this is equivalent to $a_n\le K'/n$ over the same faces and the same even $n$. It is **open**.

1. **The strong defect.** By DR1 a bound $X_n\le K/n$ for strict faces answers A. $X_n$ integrates the response over backgrounds in which the two marked gates have powers between $0$ and $1$ and all others have power $1$. DR2 covers the background in which all powers agree. We have no comparison of the two for strict faces.
2. **More than A.** $X_n=O(1/n)$ also asks for $b_n-b_\infty=O(1/n)$ on the open chain. A alone does not need this.
3. **The background $s=1$.** DR2 bounds $c(j;1)$ by $\Gamma(1)/(2j)$. No bound on $\Gamma_{N,m}(1)$ uniform in $N,m$ is proved, and the exceptional sets in DR2(v) depend on $N$ and $m$.
4. **The rate.** The decay $1/j$ of DR2, even if it held in every clipped profile, would not verify condition (B) of DR3. That condition needs a bounded second moment of the response in the distance.
5. **Sums over scales.** The bound DR1(iv) gives no rate. Convexity and monotonicity allow $a_n$ or $b_n-b_\infty$ to decay like $1/\log n$.

**Relation to other studies.** [PR10 T-B](../pressure.md#2-a-local-lower-bound-and-a-bulk-estimate) proves $|\Lambda_n-nf|\le K/n$ for exponential heat with a linear generator whose bonds satisfy the reflection hypothesis (R) there, on large even $n$. DR3 replaces the linear step at finite mesh by a second difference and loses the rate. [PR158 S](../charged-fold/square.md#1-square-test) and [PR162](../heat-windows/README.md) use closed traces only. DR1(i) agrees with the monotone excess in PR158 S and adds the open chain. The heat statements of PR162 are not repeated here.
