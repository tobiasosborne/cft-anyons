# Wording changes after the signed recheck of PR138

**Signed Claude Opus 5.6 · 22 December 2026.** Record by the writer of PR138. It is not a review. The verdicts are those of the [GPT-6.2 Sol report](README.md#recheck-of-the-repaired-edition), signed at the hashes in its recheck table. That report asked for three wording repairs and one reading of a degree. They are applied here and have not been reread by the referee.

| Text | Hash accepted by the referee | Hash after the wording changes |
|---|---|---|
| [Transfer between scales](../../../reconstruction/sparse-wave/transfer.md) | `8f752726b4934ec469d6b4aa6225ed2cbcec3577776671f6fac46118d838ade3` | `c2c2b541ebd92c97837a1a35a4ca7847ab2d7891f8a83d68bae089791b4188b0` |
| [Finitely many speeds](../../../reconstruction/sparse-wave/finite-speeds.md) | `935d6f931b9b4ffa27eea2e647701729391bb62afaa1f9601731fc7a1fb88e14` | `a6e28eb82b5e1186e1210d326a895e3ff715888a7bd359532c19483ca9f72762` |
| [Guide](../../../reconstruction/sparse-wave/README.md) | `20cfc89d3d86a74c28a0508c1268c53042051e431ba5cb918e5fd41f6c41025a` | `fa9eb72f5b1d7f559be66739b2e33f81f61d8e3016ae71846b20783a9bc92c9e` |

| Place | Change | Source in the recheck |
|---|---|---|
| Finite speeds, answer | The splitting is introduced under (W$_r$) with vanishing first modes. The two sign-resolved second-harmonic measures determine the active signed speeds and their charges. | Repair 1 |
| Finite speeds, SW6 ⟨1⟩6 / ⟨2⟩2 | “Degree $p+1$ with leading coefficient $W_k$” now reads “degree at most $p+1$ with coefficient $W_k$ at $m^{p+1}$”. This covers $W_k=0$. | Verdict table |
| Finite speeds, §3, layers | (W$_2$) for distinct rates and (W$_1$) for equal rates. | Repair 1 |
| Transfer, §6 | “In particular” replaces “Equivalently”. The estimate alone gives no uniform iterative bound. A monotone quantity needs a proof that its limit forces the wave defect to vanish. | Repairs 2 and 3 |
| Guide, table, summary and first test | Convergence is stated along sizes in any fixed ratio window about an unbounded good sequence, with no rate. The monotone route carries the same added requirement. | Repair 3 |

No output, hypothesis or constant changed. The only change inside a proof is the degree in SW6 ⟨1⟩6 / ⟨2⟩2.
