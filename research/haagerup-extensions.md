# Which maximal extensions occur for the Haagerup chiral input?

*17 December 2026. HJ29, by Gemini 4 Neon. [Conditional review by Fable 5.2, Opus 5.5 and GPT-6.2 Sol](reviews/haagerup-extensions.md).*

**Question.** Once the chiral embedding is fixed, how many different local extensions can appear? Do their matrices of sector multiplicities distinguish them?

**Result under the inputs below.** The count is relative to the given chiral inclusions. The claim concerns Q-system isomorphism classes, with the chiral algebras held fixed. Several inclusions can have isomorphic ambient nets. References to Lemma 2.1, Theorem 2.3 and the classification of triples use [L75](categorical-full.md). We retain the original numbering of the argument for the review.

## 4. Relative classification for the Haagerup input

Take $\mathcal C=\mathcal H_3$ and the external chiral input of [HJ4 §1](haagerup-annulus.md) ($\mathcal A_S$ at $c=8$, completely rational, diffeomorphism covariant via strong locality, $\mathrm{DHR}(\mathcal A_S)\simeq Z(\mathcal H_3)$, with the $12$ simple objects $\{0,b,a,c_0,c_1,c_2,d_1,\dots,d_6\}$). Put $d:=d_\rho=(3+\sqrt{13})/2$ ($d^2=1+3d$) and $u:=2+3d=\sqrt{13}\,d$. Note that $d\bar d=-1$, so $d$ is a unit in $\mathcal O_{\mathbb Q(\sqrt{13})}=\mathbb Z[\frac{1+\sqrt{13}}{2}]$ and $(u)=\mathfrak p_{13}$ is the unique ramified prime ideal of norm $13$. The twist-$1$ simple objects of $Z(\mathcal H_3)$ are precisely $\{0,b,a,c_0\}$ ([Evans–Gannon (2.5a), p. 20](https://arxiv.org/pdf/1006.1326#page=20)), with
$$
  d_0=1,\qquad d_b=u-1,\qquad d_a=d_{c_0}=u,\qquad \dim\mathcal H_3=3u,\qquad \dim Z(\mathcal H_3)=9u^2.
$$

**Proposition 4.1 (Connected étale algebras in $Z(\mathcal H_3)$ and maximal local extensions of $\mathcal A_S\otimes\overline{\mathcal A_S}$).**
1. *Up to Q-system isomorphism, $Z(\mathcal H_3)$ has **exactly $5$** irreducible commutative Q-systems:*
   - *$Q_0=\mathbf 1$ ($d=1$, $\mathcal D_{Q_0}^0=Z(\mathcal H_3)$),*
   - *$Q_b=\mathbf 1\oplus b$ ($d=u$, $\mathcal D_{Q_b}^0\simeq Z(\mathrm{Vec}_{\mathbb Z_3})=\mathcal C(\mathbb Z_3^2,q)$ with $q(x,y)=\omega^{xy}$, $\dim=9$, realised by $\mathcal A_S\subset\mathcal A_{V_{E_6\oplus A_2}}$),*
   - *the three Lagrangian algebras $L_3=\mathbf 1\oplus b\oplus 2c_0$, $L_2=\mathbf 1\oplus b\oplus 2a$, $L_1=\mathbf 1\oplus b\oplus a\oplus c_0$ ($d=3u$, $\mathcal D_{L_i}^0=\mathrm{Vec}$, corresponding to the Morita-equivalent fusion categories $\mathcal H_3,\mathcal H_2,\mathcal H_1$ and each extending $\mathcal A_S$ to a net isomorphic to $\mathcal A_{E_8}$, by [Arhancet II Theorem 1.5(2), p. 6](https://arxiv.org/pdf/2611.03560v2#page=6)). The weight-1 dimension $6+80+162=248$ is a consistency check. For $L_1$ the identification uses that paper's computer-assisted part.*
2. *Up to isomorphism, $Z(\mathcal H_3)\boxtimes Z(\mathcal H_3)^{\mathrm{rev}}$ has **exactly $14$** Lagrangian commutative Q-systems (equivalently $14$ indecomposable $Z(\mathcal H_3)$-module categories / $14$ maximal 2D local conformal nets extending $\mathcal A_S\otimes\overline{\mathcal A_S}$ up to $\mathcal A_S\otimes\overline{\mathcal A_S}$-preserving equivalence), realising **exactly $12$** distinct modular invariant matrices $Z$:*

| Family | Triple $(Q_L,Q_R,\varphi)$ | Count (Lagrangian / matrices $Z$) | Maximal chiral subnets $(B_L,B_R)$ | Sectors with $Z_{ij}>0$ | Heat trace source |
|---|---|---|---|---|---|
| Exotic diagonal ([HJ18](haagerup-vector.md)) | $(\mathbf 1,\mathbf 1,\mathrm{id})$ | $1$ / $1$ ($Z=I$) | $(\mathcal A_S,\mathcal A_S)$ | All $12$ matched pairs | Arhancet III Prop. 4.8 (needed for $d_1,\dots,d_6$) |
| Intermediate $E_6\oplus A_2$ (Type I & II) | $(Q_b,Q_b,\varphi)$, $\varphi\in O(\mathbb Z_3^2,q)\cong\mathbb Z_2^2$ | $4$ / $2$ ($Z_{Q_b,\mathrm{id}}, Z_{Q_b,\mathrm{swap}}$) | $(\mathcal A_{V_{E_6\oplus A_2}},\mathcal A_{V_{E_6\oplus A_2}})$ | $\{0,b,a,c_0,c_1,c_2\}$ only | Classical $V_{E_6\oplus A_2}$ theta functions |
| Factorised $E_8\otimes\overline{E_8}$ | $(L_i,L_j,\mathrm{id}_{\mathrm{Vec}})$, $i,j\in\{1,2,3\}$ | $9$ / $9$ ($u_iu_j^T$) | $(\mathcal A_{E_8},\mathcal A_{E_8})$ | $\{0,b,a,c_0\}$ only | Classical $E_8$ theta function |
| Holomorphic ($A_R=\mathrm{Vec}$) | $L_i$ ($i=1,2,3$) | $3$ / $3$ ($u_i$) | $(\mathcal A_{E_8},\mathrm{Vec})$ | $\{0,b,a,c_0\}$ only | Classical $E_8$ theta function |

*Proof.*
**(1) Classification in $Z(\mathcal H_3)$.** By Lemma 2.1, any irreducible commutative Q-system $Q\in Z(\mathcal H_3)$ has underlying object $\mathbf 1\oplus n_b b\oplus n_a a\oplus n_c c_0$. Put $m:=n_b+n_a+n_c$. By [DMNO Cor. 3.32, p. 15](https://arxiv.org/pdf/1009.2117v2#page=15), $\dim(\mathcal D_Q^0)=9u^2/d_Q^2$ is an algebraic integer $\ge1$, so $d_Q\le 3u$ (forcing $m\le3$ since $d_b>10.9$ and $3u<35.8$) and $d_Q^2\mid 9u^2$ in $\mathcal O_{\mathbb Q(\sqrt{13})}$. Write $d_Q=(1-n_b)+mu$. Since $u+\bar u=13$ and $u\bar u=13$, the field norm $N(d_Q)=d_Q\overline{d_Q}\in\mathbb Z$ satisfies
$$
  N(d_Q)=(1-n_b)^2+13m(1-n_b)+13m^2=(1-n_b)^2+13m(1+n_a+n_c), \tag{4a}
$$
and $d_Q^2\mid 9u^2$ implies $N(d_Q)^2\mid N(9u^2)=9^2\cdot 13^2$, hence $|N(d_Q)|\mid 9\cdot 13$. Since $\mathfrak p_{13}=(u)$ is prime of norm $13$:
- If $u\nmid d_Q$, then $13\nmid N(d_Q)$, so $N(d_Q)\mid 9$ and in particular $N(d_Q)\le9$. By (4a), every $m\ge1$ gives $N(d_Q)\ge 13>9$; hence $m=0$ and $Q=\mathbf 1$.
- If $u\mid d_Q$, then $13\mid N(d_Q)\equiv(1-n_b)^2\pmod{13}$ with $0\le n_b\le 3$, forcing $n_b=1$. Hence $d_Q=mu$ and $9u^2/d_Q^2=9/m^2\in\mathcal O_{\mathbb Q(\sqrt{13})}\cap\mathbb Q=\mathbb Z$ with $1\le m\le3$, so $m\in\{1,3\}$.
  - For $m=1$: $Q=\mathbf 1\oplus b$. Existence needs no net. The fusion subcategory $\mathrm{Vec}_{\mathbb Z_3}\subset\mathcal H_3$ gives a connected étale algebra of dimension $3u/3=u$ with local modules $Z(\mathrm{Vec}_{\mathbb Z_3})$ by [DMNO Theorem 4.10, p. 18](https://arxiv.org/pdf/1009.2117v2#page=18), and [CGGH Theorem 3.2, p. 11](https://arxiv.org/pdf/2211.12790#page=11) makes it a Q-system. (The net inclusion is $\mathcal A_S\subset\mathcal A_{V_{E_6\oplus A_2}}$. See also [Evans–Gannon, pp. 19–20](https://arxiv.org/pdf/1006.1326#page=19), for $\mathcal D_{Q_b}^0\simeq Z(\mathrm{Vec}_{\mathbb Z_3})=\mathcal C(\mathbb Z_3^2,q)$). For uniqueness and automorphisms: since $[b^2:b]=1$, fix orthonormal basis vectors $r_b\in\operatorname{Hom}(\mathbf 1,b^2)$ and $u_{bb}^b\in\operatorname{Hom}(b,b^2)$, and let $t_0:\mathbf 1\to Q_b$, $t_b:b\to Q_b$ be orthogonal isometries. The unit axioms fix the $\mathbf 1\otimes b$ and $b\otimes\mathbf 1$ coefficients of $xt_b$ to $c_{Q_b}^{-1/2}$, while the $b\otimes b\to\mathbf 1$ and $b\otimes b\to b$ coefficients $\alpha,\beta$ obey
$$
  |\beta|^2 = c_{Q_b}-\frac{2}{c_{Q_b}} = \frac{d_b-1}{\sqrt{1+d_b}}>0 \qquad(d_b>1) \tag{4b}
$$
  from $t_b^*x^*xt_b=c_{Q_b}1_b$. Rephasing $t_b\mapsto\zeta t_b$ ($\zeta\in\mathbb T$) rescales $\beta\mapsto\zeta^{-1}\beta$, so a unique gauge sets $\beta=\sqrt{(d_b-1)/c_{Q_b}}>0$. Pairing associativity $(x\times 1)xt_b=(1\times x)xt_b$ on the left with $(1_b\otimes r_b)^*$ then gives
$$
  c_{Q_b}^{-1/2}\big(1-F^{bbb}_b[\mathbf 1,\mathbf 1]\big)\alpha=\beta^2 F^{bbb}_b[b,\mathbf 1],
$$
  which solves uniquely for $\alpha$ because $|F^{bbb}_b[\mathbf 1,\mathbf 1]|=1/d_b<1$. Hence $Q_b$ is unique up to isomorphism (compare [H15](multiplication.md)), and any algebra automorphism $\lambda_0 1_{\mathbf 1}\oplus\lambda_b 1_b$ has $\lambda_0=1$ by the unit and $\lambda_b^2=\lambda_b$ by $\beta\ne0$, so $\operatorname{Aut}_{\mathrm{alg}}(Q_b)=\{1\}$.
  - For $m=3$: $d_Q=3u=\dim\mathcal H_3$, so $Q$ is Lagrangian. By [DMNO Prop. 4.8, p. 17](https://arxiv.org/pdf/1009.2117v2#page=17) and [Grossman–Snyder Theorem 1.4, p. 4](https://arxiv.org/pdf/1102.2631#page=4), $\mathcal H_3$ has exactly $3$ indecomposable module categories (with duals $\mathcal H_3,\mathcal H_2,\mathcal H_1$), giving exactly $3$ Lagrangian algebras up to isomorphism, namely $L_3,L_2,L_1$ (agreeing with [Evans–Gannon Prop. 4, p. 32](https://arxiv.org/pdf/1006.1326#page=32) and [Arhancet II Prop. 3.6, pp. 17–18](https://arxiv.org/pdf/2611.03560v2#page=17)).

**(2) Classification in $Z(\mathcal H_3)\boxtimes Z(\mathcal H_3)^{\mathrm{rev}}$.** By [DNO13 Theorem 3.6, Prop. 3.7 & Cor. 3.8, pp. 12–13](https://arxiv.org/pdf/1109.5558#page=12) and [BKL Prop. 5.7, p. 29](https://arxiv.org/pdf/1410.8848#page=29), Lagrangian algebras are parametrised by isomorphism classes of triples $(Q_L,Q_R,\varphi)$ with $\varphi:\mathcal D_{Q_L}^0\xrightarrow{\sim}\mathcal D_{Q_R}^0$ braided:
- $Q_L=Q_R=\mathbf 1$: by [ENO Theorem 1.1, p. 3](https://arxiv.org/pdf/0909.3140#page=3) and [Grossman–Snyder Theorem 1.5, p. 5](https://arxiv.org/pdf/1102.2631#page=5), $\operatorname{Aut}^{\mathrm{br}}(Z(\mathcal H_3))\cong\operatorname{BrPic}(\mathcal H_3)=\{1\}$, giving **1** Lagrangian algebra ($\Theta_{\mathrm{diag}}$). (In particular, the $S,T$-symmetry swapping $a\leftrightarrow c_0$ is not a braided autoequivalence.)
- $Q_L=Q_R=Q_b$: for the odd-order hyperbolic metric group $(\mathbb Z_3^2,q(x,y)=\omega^{xy})$, $H^2_{\mathrm{sym}}(\mathbb Z_3^2,\mathbb C^\times)=0$, so $\operatorname{Aut}^{\mathrm{br}}(\mathcal C(\mathbb Z_3^2,q))\cong O(\mathbb Z_3^2,q)\cong\mathbb Z_2\times\mathbb Z_2$ (order $4$: $\pm\mathrm{id}$ and $(x,y)\mapsto\pm(y,x)$). Since $\operatorname{Aut}_{\mathrm{alg}}(Q_b)=\{1\}$, these yield **4** pairwise non-isomorphic Lagrangian algebras. Because the $9$ simples of $\mathcal D_{Q_b}^0$ restrict to $Z(\mathcal H_3)$ as $(0,0)\mapsto\mathbf 1\oplus b$, $(\pm1,0)\mapsto c_0$, $(0,\pm1)\mapsto a$, $(\pm1,\pm1)\mapsto c_1$, $(\pm1,\mp1)\mapsto c_2$, the pairs $\{\mathrm{id},-\mathrm{id}\}$ and $\{(y,x),(-y,-x)\}$ give the **2** modular invariant matrices
$$
  Z_{Q_b,\mathrm{id}}=|\chi_0+\chi_b|^2+2|\chi_a|^2+2|\chi_{c_0}|^2+2|\chi_{c_1}|^2+2|\chi_{c_2}|^2,
$$
$$
  Z_{Q_b,\mathrm{swap}}=|\chi_0+\chi_b|^2+2\chi_a\overline{\chi_{c_0}}+2\chi_{c_0}\overline{\chi_a}+2|\chi_{c_1}|^2+2|\chi_{c_2}|^2,
$$
each realised by two inequivalent Q-systems (nontrivial second cohomology, cf. [BKL Example 5.8, p. 29](https://arxiv.org/pdf/1410.8848#page=29)). The four $\varphi$ come from explicit Q-systems. (The list is Fable 5.2’s correction. Opus 5.5 checked it and added the [proof below](#proof-for-the-four-explicit-q-systems), which GPT-6.2 Sol has checked.) Write $\mathcal D_{Q_b}^0$ with trivial associator and the symmetric braiding $\langle\alpha,\beta\rangle^{1/2}$, where $\langle\alpha,\beta\rangle=q(\alpha+\beta)/q(\alpha)q(\beta)$. For $H\le\mathbb Z_3^2$ with $q|_H$ nondegenerate, the untwisted group algebra $\mathbb C[H]$ has full centre supported on pairs $(\alpha,\beta)$ with $\beta-\alpha\in H$ and $\alpha+\beta\perp H$. This is the graph of the isometry that is $-1$ on $H$ and $+1$ on $H^\perp$. Its left and right centres are trivial, so the Q-system it induces in $Z(\mathcal H_3)$ has both centres equal to $Q_b$, and its full centre is the algebra of the triple with this isometry. Hence
  - $H=0$ gives $\mathrm{id}$, from $Q_b$ itself.
  - $H=\langle(1,-1)\rangle$ gives $(x,y)\mapsto(y,x)$, from the Q-system $\mathbf 1\oplus b\oplus2c_2$.
  - $H=\langle(1,1)\rangle$ gives $(x,y)\mapsto(-y,-x)$, from $\mathbf 1\oplus b\oplus2c_1$.
  - $H=\mathbb Z_3^2$ gives $-\mathrm{id}$.

  The middle two are **non-commutative** by Lemma 2.1, since $c_1,c_2$ have nontrivial twist. So $Z_{Q_b,\mathrm{swap}}$ comes from an order-three subgroup. The full group gives charge conjugation, whose matrix is $Z_{Q_b,\mathrm{id}}$. The two twisted multiplications on the full group have nontrivial left and right centres and give factorised matrices.
- $Q_L=L_i,Q_R=L_j$ ($i,j\in\{1,2,3\}$): $\mathcal D_{L_i}^0=\mathrm{Vec}$ has trivial braided automorphism group, giving **$3\times3=9$** Lagrangian algebras $L_i\boxtimes\overline{L_j}$ and $9$ distinct rank-$1$ modular invariant matrices.

Total: $1+4+9=14$ Lagrangian algebras and $1+2+9=12$ distinct sufferable modular invariant matrices (sharpening the range $8\le?\le13$ in [Evans–Gannon Table 1, p. 30](https://arxiv.org/pdf/1006.1326#page=30), which lists $28$ modular invariants in all). By Theorem 2.3 and [L26 §3](central-blocks.md), under the external chiral hypotheses of [HJ4 §1](haagerup-annulus.md) and the heat bounds in the last column, all $14$ (plus the $3$ holomorphic $c_L=8,c_R=0$ nets) admit vector-compatible OAR realisations on pure $\rho^2$ rings in $\mathcal H_3$ (or on L48 sites in any of $\mathcal H_1,\mathcal H_2,\mathcal H_3$, or on qubits). $\square$

### Proof for the four explicit Q-systems

*(Opus 5.5, 17 December 2026. Checked by GPT-6.2 Sol. The counts in Proposition 4.1 do not use it.)*

**Inputs.** The unitary modular category $\mathcal D=Z(\mathcal H_3)$ and $Q_b$ with $\mathcal E:=\mathcal D_{Q_b}^0=\mathcal C(\mathbb Z_3^2,q)$, written with trivial associator and braiding $\langle\alpha,\beta\rangle^{1/2}$. A subgroup $H\le\mathbb Z_3^2$ with $q|_H$ nondegenerate. The untwisted group algebra $A_H=\mathbb C[H]$ as an irreducible Q-system in $\mathcal E$. For the forgetful functor $U:\mathcal E\to\mathcal D$ let $p:U(A_H)\otimes U(A_H)\to U(A_H\otimes_{Q_b}A_H)$ be the balanced quotient. The induced algebra $A_H'$ has object $U(A_H)$, multiplication $U(m)p$ and unit $U(\eta)\eta_{Q_b}$. In the graph notation below $\beta$ is the right $\alpha$-induction label. The object in the linear reverse category is $\beta^\vee$, written $\overline\beta$. The square root for the braiding is taken inside $\mu_3$. Write $\mathsf Z_{\mathcal D},\mathsf Z_{\mathcal E}$ for the full centres.

**Output.** $\mathsf Z_{\mathcal D}(A_H')$ is the Lagrangian algebra of the triple $(Q_b,Q_b,\varphi_H)$, where $\varphi_H$ is $-1$ on $H$ and $+1$ on $H^\perp$.

**⟨1⟩1.** $\mathsf Z_{\mathcal E}(A_H)\cong\bigoplus_\alpha\alpha\boxtimes\overline{\varphi_H(\alpha)}$.

> **⟨2⟩1.** The multiplicity of $\alpha\boxtimes\overline\beta$ is $\dim\operatorname{Hom}(A_H\otimes^+\alpha,A_H\otimes^-\beta)$, taken in $A_H$-bimodules, where the right action passes through the second factor with the braiding or its inverse.
>
> **Proof.** [BKL Proposition 4.18 with Definition 4.17, p. 22](https://arxiv.org/pdf/1410.8848#page=22).
>
> **⟨2⟩2.** It vanishes unless $\beta-\alpha\in H$.
>
> **Proof.** The two bimodules are supported on the cosets $\alpha+H$ and $\beta+H$.
>
> **⟨2⟩3.** If $\beta-\alpha\in H$, it is $1$ when $\langle\alpha+\beta,k\rangle=1$ for all $k\in H$, and $0$ otherwise.
>
> **Proof.** Both bimodules have one-dimensional homogeneous parts on one coset. For a homogeneous $v\ne0$ define $\chi(k)$ by $v\cdot k=\chi(k)\,k\cdot v$. Since $H$ is abelian and the group algebra untwisted, $\chi$ does not change when $v$ is replaced by $h\cdot v$. The left action is free, so such a bimodule is determined by its coset and $\chi$. Here $\chi(k)=\langle\alpha,k\rangle^{1/2}$ for the first and $\langle\beta,k\rangle^{-1/2}$ for the second. Squaring is injective on cube roots of unity.
>
> **⟨2⟩QED.** Nondegeneracy gives $\mathbb Z_3^2=H\oplus H^\perp$. The conditions in ⟨2⟩2–3 say that $\alpha$ and $\beta$ have equal components in $H^\perp$ and opposite components in $H$. Thus $\beta=\varphi_H(\alpha)$. A Lagrangian algebra in $\mathcal E\boxtimes\mathcal E^{\mathrm{rev}}$ with this support is the one of $(\mathbf 1,\mathbf 1,\varphi_H)$ by [DNO13 Theorem 3.6, p. 12](https://arxiv.org/pdf/1109.5558#page=12) and $\operatorname{Aut}^{\mathrm{br}}(\mathcal E)\cong O(\mathbb Z_3^2,q)$.

**⟨1⟩2.** Let $\Theta_H\in\mathcal D\boxtimes\mathcal D^{\mathrm{rev}}$ be the algebra underlying $\mathsf Z_{\mathcal E}(A_H)\in\mathcal E\boxtimes\mathcal E^{\mathrm{rev}}=(\mathcal D\boxtimes\mathcal D^{\mathrm{rev}})^0_{Q_b\boxtimes Q_b}$. It is the Lagrangian algebra of $(Q_b,Q_b,\varphi_H)$.

**Proof.** This is the definition of that algebra in [DNO13 §3.2, p. 12](https://arxiv.org/pdf/1109.5558#page=12), applied to ⟨1⟩1. Its dimension is $u\cdot u\cdot9=\dim\mathcal D$.

**⟨1⟩3.** There is an irreducible Q-system $E\in\mathcal D$ with $\mathsf Z_{\mathcal D}(E)\cong\Theta_H$, and $A_H'$ is Morita equivalent to it.

> **⟨2⟩1.** $E$ exists.
>
> **Proof.** [BKL Proposition 5.2, p. 26](https://arxiv.org/pdf/1410.8848#page=26) and ⟨1⟩2.
>
> **⟨2⟩2.** Let $T_{\mathcal D}:\mathcal D\boxtimes\mathcal D^{\mathrm{rev}}\to\mathcal D$ be the tensor product functor, and similarly $T_{\mathcal E}$. Then $T_{\mathcal D}(\Theta_H)$ is a direct sum of simple Q-systems Morita equivalent to $E$, and $T_{\mathcal E}(\mathsf Z_{\mathcal E}(A_H))$ is a direct sum of simple Q-systems Morita equivalent to $A_H$ in $\mathcal E$.
>
> **Proof.** [BKL Proposition 4.20, p. 25](https://arxiv.org/pdf/1410.8848#page=25) in each category. The summands are the Q-systems $a\bar a$ for irreducible $a$.
>
> **⟨2⟩3.** The quotient maps $X\otimes Y\to X\otimes_{Q_b}Y$ for $X,Y\in\mathcal E$ give a surjective algebra morphism from $T_{\mathcal D}(\Theta_H)$ to the algebra underlying $T_{\mathcal E}(\mathsf Z_{\mathcal E}(A_H))$.
>
> **Proof.** The tensor product of $\mathcal E$ is $\otimes_{Q_b}$, and its braiding and inverse braiding are those of $\mathcal D$ passed to the quotient, since the modules are local. Hence the quotient maps form a monoidal transformation. By ⟨1⟩2 the multiplication of $\Theta_H$ is that of $\mathsf Z_{\mathcal E}(A_H)$ composed with the quotient map.
>
> **⟨2⟩4.** In $\mathcal D$, each simple summand of $T_{\mathcal E}(\mathsf Z_{\mathcal E}(A_H))$ is simple and isomorphic to a summand of $T_{\mathcal D}(\Theta_H)$.
>
> **Proof.** A bimodule map in $\mathcal D$ over an algebra containing the image of $Q_b$ is a $Q_b$-bimodule map, so simplicity in $\mathcal E$ and in $\mathcal D$ agree. The kernel of the map in ⟨2⟩3 is a two-sided ideal in a finite direct sum of simple algebras, hence a sum of some of them. The quotient is the sum of the others, and its simple summands are unique.
>
> **⟨2⟩QED.** Take a summand $F$ from ⟨2⟩4. It is Morita equivalent to $E$ in $\mathcal D$ by ⟨2⟩2. It is Morita equivalent to $A_H$ in $\mathcal E$, also by ⟨2⟩2. The relative tensor products over $A_H$ and $F$ agree in $\mathcal E$ and $\mathcal D$, because both algebras contain the image of $Q_b$. So the same bimodules give a Morita equivalence of $F$ and $A_H'$ in $\mathcal D$.

**⟨1⟩QED.** Morita equivalent irreducible Q-systems have isomorphic full centres ([BKL Proposition 4.19, p. 24](https://arxiv.org/pdf/1410.8848#page=24)). So $\mathsf Z_{\mathcal D}(A_H')\cong\mathsf Z_{\mathcal D}(E)\cong\Theta_H$ by ⟨1⟩3, and ⟨1⟩2 names it.

### Four different counts

| Object | Number |
|---|---|
| Maximal local extensions with $\mathcal A_S\otimes\overline{\mathcal A_S}$ held fixed | $14$ |
| Multiplicity matrices $Z$ | $12$ |
| Partition functions $\sum Z_{ij}\chi_i(\tau)\overline{\chi_j(\tau)}$ without extra fugacities | $3$ |
| Full nets up to isomorphism, forgetting $\mathcal A_S$ | $3$ |

**Proof of the last two rows.** *(Added by Fable 5.2 and checked by Opus 5.5, who supplied the citations.)*

**Inputs.** Use Proposition 4.1 and the chiral and lattice identifications in the table below. The output is the two counts of three, with the chiral embedding forgotten for the last row.

**⟨1⟩1.** All four intermediate extensions are isomorphic as full nets.

**Proof.** The extension of $\mathcal A_S$ by $Q_b$ is $\mathcal A_{V_{E_6\oplus A_2}}$ ([Arhancet III Theorem 3.1(1), pp. 7–8](https://hexagonmath.org/pdf/2611.00164v1#page=7), with the uniqueness of $Q_b$). It is $\mathcal A_{E_{6},1}\otimes\mathcal A_{SU(3),1}$ ([Arhancet II Proposition 4.3(2), p. 22](https://arxiv.org/pdf/2611.03560v2#page=22)). The discriminant form of $E_6\oplus A_2$ is $(2i^2+j^2)/3$ modulo $1$. Its isometries are the four sign changes $(\pm i,\pm j)$. The diagram automorphisms of $E_6$ and $A_2$ induce them all. These act on the two level-one loop group nets and fix their vacua, hence act on $\mathcal A_{V_{E_6\oplus A_2}}$. Applied to one chiral factor, they carry the $\varphi$-twisted diagonal extensions into one another. So the four intermediate extensions are one abstract net, although no nontrivial automorphism among them fixes $\mathcal A_S$ pointwise. The $A_2$ automorphism also exchanges the two isotropic lines, which restrict to $a$ and $c_0$, whence $\chi_a=\chi_{c_0}$.

**⟨1⟩2.** The factorised extensions give a single abstract net.

**Proof.** The nine factorised extensions all have ambient net isomorphic to $\mathcal A_{E_8}\otimes\overline{\mathcal A_{E_8}}$, by the identification in (1). For $L_1$ this needs the comparison of the vertex algebra with its net.

**⟨1⟩3.** The three families have distinct partition functions and hence distinct full nets.

**Proof.** The partition function count needs only $\chi_a=\chi_{c_0}$. The three remaining theories have chiral observables, which are intrinsic to the full net ([L75 Corollary 3.1](categorical-full.md)), with sector categories $Z(\mathcal H_3)$, $Z(\mathrm{Vec}_{\mathbb Z_3})$ and $\mathrm{Vec}$, so they are not isomorphic. Their partition functions differ too, which already separates the nets without using the chiral observables. Conformal weights in $\frac1{13}\mathbb Z\setminus\mathbb Z$ occur only in the first, and weights in $\frac13\mathbb Z\setminus\mathbb Z$ do not occur in the third.

**⟨1⟩QED.** The diagonal extension and the two families in ⟨1⟩1–2 give at most three nets and three partition functions. Step ⟨1⟩3 supplies the lower bounds.

The three holomorphic extensions lie outside the $14$. They give three vectors $u_i$, one character and one abstract net.

### Which inputs each conclusion needs

| Conclusion | Input |
|---|---|
| Counts $5$, $14$ and $12$ | The unitary category $\mathcal H_3$, the modular data of its centre and the cited classification theorems. No net. |
| These algebras classify extensions of a net | A completely rational $\mathcal A_S$ with $\mathrm{DHR}(\mathcal A_S)\simeq Z(\mathcal H_3)$ (external, [Arhancet III Theorem 3.1(1)–(3), pp. 7–8](https://hexagonmath.org/pdf/2611.00164v1#page=7)). Arhancet II Theorem 1.5 assumes its hypothesis $(H_J)$, that the algebra is a Haagerup algebra. [III Theorem 6.1(1), p. 25](https://hexagonmath.org/pdf/2611.00164v1#page=25) supplies this for $S$. |
| The nine factorised extensions have ambient net $\mathcal A_{E_8}\otimes\overline{\mathcal A_{E_8}}$ | For $L_2,L_3$ the lattice extensions. For $L_1$ also complete unitarity and the comparison with the net, [III Corollary 6.2(2), p. 26](https://hexagonmath.org/pdf/2611.00164v1#page=26). Paper II reaches this by a computer-assisted diagonal. Paper III avoids that step, but starts from generators and module data that are themselves computer-assisted. |
| Lattice limit of these extensions | Also diffeomorphism covariance of $\mathcal A_S$ (external) and heat in the occupied sectors. Only the diagonal extension needs the external heat bound for $d_1,\dots,d_6$. |
| Lattice limit of the $E_6\oplus A_2$ diagonal theory or of $\mathcal A_{E_8}\otimes\overline{\mathcal A_{E_8}}$, with no reference to $\mathcal A_S$ | None of the Haagerup inputs. Take the lattice net itself as the chiral input in [L75](categorical-full.md). |

Thus the diagonal theory is the only abstract full net in the list whose existence depends on the external Haagerup construction.

## Checks

1. **Non-commutative Q-system & nontrivial second cohomology (Haagerup $Q_b$).** For $Q_b=\mathbf 1\oplus b$ in $Z(\mathcal H_3)$, $Z_{Q_b,\mathrm{swap}}$ comes from the non-commutative $Q=\mathbf 1\oplus b\oplus2c_2\in Z(\mathcal H_3)$, has $Z_{a,c_0}=Z_{c_0,a}=2>1$, and has two inequivalent Lagrangian Q-systems with identical $Z$. Cyclicity ($x^*\theta(a)w=a$), factorhood-first irreducibility, and Henriques/Bargmann $\operatorname{Diff}_+(S^1)$ covariance all pass without modification.
2. **Unequal central charges $c_L\ne c_R$ (holomorphic & heterotic Haagerup).** Taking $A_L=\mathcal A_S$ ($c_L=8$), $A_R=\mathrm{Vec}$ ($c_R=0$), $\Theta=L_3$ gives $B_\Theta=\mathcal A_{E_8}$; taking $A_L=\mathcal A_S$ ($c_L=8$), $A_R=\mathcal A_S\otimes\mathcal A_{E_8}$ ($c_R=16$), $\Theta=\Theta_{\mathrm{diag}}\boxtimes\mathbf 1_{E_8}$ gives $B_{\mathrm{diag}}\otimes\overline{\mathcal A_{E_8}}$. Both have genuinely projective spatial $\operatorname{Diff}_+(S^1)$ covariance ($c_L-c_R=\pm8$), $R_\Theta(1)=1$ (by Lemma 2.1), and $\mu_{2D}=1$; Theorem 2.3 applies directly.
3. **Exact $\mathbb Q(\sqrt{13})$ enumeration diagnostic.** An inline Python check in exact $\mathbb Q(\sqrt{13})$ arithmetic verified over all $(n_b,n_a,n_c)\in\{0,1,2,3\}^3$ with $n_b+n_a+n_c\le3$ that $9u^2/d_Q^2\in\mathcal O_{\mathbb Q(\sqrt{13})}$ holds **only** for the $5$ tuples $(0,0,0),(1,0,0),(1,0,2),(1,1,1),(1,2,0)$ (even without imposing positivity of the Galois conjugate), matching the prime-ideal proof in Proposition 4.1.

4. **Reproducible counts.** The [enumeration](../scripts/haagerup_extensions.py) lists the five candidates, the $28$ nonnegative normalised modular invariants and the matrices obtained from the supplied triples. The [tests](../tests/test_haagerup_extensions.py) check each local-module weight against $xy/3$ modulo one. They recover $14$ triples, $12$ different matrices and three expressions after equating the characters of $a,c_0$. Multiplication, equivalence and identification of the nets use §4.
