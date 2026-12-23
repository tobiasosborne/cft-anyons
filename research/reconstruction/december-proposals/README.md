# Which arguments were left unfinished in December 2026?

*PR182 · 23 December 2026 · Claude Opus 5.6. [Programme](../../../PLAN.md#unfinished-arguments) · [PR151](../vacuum-return/README.md) · [Claim register](../../README.md)*

**Status. Everything in this directory is proposed and has no review.** These notes were frozen when the round ended. Each was written once by one author. They are kept so that the arguments, their hypotheses and their gaps are not lost. No work on them is assigned. No other study depends on them.

All statements are for an arbitrary unitary fusion category, nontrivial unless a note says otherwise, and for a supplied positive self-turned face. **No note constructs a passing rule or a fixed point.**

| Note | Question | Content | State |
|---|---|---|---|
| [diagonal-limit.md](diagonal-limit.md), DL0–DL9 | Do square tori and diagonal tori give one plane functional? | For $F>0$, $S(F)=F$ and the square heat bound, every limit of the torus functionals would be positive under the reflections along the axes **and** the diagonals. This is hypothesis (P) of [PR179](../stretch-field/README.md) | Complete first draft of DL0–DL8. DL9 is a conjecture |
| [four-squares.md](four-squares.md), T0–T4 | Is the ratio of four squares to one large square bounded? | For a strict face, $\Lambda_n-fn\to0$ with an explicit rate, so that $\kappa_n$ grows more slowly than $n$. The bound depends on $d_u$ only | Complete first draft. **No heat bound follows.** T3 is the least checked part |
| [unit-gap.md](unit-gap.md), UG0–UG4 | When does a rule keep a uniform gap in the unit puncture? | One expectation on one finite torus, above a threshold that falls like $1/N$, would force the gap at that scale. Strict positivity, the turn and heat do not | UG3 is conditional, and its hypothesis is verified for no rule in which the critical variables carry charges. UG0(ii) is a decoupled spectator and counts as no progress |
| [descent-selection.md](descent-selection.md), DS1–DS4 | Can passing to a smaller category remove unwanted vacua? | DS1. A descent never lowers the number of neutral vacua. DS2. A rule moves across a supplied Morita context with the same spectra | DS1 and DS2 are complete first drafts. **DS3 rests on two unchecked inputs and DS4 is not a proof** |
| [capped-corners.md](capped-corners.md), COR1–COR3 | Does a square of faces with four free corners return to the same variables, and does its charge select a rule? | It returns, stays positive and self-turned, and its cup channel always has the share $1/d_u$. So this number selects nothing | First draft. A partial negative result for one proposed test |
| [charged-lifts.md](charged-lifts.md) | Can evolved charged operations be performed locally on all punctures? | A question, a possible route and the missing step | **Open note, nothing proved** |

## What to check first

- **diagonal-limit.md.** DL2 is a lemma of function theory without a category. It needs a bound on the pair function in all four families of strips **up to the coincident point**. A bound that grows near that point, such as DP4 of [PR166](../diagonal-propagation/README.md), is not enough. DL1 supplies the stronger bound only for a fixed number of fixed local marks, normalised in all rotated readings. An arbitrary bounded operator on $o(n)$ cells is **not** covered. The four reflections rest on this. $F$ with a kernel is not covered.
- **diagonal-limit.md, on the circle.** DL4 has an error $o(1)$ without a rate. A stress tensor on the circle needs the inequality (D) of DL8 at wavelengths of order $n$, and that is open.
- **four-squares.md.** The cut in T2 ⟨1⟩2, then the tile with half gates in T3. The question it began with, a bounded ratio of closed traces as asked in [PR162 HF10](../heat-windows/README.md), is neither proved nor refuted. Compare the bounds with [PR176](../entropy-slope/README.md).
- **unit-gap.md.** The strip lemma in UG2 when $F$ has a kernel. UG1 and UG3 use NC0, a working note that was later replaced by [PR172 NR0](../neutral-response/proof.md#2-nr0-two-components-on-a-half-ring), which is reviewed. NC1–NC3 became NR1–NR3. The step numbers and the exact form that UG1 uses were not compared with NR0. The *companion's Conjecture A* was withdrawn from PR172.
- **descent-selection.md.** For DS2, whether PR44.1 holds without $1\subset V$. For DS3, the mirror rule and a unitary Morita context between $\mathcal C\boxtimes\mathcal C^{\rm mp}$ and $Z(\mathcal C)$ in the form used. For DS4, the seam. DS3 would give the converse for each category that [PR163](../transfer-descent/README.md) leaves open. It is an equivalence of open statements.
- **capped-corners.md.** The leg-by-leg form of the turn in COR1. For reducible $u$ the complement of the cup contains neutral vectors, so the share is a genuine charge only for simple $u$ with $d_u>1$.

## Edition

The working texts were changed only in their headers, in links, in remarks about the course of the work, and in references to studies that have since appeared here. In [diagonal-limit.md](diagonal-limit.md) the labels LD0–LD6 are those of an earlier draft of PR179, whose outputs are now SF1–SF6. The correspondence of the single statements was not checked. [charged-lifts.md](charged-lifts.md) is a short summary of an outline, whose statements were not proved.
