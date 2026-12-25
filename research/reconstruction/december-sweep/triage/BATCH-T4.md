# Batch T4 · Neutral coexistence, the unit gap and twisted charges

*Reader: Claude Opus 5.6, 25 December 2026. Slots 08b, 08a, 17, all cut off by the quota and all read in full. First reading only, no verdict. Records: `08b.md`, `08a.md`, `17.md` in this folder.*

All three files are complete and self-consistent as notes. No statement was found without a proof, and no section is half written. The only material lost is a direct gap bound that 08a was working on, of which 08b has a version. I found no fatal error. I did not check every constant. Each record says what was checked.

**What the batch does not contain.** No draft proves a uniform unit gap for an active non-summable family. No draft constructs a rule with an unconfined twisted charge. Every family for which a unit gap is proved is massive.

## Ranked results

1. **GOLD · A kink inside the self-turned cone** (08a Lemmas 1–3 and Theorem 4, 08b Propositions 1, 3 and Theorem 4). A strict summable self-turned face has several unit vacua if and only if the pressure has a kink along some fixed variation inside the cone after a fixed blocking. Jump at least $1/\sqrt{8r}$. Settles the stated open step of PR178, twice and independently.
2. **GOLD · Turn-odd marks vanish on low levels** (08b Lemma 2 and Proposition 3). With bounded heat on one orbit, $\lVert P(E)xP(E)\rVert\le C\sqrt{(1+E)m/n}$ for every mark on $m$ cells that changes sign under the turn, in every puncture. Needs no summability and no simple ground.
3. **GOLD · Coexistence can be removed by an arbitrarily small legal change** (08a Theorem 7, kernels in Theorem 11). From a summable face with $r\ge2$ unit vacua, one self-turned line on a fixed block has a simple unit vacuum at every small nonzero field.
4. **GOLD · Neutral zero levels are classical under bounded heat alone** (08a Lemma 14, Theorem 15). Half-ring operations compress to one maximal abelian algebra, the same for both halves and every translate.
5. **GOLD/SILVER · Splitting that is not exponentially small suffices** (17 Outputs B, C, C1). Witnesses with bounded past heat and $\log(1/g_n)=o(n)$ for the joint splitting at their own size give light charges and the floor at every cluster point.
6. **SILVER, high · Finite criterion for the unit gap** (08a Corollary 16, Theorem 17). Under bounded heat a uniform unit gap is equivalent to one response bound below $\frac12$ over translation averages of self-transpose projections on less than half the ring.
7. **SILVER, high · Lower bound on the second unit level at one size, no heat** (08b Theorem 4D). In terms of unit tops of auxiliary self-turned faces. Limited reach, see below.
8. **SILVER, high · Signed neighbourhood obstruction** (17 Output H). Every self-turned face in an explicit norm neighbourhood of a neutral background confines all twists. PR171 needed positive coupling.
9. **SILVER · Kernels included** (08b Lemmas 4A, 4B, Theorem 4C). Two reflections compare the staggered pressure with that of one self-turned face.
10. **SILVER · The PR172 response** (08a Theorem 18, 08b Proposition 7). Limit $\tanh(\delta/2)$ if $r=1$ and $1$ if $r\ge2$, for summable faces.
11. **SILVER · Exact twist identity** (17 Output A). The sign of the change of the unit trace selects the size at which a twist is light.
12. **SILVER · Tests with untwisted charges only, and short-arc preparation under confinement** (17 Outputs D–G).
13. **SILVER · Uniform regularity on contracting families** (08a Theorem 12, 08b Lemma 6 and Propositions 7A, 8, 9).

## The questions of the coordinator

**Is there a mechanism that excludes neutral coexistence?** In the summable regime, yes in the sense of item 3, by changing the face. For a given face, no. In the active regime, no. Items 4 and 6 describe what a second vacuum must look like and give equivalent tests.

**Is there a criterion at finite size?** Two.

- 08b (9): $16E_{2,m}\ge8m\Lambda_m-16m\Lambda_{m/4}-P_{m,l}$, for one face $F\ge0$ with $S(F)=F$ and nonzero transfers, $m\in8\mathbb N$, $m\ge16$. It involves a supremum over projections on $m/2$ cells. No heat, no summability.
- 08a Theorem 17: needs bounded heat, and applies from a size that is not computed.

**Is there a kink inside the cone, and when?** Yes.

| Version | Face | Needs |
|---|---|---|
| 08a Thm 4, first part | strict, or a support condition | bounded heat and a mark of **fixed** width with a persistent spread at bounded levels |
| 08a Thm 4 and 08b Thm 4 | strict | summable, $r\ge2$ |
| 08b Thm 4C, 08a Thm 11 | kernel allowed | summable, $r\ge2$. The variation is a smooth curve |

"The boundary of the contracting region" in the transcript of 08b was a first version. The final proof does not use it. It covers every summable face.

## Twins 08a and 08b

They agree, and they found the same mechanism independently within minutes of each other: a turn-odd field is anti-Hermitian in the diagonal reading. The constants coincide. The proofs differ. **I found no contradiction.** 08b has the shorter and stronger local estimate, the shorter treatment of kernels and the gap bound at one size. 08a has the selection theorem, the structure theorem under bounded heat, the equivalence of Theorem 17 and the case $r\ge2$ of the PR172 response. They should be merged: 08b Proposition 3 as the basis, then 08a.

**Against PR183.** PR183 finds a kink in the ordinary doubled system for a **charged** obstruction and leaves a variation inside the original cone open. Here the obstruction is **neutral**, the system is not doubled and the variation is in the cone. PR183 does not need summability. Proposition 3 holds in charged punctures too, so it may help on that open point of PR183.

## Two cautions of my own, not in the drafts

1. **Reach of 08b (9).** By reflection positivity the cost of a pin with vacuum expectation $q$ is at most $\log(1/q)$ per block. Some projection has $q$ near $\frac12$ when the vacuum on the block has no large atom. Then (9) can be positive only if $8\kappa_{m/4}-2\kappa_m<\log2$ approximately, that is $\kappa<0.116$ at constant $\kappa$. A conformal limit with $\kappa=\pi c/6$, $c\ge\frac12$, has $\kappa\ge0.26$. So the test as it stands should not certify a conformal rule. This is a heuristic argument, for a referee to check.
2. **17 Output A1** requires a sign of the trace change that a passing rule does not have at long aspects.

## Conflicts

None between drafts, and none found with PR140, PR153–PR155, PR159, PR160, PR171 or PR177. Theorem 7 of 08a is compatible with PW6: both sides of a coexistence point have simple unit vacua.

## Ideas to carry forward

- A persistent neutral order must be visible on slightly less than half the ring, at every translate, by one self-transpose projection.
- The congruence $(V\otimes V)W(V\otimes V)$ as the simplest legal field on any strand (08a §7.3).
- The two-reflection face $K_b$ as a device to make legal faces from any pinned diamond (08b Lemma 4A).
- Subtraction at the horizon, which makes the growth term vanish (17 Output B).
- Near a face with exactly two unit vacua, coexistence looks like a wall with a different vacuum on each side. A loop in the convex cone that crosses it once could then be filled by a disc only through a **non-summable** member or a face with $r\ge3$. PR177 PW5 uses exactly the second way out. My remark, not proved. Heat and category activity at such a member would remain open.

## The step most likely to give the past neutral gap for witnesses

**Improve 08b Theorem 4D by repeating the pin, and combine it with 08a Theorem 15.**

- Pin $a$ or $1-a$ at every $m/K$ periods in place of every $m$. The same argument as in 4D ⟨1⟩1–2, with $m/K$ an even integer, gives for the projection $a$ selected there and for **both** $b=a$ and $b=1-a$
$$
 2E_{2,m}\ \ge\ K\big(fm^2/K-\Phi^{(K)}_b\big)-C_m,\qquad C_m=8\kappa_{m/4}-2\kappa_m .
$$
 I checked this computation for the staggered pressure. $C_m$ does not grow with $K$, and the ceiling $\log2$ of caution 1 becomes $K\log2$.
- The estimate is at one size and needs no late-size cutoff, no summability and no uniform rate. It can be applied at each past size $m\le n$ of a witness, where $C_m$ is bounded by the past heat.
- 08a Theorem 15 and Corollary 16 suggest that only self-transpose projections whose expectation in low states does not depend on the position need testing. A version with a finite horizon has to be written.
- **What remains to be proved is one inequality:** for the family at hand, holding a block of $m/2$ cells in $a$, or in $1-a$, for a time $m$ costs more than $C_m$ by a fixed margin. This is a statement on finite pressures of a pinned system. None of the drafts proves it for an active family, and I do not know whether it holds at a conformal rule.

Independently of this, 17 C1 already gives light charges and the floor from past heat and a joint splitting that is not exponentially small, with no neutral gap.

## Proposed review order

1. 08b Lemma 2, Propositions 1 and 3, Theorem 4, together with 08a Lemmas 1–3 and Theorem 4. **High.**
2. 08a Lemmas 13, 14 and Theorems 15, 17. **High.**
3. 08a Lemmas 5, 6 and Theorem 7. **High.**
4. 17 Outputs A, B, C, C1. **High.**
5. 08b Lemma 4A and Theorem 4D, with caution 1 and the repeated pin. **Medium to high.**
6. 17 Output H, with the neutral variant as its own statement. **Medium.**
7. 08b Lemma 4B and Theorem 4C, 08a §7, 08a Theorems 12 and 18, 08b §§5–6, 17 D–G. **Medium to low.**

If 1 survives, change the PR178 row and guide, the PR178 paragraph in PLAN.md, and the sentences on PR177 and PR178 in AGENTS.md.
