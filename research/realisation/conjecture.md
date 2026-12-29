# The realisation conjecture

**Question.** Which precise statement says that every unitary fusion category comes from a rational conformal field theory, and how do its forms relate?

This note fixes the statements for the [realisation line](README.md). It proves nothing. Every relation in §2 is an expectation until it is proved here in Lamport notation with sources and reviewed.

## 1. Statements

Throughout $\mathcal C$ is a unitary fusion category and $Z(\mathcal C)$ its Drinfeld centre. A conformal net on the circle is *completely rational* if it is split, strongly additive and has finite $\mu$-index, in the sense of Kawahigashi, Longo and Müger. It is *holomorphic* if moreover $\mu=1$. $\operatorname{Rep}\mathcal A$ is the braided category of its localised representations.

**UR0, the centre form.** For every unitary fusion category $\mathcal C$ there is a completely rational conformal net $\mathcal A$ on the circle with a unitary braided tensor equivalence $\operatorname{Rep}\mathcal A\simeq Z(\mathcal C)$.

**UR0′, the action form.** For every $\mathcal C$ there are a holomorphic net $\mathcal B$ and a conformal subnet $\mathcal A\subset\mathcal B$ of finite index, such that the fusion category of modules of the Q-system of $\mathcal A\subset\mathcal B$ in $\operatorname{Rep}\mathcal A$ is equivalent to $\mathcal C$. In words, $\mathcal C$ acts on a holomorphic theory and $\mathcal A$ is the fixed-point net.

**UR1, the modular form.** For every unitary modular tensor category $\mathcal M$ there is a completely rational conformal net $\mathcal A$ with $\operatorname{Rep}\mathcal A\simeq\mathcal M$ as unitary braided tensor categories.

**UR2, the two-dimensional form.** For every $\mathcal C$ there are local conformal nets $\mathcal A\subset\mathcal B$ in two dimensions with the properties in the [conclusion of PR1](../reconstruction/principle.md#2-a-criterion-for-any-unitary-input). The sectors of $\mathcal A$ are $Z(\mathcal C)$, $\mathcal B$ has trivial sectors, and the oriented inclusion recovers $\mathcal C$. This is what the lattice line would deliver. PR1 makes no assertion for a single chiral factor.

**Vertex-algebra forms.** UR0 and UR1 with a strongly rational unitary vertex operator algebra and its module category in place of the net.

**Which covariance.** The statements above do not say whether a conformal net or subnet is Möbius covariant, diffeomorphism covariant, or contains the Virasoro net of the larger net. By the owner's decision of 29 December 2026 the notion meant is whichever gives the best result, and none is preferred in advance. Every proof names the notion it uses, and its result is recorded with that notion. Statements proved for different notions are not joined without a comparison. The drafts of the first wave use all three, as the [digest](digest/conflicts.md#4-conventions-that-do-not-match) records.

A proof of any of these for every unitary fusion category, respectively every unitary modular tensor category, is a result on this line. Each proof states which form it proves. The register row [UR0](../README.md#realisation-without-a-lattice) records the centre form.

## 2. Expected relations

None of these is established in this repository. Sources are named from memory and are unverified. Establishing or refuting each one, with theorem and page, is the first task of [direction 4](04-closure-and-reduction/README.md) and is open to every prover. The drafts of the first wave claim proofs of several of them. None is reviewed, and the [digest](digest/README.md#1-the-expected-relations) lists who claims what.

| Relation | Expected reason |
|---|---|
| UR1 implies UR0 | $Z(\mathcal C)$ is a unitary modular tensor category (Müger). |
| UR0 is equivalent to UR0′ | One way, the Lagrangian algebra of the centre is a commutative Q-system, its local extension has $\mu=1$, and its modules recover $\mathcal C$ (Longo–Rehren, Kawahigashi–Longo–Müger, Davydov–Müger–Nikshych–Ostrik). The other way, a finite-index subnet of a holomorphic net has a centre as its representation category (Bischoff). |
| UR0 implies UR2 | Tensor the pair $\mathcal A\subset\mathcal B$ with a holomorphic net on the other light ray. Whether this meets every clause of PR1's conclusion has to be checked. |
| UR2 does not obviously imply UR0 | A two-dimensional net need not factor into chiral halves with the right sectors. |
| UR0 and one chirally realised member of every unitary Witt class imply UR1 | $\mathcal M\boxtimes Z(\mathcal D)\simeq\mathcal N\boxtimes Z(\mathcal D')$ with $\mathcal N$ realised, then a local extension. |
| Net forms and vertex-algebra forms | Strong locality gives a net from a vertex algebra (Carpi–Kawahigashi–Longo–Weiner). The comparison of representation categories is known in classes only (Gui, Tener). |

## 3. What the repository holds

These rows are the ground truth available here. Read each with its scope in the [register](../README.md).

- **Group-theoretical categories.** [L50](../chiral-groups.md), reviewed. Every unitary group-theoretical category has a chiral realisation, from cited results.
- **The Haagerup category.** [HJ9](../haagerup-replay.md), status source. Three articles by Arhancet, [I](https://arxiv.org/pdf/2611.01618v2), [II](https://arxiv.org/pdf/2611.03560v2) and [III](https://hexagonmath.org/pdf/2611.00164v1), give a conformal subalgebra of the lattice vertex algebra of $E_6\oplus A_2$ at central charge eight by explicit generators, its strong rationality with twelve modules through Zhu's algebra, strong locality, and from these a completely rational net whose representation category is the centre of the Haagerup category. Each of its three Lagrangian algebras extends the net to the $E_8$ net. This is UR0′ for one category, with host $E_8$. [HJ4 §1](../haagerup-annulus.md) lists the theorems used here. This project replayed selected computations and has no independent proof.
- **A cited net for the half-$E_8$ double.** [H7](../half-e8-channel.md), status source.
- **Commutative Q-systems over two chiral nets.** [L75](../categorical-full.md), reviewed.
- **Limits of categorical moves.** [PR70](../reconstruction/closure-limits.md), reviewed. Six categorical moves from stated seeds do not reach the Haagerup, Asaeda–Haagerup, 2221 or extended Haagerup categories.
- **Characters alone.** [PR35 to PR42](../README.md#the-chiral-order-four-candidate), reviewed. The method of character vectors leaves existence open for the order-four candidate.
- **Inverse theorems.** [L94](../uniform-inverse.md), [L49](../chiral-realisation.md) and [L68](../chiral-vector.md) go from a supplied theory to lattice models. They are not existence results for the theory.

## 4. Why a host seems unavoidable

A diagnostic remark, not a result. The category supplies topological data only. Central charge, weights and operator products are analytic and have to enter from somewhere. In Arhancet's proof they enter through a lattice vertex algebra, in the group case through a holomorphic net with a group action, and on the lattice line through a fixed point that is not yet constructed. Each direction should say where its analytic input comes from and why it exists for an arbitrary category.
