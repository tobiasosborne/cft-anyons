# Independent review of R54

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [separated-shifts.md](../separated-shifts.md) at SHA-256 `0ff88efe3d1844deceb3c6d6fa2b8a316b70a033c87d0346ada290ed6b1c5a19`.*

**Verdict.** R54.1, R54.2 and R54.3 are accepted on this revision as stated. R54.1 is a finite identity on the path, with $A_N$ the finite moment coefficient of R40.1 step 1 computed on the parity ground. R54.2 uses R52 and the finite identity. R54.3 needs the identification of the path and ambient grounds through A80.1 and R49.1 step 1, and the hypotheses of R39 §1 and R40.1. No numbered step needs repair. Two clarifications are recommended, in §1 ⟨2⟩2 and §1 ⟨1⟩1.

## Findings by step

**§1.**

- **⟨1⟩1.** Accepted with a clarification. With an unshifted pair, R51.1 (2) at $q=1$, $z=-\gamma/2$ gives $|t(0)|^2=\prod_j\phi_1(-iy_j)^2>0$ for every eigenvalue. Normality gives invertibility and $\operatorname{Re}$ of the log derivative has eigenvalues $\partial_u\log|t|$. R51.2 (5) on $u>0$ with equality at $u=0$ orders the one-sided derivatives. Every row exchanges the base parities on the bipartite path and commutes with $B(s)$, so both parity restrictions have the same spectrum. The text should say that the dominant joint eigenvector has components in both parities, each an eigenvector of $B(s)$ with eigenvalue (3).
- **⟨1⟩2 ⟨2⟩1.** Accepted. A coefficient of degree at most two involves at most three variables, and factors on columns at distance at least two commute. For $I,J$ at pair distance at least three the shifted columns are at distance at least five, so no connected set of three consecutive columns meets both blocks. This gives the absence of direct mixed terms at every finite size.
- **⟨1⟩2 ⟨2⟩2.** Accepted with a clarification. The order in which column $i$ acts before column $i+1$ gives $v_i[X_{i+1},X_i]$. This is the order of R45.1 step 3 ⟨2⟩1, where the pair $j,j+1$ contributes $2X_{j+1}X_j$, and it reproduces $Z''(0)$ of R45.1 (2) at equal parameters. The order decides the centring, since the opposite order would give $C_{2j-1}+C_{2j}$ in place of $C_{2j}+C_{2j+1}$. The text should cite R45.1 step 3 here.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. $\partial_{s_j}=-(i/\kappa)\sum_{i\in\{2j,2j+1\}}\partial_{v_i}$. The scalar term is imaginary and drops. $(-i/\kappa)[X_{i+1},X_i]=C_i/(\kappa\sin^2\gamma)$. With R32 one has $q_j=\tfrac12(C_{2j}+C_{2j+1})$, and $1/(\kappa\sin\gamma)=\pi\lambda_0$ gives $2\pi\lambda_0q_j$. So $p_j=2\pi\lambda_0^2Nq_j$ and $\sum_je^{ipj}p_j=P_{m,N}$ of R33 §1.
- **⟨1⟩3.** Accepted. The $\sigma$-averaged sum equals $\sum_{j,k}e^{ip(k-j)}\operatorname{Re}g_{jk}=Q_{0,N}(m)$, and R40.1 (3) at $s=0$ gives $A_N+B_NX_N(m)$ off aliases and zero at aliases. Inverting $N\hat g(m)$ gives $g(d)=-A_N/N^2$ for $2\le|d|\le N-2$, since $X_N$ has Fourier support at $d=0,\pm1$.
- **⟨1⟩QED.** Accepted. The top eigenvalue in one parity is simple by R47.1 step 1, with kernel of $H_N$ spanned by $\Omega$. Second-order perturbation gives $\partial_a\partial_b\mu=\langle\Omega,\partial_a\partial_bB\,\Omega\rangle+2\operatorname{Re}\langle\partial_aB\,\Omega,(\mu_0-B_0)^+\partial_bB\,\Omega\rangle$, and $\lambda_0N(\mu_0-B_0)=H_N$. The first term is zero by step 2, which gives (2).

**§2.**

- **⟨1⟩1.** Accepted. By (3) and R52.1 (2), $\lambda_0N\Lambda(s)$ is $P_N$ plus edge derivatives of $2\mathcal Pb_1(\cdot-iy_j)$, one per pair. The constant $\lambda_0N\sin\gamma\,\kappa/(2\pi)=N/(2\pi^2)$ matches $P_N$. With at least $N/3$ unshifted pairs, $L_1(0)=0$ and $L_1\le C|\tanh(t/2)|^{2N/3}$.
- **⟨1⟩2.** Accepted. Each factor satisfies $\tanh^2((t-s)/2)\le\exp(-4e^{-|t-s|})$, and its $s$-derivatives to order two are $O(e^{-|t|})$ for $|s|\le1$. At most $N^2$ terms each lose at most two factors, and $x^ke^{-cx}\le C_ke^{-c'x}$ absorbs the count. The map of R52.1 (1) is smooth on bounded continuous lists with derivative of weighted norm at most $\cos(\pi/(m+1))$, so the implicit function theorem gives $C^2$ dependence with bounds uniform in $N$. Every term in the derivatives of the first component carries $D$ or a derivative of $D$. Near zero $N^3|\tanh(t/2)|^{2N/3}/\sinh^2t$ is integrable for $N\ge3$.
- **⟨1⟩3.** Accepted. The first-order term gives $-e^{-x}N^{-1}\sum_je^{s_j}\to-e^{-x}p_+(a,b)$ with derivatives, because $\alpha_N\to\alpha$ and $\beta_N\to\beta$. Higher summands gain at most $(2k+1)^2$ under two derivatives and stay $O(N^{-2})$. The derivative equations have the form $X=TX+Y$ with a uniform contraction, so the argument of R52.2 step 2 passes to them.
- **⟨1⟩4.** Accepted. The majorant on the tails is $Ce^{-x}\exp(-c'e^{-x})$ since $Ne^{-|t|}=e^{-x}/4$. The undifferentiated limit is $I_h(p_+^{-1}+p_-^{-1})/(4\pi^2)$, which equals R53.1 at $a=b=0$.
- **⟨1⟩QED.** Accepted. $\partial_a\partial_bp_\pm^{-1}=2\partial_ap_\pm\partial_bp_\pm=2\alpha\beta$ at zero for both signs. The sum is $I_h\alpha\beta/\pi^2=2\alpha\beta c_h/12$.

**§3.**

- **⟨1⟩1.** Accepted. (2) and (4) give $A_N\to-c_h/12$ along the full sequence. The identification of the path coefficient with the ambient R40.1 coefficient uses A80.1 and R49.1 step 1, which hold at each size. The time scaling of R41 §2 multiplies the moment by $\lambda^3$.
- **⟨1⟩QED.** Accepted. $M(1)=\int e\,d\mu_1=B-c_h/12$, and the gap makes its vanishing equivalent to $\mu_1=0$ and to $C_0(1)=\lambda_0K_1=0$. The value $A=-c_h/12$ agrees with the Virasoro moment $\tfrac c{12}(m^4-m^2)$.

## Scope

- **Accepted.** R54.1 at every size with $I,J$ at pair distance at least three and one unshifted pair. R54.2 for blocks with limiting densities $\alpha,\beta>0$ and at least $N/3$ unshifted pairs. R54.3 on any resolved input with $1<d<2$ under the hypotheses of R39 §1 and R40.1.
- **Not claimed and not accepted.** The quartic coefficient $B$, vanishing of $K_1$, and any statement about the raw lattice coefficient $B_N$.

## Checks

Diagnostics only. On closed walks of both parities I built the shifted rows from R45 (1) with columns $2j,2j+1$ shifted, for $(h,N)=(3,6),(3,8),(4,6)$ with $I=\{0\}$ and $J=\{N/2\}$. $B(0)=L$ held to $10^{-14}$. The finite difference $\lambda_0N\partial_a\partial_b\Lambda$ agreed with $-2\alpha_N\beta_NA_N$ to relative error below $10^{-6}$, with $A_N$ fitted from $Q_{0,N}(1),Q_{0,N}(2)$ and checked at $m=3$. The pairings at distance at least two equalled $-A_N/N^2$. $A_N$ was $-0.0452,-0.0436$ for $h=3$ at $N=6,8$, against $-c_h/12=-0.0417$, and $-0.0635$ for $h=4$, $N=6$, against $-0.0583$. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
