# What has to be proved for the full conjecture?

*29 December 2026, by Claude Opus 5.6. Proposed. No signed review yet.*

**Question.** What is the weakest statement equivalent to UR0, and to UR1?

**Answer.** Three independent weakenings.

1. *Of the input.* UR0 holds iff symmetries lift (SL) and UR0 holds for prime modular categories with no Tannakian subcategory and with at most one nontrivial invertible object, a fermion (N1). UR1 needs in addition one realisation of each prime completely anisotropic category (N2).
2. *Of the host.* The net on which $\mathcal C$ acts need not be holomorphic. Any completely rational net with a mirror will do, and $\mathcal C$ need only be part of the action (N3).
3. *Of the analysis.* For diffeomorphism covariant nets, the split property, strong additivity and rationality are consequences of one commutant equality for one pair of intervals (N4).

Conventions, X1–X10 and Lemma 0 are in [relations.md](relations.md#0-conventions-and-imported-results). Y1–Y10, M1–M6 and (SL) are in [moves.md](moves.md). Further imports, read on 29 December 2026.

| Label | Statement used | Source |
|---|---|---|
| Z1 | A non-degenerate braided fusion category is a product of prime non-degenerate ones. A non-degenerate subcategory $\mathcal K\subset\mathcal M$ splits off, $\mathcal M\simeq\mathcal K\boxtimes\mathcal K'$. | [DMNO, Prop. 2.2 p. 4](https://arxiv.org/pdf/1009.2117#page=4), [ENO, Thm 2.4 p. 6](https://arxiv.org/pdf/0809.3031#page=6) |
| Z2 | A symmetric fusion category without nontrivial Tannakian subcategory is $\mathrm{Vec}$ or $\mathrm{sVec}$. | [DMNO, Def. 3.25 p. 14](https://arxiv.org/pdf/1009.2117#page=14) |
| Z3 | A pointed braided fusion category with Müger centre $\mathrm{sVec}$ is $\mathrm{sVec}\boxtimes\mathcal K_0$ with $\mathcal K_0$ non-degenerate. | [ENO, Prop. 2.6(ii) p. 6](https://arxiv.org/pdf/0809.3031#page=6) |
| Z4 | Let $\operatorname{Rep}(G)\subset\mathcal M$ be Tannakian and $\mathcal M_G$ the de-equivariantisation. It is $G$-graded, $\mathcal M\simeq(\mathcal M_G)^G$, the trivial component is $\mathcal M^0_{\operatorname{Fun}G}$, and if $\mathcal M$ is non-degenerate the grading is faithful and the trivial component is non-degenerate. | [DGNO, Prop. 4.56 p. 54](https://arxiv.org/pdf/0906.0620#page=54), [DMNO, Example 3.14 p. 11](https://arxiv.org/pdf/1009.2117#page=11) |
| Z5 | $\mathcal K^G$ is Morita equivalent to $\mathcal K\rtimes G$. | [ENO, Prop. 2.2 p. 5](https://arxiv.org/pdf/0809.3031#page=5) |
| Z6 | Each Witt class contains a completely anisotropic category, meaning one whose only connected étale algebra is $1$. It is $\mathcal M_A^0$ for a maximal connected étale $A$. | [DMNO, Thm 5.13 with proof, p. 23](https://arxiv.org/pdf/1009.2117#page=23) |
| Z7 | A diffeomorphism covariant net on the circle has the split property. | [Morinelli–Tanimoto–Weiner, Thm 5.4 p. 21](https://arxiv.org/pdf/1609.02196#page=21) |
| Z8 | Let $\mathcal A$ be a diffeomorphism covariant split net. If $\mu_{\mathcal A}<\infty$, then $\mathcal A$ is completely rational. It has no nontrivial representation iff $\mathcal A(E)'=\mathcal A(E')$ for some two-interval $E$. | [Longo–Xu, Thm 5.3 p. 24, Cor. 7.3 p. 31](https://arxiv.org/pdf/math/0309366#page=31) |

## 1. Reduction of the input

**(A)** *$\mathcal N\boxtimes\mathcal N^{rev}$ is realised for every unitary modular category $\mathcal N$ that is prime, contains no nontrivial Tannakian subcategory, and whose invertible objects form $\mathrm{Vec}$ or $\mathrm{sVec}$.*

**Theorem N1.** *UR0 holds iff (SL) and (A) hold.*

**⟨1⟩1.** UR0 implies (SL) and (A).
**Proof.** (A) is UR0 for the fusion category $\mathcal N$, by X2. For (SL), the extension $\mathcal C$ in its hypothesis lies in $\mathfrak R$, and M5 (i)⇒(ii) gives the net. If the extension is not known to be unitarisable, replace it by a unitary one with the same image where it exists. See the scope note below.

**⟨1⟩2.** Assume (SL) and (A). Then every unitary modular category $\mathcal M$ lies in $\mathfrak R$ as a fusion category.

> **⟨2⟩1.** Induct on the integer $n\ge0$ with $4^n\le\dim\mathcal M<4^{n+1}$. By Z1 and M1(d) it suffices to treat prime $\mathcal M$ of dimension below $4^{n+1}$, given the claim for all categories of dimension below $4^n$.
> **Proof.** The prime factors have dimension at least $1$ and at most $\dim\mathcal M$. They are unitary as full subcategories.
>
> **⟨2⟩2.** Case 1, $\mathcal M$ has a nontrivial Tannakian subcategory $\operatorname{Rep}(G)$. Then $\mathcal M\in\mathfrak R$.
> > **⟨3⟩1.** $\mathcal N=\mathcal M^0_{\operatorname{Fun}G}$ is unitary modular with $\dim\mathcal N=\dim\mathcal M/|G|^2<4^n$, so $\mathcal N\in\mathfrak R$.
> > **Proof.** X4 and X5 make $\operatorname{Fun}G$ a Q-system, and its local modules are unitary modular as in [relations.md](relations.md#5-ur1-is-ur0-together-with-one-member-of-each-witt-class) R5 ⟨1⟩2 ⟨2⟩1 with X8 or [Bischoff, Prop. 2.2 p. 5](https://arxiv.org/pdf/1506.02606#page=5). The dimension is Z4. Since $|G|\ge2$ the induction applies. If $n=0$ this case is empty, because $\dim\mathcal N\ge1$ forces $\dim\mathcal M\ge4$.
> >
> > **⟨3⟩2.** $\mathcal M_G$ is a faithful $G$-extension of $\mathcal N$, and $\mathcal M_G\rtimes G$ is a faithful $G$-extension of $\mathcal M_G$. **Proof.** Z4 and the definition of the crossed product.
> >
> > **⟨3⟩3. QED.** By (SL) and M6, $\mathfrak R$ is closed under faithful finite group extensions. So $\mathcal M_G\in\mathfrak R$ and then $\mathcal M_G\rtimes G\in\mathfrak R$. The latter is Morita equivalent to $(\mathcal M_G)^G\simeq\mathcal M$ by Z5 and Z4. Use M1(b).
>
> **⟨2⟩3.** Case 2, $\mathcal M$ has no nontrivial Tannakian subcategory. Then its pointed part $\mathcal M_{pt}$ is $\mathcal M$, $\mathrm{Vec}$ or $\mathrm{sVec}$.
> **Proof.** The Müger centre of $\mathcal M_{pt}$ is $\mathrm{Vec}$ or $\mathrm{sVec}$ by Z2. If it is $\mathrm{Vec}$, then $\mathcal M_{pt}$ splits off by Z1 and primeness gives $\mathrm{Vec}$ or $\mathcal M$. If it is $\mathrm{sVec}$, then $\mathcal M_{pt}=\mathrm{sVec}\boxtimes\mathcal K_0$ by Z3, where $\mathcal K_0$ splits off $\mathcal M$. Since $\mathcal K_0\subsetneq\mathcal M_{pt}\subseteq\mathcal M$, primeness gives $\mathcal K_0=\mathrm{Vec}$.
>
> **⟨2⟩4. QED.** In case 2 with $\mathcal M_{pt}=\mathcal M$, the fusion category $\mathcal M$ is some $\mathrm{Vec}_A^\omega$ and lies in $\mathfrak R$ by Y10. Otherwise use (A).

**⟨1⟩3. QED.** ⟨1⟩2 is the right side of M3, which gives UR0.

*Scope.* (SL) speaks of images of extensions of $\mathcal D$ by fusion categories. In ⟨1⟩2 only the extensions $\mathcal M_G$ and $\mathcal M_G\rtimes G$ occur. They are unitary, as module and crossed product categories of unitary data. So N1 holds with (SL) restricted to images of unitary extensions, and in that form ⟨1⟩1 needs no further remark. I use (SL) in this restricted form from here on.

**Theorem N2.** *UR1 holds iff (SL), (A) and the following hold.*
**(B)** *Every prime completely anisotropic unitary modular category is realised.*

**⟨1⟩1.** UR1 implies all three. **Proof.** UR1 implies UR0 by [relations.md §1](relations.md#1-ur1-implies-ur0). Use N1. (B) is a case of UR1.

**⟨1⟩2.** The three statements give UR0 and a realised member in every unitary Witt class.
**Proof.** N1 gives UR0. A unitary Witt class has a member $\mathcal K=\mathcal M^0_A$ that is completely anisotropic, by Z6, and unitary as in N1 ⟨3⟩1. Each prime factor of $\mathcal K$ is completely anisotropic, since an étale algebra of a factor is one of $\mathcal K$. By (B) and X9 $\mathcal K$ is realised.

**⟨1⟩3. QED.** R5(b).

## 2. Reduction of the host

**Theorem N3.** *Let $\mathcal A\subset\mathcal B$ be a finite-index inclusion of completely rational nets with Q-system $\Theta$, and suppose that $\mathcal B$ has a mirror. Then every fusion category dominated by $(\operatorname{Rep}\mathcal A)_\Theta$ is in $\mathfrak R$. Hence UR0 holds iff every unitary fusion category is a fusion subcategory of $(\operatorname{Rep}\mathcal A)_\Theta$ for some such pair.*

**⟨1⟩1.** $Z((\operatorname{Rep}\mathcal A)_\Theta)\simeq\operatorname{Rep}\mathcal A\boxtimes(\operatorname{Rep}\mathcal B)^{rev}$. **Proof.** X2 and X8.

**⟨1⟩2.** This category is realised by $\mathcal A\otimes\mathcal B^\sharp$, where $\mathcal B^\sharp$ is a mirror of $\mathcal B$. **Proof.** X9.

**⟨1⟩3. QED.** The first claim is M1(a). The second follows, taking for UR0 ⇒ the holomorphic $\mathcal B$ of R2, which is its own mirror.

*Use.* A prover who finds an action of $\mathcal C$ on a lattice net, or on any net embedded normally and co-finitely in a holomorphic one, is done. No holomorphic extension has to be found first.

## 3. Reduction of the analysis

**Theorem N4.** *Let $\mathcal B$ be a diffeomorphism covariant local net on the circle with $\mathcal B(E)'=\mathcal B(E')$ for one two-interval $E$. Let $\mathcal A\subset\mathcal B$ be a finite-index conformal subnet whose Q-system has module category $\mathcal C$. Then $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$ and $\mathcal A$ is completely rational. No split property, strong additivity or rationality has to be assumed.*

**⟨1⟩1.** $\mathcal B$ is split and has $\mu_{\mathcal B}=1$. **Proof.** Z7. The hypothesis says that the two-interval index is one.

**⟨1⟩2.** $\mathcal B$ is completely rational and holomorphic. **Proof.** Z8.

**⟨1⟩3. QED.** X8 makes $\mathcal A$ completely rational, and R2 (b)⇒(a) gives the claim. The module category is formed in $\operatorname{Rep}\mathcal A$, which is defined for any net.

## 4. The missing move

By M5 and N1 the known moves reach every category once two things are added, a lift of symmetries and the primes of (A). Both are instances of one move.

> **(X)** *If $\mathcal D\in\mathfrak R$ and $\mathcal D\subset\mathcal C$ is a maximal proper fusion subcategory of a unitary fusion category, then $\mathcal C\in\mathfrak R$.*

**Proposition N5.** *UR0 holds iff (X) holds.*

**⟨1⟩1. QED.** UR0 gives $\mathcal C\in\mathfrak R$ outright. Conversely every unitary fusion category has a finite chain $\mathrm{Vec}=\mathcal D_0\subset\dots\subset\mathcal D_k=\mathcal C$ with each step maximal, since there are finitely many simple objects. $\mathrm{Vec}\in\mathfrak R$ by the trivial net.

(X) does not say that the net for $\mathcal C$ has to come from the given net for $\mathcal D$. A strong form would. Let $\mathcal D$ act on a holomorphic $\mathcal B$. One then asks for a subnet of $\mathcal B^{\mathcal D}$ of index $\dim\mathcal C/\dim\mathcal D$ with no net in between. If $\mathcal C$ is graded over $\mathcal D$ this is an orbifold by a simple group. In general it is an orbifold by a double coset hypergroup in the sense of [Bischoff, Thm 5.16 p. 31](https://arxiv.org/pdf/1608.00253#page=31). The strong form fails for some nets even when $\mathcal D=\mathrm{Vec}$, since the action of a given category depends on the net and not on its representation category, [Bischoff, p. 4](https://arxiv.org/pdf/1608.00253#page=4).

**Where N1 stops.** The primes of (A) may still have connected étale algebras, only none from a group. So (X) for non-group steps inside a prime category is not removed by N1. For a category $\mathcal N$ with no étale algebra at all no smaller input is visible, and any construction must start from the category itself.
