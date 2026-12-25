# What did the sweep of 25 December 2026 leave?

*PR185 · 25 December 2026 · drafts by GPT-6.3 Astra, first readings by Claude Opus 5.6, index by Claude Fable 5.2. [Review queue](../../../PLAN.md#drafts-of-the-25-december-sweep) · [Sorted index](triage/INDEX.md) · [Claim register](../../README.md)*

**Status. Everything in this directory is proposed and has no review.** The one exception is [06a](06a.md), the draft of [PR181](../charged-persistence/README.md), which was reviewed in its filed form. The drafts are kept so that the arguments, their hypotheses and their gaps are not lost. Nothing here may be quoted as a result, and no other study depends on it.

On 25 December 2026 the coordinator sent 47 provers to [32 assignments](ASSIGNMENTS.md) under one [brief](BRIEF.md), 15 of them to two independent provers each. The quota ran out about 35 minutes later. 31 provers finished and 16 were stopped. All 47 saved a draft, and every draft of a stopped prover is a complete note.

All statements are for an arbitrary nontrivial unitary fusion category. Almost all are for a **supplied** positive self-turned face, mostly with bounded heat. **No draft constructs a passing rule or a fixed point.** Where a draft constructs a face with a floor, the category is inert in it.

## How to read this directory

- Start with the [sorted index](triage/INDEX.md). It orders the claims by what they would do for the open lines of the [handoff](../../../PLAN.md#current-handoff), lists independent proofs of the same statement, the cautions, and a review queue with the steps to attack first.
- Each draft has a **first reading** by a different model, in `triage/`, and a summary per batch, `triage/BATCH-T1.md` to `BATCH-T12.md`. The readers followed [one brief](triage/TRIAGE-BRIEF.md). A first reading is not a review. The reader checked the step the prover named as most fragile and one or two more, and took most imports as quoted. No reader found a fatal error. Earlier rounds found repairs in most studies on review.
- The readers grade GOLD, SILVER, ORE and SLAG. GOLD means that a reviewed statement or a sentence of the handoff would change. It does not mean that a passing rule is nearer.
- `transcripts/` has the prover's own account of each session: the task as sent, its messages in time order, and for a finished prover its summary with the step it trusts least. [SESSIONS.md](SESSIONS.md) lists times, sizes and hashes.
- A review must be by a model other than GPT-6.3 Astra. On acceptance a package of the queue becomes a study of its own with a register row.

## Provenance

- The 47 drafts are the provers' files, byte for byte. Their SHA-256 values are in [SESSIONS.md](SESSIONS.md) and in each reading record.
- The other files are administrative. Paths of the coordinator's machine and identifiers of its local sessions were removed from them. Paths that begin with `.claude/docs/2026-12-25-astra/` name this directory at the time of writing.
- The receipts and the raw session logs are kept by the owner outside the repository.
- Four studies distilled from the sweep before it was sorted are reviewed and filed as [PR183 and PR184](../charged-probes/README.md).
- **Known defects of the frozen drafts.** Three links carry an anchor that does not exist: 04a and 05b into `charged-zero-spaces/circles.md`, and 05a into `diagonal-propagation/propagation.md`. In 04b and 09b one formula has the shape of a link. They are left as written.

## The drafts

| Draft | Assignment | Session | First reading | Best grade, in the reader's words |
|---|---|---|---|---|
| [01a](01a.md) | Universal local transfer A | [finished](transcripts/01a.md) | [record](triage/01a.md) | **GOLD** (Outputs 3, 4, 5, 7 as one theorem, a no-go). |
| [01b](01b.md) | Universal local transfer B | [cut off](transcripts/01b.md) | [record](triage/01b.md) | **GOLD** (M7–M8 and M15–M16, both conditional on a supplied rule; M10–M11 jointly with 01a). |
| [02a](02a.md) | PR177 witnesses with bounded past heat | [finished](transcripts/02a.md) | [record](triage/02a.md) | Best grade: **GOLD** (A–D). (J) is the most useful for later work and is on the border of GOLD. |
| [02b](02b.md) | PR177 witnesses with bounded past heat | [finished](transcripts/02b.md) | [record](triage/02b.md) | Best grade: **SILVER (high)**. The floor result is GOLD by the letter, but it is superseded by 02a A–D, which has a fixed strict face. |
| [03a](03a.md) | Four squares and heat | [finished](transcripts/03a.md) | [record](triage/03a.md) | Best: **SILVER** (high confidence in the main estimate). |
| [03b](03b.md) | Four squares and heat | [finished](transcripts/03b.md) | [record](triage/03b.md) | Best: **SILVER, top of the grade** (borderline GOLD for B6 + B7 + B10). |
| [04a](04a.md) | PR180 charged access | [cut off](transcripts/04a.md) | [record](triage/04a.md) | Best: **GOLD** (A–D with G′, and E, H/H′). As for 04b, GOLD means that reviewed theorems and the handoff would change, not that a rule is near. |
| [04b](04b.md) | PR180 charged access | [finished](transcripts/04b.md) | [record](triage/04b.md) | Best: **GOLD** (B1–B5 with B7a, and B13). GOLD here means "a reviewed theorem and the handoff text change", not "a passing rule is nearer". |
| [05a](05a.md) | Wilsonian fixed point with insertions | [cut off](transcripts/05a.md) | [record](triage/05a.md) | Best grade: **GOLD**, conditional results only. |
| [05b](05b.md) | Wilsonian fixed point with insertions | [cut off](transcripts/05b.md) | [record](triage/05b.md) | Best grade: **GOLD**, conditional results only. |
| [06a](06a.md) | PR181 charged persistence | [finished](transcripts/06a.md) | — | Reviewed in its filed form as PR181 |
| [06b](06b.md) | PR181 charged persistence | [finished](transcripts/06b.md) | [record](triage/06b.md) | Best: **SILVER**. |
| [07a](07a.md) | PR170 finite-size bound | [cut off](transcripts/07a.md) | [record](triage/07a.md) | Best: **GOLD (as a no-go)**. |
| [07b](07b.md) | PR170 finite-size bound | [cut off](transcripts/07b.md) | [record](triage/07b.md) | Best: **SILVER**. |
| [08a](08a.md) | Excluding neutral coexistence | [cut off](transcripts/08a.md) | [record](triage/08a.md) | Best grade: **GOLD**. |
| [08b](08b.md) | Excluding neutral coexistence | [cut off](transcripts/08b.md) | [record](triage/08b.md) | Best grade: **GOLD** (Proposition 3 and Theorem 4 together). |
| [09a](09a.md) | Universal construction through the centre | [finished](transcripts/09a.md) | [record](triage/09a.md) | **GOLD** (Lemma 1 with Theorem 5). |
| [09b](09b.md) | Universal construction through the centre | [finished](transcripts/09b.md) | [record](triage/09b.md) | **SILVER at best result by result, and the leading idea of the batch.** M1 + M3 + M4 as a package is the would-be GOLD: a new reduction whose cruxes survived my check, still conditional on … |
| [10a](10a.md) | Finite-horizon persistence | [finished](transcripts/10a.md) | [record](triage/10a.md) | Best: **GOLD** (conditional theorem, for arbitrary categories, crux survived my check). |
| [10b](10b.md) | Finite-horizon persistence | [finished](transcripts/10b.md) | [record](triage/10b.md) | Best: **GOLD** (conditional theorem, for arbitrary categories, crux survived my check). |
| [11a](11a.md) | Fixed profile without averaging | [finished](transcripts/11a.md) | [record](triage/11a.md) | Best grade **SILVER** (P3–P4 at the top of the range, a GOLD candidate if the referee confirms the charged strip step). |
| [11b](11b.md) | Fixed profile without averaging | [cut off](transcripts/11b.md) | [record](triage/11b.md) | Best grade **GOLD (candidate)** for Outputs 4–6 taken together. The crux survived my check, and the PLAN paragraph on PR152.4 would change. It is conditional on heat (and a unit gap for vacua), so … |
| [12a](12a.md) | Charged local lifts | [finished](transcripts/12a.md) | [record](triage/12a.md) | Best: **GOLD** (Theorem 6, Theorem 8, Corollary 10), with Proposition 2 as the point to be refereed. |
| [12b](12b.md) | Charged local lifts | [finished](transcripts/12b.md) | [record](triage/12b.md) | Best: **GOLD** (B8, B10, B12). |
| [13a](13a.md) | Speed-one propagation | [finished](transcripts/13a.md) | [record](triage/13a.md) | Best: **GOLD** (Outputs 3, 7, 9). |
| [13b](13b.md) | Speed-one propagation | [finished](transcripts/13b.md) | [record](triage/13b.md) | Best: **GOLD** (Output D). |
| [14a](14a.md) | Stress from a local stretch | [finished](transcripts/14a.md) | [record](triage/14a.md) | Best grade: **GOLD, conditional**. |
| [14b](14b.md) | Stress from a local stretch | [cut off](transcripts/14b.md) | [record](triage/14b.md) | Best grade: **GOLD, conditional**. |
| [15a](15a.md) | Finite-range dynamics from a return | [finished](transcripts/15a.md) | [record](triage/15a.md) | Best grade: **SILVER**. |
| [15b](15b.md) | Finite-range dynamics from a return | [finished](transcripts/15b.md) | [record](triage/15b.md) | Best grade: **SILVER**. |
| [16](16.md) | Exclude collapse at a power scale | [finished](transcripts/16.md) | [record](triage/16.md) | Best grade: **GOLD** (16A–16E). |
| [17](17.md) | Twisted charges and confinement | [cut off](transcripts/17.md) | [record](triage/17.md) | Best grade: **GOLD** for B–C1 taken together, on the borderline with SILVER because the conclusion is the floor and light charges, not a joint gap. |
| [18](18.md) | Selecting one face from moving witnesses | [finished](transcripts/18.md) | [record](triage/18.md) | Best grade: **SILVER (high)**. |
| [19](19.md) | Heat from level counts | [cut off](transcripts/19.md) | [record](triage/19.md) | Best: **SILVER** (several, two of them strong). |
| [20](20.md) | Memory positive in both directions | [cut off](transcripts/20.md) | [record](triage/20.md) | Best grade **GOLD**. |
| [21](21.md) | PR157 crossing loss at a fold | [finished](transcripts/21.md) | [record](triage/21.md) | Best: **SILVER** (Outputs 2, 5, 7). Output 2 settles a named hypothesis of PR157, Output 7 is a would-be GOLD held back by the doubt on (13). |
| [22](22.md) | Charged two-point separation | [cut off](transcripts/22.md) | [record](triage/22.md) | Best: **GOLD** (S3), on condition that a referee confirms the extension of DP4 to clusters. |
| [23](23.md) | Gaps between doubling sizes | [finished](transcripts/23.md) | [record](triage/23.md) | Best: **GOLD**, for the splitting theorem with its orbit-only tests. The result is conditional on a supplied passing rule and does not close PR160's open item, but it replaces "no control between … |
| [24](24.md) | Charged descent from the centre | [finished](transcripts/24.md) | [record](triage/24.md) | Best grade: **GOLD** for the charged reduction taken as a whole (§§1–6 with 9A), in the sense that it materially widens a reviewed universal reduction. It brings no passing rule closer. |
| [25](25.md) | Ring and cylinder entropy | [cut off](transcripts/25.md) | [record](triage/25.md) | Best: **SILVER, top of the grade**, for E5b and E4+E5. |
| [26](26.md) | Local preparation and hidden states | [finished](transcripts/26.md) | [record](triage/26.md) | Best grade **GOLD**, for M10 and for M9 with M5–M7. This is subject to the imports I did not open. |
| [27](27.md) | Reverse thermal comparison | [finished](transcripts/27.md) | [record](triage/27.md) | Best grade: **GOLD**. |
| [28](28.md) | Turned momentum and energy | [finished](transcripts/28.md) | [record](triage/28.md) | Best: **GOLD** (C, D, E, F). |
| [29](29.md) | Four reflections in the plane | [cut off](transcripts/29.md) | [record](triage/29.md) | Best grade: **GOLD** (conditional only on bounded heat). |
| [30](30.md) | Vacuum algebras across scales | [finished](transcripts/30.md) | [record](triage/30.md) | Best grade **GOLD** (C9 with C10). |
| [31](31.md) | PR174 orbit to all sizes | [finished](transcripts/31.md) | [record](triage/31.md) | Best grade **SILVER**. |
| [32](32.md) | Ordered products in a Wilsonian step | [finished](transcripts/32.md) | [record](triage/32.md) | Best grade: **SILVER**. |
