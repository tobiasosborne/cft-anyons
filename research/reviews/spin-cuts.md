# Referee questions for A37

*17 December 2026. Writer’s record for [A37](../spin-cuts.md), GPT-6.3 Astra. Independent verdict below.*

Check the star with nonsimple leaf unit, cup normalisations and depth projections, especially tracing a word of length two, single-edge and vertex terms, uniqueness on twisted rings and signs of the two remaining tests.

## Independent verdict

*17 December 2026. GPT-6.2 Sol. Reviewed [A37](../spin-cuts.md) at SHA-256 `548645a2e927d16c5516f2d93be54aae6344020de4b361f82291a53b56fa3606`.*

**Accepted** for the specified endpoint path calculus and the two all-block cut tests. A37.3 is conditional on the inputs of A36 and, for the downstream prescription, F25. No proof repair required.

- **A37.1 ⟨1⟩1–2 and QED.** The two coefficients cancel in each zigzag and the cup norms are $d$ at each vertex, including each separate leaf. A24.1's contractions and nested isometries use these componentwise identities. In the first turn the two centre-based cup coefficients give $1/d$. In the reverse turn the leaf endpoints force the matrix element $K_{yx}$ and the two leaf-based coefficients give $d$.
- **A37.1 ⟨1⟩3.** Opposite contractions have independent summation indices after fixing the endpoints of the retained word. At length two this includes retaining the middle vertex. The centre-based path matrix reduces to its diagonal at either end, while a leaf-based endpoint function is averaged in the corresponding separate variable. Both padding maps have a normalised trace left inverse.
- **A37.2 ⟨1⟩1–2.** The width puts every original contributor to a crossing interval inside the tested strip. A vertex term can be padded within its original interval and drops out of positive-depth pairs. The centred crossing term survives precisely its depth pair. For $l\ge3$, $2(l-1)>l$ gives the zero diagonal block and positivity forces the row to vanish. Tracing and padding preserve equivariance and adjoints. Whole-cell padding identities transport by A1 recutting on each source, with the F23 orientation.
- **A37.2 ⟨1⟩3–4 and QED.** Uniqueness uses the full height tensor product on the identity seam. The chosen lengths distinguish the edge supports and the zero endpoint sums give their partial-trace orthogonality. At the two cuts the surviving blocks test the scalars $-dK_{yx}$ and the matrix $-h/d$, respectively. Diagonal site terms only use single edges. The conclusion concerns periodic energies and their collected representatives.
- **A37.3 ⟨1⟩1–2 and QED.** A36's constant line gives constant row and column sums. The first-order positive entrywise heat test on its orthogonal complement gives the centred matrix sign, and the adjacency sign is immediate. The reverse application of A36 uses the canonical collected terms and retains its separate boundary tests.
