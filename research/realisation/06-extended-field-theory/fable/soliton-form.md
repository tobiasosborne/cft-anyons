# Which structure on the bicommutant category is equivalent to UR0?

**Question.** The [card](../README.md) asks whether the bicommutant category of $\mathcal C$ determines a net, canonically or after a choice, and which extra structure on it is equivalent to [UR0](../../conjecture.md#1-statements).

**Answer in short.** UR0 is equivalent to a statement about the *centre* of a soliton category (F1). An abstract equivalence of the solitons with the commutant $\mathcal C'$ is sufficient (F2) and is conjecturally necessary. The extra structure is a second, geometric position of $\mathcal C'$ in $\operatorname{Bim}(R)$, in which the outer modular flow of $R$ splits between the category and its commutant (K1, K2). Nothing found here produces that position for an arbitrary $\mathcal C$. Author: Fable prover of pair 6, 29 December 2026. Everything is proposed and unreviewed.

Sources with pages are in [sources.md](sources.md). Two more are used here.

- **[DIT]** S. Del Vecchio, S. Iovieno, Y. Tanimoto, *Solitons and nonsmooth diffeomorphisms in conformal nets*, [arXiv:1811.04501v2](https://arxiv.org/abs/1811.04501). Proposition 3.5, p. 15, and Theorem 3.6, p. 16, read.
- [Hen17, Remark 3.3, p. 13]. A conformal net in the usual sense that is strongly additive and diffeomorphism covariant induces a net in the sense of [Hen17, Def. 3.1], and these correspond bijectively to the chiral nets of that definition.

## Standing hypotheses

- (D) Nets on the circle are diffeomorphism covariant. Then a completely rational net is a finite-index chiral net in the sense of [Hen17], by Remark 3.3 there. UR0 as stated in [conjecture.md](../../conjecture.md) does not say whether diffeomorphism covariance is part of "conformal". Every result below assumes it.
- $\operatorname{Rep}_f$ is the category of finite direct sums of irreducible representations [Hen17, p. 3]. The braiding is that of Kawahigashi–Longo–Müger, as in [Hen17, Thm. A].

## Results

### F1. The centre form

**Inputs.** $\mathcal C$ a unitary fusion category. $\mathcal A$ a finite-index net in the sense of [Hen17].

**Output.** $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)$ as braided dagger tensor categories if and only if $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ as braided dagger tensor categories.

**Proof.**

⟨1⟩1. $Z(T_{\mathcal A})\simeq\operatorname{Rep}(\mathcal A)$ as braided categories.
**Proof.** [Hen17, Thm. A, third bullet, p. 7].

⟨1⟩2. $\operatorname{Rep}(\mathcal A)=\mathrm{Hilb}\otimes_{\mathrm{Vec}}\operatorname{Rep}_f(\mathcal A)$ and $\operatorname{Rep}_f(\mathcal A)$ is modular.
**Proof.** [Hen17, Remark 1.2, p. 4].

⟨1⟩3. If $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)$ then $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}$.
**Proof.** By ⟨1⟩1 and ⟨1⟩2.

⟨1⟩4. If $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}$ then $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)$.
**Proof.** By ⟨1⟩1 the equivalence is one of $\operatorname{Rep}(\mathcal A)$ with $Z(\mathcal C)\otimes_{\mathrm{Vec}}\mathrm{Hilb}$. An equivalence preserves simple objects and finite direct sums, so it restricts to the full subcategories of finite direct sums of simple objects. These are $\operatorname{Rep}_f(\mathcal A)$ on one side, and on the other the objects $\bigoplus_kz_k\otimes K_k$ with all $K_k$ finite-dimensional, which form a copy of $Z(\mathcal C)$.

⟨1⟩5. **QED.** By ⟨1⟩3 and ⟨1⟩4.

So UR0 under (D) says exactly this: *for every $\mathcal C$ there is a finite-index chiral net whose soliton category has centre $Z(\mathcal C)\otimes\mathrm{Hilb}$.* The bicommutant categories $\mathcal C''$, $\mathcal C'$ and $T_{\mathcal A}$ all have this centre up to reversal, by [Z1](centre-of-commutant.md).

### F2. An abstract equivalence with the commutant suffices

**Inputs.** As in F1, and $\alpha:\mathcal C\to\operatorname{Bim}(R)$ fully faithful with $R$ hyperfinite of type III$_1$.

**Output.** If $T_{\mathcal A}\simeq\mathcal C'$ as dagger tensor categories, then $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)^{\mathrm{rev}}\simeq Z(\mathcal C^{\mathrm{mp}})$.

**Proof.** ⟨1⟩1. $\operatorname{Rep}(\mathcal A)\simeq(Z(\mathcal C)\otimes\mathrm{Hilb})^{\mathrm{rev}}$ by [Z2](centre-of-commutant.md). ⟨1⟩2. Restrict to finite direct sums of simple objects as in F1 ⟨1⟩4. ⟨1⟩3. **QED** with the remark on the reversal after Z2.

### F3. The position is forced

For a finite-index net the commutant of $T^+_{\mathcal A}$ in $\operatorname{Bim}(\mathcal A(I_-))$ is $T^-_{\mathcal A}$ [Hen17, Thm. A], which is $T^+_{\mathcal A}$ transported by the rotation $z\mapsto-z$ ([N1 ⟨1⟩6](not-solitons.md)). By [N3](not-solitons.md) this is never the position of Henriques and Penneys, whose commutant is $\mathcal C\otimes\mathrm{Hilb}$.

### K1. Kinks: the soliton category contains a copy of the positive reals

**Inputs.** $\mathcal A$ a diffeomorphism covariant conformal net on $S^1$ as in [DIT, §2]. Solitons with respect to the point $-1$.

**Output.** There are irreducible solitons $\sigma_\nu$ of index one, labelled by homeomorphisms $\nu$ fixing $-1$ that are smooth away from $-1$ with one-sided derivatives of all orders. $\sigma_{\nu_1}\cong\sigma_{\nu_2}$ if and only if $r(\nu_1)=r(\nu_2)$, where $r(\nu)\in\mathbb R_+$ is the ratio of the right and left first derivatives at $-1$. For $r(\nu)\neq1$ the soliton does not extend to a representation of the net.

**Proof.** [DIT, Prop. 3.5, p. 15 and Thm. 3.6, p. 16]. ∎

So $T_{\mathcal A}$ has uncountably many classes of irreducible objects of index one, one for each jump $r$ of the derivative at the base point. This is a second proof, under (D), that $T_{\mathcal A}\not\simeq\mathcal C\otimes\mathrm{Hilb}$.

## Open claims and conjectures

Nothing in this section is proved. Each item says what is missing.

**K2. The outer modular flow splits (claim with a sketch).** Let $R=\mathcal A(I_-)$. By Bisognano–Wichmann, recalled and not read, the modular group of $(R,\Omega)$ is implemented by the dilations fixing $\pm1$. The bimodule of the modular automorphism $\sigma_t$ is the Connes class $\delta_t\in\operatorname{Out}(R)$. It is the map that dilates on $I_-$ and is the identity on $I_+$, so it has a jump of the derivative at $1$ and the inverse jump at $-1$. The proof of [DIT, Thm. 3.6] uses exactly this map $\psi_t$ and that the jumps at $1$ and $-1$ cancel in $\psi_t\circ\nu_\pi^{-1}$. The claim is
$$\delta_t\;\cong\;k^+_t\boxtimes k^-_{-t},\qquad k^+_t\in T^+_{\mathcal A},\quad k^-_{-t}\in T^-_{\mathcal A}=(T^+_{\mathcal A})',$$
with $k^\pm$ the kinks of K1 at $\pm1$, and $\delta_t\notin T^\pm_{\mathcal A}$ for $t\neq0$. Missing: a written proof that the composite of the two kink bimodules is the bimodule of $\sigma_t$, and that a kink at the point where compatibility is required excludes membership.

In the position of Henriques and Penneys the opposite should hold: $\delta_t$ carries a canonical unitary half-braiding with every bimodule of finite index, so $\delta_t\in\mathcal C'$. This is recalled (Longo, Izumi) and unverified.

If both hold, the place of the Connes class separates the two positions, and suggests the form of the extra structure:

**Proposed definition (geometric position).** A positive representation $\pi:T\to\operatorname{Bim}(S)$ of a bicommutant category, $S$ hyperfinite of type III$_1$, is *half-sided* if there are homomorphisms $k:\mathbb R\to\operatorname{Pic}(T)$ and $k':\mathbb R\to\operatorname{Pic}(T')$ with $\delta_t\cong\pi(k_t)\boxtimes k'_{-t}$ for all $t$ and $\pi(k_t)\notin T'$ for $t\neq0$. This is the categorified form of a half-sided modular inclusion. Every finite-index net under (D) gives one, if K2 holds.

**Conjecture S (solitons are the commutant).** If $\operatorname{Rep}_f(\mathcal A)\simeq Z(\mathcal C)$ then $T_{\mathcal A}\simeq(\mathcal C^{\mathrm{mp}})'$ as bicommutant categories, with no compatibility of embeddings. Evidence: equal centres (Z1, F1), unique absorbing objects with endomorphism algebras that are factors on both sides ([Hen17, p. 26], [HP17, Thm. 5.12]), Morita invariance of $\mathcal C'$ [HP20, Thm. B] matching the fact that $\operatorname{Rep}\mathcal A$ sees only the Morita class. No proof, and no source states it.

**Conjecture I (holomorphic nets are of type I).** For a holomorphic net $\mathcal B$ with $\mathcal B(I)\neq\mathbb C$, $T_{\mathcal B}\simeq\operatorname{Bim}(R)$ as tensor categories. This is Conjecture S for $\mathcal C=\mathrm{Vec}$. By [N3](not-solitons.md) the equivalence cannot be the inclusion $T_{\mathcal B}\subset\operatorname{Bim}(\mathcal B(I_-))$. A dependence on the central charge modulo 24 is not excluded.

**Consequences if S or I holds. Each is conditional.**

1. *No canonical net.* If $\mathcal A$ realises $Z(\mathcal C)$ and $\mathcal H$ is holomorphic, then $\mathcal A\otimes\mathcal H$ realises it too. Under S both have solitons $(\mathcal C^{\mathrm{mp}})'$. So the abstract bicommutant category determines no net and no central charge. The choices contain all holomorphic nets. Unconditionally: $\mathcal C'$ depends only on the Morita class of $\mathcal C$ [HP20, Thm. B], so any construction from $\mathcal C'$ alone is a construction from $Z(\mathcal C)$ alone.
2. *Every category acts on every holomorphic net by solitons.* Under I, a fully faithful $\mathcal C\to\operatorname{Bim}(R)$ [HP17, Thm. 3.5] gives a fully faithful tensor functor $\beta:\mathcal C\to T^+_{\mathcal B}$ for *every* holomorphic $\mathcal B$ with infinite local algebras, unique up to the equivalence of [HP20, Thm. 3.10]. The topological half of UR0′ would then cost nothing. This is how the analytic input and the categorical input separate in this language.
3. *What is left is geometric.* Given $\beta:\mathcal C\to T^+_{\mathcal B}$, its reflection $\beta^-$ into $T^-_{\mathcal B}=(T^+_{\mathcal B})'$ commutes with it by [Hen17, Thm. A], the canonical algebra $\bigoplus_xx\boxtimes\bar x$ of $\mathcal C\boxtimes\mathcal C^{\mathrm{mp}}$ maps to an algebra in $\operatorname{Bim}(\mathcal B(I_-))$, and its subfactor $N_\beta\subset\mathcal B(I_-)$ of index $\dim\mathcal C$ is the candidate for $\mathcal A(I_-)$. This rests on the Longo–Rehren construction and on α-induction, both recalled and unverified. Then UR0′ for $\mathcal C$ is the statement

   > **(G)** for some holomorphic $\mathcal B$ the action $\beta$ can be chosen in its class so that $U(g)N_\beta U(g)^*\subset N_\beta$ for every Möbius map $g$ with $gI_-\subset I_-$.

   A von Neumann subalgebra of $\mathcal B(I_-)$ invariant under this semigroup generates a covariant subnet by $\mathcal A(gI_-):=U(g)N_\beta U(g)^*$. This is recalled as standard and is unverified here. The semigroup contains the modular group of $\mathcal B(I_-)$ and the half-sided translations, so (G) is a half-sided modular condition on the pair $N_\beta\subset\mathcal B(I_-)$. It is the same hard point as on the cards of directions 1 and 2, reached from the other side.

## Answer to the decisive first question

- *Does the bicommutant category determine a net whose solitons it is?* $\mathcal C''=\mathcal C\otimes\mathrm{Hilb}$ is never the soliton category of a net with infinite factors as local algebras ([N1](not-solitons.md)). For $\mathcal C'$ the question is open. If the answer is yes for some net, that net realises the centre of $\mathcal C^{\mathrm{mp}}$ (F2). Canonically: no source and no argument gives a net, and under Conjecture S none can be canonical. The buddy's S2 gives a formal reason that no Möbius action on the category is natural.
- *Which extra structure is equivalent to UR0?* Proved: a finite-index chiral net with $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes\mathrm{Hilb}$ (F1). Proposed: a half-sided position of $\mathcal C'$ that comes from a net. The equivalence of the proposed form with UR0 needs Conjecture S and K2 and is not proved.

## Where the analytic input would come from

As [conjecture.md §4](../../conjecture.md#4-why-a-host-seems-unavoidable) asks. In this language the analytic input is the host $\mathcal B$ together with the position (G). The bicommutant category supplies only the topological half. I found no reason why (G) can be met for an arbitrary category, and no obstruction to it.

## Diagnostics and dead ends

- **Dead end.** "The bicommutant category $\mathcal C\otimes\mathrm{Hilb}$ is the soliton category." False by N1.
- **Dead end.** "Actions of $\mathcal C$ on a holomorphic net by *defects* in the three-category of nets." If $\mathcal B$ is invertible there, its endomorphisms are those of the trivial net, which are von Neumann algebras under the spatial tensor product, and a monoidal functor from $\mathcal C$ into them forces integer dimensions. So the action of $\mathcal C$ on $\mathcal B$ in UR0′ is not by defects in that sense. It is by solitons, objects of $T^+_{\mathcal B}$, one categorical level down. This is a heuristic from recalled statements of Bartels–Douglas–Henriques, not a result.
- **Not done.** No attempt was made to prove Conjecture S or I. The first test would be whether $T_{\mathcal B}$ for a holomorphic net is generated by its invertible objects and the absorbing object in the way $\operatorname{Bim}(R)$ is not.
