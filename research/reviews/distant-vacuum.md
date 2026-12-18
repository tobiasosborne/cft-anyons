# Independent review of A87

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [distant-vacuum.md](../distant-vacuum.md) at SHA-256 `3f15ff7cc42e447c330d50b071802c46c01c6e30149eed7b4af707cce4bb5a23`.*

**Verdict.** A87.1 and A87.2 are accepted on this revision as stated. A87.1 is conditional on A83 and A84.1, hence on A44 (R). A87.2 is conditional on A87.1 and on the reviewed results A48, A62, A66 and A84.2 with their own inputs, which include A60–A61, A64–A65 and L83 and the crossing input (R) supplied by A49 for $1<d<2$. No numbered step needs repair. Two clarifications are recommended. I tried to break the comparison of unequal circumferences, the norm limit of the pulled back target states and the passage from that limit to faithfulness. No step fails.

## Findings by step, §1

- **⟨1⟩1 ⟨2⟩1.** Accepted. With $R=\min(n,m,T)/16$ the square patch of radius $R$ is planar in both tori, lies at time distance at least $8R$ from the opposite rows at $T/2$, and carries identical face weights at the common spacing $T/l$. A83.1 allows arbitrary nonnegative exterior weights depending only on boundary and exterior data, so the two different remainders of the tori are admissible. The collar coupling uses only the first torus through A83.2, which applies since $8R\le\min(n,T)$. Conditioning on a matched pair puts common pins on the near row inside radius $s/2$ and moves everything else, including the far row and the unmatched pins, into the exterior weights. Averaging the conditional failure of $\mathcal B(r,s/2)$ against the exact first marginal gives the unconditioned probability, exactly as in the review of A84.1 step 3 ⟨2⟩2. The condition $8s<R$ gives $s>8r$. The endpoint heights $\partial$ lie in the collar, so $B_\partial$ is the same on both sides of a match.
- **⟨1⟩1 ⟨2⟩QED.** Accepted. The bound $C(s/R)^\alpha+C(r/s)^{\alpha/2}$ from Cauchy–Schwarz is $O((r/R)^{\alpha/4})$ at $s=\sqrt{rR}$. No identification of pin spaces beyond the collar is needed, since both sides of (3) of A84 are expectations under the coupling.
- **⟨1⟩QED.** Accepted. At fixed circumference the heat expectation tends to the ground expectation as $T\to\infty$ by simplicity of the top eigenvalue on closed walks of one base colour (G4). The constants do not depend on $T$, so (1) survives. A diagram word acts on closed walks as $\bigoplus_z 1\otimes W_{\partial(z)}$ by G5 steps 2 and 5 (Lemma R1 of the A84 review), with the same $W_\partial$ on both rings. A45.2 step 1 identifies the closed-walk ground with the unit ground.

## Findings by step, §2

- **⟨1⟩1.** Accepted. Each $x=j\ge2$ exceeds $2b$ because $b<1/2$, so A62.1 gives injectivity and A62.2 the isomorphism $\Phi_j:M(I)\to M_j(I/j)$. The countable diagonal over $j$ keeps the inner algebras by L83.3 (5). A62.2 step 2 identifies the target weak limit of the same words with $\Phi_j(B)$.
- **⟨1⟩2 ⟨2⟩1.** Accepted. $M(I)\subseteq\mathcal R$ by A62.2 step 1. A self-adjoint contraction is the real part of a unitary in the algebra, so each element of the unit ball has representatives of coupon norm at most two by the unitary lifts of L78.3. The same words implement $\Phi_j(A)$ and $\Phi_l(A)$ by A62.1, the finite ground is a physical input, and (1) at $jn,ln$ with $k=\lfloor bn\rfloor$ gives $|\varphi_j(A)-\varphi_l(A)|\le 2C(b/\min(j,l))^\eta$ after the size limit. The bound is linear in the word, so positivity is not needed here. The constant is uniform on the ball, so $(\varphi_j)$ is Cauchy in norm.
- **⟨1⟩2 ⟨2⟩2.** Accepted. A norm limit of normal functionals is normal because the predual is norm closed. The study's argument by uniform approximation on the positive unit ball is an equivalent route. For time invariance, A62.2 QED gives $\Phi_j(\tau_t(A))=\tau^{(j)}_{t/j}(\Phi_j(A))$ when the source speed times $|t|$ is below the source clearance, and the target ground is invariant. The admissible interval is fixed in source coordinates and therefore common to all $j$.
- **⟨1⟩2 ⟨2⟩QED.** Accepted. Weak convergence on the ground coordinate gives $\varphi_j(B)=\lim_n\omega_{jn}(B_n)$. For fixed $j$, (1) at $jn$ and $m_n$ gives $\omega_{jn}(B_n)\le\omega_{m_n}(B_n)+C((bn+1)/(jn))^\eta$ once $m_n>jn$. Hence $\varphi_j(B)\le C'j^{-\eta}$ and $\varphi(B)=0$.
- **⟨1⟩3 ⟨2⟩1.** Accepted. For projections $Q_1,\dots,Q_r$ killed by $\varphi$ the support of $Q_1+\dots+Q_r$ is their join, and it is the strong limit of $1_{[\epsilon,\infty)}(\sum Q_i)\le\epsilon^{-1}\sum Q_i$. Normality then passes to the increasing net of finite joins.
- **⟨1⟩3 ⟨2⟩2.** Accepted. For each $Q_0$ and small $|t|$, $\tau_t(Q_0)$ is a projection in an arc compactly inside $J$ with $\varphi(\tau_t(Q_0))=0$, so $\tau_t(Q_0)\le Q$ and $e^{itD}Q_0H_1\subseteq QH_1$. For $\xi\in Q_0H_1$ and $\zeta\perp QH_1$ the function $t\mapsto\langle\zeta,e^{itD}\xi\rangle$ is the boundary value of a function holomorphic in the upper half-plane since $D\ge0$, and it vanishes on an interval, so it vanishes identically. This is the argument of A65.2 step 2 and A66.3 step 1. The closed span of the ranges $Q_0H_1$ is $QH_1$.
- **⟨1⟩3 ⟨2⟩QED.** Accepted. $Q\in M(J)$ with $J$ a proper arc and $Q$ is fixed by $\tau_t$ for all $t$, which is exactly the hypothesis of A66.2. Hence $Q\in\mathcal M'$. A66.3 gives $\mathcal M''=B(H_\Omega)$ and A84.2 gives $H_\Omega=H_1$, so $Q$ is scalar. $\varphi$ is unital as a norm limit of states, so $Q\ne1$.
- **⟨1⟩QED.** Accepted. For $\epsilon>0$ the cut $1_{[\epsilon,\infty)}(B)$ lies in $M(V)$ and has $\varphi$-expectation at most $\varphi(B)/\epsilon=0$. Step 3 kills it, so $B=0$ and $\omega_n(B_n)\to\langle\Omega,B\Omega\rangle=0$ on the further subsequence. The subsequence principle gives (2).

## Clarifications

1. **§2 Inputs.** Name A60–A62, A64–A66 and L78, L83 among the inputs, since A62 and A66 are used in steps 1–3. They carry the uniform cup, buffered crossing and $\mathcal D>1$ hypotheses already required by A84.2.
2. **§2 ⟨1⟩2.** State that the time margin is the one of A62.2 QED in source coordinates. That is what makes it independent of $j$.

## Diagnostic

No numerical checks were run.

## Scope of acceptance

A87.1 is accepted for closed walks of one base colour on the finite path graph of A83, rings of $n,m\ge3$ cells, any segment of $k<\min(n,m)$ cells and any measurement with $\|B_\partial\|\le1$ on the same origin, uniformly in its dependence on the sizes, conditional on A83, A84.1 and (R). A87.2 is accepted for the diagram input of A80.1 with $1<d<2$ along any size sequence with $m_n/n\to\infty$ and positive contractive coupons on a fixed compact subarc of a centred arc of length $b<1/2$, conditional on the inputs listed above. Nothing is rejected. As the study says, neither part identifies the two vacuum states on a fixed fraction of the smaller ring.
