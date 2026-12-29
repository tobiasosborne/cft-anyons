# Which moves preserve realisation?

*29 December 2026, by Claude Opus 5.6. Proposed. No signed review yet.*

**Question.** Let $\mathfrak R$ be the class of fusion categories $\mathcal C$ with $Z(\mathcal C)$ realised by a completely rational net. Under which operations is $\mathfrak R$ closed, and is it closed under graded extensions?

**Answer.** $\mathfrak R$ is closed under Morita equivalence, products, fusion subcategories and targets of surjective tensor functors. So bigger is harder and UR0 is a cofinality statement. For a faithful extension $\mathcal C$ of $\mathcal D$ by a finite group $G$, membership of $\mathcal C$ depends on the image of $G$ in $\operatorname{Aut}^{br}Z(\mathcal D)$ alone. The two cohomological choices never matter. What remains is exactly one analytic question, whether that image lifts to symmetries of some net with the representation category $Z(\mathcal D)$.

## 0. Conventions

Conventions, the labels X1–X10 and Lemma 0 are those of [relations.md](relations.md#0-conventions-and-imported-results). Further imports, all read in the source on 29 December 2026.

| Label | Statement used | Source |
|---|---|---|
| Y1 | For a fusion subcategory $\mathcal D\subset\mathcal C$ there is an étale subalgebra $\alpha(\mathcal D)\subset L_{\mathcal C}$ with $Z(\mathcal C)^0_{\alpha(\mathcal D)}\simeq Z(\mathcal D)$. This is an order-reversing bijection onto étale subalgebras of $L_{\mathcal C}$, with $\operatorname{FPdim}\alpha(\mathcal D)=\operatorname{FPdim}\mathcal C/\operatorname{FPdim}\mathcal D$. The inverse sends $K$ to the image of the local $K$-modules in $Z(\mathcal C)_{L_{\mathcal C}}=\mathcal C$. | [DMNO, Thm 4.10 with proof, pp. 18–19](https://arxiv.org/pdf/1009.2117#page=18) |
| Y2 | For connected étale $K\in Z(\mathcal E)$, $Z(\mathcal E)^0_K\simeq Z(\operatorname{Rep}_{\mathcal E}K)$. If $F\colon\mathcal E\to\mathcal C$ is a tensor functor with right adjoint $I$, then $I(1)$ lifts to an étale algebra of $Z(\mathcal E)$. It is connected if $F$ is not a direct sum of two tensor functors. The constructions $F\mapsto I(1)$ and $K\mapsto(\mathcal E\to\operatorname{Rep}_{\mathcal E}K)$ are mutually inverse for surjective $F$. | [DMNO, Rem. 3.19 and Thm 3.20, p. 13](https://arxiv.org/pdf/1009.2117#page=13) |
| Y3 | For connected étale $K\in\mathcal M$, connected étale algebras in $\mathcal M^0_K$ are the connected étale algebras of $\mathcal M$ containing $K$. | [DMNO, §3.6 and Prop. 3.16, p. 12](https://arxiv.org/pdf/1009.2117#page=12) |
| Y4 | Two fusion categories are Morita equivalent iff their centres are braided equivalent. | [Etingof–Nikshych–Ostrik, Thm 3.1 p. 9](https://arxiv.org/pdf/0809.3031#page=9) |
| Y5 | $\operatorname{BrPic}(\mathcal D)\simeq\operatorname{Aut}^{br}Z(\mathcal D)$. An invertible bimodule $\mathcal N$ goes to the $\Phi$ with $Y\cdot$ on $\mathcal N$ isomorphic to right action of $\Phi^{\pm1}(Y)$. | [ENO, Thm 1.1 p. 3 and §5.1 p. 27](https://arxiv.org/pdf/0909.3140#page=27) |
| Y6 | Faithful extensions of $\mathcal D$ by $G$ correspond to homotopy classes of maps $BG\to B\underline{\underline{\operatorname{BrPic}}}(\mathcal D)$. They are parametrised by a homomorphism $c\colon G\to\operatorname{BrPic}(\mathcal D)$, a point $M$ of a torsor over $H^2(G,\operatorname{Inv}Z(\mathcal D))$ and a point of a torsor over $H^3(G,\mathbb C^\times)$. The components of an extension are invertible bimodules. | [ENO, Thm 1.3 p. 4, Thm 7.7 p. 37 and §7.5 p. 38](https://arxiv.org/pdf/0909.3140#page=37) |
| Y7 | For a faithful $G$-extension $\mathcal C$ of $\mathcal D$, the relative centre $Z_{\mathcal D}(\mathcal C)$ is braided $G$-crossed with trivial component $Z(\mathcal D)$, and $Z_{\mathcal D}(\mathcal C)^G\simeq Z(\mathcal C)$. The element $g$ acts by $T_g$ with $X\otimes Y\simeq T_g(Y)\otimes X$ for $X\in\mathcal C_g$. | [Gelaki–Naidu–Nikshych, (24) p. 11 and Thm 3.5 p. 12](https://arxiv.org/pdf/0905.3117#page=12) |
| Y8 | If $\operatorname{Rep}(G)\subset Z(\mathcal C)$ is Tannakian and maps to $\mathrm{Vec}\subset\mathcal C$, it comes from a faithful $G$-grading of $\mathcal C$. Its de-equivariantised centraliser is the centre of the trivial component. | [ENO, Prop. 2.9 and proof, pp. 7–8](https://arxiv.org/pdf/0809.3031#page=7) |
| Y9 | For a finite group $G$ acting on a completely rational net $\mathcal A$, $\mathcal A^G$ is completely rational and $G\text{-}\mathrm{Loc}\,\mathcal A\simeq\operatorname{Rep}(\mathcal A^G)\rtimes\mathcal S$ as braided $G$-crossed categories, with $\mathcal S\simeq\operatorname{Rep}G$ the sectors in the vacuum space of $\mathcal A$ and $\operatorname{Rep}\mathcal A$ the trivial component. | [Müger, Prop. 4.1 and Thm 4.2 p. 29, Thm 3.18 p. 28](https://arxiv.org/pdf/math/0403322#page=28) |
| Y10 | For every finite $G$ and $\omega\in Z^3(G,U(1))$, $\mathrm{Vec}_G^\omega\in\mathfrak R$. | [L50](../../../chiral-groups.md#3-the-twisted-double), after Evans–Gannon, Thm 3 |

## 1. Domination

**Definition.** For fusion categories write $\mathcal E\trianglerighteq\mathcal D$ if $Z(\mathcal D)\simeq Z(\mathcal E)^0_K$ for a connected étale algebra $K\in Z(\mathcal E)$.

**Theorem M1.** *(a) If $\mathcal E\in\mathfrak R$ and $\mathcal E\trianglerighteq\mathcal D$, then $\mathcal D\in\mathfrak R$. More precisely, every net realising $Z(\mathcal E)$ has a local extension realising $Z(\mathcal D)$.*
*(b) $\mathcal E\trianglerighteq\mathcal D$ holds if $\mathcal D$ is Morita equivalent to $\mathcal E$, if $\mathcal D$ is a fusion subcategory of $\mathcal E$, and if there is a surjective tensor functor $\mathcal E\to\mathcal D$.*
*(c) $\mathcal E\trianglerighteq\mathcal D$ holds iff $\mathcal D$ is Morita equivalent to a fusion subcategory of a category Morita equivalent to $\mathcal E$.*
*(d) $\trianglerighteq$ is a preorder, $\mathcal E_1\boxtimes\mathcal E_2\trianglerighteq\mathcal E_i$, and $\mathfrak R$ is closed under $\boxtimes$. So $\mathfrak R$ is an ideal of a directed preorder.*

**⟨1⟩1.** (a) holds.
**Proof.** Lemma 0 with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal E)$ and the algebra $K$.

**⟨1⟩2.** (b) holds.

> **⟨2⟩1.** Morita equivalent categories dominate each other. **Proof.** Y4 with $K=1$.
>
> **⟨2⟩2.** A category dominates its fusion subcategories. **Proof.** Y1 with $K=\alpha(\mathcal D)$, which is connected as a subalgebra of the connected algebra $L_{\mathcal E}$.
>
> **⟨2⟩3.** If $F\colon\mathcal E\to\mathcal D$ is surjective, then $\mathcal E\trianglerighteq\mathcal D$.
> **Proof.** The unit of $\mathcal D$ is simple, so $F$ is not a direct sum of two tensor functors. By Y2 the algebra $K=I(1)\in Z(\mathcal E)$ is connected étale with $\operatorname{Rep}_{\mathcal E}K\simeq\mathcal D$ and $Z(\mathcal E)^0_K\simeq Z(\mathcal D)$.
>
> **⟨2⟩4. QED.** The three cases.

**⟨1⟩3.** (c) holds.

> **⟨2⟩1.** Suppose $Z(\mathcal E)^0_K\simeq Z(\mathcal D)$. There is a Lagrangian algebra $L\supset K$ of $Z(\mathcal E)$.
> **Proof.** Let $L$ correspond by Y3 to the algebra $L_{\mathcal D}$ in $Z(\mathcal D)\simeq Z(\mathcal E)^0_K$. A local $L$-module in $Z(\mathcal E)$ is a local $K$-module by restriction along $K\subset L$, and it is a local $L_{\mathcal D}$-module there. So $Z(\mathcal E)^0_L=(Z(\mathcal E)^0_K)^0_{L_{\mathcal D}}=\mathrm{Vec}$, and $L$ is Lagrangian by X1.
>
> **⟨2⟩2.** $\mathcal E'=Z(\mathcal E)_L$ is Morita equivalent to $\mathcal E$, with $L_{\mathcal E'}=L$. **Proof.** X1 and Y4.
>
> **⟨2⟩3.** There is a fusion subcategory $\mathcal D'\subset\mathcal E'$ with $Z(\mathcal D')\simeq Z(\mathcal D)$. **Proof.** Y1 for $K\subset L=L_{\mathcal E'}$.
>
> **⟨2⟩4. QED.** $\mathcal D'$ is Morita equivalent to $\mathcal D$ by Y4. Conversely, if $\mathcal D$ is Morita equivalent to $\mathcal D'\subset\mathcal E'$ with $\mathcal E'$ Morita equivalent to $\mathcal E$, then $Z(\mathcal D)\simeq Z(\mathcal D')\simeq Z(\mathcal E')^0_K$ by Y1, and $Z(\mathcal E')\simeq Z(\mathcal E)$ carries $K$ to $Z(\mathcal E)$.

**⟨1⟩4.** (d) holds.
**Proof.** Reflexivity is $K=1$. For transitivity let $Z(\mathcal E)^0_K\simeq Z(\mathcal D)$ and $Z(\mathcal D)^0_{K'}\simeq Z(\mathcal F)$. By Y3 $K'$ gives a connected étale algebra $\tilde K\supset K$ of $Z(\mathcal E)$, and as in ⟨1⟩3 ⟨2⟩1 its local modules are $Z(\mathcal F)$. $\mathcal E_i$ is a fusion subcategory of $\mathcal E_1\boxtimes\mathcal E_2$. If nets $\mathcal A_i$ realise $Z(\mathcal E_i)$, then $\mathcal A_1\otimes\mathcal A_2$ realises $Z(\mathcal E_1)\boxtimes Z(\mathcal E_2)\simeq Z(\mathcal E_1\boxtimes\mathcal E_2)$ by X9.

**⟨1⟩5. QED.** ⟨1⟩1–⟨1⟩4.

**Corollary M2 (cofinality).** *UR0 holds iff for every unitary fusion category $\mathcal C$ some $\mathcal E\in\mathfrak R$ dominates $\mathcal C$. In particular UR0 follows from UR0 on any class $\mathfrak K$ such that every unitary fusion category is a fusion subcategory, or the target of a surjective tensor functor, of a member of $\mathfrak K$.*

**⟨1⟩1. QED.** If UR0 holds take $\mathcal E=\mathcal C$. The converse and the second sentence are M1(a) and M1(b).

**Corollary M3 (modular input suffices).** *UR0 holds iff $\mathcal M\boxtimes\mathcal M^{rev}$ is realised for every unitary modular tensor category $\mathcal M$.*

**⟨1⟩1.** The forgetful functor $Z(\mathcal C)\to\mathcal C$ is a surjective tensor functor.
**Proof.** By X1, $\mathcal C\simeq Z(\mathcal C)_{L_{\mathcal C}}$ with the free module functor, and every module is a quotient of a free one.

**⟨1⟩2. QED.** $Z(\mathcal M)\simeq\mathcal M\boxtimes\mathcal M^{rev}$ by X2, so the right side is UR0 for the fusion categories $\mathcal M$. Conversely let $\mathcal C$ be unitary fusion. $\mathcal M=Z(\mathcal C)$ is unitary modular by X10, it lies in $\mathfrak R$ by hypothesis, and it dominates $\mathcal C$ by ⟨1⟩1 and M1(b).

## 2. Graded extensions. Only the image in $\operatorname{Aut}^{br}$ matters

**Theorem M4.** *Let $\mathcal C$ and $\mathcal C'$ be faithful extensions of one fusion category $\mathcal D$ by finite groups $G$ and $G'$, with homomorphisms $c$ and $c'$ to $\operatorname{BrPic}(\mathcal D)\simeq\operatorname{Aut}^{br}Z(\mathcal D)$. If $c(G)=c'(G')$, then $\mathcal C\in\mathfrak R\iff\mathcal C'\in\mathfrak R$. In particular, if $c$ is trivial, then $\mathcal C\in\mathfrak R\iff\mathcal D\in\mathfrak R$.*

For a surjection $\pi\colon\Gamma\to G$ of finite groups write $\pi^*\mathcal C=\bigoplus_{\gamma\in\Gamma}\mathcal C_{\pi(\gamma)}\boxtimes\gamma\subset\mathcal C\boxtimes\mathrm{Vec}_\Gamma$, and for $\omega\in Z^3(\Gamma,U(1))$ write $(\pi^*\mathcal C)^\omega\subset\mathcal C\boxtimes\mathrm{Vec}^\omega_\Gamma$ for the same objects with the associator of $\mathrm{Vec}_\Gamma^\omega$.

**⟨1⟩1.** If $\mathcal C\in\mathfrak R$, then $(\pi^*\mathcal C)^\omega\in\mathfrak R$ for all $\pi$ and $\omega$.
**Proof.** $\mathrm{Vec}_\Gamma^\omega\in\mathfrak R$ by Y10, the product is in $\mathfrak R$ by M1(d), and $(\pi^*\mathcal C)^\omega$ is a fusion subcategory of it.

**⟨1⟩2.** If $\pi^*\mathcal C\in\mathfrak R$, then $\mathcal C\in\mathfrak R$.
**Proof.** Forgetting the $\Gamma$-label is a tensor functor $\pi^*\mathcal C\to\mathcal C$, and it is surjective because $\pi$ is. Use M1(b).

**⟨1⟩3.** There are a finite group $\Gamma$, surjections $\pi\colon\Gamma\to G$ and $\pi'\colon\Gamma\to G'$, and $\omega\in Z^3(\Gamma,U(1))$ with $\pi'^*\mathcal C'\simeq(\pi^*\mathcal C)^\omega$.

> **⟨2⟩1.** Let $H=c(G)=c'(G')$ and $P=G\times_HG'$ with projections $p,p'$. These are surjective, and $cp=c'p'$.
> **Proof.** $c$ and $c'$ map onto $H$.
>
> **⟨2⟩2.** $p^*\mathcal C$ and $p'^*\mathcal C'$ are faithful $P$-extensions of $\mathcal D$ with the same homomorphism $cp$. Under Y6 the extension $p^*\mathcal C$ corresponds to the composite of the map for $\mathcal C$ with $Bp$.
> **Proof.** The component at $q\in P$ is the bimodule $\mathcal C_{p(q)}$ with the products of $\mathcal C$. This is the pullback of the data of Y6.
>
> **⟨2⟩3.** The $M$-data of the two extensions in ⟨2⟩2 differ by a class $z\in H^2(P,A)$, with $A=\operatorname{Inv}Z(\mathcal D)$ a finite abelian group and $P$ acting through $cp$. **Proof.** Y6.
>
> **⟨2⟩4.** Let $1\to A\to\Gamma\xrightarrow{\kappa}P\to1$ be the extension with class $z$. Then $\kappa^*z=0$ in $H^2(\Gamma,A)$.
> **Proof.** Choose a section $s$ with $s(q)s(r)=z(q,r)s(qr)$ and define $b\colon\Gamma\to A$ by $\gamma=b(\gamma)s(\kappa\gamma)$. Multiplying out $\gamma\delta$ gives $b(\gamma\delta)=b(\gamma)\cdot{}^{\kappa\gamma}b(\delta)\cdot z(\kappa\gamma,\kappa\delta)$. So $\kappa^*z$ is the coboundary of $b^{-1}$.
>
> **⟨2⟩5.** After pulling back along $\kappa$, the two extensions of $\mathcal D$ by the finite group $\Gamma$ have the same $c$ and equivalent $M$-data, and hence differ by a class in $H^3(\Gamma,\mathbb C^\times)$.
> **Proof.** The torsor difference is natural under pullback because both are cochain-level differences of maps on the $2$-skeleton. Use ⟨2⟩4 and Y6.
>
> **⟨2⟩6.** This class has a representative $\omega$ with values in $U(1)$. Changing the associator of a graded category by $\omega$ is the operation $(\cdot)^\omega$.
> **Proof.** $\mathbb C^\times/U(1)\cong\mathbb R$ is uniquely divisible, so its cohomology over a finite group vanishes in positive degree and $H^3(\Gamma,U(1))=H^3(\Gamma,\mathbb C^\times)$. The second claim is the definition of the $H^3$-action in Y6 and of $\mathrm{Vec}^\omega_\Gamma$.
>
> **⟨2⟩7. QED.** Take $\pi=p\kappa$ and $\pi'=p'\kappa$.

**⟨1⟩4. QED.** Let $\mathcal C\in\mathfrak R$. Then $(\pi^*\mathcal C)^\omega\in\mathfrak R$ by ⟨1⟩1, so $\pi'^*\mathcal C'\in\mathfrak R$ by ⟨1⟩3, so $\mathcal C'\in\mathfrak R$ by ⟨1⟩2. The roles are symmetric. For the last claim take $\mathcal C'=\mathcal D$ with $G'$ trivial.

## 3. What remains is a lift of symmetries

A finite group $\Gamma$ *acts on a net* $\mathcal A$ if it acts faithfully by unitaries fixing the vacuum, commuting with the Möbius group and preserving each $\mathcal A(I)$. It then acts on $\operatorname{Rep}\mathcal A$ by braided autoequivalences.

**Theorem M5.** *Let $\mathcal C$ be a faithful extension of $\mathcal D$ by a finite group $G$, with image $H=c(G)\subset\operatorname{Aut}^{br}Z(\mathcal D)$. The following are equivalent.*
*(i) $\mathcal C\in\mathfrak R$.*
*(ii) There are a completely rational net $\mathcal A$, a braided equivalence $\Phi\colon\operatorname{Rep}\mathcal A\to Z(\mathcal D)$ and a finite group $\Gamma$ acting on $\mathcal A$ such that the image of $\Gamma$ in $\operatorname{Aut}^{br}\operatorname{Rep}\mathcal A$ is $\Phi^{-1}H\Phi$.*

**⟨1⟩1.** (i) implies (ii), with $\Gamma=G$.

> **⟨2⟩1.** Let $\operatorname{Rep}\mathcal A_0\simeq Z(\mathcal C)$. The category $\operatorname{Rep}(G)\subset Z(\mathcal C)$ of Y7 has regular algebra $K=\operatorname{Fun}(G)$. Let $\mathcal A\supset\mathcal A_0$ be its extension by Lemma 0.
> **Proof.** $\operatorname{Fun}(G)$ is a connected étale algebra by [DMNO, Example 3.3(i) p. 7](https://arxiv.org/pdf/1009.2117#page=7).
>
> **⟨2⟩2.** $G$ acts on $\mathcal A$ with $\mathcal A^G=\mathcal A_0$.
> **Proof.** $G$ acts on $K$ by translations, which are unitary automorphisms $u_g\in\operatorname{Hom}(\theta,\theta)$ of the Q-system. Every element of $\mathcal A(I)$ is $aV$ with $a\in\mathcal A_0(I)$ and $V$ the generating isometry of the extension. The maps $aV\mapsto au_gV$ are automorphisms of $\mathcal A(I)$ over $\mathcal A_0(I)$, compatible in $I$. They preserve the vacuum expectation because $u_g$ fixes the unit of $K$, so they are implemented by unitaries fixing the vacuum and commuting with the Möbius group. If $aV$ is fixed by all $g$, then $a=aP$ with $P=|G|^{-1}\sum_gu_g$ the projection on the invariants $1\subset K$, so $aV\in\mathcal A_0(I)$. The action is faithful since $G$ acts faithfully on $\operatorname{Fun}(G)$.
>
> **⟨2⟩3.** $\operatorname{Rep}\mathcal A$ with its $G$-action is $Z(\mathcal D)$ with the action $g\mapsto T_g$.
> **Proof.** By Y9, $G\text{-}\mathrm{Loc}\,\mathcal A$ is the de-equivariantisation of $\operatorname{Rep}\mathcal A_0$ by $\operatorname{Rep}G$, which is $Z_{\mathcal D}(\mathcal C)$ by Y7 and the inverse relation of equivariantisation and de-equivariantisation, [Gelaki–Naidu–Nikshych, Thm 2.12 p. 8](https://arxiv.org/pdf/0905.3117#page=8). Take trivial components.
>
> **⟨2⟩4. QED.** By the formulas in Y7 and Y5, $T_g=c(g)^{\pm1}$, with one sign for all $g$. The image of $G$ is therefore $H$ in either convention.

**⟨1⟩2.** (ii) implies (i).

> **⟨2⟩1.** $\mathcal M=\operatorname{Rep}(\mathcal A^\Gamma)$ is non-degenerate, contains $\mathcal S\simeq\operatorname{Rep}\Gamma$, and $\mathcal M^0_K\simeq\operatorname{Rep}\mathcal A\simeq Z(\mathcal D)$ for $K=\operatorname{Fun}(\Gamma)$.
> **Proof.** Y9 and X6. The last is X8 for $\mathcal A^\Gamma\subset\mathcal A$, whose Q-system is the vacuum space of $\mathcal A$ as a sector of $\mathcal A^\Gamma$, that is the regular algebra of $\mathcal S$.
>
> **⟨2⟩2.** There is a Lagrangian algebra $L\supset K$ of $\mathcal M$ corresponding to $L_{\mathcal D}$ in $\mathcal M^0_K$. Put $\tilde{\mathcal C}=\mathcal M_L$. Then $\mathcal M\simeq Z(\tilde{\mathcal C})$, so $\tilde{\mathcal C}\in\mathfrak R$.
> **Proof.** As in M1 ⟨1⟩3 ⟨2⟩1, and X1.
>
> **⟨2⟩3.** $\mathcal S$ maps to $\mathrm{Vec}$ under $Z(\tilde{\mathcal C})\to\tilde{\mathcal C}$.
> **Proof.** For $X\in\mathcal S$, $\dim\operatorname{Hom}_{\tilde{\mathcal C}}(F X,1)=\dim\operatorname{Hom}_{\mathcal M}(X,L)\ge\dim\operatorname{Hom}(X,\operatorname{Fun}\Gamma)=d(X)$. Since $d(FX)=d(X)$, $FX$ is a multiple of $1$.
>
> **⟨2⟩4.** $\tilde{\mathcal C}$ is a faithful $\Gamma$-extension of a category $\tilde{\mathcal D}$ equivalent to $\mathcal D$. The equivalence can be chosen so that it induces the given $\mathcal M^0_K\simeq Z(\mathcal D)$.
> **Proof.** The grading is Y8. In its proof $\mathcal S'$ is the part of $Z(\tilde{\mathcal C})$ supported on $\tilde{\mathcal D}=\tilde{\mathcal C}_e$. A local $K$-module is the same as an object of $(\mathcal S')_\Gamma$, by [DMNO, Example 3.14 p. 11](https://arxiv.org/pdf/1009.2117#page=11). So the category $\beta(K)\subset\tilde{\mathcal C}$ that Y1 attaches to $K$, the image of the local $K$-modules, lies in $\tilde{\mathcal D}$. Its dimension is $\operatorname{FPdim}\tilde{\mathcal C}/|\Gamma|=\operatorname{FPdim}\tilde{\mathcal D}$, so $\beta(K)=\tilde{\mathcal D}$. This image is the category of $L$-modules in $\mathcal M^0_K$, which is $Z(\mathcal D)_{L_{\mathcal D}}\simeq\mathcal D$ by X1, with the forgetful functor of $Z(\mathcal D)$.
>
> **⟨2⟩5.** The image of $\Gamma$ for the extension $\tilde{\mathcal C}$ is $H$ under ⟨2⟩4.
> **Proof.** By Y9 and Y7 both $\Gamma\text{-}\mathrm{Loc}\,\mathcal A$ and $Z_{\tilde{\mathcal D}}(\tilde{\mathcal C})$ are the de-equivariantisation of $\mathcal M$ by $\mathcal S$. So the action of $\Gamma$ on $\operatorname{Rep}\mathcal A$ is the action $g\mapsto T_g=\tilde c(g)^{\pm1}$ on $Z(\tilde{\mathcal D})$. Use (ii).
>
> **⟨2⟩6. QED.** $\tilde{\mathcal C}$ and $\mathcal C$ are faithful extensions of $\mathcal D$ with the same image $H$, and $\tilde{\mathcal C}\in\mathfrak R$. Apply M4.

**⟨1⟩3. QED.** ⟨1⟩1 and ⟨1⟩2.

**Corollary M6.** *$\mathfrak R$ is closed under faithful extensions by finite groups iff the following holds.*

> **(SL)** *Let $\mathcal D\in\mathfrak R$ and let $H\subset\operatorname{Aut}^{br}Z(\mathcal D)$ be the image of a faithful extension of $\mathcal D$ by a finite group. Then some completely rational net $\mathcal A$ with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal D)$ carries a finite group of symmetries with image $H$.*

*It suffices to know either statement for simple groups $G$.*

**⟨1⟩1.** The equivalence is M5.

**⟨1⟩2.** Simple groups suffice.
**Proof.** Let $\mathcal C$ be a $G$-extension of $\mathcal D$ and $N\triangleleft G$ with $G/N$ simple. Then $\mathcal C_N=\bigoplus_{n\in N}\mathcal C_n$ is a faithful $N$-extension of $\mathcal D$ and $\mathcal C$ is a faithful $G/N$-extension of $\mathcal C_N$. Induct on $|G|$.

**⟨1⟩3. QED.** ⟨1⟩1 and ⟨1⟩2.

**Reading.** The decisive question of the [card](../README.md) has this answer. Closure under graded extensions is not a formal consequence of the other moves that I can see. It holds iff symmetries of the representation category lift to symmetries of a net, after changing the net but not its representation category. The obstruction classes in $H^3$ and $H^4$ and the torsors over $H^2$ and $H^3$ play no role, because $\mathrm{Vec}_G^\omega$ is realised for all $(G,\omega)$. UR0 implies (SL).

## 4. The analytic moves in one table

| Move on nets | Effect on representation categories | Hypotheses | Status |
|---|---|---|---|
| Product | $\mathcal M_1\boxtimes\mathcal M_2$ | none | X9 |
| Local extension, intermediate net | $\mathcal M\mapsto\mathcal M_K^0$ | $K$ connected étale | Lemma 0 |
| Subcategory, quotient, Morita change of the input | the previous move | none | M1 |
| Orbifold by $\Gamma$ | $\Gamma$-gauging | an action on the net | Y9 |
| Permutation orbifold, twisted | gauging of permutations | none, the action exists | Y9, M4 |
| Coset of $\mathcal A\subset\mathcal B$, $\mathcal B$ holomorphic | $\mathcal M\mapsto\mathcal M^{rev}$ | normal and co-finite | [Bischoff, Prop. 4.3 p. 9](https://arxiv.org/pdf/1506.02606#page=9) |
| Mirror extension | $\mathcal M_K^0\mapsto(\mathcal M_K^0)^{rev}$ | a mirror of $\mathcal M$ | [Bischoff, Prop. 4.1 p. 9](https://arxiv.org/pdf/1506.02606#page=9) |
