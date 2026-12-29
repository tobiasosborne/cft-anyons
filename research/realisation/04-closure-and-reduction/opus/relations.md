# How the forms of the conjecture relate

*29 December 2026, by Claude Opus 5.6. Proposed. No signed review yet.*

**Question.** Which of the [expected relations](../../conjecture.md#2-expected-relations) between UR0, UR0′, UR1 and UR2 hold?

**Answer.** UR1 ⇒ UR0, UR0 ⇔ UR0′ and UR0 ⇒ UR2 hold, the second category by category. UR1 holds iff UR0 holds and every unitary Witt class has a realised member. UR2 gives UR0 if the two-dimensional net is rational over its chiral halves and one half has a *mirror*. For a modular category, UR2 is already implied by one chiral realisation, so UR2 is weaker as it stands.

## 0. Conventions and imported results

A *net* is a local Möbius covariant net on the circle with unique vacuum. *Realised* means equivalent, as a braided fusion category, to $\operatorname{Rep}\mathcal A$ for a completely rational net $\mathcal A$. By X3 this may be read unitarily. $\mathcal M^{rev}$ has the inverse braiding. For a connected étale algebra $A$ in $\mathcal M$, $\mathcal M_A$ is the fusion category of right modules and $\mathcal M_A^0$ the braided category of local modules, with the conventions of X1. All read in the source on 29 December 2026.

| Label | Statement used | Source |
|---|---|---|
| X1 | For $\mathcal C$ fusion with $I$ right adjoint to $Z(\mathcal C)\to\mathcal C$, $L_{\mathcal C}=I(1)$ is connected étale, $\operatorname{FPdim}L_{\mathcal C}=\operatorname{FPdim}\mathcal C$ and $Z(\mathcal C)_{L_{\mathcal C}}\simeq\mathcal C$. If $A$ is connected étale in a non-degenerate $\mathcal M$ with $\operatorname{FPdim}(A)^2=\operatorname{FPdim}\mathcal M$ (*Lagrangian*), then $\mathcal M\simeq Z(\mathcal M_A)$. This dimension condition is equivalent to $\mathcal M^0_A=\mathrm{Vec}$. | [DMNO, Lemma 3.5 p. 8, Cor. 4.1, Rem. 4.3, Prop. 4.4, p. 16](https://arxiv.org/pdf/1009.2117#page=16) |
| X2 | $Z(\mathcal M)\simeq\mathcal M\boxtimes\mathcal M^{rev}$ for non-degenerate $\mathcal M$. $Z(\mathcal M_A)\simeq\mathcal M\boxtimes(\mathcal M_A^0)^{rev}$. $[\mathcal M]=[\mathcal N]$ in the Witt group iff $\mathcal M\boxtimes\mathcal N^{rev}\simeq Z(\mathcal D)$ for a fusion category $\mathcal D$. | [DMNO, §2.3, Cor. 3.30 p. 15, Prop. 5.8 and Cor. 5.9 p. 23](https://arxiv.org/pdf/1009.2117#page=23) |
| X3 | A braided equivalence between unitary braided fusion categories is isomorphic to a unitary one, and a unitarisable braided fusion category has one unitary braided structure. The same for fusion categories. | [Reutter, Thm 1 p. 1, Thm 5 and Cor. 6 p. 2](https://arxiv.org/pdf/1906.09710#page=2) |
| X4 | In a C*-tensor category a haploid algebra is rigid (the pairing $A\otimes A\to A\to1$ is non-degenerate) iff it is equivalent to a Q-system. | [Carpi–Gaudio–Giorgetti–Hillier, Def. 2.14 p. 8, Thm 3.2 p. 11](https://arxiv.org/pdf/2211.12790#page=11) |
| X5 | For connected étale $A$ the pairing of X4 is non-degenerate. | [DMNO, Rem. 3.4 p. 7](https://arxiv.org/pdf/1009.2117#page=7) |
| X6 | For completely rational $\mathcal A$, $\operatorname{Rep}\mathcal A$ is a unitary modular tensor category of global dimension $\mu_{\mathcal A}$. | [Kawahigashi–Longo–Müger, Cor. 37 p. 26](https://arxiv.org/pdf/math/9903104#page=26), as stated in [Bischoff, §3 p. 6](https://arxiv.org/pdf/1506.02606#page=6) |
| X7 | Finite irreducible local extensions $\mathcal B\supset\mathcal A$ correspond to irreducible commutative Q-systems $\Theta$ in $\operatorname{Rep}\mathcal A$. | [Bischoff–Kawahigashi–Longo, §6.1 p. 33](https://arxiv.org/pdf/1410.8848#page=33), after Longo–Rehren |
| X8 | If $\mathcal A\subset\mathcal B$ has finite index and one net is completely rational, so is the other, the inclusion is irreducible, and $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta$ as braided categories. | [Bischoff–Kawahigashi–Longo, Prop. 6.4 p. 33](https://arxiv.org/pdf/1410.8848#page=33) |
| X9 | $\mu_{\mathcal A}=[\mathcal B:\mathcal A]^2\mu_{\mathcal B}$ in X8. $\mathcal A_1\otimes\mathcal A_2$ is completely rational iff both factors are. Irreducible localised sectors of $\mathcal A_1\otimes\mathcal A_2$ are products of irreducible sectors if one factor has only type I sectors, as holds for completely rational nets. | [KLM, Prop. 24 p. 19](https://arxiv.org/pdf/math/9903104#page=19), [Longo, Lemma 25 p. 21](https://arxiv.org/pdf/math/0102196#page=21), [KLM, Lemma 27 p. 22](https://arxiv.org/pdf/math/9903104#page=22) with [Cor. 14 p. 14](https://arxiv.org/pdf/math/9903104#page=14) |
| X10 | $Z(\mathcal C)$ of a unitary fusion category is a unitary modular tensor category. | [Müger, Thm 1.2 p. 2 and Thm 6.4 p. 44](https://arxiv.org/pdf/math/0111205#page=44) |

*Two points where a source states more than it proves.* Both were flagged by the buddy in [relations.md](../fable/relations.md), as F1 and F2, and they apply here too. (F1) The source of X8 states the equivalence of $\operatorname{Rep}\mathcal B$ with local modules as unitary modular tensor categories. The braided monoidal part is quoted there from earlier work and not proved line by line. (F2) That a fusion category of modules over a Q-system in an abstract unitary category is again unitary uses a realisation of the category by endomorphisms of a factor. I have read this only as a citation in [Bischoff, §2 p. 4](https://arxiv.org/pdf/1506.02606#page=4). It enters R5 ⟨1⟩2, where unitarity of the auxiliary fusion category is needed. R2 does not need F2.

*Diffeomorphism covariance.* If "conformal" is read as diffeomorphism covariant, one more fact is used, that a finite-index local extension of a diffeomorphism covariant completely rational net is again diffeomorphism covariant. The argument is given for the Virasoro nets below $c=1$ in [Kawahigashi–Longo, Rem. 4.3 p. 19](https://arxiv.org/pdf/math-ph/0201015#page=19). It uses that every sector is diffeomorphism covariant, which its Lemma 3.1 proves for Virasoro nets only. I have not checked the general case. The theorems below are for Möbius covariant nets.

**Lemma 0 (extension).** *Let $\mathcal A$ be completely rational and $A$ a connected étale algebra in $\operatorname{Rep}\mathcal A$. Then there is a completely rational local extension $\mathcal B\supset\mathcal A$ of finite index with $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_A$ as unitary braided categories, and $\mu_{\mathcal B}=\mu_{\mathcal A}/d(A)^2$.*

**⟨1⟩1.** $A$ is isomorphic as an algebra to a commutative haploid Q-system $\Theta$.
**Proof.** $A$ is haploid because connected, and rigid by X5. X4 gives a Q-system isomorphic to $A$ as an algebra. Commutativity passes through an algebra isomorphism by naturality of the braiding.

**⟨1⟩2.** There is a local extension $\mathcal B\supset\mathcal A$ of finite index with Q-system $\Theta$.
**Proof.** X7. A haploid Q-system is an irreducible one.

**⟨1⟩3. QED.**
**Proof.** By X8, $\mathcal B$ is completely rational and $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta\simeq(\operatorname{Rep}\mathcal A)^0_A$, the last by ⟨1⟩1. X3 makes the equivalence unitary. X9 gives $\mu$, since $[\mathcal B:\mathcal A]=d(\Theta)$.

## 1. UR1 implies UR0

**⟨1⟩1. QED.** For a unitary fusion category $\mathcal C$ the category $Z(\mathcal C)$ is a unitary modular tensor category by X10. Apply UR1 to it.

## 2. UR0 is equivalent to UR0′, category by category

**Theorem R2.** *Let $\mathcal C$ be a unitary fusion category. The following are equivalent.*
*(a) $Z(\mathcal C)$ is realised.*
*(b) There are a holomorphic net $\mathcal B$ and a finite-index subnet $\mathcal A\subset\mathcal B$ with Q-system $\Theta$ such that $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$.*
*Moreover, given any $\mathcal A$ as in (a), the pair in (b) can be chosen with this $\mathcal A$.*

**⟨1⟩1.** (a) implies (b), with the given $\mathcal A$.

> **⟨2⟩1.** Let $\Phi\colon Z(\mathcal C)\to\operatorname{Rep}\mathcal A$ be a braided equivalence and $A=\Phi(L_{\mathcal C})$. Then $A$ is connected étale and $(\operatorname{Rep}\mathcal A)_A\simeq\mathcal C$ as fusion categories.
> **Proof.** X1, transported by $\Phi$.
>
> **⟨2⟩2.** Lemma 0 gives $\mathcal B\supset\mathcal A$ with $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)_A^0=\mathrm{Vec}$ and $\mu_{\mathcal B}=1$.
> **Proof.** $\operatorname{FPdim}(A)^2=\operatorname{FPdim}(\mathcal C)^2=\operatorname{FPdim}Z(\mathcal C)$ by X1 and X10, so $A$ is Lagrangian and its local modules are $\mathrm{Vec}$. Then use X6.
>
> **⟨2⟩3. QED.** $\mathcal B$ is holomorphic by ⟨2⟩2 and the module category of its Q-system is $\mathcal C$ by ⟨2⟩1.

**⟨1⟩2.** (b) implies (a), with the same $\mathcal A$.

> **⟨2⟩1.** $\mathcal A$ is completely rational and $(\operatorname{Rep}\mathcal A)^0_\Theta\simeq\operatorname{Rep}\mathcal B=\mathrm{Vec}$.
> **Proof.** X8, with $\mathcal B$ completely rational.
>
> **⟨2⟩2.** $\Theta$ is a Lagrangian algebra and $\operatorname{Rep}\mathcal A\simeq Z((\operatorname{Rep}\mathcal A)_\Theta)$.
> **Proof.** A commutative haploid Q-system is a connected étale algebra, being separable by the Q-system relation. Use ⟨2⟩1 and X1. Non-degeneracy is X6.
>
> **⟨2⟩3. QED.** $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ by ⟨2⟩2 and the hypothesis, unitarily by X3.

**⟨1⟩3. QED.** By ⟨1⟩1 and ⟨1⟩2.

*Orientation.* With the opposite order of the relative tensor product the module category is $\mathcal C^{mp}$, the category with reversed tensor product. The statement above uses the order of X1. A paper with the other order gives (b) for $\mathcal C^{mp}$, whose centre is $Z(\mathcal C)^{rev}$. The case of one category is thus sensitive to the convention, and UR0′ for all $\mathcal C$ is not.

*Credit.* The equivalence of "holomorphic extension" with "some fusion category has this centre" is [Bischoff, Prop. 3.3 p. 7](https://arxiv.org/pdf/1506.02606#page=7), and the action form is [Bischoff, Thm 5.16 p. 31](https://arxiv.org/pdf/1608.00253#page=31). R2 only fixes which category appears.

## 3. UR0 implies UR2, in the structural clauses

**Theorem R3.** *Let $\mathcal A\subset\mathcal B$ be as in R2(b) for $\mathcal C$ and let $\mathcal H$ be a holomorphic net with positive central charge. For a double cone $I\times J$ put $\mathcal A_2(I\times J)=\mathcal A(I)\otimes\mathcal H(J)$ and $\mathcal B_2(I\times J)=\mathcal B(I)\otimes\mathcal H(J)$. Then $\mathcal A_2\subset\mathcal B_2$ is an irreducible inclusion of local Möbius covariant two-dimensional nets with a common vacuum, of index $\mathcal D=\dim\mathcal C$. The two-interval indices are $\mathcal D^2$ and $1$. The sectors of finite dimension of $\mathcal A_2$ form a braided category equivalent to $Z(\mathcal C)$, those of $\mathcal B_2$ are trivial, and the inclusion with its orientation determines $\mathcal C$.*

**⟨1⟩1.** $\mathcal A_2\subset\mathcal B_2$ are local, covariant under $\mathrm{M\ddot ob}\times\mathrm{M\ddot ob}$, with vacuum $\Omega_{\mathcal B}\otimes\Omega_{\mathcal H}$.
**Proof.** Two double cones are spacelike separated when their projections to both light rays are disjoint in opposite order. Locality of each factor then gives commutation. The covariance and the vacuum are products. $\mathcal A_2$ acts on the cyclic subspace of the common vacuum.

**⟨1⟩2.** The inclusion is irreducible of index $\mathcal D$.
**Proof.** The relative commutant of $\mathcal A(I)\otimes\mathcal H(J)$ in $\mathcal B(I)\otimes\mathcal H(J)$ is $(\mathcal A(I)'\cap\mathcal B(I))\otimes\mathbb C$, trivial by X8. The index is $[\mathcal B:\mathcal A]=d(\Theta)=\dim\mathcal C$ by X1.

**⟨1⟩3.** $\mu_{\mathcal A_2}=\mathcal D^2$ and $\mu_{\mathcal B_2}=1$.
**Proof.** On the time-zero circle a two-interval region gives a tensor product of the two-interval inclusions of the factors, and the index is multiplicative. Use $\mu_{\mathcal H}=\mu_{\mathcal B}=1$ and $\mu_{\mathcal A}=\dim Z(\mathcal C)=\mathcal D^2$ by X6 and X10.

**⟨1⟩4.** The finite-dimensional sectors of $\mathcal A_2$ are $Z(\mathcal C)$ and those of $\mathcal B_2$ are trivial.
**Proof.** By X9 an irreducible sector is a product $\rho\otimes\sigma$ with $\sigma$ a sector of $\mathcal H$, hence $\sigma\simeq\mathrm{id}$. The braiding is that of $\rho$ in $\operatorname{Rep}\mathcal A$. For $\mathcal B_2$ also $\rho$ is trivial.

**⟨1⟩5.** The inclusion determines $\mathcal C$.
**Proof.** Its Q-system is $\Theta\otimes1$ and its category of right modules is $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$ by R2.

**⟨1⟩6. QED.** ⟨1⟩1–⟨1⟩5 are the assertions.

**What is not covered.** The first clause of [PR1's conclusion](../../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) includes trace-class heat $e^{-tL_0}$ in every puncture. I know no proof that a completely rational net has it, so it is an extra hypothesis on $\mathcal A$ here. The clause on physical line defects is a statement about one-sided extensions of $\mathcal A_2$-sectors to $\mathcal B_2$. By ⟨1⟩5 the category of these is $\mathcal C$, and I have not matched the seam multiplicities. If UR2 is read as in the [conjecture](../../conjecture.md#1-statements), with the sectors of $\mathcal A$, the trivial sectors of $\mathcal B$ and the recovery of $\mathcal C$, then UR0 ⇒ UR2 is proved.

## 4. UR2 and UR0. What the second chirality hides

A completely rational net $\mathcal N$ has a *mirror* if $(\operatorname{Rep}\mathcal N)^{rev}$ is realised.

**Theorem R4.** *(a) Let $\mathcal M$ be a unitary modular tensor category that is realised by one net. Then UR2, in the reading of R3, holds for the fusion category $\mathcal M$.*
*(b) Let $\mathcal A_2\subset\mathcal B_2$ satisfy UR2 for $\mathcal C$. Suppose $\mathcal A_2$ is an irreducible finite-index extension of $\mathcal N_+\otimes\mathcal N_-$ with $\mathcal N_\pm$ completely rational chiral nets on the two light rays, and that $\mathcal N_-$ has a mirror. Then $Z(\mathcal C)$ is realised.*

**⟨1⟩1.** For completely rational $\mathcal N_\pm$ the sectors of the two-dimensional net $I\times J\mapsto\mathcal N_+(I)\otimes\mathcal N_-(J)$ form $\operatorname{Rep}\mathcal N_+\boxtimes(\operatorname{Rep}\mathcal N_-)^{rev}$.
**Proof.** The product form is X9. The braiding is $\varepsilon^+\otimes\varepsilon^-$ by [Bischoff–Kawahigashi–Longo, §6.3 p. 34](https://arxiv.org/pdf/1410.8848#page=34), where it is stated for $\mathcal N_+=\mathcal N_-$. The reason is general. Moving a double cone to the right moves $I$ and $J$ in opposite directions on their rays.

**⟨1⟩2.** (a) holds.
**Proof.** Let $\mathcal N$ realise $\mathcal M$. By ⟨1⟩1 the net $\mathcal N\otimes\mathcal N$ on the two rays has sectors $\mathcal M\boxtimes\mathcal M^{rev}\simeq Z(\mathcal M)$ by X2. The extension by the Lagrangian algebra $L_{\mathcal M}$ of X1 is the pair required. It exists as in Lemma 0, with the two-dimensional form of X7, which is [Bischoff–Kawahigashi–Longo, §6.3 p. 34](https://arxiv.org/pdf/1410.8848#page=34), and the extension has trivial sectors by [their Prop. 6.6 p. 34](https://arxiv.org/pdf/1410.8848#page=34).

**⟨1⟩3.** (b) holds.
**Proof.** Let $\Theta$ in $\operatorname{Rep}\mathcal N_+\boxtimes(\operatorname{Rep}\mathcal N_-)^{rev}$ be the commutative Q-system of $\mathcal A_2$, so that its local modules are the sectors of $\mathcal A_2$, that is $Z(\mathcal C)$. This is X7 and X8 for the two-dimensional net. Let $\mathcal N_-^\sharp$ realise $(\operatorname{Rep}\mathcal N_-)^{rev}$. The chiral net $\mathcal N_+\otimes\mathcal N_-^\sharp$ is completely rational with the same representation category by X9 and ⟨1⟩1. Lemma 0 for the image of $\Theta$ gives a chiral net with representation category $Z(\mathcal C)$.

**⟨1⟩4. QED.** ⟨1⟩2 and ⟨1⟩3.

*Scope of (b).* I used X8 for two-dimensional nets. The source proves it for nets on the circle. The proof there compares two braidings and two global dimensions and I expect it to carry over, but this has not been checked. (b) is conditional on it.

*Reading.* In (a) no mirror of $\mathcal N$ is needed, whereas a chiral net for $Z(\mathcal M)=\mathcal M\boxtimes\mathcal M^{rev}$ carries both. So the step from UR2 to UR0 asks for a change of chirality, and this is a separate move. See R5(c).

## 5. UR1 is UR0 together with one member of each Witt class

Let $\mathcal W_{un}$ be the group of Witt classes of unitary modular tensor categories and $\mathcal W_{real}\subseteq\mathcal W_{un}$ the classes with a realised member.

**Theorem R5.** *(a) $\mathcal W_{real}$ is a submonoid.*
*(b) Assume UR0. A unitary modular tensor category $\mathcal M$ is realised iff $[\mathcal M]\in\mathcal W_{real}$. Hence UR1 holds iff UR0 holds and $\mathcal W_{real}=\mathcal W_{un}$.*
*(c) Assume UR0. Every completely rational net has a mirror iff $\mathcal W_{real}$ is a subgroup. In particular a realised category whose Witt class has finite order has a mirror.*

**⟨1⟩1.** (a) holds.
**Proof.** $\mathcal A_1\otimes\mathcal A_2$ is completely rational and realises the product by X9. The unit class contains $\mathrm{Vec}$, realised by the trivial net.

**⟨1⟩2.** Assume UR0. If $\mathcal N$ is realised and $[\mathcal M]=[\mathcal N]$, then $\mathcal M$ is realised.

> **⟨2⟩1.** There is a unitary fusion category $\mathcal D$ with $\mathcal M\boxtimes\mathcal N^{rev}\simeq Z(\mathcal D)$.
> **Proof.** X2 gives a fusion category with this property. By X1 we may take $\mathcal D=(\mathcal M\boxtimes\mathcal N^{rev})_L$ for a Lagrangian algebra $L$. By X5 and X4 this $L$ is a Q-system, and modules over a Q-system in a unitary category form a unitary fusion category, for example as the category $\langle\alpha^+_\rho\rangle$ of endomorphisms in [Bischoff, Prop. 5.1 and Lemma 5.3 p. 28](https://arxiv.org/pdf/1608.00253#page=28).
>
> **⟨2⟩2.** $\mathcal N\boxtimes Z(\mathcal D)\simeq Z(\mathcal N)\boxtimes\mathcal M$ is realised.
> **Proof.** $\mathcal N$ is realised by hypothesis and $Z(\mathcal D)$ by UR0. Use ⟨1⟩1, ⟨2⟩1 and X2.
>
> **⟨2⟩3. QED.** The algebra $L_{\mathcal N}\boxtimes1$ of X1 is connected étale with local modules $Z(\mathcal N)^0_{L_{\mathcal N}}\boxtimes\mathcal M=\mathcal M$. Apply Lemma 0.

**⟨1⟩3.** (b) holds.
**Proof.** The first claim is ⟨1⟩2 and the definition. For the second, UR1 gives UR0 by §1 and realises every class. Conversely apply the first claim to every $\mathcal M$.

**⟨1⟩4.** (c) holds.
**Proof.** $[\mathcal M^{rev}]=[\mathcal M]^{-1}$ by X2. By (b) $\mathcal M^{rev}$ is realised iff $[\mathcal M]^{-1}\in\mathcal W_{real}$. If $[\mathcal M]$ has order $n$ then $[\mathcal M]^{-1}=[\mathcal M]^{n-1}\in\mathcal W_{real}$ by (a).

**⟨1⟩5. QED.** ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4.

## 6. Nets and vertex algebras

**Reference.** Let $V$ be a regular completely unitary vertex operator algebra of CFT type that is strongly local with completely rational net $\mathcal A_V$, and suppose $\operatorname{Rep}^u V\simeq\operatorname{Rep}\mathcal A_V$ as unitary modular tensor categories. Then the simple extensions of $V$ and of $\mathcal A_V$ correspond, and the equivalence holds again for each extension. [Carpi–Gaudio–Giorgetti–Hillier, Thm 4.10 p. 21](https://arxiv.org/pdf/2211.12790#page=21).

So the comparison, once known for a seed, passes up every local extension. All moves below that are local extensions of tensor products therefore hold for both forms at once. I know no general comparison for a strongly rational unitary vertex algebra, and none is claimed.

## 7. Summary for the other pairs

| Relation | Verdict | Where |
|---|---|---|
| UR1 ⇒ UR0 | proved | §1 |
| UR0 ⇔ UR0′ | proved, for each $\mathcal C$ and each net | R2 |
| UR0 ⇒ UR2 | proved for the structural clauses. Trace-class heat is extra | R3 |
| UR2 ⇒ UR0 | proved only if the net is rational over its chiral halves and one half has a mirror. Open otherwise | R4 |
| UR0 + Witt ⇔ UR1 | proved | R5 |
| Nets and vertex algebras | comparison passes up extensions, no general statement | §6 |
