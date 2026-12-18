# AGENTS

> **Historical document from 18 December 2026.** See the [archive guide](README.md) and [current handoff](../../PLAN.md). The instructions below are retired.

## Goal

Find an analytic prescription that takes admissible categorical input (a modular tensor category, perhaps with module categories and further data to be determined) to families of local lattice models, and prove that their operator-algebraic scaling limit is a rigorous CFT in 1+1 dimensions. The prescription must be uniform across the class, with admissibility stated on the input. Begin with `README.md`, then `notes/overview.md`, then the register `research/README.md`.

This is the first setting for a wider programme that extends beyond one spatial dimension. Use the paired chain as a reusable lemma and the full Haagerup CFT as an intermediate test of a more general construction. Keep separate what the category fixes, what analytic input is supplied and what survives the limit.

Consolidate proofs and simplify hypotheses. Treat work with less than a month of development as incremental. Do not prepare incremental papers. A coordinated presentation across media is a separate, later project.

## Active programme

After the three starting documents, read [PLAN.md](PLAN.md) before assigning work. It contains the live handoff, the decisions across projects and the full research plan. Start from the next unanswered question in its table. Check the linked studies, current worktree and active assignments to avoid duplicating work after a restart.

Run the eleven projects in parallel as capacity permits. They cover lines, module boundaries, charged sectors, paired and clustered chains, the tricritical extension, branching cosets, stress regulators, wavelets, half-$E_8$ probes, the Haagerup double and [physical reconstruction](PLAN.md#physical-reconstruction). Advance each through finite algebra, survival at finite energy, transport of operators and products, and identification of the physical theory. Prioritise existence over ultraviolet simplification. In reconstruction distinguish the states that survive, the operations a region can implement on them and the errors introduced when composing those operations across scales.

The coordinator owns the handoff. As results land, update the affected rows in [PLAN.md](PLAN.md) with a link, the actual scope, any failed approach and the next decisive test. Date decisions that change other projects. Leave unfinished work and outstanding reviews explicit at session end. Keep the claim register authoritative for mathematical status. Session-specific deadlines and quota allowances expire with that session.

## Taste

- Seek the simplest elegant ultraviolet family for each category. Unique recovery of a theory is not the aim.
- Remove any auxiliary degree of freedom that the construction can do without.
- Prefer proofs that make the mechanism evident, in the spirit of Erdős’s Book.
- Use half-$E_8$ as the running example. Take crossings from its quantum double. Distinguish lifting a site to the centre from using the whole double as the input category.
- The running candidate $Y=1\oplus x$ generates all four charges in three cells. Keep the four-label $X$ as a comparison for results that require full support on one cell. Both are choices to test.

## Ground rules

- The candidate methods in the overview are open questions.
- Numerics are secondary. They may test or falsify a proposed rule and never stand in for an estimate or a proof.
- `archive/` is optional background. Consult it only for a specific question. Check any result afresh.
- Do not claim more than was checked. Say plainly what failed, what was skipped and what is open.

## Notes

Study notes live under `research/`. Each is brief, led by a question and written independently. Keep four kinds of statement visibly apart.

- Results and proofs, with their hypotheses.
- References, linked to the source and to the page or theorem used.
- Open claims, conjectures and hopes.
- Diagnostics, meaning numerics, sanity checks and failed attempts.

**Write every new proof in Lamport notation**, including new lemmas added to older studies. The coordinator includes this instruction in proof assignments. See the [worked example](../../notes/formalisation.md#lamport-proofs).

- State the named inputs, their mathematical types and hypotheses, and the precise output first. Give each imported result a register ID and section or an external theorem and page.
- Use hierarchical steps ⟨1⟩1, ⟨1⟩2, … with ⟨2⟩1, … for subproofs. Each step states one checkable claim. Give its justification in a **Proof.** line naming earlier steps or inputs. End each level with a numbered **QED** step explaining why the goal follows.
- Scope assumptions, witnesses, cases and quantifiers explicitly. Make constants, uniformity, projections and the order of limits visible. Split a step if its justification hides another argument. Keep motivation, diagnostics and open questions outside the proof.
- Referees check the numbered argument, cite steps in findings and sign the verdict on the exact statement reviewed. Identify any added or repaired step. Prior prose reviews cover the original argument only.

A proof counts as accepted only after review by a different model than the one that wrote it. Until then it is a proposed result.

Keep `notes/overview.md` readable and current. When it changes, run `python3 notes/render.py` to regenerate `notes/overview.html`.

Keep `research/README.md` current. It is the register of claims, scopes, dependencies and statuses. Add a row when a study is committed and change its status only on the evidence in the linked review. Run `python3 -B -m unittest discover -s tests` before committing.

## Coordination

The sibling project cft-anyons-formalised follows reviewed results on main. See the [formalisation guide](../../notes/formalisation.md). Coordinate on reported proof gaps and notify its owner if a reviewed result is retracted or its mathematical scope changes. Include the register IDs and the replacement revision.

The coordinating agent assigns disjoint file scopes, integrates, commits and pushes small verified changes directly to `main`. Private or untracked scratch is never committed. A sub-agent edits only its assigned paths and does not stage, commit, push or delegate unless told to.

## Models and quota

- Repository work goes to Opus, Sonnet or Sol.
- Hard reasoning gets at most one GPT-6.3 Astra prover alongside the orchestrator.
- Use Fable occasionally, one at a time. For Gemini use only Neon, for complementary ideas.

Before dispatching anything sizeable run `python3 scripts/pace.py`. It reads the local provider caches and never touches the network. The aim is for Claude to stay at pace, meaning used share not above elapsed share. For Codex the aim is at most 105% of a daily allotment, so never raise the weekly budget by five points. Short windows are hard caps. A single snapshot cannot show a rolling daily burn, so note the used percentage at the start of a day if the daily figure matters. Cached percentages may be rounded, so treat small gaps as noise.
