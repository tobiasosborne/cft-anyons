# Conjectures and open questions

*Stage 2 of the [digest](README.md). Every statement here is open. "Implies" in the tables means that a draft claims the implication, with the item that claims it. Labels Conj-n are the reader's.*

**Question.** Which open statements do the drafts leave, in their sharpest form, and which would give which?

## 1. The conjecture and its equivalents

| | Statement | Where | Relation claimed |
|---|---|---|---|
| **Conj-1** | **UR0.** The centre of every unitary fusion category is $\operatorname{Rep}$ of a completely rational net. | [conjecture](../conjecture.md#1-statements) | ⇔ UR0′ category by category (Res-1) |
| **Conj-2** | **Prime doubles.** $\mathcal M\boxtimes\mathcal M^{\rm rev}$ is realised for every prime unitary modular $\mathcal M$. | 7F4, 4O3, 1F5 | ⇔ UR0 (Res-8). The smallest input set reached without a second condition |
| **Conj-3** | **Domination.** Every unitary fusion category is dominated by a realised one. | 4O2, 1F5 | ⇔ UR0 (Res-7) |
| **Conj-4** | **One step (X).** If $\mathcal E\subsetneq\mathcal F$ is maximal and $\mathcal E\in\mathfrak U$, then $\mathcal F\in\mathfrak U$. | 4O8, 4F14 | ⇔ UR0 (Res-13) |
| **Conj-5** | **Descent.** If $\mathcal N$ is realised and $\mathcal N\simeq\mathcal M_A^0$ with $A$ connected étale in a unitary modular $\mathcal M$, then $\mathcal M$ is realised. | 4F10 | ⇔ UR0 (Res-14). Over $\mathcal N=\mathrm{Vec}$ suffices |
| **Conj-6** | **S-structure.** For every $\mathcal C$ there are a vector and two positions of algebras as in Def-21. | 2F2, 2O1 | ⇔ UR0′ (Res-17), with Res-1 ⇔ UR0 |
| **Conj-7** | **Thermal functional.** For every prime $\mathcal M$ some $\mathcal M\boxtimes\mathcal M^{\rm rev}$-charged shift system has a regular KMS functional whose net is split with two-interval index $(\dim\mathcal M)^2$. | 5O6 with 7F4 | ⇔ UR0 (Res-25, Res-8) |

## 2. The two halves of UR0

| | Statement | Where | Relation claimed |
|---|---|---|---|
| **Conj-8** | **Full symmetry (FS).** For every $\mathcal D\in\mathfrak U$ some net for $Z(\mathcal D)$ has a finite symmetry group inducing every braided autoequivalence. Equivalently the lift (SL) for every image of a finite graded extension. | 4F15, 4O5 | necessary for UR0. ⇔ closure of $\mathfrak U$ under finite graded extensions |
| **Conj-9** | **Residue (T).** UR0 for every $\mathcal C$ whose centre has no Tannakian subcategory. | 4F15 | UR0 ⇔ (FS) and (T) |
| **Conj-10** | **Residue (A).** UR0 for every prime unitary modular category without Tannakian subcategory whose invertibles are $\mathrm{Vec}$ or $\mathrm{sVec}$. | 4O6 | UR0 ⇔ (SL) and (A). The case $\mathrm{sVec}$ is said to be removable in a [review](../04-closure-and-reduction/fable/review-reduction.md) |

No draft has an argument for either half. (FS) is known at $\mathcal D=\mathrm{Vec}$ only, and it is not a formal consequence of the known moves (4O9).

## 3. Beyond UR0

| | Statement | Where | Relation claimed |
|---|---|---|---|
| **Conj-11** | **UR1.** Every unitary modular category is realised. | conjecture | ⇒ UR0 (Res-2) |
| **Conj-12** | **Witt.** Every unitary Witt class has a realised member. Equivalently with UR0, every prime completely anisotropic category is realised (B). | 4F11, 4O6, 7F1 (N3) | UR0 with it ⇔ UR1 (Res-3) |
| **Conj-13** | **Reversal.** Every completely rational net has a mirror. | 4F9, 4O1 | under UR0 ⇔ the realised Witt classes form a group. Automatic on classes of finite order |
| **Conj-14** | **Statement N.** Every $c\ge c_0(\mathcal M)$ in the right class modulo 8 occurs for a net realising $\mathcal M$. Höhn's Problem 3.4, Möller and Rayhaun's Conjecture 3.11 for vertex algebras. | 7F1 | for one $c$ it is UR1 |
| **Conj-15** | **Gluing with a fixed host (N4).** For every completely rational $\mathcal B$ and $(\mathcal M,A)$ with $\mathcal M_A^0\simeq\operatorname{Rep}\mathcal B$ there are a holomorphic $\mathcal H$ and a subnet of $\mathcal B\otimes\mathcal H$ realising $\mathcal M$ with Q-system $A$. | [7F1](../07-genus-and-arithmetic/fable/analogue.md#5-open-claims) | ⇒ UR0. The converse is not known, since UR0 controls the category of the extension and not the net |

## 4. Sufficient statements on explicit data

| | Statement | Where | Relation claimed |
|---|---|---|---|
| **Conj-16** | **Conjecture L.** Every $Z(\mathcal C)$ is $\operatorname{Rep}W$ for some $W$ in the class $\mathscr G$ built from lattices, unitary extensions and rational cosets. | 3F3 | ⇒ UR0 and UR0′. Converse not claimed. For prime doubles it suffices, [Comp-4](compositions.md#comp-4-conjecture-l-is-needed-for-doubles-of-prime-modular-categories-only) |
| **Conj-17** | **Growth.** For every $\mathcal C$ there are an even unimodular $L$ and a unitary $S\subset V_L$ with the conformal vector, $e^{-\pi^2c/6t}\operatorname{ch}S\not\to0$ and acting category $\mathcal C$. Form (S1) of 3F, the open gap of 3O. | 3F7, 3O4 | ⇒ UR0. An acting category that dominates $\mathcal C$ suffices, [Comp-2](compositions.md#comp-2-growth-on-one-lattice-host-settles-everything-the-acting-category-dominates) |
| **Conj-18** | **Cayley question.** Is there a family of realised categories, uniform in construction, that contains every $\mathcal C$ as a fusion subcategory up to Morita equivalence? | [3O ledger](../03-explicit-subalgebras/opus/README.md) | ⇒ UR0 (Res-7). No candidate family is named |
| **Conj-19** | **Weak realisation and rationality.** $\mathfrak U(\mathcal M)$ has a regular thermal functional for every $\mathcal M$, and one can be chosen with a completely rational net. | 5O5, 5O6 | the first half gives $\mathcal M$ among the sectors of a net. With a mirror it gives UR0, [Comp-5](compositions.md#comp-5-a-weak-thermal-realisation-with-a-mirror-suffices) |
| **Conj-20** | **Semifinite representation.** Every $\mathcal M$ has a norm continuous charged shift system with a covariant representation as in Res-27. | 5O9 | ⇒ the first half of Conj-19 for $\mathcal M$ not pointed. The algebra cannot be of type I with a mixing shift |
| **Conj-21** | **Charged vacuum (V).** For which $(\mathcal M,z,r)$ does the Clifford net have a charged vacuum, that is $1\notin\mathfrak L$? | 7O5 | gives a positive-energy net on the line. Not claimed to give UR0. Fable expects it to be stronger than UR0 |
| **Conj-22** | **Correlators.** Every unitary modular $\mathcal M$ has a generating real $X$ and a system with (P), (B), (S), a unique vacuum in every sector and full support. | 5F7 | expected to be UR1 up to regularity. The argument was planned in a file that does not exist |
| **Conj-23** | **Killing condensates.** Is there an operation that turns a solution without strong clustering into one with it? | 1O5 | would bear on Conj-22. Nothing is claimed |

## 5. Solitons and the bicommutant category

| | Statement | Where | Relation claimed |
|---|---|---|---|
| **Conj-24** | **Conjecture S.** $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$ implies $T_{\mathcal A}\simeq(\mathcal C^{\rm mp})'$. | [06 fable](../06-extended-field-theory/fable/soliton-form.md#open-claims-and-conjectures) | would make Res-22 an equivalence and exclude a canonical net |
| **Conj-25** | **Conjecture I.** $T_{\mathcal B}\simeq\operatorname{Bim}(R)$ for every nontrivial holomorphic $\mathcal B$. | same | the case $\mathcal C=\mathrm{Vec}$ of Conj-24. Opus warns of a dependence on $c$ modulo 24 |
| **Conj-26** | **K2.** The Connes class of $\mathcal A(I_-)$ splits into a kink at each end point. | same | sketch. Needed for the half-sided position |
| **Conj-27** | **(G).** For some holomorphic $\mathcal B$ a soliton action of $\mathcal C$ can be chosen with $U(g)N_\beta U(g)^*\subset N_\beta$ whenever $gI_-\subset I_-$. | same | said to be UR0′, on recalled facts and Conj-25. It is condition (S3) of Res-17 in other words |

*Reader's note.* The step "every $\mathcal C$ acts on every holomorphic net by solitons", which Conj-25 is meant to supply, is claimed without it in Res-38 for solitons on the half-line.

## 6. Questions inside a method

| | Statement | Where |
|---|---|---|
| **Conj-28** | Which quotient, twist or change of vacuum functional makes the free model local? Which vector on the free data is cyclic for the relative commutant? | 1O3, 2O2 |
| **Conj-29** | Are the free models of 1O3 and 2O2 the same for $Q=I(1)$? | reader, from both files |
| **Conj-30** | Are the systems $P_N(L,d)$ solvable for some $d$ with growth $1/\dim\mathcal C$, for arbitrary $\mathcal C$? Are solutions rigid up to automorphisms of $V_L$? Can twisted sectors be added so that the system sees the associator? | 3O4 |
| **Conj-31** | Does the growth criterion hold for every completely rational host with trace class heat? What is missing is local normality of limits of Gibbs states. | 3O1 §7 |
| **Conj-32** | Does positivity of $\phi$ alone characterise subnets? Is there a representation of the fusion hypergroup by Möbius invariant contractions, each induced by a stochastic map? | 1F6, 1F7 |
| **Conj-33** | The wreath move $(\mathcal A^{\otimes n})^G\subset\mathcal B^{\otimes n}$ as a source of larger acting categories. A failed attempt in 04 shows that permutation orbifolds alone do not give gauging. | [01 fable](../01-holomorphic-host/fable/README.md), 4F7 |
| **Conj-34** | Yang–Baxterisation of all half-braidings $F(c_{Z,Z})$ at once, and a local massive theory with symmetry $\mathcal C$ from the matrix of Res-40. | [2O5](../02-modular-geometry/opus/scattering.md#4-what-this-means-for-ur0) |
| **Conj-35** | Is complete rationality closed under limits of thermal functionals with a uniform nuclearity bound? Is $\sqrt\mu=\lim_{t\to0}Z(t/2)/Z(t)^2$ for split diffeomorphism covariant nets? | 5O7 |
| **Conj-36** | Is there a finite object attached to a holomorphic net in which actions of a category can be counted, as sublattices are counted in $\Lambda/N\Lambda$? | 7F1 |
| **Conj-37** | Does UR2 imply UR0 without rationality over the chiral halves? | 4F6, 4O1 |

## 7. The implications in one picture

$$
\text{UR1}\;\Rightarrow\;\text{UR0}\;\Leftrightarrow\;\text{UR0}'\;\Leftrightarrow\;\text{prime doubles}\;\Leftrightarrow\;(X)\;\Leftrightarrow\;(\mathrm{FS})\wedge(\mathrm T)\;\Leftrightarrow\;(\mathrm{SL})\wedge(\mathrm A),\qquad
\text{UR0}\;\Rightarrow\;\text{UR2 (structure)}
$$
$$
\text{UR0}\wedge\text{Witt}\;\Leftrightarrow\;\text{UR1}\;\Leftarrow\;\text{N},\qquad
\{\text{Conj L},\ \text{growth},\ \text{gluing},\ \text{thermal functional with index }\dim\mathcal M\}\;\Rightarrow\;\text{UR0}
$$

Every arrow is claimed in a draft and none has a status. Not claimed by anyone are UR2 ⇒ UR0, UR0 ⇒ Conjecture L, UR0 ⇒ gluing with a fixed host, a charged vacuum ⇒ UR0, and Conj-22 ⇔ UR1.
