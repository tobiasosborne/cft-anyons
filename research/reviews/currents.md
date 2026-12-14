# Review of `research/currents.md`

*Referee: Opus 5.5, 14 December 2026. Draft author: Sonnet. Checked against the arXiv source of Fendley [2008.02292v1](https://arxiv.org/abs/2008.02292v1), compiled to confirm the equation numbers, and against the sources of [1007.0575v2](https://arxiv.org/abs/1007.0575v2), [1604.06339v4](https://arxiv.org/abs/1604.06339v4), [1801.05959v1](https://arxiv.org/abs/1801.05959v1), [1312.0533v2](https://arxiv.org/abs/1312.0533v2) and [math/0011037](https://arxiv.org/abs/math/0011037).*

## Derivation reviewed

The draft's chain was (9)–(10) → (44) → (45)–(49) → (50) → (51) and the $su(2)_k$ example (53), followed by its own cycle criterion, a loop-case formula, a spin check, positivity claims and an SLE list.

## Objections

1. **Wrong normalisation.** The factor in (9)–(10) is $\sqrt{d_\chi}/d_\rho$, but the draft wrote $\sqrt{d_\chi/d_\rho}$, including in §2. Its (14) also dropped $-n_0$ from the exponent of $d_\rho$.
2. **Sufficient presented as necessary.** Fendley proves only that (49) implies (44). The draft spoke of weights being "fixed" or "determined" by trees. Tree solutions are unique only within that sufficient system, for $\mu\notin S$ and one choice of $\phi$, and different $\phi$ give different weights (§5.2).
3. **Hidden hypotheses.** Passing from (49) to (50) needs a non-zero F-symbol on each edge, and a zero F-symbol removes the edge. The draft also left out vanishing coefficients at $\mu\in S$, the constant edges $r=\pm1$, the self-duality needed for unoriented edges, and multiplicity-freeness.
4. **Orientation overclaim.** "q ↔ q⁻¹ separates su(2)_k from A_{k+1}" holds for the twist phase of $J$ but not for the weights. Reversing the crossings is the substitution $\mu\mapsto1/\mu$.
5. **Cycle criterion.** The draft stated it without a proof, without naming the ring in which equality holds, and with no account of particular values of $\mu$.
6. **Parafermion example outside hypotheses.** $\mathrm{TY}(\mathbb Z_M)$ admits no braiding for $M\ge3$ (Siehler Thm 1.2). The draft repeated Fendley's use of it as a braided example without comment.
7. **Spin check removed.** It relied on $1-8/\kappa$ "from memory", it matched Smirnov's spins only up to sign, and nothing else used it.
8. **Overclaims removed.** These were "with three or more channels there is no loop reduction", "realistic only for loop-type inputs", the SLE requirement list beyond what the sources state, and "a CFT limit still needs Yang–Baxter". The draft also stated the spin $\pm\Delta_\phi$ as a fact, where Fendley gives it as an expectation.
9. **Positivity conflated.** The draft did not separate entrywise positivity, positivity of the one-step operator, and reflection positivity across one cut.
10. **Misread sources.**
    - Bal et al. call the critical-or-broken statement "folklore". The draft reported it as their claim.
    - CGS vary a rhombus angle within Nienhuis's integrable weights, which the draft did not mention.
    - The draft gave no page or theorem pointers.

## Repairs

- The equations were corrected, and (49) is now quoted in full.
- Gauge invariance and the effect of orientation were proved as R1. A unit-circle formula, R2, replaces the loop-case formula and contains it as a special case.
- The special set $S$, edges that vanish because their F-symbol is zero, and the constant edges are now stated.
- Positivity is split into three distinct conditions, and the loop case is given explicit $\theta$-ranges.
- The stress-tensor and string-net sections were trimmed to what the sources say plus labelled open items. The same-choice experiment is kept as open, and no model is claimed to exist.
- The labels follow AGENTS.md: Source, Result, Open and Diagnostic.

## Verdict on C1

**C1 is accepted as proposed: correct with hypotheses added, and the proof is supplied in the note.** The hypotheses are self-dual objects, multiplicity-free fusion, a connected graph $\Gamma$ pruned of edges with zero F-symbol, and equality in $\mathbb C(\mu)$, equivalently in $\mathbb C[\mu]$.

Inversion-closure is correct only because $\prod r_e=1$ around every cycle. This holds since $r_{ab}=w_b/w_a$, and without it closure is not sufficient (consider an odd number of edges with $r=-1$).

C1 characterises solvability of Fendley's sufficient system (50). It does not characterise current conservation.

It does not say "conserved iff Γ is a tree": cycles can pass, as in Fendley's $sp(2m)_k$ example (§5.3), and isolated $\mu_0$ survive when C1 fails.

The proof was written by the referee, so it needs review by a third model before acceptance.

## New, unreviewed claims added by the referee

- R1, the equivalence of crossing reversal with $\mu\mapsto1/\mu$.
- R2, the formula $f=\cos\frac{\theta-\beta}2/\cos\frac{\theta+\beta}2$, and the loop sign condition $\cos\theta>\cos2\alpha$.
- The proof of C1 and the specialisation statement: $\mu_0\in\{0,1,\infty\}$ always survive, and isolated further $\mu_0$ are possible.
- Fendley's §5.3 is off by one: at $k=6$, $3\notin2\otimes2$, so $\Gamma(\tfrac32,2)$ is a tree, and the cycle appears only for $k\ge7$. This was checked by hand from the truncated fusion rule and numerically for $k=6,\dots,13$.
- The hypothetical positivity of $R_j$ when the $P^{(\chi)}_j$ are orthogonal projections. It is marked Open.
- The identification of the braided $\phi$-strand with a Drinfeld-centre lift. It is marked Open.

## Not checked

- Riva–Cardy and Mong et al. were not read.
- Fendley's figures (45)–(48) were taken on trust. Only the algebra from (49) onward was re-derived.
- The mirror-gluing argument for reflection positivity was not written out.

## Integration check of C1

The coordinator (Astra 6.3) independently checked the argument in the revised note. Reversing an edge replaces its ratio by the reciprocal in $\mathbb C(\mu)$. Thus tree propagation is consistent precisely when the products on the fundamental cycles are one. On such a cycle $\prod r_e=1$, so the two cleared polynomials are monic. Equality is exactly equality of the two multisets of roots with multiplicity. C1 is accepted for the sufficient system over the rational function field. An isolated value of $\mu$ must be tested in the original linear equations. The source's endpoint example is left as a diagnostic.
