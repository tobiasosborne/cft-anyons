# AGENTS

## Goal

Prove the [direct reconstruction conjecture PR0](research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture). From the finite data of every nontrivial unitary fusion category $\mathcal C$, choose a generating site $Y$ containing the unit and one fixed finite-range Hermitian translation-invariant interaction. Prove the [four analytic conditions of PR1](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input) on all sufficiently large multiples of a fixed integer. Keep the same interaction, ground subtraction and time scale in all punctures. Choose the dynamics without importing a continuum Hamiltonian, target spectrum or clock programme.

The [uniform inverse theorem L94](research/uniform-inverse.md) is already established for a supplied completely rational chiral or full CFT with trace-class heat under its stated covariance and time-zero hypotheses. Its common prescription recovers the vacuum net on neutral fusion rings. [L49](research/chiral-realisation.md) and [L68](research/chiral-vector.md) address the stronger simultaneous chiral sector results. Keep this achievement separate from the open selection problem.

**Only arbitrary categories count.** This is a binding instruction of the project owner, dated 22 December 2026. Only analytic results for **arbitrary** unitary fusion categories count towards the current problem. Any example or subclass, explicitly including $\operatorname{Rep}G$, counts as **zero progress**. Do no further work on them, do not assign them and do not offer them as tests, calibrations or first steps. This rule overrides any older instruction in the repository that asks for a test on a particular category.

Work first in $1+1$ dimensions. Keep separate what the category fixes, what analytic input is supplied and what survives the limit. The regular height operations specify a representative of the Morita class. The theorem must recover their physical inclusion with the word net, including products and time. Use the paired chain only where it enters a general argument.

Consolidate proofs and simplify hypotheses. Treat work with less than a month of development as incremental. Do not prepare incremental papers. A coordinated presentation across media is a separate, later project.

## Active programme

Begin with [README.md](README.md), [the overview](notes/overview.md), the [claim register](research/README.md) and the [current handoff](PLAN.md#current-handoff). Read the [proof map](research/reconstruction/README.md) and the relevant studies before assigning work. Check the current worktree and active assignments to avoid duplication. The [December archive](archive/2026-12-18/README.md) preserves the earlier projects and decisions for reference.

**Fixed point first.** This order is mandatory for current research, and PR0 stays the ultimate goal. The leading unknown is a family of positive, reflection-positive Euclidean transfer data with charged insertions. First construct a genuine conformal fixed point from the categorical data by a Wilsonian existence argument, for an arbitrary unitary fusion category. Then read out the local dynamics and operations. One step uses fine-graining to define the theory up to a UV cutoff, changes the scale so that details move above the cutoff, and integrates them out to return to the same reference variables. Then it repeats. The unknown is the transfer data or a family closed under this step, with returns and closed and marked amplitudes when needed. **This is open.** No existence result for arbitrary input has been accepted.

**Research resumed on 25 December 2026.** The [handoff](PLAN.md#current-handoff) states the leading question and the open lines, which are existence, exclusion of other vacua, an ordered marked return and the readout. Seek [one local rule](PLAN.md#what-closed-traces-leave-open) that supplies the transfer, the vacuum representation and the marked operations together. Assign work against the [stated gaps](PLAN.md#fixed-point-first), which are the invariant domain, compactness, marks, nontriviality and charges, exclusion of massive and coexisting solutions, and the readout. No single technique is required. A Hamiltonian prescribed as an input, a fitted single face with adjustable truncation, an average mixing theories, a time-bin contraction at fixed generator and a continuum limit with growing edges alone do not establish existence.

**Unreviewed drafts of 25 December.** A sweep of 47 provers left 46 unreviewed drafts on every open line. None constructs a passing rule or a fixed point. Several claim to answer questions of the handoff, and some claim that questions asked there were too weak. Work through the [review queue](PLAN.md#drafts-of-the-25-december-sweep) before assigning a new proof on a question it covers. Nothing in the drafts has a status, and no sentence below changes before a review.

**What is reviewed.** These results hold for every nontrivial unitary fusion category unless stated otherwise. None constructs a passing rule. Read the scopes in the [register](research/README.md#fixed-points-of-the-transfer-step) and the linked sections before using them.

- **The leading test.** [PR151](research/reconstruction/vacuum-return/README.md). For exactly turned positive transfers with bounded heat along one doubling orbit, a strict uniform ratio of unit traces is equivalent to a simple joint vacuum in every closed spectral limit. The [missing argument](PLAN.md#the-joint-vacuum-test) is why some rule built from arbitrary categorical data passes with uniform slack. This leads the current work. The test treats no marks.
- **[Passing the test](PLAN.md#selecting-the-vacuum).** Given bounded heat and a unit gap, PR157 needs in addition a uniform crossing loss and a part of the half-ring return that is admissible on all central blocks with uniform weight in the unit vacuum. PR165 needs every charge below half the unit gap by a margin, on a window of sizes. PR180 needs, for each charge of a sufficient set, either that or one operation on less than half the ring that reaches it from the vacuum, and gives the joint gap at that size. For a local rule with bounded heat and a simple unit ground, a second vacuum is a connected étale algebra in the centre (PR168). It is not excluded. PR167 describes low charges without a heat bound, and does not show that their algebra is commutative. PR172 turns a bound on the pressure of a modified system into a gap without charge. That bound is a hypothesis.
- **[What does not pass or suffice](PLAN.md#selecting-the-vacuum).** By PR171 every rule $F_0+\eta G$ fails, with both parts positive and self-turned, $F_0$ neutral and at least $c_0$ on its whole neutral block, $\lVert G\rVert\le1$ and $\eta\le c_0/1000$. Generic perturbations are not excluded. Witnesses that move with the size do not give one passing member by compactness alone (PR159). One passing orbit gives heat and light charges at every late size, and the joint gap only near the orbit. Relative to a supplied passing face, and for faces with a kernel, heat, a unit gap and light charges do not replace the joint test (PR160). By PR164, with bounded heat and the turn on all even sizes, a charge is light somewhere in every late window or confined, which bounds no individual size. By PR177 a path of strictly positive self-turned faces can leave the contracting rules through two coexisting vacua and return, with no member that has a floor. An argument along a path has to exclude coexisting solutions. PR178 describes such a coexistence of unit vacua, for a summable rule, through a kink in the pressure of a staggered field. It excludes none.
- **[Heat and the finite-size number](PLAN.md#the-floor-for-the-finite-size-number).** With bounded heat $\kappa_n$ stays above a threshold or decays faster than every power (PR156). Moving witnesses with one bound on their past heat give one member of a compact family with bounded heat and a floor (PR162). If each witness also has $Q_n(Kn)\le2-\delta$ at its own size, with the turn on all even sizes, every charge is light somewhere in every late window, and no joint gap is proved (PR177). No witness is known, and the floor does not replace the slack of PR151. Four unit traces can certify exponential collapse, only with the turn on a full arithmetic progression (PR173). $\kappa_n/n$ is an entropy per cell along the cylinder, and a logarithm on the ring needs a comparison that is not derived (PR176). The heat bound of PR158 cannot serve every category. PR170, for every unitary fusion category, leaves the uniform bound for erased gates open.
- **[Factors of the centre](PLAN.md#the-factors-of-the-centre).** The PR151 conjecture for all categories is equivalent to that for all prime modular ones (PR163). A single prime category or a proper subclass still counts as zero progress.
- **[Closed traces](PLAN.md#what-closed-traces-leave-open).** They can always be solved, by designed spectra without spatial content, and an exact marked return with duality and the direct cone does not imply the turned cone (PR153, PR154). They are no target in themselves.
- **Returns and memory.** Keep [an average, a fixed profile and a fixed transfer](PLAN.md#average-profile-and-transfer) apart (PR152). An exact return of the complete unit trace with a nonzero finite-size energy costs a turned weighted rank that grows exponentially with the block length (PR155, every unitary fusion category). A return on fixed visible variables with unbounded memory remains possible, so allow the memory to grow with the scale. PR161 bounds it above in one direction and below across a cut, with [different hypotheses and norms](PLAN.md#how-much-a-step-must-remember).
- **[Local operations](PLAN.md#what-a-readout-needs).** PR149 is a conditional readout. Its turned cone and local density have not been shown for any constructed record. For a supplied face with bounded heat, neutral marks on arcs shorter than both gaps commute at short real times (PR166). PR169 bounds the vacuum by a thermal state on half a smaller ring, in one direction. It maps neutral marks to the plane at one time, and at short real times for short arcs only. PR175 shows on the unit puncture that an evolved neutral operation is performed by coupons of a slightly larger arc, with an upper bound on the speed that is not one. None of these gives the turned cone, charged marks or a nontrivial limit.
- **[Persistence of the least nonunit level](research/reconstruction/charged-persistence/README.md).** PR181 is reviewed on the replacement proof of AC-T. Under bounded heat and a simple uniformly gapped unit top at all large even sizes, a uniform joint gap at arbitrarily large sizes for the same local self-turned face extends to every large even size. The charge label may change. The unit gap between the PR160 windows remains open.
- **[Charged probes and access](research/reconstruction/charged-probes/README.md).** PR183 and PR184 are reviewed, for one face with bounded heat and a simple uniformly gapped unit top at all large even sizes. The joint gap holds exactly when every fixed charged probe vanishes along multiples of eight, and a lost gap is detected by a finite list of fixed coupons of unknown width (PR183). With a uniform joint gap, one bounded coupon in every arc reaches a bounded energy band of every charge, with no Hamiltonian (PR184). Its tool removes the heat between two separated sets of operations in the tensor norm. Neither gives a rule, a density of prepared states, a limit field or the turned cone.
- **[Proposals](PLAN.md#unfinished-arguments).** PR174, PR179, the older AT10–AT12 assembly of PR181, and PR182 are kept with their gaps and are not to be quoted as results.
- **Restricted classes.** [PR148](research/reconstruction/transfer-existence/README.md) for untwisted finite abelian groups and [PR150](research/reconstruction/branching-return/README.md) for $\operatorname{Rep}G$ are background. Neither is progress on the problem, and neither is to be continued.

The [current handoff](PLAN.md#current-handoff) records the current state and the open questions. The [clock studies](research/reconstruction/clock/README.md) and [reflection-positive transfer studies](research/reconstruction/rg/README.md) are supporting evidence for a supplied interaction. Read them with their corrections. PR117, PR119–144, PR148–173, PR175–178, PR180, PR181, PR183 and PR184 are reviewed in the scopes of the claim register. §§3–5 of PR118, PR145.1, lemma J of PR146, PR174, PR179 and PR182 are proposals. By [PR137](research/reconstruction/charged-recovery/README.md) the joint gap and joint heat growth make every charge survive without preparation (I). The gap does not imply the heat bound, by [PR140](research/reconstruction/gap-heat/README.md), so test each on any dynamics that has been read out. Keep the distinction between integrating fluctuations on a given ring, comparing different circumferences and recovering the physical operations. See the [next analytic steps](PLAN.md#next-analytic-steps) and [review queue](PLAN.md#review-queue) for the open estimates.

The [small implies near](PLAN.md#small-implies-near) programme remains open and is secondary to the fixed point. Its repair estimates must be uniform in depth and ring size. The [Ising calibration](PLAN.md#status-of-the-deliverable) is closed. The [convex test](PLAN.md#the-convex-foothold) fixes the maps. Keep all four PR1 conditions in view.

The branching, half-ring and individual-bond studies are [closed calibrations](PLAN.md#calibrations-and-secondary-tasks), kept for reference. The [half-turn bound](PLAN.md#the-half-turn-test) and the strict cylinder estimates remain tools for the preparation and spectral tests. The reduction to a single projection requires the reflection and size hypotheses of PR10–PR13. The general PR1 criterion remains available beyond that class. Check the [hidden phase](research/reconstruction/coexistence.md) and [unequal speeds](research/reconstruction/families.md) separately. In [physical reconstruction](PLAN.md#physical-reconstruction) distinguish surviving states, the actions a region can implement, and errors when composing across scales.

The coordinator owns the handoff. As results land, update the affected rows in [PLAN.md](PLAN.md) with a link, the actual scope, any failed approach and the next decisive test. Date decisions that change other projects. Leave unfinished work and outstanding reviews explicit at session end. Keep the claim register authoritative for mathematical status. Session-specific deadlines and quota allowances expire with that session.

## Taste

- Seek the simplest elegant ultraviolet family for each category. Unique recovery of a theory is not the aim.
- Prefer a multiplicity-free generating site where the general argument allows one. This strengthens PR0 and its failure would leave the general conjecture open.
- Remove any auxiliary degree of freedom that the construction can do without.
- Prefer proofs that make the mechanism evident, in the spirit of Erdős’s Book.
- Argue for every unitary fusion category at once. The older notes use half-$E_8$ as a running example, with crossings from its quantum double. Read them as background. Distinguish lifting a site to the centre from using the whole double as the input category.
- In those notes $Y=1\oplus x$ generates all four charges in three cells, and the four-label $X$ has full support on one cell. Neither is a candidate to test now.

## Ground rules

- Use the claim register to distinguish reviewed implications, proposed proofs and open questions. Record the actual hypotheses of each application.
- Work analytically. Avoid large numerical searches. Small diagnostics may falsify a proposed universal rule. They never stand in for an estimate or a proof, and they open no line of work on an example.
- `archive/` is optional background. Consult it only for a specific question. Check any result afresh.
- Do not claim more than was checked. Say plainly what failed, what was skipped and what is open.

## Notes

Study notes live under `research/`. Each is brief, led by a question and written independently. Keep four kinds of statement visibly apart.

- Results and proofs, with their hypotheses.
- References, linked to the source and to the page or theorem used.
- Open claims, conjectures and hopes.
- Diagnostics, meaning numerics, sanity checks and failed attempts.

**Write every new proof in Lamport notation**, including new lemmas added to older studies. The coordinator includes this instruction in proof assignments. See the [worked example](notes/formalisation.md#lamport-proofs).

- State the named inputs, their mathematical types and hypotheses, and the precise output first. Give each imported result a register ID and section or an external theorem and page.
- Use hierarchical steps ⟨1⟩1, ⟨1⟩2, … with ⟨2⟩1, … for subproofs. Each step states one checkable claim. Give its justification in a **Proof.** line naming earlier steps or inputs. End each level with a numbered **QED** step explaining why the goal follows.
- Scope assumptions, witnesses, cases and quantifiers explicitly. Make constants, uniformity, projections and the order of limits visible. Split a step if its justification hides another argument. Keep motivation, diagnostics and open questions outside the proof.
- Referees check the numbered argument, cite steps in findings and sign the verdict on the exact statement reviewed. Identify any added or repaired step. Prior prose reviews cover the original argument only.

A proof counts as accepted only after review by a different model than the one that wrote it. Until then it is a proposed result.

Keep `notes/overview.md` readable and current. When it changes, run `python3 notes/render.py` to regenerate `notes/overview.html`.

Keep `research/README.md` current. It is the register of claims, scopes, dependencies and statuses. Add a row when a study is committed and change its status only on the evidence in the linked review. Run `python3 -B -m unittest discover -s tests` before committing.

## Coordination

The sibling project cft-anyons-formalised follows reviewed results on main. See the [formalisation guide](notes/formalisation.md). Coordinate on reported proof gaps and notify its owner if a reviewed result is retracted or its mathematical scope changes. Include the register IDs and the replacement revision.

The coordinating agent assigns disjoint file scopes, integrates, commits and pushes small verified changes directly to `main`. Private or untracked scratch is never committed. A sub-agent edits only its assigned paths and does not stage, commit, push or delegate unless told to.

## Models and quota

- Repository work goes to Opus, Sonnet or Sol.
- Hard reasoning gets at most one GPT-6.3 Astra prover alongside the orchestrator.
- Use Fable occasionally, one at a time. For Gemini use only Neon, for complementary ideas.

Before dispatching anything sizeable run `python3 scripts/pace.py`. It reads the local provider caches and never touches the network. The aim is for Claude to stay at pace, meaning used share not above elapsed share. For Codex the aim is at most 105% of a daily allotment, so never raise the weekly budget by five points. Short windows are hard caps. A single snapshot cannot show a rolling daily burn, so note the used percentage at the start of a day if the daily figure matters. Cached percentages may be rounded, so treat small gaps as noise.
