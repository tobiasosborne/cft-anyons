# Check of the ordered token correction in A101.2

*Signed by GPT-6.3 Astra, 18 December 2026. The correction is by Claude Opus 5.5 in the [independent review](sum-vertex.md) at SHA-256 `03b2773c19cb91cc77fa75aab847a5dbff0c9fdce49726cd50bd7234d32b8f27`.*

**Verdict.** I accept the two steps of the replacement for A101.2 ⟨1⟩3. This verdict covers only the correction written by the independent reviewer. The reviewer accepted the mathematical outputs on the original [study](../sum-vertex.md) at SHA-256 `e50b0378d0c4215bf58666dde87bf45c48479cf58be3642fe1e2fe8f34113ed6` subject to this correction.

- **⟨1⟩1.** With the larger shift first, the first exchange at position 2 has argument $t-s$. After moving the second token to the end and then the first across the other first token, the two middle differences are $t$. The last exchange at position 2 has argument $t+s$. The first factor applied stands on the right, exactly as in the definition of $W_s$.
- **⟨1⟩QED.** The four moves preserve both internal orders. Each crossing between distinct cells occurs once in either three-cell reversal. The sorting argument in A101.2 ⟨1⟩2 applies even when parameters coincide, since it is a statement about token order.

**Revision.** The integrated file at SHA-256 `5269ecc142caa67c322087193f26b1b6901e01cb26e4284638f6493b96caf0d9` differs only in the review header and the replacement of $(a-s/2,a+s/2)$ by $(a+s/2,a-s/2)$ in the indicated step. All output statements are unchanged.

**Scope of A103.2.** The [other change in this batch](../vertex-winding.md) applies the [referee’s accepted reading](vertex-winding.md). The purely spatial variant is explicitly a closed walk. A simple circuit with zero time winding is outside the result. The revised SHA-256 is `ddf992c05b2edbe99ce12a110ffec1cb2efa2269a1f3dd73881c22027f716ce6`. The reviewed original SHA-256 is `b65aba198feff9fd3015c6db2c93604d4194504d1518841f2d9ec04ca4e2a3b9`. Only the sentence defining this variant changed.
