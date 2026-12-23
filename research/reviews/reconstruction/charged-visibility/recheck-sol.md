# Recheck of PR180 after R1–R5

| File | Verified SHA-256 |
| --- | --- |
| [Study guide](../../../reconstruction/charged-visibility/README.md) | e32d775a39613193920a85c269efada5a1daf02f1212ed3c92c1acd1bc962c75 |
| [Study proof](../../../reconstruction/charged-visibility/proof.md) | 20a15ca2beb5a241fa9d0a85a8fea9560149c7d495127a8ccdb11cb62bcb95c5 |
| [First review](review-sol.md), after removing two links | 633cd249c49e3e64d251d2afc79679959edca67cbbb941dd3fc3a574de24a628 |

Before the link edit, the first review matched the original hash 48cbd4360928f179b7c23cf7cfdd0a85626fe8eef6270969263be0147ecb1c1c, as cited in the [author's cross-check](author-check.md). The two link labels are now plain text. All other bytes of the review are identical.

| Output | Verdict | Scope |
| --- | --- | --- |
| PR180.1 | accept | Missing-charge weight with arbitrary multiplicities and the sufficient-set test. |
| PR180.2 | not accept | The cutoff, subsequence equivalence and coupon conversion check for positive lower bounds. R6 is required in (ii) and the last sentence of (iv). |
| PR180.3 | accept | The finite-size mixed test uses the stated heat horizon and unit-gap window at the witnessing size. The application of PR180.2(iii) uses positive lower bounds. |
| PR180.3.1 | accept | One extraction fixes \(A\). It serves every missing charge and every fixed \(0<\ell<1/2\), \(s>0\). |
| PR180.4 | accept | One fixed rule with the stated heat and late windows gives VR5(c) on the orbit, hence the strict ratio. |
| PR180.5 | accept | The one-size strip estimate for typed words, including charged letters and adjoints, with the product of letter norms. |

## Disposition of R1–R5

- **R1 resolved.** Section 1 allows \(b'=n/2\), matching §3 ⟨1⟩1 ⟨2⟩3 at \(j=0\). Test (D) retains \(0<\ell<1/2\). Section 3 (iv) explicitly assumes \(C>0\), and ⟨1⟩4 ⟨2⟩3 uses \(L_X=U^{-b'}\) to move the arc from the start to the end of the word. The normalisation of the coupon vector is unchanged.
- **R2 resolved.** Section 3 (iii) and ⟨1⟩3 state accessibility on a subsequence. In ⟨2⟩1, discarding finitely many early indices permits (i) at every remaining witnessing size for one fixed \(\alpha>0\). In ⟨2⟩2, the positive limsup supplies one positive overlap threshold on infinitely many indices and the rounding bound supplies one allowed arc fraction. The chosen value of \(c\) is positive and uniform. In PR180.3 ⟨1⟩4 the algebra stays the same because the structure constants already converge in fixed coordinates. [PR165 G6–G7](../../../reconstruction/charged-windows/gap.md#g6-moving-the-half-ring)
- **R3 resolved.** PR180.3 ⟨1⟩3 now has Proof lines for both cases. In the light case, \(j=\lfloor\alpha n_i\rfloor\) places \(n_i+2j\) in the (H2) window and the positive \(\varepsilon\) is fixed. The new PR180.3.1 ⟨1⟩1 uses only the small level, (H1) and (H2) for the initial extraction. In ⟨1⟩2, failure of the liminf bound would give a fixed positive lightness margin infinitely often. In ⟨1⟩3, failure of convergence to zero would give some fixed \(c>0\) and actual endpoints infinitely often, since each witnessing supremum exceeds \(c\). Each argument would give G7 accessibility on a further subsequence retaining \(A\). This contradicts the choice of the missing label. The further subsequences are used only within the contradictions, so ⟨1⟩4 keeps the initial extraction for all fixed parameters. [PR165 G3](../../../reconstruction/charged-windows/gap.md#g3-localisation-of-a-low-state) · [PR165 G7](../../../reconstruction/charged-windows/gap.md#g7-commutativity-and-accessible-charges)
- **R4 resolved.** The answer fixes the test constants before \(n_*\) and states the vanishing claim on the extracted sequence for each fixed arc fraction and time. The table gives the heat sizes in \(2\mathcal N\), the local windows, the row for PR180.2(iii) and the one-orbit scope of PR180.4. The guide states the norm used in PR180.5 and limits the one-entry claim to one direction, including in a degenerate band. The reduction from orbit heat to all-even heat is valid for one fixed rule by [PR160 P.1](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size).
- **R5 resolved.** The guide credits PR165 with the one-size all-(L) result and with the restriction on accessible charges, PR167.4(i) with limiting equality for positive-time patches containing charged segments, and PR174.14(i) with the sufficient-set condition at its specified small arc fraction. PR180 adds the multiplicity-sensitive weight bound, the windowed mixed test, and the finite strip rate for its class of words. [PR165 G7–G8](../../../reconstruction/charged-windows/gap.md#g7-commutativity-and-accessible-charges) · [PR167.4](../../../reconstruction/reflected-patches/zeros.md#1-the-algebra-of-charged-zeros)

## Remaining finding

**R6 (minor, proof statement).** PR180.2(ii) and (iv), §3 ⟨1⟩2 and ⟨1⟩4. In (ii) require \(c'>0\) in the overlap hypothesis. The current text allows \(c'=0\), which gives \(c=0\) outside the definition of (D). A negative \(c'\) would also make the overlap hypothesis vacuous while its square in the claimed lower bound is positive. In the final sentence of (iv), require a positive two-point lower bound \(c_1>0\) before concluding (D). The representation of the coupon vector in (iv) holds without a lower bound. The uses of (ii) in (iii) and of (iii) in PR180.3 and PR180.3.1 already have positive bounds.

## Cross-check and scope

The author's cross-check of the referee's added steps is correct. The bounded-level vectors are supplied at every retained witnessing index, the converse uses a positive overlap threshold and the rounded arc bound, and the fixed coordinates preserve \(A\) under restriction. The author's verification of the charged-strip bend uses the same naturality identity at the evaluation as §5 ⟨1⟩5. The new proof of PR180.3.1 includes the supremum argument in full.

Reversing the listed edits in the proof text reproduced the first-edition proof hash exactly. The proof blocks for PR180.1, PR180.4 and PR180.5 are byte-identical to the reviewed blocks. I took the signed PR165 results as inputs, used PR167 and the working PR174 text only for comparison, and did not reopen the unpublished route or re-referee the imported results. No numerics or repository tests were run.

**Signed.** GPT-6.2 Sol, 23 December 2026. Recheck verdict on the two hashes above. Full acceptance awaits R6.
