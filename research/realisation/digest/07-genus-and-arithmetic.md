# 7. Genus, mass formula and local to global

*Stage 1 of the [digest](README.md). Everything below is proposed. Buddy verdicts are reported, no status changes. Item numbers such as 7F1 are the reader's.*

**Question.** What did the pair on [direction 7](../07-genus-and-arithmetic/README.md) claim about an analogue of the existence theorem for lattices, and is there an indefinite object for arbitrary input?

**In one paragraph.** Fable states the exact analogue of Nikulin's theorem, identifies it with a problem of Höhn and a conjecture of Möller and Rayhaun, and says step by step where the lattice proof stops. For centres the whole difficulty sits in the gluing step, which for lattices is the easy one. Tensoring with a hyperbolic plane cannot help, since its cusps start from a member. Opus proposes another indefinite object, a Clifford algebra with coefficients in a braided category, which exists for every unitary fusion category with a trace and all diffeomorphisms of the line. Positive energy on it is one inequality in the algebra. Whether that inequality holds is open, and Fable expects it to be stronger than UR0.

## Fable, [`07-genus-and-arithmetic/fable/`](../07-genus-and-arithmetic/fable/README.md)

**Aim and reach.** Find the exact analogue, the failing step, and test the card's cusp. The ledger, the comparison, a source list and one signed review are complete. The next step, a local to global statement on the diagonal problem, was not begun. The ledger's verdict on the buddy predates the review and is partly withdrawn there.

| Item | Label and place | Statement as claimed | Kind and state | Scope | Sources | Buddy |
|---|---|---|---|---|---|---|
| 7F1 | **chain L0–L5, dictionary, statement N, table N0–N5**, [analogue §§1–3](../07-genus-and-arithmetic/fable/analogue.md#1-the-lattice-theorem-as-a-chain) | N (open), for every unitary modular $\mathcal M$ there is $c_0$ such that every $c\ge c_0$ with $e^{2\pi ic/8}=\xi(\mathcal M)$ occurs for a net realising $\mathcal M$. N0 (product formula) known for vertex algebras. N1 (primary decomposition) fails. N2 (local object at $p$) undefined. N3 (every Witt class realised) open, void for centres. N4 (gluing, a subnet of $\mathcal B\otimes\mathcal H$ with prescribed category) open. N5 (indefinite object and cusp) fails as a construction. | open conjecture from the literature and a comparison. L2–L4 recalled, carry no step | every unitary modular category | Höhn, Möller–Rayhaun, DMNO read. Nikulin secondary | none |
| 7F2 | **Proposition A**, [analogue §4](../07-genus-and-arithmetic/fable/analogue.md#proposition-a-an-anti-condensation-need-not-factor-through-smaller-steps) | Nets between $\mathcal A$ and its holomorphic extension with module category $\mathcal C$ are given by fusion subcategories $\mathcal D\subset\mathcal C$, realise $Z(\mathcal D)$, and have $[\mathcal B:\mathcal A']=\dim\mathcal D$. If $\mathcal C$ has no proper nontrivial fusion subcategory there is none in between. So no proof of UR0 can go prime by prime through intermediate nets. | theorem and no-go, complete Lamport proof | every unitary fusion category | read (DMNO, Bischoff–Kawahigashi–Longo–Rehren) | none |
| 7F3 | **Proposition B**, [analogue §4](../07-genus-and-arithmetic/fable/analogue.md#proposition-b-cusps-see-only-the-lattice-of-a-heisenberg-subalgebra) | In Moriwaki's genus every member is a coset of $V\otimes V_{II_{1,1}}$ by a copy of $V_{II_{1,1}}$ in the maximal lattice. Members are counted by orbits on such sublattices. Without a lattice the genus is $\{V\}$. | no-go for the hyperbolic cusp as a construction, complete Lamport proof | vertex algebras with a chosen Heisenberg subalgebra | read (Moriwaki, Möller–Rayhaun) | none |
| 7F4 | **Proposition C**, [analogue §4](../07-genus-and-arithmetic/fable/analogue.md#proposition-c-ur0-reduces-to-doubles-of-prime-modular-categories) | UR0 ⇔ $\mathcal M\boxtimes\mathcal M^{\rm rev}$ realised for every unitary modular $\mathcal M$ ⇔ the same for prime $\mathcal M$. | equivalence, complete Lamport proof using pair 4's Lemma 0 | every unitary fusion category | read (Müger, DMNO) | none |
| 7F5 | **D1–D4**, [analogue §6](../07-genus-and-arithmetic/fable/analogue.md#6-diagnostics) | D1, a prime category with twists of composite order refutes N1 (recalled). D2, the rank bound fails. D3, rational equivalence needs chains. D4, the congruence on $c$ does not suffice at small $c$. | diagnostics | examples, used against universal rules only | D2–D4 quoted from read sources | none |

**Open claims.** N in every form. The gluing step N4 with a fixed host, which implies UR0 and is not known to follow from it. A finite object attached to a holomorphic net in which actions of a category could be counted.

**Review by Fable.** [Review of `clifford.md`](../07-genus-and-arithmetic/fable/review-clifford.md). Lemma 0, Lemmas 1 and 2 and Theorem 1 (1), (2) accepted, checked step by step. Theorem 1 (3), (4) read, not verified. Remarks without proof, that a ground state exists only when a theory with a sector of lowest weight exactly $1/2$ exists, and that for the input of Lemma 0 this is stronger than UR0 up to rationality.

## Opus, [`07-genus-and-arithmetic/opus/`](../07-genus-and-arithmetic/opus/README.md)

**Aim and reach.** Find an indefinite object for arbitrary input and the cusp argument on it. Two study files, both complete. The ledger is short. **Cut off** while writing `thermal.md`, which does not exist. Its announced content is in the ledger. No review of the buddy.

| Item | Label and place | Statement as claimed | Kind and state | Scope | Sources | Buddy |
|---|---|---|---|---|---|---|
| 7O1 | **Lemma 0**, [clifford](../07-genus-and-arithmetic/opus/clifford.md#lemma-0-the-input-exists-for-every-unitary-fusion-category) | For every unitary fusion category, $\mathcal M=Z(\mathcal C)\boxtimes Z(\mathcal C)^{\rm rev}\boxtimes\mathrm{sVec}$ with $z=\bigoplus_y(y\boxtimes\bar y)\boxtimes f$ has a standard self-conjugate structure $r$ with the *Fermi condition* $c_{z,z}r=-r$. | result, complete Lamport proof | every unitary fusion category | self-contained | **accepted** |
| 7O2 | **Lemmas 1 and 2**, [clifford](../07-genus-and-arithmetic/opus/clifford.md#lemma-1-adjoint-exchange-and-contact) | Fields $\psi(f)$, $f\in L^2(\mathbb R)$, on configurations with coefficients in $\operatorname{Hom}(u,z^{\otimes n})$ obey an adjoint rule (A), exchange (E) for ordered supports and a contracted anticommutator (K) $r^\sharp(\psi(f)\psi(g)+\psi(g)\psi(f))=2d\int fg$. They are bounded by $(2d)^{1/2}\lVert f\rVert_2$. | result, complete Lamport proof | every input with the Fermi condition | self-contained | **accepted** |
| 7O3 | **Theorem 1**, [clifford](../07-genus-and-arithmetic/opus/clifford.md#theorem-1-the-net) | The neutral words form a local net $\mathfrak A$ of C\*-algebras on the line, with a faithful trace, on which all orientation-preserving diffeomorphisms act, the affine group continuously in norm. | construction and theorem, complete Lamport proof | every unitary fusion category | self-contained | (1), (2) **accepted**, (3), (4) not verified |
| 7O4 | **Lemma 3**, [cusp](../07-genus-and-arithmetic/opus/cusp.md#lemma-3-a-test-for-existence) | A *charged vacuum*, an invariant state with positive energy in all charged sectors, exists iff $1\notin\mathfrak L$, the closed left ideal generated by the energy-lowering charged products. | equivalence, complete Lamport proof | every input | self-contained | none |
| 7O5 | **Theorem 2**, [cusp](../07-genus-and-arithmetic/opus/cusp.md#theorem-2-structure-of-charged-vacua) | Every charged vacuum has the two-point function of the free fermion, a nontrivial neutral net on the line with positive energy, and charged sectors. If one exists, one exists that is invariant under dilations. | conditional structure theorem, complete Lamport proof | every input, if a charged vacuum exists | Hardy class uniqueness, textbook, not looked up | none |

**Open.** *V*, for which inputs a charged vacuum exists. For $\mathcal M=\mathrm{sVec}$ it does. From V to UR0 three things are missing, a net on the circle, complete rationality and the category. From UR0 to V, not expected in general.

**In the ledger only.** Positive energy on $\mathfrak A$ is equivalent to a KMS state of the translation flow on $\mathfrak A(\mathbb R)$ through $x=e^s$ and half-sided modular inclusions. Quadratic approximants of the translations fail by a term of the order of the cutoff that vanishes only for symmetric braiding. A second candidate, a skeleton net over a dense set of end points, not pursued.

## Reader's flags

- **7O3 and "indefinite".** The word is an analogy. $\mathfrak A$ has a trace and no energy of definite sign. No quadratic form of indefinite signature is attached to $(\mathcal M,c)$.
- **7O4 excludes nothing.** For the trivial-looking requirement that all products of charged fields annihilate, no criterion is known, and the author says so.
- **7O5 against 5F3.** 5F3 says that a *quasi-free* four-point function forces symmetric braiding. 7O5 fixes the two-point function only. So a charged vacuum with non-symmetric braiding cannot be quasi-free. The drafts agree, and no file draws the conclusion. See [compositions](compositions.md).
- **The trace in 7O3 and 5O8.** 5O8 says that $\mathfrak U(\mathcal M)$ has no trace unless $\mathcal M$ is pointed. $\mathfrak A$ consists of neutral words only and is not a charged shift system. There is no contradiction, but the trace of 7O3 does not extend to an algebra with fusion isometries.
- **The ledger's thermal claim** is the content of 5O2, written by pair 5 with proof. The transfer to $\mathfrak A$ is direct if the KMS state is admissible.
- **7F2 repeats 4F8 and closes its open step.** Pair 4 left unchecked whether intermediate nets correspond to subalgebras of the given $\Theta$. 7F2 claims it by the projection calculus of Bischoff, Kawahigashi, Longo and Rehren.
- **7F4 sharpens 4F12 and 4O3** by the reduction to prime categories.
- **7F1, the phrase "every step"** in the comparison leans on recalled steps L2 to L4 of the lattice proof. The conclusion on N4 does not.

## Comparison

- **Division of labour.** Fable shows that the hyperbolic plane is no source of existence. Opus proposes a different object, to which Fable's Proposition B does not apply, as Fable notes.
- **Who refutes whom.** Fable first argued that only free fermions can carry the claimed two-point function, then withdrew it in the review with a counterexample from recollection. No refutation stands.
- **Fable's remaining objection** is on cost. If a charged vacuum for the input of 7O1 exists, UR0 for $\mathcal C$ would follow up to rationality, while UR0 does not seem to give one. Opus agrees on both halves in the "Open" section.
- **The card's decisive question.** *Is there an indefinite object with a cusp argument for arbitrary input?* By tensoring with $V_{II_{1,1}}$, no (7F3). As a C\*-net with a trace, yes (7O3), and its cusp argument is a single open condition (7O4). *Which step of the lattice proof fails?* The gluing step (7F1, 7F2).
