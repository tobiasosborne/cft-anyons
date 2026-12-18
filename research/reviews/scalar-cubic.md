# Independent review of R43

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [scalar-cubic.md](../scalar-cubic.md) at SHA-256 `95e92b80cdde2a42734f73aecd22cc2136209d1810cc7e0af62a3bd3af0a1d42`.*

**Verdict.** R43.1 and R43.2 are accepted on this revision as stated. They are conditional on R42 as reviewed in [its record](current-bracket.md), on R32.2, R33.1 step 2, R38.2 (2), R39.1, A82.1 and A74.3 with A2. No numbered step needs repair. One clarification is recommended. §2 should say that R42 is taken on a common further subsequence of the A70 extraction used in A82 and of the A74.3 implementing subsequence. Energy mode limits and the vacuum measures do not change under a further subsequence, so nothing is lost.

## Findings by step

- **§1 ⟨1⟩1 ⟨2⟩1.** Accepted. With $A_r^*=\sum_i\bar f_iE_{-r-i}$ and $[H,A_r]=\sum_jf_j(r+j)P_{r+j}$, the entry $[E_{-r-i},P_{r+j}]=-b_{j-i}(r+j)$. The expression is a polynomial of degree four in $r$ with leading coefficient $\sum_{i,j}\bar f_if_jL_{j-i}=\langle\xi,L(|f|^2)\xi\rangle$.
- **§1 ⟨1⟩1 ⟨2⟩2.** Accepted. R38.2 (2) gives $\|E_m\eta\|_{-1/2}\le C(1+|m|)\|(1+D)^{1/2}\eta\|$ uniformly, R42.1 (1) gives the $\mathcal H_{1/2}$ bound with exponent two, and interpolation gives $(1+|m|)^{3/2}$. Each input term is then $O(r^3)$.
- **§1 ⟨1⟩1 ⟨2⟩QED.** Accepted. The middle terms $\langle A\xi,HA\xi\rangle$ and $\langle A^*\xi,HA^*\xi\rangle$ are squared $\mathcal H_{1/2}$ seminorms because both energy outputs lie in $\mathcal H_{1/2}$. So the leading coefficient is real and nonnegative.
- **§1 ⟨1⟩2.** Accepted. This is the key uniform step. After scalars cancel, $A_{r,N}=\lambda N\sum_jf(j/N)e^{2\pi irj/N}h_j$. In $[h_i,[h_k,h_j]]$ I checked from the Temperley–Lieb supports that $h_j$ and $h_{j+2}$ commute, so $|k-j|\le1$ and $|i-j|\le2$. The sign average gives $c_0+c_1\cos\theta+c_2\cos2\theta$ with $\theta=2\pi r/N$ and $|c_d|\le C\lambda^3N^3\sum_j|f(j/N)f((j+d)/N)|\le C'N^4\|f\|_2^2$ by discrete Parseval once $N$ exceeds the frequency span. The coefficient of $X_N^2$ is $8\pi^4c_2/N^4$. The bound uses only local norms and $\|\xi_N\|\le1$, hence is independent of the input energy.
- **§1 ⟨1⟩3.** Accepted. Values at $r=0,1,2$ are bounded by R32.2 (3) on a fixed band and the nodes tend to $0,1,4$, so a subsequence of coefficients converges. Input terms converge by full norm convergence of finitely many modes on $\xi_N$ and $H_N\xi_N$. Middle terms satisfy $\|H^{1/2}A_r\xi\|^2\le\liminf\|H_N^{1/2}A_{r,N}\xi_N\|^2$ by finite ordered output lists, which is the correct direction. Dividing by $r^4$ after the size limit gives $\langle\xi,L(|f|^2)\xi\rangle\le C\|f\|_2^2$. A positive form bounded on unit vectors is a bounded positive operator.
- **§1 ⟨1⟩4.** Accepted. The sandwich $-\sqrt{g^2+\epsilon^2}\le g\le\sqrt{g^2+\epsilon^2}$ and positivity give numerical radius at most $C\|g\|_1$ for real $g$. The stated $4C\|g\|_1$ for complex $g$ is safe, and $2C\|g\|_1$ already follows.
- **§1 ⟨1⟩QED.** Accepted. $B(\eta e_j,ge_{-j})=\sum_{u,v}\widehat\eta_u\widehat g_v\,b_{u+v}(u+j)$, and the third forward difference of a cubic in $j$ is six times its leading coefficient. With $\eta g=g$ this gives $-6L(g)$. The four tests $\eta e_j$, $ge_{-j}$ are compactly supported in $I$, and $-6L(g)$ is bounded by step 4, so the bounded-extension assertion of R42.2 applies.
- **§2 ⟨1⟩1.** Accepted. For late $j$ the support of $g_j$ is separated from any arc $J$ whose closure avoids the point, so §1 gives commutation with $M_P(J)$, which survives weak operator limits. A82.1 at $p=1$ makes each cluster point scalar.
- **§2 ⟨1⟩2.** Accepted. Rotation multiplies $E_m$ and $P_m$ by $e^{-2\pi ims}$, so $b_l(m)=[P_m,E_{l-m}]$ and $L_l$ carry the character $l$. For a pair of joint eigenvectors only one $l$ contributes, $\widehat g_j(l)\to e^{-2\pi ilx_0}$, and the cluster scalar $c$ gives $\langle\eta,L_l\xi\rangle=c\,e^{2\pi ilx_0}\langle\eta,\xi\rangle$. For $l\ne0$ the vectors have different characters and the entry vanishes. For $l=0$ one gets $L_0=c$ on $\mathcal V$. Each $L_l=L(e_l)$ is bounded by §1.
- **§2 ⟨1⟩3.** Accepted. $\langle\Omega,[E_{-m},[H,E_m]]\Omega\rangle=\|H^{1/2}E_m\Omega\|^2+\|H^{1/2}E_{-m}\Omega\|^2=2M(m^2)$ with the sign-averaged $\mu_m$ of R39. It equals $-m\langle\Omega,b_0(m)\Omega\rangle$, whose $m^4$ coefficient is $L_0$. So $L_0=2B$.
- **§2 ⟨1⟩QED.** Accepted. I checked symbolically that for $b_l(m)=c_3m^3+c_2m^2+c_1m+c_0$ the left side of R42.2 (4) has zero $m^4$ coefficient and $m^3$ coefficient $2(c_2+2lc_3)$. Since $c_3=-2B\delta_{l0}$, the product $lc_3$ vanishes and the affine right side forces $c_2=0$. As a consistency check, a Virasoro pair with $E_m=L^+_m+L^-_{-m}$ gives $b_0(m)=-2mH-(c/6)(m^3-m)$, so $L_0=c/6=2B$ with $B=c/12$.

## Probes requested by the coordinator

- **Fourth order bound via positive middle terms.** Correct on arbitrary finite inputs. The upper bound uses only the finite coefficient of $X_N^2$, which is uniform in $\xi$, and lower semicontinuity of the middle terms. The lower semicontinuous loss is in the allowed direction.
- **Scalarity via A82.1.** Correct, with the common extraction remark of the verdict.

## Scope

- **Accepted.** R43.1 (1), boundedness and locality of every $L(g)$, and R43.2 (3) on the neutral vacuum component without either R33 vacuum test.
- **Conditional.** On R42, R32.2, R33.1 step 2, R38.2, R39.1, A82.1, A74.3 and A2.
- **Not claimed and not accepted.** Identification of the forms $D_l$ with a stress tensor, or of $B$ with a limit of finite quartic moments.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R32, R33, R38, R39, R40, R41, A74 and A82 with the relevant reviews. I recomputed the coefficient algebra of the QED with sympy. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
