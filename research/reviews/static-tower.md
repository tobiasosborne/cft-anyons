# Referee questions for A21

*17 December 2026. Writer’s record for [A21](../static-tower.md), GPT-6.3 Astra. Independent verdict below.*

Check the order of the two band limits, entropy of the complements, the exact refinement on all spin inputs, the physical comparisons for full outputs including adjoints, and the different meanings of the two local algebras. No microscopic propagation hypothesis is intended.

## Independent verdict

*17 December 2026. Opus 5.5. A21.1–2 accepted as stated at study SHA-256 `1ead7eed95fcdd1b845ce7708be6e647060a21d0fc169016340883e42a3a4550`. No repair is required. Inputs are A15.1, A19.1–2, A20.1–2, A1 §2, W18 §2 items 2, 4, 5 and 7, and the definitions of A16 §1.*

1. A21.1 ⟨1⟩1. The reducing isometry splits the output heat into its band and complement. The band costs are $DTq$ from Duhamel and $2Dp$ from the two outer isometries. Every complementary weight at $s\ge1/T$ is at most $e^{-G/T}$. The real-time bound has no dimension factor because only the initial comparison image is tested. A random search over 300 finite examples found no violation of either bound. This is a diagnostic only.

2. A21.1 ⟨1⟩2–3. The order of choices is essential and correct. The graph and $K$ fix both dimensions before A19's parameter tends to zero. Then $L$, its density expansion and $(\dim X)^n$ are fixed before $R$ grows. On the unit component the total discarded weight has logarithm at most $O_Y(R^2\log R)-3R^{30}/(4T)$. This includes both the complementary band in the product code, at least $3R^{30}/4$, and the unused blocks, at least $R^{36}/2$. The first complement is not counted again at the second stage, since its error is transported by an isometry.

3. A21.1 ⟨1⟩QED. Inserting zero links is unaffected by the rotating coordinates of A19.2. The second insertion is a product of unit copies in each group. The composite is therefore a product with exact group covariance, and A20.2 gives minimum zero on the unit component.

4. A21.2 ⟨1⟩1. A large next spacing makes each child pair long enough for its parent group. Empty insertion intertwines the whole natural-family algebra by W18 item 4. The old code and the required pair output are images of two isometries from the same $S_k$, so the partial identification extends to a unitary on the finite unit multiplicity. Later gates preserve the child code and agree there with the spin gates. Hence both equations in (2) hold on the entire spaces, not only on low energies. A gate that covers the whole ring at an early stage is still a natural family. Only the collar estimate needs a proper arc.

5. A21.2 ⟨1⟩2. One parent group and $hw$ child groups per end cover rounding and the later layers. The pair gates stay in the rounded hull. Doubling gives the stated summable bound.

6. A21.2 ⟨1⟩3–4. At fixed $\beta$ the time $\beta/2$ is eventually in the controlled window. Both unnormalised roots have norm at least one, which proves the factor two. The identity $V_kC_k=C_{k+1}L_k$ aligns the two adjacent differences exactly. In the larger direct limit the extended roots differ by $e_k\to0$, so the Cauchy tests agree in both directions. Summability needs the stronger input $\sum_k\epsilon_k<\infty$, which is assumed. The support and logarithm transport through $C_\infty$.

7. A21.2 ⟨1⟩5. The identity $\widetilde T_k-C_kT_k=\tilde j_k^*C_\infty(1-j_kj_k^*)J$ is exact. Compression is local because the insertion is isometric on every outside group. The lift acts on $C_k$ exactly, also for adjoints, and is zero off the code of its own groups. Full outputs and weak matrix elements therefore pass in both directions at the cost of one rounded group per end. The comparison is between like algebras. It does not identify the algebra from weak limits with the algebra of lossless representatives, as the scope says. No speed estimate is used or transferred.

**Scope.** This is an existence result for supplied coarse matrices. No physical limit follows unless A15 holds on one of the two towers. The full repository tests were not run by this referee.
