# Review of `research/annulus-resolvent.md`

*Referee Opus 5.5, 14 December 2026. Argument by GPT-6.3 Astra, received as a brief from the coordinator. The written text is also by Opus 5.5, so this review is independent of the prover but not of the writer. Nothing in `archive/` was used. A11 (`annulus-inverse.md`) was not in the tree and was not read.*

## Verdict

A12 is correct as now stated. Each step uses only expansion, the spectral theorem, a compactness bound on one scalar function and the finite intersection property. The independent read is recorded under Integration below, and A12 is **reviewed**.

## Corrections relative to the brief

- The brief states the comparison $\|(e^{-tD}-e^{-t\Delta})x\|\asymp\|(1+D)^{-1}(D-\Delta)x\|$ per vector. It is stated per column and summed, so the Hilbert–Schmidt version carries the same constants with no dimension of $\mathcal H_N$. Only the passage to operator norm costs $\sqrt n$.
- A3 used $0\le e^{-tD}\le1$. Here $D\ge-\tfrac12$, so $\|e^{-tD}\|\le e^{t/2}$. The trace identity for $\|R\|^2_{\rm HS}$ is pure algebra and survives. Item 3 of A3 is not reused.
- The noncommuting step is done by writing $1+D=P(1+K^*)$, the adjoint of $1+D=(1+K)P$. Without it one obtains $(1+D)^{-1}=P^{-1}(1+K)^{-1}$, with the bounded factor on the wrong side for a left-weighted residual.
- The constants of item 2 depend on $t$, $\Delta_{\max}$ and the floor $-\tfrac12$. Joint continuity at $d=\infty$ needs uniform convergence of $\psi\to e^{-t\delta}$ in $\delta\le\Delta_{\max}$, which holds.
- The one-sided extension is stated with norm conditions, not operator inequalities. A form inequality $1+D\ge\gamma P$ controls $\|(1+D)^{-1/2}P^{1/2}\|$, not $\|(1+D)^{-1}P\|$, when the operators do not commute. The upper condition $\|P^{-1}(1+D(b))\|\le\alpha$ is convex in $b$. The lower condition $\|(1+D(b))^{-1}P\|\le\beta$ is not known to be convex, so the note uses the graph ball as a convex inner set and claims no more.
- The brief's "finite simultaneous feasibility" is the finite intersection property over all finite sets of sizes. Convexity adds Helly's reduction to $m+1$ sizes. Either way it remains a proof obligation, which the note says.
- Both counterexamples are given. The second shows that a preconditioner chosen after the fit can hide any defect, which is the reason $P$ precedes $b$.

## Checked

- Items 1 to 5 by hand, including the adjoint identity, the two bounds of item 4 and convexity and closedness of each constraint set.
- Numerically, on random $40$-dimensional data with $n=3$ and $t=0.7$: the trace identity to $10^{-15}$ and both inequalities of item 4, with worst ratios $0.975$ and $0.971$ for $q\le0.77$. A grid over $d\in[-\tfrac12,10^6]$ and $\delta\in[0,3]$ gives $0.122\le\psi\le1.175$. The lower value is the limit $e^{-3t}$. This is a sanity check only.
- Both counterexamples by direct computation.

## Not checked or open

- The key-risk paragraph is a heuristic. No estimate shows that a fixed intensive coupling change leaves the graph ball, or stays in it, for any lattice family.
- Helly's theorem is cited from memory without a page. Item 5 does not depend on it.
- Notation was chosen to match A3. Against A11, the generator residual is $R$ there and $Y$ here, and $K$ names a coupling set there and a graph-ball defect here. The meanings agree.
- Register row added at integration, see below.

## Integration

*Opus 5.5, 14 December 2026.*

- Fable 5.2 read the typeset A11 and A12 independently of Astra and of both writers and accepted them, with two corrections to A11. The shifted lower floor compares $y_N$ with the global minimum only, and the weak example of A11e item 2 must use bounded energies $1,3$ with $\Delta=2$. Astra applied both and reread the typeset A11 and A12. This evidence was relayed by the coordinator, and the Fable report itself is not in the tree.
- Register row A12 added as reviewed, depending on A3. The cross-reference to A11 in the note was checked against the integrated A11.
