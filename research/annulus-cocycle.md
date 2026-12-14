# Consistent natural channel weights are endpoint weights

*Research note, 14 December 2026. Argument by GPT-6.3 Astra, rederived and written up by Sonnet 5.5 ([review](reviews/annulus-cocycle.md)). Opus 5.5 independently reviewed A13, so it is a reviewed result ([review](reviews/annulus-cocycle.md)).*

**Question.** [A9.3](annulus-local.md) shows that in a pointed category every positive vertex weighting that is independent of bracketing is a coboundary $g(c)/(g(a)g(b))$. Does this hold in every finite unitary fusion category, with weights allowed to mix fusion multiplicities?

**Answer in brief.** Yes (A13). Every positive natural family obeying exact rebracketing is $W_{a,b}=(G_a\otimes G_b)G_{ab}^{-1}$ for a positive natural automorphism $G$ of the identity. It is a scalar on each channel of $a\otimes b$ and has no internal spectrum. This is the vanishing of $H^2_{\rm DY}$, here proved by an explicit averaging.

## 1. Setting

$\mathcal C$ is a finite unitary fusion category with standard spherical duals, in a strict model. Simples have dimensions $d_x$ and $D^2=\sum_xd_x^2$. For $T\in\mathrm{End}(y\otimes x)$ the unnormalised partial trace is
$$\mathrm{ptr}_x(T)=(1_y\otimes\widetilde{\rm ev}_x)(T\otimes1_{x^*})(1_y\otimes\widetilde{\rm coev}_x)\in\mathrm{End}(y),$$
so $\mathrm{ptr}_x(T\otimes1_x)=d_xT$. The proof uses three standard facts. $\mathrm{ptr}_x$ commutes with spectators and with conjugation of $y$ by morphisms. $\mathrm{ptr}_{Z\otimes x}=\mathrm{ptr}_Z\circ\mathrm{ptr}_x$. For $w\colon Z\to c$, $\mathrm{ptr}_c\big((1\otimes w)S(1\otimes w^*)\big)=\mathrm{ptr}_Z\big(S(1\otimes w^*w)\big)$.

## 2. Result and proof

**A13.** Let $W_{a,b}\in\mathrm{End}(a\otimes b)$ be positive invertible, natural in $a$ and $b$, with
$$W_{ab,c}(W_{a,b}\otimes1_c)=W_{a,bc}(1_a\otimes W_{b,c}).\tag{R}$$
Then there is a natural self-adjoint $\Psi_a\in\mathrm{End}(a)$ with
$$W_{a,b}=\exp\big(\Psi_a\otimes1+1\otimes\Psi_b-\Psi_{ab}\big)=(G_a\otimes G_b)\,G_{ab}^{-1},\qquad G=e^{\Psi}.$$
For simple $a,b$, on the whole $c$-isotypic part of $ab$, multiplicity space included, $W_{a,b}$ is the scalar $g(a)g(b)/g(c)$ with $g=e^{\psi}$.

*Proof.* **Logarithm.** $W_{a,b}\otimes1_c$ is an endomorphism of $ab$, so naturality of $W_{\cdot,c}$ makes it commute with $W_{ab,c}$. Likewise $1_a\otimes W_{b,c}$ commutes with $W_{a,bc}$. So the logarithm $K=\log W$ turns each side of (R) into a sum:
$$K_{ab,c}+K_{a,b}\otimes1_c=K_{a,bc}+1_a\otimes K_{b,c}.\tag{1}$$
$K$ is self-adjoint and natural, since an intertwiner of positive operators intertwines their logarithms.

**Averaging.** For any object $a$ put $\Psi_a=D^{-2}\sum_cd_c\,\mathrm{ptr}_cK_{a,c}$, over simple $c$. It is self-adjoint and natural in $a$. Rearrange (1) as $K_{a,b}\otimes1_c=K_{a,bc}+1_a\otimes K_{b,c}-K_{ab,c}$, apply $D^{-2}\sum_cd_c\,\mathrm{ptr}_c$, and use $\sum_cd_c^2=D^2$. The left side is $K_{a,b}$, the second term gives $1_a\otimes\Psi_b$ and the third gives $\Psi_{ab}$. By the sliding identity below, the first gives $\Psi_a\otimes1_b$. Hence
$$K_{a,b}=\Psi_a\otimes1+1\otimes\Psi_b-\Psi_{ab}.$$

**Sliding identity.** $\sum_cd_c\,\mathrm{ptr}_cK_{a,bc}=\sum_xd_x(\mathrm{ptr}_xK_{a,x})\otimes1_b$. Naturality in $b$ reduces to $b$ simple. Naturality in the second slot gives $K_{a,bc}=\sum_{x,v}(1_a\otimes v)K_{a,x}(1_a\otimes v^*)$, where $x$ runs over simples and $v$ over an orthonormal basis of $\mathrm{Hom}(x,bc)$, meaning $v'^*v=\delta_{vv'}1_x$. So it suffices to show, for $T\in\mathrm{End}(a\otimes x)$,
$$\sum_{c,v}d_c\,\mathrm{ptr}_c\big[(1_a\otimes v)T(1_a\otimes v^*)\big]=d_x\,\mathrm{ptr}_x(T)\otimes1_b.\tag{2}$$

*(i) Rotation.* Put $w_v=(\mathrm{ev}_b\otimes1_c)(1_{\bar b}\otimes v)\colon\bar bx\to c$. The zig-zag identity gives $v=(1_b\otimes w_v)(\mathrm{coev}_b\otimes1_x)$.

*(ii) Orthogonality.* For $v,v'$ with the same $c$, $w_vw_{v'}^*\in\mathrm{End}(c)=\mathbb C1_c$ is the left partial trace of $vv'^*$ over $b$. Its trace is $\mathrm{Tr}(v'^*v)=\delta_{vv'}d_x$, so $w_vw_{v'}^*=(d_x/d_c)\delta_{vv'}1_c$. Thus $\sqrt{d_c/d_x}\,w_v^*\colon c\to\bar bx$ are isometries with orthogonal ranges, and ranges for distinct $c$ are orthogonal by Schur's lemma. By (i), $v\mapsto w_v$ is injective, and $N_{bc}^x=N_{\bar bx}^c$, so they exhaust the decomposition of $\bar bx$. Hence
$$\sum_{c,v}d_c\,w_v^*w_v=d_x1_{\bar bx}.$$

*(iii) Substitution.* By (i), $(1_a\otimes v)T(1_a\otimes v^*)=(1_{ab}\otimes w_v)S(1_{ab}\otimes w_v^*)$, with $S=(1_a\otimes\mathrm{coev}_b\otimes1_x)T(1_a\otimes\mathrm{coev}_b\otimes1_x)^*$. Cycling $w_v$ to its adjoint and summing with (ii),
$$\text{LHS of (2)}=d_x\,\mathrm{ptr}_{\bar b x}(S)=d_x\,\mathrm{ptr}_{\bar b}\big(V\,\mathrm{ptr}_x(T)\,V^*\big),\quad V=1_a\otimes\mathrm{coev}_b.$$
Finally $\mathrm{ptr}_{\bar b}(\mathrm{coev}_b\mathrm{coev}_b^*)=1_b$ by the conjugate equations, which gives (2).

**Exponentiation.** Each $\Psi_a$ lies in the centre of $\mathrm{End}(a)$, so $\Psi_{ab}$ commutes with $\Psi_a\otimes1$ and $1\otimes\Psi_b$. The three exponentials factor, which gives the stated form. $G_a$ acts as $g(c)$ on the $c$-isotypic part of $a$. $\square$

*Reading.* Natural weights that satisfy (R) exactly can only be paid at the endpoints. The weights telescope along every tree as in A9.2, so A13 is the converse of that sufficiency under exact positivity and naturality. No channel exponent $\Delta_c$ survives in the interior, however the multiplicity spaces are mixed.

## 3. Scope

- *Matrix equality.* (R) is an identity in $\mathrm{End}(abc)$ for every triple. An equality of partition functions or traces is weaker and is not covered.
- *No geometry.* Nothing here concerns sewing in which a crossing move changes the pants decomposition or the moduli. Weights that compensate through changed moduli are excluded, as in the reading after A9.
- *Positivity.* It gives real logarithms. For phases the statement fails. On $\mathrm{Vec}_{\mathbb Z_2^2}$ the scalars $W_{a,b}=(-1)^{a_1b_2}$ obey (R) and are not a coboundary, reflecting $H^2(\mathbb Z_2^2,U(1))\ne0$.
- *Hypotheses.* Naturality in both arguments is assumed, as is a strict model. Uniqueness of $\Psi$ is not claimed.

## 4. Diagnostics

For $G=S_3,A_4,\mathbb Z_2^2$ (where $A_4$ has $3\otimes3\supset2\cdot3$) the space of conjugation-invariant additive cocycles in $\mathbb C[G]^{\otimes2}$ has dimension $3,4,4$, equal to the number of classes, which is the dimension of the coboundaries $\delta\Psi$ with $\Psi$ central. This tests the linear statement for $\mathrm{Rep}(G)$ only. Neither positivity nor non-group categories are tested. The script is uncommitted scratch.

## 5. References

- A. Gainutdinov, J. Haferkamp, C. Schweigert, *Davydov–Yetter cohomology, comonads and Ocneanu rigidity*, [arXiv:1910.06094](https://arxiv.org/abs/1910.06094), Adv. Math. 2022. Definition 3.4 with (3.10)–(3.11): $C^n_{\rm DY}(\mathcal C)=\mathrm{Nat}(\otimes^n,\otimes^n)$. For $n=1,2$ the differentials are the maps above, so $K$ is a 2-cocycle of $C^\bullet_{\rm DY}(\mathrm{id}_{\mathcal C})$. §3.5: $H^n_{\rm DY}=0$ for $n>0$ for fusion categories. A13 is this vanishing in a self-adjoint explicit form and has no novelty.
- P. Etingof, D. Nikshych, V. Ostrik, *On fusion categories*, Ann. Math. 162 (2005), §7, as cited by that paper for the original proof. Not read directly.
