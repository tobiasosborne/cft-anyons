# When does a positive quarter turn confine every charge?

*22 December 2026 · PR141, a guide to signed material. The statement and proofs are in the [positive-turn supplement](../../reviews/reconstruction/clock/positive-turn-confinement.md) by Claude Opus 5.6. The [GPT-6.2 Sol review](../../reviews/reconstruction/clock/positive-turn-sol.md) accepts them with one narrowed application. This page adds no proof. [Clock guide](README.md) · [Register](../../README.md)*

**Question.** [PR122 R7](astra-followup.md#6-a-proposed-large-dimension-obstruction-to-both-branching-rules) confines two explicit branching rules at large dimension. Which nearest-neighbour bonds with positive turns are confined for the same reason?

**Setting of C1 and C2.** The site is $Y=0\oplus U$ with one named vacancy $0$, a symmetrically self-dual $U$ and generating $Y$. Two reflection-symmetric Hermitian bonds alternate on rings of $n\in4\mathbb N$ sites, and both have positive quarter turns. No block has exactly one occupied leg. Write $f$ for the unit energy per site, $k_i$ for the pair creation coefficients and $C_i$ for the blocks with four occupied legs. The [signed statement](../../reviews/reconstruction/clock/positive-turn-confinement.md#1-statement) fixes the norms and the normalisation.

| Output | What is accepted |
|---|---|
| C1 | The bulk error is bounded. The positive turns bound the hop, the diagonal and the three-leg blocks. If $f>0$, $\max_i\lVert k_i\rVert\le f/200$ and $\max_i\lVert C_i\rVert_2\le10^{-4}f$, then $\Lambda_{z,n}\le nf-f/50$ for every simple $z$ with $\operatorname{Hom}(Fz,1)=0$ and every $n\in4\mathbb N$ with $n\ge8$. |
| C2 | Suppose such a chain passes the joint gap, the joint heat bound and local preparation of PR1 on an unbounded subset of $4\mathbb N$. Then $f>0$ and at least one of those two coefficient bounds fails. |
| C3 | Under the hypotheses of PR122 R5, split the density into $q$ fixed parts. At each nonunit label and large size, some part carries at least the fraction $1/q$ of the lower bound for the charged contrast of the total energy. The part can depend on the label and the size. |
| C4 | A two-sided form bound on a centred zero harmonic controls the ordered levels of the perturbed chain. The application to the balanced two-cup line shows that this bound can fail for a selected part of a passing density. |

**Scope.**

- C1 and C2 concern bonds. They exclude no category. A light occupied species with a large pair amplitude, or a large term between two occupied sites, evades them.
- C4 concerns the centred zero harmonic. It gives no estimate for the harmonics $\pm1$ used in the selection conjecture of PR122 §10.
- The constants are not optimised.
- C1 uses the resummation steps R7a–R7c of PR122, not its dimension threshold.

**Editions.**

| File | SHA-256 |
|---|---|
| [Supplement, reviewed edition](../../reviews/reconstruction/clock/positive-turn-confinement.md) | `5ad25d80a7d10b86bfbf8ca09449a44eb88cf06f40a0576219850bc06f7e4f39` |
| [Sol review](../../reviews/reconstruction/clock/positive-turn-sol.md) | `ed45a88bc4430f097b25a1ae404ad163cddc2f9223b523f6d9724061875fe510` |

The header and signature of the supplement still say that its review is outstanding. They were left unedited so that the reviewed hash stays valid. The [reconciliation report](../../reviews/reconstruction/clock/reconciliation-opus.md#2-verdicts) records the acceptance.
