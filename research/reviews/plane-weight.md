# Independent review of R62

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [plane-weight.md](../plane-weight.md) at SHA-256 `bc9fb53ab0b46bdd4e8dab767a1473c2f2dc619301a72a83538ebe2f1f7cb090`.*

**Verdict.** R62.1 is accepted on this revision as stated. It is conditional on R38.1, R53.1, R57.1 and A87.1 with the inputs recorded in their reviews, hence on A44 (R) via A49. R62.2 is accepted with a scope correction. Through R61.3 it inherits the A60.2 rate input on the diagram input recorded in the R61 review, and through R61.2 and R53.1 the external inputs of R47.1 and R61.1. The study does not name these. No numbered step needs repair. Two clarifications are recommended. I tried to break the two-sided form bound, the third moment, the transfer of the clipped square between scales, the order of the fixed-$r$ and growing-$r$ limits, the case of zero light weight and the passage from the two extreme sequences to the mass measure. No step fails. I found no circularity.

## Findings by step, §1

- **⟨1⟩1.** Accepted. With $t_j=f_R(x_j)$ at length $q$ one has $\mathsf E(t)=q\sum_jt_j(h_j+\Lambda_q/q)$ in the notation of R38.1, so $X^q=(\lambda_0N/q)\mathsf E(t)$. Since $\sqrt{t_j}=\psi_R(x_j)$, the second bound in R38.1 (1) gives $X^q\ge-\lambda_0N\frac{d-d^{-1}}2\sum_j(\psi_R(x_j)-\psi_R(x_{j-1}))^2=-O_f(1)$. For $T-f_R$ the square root is smooth because $T>\sup f$, and its differences vanish off the support. The two arrays add to the constant $T$, and $(\lambda_0N/q)\mathsf E(T)=TH^q$. *Clarification 1.* The scalar $\Lambda_N$ of R38.1 is the maximum over all punctures. The step should say that it equals $\Lambda_q$ of R57 §1 on the diagram input by A48.2 step 1 and A80.1, as the R57 review records.
- **⟨1⟩2 ⟨2⟩1.** Accepted. With $\xi=Z\Omega_q$ and $0\le Z\le2C_0+TH^q$, $\omega_q(Z^3)=\langle\xi,Z\xi\rangle\le2C_0\|\xi\|^2+T\langle X^q\Omega_q,H^qX^q\Omega_q\rangle$, using $H^q\Omega_q=0$. The last assertion of R57.1 bounds the norm and first moment uniformly for $R\ge1$.
- **⟨1⟩2 ⟨2⟩2.** Accepted. R53.1 gives $\lambda_0q(\Lambda_q-f_{\rm bulk}q)\to c_h/12$, hence $|\Lambda_q/q-f_{\rm bulk}|\le C/q^2$. The scalar is $\lambda_0N(f_{\rm bulk}-\Lambda_q/q)\sum_jf_R(x_j)$ with $\sum_jf_R(x_j)=O_f(N)$.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. Both operators equal $Z$ plus a scalar bounded by $C_0+C_2r_0^{-2}$.
- **⟨1⟩3.** Accepted. For $q/N\ge r_0$ the periodisation is one copy on the window, so $X^M_{\rm b}$ and $X^{rN}_{\rm b}$ are the same self-adjoint element of the coupon algebra on $k=O_f(N)$ cells at the same origin. The clipped element $D^{-2}\min(X_{\rm b}^2,D^2)$ is a positive contraction there. Each ring action is a star representation, so it commutes with this functional calculus. A87.1 then gives $C((k+1)/(rN))^\eta\le C_3r^{-\eta}$ once $M>rN$. On each ring $\omega_q(X_{\rm b}^2)-\omega_q(\min(X_{\rm b}^2,D^2))=\omega_q((X_{\rm b}^2-D^2)_+)\le D^{-1}\omega_q(|X_{\rm b}|^3)$. This is the step that makes the clipped measurement equal across scales, and it is sound.
- **⟨1⟩QED.** Accepted. With $X_{\rm b}=X+s$, $\omega_q(X_{\rm b}^2)-\omega_q(X^2)=2s\,\omega_q(X)+s^2$ and $|\omega_q(X)|\le\|X\Omega_q\|$. In fact $\omega_q(X)=0$ by two-step invariance, but the bound suffices. The order is $\limsup_N$ at fixed $r,D$, then $r\to\infty$, then $D\to\infty$. This yields (2) as written.

## Findings by step, §2

- **⟨1⟩1.** Accepted. The hypothesis gives (1) of R60, including $C_*=0$, which R60.1 explicitly admits. R60.1 at the fixed integer $r$ gives R33 (1) along the lengths $rN$, and R61.3 applies along that sequence without a first-harmonic or normalisation input. For real $f$, $X^{rN}$ is self-adjoint and $\omega_{rN}((X^{rN})^2)=r^{-4}\sum_m|F_N(m/r)|^2\|E_{m,rN}\Omega_{rN}\|^2$ by R57.1 (5) and orthogonality under the two-step shift. R57.1 step 1 gives $\|E_{m,rN}\Omega\|^2\le C|m|^3$, and R57.1 step 3 gives decay of $F_N$ on the whole principal range $|m|\le rN/2$ uniformly in $N$. Dominated summation gives (4). The fixed $r$ is chosen before the size limit, as the scopes of R60.1 and R61.3 require.
- **⟨1⟩2.** Accepted. $r^{-4}\sum_m|\widehat f(m/r)|^2|m|^3$ is a Riemann sum for $I_f$ at mesh $1/r$, and the linear part is $r^{-2}$ times a Riemann sum for $\int|p||\widehat f|^2$. R57.1 (3) with $b=1$ gives $C_*I_f$ on the long rings. (2) gives $|C_*I_f-V_r|\to0$ for the right side $V_r$ of (4). The case $C_*=0$ is excluded by this equation, not assumed away, since $V_r\to(c_h/12)I_f>0$.
- **⟨1⟩3.** Accepted. R58.2 and R57.1 (2) give R59.2 for every limit. R59.3 produces its two light limits by the diagonal construction of R57.2 QED, whose sequences have $N'\to\infty$ and $M/N'\to\infty$ and converge. Steps 1–2 apply to each. Hence $\rho([0,\infty))=\rho(\{0\})=c_h/12$ and $\rho=(c_h/12)\delta_0$.
- **⟨1⟩QED.** Accepted. Inserting $\rho$ in R59.2 (3) gives $(c_h/12)|p|^3\delta_{|p|}$. Uniqueness of subsequential limits and the subsequence principle give (3) and R57.1 (3) on the whole sequence.

## Correction and clarification

1. **Scope of R62.2.** The §2 inputs should list A60.2 on the diagram input, inherited through R61.2–3 as recorded in the R61 review, with the external Theorem 1 of Duminil-Copin, Kozlowski, Krachun, Manolescu and Tikhonovskaia through R47.1 and the Wassermann citations through R61.1. R59.1 should be listed beside R59 §§2–3.
2. **Clarification 2, §1 Inputs.** State that $\omega_q$ is the unit ground of R57 §1 with the reference $\Lambda_q$ of A48 §2, so that A87.1, R38.1 and R53.1 refer to the same scalar.

## Observation outside the verdict

A80.1 exhibits the diagram input as a G5 input whose even category has a nonunit simple when $d>1$. If A48.2 applies to it with (R) via A49, then A60.2 would hold for it directly and the inherited rate input would disappear from R53.2, R56, R61 and R62.2. I have not checked this, and it is not part of the present verdict. The R63 review proposes the narrower argument when a G5 resolution with the same $d$ is given.

## Diagnostic

No numerical checks were run.

## Scope of acceptance

R62.1 is accepted for the diagram unit puncture at $d=2\cos(\pi/(h+1))$, $h\ge3$, any fixed nonzero real $\psi\in C_c^\infty$ with $f=\psi^2$, all $q\ge r_0N$, and any sequence with $N\to\infty$, $M/N\to\infty$, conditional on the inputs above. R62.2 is accepted for every such sequence, conditional additionally on R57–R61 with their recorded inputs, including A60.2 on the diagram input. Nothing is rejected. As the study says, no statement about the finite first moments is made.
