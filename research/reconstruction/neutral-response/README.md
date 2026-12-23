# Which response of the plane excludes a slow second level in the unit puncture?

*PR172 · 23 December 2026 · Claude Opus 5.6. [Proofs NR0–NR3](proof.md) · [Reviews, hashes and changes](../../reviews/reconstruction/neutral-response/) · [PR151](../vacuum-return/README.md) · [PR160](../intermediate-sizes/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Let $F\ge0$ be a local face for an arbitrary nontrivial unitary fusion category, equal to its own quarter turn. Suppose the transfer on one ring of $m$ cells has a bounded normalized unit trace $\operatorname{Tr}(T_{1,m}/\lambda_m)^m$ and a bounded number $\kappa_{m/4}$, and in the unit puncture a second level close to the top. Is this visible in the infinite plane? Which inequality for the plane excludes it?

**Answer.** It is visible in the response of a **modified** system. There is a contraction $a$ on $m/2$ cells. Insert $1-a+e^ta$ once in every block of $m$ by $m$ cells, with mirror images in alternate columns. As $t$ increases, the slope of the pressure per block rises from nearly $0$ to nearly $1$ in a short window at bounded $|t|$. So a bound below one on all such rises, together with the same bounds on the trace and on $\kappa_{m/4}$, gives a gap in the unit puncture. The bound on the response is a hypothesis. **No rule with a nontrivial limit is shown to satisfy it.**

**Review.** Verdicts, the hashes they refer to and the change log are recorded only in the [review directory](../../reviews/reconstruction/neutral-response/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

$\lambda_n$ is the top at size $n$, $\kappa_n=n(\Lambda_n-fn)$, and $\phi_a(t)$ is the pressure per block of the modified system.

| Output | Statement | Hypotheses |
|---|---|---|
| [NR0](proof.md#2-nr0-two-components-on-a-half-ring) | A positive contraction that preserves the cone of a finite-dimensional $L^2$ algebra, has trace at most $W$ and two eigenvalues close to $1$ admits $0\le a\le1$ that almost separates two almost invariant positive vectors. The threshold depends on $W$ and the required precision $\rho$ only and is not computed. | None on categories |
| [NR1](proof.md#3-nr1-the-labels-and-the-pressure-of-the-modified-system) | $\phi_a$ exists for every $a$ and is convex with slopes in $[0,1]$. If $a$ satisfies [(1)](proof.md#2-nr0-two-components-on-a-half-ring) for $\tau=(T_{1,m}/\lambda_m)^m$, then $\max(\phi_A+t,\phi_B)\le\phi_a(t)\le\max(\phi_A+t,\phi_B)+\log(1+\gamma)$ for all real $t$, with $\phi_A,\phi_B$ close to $\phi_a(0)$ and explicit $\gamma$. | Local self-turned $F\ge0$, one block size $m\in8\mathbb N$, $m\ge16$. The constants involve $\kappa_{m/4}$, $\kappa_m$ and $\rho$ only |
| [NR2](proof.md#4-nr2-the-slope-of-the-pressure) | If the second level of $T_{1,m}$ is below a threshold, some $\phi_a$ has slope at most $\vartheta$ at $t_*-\delta$ and at least $1-\vartheta$ at $t_*+\delta$, with $\lvert t_*\rvert\le8\bar\kappa+1$. | $\operatorname{Tr}(T_{1,m}/\lambda_m)^m\le W$ and $\kappa_{m/4}\le\bar\kappa$, at this one $m$ |
| NR2.1 | $\lvert\phi_A-\phi_B\rvert\le(4\kappa_{Nm/2}+2e)/N^2$ | (1) as in NR1 and in addition, on one ring of $N\ge4$ blocks, $N$ a power of two, $\lVert\mathbf Q_s^{1/2}T_{1,Nm}^m\mathbf Q_s^{1/2}\rVert\ge\lambda_{Nm}^me^{-e/N}$ for both labels $s$. This is supplied and not proved |
| [NR3](proof.md#5-nr3-a-bounded-block-response-excludes-a-slow-second-level) | Block response at most $1-\eta$ at one $m$ gives a second level of $T_{1,m}$ above a constant. If this bound holds at **all late** sizes of a doubling orbit with (Heat), every closed limit has a simple **unit** ground. The response is never below $\tanh(\delta/2)$. | The two bounds of NR2, for instance from $\varepsilon_{m/2},\varepsilon_m\le E$, and the response bound at the same $m$. For the limits, (Heat) on the orbit and the response bound at all its late sizes |
| [NR3.1](proof.md#5-nr3-a-bounded-block-response-excludes-a-slow-second-level) | The face of VR2(ii) has a constant closed record. It satisfies the heat and finite-size bounds with $W=1$ and $\bar\kappa=E=0$. Its response is $\tanh(\delta/2)$. | An arbitrary nontrivial unitary fusion category. The record has zero generators, so it leaves existence with a nontrivial scaling limit open. |

The thresholds do not depend on the category, the strand, the face or $m$. They are not explicit, since NR0 uses compactness.

## What to keep apart

- **The original system and the modified one.** At $t=0$ the insertion is the identity. For general $t$ it acts once every $m$ periods on half of each block. The alternating block array is reflection positive at block boundaries and insertion rows. Its block periods and the support of the insertion depend on $m$. The array generally loses quarter-turn symmetry.
- **A growing arc and a local mark.** $a$ acts on $m/2$ cells and depends on $m$ and $F$. It is obtained by compactness. No mark on a fixed number of cells is shown to separate the components as $m$ grows, and none is excluded.
- **A steep slope and a transition.** For one $m$ NR2 bounds the slope on both sides of a window of positive width. **No kink of $\phi_a$ is proved**, for any $m$, $a$ or $t$. The two-sided bound of NR1 does not decide this. Its upper part comes from the bound $\log\lVert\mathbf M_t\rVert$ of [NR1 ⟨1⟩7 ⟨2⟩3](proof.md#3-nr1-the-labels-and-the-pressure-of-the-modified-system), which treats the columns as independent and is smooth in $t$. A first-order transition of $F$, or of any fixed system, is not a consequence. The step need not lie at $t=0$ either. It lies at $\lvert t_*\rvert\le8\bar\kappa+1$ per block.
- **Neutral and joint.** NR3 concerns the unit puncture. Charged ground states and light charges are not treated. NR3 is one sufficient condition and no classification of phases.

## Which heat is assumed

| Bound | Where it is used |
|---|---|
| Unit trace $\operatorname{Tr}(T_{1,m}/\lambda_m)^m\le W$ at one $m$ | NR0, hence NR2 and NR3(i). It makes the transfer compact in the limit |
| $\kappa_{m/4}\le\bar\kappa$ at one $m$ | NR2 and NR3(i), for $c$, $\gamma$ and $t_*$. In NR1 the number enters explicitly and no bound is assumed |
| $\varepsilon_{m/2},\varepsilon_m\le E$, the PR151 heat numbers at two sizes | NR3(ii). They imply the first two bounds |
| (Heat) of PR151 along a doubling orbit | NR3(iii), to bound the two heat numbers uniformly at late orbit sizes and to obtain the closed spectral limits via VR4. |
| Heat of the modified system | Neither assumed nor proved |

## Relation to PR151 and PR160

- **PR151.** The conclusion of NR3(iii) is the fourth row of the [table of uniform tests](../vacuum-return/README.md#the-uniform-tests), a simple unit ground in every limit. It is weaker than the joint test in the last row, on which the PR151 conjecture rests. The constant record of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) has a simple unit ground, charged ground states and $\kappa=0$. So a neutral gap alone guarantees neither a positive floor for $\kappa_n$ nor a bounded lowest level in every charge.
- **PR160 on sizes.** NR1–NR3(ii) concern one $m$ at a time and need no orbit. By [P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) heat on one doubling orbit bounds $\kappa_n$ at all late even sizes and $\varepsilon_n$ at all late multiples of four. So NR3(i) can be applied at every late $m\in8\mathbb N$ at which the response bound is supplied, also between the windows of P.4. Other even sizes are not covered. For a face that passes the joint test on the orbit, P.4 already gives the joint gap near the orbit sizes, and NR3 adds nothing there.
- **PR160 on weaker facts.** By [J2, J3 and R2](../intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy) heat, a unit gap and light charges do not imply the joint vacuum for semidefinite faces, relative to a supplied passing face. A unit gap from NR3 therefore does not replace the joint test.

## Open

- Is $\phi_a$ ever nondifferentiable under the hypotheses of NR2?
- Does a uniform neutral gap bound the block response away from one? Without this converse the hypothesis of NR3 may be stronger than its conclusion.
- Can the separating contraction be chosen on a fixed arc?
- Does some face with a nontrivial scaling limit satisfy the response bound at all late sizes, for an arbitrary category? The constant face of NR3.1 does not count. Existence of a passing rule, marked returns, a fixed member and the readout are untouched. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.

## Dependencies

| Input | Used in |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), [VR0](../vacuum-return/closed.md#1-families-of-transfers) | NR1 |
| [PR159.4](../moving-witness/simplicity.md#1-the-top-at-one-size) ⟨1⟩1 ⟨2⟩1–3 | The half-ring form. The positive definiteness assumed there is not used in these substeps |
| [PR160 B(ii), U0](../intermediate-sizes/progression.md) | One bulk term $f$ for all even sizes, nonzero transfers |
| [VR3(i)](../vacuum-return/doubling.md#1-the-inequality), [PR162 HF0(iii)](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) | NR3(ii) |
| [VR4](../vacuum-return/limits.md#1-the-set-of-limits) | NR3(iii) |
| [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [A1 §1](../../annulus-lattice.md#1-setting) | NR3.1 only |

NR0 uses no result on standard forms of von Neumann algebras beyond Kaplansky's density theorem. $\mathcal D>1$ and the generating property of $uu$ enter only through the imported statements. No literature search was made, no claim of novelty is made, and no numerics were used.
