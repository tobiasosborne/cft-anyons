# When do witnesses that move with the size give one passing rule?

*PR159 · 23 December 2026 · Claude Opus 5.6. [Moving witnesses](witnesses.md) · [Positive rules at one size](simplicity.md) · [PR151](../vacuum-return/README.md) · [PR156](../casimir-floor/README.md) · [Claim register](../../README.md)*

**Question.** [CF5](../casimir-floor/proof.md#7-cf5-compact-families) of PR156 turns lower bounds at members that vary with the size into one member of a compact family with (Floor). Does the same work for the stronger joint vacuum test of PR151? The input is an arbitrary nontrivial unitary fusion category.

**Answer.** Compactness, continuity and one heat bound do not suffice for closed traces of trace class. The passing window of a member can start later and later, and end before the next sizes. If the tested number at size $2n$ is comparable to that of another member at size $n$, with errors whose sum over all later sizes is small against the margin, and passing windows of unbounded length exist with one aspect and one margin, then one fixed member passes. Positive definite local rules have a simple joint top at each even size, for every category, and some of them still fail the test.

**No passing local rule is constructed, and no local step that gives the comparisons.** What is constructed are families of closed data that fail, with the comparison map $x\mapsto4x$ on one of them, an open set of local rules that fail and, from a supplied seed only, a path of local rules that fail. The statements concern closed spectra. They are no progress on the existence of a passing rule beyond excluding one shortcut and stating what a comparison must provide.

**Review.** The verdicts and the hashes of all three files are recorded only in the [review directory](../../reviews/reconstruction/moving-witness/). An output without a signed acceptance there is proposed.

## Outputs

| Output | Statement | Scope |
|---|---|---|
| [PR159.0](witnesses.md#1-two-classes-of-closed-data) | The joint test $\liminf_n\pi_n(K)>\frac12$ for some $K$ is equivalent to $\limsup_nQ_n(Kn)<2$ for some $K$. | No heat bound is needed. Finite-dimensional or trace class data. |
| [PR159.1](witnesses.md#2-seeds-and-a-sum-with-two-area-factors) | A sum of two copies of one datum with area factors and the constant record $v^0$, with one heat bound. | Needs a seed. In trace class every $\mathcal C$ has one by PR153. In finite dimension a seed exists if and only if a passing datum with (Heat) exists. |
| [PR159.2](witnesses.md#3-compactness-alone-does-not-select) | Compact families with one heat bound and a passing witness at every late size, in which no member passes. (a) Windows of unbounded length. (b) A comparison of sizes by $x\mapsto4x$ with the error (6), and windows of bounded length. For the PR153 seed the comparison is the operator identity $T_{2n}(x)^2=T_n(4x)$. (c) The local form. (d) For finite-dimensional data, and for nonnegative rules, the selection principle is false or its hypothesis is never met. | (a), (b) unconditional in trace class. In finite dimension and for local rules (a)–(c) need a seed as input. (d) is unconditional. |
| [PR159.3](witnesses.md#4-long-windows-and-a-comparison-of-sizes) | Comparison (7) with accumulated error at most $\delta/4$, and windows of unbounded length with one aspect and one margin $\delta$, give one fixed member that passes. | Compact metric family. (7) and the windows are supplied. |
| [PR159.4](simplicity.md#1-the-top-at-one-size) | For $F=S(F)$ positive definite the joint top of the transfer is simple and in the unit puncture at every even $n\ge2$. | Every $\mathcal C$, any multiplicities. Nothing uniform in $n$. |
| [PR159.5](simplicity.md#2-positive-definite-rules-that-fail) | For every $\mathcal C$ a nonempty open set of positive definite rules with (Heat) fails the joint test. | Unconditional and local. |
| [PR159.6](simplicity.md#3-from-one-size-to-all-later-sizes) | If the second level and the heat at size $2n$ are bounded by those of another member at $n$, the errors of the second level sum to less than the strict margin at one size, and those of the heat sum to a finite number, then the strict bound and the heat bound pass to all later sizes. | Bookkeeping. The comparison is supplied. |

## Three classes that must be kept apart

| Class | Passing member for general $\mathcal C$ in this study or those cited | Counterexample to selection by compactness |
|---|---|---|
| Closed traces of trace class | Yes, from PR153. The spaces are infinite dimensional already at one size and carry no spatial support | Unconditional, PR159.2(a), (b) |
| Finite-dimensional data (F), and nonnegative rules $F=S(F)\ge0$ | No | Only from a supplied passing member. Without one the selection principle is empty, PR159.2(d) |
| Positive definite rules | No | **None, not even from a supplied member.** The path of PR159.2(c) is positive definite except at one end point. A compact set of positive definite rules with moving witnesses and no passing member is not excluded and not exhibited |

## Relation to earlier results

- **[PR49](../variational-selection.md#1-a-compact-family-with-zero-testing-cost)** has an interval of interactions with vanishing infimum of the testing cost and no passing member, for one particular product. There the vacuum stays simple, and preparation or propagation fails. PR159.2 concerns the joint vacuum itself, for closed traces of every category. The mechanism, a small coefficient that acts on the scale of the area, is the same.
- **[PR95](../refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin) and [PR139](../crossing-maps/crossing.md#3-gap-and-heat-for-the-category-rings)** propagate a gap and the heat of **one** fixed interaction from a base size by one-step operator inequalities with summable losses. PR159.6 is this mechanism for turned transfers and is not new as an idea. PR159.3 has another input and another output. No base size is known to pass for a fixed member, and the member is found by following the comparison backwards along long windows. PR139.1 item 3 shows for an operator inequality in finite dimension that unrestricted comparison maps contain only ordered eigenvalues.
- **[PR151](../vacuum-return/README.md)** supplies the test, the constant record $v^0$ and the contraction VR3 used here. It notes that a further component at positive level is allowed. PR159.2 shows the consequence for families. PR159.0(iii) removes (Heat) from the equivalence of VR5(a) and (b) only. The equivalence with simple limits still needs it. PR151 also has, for every $\mathcal C$, an open contracting neighbourhood of a constant rule among all nonnegative rules (VR3.1(iii)). PR159.5 adds that it contains positive definite rules, to which PR159.4 applies at each size.
- **[PR155](../finite-return-rank/README.md)** counts the levels that an exact return of the complete unit trace must have. The exactly returning seed in PR159.2(b) has infinite dimensional spaces, and PR159.1(i) excludes such a seed in finite dimension. It lies outside the finite-rank hypotheses of PR155. An exact equality of one scalar in finite dimension is not excluded by this. The comparisons (7) and (12) concern one or two numbers and imply no rank bound. Nothing here bounds or constructs memory.
- **[PR156](../casimir-floor/README.md)**. In PR159.2(a) with a finite-dimensional seed the only member with (Floor) is $x=0$, where the vacuum is doubled. So CF5 cannot be strengthened to the joint test if a seed exists. CF6 doubles a given datum and its heat constant. Here each late size has a member with strict slack.
- **[PR103](../branching-turn.md)** proves the counterpart of PR159.4 for sums of Hamiltonian bonds. Its cut formulas are used.

## What is supplied and what is missing

**Supplied.** Seeds in finite dimension, the families in PR159.2(d), PR159.3 and PR159.6(i), one heat bound in PR159.2(d), the comparisons (7) and (12), and windows of unbounded length in PR159.3. **Derived.** The families of PR159.2 from a seed, with the comparison (6), the open set of PR159.5, the heat bounds in PR159.1, PR159.2(a)–(c), PR159.5 and PR159.6, the failure or existence of a fixed passing member, and the simple top at each even size for positive definite rules.

**First remaining obstacle.** For every $\mathcal C$, a set of rules mapped into itself by an actual local step, with (7) or (12) proved for that step and uniformly summable errors. For two fixed rules the discrepancy per cell does not depend on $n$. Adding its norm over about $n^2$ cells of an $n\times n$ torus gives no summable bound. An estimate would have to use cancellation after a common scalar is removed. This is a remark on one method and not a lower bound.

**Not claimed.** A Wilsonian return, which also needs retained local variables and marked words. A fixed closed limit, preparation of states from the vacuum, a readout of local dynamics, or any part of [PR0](../principle.md#6-the-direct-reconstruction-conjecture). The literature was not searched for precedents of PR159.2–159.4.

**Not included.** An argument that excludes order by a growth rate below the area for the linearised step was considered. It needs a further hypothesis on marks that was not derived, so it is left out.
