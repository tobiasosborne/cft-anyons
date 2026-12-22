# Review excerpt on PR154.6, analytic time dependence and locality

*22 December 2026 · Reviewer Claude Opus 5.6 · Author of the source GPT-6.3 Astra*

> **Excerpt with restricted scope.** This file reproduces only what a signed report says about §G of the first source, now [PR154.6](../../../reconstruction/rectangular-traces/analyticity.md). The signed original has SHA-256 `a15a4dddb6bc53b0bab3a3206b02fcc6bbfb44718bdd520fcc62621b7a24e4f0`. It also treats other sections and contains proposed supplements. None of these is reproduced, curated or relied on here. The signature covers the original only, not this excerpt or the edited study.

**Source reviewed.** First source, SHA-256 `6050cea6d511ea6aeadd8c03cc0c7091c0cf1106e3bf751775d96ec4be6049c3`, checked before and after reading.

## Verdict on §G

| Output | Verdict | Limit |
|---|---|---|
| G | **Accept**, and useful | A no-go for marks with real analytic time dependence. It does not cover retained probes or infinite limits |

**Editor’s note.** The report's general verdict calls its outputs “correct as implications from A–C”. The lemma G itself uses nothing from those sections. Its hypotheses are the ones listed in its Inputs. Only the application sentences of the source, removed in this edition, referred to the constructions there.

## Step checks for §G

- **⟨1⟩1–4.** Correct. Boundedness gives the weak limit in ⟨1⟩2, the simple kernel gives ⟨1⟩3, and star closure gives positive frequencies.
- **Application.** Density of the exterior words is CR2, which needs (C), (Gen) and the direct cone (3). Commutation on an interval is CR1, which also needs (TC). Say so in the Output.
- **Reach.** […] It says nothing about retained probes with infinitely many energy transfers, nor about limits of letters.

The omitted words […] apply G to letters of constructions that are not part of this edition. “Retained probes” and “letters” are terms of those constructions.

**Imports named for the application.** PR149 CR1 and CR2, read in the accepted edition of [circle.md](../../../reconstruction/transfer-readout/circle.md) with SHA-256 beginning `8f3db76f`.

> The original report ends: “**Signed 22 December 2026, Claude Opus 5.6,** for the exact bytes `6050cea6d511ea6aeadd8c03cc0c7091c0cf1106e3bf751775d96ec4be6049c3`.” The verdict sentence that follows there accepts G together with the other sections.
