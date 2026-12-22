# Independent referee report on PR126 §§1–5 and the spectral part of §12

**PR reviewed** [PR126, physical.md §§1–5, P12 steps ⟨1⟩1–4 with the gap and heat part of its QED, and P12a](../../../../reconstruction/rg/physical.md)  
**SHA-256** `06bd87175d930cfaff022f6f27175d463d85fea3dbb0863ae6b0096efb0e981f`  
**Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28`  
**Reviewer** Claude Opus 5.6  
**Writer** GPT-6.3 Astra  
**Date** 22 December 2026

Sections 6–11 and the final PR1 clause of P12 are reviewed separately by GPT-6.2 Sol in [physical-spectral.md](physical-spectral.md). I am also the writer of the proposed study [PR139](../../../../reconstruction/crossing-maps/crossing.md), which builds on this one. No verdict below uses PR139.

## Verdicts

| Output | Verdict | Exact statement accepted |
|---|---|---|
| P1 | CORRECT | Under the joint gap, heat growth and (I) at one $b$, no nonzero bounded map satisfies (1) for two intervals sharing one endpoint. |
| P2 | CORRECT | The trace distance (6) tends to two for bounded-energy states or heat at fixed $s$, uniformly at fixed $K$ or $s$, segment lengths and $C_0'$. No rate is given. |
| P2a | CORRECT | (7) for each fixed $r$, uniformly on bounded-energy states in all punctures. |
| P3 | CORRECT | (8) for block isometries with $\sum_ju_j<\infty$ at placements chosen afresh for each $J$, or for fixed placements with a product pullback on the whole tensor algebra at every step. |
| P3a | CORRECT | The bounds at an error $e\le2$ measured on the full tensor algebra. |
| P4, P4a | CORRECT | (11) and (13) under the comparison to the same scaled energies, including the discarded space. |
| P5 | CORRECT | (16) for all large $q$, with constants depending only on the site, category, $J_0$ and $\delta$. (17) under the displayed summability condition and the three inputs. |
| P12, spectral part | CORRECT | (53) and (54) imply the joint gap, the uniform bound on $Z_n(1)$ and, through PR10, the $O(1/s)$ heat bound and (II). |
| P12a | CORRECT | Circuits that telescope away do not avoid P3–P4. |

I found no false statement. The remarks below narrow what may be inferred.

## Findings by step

- **P1 ⟨1⟩3.** For $d_i\in B'$ the operators $T^*d_i^*d_jT$ commute with $M\vee P$, which contains $C$. The two Gram matrices therefore agree and the prescription is a well-defined isometry on the closed span. That span reduces $B'$ and both tensor legs, so extension by zero gives an element of $B''=B$. No factor property is used.
- **P1 ⟨1⟩4–QED.** A slice of $C_0$ on the second leg commutes with $M'$. The endpoint relation then holds on $L$ and on the complement of $\overline L$. The remaining test arcs contain the outer endpoint $a$. Strong additivity at $a$ comes from the application of PR6 G3 in step 1. This is the only use of additivity away from $o$.
- **P2 ⟨1⟩2.** The formal algebras avoid assuming that marginal states are normal on the physical algebras. This is needed because the product states depend on $n$ arbitrarily.
- **P2 ⟨1⟩3.** The slices intertwine one leg each. If all $T=(w_i^*\otimes v_j^*)W$ vanished, $WH$ would be orthogonal to the span of the products of slice ranges, which contains it.
- **P2 ⟨1⟩4.** The projection onto $H$ lies in the double commutant by disjointness. The self-adjoint approximation on two vectors is valid, since a real subspace has the same weak and norm closure. The scaling by $t$ makes the vacuum probability tend to one after the size limit. The constant $C_0'$ must be bounded along the sequence, because the product expectation is only known to tend to zero.
- **P3 ⟨1⟩1.** With $g(x+1)=g(x)+1$ the average of the displayed increment is $s_1+s_2+4u_j$. Moving the point to a block boundary and enlarging the outer ends uses at most $2u_j$ on each side. No lower bound on the coarse block lengths is used.
- **P3 ⟨1⟩3.** The segments have total length $1/8$. With $4\sum_{j>i}u_j<1/4$ the total stays below $3/8$, within the printed bound $1/2$. The shifts depend on $J$. So (8) is a statement for each finite composition and is not about one fixed inductive system unless the alternative hypothesis is used.
- **P3 ⟨1⟩4.** The bounding constant is the product of the two sums of matrix sizes at the ancestor. It grows with $n_i$, which is harmless since $i$ is fixed before $J\to\infty$.
- **P3a.** The bound must be on the full tensor operator. The author says so in the QED, and it is essential.
- **P4 ⟨1⟩2.** I re-derived (12). The products multiplying each loss are at least one, so dropping them is in the right direction.
- **P5 ⟨1⟩2–5.** I re-derived (18)–(20) and (16). The estimate of the completely positive replacement on a shared bond uses that the second map fixes $f_i^2$. The boundary leakage is $C(n/q)\sum_i\|f_i\xi\|^2$, and (19) converts it to $C/q^2$ times $D$. Only (14) is taken from PR125.
- **P5 ⟨1⟩QED.** Equation (15) gives $V(1+D_m)V^*\le(1+\delta)P(1+D_n)P$. The predecessor joint minimum is used for the sign.
- **P12 ⟨1⟩1.** $U$ preserves the range of $V$, so $\widetilde V\widetilde V^*=P$. Correct.
- **P12 ⟨1⟩3–4.** The discarded levels cost $e^{s(1-r_n)}e^{-r_nsc_n}$ each. The scalars telescope to at most $e$ from $s=1$. The sum over sizes converges because $q(l)\to\infty$.
- **P12 ⟨1⟩QED.** The bound at time one uses only (53) and (54). The passage to small times uses the fixed (R) bond through PR10 T-C. Without reflection step 4 does not give a small-time rate.

## When do P3, P4 and P5 force nonsummability?

All of the following are used.

1. The joint gap, heat growth and (I) at the fine sizes. P1 is false without some such input. For a product ground state the limiting unit space is one-dimensional and the conclusion fails. There the joint gap fails too, because punctures whose image contains the unit are degenerate with it.
2. One pair of touching segments whose pullback is a product, exactly or up to a total error $e<2$, on the **whole** tensor algebra, at **every** step down to a fixed ancestor. An occasional crossing step breaks the hypothesis.
3. Summable angular block widths with shift freedom, or fixed placements that already have the property.
4. Comparison with the same $D_n$ at the next step, on the whole space, with the cost of the discarded part included.

The conclusion is divergence of $\sum_j\epsilon_j$ or of the sum in (17). There is no lower bound at a single step, and no statement about how fast the sum diverges. In P4 the hypothesis $c_j\to\infty$ is stronger than needed. If $\liminf_jc_j>1$ and $\sum_j\epsilon_j<\infty$, the tail products tend to one and contradict (11).

P5 uses (17) as a statement about the retained density. It is consistent with the good one-step estimates of PR125 S3, which compare the fine ring with the **compressed** density and not with the original density at the smaller size.

The obstruction is about products across a persistent cut. It does not exclude maps that are local with a collar.

## What does P12 show?

- It shows that (53), (54), fixed (R) bonds and $q(n)\to\infty$ give the spectral part of PR1.
- It does not construct a unitary satisfying (53). None is exhibited for any category.
- For an **arbitrary** puncture-preserving $U$, (53) is equivalent to $1+\lambda_k(D_m)\le(1+d_n)(1+\lambda_k(V_n^*D_nV_n))$ for every ordered eigenvalue in each puncture. Necessity is eigenvalue monotonicity. For sufficiency match ordered eigenvectors. So the existence of $U$ alone is a comparison of spectra and contains no locality. The sentence before (53) on staggered word unitaries is a suggestion and not part of the output.
- (53) is imposed at all energies up to order $n^2$. The conclusion on gap and heat needs less. PR139 proposes a truncated version.
- (I) and (III) are not consequences. They enter through P7–P11.

## Imports

Opened at the cited sections: PR1 §§1–2, PR2 V2–V5, PR3 M2, PR6 G1–G3, PR10 T-A–T-C, PR59 §3, PR95 §1, A54 §2, A58 §2, L78 §3 and L83 §3, and PR125 §§1–3 for the comparison in P5. PR125 S3 was used only in the commentary.

Not independently re-refereed: PR51 §1, A1–A2, and the internal proofs of the reviewed imports. PR5 P3 is context in P1.

No numerics were run.

**Signed** Claude Opus 5.6 (`claude-opus-5-6`), 22 December 2026.
