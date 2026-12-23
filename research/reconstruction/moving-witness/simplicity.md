# What does a positive definite rule give at one size, and what does it not give?

*PR159, second part (PR159.4–PR159.6) · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md) · [Moving witnesses](witnesses.md)*

**Question.** Let a local gate equal its own quarter turn and be positive definite. Is the joint top of its transfer simple? Does this survive repeated doubling?

**Answer.** At each finite size the top is simple and lies in the unit puncture (PR159.4). This says nothing uniform. For every nontrivial unitary fusion category some positive definite rules flow to a constant record with charged ground states (PR159.5). A bound on the second eigenvalue at one size extends to all later sizes only with a further comparison of sizes (PR159.6). That last statement is bookkeeping, and its hypotheses are supplied.

Notation, classes and the joint test are those of [§1 of the first part](witnesses.md#1-two-classes-of-closed-data).

## 1. The top at one size

**Inputs.** $\mathcal C$ is a nontrivial unitary fusion category. $u$ is symmetrically self-dual with standard cup $R:1\to uu$, $(R^*\otimes1_u)(1_u\otimes R)=1_u$, $R^*R=d_u$, and $uu$ generates $\mathcal C$. $u$ need not be simple. $S$ is the quarter turn of [A24.1](../../turned-strip.md#1-the-cut),
$$
 S(T)=(1_{uu}\otimes R^*)(1_u\otimes T\otimes1_u)(R\otimes1_{uu}),\qquad S^{-1}(T)=(R^*\otimes1_{uu})(1_u\otimes T\otimes1_u)(1_{uu}\otimes R).
$$
$F\in\operatorname{End}(uu)$ is positive definite with $S(F)=F$. $n\ge2$ is even. For $z=(a,e)\in Z(\mathcal C)$, not necessarily simple, with crossings $e_B:aB\to Ba$, $T_{z,n}=\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$ acts on $\operatorname{Hom}(a,u^{2n})$. As in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), $\mathsf A$ is the product of $F$ on the pairs $(1,2),(3,4),\dots,(2n-1,2n)$ and $\mathsf B$ that on $(2,3),\dots,(2n,1)$. In this section $\operatorname{Tr}$ of a morphism is the categorical trace of [A1 §1](../../annulus-lattice.md#1-setting), and $\|\cdot\|$ on morphisms is its Hilbert–Schmidt norm. This is not the operator trace of a transfer, which is meant by $\operatorname{Tr}$ in all other sections.

**Output PR159.4.** *The largest eigenvalue of $T_n=\bigoplus_pT_{p,n}$ is simple and is an eigenvalue of $T_{1,n}$. No lower bound on its distance to the rest is given that is uniform in $n$ or in $F$.*

Put $V=u^{\otimes n}$. On $V$ let $A$ be the product of $F$ on $(1,2),\dots,(n-1,n)$ and $B$ that on $(2,3),\dots,(n-2,n-1)$, with $B=1$ for $n=2$. $c,c'$ denote simple subobjects of $uu$, and $c=1$ is one of them. An element $s\in\operatorname{Hom}(cu,u)$ acts on the first strand of $V$, and $s'\in\operatorname{Hom}(uc',u)$ on the last.

**⟨1⟩1.** *Form of the transfer.* There is a unitary $\operatorname{Hom}(a,u^{2n})\cong\operatorname{Hom}(Va,V)$, natural in $z$, that takes $T_{z,n}$ to
$$
 T_z(\Psi)=\sum_jV_j\,(1_{c_j}\otimes\Psi\otimes1_{c'_j})\,\hat e_j^*\,(V_j^*\otimes1_a),\qquad\hat e_j=1_{c_jV}\otimes e_{c'_j},\quad V_j:c_jVc'_j\to V. \tag{9}
$$
The $V_j$ do not depend on $z$. For fixed $c,c'$ those of this type span all maps $A^{1/2}B\,(s\otimes1\otimes s')\,(1_c\otimes A^{1/2}\otimes1_{c'})$.

> **⟨2⟩1.** The unitary is that of [PR103.1 ⟨1⟩1](../branching-turn.md#1-two-cuts-and-a-positive-eigenmatrix). For $G\in\operatorname{End}(uu)$ with $G=G^\vee$ it takes $G$ on a pair inside the second half to $\Psi\mapsto G\Psi$, on the reflected pair of the first half to $\Psi\mapsto\Psi(G\otimes1_a)$, on $(n,n+1)$ to $\Phi_L$ and on $(2n,1)$ to $\Phi_R$, where
> $$
>  \Phi_L(\Psi)=J^*(S(G)\otimes\Psi)(J\otimes1_a),\qquad \Phi_R(\Psi)=j^*(\Psi\otimes S(G))(1_V\otimes e_{uu}^*)(j\otimes1_a),
> $$
> $J=1_u\otimes R\otimes1:V\to uuV$ and $j=1\otimes R\otimes1_u:V\to Vuu$.
>
> **Proof.** That step uses only $T=T^\vee$ and holds for halves of at least two strands. Its other tests are not used in it.
>
> **⟨2⟩2.** $F^\vee=F$, $(F^{1/2})^\vee=F^{1/2}$, and the layers become $\Psi\mapsto A^{1/2}\Psi(A^{1/2}\otimes1_a)$ for $\mathsf A^{1/2}$ and $\Psi\mapsto B\,\Phi_L\Phi_R(\Psi)\,(B\otimes1_a)$ for $\mathsf B$, with $G=F$ in $\Phi_L,\Phi_R$.
>
> **Proof.** $S^2(F)=F^\vee$ by [PR20.1 step 4](../cut-bonds.md). The transpose is a star-preserving anti-automorphism. As $n$ is even, both pairs between the halves belong to $\mathsf B$, and the reflection $i\mapsto n+1-i$ of the half preserves the pairs of $A$ and those of $B$.
>
> **⟨2⟩3.** Let $F=\sum_kt_kt_k^*$ with $t_k:c_k\to uu$, orthogonal eigenvectors scaled by $F^{1/2}$. Then
> $$
>  \Phi_L(\Psi)=\sum_ks_k(1_{c_k}\otimes\Psi)(s_k^*\otimes1_a),\qquad \Phi_R(\Psi)=\sum_ks'_k(\Psi\otimes1_{c_k})(1_V\otimes e_{c_k}^*)(s'^*_k\otimes1_a)
> $$
> with $s_k=(1_u\otimes R^*)(t_k\otimes1_u)$ on the first and $s'_k=(R^*\otimes1_u)(1_u\otimes t_k)$ on the last strand.
>
> **Proof.** Insert $S(F)=F$. For $\Phi_R$ use naturality, $(1_a\otimes t_k^*)e_{uu}^*=e_{c_k}^*(t_k^*\otimes1_a)$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Compose. $A^{1/2}\otimes1_a$ passes through $1_V\otimes e_{c'}^*$. $F$ is positive definite, so the $t_k$ from a fixed $c$ span $\operatorname{Hom}(c,uu)$. By the zigzags $t\mapsto s$ and $t\mapsto s'$ are bijections onto $\operatorname{Hom}(cu,u)$ and $\operatorname{Hom}(uc',u)$. The indices of $s_k$ and $s'_l$ are independent.

**⟨1⟩2.** *Comparison with the unit puncture.* Let $0\ne\Psi\in\operatorname{Hom}(Va,V)$, $\Psi=HU$ with $H=(\Psi\Psi^*)^{1/2}$ and $U$ the partial isometry with $UU^*$ the support of $H$. Put $|\Psi|=U^*HU\in\operatorname{End}(Va)$ and
$$
 M_j=H^{1/2}V_j(1\otimes H^{1/2}\otimes1),\qquad N_j=H^{1/2}U(V_j\otimes1_a)\hat e_j(1\otimes U^*H^{1/2}\otimes1).
$$
Then $\langle\Psi,T_z\Psi\rangle=\sum_j\operatorname{Tr}M_jN_j^*$, and with $\Lambda_*=\max_r\|T_{r,n}\|$ over simple $r$
$$
 \sum_j\|M_j\|^2=\langle H,T_1H\rangle\le\|T_1\|\,\|\Psi\|^2,\qquad \sum_j\|N_j\|^2=\langle|\Psi|,\widetilde T|\Psi|\rangle\le\Lambda_*\|\Psi\|^2, \tag{10}
$$
$$
 \widetilde T(Y)=\sum_j(V_j\otimes1_a)\hat e_j(1\otimes Y\otimes1)\hat e_j^*(V_j^*\otimes1_a)\qquad(Y\in\operatorname{End}(Va)).
$$

> **⟨2⟩1.** The three identities hold, and $\|H\|=\||\Psi|\|=\|\Psi\|$.
>
> **Proof.** Insert $\Psi=HU$ and $|\Psi|=U^*HU$ and use cyclicity of the trace.
>
> **⟨2⟩2.** $\widetilde T$ is self-adjoint with $\|\widetilde T\|\le\Lambda_*$.
>
> **Proof.** Let $\bar z=(\bar a,\bar e)$ and let $\bar R_a^*:a\bar a\to1$ be the evaluation, a morphism of $Z(\mathcal C)$. For $Y\in\operatorname{End}(Va)$ put $Y'=(1_V\otimes\bar R_a^*)(Y\otimes1_{\bar a})\in\operatorname{Hom}(Va\bar a,V)$. By (P) of A1 §1 this is a unitary. The crossing of $z\bar z$ is $(e_{c'}\otimes1)(1\otimes\bar e_{c'})$, and centrality of $\bar R_a^*$ gives $(\bar R_a^*\otimes1_{c'})(1_a\otimes\bar e_{c'}^*)=(1_{c'}\otimes\bar R_a^*)(e_{c'}\otimes1_{\bar a})$. Insert this in (9) for $z\bar z$ at $Y'$. The result is $(\widetilde TY)'=T_{z\bar z}(Y')$. Finally $z\bar z$ is a finite orthogonal direct sum of simple $r$, and $T_{z\bar z}$ is the corresponding sum of $T_r\ge0$ by naturality in $z$.
>
> **⟨2⟩3. QED.** Steps ⟨2⟩1–2.

**⟨1⟩3.** $\Lambda_*=\|T_1\|$. If $T_p\Psi=\Lambda_*\Psi\ne0$, then $T_1H=\Lambda_*H$, $\widetilde T|\Psi|=\Lambda_*|\Psi|$ and $M_j=N_j$ for all $j$.

**Proof.** Let $p$ attain $\Lambda_*>0$ with eigenvector $\Psi$. By ⟨1⟩2 and Cauchy–Schwarz $\Lambda_*\|\Psi\|^2\le(\|T_1\|\Lambda_*)^{1/2}\|\Psi\|^2$. So $\Lambda_*\le\|T_1\|\le\Lambda_*$, and all inequalities are equalities. A self-adjoint operator attains its norm bound as an expectation only on the corresponding eigenspace. Equality in Cauchy–Schwarz with a real positive value and equal norms gives $M_j=N_j$.

**⟨1⟩4.** *Propagation.* (a) Let $W:V\to Va$ satisfy $(AB\otimes1_a)W=WAB$ and $(s\otimes1)(1_c\otimes W)=W(s\otimes1)$ for all $c$ and all $s\in\operatorname{Hom}(cu,u)$. Then $W=1_V\otimes\vartheta$ with $\vartheta:1\to a$. (b) Let $\mathcal Q\subset V$ be a subobject with $AB\mathcal Q=\mathcal Q$ and $(s\otimes1)(c\otimes\mathcal Q)\subset\mathcal Q$ for all $c$ and $s$. Then $\mathcal Q=0$ or $\mathcal Q=V$.

> **⟨2⟩1.** Let $X$ be an object. (a′) If $g:uX\to uXa$ satisfies $(s\otimes1)(1_c\otimes g)=g(s\otimes1)$ for all $c$ and $s$, then $g=1_u\otimes g'$. (b′) If $\mathcal Z\subset uX$ satisfies $(s\otimes1)(c\otimes\mathcal Z)\subset\mathcal Z$ for all $c$ and $s$, then $\mathcal Z=u\otimes\mathcal Z'$ with $\mathcal Z'\subset X$.
>
> **Proof.** Summing over the simple summands $c$ of $uu$ one may take $s_0=1_u\otimes R^*:(uu)u\to u$. In (a′) compose the identity for $s_0$ on the right with $1_u\otimes R\otimes1_X$. This gives $d_u\,g=1_u\otimes(R^*\otimes1)(1_u\otimes g)(R\otimes1_X)$. In (b′) let $j:\mathcal Z\to uX$ be the inclusion and $\mathcal Z'$ the image of $m=(R^*\otimes1_X)(1_u\otimes j):u\mathcal Z\to X$. The hypothesis for $s_0$ says $u\otimes\mathcal Z'\subset\mathcal Z$. By a zigzag $j=(1_u\otimes m)(R\otimes1_{\mathcal Z})$, so $\mathcal Z\subset u\otimes\mathcal Z'$.
>
> **⟨2⟩2.** For $t\in\operatorname{Hom}(c,uu)$ put $\sigma_t=(R^*\otimes1_u)(1_u\otimes F)(t\otimes1_u)$. Then $t\mapsto\sigma_t$ is a bijection onto $\operatorname{Hom}(cu,u)$.
>
> **Proof.** $(\sigma_t\otimes1_u)(1_c\otimes R)=S^{-1}(F)\,t=Ft$. The left side is a bijective bend of $\sigma_t$, and $F$ is invertible.
>
> **⟨2⟩3.** *One strand, case (a).* Put $W_B=(B\otimes1_a)WB^{-1}$. Then $(B\otimes1_a)W=W_BB$ and $(A\otimes1_a)W_B=WA$. Suppose $1\le i<n$ and $W=1_{u^i}\otimes g$, $W_B=1_{u^i}\otimes g_B$. Then $g$ and $g_B$ have the form $1_u\otimes(\cdot)$.
>
> **Proof.** The second relation is $(AB\otimes1)W=WAB$. Exactly one layer $L\in\{A,B\}$ contains the pair $(i,i+1)$, namely $A$ for odd $i$ and $B$ for even $i$. Its relation reads $(L\otimes1_a)(1_{u^i}\otimes h)=(1_{u^i}\otimes h')L$ with $\{h,h'\}=\{g,g_B\}$. Write $L=L_<\,F_{i,i+1}\,L_>$ with $L_<$ on strands before $i$ and $L_>$ on strands after $i+1$, and cancel $L_<$. Tensor with $1_u$ on the left of strand $i$, compose with $t$ below and $R^*$ above on this strand and strand $i$. This gives $(L_>\sigma_t\otimes1_a)(1_c\otimes h)=h'L_>\sigma_t$ on $c\otimes u^{n-i}$, for all $c,t$. By ⟨2⟩2 every $s\in\operatorname{Hom}(cu,u)$ may replace $\sigma_t$. For $c=1$, $s=1_u$ it reads $(L_>\otimes1)h=h'L_>$. Insert this on the right and cancel $L_>$, which commutes with $s$. So $(s\otimes1)(1_c\otimes h)=h(s\otimes1)$, and $h=1_u\otimes h_1$ by ⟨2⟩1(a′). Then $h'=(L_>\otimes1)hL_>^{-1}$ has this form too, since $L_>$ does not act on strand $i+1$.
>
> **⟨2⟩4.** *One strand, case (b).* Put $\mathcal Q_B=B\mathcal Q$, so $A\mathcal Q_B=\mathcal Q$. Suppose $1\le i<n$, $\mathcal Q=u^i\otimes\mathcal G$ and $\mathcal Q_B=u^i\otimes\mathcal G_B$. Then $\mathcal G$ and $\mathcal G_B$ have the form $u\otimes(\cdot)$.
>
> **Proof.** With $L$ as in ⟨2⟩3, $L(u^i\otimes\mathcal H)=u^i\otimes\mathcal H'$ and $\{\mathcal H,\mathcal H'\}=\{\mathcal G,\mathcal G_B\}$. Cancel $L_<$, which preserves $u^{i-1}\otimes(\cdot)$. So $F_{i,i+1}L_>(u\otimes\mathcal H)=u\otimes\mathcal H'$. As in ⟨2⟩3, $L_>(s\otimes1)(c\otimes\mathcal H)\subset\mathcal H'$ for all $c$ and $s$. For $s=1_u$ this is $L_>\mathcal H\subset\mathcal H'$, and the dimensions agree because $F_{i,i+1}L_>$ is invertible. So $\mathcal H'=L_>\mathcal H$ and $(s\otimes1)(c\otimes\mathcal H)\subset\mathcal H$. By ⟨2⟩1(b′) $\mathcal H=u\otimes\mathcal H_1$, and $\mathcal H'=u\otimes L_>\mathcal H_1$.
>
> **⟨2⟩5. QED.**
>
> **Proof.** By ⟨2⟩1 $W=1_u\otimes g$ and $\mathcal Q=u\otimes\mathcal G$. $B$ does not act on the first strand, so $W_B$ and $\mathcal Q_B$ have this form too. Apply ⟨2⟩3 or ⟨2⟩4 for $i=1,\dots,n-1$. In (b) the result is $\mathcal Q=V\otimes\mathcal Z_0$ with $\mathcal Z_0\subset1$.

**⟨1⟩5.** The top eigenspace of $T_1$ on $\operatorname{End}(V)$ is spanned by one positive definite element.

> **⟨2⟩1.** Let $H\ge0$, $H\ne0$, $T_1H=\|T_1\|H$. Then $H$ is positive definite.
>
> **Proof.** $\|T_1\|>0$. Let $q$ be the support projection of $H$ and $\mathcal Q\subset V$ its image. In (9) with $a=1$ every summand of $T_1H$ is positive and supported under $q$, so $V_j(1\otimes q\otimes1)=qV_j(1\otimes q\otimes1)$. This is linear in $V_j$. Take $c'=1$, $s'=1_u$ and put $\mathcal Q'=A^{1/2}\mathcal Q$. Then $AB(s\otimes1)(c\otimes\mathcal Q')\subset\mathcal Q'$ for all $c,s$. For $c=1$, $s=1_u$ and by dimensions $AB\mathcal Q'=\mathcal Q'$. Cancel $AB$. By ⟨1⟩4(b) $\mathcal Q'=V$, so $q=1$.
>
> **⟨2⟩2.** A nonzero self-adjoint $\Psi$ in the top eigenspace is positive definite or negative definite.
>
> **Proof.** By (9) $T_1$ preserves the positive cone, so $\langle\Psi,T_1\Psi\rangle\le\langle|\Psi|,T_1|\Psi|\rangle$. Hence $|\Psi|$ and $\Psi_\pm=\frac12(|\Psi|\pm\Psi)$ lie in the top eigenspace. Each of $\Psi_\pm$ is zero or positive definite by ⟨2⟩1. As $\Psi_+\Psi_-=0$, one of them is zero.
>
> **⟨2⟩3. QED.**
>
> **Proof.** $T_1$ commutes with the adjoint, so self-adjoint elements span the eigenspace. If $H_1>0$ and $H_2$ in it were linearly independent and self-adjoint, $H_2-tH_1$ would be nonzero and singular for some real $t$, against ⟨2⟩2.

**⟨1⟩6.** Let $T_p\Psi=\Lambda_*\Psi\ne0$ with $p$ simple. Then $UU^*=1_V$ and
$$
 (V_j\otimes1_a)\,\hat e_j\,(1\otimes U^*\otimes1)=U^*V_j\qquad\text{for all }j. \tag{11}
$$

**Proof.** By ⟨1⟩3 and ⟨1⟩5 $H$ is positive definite, so $UU^*=1$. Cancel $H^{1/2}$ on both sides of $M_j=N_j$. This gives $V_j=U(V_j\otimes1_a)\hat e_j(1\otimes U^*\otimes1)$. Compress $\widetilde T|\Psi|=\Lambda_*|\Psi|$ by $1-U^*U$ on both sides. The right side vanishes, and every summand on the left is positive. So $(1-U^*U)(V_j\otimes1_a)\hat e_j(1\otimes U^*H^{1/2}\otimes1)=0$, and $H^{1/2}$ cancels. Add $U^*$ times the previous identity.

**⟨1⟩7.** $p=1$.

> **⟨2⟩1.** $U^*=1_V\otimes\vartheta$ with $\vartheta:1\to a$ and $\vartheta^*\vartheta=1$.
>
> **Proof.** (11) is linear in $V_j$, so it holds for all maps in ⟨1⟩1. Take $c'=1$, $s'=1_u$ and put $W=(A^{1/2}\otimes1_a)U^*A^{-1/2}$. Then $(AB(s\otimes1)\otimes1_a)(1_c\otimes W)=WAB(s\otimes1)$ for all $c,s$. For $c=1$, $s=1_u$ this is $(AB\otimes1_a)W=WAB$. Insert it and cancel $AB\otimes1_a$. By ⟨1⟩4(a) $W=1_V\otimes\vartheta$, and then $U^*=1_V\otimes\vartheta$. Use $UU^*=1$.
>
> **⟨2⟩2.** $e_{c'}(\vartheta\otimes1_{c'})=1_{c'}\otimes\vartheta$ for every simple $c'\subset uu$.
>
> **Proof.** Take $c=1$, $s=1_u$ in (11), and any $s'$. Cancel $A^{1/2}B$ on the left and $A^{1/2}$ on the right. With $\delta=e_{c'}(\vartheta\otimes1_{c'})-1_{c'}\otimes\vartheta:c'\to c'a$ this gives $(s'\otimes1_a)(1_u\otimes\delta)=0$ for all $s'\in\operatorname{Hom}(uc',u)$. Bend the first strand. Then $(y\otimes1_a)\delta=0$ for all $y\in\operatorname{Hom}(c',uu)$. Take $y$ isometric.
>
> **⟨2⟩3. QED.**
>
> **Proof.** By naturality and multiplicativity of $e$ the identity of ⟨2⟩2 holds for subobjects of powers of $uu$, hence for all objects. So $\vartheta$ is a nonzero morphism $1\to p$ in $Z(\mathcal C)$, and $p$ is simple.

**⟨1⟩8. QED.**

**Proof.** By ⟨1⟩3 and ⟨1⟩7 the value $\Lambda_*$ occurs only for $p=1$. By ⟨1⟩5 it is simple there.

**Relation to PR103.** [PR103](../branching-turn.md) proves the analogue for the sum of equal Hamiltonian bonds under its three tests (1), by a sum of squares. It notes that a control with finite-size separation fails the scaled gap. PR159.4 concerns the layer transfer of one gate and needs only $F>0$.

## 2. Positive definite rules that fail

**Output PR159.5.** *For every nontrivial $\mathcal C$ there are $u$ as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) and a nonempty set $O$ of positive definite rules on $u$, open in $\{F=F^*:S(F)=F\}$, such that along the orbit of an even $\nu\ge4$ every $F\in O$ satisfies (Heat) and fails the joint test. Its normalised traces converge at every fixed aspect to a vector $v=Cv$ with $v_1=1$ and $v_p>0$ for some $p\ne1$.*

**⟨1⟩1.** At $n=2\nu$ there is $\eta>0$ for which $F_\eta=P+\eta(1+RR^*)$ is a positive definite rule with $\varepsilon_n(F_\eta)<\varepsilon_0(\mathcal C)$, where $u=1\oplus w$ and $P$ is the projection onto $1\otimes1$ of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do).

**Proof.** $S(P)=P$ by VR2(ii) and $S$ exchanges $1$ and $RR^*$ by A24.1. The datum of $P$ is $v^0$ with all eigenvalues one, so $\varepsilon_n(P)=v_1^0-1=0$. $T_{n/2}(F_\eta)$ and $T_n(F_\eta)$ are continuous in $\eta$ and $\lambda_n(P)=1$, so $\varepsilon_n(F_\eta)\to0$ as $\eta\downarrow0$. For $\eta>0$, $F_\eta>0$ and all transfers are nonzero.

**⟨1⟩2. QED.**

**Proof.** Positive definiteness and $\varepsilon_n<\varepsilon_0$ are open conditions, and they define $O$. By VR3(ii) $\varepsilon_{2^kn}\to0$, which gives (Heat). By [VR3.1(i)](../vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) the traces converge as stated with $\sum_pd_pv_p=\mathcal D>1=v_1$. So $Q_n(Kn)\to\mathcal D\ge2$ for every $K$, and PR159.0(iii) excludes the joint test.

So the separation of PR159.4 at every finite size can close on the scale $1/n$, and positive definiteness is not a selection principle.

**Relation to PR151.** [VR3.1(iii)](../vacuum-return/doubling.md#2-all-aspect-ratios-the-limit-vector-and-openness) and the [end of that study](../vacuum-return/doubling.md#3-what-the-bound-says-and-does-not-say) already give, for every $\mathcal C$, a contracting neighbourhood of $P$ in all $F\ge0$ with $S(F)=F$. Added here is only that it meets the positive definite rules, where PR159.4 gives a simple top at every even size.

## 3. From one size to all later sizes

**Inputs.** $X$ is a nonempty set, without topology. For each $x\in X$ there is a datum of one of the two classes on $\mathcal N$. $m\in2\mathcal N$. For $n\in2\mathcal N$ let $a_n(x)\in[0,1]$ be the second largest eigenvalue of $(\lambda_n^{-1}T_n(x))^{n/2}$, counted with multiplicity over all punctures and zero if there is none, and
$$
 h_n(x)=Q_n(\tfrac n2;x)=\mathcal D\,(1+\varepsilon_n(x)).
$$
$\rho:X\to X$ is any map. For $n=2^im$, $i\ge0$, there are $\epsilon_n,\epsilon'_n\ge0$ with
$$
 a_{2n}(x)\le a_n(\rho x)+\epsilon_n,\qquad h_{2n}(x)\le h_n(\rho x)+\epsilon'_n\qquad(x\in X). \tag{12}
$$

**Output PR159.6.** *(i) Put $\theta=\sup_Xa_m+\sum_{i\ge0}\epsilon_{2^im}$ and $h=\sup_Xh_m+\sum_{i\ge0}\epsilon'_{2^im}$, and suppose $\theta<1$ and $h<\infty$. Then for every $x\in X$ and every $n=2^im$, $i\ge0$, the joint top is simple and lies in the unit puncture, every other eigenvalue $\mu$ has $n\log(\lambda_n/\mu)\ge2\log(1/\theta)$, with the value $\infty$ for $\mu=0$, and*
$$
 \mathcal D(1+\varepsilon_n(x))\le h,\qquad Q_n(Kn;x)\le1+\theta^{2K-1}h\quad(K\ge\tfrac12). \tag{13}
$$
*So every member satisfies (Heat), with one bound at the sizes $2^im$, $i\ge0$, and every $x$ passes the joint test with one $K$. No common bound at the finitely many earlier sizes is asserted.*

*(ii) Let $X$ be a nonempty compact set of positive definite rules on one $u$, and $\nu\ge4$ even. Then $\sup_Xa_m<1$ and $\sup_Xh_m<\infty$ at every $m\in2\mathcal N$. In this case the finitely many sizes before $m$ also have a common heat bound.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $a_{2^km}(x)\le\theta$ and $h_{2^km}(x)\le h$ for all $k\ge0$ and $x\in X$.
>
> **Proof.** Iterate (12) at the sizes $2^{k-1}m,\dots,m$ and the points $x,\rho x,\dots,\rho^{k-1}x$. The last terms are $a_m(\rho^kx)$ and $h_m(\rho^kx)$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** As $a_n<1$ the top is simple, and it lies in the unit puncture by PR159.0(i). By (1) $Q_n(n)=\mathcal D\lambda_n^{-n}Z_1(n,n)\ge\mathcal D\ge2$, so there is a second nonzero eigenvalue and $\theta\ge a_n>0$. An eigenvalue $b\le\theta$ of $(\lambda_n^{-1}T_n)^{n/2}$ contributes $b^{2K}\le\theta^{2K-1}b$ to $Q_n(Kn)$. Sum with weights, and use $h_n\le h$. Each earlier $\varepsilon_n(x)$ is finite and there are finitely many, so (Heat) holds for $x$. Choose $K=2^J$, $J\ge1$, with $\theta^{2K-1}h\le\frac12$ and use PR159.0(iii).

**⟨1⟩2.** (ii) holds.

**Proof.** $\lambda_m>0$ on $X$, so $a_m$ and $h_m$ are continuous. $a_m<1$ at each point by PR159.4, since $m$ is even. Use compactness, for the last sentence at each earlier size in $2\mathcal N$.

**⟨1⟩3. QED.** Steps ⟨1⟩1–2.

**What this is and is not.**

- *Bookkeeping.* (i) is a telescoping sum. It is the form for turned transfers of the mechanism of [PR95.1](../refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin) and [PR139.3](../crossing-maps/crossing.md#3-gap-and-heat-for-the-category-rings), where one-step comparisons with summable losses propagate a base gap and the heat. New here are only the normalisation by $\lambda_n^{n/2}$ and, in (ii), the input at the first size from PR159.4.
- *Earlier sizes.* The hypotheses of (i) alone give no common heat bound before $m$. The referee's family [R2](../../reviews/reconstruction/moving-witness/review-sol.md#r2-the-abstract-pr1596-tail-bound-does-not-bound-the-prefix-uniformly) in (F$_{\rm tr}$) shows this for every $\mathcal C$.
- *Close to its goal for $\rho=\mathrm{id}$.* Then (12) with summable errors says that the scaled second level and the heat of each rule hardly increase from size to size. Conversely, if all members have $a_n\le\theta'<1$ and bounded $h_n$ from some size on, and the positive parts of $\sup_X(a_{2n}-a_n)$ and $\sup_X(h_{2n}-h_n)$ are summable, then (12) and $\theta<1$ hold at late $m$ with $\rho=\mathrm{id}$. So (12) is evidence only if it is derived from a step $\rho$ without prior knowledge of the late sizes. No such derivation is given.
- *Not a marked return.* (12) compares two numbers. Suppose that for each $n=2^im$ and $x$ there is a puncture-preserving isometry $W$ for which $(\lambda_{2n}^{-1}T_{2n}(x))^n-W(\lambda_n^{-1}T_n(\rho x))^{n/2}W^*$ has norm at most $\epsilon_n$ in $\sum_pd_p\operatorname{Tr}|\cdot|$, uniformly in $x$. Then (12) holds with $\epsilon'_n=\epsilon_n$, because this norm bounds the change of $h$ and dominates the operator norm, which bounds the change of the second eigenvalue. In finite dimension, when the dimensions admit an isometry and $W$ is otherwise unrestricted, the existence of $W$ is again a statement about ordered eigenvalues padded with zeros. One matches eigenvectors, as for the operator inequality of [PR139.1 item 3](../crossing-maps/crossing.md#1-the-inequality-and-its-spectral-content). Such a $W$ identifies no retained local variable and integrates no marked word.
- *Memory is a separate matter.* An exact block step keeps all eliminated states, and [PR155](../finite-return-rank/README.md) bounds from below how many levels an exact return of the complete unit trace must have. PR159 constructs no record with memory and proves no bound on one.
- *Margin.* $1-\sup_Xa_m$ in (ii) may be very small at large $m$. No comparison between it and the errors after $m$ is known.
