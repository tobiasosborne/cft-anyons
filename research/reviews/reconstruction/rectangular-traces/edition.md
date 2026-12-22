# Edition record for PR153 and PR154

*22 December 2026 · Edition by Claude Opus 5.6. [Guide](../../../reconstruction/rectangular-traces/README.md)*

The signed reviews cover the original texts pinned below. They do not cover the bytes of the present files. This record lists what was changed so that a referee can check the edition alone. Claude Opus 5.6 also wrote the main reviews and both supplements, so the [final check](edition-sol.md) of the edition is by a different model.

## Sources and reviews

| Original | Author or signer | SHA-256 | Place here |
|---|---|---|---|
| First source, §§A–C and G | GPT-6.3 Astra | `6050cea6d511ea6aeadd8c03cc0c7091c0cf1106e3bf751775d96ec4be6049c3` | grid.md, analyticity.md |
| Second source, §§A–F | GPT-6.3 Astra | `cc6dfbc52ba5f0572c0bd1db9a8a59ecc8a9c598c69318f4c3170eb03da1df7c` | integer.md, marks.md, momentum.md, obstruction.md |
| Report on the closed traces, containing R1–R3 | Claude Opus 5.6 | `d63b1de08f1a784f1223326dc43897c7cd82248a43f63deff9e8a3d866304809` | [traces-opus.md](traces-opus.md), comparison.md |
| Report on the spatial part, containing S1–S2 | Claude Opus 5.6 | `021818b6a92e8d8be1d35f6c210339b1ccd28d86970e9906c1b63b8053868c0f` | [spatial-opus.md](spatial-opus.md), limits.md |
| Report on later sections of the first source, §G only | Claude Opus 5.6 | `a15a4dddb6bc53b0bab3a3206b02fcc6bbfb44718bdd520fcc62621b7a24e4f0` | [analyticity-opus.md](analyticity-opus.md) |
| Report on R1–R3 | GPT-6.2 Sol | `e11cbd3e346845b8cf3d08e4481fc87de304d16669a59aaf78d85441d256edd0` | [comparison-sol.md](comparison-sol.md) |
| Report on S1–S2 | GPT-6.2 Sol | `b79f887db2cf335a4b15a4802bc8e6347d47bc0df92413eb9015979a0d9851f2` | [limits-sol.md](limits-sol.md) |

The seven hashes were recomputed before the edition was made. The first source contains further sections, which are not included and are not claimed.

## Labels

| Original | Here |
|---|---|
| First source A, B, C | PR153.1, PR153.2, PR153.3 |
| Second source A | PR153.4 |
| Second source B, C, D, E, F | PR154.1, PR154.2, PR154.3, PR154.4, PR154.5 |
| First source G | PR154.6 |
| R1–R3 | [comparison.md](../../../reconstruction/rectangular-traces/comparison.md) |
| S1–S2 | [limits.md](../../../reconstruction/rectangular-traces/limits.md) |

Step labels and equation numbers inside each proof are those of the original.

## Changes in the studies

Every file has a new title, date line, question, answer and scope, and relative links with section anchors. The other changes are these.

**[grid.md](../../../reconstruction/rectangular-traces/grid.md)**

1. The input for the modulus $N$ now cites L6 §3 Item 1, ENO Lemma 8.3 and Proposition 8.12 with pages. The Gauss theorem is cited through A49 §1.
2. The statement that no energy level, generator or dispersion is an input is weakened. The Gaussian costs are named as a supplied rule that fixes every mode frequency.
3. A paragraph “What B and C use” is added before B.
4. The closing paragraph names the two spacings $2\pi N$ and $2\pi/N$ and says that no rotation, mark or cone is constructed. The constraint found is described as a constraint on traces. The “irrational leading constants” of the original are now the dimension ratios $d_p/\mathcal D$, which can be rational.

**[integer.md](../../../reconstruction/rectangular-traces/integer.md)**

1. Pages and equation numbers are added for Ng–Schauenburg and Dong–Lin–Ng.
2. The scope paragraph is rewritten. It says that the spectrum is designed, gives the order of choices $K,B,M,m,\ell$, and notes that a larger $\ell$ changes $\kappa_0$, so no central charge is determined.

**[marks.md](../../../reconstruction/rectangular-traces/marks.md)**

1. Three paragraphs state the limits of B, what the return does not select, and the limits of D. They record findings of the two spatial reports and replace the closing remark of D.
2. The return for other generators is stated for trace-class heat. The finite approximation in each puncture also requires the generator to preserve the punctures.

**[momentum.md](../../../reconstruction/rectangular-traces/momentum.md)**

1. The proof is stated for strongly commuting operators on a Hilbert space, not only on the unit space of PR154.1. The spectral measure $\mu$ is defined explicitly.
2. The propagation speed $v$ and the direct constant $\kappa_{\rm d}$ are separate. The product bound $\kappa_{\rm d}v\ge1$ is stated for a family of nontrivial responses on arbitrarily short arcs.
3. The last sentences of the Output are reworded after finding E2 of the review, and the QED step has a short added argument for the energy window and the product bound. **This is new wording inside a proof.**
4. The remark on PR149 CR1 is moved out of the proof to “Reading and scope”, with the conditions for its use on the unit puncture.

**[obstruction.md](../../../reconstruction/rectangular-traces/obstruction.md)**

1. The Output has explicit quantifiers. For every constant some neutral pair and test data violate (TC).
2. The closing of the original, which the review rejected, is removed. “Consequence” and “What the failure does and does not say” replace it.
3. The Inputs drop the unused section D of the second source.

**[analyticity.md](../../../reconstruction/rectangular-traces/analyticity.md)**

1. The hypotheses are listed in full, since the section now stands alone. They are trace-class heat at all positive times, a simple kernel, the star algebra, dense positive-time words and real analyticity between arbitrary vectors.
2. The Output says only that the operation is scalar. The application to other sections of the first source is removed.
3. In ⟨1⟩4 the source-specific application is removed and the finite-difference argument is linked to the stand-alone Inputs.
4. A reading through PR149 CR1 and CR2 is added outside the proof.

**[comparison.md](../../../reconstruction/rectangular-traces/comparison.md)**

1. In R2 both factors of $F_a$ are bracketed inside the product.
2. Sol's padding convention and factorization are included with attribution.
3. **Section 3 is new.** It assembles R1, R2 and the inputs of PR153.1 into a short proof of the closed theorem. None of the original reports covers it.
4. Section 5 records the limits of the comparison stated in Sol's report.

**[limits.md](../../../reconstruction/rectangular-traces/limits.md)**

1. “Discrete spectrum” in S1 becomes pure point spectrum with finite-dimensional eigenspaces, as Sol required.
2. The consequence of S1 is restated. The original already assumed (C), (Gen) and (3).
3. Sol's example with infinite multiplicity is included to show that the spectral hypothesis cannot be dropped.
4. A remark on the range of widths, speeds and times is added. S2 ends by saying that (TC) alone, for another vacuum, is open.

**[README.md](../../../reconstruction/rectangular-traces/README.md)** is new.

## Changes in the reviews

Verdicts, checks and findings are unchanged in substance. Every copy has a banner, a new title and header line, register labels in place of source labels, relative links, and the closing signature in quotation marks because it signs the original only. Remarks on working procedure and local file names are removed or shortened. In addition:

- **traces-opus.md.** The proofs of R1–R3 (§7 of the original) are in comparison.md, and §8 is renumbered 7. A marked editor's note precedes §6.
- **spatial-opus.md.** The proofs of S1–S2 are in limits.md. The advice on next steps and a remark on files not opened are removed or shortened. A marked editor's note precedes §2, and a line introduces the separate signature for §E.
- **analyticity-opus.md.** An excerpt. Only the verdict and checks for §G are kept, with a marked editor's note.
- **comparison-sol.md.** Line numbers in links are replaced by section anchors.
- **limits-sol.md.** Sol's own replacement for S1 ⟨1⟩4–5, which uses a direct cone instead of the spectral hypothesis, is omitted at a marked place. Sol placed it outside the signed acceptance and asked for a separate check. Nothing here uses it.

## Repairs after the first pass of the final check

The final referee accepted the mathematics and asked for changes of wording. All are made as proposed, in comparison.md §3 (Inputs, domain, proof of ⟨1⟩1), the readings of momentum.md and analyticity.md, the closing paragraph of grid.md, “Limits of D” in marks.md, the first scope point of obstruction.md, two editor's notes and README.md. Four short additions go beyond the proposed text.

1. “Limits of D” ends by saying that neither statement singles out the dynamics of C.
2. The guide's table keeps the remark that the return selects no generator.
3. The guide refers to the hypotheses of PR154.6 “on the heat, the vacuum and the exterior”, since its full hypotheses include analyticity and leave no nonscalar mark.
4. The guide keeps the sentence that both general tests are necessary and neither is sufficient.

## Points put to the final check

The final check is [edition-sol.md](edition-sol.md), by GPT-6.2 Sol. It covers these points.

1. Section 3 of comparison.md, which is in none of the original reports.
2. The added argument in the QED step of momentum.md and its reworded Output.
3. The hypotheses and the reading in analyticity.md. Its lemma has one original review, by Claude Opus 5.6.
4. The composition of PR153.4 with PR154.2 and PR154.5. The original spatial report accepts C given A, and the report on the traces accepts A.
5. Sol's two added lines in comparison.md. Their author is the final referee, so another model checks them in [additions-opus.md](additions-opus.md).
6. The limits and scope paragraphs in grid.md, integer.md, marks.md and obstruction.md, and the fidelity of the five review copies.

Novelty was not searched.

## Hashes of this edition

| File | SHA-256 |
|---|---|
| [README.md](../../../reconstruction/rectangular-traces/README.md) | `071a0aef500708627903d61cc35bbcf568c624951624eb2e4c00d6e5a17b6d57` |
| [analyticity.md](../../../reconstruction/rectangular-traces/analyticity.md) | `f32dc3970e77e59a8ae0b3e283f77090b91b3f2d6194a796ff765432e814b677` |
| [comparison.md](../../../reconstruction/rectangular-traces/comparison.md) | `39bb8a2d49f0dce13fa1cda17756fa2dea7ca357d6742d90336cc51ffb22430c` |
| [grid.md](../../../reconstruction/rectangular-traces/grid.md) | `ccd4c75d51ab2b06f99f37939c1afe5e95c4158888c9c4b2d86b3cdcee4fac7c` |
| [integer.md](../../../reconstruction/rectangular-traces/integer.md) | `c04cbadfe15ec10334826597d148e799d0af553bb786649c672f47109ff7c417` |
| [limits.md](../../../reconstruction/rectangular-traces/limits.md) | `775248b29528832017b5793181832a18ca16106f023115bdedd6a4cb1065e0e3` |
| [marks.md](../../../reconstruction/rectangular-traces/marks.md) | `458e575270213ed2d018ecfa16b2ad219d0303d2675d8d50585012cf16176931` |
| [momentum.md](../../../reconstruction/rectangular-traces/momentum.md) | `13d703e609dfb0dca17b67ea655fb2c5920252d8e4529f3e234cd58128ff7397` |
| [obstruction.md](../../../reconstruction/rectangular-traces/obstruction.md) | `b82e275de53c5ff6e6176a2ab23d2267eb7daad74a66a9ff3ee92993bbde6cff` |
| [additions-opus.md](additions-opus.md) | `793679588e420211d4104d22fc3876e231b10bdb82da38f4d339832c814feaf6` |
| [analyticity-opus.md](analyticity-opus.md) | `6f961f20eb599bb0ed3e70184d12227cc3413c7a1f0cdb1f1b6a97b8f2c7e918` |
| [comparison-sol.md](comparison-sol.md) | `45ca3c61643db564f4b13da8c1c0425dcf1933e43a449c77868c8969b9eb67d9` |
| [limits-sol.md](limits-sol.md) | `5ce138cc852a4f9edd5063374702a63bfe37cb1e14ad1e8c95a65738d469fba6` |
| [spatial-opus.md](spatial-opus.md) | `e9a03a9a3a926101da0279fb6eb5263bf01b84bd4be2f9785b96876c0858cd0e` |
| [traces-opus.md](traces-opus.md) | `a8896320ab59d8e9261b95e6ee433936513998621534b796b4c8fccc875c2b84` |

This record cannot contain its own hash or that of the final report, which pins this record.
