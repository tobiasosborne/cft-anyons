# Independent review of A72

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [charged-simplicity.md](../charged-simplicity.md) at SHA-256 `f7b648f4c00fbe25cd749a47b7fad4d3520a62c5713f829f318d3bb4147764b0`.*

**Verdict.** A72.1 and A72.2 are accepted on this revision as stated. They hold under the A48 uniform cup and buffered crossing hypotheses with $\mathcal D>1$, on the common extraction and cut line of A70.2, and conditional on the accepted A70 and A71. They inherit A44 (R) and the A68 seam copy caveat. No numbered step needs repair. Four justifications are compressed, at §1 ⟨1⟩QED for $p=1$, at §2 ⟨1⟩1 for membership of $U_wY$ in $\mathcal F_w$, at §2 ⟨1⟩4 for exterior intertwining on arcs through the cut, and at §1 ⟨1⟩4 ⟨2⟩2 for the inner product. Supplement S1 spells out the last. The **Scope** paragraph lies outside the numbered argument and is consistent with it.

## Findings by step

- **§1 ⟨1⟩1.** For self-adjoint $X\in M_P(I)\cap M_P(J)'$, stationarity of $P$ (A66.3) and L83.3 (6) give $\tau_t(X)\in M_P(J)$ for small $|t|$, hence $[X,\tau_t(X)]=0$. The A66.3 ⟨1⟩4 ⟨2⟩2 integration then gives $X\Omega=\lambda\Omega$. The operator $X-\lambda P$ lies in $M_P(I)$ and kills $\Omega$, so separation on $G=H_\Omega$ gives $X=\lambda P$.
- **§1 ⟨1⟩2 (conjugation).** At ⟨2⟩1 I recomputed both identities of (1) from $t^\sharp=(R_a^*\otimes1_X)(1_{\bar a}\otimes t^*)$ in A54.2. The interchange law gives $(t(1_a\otimes A))^\sharp=A^*t^\sharp$ and $(At)^\sharp=t^\sharp(1_{\bar a}\otimes A^*)$. The first acts with $A^*$ on the charge $\bar p$ output and the second on the unit input, which is (1). The support claim needs only $T_q^*T_q=\pi_q(B^*B)$ supported on $P_q$ together with A71 review S1, since central intertwining then gives $T_q^*(1-P_{pq})=0$. At ⟨2⟩QED, intertwining for all $A$ and (1) give $B^\sharp A^*=\pi_{\bar p}(A^*)B^\sharp$, so $B^\sharp\in\mathcal E_{\bar p}(I,J)$. The identity $B^*CA=B^*\pi_p(A)C=(\pi_p(A^*)B)^*C=AB^*C$ puts $B^*C$ in $M_P(I)\cap M_P(J)'$.
- **§1 ⟨1⟩3 (finite rank).** At ⟨2⟩1 the $T_{i,\bar p}$ are partial isometries with $T_{i,\bar p}^*T_{j,\bar p}=\delta_{ij}P_{\bar p}$, so $\sum_iT_{i,\bar p}T_{i,\bar p}^*\le P_{p\bar p}$. A71.1 ⟨1⟩4 ⟨2⟩1 is a finite identity valid for any family, and gives $K(v_0)T_{i,\bar p}T_{i,\bar p}^*K(v_0)^*=d_p^{-1}B_i^{\sharp*}B_i^\sharp$. Compression by the coisometry $K(v_0)$ gives the bound $d_pP$. At ⟨2⟩2 the same identity for the conjugate family, with vertex $\bar R_{\bar p}/\sqrt{d_p}:1\to\bar pp$ and double conjugation, gives $d_p^{-1}B_i^*B_i=K S_{i,p}S_{i,p}^*K^*$. With $S_{i,p}^*S_{i,p}=\pi_p(B_i^{\sharp*}B_i^\sharp)=\mu_iP_p$ this yields $1/d_p\le\mu_i$. Summing gives $n/d_p\le d_p$. The inner product is positive definite because $B^*B=0$ forces $B=0$. Accepted.
- **§1 ⟨1⟩4 (opposite eigenfrequencies).** At ⟨2⟩1 the intertwining of $B(t)$ with $M_P(J')$ follows from $B\tau_{-t}(A)=\pi_p(\tau_{-t}(A))B$ and the A68.1 compatibility of $\pi_p$ with short time. Membership in $\mathcal F_p(I')$ and $B(t)^\sharp=B^\sharp(t)$ follow from A70.2 for translates and uniqueness, since conjugation commutes with word unitaries by A54.2. At ⟨2⟩2 a basis at times $t_1,\dots,t_m$ in $(-\epsilon,\epsilon)$ shows $\alpha_s(V)\subseteq V$ for $|s|<\epsilon-\max_k|t_k|$, and the group law extends this to all $s$. The action is unitary for the scalar inner product and continuous by S1, so it has a character $e^{is\nu}$ on some $C\ne0$. At ⟨2⟩QED, writing $C=\sum_kc_kB(t_k)$ and applying ⟨2⟩1 at the times $t_k+s$ gives $\alpha_s(C^\sharp)=(\alpha_s C)^\sharp=e^{-is\nu}C^\sharp$ for small $|s|$ by conjugate linearity. Both vectors are nonzero, since $C^*C=\lambda P$ with $\lambda>0$ and $C^{\sharp*}C^\sharp=\mu P$ with $\mu\ge\lambda/d_p$ by ⟨1⟩3 ⟨2⟩2 after scaling.
- **§1 ⟨1⟩QED.** For $p\ne1$ the bound $D_z\ge c>0$ for both nonunit $z=p,\bar p$ is A71 review S2 ⟨1⟩1, and $\nu\ge c$ with $-\nu\ge c$ is impossible. For $p=1$ the coupons are neutral words, the weak inclusion of L83.3 (5) places $B$ in $M(I)$, and $B=BP=PB$ by centrality of $P$. The argument is compressed but correct. $P\in\mathcal E_1(I,J)$ uses the A68.2 ⟨1⟩3 representatives.
- **§2 ⟨1⟩1.** $U_wYA=U_w\rho_w(A)Y=P_w\pi_w(A)U_wY=\pi_w(A)U_wY$. Membership of $U_wY$ in $\mathcal F_w(I)$ uses representatives of $Y$ in a slightly larger interval and the A70.2 product assertion, which the clearance allows. Then $U_wY=0$ for $w\ne1$ gives $Y=U_w^*U_wY=PY=Y=0$.
- **§2 ⟨1⟩2 (adjoint bend and injectivity).** I recomputed $V_{v_0}=W_{p,\bar p}^*K(v_0)^*=U_{\bar p}^*T_{\bar p,v_0}^*=d_p^{-1/2}U_{\bar p}^*U_p^\sharp$ from A70.1 with $\widetilde v_0=1_{\bar p}$. The second formula is $\pi_{\bar p}(X)U_p^\sharp=(U_pX^*)^\sharp$, which is (1) with $B=U_p$ and $A=X^*$, valid without intertwining. The image intertwines $1$ and $\rho_{\bar p}\rho_r$ since $V$ intertwines $1$ and $\rho_{\bar p}\rho_p$ by A71.2 (3) with $\rho_1=\mathrm{id}$. Injectivity uses range in $G_{\bar p}$, unitarity of $U_{\bar p}$, then $(U_pX^*)^\sharp=0\Rightarrow U_pX^*=0$ by double conjugation and A70.2 ⟨1⟩4.
- **§2 ⟨1⟩3.** The resolution of $\rho_{\bar p}\rho_r$ is for the object $r\bar p$, consistent with the A71.2 order in which $\rho_q\rho_p$ carries $pq$. The map $Y\mapsto(V_v^*Y)_{w,v}$ is injective since $\sum V_vV_v^*=1_G$, and by step 1 only $w=1$ survives, with multiplicity $N^1_{r\bar p}=\delta_{pr}$. For $Z:\rho_w\to\rho_q\rho_p$ the compressions $V_{v'}^*Z$ are scalars, so the $V_v$ span. Accepted.
- **§2 ⟨1⟩4 (circle arrows).** $XA=U_r^*T\pi_p(A)U_p=U_r^*\pi_r(A)TU_p=AX$ on $M_P(I^c)$ uses exterior intertwining of both endpoints on the full circle complement, including arcs through the cut. This is the A70.1 ⟨1⟩3 statement with the cut moved by A1, already used at A71.1 ⟨1⟩1. A66.1 with $\bar I\subset K$ then gives $X\in M_P(K)$. The intertwining on $\mathfrak A$ uses $TU_p=P_rTU_p$.
- **§2 ⟨1⟩QED.** $T=U_rXU_p^*$ gives injectivity, and the commutant of $\pi_p(\bigcup_K M_P(K))$ on $G_p$ is $\mathbb C$. Accepted.

## Scope

- **Accepted.** $\mathcal E_1(I,J)=\mathbb CP$ and $\mathcal E_p(I,J)=0$ for nonunit simple $p$, for all bounded $I\Subset J$ in the cut line. Local intertwiners between the A71.2 endomorphisms are $\delta_{pr}\mathbb C$, and the A71.2 (3) multiplicities are exact for local arrows. On $G_p$ the joint neutral actions over all proper arcs of the circle are irreducible and pairwise inequivalent for present simple $p$.
- **Conditional.** Acceptance of A70 and A71. A44 (R) through A48, A53 and A54.3, and the A68 seam copy caveat. All objects are relative to the fixed extraction and cut line, and to $P$, not the full unit heat space.
- **Not claimed and not accepted.** Vanishing of nonlocal bounded intertwiners of the line endomorphisms on $\mathfrak A$, which would need generation of $B(G)$ by arcs avoiding the cut. Absence of sectors outside the present list. Presence of every label. The bound $d_p^2$ is used only for finiteness and is not claimed sharp.

## Supplement

**S1.** *Inputs.* A finite-dimensional subspace $V\subseteq\mathcal E_p(I',J')$ invariant under $\alpha_s(B)=e^{isD_p}Be^{-isD_1}$ for all real $s$, with the inner product $B^*C=\langle B,C\rangle P$ of §1 ⟨1⟩2, the unit vector $\Omega\in G$ and $D_1\Omega=0$. *Output.* $s\mapsto\alpha_s|_V$ is a continuous unitary representation of $\mathbb R$.

**⟨1⟩1.** $\langle B,C\rangle=\langle B\Omega,C\Omega\rangle$ for $B,C\in V$.

**Proof.** Evaluate $B^*C=\langle B,C\rangle P$ on $\Omega$, using $P\Omega=\Omega$ and $\|\Omega\|=1$.

**⟨1⟩2.** $\langle\alpha_sB,\alpha_sC\rangle=\langle B,C\rangle$.

**Proof.** $(\alpha_sB)^*\alpha_sC=e^{isD_1}B^*Ce^{-isD_1}=\langle B,C\rangle P$ since $P$ commutes with $D_1$ by A66.3.

**⟨1⟩3.** $s\mapsto\langle B,\alpha_sC\rangle$ is continuous.

**Proof.** By ⟨1⟩1 and $D_1\Omega=0$ it equals $\langle B\Omega,e^{isD_p}C\Omega\rangle$, continuous by strong continuity of the unitary group.

**⟨1⟩QED.** The group law holds by definition. ⟨1⟩2 gives unitarity and ⟨1⟩3 gives continuity of all matrix entries in an orthonormal basis of $V$.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then the study at the stated SHA with A54.2, A66, A68, A69.2, A70, A71 and the signed reviews of A70 and A71. I recomputed the conjugation identities (1), the unit compression bounds in §1 ⟨1⟩3, the vertex $V_{v_0}$ in §2 ⟨1⟩2 and the multiplicity count in §2 ⟨1⟩3. I ran no numerics. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
