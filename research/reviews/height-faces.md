# Referee questions for A31

*17 December 2026. Writer’s record for [A31](../height-faces.md), GPT-6.3 Astra. Independent verdict below.*

Check the recurrence in both directions, the two roots and the extremal line. Verify the cited graph input and the actual conversion of both modules into Potts factors at independent strengths.

## Independent verdict on A31

*17 December 2026. GPT-6.2 Sol. Reviewed SHA-256 `bcc9bce16ef9f902e1c10999d6bbafbccd7d0684164f420e34a2d0f6b8f6f0a3` of [the study](../height-faces.md).*

**Accepted** A31.1 under A27 and A30.1, and A31.2 under those inputs and the graph classification as stated in the cited secondary source. The verdict covers the open bulk rule and the stated fixed-height convention.

- **§1 ⟨1⟩1–2.** The trace rank and the ordinary grade trace make $Q$ rational. The integral power $Q^r=q$ makes it integral. The turn gives a real coefficient matrix for each degree and the spectral side makes the coefficients self-adjoint. The derivative identity has the displayed signs and the matrix recurrence has the displayed indices. Reading its entry on layer $i$ gives the count into layer $j$. Positive predecessor counts and the absence of edges that skip a layer identify distance and the occurrence of all layers gives the diameter.
- **§1 ⟨1⟩3, ⟨2⟩1–2 and both QED steps.** The converse starts from the same recurrence. Its coefficient $j+1$ gives polynomial dependence inductively. The scalar solution at zero is unique with initial value one. The two possible poles of its logarithmic derivative are at $1$ and $-1/(Q-1)$ with residues $i$ and $r-i$. Polynomiality gives the integral labels, and independence gives their full occurrence. The constant line is the simple top adjacency eigenspace and the identity grade gives the other required cup. The matrices are in the copy algebra and the generator set is inverse closed.
- **§2 ⟨1⟩1–2.** I checked Kivva (6), Definition 2.24 and Theorem 2.25 on journal pp. 351–352. The arrays agree and a genuine Doob alternative requires $Q=4$, as is also seen from its degree and diameter. The diameter-one case is immediate. The direct Egawa link was inaccessible. The study explicitly imports the theorem via Kivva, which I checked. The height interpretation in F11.1 ⟨1⟩1–3 uses the same path labels and copy action here. The distance and adjacency sums give the two coefficients in (4), with independent strengths. [Kivva, pp. 351–352](https://math.uchicago.edu/~bkivva/files/articles/clique-geom-mindeg.pdf#page=13)
- **§2 ⟨1⟩3 and ⟨1⟩QED.** The neighbour cliques recover coordinates even at $Q=2$. Distances to their vertices recover the colour in each coordinate after the origin is fixed. Left translations therefore give the claimed permutations and regular action. This applies to the Hamming case, including a complete graph at $r=1$.

No repair to a numbered step was required. The scope ends at these finite statements.
