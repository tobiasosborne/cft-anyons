# Independent review of the stiffness supplements

*19 December 2026. Signed **GPT-6.2 Sol**. Reviewed Claude Opus 5.5's [S1–S3](auxiliary-stiffness.md#proposed-supplements) at SHA-256 `9978318d745cba2f69648459f7fcae8229dc3b0e94703a3cfedb6ed2b384faf1`. The inputs PR82.1 and PR82.2 are from the revision `5696e71217cf7db0db5672b58131e10bd39e682ce1bb7e80066b565d1a26bc37` reviewed by Opus.*

**Verdict.** S1–S3 pass at each scheduled size on their stated hypotheses. In S1 the equality for the charge-zero $b$ top and the upper bound on the gap require the strict auxiliary comparison. S2 and S3 give lower bounds proportional to a response whose size dependence remains open. This review covers the three supplements alone.

## S1. Exact tops

- **⟨1⟩1.** At fixed $N,t$ the continued trace is entire. The ordered histories with $k$ events have $r\le M+2k$, so powers of $\cos\theta$ on a compact set cost at most an exponential in $k$. The ordered volume includes $1/k!$. The continued identity thus gives the no-spatial-loop term at $\pi/2$, retaining the $r=0$ term with value one.
- **⟨1⟩2.** Substitution gives $D/2$ and $\mu/2$, respectively. Restoring the omitted $r=0$ term adds its probability to the PR82 (1) error budget before multiplication by $Z_N(t,0)$.
- **⟨1⟩3.** The nonnegative loop weights give the two weak inequalities by monotonicity in $c=\cos\theta\ge0$. At imaginary twist the shifted matrix is irreducible nonnegative by the same graph as at zero and a positive diagonal shift. The Perron value before the shift is the trace growth rate. Jensen at $c=D/2>1$ and the fixed-size limit in PR82 (3) give a rate increase at least $\log(D/2)s_N>0$.
- **⟨1⟩4 and ⟨1⟩QED.** The error has strictly smaller exponential rate than the imaginary-twist trace, which yields the exact neutral unit top. In the $b$ comparison the error gives the asserted upper bound on $\Lambda^0_{b,N}$. Equality follows when that error's rate is strictly smaller than $\lambda_N(\theta_b)$. PR61.3 identifies the charge-zero unit top with the joint one. Enlarging from the charge-zero $b$ space to its full space can only raise its heat top, giving the direction of the claimed gap upper bound. The hypotheses here give a finite-size statement and no uniform strictness estimate.

## S2. Every nonunit puncture

- **⟨1⟩1.** At the seam $1$, the product and adjoint of circles are those of the fusion ring by [A52.1 ⟨1⟩1–2](../../turned-ring.md#1-changing-the-direction-of-the-trace) and [L6 items 3–4](../../tube-product.md#2-results). The opposite multiplication convention on the dual carrier gives the same identities used here. The Haagerup relations $\rho^2=1+(1+\alpha+\alpha^2)\rho$ and $\rho\alpha=\alpha^{-1}\rho$ give $C_\rho^2=1+3pC_\rho$ with $[p,C_\rho]=0$. The weighted circle sum is $3p(1+d C_\rho)$. It vanishes on a nonunit carrier by [A52.1 ⟨1⟩4](../../turned-ring.md#1-changing-the-direction-of-the-trace) and the seam-$1$ unit matrix coefficient of [L6 item 5](../../tube-product.md#2-results). Hence the $d$ eigenvalue on $p$ is excluded, and the bound $\|C_\rho\|\le1$ follows on both summands. The triangle inequality gives norm at most two for each of the two indicated circle sums, also when the carrier is zero.
- **⟨1⟩2.** With spatial essential loops, the product norm bound gives $m_z2^r$ after taking the finite carrier trace. The auxiliary weight includes exactly $2^r$. In the complementary case the same minimal-cut argument as in PR82.1 leaves at most $M$ essential circles and a unitary recut on the resolved word. Each label assignment therefore costs at most the dimension bound used in $C_{z,N}$. Both constants can depend on size and neither depends on time.
- **⟨1⟩QED.** Taking the trace pressure at fixed $N$ gives $\Lambda^0_{z,N}\le\lambda_N(0)$. Combining with the unit estimate and PR61.3 yields the minimum in (4), also when the puncture has only nonzero charges and its charge-zero comparison is unnecessary.

## S3. Upper bound on the response

- **⟨1⟩1.** Use the matrix convention in PR82 (3), so $A_{xy}=s_1(x)-s_1(y)$ at the seam. The two site changes sum to zero. On an interior edge the difference of the two coefficients in $f$ has magnitude $1/M$. At the seam the gradient contributes $-(M-1)/M$ times $A_{xy}$ and leaves $A_{xy}/M$. All site changes have magnitude at most two.
- **⟨1⟩QED.** The ordered edge sum is exactly the expectation of the exchange sum, without a factor of two. The norm on each bond is $D$ because the two cup norms are $\sqrt D$ and their orientations are orthogonal. PR82 (3) gives $s_N\le4D/M$. With $M=2N$, both terms of (4) are at least $s_N/(4D)$ for the specified Haagerup value of $D$.

The strict comparison in S1 and the large-$N$ rate of $s_N$ and of the auxiliary pressure difference remain outside this verdict. I did not repeat the finite-size diagnostics.
