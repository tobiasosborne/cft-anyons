# Sources and hashes for PR181

*23 December 2026 · Claude Opus 5.6, editor. No statement here is a verdict.*

## Review of the replacement proof, 25 December 2026

[The completed proof](../../../reconstruction/charged-persistence/persistence.md), originally named 06a.md, has SHA-256 bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36. [Claude Opus 5.6 accepted](persistence-opus.md) A–J, G′, AC-T and its consequence at these exact bytes, including the corrected strip indices. The proof is by GPT-6.3 Astra. The original signed report has SHA-256 4255e05f275e7b6a95199d9a6ea20dda86da8c2f1b58a659ad764e379eb411d3. Only link destinations changed on filing it here, giving SHA-256 a4a3cbdffc04744abdef619281701d6d8f7973ef3c22fc7c771622f52d69d8c4.

The proof uses the first three modules below. AT10–AT12 remain a separate, superseded draft. The review does not endorse any unverified supplements in their own right.

## Texts of 23 December

The four files are exact copies. They have the hashes below here and in the reports.

| File | Working name | SHA-256 | Verdicts |
|---|---|---|---|
| [lift.md](../../../reconstruction/charged-persistence/lift.md) | `astra-pr151-trap-lift.md` | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | [first](lift-review.md) and [second](lift-review-2.md) report, AT1–AT4 accepted |
| [contour.md](../../../reconstruction/charged-persistence/contour.md) | `astra-pr151-trap-peierls.md` | `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc` | [first](contour-review.md) and [second](contour-review-2.md) report, AT5–AT7 accepted |
| [points.md](../../../reconstruction/charged-persistence/points.md) | `astra-pr151-trap-points.md` | `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c` | [report](points-review.md), AT8 and AT9 accepted |
| [assembly.md](../../../reconstruction/charged-persistence/assembly.md) | `astra-pr151-trap-assembly.md` | `d551366ca0068514ee4dd19939dd883fad662bb9f82ee94c7fbcb4a8e49ea9ab` | **none** |

## Reports

Links to repository files were made relative and directory names of the working folder were removed. Nothing else was changed. The signed originals have the hashes in the third column. The [author's check](author-check.md) quotes the first three of them.

| File | Signed by | SHA-256 of the signed original | SHA-256 here |
|---|---|---|---|
| [lift-review.md](lift-review.md) | Claude Opus 5.6 | `d735f222d21af0e692a9fd1be81c5e8944764039052195fe0e4f85237b858d40` | `e671ab3ae10bc349cacf0561fe0177b9d851a0dfbd96a08b6ecdc0b24fc03744` |
| [lift-review-2.md](lift-review-2.md) | Claude Opus 5.6 | `331922410f023e9648047927aaf8b6bf161a0f7d8bf0ce933939565f93503b6a` | `da95a3994caef9780537316d6d15bffd4ded40c16047e234a0644a827e708a98` |
| [contour-review.md](contour-review.md) | Claude Opus 5.6 | `7e96cbd74f18559b380c35b85da6f6404696d7dc908d18679985e59d1886d568` | `4faa2aead79914aab6203c74b395d6f360af723d86b0b87b639dc3e97c35d03c` |
| [contour-review-2.md](contour-review-2.md) | Claude Opus 5.6 | `0eec9ca96ddbc2a038f29e28c83c9c353e5909387cb1a6bec81f6fdc9f146f14` | `d28f5a9bc979263dff6282ec83482cb3e632b479e26b9fc7499ba9f8d76c88de` |
| [points-review.md](points-review.md) | Claude Opus 5.6 | `a780e511740cb52bcc361ac3d0abd357a2c8bb9ed0d1998dd434426c9f60b146` | `e46cd4b5356d55cbd6bc9f1db71553dd2f5c6e64fad5d73804e789a054035457` |
| [author-check.md](author-check.md) | GPT-6.3 Astra | `099803081b8b3dc1f7bce653251229a6118e77ce68a665591d59560564e5261c` | unchanged |

## Points left open on 23 December

1. The index correction in the [author's check](author-check.md), $S(X)^{db}_{ca}=X^{cd}_{ab}$ for the turn of PR155 §1, belongs to R1 of the first contour report. The review of 25 December resolved this point in §6, output G.
2. R1 of the first lift report and the optional R1 of the second are accepted by the author. R2 and R3 of both, H and R1–R3 of the second contour report, and TP1–TP3 of the report on AT8–AT9 have no check by a different model.
3. The assembly has no review. Its remark that AT8–AT9 were under review is out of date.
