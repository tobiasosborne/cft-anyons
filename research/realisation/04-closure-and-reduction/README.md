# 4. Moves, Witt classes and the smallest sufficient statement

**Angle.** Reduce before constructing. First prove or refute the [expected relations](../conjecture.md#2-expected-relations) between the forms of the conjecture, in Lamport notation with sources. Then list the analytic moves under which the class of realised categories is closed, each with its hypotheses. These are local extension, orbifold, coset, product, intermediate net and mirror extension. Then find the weakest statement that is equivalent to the full conjecture.

**Why it might work.** Every known realisation is a chain of such moves from a few seeds. A reduction of UR1 to UR0 plus one representative of each Witt class, or of UR0 to prime or simple pieces, would tell every other pair what is really needed.

**Hard point.** [PR70](../../reconstruction/closure-limits.md) shows that six categorical moves from stated seeds do not reach the Haagerup, Asaeda–Haagerup, 2221 or extended Haagerup categories. So the missing move is not one of those. An orbifold needs a categorical group action to lift to the net, and no general lifting theorem is known.

**Decisive first question.** Is the class of $\mathcal C$ with $Z(\mathcal C)$ realised closed under graded extensions? If it is, what remains? If it is not, name the obstruction. In either case state one move that, added to the known ones, would reach every category.

**Starting points.** Davydov–Müger–Nikshych–Ostrik, the Witt group (arXiv:1009.2117). Müger on the quantum double (arXiv:math/0111205) and on orbifolds of conformal nets. Kawahigashi–Longo–Müger (arXiv:math/9903104). Xu on cosets and mirror extensions. Bischoff (arXiv:1608.00253, arXiv:1506.02606). In this repository PR70 and, for the lattice analogue of a reduction to prime categories, [PR163](../../reconstruction/transfer-descent/README.md).

Starting points are named from memory and are unverified. Read the source before any use, as the [brief](../BRIEF.md#rules-of-proof) requires. Write only in `fable/` or `opus/` of this folder.

**After the first wave.** By the [digest](../digest/04-closure-and-reduction.md), which is unreviewed like the drafts it describes: the drafts claim four of the expected relations of the conjecture, the step from UR0 to UR2 for the structural clauses only. That UR2 gives UR0 is claimed only under extra hypotheses. Closure under graded extensions is claimed to be equivalent to a lift of the symmetries of the centre to some net. Whether that holds is open, and it is claimed not to be formal. The missing move beyond it is a maximal step without a grading.
