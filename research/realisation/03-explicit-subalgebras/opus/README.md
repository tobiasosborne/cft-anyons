# Direction 3, Opus area: ledger

Started Tue Dec 29 14:26:45 UTC 2026. Author: Opus 5.6 prover of pair 3. Nothing here is reviewed.

## Target

UR0′ for every unitary fusion category $\mathcal C$, with the host a holomorphic net or vertex algebra built from lattices, and the subtheory chosen by algebraic data.

## First precise formulation

Let $V$ be a holomorphic unitary vertex algebra (a lattice one, $V_L$ with $L$ even unimodular, or an extension of a tensor product). Three separate questions, to be kept apart.

- **Q1 (existence of the action).** For every $\mathcal C$ is there a $V$ and a finite-index conformal subnet $\mathcal A\subset\mathcal B_V$ whose dual category is $\mathcal C$?
- **Q2 (what is uniform).** Which steps of Arhancet's proof use the category, and can the category-dependent step be replaced by one existence statement on the net side (finite index of a subnet chosen algebraically)?
- **Q3 (closure).** Is the class of $\mathcal C$ that act on lattice hosts closed under the operations that would generate all unitary fusion categories? PR70 of the register limits this.

## Strongest statement

For every subalgebra $S$ of a lattice vertex algebra, stable under PCT and Möbius, the index of its net is read off the growth of its graded dimension, and finite index is all that is needed for complete rationality (RO3.1 to RO3.3). So UR0′ on lattice hosts is reduced, up to a finite list of categories of the same global dimension, to solving finite polynomial systems at each weight (RO3.4). **UR0 is not proved here for any new category.** All statements are proposed and unreviewed.

## Established, proposed and unreviewed

- **RO3.1**, [heat-criterion.md](heat-criterion.md). For a lattice net $\mathcal B$ and any subnet $\mathcal A$ containing its Virasoro net, $\lim_{t\downarrow0}Z_{\mathcal A}(t)/Z_{\mathcal B}(t)=1/[\mathcal B:\mathcal A]$, with value $0$ for infinite index. Full Lamport proof. No category, modularity or rationality of $\mathcal A$ enters.
- **RO3.2**, same file. A unitary subalgebra $S\subset V_L$ with the same conformal vector gives a completely rational net if and only if $e^{-\pi^2c/6t}\operatorname{ch}S$ does not tend to zero. The limit is then $\mu^{-1/2}$. This removes Zhu's algebra from the net side for every category at once.

- **RO3.3**, same file. The same limit formula holds for **every** unitary subalgebra of $V_L$, that is, every Möbius covariant subnet. If the conformal vector is not in $S$, the limit is zero and the index infinite.
- **RO3.4**, [finite-weight.md](finite-weight.md). Fix an even unimodular $L$, a number $K$ and a graded dimension $d$ with $e^{-\pi^2c/6t}\sum d_ne^{-tn}\to1/K$. A conformal subalgebra of $V_L$ with graded dimension $d$ exists if and only if a finite polynomial system is solvable at each weight. It then gives a completely rational net with representation category $Z(\mathcal F)$ and $\dim\mathcal F=K$. The category $\mathcal F$ is found up to a finite list.
- **RO3.6**, [no-universal-host.md](no-universal-host.md). No finite list of lattice nets hosts every unitary fusion category.
- **RO3.7**, [commuting-pairs.md](commuting-pairs.md). For a mutually commuting pair in an even unimodular lattice algebra, growth of the product of the two graded dimensions gives complete rationality of both nets and braid-reversed representation categories. No rationality of the vertex algebras is assumed.

## Open gaps

- **Existence.** Nothing here produces a solution of the polynomial systems for an arbitrary $\mathcal C$. This is the whole remaining content of UR0′ on lattice hosts.
- **Which category.** The graded dimension fixes $\dim\mathcal F$ and leaves a finite list. The associator is visible only in twisted sectors.
- **Vertex algebra side.** RO3.1 proves complete rationality of the net, not strong rationality of $S$.
- **Cayley question.** Full subcategories inherit an action. So a family of realised categories containing every $\mathcal C$ as a full subcategory, up to Morita equivalence, would prove UR0′. None is known.

## Obstructions

- **The host cannot be uniform** (RO3.6). Its rank or the weight of its generators is unbounded over all $\mathcal C$.
- **The untwisted sector does not see the associator.** So no condition on the graded dimension of $S\subset V_L$ alone can single out $\mathcal C$. This is an observation, not a theorem here.
- **No existence mechanism found.** I looked for a source of solutions for arbitrary $\mathcal C$ in second quantisation of a one-particle action. A defect that acts linearly on the one-particle space of a free field is invertible or has integer dimension, so this gives group actions only. Sketch, not proved.

## Verdict on the buddy

- [review-mechanism.md](review-mechanism.md). Theorem M is sound as a conditional restatement of Arhancet II, Theorem 5.6. Its obstruction O1 is removed by RO3.1 for lattice hosts. O2 and O3 stand.
- [review-reduction.md](review-reduction.md). Theorem G, step ⟨1⟩1 accepted, ⟨1⟩2 accepted in its deduction. Steps ⟨1⟩3 and ⟨1⟩4 wait for four quoted sources. No error found.
- The buddy has read RO3.1 and reports no error so far, in the log of [their ledger](../fable/README.md). A signed review is outstanding.

## What I would do next

1. Get RO3.1 refereed. The step to press is §3, ⟨1⟩7, the comparison of the Gibbs state with a mixture of coherent states, and §4, ⟨1⟩2, the KMS condition against all of $B(\mathcal H)$.
2. Extend Lemma A to any completely rational host with trace class heat. What is missing is that states of bounded local energy are uniformly normal on a smaller interval. RO3.1 would then hold for all hosts.
3. Prove that a solution of the systems of RO3.4 is rigid up to automorphisms of $V_L$. It would then have algebraic coordinates, as Arhancet's does, and deformation from a known action would be excluded as a method.
4. Encode the associator by adding the twisted sectors to the finite systems.

## Log

- 14:26 UTC. Ledger created.
- 14:30 to 14:46 UTC. RO3.1 to RO3.7 written, sources read as cited in each file, both reviews of the buddy signed.
