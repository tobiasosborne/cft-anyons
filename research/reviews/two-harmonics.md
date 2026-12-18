# Independent review of R44

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [two-harmonics.md](../two-harmonics.md) at SHA-256 `7fc2e069d34fd71b0645c27e9bcc5843373381453f02738d495ebcf339f2362b`.*

**Verdict.** R44.1 and R44.2 are accepted on this revision as stated. They are conditional on R42 and R43 as reviewed in [their](current-bracket.md) [records](scalar-cubic.md), on R39.1 step 1, R39.3, R41.1 step 1, R41.1 (2), R41.2 and R33.1 step 1. No numbered step needs repair. The third-harmonic condition $3K_3\le8K_2$ of R41.2 is indeed redundant on any extraction where R42 and R43 hold.

## Findings by step

- **§1 ⟨1⟩1 ⟨2⟩1.** Accepted. As forms, $[E_{-1},E_1]\Omega=2P_0\Omega$ and both sides of $[E_{-1},E_1]$ on $\Omega$ vanish by (1). $[H,E_s]\Omega=sP_s\Omega$ gives $P_s\Omega=0$. $HE_{2s}\Omega=2u_s$ gives $P_{2s}\Omega=su_s$ for $s=\pm1$.
- **§1 ⟨1⟩1 ⟨2⟩2.** Accepted. $b_{2s}(s)=[P_s,E_s]$ pairs to zero on $\Omega$. $b_{2s}(2s)=[P_{2s},E_0]=-[H,P_{2s}]$ and on $\Omega$ this is $-H(su_s)=-2su_s$, using that (1) includes $u_s\in\operatorname{dom}H$.
- **§1 ⟨1⟩1 ⟨2⟩QED.** Accepted. By R43.2 (3) with $l=2s\ne0$, $b_{2s}$ is affine, so $b_{2s}(0)=2b_{2s}(s)-b_{2s}(2s)=2su_s$. Also $b_{2s}(0)=[P_0,E_{2s}]$, which on $\Omega$ is $P_0u_s$ since $P_0\Omega=0$. Here $u_s$ lies in the finite-dimensional eigenspace at energy two, so it belongs to $\mathcal V$ and $P_0u_s$ is defined.
- **§1 ⟨1⟩2.** Accepted. From R42.1 (2), $[E_s,E_{2s}]=sP_{3s}$ and $[E_{-s},E_{2s}]=3sP_s$, giving $E_su_s=sP_{3s}\Omega$ and $E_{-s}u_s=0$. The form $[E_{-s},E_s]$ on $(u_s,u_s)$ is $\|E_su_s\|^2-\|E_{-s}u_s\|^2=2s\langle u_s,P_0u_s\rangle=4\|u_s\|^2$.
- **§1 ⟨1⟩3.** Accepted. Hypothesis (1) gives R41's hypothesis $\mu_1=0$, $\operatorname{supp}\mu_2\subseteq\{2\}$, so $M(x)=Bx(x-1)$ with $B>0$ and $M(9)/M(4)=6$, checked with sympy. $M(4)=2\mu_2([0,\infty))$. Entrywise $b\langle e_b,E_{3s}\Omega\rangle=3s\langle e_b,P_{3s}\Omega\rangle$, and step 2 makes this square summable, so $E_{3s}\Omega\in\operatorname{dom}H$ and $\|HE_{3s}\Omega\|^2=36\|u_s\|^2$. Averaging the signs gives $\int e^2d\mu_3=36\,\mu_2([0,\infty))$ and mean three.
- **§1 ⟨1⟩4.** Accepted. I checked $t^2e^3/(e^2+t^2)=t^2\big(e-t^2e/(e^2+t^2)\big)$, so the displayed identity holds, and R41.1 (2) at $x=9$ gives the bound. The integrand increases to $e^2$, so monotone convergence gives $\int e^2d\nu\le9$.
- **§1 ⟨1⟩QED.** Accepted. Mean three and second moment at most nine force $\nu=\delta_3$. The gap of R39.1 step 1 removes mass at zero, so $\mu_3$ is supported at three. R39.3 at indices one, two and three, the sign argument and R33.1 step 1 give the wave test. The first-harmonic test of R33 (3) is equivalent to $E_{\pm1}\Omega=0$ by full norm convergence in R32.2.
- **§2 ⟨1⟩1.** Accepted. Under $K_1=0$, R41.2 step 2 gives the reverse inequality, so (2) forces equality and a single energy $e_0$ with $e_0^2=M(4)/K_2=-12a/K_2$. Then $\lambda=2/e_0=\sqrt{K_2/(-3a)}$. Single support of the sign-averaged $\mu_2$ gives the eigenvector condition for each sign.
- **§2 ⟨1⟩QED.** Accepted. R42 and R43 hold for every fixed $\lambda>0$, so §1 applies at the scaled units. The converse and (3) are R41.2 and its equalities, including $3K_3=8K_2$.

## Probes requested by the coordinator

- **Affine bracket interpolation.** Correct. It uses only R43.2 at $l=\pm2$, where the cubic vanishes, and evaluations on $\Omega$ that are forms on finite inputs.
- **Domains.** Correct. $u_s\in\mathcal V$ by finite multiplicity, $E_{\pm s}u_s$ are Hilbert vectors by R42.1 (1), and $E_{3s}\Omega\in\operatorname{dom}H$ is proved and not assumed.
- **Moment saturation.** Correct. The mean is computed exactly from the bracket and the second moment is bounded by the reflected inequality of R41.1 (2). Zero variance follows.

## Scope

- **Accepted.** R44.1 that (1) implies both R33 tests on the extraction. R44.2 that a passing time unit exists exactly under (2), with both R41.2 conditions saturated and the constants (3).
- **Conditional.** On R42, R43, R39.1 step 1, R39.3, R41.1–2 and R33.1 step 1, hence on the common extraction of these studies with A82 and A74.3 as noted in the R43 review.
- **Not claimed and not accepted.** Either condition in (2) for the uniform cups.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R33, R39, R40 and R41 with their reviews, and R42 and R43 as reviewed above. I recomputed each identity and the moment calculation. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
