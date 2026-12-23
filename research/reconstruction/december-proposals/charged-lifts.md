# Can evolved charged operations be performed locally on all punctures?

*PR182, open note · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). **Nothing here is proved.** This records a question, a possible route and the step that is missing.*

**Question.** [PR175](../local-lifts/README.md) shows, on the **unit** puncture and for neutral marks only, that an operation evolved for a short real time is again performed by coupons of a slightly larger arc. The hypotheses are (L) and (Sq) there, a local self-turned face with bounded heat on squares, for any nontrivial unitary fusion category. Do the same lifts exist on all punctures at once, for neutral and for charged marks, with adjoints and products and in the same window of real times?

**Idea.** A charge is a strand labelled by an object of the centre that runs in front of the lattice. Its half-braiding lets it pass every face and every neutral coupon. So it can be turned with the network. In each reading it should cost a constant that depends on the number of its turning points and not on the size.

**Expected finite identities, argued only in outline.**

- *Exchange.* A charged family acting on the left word of one arc and one acting on the right word of a disjoint arc commute exactly at finite size, because they act on different tensor factors. Phases appear only if both are written in one chart.
- *Duality.* On the sum of all punctures the commutant of the neutral coupons of $J^c$ is spanned by the charged families of $J$ followed by maps of the puncture line. This would replace Lemma H of PR175, which holds on the unit puncture.

Neither has been compared with the conventions of A54.2 and A70.

**The missing step.** The strip bound and the diagonal readings of [PR166](../diagonal-propagation/lattice.md) are needed for clusters that carry charged strands, with a constant independent of the size. Not worked out are the sides and orientations of the strands in the four reflected copies, the square roots of faces next to an attached strand, strands that pass through a strip, and the analyticity in position for charged matrix elements, whose momenta differ by the spins of the punctures. If some strand must turn a number of times that grows with $n$, the route fails as planned.

**What would follow, if that step holds.** Exchange of charged families at short real times, lifts on all punctures by the argument of Lemma W of PR175, and a form of the duality that [PR149](../transfer-readout/README.md) takes as an input. Whether it would match the exact hypotheses of PR149 was not checked. Preparation from short arcs, a light cone of slope one, a rate, a Hamiltonian and a face with a nontrivial limit would stay open in any case.

**First test.** One creation coupon and its adjoint in the strip bound of PR166, with the strand followed through the four copies.

**A separate open question.** Do bounded sequences in the finite commutant of **two** gap algebras have limits that commute with all neutral marks in both gaps? Two operators that are each spread over two interlaced intervals do not fit in one diagonal strip, so the route above does not reach this.
