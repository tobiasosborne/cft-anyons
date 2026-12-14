# Review of `research/annulus-vacuum.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of A7 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the [register](../README.md), [vacuum-circle.md](../vacuum-circle.md), [graph-circle.md](../graph-circle.md), [alternating.md](../alternating.md), [generator.md](../generator.md), [wavelets.md](../wavelets.md), [fock.md](../fock.md) and the review of G3. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| A7 | **Accepted with corrections**, on the G3 vacuum space with $N\ge2$ or the G5 periodic path space with $N\ge3$, for $d>1$ and the negative uniform chain. It concerns isometries that keep the occupied count, exactly or up to a stated excess in expectation. It makes no claim about pulled-back states, other GNS representations or number-changing maps. |

## What was checked

- **Signs.** The Hamiltonian is $-L_N$, so the ground state maximises $\langle L_N\rangle$ and the dimer state bounds $\rho_N$ from below. This gives the upper bound on $\langle\nu_N\rangle$, as stated.
- **Equal bonds.** Shift invariance of all bond expectations, the seam included, is needed to pass from the mean of all $p_i$ to the mean of the odd ones. For G5 it is G4 item 4. For G3 it follows from the Perron formula of G3 item 3, because the one-step rotation of matchings commutes with the transfer matrix and fixes its unique Perron vectors.
- **Two projections.** $\|p+q\|\le1+\|pq\|$ via $T=(p\ q)$, and $\|pq\|=d^{-1}$ from $pqp=d^{-2}p$. Equality holds for two projections, so nothing is lost here. The bound is attained by the ground state at $N=2$.
- **Seam relation.** $U_{2N}U_1U_{2N}=U_{2N}$ needs three distinct consecutive strands, so $2N\ge4$. For $N=1$ one has $U_1v_0=U_2v_0=dv_0$ and the relation fails. G5 states it at every index. For G3 it follows from (P) by rotating one cell.
- **Dimer state.** $P_0\cup P'$ has $N-1$ loops for $N\ge2$, so $\langle p_{2j}\rangle_{v_0}=d^{-2}$. The factor $\sum_bd_b^2$ in G5 cancels in the ratio.
- **Arithmetic.** $\tfrac12(1-d^{-1})-\tfrac14(1-d^{-2})=\tfrac14(1-d^{-1})^2$, and the two bounds of item 1 are ordered since $d^{-2}\le d^{-1}$.
- **Overlap.** For pure states and $0\le A\le1$ the expectation gap is at most $\sqrt{1-|\langle\varphi,\psi\rangle|^2}$, by the trace-zero rank-two spectrum. $\nu_M$ is a positive contraction since the odd vacancies commute.
- **Collars.** Only $D_M=D_M^*$ with $D_M\Omega_M=0$ and $D_N\Omega_N=0$ are used. Positivity of $D$ is not needed for the unnormalised bound. Normalisation genuinely evades it.

## Corrections to the brief

1. *Excess direction.* Only an upward excess of occupation helps. The approximate version is one-sided, with $e$ an upper bound on extra occupation in expectation.
2. *Any later size.* The proof works for every $M\ge2N$, not only $M=2N$. This gives item 3 for every pair of levels, so no subsequence of embedded vacua converges, not only the consecutive one.
3. *Expectation versus operator.* Count preservation only in expectation on $\Omega_N$ does not compose, because $V\Omega_N$ is not a vacuum. Item 3 therefore assumes $V_k^*nV_k=n$.
4. *Local form.* Translation covariance is not needed for some fine cell to carry the discrepancy. Covariance only pins that cell to one of two fixed cells.
5. *Neutral labels.* In the fallback of G5 §4 the site $Y$ may contain further copies of $1$. Then *occupied* means orthogonal to the chosen cup, which the study states.
6. *Applicability.* The Haar, four-tap and bank steps keep the count, but they are built on the line and on trees. The study does not assert periodic versions exist.

## Attempts to break it

- *Number-changing maps.* A neutral occupied pair in the trivial-charge detail raises the count. A7 then only forces an extra occupation of order $gM$, and such maps are not excluded.
- *State level.* The witness $\nu_M$ is a fine-scale density. It is not of the form $\alpha(A)$ for a fixed coarse $A$, so convergence of pulled-back states on fixed coarse observables is untouched.
- *Weak limits.* Item 3 excludes norm convergence only. Weak convergence of the embedded vacua, for instance to a vector of smaller norm, is not excluded.
- *$d=1$.* Then $g=0$ and nothing follows, as expected.

## Diagnostics, not proofs

A script built the $A_{29}$ height ring at $d=2\cos(\pi/30)$ for $N=2,\dots,6$. All $2N$ bond expectations agreed to $10^{-15}$. The values $\langle\nu_N\rangle=0.2486,\,0.2813,\,0.2920,\,0.2969,\,0.2994$ lie within item 1, with the lower bound attained at $N=2$. The actual gaps at $N=2,3$ are $0.168$ and $0.159$, against $g\approx0.062$. The script lives in private scratch and is not a repository test. No vacuum space of $E_8$ itself was built.

## Not checked

- The seam relation for G3 rests on input (P), as in the G3 review.
- Novelty.
- Existence of any periodic count-preserving refinement of the ring.

## Integration check

The orchestrator should add a row A7 with dependencies G3, G4 and G5, status reviewed and the scope in the verdict. The local-form paragraph and the applicability to W1, W3, W7, K6 and K11 are remarks, not separate claims.
