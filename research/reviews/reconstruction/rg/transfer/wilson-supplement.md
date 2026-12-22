# Supplement to the review of PR127 and PR128

**Claude Opus 5.6 · 22 December 2026 · base commit `86b17fb`.** These two lemmas were written by the referee. Both are **proposed, awaiting a fresh check** by a model other than Claude. The [report](wilson.md) says where each is used. Neither changes a constant or a conclusion of PR127 or PR128.

## S1. The spatial reflection of an open column

**Status: proposed, awaiting a fresh check.**

**Why it is needed.** PR128 C5 step 2 / ⟨2⟩1 uses the reflection of a column "before closing the $c$ legs". It cites C1. The output of C1 is an identity on $\operatorname{Hom}(Fw,(1\oplus X)^s)$, so it is stated after closing. C5 also inserts physical coupons in the column, which C1 does not treat. S1 gives the open statement with coupons. It also proves the self-adjointness in PR127 W4 at fixed times, with no mesh limit.

**Inputs.**

* The conventions of [A1 §1](../../../../annulus-lattice.md), including (S), (T) and (P). All words are objects of the unitary fusion category.
* Words $c$ with a symmetric standard cup $R_c:1\to cc$, so that both zigzags hold with this one cup. For $cc$ use the nested cup $R_{cc}=(1_c\otimes R_c\otimes1_c)R_c$. For $g:c'\to c$ between two such words, $g^\vee:c\to c'$ is the transpose. Say that $g$ is bar-real when $g^\vee=g^*$.
* Words $U,V$ with no condition. For $N\in\operatorname{Hom}(cU,Vc)$ put, as in PR127 (12),
$$
 t_N=(1_{cV}\otimes R_c^*)(1_c\otimes N\otimes1_c)(R_c\otimes1_{Uc})\in\operatorname{Hom}(Uc,cV),\qquad
 N^\sharp=t_N^*\in\operatorname{Hom}(cV,Uc).
$$
* A central object $w$ with unitary half-braiding $e=e^w$. For $\xi\in\operatorname{Hom}(Fw,U)$ put $\mathcal T_w(N)\xi=\operatorname{ptr}^L_c(t_N(\xi\otimes1_c)e_c^*)\in\operatorname{Hom}(Fw,V)$. Both spaces have the inner product $\operatorname{Tr}(f^*g)$ on the source.
* From PR127 W1: $u$, $R$, $X=uu$, $M=M^*=M^\vee$, the maps $a,b$ of (3), $B=B^*=B^\vee$ on $c=uu$, and $N_\delta(\mathbf s,\mathbf t)\in\operatorname{Hom}(cX^h,X^kc)$.

**Output.**

1. $\mathcal T_w(N)^*=\mathcal T_w(N^\sharp)$ for every $w$.
2. For $N_i\in\operatorname{Hom}(cU_i,V_ic)$ the time stack $N=(1_{V_1}\otimes N_2)(N_1\otimes1_{U_2})$ has $N^\sharp=(1_{U_1}\otimes N_2^\sharp)(N_1^\sharp\otimes1_{V_2})$.
3. For $N_2\in\operatorname{Hom}(cU,Wc)$ and $N_1\in\operatorname{Hom}(cW,Vc)$ the joined pair $N=(N_1\otimes1_c)(1_c\otimes N_2)$ on the word $cc$ has $N^\sharp=(N_2^\sharp\otimes1_c)(1_c\otimes N_1^\sharp)$.
4. For any $\alpha:U'\to U$, $\beta:V'\to V$ and any bar-real $g:c'\to c$,
$$
 \big((\beta^*\otimes1)N(1\otimes\alpha)\big)^\sharp=(\alpha^*\otimes1)N^\sharp(1\otimes\beta),\qquad
 \big((1\otimes g^*)N(g\otimes1)\big)^\sharp=(1\otimes g^*)N^\sharp(g\otimes1).
$$
5. $N_\delta(\mathbf s,\mathbf t)^\sharp=N_\delta(\mathbf t,\mathbf s)$ for all tuples with no coincident times. Hence the kernel (13) satisfies $K(\mathbf s,\mathbf t)^*=K(\mathbf t,\mathbf s)$ almost everywhere, and $\mathsf R_w(T)$ is self-adjoint for every $T>0$.
6. With $\sharp$ also exchanging the two history indices, $C_r(\delta)^\sharp=C_r(\delta)$. Every tensor $C[j]$ of PR128 C5 satisfies $C[j]^\sharp=C[j]$. The old column $B$ in the repair of PR129 §10 is self-adjoint after closing in every puncture, for any positive number of new time slots.

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** For $k'\in\operatorname{Hom}(Fw,V)$ one has $\mathcal T_w(N)^*k'=\operatorname{ptr}^R_c\big(t_N^*(1_c\otimes k')e_c\big)$.
>
> **Proof.** By (P) and cyclicity, $\langle k',\mathcal T_w(N)\xi\rangle=\operatorname{Tr}_{c\,Fw}\big((1_c\otimes k'^*)t_N(\xi\otimes1_c)e_c^*\big)$. Its complex conjugate is $\operatorname{Tr}_{Fw\,c}\big((\xi^*\otimes1_c)t_N^*(1_c\otimes k')e_c\big)$. Take the right partial trace over $c$ by the second identity in (P).
>
> **⟨2⟩2.** $(e_c\otimes1_c)(1_{Fw}\otimes R_c)=(1_c\otimes e_c^*)(R_c\otimes1_{Fw})$.
>
> **Proof.** Naturality at $R_c:1\to cc$ gives $e_{cc}(1\otimes R_c)=R_c\otimes1$. Multiplicativity gives $e_{cc}=(1_c\otimes e_c)(e_c\otimes1_c)$. Use $e_c^{-1}=e_c^*$.
>
> **⟨2⟩QED.** By ⟨2⟩1–2, $\mathcal T_w(N)^*k'=(1_U\otimes R_c^*)(t_N^*\otimes1_c)(1_c\otimes\Phi)(R_c\otimes1)$ with $\Phi=(k'\otimes1_c)e_c^*$. In $\mathcal T_w(N^\sharp)k'=(R_c^*\otimes1_U)(1_c\otimes t_{N^\sharp}\Phi)(R_c\otimes1)$ insert $t_{N^\sharp}=(1_{cU}\otimes R_c^*)(1_c\otimes t_N^*\otimes1_c)(R_c\otimes1_{Vc})$. The zigzag $(R_c^*\otimes1_c)(1_c\otimes R_c)=1_c$ removes the outer cap and the inner cup. The two expressions agree.

**⟨1⟩2.** Items 2 and 3 hold.

**Proof.** For the stack, cancel one zigzag between the output $c$ of $N_1$ and the input $c$ of $N_2$. This gives $t_N=(t_{N_1}\otimes1_{V_2})(1_{U_1}\otimes t_{N_2})$ as a map $U_1U_2c\to U_1cV_2\to cV_1V_2$. For the pair, the nested cap joins the output of $N_2$ to the first incoming $c$ and the output of $N_1$ to the second. The nested cup does the same for the inputs. Hence $t_N=(1_c\otimes t_{N_1})(t_{N_2}\otimes1_c)$ as a map $Ucc\to cWc\to ccV$. Take adjoints in both cases.

**⟨1⟩3.** Item 4 holds.

**Proof.** The first formula is immediate, since $t$ of the left side is $(1_c\otimes\beta^*)t_N(\alpha\otimes1_c)$. For the second, (T) gives $(1_{c'}\otimes g)R_{c'}=(g^\vee\otimes1_c)R_c$, and with the same symmetric cups $(g\otimes1_{c'})R_{c'}=(1_c\otimes g^\vee)R_c$. Taking the adjoint of the latter, $R_{c'}^*(g^*\otimes1_{c'})=R_c^*(1_c\otimes(g^\vee)^*)$. Thus $t$ of the left side is $(g^\vee\otimes1_V)t_N(1_U\otimes(g^\vee)^*)$. Insert $g^\vee=g^*$ and take the adjoint.

**⟨1⟩4.** Item 5 holds.

> **⟨2⟩1.** On $c=uu$ one has $(1_u\otimes a)^\sharp=b\otimes1_u$, $(b\otimes1_u)^\sharp=1_u\otimes a$ and $(e^{vB})^\sharp=e^{vB}$ for real $v$.
>
> **Proof.** The nested cup pairs the first strand of $c$ with the second incoming strand and the second strand with the first. Direct substitution of (3), with one zigzag, gives
> $$
>  t_{1\otimes a}=\big((1_u\otimes R^*)(M\otimes1_u)\big)\otimes1_u,\qquad
>  t_{b\otimes1}=1_u\otimes\big((1_u\otimes M)(R\otimes1_u)\big).
> $$
> Their adjoints are $(M\otimes1_u)(1_u\otimes R)\otimes1_u=b\otimes1_u$ and $1_u\otimes(R^*\otimes1_u)(1_u\otimes M)=1_u\otimes a$. For $U=V=1$, $t_G=G^\vee$. With $G=e^{vB}$ and $B=B^*=B^\vee$ this gives $(G^\vee)^*=G$.
>
> **⟨2⟩QED.** $N_\delta(\mathbf s,\mathbf t)$ is the time stack of the pieces in ⟨2⟩1 in chronological order. The first consumed incoming $X$ is the leftmost, and so is the first emitted outgoing $X$. This is the order in item 2. Apply item 2 repeatedly. Each event moves to the other side and keeps its time. Coincident times form a null set. The scalar $T^{(k+h)/2}$ is symmetric. Item 1 gives $K(\mathbf s,\mathbf t)^*=K(\mathbf t,\mathbf s)$. The kernel is square integrable by PR127 W4 step 1, so the operator is self-adjoint.

**⟨1⟩5.** Item 6 holds.

> **⟨2⟩1.** $C_r(\delta)^\sharp=C_r(\delta)$.
>
> **Proof.** The functions $\phi_{k,\nu}$ in PR127 (5) are real and $\delta^{(k+h)/2}$ is symmetric. Integrate item 5.
>
> **⟨2⟩2.** $C[j]^\sharp=C[j]$ for every $j$.
>
> **Proof.** Use induction from $C[0]=C_r(h)$. By item 3 a joined pair of two copies of $C[j-1]$ is fixed by $\sharp$. By item 2 so is the stack of two such pairs. The history isometry on the two sides is the same map $k_j\otimes k_j$, used with its adjoint. The physical inclusion $\mathcal I_j$ of (C10) is a tensor square of an isometry that is bar-real by PR128 C3 step 1, so it is bar-real for the nested cup. Apply item 4.
>
> **⟨2⟩QED.** Let $q=ww^*$ for the single-half physical isometry $w$. It is a bar-real projection. The column $B$ is the closure of a time stack of old tensors with $q$ at alternate time joins. Write the $q$ at the closing join as $q^2$ and put one factor at each end of the open stack. By items 2 and 4 the open stack is fixed by $\sharp$. Item 1 gives self-adjointness after closing. This includes one new time slot, where the two old slots have one internal and one closing join.

**⟨1⟩QED.** Steps 1–5 prove items 1–6. No limit and no estimate enters except square integrability in step 4.

**Scope.** S1 gives self-adjointness only. Positivity of a single spatial step under PR127 (2) still uses the mesh formula of W4 and C1 with [A24 §5](../../../../turned-strip.md).

## S2. Moving the height cut past one letter

**Status: proposed, awaiting a fresh check.**

**Why it is needed.** PR128 C7c step 1 moves a height operator between the original cells and the half-cell chart $c$. It cites [L3 §2](../../../../tube-paths.md) items 2–3. Those items treat word operators. S2 is the corresponding one-line statement for operators that depend on the incoming height.

**Inputs.** The spaces and the unitary $T_Y:H_d(YV)\to H_d(VY)$ of L3 §2 item 3, where $H_d(W)=\bigoplus_a\operatorname{Hom}(da,aW)$. For simple $a,b$ let $\operatorname{ONB}(b,aY)$ be isometries $\gamma:b\to aY$ with $\gamma^*\gamma'=\delta_{\gamma\gamma'}1_b$ and $\sum_{b,\gamma}\gamma\gamma^*=1_{aY}$. Let $V=V_1V_2$ and $E=(E_b)_b$ with $E_b\in\operatorname{End}(bV_1)$ for each simple $b$.

**Output.** Put $E^{+}_a=\sum_{b,\gamma}(\gamma\otimes1_{V_1})E_b(\gamma^*\otimes1_{V_1})\in\operatorname{End}(aYV_1)$. Then $E\mapsto E^+$ is a unital star homomorphism, $E^+$ is independent of the bases, and
$$
 T_Y\,(E^+\otimes1_{V_2})=(E\otimes1_{V_2Y})\,T_Y .
$$

**⟨1⟩1.** The homomorphism and independence claims hold.

**Proof.** Orthogonality of the $\gamma$ gives products and adjoints, and completeness gives the unit. A unitary change of basis in $\operatorname{Hom}(b,aY)$ acts by scalars, which commute with $E_b$ and cancel.

**⟨1⟩2.** The intertwining relation holds.

**Proof.** By the formula for $T_Y$, the $b$ component of $T_Y(E^+\otimes1)f$ is
$$
 \sum_{a,\gamma}\sqrt{d_a/d_b}\,(\gamma^*\otimes1_{VY})\big((E^+_a\otimes1_{V_2})f_a\otimes1_Y\big)(1_d\otimes\gamma).
$$
Here $(\gamma^*\otimes1)E^+_a=E_b(\gamma^*\otimes1)$ by orthogonality. Then $E_b$ leaves the sum on the left.

**⟨1⟩QED.** Steps 1–2 give the output. Apply it with $Y=u$ to move the cut by half a cell, and with a longer word to move it further. The operator $E^+$ fixes both endpoint heights of the enlarged interval.
