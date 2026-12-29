# Contradictions, conventions and disputed steps

*Stage 2 of the [digest](README.md). Labels Conf-n are the reader's. Nothing is decided here. For each point the last column says what would settle it.*

**Question.** Where do the drafts disagree with each other, with the register or with themselves?

**In short.** I found no two statements that contradict each other when each is read with its hypotheses. The real risks are one shared import (F1), one shared citation on the index, and a few sentences in ledgers that say more than the study file proves.

## 1. Load-bearing imports that several drafts share

| | Point | Who depends on it | What would settle it |
|---|---|---|---|
| **Conf-1** | **Flag F1 of 04.** $\operatorname{Rep}\mathcal B\simeq(\operatorname{Rep}\mathcal A)_\Theta^0$ as *braided* categories is stated in the sources read and not proved there. 01 fable uses the same statement in Lemma S without a flag, and its referee accepted it. | Res-3, 5 to 8, 10 to 16, 18, and Comp-2, 4 to 6 through them. Not Res-1 in the version 4F4 | one reading of the original proof (credited to Böckenhauer, Evans and Kawahigashi, and to Müger), or a written proof, noted once in the register |
| **Conf-2** | **The index.** Pimsner–Popa constant, Jones–Kosaki index and Longo's index are identified without a read source. | 1F6 §2, 1O3 (4) by review finding F2, 3O1, 3O2 by review finding F2, so Res-20, 28, 29, 35 | one reading of Pimsner–Popa and of Longo or Kosaki for infinite factors |
| **Conf-3** | **ENO §5.1 and Proposition 4.56 of Drinfeld, Gelaki, Nikshych and Ostrik.** The author of 4O5, 4O6 records them as read, the referee has not read them. | Res-10 to 12 | the referee opens them |
| **Conf-4** | **KLM Corollaries 37 and 40.** Cited in 5O5 and 5O6, absent from that area's [source list](../05-correlators-and-positivity/opus/sources.md). Corollary 37 is recorded as read in 04, Corollary 40 (every sector is Möbius covariant) in [02 fable](../02-modular-geometry/fable/sources.md). | Res-24, 25 | nothing but a reference in that area |
| **Conf-5** | **Galindo–Hong–Rowell, Theorem 5.17** (flag F4), read as a statement only. | Res-11, Comp-6 | read the proof, or derive unitarity of the full extension from 4O10 |

## 2. Statements that sound contradictory and are not

| | Point | Resolution offered by the drafts or by comparison |
|---|---|---|
| **Conf-6** | Solitons equal to $\mathcal C\otimes\mathrm{Hilb}$ are *excluded* in 6F1, 6O1 and *realised* in 6O3. | the topological net has type I intervals and is not strongly additive. The no-go assumes no minimal projection. The authors agree |
| **Conf-7** | A trace *exists* on the Clifford net for every input (7O3), a trace *forces* pointed (5O8). | 7O3 is on neutral words. 5O8 needs fusion isometries and charge transporters inside the algebra. So the trace cannot extend to a charged shift system. Neither draft mentions the other |
| **Conf-8** | The solution set *always* contains the trivial point (5F2), the thermal set *never* does (5O7). | the unknowns differ. Opus says so in the [review](../05-correlators-and-positivity/opus/review-formulation-and-gaussian.md) |
| **Conf-9** | Quasi-free solutions are excluded (5F3), yet every charged vacuum has a *free* two-point function (7O5). | only the two-point function is free. [Comp-10](compositions.md#comp-10-a-charged-vacuum-of-a-simple-generator-is-not-quasi-free) |
| **Conf-10** | No net automorphism of square one lifts a certain involution (2O3), while full symmetry asks for a group that induces *every* autoequivalence (4F15). | full symmetry allows a larger finite group mapping onto the image, which is the content of Lemma K in 4F15. Neither draft mentions the other. A referee of either should check this point |
| **Conf-11** | Every category lives on every net by solitons (2O4), but on a holomorphic net only pointed categories act interval by interval (1O1), and a fixed lattice net bounds the group part of a category that acts (3O5). | solitons carry no finite-index subnet |
| **Conf-12** | "No canonical net" (2O3, 6F under Conjecture S) against UR0 as a statement for every $\mathcal C$. | existence is not a functor |
| **Conf-13** | (T) and (A) are both called the residue. | different classes. Equivalent once symmetries lift, [Comp-6](compositions.md#comp-6-one-symmetric-net-per-category-and-one-residue) |

## 3. Statements that outrun their proof

| | Sentence | Against | Settled by |
|---|---|---|---|
| **Conf-14** | 01 opus, ledger and closing section of [free-host](../01-holomorphic-host/opus/free-host.md): "faithful $\mathcal C$-action", "all but locality". | review finding F1, the fusion *hypergroup* acts and the acting category is not identified. [associator.md](../01-holomorphic-host/opus/associator.md) answers a neighbouring question and says so. 2O2 (4) claims the identification for its own model | a comparison of the two free models (Conj-29), or a direct computation in 1O3 |
| **Conf-15** | 02 fable, diagnostic on the split property, a type I factor between half-lines sharing the point at infinity. | [review-automatic](../02-modular-geometry/opus/review-automatic.md) argues that none exists. The sentence still stands in the draft | an edit by the author. No result uses it |
| **Conf-16** | 02 fable: "the equivalence of UR0 and UR0′ is **not** established in this note". 04 opus and 01 fable claim it. | a scope statement, not a disagreement | Res-1 |
| **Conf-17** | 07 fable, [ledger](../07-genus-and-arithmetic/fable/README.md): the free two-point function forces free fermions, so the buddy's object is too small. | withdrawn in the same author's [review](../07-genus-and-arithmetic/fable/review-clifford.md) | the ledger should say so |
| **Conf-18** | 05 fable: "all four conditions always have a solution with charged sectors" and "expected to be UR1". | the first is conditional there and closed by 1O5. The second rests on `dictionary.md`, which does not exist | writing the dictionary, or using 5O6 |
| **Conf-19** | 03 opus, ledger: UR0′ on lattice hosts "is reduced, up to a finite list". | exact for a prescribed graded dimension. The choice of $L$ and $d$ stays open, and the finite list means *some* category of the same dimension | wording |
| **Conf-20** | 06 opus, first text of [topological-net](../06-extended-field-theory/opus/topological-net.md): one property is missing. | rejected in review and withdrawn | done |
| **Conf-21** | The [card of direction 6](../06-extended-field-theory/README.md) suggests that solitons of the wanted net form the bicommutant category of $\mathcal C$. | refuted by both provers for $\mathcal C\otimes\mathrm{Hilb}$. For $\mathcal C'$ only the *position* is refuted | the coordinator may amend the card |

## 4. Conventions that do not match

| | Point | Digest | What to fix before joining proofs |
|---|---|---|---|
| **Conf-22** | "Conformal subnet" is Möbius covariant (01, 02, 04), contains the Virasoro net (03), or is diffeomorphism covariant (06, 4O7 N4). [conjecture.md](../conjecture.md#1-statements) does not say which. | Möbius covariant, others named | a decision in the conjecture file. Whether a finite-index extension of a diffeomorphism covariant net is again so is open in 4O1 §0 |
| **Conf-23** | $\mathfrak R$ and $\mathfrak U$, see [definitions §6](definitions.md#6-letters-that-collide). | Fable's | one letter per class |
| **Conf-24** | $\mathcal C$ or $\mathcal C^{\rm mp}$, left or right modules, which strand passes over. 4O1 and 6F4 give different sides. 7O2 and 5F1 have opposite braidings. | Def-8 | harmless for UR0 as a whole, not for a single category |
| **Conf-25** | (S), (C), (N), F1, F2, N1 to N4, Theorems E, F, M, S, T carry several meanings. | item numbers | relabel before anything enters the register |
| **Conf-26** | "The trivial net" is used as a net with $\operatorname{Rep}=\mathrm{Vec}$ in 04 opus, while several theorems exclude it. | a nontrivial holomorphic net | requested in Fable's [review](../04-closure-and-reduction/fable/review-relations.md) |
| **Conf-27** | "Host" is a pair (01) or a net (03, 04, 07). | Def-14 | – |

## 5. Tensions with the register

| | Row | Tension | Reader's view |
|---|---|---|---|
| **Conf-28** | [PR168](../../reconstruction/charged-zero-spaces/README.md), a second vacuum is a connected étale algebra | 05 fable links to a path that does not exist, and draws an analogy with condensates. | analogy only. The link has to be corrected |
| **Conf-29** | [PR70](../../reconstruction/closure-limits.md), six moves do not reach four named categories | 4F13 uses it to say that closure under graded extensions is not the missing move. | consistent. Lemma 8.3 of ENO is used in 1F4 through this row |
| **Conf-30** | [PR163](../../README.md), PR151 for all categories is equivalent to prime modular ones | 7F4 is the parallel for UR0. | consistent, separate proofs |
| **Conf-31** | [L50](../../chiral-groups.md), group-theoretical categories are realised | load-bearing in 4O4 for every twist $(G,\omega)$. | the row is reviewed. If its scope changes, Res-9 to Res-12 change |
| **Conf-32** | [UR0 and URD rows](../../README.md#realisation-without-a-lattice) | the digest gives no reason to change them. | several drafts carry signed acceptances the coordinator can act on, listed in [results §9](results.md#9-first-candidates-for-review) |

I found no draft that contradicts a reviewed row.

## 6. State of the files

- **Missing files that are linked.** `dictionary.md` in 05 fable, three times. `obstructions.md` in 01 fable, twice. `reconstruction/coexisting-vacua/README.md` from 05 fable. The first two were planned and not written, the third is a wrong path. `existence-decision.md` (05 fable), `thermal.md` (07 opus) and an `obstructions.md` of 02 fable are announced in ledgers only.
- **Headers that are out of date.** [heat-criterion.md](../03-explicit-subalgebras/opus/heat-criterion.md) still says "No review yet". The ledgers of 01 opus, 02 fable, 04 fable, 04 opus, 05 fable and 05 opus do not list their last files.
- **Time stamps.** 03 fable logs entries to 16:30 UTC, 05 opus one at 15:20, 05 fable one at 15:05 and 07 opus one at 15:00, and 02 fable says that its earlier stamps were guesses, although the wave stopped by 15:02 UTC according to the [guide](../README.md). The stated times are unreliable. The order of entries looks right.
- **Reviews planned and not written.** 04 opus on 04 fable (three files), 05 fable on 05 opus, 07 opus on 07 fable, and all of 02 opus.
