# Reading the Astra sweep of 25 December 2026 · common brief for readers

## What happened

On 25 December 2026 the coordinator launched 47 GPT-6.3 Astra provers at extra-high effort on 32 open questions of this project (15 questions had two independent provers, A and B, with the same brief). The Codex quota ran out about 35 minutes later. 31 provers finished and returned a summary. 16 were cut off mid-work. Every prover saved a draft note. Nothing in these drafts has been reviewed, except assignment 06A, which is PR181 on `main`.

The owner believes there is very likely **solid gold** in this dump, and that sensitivity and care are needed to spot it. That is your job for the drafts in your batch. You are a careful first reader. You are not the referee of record, you sign no verdict, and nothing you write changes the status of any claim.

## Where things are

- Drafts: `.claude/docs/2026-12-25-astra/<slot>.md` (for example `02a.md`, `16.md`). Read-only for you.
- The prover's own account: `.claude/docs/2026-12-25-astra/transcripts/<slot>.md`. It says whether the prover finished or was cut off, gives its progress messages and the headings of its hidden reasoning in time order, and for finished provers the final summary with the step the prover itself considers most fragile.
- The questions: `.claude/docs/2026-12-25-astra/ASSIGNMENTS.md`. The instructions the provers had: `BRIEF.md` in the same folder.
- Project rules and state: `AGENTS.md`, `PLAN.md` (start at `## Fixed point first` and `## Current handoff`), `notes/overview.md`, the proof map `research/reconstruction/README.md`.
- The claim register `research/README.md` is about 500 KB. Do not read it whole. Search it for the IDs you need (`grep -n "PR177"` and so on) and read those rows. It is the authority on what is reviewed and in what scope.
- Studies cited by a draft live under `research/reconstruction/<name>/`. Open the cited section when a draft leans on it.

## The standard for gold in this project

The goal is PR0 for **every nontrivial unitary fusion category**. By the owner's binding rule, a result for an example or a proper subclass (explicitly including Rep G, a single prime modular category, abelian or pointed categories) counts as zero progress. Fixed point first: the leading open problem is existence of a critical local transfer built from arbitrary categorical data, with a simple joint vacuum (the PR151 test), then the marked Wilsonian return, then the readout of local operations and dynamics.

Look for all of the following, wherever they sit in a draft, including appendices, remarks, "failed approaches" and diagnostics:

1. A proof, complete or nearly so, of something the handoff or register lists as open, in universal scope.
2. A new unconditional result with a clean mechanism, even a small one. A constructed face with a proved property is rare and valuable here.
3. A reviewed result with a hypothesis removed or weakened, or with a constant, range or schedule improved.
4. A sharp obstruction or no-go. Negative results redirect work and count.
5. A new idea that is not yet a proof: a mechanism, invariant, monotone, test, reduction or construction that could unlock an open line.
6. A side lemma that is useful beyond its assignment.
7. Convergence or conflict. Two independent provers reaching the same statement by different routes is evidence. Two provers contradicting each other means one is wrong, so find which.

Be equally alert to fool's gold:

- A hidden restriction to an example or subclass, or a construction in which the category is not active (a decoupled neutral sector, a product with a trivial factor, a face that sees only the unit channel). Report what the construction really uses.
- A conditional theorem whose hypothesis is as hard as the goal, or is the goal restated.
- A proposal used as if it were reviewed. PR174, PR179, PR182, the older AT10–AT12 of PR181, §§3–5 of PR118, PR145.1 and lemma J of PR146 are proposals. Check every import against the register.
- The standing confusions the project warns about: neutral versus joint, a floor versus a gap, one doubling orbit versus all large sizes, a limit set or an average versus a fixed transfer, a trace versus a local operation, a bound at the tested size versus uniformly in size.
- Conflict with reviewed negative results, for example PR171 (weak positive coupling fails), PR177 (paths through coexistence), PR159 and PR160 (moving witnesses, kernels), PR153–PR155 (designed spectra, rank), PR140 (gap does not give heat).
- Missing uniformity in the ring size, an order of limits taken silently, a constant that depends on what it should not.

Err on the side of flagging. A false positive costs a second look. A false negative loses the result. But say plainly how sure you are and why.

## How to read each draft

1. Read the transcript for the slot. Note whether the prover finished, what it thought it had, and what it was doing at the end.
2. Read the draft **in full**, start to finish. Do not sample. If you had to skim any part, say which.
3. Read the cited register rows and the cited sections of reviewed studies wherever a claimed result depends on them.
4. For each headline claim, check the crux yourself. Take the step the prover names as most fragile, and at least one further step that you judge to carry the weight. Work through them by hand against the stated hypotheses and imports. Report whether each holds, fails or cannot be decided from the text, with the step numbers. If a step fails, say whether the damage looks local and repairable.
5. For a draft from a cut-off prover, also check the file itself: a section announced and not written, a statement whose proof is missing, a later section that contradicts an earlier one, numbering or references left dangling. Say what the prover was in the middle of and what resuming would need.
6. Compare the drafts in your batch with each other, above all the A and B twins.

Work analytically. No numerical searches and no worked examples as evidence. A two-line hand check of an identity is fine.

## What to write

Write one record per draft at `.claude/docs/2026-12-25-astra/triage/<slot>.md`, **as soon as you finish that draft and before you open the next one**, so nothing is lost if your context is compacted. Use this layout.

```
# Reading record · <slot> · <assignment title>

- Draft: <path>, <bytes> bytes, SHA-256 <hash from sha256sum>
- Session: finished | cut off (and what was in progress)
- Reader: Claude Opus 5.6, 25 December 2026. Read in full: yes | no (which parts skimmed)

## In one paragraph
What this draft really contains and whether it matters.

## Grade
Best grade in the draft, then one line per result.

## Results claimed
One entry per named result: its ID in the draft, the exact statement in one to three sentences, the hypotheses, whether it is unconditional for every nontrivial unitary fusion category, the prover's own status for it, your grade.

## What is new against the register
Which open item it touches (ID and section) and how far it moves it. Say if a sentence in AGENTS.md, PLAN.md or the register would have to change if this survives review.

## Crux checks
Step by step: what you checked by hand, the outcome, your confidence.

## Problems found
With step numbers. Separate fatal, repairable and cosmetic.

## Ideas worth keeping
Mechanisms, lemmas and reformulations that deserve to survive even if the main claim does not.

## State of the file
Complete and self-consistent, or what is missing or damaged.

## Against its twin and neighbours
Agreement, conflict, which is stronger, what one has that the other lacks.

## Recommended next step
One of: send for independent review as it stands (name the results and what the referee should attack first) · repair then review (name the repair) · merge with another draft (which, and what to take from each) · keep as an idea · set aside. Give a priority, high, medium or low.
```

Grades, per result:

- **GOLD.** If it survives review it changes the handoff: it settles or materially advances an open line for arbitrary categories. Its crux survived your check.
- **SILVER.** New, apparently sound and useful, but not a line-changer. Also use SILVER for a would-be GOLD whose crux you could neither confirm nor break, and say so.
- **ORE.** A promising idea or partial argument with an identified gap. Worth carrying forward.
- **SLAG.** A restatement, a circular or wrong argument, or out of scope. Note any lesson.

When the batch is done, write `.claude/docs/2026-12-25-astra/triage/BATCH-<id>.md` with: a ranked list of every result graded GOLD or SILVER in the batch with one line each, the cross-comparison of twins and neighbours, any conflict between drafts with your view of which side is right, the ideas worth keeping across the batch, and a proposed review order.

## Rules

- You may create and edit files only under `.claude/docs/2026-12-25-astra/triage/`, and only the records for your own slots and your own batch summary. Change nothing else. Do not edit drafts or tracked files.
- Do not stage, commit, push, delegate or start other agents. Do not use the network.
- Do not read the triage records of other batches.
- Write plainly. State what you checked and what you did not. Do not claim more than you checked.
- Your final message back to the coordinator: the ranked list of GOLD and SILVER results with one line each, the single most important thing in the batch, anything urgent or contradictory, and the paths of the files you wrote. Keep it under 500 words.
