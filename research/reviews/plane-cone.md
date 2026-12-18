# Independent review of R58

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [plane-cone.md](../plane-cone.md) at SHA-256 `2c904b97336e92f4b2a53995d110a6359e48aae5d3bf5852f49af41dfde9f07d`.*

**Verdict.** R58.1 and R58.2 are accepted on this revision as stated. R58.1 is a finite statement on the closed path with both base colours. It uses R45.1, R46.1 (2), R46.2 (6), R47.1 step 1 through R51.2, and only the argument patterns of R48.1 steps 2–6. It needs no crossing input and no rate input. The derivative of R47.2 (5) is replaced by the exact formula R45.1 (2), and the Poisson majorant of R47.2 by $-w\ge0$. R58.2 also uses R55.3, accepted at SHA-256 `d492c8ab821ebaace448e377d70f8fc59c71499d20a23314941731bc31a2b4f0`, which matches the current file, and R57.1. It therefore inherits the conditions of the R57 review. No numbered step needs repair. Two clarifications are recommended.

## Findings by step

**§1.**

- **⟨1⟩1 ⟨2⟩1.** Accepted. R51.2 (5) at zero shifts gives $|t|\le|t_*|$ on the closed strip and $t_*\ne0$, so $w\le0$. By R45.1, $t(u+\gamma)=\overline{t(-\bar u)}$. Then R46.2 (6) for $t$ and $t_*$ gives $w(u)+w(-\bar u)=O(\rho^{2M})$, and $\varphi_1$ cancels. The bound is an operator bound, so it is uniform over all eigenvalues whatever their ring energy. At the right edge, $|t(\gamma+x+iy)|=|t(-x+iy)|$ reduces to the left edge. From $Z'(0)=(L-n\cos\gamma)/\sin\gamma$, $N\partial_xw(0)=-N(\Lambda_M-\ell)/\sin\gamma=-E_N/(\lambda_0\sin\gamma)$.
- **⟨1⟩1 ⟨2⟩2.** Accepted. On the inward semicircle the odd part is at most the even part in absolute value. Its $x$-derivative at zero equals that of $w$. Then $-w$ is nonnegative and superharmonic since $\log|t_*|$ is harmonic. The chain of disks and the zero count follow R48.1 step 3 with $p_n=0$, using $\Delta w=2\pi\sum\delta_{\rm zeros}$.
- **⟨1⟩1 ⟨2⟩QED.** Accepted. $N\rho^{2M}\le N\rho^{2N}\to0$, with $\rho$ depending on the rectangle.
- **⟨1⟩2.** Accepted. With $U\le0$, R48.1 step 6 gives $|u_m(y)|\le-mu_1(y)\le Ce^{\kappa|y|}$, so $u_m=0$ for $m\ge2$. The real part of $a\sin\kappa u+ib(\cos\kappa u-1)$ is $\sin\kappa x(a\cosh\kappa y+b\sinh\kappa y)$. Also $a\kappa=-E/(\lambda_0\sin\gamma)$ with $\lambda_0\kappa\sin\gamma=1/\pi$. R45.1 gives $T(0)=\sin^n\gamma\,S$ and $T(\gamma)=\sin^n\gamma\,S^{-1}$, so $e^{B_N(\gamma)/N}=s^{-2}=e^{-2\pi ik_N/M}$. The aliases $j=\pm1$ in $-k_N/R+Nj$ fall outside a bounded set because $-k_N/R\in[-N/2,N/2)$. Hence $b=\pi p$ and $|p|\le E$.
- **⟨1⟩QED.** Accepted. The eigenvalue of $U^{l_N}$ is $e^{l_NB_N(v)/N}s^{l_N}$ exactly, for any branch. Here $s^{l_N}=e^{i\pi l_Nk_N/M}$ because $l_N$ is even. The term $-i\pi p$ in $B(v)$ cancels against $e^{irp}$, so the row sign is consistent. $T(u)$ is a commuting normal family, so dominance gives $\|U\|\le1$. The two parity components of the positive ground are exchanged by $T$, so even powers fix each one.

**§2.**

- **⟨1⟩1.** Accepted. On $E_{m,M}\Omega_M$ the principal value of $K_M$ has modulus $|m|$, including $m=M/2$. Each spectral piece is a joint eigenvector of $H$ and $K_M$, so the first bound of (1) excludes weight with $|p|-e\ge\varepsilon$ on each fixed band.
- **⟨1⟩2 ⟨2⟩1.** Accepted. With $\operatorname{sgn}s=-\operatorname{sgn}t$ one has $-r\sinh s=t$ and $a=|t|\coth|s|>|t|$. The choice of $|s|$ must make $a-|t|$ smaller than the gap, which "sufficiently large" covers. Then $\widehat{f_0}(p)=e^{iap}\widehat f(p)$ is cancelled by $e^{-iam/R}$. The phases of the other aliases differ, but those terms are $O(N^{-j})$ against the weight $C|p|^3$ on $|p|\le N/2$. The translation $e^{iaK_M/R}$ moves to increasing $j$, in the same direction as the extension of R55. Both time signs give $a>0$.
- **⟨1⟩2 ⟨2⟩2.** Accepted. $\varphi_1(iy)=d_v^2$, so R46.1 (2) gives $|t_*(v)|^2/d_v^{2n}=1+O(r^n)$, and its power $-l_N$ tends to one. With $k=\lceil DN\rceil$ the error is $O(N^2e^{-N})$. The interval $[i,j+k)$ has length $O(N)$, far less than $M$, so it neither wraps nor meets the support of $g$.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. $U^{*l_N}\Omega_M=\Omega_M$ and $H\Omega_M=0$, so both pairings reduce to the vectors in ⟨2⟩1.
- **⟨1⟩QED.** Accepted. Using (3) with $b(e)=e^{\mp ite}$ and evenness, the limit of (2) is $-2i\int\overline{\widehat f}\widehat gF(t,p)\,dp$. Since $|F(t,p)|\le C|p|^3$, dominated convergence applies as $g$ tends to a delta. Real and imaginary parts give complex tests on $(|t|,\infty)$.

## Clarifications

1. **§1 Inputs.** Cite R47.1 step 1 for "shift one and energy zero". It is a finite Perron–Frobenius argument with no six-vertex input, and R51.2 identifies $f_1$ with it.
2. **§1 ⟨1⟩1.** Say that R48 is used only for its argument, with R47.2 (5) and the majorant $p_n$ replaced as in the verdict. Then a reader can see that no rate input enters.

## Scope

- **Accepted.** R58.1 on every sequence with $N,R\to\infty$, fixed $K$, $s\ne0$ and even $l_N$ with $\pi l_N/N\to r$. R58.2 for every limit of R57.1, under the conditions of the R57 review.
- **Not claimed.** A local net on the line, or unitary boosts.

## Checks

No numerics were run. The signs $T(0)=\sin^n\gamma\,S$, $K_M=-m$ on $E_{m,M}\Omega_M$ and the right extension in R55.2 were checked to be mutually consistent. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
