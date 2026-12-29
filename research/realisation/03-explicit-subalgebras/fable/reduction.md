# Does a vertex algebra built from lattices and cosets already give the net?

*Fable prover, pair 3. 29 December 2026. Unreviewed. Nothing here has a status.*

**Question.** Arhancet passes from his vertex algebra to a completely rational net with the right representation category by hand, for one algebra. Is there a class of vertex algebras, defined by algebra alone, for which this passage is automatic for every category?

**Answer.** Yes. For the class $\mathscr G$ generated from lattice vertex algebras by tensor products, unitary extensions and regular cosets, Gui's theorems give complete rationality of the net and a braided C*-tensor isomorphism of the two representation categories. So both UR0 and UR0′ for a category $\mathcal C$ follow from one algebraic statement: some $W\in\mathscr G$ has $\operatorname{Rep}W\simeq Z(\mathcal C)$. This is a reduction. It does not produce $W$.

## 1. Sources, read in the original

- **[Gui26]** B. Gui, *Unbounded field operators in categorical extensions of conformal nets*, [arXiv:2001.03095v5](https://arxiv.org/pdf/2001.03095v5). Theorem II, p. 5. Theorems 3.34 and 3.35, p. 51. Theorem 3.46, p. 57.
- **[Gui25]** B. Gui, *Comparison of extensions of unitary vertex operator algebras and conformal nets*, [arXiv:2505.03235v3](https://arxiv.org/pdf/2505.03235v3). Definition 4.1, p. 37. Definition 4.15 and Remark 4.16, p. 41. Theorem 4.20, p. 42. Formulas (0.2)–(0.5), pp. 7–9. Theorems 6.11, 6.13, 6.14 and Corollaries 6.5, 6.12, pp. 60–69. Definition 6.17 and Theorem 6.18, p. 70. Example 6.19, p. 71.

I read the statements and the proofs of Theorems 3.34, 3.35 of [Gui26] and of Theorems 4.20, 6.18 of [Gui25]. Of Theorem 6.11 I read the statement only.

**What the conditions say.** $V$ is *completely unitary* if it is of CFT type, $C_2$-cofinite, rational and unitary, every module is unitarizable, and the canonical forms on the spaces of intertwining operators are positive definite ([Gui25, Def. 4.1]). *Condition I* is complete unitarity together with energy bounds and the strong intertwining property for every irreducible unitary intertwining operator ([Gui25, Def. 4.15]). *Condition I+* adds that $\mathcal A_V$ is completely rational and that the functor $F^V_{\mathrm{CWX}}:\operatorname{Rep}^u(V)\to\operatorname{Rep}^f(\mathcal A_V)$ is essentially surjective ([Gui25, Def. 6.17]). Condition I implies Condition II, which is Condition B of [Gui26] ([Gui25, Rem. 4.16, 4.18]).

## 2. The class

**Definition.** $\mathscr G$ is the smallest class of unitary vertex operator algebras with the following properties.

- (G1) $V_\Gamma\in\mathscr G$ for every even positive definite lattice $\Gamma$.
- (G2) If $V,V'\in\mathscr G$ then $V\otimes V'\in\mathscr G$.
- (G3) If $V\in\mathscr G$ and $U$ is a unitary vertex operator algebra extension of $V$, then $U\in\mathscr G$.
- (G4) If $U\in\mathscr G$ and $V\subset U$ is a unitary subalgebra such that $V$ and its coset $V^c$ are $C_2$-cofinite and rational, then $V^c\in\mathscr G$.

Membership is a statement of algebra. No operator-algebraic property enters the definition.

## 3. Theorem G

**Inputs.** $W\in\mathscr G$. A unitary fusion category $\mathcal C$ with Drinfeld centre $Z(\mathcal C)$ and its Lagrangian algebra $I(\mathbf 1)$.

**Output.**

1. $W$ satisfies Condition I+. In particular $W$ is completely unitary, $\mathcal A_W$ is completely rational, and $F^W_{\mathrm{CWX}}$ with the Wassermann tensorator is an isomorphism of braided C*-tensor categories $(\operatorname{Rep}^u(W),\boxtimes,\text{ß})\to(\operatorname{Rep}^f(\mathcal A_W),\otimes,\mathbb B)$.
2. If $\operatorname{Rep}W\simeq Z(\mathcal C)$ as braided tensor categories, then UR0 holds for $\mathcal C$ with $\mathcal A=\mathcal A_W$.
3. Under the hypothesis of 2, UR0′ holds for $\mathcal C$: the extension $U_P$ of $W$ by the algebra $P$ corresponding to $I(\mathbf 1)$ lies in $\mathscr G$, its net $\mathcal B=\mathcal A_{U_P}$ is holomorphic and contains $\mathcal A_W$ with finite index, and the category of modules of its Q-system in $\operatorname{Rep}\mathcal A_W$ is equivalent to $\mathcal C$.

**Proof.**

⟨1⟩1. Every $W\in\mathscr G$ satisfies Condition I+.
  ⟨2⟩1. $V_\Gamma$ satisfies Condition I+ for every even positive definite lattice $\Gamma$.
    **Proof.** [Gui25, Example 6.19(b)], which refers to [Gui26, §3.7], where it is Theorem 3.46.
  ⟨2⟩2. Condition I+ is preserved by (G2).
    **Proof.** [Gui25, Thm 6.18(1)].
  ⟨2⟩3. Condition I+ is preserved by (G3).
    **Proof.** [Gui25, Thm 6.18(2)], first sentence.
  ⟨2⟩4. Condition I+ is preserved by (G4).
    **Proof.** [Gui25, Thm 6.18(3)]. Its hypotheses are that $U$ is unitary with Condition I+ and that $V$, $V^c$ are $C_2$-cofinite and rational, which is (G4).
  ⟨2⟩5. QED.
    **Proof.** The class of unitary vertex operator algebras with Condition I+ has properties (G1)–(G4) by ⟨2⟩1–⟨2⟩4, and $\mathscr G$ is the smallest such class.

⟨1⟩2. Output 1.
  ⟨2⟩1. $W$ is completely unitary and $\mathcal A_W$ is completely rational.
    **Proof.** ⟨1⟩1 and [Gui25, Def. 6.17, Def. 4.15(a)].
  ⟨2⟩2. $F^W_{\mathrm{CWX}}$ with the Wassermann tensorator is an isomorphism of braided C*-tensor categories from $\operatorname{Rep}^u(W)$ onto the full replete subcategory $\operatorname{Rep}^W(\mathcal A_W)=F^W_{\mathrm{CWX}}(\operatorname{Rep}^u(W))$ of $\operatorname{Rep}^f(\mathcal A_W)$.
    **Proof.** $W$ satisfies Condition II by ⟨1⟩1 and [Gui25, Rem. 4.16]. Then [Gui26, Thm II(2)] and [Gui25, (0.2), (0.3) and Thm 6.14].
  ⟨2⟩3. $\operatorname{Rep}^W(\mathcal A_W)=\operatorname{Rep}^f(\mathcal A_W)$.
    **Proof.** Surjectivity of the CWX functor is part of Condition I+ ([Gui25, Def. 6.17]), and the subcategory is replete by ⟨2⟩2.
  ⟨2⟩4. QED.
    **Proof.** ⟨2⟩1–⟨2⟩3.

⟨1⟩3. Output 2.
  ASSUME: a braided tensor equivalence $\operatorname{Rep}W\simeq Z(\mathcal C)$.
  ⟨2⟩1. The forgetful functor $\operatorname{Rep}^u(W)\to\operatorname{Rep}W$ is a braided tensor equivalence.
    **Proof.** Every $W$-module is unitarizable by ⟨1⟩2⟨2⟩1, and the braided tensor structure of $\operatorname{Rep}^u(W)$ is the one of Huang and Lepowsky by [Gui25, Thm 4.2 and (0.3)]. This step is used in this form in III, proof of Thm 5.1(1), p. 24, with [CGGH23, Rem. 4.3], which I have not opened.
  ⟨2⟩2. $\operatorname{Rep}^f(\mathcal A_W)\simeq Z(\mathcal C)$ as braided tensor categories.
    **Proof.** ⟨1⟩2, ⟨2⟩1 and the assumption.
  ⟨2⟩3. The equivalence of ⟨2⟩2 can be chosen unitary.
    **Proof.** Both sides are unitary braided fusion categories. A braided equivalence between such categories is monoidally naturally isomorphic to a unitary one, [Reu23, Thm 5], **quoted** from II p. 15, not opened.
  ⟨2⟩4. QED.
    **Proof.** $\mathcal A_W$ is completely rational by ⟨1⟩2 and $\operatorname{Rep}\mathcal A_W\simeq Z(\mathcal C)$ unitarily by ⟨2⟩3. This is UR0.

⟨1⟩4. Output 3.
  ASSUME: as in ⟨1⟩3.
  ⟨2⟩1. $I(\mathbf 1)$ corresponds to a haploid commutative C*-Frobenius algebra $P$ in $\operatorname{Rep}^u(W)$.
    **Proof.** $I(\mathbf 1)$ is a connected étale algebra. A connected étale algebra is rigid and a rigid haploid algebra in a C*-tensor category is equivalent to a Q-system ([DMNO13, Rem. 3.4], [CGGH23, Thm 3.2], **quoted** from II p. 15). Transport by ⟨1⟩3⟨2⟩1.
  ⟨2⟩2. $P$ defines a unitary extension $U_P$ of $W$, and $U_P\in\mathscr G$.
    **Proof.** [Gui25, (0.5), p. 9] for the extension, and (G3).
  ⟨2⟩3. $\mathcal A_{U_P}=\mathcal B_\Theta$ with $\Theta$ the pushforward of $P$, and $[\mathcal A_{U_P}:\mathcal A_W]<\infty$.
    **Proof.** [Gui25, Thm 6.11], and the proof of [Gui25, Thm 6.13].
  ⟨2⟩4. $\mathcal A_{U_P}$ is holomorphic.
    **Proof.** $U_P$ satisfies Condition I+ by ⟨2⟩2 and ⟨1⟩1, so $\operatorname{Rep}^f(\mathcal A_{U_P})\simeq\operatorname{Rep}^u(U_P)\simeq\operatorname{Rep}^0(P)$ by ⟨1⟩2 and [Gui25, (0.5)]. The category of local modules of a Lagrangian algebra is trivial, which is the definition of Lagrangian in [DMNO13] as recalled in II §2.3.
  ⟨2⟩5. The category of $\Theta$-modules in $\operatorname{Rep}\mathcal A_W$ is equivalent to $\mathcal C$.
    **Proof.** By ⟨1⟩2 the isomorphism of braided C*-tensor categories carries $P$ to $\Theta$ and so the category of $P$-modules to that of $\Theta$-modules. The former is $Z(\mathcal C)_{I(\mathbf 1)}\simeq\mathcal C$ by [DMNO13, Prop. 4.4 and Thm 4.10], **quoted** from II §2.3.
  ⟨2⟩6. QED.
    **Proof.** ⟨2⟩3–⟨2⟩5 are the three clauses of UR0′.

⟨1⟩5. QED.
  **Proof.** ⟨1⟩2, ⟨1⟩3, ⟨1⟩4.

**Status of the steps.** ⟨1⟩1 and ⟨1⟩2 rest on statements I read in Gui's two papers. ⟨1⟩3⟨2⟩1, ⟨1⟩3⟨2⟩3, ⟨1⟩4⟨2⟩1 and ⟨1⟩4⟨2⟩5 rest on results quoted in Arhancet II and III that I did not open. A referee should open [Reu23], [CGGH23] and [DMNO13] before signing.

## 4. The statement that would prove the conjecture on this line

**Conjecture L (open).** For every unitary fusion category $\mathcal C$ there is $W\in\mathscr G$ with $\operatorname{Rep}W\simeq Z(\mathcal C)$ as braided tensor categories.

By Theorem G, Conjecture L implies UR0 and UR0′ for every unitary fusion category. Its content is algebraic: a lattice, a chain of regular subalgebras, cosets and extensions, and an identification of a module category. Its analytic input is the lattice vertex algebra, and the reason the net exists is Gui's Condition I+.

**What is not claimed.** The converse is not claimed. A net with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ gives a unitary vertex algebra by Henriques and Tener (cited in III, not opened), but nothing here puts it in $\mathscr G$.

## 5. Where Arhancet's algebra sits

A source, not a result of this note. III Thm 5.1, p. 23, assumes a holomorphic unitary $W\supset S\otimes S$ with $S\otimes\mathbf 1$ and $\mathbf 1\otimes S$ mutual commutants and $W\simeq V_\Gamma$. Then $S\otimes\mathbf 1=(\mathbf 1\otimes S)^c$ with both regular, so $S\in\mathscr G$ by (G1) and (G4). The proof of III Thm 5.1 is an instance of ⟨1⟩1. What is special there is the construction of the lattice glue: the partner is $S$ itself and $\Gamma=E_8\oplus E_8$ is found from the classification at central charge sixteen.

## 6. Three structural remarks on $\mathscr G$

**R1. A conformal subalgebra of a lattice algebra is not in $\mathscr G$ for free.** Let $U\subsetneq V_L$ contain the conformal vector. Then $U^c=\mathbb C\mathbf 1$ and $U^{cc}=V_L$ (II Lemma 4.4, proof). So (G4) applied inside $V_L$ never returns $U$. The same holds inside $V_L\otimes V_{L'}$: if $U\otimes\mathbf 1=Y^c$ for a unitary subalgebra $Y$, then the conformal vector of $Y$ is $\mathbf 1\otimes\omega_{L'}$ by [CKLW18, Prop. 5.31] (quoted in II p. 23), so $Y\subset(U\otimes\mathbf 1)^c=\mathbf 1\otimes V_{L'}$ and $Y^c\supset V_L\otimes\mathbf 1\neq U\otimes\mathbf 1$. Hence membership of an explicit conformal subalgebra needs a glue that is not a product. This is obstruction O2 of [mechanism.md](mechanism.md) in sharp form.

**R2. What $\mathscr G$ is closed under, on the level of categories.** Let $\mathfrak M$ be the class of braided categories $\operatorname{Rep}W$, $W\in\mathscr G$. By (G2), (G3) and [Gui25, (0.5)], $\mathfrak M$ is closed under Deligne products and under passage to local modules of a connected étale algebra. By (G1) it contains $\mathcal C(\Gamma'/\Gamma)$ for every even positive definite $\Gamma$. Closure under reversal of the braiding is **not** clear: it holds for $\operatorname{Rep}V$ when $V\in\mathscr G$ sits in a holomorphic member as a regular subalgebra with regular coset and $V^{cc}=V$. Unverified beyond this sketch.

**R3. The pair of a category and its reverse.** If $W_1,W_2\in\mathscr G$ realise $Z(\mathcal C)$ and $Z(\mathcal C)^{\mathrm{rev}}\simeq Z(\mathcal C^{\mathrm{mp}})$, the diagonal Lagrangian algebra gives a holomorphic member of $\mathscr G$ containing $W_1\otimes W_2$. In the other direction a holomorphic $V_\Gamma$ with a regular subalgebra $V$ and regular coset gives both $V^c$ and $V^{cc}$ in $\mathscr G$. So Conjecture L is equivalent to its form "every $Z(\mathcal C)$ is the module category of a regular coset $V^c$, $V$ regular, inside a holomorphic member of $\mathscr G$". One direction is the diagonal construction applied to $\mathcal C$ and $\mathcal C^{\mathrm{mp}}$, the other is (G4). Sketch, not a Lamport proof.

## 7. Open

- Conjecture L. The source of $W$ for an arbitrary category.
- Whether the host in R3 can always be taken to be a lattice algebra. In the source it is, by a classification special to central charge sixteen.
- The steps of Theorem G marked as quoted.
