# Final recheck of PR137 survival and response

22 December 2026. **GPT-6.2 Sol**, independent of the author, Claude Opus 5.6. I read the full diff of each final manuscript against the bytes pinned in the [repair recheck](survival-repairs-sol.md). The [initial report](survival-sol.md) and repair recheck cover the numbered arguments. This check covers the final changes and the joins they affect.

## Verdicts on the final bytes

| File and SHA-256 | Verdict |
|---|---|
| [Survival](../../../reconstruction/charged-recovery/survival.md), `573a07112d8b63ef1b4e2bd82523cc981991e80ab29b73e65fcfac0e04bf8194` | **Accept PR137.1, PR137.2, PR137.3, PR137.4, PR137.5 and PR137.6** on their stated hypotheses. |
| [Response](../../../reconstruction/charged-recovery/response.md), `b6ca4d2b146279f83cea81947d32df2b8435b0fe6f37fe97876cea617b33da52` | **Accept PR137.11** as numbered, including both clauses in (c) under its stated inputs and without the optional physical-output tail requirement. **Accept PR137.12** for the exact tensor reduction and its PR137.4 consequence. The references to PR137.8–9 invoke the separately reviewed component results. |

## Survival

- **§1 and PR137.1 ⟨1⟩2 / ⟨2⟩3.** The chart convention now ties $V_p(x)$ to the chosen lifts $j_n(x)$ in (E3). The finite ground phase, its identical appearance on the conjugate column, and the common lifted chart for exchange are consistent. PR137.4 ⟨1⟩5 / ⟨2⟩1 continues to use exact recuts before taking slice limits.
- **PR137.4, paragraphs after ⟨1⟩QED.** The separation of heat growth from an escaping bottom is correct. In the quoted $\mathrm{Vec}_{\mathbb Z_2}$ example the common subtraction is zero. A bottom-energy vector in a grade-$g$ puncture has one occupied site and two unit copies at each other site, giving $n2^{n-1}$ vectors of scaled energy $n$. Thus the trace contribution is $(n/2)e^{n(\log 2-s)}$, which diverges at every stated $s$. This is the diagnostic proved in the repair report. The dependency table now cites PR59.1 ⟨1⟩3, whose trivial-subcategory case identifies the full loop average with $E$. That step is finite and uses no survival theorem. **PR137.4 remains noncircular.** It uses no (I), (V), assumed charged bottom upper bound, PR59.2–3 or main theorem of PR1.
- **PR137.6 and §7.** The closing prose now includes (G$_1$) for the nonunit bottom tending to zero. This statement remains subsequential. In PR15 X1 ⟨1⟩2 and ⟨1⟩3 / ⟨2⟩2, the all-unit string gives the claimed extra states in punctures with $\operatorname{Hom}(Fp,1)\ne0$, at scaled energy tending to $\kappa$. Applying the exterior cell projection as in X1 ⟨1⟩QED proves their invisibility to proper-arc preparations from the critical-string vacuum. The revised control gives the correct distinction between charged survival and local density of preparations under (I) through V4.

## Response

- **§13 inputs and PR137.11(c), ⟨1⟩3.** The last change to the PR122 attribution matches the register and the R5 verdict. The numbered result still assumes (R5.2) where invoked. Part (a) supplies the strictly positive heat under (H) and (G), leaving a single affine zero at the fixed time, label and selected sizes. The free-split example now uses the precise R6 condition. A spin-only insertion has zero discrepancy even when the fusion factor is active. Adding $ch$ with $c\ne0$ changes the insertion and gives the affine signal under (c).
- **§13 designated part.** The Hermitian-preserving hypothesis on $\Pi$ is explicit. The pass excludes the R6 exact splitting with a spin-only measured insertion. The fail bullet uses the inputs of (c), so nonvanishing heat and existence of the limits hold. Then zero limiting branch discrepancy forces the complementary part's late signal by (R5.2) and linearity. Neither bullet claims the optional heat-sandwiched tail estimate.
- **§13 density and ratio.** Shifting the cyclic summation index in the $k_{j+1}$ term gives exactly $n(e^{-2\pi im/n}-1)\sum_j e^{2\pi imj/n}k_j$. The zero mode telescopes. Exact blocking on compatible sizes preserves the unscaled sum, with the original time units transported when the cell count changes. The ratio is read at the pairs of label and time with finite limits and nonzero denominator. At a fixed such pair the additive shift by $c$ is exact. The nonconstant-ratio statement excludes only the specified insertion form in an R6 splitting.
- **§14, PR137.12 ⟨1⟩1 and QED.** The proof is unchanged. The closing scope now excludes escaping charged ranks under (H) and (G) in an exact split and allows an active fusion factor alongside a spin factor. It makes no comparison of the two tests for approximate splits.

**Remaining wording — response opening “Result.”** Both numbered outputs pass. The summary sentence starting “Under (R5.2)” should explicitly retain the heat assumptions used for a pass, and the final exact-split sentence should carry them explicitly as well. Exact replacements:

> Under (H), (G) and (R5.2), at a fixed nonunit label and time on a sequence where both discrepancy limits in PR137.11(c) exist and are finite, any part can be made to pass or to fail.

> For an exact spin–fusion split satisfying (H) and (G), the fusion factor alone carries every charge, and each fixed-rank eigenvalue in every nonunit puncture is bounded uniformly at late sizes.

In §13's free-split paragraph, a more precise replacement for “So the test cannot be quantified over parts” is:

> With an unrestricted split, a pass or a fail of the discrepancy test can be obtained by changing the measured part at that label and time.

These edits make the prose match the already stated theorem scopes. This recheck makes no claim about the component proofs, PR1's remaining conditions or PR0.

Both signed manuscript hashes were verified before reading their corresponding diffs and immediately before signing.

**Signed: GPT-6.2 Sol, 22 December 2026.**

## Attestation of the response wording replacements

22 December 2026. I compared the previously signed response with [the amended response](../../../reconstruction/charged-recovery/response.md) at SHA-256 `645f10dcd67f38b0cd1a3df69a19ffd5b8f6dfa1097cb189df7c71124e7aafab`. The diff consists exactly of the three sentence replacements quoted above. **PR137.11 and PR137.12 are accepted at this hash in the scopes stated above.**

**Signed: GPT-6.2 Sol, 22 December 2026.**
