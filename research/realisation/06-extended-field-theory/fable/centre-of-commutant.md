# What is the Drinfel'd centre of the commutant category?

**Question.** A net with solitons $T_{\mathcal A}\simeq\mathcal C'$ would have $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C')$ by Henriques. Which braided category is $Z(\mathcal C')$?

**Answer.** $Z(\mathcal C')\simeq\bigl(Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}\bigr)^{\mathrm{rev}}$, the centre of $\mathcal C$ with infinite multiplicities allowed and the braiding reversed. Proposed, unreviewed. Author: Fable prover of pair 6, 29 December 2026.

Sources with pages are in [sources.md](sources.md). No source read states this result. The sign of the braiding depends on the conventions fixed below and is the step most in need of a referee.

## Conventions

- $\mathcal C$ is a unitary fusion category, $R$ a factor and $\alpha:\mathcal C\to\operatorname{Bim}(R)$ a fully faithful representation, as in [HP17, §4] and [HP20, §6.2].
- Half-braidings are $e_Y:X\otimes Y\to Y\otimes X$, unitary, natural, with $e_{Y\otimes Z}=(\mathrm{id}_Y\otimes e_Z)(e_Y\otimes\mathrm{id}_Z)$. Tensor products of half-braidings are $e^{12}_Y=(e^1_Y\otimes\mathrm{id})(\mathrm{id}\otimes e^2_Y)$. The braiding of a centre is $\beta_{(X^1,e^1),(X^2,e^2)}=e^1_{X^2}$. All as in [Hen17, §2.1, pp. 8–9].
- $\mathcal C'$ is the unitary commutant of $\alpha(\mathcal C)$ in $\operatorname{Bim}(R)$, with forgetful functor $U:\mathcal C'\to\operatorname{Bim}(R)$. $\mathcal C''$ is the unitary commutant of $U$. $Z(\mathcal C')$ is the unitary commutant of $\mathcal C'$ in itself [Hen17, Def. 1.6].
- $\alpha_{\mathrm{Hilb}}:\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}\to\operatorname{Bim}(R)$ and $\iota_{\mathrm{Hilb}}:\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}\to\mathcal C''$ are the extensions of [HP17, §6, p. 29–30]. Here $\iota(c)=(\alpha(c),(e_{Y,c}^{-1})_{Y\in\mathcal C'})$ [HP20, p. 31].
- $Z_{\mathrm{Hilb}}(\mathcal C)$ is the category of pairs $(c,\varepsilon)$ with $c\in\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ and $\varepsilon=(\varepsilon_a:c\otimes a\to a\otimes c)_{a\in\mathcal C}$ a unitary half-braiding with $\mathcal C$. Morphisms are those of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ that commute with the half-braidings. It contains $Z(\mathcal C)$ as the pairs with $c\in\mathcal C$.

## Result Z1

**Inputs.** As in the conventions.

**Output.**

1. There is an equivalence of dagger tensor categories $G:Z_{\mathrm{Hilb}}(\mathcal C)\to Z(\mathcal C')$ with $G(c,\varepsilon)=\bigl((\alpha_{\mathrm{Hilb}}(c),\alpha(\varepsilon)),\,(e_{Y,c}^{-1})_{Y\in\mathcal C'}\bigr)$. It carries the braiding of $Z(\mathcal C')$ to the reverse braiding $\beta^{\mathrm{rev}}_{1,2}=(\varepsilon^2_{c^1})^{-1}$ of $Z_{\mathrm{Hilb}}(\mathcal C)$.
2. Every object of $Z_{\mathrm{Hilb}}(\mathcal C)$ is isomorphic to a finite direct sum $\bigoplus_k z_k\otimes K_k$ with $z_k$ simple objects of $Z(\mathcal C)$ and $K_k$ separable Hilbert spaces, and $\operatorname{Hom}(z\otimes H,w\otimes K)=\operatorname{Hom}_{Z(\mathcal C)}(z,w)\otimes B(H,K)$. So $Z_{\mathrm{Hilb}}(\mathcal C)\simeq Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}$.

**Proof.**

⟨1⟩1. $\alpha_{\mathrm{Hilb}}$ is a fully faithful dagger tensor functor.

- ⟨2⟩1. For bimodules $X,Y$ with $V:=\operatorname{Hom}_{\operatorname{Bim}(R)}(X,Y)$ finite-dimensional, $\operatorname{Hom}(X\otimes H,Y\otimes K)=V\otimes B(H,K)$.
  **Proof.** For a bimodule map $T$ and $h\in H$, $k\in K$ the map $T_{kh}:=(\mathrm{id}\otimes\langle k|)T(\mathrm{id}\otimes|h\rangle)$ lies in $V$. Expanding in a basis $v_i$ of $V$ gives bounded sesquilinear forms, hence operators $b_i\in B(H,K)$, with $T=\sum_iv_i\otimes b_i$.
- ⟨2⟩2. **QED.** $\operatorname{Hom}(\alpha(x),\alpha(y))=\mathcal C(x,y)$ is finite-dimensional because $\alpha$ is fully faithful. Apply ⟨2⟩1 and the formula for morphisms of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ [HP17, p. 5]. The tensor and dagger structures are inherited from $\alpha$.

⟨1⟩2. For $(Y,e_Y)\in\mathcal C'$ the half-braiding extends uniquely to a unitary half-braiding $(e_{Y,c})_{c\in\mathcal C\otimes\mathrm{Hilb}}$, natural for all morphisms of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$, and a bimodule map is a morphism of $\mathcal C'$ exactly when it commutes with the extended half-braidings.
**Proof.** [HP17, Lem. 6.1, pp. 29–30].

⟨1⟩3. $G$ is a well-defined dagger functor.

- ⟨2⟩1. $(\alpha_{\mathrm{Hilb}}(c),\alpha(\varepsilon))$ is an object of $\mathcal C'$.
  **Proof.** A unitary tensor functor carries a unitary half-braiding with $\mathcal C$ to one with $\alpha(\mathcal C)$, by ⟨1⟩1.
- ⟨2⟩2. $g^c_Y:=e_{Y,c}^{-1}:\alpha(c)\boxtimes Y\to Y\boxtimes\alpha(c)$ is unitary, natural in $Y\in\mathcal C'$, and $g^c_{Y\otimes Y'}=(\mathrm{id}_Y\otimes g^c_{Y'})(g^c_Y\otimes\mathrm{id}_{Y'})$.
  **Proof.** Unitarity and naturality by ⟨1⟩2. The half-braiding of $Y\otimes Y'$ in $\mathcal C'$ is $e_{Y\otimes Y',c}=(e_{Y,c}\otimes\mathrm{id})(\mathrm{id}\otimes e_{Y',c})$. Invert.
- ⟨2⟩3. $g^c_Y$ is a morphism of $\mathcal C'$ from $(\alpha(c),\alpha(\varepsilon))\otimes(Y,e_Y)$ to $(Y,e_Y)\otimes(\alpha(c),\alpha(\varepsilon))$.
  **Proof.** Writing $c,a$ for $\alpha(c),\alpha(a)$, the claim is $(e_{Y,a}\otimes\mathrm{id}_c)(\mathrm{id}_Y\otimes\varepsilon_a)(e_{Y,c}^{-1}\otimes\mathrm{id}_a)=(\mathrm{id}_a\otimes e_{Y,c}^{-1})(\varepsilon_a\otimes\mathrm{id}_Y)(\mathrm{id}_c\otimes e_{Y,a})$ on $c\boxtimes Y\boxtimes a$. Multiply by $\mathrm{id}_a\otimes e_{Y,c}$ on the left and by $e_{Y,c}\otimes\mathrm{id}_a$ on the right. By the hexagon the claim becomes $e_{Y,a\otimes c}(\mathrm{id}_Y\otimes\varepsilon_a)=(\varepsilon_a\otimes\mathrm{id}_Y)e_{Y,c\otimes a}$. This is naturality of the extended $e_Y$ at the morphism $\varepsilon_a:c\otimes a\to a\otimes c$ of $\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$, which holds by ⟨1⟩2.
- ⟨2⟩4. For a morphism $t:(c,\varepsilon)\to(c',\varepsilon')$ the map $\alpha_{\mathrm{Hilb}}(t)$ is a morphism $G(c,\varepsilon)\to G(c',\varepsilon')$.
  **Proof.** It commutes with $\alpha(\varepsilon)$ because $t$ commutes with $\varepsilon$. It commutes with $g$ by naturality of the extended $e_Y$ at $t$, ⟨1⟩2.
- ⟨2⟩5. **QED.** By ⟨2⟩1 to ⟨2⟩4, with $G(t)^*=G(t^*)$ from ⟨1⟩1.

⟨1⟩4. $G$ is fully faithful.
**Proof.** A morphism $G(c,\varepsilon)\to G(c',\varepsilon')$ is a bimodule map $f$ commuting with the half-braidings with $\mathcal C$ and with those with $\mathcal C'$. By ⟨1⟩1, $f=\alpha_{\mathrm{Hilb}}(t)$ for a unique $t$, and $f$ commutes with $\alpha(\varepsilon)$ exactly when $t$ commutes with $\varepsilon$. The second condition then holds by ⟨1⟩3⟨2⟩4.

⟨1⟩5. $G$ is essentially surjective.

- ⟨2⟩1. Let $((X,e_X),g)\in Z(\mathcal C')$. Then $(X,(U(g_Y))_Y)$ is an object of $\mathcal C''$.
  **Proof.** Each $g_Y$ is a unitary morphism of $\mathcal C'$, so a unitary bimodule map $X\boxtimes Y\to Y\boxtimes X$. Naturality in $Y\in\mathcal C'$ and the hexagon are part of the definition of $Z(\mathcal C')$, and $U$ is a strict tensor functor.
- ⟨2⟩2. There are $c\in\mathcal C\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ and a unitary bimodule map $u:X\to\alpha_{\mathrm{Hilb}}(c)$ with $(\mathrm{id}_Y\otimes u)g_Y=e_{Y,c}^{-1}(u\otimes\mathrm{id}_Y)$ for all $Y\in\mathcal C'$.
  **Proof.** $\iota_{\mathrm{Hilb}}$ is essentially surjective [HP17, proof of Thm. A, p. 30], so $(X,U(g))\cong\iota_{\mathrm{Hilb}}(c)$ in $\mathcal C''$. The adjoint of a morphism of $\mathcal C''$ is a morphism because the half-braidings are unitary, so the unitary part of the polar decomposition of an isomorphism is again a morphism.
- ⟨2⟩3. There is a unique unitary half-braiding $\varepsilon$ of $c$ with $\mathcal C$ such that $\alpha(\varepsilon_a)=(\mathrm{id}_a\otimes u)e_{X,a}(u^*\otimes\mathrm{id}_a)$.
  **Proof.** The right side is a unitary half-braiding of $\alpha_{\mathrm{Hilb}}(c)$ with $\alpha(\mathcal C)$. By ⟨1⟩1 each component is the image of a unique unitary, and naturality and the hexagon pull back along the faithful tensor functor.
- ⟨2⟩4. **QED.** $u$ is an isomorphism $((X,e_X),g)\to G(c,\varepsilon)$ in $Z(\mathcal C')$. It commutes with the half-braidings with $\mathcal C$ by ⟨2⟩3 and with those with $\mathcal C'$ by ⟨2⟩2.

⟨1⟩6. $G$ is monoidal and reverses the braiding.

- ⟨2⟩1. $G\bigl((c^1,\varepsilon^1)\otimes(c^2,\varepsilon^2)\bigr)=G(c^1,\varepsilon^1)\otimes G(c^2,\varepsilon^2)$, up to the tensorator of $\alpha$.
  **Proof.** The half-braidings with $\mathcal C$ agree because $\alpha$ is a tensor functor. Those with $\mathcal C'$ agree because $(e_{Y,c^1}^{-1}\otimes\mathrm{id})(\mathrm{id}\otimes e_{Y,c^2}^{-1})=\bigl((\mathrm{id}\otimes e_{Y,c^2})(e_{Y,c^1}\otimes\mathrm{id})\bigr)^{-1}=e_{Y,c^1\otimes c^2}^{-1}$ by the hexagon.
- ⟨2⟩2. The braiding of $Z(\mathcal C')$ on $G(c^1,\varepsilon^1)\otimes G(c^2,\varepsilon^2)$ is $\alpha\bigl((\varepsilon^2_{c^1})^{-1}\bigr)$.
  **Proof.** By the convention it is $g^{c^1}_{Y}$ at $Y=(\alpha(c^2),\alpha(\varepsilon^2))$, which is $e_{Y,c^1}^{-1}=\alpha(\varepsilon^2_{c^1})^{-1}$.
- ⟨2⟩3. **QED.** The braiding of $Z_{\mathrm{Hilb}}(\mathcal C)$ is $\varepsilon^1_{c^2}:c^1\otimes c^2\to c^2\otimes c^1$. By ⟨2⟩2 the transported braiding is $(\varepsilon^2_{c^1})^{-1}$, the reverse.

⟨1⟩7. Output 2 holds.

- ⟨2⟩1. For $z,w\in Z(\mathcal C)$, $\operatorname{Hom}_{Z_{\mathrm{Hilb}}(\mathcal C)}(z\otimes H,w\otimes K)=\operatorname{Hom}_{Z(\mathcal C)}(z,w)\otimes B(H,K)$.
  **Proof.** A morphism is $\sum_it_i\otimes b_i$ with the $b_i$ linearly independent and $t_i\in\mathcal C(z,w)$. The half-braidings act as $\varepsilon\otimes\mathrm{id}$, so the sum commutes with them exactly when every $t_i$ does.
- ⟨2⟩2. Every object of $Z(\mathcal C)$ is a finite direct sum of simple objects.
  **Proof.** Its endomorphism algebra is a finite-dimensional C*-algebra, a subalgebra of an endomorphism algebra of $\mathcal C$. A projection in it splits in $\mathcal C$, and the half-braiding restricts to the summand because the projection commutes with it.
- ⟨2⟩3. Let $(c,\varepsilon)\in Z_{\mathrm{Hilb}}(\mathcal C)$ and $(X,e_X):=(\alpha_{\mathrm{Hilb}}(c),\alpha(\varepsilon))$. Put $I(c):=\bigoplus_{x\in\operatorname{Irr}\mathcal C}x\otimes c\otimes\bar x$. Then $\Delta(X)=\alpha_{\mathrm{Hilb}}(I(c))$ carries a half-braiding $\alpha(\varepsilon^I)$, and there is an isometry $\upsilon:(c,\varepsilon)\to(I(c),\varepsilon^I)$ in $Z_{\mathrm{Hilb}}(\mathcal C)$.
  **Proof.** $\Delta(X)=\bigoplus_x\alpha(x)\boxtimes X\boxtimes\alpha(\bar x)$ with the half-braiding of [HP17, (9), (10), p. 18], and $u_X:X\to\Delta(X)$ is an isometry and a morphism of $\mathcal C'$ [HP20, Lem. 6.3, p. 32]. By ⟨1⟩1 the half-braiding and $u_X$ are images of a unique $\varepsilon^I$ and $\upsilon$.
- ⟨2⟩4. Write $c=\bigoplus_yy\otimes H_y$. Then $(I(c),\varepsilon^I)\cong\bigoplus_y(I(y),\varepsilon^I)\otimes H_y$ and each $(I(y),\varepsilon^I)$ lies in $Z(\mathcal C)$.
  **Proof.** $\Delta$ is an additive functor, and formula (10) of [HP17] acts on the outer strands only, so it commutes with $-\otimes H_y$. $I(y)\in\mathcal C$ for $y\in\mathcal C$.
- ⟨2⟩5. **QED.** By ⟨2⟩2 and ⟨2⟩4, $(I(c),\varepsilon^I)\cong\bigoplus_kz_k\otimes K_k$ with the $z_k$ simple and pairwise non-isomorphic. By ⟨2⟩1 its endomorphism algebra is $\bigoplus_kB(K_k)$. The projection $\upsilon\upsilon^*$ is $\bigoplus_kp_k$, and $(c,\varepsilon)\cong\bigoplus_kz_k\otimes p_kK_k$ by ⟨2⟩3.

⟨1⟩8. **QED.** Output 1 by ⟨1⟩3 to ⟨1⟩6, output 2 by ⟨1⟩7.

## Consequence Z2

**Inputs.** $\mathcal A$, a conformal net with finite index in the sense of [Hen17]. $R$ a hyperfinite factor of type III$_1$ and $\alpha:\mathcal C\to\operatorname{Bim}(R)$ fully faithful. A unitary tensor equivalence $F:T_{\mathcal A}\to\mathcal C'$ of abstract dagger tensor categories. No compatibility with embeddings in $\operatorname{Bim}$ is assumed.

**Output.** $\operatorname{Rep}(\mathcal A)\simeq\bigl(Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}\bigr)^{\mathrm{rev}}$ as braided dagger tensor categories.

**Proof.**

⟨1⟩1. $F$ induces a braided equivalence $Z(T_{\mathcal A})\simeq Z(\mathcal C')$.
**Proof.** The unitary Drinfel'd centre is defined from the dagger tensor category alone [Hen17, Def. 1.6], so a unitary tensor equivalence transports objects, half-braidings and the braiding.

⟨1⟩2. $Z(T_{\mathcal A})\simeq\operatorname{Rep}(\mathcal A)$ as braided categories.
**Proof.** [Hen17, Thm. A, third bullet, p. 7].

⟨1⟩3. **QED.** By ⟨1⟩1, ⟨1⟩2 and Z1.

**Remark on the reversal.** $Z(\mathcal C)^{\mathrm{rev}}$ is the centre of $\mathcal C^{\mathrm{mp}}$, the category $\mathcal C$ with the opposite tensor product, by $(c,\varepsilon)\mapsto(c,\varepsilon^{-1})$. This is elementary and not taken from a source. Since $\mathcal C\mapsto\mathcal C^{\mathrm{mp}}$ is an involution on unitary fusion categories, a statement for all $\mathcal C$ is not affected. For one $\mathcal C$, Z2 realises the centre of $\mathcal C^{\mathrm{mp}}$.

## Open and unchecked

- The sign in ⟨1⟩6 rests on the convention $\beta=e^1_{X^2}$ of [Hen17, p. 9] and on $\iota(c)$ using $e^{-1}$ [HP20, p. 31]. A referee should recompute it.
- The comparison of the braiding of $\operatorname{Rep}(\mathcal A)$ in [Hen17] with that of Kawahigashi–Longo–Müger is the one stated in [Hen17, footnote 7]. Nothing is added here.
- The bi-involutive and positive structures are not tracked. Z1 is stated for dagger tensor categories with braiding.
