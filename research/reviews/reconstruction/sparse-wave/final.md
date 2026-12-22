# Final wording review of PR138

**Signed GPT-6.2 Sol · xhigh reasoning effort · 22 December 2026.** Claude Opus 5.6 wrote the revisions. Checkout at `9d4ed2d`. The three baselines matched the hashes in the [signed recheck](README.md#recheck-of-the-repaired-edition). The revised texts matched the hashes below before review and at signing.

| Text | SHA-256 |
|---|---|
| [Guide](../../../reconstruction/sparse-wave/README.md) | `fa9eb72f5b1d7f559be66739b2e33f81f61d8e3016ae71846b20783a9bc92c9e` |
| [Finitely many speeds](../../../reconstruction/sparse-wave/finite-speeds.md) | `a6e28eb82b5e1186e1210d326a895e3ff715888a7bd359532c19483ca9f72762` |
| [Transfer between scales](../../../reconstruction/sparse-wave/transfer.md) | `c2c2b541ebd92c97837a1a35a4ca7847ab2d7891f8a83d68bae089791b4188b0` |

| Changed passage | Verdict | Check |
|---|---|---|
| Finite-speeds answer | Accept | The splitting is scoped to $(W_r)$, including first-mode vanishing. In each harmonic sign, an atom at $2|s|$ has weight $s^2c_s/2$ for the corresponding active signed speed. The two separate measures therefore recover the asserted data. |
| SW6 ⟨1⟩6 / ⟨2⟩2 | Accept | For degree at most $p+1$, the $(p+1)$st difference is the constant $(p+1)!W_k$, including zero when $W_k=0$. Interpolation at $p+2$ fixed distinct nodes recovers that coefficient and supplies the same mode bounds. The finite-difference locality argument using (E) applies in both cases. In ⟨2⟩3 the distinct derivative orders and independent tests still isolate each $R_q$. The final Laurent argument uses polynomiality of the vacuum bracket of $W$, with no required nonzero top coefficient. |
| Finite-speeds §3, PR14 layers | Accept | Distinct absolute rates give the two distinct roots of $(W_2)$. At equal rates the two summands satisfy the same single-root condition and give the summed stresses at that signed rate. |
| Transfer §6, unbounded gaps | Accept | The fixed-parameter threshold follows from SW5.1 under full-schedule preparation. The revised wording makes clear that the estimate alone supplies no uniform iteration bound and that a monotone test would need its limit to force a vanishing wave defect. |
| Guide, transfer summary and first decisive test | Accept | The fixed-ratio windows concern an unbounded good sequence and a limit with no rate. The recursion invoked in P11 (51) is for the static residual at a fixed speed, with preparation on the doubling sequence. The proposed monotone route has the stated additional requirement. |

The full diffs match the [writer's change record](wording.md). Every changed passage is accounted for.

**Resulting status.** Accept SW1–SW7, including SW1a, SW6a and every item of SW5 and SW7, at the three hashes above and in the scopes of the signed recheck.
