# Independent review of R39

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writers GPT-6.3 Astra prover and coordinator. Reviewed [three-harmonics.md](../three-harmonics.md) at SHA-256 `0f81477f3da99f4b2f2b0d2d55209b6c21fd075546393f78bf8a888646e9a691`.*

**Verdict.** R39.1, R39.2 and R39.3 are accepted on this revision as stated. They are conditional on R32 and R33 as reviewed, on A48 §§2–3, A52.2, A60.1, A2 and L83.2 step 2 with its QED, and for R39.3 step 5 on G3–G5 and A45.2 step 1. No numbered step needs repair. The reduction of the countable family of wave tests to the three conditions (5) at one time $t>0$ is correct. Two clarifications are recommended. §1 step 2 ⟨2⟩1 should say that the alias modes $E_{kN,N}$, $k\ne0$, carry no subtraction, so that $\sum_m\widehat f_mE_{m,N}=\lambda N\sum_jf(j/N)h_j+\lambda N\Lambda_N\widehat f_0$ exactly. §2 step 1 ⟨2⟩1 should say that the weights become symmetric in the two eigenvalues only after averaging the two signs of $k$, because $B_{*,-k}=B_{*,k}^*$.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. The first moment bound is a lower semicontinuity bound from R32.2 (3). It does not identify $M$ with $\lim_NM_N$, as the output says.
- **§1 ⟨1⟩2.** Accepted. In ⟨2⟩1 the smearing is self-adjoint for real $f$, has norm $O_f(N^2)$ and is local apart from the scalar, so the explicit collar rate of L83.2 gives a vanishing finite commutator for $|t|$ below a threshold fixed by the clearance. The alias tails $\|E_{kN,N}\Omega_N\|=O(N^2)$ are summable against $\widehat f$. In ⟨2⟩2 the pairing of distinct fixed indices vanishes by translation, and the difference of $e^{\mp ite}$ gives $-2i\sin(te)$. In ⟨2⟩QED the clearance is fixed, so the range of $t$ is common to the approximate identities, and dominated convergence uses $\mu_m(\mathbb R)\le C(1+|m|)^4$.
- **§1 ⟨1⟩QED.** Accepted. Differentiation at $t=0$ is taken **after** the size limit, using $|\sin(te)/t|\le e$ and $M(m^2)<\infty$. The distribution with coefficients $M(m^2)$ has order at most six and point support. The cutoff argument shows it depends only on the six-jet, so its coefficients are an even polynomial of degree at most four vanishing at zero. This settles locality of the limiting first moment. No finite first moment is differentiated.
- **§2 ⟨1⟩1.** Accepted with the second clarification. In an eigenbasis of $R$ the trace is $\sum_{\rho,\sigma}\rho^{r-2}\sigma^{N-r-2}|(B_*)_{\rho\sigma}|^2$. After the sign average and $r\leftrightarrow N-r$ each unordered pair gives $\rho^{N-4}z^{-2}(z^r+z^{N-r})$ with $z=\sigma/\rho\le1$. I recomputed the transform $\sum_{r=0}^{N-1}(z^r+z^{N-r})e^{-ipr}=(1-z^N)(1-z^2)/((1-z)^2+4z\sin^2(\pi m/N))$, which is a positive multiple of $1/(X+\alpha)$ with $\alpha=(1-z)^2N^2/(4\pi^2z)>0$. At $z=1$ it is $2N$ times the indicator of $m\equiv0$. The offsets $0,\pm1$ give an affine function of $\cos p$, hence of $X$. The insertion $h_j$ minus any real scalar is fixed by the reflected adjoint, so the centering does not affect positivity.
- **§2 ⟨1⟩2.** Accepted. I checked $[x_0,x_1,x_2] (x+\alpha)^{-1}=1/\prod_j(x_j+\alpha)$ and $[x_0,\ldots,x_4] (x+s^2)^2(x+\alpha)^{-1}=(s^2-\alpha)^2/\prod_j(x_j+\alpha)$. The indicator contributes $s^4w_*/\prod_{i\ge1}X_i\ge0$. The comparison between lists holds term by term in $\alpha$ with constants depending only on the limiting squares. The restriction to lists containing zero in (3) is necessary, since $(X_0+\alpha)/\alpha$ is unbounded as $\alpha\to0$.
- **§2 ⟨1⟩3.** Accepted. I recomputed the multiplier. A ground to excited pair gives $\tfrac2N\Delta/(\Delta^2+\nu^2)$ times the sign-averaged $|X(\epsilon p)_{b0}|^2$, with $E_{m,N}=\lambda NX(p)$, $e=\lambda N\Delta$ and $\nu=s/(\lambda N)$. This equals $\tfrac{2}{\lambda N^2}\int e/(e^2+s^2)\,d\mu_{m,N}$. At zero momentum the centred observable is diagonal and its ground entry is exponentially small in $T$, so the value at the node zero tends to $0=C_s(0)$.
- **§2 ⟨1⟩QED.** Accepted. Divided differences are finite linear combinations of values, and the nodes $X_{j,N}$ converge to distinct squares. Inequalities and the comparison constants pass to the limits, so equality propagates.
- **§3 ⟨1⟩1.** Accepted. On a tested node $C_0=M/x$ and $M/x=A+Bx$ is affine, so (2) is an equality there and hence everywhere.
- **§3 ⟨1⟩2.** Accepted. Under $e\,d\mu_m/M$ the variable $u=e^{-2}$ has mean $C_0/M=1/x$, and $u\mapsto u/(1+s^2u)$ is strictly concave for $s>0$. If $M(x)=0$ the gap gives $\mu_m=0$.
- **§3 ⟨1⟩3.** Accepted. With $p(x)=(x+s^2)M(x)$ cubic, $G=(x+s^2)^2C_s-p$ vanishes at zero and the tested nodes. The fourth difference on these five nodes is $G(x)/(x\prod_j(x-x_j))$ with positive denominator for $x$ above the tested nodes.
- **§3 ⟨1⟩4.** Accepted. Both five-node lists contain zero and use the same $s$, as §2 requires. The sign of the denominator is irrelevant for an equality.
- **§3 ⟨1⟩5.** Accepted as a consequence of the cited disk results. All operators in (5) are Temperley–Lieb words, $\Lambda_N$ and the simple ground line are fixed in the quotient by the Gram kernel, and the Gram form is $d$ to the number of loops.
- **§3 ⟨1⟩QED.** Accepted. The squared norm in (5) is exactly the quantity of R33 (1), so R33.1 step 1 with one fixed $t$ gives support at $\{m\}$ for each sign at $m=2,3$. The first condition is R33 (3).

## Probes requested by the coordinator

- **Zero momentum and aliases.** At fixed nodes there is no aliasing for large $N$. The node zero is exactly $m=0$, where both the finite and limiting values vanish.
- **Positivity and normalisation of the mesh transform.** Verified above, including the multiplier $\lambda N^2/2$.
- **Divided differences, concavity and limits.** All formulas were recomputed and small numerical evaluations of the divided differences agreed in value and sign. These are diagnostics only.

## Scope

- **Accepted.** The quadratic form (1) of the limiting first moment, the inequalities (2)–(3) with propagation of equality, and the propagation of single-energy support from any three positive harmonics. The R33 tests reduce to (5) at one $t>0$ and depend only on $d$, $N$, $\lambda$ and $t$.
- **Conditional.** On R32, R33, A2, A48 §§2–3, A52.2, A60.1, L83.2, G3–G5 and A45.2 step 1.
- **Not claimed and not accepted.** Any limit in (5), identification of $M$ with the limit of finite first moments, and conformal covariance beyond R33.3 and R34 under their inputs.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R32–R34 with their reviews and the cited sections of A52, A60 and R21. I recomputed the commutator pairing, the distribution argument, the spectral positivity, the discrete transform, the pole and indicator divided differences, the cold-limit multiplier and each step of §3. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
