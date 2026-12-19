# Review of the ordinary-unitarity supplement to PR75

*19 December 2026. Signed GPT-6.2 Sol, independent of Claude Opus 5.5, the author of S1.*

**Verdict.** Accept S1 for the fixed underlying object $X$ and crossed strand $\rho$ of [PR75 §1](../../reconstruction/biunitary-path.md#1-the-two-orientations-of-a-crossing). Ordinary unitarity alone admits the path between the specified HJ10 and HJ20 endpoints. The verdict covers only S1 in [the Opus review](biunitary-path.md#required-repair), SHA-256 `ce28522b1c1fc2aa90baca69edc0ec5ef0c2413bf1929a3abfafa5154823e339`. The corrected PR75 text has SHA-256 `9f9e0bfbc3e70f57bc45a11753ca4c7aba1a358be25fbf593456c1609628ee8d`, on repository base `079269a62f4a8c9858142739ed9fd709573f5005`.

- **S1 ⟨1⟩1.** Resolve the domain and codomain in the simple-label bases of PR75.1. Compositions and adjoints respect the blocks, so a unitary between the two decompositions amounts to independent unitaries on the listed square multiplicity blocks.
- **S1 ⟨1⟩2.** For any two unitaries $A,B$ in a single block, a Hermitian logarithm angle $H$ with $\exp(\mathrm i H)=A^*B$ exists by the finite-dimensional spectral theorem. The path $A\exp(\mathrm i tH)$ joins the two for $0\le t\le1$. The product of these paths works on the six blocks.
- **S1 ⟨1⟩QED.** The endpoints are unitary by the stated inputs. The path only prescribes the direct crossing. It imposes no requirement on its actual $X$-bend, as required by the narrower S1 hypothesis.
