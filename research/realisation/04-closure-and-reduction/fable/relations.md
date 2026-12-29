# How the forms of the realisation conjecture relate

**Question.** Which of the [expected relations](../../conjecture.md#2-expected-relations) between UR0, UR0′, UR1 and UR2 hold, with which hypotheses, and from which sources?

*29 December 2026. Fable 5.2, pair 4. Proposed, not reviewed.* Every external step cites an entry of [sources.md](sources.md), where the statement read and its page are recorded.

**Answer in one paragraph.** UR1 implies UR0 (R1). UR0 and UR0′ are equivalent *category by category* (R2), so the Lagrangian algebra of the centre and the holomorphic host carry the same information. UR1 is equivalent to UR0 together with one realised member in each unitary Witt class, and the proof uses UR0 for a single auxiliary category (R4). UR0 implies the net-level clauses of UR2 once a second holomorphic net is tensored on (R3), with one clause, the central charges, needing diffeomorphism covariance. Two flags are attached, F1 on a braided identification that the sources state without a written proof and F2 on a realisation theorem read only as a citation. Neither enters R1 or R2.

## 0. Conventions

- **Net.** A local Möbius covariant net on $S^1$ with positive energy and unique vacuum on a separable Hilbert space, as in B15 §3. "Conformal subnet" and "extension" are covariant under the same representation of the Möbius group, as in L03 p. 13 and BKL §6.1. Diffeomorphism covariance is **not** assumed. Where it matters it is named.
- **Completely rational, holomorphic.** As in KLM Definition 8 and B15 Definition 3.2.
- **$\operatorname{Rep}\mathcal A$.** The category $\operatorname{Rep}^I(\mathcal A)\subset\operatorname{End}(\mathcal A(I))$ of B15 §3 with its DHR braiding.
- **Modules.** For a commutative algebra $A$ in a braided fusion category $\mathcal M$, $\mathcal M_A$ is the category of right $A$-modules with the tensor product $\otimes_A$ of DMNO §3.3, and $\mathcal M_A^0$ its braided subcategory of local (dyslectic) modules, DMNO Definition 3.12. This is the convention in which $Z(\mathcal C)_{I(1)}\simeq\mathcal C$, DMNO Proposition 4.4, and it is the convention fixed in [PR8 D5](../../../reconstruction/inclusion.md).
- **$\mathfrak R$.** The class of unitary modular tensor categories $\mathcal M$ with a braided equivalence $\operatorname{Rep}\mathcal A\simeq\mathcal M$ for some completely rational net $\mathcal A$.
- **$\mathrm{UR0}(\mathcal C)$, $\mathrm{UR0}'(\mathcal C)$.** The statements of [conjecture.md §1](../../conjecture.md#1-statements) for one fixed unitary fusion category $\mathcal C$. In $\mathrm{UR0}'(\mathcal C)$ "the fusion category of modules of the Q-system" is $(\operatorname{Rep}\mathcal A)_\Theta$ in the convention above.

## 1. Lemma U. Unitarity takes care of itself

**Inputs.** Unitary braided fusion categories $\mathcal M,\mathcal N$. Unitary fusion categories $\mathcal C,\mathcal D$. A connected étale algebra $A\in\mathcal M$ in the sense of DMNO Definition 3.1.

**Output.**
- (U1) Every braided tensor equivalence $\mathcal M\to\mathcal N$ is isomorphic to a unitary one.
- (U2) Every tensor equivalence $\mathcal C\to\mathcal D$ is isomorphic to a unitary one.
- (U3) $A$ is isomorphic, as an algebra, to a commutative haploid normalised Q-system $\Theta$ in $\mathcal M$, unique up to unitary isomorphism.
- (U4) A haploid commutative Q-system in $\mathcal M$ is a connected étale algebra.
- (U5) $Z(\mathcal C)$ with unitary half-braidings is a unitary modular tensor category, and it is monoidally equivalent to the algebraic centre.

**⟨1⟩1.** (U1) and (U2) hold.

**Proof.** R19 Theorem 5 and Theorem 1.

**⟨1⟩2.** The pairing $A\otimes A\xrightarrow{m}A\twoheadrightarrow1$ is non-degenerate.

**Proof.** DMNO Remark 3.4, which uses only that $A$ is connected étale in a braided fusion category.

**⟨1⟩3.** $A$ is a rigid haploid algebra in the sense of CGGH Definition 2.14.

**Proof.** Haploid is connected. In a rigid category a non-degenerate pairing $e_A=\varepsilon m$ has a copairing satisfying the two zigzag identities, which is the coevaluation required by Definition 2.14. Use ⟨1⟩2.

**⟨1⟩4.** (U3) holds.

**Proof.** CGGH Theorem 3.2 applied to ⟨1⟩3 gives an equivalent normalised Q-system. Commutativity passes to it by CGGH Remark 2.24. Uniqueness is CGGH Theorem 3.9.

**⟨1⟩5.** (U4) holds.

**Proof.** A Q-system $(\theta,w,x)$ is a special C\*-Frobenius algebra. The Frobenius relation makes $m^*$ a morphism of bimodules, and specialness gives $mm^*=\lambda1$ with $\lambda>0$. So $\lambda^{-1}m^*$ splits $m$ as a bimodule map, which is separability, DMNO Definition 2.5. Haploid is connected. Commutative is assumed.

**⟨1⟩6.** (U5) holds.

**Proof.** M03 Definition 6.1 and Theorem 6.4 give a $*$-category $Z_1^*(\mathcal C)$ with unitary half-braidings, monoidally equivalent to $Z_1(\mathcal C)$, and M03 Theorem 1.2 gives modularity. The braiding of $Z_1^*(\mathcal C)$ is a half-braiding, hence unitary.

**⟨1⟩7. QED.** Steps ⟨1⟩1 and ⟨1⟩4–⟨1⟩6 are the five assertions.

**Consequence.** In every statement below "braided equivalent" may be read as "unitarily braided equivalent", and an étale algebra may be replaced by a Q-system. Unitarity is never an extra hypothesis on an equivalence. It remains a hypothesis on the categories.

## 2. Lemma P. Products

**Inputs.** Completely rational nets $\mathcal A_1,\mathcal A_2$.

**Output.** $\mathcal A_1\otimes\mathcal A_2$ is completely rational and $\operatorname{Rep}(\mathcal A_1\otimes\mathcal A_2)\simeq\operatorname{Rep}\mathcal A_1\boxtimes\operatorname{Rep}\mathcal A_2$ as braided tensor categories. Hence $\mathfrak R$ is closed under $\boxtimes$.

**⟨1⟩1.** $\mathcal A_1\otimes\mathcal A_2$ is completely rational.

**Proof.** L03 Lemma 25.

**⟨1⟩2.** The functor $\rho_1\boxtimes\rho_2\mapsto\rho_1\otimes\rho_2$ from $\operatorname{Rep}^I\mathcal A_1\boxtimes\operatorname{Rep}^I\mathcal A_2$ to $\operatorname{Rep}^I(\mathcal A_1\otimes\mathcal A_2)$ is a braided tensor functor.

**Proof.** Composition and intertwiners of product endomorphisms of $\mathcal A_1(I)\otimes\mathcal A_2(I)$ are computed factor by factor. If $\rho_i$ is localised to the left of $\sigma_i$ for $i=1,2$ then $\rho_1\otimes\rho_2$ is localised to the left of $\sigma_1\otimes\sigma_2$ and commutes with it, so the braiding normalised as in B15 §3 is the product of the braidings.

**⟨1⟩3.** The functor is fully faithful.

**Proof.** For irreducible $\rho_i,\sigma_i$ the product $\rho_1\otimes\rho_2$ is irreducible, since the relative commutant of a tensor product of subfactors is the tensor product of the relative commutants. So the intertwiner space between products of irreducibles is $\mathbb C$ when both factors agree and zero otherwise. Extend by direct sums.

**⟨1⟩4.** The functor is essentially surjective.

**Proof.** KLM Lemma 27, whose type I hypothesis holds by KLM Corollary 14 and whose Haag duality holds for completely rational conformal nets.

**⟨1⟩5. QED.** ⟨1⟩1–⟨1⟩4. The same statement is asserted for $\mathcal A\otimes\mathcal A$ in BKL §6.3, p. 34.

## 3. Lemma E. Finite-index inclusions

**Inputs.** A completely rational net $\mathcal A$ and a connected étale algebra $A\in\operatorname{Rep}\mathcal A$.

**Output.**
- (E1) There is a net $\mathcal B\supset\mathcal A$, a local irreducible Möbius covariant extension of finite index $[\mathcal B:\mathcal A]=d_\Theta$, whose Q-system $\Theta$ is isomorphic to $A$ as an algebra. It is completely rational.
- (E2) $\dim\operatorname{Rep}\mathcal B=\dim\operatorname{Rep}\mathcal A/d_\Theta^2$, and $d_\Theta=\operatorname{FPdim}A$.
- (E3) Conversely every finite-index inclusion of nets $\mathcal A\subset\mathcal B$ with one of them completely rational arises in this way from the Q-system $\Theta$ of $\mathcal A(I)\subset\mathcal B(I)$, which is a connected étale algebra in $\operatorname{Rep}\mathcal A$.
- (E4) **With flag F1.** $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_A$ as braided tensor categories. Hence $\mathfrak R$ is closed under $\mathcal M\mapsto\mathcal M_A^0$.

**⟨1⟩1.** $A\cong\Theta$ for a commutative haploid Q-system $\Theta$ in $\operatorname{Rep}^I\mathcal A$.

**Proof.** Lemma U (U3).

**⟨1⟩2.** (E1) holds.

**Proof.** BKL §6.1, p. 33, resting on LR95 Theorem 4.9, gives the local finite irreducible extension with Q-system $\Theta$ and index $d(\theta)$. BKL Proposition 6.4 gives complete rationality, as does L03 Theorem 24.

**⟨1⟩3.** (E2) holds.

**Proof.** KLM Proposition 24 and Theorem 33 give $\dim\operatorname{Rep}\mathcal A=\mu_{\mathcal A}=d_\Theta^2\mu_{\mathcal B}=d_\Theta^2\dim\operatorname{Rep}\mathcal B$. The statistical dimension is a character of the fusion ring of $\operatorname{Rep}\mathcal A$ that is positive on simple objects, so it is the Frobenius–Perron dimension, by the uniqueness of the positive eigenvector recalled in DMNO §2.1, p. 3, and used in [PR70.1 ⟨1⟩1](../../../reconstruction/closure-limits.md).

**⟨1⟩4.** (E3) holds.

**Proof.** BKL Proposition 6.4 gives complete rationality of both and irreducibility. BKL §6.1 gives that the Q-system of $\mathcal A(I)\subset\mathcal B(I)$ is a commutative irreducible Q-system in $\operatorname{Rep}^I\mathcal A$. Lemma U (U4) makes it connected étale.

**⟨1⟩5.** (E4) holds, subject to F1.

**Proof.** BKL Proposition 6.4 states $\mathrm{DHR}^I(\mathcal B)={}_M\mathcal C^0_M$ as unitary modular tensor categories and that this is equivalent to $\mathrm{Mod}^0(\Theta)$. B15, proof of Proposition 2.2, uses the braided equivalence $(\mathcal C^0_\Theta)\simeq{}_M\mathcal C^0_M$. An isomorphism of algebras $A\cong\Theta$ induces a braided equivalence of the categories of local modules.

**⟨1⟩6. QED.** ⟨1⟩2–⟨1⟩5.

**Flag F1.** BKL Remark 5.6 proves that $\mathrm{Bim}^0(\Theta,\Theta)\to\mathrm{Mod}^0(\Theta)$ is an equivalence *of categories*. That it is braided monoidal for the DMNO structure on the right is asserted in BKL Proposition 6.4 and B15 Proposition 2.2 and credited to the literature (Böckenhauer–Evans–Kawahigashi, Müger), with no line-by-line proof in the sources read here. (E4) is used in R4 and in the list of moves. It is **not** used in R1 or R2.

## 4. R1. UR1 implies UR0

**Inputs.** A unitary fusion category $\mathcal C$. The statement UR1.

**Output.** $\mathrm{UR0}(\mathcal C)$.

**⟨1⟩1.** $Z(\mathcal C)$ is a unitary modular tensor category.

**Proof.** Lemma U (U5).

**⟨1⟩2. QED.** Apply UR1 to $\mathcal M=Z(\mathcal C)$.

The converse is not known. See R4 and [reduction.md](reduction.md).

## 5. R2. UR0 and UR0′ are equivalent for each category

**Inputs.** A unitary fusion category $\mathcal C$.

**Output.** $\mathrm{UR0}(\mathcal C)\iff\mathrm{UR0}'(\mathcal C)$. Moreover the net $\mathcal A$ is the same on both sides, and in $\mathrm{UR0}'(\mathcal C)$ one has $[\mathcal B:\mathcal A]=\dim\mathcal C$ and $\mu_{\mathcal A}=(\dim\mathcal C)^2$. More precisely, for a completely rational net $\mathcal A$ the following sets correspond: braided equivalences $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ up to isomorphism, and holomorphic local extensions $\mathcal B\supset\mathcal A$ together with a tensor equivalence $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$.

**⟨1⟩1.** $\mathrm{UR0}(\mathcal C)\Rightarrow\mathrm{UR0}'(\mathcal C)$.

> **⟨2⟩1.** Let $\Phi:\operatorname{Rep}\mathcal A\to Z(\mathcal C)$ be a braided equivalence with $\mathcal A$ completely rational. Then $L=\Phi^{-1}(I(1))$ is a connected étale algebra in $\operatorname{Rep}\mathcal A$ with $\operatorname{FPdim}(L)=\operatorname{FPdim}\mathcal C$ and $(\operatorname{Rep}\mathcal A)_L\simeq\mathcal C$ as fusion categories.
>
> **Proof.** DMNO Proposition 4.4 gives that $(Z(\mathcal C),I(1))$ is a quantum Manin pair with $Z(\mathcal C)_{I(1)}\simeq\mathcal C$ and $\operatorname{FPdim}I(1)=\operatorname{FPdim}\mathcal C$. A braided equivalence transports algebras, commutativity, separability, connectedness and module categories with $\otimes_A$.
>
> **⟨2⟩2.** There is a completely rational local irreducible extension $\mathcal B\supset\mathcal A$ with Q-system $\Theta\cong L$ and $[\mathcal B:\mathcal A]=\operatorname{FPdim}\mathcal C$.
>
> **Proof.** Lemma E (E1), (E2) applied to $L$.
>
> **⟨2⟩3.** $\mu_{\mathcal B}=1$.
>
> **Proof.** By ⟨2⟩2 and Lemma E (E2), $\dim\operatorname{Rep}\mathcal B=\operatorname{FPdim}Z(\mathcal C)/(\operatorname{FPdim}\mathcal C)^2$. This is $1$ by DMNO equation (8), p. 5, $\operatorname{FPdim}Z(\mathcal C)=(\operatorname{FPdim}\mathcal C)^2$. KLM Theorem 33 gives $\mu_{\mathcal B}=\dim\operatorname{Rep}\mathcal B$.
>
> **⟨2⟩4.** $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$ as unitary fusion categories.
>
> **Proof.** $\Theta\cong L$ as algebras by ⟨2⟩2, so the module categories are tensor equivalent, and ⟨2⟩1 identifies the second with $\mathcal C$. The category $(\operatorname{Rep}\mathcal A)_\Theta$ is unitary because it is tensor equivalent to the $\alpha^+$-induced category in $\operatorname{End}(\mathcal B(I))$, BKL §5.3, p. 28. Lemma U (U2) makes the equivalence unitary.
>
> **⟨2⟩5. QED.** ⟨2⟩2–⟨2⟩4 are the clauses of $\mathrm{UR0}'(\mathcal C)$ with the same $\mathcal A$.

**⟨1⟩2.** $\mathrm{UR0}'(\mathcal C)\Rightarrow\mathrm{UR0}(\mathcal C)$.

> **⟨2⟩1.** Let $\mathcal B$ be holomorphic and $\mathcal A\subset\mathcal B$ a conformal subnet of finite index with $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$. Then $\mathcal A$ is completely rational, $\operatorname{Rep}\mathcal A$ is a non-degenerate unitary braided fusion category and $\Theta$ is a connected étale algebra in it.
>
> **Proof.** L03 Theorem 24, KLM Corollary 37 and Lemma E (E3).
>
> **⟨2⟩2.** $\operatorname{FPdim}(\Theta)^2=\operatorname{FPdim}\operatorname{Rep}\mathcal A$.
>
> **Proof.** Lemma E (E2) with $\dim\operatorname{Rep}\mathcal B=\mu_{\mathcal B}=1$.
>
> **⟨2⟩3.** $\operatorname{Rep}\mathcal A\simeq Z((\operatorname{Rep}\mathcal A)_\Theta)$ as braided tensor categories.
>
> **Proof.** DMNO Corollary 4.1 (i) with ⟨2⟩1 and ⟨2⟩2.
>
> **⟨2⟩4. QED.** Compose ⟨2⟩3 with $Z$ of the given equivalence $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$, and make it unitary by Lemma U (U1).

**⟨1⟩3.** In the situation of $\mathrm{UR0}'(\mathcal C)$ there is a braided equivalence $\Phi:\operatorname{Rep}\mathcal A\to Z(\mathcal C)$ with $\Phi(\Theta)\cong I(1)$ as algebras. The correspondence of the output is bijective up to isomorphism.

**Proof.** By ⟨1⟩2 ⟨2⟩1–⟨2⟩2 the pair $(\operatorname{Rep}\mathcal A,\Theta)$ is a quantum Manin pair, and its image under the 2-functor of DMNO Proposition 4.4 is $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$, which is also the image of $(Z(\mathcal C),I(1))$. A 2-equivalence reflects equivalence of objects, and a 1-morphism of quantum Manin pairs is by definition a pair $(\Phi,\varphi)$ with $\varphi:\Phi(\Theta)\cong I(1)$. It is essentially bijective on 1-morphisms, which is the stated bijection, together with the correspondence between Lagrangian Q-systems and holomorphic extensions from Lemma E (E1)–(E3).

**⟨1⟩4. QED.** ⟨1⟩1 and ⟨1⟩2. The index and $\mu_{\mathcal A}$ are ⟨1⟩1 ⟨2⟩2 and KLM Proposition 24.

**Remarks.**

- The existence statement without tracking $\mathcal C$ is B15 Proposition 3.3. R2 adds that the *same* $\mathcal C$ appears on both sides and that the orientation is the one of PR8 D5. Neither direction uses F1 or F2.
- **Holomorphic extensions of one net are the Morita class.** By DMNO Proposition 4.8 and Remark 4.9 the holomorphic local extensions of a net with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ correspond to the indecomposable $\mathcal C$-module categories $\mathcal M$, and the extension labelled by $\mathcal M$ has module category $\mathcal C^*_{\mathcal M}$. So $\mathrm{UR0}'(\mathcal C)\iff\mathrm{UR0}'(\mathcal D)$ for Morita equivalent $\mathcal C,\mathcal D$, with the same subnet and in general a different host.
- **The other tensor convention.** If modules are multiplied with the opposite braiding, the same proof gives $\operatorname{Rep}(\mathcal A)^{\rm rev}\simeq Z(\mathcal C)$ instead. The statement for all $\mathcal C$ is then UR0 for all reversed centres. I have not sourced $Z(\mathcal C)^{\rm rev}\simeq Z(\mathcal C^{\otimes\rm op})$, which would identify the two. It is elementary and is used nowhere.

## 6. R4. The Witt reduction of UR1

**Definition.** Unitary modular tensor categories $\mathcal M,\mathcal N$ are *unitarily Witt equivalent*, $\mathcal M\sim_u\mathcal N$, if there are unitary fusion categories $\mathcal C_1,\mathcal C_2$ and a braided equivalence $\mathcal M\boxtimes Z(\mathcal C_1)\simeq\mathcal N\boxtimes Z(\mathcal C_2)$.

**Inputs.** Unitary modular tensor categories $\mathcal M,\mathcal N$, unitary fusion categories $\mathcal C_1,\mathcal C_2$ and a braided equivalence $\Psi:\mathcal M\boxtimes Z(\mathcal C_1)\to\mathcal N\boxtimes Z(\mathcal C_2)$. Assume $\mathcal N\in\mathfrak R$ and $\mathrm{UR0}(\mathcal C_2)$.

**Output.** $\mathcal M\in\mathfrak R$. Lemma E (E4) is used, so flag F1 applies. $\mathrm{UR0}(\mathcal C_1)$ is **not** needed.

**⟨1⟩1.** $\mathcal M\boxtimes Z(\mathcal C_1)\in\mathfrak R$.

**Proof.** $\mathcal N\boxtimes Z(\mathcal C_2)\in\mathfrak R$ by Lemma P, and $\mathfrak R$ is closed under braided equivalence. Use $\Psi$.

**⟨1⟩2.** $A=1\boxtimes I(1)$ is a connected étale algebra in $\mathcal M\boxtimes Z(\mathcal C_1)$ with $\operatorname{FPdim}(A)^2=\operatorname{FPdim}Z(\mathcal C_1)$.

**Proof.** DMNO Proposition 4.4 for $I(1)\in Z(\mathcal C_1)$. The embedding $X\mapsto1\boxtimes X$ is a fully faithful braided tensor functor. It preserves commutativity, separability (DMNO Remark 2.6 (ii)) and, being fully faithful, connectedness.

**⟨1⟩3.** $(\mathcal M\boxtimes Z(\mathcal C_1))^0_A\simeq\mathcal M$ as braided tensor categories.

**Proof.** $X\mapsto(X\boxtimes1)\otimes A$ is an injective braided tensor functor $\mathcal M\to(\mathcal M\boxtimes Z(\mathcal C_1))^0_A$, exactly as (32) in the proof of DMNO Proposition 5.8. By DMNO Corollary 3.32 and ⟨1⟩2 both sides have Frobenius–Perron dimension $\operatorname{FPdim}\mathcal M$. A fully faithful tensor functor between fusion categories of equal dimension is an equivalence, as used in the same proof.

**⟨1⟩4. QED.** Lemma E (E4) applied to the net of ⟨1⟩1 and the algebra of ⟨1⟩2 gives a net with representation category ⟨1⟩3.

**Corollary R4′.** UR1 holds if and only if UR0 holds and every unitary modular tensor category is unitarily Witt equivalent to a member of $\mathfrak R$.

**Proof.** If UR1 holds use R1 and $\mathcal M\sim_u\mathcal M$. Conversely apply R4.

### Lemma W. The unitary relation is the Witt relation

**Inputs.** Unitary modular tensor categories $\mathcal M,\mathcal N$.

**Output.** $\mathcal M\sim_u\mathcal N$ if and only if $[\mathcal M]=[\mathcal N]$ in the Witt group of DMNO Definition 5.1. One may take $\mathcal C_1=\mathcal N$. The forward direction is trivial. The backward direction carries flag F2.

**⟨1⟩1.** If $[\mathcal M]=[\mathcal N]$ then $\mathcal D=\mathcal M\boxtimes\mathcal N^{\rm rev}$ is a unitary modular tensor category with a Lagrangian algebra $L$.

**Proof.** DMNO Corollary 5.9 gives $\mathcal D\simeq Z(\mathcal A)$ for a fusion category $\mathcal A$, and DMNO Proposition 4.4 gives the Lagrangian algebra $I(1)$, which is transported. Unitarity and non-degeneracy pass to products and to the reversed braiding.

**⟨1⟩2.** $L\cong\Theta$ for a commutative haploid Q-system $\Theta\in\mathcal D$, and $\mathcal D\simeq Z(\mathcal D_\Theta)$ as braided categories.

**Proof.** Lemma U (U3) and DMNO Corollary 4.1 (i).

**⟨1⟩3.** $\mathcal C_2=\mathcal D_\Theta$ is tensor equivalent to a unitary fusion category.

**Proof, with flag F2.** Realise $\mathcal D$ as a full subcategory of $\operatorname{End}(R)$ for the hyperfinite type III$_1$ factor, B15 §2, p. 4. The Q-system gives a subfactor $R\subset R_1$, and $\mathcal D_\Theta=\mathrm{Mod}(\Theta)\simeq\mathrm{Bim}^+(\Theta,\Theta)$ is the $\alpha^+$-induced category in $\operatorname{End}(R_1)$, BKL §5.3, p. 28, which is a C\*-tensor category.

**⟨1⟩4. QED.** $\mathcal M\boxtimes Z(\mathcal N)\simeq\mathcal M\boxtimes\mathcal N^{\rm rev}\boxtimes\mathcal N\simeq\mathcal N\boxtimes Z(\mathcal C_2)$ by M03 Theorem 7.10 and ⟨1⟩2, with $\mathcal N$ regarded as a unitary fusion category.

**Flag F2.** The realisation of an abstract unitary fusion category in $\operatorname{End}(R)$ is read as a statement in B15, which cites Hayashi–Yamagami. The original is not read here. Without F2, read "Witt class" in R4′ as a class of $\sim_u$, and nothing else changes.

**What R4 does not give.** The classes $[\mathcal M]$ with $\mathcal M\in\mathfrak R$ form a submonoid of the Witt group by Lemma P. Whether it is a subgroup is the reversal question, see [moves.md](moves.md).

## 7. R3. From UR0 to the two-dimensional form

**Inputs.** A unitary fusion category $\mathcal C$ with $\mathrm{UR0}(\mathcal C)$. By R2 fix $\mathcal A\subset\mathcal B$ with $\mathcal B$ holomorphic, Q-system $\Theta$ and $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$. Fix any holomorphic net $\mathcal H$, for instance $\mathcal H=\mathcal B$. Put, on double cones $I\times J$ of two-dimensional Minkowski space,
$$
 \mathcal A_2(I\times J)=\mathcal A(I)\otimes\mathcal H(J),\qquad\mathcal B_2(I\times J)=\mathcal B(I)\otimes\mathcal H(J).
$$

**Output.** The pair $\mathcal A_2\subset\mathcal B_2$ has the following properties, which are the net-level clauses of the [conclusion of PR1](../../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input).

- (a) The inclusion is irreducible on double cones with index $\dim\mathcal C$.
- (b) The time-zero nets $K\mapsto\mathcal A_2(O_K)$ and $K\mapsto\mathcal B_2(O_K)$ are completely rational with $\mu=(\dim\mathcal C)^2$ and $\mu=1$.
- (c) The DHR category of $\mathcal A_2$ of finite statistical dimension is braided equivalent to $Z(\mathcal C)$, and that of $\mathcal B_2$ is trivial.
- (d) Under (c) the Q-system of $\mathcal A_2\subset\mathcal B_2$ is $I_{\mathcal C}(1)$ as an algebra, and its right modules in the convention of PR8 D5 are $\mathcal C$.

**⟨1⟩1.** (a) holds.

**Proof.** $\mathcal A(I)\subset\mathcal B(I)$ is irreducible of index $d_\Theta=\dim\mathcal C$ by R2. Tensoring with the factor $\mathcal H(J)$ changes neither.

**⟨1⟩2.** (b) holds.

**Proof.** The time-zero net of $\mathcal A_2$ is $\mathcal A\otimes\mathcal H^{\rm r}$ with $\mathcal H^{\rm r}$ the reflected net, which is again a holomorphic net since the definition of $\mu$ is reflection invariant. Use L03 Lemma 25, Lemma P and KLM Theorem 33. The same for $\mathcal B$.

**⟨1⟩3.** (c) holds.

**Proof.** By KLM Lemma 27 every irreducible sector is a product, and $\mathcal H$ has only the vacuum by KLM Corollary 32. So the DHR category of $\mathcal A_2$ is that of $\mathcal A$, with the braiding of the first factor, as in BKL §6.3. Then use R2. This clause relies on the two-dimensional statement of BKL §6.3, which the source writes for two equal factors.

**⟨1⟩4.** (d) holds.

**Proof.** The Q-system of $\mathcal A_2(O)\subset\mathcal B_2(O)$ is $\Theta\otimes\mathrm{id}$. By R2 ⟨1⟩3 the pair $(\operatorname{Rep}\mathcal A,\Theta)$ is the quantum Manin pair $(Z(\mathcal C),I(1))$ of DMNO Proposition 4.4.

**⟨1⟩5. QED.** ⟨1⟩1–⟨1⟩4.

**What is not checked.**

- **Central charges.** PR1 asserts two ray central charges shared by the two nets, at least one positive. This needs diffeomorphism covariance of $\mathcal A$ and $\mathcal H$ and that a finite-index extension has the same stress tensor. I have not read a source for either transfer. With them the charges are $(c_{\mathcal A},c_{\mathcal H})$.
- **The lattice clauses.** The first bullet of PR1's conclusion concerns limits of lattice objects. It has no meaning for a pair of nets given abstractly and is outside UR2 as a statement about nets.
- **Seams.** PR1's second construction by line defects corresponds to the $\alpha^+$-induced endomorphisms of $\mathcal B$, which form $\mathcal C$ by R2 ⟨1⟩1 ⟨2⟩4. The dictionary between the two descriptions is not checked here.

**The converse.** UR2 gives a two-dimensional net whose DHR category is $Z(\mathcal C)$. Suppose its two chiral subnets $\mathcal A_L\otimes\mathcal A_R$ are completely rational and of finite index. Then by BKL §6.3 the net is a local extension by a commutative Q-system in $\operatorname{Rep}\mathcal A_L\boxtimes\overline{\operatorname{Rep}\mathcal A_R}$, and DMNO Proposition 5.4 gives only $[\operatorname{Rep}\mathcal A_L]=[\operatorname{Rep}\mathcal A_R]$ in the Witt group. A chiral net for $Z(\mathcal C)$ would follow from a chiral net with the reversed category of $\operatorname{Rep}\mathcal A_R$, by Lemma P and Lemma E. So **UR2 with finite-index chiral parts, together with closure of $\mathfrak R$ under reversal, implies UR0**, and without reversal it is not known to. This is an open implication, not a refutation.

## 8. R5. Nets against vertex algebras

Nothing is proved here. The comparison of a strongly rational unitary vertex operator algebra with its net, including the equivalence of the two representation categories, is known in classes of models only, as [conjecture.md §2](../../conjecture.md#2-expected-relations) says. I have read no source on it in this session. One statement was read: B15 Proposition 5.1, p. 13, transports a realisation from a net to a vertex algebra under hypotheses stated there. The vertex-algebra forms are therefore **separate conjectures** for the purposes of this folder, and every result here is for nets.

## 9. Summary

| Relation | Status here | Proof | Flags |
|---|---|---|---|
| UR1 ⇒ UR0 | proved from sources | R1 | none |
| UR0($\mathcal C$) ⇔ UR0′($\mathcal C$), each $\mathcal C$ | proved from sources | R2 | none |
| UR0′ is Morita invariant, same subnet | proved from sources | R2, remark | none |
| UR1 ⇔ UR0 and a realised member in every unitary Witt class | proved from sources | R4, R4′ | F1, and F2 for the name "Witt class" |
| UR0 ⇒ net clauses of UR2 | proved from sources | R3 | BKL §6.3 read for equal factors. Central charges unchecked |
| UR2 ⇒ UR0 | open | R3, converse | needs reversal |
| UR0 ⇒ UR1 | open | [reduction.md](reduction.md) | — |
| net forms ⇔ vertex-algebra forms | not addressed | R5 | — |
