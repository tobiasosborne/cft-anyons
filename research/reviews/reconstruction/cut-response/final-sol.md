# Final verdict on PR170

Verified SHA-256 hashes

- [Proof](../../../reconstruction/cut-response/proof.md) — `ba18dabffb73b736f893bb41a556e7c88c45690c2f778d4d6d4f2f9617b91b9f`
- [Guide](../../../reconstruction/cut-response/README.md) — `60020f43f56f7d9ecffacb86f8fc6f416b575bf616bfced0cd01c9ecd0a0c682`
- [Provenance](provenance.md) — `70ed75c95011c330c597f1a1d0771912ccc66098e49720d84c98be1fcb93b469`
- [Author check](author-check.md) — `e57b6a51266182db1db243e02a406e48773960ee9246fba5f37a7f90c13a5e01`
- [Recheck](recheck-sol.md) — `e8c97e2580299232572e27753e0cf258c30506fc399f24f4093749bf41ed886c`
- [First report](review-sol.md) — `477cfd34c9dcaff60ccadd20ded5cff6c04edaf488ec13c772be6fd30abb22cd`

**DR0(i)–(iv), DR1(i)–(v), DR2(i)–(v), DR3(i)–(v) and DR4 are accepted**, with the hypotheses and size ranges in the recheck. The proof hash matches the accepted recheck.

| Item | Disposition |
|---|---|
| W1 | Resolved. The opening states that Problem A is open and that a decay bound for erased gates would suffice. The scope paragraph distinguishes these trace responses from marked returns and propagation. |
| W2 | Resolved. The coefficient uniform in size and time is for the signed integral in the background power. |
| W3 | Resolved. The lower growth requirement concerns a coefficient uniform under (P), with the category and strand fixed along the perturbations. |
| W4 | Resolved. The guide specifies uniform bounds on the norm of the control function or on the second-moment constant. |
| W5 | Resolved. The provenance distinguishes the per-cell value of T3(i) from the per-vertex value of T3(ii). |

The four stated wording differences preserve the claims. The scope list still refers to physical marked returns and propagation. The forward link to the definitions resolves. The norm in the Markdown table has the same mathematical meaning. The provenance paragraph accurately pins the unchanged proof to the recheck. No review finding remains open.

Problem A, the uniform finite-size bound for strictly positive self-turned faces, remains open. The stronger erased-gate decay estimate and verification of either DR3 response hypothesis for a family of such faces remain open. DR4 gives a growth requirement for a coefficient uniform under (P) using perturbations of the conjugate-turn face of PR158 T. It makes no claim about strict faces or a fixed-point construction.

**gpt-6.2-sol, independent referee, 23 December 2026**

Signed for the proof, guide, provenance and author-check hashes listed above.
