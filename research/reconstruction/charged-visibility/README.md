# Does one matrix entry per charge exclude a second ground?

*PR180 · 23 December 2026 · Claude Opus 5.6. [Proofs](proof.md) · [PR165](../charged-windows/README.md) · [PR167](../reflected-patches/README.md) · [PR151](../vacuum-return/README.md) · [Claim register](../../README.md)*

**Question.** A local rule has bounded heat and a gap $\Delta$ in the unit puncture near size $n$, for an arbitrary nontrivial unitary fusion category. [PR165](../charged-windows/gap.md#g8-the-half-gap-theorem) excludes a second joint ground if **every** charge has a level below $\frac12\Delta$. What if some charges are not that light? Must every charge be tested, and what is the least that must be known about each?

**Answer.** For each charge in a sufficient set **one** of two bounds is enough, and different charges may use different ones.

- **(L)** its lowest level is at most $\frac12\Delta-\varepsilon$.
- **(D)** one contraction on an arc of at most $\ell n$ cells, for a fixed $\ell<\frac12$, makes from the vacuum a vector whose two-point function at **one** positive time is at least $c$.

The constants $\varepsilon,\ell,s,c$ are fixed first. Then there is a threshold $n_*$, and the statement holds at each single size $n\ge n_*$ with these bounds. If there is a second ground, some charges fail both tests, and their total squared dimension is at least $2(d_A-1)\ge2$ for an algebra $A\ne1$ in the centre. So one nonunit invertible charge can always be left untested. Along a sequence of sizes with a second ground, on a subsequence, each of these charges has $\liminf\ell_q\ge\frac12\Delta$, and the best value in (D) tends to zero for each fixed $\ell<\frac12$ and each fixed $s>0$.

**These are implications for supplied data.** No rule, heat bound, unit gap or bound on a charge is constructed, for any category. It is not shown that the hypotheses can hold together at arbitrarily large sizes. The existence target of [PR151](../vacuum-return/README.md#the-remaining-obstruction) stays open.

**Review.** Acceptance and the hashes of the files are recorded only in the [review directory](../../reviews/reconstruction/charged-visibility/). Until a signed verdict there by a different model accepts an output, it is proposed.

## Outputs

| Output | Statement | Kind |
|---|---|---|
| [PR180.1](proof.md#2-how-much-a-nontrivial-algebra-leaves-out) | for a connected étale $A\ne1$ with any multiplicities, the simple charges in no local $A$-module have $\sum d_q^2\ge d_A^2-\sum_{p\subset A}d_p^2\ge2(d_A-1)\ge2$. A criterion for sets of charges that suffice as tests | explicit, category only |
| [PR180.2](proof.md#3-one-entry-is-accessibility) | (D) gives a unit eigenvector of level at most $\frac1{2s}\log\frac2c$ with an explicit overlap with an endpoint. Along a sequence, (D) for some constants at infinitely many sizes is the same as accessibility in PR165 on a subsequence | explicit |
| [PR180.3](proof.md#4-the-mixed-test-at-one-size) | at one size $n\ge n_*$, either the joint ground is simple with a gap $g$, or every charge outside the local modules of some $A\ne1$ fails (L) and (D). So (L) or (D) on a sufficient set gives the joint gap. PR180.3.1 is the version for sequences | uniform over rules, $g$ and $n_*$ from compactness, no rate |
| [PR180.4](proof.md#4-the-mixed-test-at-one-size) | the strict ratio of PR151 on one doubling orbit | uses PR180.3 and VR5 |
| [PR180.5](proof.md#5-a-state-of-low-level-on-a-half-ring-at-positive-times) | a state of levels at most $\eta$ and the vacuum differ by at most $9\sqrt{\eta/\Delta}\,e^{\Delta/2n}+\sqrt{2\eta k/n}$ on every word $W$ on a half ring with $\lVert W\rVert_*=1$ and $k$ transfer steps, charged letters allowed. $\lVert W\rVert_*$ is the product of the norms of the letters | explicit, separate supplement |

## Which sizes does each claim need?

**No output here needs the unit gap at all late even sizes.** Each needs it at the sizes in the table.

The heat bound is $\varepsilon_m\le E$ at sizes $m\in2\mathcal N$, with $\mathcal N$ the even sizes from four. $0<\alpha_*\le1$ is fixed.

| Output | Heat bound | Unit gap | Bounds on the charges |
|---|---|---|---|
| PR180.1 | none | none | none |
| PR180.2(i),(ii),(iv) | $m\le8n$, used in (i) | only simplicity of the unit level $0$ at $n$ | at $n$ |
| PR180.2(iii) | $m\le8n_i$ | even sizes in the windows $[n_i,(1+\alpha_*)n_i]$ of the sequence | at infinitely many $n_i$ |
| PR180.3 | $m\le8n$ | even sizes in $[n,(1+\alpha_*)n]$ | at $n$ only |
| PR180.3.1 | $m\le8n_i$ | even sizes in the windows $[n_i,(1+\alpha_*)n_i]$ | none, they are the conclusion |
| PR180.4 | all $m$ | even sizes in the windows $[n,(1+\alpha_*)n]$ of the late sizes $n$ of **one** doubling orbit | at the late sizes of the orbit |
| PR180.5 | none | size $n$ only | none |
| Joint gap at **all** late even sizes | all $m$ | **all** late even sizes | at all late even sizes. Apply PR180.3 at each |

In PR180.4 the windows leave gaps between $(1+\alpha_*)n$ and $2n$ if $\alpha_*<1$. For one rule, bounded heat on the orbit gives bounded heat at all even sizes with another constant. [PR160 P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) covers the sizes from four times the first one, and the finitely many smaller ones have finite heat. No such reduction is known for the unit gap.

## One entry and access to every state

(D) bounds **one** number for each charge. By PR180.2 it says that **some** eigenvector $Y$ of a bounded level has $\langle Y,\Omega P\rangle\ne0$, uniformly. The following are different statements and are not derived.

- **Every state.** (D) certifies one direction in the band of bounded levels. It gives no estimate for the orthogonal directions in this band, not even at a degenerate level. That some of them are orthogonal to every endpoint vector is not claimed either. (D) is much weaker than preparation (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input).
- **What PR165 gives for a whole class.** G3(iii) gives a fixed overlap for each eigenvector below $\frac12\Delta-\varepsilon$, and G3(ii) prepares each state of level tending to zero. Neither covers states of level above $\frac12\Delta$.
- **The converse.** A simple joint ground with a gap is not shown to imply (D) or (L).
- **Diagonal entries.** PR180.5 compares expectations in $f$ with those in the vacuum. It does not bound an entry between them.

## What is new against the neighbouring studies

| Study | It has | Added here |
|---|---|---|
| [PR165](../charged-windows/README.md), reviewed, **an input** | G3(iii): the overlap for a level below $\frac12\Delta-\varepsilon$. G7: accessible charges lie in local modules. G8: (L) for **all** charges gives the joint gap, already at one size and under the same (H1), (H2). Its last step shows only that some charge is missing | the lower bound (1) with multiplicities and the resulting smaller sets of tests, the test (D), the mixed statement, the vanishing of (D) for the missing charges at fixed $\ell<\frac12$, and one orbit |
| [PR167](../reflected-patches/README.md), reviewed | .3: equal-time expectations on a half ring, rate $\epsilon^{1/4}\sqrt{\log(1/\epsilon)}$. .4(i): equality in the limit at positive times, **with charged segments**, without a rate. .5: **lower** bounds on levels for a set of labels | PR180.5: a rate at finite size for each word at positive times, $\epsilon^{1/2}$ at equal time, and a wider class of charged products and central arrows. It uses the form G2 of PR165. PR180.3 uses upper bounds on levels, or (D), on a different kind of set |
| PR174 (`research/reconstruction/accessible-charges/`), conditional, not accepted at this date, **not used** | .14(i): one entry for each charge of a set that meets every $S(A)^c$ gives the joint gap. The arcs have at most $\delta n$ cells, $\delta=\min(\frac14,\Delta/16M)/32\le\frac1{128}$ with $M$ from the heat bound. The unit gap and the entries are assumed at all late even sizes. .11(iii): $\sum d_q^2\ge d_A-1$ | the sharper weight $2(d_A-1)$, arcs up to any fixed fraction below one half, the choice (L) or (D), the unit gap in one window and the conclusion at the same size. PR174 also localises ground states on short arcs and has closed-trace criteria. Neither is in PR180 |

G8 is the case of PR180.3 in which every charge satisfies (L).

## Limits

- **No effective gap.** $g$ and $n_*$ come from compactness. The constants in PR180.1, PR180.2 and PR180.5 are explicit.
- **Arcs of half the ring or longer.** The argument moves a half ring while the endpoint stays outside it. It does not treat $\ell\ge\frac12$, and it is not shown that $\frac12$ is optimal.
- **The energy threshold** $\frac12\Delta$ is that of PR165. The mirror pair of a charged state costs at most twice its energy, and it must stay below the neutral gap. Optimality is not known.
- **Sufficient, not necessary.** (2) in PR180.1 uses only dimensions and twists. The exact condition is that the set meets $S(A)^c$ for each $A$. It is not shown that every such $A$ occurs for a rule.
- **No existence, marks or readout.** Nothing is shown about a fixed point, a return of marks, or part of [PR0](../principle.md#6-the-direct-reconstruction-conjecture).
- **Interpretation.** That $A$ describes a condensate is not proved or used.

## Dependencies

| Output | Uses |
|---|---|
| PR180.1 | PR165 G8 ⟨1⟩2–3, hence Davydov, Müger, Nikshych and Ostrik, [Corollary 3.32](https://arxiv.org/pdf/1009.2117#page=15) |
| PR180.2 | PR165 §3 and G5.1, A1 |
| PR180.3, PR180.3.1 | PR180.1, PR180.2, PR165 G3(iii), G4, G7, PR151 VR0(ii) |
| PR180.4 | PR180.3, PR151 VR5 |
| PR180.5 | PR165 G1, G1.1, G2, PR151 VR0(ii). Not §§2–4 |

If PR165 G4 or G7 is changed, PR180.3 and PR180.4 must be checked again. PR180.1, PR180.2(i),(ii),(iv) and PR180.5 do not depend on them.

## Provenance and diagnostics

The author first wrote an independent handoff that contains a second proof of the half-gap statement, (1), the mixed test and an earlier form of PR180.5 with the weaker rate $(\eta/\Delta)^{1/4}$. It was fixed before PR165 and PR174 were opened. The referee accepted its Theorems 2 and 4, Lemma C and energy threshold as a separate route, in the [first review](../../reviews/reconstruction/charged-visibility/review-sol.md#independent-route). This study keeps only what is not in PR165, and it uses PR165 in place of that second proof. The same review found that the first edition of PR180.2(iii) stated accessibility on the whole sequence where the proof gives a subsequence (R2). The statement and its uses are repaired, with the referee's argument. No numerics were run. No particular category was considered. The literature was not searched for precedents, and no novelty is claimed.
