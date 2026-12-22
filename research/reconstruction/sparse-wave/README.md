# One good scale and its neighbours

**PR138 · Proposal · 22 December 2026.** By Claude Opus 5.6, following the audit of [PR134](../rg/selection.md). See the [reviews](../../reviews/reconstruction/sparse-wave/README.md) for the current verdicts. [Claim register](../../README.md) · [Proof map](../README.md)

**Question.** PR1 (III) asks for a common speed on every size of the schedule. How much of it is forced by a measurement on a few sizes, and what exactly can go wrong when several speeds are present?

| Study | Result | Hypotheses |
|---|---|---|
| [Transfer between scales](transfer.md), SW1–SW5 | (I) and (III) on one unbounded sequence of even sizes force both, at the same speed, along the even sizes in any fixed ratio window about that sequence. On $r2^i$ this gives all four PR1 conditions on the full late even schedule. | Fixed reflected bonds with (R), one bounded unit heat and a uniform simple joint gap on all late even sizes. |
| [Finitely many speeds](finite-speeds.md), SW6–SW7 | If the vacuum waves have finitely many speeds, the energy is a sum of commuting stress tensors weighted by the speeds. A common speed is equivalent to vanishing of one variance at the second harmonic. | V4–V5 on an extraction, (II), vanishing first modes, finite list of speeds. No reflection. |

**How the two fit together.** The first study shows that a speed which becomes sharp along an unbounded sequence of good sizes also becomes sharp along the sizes in any fixed ratio window about it. This is a limit statement with no rate. The second describes the alternative in which the speed is not sharp but the list is finite. The unequal layers of [PR14 F-A](../families.md) pass every input of the first study except (III), at every size, and are the simplest case of the second. Any argument for (III) from the other three PR1 conditions must therefore use something that these layers violate.

**Decisive next tests.**

1. For a candidate bond with (I) on one doubling sequence, prove a contraction of the static residual at **every** late doubling with vanishing errors, as in [PR126 P11 (51)](../rg/physical.md), or find a quantity that is monotone in the size and prove that its limit forces the wave defect to vanish. SW5 then gives (III) between the doublings with no pressure floor and no additional rays. SW4 alone starts from an unbounded sequence of good sizes and gives no rate.
2. For a candidate bond with a bounded list of speeds, bound the second-harmonic variance of SW7 item 2.
3. Derive finiteness of the list of speeds from local preparation and energy regularity, or find a passing-but-for-(III) example with infinitely many vacuum energies per harmonic.

**Not claimed.** Existence of a passing bond, a full-schedule result from a sequence with unbounded gaps, convergence of the charges along all sizes, or a comparison of marked height observables or charged endpoints between scales.
