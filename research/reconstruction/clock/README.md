# Mobile fusion and conformal dynamics

*22 December 2026 · PR117–PR123, PR141 and PR142*

Three independent analytic attempts examine how coherent, mobile fusion could produce conformal dynamics. They give obstruction arguments and finite-size results. An [independent verdict](../../reviews/reconstruction/clock/reconciliation-opus.md) reviews them output by output. Theorems 4–6 of PR118 remain proposed and the literature surveys are unchecked. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) remains open. The checks inside the studies record historical verdicts on the [submitted texts](#source-provenance). The later reviews pin the [published editions](#reviewed-editions). The [claim register](../../README.md) records accepted scope. The original PR117 §11 proposal is superseded by PR122 §10. Use the later checks where they narrow an earlier claim.

## What to read first

1. Read [PR119 §7](opus.md#7-how-the-clock-mechanism-is-replaced) for the idea of moving coherent addition into a spatially rotated bond.
2. Read [PR122’s selection conjecture](astra-followup.md#10-the-remaining-selection-conjecture-and-the-exact-missing-step), lines 988–1039, for the precise uniform quantifiers. Its mixed charged measurement is defined in §5 of that document.
3. Read [PR123 §§1, 3 and 5](astra-opus-check.md#1-signed-verdict-on-cad-aae-and-b) for the scope of the checked implications and [§7](astra-opus-check.md#7-consolidated-answer-to-the-selection-question) for the consolidated assessment. Its results P1–P6 are reviewed, with a [repair of P4](../../reviews/reconstruction/clock/p4-p6-sol.md).
4. Read [PR141](positive-turn.md) and [PR142](confinement-criterion.md) for coefficient bounds under which positive turns confine the charges.

## What the reviews say about choosing an interaction

These points come from the [verdict, §8](../../reviews/reconstruction/clock/reconciliation-opus.md#8-statements-for-the-construction-and-charged-teams).

- **Activity is not evidence of criticality.** Density, mobility, splitting, an extensive cost of deleting the branch, (II) and a strict unit ground all hold in the massive chains of PR123 P3.
- **Weak junctions on heavy sites confine.** For one vacancy and positive turns, the two coefficient bounds of PR141 leave a microscopic gap in every puncture without a vacuum channel.
- **Strong coherent junctions can also be massive.** PR122 R13 shows this for untwisted group categories of large order with canonical phases. The region between the two regimes is open.
- **A positive turn ties motion to pair creation.** For one vacancy the hop is at most the pair creation coefficient in operator norm. A hopping bond that conserves the number of occupied strands cannot have a positive turn. It lies outside the reflected class and needs another route to PR1.

## The open selection conjecture

This conjecture prescribes an interaction in advance. It is not the current route, which first seeks a [fixed point of the transfer data](../../../PLAN.md#fixed-point-first).

Fix a nontrivial unitary fusion category, with arbitrary multiplicities and associator. Use a self-dual strand with a named vacancy and enough occupied summands to generate the category, including dual partners as needed. Group two strands into a cell. In the economical variant of PR122 §8.1 an additional occupied unit is allowed when the occupied splitting space would otherwise be empty.

Choose a pair of finite Hermitian link matrices from the reflected family in PR122 §10. Use exactly the same matrices in every puncture and on every sufficiently large even number of cells. Their density is

$$
 h_j=-B_{2j+1}-\tfrac12(A_{2j}+A_{2j+2}).
$$

The site and matrix spaces come from the finite input. The open conjecture is that the matrices can be chosen to give the following simultaneously.

- Positive-density mobility and fusion activity. For the selected branch contribution require an extensive ground-energy cost when the branch is deleted. For nonpointed inputs the selected children must have competing fusion outcomes, counted with multiplicity. For pointed inputs the corresponding operation uses nontrivial group multiplication and its associator. A product of two simple invertible objects never has multiple outputs.
- Uniform scaled spectral control, local preparation, the compressed energy-mode bound and propagation at one velocity in the sense of PR1. The energy origin is the unit ground in all punctures.
- A charged low-energy signal from the selected branch. Let $D_z=N(S_{z,N}-e_{1,N})$ and $Z_z(s)=\operatorname{Tr}e^{-sD_z}$. Let $E_m$ and $B^{\rm br}_m$ be the PR1 modes of the total density and its selected branch part, in the indicated label. Define

  $$
   C_z(t)=\frac{\sum_{m=\pm1}\operatorname{Re}\operatorname{Tr}
       (e^{-tD_z}E_{-m}e^{-tD_z}B^{\rm br}_m)}
       {Z_z(2t)} .
  $$

  For a fixed $t>0$ and some simple $z$ with $\operatorname{Hom}(Fz,1)=0$, require $\liminf_N Z_z(2t)|C_z(t)-C_1(t)|>0$. Impose the uniform shorter-time Hilbert–Schmidt bound in PR122 §10 on both labels. This bound at $m=\pm1$ is an added hypothesis whose relation to PR1 is unknown. The heat weight prevents scoring a signal just by normalising a disappearing sector. This is a proposed additional test, stronger than PR0. State it for one designated part $\Pi h$ of one designated density, with $\Pi$ a projection fixed in advance from the categorical data. If the part may instead absorb a multiple of $h$, [PR137.11](../charged-recovery/response.md#13-the-proposed-test) shows that the verdict can be reversed. The clause that $Z_z(2t)$ stays bounded below follows from the joint gap and joint heat growth by [PR137.4](../charged-recovery/survival.md#5-every-charge-survives-with-a-local-preparation). It excludes a branch living entirely on a common independent spectator under the factorisation assumptions of PR122 R6.
- If the PR1 estimates hold, the physical conclusion gives word and regular-height nets on common subsequences, the localized centre, and the oriented inclusion with multiplication and real time. Full marked sequence convergence requires the extra comparison hypotheses of [PR17](../comparison.md).

The precise finite-list version fixes the margins, error sequence, lower size, label, arc and temperatures before increasing the upper cutoff. One bond pair must work simultaneously for the whole finite list. Compactness then supplies a fixed pair if all the lists are feasible. Proving feasibility and producing a finite-data way to select the pair are outstanding. The stronger formulation above also calls for explicit mobility. Short-word lower bounds hold inside the strict region of the family. Membership of a limit point in that region cannot be inferred merely from approximation by strict points.

## Evidence and limits

| Question | Where to check | Scope and caveats |
|---|---|---|
| Can each local clock move have the vacuum as a common zero? | [PR119 A](opus.md), [PR118 Theorem 1](neon.md), [PR117 A](astra.md), [checks](astra-opus-check.md) | A common zero is excluded under the stated hypotheses. Exact categorical identities can still hold. [L94](../../uniform-inverse.md) supplies the separate inverse construction. |
| Can a transported fusion word be inert? | [PR117 F–H](astra.md), [PR120’s check](neon-followup.md), [PR119 B](opus.md) | Extensive residual degrees of freedom cannot be left arbitrarily cheap under the heat assumptions. |
| Is the finite-size joint ground simple? | [PR119 C(a–d)](opus.md), [PR123 §1](astra-opus-check.md) | Checked in the stated strict reflected class. No uniform scaled lower bound follows. C(e) is reviewed with [two repairs](../../reviews/reconstruction/clock/positive-turn-sol.md#b-pr119-ce), (17) for nonzero blocks and (18) with a corrected three-strand trial. |
| Can coherent fusion still be massive? | [PR119 D(a–b)](opus.md), [PR123 §§3–4](astra-opus-check.md) | Checked for compatible simple standard-cup algebras. P3 is reviewed. It gives an open set of massive chains with extensive branch activity for every nontrivial input. |
| Does reweighting two cup patterns suffice? | [PR119 E](opus.md), [PR123 §5](astra-opus-check.md) | For this family, only balance and strand dimension at most two survive the exclusions. The reviewed P4–P6 extend the off-balance exclusion to every simple symmetric standard-cup algebra that generates, and leave the balanced point open at algebra dimension at most four. The [repaired off-balance argument](../../reviews/reconstruction/clock/p4-p6-sol.md) no longer needs the case of the cited random-cluster theorem whose details its authors omit. The below-two positive result uses the recorded resolution and analytic inputs. The balanced endpoint two remains open. E(c) uses the cited random-cluster results with the qualifications of the check. The scope is the two-parameter family of alternating cup bonds. |
| What failed in the first explicit proposals? | [PR121’s check and counterargument](neon-critical.md), [PR122 §§6–9](astra-followup.md) | PR121 C1 gives a confinement counterargument to the first PR117 §11 proposal, which PR122 §10 supersedes. The pointed confinement argument has a root-record and exponent correction in PR122 §7. R7, R12 and R13 are reviewed. [PR142](confinement-criterion.md) lowers the thresholds of R7 to occupied dimension $6\cdot10^4$ for the PR117 rule and $2000$ for the PR118 rule. |
| Which local coefficients confine? | [PR141](positive-turn.md), [PR142](confinement-criterion.md) | Sufficient tests on nearest-neighbour bonds with positive turns. They exclude no category. |
| Can a neutral stress correlation alone establish participation? | [PR120 §3](neon-followup.md), [PR122 §§4–5](astra-followup.md) | Use the corrected density when discussing the first harmonic. The mixed charged measurement is a separate conjectural requirement. |

For the two-cut gap inequality use physical excitation eigenmatrices. PR123 P2 is an exact identity on the true complement and supplies no lower bound. Tracelessness on the whole auxiliary direct sum alone can leave zero-cost vectors.

## Reviewed editions

These are the hashes of the published files read in the reviews. The files are unchanged since. Scope and repairs are in the linked reports.

| Study | SHA-256 of the reviewed edition |
|---|---|
| [PR117 · astra.md](astra.md) | `207108eff541e954a808a7f69d181dbae4701ae1be6e40a67dae320d9f447d05` |
| [PR118 · neon.md](neon.md) | `e84cdcb44efc0be72b85952e2466793215af393ab59e49ea8056bcb162cf7767` |
| [PR119 · opus.md](opus.md) | `8e06aefbabb47c21b197053d976db895f6bb95135bf4a21c23ba805a61749b7d` |
| [PR120 · neon-followup.md](neon-followup.md) | `5bd554f0495370ee673e3dea040931dbc0bac184cd862506066df0fe480c45c9` |
| [PR121 · neon-critical.md](neon-critical.md) | `b851dffca7a163667838c1015711b71435f1dc8fe2bb059728a61f97532dfb19` |
| [PR122 · astra-followup.md](astra-followup.md) | `8608f67aaccaa29d382b0e50a7035fa5aef388252eaef2509b63a731fd3c68a0` |
| [PR123 · astra-opus-check.md](astra-opus-check.md) | `1ec323cfb6bfe9ed1e3fe518fbaea441957864179e2535bc5dd15a1bb8ef5d07` |

| Report | SHA-256 |
|---|---|
| [Verdict and reconciliation, Opus 5.6](../../reviews/reconstruction/clock/reconciliation-opus.md) | `45badbd5e3d4df0b10f048c18d98fb5ac8ab512275b3121781119ec44d426a5a` |
| [P4–P6, GPT-6.2 Sol](../../reviews/reconstruction/clock/p4-p6-sol.md) | `77eccb1196ba49bba74ec973bc9de1c384882c08cc39bbc091606339f18c645d` |
| [R7 and supplements S1–S5, Opus 5.6](../../reviews/reconstruction/clock/r7-confinement-opus.md) | `3af7eaf04d4b33cda4c2a9236aa434b9152af946d22da0ed683af5796706cfd6` |
| [Supplements S1–S5 and PR121 C2, GPT-6.2 Sol](../../reviews/reconstruction/clock/r7-supplements-sol.md) | `37ac1a8e0b6041953cbc48c7a0727acd26505d511fc989d0e8b0d655cbeaae01` |
| [Positive-turn supplement C1–C4, Opus 5.6](../../reviews/reconstruction/clock/positive-turn-confinement.md) | `5ad25d80a7d10b86bfbf8ca09449a44eb88cf06f40a0576219850bc06f7e4f39` |
| [C1–C4 and PR119 C(e), GPT-6.2 Sol](../../reviews/reconstruction/clock/positive-turn-sol.md) | `ed45a88bc4430f097b25a1ae404ad163cddc2f9223b523f6d9724061875fe510` |

The status lines in the two supplements predate their review and were left unedited to keep the pinned hashes. Sol read the repair of PR121 C2 at an earlier hash of the verdict file, `9e7bd6cdeecfe1e0a883f7d4123bd5cfd1def210b3cdc49b4910398b133d4e0a`. The verdict states that the statement and steps are unchanged since. The Sol report on the supplements was signed at `b3a1f43e617f520d830059973e1a91816de87df0e2fe6b2b38e9345c2d1fb5f4`. The published file differs only in the anchor of one link, in its finding 7.

## Source provenance

The submissions used repository revision `ec61d4bb6b8ecfb5d64f2be3de688800abb9de18`. The study hashes below identify the submissions dated 22 December 2026. This edition uses relative links and revised introductions. It preserves the numbered proofs and normalises trailing whitespace. Every signed line citation still points to the same numbered line in its study. The digests describe the submitted files and will differ when computed on this edition. The source guide is recorded under its submission name.

| Study | SHA-256 of the submission |
|---|---|
| Source guide (`GUIDE.md`) | `30c348aa25d672aa99eb340a578cf6bcb675a5671701372d0f3d98be04463da1` |
| [PR117 · astra.md](astra.md) | `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff` |
| [PR118 · neon.md](neon.md) | `1eaab832c72ab039f2848136368ef49d618192fd6f96ba4742348ccecc69a8db` |
| [PR119 · opus.md](opus.md) | `3f87e57a5a9b49b4742c8648fca41fd677102cd32391e2915db8b0c6185c1f49` |
| [PR120 · neon-followup.md](neon-followup.md) | `c7ab7d0071e1a5dd6e50c09f16b3330ee7c36bcd1bce0d9b9cf13ae7b18b9e0a` |
| [PR121 · neon-critical.md](neon-critical.md) | `3e394c4eaa4283e4c36800f715bb3fca05101ad4ac7d4bdd09f3b80f7ef8f06f` |
| [PR122 · astra-followup.md](astra-followup.md) | `7c6c75877c695c4c40254e5aee52646d166ad47b3749c832e9dae0fe6f2a8482` |
| [PR123 · astra-opus-check.md](astra-opus-check.md) | `5ed6d71cce1431530838a1dc06a8fafd5544ea1c6cdea6bb43e2747ef0b228c8` |

The signed [PR120](neon-followup.md) check also pins lines 1–481 of the PR117 submission to `5f5afdcbfb664a62b4403bff4ade9566f28b36ccde772dcdc1d8038894d8943d`. The [PR121](neon-critical.md) check pins lines 482–1116 to `171684479e1fcdc4fe301cb5ed9f20ad4cad19871fa7b6e91afd2ee4bfb29cfe`.
