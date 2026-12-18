# Independent review of R50

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [tilted-torus.md](../tilted-torus.md) at SHA-256 `0ea226d020ed73483e879f49eda710312c8d2944f59f16d59524d4776362e2ab`.*

**Verdict.** R50.1 and R50.2 are accepted on this revision as stated. Both are conditional on the rate input A60.2 for the diagram input at $d=2\cos\gamma$, which enters through R47.2 (5), R48.1 and the bound on $A_N$. R50.2 also uses A45.1 with the crossing input (R) on the closed path ring. No numbered step needs repair. One clarification is recommended for the inputs of §2.

## Findings by step

**§1.**

- **⟨1⟩1.** Accepted. $v=p_n-w$ is $n$ times the nonnegative superharmonic function of R47.2 step 1. The mean inequality at $u$ bounds the average of $v$ on a disk about $u$ by $v(u)$. Each link of the chain picks a point with value at most twice the preceding average and enlarges the radius by three, so the bound $Cv(u)$ propagates with constants fixed by the compact and the clearance. On the last disk $w$ is harmonic for every eigenvalue by R46.2 (6), which is a norm statement. Then $w(u_0)$ equals the average of $p_n-v$, giving $|w(u_0)|\le C/N+Cv(u)$. The case $t(u)=0$ is trivial.
- **⟨1⟩2.** Accepted. The odd part $W$ under $u\mapsto-\bar u$ satisfies $W\le C/N$ on the right semicircle by R48.1 step 1 and the exponentially small even part. With kernel difference $k$ comparable to $\cos\theta$, $\int kW^-=\int kW^+-W(u_0)$, so $\int|W|\cos\theta\le C(v(u)+1/N)$. The centre derivative uses the same weight and the even part has zero derivative in $x$.
- **⟨1⟩3.** Accepted. With $f=2\cos\gamma+2\sin\gamma\,G'(0)$ from R47.2 (4) and $t'(0)/t(0)=(\ell-n\cos\gamma)/\sin\gamma$ from R45.1, I recover $\partial_xw(0)=(A_N/\lambda_0-e)/(N\sin\gamma)$. A60.2 bounds $A_N$. This gives $e\le C_1+C_2Nv(u)$, hence $w(u)\le(C-ce)/N$ with $c=1/C_2$. The constants do not depend on the eigenvector.
- **⟨1⟩4.** Accepted. With $\lambda_0=1/(\pi\kappa\sin\gamma)$ the derivative of the real part of (2) at zero is $(A/\lambda_0-e_\infty)/\sin\gamma$, as required. $B(\gamma)=-2ib=-2\pi ik$ gives the cosine coefficient. R48.1 needs bounded energies, which the hypothesis supplies.
- **⟨1⟩QED.** Accepted. At $u=\gamma/2+iy$, $\sin(\kappa u)=\cosh(\kappa y)$ and $\cos(\kappa u)=-i\sinh(\kappa y)$, giving the stated real part. The constant in R48.1 step 5 is independent of the level. Dividing by $e^{\kappa|y|}$ and letting $y\to\pm\infty$ gives $\pi(A-\lambda_0e_\infty\pm k)\le 2C$, hence the bound on $|k|$.

**§2.**

- **Inputs.** Clarification. $Z_{\mathscr L,A}$ is real analytic but not holomorphic in $\tau$. Equation (4) is asserted on the arc $\tau=re^{i\kappa u}$ only, with $r$ fixed by the ratio of the extraction. The scope says this in substance. The inputs could state it.
- **⟨1⟩1.** Accepted. A45.1 applies to each base colour of the path ring, and the one-step shift exchanges the two with the same energies. Momenta at bounded limiting energy are bounded by R48.2. Fatou gives the limiting heat bound and absolute convergence at inverse temperature $2\pi\lambda_0\operatorname{Im}\tau$.
- **⟨1⟩2.** Accepted. With $t(0)=e^{nG(0)}s$ and $s^2=e^{2\pi ik/N}$, the normalised power is $s^{2M}\exp((2M/N)B_n(u))$. The phase $e^{2\pi ikM/N}$ cancels the $-1$ term and leaves $2\pi i k(M/N)\cos(\kappa u)$, which converges since $M/N\to r$.
- **⟨1⟩3.** Accepted. (1) at fixed real $u$ gives $C_re^{-c_re}$ uniformly because $M/N$ stays between positive constants. The tail is controlled by the heat bound at $c_r/2$. Indices with limiting energy below a cutoff that avoids the limits are eventually a fixed finite set, by monotonicity of the ordered list and the finite count in A45.1.
- **⟨1⟩4.** Accepted. I checked the gauge. After dividing by the fourth roots each face weight is the coefficient times $(\psi\psi)^{1/4}/\psi^{1/2}$, with the two off-diagonal corners in the numerator and the equal diagonal corner in the denominator. This form is invariant under a quarter turn. In coordinates $(x,y)\mapsto(y,-x)$ the diagonal carrying $\sin(\gamma-u)$ becomes the one carrying $\sin u'$ with $u'=\gamma-u$. The gauge factors cancel on the torus because each vertex is a corner of four faces with exponents summing to zero. No transpose or reflection is needed.
- **⟨1⟩QED.** Accepted. $G(\gamma-u)=G(u)$ by symmetry of the boundary data and reality on the real interval. $(N/M)e^{i(\pi-\kappa u)}=-1/\tau$. Periodicity uses integral $k$.

## Scope

- **Accepted, conditional on A60.2 and, for §2, on A45.1 with (R).** R50.1 (1) on every compact subset of the open strip and every common eigenvector. Formula (2) and the momentum bound. R50.2 (4) on the arc for every joint extraction at a given positive ratio.
- **Not claimed and not accepted.** Identification of $\mathscr L$ with $\mathscr L'$, holomorphy or modular invariance of any single function, conformality or local correlations.

## Checks

Diagnostics only. For $h=3,4,5$ and $(N,M)\in\{(1,2),(2,3),(2,1),(3,2)\}$ I compared $\operatorname{Tr}T_{2N}(u)^{2M}$ with $\operatorname{Tr}T_{2M}(\gamma-u)^{2N}$ at a real and a complex $u$ on all closed walks of both base colours. The relative difference was below $10^{-15}$. I read R45–R48 and A45.1 for the inputs. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
