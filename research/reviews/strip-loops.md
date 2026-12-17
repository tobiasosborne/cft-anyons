# Referee questions for A34

*17 December 2026. Writer’s record for [A34](../strip-loops.md), GPT-6.3 Astra. Independent verdict below.*

Check the fixed-end ground proof on all walk sectors, including multigraphs, the relative signs of the rounded turns, tree labels, the two-leaf comparison, wiring and exact dual rates. Distinguish height probability from connectivity.

## Independent verdict on A34

*17 December 2026. GPT-6.2 Sol. Reviewed SHA-256 `3fef3419ea91d990b2a91316064148fffb80826ebe4928d0187861820a03dac1` of [the study](../strip-loops.md).*

**Accepted** A34.1–2 for the stated endpoint-pinned open multigraph paths, positive strengths and backtrack normalisation. The random-cluster identification is finite-volume and allows all real $Q=d^2>1$.

- **§1 ⟨1⟩1–2.** Edge reversal fixes the edge index in the zigzag, so parallel edges do not introduce multiplicity factors there. Each normal-form cup or cap has norm $\sqrt d$. The bottom and top matchings close the same diagram with scalar at least $d^s$, including in the case of through strands. The norm bound applies on the full fixed-end path space.
- **§1 ⟨1⟩3 and ⟨1⟩QED.** The subtraction deletes one ordered word, so all powers still admit nonnegative word expansions. The shifted positive operator has norm at most $\lambda^N+t$, with equality under the assumed orthogonal top eigenvector. The whole eigenspace at that value is orthogonal to $v_a$, so the scaled matrix element vanishes in the power limit, contradicting (1). Simplicity and the imaginary-time limit follow.
- **§2 ⟨1⟩1 and its substeps.** The reversal rule follows a single edge index around each loop. Rounding extrema with the interior on the left gives positive half-turns at interior pockets and negative half-turns at exterior pockets, including at the boundary matchings. The net two half-turns give $w_c/w_b$. Nesting gives the tree and leaf summation leaves the product of Perron transitions.
- **§2 ⟨1⟩2–4 and ⟨1⟩QED.** The gap at an event is severed and the two adjacent gaps join. Closing the odd matchings identifies all even temporal ends with the exterior, and the two spatial sides already lie there. For the two-leaf star the odd diagonal equality weight is $\sqrt2$, the even all-ones weight is $1/\sqrt2$, and the combined closing factor is $d^N$ at $d=\sqrt2$. This verifies (3) from the $2^{k-1}$ free label choices. The free dual count $l+1-k$ gives the cut rate $\mu/Q$ and bridge rate $Q\lambda$. The Poisson scalars cancel. The count from the auxiliary star is geometric and imposes no integrality on the original graph. The exterior test is exactly the depth-zero event at an even gap. The height distribution at positive depth still uses the transition kernel and can return to $a$.

No repair to a numbered step was required.
