# The smallest sufficient statement and the missing move

**Question.** What is the weakest statement equivalent to the full conjecture, is the realised class closed under graded extensions, and what single move is missing?

*29 December 2026. Fable 5.2, pair 4. Proposed, not reviewed.* Conventions, Lemmas U, P, E and R1–R4 are in [relations.md](relations.md). The moves are in [moves.md](moves.md). External statements are in [sources.md](sources.md). $\mathfrak R$ is the class of realised unitary modular tensor categories and $\mathfrak U$ the class of unitary fusion categories with realised centre. Flags F1, F2, F3 are defined in those two notes.

**Answer in one paragraph.** UR0 is equivalent to the statement that realisability depends only on the Witt class, and to closure of $\mathfrak R$ under *descent* along every connected étale algebra (S1). So the general descent problem over an arbitrary net is no harder than the one over a holomorphic net. UR1 then splits into UR0 and one realised member per Witt class, for instance the completely anisotropic one (S2). Inside UR0 the input can be cut down to modular, Witt-trivial categories (S3) and the descent can be cut down to *maximal* inclusions of fusion categories (S5). The class $\mathfrak U$ is closed under passing to the trivial component of a grading. It is closed under graded *extension* exactly when every realised centre has a realisation whose symmetries induce all braided autoequivalences of its category (S4, S6, the latter built on my buddy's M4). That *full symmetry* is not known. If it holds, UR0 reduces to categories whose centre has no Tannakian subcategory, which still contains everything exotic. **No part of UR0 is proved here for arbitrary input.**

## 1. S1. UR0 is saturation, and it is descent

**Inputs.** The class $\mathfrak R$. One holomorphic net exists, [L50 §2](../../../chiral-groups.md), so $\mathrm{Vec}\in\mathfrak R$.

**Output.** The following are equivalent.

- (a) UR0.
- (b) **Saturation.** If $\mathcal N\in\mathfrak R$ and $\mathcal M\sim_u\mathcal N$ then $\mathcal M\in\mathfrak R$.
- (c) **Descent.** If $\mathcal M$ is a unitary modular tensor category, $A\in\mathcal M$ is a connected étale algebra and $\mathcal M_A^0\in\mathfrak R$, then $\mathcal M\in\mathfrak R$.
- (d) **Descent over the trivial category.** The same with $\mathcal M_A^0\simeq\mathrm{Vec}$.

Flags: (a)⇒(b) uses F1. (b)⇒(c) uses F2. (c)⇒(d)⇒(a) use neither.

**⟨1⟩1.** (a) implies (b).

**Proof.** R4, which needs $\mathrm{UR0}(\mathcal C_2)$ for the auxiliary category of the given equivalence.

**⟨1⟩2.** (b) implies (c).

> **⟨2⟩1.** $Z(\mathcal M_A)\simeq\mathcal M\boxtimes(\mathcal M_A^0)^{\rm rev}$ as braided categories.
>
> **Proof.** DMNO Corollary 3.30.
>
> **⟨2⟩2.** Put $\mathcal N=\mathcal M_A^0$. Then $\mathcal M\boxtimes Z(\mathcal N)\simeq\mathcal N\boxtimes Z(\mathcal M_A)$.
>
> **Proof.** $Z(\mathcal N)\simeq\mathcal N\boxtimes\mathcal N^{\rm rev}$ by M03 Theorem 7.10, since $\mathcal N$ is non-degenerate by DMNO Corollary 3.30. Combine with ⟨2⟩1.
>
> **⟨2⟩3.** $\mathcal N$ and $\mathcal M_A$ are unitary fusion categories.
>
> **Proof.** Replace $A$ by a Q-system, Lemma U (U3). $\mathcal N$ is a unitary modular tensor category. For $\mathcal M_A$ use the argument of Lemma W ⟨1⟩3, which carries F2.
>
> **⟨2⟩4. QED.** ⟨2⟩2 and ⟨2⟩3 give $\mathcal M\sim_u\mathcal N$. Apply (b).

**⟨1⟩3.** (c) implies (d).

**Proof.** $\mathrm{Vec}\in\mathfrak R$.

**⟨1⟩4.** (d) implies (a).

**Proof.** For a unitary fusion category $\mathcal C$ the algebra $I(1)\in Z(\mathcal C)$ is connected étale with $Z(\mathcal C)^0_{I(1)}=\mathrm{Vec}$, DMNO Proposition 4.4 and Remark 4.3. $Z(\mathcal C)$ is a unitary modular tensor category by Lemma U (U5).

**⟨1⟩5. QED.** ⟨1⟩1–⟨1⟩4.

**Reading.** (c) looks much stronger than (d). It asks, for *every* completely rational net $\mathcal B$ and every category $\mathcal M$ lying over $\operatorname{Rep}\mathcal B$, for a net realising $\mathcal M$. S1 says that the holomorphic case suffices. The price is that the net found for $\mathcal M$ is not a subnet of the given $\mathcal B$. It is an extension of $\mathcal B\otimes\mathcal A_2$ with $\mathcal A_2$ a net for an auxiliary centre. So UR0 is a statement about categories over the trivial one, and all relative versions are formal consequences.

## 2. S2. UR1 is UR0 plus the Witt group

**Inputs.** As in S1. Write $\mathcal W_{\mathfrak R}$ for the set of unitary Witt classes that contain a member of $\mathfrak R$. It is a submonoid by Lemma P.

**Output.**

- (i) The following are equivalent: UR1. UR0 and every unitary Witt class meets $\mathfrak R$. UR0 and every completely anisotropic unitary modular tensor category is in $\mathfrak R$. UR0 and factor splitting (N2 of [moves.md](moves.md)). Every unitary modular tensor category is the category of a co-finite normal subnet of a holomorphic net.
- (ii) Assume UR0. Then $\mathfrak R$ is the union of the classes in $\mathcal W_{\mathfrak R}$. If $w\in\mathcal W_{\mathfrak R}$ has finite order then $-w\in\mathcal W_{\mathfrak R}$. So under UR0 reversal can only fail on classes of infinite order.

Flags: F1 throughout, F2 where "Witt class" means the class of DMNO, F3 for the last item of (i).

**⟨1⟩1.** UR1 is equivalent to UR0 and every class meeting $\mathfrak R$.

**Proof.** R4′.

**⟨1⟩2.** Every unitary Witt class contains a completely anisotropic unitary modular tensor category $\mathcal M_A^0$, with $A$ maximal, and it is the least element of its class for the relation $\mathcal N\simeq\mathcal M_A^0$.

**Proof.** DMNO Theorem 5.13 and Proposition 5.4. Unitarity of $\mathcal M_A^0$ follows by replacing $A$ with a Q-system and realising $\mathcal M_A^0$ as in Lemma E, or abstractly with F2.

**⟨1⟩3.** The second and third statements of (i) are equivalent.

**Proof.** ⟨1⟩2 in one direction. In the other, a class that meets $\mathfrak R$ contains its anisotropic member by Lemma E (E4).

**⟨1⟩4.** UR1 is equivalent to UR0 with factor splitting.

**Proof.** UR1 gives both. Conversely UR0 gives $\mathcal M\boxtimes\mathcal M^{\rm rev}\simeq Z(\mathcal M)\in\mathfrak R$ by M03 Theorem 7.10 with $\mathcal M$ as a unitary fusion category, and factor splitting gives $\mathcal M\in\mathfrak R$.

**⟨1⟩5.** UR1 is equivalent to the host statement.

**Proof.** [moves.md §3](moves.md) applied to every $\mathcal M$, noting that UR1 contains both $\mathcal M$ and $\mathcal M^{\rm rev}$.

**⟨1⟩6.** (ii) holds.

**Proof.** The first assertion is S1 (b). Let $[\mathcal M]=w$ with $\mathcal M\in\mathfrak R$ and $nw=0$, $n\ge1$. Then $\mathcal M^{\boxtimes(n-1)}\in\mathfrak R$ by Lemma P, with the convention that it is $\mathrm{Vec}$ for $n=1$, and its class is $(n-1)w=-w=[\mathcal M^{\rm rev}]$ by DMNO Lemma 5.3. Saturation gives $\mathcal M^{\rm rev}\in\mathfrak R$.

**⟨1⟩7. QED.** ⟨1⟩1 and ⟨1⟩3–⟨1⟩5 give (i), and ⟨1⟩6 gives (ii).

**Reading.** The step from UR0 to UR1 is not analytic. It is the question which Witt classes are realised, and DMNO Question 6.4, whether the unitary Witt group is generated by the classes of the affine categories, is recorded there as open. *Unverified recollection, carrying no step:* the affine categories are realised by loop group nets in the cases where the comparison of categories is proved. If both held, UR1 would follow from UR0 and reversal for those generators. Neither is established here.

## 3. S3. Which inputs suffice for UR0

**Inputs.** A unitary fusion category $\mathcal C$.

**Output.**

- (i) $\mathrm{UR0}(\mathcal C)$ follows from $\mathrm{UR0}(\mathcal D)$ for any unitary fusion category $\mathcal D$ that contains a fusion subcategory Morita equivalent to $\mathcal C$, or is Morita equivalent to such a category.
- (ii) $\mathrm{UR0}(\mathcal C)$ follows from $\mathrm{UR0}(Z(\mathcal C))$, where $Z(\mathcal C)$ is regarded as a unitary fusion category.
- (iii) Hence UR0 is equivalent to each of: UR0 for modular categories. UR0 for categories that are Drinfeld centres. $\mathcal M\boxtimes\mathcal M^{\rm rev}\in\mathfrak R$ for every unitary modular tensor category $\mathcal M$. $\mathcal M\boxtimes\mathcal M^{\rm rev}\in\mathfrak R$ for every Witt-trivial unitary modular tensor category $\mathcal M$.

Flag F1.

**⟨1⟩1.** (i) holds.

**Proof.** [moves.md §2](moves.md) and its corollary.

**⟨1⟩2.** $Z(Z(\mathcal C))\simeq Z(\mathcal C)\boxtimes Z(\mathcal C)^{\rm rev}$, and $1\boxtimes I(1)$ is a connected étale algebra in it with local modules $Z(\mathcal C)$.

**Proof.** M03 Theorem 7.10 for the first. The algebra $I(1)\in Z(\mathcal C)$ is commutative for the braiding $c$, and $m\,c_{A,A}=m$ gives $m\,c_{A,A}^{-1}=m$, so it is commutative in $Z(\mathcal C)^{\rm rev}$. Separability, connectedness and dimension do not involve the braiding, so $I(1)$ is Lagrangian in $Z(\mathcal C)^{\rm rev}$. Then DMNO Lemma 3.29 with $\mathcal C$ there equal to $Z(\mathcal C)$ gives local modules $Z(\mathcal C)\boxtimes(Z(\mathcal C)^{\rm rev})^0_{I(1)}=Z(\mathcal C)$, by DMNO Remark 4.3.

**⟨1⟩3.** (ii) holds.

**Proof.** ⟨1⟩2 and Lemma E (E4).

**⟨1⟩4. QED.** (iii): UR0 implies each restricted statement, the third by M03 Theorem 7.10. Each restricted statement contains $\mathrm{UR0}(Z(\mathcal C))$ for every $\mathcal C$, since $Z(\mathcal C)$ is modular, is a centre and is Witt-trivial. Apply ⟨1⟩3.

**Reading.** A prover of UR0 may assume that the input is braided, modular and has a Lagrangian algebra. The target is then a net for $\mathcal M\boxtimes\mathcal M^{\rm rev}$, and the holomorphic extension is by the diagonal algebra. Nothing requires this net to be a product of a net for $\mathcal M$ and one for $\mathcal M^{\rm rev}$. That would be UR1 for $\mathcal M$. So UR0 is "UR1 for doubles, without splitting", and the reversal problem N1 does not enter UR0.

## 4. S4. The decisive question. Graded extensions

**Inputs.** A finite group $G$ and a unitary fusion category $\mathcal D$ with a faithful $G$-grading and trivial component $\mathcal C$.

**Output.**

- (i) **Down, unconditional.** $\mathrm{UR0}(\mathcal D)\Rightarrow\mathrm{UR0}(\mathcal C)$. Flag F1.
- (ii) **Up, a criterion.** Suppose $\mathcal A$ is a completely rational net with a finite group $G$ of vacuum-preserving automorphisms such that $G\text{-}\mathrm{Loc}_f\mathcal A\simeq Z_{\mathcal C}(\mathcal D)$ as braided $G$-crossed categories. Then $\operatorname{Rep}\mathcal A^G\simeq Z(\mathcal D)$, so $\mathrm{UR0}(\mathcal D)$ holds. In particular $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$.
- (iii) **If closure held.** Suppose $\mathfrak U$ is closed under faithful graded extensions by every finite group. Then UR0 holds if and only if it holds for every unitary fusion category whose centre has no Tannakian subcategory other than $\mathrm{Vec}$. Flags F1, F2.

**⟨1⟩1.** (i) holds.

**Proof.** $\mathcal C$ is a fusion subcategory of $\mathcal D$. Apply S3 (i). Alternatively GNN Corollary 3.7 with DMNO Example 3.14 exhibits $Z(\mathcal C)$ as the local modules of the regular algebra of $\operatorname{Rep}G\subset Z(\mathcal D)$.

**⟨1⟩2.** (ii) holds.

**Proof.** $\mathcal A^G$ is completely rational by M05 Proposition 4.1. M05 Theorem 3.12 gives $\operatorname{Rep}\mathcal A^G\simeq(G\text{-}\mathrm{Loc}_f\mathcal A)^G$. An equivalence of braided $G$-crossed categories induces a braided equivalence of equivariantizations, and $Z_{\mathcal C}(\mathcal D)^G\simeq Z(\mathcal D)$ by GNN Theorem 3.5. The trivial components are $\operatorname{Rep}\mathcal A$ and $Z(\mathcal C)$, GNN Corollary 3.7.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** Let $\mathcal C$ be a unitary fusion category and $\operatorname{Rep}G\subset Z(\mathcal C)$ a Tannakian subcategory with $G\ne1$. Then $\mathcal C$ is Morita equivalent to a faithful $G$-extension of a fusion category $\mathcal C_0$ with $\operatorname{FPdim}\mathcal C_0=\operatorname{FPdim}\mathcal C/|G|$.
>
> **Proof.** The de-equivariantization of $(\operatorname{Rep}G)'$ is $Z(\mathcal C)^0_A$ for the regular algebra $A$, DMNO Example 3.14. It is Witt-trivial by DMNO Proposition 5.4, hence braided equivalent to $Z(\mathcal C_0)$ by DMNO Proposition 5.8. ENO11 Theorem 1.3 gives the Morita equivalence. The dimension is DMNO Corollary 3.32 with $\operatorname{FPdim}A=|G|$.
>
> **⟨2⟩2.** $\mathcal C_0$ and the extension can be taken unitary.
>
> **Proof.** $Z(\mathcal C)^0_A$ is a unitary modular tensor category with a Lagrangian algebra, so Lemma W ⟨1⟩2–⟨1⟩3 gives a unitary $\mathcal C_0$, with F2. The extension is Morita equivalent to the unitary $\mathcal C$, hence a dual category of $\mathcal C$, which is unitarisable by CGGH Corollary 3.8 and the argument of Lemma W ⟨1⟩3. **This step is not written out in full.** It is the place where F2 enters.
>
> **⟨2⟩3.** Under the closure hypothesis, $\mathrm{UR0}(\mathcal C_0)\Rightarrow\mathrm{UR0}(\mathcal C)$.
>
> **Proof.** Closure gives UR0 for the extension, and R2, remark, transports it along the Morita equivalence.
>
> **⟨2⟩4. QED.** Induct on the number of steps. Each step divides $\operatorname{FPdim}$ by $|G|\ge2$ and $\operatorname{FPdim}\ge1$, so after at most $\log_2\operatorname{FPdim}\mathcal C$ steps the centre has no Tannakian subcategory. The converse implication is trivial.

**⟨1⟩4. QED.** ⟨1⟩1–⟨1⟩3.

### The answer to the card's question

**Is the class of $\mathcal C$ with $Z(\mathcal C)$ realised closed under graded extensions?** Downwards yes, by (i). Upwards it is **not known**, and (ii) names what would decide it.

**The obstruction.** By ENO10 Theorem 7.12 and GNN Theorem 3.3 the extension $\mathcal D$ determines a braided $G$-crossed extension of $Z(\mathcal C)$, that is a morphism of categorical 2-groups $G\to\mathbf{Pic}(Z(\mathcal C))$. By ENO10 Theorems 1.1 and 1.3 its data are a homomorphism $c:G\to\mathrm{EqBr}(Z(\mathcal C))\cong\mathrm{BrPic}(\mathcal C)$, a point of a torsor over $H^2(G,\pi_2)$ and a point of a torsor over $H^3(G,U(1))$. The criterion (ii) asks for a net whose automorphism group contains $G$ in such a way that M05's crossed category is this one. Two things are missing.

- **O1. Lifting the homomorphism.** There is no theorem that a braided autoequivalence of $\operatorname{Rep}\mathcal A$ is induced by an automorphism of $\mathcal A$, or of some other net with the same category. The automorphism group of a net is an analytic object that the category does not see.
- **O2. Matching the torsors. Withdrawn.** I first listed the two torsor points as a second obstruction. My buddy's [M4](../opus/moves.md) shows that they never matter: membership of an extension in $\mathfrak U$ depends only on the image of $c$. The proof embeds a pullback of the extension in $\mathcal C\boxtimes\mathrm{Vec}^\omega_\Gamma$ and uses [L50](../../../chiral-groups.md) for every $(\Gamma,\omega)$. I checked it step by step, [review-moves.md](review-moves.md). **So O1 is the only obstruction**, and S6 below sharpens it to a statement about one group per category.

**What is known.** For $\mathcal C=\mathrm{Vec}$ every extension $\mathrm{Vec}_G^\omega$ is reached, by [L50](../../../chiral-groups.md). I know no general result for other $\mathcal C$. The diagnostic in [moves.md §4](moves.md) records why permutation orbifolds do not settle it.

**If it is closed, what remains.** By (iii), the categories whose centre has no Tannakian subcategory. This residue is not small. A Tannakian subcategory has integer dimensions, so every centre whose only simple object of integer dimension is the unit lies in it. By [PR70](../../../reconstruction/closure-limits.md) the group moves, with Morita equivalence, products, subcategories and dominant images, do not reach the four named categories from the stated seeds, by the field of the global dimension. So closure under graded extensions, even if proved, is **not** the missing move.

## 5. S5. The missing move is minimal descent

**Definition.** A *maximal inclusion* is a pair $\mathcal E\subsetneq\mathcal F$ of unitary fusion categories with $\mathcal E$ a fusion subcategory and no fusion subcategory strictly between. **Minimal descent (MD)** is the statement: for every maximal inclusion, $Z(\mathcal E)\in\mathfrak R$ implies $Z(\mathcal F)\in\mathfrak R$.

**Inputs.** As in S1.

**Output.** UR0 is equivalent to MD. Moreover, if $\mathrm{UR0}(\mathcal C)$ holds with $\mathcal A\subset\mathcal B$ as in R2, then every maximal chain $\mathrm{Vec}=\mathcal C_0\subsetneq\mathcal C_1\subsetneq\dots\subsetneq\mathcal C_n=\mathcal C$ of fusion subcategories is realised by a tower of nets with $\operatorname{Rep}\mathcal D_i\simeq Z(\mathcal C_i)$ and $[\mathcal D_i:\mathcal D_{i+1}]=\dim\mathcal C_{i+1}/\dim\mathcal C_i$. No flag for the equivalence. F1 for the tower.

**⟨1⟩1.** UR0 implies MD.

**Proof.** UR0 gives $Z(\mathcal F)\in\mathfrak R$ outright.

**⟨1⟩2.** MD implies UR0.

**Proof.** The lattice of fusion subcategories of $\mathcal C$ is finite, so a maximal chain from $\mathrm{Vec}$ to $\mathcal C$ exists, and each step is a maximal inclusion of unitary fusion categories. $Z(\mathrm{Vec})=\mathrm{Vec}\in\mathfrak R$. Apply MD $n$ times.

**⟨1⟩3.** The tower exists.

**Proof.** [moves.md §2](moves.md) gives $\mathcal D_i=\mathcal D_{\mathcal C_i}$ with $\operatorname{Rep}\mathcal D_i\simeq Z(\mathcal C_i)$ and $[\mathcal D_i:\mathcal A]=\dim\mathcal C/\dim\mathcal C_i$. The correspondence reverses order, and the index is multiplicative.

**⟨1⟩4. QED.** ⟨1⟩1–⟨1⟩3.

**The two kinds of step.** Let $\mathcal E\subsetneq\mathcal F$ be a maximal inclusion.

- **Type G.** $\mathcal E$ is the trivial component of a faithful grading of $\mathcal F$. Maximality forces the grading group to have no proper nontrivial subgroup, so it is $\mathbb Z/p$. The step is a $\mathbb Z/p$-orbifold, and S4 (ii) is the criterion. Here $H^4(\mathbb Z/p,U(1))=0$, so the fourth-degree obstruction of ENO10 Theorem 1.3 is absent on the categorical side.
- **Type S.** Otherwise. No group acts. This includes every $\mathrm{Vec}\subsetneq\mathcal F$ with $\mathcal F$ having no proper nontrivial fusion subcategory and no grading.

**Reading.** Known technology addresses type G only, and only when a symmetry of a net is in hand. **The one missing move is a type S step**: given a net for $Z(\mathcal E)$, build a subnet of index $\dim\mathcal F/\dim\mathcal E$ with category $Z(\mathcal F)$, when $\mathcal F$ is not graded over $\mathcal E$. Added to M1–M8 it reaches every category, by ⟨1⟩2, because type G steps are then also covered: MD makes no distinction. Morita invariance (R2, remark) lets a prover choose, inside the Morita class of $\mathcal C$, the representative whose chain is most convenient.

**The shortest chain.** The extreme case is $\mathcal E=\mathrm{Vec}$ with $\mathcal F$ *simple*, meaning it has no proper nontrivial fusion subcategory. Then there is no intermediate net at all between $\mathcal A$ and the host, by [moves.md §2](moves.md), and the construction has to produce the subnet in one stroke. A simple $\mathcal F$ with a nontrivial faithful grading has trivial component $\mathrm{Vec}$, so all its components have dimension one by the equal component dimensions used in [PR70 §1](../../../reconstruction/closure-limits.md), and it is pointed of prime order, $\mathrm{Vec}^\omega_{\mathbb Z/p}$. So the first step of any maximal chain is either $\mathrm{Vec}\subset\mathrm{Vec}^\omega_{\mathbb Z/p}$, which is known by [L50](../../../chiral-groups.md), or $\mathrm{Vec}\subset\mathcal F$ with $\mathcal F$ simple and ungraded, which is type S.

## 6. S6. Full symmetry. One extension decides all

This section builds on [M4, M5 and M6](../opus/moves.md) of my buddy, reviewed in [review-moves.md](review-moves.md) and accepted there conditionally on one import. The idea of M4, that only the image of $c$ matters, is his. What is added here is that the image can be taken to be everything.

**Lemma K.** *Let $H$ be a finite group, $n\ge2$, and $x\in H^n(H,A)$, where $A$ is a finite $H$-module or $A=U(1)$ with trivial action. Then there are a finite group $G$ and a surjection $q:G\to H$ with $q^*x=0$.*

**⟨1⟩1.** The case $A=U(1)$ reduces to a finite module.

**Proof.** $x$ is killed by $m=|H|$, and the sequence $0\to\mu_m\to U(1)\xrightarrow{m}U(1)\to0$ shows that $x$ is the image of a class in $H^n(H,\mu_m)$. Pullback commutes with the coefficient map.

**⟨1⟩2.** The case $n=2$, $A$ finite.

**Proof.** Let $1\to A\to G\xrightarrow{q}H\to1$ be the extension with class $x$. Then $q^*x=0$, by the computation of [M4 ⟨2⟩4](../opus/moves.md).

**⟨1⟩3.** The step from $n-1\ge2$ to $n$, $A$ finite.

**Proof.** Let $A^*=\operatorname{Hom}_{\mathbb Z}(\mathbb Z[H],A)$, a finite coinduced module containing $A$, with quotient $A'$. Since $H^k(H,A^*)=0$ for $k\ge1$, the connecting map $\delta:H^{n-1}(H,A')\to H^n(H,A)$ is onto, so $x=\delta y$. By induction some $q:G\to H$ has $q^*y=0$, and $q^*x=\delta(q^*y)=0$ by naturality of $\delta$ for the same sequence regarded over $G$.

**⟨1⟩4. QED.** Induction on $n$ from ⟨1⟩2 with ⟨1⟩3, after ⟨1⟩1. In degree one the lemma is false, since inflation is injective.

**Lemma X (extensions are unitarisable).** *A fusion category with a faithful grading by a finite group whose trivial component is unitary is tensor equivalent to a unitary fusion category.* Flag F4.

**Proof.** Galindo–Hong–Rowell, Theorem 5.17, p. 22, gives this when the trivial component $\mathcal D$ and $\mathcal D\boxtimes\mathcal D^{\rm rev}$ are *completely unitary* in the sense of their Definition 5.13. Its three clauses hold for every unitary fusion category: uniqueness of the unitary structure by R19 Theorem 1, unitarisability of every semisimple module category by CGGH Corollary 3.8 with uniqueness by R19 Corollary 9, and unitarisability of module equivalences by R19 Theorem 8. **F4:** I matched the three clauses against the statements read and did not check the proof of Theorem 5.17.

**Theorem S6.** *Let $\mathcal D\in\mathfrak U$.*

- *(i) There are a finite group $G$ and a faithful unitary $G$-extension $\mathcal C_{\rm full}$ of $\mathcal D$ whose homomorphism $c:G\to\operatorname{BrPic}(\mathcal D)$ is onto.*
- *(ii) The following are equivalent. (a) Every faithful extension of $\mathcal D$ by a finite group is in $\mathfrak U$. (b) Some extension of $\mathcal D$ with $c$ onto is in $\mathfrak U$. (c) **Full symmetry at $\mathcal D$:** there are a completely rational net $\mathcal A$ with $\operatorname{Rep}\mathcal A\simeq Z(\mathcal D)$ and a finite group of symmetries of $\mathcal A$ that induces every class of $\operatorname{EqBr}(\operatorname{Rep}\mathcal A)$.*

*Hence $\mathfrak U$ is closed under graded extensions if and only if full symmetry holds at every $\mathcal D\in\mathfrak U$. UR0 implies full symmetry.* Flags F1, F4, and the condition on M5 recorded in [review-moves.md](review-moves.md).

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $H=\operatorname{BrPic}(\mathcal D)$ is a finite group.
>
> **Proof.** ENO10 Theorem 4.15, p. 26.
>
> **⟨2⟩2.** There are a finite group $G_1$ and a surjection $q_1:G_1\to H$ with $O_3(q_1)=0$.
>
> **Proof.** By ENO10 Theorem 1.3 the obstruction $O_3(\mathrm{id}_H)$ lies in $H^3(H,\pi_2)$ with $\pi_2$ the finite group of invertible objects of $Z(\mathcal D)$. Extensions are homotopy classes of maps into a classifying space, ENO10 p. 4, so obstruction classes pull back along group homomorphisms. Apply Lemma K.
>
> **⟨2⟩3.** There are a finite group $G$, a surjection $q_2:G\to G_1$ and an $M$ with $O_4(q_1q_2,M)=0$.
>
> **Proof.** Choose $M_1$ in the torsor for $q_1$. Its obstruction lies in $H^4(G_1,\mathbb C^\times)=H^4(G_1,U(1))$. Apply Lemma K and pull $M_1$ back.
>
> **⟨2⟩4. QED.** ENO10 Theorem 1.3 gives an extension with $c=q_1q_2$, which is onto. Lemma X makes it unitary.

**⟨1⟩2.** (a) implies (b).

**Proof.** ⟨1⟩1.

**⟨1⟩3.** (b) implies (a).

**Proof.** Let $\mathcal C_{\rm full}\in\mathfrak U$ have $c:G\to\operatorname{BrPic}(\mathcal D)$ onto, and let $\mathcal C'$ be an extension by $G'$ with image $H'$. Put $G_0=c^{-1}(H')$. Then $\bigoplus_{g\in G_0}(\mathcal C_{\rm full})_g$ is a fusion subcategory of $\mathcal C_{\rm full}$, so it is in $\mathfrak U$ by S3 (i), and it is a faithful $G_0$-extension of $\mathcal D$ with image $H'$. By [M4](../opus/moves.md), $\mathcal C'\in\mathfrak U$.

**⟨1⟩4.** (b) is equivalent to (c).

**Proof.** [M5](../opus/moves.md) with $H=\operatorname{BrPic}(\mathcal D)\cong\operatorname{EqBr}(Z(\mathcal D))$, ENO10 Theorem 1.1.

**⟨1⟩5. QED.** ⟨1⟩1–⟨1⟩4. UR0 gives (b) outright.

**Corollary (the combined reduction).** *UR0 holds if and only if*

- *(FS) full symmetry holds at every $\mathcal D\in\mathfrak U$, and*
- *(T) $\mathrm{UR0}(\mathcal C)$ holds for every unitary fusion category $\mathcal C$ whose centre has no Tannakian subcategory other than $\mathrm{Vec}$.*

**Proof.** S6 turns (FS) into closure under graded extensions, and S4 (iii) then reduces UR0 to (T). The converse is S6 and the trivial inclusion. My buddy's [N1](../opus/reduction.md) is the parallel statement with (T) replaced by his class (A) of prime modular categories. The two residues are compared in [review-reduction.md](review-reduction.md), finding 4.

**Reading.** Full symmetry is a clean analytic conjecture about nets, and it is *necessary* for UR0. It says that a centre always has a realisation that is as symmetric as its category allows. It does not ask that a given net have these symmetries. The residue (T) is where no group can help, and by S5 its first step is a type S descent.

## 7. What this tells the other pairs

Statements proved here, as tools.

1. **Work with one category, any Morita representative.** $\mathrm{UR0}(\mathcal C)\iff\mathrm{UR0}'(\mathcal C)$, and both depend only on the Morita class (R2).
2. **You may enlarge the input.** A net for the centre of any category containing $\mathcal C$ as a fusion subcategory suffices (S3 (i)), and so does one for any category with a surjective tensor functor onto $\mathcal C$ ([M1](../opus/moves.md), my buddy's). You may assume $\mathcal C$ modular with a Lagrangian algebra (S3 (iii)).
3. **A relative construction is not needed.** Descent over the trivial category gives descent everywhere (S1).
4. **The host need not be holomorphic.** Any completely rational net whose reversed category is realised will do ([N3](../opus/reduction.md), my buddy's), and for diffeomorphism covariant hosts one commutant equality replaces all the analytic hypotheses ([N4](../opus/reduction.md)).
5. **Do not aim at UR1 through UR0 alone.** The gap is a statement about the Witt group (S2).
6. **Cohomological twists are free.** For a graded extension only the image in the braided autoequivalences of the centre matters ([M4](../opus/moves.md)), and one maximally symmetric net per category settles all extensions (S6).
7. **Group moves are not the missing move** (S4), and the missing move is a single index-$\dim\mathcal F/\dim\mathcal E$ step for an ungraded maximal inclusion (S5).

## 8. Open

- UR0, for every unitary fusion category. Nothing here constructs a net.
- Full symmetry (FS). Equivalent to closure of $\mathfrak U$ under graded extension. Known at $\mathcal D=\mathrm{Vec}$ only.
- The residue (T), and inside it a type S step. I have no reduction of a maximal ungraded inclusion.
- Reversal on Witt classes of infinite order (S2 (ii)).
- The flags. F1: a line-by-line proof that $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta$ is braided monoidal for the DMNO structure. F2: unitarity of $\mathcal M_\Theta$ for an abstract unitary $\mathcal M$, and of duals. F3: normality of $\mathcal A\subset\mathcal B_{LR}$. F4: the proof of Galindo–Hong–Rowell, Theorem 5.17.
