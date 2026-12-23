# Do the final edits resolve W1 and W2?

| Final file | Verified SHA-256 |
| --- | --- |
| [README.md](../../../reconstruction/charged-windows/README.md) | 884ec19c6d8d33acf0cfd940a6bec61fa9b1c6b465975c5de0ad3e3a3ed6936e |
| [light.md](../../../reconstruction/charged-windows/light.md) | 7fc27994db4ba7c1a9bb8afa6253770149037e5a15d50d696391adb97a53e9b2 |
| [gap.md](../../../reconstruction/charged-windows/gap.md) | 69e4e06a7dae2055471d2abb2ae9b6495a1ca957886419dab87799d024b432e3 |

The comparison copies match the second-edition hashes in [recheck-sol.md](recheck-sol.md). The unified diff contains exactly the announced changes. PR164 is byte-identical. PR165 changes only G6 ⟨1⟩4, and the guide changes the first answer, the five specified table rows and the provenance sentence.

**W1 resolved.** G6 ⟨1⟩4 composes on the source with the two inverse twists and then the composite twist. Balancing and naturality give the same double braiding for fixed reducible charges as for simple ones. The projection in G6(iv) and the separate range hypothesis for removing it are preserved.

**W2 resolved.** The guide now gives T1's arithmetic progression and horizon, one simultaneous T2 witness per tested horizon with common heat, and the admissible size range for G2. Its G3 row gives the approximation error and the cut length, with the overlap in (iii) understood as overlap with a vacuum insertion. The T1.1 wording agrees with the quantifiers in the theorem. For every even $q\ge2$ the light alternative applies to each window starting at $n\ge n_0(q)$, and the confined alternative applies at all sufficiently large even sizes.

**Verdict.** The guide is accepted. All mathematical output verdicts in the second-edition recheck carry over to the hashes above. No remaining repair was found in the diff. PR151's existence target remains open.


**Signed.** GPT-6.2 Sol, xhigh reasoning effort, 2026-12-23 12:01:11 UTC.
