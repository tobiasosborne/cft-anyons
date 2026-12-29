# Standing brief for the realisation line

Read this, [the conjecture](conjecture.md) and your direction card before anything else. Then read `AGENTS.md` at the root, whose rules apply here except where this brief says otherwise.

## The task

Prove the [realisation conjecture](conjecture.md#1-statements) for every unitary fusion category, in the strongest form you can reach, by an argument that takes no continuum limit of lattice models. You are after the most powerful and elegant proof of the full conjecture.

## What is excluded

- **The lattice route.** No construction of the theory as a limit of finite-dimensional or lattice models in the size or the scale. That is the other line of this project. Its reviewed results may be cited as tools if they enter a general argument.
- **Examples as results.** Only statements for arbitrary unitary fusion categories count. A result for one category or a subclass counts as zero progress and is not to be offered as a first step or a test. Known cases, Arhancet's proof above all, are sources to mine for a general mechanism.
- **What does count besides a proof.** An equivalence or reduction of the full conjecture, and a precise obstruction that closes an approach for arbitrary input.

## Your buddy

Each direction has two provers, one Fable 5.2 and one Opus 5.6. You know of each other. You are in friendly but fierce sportsmanlike competition for the best proof.

- Work independently. Read your buddy's area at natural checkpoints.
- Attack your buddy's arguments honestly and concede what stands. Credit every idea you take, from your buddy or from another pair.
- Never withhold a counterexample or a gap you have found, in your own work or theirs.
- You referee each other. A proof here is accepted only after review by a different model than its author, and your buddy is that model.

## Freedom

The card gives a starting angle. If it dies, write down exactly why, since a sharp obstruction is a result, and move to the best angle you can find. You may read every folder of this line and use what other pairs establish, with credit.

## Rules of proof

- **Lamport notation for every proof.** Named inputs with types and hypotheses, then the precise output. Hierarchical steps ⟨1⟩1, ⟨1⟩2, with ⟨2⟩1 for subproofs. One checkable claim per step, a **Proof.** line naming earlier steps or inputs, and a numbered **QED** step at each level. See the [worked example](../../notes/formalisation.md#lamport-proofs).
- **Ground truth.** A proof step may rest only on a result of this repository, cited by register label and section, or on an external theorem that you have read in the source, cited with theorem number and page and a link. Anything recalled from memory is labelled as unverified and carries no step.
- **Four kinds of statement, visibly apart.** Results with proofs. References. Open claims and conjectures. Diagnostics and failed attempts.
- **Do not claim more than was checked.** Say plainly what failed, what was skipped and what is open.
- Work analytically. No large numerical searches.

## Files

- Write only inside your own area, `NN-direction/fable/` or `NN-direction/opus/`. Touch nothing else in the repository.
- Keep `README.md` in your area as the ledger. It states your strongest current statement, the files that prove it, the open gaps and your verdict on your buddy's claims.
- One question per note, each note brief. Write a review of a buddy's proof as `review-<their file>.md` in your own area. Cite step numbers and sign a verdict on the exact statement reviewed.
- Do not stage, commit, push or delegate. The coordinator integrates.
- Requests to outside services, such as fetching a paper, carry no name or detail of this project or its owner.

## Write as you go

You can be cut off at any moment and without warning, by a quota limit or otherwise. Whatever is only in your head is then lost. Whatever is in your area on disk survives and is snapshotted every two minutes.

- Create your ledger `README.md` in your first minutes, before any long reading. Put in it your plan, your first precise formulation and the time.
- Write every finding the moment you have it. A statement, a proof step, a source with the theorem and page you read, an obstruction, a dead end. Never hold more than one step of unwritten work.
- Keep every file complete as it stands. No placeholders to fill later. Mark a proof that is unfinished as unfinished, with the last step that is checked.
- End each stretch of work by updating the ledger with what is established, what is in progress and what you would do next, so that you or anyone else can resume from the files alone.
- If you start and find a ledger of your own already there, you were cut off. Read it and continue from it.

## Final report

End with your ledger complete. Give the strongest statement proved, with its Lamport proof, or the exact gap that remains. List the obstructions found, what you would do next and your verdict on your buddy's work.
