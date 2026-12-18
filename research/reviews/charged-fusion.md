# Independent review of A71

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charged-fusion.md](../charged-fusion.md) at SHA-256 `2bc26f692b1b1e9d147a15a52d1ff908bfde656b125ea725296202ee7beb1f2c`.*

**Verdict.** A71.1 and A71.2 are accepted on this revision as stated. Both hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, on the common extraction and cut line of A70.2, and conditional on the acceptance of A70 recorded in [its review](charged-spectators.md). They inherit A44 (R) and the A68 seam copy caveat. No numbered step needs repair. Two justifications are compressed, at A71.1 ⟨1⟩1 for the support of $S_q$ and at ⟨1⟩4 ⟨2⟩2 for the ground space of $H_{p\bar p}$. Supplements S1 and S2 spell them out. The **Scope** paragraph lies outside the numbered argument and is consistent with it.

## Findings by step

- **A71.1 ⟨1⟩1.** $U^*U=P$ and A70.2 give $T_q^*T_q=P_q$, so $T_q$ is a partial isometry with $T_q=T_qP_q$. Intertwining of $\widehat P$ gives $P_{pq}T_q=T_qP_q=T_q$. The statement about $S_q$ is correct but the proof only gestures at it. See S1.
- **A71.1 ⟨1⟩2.** The conjugate family is a simultaneous implementation whose own conjugate is $T$ by A54.2 double conjugation, so $S_1=0$ forces $U=0$ by A70.2 ⟨1⟩4. A direct alternative is the third line of A70.1 (1) at $w=1$. $S_1=P_{\bar p}S_1P$ maps $G$ nontrivially into $G_{\bar p}$. Separation applies because $S_1^*S_1\in M(I)$ by A70.2 and $S_1^*S_1=P S_1^*S_1P$, so $\|S_1\Omega\|=0$ would kill a local operator supported on $P$.
- **A71.1 ⟨1⟩3 (stationary range projection).** At ⟨2⟩1, $U^*V\in M(J)$ by polarisation and $(U^*V)^*(U^*V)=V^*P_pV=P$, so $\pi_q(U^*V)$ is a partial isometry with initial and final projection $P_q$. Then $L_q^*(1-E_q)L_q=P_q-\pi_q(V^*U)\pi_q(U^*V)=0$ gives $L_qL_q^*\le E_q$, and symmetry gives equality. At ⟨2⟩QED, $\pi_w$ intertwines short times by A68.1, so $P_w$ is stationary. The translate $U_s=e^{isD_p}Ue^{-isD_1}$ is unitary $G\to G_p$, and its family is the translated family by A70.2 existence for translates together with uniqueness. Hence $E_q$ commutes with $e^{isD_{pq}}$ for small $|s|$ and then for all $s$.
- **A71.1 ⟨1⟩4 (vacuum compression).** At ⟨2⟩1 the rotated vertex is $\widetilde v_0=(1_{\bar p}\otimes\bar R_p^*)(R_p\otimes1_{\bar p})=1_{\bar p}$, with the factors $\sqrt{d_p}$ and $d_p^{-1/2}$ cancelling. So $T_{\bar p,v_0}^*=d_p^{-1/2}S_1$ and $K(v_0)E_{\bar p}K(v_0)^*=d_p^{-1}S_1^*S_1$. At ⟨2⟩2 the ground space claim needs both the simple unit zero and a positive bottom for every $w\ne1$ in the same subtraction. A48.2 states this at finite size, uniformly in $N$, in the sentence after (3). Its transfer to the limit is spelled out in S2. A projection commuting with the energy preserves the one-dimensional kernel, and its expectation $d_p^{-1}\|S_1\Omega\|^2>0$ forces eigenvalue one. At ⟨2⟩QED, $K(v_0)K(v_0)^*=1$ gives $S_1^*S_1\Omega=d_p\Omega$. The operator $d_pP-S_1^*S_1$ is local and equals its compression by $P$, so separation in A66.3 gives $S_1^*S_1=d_pP$.
- **A71.1 ⟨1⟩5 (dimension-weighted defects).** $\sum_{q,v:w\to pq}d_q=\sum_qN_{\bar pw}^qd_q=d_pd_w$ by reciprocity. The third line of A70.1 (1) in the limiting form of A70.2 gives $\sum(d_q/d_w)T_{q,v}T_{q,v}^*=\pi_w(S_1^*S_1)=d_pP_w$. Subtraction gives (2).
- **A71.1 ⟨1⟩QED (fusion closure).** Each bracket equals $K(v)(P_{pq}-E_q)K(v)^*$ because $K(v)$ intertwines $P$ and is a coisometry. Positive terms with strictly positive weights summing to zero vanish individually. The ranges of all $K(v)^*$ span $H_{pq}$, so $E_q=P_{pq}$. For closure, if $q$ is present, $w\prec pq$ and $w$ is absent, then $q\prec\bar pw$. A69.3 supplies a unitary for $\bar p$ because $\bar p$ is present by ⟨1⟩2. Equation (1) at input $w$ gives $P_{\bar pw}=T^{\bar p}_wP_wT^{\bar p*}_w=0$, which contradicts $P_q\ne0$. Closure under duality is ⟨1⟩2, and the unit is present. So the present simples span a fusion subcategory, full by definition.
- **A71.2 ⟨1⟩1 (endomorphisms).** $\ker\pi_p^I=(1-S_p)M(I)$ by A68.2 and $P\le S_p$ by minimality, so $\pi_p$ is faithful on each $M_P(I)$ and isometric on the directed union. Directedness holds because two arcs with closures in the line lie in a bounded arc of the line. The A70.3 (2) proof writes $U_p^*\pi_p(A)U_p$ as the unit coordinate of the neutral word $\mathrm{ptr}^L_a(t^*A_Nt)$ on a common chart, so $\rho_p$ maps $M_P(I)$ into $M_P(J)$ normally. Exterior intertwining gives $\rho_p(A)=U_p^*U_pA=A$ off the support. The transport unitary $U_p'^*U_p$ is local by polarisation and satisfies $U_p'^*U_p\rho_p(A)=\rho_p'(A)U_p'^*U_p$.
- **A71.2 ⟨1⟩2.** By A71.1 (1) at input $q$, $T^p_q$ restricts to a unitary $G_q\to G_{pq}$. A70.3 (2) on a chart containing $A$ and both supports gives $W_{p,q}^*\pi_{pq}(A)W_{p,q}=\rho_q(\rho_p(A))$.
- **A71.2 ⟨1⟩3.** $W_{p,q}=(T^pU^q)_1$ by the second line of A70.3 (2). $K(v)W_{p,q}$ is the unit coordinate of the channel family, a simultaneous implementation of charge $w$ by A70.3 ⟨1⟩2. Polarisation with $U_w$ on a common chart puts $V_v$ in $M_P(J)$.
- **A71.2 ⟨1⟩QED.** With $U_wU_w^*=P_w$, $K(v)W=P_wK(v)W$ and $[P_w,\pi_w(A)]=0$, one has $V_v^*V_{v'}=U_w^*K(v)P_{pq}K(v')^*U_{w'}=\delta_{v,v'}P$ and $\sum V_vV_v^*=W^*P_{pq}W=P$. Inserting the decomposition $\pi_{pq}(A)=\sum K(v)^*\pi_w(A)K(v)$ gives (3) with multiplicities $N_{pq}^w$.

## Supplements

**S1.** *Inputs.* A70.1 (1) and A70.2 for the family $T$ of $U$, with $T_{q'}T_{q'}^*\le P_{pq'}$ from A71.1 ⟨1⟩1. *Output.* $S_w=S_wP_w=P_{\bar pw}S_w$ for every simple $w$.

**⟨1⟩1.** $T_{q',v}^*(1-P_w)=0$ for every simple $q'$ and $v:w\to pq'$.

**Proof.** $T_{q',v}^*=T_{q'}^*K(v)^*$, the map $K(v)^*$ intertwines $P$, and $T_{q'}^*(1-P_{pq'})=0$.

**⟨1⟩2.** $S_w(1-P_w)=0$.

**Proof.** By the second line of A70.1 (1) in the limit, ⟨1⟩1 gives $K(\widetilde v)S_w(1-P_w)=0$ for every $q',v$. The $K(\widetilde v)$ are unitary coordinates on $H_{\bar pw}$.

**⟨1⟩QED.** Exterior intertwining of $\widehat P$ gives $S_wP_w=P_{\bar pw}S_w$. Combine with ⟨1⟩2.

**S2.** *Inputs.* A48.2, including the uniform finite bounds $c\le\min\operatorname{spec}D_{z,N}$ for $z\ne1$ and the simple unit zero with gap $c$. The heat limit of A48.3, and the unit ground vector $\Omega$ of A66. A simple $p$. *Output.* $\ker D_{p\bar p}=\mathbb C\,K(v_0)^*\Omega$.

**⟨1⟩1.** $D_z\ge c$ for simple $z\ne1$.

**Proof.** The limiting $e^{-\tau D_z}$ is a weak limit of compressions of $e^{-\tau D_{z,N}}$ by contractive comparison maps, and each has norm at most $e^{-c\tau}$. The norm is weakly lower semicontinuous. So $\|e^{-\tau D_z}\|\le e^{-c\tau}$ for all $\tau>0$.

**⟨1⟩2.** $\ker D_1=\mathbb C\Omega$.

**Proof.** This is the simple ground vector of the A66 inputs, obtained from A48.2 in the same way with the unit gap.

**⟨1⟩3.** $H_{p\bar p}=\bigoplus_{w,v}K(v)^*H_w$ with $D_{p\bar p}=\sum_{w,v}K(v)^*D_wK(v)$, and $\mathrm{Hom}(1,p\bar p)=\mathbb C v_0$.

**Proof.** A70.1 and A70.2 inputs for the direct sums, commutation of $K(v)$ with energy by centrality, and simplicity of $p$ with Frobenius reciprocity.

**⟨1⟩QED.** The kernel of the direct sum is the sum of the kernels. By ⟨1⟩1 only $w=1$ contributes, and by ⟨1⟩2 and ⟨1⟩3 its contribution is $\mathbb C\,K(v_0)^*\Omega$.

## Scope of acceptance

- **Accepted.** A71.1 for every present simple $p$ and every simple $q$, with the conclusion that the present simples span a fusion subcategory of $Z(\mathcal C)$ containing the unit and closed under duals. A71.2 as unital injective locally normal endomorphisms of the restricted quasilocal algebra on the cut line, localised and transportable by local unitaries, with local isometries satisfying (3).
- **Conditional.** Acceptance of A70. A44 (R) through A48, A53 and A54.3, and the A68 seam copy caveat. All objects are relative to the fixed extraction and cut line. Presence is a property of $P$, not of the full unit heat space.
- **Not claimed and not accepted.** That every simple of $Z(\mathcal C)$ is present. That $P=1$ or $P=R_{\rm h}$. Irreducibility or inequivalence of the $\rho_p$, identification of $\rho_q\rho_p$ ordering with a continuum braiding, transport through the cut, and conformal covariance.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then the study at the stated SHA with A48 §§2–3, A54.2, A66, A68, A69, A70 and the signed reviews of A68 and A69. I recomputed the zigzag at ⟨1⟩4 ⟨2⟩1, the dimension sum in ⟨1⟩5 and the isometry relations in (3). I ran no numerics. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
