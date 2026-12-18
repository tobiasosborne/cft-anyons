# Independent review of R56

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [cup-light-cone.md](../cup-light-cone.md) at SHA-256 `3d103d821359d6130a68f238b8fa65571cf5f888972b86b0ea69e5c756bda99e`.*

**Verdict.** R56.1 and R56.2 are accepted on this revision as stated, conditional on the named inputs. In addition they rely on the rate input A60.2 for the diagram input of A80.1. It enters through R47.2 (5), R48.1, R50.1 and R53.2, and the Inputs and the register row should name it as was done for R53. A85.2 brings in A44 (R) through A49. No numbered step needs repair. Two clarifications are recommended, in §1 ⟨1⟩3.

## Findings by step

**§1.**

- **⟨1⟩1.** Accepted. Both unitaries advance every bond by two fine steps and fix the positive ground, and the ground is cyclic for the bond algebra on the disk. So they agree on the image of $\iota_N$.
- **⟨1⟩2.** Accepted. $K_N$ is a function of $S^2$ and preserves the image of $\iota_N$. R48.2 bounds it on bounded bands. Uniqueness of the action uses A85.2 and A64.3. R53.2 gives $E\ge|k|$ on every limiting pair, and $H,K$ commute with pure point joint spectrum.
- **⟨1⟩3.** Accepted with two clarifications. I recomputed the limit. At $u=iy$, (2) of R50.1 gives $i\pi(A-\lambda_0e_\infty)\sinh s+i\pi k(\cosh s-1)$. The ground has $k=0$ and $e=0$, since $e=N(\Lambda_N-L)$ with $\Lambda_N$ the top of the spectrum, and $A$ cancels. The bulk terms $G$ cancel in the ratio, and $t(0)$ contributes the shift ratio. Multiplying by $p_N/N\to r/\pi$ and adding $S^{p_N}=e^{i\pi p_NK_N/N}$ gives $ir(k\cosh s-E\sinh s)$ with $E=\lambda_0e_\infty$. Since $p_N$ is an integer there is no branch issue. First, R50.1 (2) is stated for the limit function of R48.1, which is analytic on a neighbourhood of the closed rectangle. Its use on the edge $\operatorname{Re}u=0$ is legitimate by the identity theorem, and the text should cite R48.1 for this. Second, the text should state $E=\lambda_0e_\infty$. The signs are consistent. At $s=0$ the power is $S^{p_N}$, a right shift, matching $e^{irK}$, and the $k$ of R50.1 is the $K_N$ eigenvalue by R48.2 step 1, where $B_n(\gamma)=-2\pi ik$.
- **⟨1⟩QED.** Accepted. R51.2 (5) at zero shifts holds on the closed strip, including $\operatorname{Re}u=0$, so $\|U_n\|\le1$. The subsequence argument gives (1) on the original extraction.

**§2.**

- **⟨1⟩1 ⟨2⟩1.** Accepted.
- **⟨1⟩1 ⟨2⟩2.** Accepted. The matrix entries converge by (1) and its adjoint form, using $\|U_n\|\le1$ for arbitrary vectors $A\zeta$. With $p_N\sim rN/\pi$ and $k_N\sim d_srN/\pi$ the R55.3 exponent is $(rN/\pi)(c-\delta d_s)\to-\infty$. The left end of the support is unchanged and the right end moves by $d_sr+o(1)$ radians, so $D_s>d_s$ leaves clearance.
- **⟨1⟩2.** Accepted. I checked that reflection gives $RT(u)R=T(\gamma-u)$. In both cases of (1) the ratio of entries is $\sqrt{\psi_{b_m}\psi_{a_{m+1}}/(\psi_{a_m}\psi_{b_{m+1}})}$, which telescopes around the ring. Then $T(\gamma-iy)=T(-iy)^*$, so $\operatorname{Ad}(V_n(-y)^{*p})$ is $\operatorname{Ad}(V_n(y)^p)$ conjugated by $R$. Its limit is the adjoint of $e^{ir\cosh(s)K+ir\sinh(s)H}$, which gives (4).
- **⟨1⟩3.** Accepted. With $s=-\operatorname{sign}(t)\sigma$ and $r=|t|/\sinh\sigma$ one has $-r\sinh s=t$. The two arcs are $(a-(D_s-\cosh\sigma)r,\,b+r\cosh\sigma)$ and $(a-r\cosh\sigma,\,b+(D_s-\cosh\sigma)r)$. With $D_s>2\cosh\sigma$ they are in the order required by A86.2, and their intersection is $I_{|t|\coth\sigma}$. A86 is written in turns and R56 in radians, which only rescales.
- **⟨1⟩4.** Accepted. This is the mechanism of the result. Each side of the cone comes from the exact edge of one of the two estimates, so the possibly large constant $D_s$ never enters the final cone. No uniformity as $\sigma\to\infty$ is needed.
- **⟨1⟩QED.** Accepted.

## Scope

- **Accepted, conditional on A80.1, A48 §§2–3 with the crossing input, A60.2 and A85.2.** R56.1, including $H\ge|K|$ and the limit (1). R56.2 (2) on the neutral unit net of $H_1$, with unit speed in the time units of R49. Here $\lambda_0=1/(\pi\kappa\sin\gamma)$ agrees with $\gamma/(\pi^2\sin\gamma)$ in R48.
- **Not claimed and not accepted.** Causal support on charged spaces, Haag duality, and identification of a conformal or Möbius group.

## Checks

The finite one-sided estimate and the reflection identity were checked numerically in the [R55 review](causal-row.md#checks). This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
