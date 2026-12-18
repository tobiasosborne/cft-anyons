# Can adding a charge lose a fusion channel?

*18 December 2026. A71, by GPT-6.3 Astra. [Review record](reviews/charged-fusion.md).*

**Question.** Suppose a charge can be made from the vacuum. If we start with a second charge, could the same operation miss part of the tensor product?

**Idea.** Use a unitary endpoint on the vacuum component. On a charged input it is initially only an isometry. Its range projection is independent of the chosen unitary and hence stationary. In the product with the conjugate, that projection must contain the vacuum line. A weighted sum of positive defects then forces every range projection to be full.

## 1. Saturation from the simple ground

**Inputs.** Use [A68 §§1–3](charge-support.md), [A69 §§2–3](charge-unitaries.md) and [A70 §§1–3](charged-spectators.md) with their hypotheses on the uniform cups and buffered crossings, $\mathcal D>1$, and the common extraction and cut line of A70.2. Write $P$ for the unit vacuum projection, $P_q=\pi_q(P)$, $G_q=P_qH_q$ including direct sums for nonsimple objects, and $G=G_1$. Call $p$ present when $G_p\ne0$. Let $p$ be present and simple. Choose any unitary $U:G\to G_p$ as in A69.3 supported in a proper chart, extended by zero off $G$. Write $T_q$ for its family of A70 and $S_q$ for the conjugate family, so $T_1=U$.

**Output A71.1.** The dual $\bar p$ is present. For every simple $q$, including absent ones,
$$
             T_q^* T_q=P_q,\qquad T_q T_q^*=P_{pq}.                   \tag{1}
$$
In particular the present simples are closed under every summand of fusion and under duality. Together with their finite sums they form a full fusion subcategory of $Z(\mathcal C)$.

**⟨1⟩1.** $T_q^*T_q=P_q$, $P_{pq}T_q=T_q$ and $S_q=S_qP_q=P_{\bar p q}S_q$.

**Proof.** The first equality is A70.2 applied to $U^*U=P$. The range assertion follows by A70.3 exterior intertwining with the common central lift. Thus every channel adjoint $T_{q,v}^*$ is supported on the vacuum component at both ends. The adjoint and resolution formulas of A70.1–2 give the same support for all $S_q$.

**⟨1⟩2.** $S_1$ is nonzero, $\bar p$ is present and $S_1\Omega\ne0$.

**Proof.** Otherwise, if $S_1=0$, A70.2 step 4 applied to the conjugate family and double conjugation would give $U=0$. Step 1 then gives presence. By A70.2 the positive square $S_1^*S_1$ is local and supported on $P$. It cannot kill $\Omega$ by [A66.3](arc-cyclicity.md).

**⟨1⟩3.** For every $q$ the projection $E_q=T_qT_q^*$ commutes with the energy on $H_{pq}$.

> **⟨2⟩1.** Two such local unitaries $U,V$ in a common chart have the same range projection on input $q$.
>
> **Proof.** Write $L_q$ for the family of $V$. Polarisation of A70.2 gives $T_q^*L_q=\pi_q(U^*V)$. Since $UU^*=VV^*=P_p$ and $U^*U=V^*V=P$, the latter is unitary on $G_q$ and zero on its complement. Thus $L_q^*(1-E_q)L_q=0$. Interchange the families.
>
> **⟨2⟩QED.** The central projection $P$ is stationary by A66.3, and so is each $P_w$ by short time comparison in A68.1 and iteration. For all sufficiently small $|t|$ the translate $e^{itD_p}Ue^{-itD_1}$ is again unitary between the indicated ranges and has the translated family on a slightly larger common chart by A70.2. Apply ⟨2⟩1 to this pair. Thus $E_q$ is invariant under short times and hence all times.

**⟨1⟩4.** $S_1^*S_1=d_p P$.

> **⟨2⟩1.** Take $v_0=\bar R_p/\sqrt{d_p}:1\to p\bar p$. Then
> $$
>            K(v_0)E_{\bar p}K(v_0)^*=d_p^{-1} S_1^*S_1 .
> $$
>
> **Proof.** In A70.1 (1) with $q=\bar p,w=1$ the normalised rotated vertex is $1_{\bar p}$ by the zigzag. Take the product with the adjoint.
>
> **⟨2⟩2.** $E_{\bar p}$ fixes $K(v_0)^*\Omega$.
>
> **Proof.** The unit occurs once in $p\bar p$ by simplicity and duality. By [A48 §§2–3](charged-heat.md) the unit ground is simple and all other simple punctures have strictly positive bottom energy in the same subtraction. This vector therefore spans the zero-energy space of $H_{p\bar p}$. Step 3 makes the projection scalar there. Its expectation is strictly positive by ⟨2⟩1 and step 2.
>
> **⟨2⟩QED.** Compress ⟨2⟩2 by $K(v_0)$ and apply ⟨2⟩1. The local operator $d_p P-S_1^*S_1$ is supported on $P$ by step 1 and kills $\Omega$. Use separation in A66.3.

**⟨1⟩5.** For every simple $w$,
$$
             \sum_{q,v:w\to pq}\frac{d_q}{d_w}
                     \big(P_w-T_{q,v}T_{q,v}^*\big)=0 .               \tag{2}
$$

**Proof.** The positive dimensions satisfy $\sum_{q,v:w\to pq}d_q=d_p d_w$ by the resolution of $\bar p w$ in A70.1 and multiplicativity. Apply A70.1–2 and step 4 to the second terms, which sum with weights to $\pi_w(S_1^*S_1)=d_p P_w$.

**⟨1⟩QED.** By step 1 each bracket in (2) is a diagonal compression of the positive projection $P_{pq}-E_q$. Hence each compression is zero. Its square root kills every coordinate inclusion, which together span the output. This proves (1). If $p,q$ are present and a summand $w$ of $pq$ were absent, rigidity gives a vertex $q\to\bar p w$. Apply (1) with $\bar p$ in place of $p$ and input $w$ to get $P_{\bar p w}=0$, contradicting presence of $q$. Step 2 and the presence of the unit give the subcategory assertion.

## 2. Localised endomorphisms and the fusion isometries

**Inputs.** Work on the same cut line. Let $\mathfrak A$ be the norm closure of the increasing union of the restricted algebras $M_P(I)=P M(I)$ acting on $G$, over open arcs with closure away from the cut. This family is directed. Write $\pi_q$ for their representations on $G_q$ given by A68.1, extended by norm continuity. For each present simple $p$ choose one unitary endpoint $U_p$ in a fixed bounded interval of the line, with $U_1=1_G$ on $G$ represented by $P$ before restriction. Write $T^p$ for its family. All formulas below use the restrictions to the $G_q$.

**Output A71.2.** The formula
$$
                 \rho_p(A)=U_p^*\pi_p(A)U_p\qquad(A\in\mathfrak A)
$$
defines a locally normal unital injective endomorphism. It is the identity on intervals disjoint from the support interval. A change to another interval gives an equivalent endomorphism through a unitary in any larger common chart containing both supports with clearance. For simple $p,q$ present set $W_{p,q}=T^p_q U_q$ and for each isometric vertex $v:w\to pq$ in the basis of A70.1 put
$$
                 V_v=W_{p,q}^* K(v)^* U_w .
$$
These are local isometries with
$$
            V_v^*V_{v'}=\delta_{v,v'}1_G,\qquad
            \sum_{w,v}V_vV_v^*=1_G,\qquad
            \rho_q\rho_p(A)=\sum_{w,v} V_v\rho_w(A)V_v^*.             \tag{3}
$$
The order of the endomorphisms follows from adding $q$ first.

**⟨1⟩1.** The formulas define localised transportable endomorphisms as stated.

**Proof.** The neutral action on each $G_p$ is faithful on each restricted interval by A68.2 and minimality of $P$. An isometry of norms on the directed union extends isometrically by completion. For $A$ local choose a common chart with clearance around its interval and the endpoint. A70.3 (2) and its proof put $U_p^*\pi_p(A)U_p$ in the restricted algebra of the larger chart. Normality on each interval follows from A68.1. Exterior intertwining gives the identity on disjoint intervals by inner continuity. Use A69.3 in any new interval for $U'_p$. Then $U_p'^* U_p$ is local by polarisation in A70.2 and intertwines the two endomorphisms.

**⟨1⟩2.** $W_{p,q}$ is a unitary onto $G_{pq}$ and $W_{p,q}^*\pi_{pq}(A)W_{p,q}=\rho_q\rho_p(A)$.

**Proof.** Apply §1 to both factors. For local $A$ use the first identity in A70.3 (2) to pass through $T^p_q$, then the definition of $\rho_q$. Use norm continuity for the closure.

**⟨1⟩3.** Each $V_v$ is local.

**Proof.** The product $K(v)W_{p,q}$ is a charge-$w$ endpoint by A70.3 step 2. Take its adjoint times $U_w$ and use polarisation of the neutral square in A70.2 in a common chart.

**⟨1⟩QED.** By §1 all the $w$ in (3) are present. The coordinates $K(v)$ are a unitary decomposition intertwining the neutral actions by A70.1 and A68.1. Use step 2 and the unitaries $U_w$ in this decomposition to obtain (3). Steps 1 and 3 give locality and transport.

**Scope.** Equation (3) gives the categorical list of subrepresentations with all its multiplicities on the vacuum component. Proving that the simple labels give irreducible, mutually inequivalent representations requires a separate intertwiner argument. This does not identify the vacuum projection with the full unit heat space, exclude additional sectors, or assume conformal covariance.
