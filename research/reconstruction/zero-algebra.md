# Do charged zero energies form a condensable algebra?

*19 December 2026. PR71, proposed. The multiplication by simultaneous zero endpoints was proposed by Opus 5.5. The proof below derives its dagger normalisation on the ordered heat spaces.*

## 1. The algebra on an ordered extraction

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category, $\mathcal Z=Z(\mathcal C)$, and use one ordered heat extraction satisfying [PR47.1](neutral-pair.md#1-comparing-the-unit-vacuum-with-a-charged-zero), with common energy subtraction and time. Write $E_p=\ker D_p$ in each physical space $H_p$. The heat bound gives finite multiplicities $m_p=\dim E_p$, and $E_1=\mathbb C\Omega$. Use the reducible channel coordinates $K(v):H_x\to H_y$ for $v:y\to x$ and the standard cups $R_p:1\to\bar p p$, $\bar R_p:1\to p\bar p$ of [A70.1](../charged-spectators.md#1-the-finite-family). Use the simultaneous implementation, small time translates and exchange of [PR2 V4 step 5](vacuum.md#4-the-intrinsic-local-net) and [A70.3](../charged-spectators.md#3-composition-neutral-action-and-exchange). The conjugate and its phase are those of [PR58.2 step 2](order-gap.md#2-the-weighted-count-of-zero-vectors).

**Output PR71.1.** On a fixed proper chart the simultaneous zero endpoints induce a connected commutative special dagger Frobenius algebra $A\in\mathcal Z$ with underlying object $\bigoplus_p m_p p$. If $\eta:1\to A$ and $m:A\otimes A\to A$ are its unit and product with $\eta^*\eta=1$, then
$$
              mm^*=d_A1_A,\qquad d_A=\sum_p d_p m_p.
$$
In particular $A$ is separable, its twist is trivial, and $d_A$ is the weighted count in PR58.2. The construction permits absent physical spaces and charged zeros.

**⟨1⟩1.** For simple $p$ and $\xi\in E_p$ let $U^\xi_q:H_q\to H_{pq}$ be the family with $U^\xi_1\Omega=\xi$ from PR47.1, extended linearly in $\xi$. It satisfies
$$
 (U^\xi_q)^*U^{\xi'}_q=\langle\xi,\xi'\rangle 1_{H_q},\qquad
 e^{itD_{pq}}U^\xi_q=U^\xi_q e^{itD_q}\quad(t\in\mathbb R).
 \tag{1}
$$
Its conjugate is $U_w^{J_p\xi}$, with $J_p:E_p\to E_{\bar p}$ the antiunitary of PR58.2 step 2.

> **⟨2⟩1.** The family and its conjugate are determined by $\xi$ in the chart, independently of placement. The first equation of (1) holds.
>
> **Proof.** PR47.1 gives each unit column and its independence of placement. Its construction on $N(I)\Omega$ is linear in $\xi$. PR2 V4 step 5 substep 3 gives uniqueness and linearity of the simultaneous family. Polarise the isometry of PR47.1 on each incoming space.
>
> **⟨2⟩2.** The second equation of (1) holds for each real $t$.
>
> **Proof.** Use an inner support with positive clearance in the chart. For sufficiently small $|t|$ the actual simultaneous translates are implemented in a larger inner arc by PR2 V4 step 5. Their unit output on $\Omega$ is $e^{itD_p}\xi=\xi$. V4 step 5 substep 3 identifies the translated family with the original on all incoming and outgoing spaces, as in PR58.2 step 2 substep 3. Iterate by the group law.
>
> **⟨2⟩QED.** The two equations are ⟨2⟩1–2. The conjugate has the zero vacuum output $J_p\xi$ by PR58.2 step 2, so the same uniqueness identifies it with $U^{J_p\xi}$.

**⟨1⟩2.** The maps $\mu_{p,q}(\xi,\zeta)=U^\xi_q\zeta$ define a natural product $E_p\otimes E_q\to E_{pq}$, isometric for simple $p,q$. For general central objects the product uses direct sums over simple resolutions. It is associative, unital with unit $\Omega$, and obeys
$$
              \mu_{q,p}(\zeta,\xi)=K(c_{q,p})\mu_{p,q}(\xi,\zeta).
 \tag{2}
$$

> **⟨2⟩1.** The maps have image in $E_{pq}$ and preserve inner products when $p,q$ are simple.
>
> **Proof.** Apply the time equality of (1) to $\zeta\in E_q$. Compute the inner product of two products by the first equality of (1).
>
> **⟨2⟩2.** The product is natural in both variables and associative.
>
> **Proof.** The incoming arrow identity is A70.1, and the added charge arrow identity follows by precomposing the coupon as in A70.3 step 2. Hence the direct sums are independent of their resolutions and natural for arbitrary central arrows. In particular for simple $p,q,w$ and a channel $v:w\to pq$, the family of $K(v)\mu_{p,q}(\xi,\zeta)$ has component
> $$
> K(v\otimes 1_r)U^\xi_{qr}U^\zeta_r:H_r\longrightarrow H_{wr}.
> $$
> A70.3 step 2 gives the simultaneous implementation of this product with unit vacuum output $K(v)\mu_{p,q}(\xi,\zeta)$, and V4 step 5 identifies the family. Resolve $pq$ or $qr$ in a product of three endpoints and use this identity on each channel. Both parenthesisations give $U^\xi_{qr}U^\zeta_r\chi$ for $\chi\in E_r$ in coherent tensor coordinates.
>
> **⟨2⟩QED.** The unit endpoint for $\Omega$ is the identity by uniqueness. Place the $p$ endpoint to the left of the $q$ endpoint inside the chart and use A70.3 (3) on the unit input. Their independence of placement from step 1 gives (2). Combine with ⟨2⟩1–2.

**⟨1⟩3.** The product is represented by a connected commutative unital algebra $(A,m,\eta)$. Its multiplication uses the identifications
$$
 \Lambda_p:\operatorname{Hom}_{\mathcal Z}(p,A)\longrightarrow E_p,
 \qquad \Lambda_p(i)=\sqrt{d_p}\,\xi_i,
 \tag{3}
$$
where $\xi_i$ runs through an orthonormal basis of $E_p$ and $i:p\to A$ through the corresponding orthogonal isometric inclusions.

**Proof.** Take $A=\bigoplus_p m_p p$ and extend (3) to $\Lambda_x$ for every central object $x$ by simple resolutions. The arrow maps on both sides are linear precomposition, so the extensions are natural. Define $m$ on each summand $i\otimes j$ of $A\otimes A$ by $\Lambda_{pq}(m(i\otimes j))=\mu_{p,q}(\Lambda_p(i),\Lambda_q(j))$. Naturality gives the same formula on arbitrary arrows into $A$. Take $\eta$ to be the inclusion corresponding to $\Omega$ at $p=1$. Evaluate the unit, associativity and commutativity identities on the summand inclusions and use step 2, with (2) giving $mc_{A,A}=m$. The single unit summand is connectedness.

**⟨1⟩4.** For each inclusion $i:p\to A$ of (3) put $i^{\sharp}=\Lambda_{\bar p}^{-1}(\sqrt{d_p}J_p\xi_i)$, and write $L_f=m(f\otimes1_A)$ for any arrow $f:x\to A$. Then
$$
        L_i^*=(1_p\otimes L_{i^{\sharp}})(\bar R_p\otimes1_A).
 \tag{4}
$$

> **⟨2⟩1.** Fix inclusions $j:q\to A$, $k:w\to A$ of (3) and an isometric channel $v:w\to pq$. Set $h_v=(1_{\bar p}\otimes v^*)(R_p\otimes1_q)$ and $a=\langle\xi_k,K(v)U_q^{\xi_i}\xi_j\rangle$. The two coefficients below are scalars on their simple sources:
> $$
> k^*m(i\otimes j)v=\sqrt{d_pd_q/d_w}\,a,
> \qquad
> j^*m(i^\sharp\otimes k)h_v=\sqrt{d_pd_w/d_q}\,\overline a.
> $$
>
> **Proof.** Use step 3 and the first coefficient is immediate. The adjoint formula of A70.1 (1) on the simultaneous physical families is $(K(v)U_q^{\xi_i})^*=K(h_v)U_w^{J_p\xi_i}$, since its two dimension factors cancel. Take its coefficient between $\xi_j$ and $\xi_k$, then use step 3 to obtain the second scalar.
>
> **⟨2⟩2.** The two sides of (4) agree after precomposing by $k$ and postcomposing by $v^*(1_p\otimes j^*)$.
>
> **Proof.** Put $B=j^*m(i^\sharp\otimes k):\bar p w\to q$. The right side in this channel is $v^*(1_p\otimes B)(\bar R_p\otimes1_w)$. By the conjugate equations, $v^*=(\bar R_p^*\otimes1_w)(1_p\otimes h_v)$, the inverse bend of A70.1 step 2 substep 2. The channel is therefore the left partial trace over $\bar p$ of $h_vB$, with trace $\operatorname{Tr}_q(Bh_v)$ by spherical partial trace and cyclicity in [A1 §1 (P)](../annulus-lattice.md#1-setting). The scalar on $w$ is $d_q/d_w$ times the second coefficient in ⟨2⟩1. This equals the conjugate of the first coefficient, which is the left side in this channel.
>
> **⟨2⟩QED.** The $k$ resolve the domain $A$, and the $(1_p\otimes j)v$ resolve $p\otimes A$. Apply ⟨2⟩2 on these resolutions to get (4).

**⟨1⟩5.** The adjoint $m^*$ is an $A$-bimodule map and $mm^*=d_A1_A$.

> **⟨2⟩1.** The two Frobenius identities hold.
>
> **Proof.** Associativity gives $L_{i^\sharp}(1_{\bar p}\otimes m)=m(L_{i^\sharp}\otimes1_A)$. Thus (4) gives $L_i^*m=(1_p\otimes m)(L_i^*\otimes1_A)$. Since $L_i^*=(i^*\otimes1_A)m^*$, summing over the first-leg inclusions gives $m^*m=(1_A\otimes m)(m^*\otimes1_A)$. Taking adjoints gives $m^*m=(m\otimes1_A)(1_A\otimes m^*)$. These equations are right and left $A$-linearity.
>
> **⟨2⟩2.** The scalar of $mm^*$ is $d_A$.
>
> **Proof.** The product $mm^*$ is right $A$-linear by ⟨2⟩1 and associativity, so it is determined by $mm^*\eta$ by precomposing the right-linearity equality with $\eta\otimes1_A$. Connectedness implies $mm^*\eta$ is a scalar times $\eta$. Its coefficient is $\|m^*\eta\|^2$. By (4) and the unit law, $(i^*\otimes1_A)m^*\eta=(1_p\otimes i^\sharp)\bar R_p$. Here $i^\sharp$ is isometric by (3) and antiunitarity of $J_p$. The first-leg resolution gives $\|m^*\eta\|^2=\sum_i\|\bar R_{p_i}\|^2=\sum_p d_p m_p$.
>
> **⟨2⟩QED.** Apply ⟨2⟩1–2. In particular $m^*/d_A$ is a bimodule section of $m$.

**⟨1⟩QED.** Steps 3–5 give the connected commutative special dagger Frobenius algebra. In the Q-system convention of [L75 §1](../categorical-full.md#1-inputs-and-conclusions) the structure maps are $w=d_A^{1/4}\eta$ and $x=d_A^{-1/4}m^*$. Each summand has trivial twist by PR58.2 step 2, and the dimension in step 5 is its weighted zero count.

## 2. A categorical entropy threshold and fewer puncture measurements

**Inputs.** Use the sequence hypotheses of [PR58.1](order-gap.md#1-one-fixed-pair-of-windows), including the uniform simple unit gap and a further PR47.1 extraction along every size sequence. In particular one may use the pre-gap estimates of [PR47.4](neutral-pair.md#4-a-criterion-beyond-reflected-bonds), or the reflected preliminaries of [PR48 §§2–3](neutral-tests.md#2-a-criterion-in-the-reflection-setting). For a fixed separated pair of windows let $f_n(I)$ be the order of the unit vector state in PR58.1. Use [DMNO Proposition 4.8, Remark 4.9(ii), p. 17](https://arxiv.org/pdf/1009.2117v2#page=17) for the canonical Lagrangian algebra of the centre, [DMNO Corollary 3.32, p. 15](https://arxiv.org/pdf/1009.2117v2#page=15) for the bound on algebra dimensions, and [DMNO Remark 3.4, p. 7](https://arxiv.org/pdf/1009.2117v2#page=7) and [CGGH Theorem 3.2, p. 11](https://arxiv.org/pdf/2211.12790#page=11) for the Q-system structure of connected étale algebras in a unitary category.

**Output PR71.2.** Let $a_{\mathcal C}$ be the least dimension of a nonunit connected commutative Q-system of $\mathcal Z$. On each extraction the weighted zero count is an algebra dimension. A single fixed separated pair with $\limsup_n f_n(I)<\log a_{\mathcal C}$ certifies the joint gap. Also, suppose $P$ is a set of nonunit simple labels meeting the support of every nonunit connected commutative Q-system of $\mathcal Z$. Then the joint gap is equivalent to $\liminf_n e_{p,n}>0$ for every $p\in P$, with $e_{p,n}$ the bottom of the common scaled energy in puncture $p$ and $+\infty$ for an empty puncture.

**⟨1⟩1.** The threshold $a_{\mathcal C}$ is defined and the set of allowable dimensions is finite.

**Proof.** The canonical algebra of $Z(\mathcal C)$ has dimension $\dim\mathcal C>1$ by DMNO Proposition 4.8 and Remark 4.9(ii). DMNO Remark 3.4 and CGGH Theorem 3.2 make it a Q-system by an algebra isomorphism, which preserves commutativity. For any connected commutative Q-system the local module category has dimension $(\dim\mathcal C)^2/d_A^2\ge1$ by DMNO Corollary 3.32. Therefore $d_A\le\dim\mathcal C$. There are finitely many labels and each multiplicity is an integer at most $\dim\mathcal C/d_p$.

**⟨1⟩2.** Whenever the joint gap fails, some further extraction has a nonunit algebra from §1 and yields $\liminf_n f_n(I)\ge\log a_{\mathcal C}$.

**Proof.** A sequence of second energies tending to zero has a subsequence in one nonunit puncture by the uniform simple unit gap and finiteness of the labels. On a further ordered extraction that puncture has a zero vector. By §1 the algebra is nonunit. Its dimension equals the count in PR58.2, which bounds the order below on this extraction. Use step 1 to bound the count by $a_{\mathcal C}$ from below.

**⟨1⟩3.** On the same extraction $e_{p,n}\to0$ for some $p\in P$.

**Proof.** By the hypothesis on $P$ some $p\in P$ occurs in the nonunit algebra of step 2. Section 1 identifies its multiplicity with $\dim E_p$. Ordered energy convergence then gives the assertion.

**⟨1⟩QED.** Step 2 proves the strict entropy test, and step 3 proves sufficiency of the bottom tests. A uniform joint gap bounds each nonunit bottom from below, proving their necessity. With the joint heat growth and preparation hypotheses, [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) guarantees a sufficiently small fixed pair passing the entropy test if the joint gap holds, and [PR59.3](order-quantization.md#3-survival-on-the-full-schedule) then supplies the upper bounds on all charged bottoms.

## 3. Haagerup and an improvement for a pointed input

**Inputs.** Use §§1–2 and the categorical part of [HJ29 Proposition 4.1(1)](../haagerup-extensions.md#4-relative-classification-for-the-haagerup-input). For the pointed comparison use the untwisted category $\mathrm{Vec}_{\mathbb Z_5}$. In its centre the simple labels are pairs $(g,\chi)$ of a degree and a character of $\mathbb Z_5$, as the half-braiding on each simple degree is scalar and multiplicative. Their tensor product is componentwise, and every simple has dimension one.

**Output PR71.3.** For $\mathcal H_3$, the only possible weighted zero counts are $1,u,3u$ with $u=2+3d_\rho$, $d_\rho=(3+\sqrt{13})/2$. Whenever a nonunit zero occurs, the zero-energy space in puncture $b$ has dimension one. Thus the joint gap is equivalent to positivity of $\liminf_n e_{b,n}$. The strict entropy threshold is $\log u$. For $\mathrm{Vec}_{\mathbb Z_5}$ a nonunit zero forces weighted count $5$, so the entropy threshold can be increased from $\log3$ in PR58.2 to $\log5$.

**⟨1⟩1.** The Haagerup conclusions follow from the five algebras of HJ29.

**Proof.** HJ29 lists the unit, $1\oplus b$ of dimension $u$, and three algebras of dimension $3u$, each containing $b$ once. Apply §1 to the multiplicities and §2 to $P=\{b\}$. This only uses the categorical classification. The dimension $d_b=u-1$ is the smallest nonunit twist-one dimension, and $b$ is self-dual because it is the only twist-one label of that dimension. Hence $\log u$ already occurs in PR58.2 for this category.

**⟨1⟩2.** The pointed conclusion follows from closure of the zero spaces under the product.

**Proof.** For a nonunit simple zero label $p$, its powers have nonzero zero space by the isometries of §1 step 2, which in the pointed centre have a simple output. The first five powers are all distinct. Thus the count is at least $5$, and §2 step 1 bounds the count by $\dim\mathrm{Vec}_{\mathbb Z_5}=5$. PR58.2 gives the strict test at $\log5$. The old threshold is $\log3$, since each nonidentity label has a distinct dual and dimension one, and nonidentity twist-one labels occur among pure characters.

**⟨1⟩QED.** Combine steps 1–2. These are restrictions on extractions and gap tests for a supplied interaction.

**Open.** The categorical threshold minimises over available algebra objects. The argument gives a lower bound for order and does not realise each algebra by a fixed interaction or identify the order at a fixed pair below the saturation value of PR58.4.
