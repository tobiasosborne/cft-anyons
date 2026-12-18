# Independent review of R40

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [current-moments.md](../current-moments.md) at SHA-256 `50a6fa5a25452c06ea72cd24b10ec9b3a72fd454ab13573c83c09944f21735c0`.*

**Verdict.** R40.1 and R40.2 are accepted on this revision as stated. They are conditional on R39 §§1–2 as reviewed in [its record](three-harmonics.md), on R32, R33.1 step 5, R14, A48.2–3 and L83.2 step 2 with its QED. No numbered step needs repair. The mechanism is sound. The escaped part of the current moment is supported at zero spatial frequency, and exact conservation at zero momentum forces its constant coefficient to vanish. This recovers $A$ without loss and leaves $B_N$ free to exceed $B$, consistent with R21. One wording change is recommended. In §1 step 1 the support claim follows because $h_j$ commuting with both $h_l$ and $h_k$ commutes with their commutator. The citation of Jacobi is correct but less direct.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. With $H_N\Omega_N=0$ and $E_{-m,N}=E_{m,N}^*$, $\langle[E_{-m},[H,E_m]]\rangle=2M_N(m)$. The triple sum is translation invariant and supported on offsets $|k-j|\le2$, so it is an even trigonometric polynomial of degree two vanishing at $p=0$, hence $A_NX_N+B_NX_N^2$. Boundedness follows by inverting at $X_N(1)\to1$, $X_N(2)\to4$. The continuity identity uses $|N(e^{ip}-1)/(2\pi)|^2=X_N$. At aliases $E_{m,N}\Omega_N$ is a multiple of $\Omega_N$ and $P_{m,N}\Omega_N=P_{0,N}\Omega_N$ is too, by conservation and simplicity. Omitting the ground atom therefore makes $Q_{s,N}=0$ there.
- **§1 ⟨1⟩2.** Accepted. For $m\ne0$ the limit of $(M_N-s^2C_{s,N})/X_N$ is $Q_s(x)+(A_*-A)+(B_*-B)x$. The bound $Q_{s,N}\le Q_{0,N}=A_N+B_NX_N$ is uniform in $s$. $xQ_s(x)=\int e^3/(e^2+s^2)\,d\mu_m$ tends to zero by dominated convergence.
- **§1 ⟨1⟩3.** Accepted. In ⟨2⟩1, $\int_0^\infty e^{-st}\sin(te)\,dt=e/(e^2+s^2)$ and $|\int_\epsilon^\infty e^{-st}\sin(te)\,dt|\le e^{-s\epsilon}(e^2+s^2)^{-1/2}\le e^{-s\epsilon}/e$. Short times vanish by the explicit collar rate, since the current smearing has no scalar and norm $O(N^2)$. Off-diagonal congruent pairs need one index of size at least $N/2$ and vanish by rapid decay and $Q_{s,N}\le C(1+m^2)$. In ⟨2⟩QED the order is size limit, then $s\to\infty$, then the approximate identity. Each step is justified by the uniform bound $C(1+m^2)$.
- **§1 ⟨1⟩QED.** Accepted. The polynomial sequence $(A_*-A)+(B_*-B)m^2$ is a point-supported distribution. It differs from $D_m$ only at $m=0$, which is a constant function. A constant supported at a point is zero, so $A_*=A$. Lower semicontinuity of the first moment gives $B_*\ge B$. Every subsequential limit is the same for $A_N$, so $A_N\to A$ along the whole extraction.
- **§2 ⟨1⟩1.** Accepted. The three-cell current coupon is reflection fixed by R32.1 step 4 ⟨2⟩1. Positive spectral pairs on $3\le r\le N-3$ give poles with nonnegative weight, and the five short offsets give a polynomial of degree two in $X$. I checked that the fifth difference of $(X+s^2)^2/(X+\alpha)$ is $-(s^2-\alpha)^2/\prod_{j=0}^5(X_j+\alpha)$ and that the indicator contributes $-s^4w_*/\prod_{i=1}^5X_i$. The third difference of $1/(X+\alpha)$ and of the indicator are nonpositive. The multiplier $(2\pi\lambda^2N)^2/(2\lambda)$ follows from $P_{m,N}=2\pi\lambda^2Nq(p)$ and the R39 calculation. The extra term $(B_*-B)x$ and its product with $(x+s^2)^2$ have degree at most three and drop out of both differences.
- **§2 ⟨1⟩2.** Accepted. $Q_0=A+Bx-A\mathbf 1_{\{0\}}$ on squares, so the third difference at $0,x_1,x_2,x_3$ is $A/(x_1x_2x_3)$. Hence $A\le0$, and $M(1)\ge0$ gives $A\ge-B$.
- **§2 ⟨1⟩3.** Accepted. $G_s=O_s(1+x^3)$, so after multiplying the six-node difference by an appended $y$ the appended term is $O(y^{-1})$ and the rest tends to minus the fourth difference.
- **§2 ⟨1⟩QED.** Accepted. With $Q_s(y)\le A+By$ the appended term has upper limit at most $B$, which gives (4).

## Probes requested by the coordinator

- **Locality of the escaped current.** The locality used is that of the limiting Laplace-transformed commutator. The tail beyond time $\epsilon$ is controlled by $e^{-s\epsilon}Q_{0,N}$, uniformly in $N$, so the escaped mass cannot spread in space. Zero momentum is where conservation enters, and the omitted ground atom is what makes $D_0=0$ exact.
- **Zero momentum and aliases.** Both are handled exactly at finite size, as recorded under §1 step 1.

## Scope

- **Accepted.** The quadratic form of the finite first moments in $X_N$, convergence of the linear coefficient to $A$, the lower bound on the quadratic coefficient, the limit (2) of the current moments, and the inequalities (4).
- **Conditional.** On R39 §§1–2, R32, R33.1 step 5, R14, A48.2–3 and L83.2.
- **Not claimed and not accepted.** Convergence of $B_N$, absence of a quartic loss, or any wave property.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R14, R21 §1, R32–R34 with their reviews and R39. I recomputed the double commutator identity, the continuity relation, the Laplace bounds, the distribution argument, the signs of the fifth and third differences and both limiting arguments in §2. Small numerical evaluations of the divided differences agreed. They are diagnostics only. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
