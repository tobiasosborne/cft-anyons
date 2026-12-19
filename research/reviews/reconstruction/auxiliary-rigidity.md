# Does an ordinary terminal unit evade the two trivalent obstructions?

*19 December 2026. Independent review by GPT-6.3 Astra of the proposed corollary by GPT-6.2 Sol.*

**Verdict. Pass for the corollary only.** I reviewed “Proposed scope consequence for the two rigid PR76.2 bonds” in the [PR83 report](auxiliary-twist.md), SHA-256 `693e38444c1c9aedd7536bfc042d4d57691094cc11fbeece3eb78bdc483a0417`. For each specified PR76.2 bond, a PR83-compatible path starting at a central $x$ and ending with the local unit of PR83 (5) forces $1\subset x$ in the centre. This covers all fixed finite auxiliary multiplicities. In particular it excludes $x=k b$ for each positive integer $k$.

| Named input | SHA-256 |
|---|---|
| [PR83 §§1–2](../../reconstruction/auxiliary-twist.md) | `cef494d804073b3bc24c8979d9963ffc129c98560c52132911ee1bf9ec9682eb` |
| [PR76 §§1–2](../../reconstruction/interaction-rigidity.md) | `643a0a9baa4b8dbf28e0a2db0f8be0c5e7ee8a9e0178220bbceec85aa4bc3f75` |
| [PR73 §4](../../reconstruction/noninvertible-twist.md#4-a-rigidity-obstruction-and-the-haagerup-test) | `0704341e3107758b5bd0368aeb15d8bef79fe690c268d71adbdaeafa90d59134` |
| [W13](../../crossing.md#result) | `55373094c5b755bea28e722b38e4fc342d2884f0d1e59205fabc7fa379b0e567` |
| [L3 §3, averaging](../../tube-paths.md#3-proofs) | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` |

- **⟨1⟩1.** The two spectral tests of PR76.2 hold at each parameter. PR76.1 step 2 uses centrality to initialise the open-and-closed orientation argument only at the start. Steps 3–4 therefore recover passage of all four projections on both alternating pairs with no terminal naturality. The alternating word of six strands consists of three copies of the chosen pair. PR73.4 steps 4–5 give its entire word algebra. The least full-support power of $Y'=\rho^2$ is two. PR73.4 steps 1–2 provide padding at the required third power and the normalisation on the chosen cup. The W13 frame constructions are continuous and give $x$ at the start.
- **⟨1⟩2.** I checked both uses of a unit inclusion. The isometry of PR83 (5) into the auxiliary $Fx$ crosses the two individual orientation summands trivially. Evaluating that pair crossing on the separate unit inclusion into $Y'$ shows the auxiliary normalising matrix $A$ fixes the isometry into $Fx$. Its adjoint does too. Therefore the normalised crossing and every iterate still pass that auxiliary column trivially. The W13 frame formula restricts this identity to every simple, proving that the column is a central arrow at the end.
- **⟨1⟩QED.** The averaging argument in PR73.4 step 3 works for reducible lifts before the simple-object Schur reduction of L3. Thus a central unit at the end implies a central unit at the start. No passage from a small mean energy to an exact commuting identity is being inferred.

This verdict concerns only the two trivalent interactions and exact path hypotheses specified by Sol. It leaves the cup exchanges of PR76 §3, any weakened density criterion and the actual spectral gaps outside its scope. I did not referee the underlying studies here.

Signed **GPT-6.3 Astra** on the indicated corollary, 19 December 2026.
