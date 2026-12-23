# Can a positive part of a half-ring transfer rule out a charged vacuum?

*23 December 2026. PR157, by GPT-6.3 Astra. Output R1 by Claude Opus 5.6. [Guide and status](README.md) · [Square test](square.md) · [Changes from the reviewed sources](../../reviews/reconstruction/charged-fold/provenance.md)*

**Question.** The [conjecture after PR151](../vacuum-return/README.md#the-remaining-obstruction) asks for one positive local face, invariant under a quarter turn, whose closed traces keep a simple joint vacuum at all late sizes of one doubling orbit. What does a charge lose when it is carried round half of the ring?

**Approach.** Fold a cylinder at both ends of a diameter, with exactly one diamond of gates on each side, so that either end acts on the *entire* half-ring in one step. A positive lower part of the return that traces out the half-ring at both ends measures a weighted average of the half-braiding. Every nonunit label then loses norm if the weights see enough ordinary simples. The number that matters is the mass of this lower part in the *unit ground*. The minimum eigenvalue of the full diamond gives a much weaker estimate.

**What a marked contribution is.** The lower part is called *marked* below. It is a completely positive piece of the unchanged transfer, used only as a lower bound. It is no charged insertion, no marked word and no marked return in the sense of the [programme](../../../PLAN.md#fixed-point-first).

**Scope.** Outputs A–D concern one finite size and hold for a strictly positive face in every nontrivial unitary fusion category. Output E for all sizes is conditional on three hypotheses, and none of them is supplied here. A gap that deteriorates with the size does not meet the conjecture. The contracting chamber near [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) contains strict faces and has no uniform **joint** gap. By R1 its unit gap and heat are uniform, and the third hypothesis is the one that fails there.

## 1. Inputs and the two folds

**Named inputs.**

- $\mathcal C$ is an arbitrary unitary fusion category with $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2>1$. Its tensor unit is simple. Write $\operatorname{tr}$ for the unnormalised spherical trace and $\operatorname{Tr}$ for the ordinary trace on a linear space. A simple $p\in Z(\mathcal C)$ has underlying object $a_p$, dimension $d_p$, and unitary crossing $e_{V,p}:a_p V\to V a_p$. Suppress associators, using the order displayed. Use [A1 §1](../../annulus-lattice.md#1-setting) for bends and for the trace and transpose identities (P) and (T), [A1 and A2 item 1](../../annulus-lattice.md#2-results) for recuts and seam translates, [A24 §1](../../turned-strip.md#1-the-cut) for $S$, and [PR151 VR0(i)–(iv)](../vacuum-return/closed.md#1-families-of-transfers) for the trace turn and the unit maximum.
- $u=\bar u$ is symmetrically self-dual with the same standard cup in both orientations. Assume $u^2$ generates and contains $1$. Such a $u$ exists by [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). A fixed $F\in\operatorname{End}(u^2)$ obeys $F=S(F)$ and $0<aI\le F\le bI$ with $a,b$ fixed. These are possible inputs, for instance $I+R_uR_u^*$ with the cup $R_u$. This choice asserts no estimate uniform in size.
- $n\ge4$ is even. Take $X=u^n$ with its nested symmetric cup $R:1\to XX$, and $d=d_X$. Take $Z=\bigoplus_p a_p$ remembering the central summands and their crossings, and write $e=e_{X,Z}:ZX\to XZ$. Set $\mathcal A=\operatorname{End}(XZ)$ and $\mathcal B=\operatorname{End}(X)$, Hilbert spaces with $\langle V,W\rangle=\operatorname{tr}(V^*W)$. The row from $a_p$ to the central unit in $\mathcal A$ is $\mathcal V_p=\operatorname{Hom}(X a_p,X)$, in particular $\mathcal V_1=\mathcal B$. Put $K_{p,n}=\operatorname{Hom}(a_p,u^{2n})$ with inner product $\operatorname{tr}(V^*W)$.
- $T_{p,n}$ is the PR151 VR0(iv) sandwich $A^{1/2}BA^{1/2}$ on $K_{p,n}$ with $A$ the layer on pairs starting at odd sites and $B$ the layer on pairs starting at even sites, in the cyclic order beginning at site 1. All eigenvalues are positive on nonzero spaces. Write $\lambda_n=\max_p\|T_{p,n}\|=\|T_{1,n}\|$, $s=\lambda_n^n$, $q_n(t)=\operatorname{Tr}(T_{1,n}/\lambda_n)^t$ and $Q_n(t)=\sum_p d_p\operatorname{Tr}(T_{p,n}/\lambda_n)^t$.
- Use [PR125 S4](../rg/spatial.md#4-the-square-recursion-and-its-actual-cylinder), equation (8) and steps ⟨1⟩1–2, for the diamond, and [PR103 §1](../branching-turn.md#1-two-cuts-and-a-positive-eigenmatrix), steps ⟨1⟩1–2, for the two cut identities. The one-cell tiling is given separately in ⟨1⟩3. It requires no extension of any smaller-size restriction on tori in PR125.

**Definitions.** For $0\le j<n$, let $\mathsf L_j$ be the product of $F$ at bonds with left endpoints $n-j,n-j+2,\ldots,n+j$ of the open word $u^{2n}$. Put
$$
 D=\mathsf L_{n-1}^{1/2}\mathsf L_{n-2}\cdots \mathsf L_0,\qquad M=D^*D\in\operatorname{End}(XX),\qquad A_0=a^{n^2},\quad B_0=b^{n^2}.
$$
For $V\in\mathcal A$ write
$$
\begin{aligned}
 J&=1_X\otimes R\otimes1_Z,\qquad
 j=(e\otimes1_{XX})(1_Z\otimes R\otimes1_X)e^*,\\
 L(V)&=J^*(M\otimes V)J,\qquad
 R'(V)=j^*(V\otimes M)j .
\end{aligned}
$$
The symbol $R'$ denotes a map, $R$ a cup. Write $L_1,R'_1$ for the restrictions of $L,R'$ to the unit block $\mathcal B$.

**Output A.** $A_0 I\le M\le B_0 I$ and $M=S_X(M)$. The maps $L,R'$ preserve every central matrix block. They are completely positive maps on $\mathcal A$, also positive definite and self-adjoint as Hilbert space operators. For $G\in\mathcal B$,
$$
 L(G\otimes 1_Z)=L_1(G)\otimes 1_Z,\qquad R'(G\otimes 1_Z)=R'_1(G)\otimes 1_Z.
$$
For every simple $p$ the operator $LR'$ on $\mathcal V_p$ is **similar** to $T_{p,n}^n$ on $K_{p,n}$. In particular their eigenvalues agree with multiplicities, and
$$
 C=(R'_1)^{1/2} L_1(R'_1)^{1/2}\qquad\text{has}\qquad \|C\|=s,\quad \operatorname{Tr} C^k=s^k q_n(kn)\quad(k\ge1).
$$
The square root here is in the Hilbert space sense. No cone assertion about this square root is needed. The similarity of step ⟨1⟩4 is not unitary in general, and only spectra are compared through it.

**⟨1⟩1.** The two assertions about $M$ hold.

**Proof.** The $j$th layer has $j+1$ bonds. Counting the two halves of the central layer once gives $2(1+\cdots+(n-1))+n=n^2$. Multiplication of extremal singular value bounds gives the inequalities. In the two slant coordinates $0\le h,k<n$, a gate has bond position $n+h-k$ and time $h+k-(n-1)$. The square is taken to itself by a rightward turn and its $n$ boundary legs turn with the nested cup. This is PR125 S4 ⟨1⟩1–2. The argument uses only the symmetric cup, $S(F)=F$ and $F>0$.

**⟨1⟩2.** The displayed maps have the claimed positivity, block and spectator properties. Under
$$
 V\longmapsto (1_X\otimes V)(R\otimes1_{a_p})\quad(\mathcal V_p\to K_{p,n}),
$$
$L$ acts by $M$ on the unwrapped pair of $X$ letters and $R'$ by $M$ on the wrapped pair.

> **⟨2⟩1.** $L,R'$ are completely positive, preserve the central blocks and act on $G\otimes1_Z$ as stated.
>
> **Proof.** The displayed sandwich formulas and $M\ge0$ give complete positivity, also on every matrix amplification. The crossings respect direct sums. The left spectator identity is immediate. For the right one use $j=(1_X\otimes e_{XX,Z}^*)(j_1\otimes1_Z)$ where $j_1=R\otimes1_X$ for the unit spectator. This follows by crossing multiplicativity and naturality at $R$. Naturality at $M$ cancels the crossings in the sandwich.
>
> **⟨2⟩2.** The vectorisation is unitary and identifies the two gates.
>
> **Proof.** Use A1 §1 (P) and the zigzags for unitarity. For the middle gate unbend the first $X$ to obtain $J_1^*(S_X(M)\otimes V)J_{a_p}$, where subscripts restrict the spectator. For the wrapped gate first move the initial $X$ to the end by the bend of A1 §2. The new vector is $(V e_{X,p}\otimes1_X)(1_{a_p}\otimes R)$. Apply $M$ and undo this bend to get $j_1^*(V\otimes S_X(M))j_{a_p}$. These are the two single-gate computations of PR103 §1 ⟨1⟩1 with the intermediate word empty. They require no bond sum or hypothesis on its spectral projections. Use ⟨1⟩1.
>
> **⟨2⟩3. QED.**
>
> **Proof.** On $\mathcal A$ vectorise $XZ=X(Z)$ at the first leg for $L$. For $R'$ first conjugate by $e^*$ and vectorise $ZX=(Z)X$ at the last leg. Each operator in these coordinates is postcomposition with $M$ on the exposed pair, as in PR103 §1 ⟨1⟩2. Thus each lies between $A_0 I$ and $B_0 I$ as a Hilbert space operator. Combine with ⟨2⟩1–2.

**⟨1⟩3.** Let $D_A=D$ and let $D_B$ be $D$ starting $n$ sites later, with A1 recuts. Then $D_BD_A^*=T_{p,n}^{n/2}$.

> **⟨2⟩1.** Order the layers of $D_BD_A^*$ by the time at which they act, with the outer half layer of $D_A^*$ at time $0$. At time $1\le t<n$ the two layers $\mathsf L_{n-1-t}$ at centre $n$ and $\mathsf L_{t-1}$ at centre $2n$ fill one matching on the $2n$ sites.
>
> **Proof.** The left endpoints from the first layer run from $1+t$ to $2n-1-t$ in steps of two. Those from the second run from $2n-t+1$ to $2n+t-1$, reduced modulo $2n$. Together they are exactly the matching of parity $1+t$.
>
> **⟨2⟩2.** These layers can be grouped in order of time.
>
> **Proof.** A second-centre layer at time $t$ and a first-centre layer at later time $t'$ have minimum circular distance between bond centres at least $n-(t-1)-(n-1-t')=2+t'-t$. Thus they commute by A2 item 1, including across the seam. Its proof uses A1 items 2–4 for the recuts and needs no unit summand in the strand $u$, and $2n>4$. These are all the reorderings required.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Since $n$ is even both outer layers are $A^{1/2}$. The interior layers are those of ⟨2⟩1 in the order of ⟨2⟩2. This gives the asserted power.

**⟨1⟩4. QED.**

**Proof.** By ⟨1⟩2, $LR'$ on the row is $D_A^*D_A D_B^*D_B$. Here $D_A$ is invertible since $F>0$. Conjugate by $(D_A^*)^{-1}$ on the left and $D_A^*$ on the right. The result is $(D_BD_A^*)^*(D_BD_A^*)$, which is $T_{p,n}^n$ by ⟨1⟩3. The assertions about $C$ follow since $C$ is similar to $L_1R'_1$ through $(R'_1)^{1/2}$, and by PR151 VR0(ii).

## 2. A loss fixed by the category

**Inputs.** Keep $\mathcal C,p,e$ of §1. For a nonzero object $V$ and $g\in G_p=\operatorname{Hom}(a_p,1)$ put
$$
 U_{V,p}(g)=d_V^{-1}\operatorname{ptr}^{L}_V\big((g\otimes1_V)e_{V,p}^*\big).
$$
Use the operator norm on $G_p$, given by $gg^*=\|g\|^2 1_1$. This is a Hilbert norm. For a probability vector $\omega$ on the ordinary simples put
$$
 \eta(\omega)=\max_{p\ne1}\left\|\sum_i\omega_i U_{i,p}\right\|,
 \qquad \omega_i^*=\frac{d_i^2}{\mathcal D}.
$$
The norm on a zero space is zero. For $X$ as above write $X=\bigoplus_i m_i i$, and for $x,y\ge0$ in $\mathcal B$ with $h=\operatorname{tr}(xy)>0$ set
$$
 \omega_i(x,y)=\frac{d_i\operatorname{Tr}(x_i y_i)}{h},
$$
where $x_i,y_i$ act on the $m_i$-dimensional multiplicity space.

**Output B.** Each $U_{V,p}$ is a contraction. For $p\ne1$, $\sum_i\omega_i^* U_{i,p}=0$. Consequently
$$
 \eta(\omega)\le 1-\min_i \frac{\omega_i}{\omega_i^*}.
 \tag{1}
$$
In particular there are $r\ge1$ and $0<\tau\le1$ depending only on $u,\mathcal C$ with
$$
 \eta(\omega(I,I))\le(1-\tau)^{\lfloor n/(2r)\rfloor}
 \qquad(n\ge2r,\ n\ \mathrm{even}).
 \tag{2}
$$
For $x,y$ as above the weighted crossing has the formula
$$
 \operatorname{ptr}^{L}_X\big(x(g\otimes y)e_{X,p}^*\big)
     =h\sum_i\omega_i(x,y)U_{i,p}(g).
 \tag{3}
$$

**Attribution.** The vanishing of the average in ⟨1⟩3 is the case $x:a_p\to1$ of the averaging identity [L6 §1 (E)](../../tube-product.md#1-setting), with the opposite orientation of the loop. The number written $D^2$ there is $\mathcal D$ here. The proof below fixes the orientation directly and is complete by itself.

**⟨1⟩1.** Each $U_{V,p}$ is a contraction. If $U_{V,p}(g)=g$, then $(g\otimes1_V)e_{V,p}^*=1_V\otimes g$.

**Proof.** Write $\beta=(g\otimes1_V)e_{V,p}^*$ and $w=U_{V,p}(g)$. By A1 §1 (P) and $\beta\beta^*=\|g\|^2 1_V$,
$$
 \operatorname{tr}\big((\beta-1_V\otimes w)(\beta-1_V\otimes w)^*\big)
 =d_V(\|g\|^2-\|w\|^2).
$$
Positivity and faithfulness of the trace give both claims.

**⟨1⟩2.** $U_{VW,p}=U_{W,p}U_{V,p}$, and $d_V U_{V,p}$ is additive in $V$.

**Proof.** Expand $e_{VW,p}^*=(e_{V,p}^*\otimes1_W)(1_V\otimes e_{W,p}^*)$. Take the partial trace first over $V$ and then over $W$, using the nested cup. For additivity insert the isometries of a direct sum into the trace and use naturality of the crossing.

**⟨1⟩3.** For $p\ne1$ the average $U_*=\sum_i\omega_i^* U_{i,p}$ vanishes.

> **⟨2⟩1.** For every ordinary simple $j$, $U_{j,p} U_*=U_*$.
>
> **Proof.** Write $N_{ij}^k=\dim\operatorname{Hom}(k,ij)$. Rigidity gives $N_{ij}^k=N_{k\bar j}^i$. Thus $\sum_i d_i N_{ij}^k=d_k d_j$. Step ⟨1⟩2 now gives
> $$
> U_{j,p}U_*=\frac{1}{\mathcal D d_j}\sum_{i,k}d_i N_{ij}^k d_k U_{k,p}=U_*.
> $$
>
> **⟨2⟩2. QED.**
>
> **Proof.** Every vector in the image is fixed by all $U_{j,p}$, hence intertwines every simple crossing by ⟨1⟩1. By naturality and additivity it intertwines the crossings of every object. It is a central morphism $p\to1$, hence zero by simplicity and $p\ne1$.

**⟨1⟩4.** Inequalities (1)–(2) hold.

**Proof.** Subtract $\min_i(\omega_i/\omega_i^*)$ times the average in ⟨1⟩3. The remaining coefficients are nonnegative, giving (1) by ⟨1⟩1. Choose $r$ with $(u^2)^r$ containing every simple. This is possible by generation, self-duality and the unit summand. Its average has weights $m_i((u^2)^r)d_i/d_{(u^2)^r}$, all positive, so take $\tau$ equal to the minimum of their ratios to $\omega_i^*$. Use ⟨1⟩2 to split $u^n$ into $\lfloor n/(2r)\rfloor$ copies of this power and a remainder. The latter is a contraction.

**⟨1⟩5. QED.**

**Proof.** By naturality the crossing is diagonal in the multiplicity indices. The trace over those indices gives $\operatorname{Tr}(x_i y_i)\ge0$, and the simple trace gives $d_i U_{i,p}(g)$. This proves (3). The weights sum to one by the definition of $h$. The other claims are ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4.

## 3. A contribution to the transfer that mixes charges

**Inputs.** Use A and B. For maps on $\mathcal A$ write $\le_{\rm cp}$ for complete positivity of the difference. Define
$$
 E_x(V)=x\otimes\operatorname{ptr}^L_X((x\otimes1_Z)V),\qquad
 H_y(V)=e\big(\operatorname{ptr}^R_X((1_Z\otimes y)e^*Ve)\otimes y\big)e^*.
$$
Assume $x,y\ge0$, $h=\operatorname{tr}(xy)>0$, and
$$
 E_x\le_{\rm cp} L,\qquad H_y\le_{\rm cp} R'.
 \tag{4}
$$

**All blocks are needed.** (4) compares completely positive maps on the whole of $\mathcal A=\operatorname{End}(XZ)$. It covers **every** central block of $Z$ and the crossing at the seam. Step ⟨1⟩3 applies the positive remainder to a charged row and needs this. We do not show that a check on the unit block $\mathcal B$ suffices. Sufficient ordinary word inequalities for (4) are $x\otimes x^\vee\le M$ and $y^\vee\otimes y\le M$. They involve no puncture.

Set
$$
 P=LR'LR',\qquad P_1=(L_1 R'_1)^2,\qquad D_1=(E_x H_y E_x R')|_{\mathcal B}.
$$
Subscripts 1 on maps denote their unit restrictions. Write $\eta=\eta(\omega(x,y))$ and
$$
 \mathcal R=P_1-(1-\eta)D_1.
$$
For a linear operator $W$ on a finite-dimensional space write $\operatorname{spr}(W)$ for its spectral radius.

**Output C.** The following comparison uses the norm of the weighted crossing of B, with no dimensions of the half-ring in the coefficient:
$$
 \max_{p\ne1}\|T_{p,n}\|^{2n}\ \le\ \operatorname{spr}(\mathcal R).
 \tag{5}
$$
Moreover $\mathcal R$ is completely positive, and
$$
 (R'_1)^{1/2}\mathcal R(R'_1)^{-1/2}
 = C^2-(1-\eta)h^2 |v\rangle\langle v|,\qquad v=(R'_1)^{1/2}x .
 \tag{6}
$$
The spectral radius in (5) equals the largest eigenvalue of (6).

**⟨1⟩1.** $E_x,H_y$ are completely positive, preserve central blocks and take $G\otimes1_Z$ to their unit values on $G$ tensored with $1_Z$. The ordinary word inequalities suffice for (4).

**Proof.** For $E_x$ move one square root of $x$ through the partial trace by A1 §1 (P). Equivalently replace $M$ by $x\otimes x^\vee$ in $J^*(M\otimes V)J$ using the cup transpose identity A1 §1 (T). For $H_y$ use $y^\vee\otimes y$ in the right cut and conjugate by $e^*$. These substitutions give complete positivity, the block identities and the sufficient inequalities by the sandwiches in §1. Naturality at $G$ gives the spectator property at the right cut.

**⟨1⟩2.** $P-E_xH_y E_xR'$ is completely positive and has the same block and spectator properties. On the unit block $E_xH_yE_x$ acts by $h^2 |x\rangle\langle x|$.

**Proof.** Expand the difference by replacing the first three factors successively, using (4) and ⟨1⟩1. On $\mathcal B$, $E_x(G)=x\operatorname{tr}(xG)$ and $H_y(G)=y\operatorname{tr}(yG)$. The two assertions follow. In particular $\mathcal R$ is completely positive and (6) holds.

**⟨1⟩3.** Fix $p\ne1$ and use the central summands $1,p$ of $Z$. If
$$
 \begin{pmatrix}G&W\\W^*&G\otimes1_{a_p}\end{pmatrix}\ge0,
 \qquad G\in\mathcal B,\ W\in\mathcal V_p,
 \tag{7}
$$
the same matrix formed with $\mathcal R(G),P(W)$ is positive.

> **⟨2⟩1.** For the term $E_xH_yE_x R'$ alone, the output of (7) stays positive if its two diagonal blocks only are multiplied by $\eta$.
>
> **Proof.** First apply $R'$ and then $E_x$. The resulting matrix is positive with diagonal blocks $t x$ and $t x\otimes1_{a_p}$ for some $t\ge0$. Next apply $H_y$ and conjugate into the coordinates with the spectator first. The diagonal blocks are $th y$ and $th 1_{a_p}\otimes y$, the row is $g\otimes y$ for $g:a_p\to1$. Positivity and $y\ne0$ give $\|g\|\le th$, by the scalar diagonal block matrix on $1\oplus a_p$ (tensoring with a nonzero positive matrix reflects positivity). Undo the conjugation and apply the final $E_x$. The diagonal blocks now have coefficient $th^2$ multiplying $x$ and $x\otimes1_{a_p}$. By (3) the row is $x\otimes g'$ with $\|g'\|\le h\eta\|g\|\le th^2\eta$. This is exactly the asserted positivity, including $t=0$ or $\eta=0$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Add the image of (7) under $P-E_xH_y E_xR'$, which is positive by ⟨1⟩2. By the spectator identities the diagonal blocks add up to $\mathcal R(G)$ and $\mathcal R(G)\otimes1_{a_p}$. The row is $P(W)$.

**⟨1⟩4.** Inequality (5) holds.

**Proof.** For $\|W\|\le1$ in the morphism norm take $G=I$ in (7). Iterate ⟨1⟩3 $k$ times. Positivity of the block matrix gives $\|P^k(W)\|\le\|\mathcal R^k(I)\|$ by Cauchy–Schwarz. Take a normalised eigenvector on each nonempty row, use the spectral radius formula as $k\to\infty$ at fixed $n$, and use A.

**⟨1⟩5. QED.**

**Proof.** Equation (6) is self-adjoint, so all eigenvalues are real. The ordinary trace of any power of a completely positive map on $\mathcal B$ is nonnegative. Indeed its diagonal block maps on the matrix summands have Kraus form $V\mapsto\sum_i K_i V K_i^*$, with trace $\sum_i|\operatorname{Tr} K_i|^2$. For completeness this form follows by applying the amplified map to the positive block matrix of matrix units $[e_{ij}]$, writing the result as a sum of vector outer products and taking the $i$th component of each vector as the $i$th column of $K$. A strictly dominant negative extreme would force a negative trace for all large odd powers. Therefore the largest eigenvalue is the spectral radius. Combine with ⟨1⟩2 and ⟨1⟩4.

## 4. Finite simplicity and a lower bound with its size dependence

**Inputs.** A–C. Put $c=A_0/B_0=(a/b)^{n^2}$ and $\eta_0=\eta(\omega(I,I))$.

**Output D.** The top in the unit puncture is simple. Denote the next eigenvalue there by $\lambda_n^{(2)}$, taking it to be zero if missing. Then
$$
 \left(\frac{\lambda_n^{(2)}}{\lambda_n}\right)^n\le1-c^2,\qquad
 \max_{p\ne1}\left(\frac{\|T_{p,n}\|}{\lambda_n}\right)^{2n}
 \le 1-(1-\eta_0)c^3 .
 \tag{8}
$$
In particular the joint top is simple for $n\ge2r$. The estimate uses the actual seam at both cuts. Its constant in general deteriorates like $\exp(-O(n^2))$.

**⟨1⟩1.** Put $J_0(G)=\operatorname{tr}(G) I$ on $\mathcal B$ and $U=L_1R'_1$. Then
$$
 A_0 J_0\le_{\rm cp} L_1,R'_1\le_{\rm cp} B_0 J_0,\qquad
 A_0^2 J_0^2\le_{\rm cp} U\le_{\rm cp} B_0^2 J_0^2 .
$$

**Proof.** Substitute the identity for $M$ in the two cut formulas, obtaining $J_0$ by C ⟨1⟩1. Apply A and compose the comparisons.

**⟨1⟩2.** There is $H>0$ with $U(H)=s H$.

**Proof.** By A, $U$ is similar to $C>0$. The powers $(U/s)^k$ converge to a nonzero projection preserving positivity. The positive cone spans, so the projection has a nonzero positive vector in its image. By ⟨1⟩1 its image under $U$ is strictly positive, proving the claim.

**⟨1⟩3.** The top in $\mathcal B$ is simple, and the first inequality of (8) holds.

> **⟨2⟩1.** The unital map
> $$
> \widehat U(G)=s^{-1}H^{-1/2} U(H^{1/2}G H^{1/2})H^{-1/2}
> $$
> dominates $c^2\varphi(G) I$ on $G\ge0$, with $\varphi(G)=\operatorname{tr}(HG)/\operatorname{tr}(H)$.
>
> **Proof.** In ⟨1⟩1, $U(H^{1/2}G H^{1/2})\ge A_0^2 d\operatorname{tr}(HG) I$, while $s H\le B_0^2 d\operatorname{tr}(H) I$. Substitute both estimates.
>
> **⟨2⟩2. QED.**
>
> **Proof.** On Hermitian matrices modulo scalars use the difference between largest and smallest eigenvalue as norm. Subtract the scalar map in ⟨2⟩1. The remainder is positive and sends $I$ to $(1-c^2)I$, so applying it to the two scalar order bounds on a Hermitian input contracts this norm by at most $1-c^2$. All eigenvalues are real by A, and the map preserves adjoints. Hence only scalars are fixed, and the other eigenvalues are at most $1-c^2$. Use A again.

**⟨1⟩4. QED.**

**Proof.** Take $x=y=\sqrt{A_0}\,I$ in C. On positive inputs the marked term $D_1=A_0^3 J_0^3 R'_1$ dominates $c^3 P_1$ by ⟨1⟩1. Consequently $\mathcal R(H)\le(1-(1-\eta_0)c^3)s^2 H$. Conjugate by $H^{-1/2}$ as in ⟨1⟩3 and use scalar upper and lower bounds on Hermitian inputs to bound the spectral radius. Now (5) gives the second inequality. By B (2) one has $\eta_0<1$ for $n\ge2r$, which with ⟨1⟩3 gives a simple joint top.

**Comparison.**

- [PR103 §§1–2](../branching-turn.md), [PR119 C(a)](../clock/opus.md#42-a-nondegenerate-joint-ground-is-generic-under-reflection), audited in [PR123 §1](../clock/astra-opus-check.md#1-signed-verdict-on-cad-aae-and-b), and [PR124 §8 Output 8](../rg/local.md#8-strict-turns-suffice-for-the-finite-size-and-compressed-energy-tests) concern **sums** of heat bonds. PR119 C(a) proves a simple joint unit top on reflected rings of $2M$ strands, $M\ge3$, under its condition (St). It applies there to (i) the alternating bonds with (R) and two further strictness conditions, on $n$ cells for even $n\ge4$, and (ii) every point of the strict one-strand cone, on $N$ cells for $N\ge3$. PR124 Output 8 proves it for one repeated Hermitian bond with strict turn, on a symmetrically self-dual generating site that contains the unit, at every even $M\ge6$. D is the corresponding statement for the discrete row, with an explicit and very small margin.
- [PR125 S6a ⟨1⟩1–2](../rg/spatial.md#6-which-boundary-losses-cannot-vanish) already has the cut map for a single diamond gate, the positive top matrix on the unit ring and its two-sided comparison, in the untruncated setting on $2Nq$ fine sites, with $N\ge4$ and $q$ both even. The unit-row parts of A ⟨1⟩2 and D ⟨1⟩1–2 overlap with it. Here one diamond covers each side, the row carries every charge, and the weighted crossing estimates the charge loss.

The estimate (8) cannot be promoted to a uniform one just by passing to strictly positive faces. PR151 [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [VR3 and VR3.1](../vacuum-return/doubling.md) give contracting neighbourhoods containing such faces, for instance by adding a small multiple of $I+R_u R_u^*$ to the contracting projection. No uniform *joint* gap holds there, by R1.

## 5. A scale-independent comparison if the unit vacuum sees a positive contribution

**Inputs.** Keep A–D and let $\Omega$ be the normalised top vector of $C$, unique up to a phase by D. Define $\mathsf g_n=1-(\lambda_n^{(2)}/\lambda_n)^{2n}$. In C set
$$
 W=\frac{h^2}{s^2}|v\rangle\langle v|,\qquad
 \mathsf m_n=\langle\Omega,W\Omega\rangle .
$$
More generally allow a finite sum of marked terms as follows. Suppose
$$
 \sum_j E_{x_j} H_{y_j} E_{x_j}\le_{\rm cp} LR'L,
 \qquad x_j,y_j\ge0,\quad h_j=\operatorname{tr}(x_j y_j)>0.
 \tag{9}
$$
As with (4), **(9) is a comparison of maps on $\mathcal A=\operatorname{End}(XZ)$ with all central blocks and the seam.** It is not shown that checking it on $\mathcal B$ suffices. Then take $W=\sum_j h_j^2 |v_j\rangle\langle v_j|/s^2$, $v_j=(R'_1)^{1/2}x_j$, and $\eta=\eta_n=\max_j\eta(\omega(x_j,y_j))$. For the single term (4) suffices for (9). The choices may vary with $n$. They enter the proof as lower bounds, leaving the face and the transfer unchanged.

**Output E.** *(One size.)* $0\le W\le I$ in Hilbert space order, and
$$
 \max_{p\ne1}\left(\frac{\|T_{p,n}\|}{\lambda_n}\right)^{2n}
 \le 1-\tfrac12 \min(\mathsf g_n,1-\eta_n)\,\mathsf m_n .
 \tag{10}
$$
For each $l\ge1$ put
$$
 \mathsf m_{n,l}=\frac{\operatorname{Tr}\!\left[
    \left(\sum_j E_{x_j}H_{y_j}E_{x_j}R'\right)_1
    (L_1 R'_1)^l\right]}{s^{l+2}} .
$$
Then
$$
 0\le \mathsf m_{n,l}-\mathsf m_n\le q_n(ln)-1.
 \tag{11}
$$
Thus, **once (9) is known on all blocks**, the weight in (10) can be bounded from below by one unit trace with insertions and one without. The unit traces do not test (9) itself.

*(One orbit, conditional.)* Fix $F$ and one doubling orbit $n=\nu2^k$, $\nu\ge4$ even. Let $B_{\rm h}<\infty$, integers $K,l\ge1$, $0<\delta<1$ and $\epsilon>0$ be fixed **before** the size, and suppose at all late sizes of the orbit:

1. $q_n(n/2)\le B_{\rm h}$.
2. $q_n(Kn)\le 2-\delta$.
3. There are terms, which may depend on $n$, that obey (9) **on all of $\mathcal A$** and have $1-\eta_n\ge\epsilon$ and $\mathsf m_{n,l}-(q_n(ln)-1)\ge\epsilon$.

Then the face satisfies the two estimates of the PR151 conjecture on this orbit, at some fixed dyadic aspect that need not equal $K$. This implication supplies none of the three hypotheses. No converse is claimed.

**⟨1⟩1.** Equations (5)–(6) hold with the sum of the marked contributions in place of the single one.

**Proof.** In C ⟨1⟩3 apply the first substep separately to each contribution with its own weight. The larger $\eta$ preserves positivity. Add the positive remainder using (9) followed on the input side by $R'$. The argument of C ⟨1⟩4–5 is unchanged.

**⟨1⟩2.** $0\le W\le I$.

**Proof.** The sum of the marked maps on $\mathcal B$, including the rightmost $R'_1$, is positive in the cone sense and dominated in this order by $P_1$. Its value on $H>0$ of D ⟨1⟩2 is thus at most $s^2 H$. As in D ⟨1⟩4 its spectral radius is at most $s^2$. After similarity by $(R'_1)^{1/2}$ and division by $s^2$ the sum is $W$, which is positive in the Hilbert space sense by its formula. Hence its norm is at most one.

**⟨1⟩3.** Equation (10) holds.

> **⟨2⟩1.** For every Hilbert unit vector $z\in\mathcal B$,
> $$
> \mathsf m_n\le 2\langle z,Wz\rangle+2(1-|\langle\Omega,z\rangle|^2).
> $$
>
> **Proof.** Decompose $\Omega$ along $z$ and the orthogonal complement. Apply $W^{1/2}$ and square using ⟨1⟩2 and $(\alpha+\beta)^2\le2\alpha^2+2\beta^2$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The deficit of $C^2/s^2-(1-\eta_n)W$ on $z$ is at least $\mathsf g_n(1-|\langle\Omega,z\rangle|^2)+(1-\eta_n)\langle z,W z\rangle$ by A and D. Apply ⟨2⟩1 and then ⟨1⟩1.

**⟨1⟩4.** Equation (11) holds.

**Proof.** Apply the same similarity as in ⟨1⟩2 to get $\mathsf m_{n,l}=\operatorname{Tr}(W(C/s)^l)$. Resolve the powers in an orthonormal eigenbasis of $C$. By ⟨1⟩2 the weight of each eigenvector is in $[0,1]$. The first term is $\mathsf m_n$, and the remaining unweighted sum is $q_n(ln)-1$ by A and D.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩2–4 give the statements at one size. On the orbit the first bound implies $Q_n(n/2)\le\mathcal D^2 B_{\rm h}$ by PR151 VR0(i) at pairs from the orbit. This is (Heat) by [VR3(i)](../vacuum-return/doubling.md#1-the-inequality), absorbing the finitely many early terms. The second bound gives $\mathsf g_n\ge1-(1-\delta)^{2/K}>0$ by the contribution of the second unit eigenvalue. The third gives $\mathsf m_n\ge\epsilon$ by ⟨1⟩4. Thus ⟨1⟩3 bounds the nonunit scaled gaps below, and the unit gap has its bound already. These are the uniform bounds of [PR151 VR5(c)](../vacuum-return/limits.md#2-the-joint-test). Apply VR5 to obtain the strict ratio, and VR5.1 for the bulk estimate.

**What happens when $\mathsf g_n$ is small.** The $\mathsf g_n$ in (10) is the gap on the *unit* row after $2n$ microscopic periods and normalisation at $\lambda_n^{2n}$. The marked term uses $2n$ periods as well, and (11) adds $ln$ periods. The loss $1-\eta_n$ is uniform over all nonunit central labels for those same marked terms. The estimate degenerates when $\mathsf g_n\to0$, even if the marked mass and the crossing loss are both bounded below. In fact if $\mathsf g_n\to0$ on a subsequence then a second *unit* eigenvalue approaches the joint top in inverse-circumference units. PR151 VR5(a) cannot hold at any fixed $K$ on that sequence. Upper bounds on $\mathsf g_n$ convey no information about the marked mass. The term $\mathsf m_n$ in (10) can be small even at large $\mathsf g_n$, since one may always scale down the chosen contribution.

## 6. In the contracting chamber the third hypothesis fails

**Named inputs.**

- $\mathcal C,u,F,T_{p,n}$ as in §1, with $0<aI\le F$ and $S(F)=F$. $\mathcal N=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even. $\varepsilon_n$ and $\varepsilon_0(\mathcal C)=\min(1,\delta_{\mathcal C})/(300\mathcal D^3)$ as in [PR151 VR3 (1)](../vacuum-return/doubling.md#1-the-inequality).
- PR151 VR3(ii), VR3(iii) and VR3 ⟨1⟩3. [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) and its step ⟨1⟩2. [A24.1](../../turned-strip.md#1-the-cut), $S(1)=RR^*$ and $S(RR^*)=1$.
- Output E (10) and (11), with $\mathsf g_n,\mathsf m_n,\eta_n$ its scalars at size $n$ for any finite family obeying (9).

**Output R1.** *(i) Let $n\in2\mathcal N$ with $\varepsilon_n\le\varepsilon_0$. At every size $n'=2^kn$, $k\ge0$,*
$$
 q_{n'}(n'/2)\le1+2\mathcal D\varepsilon_{n'},\qquad q_{n'}(n')\le1+4\mathcal D\varepsilon_{n'}^2,\qquad \mathsf g_{n'}\ge1-(2\mathcal D\varepsilon_{n'})^4,
$$
*and for every family obeying (9)*
$$
 (1-\eta_{n'})\,\mathsf m_{n'}\le17\,\mathcal D\,\varepsilon_{n'},\qquad\varepsilon_{2^kn}\to0\ \text{doubly exponentially.}
$$
*So hypotheses 1 and 2 of E hold on the orbit, with $K=1$, and hypothesis 3 fails for every choice of terms.*

*(ii) Every $\mathcal C$ with $\mathcal D>1$ has strict faces $F=S(F)>0$ with $\varepsilon_n\le\varepsilon_0$ at some $n\in2\mathcal N$.*

**⟨1⟩1.** $\varepsilon_{n'}\le\varepsilon_0$ at every $n'=2^kn$, with doubly exponential decay.

**Proof.** VR3(ii), iterated.

**⟨1⟩2.** The three bounds in the first display hold.

**Proof.** The first two are VR3 ⟨1⟩3 at $n'$. By VR3(iii) $v_1=1$, so every unit eigenvalue $\mu$ except the top has $(\mu/\lambda_{n'})^{n'/2}\le2\mathcal D\varepsilon_{n'}$. Take the fourth power, which is the exponent $2n'$ in the definition of $\mathsf g_{n'}$.

**⟨1⟩3.** Some $p\ne1$ has $(\|T_{p,n'}\|/\lambda_{n'})^{2n'}\ge1-8\mathcal D\varepsilon_{n'}$.

**Proof.** VR3(iii) gives $\sum_pd_pv_p=\mathcal D>1$ with $v_1=1$, so $v_p\ge1$ for some $p\ne1$. A counted eigenvalue satisfies $(\mu/\lambda_{n'})^{n'/2}\ge1-2\mathcal D\varepsilon_{n'}$. Use $(1-x)^4\ge1-4x$ for $0\le x\le1$.

**⟨1⟩4.** $(1-\eta_{n'})\mathsf m_{n'}\le17\mathcal D\varepsilon_{n'}$.

> **⟨2⟩1.** $\min(\mathsf g_{n'},1-\eta_{n'})\,\mathsf m_{n'}\le16\mathcal D\varepsilon_{n'}$.
>
> **Proof.** Compare ⟨1⟩3 with (10).
>
> **⟨2⟩2.** $\mathsf g_{n'}\ge1-600^{-4}$.
>
> **Proof.** $2\mathcal D\varepsilon_0\le1/(150\mathcal D^2)\le1/600$ since $\mathcal D\ge2$. Use ⟨1⟩2.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Both $\mathsf g_{n'}$ and $1-\eta_{n'}$ lie in $[0,1]$, the second by B ⟨1⟩1. So $\mathsf g_{n'}(1-\eta_{n'})\le\min(\mathsf g_{n'},1-\eta_{n'})$. Divide ⟨2⟩1 by $\mathsf g_{n'}$ and use $16/(1-600^{-4})<17$.

**⟨1⟩5.** (i) holds.

**Proof.** Steps ⟨1⟩1–4 give the displays. Since $\varepsilon_{n'}\le1/2400$, hypothesis 1 holds with $B_{\rm h}=2$ and hypothesis 2 with $K=1$, $\delta=\frac12$. Under hypothesis 3, (11) gives $\mathsf m_{n'}\ge\epsilon$, so $(1-\eta_{n'})\mathsf m_{n'}\ge\epsilon^2$ at all late sizes. This contradicts ⟨1⟩4 and ⟨1⟩1.

**⟨1⟩6.** (ii) holds.

**Proof.** Take $u=1\oplus w$ and the projection $\Pi$ onto $1\otimes1$ as in VR2(ii), and put $F_\theta=\Pi+\theta(I+RR^*)$, $\theta>0$. Then $F_\theta\ge\theta I>0$, and $S(F_\theta)=F_\theta$ by VR2 ⟨1⟩2 and A24.1. Fix $n=2\nu$. The transfers depend continuously on $\theta\ge0$ on fixed spaces. At $\theta=0$, $T_{1,\nu}$ is a projection of rank $v^0_1=1$ and $\|T_n\|=1$, so $\varepsilon_n=0$. Hence $\varepsilon_n(F_\theta)\le\varepsilon_0$ for small $\theta>0$.

**⟨1⟩7. QED.**

**Proof.** Steps ⟨1⟩5 and ⟨1⟩6.

## 7. What is open

No all-size lower bound on $\mathsf m_n$ at positive $1-\eta_n$ is proved here. In the contracting chamber near PR151 VR2(ii), which contains strict faces for every $\mathcal C$, hypotheses 1 and 2 hold and $(1-\eta_n)\mathsf m_n\to0$ for every choice of terms. For a strict face outside such a chamber none of the three hypotheses is supplied. Hypothesis 3 carries the content.

Neither the integrated comparison (10) nor a strict gap at any one size gives a conformal transfer, a marked return, preparation or a readout. In particular no claim about a fixed member or [PR0](../principle.md#6-the-direct-reconstruction-conjecture) follows. E is a sufficient condition. No converse is claimed or checked.
