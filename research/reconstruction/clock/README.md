# Mobile fusion and conformal dynamics

*22 December 2026 · PR117–PR123*

Three independent analytic attempts examine how coherent, mobile fusion could produce conformal dynamics. They give obstruction arguments and finite-size results. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) remains open. Signed checks record historical verdicts on the [submitted texts](#source-provenance). The [claim register](../../README.md) records accepted scope. The original PR117 §11 proposal is superseded by PR122 §10. Use the later checks where they narrow an earlier claim.

## What to read first

1. Read [PR119 §7](opus.md#7-how-the-clock-mechanism-is-replaced) for the idea of moving coherent addition into a spatially rotated bond.
2. Read [PR122’s selection conjecture](astra-followup.md#10-the-remaining-selection-conjecture-and-the-exact-missing-step), lines 988–1039, for the precise uniform quantifiers. Its mixed charged measurement is defined in §5 of that document.
3. Read [PR123 §§1, 3 and 5](astra-opus-check.md#1-signed-verdict-on-cad-aae-and-b) for the scope of the checked implications and [§7](astra-opus-check.md#7-consolidated-answer-to-the-selection-question) for the consolidated assessment. New statements P1–P6 in that file remain proposals.

## The open selection conjecture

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

  For a fixed $t>0$ and some simple $z$ with $\operatorname{Hom}(Fz,1)=0$, require $\liminf_N Z_z(2t)|C_z(t)-C_1(t)|>0$. Impose the uniform shorter-time Hilbert–Schmidt bound in PR122 §10 on both labels. The heat weight prevents scoring a signal just by normalising a disappearing sector. This is a proposed additional test, stronger than PR0. It excludes a branch living entirely on a common independent spectator under the factorisation assumptions of PR122 R6.
- If the PR1 estimates hold, the physical conclusion gives word and regular-height nets on common subsequences, the localized centre, and the oriented inclusion with multiplication and real time. Full marked sequence convergence requires the extra comparison hypotheses of [PR17](../comparison.md).

The precise finite-list version fixes the margins, error sequence, lower size, label, arc and temperatures before increasing the upper cutoff. One bond pair must work simultaneously for the whole finite list. Compactness then supplies a fixed pair if all the lists are feasible. Proving feasibility and producing a finite-data way to select the pair are outstanding. The stronger formulation above also calls for explicit mobility. Short-word lower bounds hold inside the strict region of the family. Membership of a limit point in that region cannot be inferred merely from approximation by strict points.

## Evidence and limits

| Question | Where to check | Scope and caveats |
|---|---|---|
| Can each local clock move have the vacuum as a common zero? | [PR119 A](opus.md), [PR118 Theorem 1](neon.md), [PR117 A](astra.md), [checks](astra-opus-check.md) | A common zero is excluded under the stated hypotheses. Exact categorical identities can still hold. [L94](../../uniform-inverse.md) supplies the separate inverse construction. |
| Can a transported fusion word be inert? | [PR117 F–H](astra.md), [PR120’s check](neon-followup.md), [PR119 B](opus.md) | Extensive residual degrees of freedom cannot be left arbitrarily cheap under the heat assumptions. |
| Is the finite-size joint ground simple? | [PR119 C(a–d)](opus.md), [PR123 §1](astra-opus-check.md) | Checked in the stated strict reflected class. No uniform scaled lower bound follows. C(e) lacks a full independent check. |
| Can coherent fusion still be massive? | [PR119 D(a–b)](opus.md), [PR123 §§3–4](astra-opus-check.md) | Checked for compatible simple standard-cup algebras. The stronger extensive branch-deletion and high-occupation result P3 awaits a further check. |
| Does reweighting two cup patterns suffice? | [PR119 E](opus.md), [PR123 §5](astra-opus-check.md) | For this family, only balance and strand dimension at most two survive the exclusions. The below-two positive result uses the recorded resolution and analytic inputs. The balanced endpoint two remains open. E(c) uses the cited random-cluster results with the qualifications of the check. The scope is the two-parameter family of alternating cup bonds. |
| What failed in the first explicit proposals? | [PR121’s check and counterargument](neon-critical.md), [PR122 §§6–9](astra-followup.md) | PR121 C1 gives a confinement counterargument to the first PR117 §11 proposal, which PR122 §10 supersedes. The pointed confinement argument has a root-record and exponent correction in PR122 §7. Broader R7 and higher-field R12–R13 still require independent review. |
| Can a neutral stress correlation alone establish participation? | [PR120 §3](neon-followup.md), [PR122 §§4–5](astra-followup.md) | Use the corrected density when discussing the first harmonic. The mixed charged measurement is a separate conjectural requirement. |

For the two-cut gap inequality use physical excitation eigenmatrices. The proposed extension in PR123 P2 uses the true complement. Tracelessness on the whole auxiliary direct sum alone can leave zero-cost vectors.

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
