# Independent review of R59

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [plane-masses.md](../plane-masses.md) at SHA-256 `2cbd55a24af72873994eac51d0d926dd097b899466cd4a942120abd866ebaec7`.*

**Verdict.** R59.1, R59.2 and R59.3 are accepted on this revision as stated. R59.1 and R59.2 are theorems about any positive measure with the bounds R57.1 (2) and the two supports of R58.2. They need no lattice input. R59.3 adds R57.2 and inherits the conditions of the reviews of R57 and R58. No numbered step needs repair. One reference should be added.

## Findings by step

**§1.**

- **⟨1⟩1 ⟨2⟩1.** Accepted. This is the Paley–Wiener–Schwartz theorem for a distribution supported on $[-|t|,|t|]$. $F(t,\cdot)$ is tempered because $|F(t,p)|\le\nu_p([0,\infty))\le C|p|^3$.
- **⟨1⟩1 ⟨2⟩2 and ⟨2⟩QED.** Accepted. From $|\sin te|\le|t|e$ the bound holds a.e., and it extends to all real $p$ by continuity. That kills the Taylor coefficients of order at most three. Joint continuity holds because the cut-off exponential has a transform $\widehat\chi(q-p)$ that is rapidly decreasing uniformly for $p$ in compact complex sets. Cauchy's formula handles the quotient.
- **⟨1⟩2.** Accepted. For $\operatorname{Im}p\ge0$, $|1-i\delta p|\ge\delta|p|$ and $|1-i\delta p|\ge1$. On large semicircles the modulus is at most $C(1+|p|)^je^{-\eta\operatorname{Im}p}(\delta|p|)^{-j-2}\to0$, and on the real axis it is at most $C|t|$.
- **⟨1⟩QED.** Accepted. $|e^{izt}D|\le C t e^{-t(\operatorname{Im}z-|\operatorname{Im}p|)}$ gives the bound and local domination, so separate holomorphy and joint continuity give holomorphy. Rational $t$ and continuity in $t$ give one null set. Also $\int_0^\infty e^{izt}\sin(te)\,dt=e/(e^2-z^2)$.

**§2.**

- **⟨1⟩1.** Accepted. The excess is $\epsilon+re^{-|x|}\sin y$, positive on a neighbourhood of the closed strip of width of order $\epsilon/r$ in $y$. On the edges $\operatorname{Re}(e^2-z^2)\ge r^2\cosh^2x-r^2\sinh^2x+\epsilon^2$ because $e\ge|p|$. The imaginary part is $\mp2\epsilon r\sinh x$. Since $\cosh$ is a local diffeomorphism off $x=0$, the a.e. set is dense.
- **⟨1⟩2 ⟨2⟩1.** Accepted. The function $b$ is harmonic, and $\cos((y-\pi/2)/2)\ge1/\sqrt2$ on $[0,\pi]$. The bound $C/\epsilon^2$ makes the vertical sides harmless for large $L$ at fixed $\epsilon,\delta$.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. The order of choices is sound. First $\delta$ fixes $L$ through the uniform bound of ⟨2⟩1. Then $\epsilon$ is small for that $L$. Then $\epsilon\to0$ at a fixed interior point, where $G$ is continuous, and finally $\delta\to0$. This is the two-dimensional Jost-point argument. Locality gives analyticity in the forward tube, and the spectral support gives reality at real spacelike points.
- **⟨1⟩3.** Accepted. At $w=i\theta$, $p=r\cos\theta$ and $z=i\sqrt{r^2-p^2}$, so the integrand is $1/(v+r^2)$.
- **⟨1⟩QED.** Accepted. Derivatives in $r^2$ at $r_0$ give all moments of order at least one of $(v+r_0^2)^{-1}$ on $(0,r_0^{-2}]$. Stone–Weierstrass with polynomials without constant term, and finiteness of $\rho_p$, give equality.

**§3.**

- **⟨1⟩1.** Accepted. With $q=ap$ the factors $a^4$, $a^{-1}$, $a^{-4}$ and $a$ cancel, leaving $\sqrt{q^2+a^2v}$.
- **⟨1⟩QED.** Accepted. Since $\sqrt{q^2+a^2v}\ge|q|$, the integrand is dominated by $|q|^3\sup|b|$ on the bounded momentum support, and $\rho$ is finite. R57.2 makes both limits attainable with $N',M/N'\to\infty$. The case $\rho(\{0\})=0$ gives the zero measure, which the statement allows.

## Reference to add

Cite the Paley–Wiener–Schwartz theorem in §1 ⟨1⟩1 ⟨2⟩1, for example L. Hörmander, *The Analysis of Linear Partial Differential Operators I*, Theorem 7.3.1.

## Scope

- **Accepted.** R59.1 and R59.2 for any positive measure satisfying R57.1 (2) and R58.2. R59.3 for limits of R57.1 under the conditions of the reviews of R57 and R58.
- **Not claimed.** Any identification of $\rho$, the value of $\rho(\{0\})$, unitary boosts on the Hilbert space, or massless behaviour at the original scale. In particular R59 does not show that the limit at fixed scale is $c_h|p|^3\delta_{|p|}$ up to normalisation.

## Checks

No numerics were run. The sine transform and the hyperbola parametrisation were checked by hand. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
