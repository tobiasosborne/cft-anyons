# Definitions and conventions

*Stage 2 of the [digest](README.md). The definitions are the authors'. The labels Def-n are the reader's and are not register labels. A definition asserts nothing, so nothing here is claimed to exist.*

**Question.** Which words do the drafts share, where do two drafts use one word or letter for different things, and which convention does the digest use?

Item numbers such as 4F1 point to the stage 1 files [01](01-holomorphic-host.md) to [07](07-genus-and-arithmetic.md), first digit direction, F for Fable, O for Opus.

## 1. Nets

**Def-1. Net.** *Digest convention:* a local, irreducible, Möbius covariant net of von Neumann algebras on the circle with positive energy, unique vacuum and separable Hilbert space ([01 fable §0](../01-holomorphic-host/fable/host-calculus.md#0-conventions), [04 fable §0](../04-closure-and-reduction/fable/relations.md#0-conventions), [04 opus §0](../04-closure-and-reduction/opus/relations.md#0-conventions-and-imported-results), [05 opus](../05-correlators-and-positivity/opus/thermal-form.md#definitions)).

| Variant | Where | Difference |
|---|---|---|
| diffeomorphism covariant net | [06 fable, soliton-form](../06-extended-field-theory/fable/soliton-form.md#standing-hypotheses), hypothesis (D), and 4O7 (N4) | adds diffeomorphism covariance. Never derived from UR0 as stated |
| net on abstract intervals, *chiral net* | 06, after Bartels–Douglas–Henriques | a functor on intervals with strong additivity, split, inner covariance, vacuum axiom. Positive energy is an extra |
| net on $\mathbb R$ | [07 opus](../07-genus-and-arithmetic/opus/clifford.md), [05 opus](../05-correlators-and-positivity/opus/thermal-form.md#definitions) | C\*-algebras, no vacuum |
| topological net $\mathcal A_{\mathcal C}$ | [06 opus](../06-extended-field-theory/opus/topological-net.md) | not a net in any sense above. It fails strong additivity and is not irreducible |

**Def-2. Subnet.** *Digest convention:* covariant under the same Möbius representation (01, 04). **Conformal subnet** in [03 opus](../03-explicit-subalgebras/opus/heat-criterion.md#1-statement) contains in addition the Virasoro net of the larger net. The digest writes *subnet containing the Virasoro net* for that. [conjecture.md](../conjecture.md#1-statements) says "conformal subnet" without fixing which.

**Def-3. Completely rational, holomorphic.** Split, strongly additive and of finite $\mu$-index. Holomorphic if moreover $\mu=1$. Same in all drafts.

**Def-4. $\operatorname{Rep}\mathcal A$.** Localised transportable endomorphisms of finite dimension with the braiding of Doplicher, Haag and Roberts. Written $\operatorname{DHR}(\mathcal A)$ or $\mathcal C_{\mathcal A}$ in 01 fable, $\operatorname{Rep}_f$ in 06 (there $\operatorname{Rep}$ allows infinite sums), $\operatorname{Sect}\mathcal B$ in 05 opus for a strongly additive net without rationality.

**Def-5. Index.** $[\mathcal B:\mathcal A]$ is the inverse of the best constant with $E\ge\lambda\,\mathrm{id}$, taken as infinite if there is none (03 opus). That this is the index of Longo's theorems is the open citation F2 of the [review of RO3.1](../03-explicit-subalgebras/fable/review-heat-criterion.md).

**Def-6. Soliton.** Two usages. In 02 a normal representation of the net on the line, or an endomorphism of $\mathcal B(0,\infty)$ trivial on $\mathcal B(0,a)$. In 06 a representation of the algebras of all intervals of the circle that avoid a base point, category $T^\pm_{\mathcal A}$, all multiplicities allowed. *Digest:* "finite-index soliton" for the first, "$T_{\mathcal A}$" for the second.

**Def-7. Closed projection** (1F6). A projection $e$ with $e\Omega=\Omega$, commuting with the Möbius group, such that $\Omega$ is cyclic in $eH$ for $\mathcal B(I_0)\cap\{e\}'$.

## 2. Categories

**Def-8. Centre and orientation.** $Z(\mathcal C)$ is the Drinfeld centre, $\mathcal M^{\rm rev}$ has the inverse braiding, $\mathcal C^{\rm mp}$ the opposite product, and $Z(\mathcal C)^{\rm rev}\simeq Z(\mathcal C^{\rm mp})$. Drafts differ in whether $\mathcal C$ or $\mathcal C^{\rm mp}$ comes out (4O1, 6F4, [05 fable §1](../05-correlators-and-positivity/fable/formulation.md#1-definitions)). For all categories at once this changes nothing. For a single category it does. *Digest:* the convention of 04, $Z(\mathcal C)_{I(1)}\simeq\mathcal C$ with right modules.

**Def-9. Algebra words.** *Connected étale algebra* (algebraic) and *commutative haploid Q-system* (unitary) are claimed to be the same thing in a unitary braided fusion category (4F1). *Lagrangian* means $\operatorname{FPdim}(A)^2=\operatorname{FPdim}\mathcal M$, equivalently $\mathcal M_A^0\simeq\mathrm{Vec}$. $\mathcal M_A$ is the fusion category of modules, $\mathcal M_A^0$ the braided category of local modules. $L_{\mathcal C}=I(1)$ is the canonical Lagrangian algebra of $Z(\mathcal C)$. In 05 fable a *commutative C\*-Frobenius algebra* need not be normalised.

**Def-10. Domination.** $\mathcal E\trianglerighteq\mathcal D$ if $Z(\mathcal D)\simeq Z(\mathcal E)_K^0$ for a connected étale $K$ (4O2). Equivalently $\mathcal D$ is Morita equivalent to a fusion subcategory of a category Morita equivalent to $\mathcal E$. The preorder $\preceq$ of 1F5 is generated by Morita equivalence, subcategories and surjective images. By 4O2 (b), (c) the two agree up to direction. *Digest:* $\trianglerighteq$.

**Def-11. Witt words.** $\mathcal M$ and $\mathcal N$ are Witt equivalent if $\mathcal M\boxtimes Z(\mathcal C_1)\simeq\mathcal N\boxtimes Z(\mathcal C_2)$. *Unitary* Witt equivalence asks for unitary $\mathcal C_i$, and is claimed to be the same relation on unitary categories (4F5). *Completely anisotropic* means without nontrivial connected étale algebra.

**Def-12. Anti-Tannakian residue.** (T), categories whose *centre* has no nontrivial Tannakian subcategory (4F15). (A), *prime unitary modular* categories without Tannakian subcategory whose invertible objects are $\mathrm{Vec}$ or $\mathrm{sVec}$ (4O6). They are different classes.

## 3. Forms of the conjecture

**Def-13.** $\mathrm{UR0}(\mathcal C)$, $\mathrm{UR0}'(\mathcal C)$, $\mathrm{UR1}(\mathcal M)$ are the statements of [conjecture.md §1](../conjecture.md#1-statements) for one category (04 fable). UR0, UR0′, UR1 are the statements for all.

**Def-14. Host, acting category** (1F1). A host of $\mathcal C$ is a pair $\mathcal A\subset\mathcal B$ with $\mathcal B$ holomorphic, finite index, and $\operatorname{Mod}(\Theta)\simeq\mathcal C$ for its Q-system $\Theta$. $\operatorname{Mod}(\Theta)$ is the acting category. In 03 and 07 "host" means the net $\mathcal B$ alone. In 4O7 a *host with mirror* is any completely rational $\mathcal B$ with $(\operatorname{Rep}\mathcal B)^{\rm rev}$ realised.

**Def-15. Classes of realised categories.** *Digest letters:* $\mathfrak U$ is the class of fusion categories $\mathcal C$ whose centre is $\operatorname{Rep}$ of a completely rational net. $\mathfrak R$ is the class of unitary *modular* categories that are $\operatorname{Rep}$ of a completely rational net. So UR0 says that $\mathfrak U$ is everything unitary, UR1 that $\mathfrak R$ is everything unitary modular, and $\mathcal C\in\mathfrak U\iff Z(\mathcal C)\in\mathfrak R$.

**Def-16. Mirror.** A completely rational net $\mathcal A'$ with $\operatorname{Rep}\mathcal A'\simeq(\operatorname{Rep}\mathcal A)^{\rm rev}$ (04). In 1O3 *mirror algebra* means the right-handed algebra of a free model, which is unrelated.

**Def-17. Lift of symmetries, full symmetry.** (SL), for every finite image $H\subset\operatorname{Aut}^{br}Z(\mathcal D)$ of a graded extension of $\mathcal D\in\mathfrak U$ there is a net for $Z(\mathcal D)$ with a finite symmetry group acting with image $H$ (4O5). (FS), for every $\mathcal D\in\mathfrak U$ some net for $Z(\mathcal D)$ has a finite symmetry group inducing *every* braided autoequivalence (4F15).

**Def-18. One maximal step (X).** If $\mathcal E\subsetneq\mathcal F$ is a maximal fusion subcategory and $\mathcal E\in\mathfrak U$, then $\mathcal F\in\mathfrak U$ (4O8, called *minimal descent* in 4F14, where steps are of type G, graded by $\mathbb Z/p$, or type S, ungraded).

**Def-19. Class $\mathscr G$ and Conjecture L** (3F3). $\mathscr G$ is the smallest class of unitary vertex algebras containing lattice vertex algebras and closed under tensor products, unitary extensions and rational cosets. $\mathscr U_{\rm lat}$ is the class of categories that act on some $V_L$ (3F7).

## 4. Data on one Hilbert space

**Def-20. Half-sided modular (hsm) inclusion.** $(N\subset M,\Omega)$ with $\sigma^M_{-t}(N)\subset N$ for $t\ge0$. *Standard* if $\Omega$ is cyclic for $N'\cap M$ as well. Signs follow Guido, Longo and Wiesbrock in all drafts.

**Def-21. S-structure for $\mathcal C$** (2F1). $(N\subset M\supset P,\Omega)$ with (S1) to (S5). $P$ is the fixed-point algebra of the half-line. **Local vacuum** (2O1). $(N\subset M\supset M_1,\Omega)$ with (V1) to (V3). *Letters cross:* the $N$ of an S-structure is the $M_1$ of a local vacuum, the $P$ is the $N$. The digest uses $P\subset M$ for the inclusion of finite index.

**Def-22. Levels L0, L1, L2** (2F7) of a realisation of $\mathcal C$ in $\operatorname{End}(M)$: abstract, by finite-index solitons, by a finite-index subnet.

**Def-23. Geometric position, half-sided** (06 fable, proposed). A representation $\pi$ of $T$ on $\operatorname{Bim}(S)$ such that the Connes class splits as $\delta_t\cong\pi(k_t)\boxtimes k'_{-t}$ with invertible $k_t\in T$, $k'_t\in T'$, $\pi(k_t)\notin T'$.

## 5. Functionals

**Def-24. Correlator system** (5F1). $W_n\colon\mathcal S(\mathbb R^n)\to\operatorname{Hom}(X^n,1)$ with (P) positivity over every $\beta$, (B) braided locality, (S) translation invariance and spectrum, (C) scale covariance, (V) unique vacuum in every sector. **Braided vacuum functional** (1O5). The same with (P) positivity, (C) covariance *and* positive energy, (B) braided locality, (N) neutral clustering, (S) *strong clustering*.

> The letters (S) and (C) differ. *Digest:* the names of 5F1, and "strong clustering" written out. Strong clustering for 1O5 and (V) for 5F1 play the same role. No draft proves that they are equivalent.

**Def-25. Charged vacuum** (7O4). A translation invariant state on the neutral net $\mathfrak A$ with positive energy in all charged sectors.

**Def-26. Shift system, thermal functional** (5O1). A local net of C\*-algebras on $\mathbb R$ with a geometric shift, no continuity assumed. A thermal functional is a KMS state for the shift at strip width one. *Admissible* if its GNS algebra is a factor other than $\mathbb C$ on a separable space.

**Def-27. $\mathcal M$-charged shift system, $\mathfrak U(\mathcal M)$, regular** (5O3). (U1) to (U5) impose fusion isometries, charge transporters, localisation and braiding. $\mathfrak U(\mathcal M)$ is the universal C\*-algebra. Regular means admissible, with a normality condition (N) for the charges and strongly continuous transporters. *Weak realisation* of $\mathcal M$, a strongly additive net with $\mathcal M$ as a full braided subcategory of its dilation covariant sectors. $\mathcal K(\kappa)$ is the set of regular thermal functionals with moduli of continuity $\kappa$ (5O7).

**Def-28. Input of the Clifford net** (7O1). A unitary braided fusion category, an object $z$ with a standard self-conjugate structure $r$ and $c_{z,z}r=-r$ (*Fermi condition*). $\mathfrak A$ is the net of neutral words.

**Def-29. Statement N** (7F1). For every unitary modular $\mathcal M$ there is $c_0$ such that every $c\ge c_0$ with $e^{2\pi ic/8}$ equal to the normalised Gauss sum occurs as the central charge of a net realising $\mathcal M$.

## 6. Letters that collide

| Letter | Meanings | Digest |
|---|---|---|
| $\mathfrak R$ | realised modular categories (04 fable), realised fusion categories (04 opus) | the first |
| $\mathfrak U$ | realised fusion categories (01 and 04 fable), universal algebra $\mathfrak U(\mathcal M)$ (05 opus) | both, told apart by the argument |
| Theorem E | 1F3, 2O1, 5O4 | always with the item number |
| Theorem F | 1O3, 2O2, 4O9 | always with the item number |
| Theorem M, M1–M8 | 1F4, 3F1, moves of 4F7 and of 4O2 to 4O5, numbered differently | item number |
| Theorem S, S1–S6 | 2F2, 2O5, 4F10 to 4F15, 5F4 to 5F6, 6O1, 6O2 | item number |
| Theorem T | 1O5, 5O2, 6O3 | item number |
| N1, N2, N3 | moves (04 fable), reductions (04 opus), no-go (06 fable), chain (07 fable) | item number |
| (S), (C), (N) | see Def-24. (N) is neutral clustering in 1O5, normality in 5O3, naturality in 7O2 | written out |
| F1, F2 | flags of 04, objections in the reviews of 01 and 03, results of 05 and 06 | "flag F1 of 04" |
| $N\subset M$ | half-sided inclusion (2F1), finite-index inclusion (2O1) | $P\subset M$ for finite index |
