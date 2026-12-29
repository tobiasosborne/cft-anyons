# Compositions

*Stage 2 of the [digest](README.md). Written by the reader, an Opus 5.6. **Every statement is proposed and conditional on the drafts it cites, all of which are unreviewed in the sense of the register.** Labels Comp-n are the reader's.*

**Question.** What follows by putting two or more drafts together, when their hypotheses and conventions really match?

Each item names its inputs, gives a Lamport proof whose steps cite draft statements, and says what was checked. No new method is used. Where one would be needed, the item stops and states an open question. Notation is that of [definitions](definitions.md). $\mathfrak U$ and $\mathfrak R$ are the classes of Def-15, $\trianglerighteq$ is domination.

| | Statement | Joins directions |
|---|---|---|
| [Comp-1](#comp-1-six-forms-of-the-conjecture-for-one-category) | six forms of $\mathrm{UR0}(\mathcal C)$ | 1, 2, 4, 5 |
| [Comp-2](#comp-2-growth-on-one-lattice-host-settles-everything-the-acting-category-dominates) | growth on one lattice host settles everything the acting category dominates | 3, 4, 7 |
| [Comp-3](#comp-3-a-commuting-pair-with-growth-realises-everything-below-its-category) | the same for commuting pairs, without a Q-system | 3, 4 |
| [Comp-4](#comp-4-conjecture-l-is-needed-for-doubles-of-prime-modular-categories-only) | Conjecture L for prime doubles suffices | 3, 4, 7 |
| [Comp-5](#comp-5-a-weak-thermal-realisation-with-a-mirror-suffices) | a rational weak thermal realisation with a mirror suffices | 4, 5, 7 |
| [Comp-6](#comp-6-one-symmetric-net-per-category-and-one-residue) | the two splittings of UR0 share one half | 4 fable, 4 opus |
| [Comp-7](#comp-7-the-galois-correspondence-inside-one-host) | intermediate nets of a host | 1, 4, 7 |
| [Comp-8](#comp-8-solitons-and-hosts) | solitons and hosts | 1, 6 |
| [Comp-9](#comp-9-thermal-states-of-the-clifford-net-give-conformal-nets) | thermal states of the Clifford net give conformal nets | 5, 7 |
| [Comp-10](#comp-10-a-charged-vacuum-of-a-simple-generator-is-not-quasi-free) | a charged vacuum of a simple generator is not quasi-free | 5, 7 |
| [Comp-11](#comp-11-flag-f2-falls-with-lemma-v) | flag F2 falls with Lemma V | 4 fable, 4 opus |

## Comp-1. Six forms of the conjecture for one category

**Inputs.** A unitary fusion category $\mathcal C\not\simeq\mathrm{Vec}$. Nets are Möbius covariant. Drafts 1F3 and 4F4 (Res-1), 2F2 (Res-17), 4O7 N3 (Res-18), 4O2 (Res-7), 5O6 (Res-25).

**Output.** The following are equivalent.

- (a) $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ for a completely rational net $\mathcal A$.
- (b) $\mathcal C$ has a host.
- (c) An S-structure for $\mathcal C$ exists.
- (d) There are a completely rational net $\mathcal B$ with a mirror and a finite-index subnet whose module category dominates $\mathcal C$.
- (e) Some unitary fusion category $\mathcal E\trianglerighteq\mathcal C$ satisfies (a).
- (f) Some $Z(\mathcal C)$-charged shift system has a regular thermal functional whose net is split with two-interval index $(\dim\mathcal C)^2$.

**⟨1⟩1.** (a) ⇔ (b), with the same net $\mathcal A$. **Proof.** 1F3 (1) ⇔ (2), also 4F4.

**⟨1⟩2.** (b) ⇔ (c). **Proof.** (b) is UR0′ for $\mathcal C$ by Def-14, and 2F2 says that this is equivalent to (c).

**⟨1⟩3.** (b) ⇒ (d). **Proof.** A holomorphic net has $\operatorname{Rep}\simeq\mathrm{Vec}$ and is its own mirror. The module category is $\mathcal C$, and $\mathcal C\trianglerighteq\mathcal C$ with $K=1$.

**⟨1⟩4.** (d) ⇒ (a). **Proof.** 4O7, Theorem N3.

**⟨1⟩5.** (a) ⇔ (e). **Proof.** Take $\mathcal E=\mathcal C$ for one direction. The other is 4O2, M1 (a).

**⟨1⟩6.** (a) ⇔ (f). **Proof.** 5O6 for $\mathcal M=Z(\mathcal C)$, which is unitary modular by 4F1 (U5), is not $\mathrm{Vec}$ since $\dim Z(\mathcal C)=(\dim\mathcal C)^2>1$, and has the index named in (f).

**⟨1⟩7. QED.** ⟨1⟩1 to ⟨1⟩6.

**Checked.** 2F2 uses Bischoff's notion of subnet and the net axioms of Guido, Longo and Wiesbrock, both Möbius covariant as in 1F1. Its (S5) uses the category of modules of the same Q-system. 2F2 left open whether UR0 gives an S-structure for $\mathcal C$ itself. ⟨1⟩1 answers that. **Depends on** flag F1 in ⟨1⟩4 and ⟨1⟩5, and on 5O5, which has no review, in ⟨1⟩6. ⟨1⟩1 and ⟨1⟩2 rest on statements accepted across the pairs. **No form is easier by itself.** The use is that a prover may aim at the weakest, (d) or (e).

## Comp-2. Growth on one lattice host settles everything the acting category dominates

**Inputs.** $L$ even positive definite of rank $c\ge1$, $\mathcal B=\mathcal A_{V_L}$, with a mirror. $S\subset V_L$ a unitary subalgebra with the conformal vector of $V_L$ and $\ell:=\limsup_{t\downarrow0}e^{-\pi^2c/6t}\operatorname{ch}S>0$. Drafts 3O2 (Res-29), 4O7 N3 (Res-18), 4O2, 4F2, 7F4.

**Output.** Let $\Theta$ be the Q-system of $\mathcal A_S\subset\mathcal B$ and $\mathcal F=(\operatorname{Rep}\mathcal A_S)_\Theta$.

1. $\mathcal A_S$ is completely rational, the limit exists, and $[\mathcal B:\mathcal A_S]=\ell^{-1}\lvert L^*/L\rvert^{-1/2}$.
2. $\dim\mathcal F=\ell^{-1}\lvert L^*/L\rvert^{1/2}$.
3. Every fusion category dominated by $\mathcal F$ is in $\mathfrak U$.
4. If $L$ is unimodular, $\mathcal A_S\subset\mathcal B$ is a host of $\mathcal F$ and $\dim\mathcal F=\ell^{-1}$.
5. UR0 holds if for every prime unitary modular category $\mathcal N$ there is such a pair $(L,S)$ with $\mathcal F\trianglerighteq\mathcal N$.

**⟨1⟩1.** (1) holds. **Proof.** 3O2, and step ⟨1⟩3 of its proof, which gives the limit as $\lvert L^*/L\rvert^{-1/2}[\mathcal B:\mathcal A_S]^{-1}$.

**⟨1⟩2.** $\mathcal A_S\subset\mathcal B$ is a finite-index inclusion of completely rational nets in the sense of 04, and $\Theta$ is connected étale. **Proof.** By ⟨1⟩1 and the correspondence of unitary subalgebras with Möbius covariant subnets used in 3O2. Then 4F2 (E3).

**⟨1⟩3.** (2) holds. **Proof.** $Z(\mathcal F)\simeq\operatorname{Rep}\mathcal A_S\boxtimes(\operatorname{Rep}\mathcal B)^{\rm rev}$ by step ⟨1⟩1 of 4O7 N3. Take dimensions. $(\dim\mathcal F)^2=\mu(\mathcal A_S)\,\mu(\mathcal B)=\ell^{-2}\lvert L^*/L\rvert$ by 3O2 and $\mu(\mathcal B)=\lvert L^*/L\rvert$, quoted there.

**⟨1⟩4.** (3) holds. **Proof.** 4O7 N3, with ⟨1⟩2 and the mirror of $\mathcal B$.

**⟨1⟩5.** (4) holds. **Proof.** For $L$ unimodular $\mu(\mathcal B)=1$, so $\mathcal B$ is holomorphic. Use Def-14 and (2).

**⟨1⟩6.** (5) holds. **Proof.** By (3) $\mathcal N\in\mathfrak U$, that is $\mathcal N\boxtimes\mathcal N^{\rm rev}\simeq Z(\mathcal N)$ is realised. Apply 7F4, (iii) ⇒ (i).

**⟨1⟩7. QED.** ⟨1⟩1, ⟨1⟩3 to ⟨1⟩6.

**Checked.** The subnets of 03 contain the Virasoro net and so are subnets in the weaker sense of 04. The index of 03 is the Pimsner–Popa constant, and its agreement with the index of 04 is the open citation F2 of the review of 3O1. That a lattice net has a mirror is a remark without proof in 4O7. For unimodular $L$ nothing is needed. **What it adds.** It replaces (U3), (H2) and (H3) of Fable's Theorem M (3F1) by growth, as both provers of pair 3 say in words, and weakens Conj-17, since $\mathcal F$ need not be $\mathcal C$. The existence of $S$ is untouched.

## Comp-3. A commuting pair with growth realises everything below its category

**Inputs.** $L$ even unimodular, $S\subset V_L$ unitary with $S^{cc}=S$ and $\ell=\lim_{t\downarrow0}e^{-\pi^2c/6t}Z_SZ_{S^c}>0$. The conformal vector need not lie in $S$. Drafts 3O6 (Res-30), 4F2, 4O2, 4O1.

**Output.** $\mathcal M=\operatorname{Rep}\mathcal A_S$ and $\mathcal M^{\rm rev}$ are in $\mathfrak R$, $\dim\mathcal M=\ell^{-1}$, and every fusion category dominated by $\mathcal M$, regarded as a fusion category, is in $\mathfrak U$.

**⟨1⟩1.** $\mathcal A_S$ and $\mathcal A_{S^c}$ are completely rational, $\operatorname{Rep}\mathcal A_{S^c}\simeq\mathcal M^{\rm rev}$ and $\dim\mathcal M=\ell^{-1}$. **Proof.** 3O6, with $\dim\operatorname{Rep}=\mu$.

**⟨1⟩2.** $Z(\mathcal M)\simeq\mathcal M\boxtimes\mathcal M^{\rm rev}$ is realised by $\mathcal A_S\otimes\mathcal A_{S^c}$. So $\mathcal M\in\mathfrak U$. **Proof.** 4F2, Lemma P, and X2 of 4O1.

**⟨1⟩3. QED.** 4O2, M1 (a).

**Checked.** Both drafts use the same nets $\mathcal A_S$ and the braiding convention does not enter. 3O6 notes that $Z(\mathcal C)$ is reached if $\ell=1/(\dim\mathcal C)^2$ and one representation category is identified. Here it is enough that $\operatorname{Rep}\mathcal A_S$ *dominates* $\mathcal C$, for instance contains it as a fusion subcategory or maps onto it. This is the only growth statement of the wave that applies to subalgebras without the conformal vector, hence to cosets, which 3F4 (R1) keeps apart from conformal subalgebras.

## Comp-4. Conjecture L is needed for doubles of prime modular categories only

**Inputs.** The class $\mathscr G$ of 3F3, with (G2), (G3) and the identification of module categories of extensions used there. Draft 3F4 (R2), 7F4.

**Output.** The following are equivalent.
(i) Conjecture L. For every unitary fusion category $\mathcal C$ some $W\in\mathscr G$ has $\operatorname{Rep}W\simeq Z(\mathcal C)$.
(ii) For every prime unitary modular category $\mathcal N$ some $W\in\mathscr G$ has $\operatorname{Rep}W\simeq\mathcal N\boxtimes\mathcal N^{\rm rev}$.

**⟨1⟩1.** If $W\in\mathscr G$ and $K$ is connected étale in $\operatorname{Rep}W$, some $U\in\mathscr G$ has $\operatorname{Rep}U\simeq(\operatorname{Rep}W)_K^0$.
**Proof.** Steps ⟨1⟩4 ⟨2⟩1, ⟨2⟩2 and the first sentence of ⟨2⟩4 in the proof of 3F3 are written for $I(\mathbf 1)$ and use only that this algebra is connected étale. R2 of 3F4 states the result in this generality.

**⟨1⟩2.** If $W_i\in\mathscr G$ then $W_1\otimes W_2\in\mathscr G$ and $\operatorname{Rep}(W_1\otimes W_2)\simeq\operatorname{Rep}W_1\boxtimes\operatorname{Rep}W_2$. **Proof.** (G2) and R2 of 3F4.

**⟨1⟩3.** (i) ⇒ (ii). **Proof.** $\mathcal N$ is a unitary fusion category and $Z(\mathcal N)\simeq\mathcal N\boxtimes\mathcal N^{\rm rev}$, 7F4 ⟨1⟩1.

**⟨1⟩4.** (ii) ⇒ (i).

> **⟨2⟩1.** Let $\mathcal M=Z(\mathcal C)$. Some $W\in\mathscr G$ has $\operatorname{Rep}W\simeq\mathcal M\boxtimes\mathcal M^{\rm rev}$. **Proof.** Factor $\mathcal M$ into unitary primes, 7F4 ⟨1⟩2, and use (ii) and ⟨1⟩2.
>
> **⟨2⟩2.** $\mathcal M\boxtimes\mathcal M^{\rm rev}$ has a connected étale algebra with local modules $\mathcal M$. **Proof.** 7F4 ⟨1⟩3, steps ⟨2⟩2 and ⟨2⟩3.
>
> **⟨2⟩3. QED.** ⟨1⟩1.

**⟨1⟩5. QED.** ⟨1⟩3 and ⟨1⟩4.

**Checked.** The proof of 7F4 uses nets only through "products" and "extensions", for which ⟨1⟩1 and ⟨1⟩2 are the counterparts in $\mathscr G$. R2 is argued in 3F4 and is not in Lamport form. With 3F3, statement (ii) implies UR0 and UR0′ for every category. Of the four sources that 3F3 quotes, Reutter's Theorem 5, Theorem 3.2 of Carpi, Gaudio, Giorgetti and Hillier, and Remark 3.4, Proposition 4.4 and Theorem 4.10 of Davydov, Müger, Nikshych and Ostrik are recorded as read in [01 fable](../01-holomorphic-host/fable/sources.md) and [04 fable](../04-closure-and-reduction/fable/sources.md). Remark 4.3 of the second paper is not.

## Comp-5. A weak thermal realisation with a mirror suffices

**Inputs.** A unitary fusion category $\mathcal C\not\simeq\mathrm{Vec}$, $\mathcal M=Z(\mathcal C)$. Drafts 5O2, 5O5 (a), 5O6, 4F2, 4F5, 7F4 with Müger's Theorem 4.2 as quoted there.

**Output.** The following are equivalent.
(i) $\mathcal C\in\mathfrak U$.
(ii) Some $\mathcal M$-charged shift system has a regular thermal functional whose net $\hat{\mathcal A}$ is split with *finite* two-interval index, and $\mathcal N^{\rm rev}\in\mathfrak R$ for the centraliser $\mathcal N$ of $\mathcal M$ in $\operatorname{Rep}\hat{\mathcal A}$.

**⟨1⟩1.** (i) ⇒ (ii). **Proof.** 5O6 gives a system with $\operatorname{Rep}\hat{\mathcal A}\simeq\mathcal M$ and finite index. Then $\mathcal N=\mathrm{Vec}\in\mathfrak R$.

**⟨1⟩2.** Under (ii), $\hat{\mathcal A}$ is completely rational. **Proof.** It is strongly additive by 5O2 and split of finite index by assumption, Def-3.

**⟨1⟩3.** $\operatorname{Rep}\hat{\mathcal A}\simeq\mathcal M\boxtimes\mathcal N$ with $\mathcal N$ unitary modular. **Proof.** By 5O5 (a) $\mathcal M$ is a full braided fusion subcategory, and it is modular. Apply Müger's Theorem 4.2.

**⟨1⟩4.** $\mathcal M\boxtimes Z(\mathcal N)\in\mathfrak R$. **Proof.** $\mathcal M\boxtimes\mathcal N\in\mathfrak R$ by ⟨1⟩2 and ⟨1⟩3 and $\mathcal N^{\rm rev}\in\mathfrak R$. Use Lemma P of 4F2 and $Z(\mathcal N)\simeq\mathcal N\boxtimes\mathcal N^{\rm rev}$.

**⟨1⟩5.** $\mathcal M\in\mathfrak R$. **Proof.** $1\boxtimes I(1)$ is connected étale in $\mathcal M\boxtimes Z(\mathcal N)$ with local modules $\mathcal M$, steps ⟨1⟩2 and ⟨1⟩3 of R4 in 4F5. Apply Lemma E (E4) of 4F2.

**⟨1⟩6. QED.** ⟨1⟩1 and ⟨1⟩5.

**Checked.** For a completely rational net the sectors of 5O5 are all of $\operatorname{Rep}$ in the sense of 04. The [ledger of 05 opus](../05-correlators-and-positivity/opus/README.md) states a version of this without proof. In (ii) the system must be allowed to be larger than $\mathfrak U(\mathcal M)$, as in 5O6, since the net built from $\mathfrak U(\mathcal M)$ alone may be a smaller net than the given one. **What it adds.** The exact value of the index in 5O6 is replaced by finiteness and a mirror for the surplus. By Res-8 it is enough to do this for $\mathcal C$ prime modular. **Depends on** flag F1.

## Comp-6. One symmetric net per category and one residue

**Inputs.** 4F15 (Theorem S6 and its corollary), 4O5 (M5, M6), 4O6 (N1). (FS), (SL), (T), (A) as in Def-17 and Def-12, with (SL) restricted to images of unitary extensions, as in 4O6.

**Output.** (FS) ⇔ (SL). So UR0 is equivalent to each of (FS) ∧ (T), (FS) ∧ (A), (SL) ∧ (T), (SL) ∧ (A). Under (FS) the residues (T) and (A) are equivalent.

**⟨1⟩1.** (FS) ⇒ (SL). **Proof.** By 4F15 (ii), (c) ⇒ (a), every faithful finite extension of $\mathcal D\in\mathfrak U$ is in $\mathfrak U$. M5, (i) ⇒ (ii), gives the net required by (SL).

**⟨1⟩2.** (SL) ⇒ (FS). **Proof.** By 4F15 (i) $\mathcal D$ has a faithful unitary extension whose homomorphism is onto $\operatorname{Aut}^{br}Z(\mathcal D)$. (SL) for this image is full symmetry at $\mathcal D$.

**⟨1⟩3.** UR0 ⇔ (FS) ∧ (T) ⇔ (SL) ∧ (A). **Proof.** The corollary of 4F15 and N1 of 4O6.

**⟨1⟩4. QED.** Exchange (FS) and (SL) in ⟨1⟩3 by ⟨1⟩1 and ⟨1⟩2. Under (FS) both residues are equivalent to UR0.

**Checked.** Both provers define symmetries as finite groups of vacuum preserving unitaries commuting with the Möbius group. 04 fable takes $\mathfrak U$ to consist of unitary categories and 04 opus of all fusion categories. This makes no difference, since $\mathcal D\simeq Z(\mathcal D)_{I(1)}$ is unitarisable by 4O10 (b) when $Z(\mathcal D)$ is realised. **Depends on** flags F1 and F4 and on ENO §5.1, which Fable did not read when accepting M5. **What it adds.** The [review of 4O6](../04-closure-and-reduction/fable/review-reduction.md) compares (T) and (A) as classes. Here they are the same statement once symmetries lift.

## Comp-7. The Galois correspondence inside one host

**Inputs.** A host $\mathcal A\subset\mathcal B$ of $\mathcal C$ with Q-system $\Theta$. 7F2 with its sources S3.1 and S4.1, 4F8, 1F7, 1F6. From the [sources of 04 fable](../04-closure-and-reduction/fable/sources.md), §6.1 of Bischoff, Kawahigashi and Longo in the one to one form, and Theorem 3.9 of Carpi, Gaudio, Giorgetti and Hillier.

**Output.**

1. $\mathcal A'\mapsto\mathcal D$ with $\Theta'=\alpha(\mathcal D)$ is an injective, order reversing map from the nets between $\mathcal A$ and $\mathcal B$ to the fusion subcategories of $\mathcal C$, with $\operatorname{Rep}\mathcal A'\simeq Z(\mathcal D)$ and $[\mathcal B:\mathcal A']=\dim\mathcal D$.
2. For every fusion subcategory $\mathcal D$ there are an algebra automorphism $\sigma$ of $\Theta$ and an intermediate net $\mathcal A'$ with $\Theta'=\sigma(\alpha(\mathcal D))$, so $\operatorname{Rep}\mathcal A'\simeq Z(\mathcal D)$.
3. If the category $\mathcal F$ of 1F7 is $\mathcal C$ or its opposite, the map of (1) is a bijection.

**⟨1⟩1.** The map is defined with the stated properties. **Proof.** 7F2 (a).

**⟨1⟩2.** It is injective. **Proof.** $\mathcal D$ determines the subalgebra $\alpha(\mathcal D)\subset\Theta$, hence the projection $P$ onto it, and by S4.1 the intermediate algebra is $\iota(N_P)v$, determined by $P$. A net is determined by its algebra for one interval through covariance.

**⟨1⟩3.** It reverses the order. **Proof.** $\mathcal A'_1\subset\mathcal A'_2$ gives $\Theta'_1\subset\Theta'_2$, by S4.1 for the two inclusions, and $\alpha$ reverses the order by S3.1.

**⟨1⟩4.** (2) holds.

> **⟨2⟩1.** There are nets $\mathcal A\subset\mathcal D_{\mathcal D}\subset\mathcal B_1$, with $\alpha(\mathcal D)$ as Q-system of the first step, such that the Q-system of $\mathcal A\subset\mathcal B_1$ is isomorphic to $\Theta$ as an algebra over $\alpha(\mathcal D)$. **Proof.** 4F8 ⟨1⟩2 and the first sentence of ⟨1⟩3.
>
> **⟨2⟩2.** There is a unitary equivalence of $\mathcal B_1$ and $\mathcal B$ over $\mathcal A$. **Proof.** The two Q-systems are isomorphic as algebras, hence unitarily equivalent by Theorem 3.9. Then use the uniqueness in §6.1. The equivalence respects vacuum and covariance, as recorded there.
>
> **⟨2⟩3. QED.** The image $\mathcal A'$ of $\mathcal D_{\mathcal D}$ is an intermediate net. Its subalgebra is the image of $\alpha(\mathcal D)$ under the algebra automorphism $\sigma$ of $\Theta$ that compares ⟨2⟩1 with ⟨2⟩2. $\sigma$ induces a braided equivalence of local modules.

**⟨1⟩5.** (3) holds. **Proof.** By 1F7 the intermediate nets are in bijection with the fusion subcategories of $\mathcal F$, a finite set. An injection between finite sets of the same size is a bijection.

**⟨1⟩6. QED.** ⟨1⟩1 to ⟨1⟩5.

**Checked.** This is the step that 4F8 marks "not checked", closed with the uniqueness half that it names, up to $\sigma$. The hypothesis of (3) is expected from the source and is not recorded in the drafts. In terms of projections, by 1F6 the intermediate nets are the closed projections $f\ge e_{\mathcal A}$. **Not claimed.** That the acting category of $\mathcal A'\subset\mathcal B$ is $\mathcal D$.

## Comp-8. Solitons and hosts

**Inputs.** 6F4, 6F5, 1F3. $\mathcal A$ is a completely rational net that is diffeomorphism covariant, hypothesis (D) of 06 fable.

**Output.** (1) $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes\mathrm{Hilb}$ iff $\mathcal A$ has a holomorphic extension of finite index with acting category $\mathcal C$. (2) If $T_{\mathcal A}\simeq\mathcal C'$ as abstract dagger tensor categories, then $\mathcal A$ has a holomorphic extension of finite index with acting category $\mathcal C^{\rm mp}$, and one for every category Morita equivalent to it.

**⟨1⟩1.** (1). **Proof.** The left side is equivalent to $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$ by 6F5, and this to the right side by 1F3, with the given $\mathcal A$.

**⟨1⟩2.** (2). **Proof.** $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C^{\rm mp})$ by 6F4. Apply 1F3 with its addendum.

**⟨1⟩3. QED.**

**Checked.** Both sides use the braiding of Kawahigashi, Longo and Müger, and $\operatorname{Rep}_f$ is Def-4. The extension is Möbius covariant. Its diffeomorphism covariance is not claimed, see 4O1 §0. So the abstract statement $T_{\mathcal A}\simeq\mathcal C'$, which the no-go results do not touch, would already give an action on a holomorphic net.

## Comp-9. Thermal states of the Clifford net give conformal nets

**Inputs.** 7O3 for any input $(\mathcal M,z,r)$ of 7O1, so by Lemma 0 one for each unitary fusion category. 7O2 (Lemma 2). 5O2.

**Output.** $(\mathfrak A(\mathbb R),\tau)$, with $\tau$ the translations, is a shift system in the sense of 5O1. For $\beta>0$ every KMS$_\beta$ state of $\tau$ whose GNS algebra is a factor other than $\mathbb C$ on a separable space gives a strongly additive Möbius covariant net on the circle whose half-line algebra is $\pi(\mathfrak A(\mathbb R))''$.

**⟨1⟩1.** Isotony, locality, unit and covariance hold for bounded intervals. **Proof.** 7O3 (1), (2), (4).

**⟨1⟩2.** The union over bounded intervals is norm dense. **Proof.** $\mathfrak A(\mathbb R)$ is the closed span of the words $W(t;f_1,\dots,f_m)$ with $f_i\in L^2(\mathbb R)$. By Lemma 2 of 7O2 they depend continuously in norm on the $f_i$, and functions of bounded support are dense in $L^2$.

**⟨1⟩3.** The value of $\beta$ does not matter. **Proof.** The dilation automorphism $\delta_s$ of 7O3 (4) satisfies $\delta_s\tau_a\delta_s^{-1}=\tau_{e^sa}$ and maps local algebras to local algebras. Composition with it changes $\beta$ by the factor $e^{\pm s}$.

**⟨1⟩4. QED.** By ⟨1⟩1 and ⟨1⟩2 this is a shift system. For $\beta=1$ the state is an admissible thermal functional, and 5O2 (a) applies.

**Checked.** 5O1 assumes no continuity, so nothing about it is needed. Parts (1), (2) of 7O3 are accepted by Fable, part (4) is read and not verified. **What it adds.** This is one direction of what the unwritten `thermal.md` of 07 was to say. **Open, not pursued.** Whether such a state exists for one non-symmetric input, whether the charged spaces survive as sectors of the net, and whether a charged vacuum (7O4) gives such a state. The trace of 7O3 is not one, since a trace that is KMS$_\beta$ has trivial flow in its GNS representation.

## Comp-10. A charged vacuum of a simple generator is not quasi-free

**Inputs.** An input $(\mathcal M,z,r)$ of 7O1 with $z$ *simple*. A charged vacuum $\varphi$ (7O4). 7O2, 7O5 (1), 5F3 (G1). Textbook, the kernel theorem for Schwartz space. Put $W_n(f_1,\dots,f_n)\,t=\varphi\bigl(t^\sharp\psi(f_1)\cdots\psi(f_n)\bigr)$ for $t\in\operatorname{Hom}(1,z^{\otimes n})$, $W_0=1$.

**Output.** If $W_4$ off coincident points has the free form (F) of 5F3, for the reversed braiding, then $c_{z,z}^2=1$ and $z$ generates a symmetric fusion subcategory. So if $z$ does not, every charged vacuum has a four-point function that is not the braided sum over pairings, although by 7O5 its two-point function is that of the free fermion.

**⟨1⟩1.** $W$ is a correlator system for $(\mathcal M^{\rm rev},z,r)$ with (T2), (B2) and (B4).

> **⟨2⟩1.** $W_n$ extends to a continuous linear map on $\mathcal S(\mathbb R^n)$. **Proof.** It is multilinear and bounded by the product of $L^2$ norms, by Lemma 2 of 7O2. Use the kernel theorem.
>
> **⟨2⟩2.** (T2) holds. **Proof.** $\varphi$ is translation invariant and $\tau_a$ acts on words through the $f_i$, 7O3 (4).
>
> **⟨2⟩3.** (B2) and (B4) hold for $c^{-1}$. **Proof.** If $f_1$ is supported to the right of $f_2$, (E) of 7O2 and $t^\sharp(c\otimes1)^\sharp=((c\otimes1)t)^\sharp$ give $W_n(f_1,f_2,\dots)=W_n(f_2,f_1,\dots)\,c_1$. So for $x_1<x_2$ one has $W_n(x)=W_n(s_1x)\,c_1^{-1}$, which is (B) of 5F1 with the reversed braiding.
>
> **⟨2⟩4. QED.** $r$ solves the same conjugate equations in 5F1 and 7O1.

**⟨1⟩2.** $W_2(f,g)\,r=2d\,\langle\bar f,P_+g\rangle$, and its kernel does not vanish off the diagonal. **Proof.** $r^\sharp\psi(f)=\psi(\bar f)^\dagger$ by (A) of 7O2. Use 7O5 (1). The kernel of $P_+$ is a multiple of $(x-y\pm i0)^{-1}$.

**⟨1⟩3.** The support projection $p$ of 5F3 is $1_z$ and the space $\mathcal A$ there is closed under $\dagger$. **Proof.** $z$ is simple, so $\operatorname{Hom}(1,z\otimes z)=\mathbb Cr$ and $\mathcal A\subset\operatorname{End}(z)=\mathbb C$ is a linear subspace, not zero by ⟨1⟩2. So $\mathcal A=\mathbb C1_z$.

**⟨1⟩4. QED.** 5F3 (G1) for $\mathcal M^{\rm rev}$ gives $c^{-2}_{z,z}=1$ and the symmetry of the generated subcategory. Both are the same for $c$ and $c^{-1}$.

**Checked.** The orientation, as in ⟨1⟩1 ⟨2⟩3. **Not covered.** The input of Lemma 0 in 7O1 has $z=\bigoplus_y(y\boxtimes\bar y)\boxtimes f$, which is not simple for $\mathcal C\not\simeq\mathrm{Vec}$. There 7O5 (1) fixes $W_2$ on one vector of $\operatorname{Hom}(1,z\otimes z)$ only. Whether the support is all of $z$ is an open question here, and with it the statement for the inputs relevant to UR0.

## Comp-11. Flag F2 falls with Lemma V

**Inputs.** 4O10 (Lemma V and its corollary). The places that use F2, namely Lemma W ⟨1⟩3 (4F5), S1 (b) ⇒ (c) ⟨2⟩3 (4F10), S2 where it says "Witt class" (4F11), S4 (iii) ⟨2⟩2 (4F13), and R5 ⟨1⟩2 ⟨2⟩1 (4O1).

**Output.** These steps hold without a realisation by endomorphisms of a factor, and S4 (iii) ⟨2⟩2, marked "not written out in full", is complete.

**⟨1⟩1.** $\mathcal M_A$ and $\mathcal M_A^0$ are unitary for a connected étale $A$ in a unitary modular $\mathcal M$. A Witt-trivial unitary modular category is the centre of a *unitary* fusion category. **Proof.** Corollary of 4O10.

**⟨1⟩2.** Lemma W ⟨1⟩3, S1 ⟨1⟩2 ⟨2⟩3, S2 and R5 ⟨1⟩2 ⟨2⟩1 hold. **Proof.** Each asks for one of the two statements of ⟨1⟩1.

**⟨1⟩3.** S4 (iii) ⟨2⟩2 holds. **Proof.** $Z(\mathcal C)_A^0$ is unitary modular with a Lagrangian algebra, so $\mathcal C_0$ can be taken unitary by ⟨1⟩1. The extension is Morita equivalent to the unitary $\mathcal C$, so it is unitarisable by the last sentence of the corollary.

**⟨1⟩4. QED.** ⟨1⟩2 and ⟨1⟩3.

**Checked.** Both provers mean by a unitary fusion category a C\*-tensor category that is fusion. Flag F1 is untouched.

## Small closures that need no proof

- **5F6 for centres.** Its remark that centres carry charged condensates is conditional on a recollection. 1O5 claims the same for $L=I(1)$, and 4F1 (U3) with a rescaling of product and unit gives the algebra that 5F6 asks for. Since $\operatorname{FPdim}I(1)=\operatorname{FPdim}\mathcal C$, a charged constituent exists as soon as $\mathcal C\not\simeq\mathrm{Vec}$.
- **6O5 and 5O2.** 5O2 has weaker hypotheses and a converse. 6O5 can be dropped from a consolidated account.
- **2F7 and 2O4.** Level L1 holds for every category on every net, and L1 does not imply L2.

## Compositions tried and not made

- **The two free models** (1O3 and 2O2). For $Q=I(1)$ the coefficient spaces agree by adjunction, $\operatorname{Hom}_{\mathcal C}(1,X^n)\cong\operatorname{Hom}_{Z(\mathcal C)}(I(1),X^n)$. That the inner products and the two inclusions correspond is not in the drafts, and the lowest weights differ. *Open.* If they do, the question F1 of the [review of 1O3](../01-holomorphic-host/fable/review-free-host.md) is answered by clause 4 of 2O2.
- **Growth and the thermal form.** The limit in 3O1 is taken through KMS states on a lattice net, and 5O2 starts from KMS states. A growth criterion for a general thermal net would need local normality (Conj-31). *Open.*
- **Non-additivity and solitons.** 1O1 concerns the expectation onto a finite-index subnet. The solitons of 2O4 have none attached. I found no statement that uses both.
- **Naturality and the thermal functional.** Theorem N (2O3) should exclude a choice of regular functional on $\mathfrak U(Z)$ that is invariant under all braided autoequivalences. That needs an action of these on $\mathfrak U(Z)$, which no draft constructs. *Open.*
- **A finite list of hosts for a cofinal family.** 3O5 excludes a finite list of lattice hosts for all categories. Morita equivalence changes the host, so the argument does not reach cofinal families. *Open.*
