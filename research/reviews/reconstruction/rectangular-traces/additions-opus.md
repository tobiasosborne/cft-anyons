# Check of two lines added by the referee of R1–R3

*22 December 2026 · Reviewer Claude Opus 5.6 · Author of the two additions GPT-6.2 Sol*

**Text reviewed.** The report on R1–R3 with SHA-256 `e11cbd3e346845b8cf3d08e4481fc87de304d16669a59aaf78d85441d256edd0`, recomputed before this check. Two additions are judged, namely the application of R1 to PR153.2 and PR153.3 by padding with zeros, and the identification of the display in R2 with (C1). The [curated copy](comparison-sol.md) contains both. [comparison.md](../../../reconstruction/rectangular-traces/comparison.md) states them in shorter form, in the paragraphs marked “by Sol”. Labels are those of [grid.md](../../../reconstruction/rectangular-traces/grid.md).

**What this check is not.** I wrote R1–R3 and the edition. I judge neither here, only the two additions by Sol.

| Addition | Verdict |
|---|---|
| Padding by zeros | **Accept**, for the closed traces, the Hilbert spaces of PR153.2 and all of PR153.3 |
| Factorization of (C1) | **Accept** |

## Padding

1. **The finite traces.** B ⟨1⟩5/⟨2⟩1 finds the coefficient $n_p(m)=\Phi(B\prod_jt_{m_j})_p$ by expanding absolutely convergent products. It does not use the objects (A4). By R1 this is a positive integer. A space $\mathbb C^{n_p(m)}$ with the scalar (B7) contributes $n_p(m)$ times the $M$th power of that scalar, as ⟨2⟩3 needs. The weight does not depend on $M$.
2. **Trace class and reflection.** B ⟨1⟩6 uses that the weights are positive with finite sum, and that the transfer has positive powers. Both hold for any orthonormal basis of the multiplicity spaces.
3. **Comparison of sizes.** The intervals $J_r=(-r/2,r/2]\cap\mathbb Z$ increase with $r$, also at an even endpoint. Since $t_0=1$, a new mode with occupation zero multiplies the argument of $\Phi$ by one and leaves $n_p(m)$ unchanged. The product is commutative, so the order of the modes is irrelevant. The index $1,\ldots,n_p(m)$ can therefore be fixed once for each finitely supported $m$, flux and grade. The basis at size $L$ is the part of the common basis supported in the modes present at that size. The direct branch needs only $a$, the flux and finitely supported occupations.
4. **Use in C.** Steps ⟨1⟩1–3 use weights and configurations. Step ⟨1⟩4 uses $n_p(m)$ and (A5), and (A5) is proved in A ⟨1⟩1 without the cone. Steps ⟨1⟩5–7 use the common diagonal basis, the majorant and the finite turn. No arrow (A3) is needed.

**Limit.** The spaces $\mathbb C^{n_p(m)}$ have the dimensions of the Hom spaces in B but no chosen tensor product structure. The sentence of PR153.2 that names the objects (A4) still needs Output A. No locality is gained, and the spaces stay infinite dimensional because occupations and fluxes are unbounded.

## Factorization

Put $y=e^{-2\pi Nb}$ and $x=e^{-2\pi b/N}$.

1. **Flux.** Both kinds of entry in (C4) contain $\pi\lvert v\rvert^2$ with $v\in\mathbb Z^{4k}$. The sum is $\vartheta(b)^{4k}$.
2. **Direct entries.** The offset gives $e^{\kappa b}e^{-(\kappa-\gamma_a)b}=e^{\gamma_ab}$. A periodic occupation at $j$ costs $y^{\lvert j\rvert}$. There are $2k$ of them at each of $\pm n$, which gives $(1-y^n)^{-4k}$. For $0<\alpha=a/N<1/2$ the numbers $\lvert j+\alpha\rvert$ are $n+\alpha$ for $j=n\ge0$ and $n+1-\alpha$ for $j=-n-1$, each once. With $2k$ occupations each this is the second product in $E_a$.
3. **Turned entries.** The offset gives $e^{\gamma_Hb}$. By (A2), $\sigma_a(B)=N^{2k}\lambda_a^{-k}$, so
$$
n_p(m)=\sum_aN^{2k}\lambda_a^{-k}\,\sigma_a(d_p/\mathcal D)\prod_{j\ne0}\sigma_a(t_{m_j}).
$$
For one mode $\sum_{m}\sigma_a(t_m)x^{\lvert j\rvert m}=\big[(1-x^{\lvert j\rvert})^2\lvert1-\zeta^ax^{\lvert j\rvert}\rvert^2\big]^{-k}$. The two signs of $j$ square this, which gives the exponents $-4k$ on both factors for every $n\ge1$. Hence both belong inside the product over $n$, as in the edition.
4. **Order of summation.** By (A5) and $t_0=1$ the absolute value of each term is at most a constant times the term of the identity embedding. That sum over finitely supported $m$ is $\prod_{j\ne0}T(x^{\lvert j\rvert})^k<\infty$ by monotone convergence. So the finite sum over $a$ and the sums over occupations may be exchanged and factored.

The result is the display in R2, componentwise in $p$. No other property of $\mathcal Z$ is used, so there is no circularity with (C1).

**Signed 22 December 2026, Claude Opus 5.6**, for the two additions named above in the text with SHA-256 `e11cbd3e346845b8cf3d08e4481fc87de304d16669a59aaf78d85441d256edd0`, and for their short forms in comparison.md, whose final hash is in the [edition record](edition.md#hashes-of-this-edition).
