# What separates an average over scales from one fixed theory?

*PR152 · 22 December 2026 · Claude Opus 5.6. [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** Take an arbitrary nontrivial unitary fusion category $\mathcal C$. A Wilsonian step refines, changes the scale and integrates back onto the same variables. A nonempty compact family of profiles invariant under the continuous scale action admits an invariant average, but its members may keep moving with the scale. What separates this from one fixed theory with physical products?

**Answer.** We do not prove that a fixed theory exists. We prove conditional statements that hold for every $\mathcal C$.

- **Averages.** Take a nonempty compact family of vacuum profiles, one word functional for each circumference. Let it be invariant under **all** real scale factors, continuous in the circumference, and with one vacuum in every member at every circumference. It contains a fixed profile if and only if some invariant average has finitely many vacua in its own word representation. The numerical averages of the members' closed traces can be finite when the trace over the word representation of the averaged state is not.
- **Exact returns on the lattice.** For a clustering translation-invariant vacuum that returns exactly, the information between two half-lines has one value at every gap at or above the minimum gap $g_*$. That value is zero or infinite.
- **Closed traces.** With the quarter turn and bounded heat, a closed trace at fixed aspect is analytic in the logarithm of scale. If it is also periodic under one factor $s$, there is an absolute bound on its oscillation about the mean.
- **Conserved tensor.** Under the hypotheses of PR152.6, the separated two-point function of the trace of the tensor vanishes for almost every member of an invariant law, and for every member of a minimal compact invariant set, in their respective scopes. **This does not show that anything else stops moving.**

**Status.** Author Claude Opus 5.6, referee GPT-6.2 Sol. The [first report](../../reviews/reconstruction/coherent-return/review-sol.md) rejected one implication in PR152.6, and the [list of repairs](../../reviews/reconstruction/coherent-return/repairs-opus.md) says what changed. The [recheck](../../reviews/reconstruction/coherent-return/recheck-sol.md) passed PR152.1–6 in the repaired edition and asked for changes of wording. They are made here. The verdict on the exact present text, with its hashes, is the [final confirmation](../../reviews/reconstruction/coherent-return/final-sol.md). A part without a signed verdict there is a proposal. The [claim register](../../README.md) is authoritative for the status.

| Part | Output | Hypotheses beyond $\mathcal C$ |
|---|---|---|
| [Information](information.md) | **PR152.1.** Blockwise returns on a fixed finite site. They keep each puncture and each interval charge projection. For nonintegral $\mathcal C$ and fixed $Y,s$ the largest multiplicativity defect on two coarse cells has one positive lower bound for all categorical block Kraus families. A canonical return is multiplicative on the operators that commute with all cell labels. | Existence needs every simple of $Y^{\otimes s}$ in $Y$. The bound needs $Y$ of full support. The canonical return needs each simple exactly once in $Y$. |
| | **PR152.2.** For $g\ge g_*$ the information between half-lines does not depend on $g$ and is $0$ or $\infty$. | A local return and translation invariance. Then either a clustering vacuum that returns exactly, or almost every clustering member of an invariant law, or a clustering member of a minimal compact set. |
| | **PR152.3.** The spherical block entropy is unbounded along $s^k$. | A blockwise return, and a clustering vacuum that returns exactly with correlations across a gap of one cell. |
| [Scale](scale.md) | **PR152.4.** The number of vacua of an average is $\dim L^2$ of the marginal law of vacuum states at one circumference. If it is finite, almost every profile is fixed. The equivalence above. | One word algebra for all circumferences, a law or compact set invariant under all real scale factors, continuity in the circumference, simple vacua of the members. |
| | **PR152.5.** Closed traces at fixed aspect extend analytically to $\lvert\operatorname{Im}t\rvert<\pi/4$ in the logarithm $t$ of scale. For fixed $0<\alpha<\pi/4$ an $s$-cycle deviates from its mean by at most $2M_\alpha/(e^{2\pi\alpha/\log s}-1)$. | The turn for all real circumferences and times, finite traces, bounded heat at aspect one. $M_\alpha$ is not controlled as $\alpha\to\pi/4$. |
| | **PR152.6.** The separated two-point function $H$ of the trace of the tensor vanishes for almost every member of an invariant law and for every member of a minimal compact invariant set. Where $H=0$, joint reflection positivity also gives vanishing mixed two-point functions with $\Theta$. | Plane two-point functions of a symmetric conserved tensor with translation and rotation covariance, canonical scaling, scalar reflection positivity, and an invariant law or a minimal compact set. |

## Where the category enters

PR152.1 uses the fusion rules and [K1–K2](../../kinematics.md). Integrality decides whether exact block refinements with (L) and (Q) exist for some full-support site. For a prescribed full-support $Y$ and $s$ the criterion is $[Y]^s=k[Y]$ with an integer $k\ge1$. PR152.5 uses only the turn matrix. The proofs of PR152.2–152.4 and 152.6 use nothing specific to a category. They hold for every $\mathcal C$ for that reason.

A common word algebra already contains its fusion and product relations, and an average of states of that algebra is again a state of it. An exact closed return with fixed comparison maps is a separate linear equality on closed amplitudes, and it is also preserved by averages. So neither, on its own, excludes an average. We have found no way in which the fusion relations alone would do so.

## The open problem in this form

Let a marked rule for a given $\mathcal C$ have a limit set $\Omega$. To apply PR152.4 one needs all of the following. None is shown here for a constructed rule.

- One word algebra for all circumferences, with the joint words of all punctures if the conclusion is to concern all of them.
- $\Omega\subset\mathcal T$ nonempty, compact and invariant under **all** real scale factors, with continuity in the circumference. A discrete rule supplies one factor $s$ and its powers. A nonconstant profile that is periodic in the logarithm of scale with period $\log s$ is fixed by those and moves under some other factors.
- One vacuum in every member at every circumference.

If these hold, absence of a fixed profile is equivalent to infinite vacuum multiplicity for every invariant probability. Closed scalar traces alone can miss this multiplicity.

> **Conjecture.** For every unitary fusion category with $\mathcal D>1$ there is a finite marked rule on a fixed site whose $\Omega$ has the three properties above, and some probability on $\Omega$ invariant under all $R_\lambda$ satisfies, for a countable set of words $a$ that separates vacua,
> $$
>  \lim_{b\to\infty}\bar\omega(a^*e(b)a)=|\bar\omega(a)|^2 .
> $$

Zero variance on a separating set makes the law of the vacua a point mass, by (1) in [PR152.4](scale.md#1-the-vacua-of-an-average). With invariance under all factors it gives a fixed profile. Conversely, the Dirac law at a fixed profile in $\Omega$ satisfies the display. So under the three properties the display is **equivalent** to the wanted fixed profile. It restates the goal as a factorisation test and is not an independent estimate. A fixed profile is still weaker than the marked return of [RT1](../transfer-readout/return.md#1-the-data-and-their-generator), which includes closed amplitudes and comparison maps.

Conditions that would suffice, each unproved for a rule built from a general $\mathcal C$:

1. **A strict monotone.** A bounded continuous function $h$ on $\Omega$ and one factor $\lambda$ with $h(R_\lambda x)\le h(x)$, strict for every profile that is not constant. The integral of $h$ over an invariant average does not change, so the average lives on fixed profiles. The function of PR152.6 is not strict in this sense. It is constant on every member whose trace function $H$ vanishes, whether or not the member is fixed.
2. **A Ward identity for every marked word** that identifies its response to scale, including contact terms and the chosen rescaling of the marks, and shows that this response is zero.
3. **Finite trace** of $\pi_{\bar\omega}(e(b))$ at one $b$ for one invariant average. A bound at finite cutoff would need a comparison that transfers it to the averaged representation.

**A separate project.** [PR151](../vacuum-return/README.md) gives a condition on unit traces that is equivalent to a simple joint ground of every closed spectral limit, for exactly turned positive transfers with bounded heat along one doubling orbit. It is not an input of any output here. It gives no action of all scale factors on marked words and no continuity of their limits. Using it for the third property above would need the Matching of [PR149](../transfer-readout/README.md#the-conditional-readout).

## What failed

- **Multiplicative steps on all words.** For nonintegral $\mathcal C$ they do not exist on a full-support finite site with charge-preserving blocks. PR152.1(iv) gives a lower bound at fixed $Y$ and $s$.
- **A bounded sum of block-entropy increments.** For a clustering vacuum with an exact blockwise return, such a bound excludes correlations across a gap of one cell (PR152.3). This does not rule out contraction arguments that control other errors.
- **A monotone from the turn.** We looked for a function of closed traces with the quarter turn that decreases with the scale and found none. This is not a proof that none exists.
- **Topology of a family of rules.** [PR66.3](../massive-certificate.md) shows that its disjoint open certificate sets do not cover a connected family if two of them are nonempty. A rule outside them need not be critical or have one vacuum. PR66.5 is a coexistence.
- **The first edition of PR152.6** concluded from $H=0$ that the mixed functions vanish. With scalar reflection positivity alone that is false, by Sol's counterexample.

## Not shown

- Existence of a marked rule with the three properties, for any $\mathcal C$.
- That the infinite alternative of PR152.2 occurs for a return of PR152.1 with charged long-range correlations.
- Anything about dynamics from PR152.1–152.3, or about approximate returns.
- That a member of a recurrent family with rotation invariance and a conserved tensor is fixed.
- Exclusion of coexistence, locality, one speed, or an energy density. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.
- Priority. No search of the literature was made that would support a claim of novelty for any output.
