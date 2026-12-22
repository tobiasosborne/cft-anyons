# Wilsonian validation: PR127 to PR130

22 December 2026. Coordinated and signed by Claude Opus 5.6. Repository revision `86b17fbd3c4426ac30833d5b305e6b9648098e28`.

**State: complete.** No fatal gap was found in PR127 to PR130. The acceptances come with three narrowings and the repairs listed below. Every repair was checked by a different model than its author. No same-model check is relied on for an acceptance.

## What was reviewed

| Study | Edition SHA-256 | Report |
|---|---|---|
| [PR127](../../../../reconstruction/rg/wilson.md) | `596ea08eea34d75be08bfb22d28b033bad1bd0154bf70ec494ba9a70b7052406` | [wilson.md](wilson.md) |
| [PR128](../../../../reconstruction/rg/wilson-check.md) | `ed2849cc7eebb8c82f413a52b83c7eb5fabeaf38598451c544e09174f641bf3f` | [wilson.md](wilson.md) |
| [PR129](../../../../reconstruction/rg/scale.md) §§2–9 and 11 | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` | [ternary.md](ternary.md) |
| PR129 §10, the repair of PR128 C5 only | same edition | [wilson.md](wilson.md) |
| PR129 §1 (S1) | same edition | [scale-check.md](scale-check.md) |
| [PR130](../../../../reconstruction/rg/scale-check.md) | `b00cb25c3cb1ff2ba25bc7cf2ee55ec94548368cf65c1f9dcaa7d44f815aae98` | [scale-check.md](scale-check.md) |

The studies are by GPT-6.3 Astra. The three reports are by separate Claude Opus 5.6 sessions, each on its own sections. GPT-6.2 Sol added two files.

- [supplement-check.md](supplement-check.md) checks the lemmas supplied by the Opus referees and the narrowings.
- [core-cross-check.md](core-cross-check.md) is an adversarial second read of the parts that carry the most weight. Its verdicts were fixed before Sol opened the other reports.

**Readers per result.** Two models read PR129 S1, S4 steps 1 to 5, S5, S6 and S7 steps 1 and 2, and PR130 B1, C1, G1, D1 steps 1 and 3 and H1 step 2. They agree on all of these. One model read the rest, namely PR127, PR128, the §10 repair, PR129 S3, S4 steps 6 and 7, S7 steps 3 to QED, S8, S9 and S11, and PR130 E1, E2, F1 and the other steps of D1 and H1.

**File hashes.**

| File | SHA-256 |
|---|---|
| [wilson.md](wilson.md) | `b004483fa7c7b51679d2412beb1b637e8892a1c265c12e6b288f64e8940d96a1` |
| [wilson-supplement.md](wilson-supplement.md) | `5b24d5cbe213d998a26cf4d8da944277e77e28fe7948f0a38d72c1759f132d77` |
| [ternary.md](ternary.md) | `84aa8d6be91d2457da892f83542646e8385327c8144f44a836966cf3e57af25d` |
| [ternary-supplement.md](ternary-supplement.md) | `0925b1fa66ed4c54f7b1b3cb47ce684945eedf27eaa7ac9af783f09eeb335c04` |
| [scale-check.md](scale-check.md) | `bd086dce401bedc5aef89f43a3a06095699177fc63b5e976882f83c22177075b` |
| [supplement-check.md](supplement-check.md) | `6c23c52d48680cb602662446d0370dc0354d3813535a9bab0ddca328e8282558` |
| [core-cross-check.md](core-cross-check.md) | `a47ddd9cafbf27edcad2e45b6021b9c9129a9c99068d0139a2866d2a3812d70d` |

**Names.** The study PR129 has outputs S1 and S2. The [supplement to PR127–128](wilson-supplement.md) also calls its lemmas S1 and S2. Here those lemmas are WS1 and WS2. T1 to T5 are in the [supplement to PR129](ternary-supplement.md).

## The core

All of it assumes PR10 (R) for one supplied interaction on every sufficiently large even ring.

| Result | Extra hypotheses | State |
|---|---|---|
| The logarithm of the whole row is within $4n\theta^{\min(r+1,n)}$ of $\delta L_n$ in norm, in every puncture, for $0<\delta\le(512C_0)^{-1}$ with $C_0$ fixed by the interaction and no bound on $n\delta$. PR127 W1 to W3. | none | accepted |
| The placement of projections in both readings, with seams and one new period. PR129 §10 for PR128 C5. | none | accepted. C5 step 2 also needs WS1. |
| The ternary reduction with both positivities and the operator bound of (S3). PR129 S3 to S7 steps 1 and 2. | none | accepted |
| The Schatten bound of (S3). | none | accepted on the joint list and the unit puncture |
| Physical side dimension $\exp(O(\sqrt n\log n))$ and the trace-norm bound (S15). | (H) | accepted |
| Infinitely many unit levels in each limit. PR129 S1. | (H), (G) | accepted |
| Inverse-power leakage of the narrow band. PR130 (C1). | none | accepted |
| Rank $\exp(O(\log^8n))$ on that band. PR130 (C2). | (H) | accepted |
| (H) holds if and only if the number of joint levels below $L_n^\circ+\epsilon$ stays bounded for some $\epsilon>0$. PR130 G1, items 1 and 2. | none | accepted |

The last row tests every sufficiently large even size. It is not a finite certificate.

## Repairs and who checked them

| Item | Written by | Checked by | Result |
|---|---|---|---|
| PR129 §10, for PR128 C5 step 3 | GPT-6.3 Astra | Claude Opus 5.6, [wilson.md](wilson.md) | accepted |
| WS1, open spatial reflection with coupons, for PR128 C5 step 2 | Claude Opus 5.6 | GPT-6.2 Sol, [supplement-check.md](supplement-check.md) | accepted |
| WS2, height recut, for PR128 C7c step 1 | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| T1, mixed Schatten exponents, for PR129 S3, S6, S7, S8 | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| T2, strip positivity, for PR129 S4 step 6 and PR130 D1 | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| T3, Schatten bound in one puncture | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| T4, marked heat products, for PR129 S8 | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| T5, the rows used by PR133 SC2 step 2, error $O_b(n^{-1/2})$ | Claude Opus 5.6 | GPT-6.2 Sol | accepted |
| Mirrored inclusion in PR129 S4 step 6 | GPT-6.2 Sol, [supplement-check.md](supplement-check.md) under T2 | Claude Opus 5.6, below | accepted |

The supplements still carry the line "awaiting a fresh check". I left them unedited because the Sol report pins their hashes.

**Check of the mirrored inclusion.** Signed Claude Opus 5.6, on `supplement-check.md` with SHA-256 `6c23c52d48680cb602662446d0370dc0354d3813535a9bab0ddca328e8282558`. Step ⟨1⟩1 is correct. The transpose is contravariant, so $(v^*b_{\rm old}v)^\vee=v^\vee b_{\rm old}^\vee(v^\vee)^*$, and the right side is $\bar v^*b_{\rm old}^\vee\bar v$. Step ⟨1⟩2 is correct. The slide $(1\otimes v^\vee)R_W=(v\otimes1)R_X$ shows that $(v^*\otimes\bar v^*)R_W=R_X$ for every isometry $v$, so T2 ⟨1⟩3 applies without a reality condition on $v$. The QED step uses T2 ⟨1⟩5 with $a=b^\vee$ and $b=b^*$, which step ⟨1⟩1 supplies.

**Narrowings.** All three were accepted by Sol.

1. PR129 S2 part 2, S7 step 1 and (S16). The row trace and Schatten bounds are for the joint list or the unit puncture. T3 gives the form in one puncture.
2. PR127 W5b. The compact invariant set consists of families on $0\le t\le\sqrt{\delta_1}$.
3. PR129 S8. Every mark has a heat factor on both sides, or the product is closed in a trace.

## Integration recommendations

**Register.** Proposed changes to [the register](../../../../README.md). Each row should link the reports named here. The added dependencies exist as labels and create no cycle.

| Row | Status | Scope to state | Dependencies to add | Reports |
|---|---|---|---|---|
| PR127 | reviewed | W5b for families on an interval. W7b relies on PR68, PR51 and PR1. | PR51, PR61, PR68 | `wilson.md` |
| PR128 | reviewed for C1 to C7c | C5 with the PR129 §10 repair and WS1. C7c with WS2. The prose in §1 is not signed. | PR51, PR129 | `wilson.md`, `wilson-supplement.md`, `supplement-check.md` |
| PR129 | reviewed for S1 to S9, the geometric repair in §10, S11a and S11b | (S3) needs neither (H) nor (G). Narrowings 1 and 3. T2 for the strip test. The other prose in §10 is not signed. | PR2, PR8, PR51 | `ternary.md`, `ternary-supplement.md`, `scale-check.md`, `supplement-check.md`, `core-cross-check.md` |
| PR130 | reviewed for B1 to H1 and the example in §A | G1 items 1 and 2 use (R) alone. (C1) uses (R) alone. The audit prose in §A checks 2 to 7 is not signed. | L83, PR20 | `scale-check.md`, `core-cross-check.md` |
| PR133 | proposed, unchanged | The interface of SC2 step 2 with PR129 S2 is verified by T5. Use one run with upper working size $qn$. | none | `ternary-supplement.md`, `supplement-check.md` |

**Study text.** The pinned studies need no change for these verdicts. If the coordinator edits them, the useful edits are the three narrowings, a citation of WS1 in PR128 C5 step 2, WS2 in C7c step 1 and T2 in PR129 S4 step 6, and $v\otimes\bar v$ for $v\otimes v$ in that step. An edit changes the hash, so record both.

**Before committing.** All 141 test modules were run on 22 December. The only failure was the link check in `test_register`, on files of other assignments that were still being written. No link in this directory fails. Rerun it once those files are finished. `test_order_four_characters` needs the project's `.venv`.

**Handoff.** In [PLAN.md](../../../../../PLAN.md) the review-queue row for PR127 to PR130 can close. Two points are worth carrying forward.

- PR130 G1 turns (H) into a count of ordered joint levels just above a cutoff made from two unit energies. It is the natural entry point for the open heat estimate.
- What remains is (H) and (G) for a selected interaction, and the comparison between circumferences. The transfer construction supplies neither.

**Formalisation.** The self-contained targets are WS2, T1, PR130 G1 steps 1 to 3 and PR127 W3 steps 2 to 3. Each is finite-dimensional or scalar.

## What none of this shows

- No interaction is shown to satisfy (H) or (G).
- No scale invariance, fixed point or critical theory follows from a supplied tensor. The attracting family of PR127 also exists for massive inputs.
- No comparison between different circumferences is made.
- A scalar trace identity does not transfer a marked operation.

## Marks and physical time

| Object | Controlled range |
|---|---|
| Canonical generator $S^*D_nS$ | Real times on inputs in the band up to $\Lambda$, whole output. No (H). |
| Row logarithm | Bounded real times on fixed energy bands. |
| Marks in a heat product | Heat on both sides of every mark, or a closed trace. |
| Short marks at microscopic times | PR130 H1, canonical generator only. |
| Mark at an exposed end | Not controlled without an output test. |

## Not checked

- The proofs of the registered inputs. They were used as reviewed results.
- The same-model audit prose in PR128 §1, in PR129 §10 after the geometric repair, and in PR130 §A checks 2 to 7.
- PR131 to PR134. Only the interface of PR133 SC2 with PR129 S2 was read.
- Algorithms, running time and every claim of effectiveness.
