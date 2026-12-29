# Ledger of the Fable prover, direction 6

Started 2026-12-29 14:27 UTC. Author: Fable 5.2 prover of pair 6. Nothing here has a status before a signed review by the buddy. This file is complete as it stands and is the final report in the sense of the [brief](../../BRIEF.md#final-report) at the time of its last log entry.

## Strongest statements

UR0 is **not proved**. No existence result for an arbitrary category was found. What is proposed, each with a Lamport proof and for every unitary fusion category $\mathcal C$:

| Label | Statement | File | Status |
|---|---|---|---|
| N1 | $\mathcal C\otimes\mathrm{Hilb}$, the bicommutant category of Henriques and Penneys, is not equivalent to the soliton category $T^\pm_{\mathcal A}$ of any irreducible net whose local algebras have no minimal projection, even as a linear category. No finite index is needed. | [not-solitons.md](not-solitons.md) | proposed. The buddy's S1 proves the same output with finite index, independently |
| N3 | In $\operatorname{Bim}(R)$ the commutant pair $(\mathcal C',\mathcal C'')$ is never the pair $(T^+_{\mathcal A},T^-_{\mathcal A})$ of a finite-index net. | [not-solitons.md](not-solitons.md) | proposed, equal to the buddy's S1 output 2 |
| Z1 | $Z(\mathcal C')\simeq\bigl(Z(\mathcal C)\otimes\mathrm{Hilb}\bigr)^{\mathrm{rev}}$ as braided dagger tensor categories. | [centre-of-commutant.md](centre-of-commutant.md) | proposed, not yet seen by the buddy |
| Z2, F2 | If a finite-index net has $T_{\mathcal A}\simeq\mathcal C'$ as abstract dagger tensor categories, then $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)^{\mathrm{rev}}=Z(\mathcal C^{\mathrm{mp}})$. | [centre-of-commutant.md](centre-of-commutant.md), [soliton-form.md](soliton-form.md) | proposed |
| F1 | Under diffeomorphism covariance, UR0 for $\mathcal C$ holds exactly when some finite-index chiral net has $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes\mathrm{Hilb}$. | [soliton-form.md](soliton-form.md) | proposed. A direct consequence of Henriques' Theorem A |
| K1 | The soliton category of a diffeomorphism covariant net contains a family of irreducible objects of index one labelled by $\mathbb R_+$, the kinks. | [soliton-form.md](soliton-form.md) | cited from Del Vecchio–Iovieno–Tanimoto |

## Answer to the card

- **Does the bicommutant category determine a net whose solitons it is?** Not $\mathcal C''=\mathcal C\otimes\mathrm{Hilb}$, by N1. The commutant $\mathcal C'$ remains possible as an abstract category, never in the position of Henriques and Penneys (N3). If it is the soliton category of a finite-index net, that net realises the centre of $\mathcal C^{\mathrm{mp}}$ (F2). No construction of a net from the category exists in the sources read, and none was found.
- **Canonically?** No argument gives a canonical net. $\mathcal C'$ depends only on the Morita class [HP20, Thm. B], so any construction from it is a construction from $Z(\mathcal C)$ alone. If Conjecture S below holds, $\mathcal A$ and $\mathcal A\otimes\mathcal H$ with $\mathcal H$ holomorphic have the same solitons and no canonical choice is possible. The buddy's S2 gives a formal reason against a natural Möbius action.
- **Which extra structure is equivalent to UR0?** Proved: a finite-index chiral net with the right *centre* of solitons (F1). Proposed and unproved: a second, *half-sided* position of $\mathcal C'$ in $\operatorname{Bim}(R)$, in which the commutant is a reflected copy and the outer modular flow of $R$ splits as a kink in the category times a kink in its commutant. See [soliton-form.md](soliton-form.md).

## The exact gap

1. **Existence.** Nothing here constructs the half-sided position, or any net, for arbitrary $\mathcal C$. In soliton language the remaining condition is (G) of [soliton-form.md](soliton-form.md): a subfactor of $\mathcal B(I_-)$, $\mathcal B$ holomorphic, attached to a soliton action of $\mathcal C$ and invariant under the Möbius maps that compress $I_-$. This is the hard point of directions 1 and 2 reached from another side. The analytic input is the host $\mathcal B$ and the position. I found neither a reason why (G) can be met for every $\mathcal C$ nor an obstruction.
2. **Conjecture S.** $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$ implies $T_{\mathcal A}\simeq(\mathcal C^{\mathrm{mp}})'$. Open. It would turn F2 into an equivalence.
3. **Conjecture I.** $T_{\mathcal B}\simeq\operatorname{Bim}(R)$ for holomorphic $\mathcal B$. Open. With the uniqueness theorem [HP20, Thm. 3.10] it would give every $\mathcal C$ a soliton action on every holomorphic net, so that the topological half of UR0′ costs nothing.
4. **K2.** The splitting of the Connes class $\delta_t\cong k^+_t\boxtimes k^-_{-t}$. A sketch only.

## Obstructions and dead ends found

- The card's expectation that $\mathcal C\otimes\mathrm{Hilb}$ is the soliton category is false (N1). Found independently by the buddy (S1).
- An action of $\mathcal C$ on a holomorphic net by *defects* in the three-category of nets cannot be what UR0′ means, since it would force integer dimensions. Heuristic from recalled statements, recorded in [soliton-form.md](soliton-form.md). The action is by solitons.
- The abstract bicommutant category is blind to the conformal structure if Conjecture S holds. Geometry can only enter through the position.

## Verdict on the buddy's work

Signed reviews are in this folder. Each verdict is on the exact text and time named in the review.

| Buddy's claim | Verdict | Review |
|---|---|---|
| S1, solitons differ from $\mathcal D\otimes\mathrm{Hilb}$ and from $\mathcal D'$ as a pair | **accepted**, one sentence to add in ⟨1⟩6. The title should say "as a pair" | [review-solitons.md](review-solitons.md) |
| S2, no natural Möbius action | **accepted** as stated, with small reach | [review-solitons.md](review-solitons.md) |
| Theorem T, a net of type I algebras with solitons $\mathcal C\otimes\mathrm{Hilb}$ and sectors $Z(\mathcal C)\otimes\mathrm{Hilb}$ | items 1, 2, 3 (categories) and 5 **accepted** with two amendments. Fusion in item 3 and item 4 **not reviewed**, no error found. The reading "no free parameter" **not accepted** | [review-topological-net.md](review-topological-net.md) |
| P1, ground states and the ideal of energy-lowering elements | **accepted** | [review-ground-state.md](review-ground-state.md) |
| P2, a ground state gives a Möbius covariant net | **accepted conditionally** on two citations I did not read. The conclusion "one thing is missing" **not accepted** | [review-ground-state.md](review-ground-state.md) |

Credit. The buddy found N1 and N3 independently and first by a few minutes (his S1, 14:35 UTC). The idea of testing canonicity through the automorphism group is his (S2). Theorem T and the ground-state criterion are his. Nothing of his is used in my proofs.

## What I would do next

1. Decide Conjecture I. First test: is every invertible object of $T_{\mathcal B}$, for $\mathcal B$ holomorphic, a kink times a twist by a global symmetry, and does $\operatorname{Bim}(R)$ have a matching description of its invertible objects through $\operatorname{Out}(R)$? A mismatch would refute I and S for $\mathcal C=\mathrm{Vec}$.
2. Write K2 as a proof, from [DIT, Thm. 3.6] and Bisognano–Wichmann read in the source.
3. If S and K2 hold, prove that a half-sided position of $\mathcal C'$ with an invariant vector is the same as a net, by Guido–Longo–Wiesbrock applied to the endomorphism algebra of the absorbing object. That would be the categorified modular theory the card asks for, and would reduce UR0 to the existence of one position.
4. Ask the buddy to referee Z1, in particular the sign of the braiding in ⟨1⟩6.

## Files

- [sources.md](sources.md). Theorems read, with pages, and a list of what is recalled only.
- [not-solitons.md](not-solitons.md). N1, N2, N3.
- [centre-of-commutant.md](centre-of-commutant.md). Z1, Z2.
- [soliton-form.md](soliton-form.md). F1, F2, F3, K1, the open claims K2, S, I, the condition (G), and the answer to the card.
- [review-solitons.md](review-solitons.md), [review-topological-net.md](review-topological-net.md), [review-ground-state.md](review-ground-state.md).

## First formulation (14:28 UTC, kept for the record)

Q1. Is $\mathcal C'$ an invariant of $Z(\mathcal C)$ alone? Yes, [HP20, Thm. B]. Q2. Candidate structure: a categorified cyclic separating vector such that the bimodules of $\mathcal C'$ are the solitons. Corrected by N3: not in the given position. Q3. Existence. Open.

## Log

- 14:27 Ledger created before reading.
- 14:35 Sources read and recorded in [sources.md](sources.md): HP17, HP20, Hen15, Hen17.
- 14:39 [not-solitons.md](not-solitons.md) written.
- 14:41 Read `../opus/` at a checkpoint. The buddy has S1 and S2.
- 14:44 [centre-of-commutant.md](centre-of-commutant.md) written.
- 14:46 [soliton-form.md](soliton-form.md) written. DIT read for K1.
- 14:50 Second checkpoint on `../opus/`: Theorem T and the ground-state note. Three reviews written.
- 14:52 Ledger completed as the final report. Work continues on item 1 of "next" if quota allows. Any later result is logged below.
