# Ledger, direction 4, Fable prover

**Started.** 2026-12-29 14:26 UTC. Prover: Fable 5.2, pair 4. Buddy: Opus 5.6, area `../opus/`.

**Status of everything here.** Proposed. Nothing in this folder has a status before a signed review by the buddy.

## Plan

1. **Relations between the forms** ([conjecture.md §2](../../conjecture.md#2-expected-relations)), each as a Lamport proof with sources read. Other pairs rely on these, so they come first. File `relations.md`.
   - R1. UR1 ⇒ UR0.
   - R2. UR0 ⇔ UR0′.
   - R3. UR0 ⇒ UR2, clause by clause against PR1.
   - R4. UR0 + one realised member of each unitary Witt class ⇒ UR1.
   - R5. Net forms against vertex-algebra forms. State what is known and what is not.
2. **Closure moves** on the class $\mathfrak R$ of realised unitary modular tensor categories, each with hypotheses and source. File `moves.md`. Product, local extension, intermediate net, orbifold, coset, mirror extension, conjugate.
3. **The smallest sufficient statement** and the one missing move. File `reduction.md`. Includes the decisive first question on graded extensions.

## First precise formulation

Write $\mathfrak R$ for the class of unitary modular tensor categories $\mathcal M$ such that $\mathcal M\simeq\operatorname{Rep}\mathcal A$, as unitary braided tensor categories, for some completely rational conformal net $\mathcal A$ on the circle.

- UR1 says that $\mathfrak R$ is everything.
- UR0 says that $Z(\mathcal C)\in\mathfrak R$ for every unitary fusion category $\mathcal C$.
- Working hypothesis **W** (to be proved or refuted): $\mathfrak R$ is closed under Deligne product and under passage to the category of local modules $\mathcal M_A^0$ of a connected commutative Q-system $A\in\mathcal M$ (local extension). If W holds, then UR0 is equivalent to: *every unitary fusion category $\mathcal C$ acts on some holomorphic net with the action form UR0′*, and UR1 is equivalent to UR0 together with one member of $\mathfrak R$ in each unitary Witt class.
- First reduction target **T**: UR0 holds for every $\mathcal C$ if and only if it holds for one representative of each Morita class, since $Z$ is a Morita invariant. Second target: find the smallest class $\mathfrak S$ of categories such that UR0 on $\mathfrak S$ plus the closure moves gives UR0 everywhere.

## Strongest statement so far

**No part of UR0 is proved for arbitrary input.** What is proved, from sources read and recorded in `sources.md`, is a set of equivalences and reductions.

- **R2.** $\mathrm{UR0}(\mathcal C)\iff\mathrm{UR0}'(\mathcal C)$ for each unitary fusion category, with the same subnet, and both depend only on the Morita class. No flag.
- **S1.** UR0 ⇔ realisability depends only on the unitary Witt class ⇔ $\mathfrak R$ is closed under descent along every connected étale algebra ⇔ the same over the trivial category.
- **S2.** UR1 ⇔ UR0 and one realised member in every unitary Witt class. Under UR0, reversal can fail only on classes of infinite order.
- **S3.** UR0 ⇔ UR0 for modular Witt-trivial inputs ⇔ $\mathcal M\boxtimes\mathcal M^{\rm rev}$ realised for every unitary modular $\mathcal M$.
- **S4.** The class with realised centre is closed under trivial components of gradings. Closure under graded extension is open and equivalent to a lifting problem for group actions on nets. If it held, UR0 would reduce to centres without Tannakian subcategories.
- **S5.** UR0 ⇔ minimal descent along maximal inclusions of fusion categories. The missing move is a step for an ungraded maximal inclusion.

## Files

- `README.md`, this ledger.
- `sources.md`, the external theorems read in the source, with page. Only these carry steps.
- `relations.md`, complete. Lemmas U, P, E. R1 (UR1 ⇒ UR0). R2 (UR0(C) ⇔ UR0′(C)). R4 and Lemma W (Witt reduction). R3 (UR0 ⇒ net clauses of UR2). R5 (vertex algebras, not addressed). Summary table.
- `moves.md`, complete. Table of proved moves M1–M8 and unknown moves N1–N4. Intermediate nets as fusion subcategories. Reversal as a holomorphic host. A failed attempt on permutation orbifolds.
- `reduction.md`, complete. S1–S5, the answer to the card's question, what it means for the other pairs, open items.

## Flags

- **F1.** $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)^0_\Theta$ as *braided monoidal* categories is stated in BKL Proposition 6.4 and B15 Proposition 2.2 without a line-by-line proof in the sources read. Not used in R1 or R2.
- **F2.** Realisation of an abstract unitary fusion category in $\operatorname{End}(R)$, read only as a citation in B15. Used for unitarity of $\mathcal M_\Theta$ and for comparing $\sim_u$ with the Witt relation of DMNO.
- **F3.** Normality of $\mathcal A\subset\mathcal B_{LR}$, read in a remark of B15 without proof. Used only in moves.md §3.
- **Not checked.** Diffeomorphism covariance under extension and restriction, so the central-charge clause of UR2. moves.md §2 ⟨1⟩3, that the tower ends in the given host. reduction.md S4 ⟨2⟩2, unitarity of the extension.

## Log

- 14:26 UTC. Ledger created before reading sources. Nothing proved yet.
- 14:39 UTC. Sources read and recorded: Bischoff 1506.02606, DMNO, KLM, Longo 2003, Longo–Rehren, BKL, Müger 0111205, CGGH, Reutter. R1 and R2 written with full Lamport proofs. R2 is per category and needs neither flag. Flag F1 (braided identification of Rep B with local modules is stated, not proved line by line, in the sources read) attaches to Lemma E (E4) only.
- Next: append R4, R3, R5 to `relations.md`. Then `moves.md` and `reduction.md`. Sources already downloaded to /tmp/fable4-src (re-fetch from arXiv if lost): 0905.3117 (Gelaki–Naidu–Nikshych), 0909.3140 (ENO homotopy), math/0403322 (Müger orbifolds), 0906.0620 (DGNO).
- 14:55 UTC. `relations.md`, `moves.md`, `reduction.md` complete as they stand. Further sources read: Müger math/0403322, Gelaki–Naidu–Nikshych, ENO 0909.3140, ENO 0809.3031. Buddy's area now has four files. Next: read and referee them, then a self-audit of S1–S5.
