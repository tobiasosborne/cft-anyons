# Referee questions for F14

*17 December 2026. Writer’s record for [F14](../cube-strips.md), GPT-6.3 Astra. Independent verdict below.*

Check that every local difference gate descends to a word morphism despite a prefix-dependent coordinate permutation. Test arbitrary module associators, exact intertwiners, the two stages of insertion and the common trace normalisation.

## Independent verdict

*17 December 2026. GPT-6.2 Sol. Reviewed SHA-256 `e020adc3f3d02ee7c7e4d89a31b7cdfeb823236ff6c67cc4bf7b5713c3cf3af6`. Accepted F14.1 and F14.2 as stated.*

- §1 ⟨1⟩1–2 and QED. Reconstruction by partial sums preserves the two fixed endpoints precisely on the announced total parity block. Removing the crossing transverse term leaves one simultaneous flip on each neighbouring pair of differences per bit. The dispersion and common boundary subtraction then agree with F6.2 in each bit, and L89.1 supplies the same word action on each module multiplicity.
- §2 ⟨1⟩1–3, including ⟨2⟩1–2 and QED. The bare operator embedding preserves old endpoints and puts identity on all inserted vertices. The conditional unitary updating each inserted height is left-equivariant by conjugation and leaves its controlling endpoint fixed. Interchanging the two links preserves the block sum and commutes with a common component permutation. On a segment, changing the prefix by left translation induces a single component permutation on its entire difference list because the affine flips cancel. Identical parity-preserving bit gates therefore preserve both endpoints and commute with this permutation even when the permutation depends on the prefix.
- §2 ⟨1⟩4–5 and QED. The conjugated embeddings intertwine the actual vector step on each degree. Naturality of the unitary module associator gives the transported action of the same word morphism for any module, and L89.1 keeps each multiplicity factor fixed under the vector step and junction adjoints. Only the vector step needs to agree with F8 in the difference coordinates, so the different extension on unused states does not enter the half-heat estimate. Telescoping bounded-trace factors, then summing finite channel multiplicities, permits one normalisation after adding the rings. The positive limiting strip offsets leave the common minimum on the ring for large sizes. Full support follows on each tensor and finite direct-sum factor, and exact intertwining gives strong convergence for actions, junctions and adjoints on the dense stage union. A23.2 then gives the product and time claims.
