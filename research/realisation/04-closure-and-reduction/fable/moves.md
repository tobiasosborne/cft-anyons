# The moves under which the realised class is closed

**Question.** Under which analytic moves is the class $\mathfrak R$ of realised unitary modular tensor categories closed, with which hypotheses, and which natural moves are *not* known?

*29 December 2026. Fable 5.2, pair 4. Proposed, not reviewed.* Conventions and Lemmas U, P, E are in [relations.md](relations.md). External statements are in [sources.md](sources.md). Write $\mathfrak U$ for the class of unitary fusion categories $\mathcal C$ with $Z(\mathcal C)\in\mathfrak R$, so that UR0 says $\mathfrak U$ is everything.

## 1. The table

"Down" means towards smaller global dimension, "up" towards larger. $[\,\cdot\,]$ is the class in the Witt group.

| # | Move on nets | Effect on $\operatorname{Rep}$ | Hypotheses | Effect on $[\,\cdot\,]$ | Status |
|---|---|---|---|---|---|
| M1 | product $\mathcal A_1\otimes\mathcal A_2$ | $\mathcal M_1\boxtimes\mathcal M_2$ | both completely rational | sum | Lemma P |
| M2 | local extension by a connected étale $A\in\operatorname{Rep}\mathcal A$ | $\mathcal M\mapsto\mathcal M_A^0$, down | none beyond $A$ | unchanged | Lemma E, flag F1 for the braided identification |
| M3 | finite-index subnet $\mathcal A\subset\mathcal B$ | $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta$, up | **the subnet must be given** | unchanged | Lemma E (E3), (E4) |
| M4 | intermediate net $\mathcal A\subset\mathcal D\subset\mathcal B$ | $(\operatorname{Rep}\mathcal A)^0_{\Theta_{\mathcal D}}$ | $[\mathcal B:\mathcal A]<\infty$ | unchanged | instance of M2, see §2 |
| M5 | orbifold $\mathcal A^G$ | $(G\text{-}\mathrm{Loc}\,\mathcal A)^G$, a gauging of $\operatorname{Rep}\mathcal A$, up | **a finite group of vacuum-preserving automorphisms of the net must be given** | unchanged | M05 Theorems 3.12, 4.2 |
| M6 | coset $\mathcal A^c=\mathcal A'\cap\mathcal B$ | $[\operatorname{Rep}\mathcal A]+[\operatorname{Rep}\mathcal A^c]=[\operatorname{Rep}\mathcal B]$. If $\mathcal B$ is holomorphic and $\mathcal A$ normal, $\operatorname{Rep}\mathcal A^c\simeq\operatorname{Rep}(\mathcal A)^{\rm rev}$ | $\mathcal A\subset\mathcal B$ co-finite, $\mathcal B$ completely rational | as stated | L03 Corollary 26, B15 Proposition 4.3, §3 below |
| M7 | mirror extension | $(\mathcal M^0_A)^{\rm rev}$ from $\mathcal M^{\rm rev}$ | $\mathcal M^{\rm rev}\in\mathfrak R$ | negation | B15 Proposition 4.1. It is M2 applied to the reversed net |
| M8 | permutation orbifold $(\mathcal A^{\otimes n})^H$, $H\subset S_n$ | gauging of $\mathcal M^{\boxtimes n}$ by the permutation action | none | $n[\mathcal M]$ | instance of M5 that is always available. Used in [L50 §2–3](../../../chiral-groups.md) |

**Moves that are not known.**

| # | Wanted move | Why it matters | What is known |
|---|---|---|---|
| N1 | reversal $\mathcal M\mapsto\mathcal M^{\rm rev}$ | makes the realised Witt classes a group | equivalent to a holomorphic host, §3. Follows from UR0 on classes of finite order, [reduction.md §2](reduction.md) |
| N2 | factor splitting, $\mathcal M_1\boxtimes\mathcal M_2\in\mathfrak R\Rightarrow\mathcal M_1\in\mathfrak R$ | with UR0 it is UR1 | equivalent to N1 for all $\mathcal M$ given UR0 |
| N3 | descent, $\mathcal M_A^0\in\mathfrak R\Rightarrow\mathcal M\in\mathfrak R$ | **it is UR0**, [reduction.md §1](reduction.md) | the group case for $\mathcal M_A^0=\mathrm{Vec}$, [L50](../../../chiral-groups.md) |
| N4 | gauging, $\mathcal M\in\mathfrak R\Rightarrow(\mathcal M^\times_G)^G\in\mathfrak R$ for every braided $G$-crossed extension | the card's question on graded extensions | needs a group action on a net inducing the given extension, [reduction.md §4](reduction.md) |

Every proved move either keeps the Witt class or adds classes. **No proved move goes up without an extra analytic datum**, a subnet in M3 or a group of automorphisms in M5. That is the whole difficulty in one line.

## 2. M4. Intermediate nets are fusion subcategories

**Inputs.** A unitary fusion category $\mathcal C$, a completely rational net $\mathcal A$ and a holomorphic local extension $\mathcal B\supset\mathcal A$ with Q-system $\Theta$ and $(\operatorname{Rep}\mathcal A)_\Theta\simeq\mathcal C$, as in R2.

**Output.** The nets $\mathcal D$ with $\mathcal A\subset\mathcal D\subset\mathcal B$ correspond, order-reversingly, to the fusion subcategories $\mathcal E\subset\mathcal C$, and $\operatorname{Rep}\mathcal D_{\mathcal E}\simeq Z(\mathcal E)$ with $[\mathcal D_{\mathcal E}:\mathcal A]=\dim\mathcal C/\dim\mathcal E$. In particular $\mathfrak U$ is closed under fusion subcategories. Flag F1 applies to the identification of $\operatorname{Rep}\mathcal D_{\mathcal E}$.

**⟨1⟩1.** Étale subalgebras of $\Theta$ correspond to fusion subcategories of $\mathcal C$, with $\operatorname{FPdim}\alpha(\mathcal E)\operatorname{FPdim}\mathcal E=\operatorname{FPdim}\mathcal C$ and $(\operatorname{Rep}\mathcal A)^0_{\alpha(\mathcal E)}\simeq Z(\mathcal E)$.

**Proof.** R2 ⟨1⟩3 identifies $(\operatorname{Rep}\mathcal A,\Theta)$ with $(Z(\mathcal C),I(1))$. Apply DMNO Theorem 4.10 and the identification in its proof.

**⟨1⟩2.** Each étale subalgebra $\alpha(\mathcal E)\subset\Theta$ is connected and gives a net $\mathcal D_{\mathcal E}\supset\mathcal A$ with $\operatorname{Rep}\mathcal D_{\mathcal E}\simeq Z(\mathcal E)$.

**Proof.** A subalgebra of a connected algebra is connected. Apply Lemma E (E1), (E4) and ⟨1⟩1.

**⟨1⟩3.** $\mathcal D_{\mathcal E}\subset\mathcal B$, and every intermediate net arises so.

**Proof.** By DMNO §3.6 and Proposition 3.16, $\Theta$ is a connected étale algebra over $\alpha(\mathcal E)$, hence a connected étale algebra in $(\operatorname{Rep}\mathcal A)^0_{\alpha(\mathcal E)}\simeq\operatorname{Rep}\mathcal D_{\mathcal E}$, and Lemma E (E1) extends $\mathcal D_{\mathcal E}$ by it. Conversely an intermediate net $\mathcal D$ has a Q-system in $\operatorname{Rep}\mathcal A$ by Lemma E (E3), and the Q-system of $\mathcal A\subset\mathcal B$ is an algebra over it. **Not checked:** that the extension of $\mathcal D_{\mathcal E}$ so obtained is the given $\mathcal B$ as a net, and not only a net with the same Q-system over $\mathcal A$. This needs the uniqueness half of BKL §6.1 applied over $\mathcal A$, which I have not written out.

**⟨1⟩4. QED.** ⟨1⟩1–⟨1⟩3. The closure of $\mathfrak U$ under fusion subcategories uses ⟨1⟩1 and ⟨1⟩2 only.

**Corollary.** $\mathfrak U$ is closed under Morita equivalence (R2, remark), products (Lemma P, with $Z(\mathcal C\boxtimes\mathcal D)\simeq Z(\mathcal C)\boxtimes Z(\mathcal D)$ as used in DMNO p. 22) and fusion subcategories. In particular it contains the trivial component of every faithful grading and every $\mathcal C$ whose centre, regarded as a fusion category, is in $\mathfrak U$. It is **not** known to be closed under graded extension, equivariantization or $\mathcal C\mapsto\mathcal C^{\otimes\rm op}$.

## 3. N1. Reversal is a holomorphic host

**Inputs.** A unitary modular tensor category $\mathcal M$.

**Output.** The following are equivalent.

- (a) $\mathcal M\in\mathfrak R$ and $\mathcal M^{\rm rev}\in\mathfrak R$.
- (b) There are a holomorphic net $\mathcal B$ and a co-finite normal subnet $\mathcal A\subset\mathcal B$ with $\operatorname{Rep}\mathcal A\simeq\mathcal M$.

**⟨1⟩1.** (b) implies (a).

**Proof.** B15 Proposition 4.3 gives $\operatorname{Rep}\mathcal A^c\simeq\mathcal M^{\rm rev}$ with $\mathcal A^c$ completely rational.

**⟨1⟩2.** (a) implies (b), with flag F3.

**Proof.** Let $\operatorname{Rep}\mathcal A\simeq\mathcal M$ and $\operatorname{Rep}\tilde{\mathcal A}\simeq\mathcal M^{\rm rev}$. B15 Remark 4.2 states that the Longo–Rehren extension $\mathcal B_{LR}\supset\mathcal A\otimes\tilde{\mathcal A}$ is holomorphic and that $\mathcal A\subset\mathcal B_{LR}$ is normal and co-finite with coset $\tilde{\mathcal A}$. Holomorphy also follows from R2 applied to $\mathcal M\boxtimes\mathcal M^{\rm rev}\simeq Z(\mathcal M)$, M03 Theorem 7.10.

**⟨1⟩3. QED.** ⟨1⟩1 and ⟨1⟩2.

**Flag F3.** Normality in ⟨1⟩2 is read in a remark of B15 that gives no proof. Co-finiteness is immediate, since $\mathcal A^c\supset\tilde{\mathcal A}$.

**Reading.** A realised category whose reverse is also realised is exactly the category of one half of a commuting pair in a holomorphic net. So the reach of the "holomorphic host" directions of this line is $\mathfrak R\cap\mathfrak R^{\rm rev}$, and UR1 says that every unitary modular tensor category is such a half. For centres the two halves merge into one subnet of finite index, which is UR0′.

## 4. A diagnostic on M8. Why permutation orbifolds do not give gauging

Not a result. A failed attempt, recorded so that it is not repeated.

Let $\rho$ be a categorical action of $G$ on $\mathcal M=\operatorname{Rep}\mathcal A$ and suppose one wants the gauging of $\mathcal M$ by $\rho$. The only group action on a net that exists for free is the permutation action of $G$ on $\mathcal A^{\otimes G}$. On $\mathcal M^{\boxtimes G}$ the "twisted" action $g\mapsto\mathrm{perm}_g\circ\rho_g^{\boxtimes G}$ is conjugate to the plain permutation action by $\Phi=\boxtimes_h\rho_h$, since $\mathrm{perm}_g\rho_g^{\boxtimes G}\Phi=\Phi\,\mathrm{perm}_g$. So the permutation orbifold already realises the gauging by the twisted action. This is the categorical form of the fact that a representation induced from the trivial subgroup forgets the twist. It also shows why the move does not help: to come back from $\mathcal M^{\boxtimes G}$ to $\mathcal M$ with $\rho$ one needs a $G$-invariant connected étale algebra in $\mathcal M^{\boxtimes G}$ whose local modules are $\mathcal M$ with the residual action $\rho$. For $\mathcal M=\mathrm{Vec}$ there is nothing to find and only the class in $H^3(G,U(1))$ remains, which is the case solved in [L50 §3](../../../chiral-groups.md) through Evans and Gannon. For general $\mathcal M$ the Witt classes already disagree, $|G|\,[\mathcal M]$ against $[\mathcal M]$, unless $(|G|-1)[\mathcal M]=0$. For a centre the classes agree and the question becomes whether every $G$-extension of $\mathcal C$ is, up to Morita equivalence, a fusion subcategory of a category Morita equivalent to $\mathcal C^{\boxtimes G}\rtimes G$ with a twist. I found no proof and no counterexample.
