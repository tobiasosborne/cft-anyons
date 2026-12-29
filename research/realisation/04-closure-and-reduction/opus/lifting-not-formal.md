# Can symmetry lifting be derived from the known moves?

*29 December 2026, by Claude Opus 5.6. Proposed. No signed review yet.*

**Question.** By [M6](moves.md#3-what-remains-is-a-lift-of-symmetries) the class $\mathfrak R$ is closed under graded extensions iff (SL) holds. Does (SL) follow from the closure properties of $\mathfrak R$ that are already proved, together with permutation orbifolds?

**Answer.** No. There is a class with all these closure properties that is not closed under graded extensions. So (SL) needs an argument about nets, one that produces a symmetry which is not a permutation of copies. This closes a formal route for arbitrary input. It says nothing against (SL).

Labels are those of [relations.md](relations.md) and [moves.md](moves.md). DMNO is [arXiv:1009.2117](https://arxiv.org/pdf/1009.2117).

**Inputs.** $\mathcal N$ is a unitary modular category that is *simple* (no fusion subcategory besides $\mathrm{Vec}$ and itself), not pointed, completely anisotropic, with $\mathcal N\not\simeq\mathcal N^{rev}$. $\alpha$ is a braided autoequivalence of $\mathcal N$ not isomorphic to the identity. Put $P=Z(\mathcal N)=\mathcal N\boxtimes\mathcal N^{rev}$. For $n\ge1$, a finite group $\Gamma$ and $\omega\in Z^3(\Gamma,U(1))$ put $\mathcal E_{n,\Gamma,\omega}=(\mathcal N^{\boxtimes n}\rtimes S_n)\boxtimes\mathrm{Vec}_\Gamma^\omega$, with $S_n$ permuting the factors. Let $\mathfrak F$ be the class of fusion categories dominated by some $\mathcal E_{n,\Gamma,\omega}$.

**Theorem F.** *(a) $\mathfrak F$ contains $\mathcal N$ and every $\mathrm{Vec}_\Gamma^\omega$. It is closed under domination, hence under Morita equivalence, fusion subcategories and targets of surjective functors, under products, under the change of extension of M4, and under $\mathcal E\mapsto\mathcal E^{\boxtimes k}\rtimes S_k$.*
*(b) No faithful extension of $\mathcal N$ by a finite group whose image in $\operatorname{Aut}^{br}P$ contains $\alpha\boxtimes\mathrm{id}$ lies in $\mathfrak F$.*

## Proof of (a)

**⟨1⟩1.** $\mathfrak F$ contains the stated members and is closed under domination and products.
**Proof.** $\mathcal N=\mathcal E_{1,1,1}$, and $\mathrm{Vec}^\omega_\Gamma\subset\mathcal E_{1,\Gamma,\omega}$. Domination is transitive by M1(d). The product $\mathcal E_{n,\Gamma,\omega}\boxtimes\mathcal E_{m,\Gamma',\omega'}$ is the fusion subcategory of $\mathcal E_{n+m,\Gamma\times\Gamma',\omega\omega'}$ supported on $S_n\times S_m$. Domination passes to products factor by factor.

**⟨1⟩2.** If two faithful finite group extensions of one category have the same image and one is in $\mathfrak F$, so is the other.
**Proof.** The proof of M4 uses only products with $\mathrm{Vec}_\Gamma^\omega$, fusion subcategories and surjective functors.

**⟨1⟩3.** If $\mathcal E\in\mathfrak F$ then $\mathcal E^{\boxtimes k}\rtimes S_k\in\mathfrak F$.

> **⟨2⟩1.** This holds for $\mathcal E=\mathcal E_{n,\Gamma,\omega}$.
> **Proof.** $\mathcal E$ is an extension of $\mathcal N^{\boxtimes n}$ by $S_n\times\Gamma$ with image $S_n$. So $\mathcal E^{\boxtimes k}\rtimes S_k$ is an extension of $\mathcal N^{\boxtimes nk}$ by $(S_n\times\Gamma)\wr S_k$ with image $S_n\wr S_k\subset S_{nk}$. The subcategory of $\mathcal E_{nk,1,1}$ supported on $S_n\wr S_k$ has the same image. Use ⟨1⟩2.
>
> **⟨2⟩2.** The property passes to fusion subcategories. **Proof.** $\mathcal E''\subset\mathcal E'$ gives $\mathcal E''^{\boxtimes k}\rtimes S_k\subset\mathcal E'^{\boxtimes k}\rtimes S_k$.
>
> **⟨2⟩3.** The property passes along a Morita equivalence $\mathcal E\sim\mathcal E'$.
> **Proof.** By [ENO, Lemma 3.4](https://arxiv.org/pdf/0809.3031#page=11) $\mathcal E^{\boxtimes k}\rtimes S_k$ is Morita equivalent to an $S_k$-extension of $\mathcal E'^{\boxtimes k}$. The two relative centres with their $S_k$-actions are the de-equivariantisation of the common centre by the common $\operatorname{Rep}S_k$, by Y7. So the image of the new extension is the old one transported by the canonical equivalence $Z(\mathcal E^{\boxtimes k})\simeq Z(\mathcal E'^{\boxtimes k})$. This is the $k$-th power of one equivalence $Z(\mathcal E)\simeq Z(\mathcal E')$, so it commutes with permutations. The image is again $S_k$. Use ⟨1⟩2.
>
> **⟨2⟩4. QED.** M1(c) reduces a general member to ⟨2⟩1–⟨2⟩3.

**⟨1⟩4. QED for (a).** ⟨1⟩1–⟨1⟩3.

## Proof of (b)

Suppose $\mathcal C$ is a faithful extension of $\mathcal N$ by $G'$, with $c(g')=\alpha\boxtimes\mathrm{id}$ for some $g'$, and $\mathcal C$ is dominated by $\mathcal E=\mathcal E_{n,\Gamma,\omega}$. Put $\mathcal M=Z(\mathcal E)$, $G=S_n\times\Gamma$, $\mathcal B=P^{\boxtimes n}$, and let $\mathcal S\simeq\operatorname{Rep}G$ be the Tannakian subcategory of $\mathcal M$ of Y7. By Y7, $\mathcal M=(\mathcal B^\times)^G$ for a braided $G$-crossed category $\mathcal B^\times=\bigoplus_g\mathcal B_g$ with $\mathcal B_e=\mathcal B$, on which $G$ acts by permuting the $n$ factors $P$ through $S_n$. Write $X=\bigoplus_gX_g$ for the degrees of an object of $\mathcal M$. $\mathcal S'$ consists of the objects of degree $e$. For an algebra automorphism $\tau$ of $K$ and a $K$-module $M$ let $\tau^*M$ be $M$ with the action composed with $\tau$.

**⟨1⟩1.** There are a connected étale $K_1\in\mathcal M$, a braided equivalence $\mathcal M^0_{K_1}\simeq P$ and an algebra automorphism $\tau$ of $K_1$ such that $\tau^*$ is $(\alpha\boxtimes\mathrm{id})^{\pm1}$ on $P$.
**Proof.** Let $\mathcal M^0_K\simeq Z(\mathcal C)$. By Y3 the regular algebra $\operatorname{Fun}(G')\in Z(\mathcal C)$ of Y7 gives $K_1\supset K$, with local modules $Z(\mathcal N)=P$ by Y8. Translation by $g'$ is an automorphism of $\operatorname{Fun}(G')$ in $Z(\mathcal C)$, hence of $K_1$. Twisting modules by it is the action of $g'^{\pm1}$ on the de-equivariantisation, which is $T_{g'}^{\pm1}=c(g')^{\pm1}$ by Y7 and Y5.

**⟨1⟩2.** Let $J=(K_1)_e$. It is a connected étale algebra in $\mathcal M$, preserved by $\tau$. In $\mathcal B$ it is $\bigoplus_{x\in G/G_0}J_x$ with $J_x$ connected étale, permuted transitively by $G$, where $G_0$ is the stabiliser of $J_0$, the component of the trivial coset.
**Proof.** $J$ is the largest subobject of $K_1$ in $\mathcal S'$, so it is preserved by $\tau$. It is a subalgebra by degrees. The non-degenerate pairing of X5 on $K_1$ pairs degree $g$ with $g^{-1}$, so it is non-degenerate on $J$, and X4 makes the haploid algebra $J$ a Q-system up to isomorphism, hence separable. A separable commutative algebra in $\mathcal B$ is a sum of connected ones (DMNO, Rem. 3.2). $G$ is transitive on them because $\operatorname{Hom}_{\mathcal M}(1,J)=\mathbb C$.

**⟨1⟩3.** Put $\mathcal Q=\mathcal B^0_{J_0}$. There is a braided $G_0$-crossed category $\mathcal Q^\times$ with faithful grading, $\mathcal Q^\times_e=\mathcal Q$ and $(\mathcal Q^\times)^{G_0}\simeq\mathcal M^0_J$. The algebra $K_1$ becomes a connected étale algebra $\bar K$ of $\mathcal M^0_J$ with $\bar K_e=1$ and $(\mathcal M_J^0)^0_{\bar K}=\mathcal M^0_{K_1}$.

> **⟨2⟩1.** $J\cap\mathcal S=\operatorname{Fun}(G/G_0)$, and $\mathcal M_1=\mathcal M^0_{\operatorname{Fun}(G/G_0)}$ contains $\operatorname{Rep}(G_0)$ with $\mathcal M^0_{\operatorname{Fun}G}=\mathcal B$ as the de-equivariantised centraliser.
> **Proof.** $\operatorname{Hom}(1,J)$ in $\mathcal B$ is the algebra of functions on the set of components. $\operatorname{Rep}(G)_{\operatorname{Fun}(G/G_0)}\simeq\operatorname{Rep}(G_0)$ by DMNO, Rem. 3.23. Local modules can be taken in stages by Y3.
>
> **⟨2⟩2.** In $\mathcal M_1$ the algebra $J$ is $J_0$ with its $G_0$-equivariant structure. $X\mapsto X\otimes J_0$ embeds $\operatorname{Rep}(G_0)$ in $(\mathcal M_1)^0_{J_0}=\mathcal M^0_J$ as a full Tannakian subcategory.
> **Proof.** An algebra over $\operatorname{Fun}(G/G_0)$ is determined by its fibre at the trivial coset with the action of $G_0$. $J_0$ centralises $\operatorname{Rep}G_0$ since it has degree $e$, so the free modules are local, DMNO Lemma 3.15. $\operatorname{Hom}(X,Y\otimes J_0)=\operatorname{Hom}(X,Y)$ since $\operatorname{Hom}_{\mathcal B}(1,J_0)=\mathbb C$.
>
> **⟨2⟩3. QED.** Let $\mathcal Q^\times$ be the de-equivariantisation of $\mathcal M^0_J$ by this $\operatorname{Rep}(G_0)$. The grading is faithful and $\mathcal Q_e^\times$ is the category of local $J_0$-modules of $\mathcal B$, by Z4 of [reduction.md](reduction.md) and Y3. $\bar K$ is given by Y3. The part $\bar K_e$ is an object of $\mathcal S'$ inside $K_1$, so it is contained in $J$ and equals the unit of $\mathcal M_J^0$.

**⟨1⟩4.** $G_1=\{g\in G_0:\bar K_g\ne0\}$ is a normal subgroup of $G_0$, and $\bar K_g$ is an invertible object of $\mathcal Q^\times$ for $g\in G_1$.

> **⟨2⟩1.** Let $U\subset\bar K_g$ be simple. The product $\bar U\otimes U\to\bar K_e=1$ is nonzero for a dual summand $\bar U\subset\bar K_{g^{-1}}$. **Proof.** The pairing of X5.
>
> **⟨2⟩2.** $\bar K_g=U$. **Proof.** If not, choose a complement $V$ with zero product $V\otimes\bar U\to1$, possible since the pairing of $\bar K_g$ with $\bar U$ has kernel complementary to a copy of $U$. By associativity the map $V\otimes\bar U\otimes U\to\bar K_g$ is zero when multiplied from the left, and a nonzero multiple of $\mathrm{id}_V\otimes\mathrm{ev}$ when multiplied from the right.
>
> **⟨2⟩3.** $d(U)=1$. **Proof.** Associativity on $U\otimes\bar U\otimes U$ gives $\mathrm{ev}\otimes\mathrm{id}_U=\lambda\,\mathrm{id}_U\otimes\mathrm{ev}'$ with $\lambda\ne0$ and standard evaluations. Composing with the two coevaluations gives $1=\lambda d(U)$ and $d(U)=\lambda$, so $d(U)^2=1$.
>
> **⟨2⟩4. QED.** Products of invertible components are nonzero by associativity with the inverses, so $G_1$ is a subgroup. It is normal because $\bar K$ is equivariant.

**⟨1⟩5.** $P$ has no nontrivial Tannakian subcategory.
**Proof.** Let $\mathcal T\subset P$ be a symmetric fusion subcategory and $X\boxtimes Y\in\mathcal T$ simple. Then $(X\otimes\bar X)\boxtimes1\in\mathcal T$. The intersection $\mathcal T\cap(\mathcal N\boxtimes1)$ is $\mathrm{Vec}$ or $\mathcal N\boxtimes1$, and the second is not symmetric. So $X$ is invertible. The invertible objects of $\mathcal N$ generate a pointed subcategory, which is $\mathrm{Vec}$ as $\mathcal N$ is simple and not pointed. So $X=1$, and $Y=1$ in the same way.

**⟨1⟩6.** $G_1=G_0$.
**Proof.** An object $X\in\operatorname{Rep}(G_0/G_1)$ centralises $\bar K$, since its double braiding with degree $g$ is the action of $g$ on $X$. So $X\otimes\bar K$ is local, and $\operatorname{Hom}_{\bar K}(X\otimes\bar K,Y\otimes\bar K)=\operatorname{Hom}(X,Y\otimes\bar K_e)=\operatorname{Hom}(X,Y)$. This embeds $\operatorname{Rep}(G_0/G_1)$ in $\mathcal M^0_{K_1}\simeq P$ as a full Tannakian subcategory. Use ⟨1⟩5.

**⟨1⟩7.** $M\mapsto M_e$ is a braided equivalence $(\mathcal M_J^0)^0_{\bar K}\to\mathcal Q$.

> **⟨2⟩1.** It is a braided tensor functor. **Proof.** Since $\bar K_g$ is invertible, $\bar K_g\otimes M_h\to M_{gh}$ is an isomorphism. So $(M\otimes_{\bar K}M')_e=M_e\otimes M'_e$. On degree $e$ the braiding of the equivariantisation is that of $\mathcal Q$, [Gelaki–Naidu–Nikshych, (13) p. 9](https://arxiv.org/pdf/0905.3117#page=9).
>
> **⟨2⟩2.** It is fully faithful. **Proof.** A module map is determined by its degree $e$ part $f$, which extends uniquely to a $\bar K$-linear map in $\mathcal Q^\times$. For a local module the double braiding of $\bar K_g$ with $M_e$ is trivial after the action, and the action on $\bar K_g\otimes M_e$ is invertible. By (13) loc. cit. this double braiding is $c_{M_e,\bar K_g}\circ(u_g\otimes1)\circ c^\times_{\bar K_g,M_e}$ with $u_g\colon g(M_e)\to M_e$ the equivariant structure. So $u_g$ is given by the crossed braidings with $\bar K_g$, for every $g\in G_0=G_1$, and these are natural in $M_e$. Hence $f$ commutes with $u_g$, and the extension is equivariant because the action map is.
>
> **⟨2⟩3. QED.** Both sides have the same dimension, $\dim(\mathcal Q^\times)^{G_0}/d(\bar K)^2=|G_0|^2\dim\mathcal Q/|G_0|^2$. A fully faithful functor between fusion categories of equal dimension is an equivalence.

**⟨1⟩8.** For $x\in G/G_0$ let $\Psi_x\colon\mathcal M^0_{K_1}\to\mathcal B^0_{J_x}$ send $M$ to the $J_x$-part of $M_e$. Each $\Psi_x$ is a braided equivalence, and $\Psi_{nG_0}\simeq n\circ\Psi_{0}$ for $n\in G$.
**Proof.** For $x$ trivial this is ⟨1⟩7. The equivariant structure of $M$ maps $n(\Psi_0(M))$ to $\Psi_{nG_0}(M)$, compatibly with the module structures.

**⟨1⟩9.** Let $\tau(J_0)=J_{nG_0}=n(J_0)$. On $\mathcal B^0_{J_0}$ the functor $\Psi_0\tau^*\Psi_0^{-1}$ sends $Y$ to $n(Y)$ with $J_0$ acting through the algebra isomorphism $\tau\colon J_0\to n(J_0)$.
**Proof.** $\tau$ permutes the components by ⟨1⟩2. The $J_0$-part of $\tau^*M$ is the $J_{nG_0}$-part of $M$ with this action. Use ⟨1⟩8.

**⟨1⟩10.** Write $\mathcal B=\boxtimes_{a\in S}\mathcal N_a$ with $S=S_+\sqcup S_-$, $\mathcal N_a=\mathcal N$ on $S_+$ and $\mathcal N^{rev}$ on $S_-$. There are $a\in S_+$ and $b\in S_-$ such that $X\mapsto X\otimes J_0$ is a braided equivalence $\mathcal N_a\boxtimes\mathcal N_b\to\mathcal B^0_{J_0}$. An index $c\in S$ has the property that $\mathcal N_c$ centralises $J_0$ iff $c\in\{a,b\}$.

> **⟨2⟩1.** Put $\mathcal A=\mathcal B_{J_0}$. There is a surjective central functor $F\colon\mathcal B\boxtimes\mathcal Q^{rev}\simeq Z(\mathcal A)\to\mathcal A$. It is the free module functor on $\mathcal B$ and the inclusion $\mathcal Q\subset\mathcal A$ on $\mathcal Q^{rev}$. By ⟨1⟩7 $\mathcal Q\simeq P$, so $\mathcal Q^{rev}=\mathcal N_-\boxtimes\mathcal N_+$ with $\mathcal N_-\simeq\mathcal N^{rev}$ and $\mathcal N_+\simeq\mathcal N$. $F$ is fully faithful on each factor $\mathcal N_c$, $\mathcal N_\pm$.
> **Proof.** X2 with DMNO Rem. 3.31. The last claim is DMNO Lemma 5.12 for completely anisotropic categories.
>
> **⟨2⟩2.** There is $T\subset S$ such that $F$ restricts to an equivalence $\boxtimes_{c\in T}\mathcal N_c\simeq\mathcal A$.
> **Proof.** This is the Claim in the proof of DMNO Theorem 5.19, p. 26, applied to the factors $\mathcal N_c$, which generate $\mathcal A$ since free modules do.
>
> **⟨2⟩3.** $F(\mathcal N_-)=F(\mathcal N_a)$ and $F(\mathcal N_+)=F(\mathcal N_b)$ for some $a\ne b$ in $S$.
> **Proof.** $F(\mathcal N_-)$ is a simple fusion subcategory of $\boxtimes_T\mathcal N_c$ that is not pointed. Take a non-invertible simple object $\boxtimes_cX_c$ of it. For some $c$ the object $X_c\otimes\bar X_c$ is not a multiple of $1$ and lies in $F(\mathcal N_-)\cap F(\mathcal N_c)$. Both categories are simple, so they coincide. The same for $\mathcal N_+$. The two are different because $F$ is injective on $\mathcal Q^{rev}$.
>
> **⟨2⟩4.** $a\in S_+$ and $b\in S_-$.
> **Proof.** $F$ gives a braided functor $\mathcal N_a\boxtimes\mathcal N_-\to Z(F(\mathcal N_a))$ between non-degenerate categories of equal dimension. It is fully faithful by DMNO Cor. 3.26, so an equivalence. The centraliser of $\mathcal N_a$ in $Z(\mathcal N_a)$ is $\mathcal N_a^{rev}$ by X2, so $\mathcal N_-\simeq\mathcal N_a^{rev}$ and $\mathcal N_a\simeq\mathcal N$. Since $\mathcal N\not\simeq\mathcal N^{rev}$, $a\in S_+$. The same for $b$.
>
> **⟨2⟩5.** $\mathcal N_a$ and $\mathcal N_b$ centralise $J_0$. So $J_0\in\mathcal B_1=\boxtimes_{c\ne a,b}\mathcal N_c$ and $(\mathcal B_1)^0_{J_0}=\mathrm{Vec}$.
> **Proof.** By ⟨2⟩3 the free modules on $\mathcal N_a,\mathcal N_b$ lie in $\mathcal Q$, so they are local. Use DMNO Lemma 3.15. The centraliser of $\mathcal N_a\boxtimes\mathcal N_b$ is $\mathcal B_1$. Then $\mathcal Q=\mathcal N_a\boxtimes\mathcal N_b\boxtimes(\mathcal B_1)^0_{J_0}$, and $\dim\mathcal Q=\dim P$ leaves dimension one for the last factor.
>
> **⟨2⟩6. QED.** The equivalence is ⟨2⟩5. If $\mathcal N_c$ centralises $J_0$ for $c\ne a,b$, its free modules embed $\mathcal N_c$ in $(\mathcal B_1)^0_{J_0}=\mathrm{Vec}$, by the injectivity in ⟨2⟩1. That is impossible.

**⟨1⟩11.** $\tau^*\simeq\mathrm{id}$ on $\mathcal M^0_{K_1}$.
**Proof.** Let $n$ be as in ⟨1⟩9 and $\sigma$ the permutation of $S$ by which it acts on $\mathcal B$. It preserves $S_+$ and $S_-$. Since $n(J_0)\cong J_0$ as algebras, $\sigma$ preserves the set $\{a,b\}$ characterised in ⟨1⟩10, and hence fixes $a$ and $b$. A permutation acts on a fixed factor as the identity functor. So for $X\in\mathcal N_a\boxtimes\mathcal N_b$ we get $n(X\otimes J_0)=X\otimes n(J_0)$, and $\mathrm{id}_X\otimes\tau$ identifies this, as a $J_0$-module through $\tau$, with $X\otimes J_0$. These isomorphisms are natural and monoidal. By ⟨1⟩10 every object of $\mathcal B^0_{J_0}$ has this form. Use ⟨1⟩9.

**⟨1⟩12. QED for (b).** ⟨1⟩11 contradicts ⟨1⟩1, because $\alpha\boxtimes\mathrm{id}$ is not isomorphic to the identity.

## What it closes

**Consequence.** Let $\mathcal N$ and $\alpha$ be as above and suppose $\mathcal N\in\mathfrak R$. From $\mathcal N\in\mathfrak R$ and the closure properties in (a) one cannot derive that an extension of $\mathcal N$ by $\alpha$ is in $\mathfrak R$. The class $\mathfrak F$ is a model of all of them in which the extension is missing. The moves in (a) are the net moves of product, local extension, intermediate net, permutation orbifold and every finite group orbifold of a holomorphic net.

**Diagnostic, not checked line by line.** Pairs $(\mathcal N,\alpha)$ exist. Take the adjoint part of the $SU(3)$ category at level $4$ with charge conjugation. Its five simple objects have weights $h=C_2/7$ equal to $0,3/7,8/7,6/7,6/7$. None of the last four is an integer, so there is no étale algebra. Every nontrivial $X\otimes\bar X$ contains the adjoint object, so the category is simple. The twists are not closed under complex conjugation. Conjugation exchanges the two objects of weight $6/7$. That it is a braided autoequivalence is part of [Edie-Michell, Thm 1.1 p. 2](https://arxiv.org/pdf/2002.03220#page=2). In this case the symmetry does lift, through the outer automorphism of $SU(3)$. This input is Lie-theoretic and is not one of the moves in (a). The pair serves only to show that Theorem F is not empty and is no progress on the conjecture.

**Reading.** A proof of (SL) has to construct symmetries of nets that act on the simple anisotropic blocks themselves. For a net from a compact group they come from the group. For an arbitrary category no source of such symmetries is known to me.
