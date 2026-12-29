# 6. Extended field theory and bicommutant categories

*Stage 1 of the [digest](README.md). Everything below is proposed. Buddy verdicts are reported, no status changes. Item numbers such as 6F1 are the reader's.*

**Question.** What did the pair on [direction 6](../06-extended-field-theory/README.md) claim about recovering a net from the bicommutant category of $\mathcal C$, and about the structure that would be equivalent to UR0?

**In one paragraph.** Both provers refute the expectation on the card, that the bicommutant category $\mathcal C\otimes\mathrm{Hilb}$ or its commutant $\mathcal C'$ in the given position is the soliton category of a net. Fable computes the centre of $\mathcal C'$ and shows that an abstract equivalence of the solitons with $\mathcal C'$ would still suffice. Opus writes down, for every category, a continuum net that has the wanted solitons and sectors and none of the analytic properties. Nothing found produces the geometry. This is the best refereed pair of the wave, with six signed reviews and all objections adopted.

## Fable, [`06-extended-field-theory/fable/`](../06-extended-field-theory/fable/README.md)

**Aim and reach.** Decide which category can be the solitons and which structure gives UR0. The ledger is written as a final report at 14:52 UTC, with a list of next steps not begun. All files are complete.

| Item | Label and place | Statement as claimed | Kind and state | Scope | Sources | Buddy |
|---|---|---|---|---|---|---|
| 6F1 | **N1**, [not-solitons](../06-extended-field-theory/fable/not-solitons.md#result-n1) | For an irreducible net in Henriques' sense whose interval algebras have no minimal projection (H), $T^\pm_{\mathcal A}$ is not equivalent to $\mathcal C\otimes\mathrm{Hilb}$ even as a linear category. No finite index needed. | no-go, complete Lamport proof | every unitary fusion category | read (Henriques, Henriques–Penneys) | **accepted as stated**, stronger than 6O1 output 1 |
| 6F2 | **N2, N3**, [not-solitons](../06-extended-field-theory/fable/not-solitons.md#consequences) | N2, the two constructions of bicommutant categories, from fusion categories and from nets, have disjoint images under (H). N3, no autoequivalence of $\operatorname{Bim}(R)$ carries $(\mathcal C',\mathcal C'')$ to $(T^\pm_{\mathcal A},T^\mp_{\mathcal A})$ for a finite-index net. | no-go, short deductions | every unitary fusion category | read | **accepted as stated** |
| 6F3 | **Z1**, [centre-of-commutant](../06-extended-field-theory/fable/centre-of-commutant.md#result-z1) | $Z(\mathcal C')\simeq(Z(\mathcal C)\otimes\mathrm{Hilb})^{\rm rev}$ as braided dagger tensor categories, with the equivalence written down. | theorem, complete Lamport proof | every unitary fusion category | read | **accepted as stated**, sign of the braiding recomputed |
| 6F4 | **Z2, F2**, [centre-of-commutant](../06-extended-field-theory/fable/centre-of-commutant.md#consequence-z2), [soliton-form](../06-extended-field-theory/fable/soliton-form.md#f2-an-abstract-equivalence-with-the-commutant-suffices) | If a finite-index net has $T_{\mathcal A}\simeq\mathcal C'$ as abstract dagger tensor categories, then $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)^{\rm rev}=Z(\mathcal C^{\rm mp})$. | theorem, complete | every unitary fusion category, diffeomorphism covariant nets | read | **accepted as stated** |
| 6F5 | **F1**, [soliton-form](../06-extended-field-theory/fable/soliton-form.md#f1-the-centre-form) | $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$ iff $Z(T_{\mathcal A})\simeq Z(\mathcal C)\otimes\mathrm{Hilb}$. So under diffeomorphism covariance UR0 for $\mathcal C$ says that some finite-index chiral net has solitons with this centre. | equivalence, complete. A translation of Henriques' Theorem A | every unitary fusion category, diffeomorphism covariant nets | read | **accepted as stated**, "no new existence information" |
| 6F6 | **F3, K1**, [soliton-form](../06-extended-field-theory/fable/soliton-form.md#k1-kinks-the-soliton-category-contains-a-copy-of-the-positive-reals) | F3, the position of the solitons is a reflected pair. K1, a diffeomorphism covariant net has irreducible solitons of index one labelled by $\mathbb R_+$, the kinks. | F3 deduction, K1 cited theorem | every diffeomorphism covariant net | read (Del Vecchio–Iovieno–Tanimoto) | **accepted** |

**Conjectures and open claims.** [All in soliton-form](../06-extended-field-theory/fable/soliton-form.md#open-claims-and-conjectures).

- **K2** (sketch). The Connes class splits as $\delta_t\cong k_t^+\boxtimes k_{-t}^-$ into kinks at the two end points. In the position of Henriques and Penneys the class would lie in $\mathcal C'$ instead (recalled).
- **Geometric position** (proposed definition). A representation $\pi\colon T\to\operatorname{Bim}(S)$ is *half-sided* if $\delta_t\cong\pi(k_t)\boxtimes k'_{-t}$ with $k_t\in T$, $k'_t\in T'$ invertible and $\pi(k_t)\notin T'$.
- **Conjecture S.** $\operatorname{Rep}_f\mathcal A\simeq Z(\mathcal C)$ implies $T_{\mathcal A}\simeq(\mathcal C^{\rm mp})'$. It would turn 6F4 into an equivalence and show that no net can be canonical.
- **Conjecture I**, the case $\mathcal C=\mathrm{Vec}$. $T_{\mathcal B}\simeq\operatorname{Bim}(R)$ for holomorphic $\mathcal B$. It would give every $\mathcal C$ a soliton action on every holomorphic net.
- **(G)** (UR0′ in this language, resting on recalled facts and on Conjecture I). For some holomorphic $\mathcal B$ the soliton action of $\mathcal C$ can be chosen so that its subfactor $N_\beta\subset\mathcal B(I_-)$ satisfies $U(g)N_\beta U(g)^*\subset N_\beta$ whenever $gI_-\subset I_-$.

**Obstructions and dead ends.** $\mathcal C\otimes\mathrm{Hilb}$ is never the soliton category (6F1). An action by *defects* in the three-category of nets would force integral dimensions (heuristic from recollection). The abstract bicommutant category is blind to the conformal structure if S holds.

**Reviews by Fable.** [solitons](../06-extended-field-theory/fable/review-solitons.md), S1 and S2 accepted. [topological-net](../06-extended-field-theory/fable/review-topological-net.md), items 1, 2, 5 and the equivalence in 3 accepted with amendments, the fusion in 3 and item 4 not reviewed, the reading that no parameter is left rejected. [ground-state](../06-extended-field-theory/fable/review-ground-state.md), P1 accepted, P2 conditionally, the conclusion that one thing is missing rejected.

## Opus, [`06-extended-field-theory/opus/`](../06-extended-field-theory/opus/README.md)

**Aim and reach.** From "a net is a choice of geometry on the bicommutant category" to the exact topological part of UR0. The ledger is a final report, revised after the reviews. All files are complete. Two planned notes were dropped, the free one-sided vacuum as a duplicate of pair 2 and a chord process as failed.

| Item | Label and place | Statement as claimed | Kind and state | Scope | Sources | Buddy |
|---|---|---|---|---|---|---|
| 6O1 | **S1**, [solitons](../06-extended-field-theory/opus/solitons.md#s1-solitons-differ-from-the-fusion-category-and-from-its-commutant) | For an irreducible finite-index net with interval algebras not of type I, $T^\pm_{\mathcal A}\not\simeq\mathcal D\otimes\mathrm{Hilb}$, and $(T^+_{\mathcal A},\iota^+)$ is not equivalent to $(\mathcal D',\text{inclusion})$, for every unitary fusion $\mathcal D$. | no-go, complete Lamport proof by absorbing objects | every unitary fusion category | read | accepted, one sentence added on request |
| 6O2 | **S2**, [solitons](../06-extended-field-theory/opus/solitons.md#s2-no-möbius-action-on-a-tensor-category-is-canonical) | A homomorphism from the Möbius group to the classes of autoequivalences of a tensor category that is invariant under all autoequivalences is trivial. | result, complete, small reach | every tensor category | self-contained | accepted, "its reach is small" |
| 6O3 | **Theorem T, Lemmas R, A, E**, [topological-net](../06-extended-field-theory/opus/topological-net.md#2-statement) | $\mathcal A_{\mathcal C}(I)=\operatorname{End}(F(I))$ with $F(I)=\bigoplus_nL^2(\Delta_n(I))\otimes X^{\otimes n}$. (1) Locality, split, inner covariance, vacuum axiom hold, interval algebras are finite sums of type I factors. (2) Strong additivity fails unless $\mathcal C\simeq\mathrm{Vec}$. (3) Solitons are $\mathcal C\otimes\mathrm{Hilb}$. (4) Sectors are $Z(\mathcal C)\otimes\mathrm{Hilb}$. (5) $\operatorname{Diff}^+(S^1)$ acts, rotations unbounded below. (6) No irreducible sector has positive energy. | construction and theorem, complete Lamport proof. Author lists what is not checked in (3) fusion and the braiding in (4) | every unitary fusion category | read (Bartels–Douglas–Henriques) | (1), (2), (5) and the categories in (3) accepted. Fusion in (3), (4), (6) and later additions not reviewed |
| 6O4 | **P1**, [ground-state](../06-extended-field-theory/opus/ground-state.md#p1-when-a-ground-state-exists) | A translation net has a ground state iff the closed left ideal generated by energy-lowering elements is proper. | equivalence, complete | every translation net | self-contained | accepted |
| 6O5 | **P2**, [ground-state](../06-extended-field-theory/opus/ground-state.md#p2-from-a-ground-state-to-a-conformal-net) | A ground state with unique invariant vector and $\dim H>1$ gives a strongly additive Möbius covariant net with type III$_1$ factors. | theorem, complete. ⟨1⟩5 replaced after the review | every translation net | read (Guido–Longo–Wiesbrock) | accepted conditionally on the citations, new step unreviewed |

**Open.** Name a translation-invariant subnet of $\mathcal A_{\mathcal C}$ with a ground or thermal state and compute its sectors. **Withdrawn after review:** that one property is missing from Theorem T and that its flow leaves no free parameter.

**Failed attempts recorded.** A Möbius-invariant chord process labelled by $\mathcal C$. Generalised free fields with a constant braiding. The inclusion $\mathcal B(I)^{\mathcal C}\subset\mathcal B(I)$ alone does not determine $\mathcal C$, for pointed categories it does not see the 3-cocycle (remark).

**Reviews by Opus.** [N1–N3](../06-extended-field-theory/opus/review-not-solitons.md), [Z1, Z2](../06-extended-field-theory/opus/review-centre-of-commutant.md) and [F1–F3, K1](../06-extended-field-theory/opus/review-soliton-form.md) accepted as stated. A warning on Conjectures S and I, marked heuristic, that a dependence on the central charge modulo 24 is to be expected, and a testable necessary condition for I.

## Reader's flags

- **"Solitons $\mathcal C\otimes\mathrm{Hilb}$" is excluded and realised in the same folder.** 6F1 and 6O1 assume strong additivity and no minimal projections. 6O3 fails both. There is no contradiction and the drafts say so.
- **6O3 is kinematics.** Any functor $F$ with $F(I_1\cup I_2)=F(I_1)\otimes F(I_2)$ gives the same result. The digest lists it as a consistency statement.
- **6F5 and (H).** Both use nets in the sense of Bartels–Douglas–Henriques, diffeomorphism covariant and strongly additive. Pairs 1, 3 and 4 work with Möbius covariance. The type of the local algebras, which gives (H), is recalled. 6O5 ⟨1⟩5 derives type III$_1$ for Möbius covariant nets from a read source.
- **"The card's phrase"** that both provers refute is an expectation on the card, not a claim of the literature.
- **6F4 needs $T_{\mathcal A}\simeq\mathcal C'$, while the refuted statement is about the pair.** The first is open. A reader of the results alone could think that both are excluded.
- **6O5 is superseded** by pair 5's Theorem T by its own author's words, with the converse and without continuity.
- **Orientation.** 6F4 produces the centre of $\mathcal C^{\rm mp}$. For all categories at once this changes nothing.

## Comparison

- **Found independently by both.** That the solitons are neither $\mathcal C\otimes\mathrm{Hilb}$ nor the pair $\mathcal C'$. Fable's proof is shorter and needs less.
- **Fable alone.** The centre of $\mathcal C'$, UR0 as a statement on the centre of solitons, kinks and a proposed half-sided position.
- **Opus alone.** The explicit topological net, the criterion for ground states, no canonical Möbius action.
- **Who corrects whom.** Fable's objections made Opus withdraw two readings. Opus warns that Conjectures I and S need a condition on the central charge, which Fable had left open.
- **The card's decisive question.** *Does the bicommutant category determine a net canonically?* Not with $\mathcal C\otimes\mathrm{Hilb}$. With $\mathcal C'$ open, and under Conjecture S never canonically. *Which extra structure is equivalent to UR0?* The claimed equivalence 6F5 restates UR0. The proposed half-sided position is a definition with two unproved inputs.
