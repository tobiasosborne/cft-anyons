# Can we recover both chiral extensions and the part coupled across the rays?

*18 December 2026. R67, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** The product of the stress nets has finite index in the physical theory. How can we distinguish extensions acting independently on one ray from fields needing both rays?

**Idea.** Contract just one ray by Möbius transformations. The weak limit on the vacuum projects onto the states invariant on that ray. This identifies the vacuum spaces of the two chiral nets. After including them, the remaining coupling is a matching of two fusion subcategories.

## 1. The chiral nets on the physical space

**Inputs.** Take [R63.2](uniform-conformal.md), [R64](virasoro-content.md) and [R65.1](time-zero-index.md). Use the physical vacuum net $\mathcal B$ on the cylinder, its two lifted Möbius actions $U_\pm$, vacuum $\Omega$ and generators $L^\pm_0$. Write $A=\operatorname{Vir}_{c_h}$ with chiral index $\mu$. For proper lifted light intervals $I,J$ put
$$
     C_+(I)=\mathcal B(I\times J)\cap U_-' ,\qquad
     C_-(J)=\mathcal B(I\times J)\cap U_+' ,
$$
where primes denote commutation with the entire indicated group. Use [Carpi, §2.1, pp. 3–5](https://arxiv.org/pdf/math/0306425#page=4) for the Möbius net axioms and interval duality and [Bischoff, Kawahigashi and Longo (BKL), Proposition 6.4, pp. 33–34](https://arxiv.org/pdf/1410.8848#page=33) for finite-index chiral extensions.

**Output R67.1.** Each algebra is independent of the unused interval, and the two families commute. On the closures of their vacuum orbits they are completely rational chiral Möbius nets $A_\pm$ on the circle, extending $A$ irreducibly with finite indices $q_\pm$. These closures are $\ker L_0^\mp$. The algebras on the original physical space give faithful locally normal representations of $A_\pm$. If $b^1_{ij}$ is the multiplicity matrix of R64.1 with vacuum label $0$, then
$$
       q_+=\sum_i b^1_{i0}d_i^{\rm Vir},\qquad
       q_-=\sum_j b^1_{0j}d_j^{\rm Vir}.                               \tag{1}
$$

**⟨1⟩1.** The definitions give commuting families on the circle with covariance and locality separately on each ray. They contain their respective stress nets.

**Proof.** Möbius lifts on the unused ray take its interval to any other and fix the algebra pointwise. The deck relation for $(2\pi,-2\pi)$ then removes a whole turn of the used interval. Covariance and isotony follow from [R34.2](cup-conformal.md). For disjoint same-ray intervals choose disjoint opposite-ray intervals in reverse order, with the two boxes spacelike. To commute the two families for arbitrary $I,J$, choose the unused minus interval just after $J$ and the unused plus interval just after $I$ in the respective lifted coordinates, with each pair fitting inside one turn. Apply locality. Local stress flows belong to the boxes by R34.1–2 and commute with the other Möbius group by the commuting Virasoro actions.

**⟨1⟩2.** For every $I$ the closure of $C_+(I)\Omega$ equals the invariant space of $U_-$, which equals $\ker L_0^-$.

> **⟨2⟩1.** There are minus-ray contractions $g_n$ with $g_n J\subset J$ and $U_-(g_n)$ converging weakly to the projection $P_-$ onto the invariant space.
>
> **Proof.** Conjugate the dilations of [R37.1 step 2](conformal-refinement.md) to a chart in which $J$ is centred. That proof on the minus ray alone puts every weak cluster vector in the invariant subspace and preserves its coefficients there. In the finite sum R64.1 the zero eigenspace on this ray is the sum of its vacuum lines with their multiplicity spaces, fixed by the Möbius group. The reverse inclusion follows from rotations.
>
> **⟨2⟩2.** For $X\in\mathcal B(I\times J)$ one has $P_-X\Omega\in C_+(I)\Omega$.
>
> **Proof.** A weak cluster point $Y$ of $U_-(g_n)XU_-(g_n)^*$ belongs to the same box and satisfies $Y\Omega=P_-X\Omega$. For every minus-ray motion sufficiently near the identity, $Y$ and its conjugate belong to a common slightly larger box and have the same vacuum value. Separation by R63.2 and [A66.3](arc-cyclicity.md) gives equality. Connectedness gives invariance under the group.
>
> **⟨2⟩QED.** The full box acts cyclically. Project its dense orbit using ⟨2⟩2. The opposite inclusion is by invariance.

**⟨1⟩3.** Restriction to this invariant space defines the claimed positive-ray Möbius net, with finite-index Virasoro inclusion.

**Proof.** The subspace reduces each algebra and restriction is faithful by separation in the box. A faithful normal isomorphism onto the image has normal inverse. The plus action has positive energy there and period $2\pi$ by the physical deck relation. Its only invariant vectors are multiples of $\Omega$ by the simple joint ground. Use steps 1–2 and the cited Möbius net properties. The Virasoro vacuum restriction has multiplicities $b^1_{i0}$ by R64.1. Its local inclusion is irreducible by the argument of R65.1 step 1 on this ray alone, using strong additivity of $A$ and the simple ground. The two complementary inclusions have equal index by covariance and commutant invariance, with product the square of the dimension of that restriction by R65.1 steps 2–3 on a single ray. This proves the first formula in (1). BKL Proposition 6.4 gives complete rationality.

**⟨1⟩QED.** Repeat steps 2–3 exchanging the two rays. Step 1 gives the joint commutation and the inverse restrictions of step 3 give the represented nets.

## 2. Coupling after the chiral extensions

**Inputs.** Keep §1. Write $\mathcal D=\dim\mathcal C$ and let $\mathcal V_\pm$ be the DHR categories of $A_\pm$. Use the finite extension correspondence of [BKL §6.1, p. 33](https://arxiv.org/pdf/1410.8848#page=33), the vacuum restriction and locality description in [Bischoff, Kawahigashi, Longo and Rehren (BKLR), §§5.2.1–2, pp. 77–79](https://arxiv.org/pdf/1407.4793#page=78) and [Davydov, Nikshych and Ostrik (DNO), Lemma 3.5 and Theorem 3.6, pp. 12–13](https://arxiv.org/pdf/1109.5558#page=12). The ordering of the first ray is spatially increasing and the second decreasing.

**Output R67.2.** The physical vacuum restricts to $A_+\otimes A_-$ as
$$
       \bigoplus_{a\in\operatorname{Irr}\mathcal F_+}
                          a^*\boxtimes\varphi(a),\qquad
              \dim\mathcal F_+=\dim\mathcal F_-=
                           \frac{\mu}{\mathcal D q_+ q_-},             \tag{2}
$$
where $\mathcal F_\pm\subseteq\mathcal V_\pm$ are full fusion subcategories and $\varphi:\mathcal F_+\to\mathcal F_-$ is a braided equivalence. Here $a^*$ denotes a dual label. Neither subcategory need be the whole chiral category.

**⟨1⟩1.** The two extended chiral actions decompose jointly as a finite sum of products of finite-dimensional DHR sectors.

> **⟨2⟩1.** A representation of either extension on a separable space whose Virasoro restriction is a finite sum of irreducibles, and which is normal on intervals, is such a finite sum of DHR sectors of the extension.
>
> **Proof.** Its global commutant is contained in the finite-dimensional commutant of the Virasoro restriction. Split by minimal projections. Each summand is localisable in every arc. In fact on the complementary interval its action and the vacuum action are unitarily equivalent by the comparison in [A69.3 steps 1–2](charge-unitaries.md). The joint normal action there is a factor, and both commutant corners are properly infinite since each contains the image of the infinite interval factor inside the arc. On the line this gives DHR localisation by strong additivity, as in [KLM, Proposition 50 and Corollary 51, pp. 38–39](https://arxiv.org/pdf/math/9903104v2#page=38). Its dimension is finite. Insert the represented extension algebra and its complementary commutant into the inclusion from the represented Virasoro algebra to the commutant of the opposite Virasoro algebra. The outer index is finite by R65.1 step 2 on one ray. The middle index is the square of the localised dimension by duality.
>
> **⟨2⟩2.** The plus action is a finite list of sectors with possibly infinite multiplicities.
>
> **Proof.** Decompose first by the minus Virasoro action in R64.1. By §1 the plus action commutes with that entire action, so it acts on the multiplicity spaces of the finitely many distinct minus sectors. On each, the plus Virasoro restriction has finite multiplicities. Apply ⟨2⟩1.
>
> **⟨2⟩QED.** Decompose now by the irreducible plus sectors of ⟨2⟩2. The minus action is on their multiplicity spaces. There the minus Virasoro multiplicities are finite, since each plus sector occurring contains some plus Virasoro summand and R64.1 gives finite joint multiplicities. Apply ⟨2⟩1 again. The two commuting actions thus represent the spatial tensor products normally on all boxes.

**⟨1⟩2.** The only summand of step 1 with either label the vacuum is the vacuum pair, once.

**Proof.** For each minus vacuum copy, its vacuum line gives a copy of the corresponding plus sector in $\ker L^-_0$ since the local minus stress exponentials act by that chiral representation. The identification of the rotation generator follows from local flows by the core argument of R65.1 step 1, or by R64.1 on that Virasoro restriction. The plus action on this space is the irreducible vacuum action of §1. It is generated by $\Omega$. The same argument applies with the signs exchanged. To see the vacuum pair directly, the plus and minus global vacuum subspaces generated from $\Omega$ are those of §1. On either one the fixed chiral action is irreducible, and the projection onto that subspace commutes with it. In the decomposition of step 1 this places $\Omega$ in the vacuum isotypic subspace of each chiral action, hence in their intersection. The preceding multiplicity bound gives the claim.

**⟨1⟩3.** The physical net is an irreducible finite-index local extension of the two chiral nets. Its restricted vacuum object is a connected commutative Q-system of dimension $\mu/(\mathcal D q_+q_-)$.

**Proof.** On time-zero diamonds the spatial product representation of step 1 lies between the Virasoro product and the physical factor by §1. Irreducibility follows from R65.1. The lower index is $q_+q_-$ by the tensor product of the two inclusions, and the total is $\mu/\mathcal D$ by R64.2 and R65.1. Use multiplicativity. The same holds for all diamonds by Möbius covariance. The patch inclusion therefore has the local extension correspondence cited in the inputs. Its vacuum object is the restriction by BKLR p. 78. The DHR product braiding uses the opposite order on the second ray as in BKLR §5.2.2, giving $\mathcal V_+\boxtimes\mathcal V_-^{\rm rev}$, up to simultaneous reversal. The dimension equals the index also by R65.1 steps 2–3 applied to this product.

**⟨1⟩QED.** By step 2, the intersections of the connected étale algebra in step 3 with either single chiral category are both the unit. DNO Theorem 3.6 with both one-sided algebras trivial gives the decomposition in (2). The simple dimensions of the two categories matched by the equivalence agree. Sum their products and use step 3.

**Scope.** This recovers the part coupled across the two rays from the actual physical net. It imposes no maximality hypothesis and uses no proposed character expression for the lattice.
