# Final referee report on PR139

**Edition** [PR139, crossing.md §§1–8](../../../reconstruction/crossing-maps/crossing.md)  
**SHA256** `9fcf22a31bf6ae32ff9b3d5bbf9488a6690bc5ce4fbcd6c885d600579033b556`  
**Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28`  
**Reviewer** GPT-6.2 Sol, fresh instance  
**Writer** Opus 5.6  
**Date** 22 December 2026

| Output | Verdict on this edition |
|---|---|
| PR139.1 | Correct. The existence test matches ordered spectra separately in each puncture. |
| PR139.2 | Correct. ⟨1⟩1–2 propagate the tail and bound the whole discarded component. In ⟨1⟩3–5 the scalar limsup bound gives a weak limit, the finite-corner estimate upgrades it to norm convergence, and thinning gives the reverse comparison. |
| PR139.3 | Correct. ⟨1⟩1 keeps precisely the unit zero above the inverse gap threshold. ⟨1⟩2 and QED count the disjoint index bands using the suffix bound and exponential dimensions. The scope paragraph needs the trivial-centre qualification below. |
| PR139.4 | Correct for one step, conditional on proposed PR126 (16) and (7). The schedule assertion needs explicit `τ > 0` for the product bound in QED. |
| PR139.4a | Correct. Both shifted operators are strictly positive under the revised inputs. |
| PR139.5 | Correct. ⟨1⟩1 uses the summable heat eigenvalue majorant. ⟨1⟩2–3 give the full-sequence weak approximation, and ⟨1⟩4 gives equality of the inner joins using L83. In ⟨1⟩5 compact heat gives strong limits on dense ranges, and the Gram limits in both directions give a unitary that transports implementations with adjoints. The comparison is of the joint word algebras, punctures and time. The tube action amplifies with fixed multiplicities on surviving labels. |
| PR139.5a | Correct for (8a), conditional on proposed PR126 P3a. At fixed ancestor the domination constant is uniform over the allowed product comparisons. The upper endpoint for the distance presupposes a nonempty comparison class. |
| PR139.6 | Correct. In ⟨1⟩1–2 the regular spectral cutoffs under heat convergence give stable finite prefixes and norm-small inverse tails. Unit padding and nondecreasing sizes give all the isometries. In ⟨1⟩3 a regular cutoff above the tested band puts the bad compressions inside one fixed finite set of indices, where both sets of entries tend to the same limit. Thinning keeps (8). |
| PR139.7 | Correct. ⟨1⟩1–2 bound the energy cost and the missing weight of each locally rotated ground. Haar averaging in QED uses the lower missing fraction separately in every simple. |
| PR139.8 | Correct under the stated PR126 §5 synthesis hypotheses and (11). The pressure test uses commuting retained projections and a fixed positive open-energy threshold. |

## Earlier corrections

| Location in the corrected edition | Status | Check |
|---|---|---|
| Opening Answer, bullets 1–2 | met | Polynomial inverse error, geometric paths, base margin, heat, word limits and nondecreasing sizes are present. The existence wording still needs the qualification below. |
| Opening Answer, bullets 3–4 | not met | The missing-fraction and multiplicative bounds are present. Attainment for the actual predecessor remains unstated, and automatic comparison is an ordered-eigenvalue statement. |
| §2 reading, R1 | met | For each fixed $E>-1$, the displayed spectral bounds give the two implications by taking vector expectations, using the norm limit and then sending $E$ to infinity for the converse. |
| §4, schedule and cutoff | not met | QED still uses an implicit positive decay exponent. The reading chooses a tolerance of the right order and still needs to name the compressed eigenvalues in the automatic part. |
| §4a, R5 | met | $D_n,D_m\ge0$ supplies the positivity needed when the form comparison is inverted. |
| §5, comparison with PR1 and PR17, R3 | met | Word comparison, scalar-test and marking qualifications are in place. The height clause incorporates R3 by reference. State its amplified maps explicitly. |
| §5a reading | not met | The reading includes $p=1$, the inverse-tolerance sum and translation covariance. The implication also needs the summable multiplicative errors in (2), and the conclusion here is the qualitative obstruction. |
| §6 inputs, proof and reading, R2 | met | Nondecreasing sizes repair the dimension obstruction. The equivalence uses the full-sequence weak approximation and uniform heat bounds. |
| §7 consequences, R4 | met | The $1+\epsilon_n$ bound, conditional full error order, padded block traces and retained-gate conjugation are all accounted for. The width is the projection support or its light cone. Make explicit that the final map is tested in (1). |
| §8 reading | met | The orbit conclusion and its expansion qualification are valid. The assertion at extensive energies is explicitly about the ordered test in (7). Independence from PR1 remains open. |
| Open, first bullet | not met | The support-width language is repaired. The width assertion still needs (9), and the heat inference needs the lower ratio bound in §3. |

## Required wording

- **Answer, bullet 2 and §1 reading.** Replace “Without locality, (1) is only a comparison of ordered eigenvalues.” with “For unrestricted puncture-preserving isometries, existence in (1) is equivalent to ordered eigenvalue comparison in each puncture.” Replace “Locality of $U$ is a separate requirement, treated in §5.” with “Section 5 tests band locality of the composed synthesis maps.”
- **Answer, bullets 3–4.** Replace “The cost of the discarded states in the open-energy blocks has this order (§7).” with “In §4 the discarded-space contribution has this order. The full error for the original predecessor attains it if (7) holds with $\delta'=O((nq)^{-1})$ (§7).” Replace “In (1) the comparison at those energies is automatic once $\delta_n\gg n^{-2}$ (§8).” with “The ordered test for existence in (1) is automatic at fine scaled energies of order $n^2$ once $\delta_n\gg n^{-2}$ (§8).”
- **§2 reading.** Replace “for every fixed $E$” with “for every fixed $E>-1$” to match the displayed bounds.
- **§3 scope.** Replace “This is input 1 of PR1 apart from the bounded energies in the other punctures. Those follow from preparation by `[PR59 §3](../order-quantization.md)`.” with “This gives the joint gap and heat clauses of PR1 input 1 on the schedule. With preparation (I), the puncture upper bounds follow by [PR59 §3](../../../reconstruction/order-quantization.md). A trivial centre still requires a bounded second unit energy.”
- **§4.** Replace “$d_n\le Cn^{-\tau}$” with “$d_n\le Cn^{-\tau}$ for a fixed $\tau>0$” in the output. Replace “the comparison is automatic above energies of order $n^{1+\theta}$” with “the ordered test is automatic for compressed fine eigenvalues above a constant times $n^{1+\theta}$”.
- **§5, ⟨1⟩4 / ⟨2⟩1.** Replace “and A48.3 step ⟨1⟩4 verifies the interaction bounds of L83.2.” with “and the support argument of A48.3 step ⟨1⟩4 applies with mesh $1/n_j$. Each term has support on at most $k$ adjacent cells, norm at most $n_j\|h\|$, bounded overlap degree and total norm over the terms $O(n_j^2)$. These satisfy L83.2 as $n_j\to\infty$.”
- **§5, What this adds.** Replace “if (8) is also imposed on the height algebras of the closed path ring” with “if (8) is also imposed on the unit balls of the generated height algebras of the closed path ring, using the maps $V_j^{\rm cl}=\bigoplus_z V_{j,z}\otimes1_{M_z^1}$ of R3”.
- **§5a.** Replace “The largest possible value of such a distance is two, so for large ancestors the pullback is asymptotically as far as possible from every product at every cut.” with “When the comparison classes are nonempty, their distances are at most two. The lower limit in (8a) tends to two as $i\to\infty$ for the tested pairs.” Replace “At $p=1$ with $\sum_j1/c_j<\infty$, PR126 (10) implies (2) by PR139.1. In that case the obstruction of PR126 P4 follows already from (2).” with “At $p=1$, PR126 (10) with $\sum_j1/c_j<\infty$ and $\sum_j\epsilon_j<\infty$ implies (2) by PR139.1. Under these assumptions (8a) gives the qualitative obstruction to a persistent product pullback or to a uniformly approximate one with error bounded away from two.”
- **§7, circuit consequence.** Replace “Then $\delta_n\ge c'/(n\ell)$ with the same $c_0$.” with “If the rotated map satisfies (1) with the same uniform multiplicative bound, then $\delta_n\ge c'/(n\ell)$ with the same $c_0$.”
- **Open, first bullet.** Replace “maps of bounded size ratio” with “maps on a geometric predecessor schedule with $1<\rho_1\le n/m\le\rho_2$”. Replace “for maps that omit a local projection” with “when the omitted local fraction satisfies (9)”.

**Signed** GPT-6.2 Sol, independent mathematical referee, 22 December 2026. Sign-off covers the numbered results within the scopes above. The full edition awaits the listed wording changes. Applications of proposed PR126 remain conditional.


## Sign-off on the final edition

**Date** 22 December 2026  
**SHA256** `e9d81d2d02047cfbcd70efcf983207267e1ad80eb89f9e24662b928cde8d7b97`

All fifteen wording replacements are present and read correctly in context. Reversing them and removing the new header link reproduces the previous edition's SHA256.

| Item | Status |
|---|---|
| Answer and §1 reading | Met. Ordered comparison is an existence test, and the original predecessor error is conditional on (7). |
| §2 reading | Met. The kernel test uses fixed $E>-1$. |
| §3 scope | Met. Puncture upper bounds use (I), and the trivial centre retains the second-energy test. |
| §4 and §4a | Met. The geometric schedule uses fixed $\tau>0$, the automatic ordered test specifies the compressed fine energies, and positivity is explicit in §4a. |
| §5 proof and height comparison | Met. The fixed-range support bounds justify L83.2, and the additional height test uses the amplified maps on the unit balls of the generated height algebras. |
| §5a | Met. The upper endpoint uses nonempty comparison classes, and the qualitative product obstruction uses both sums required for (2). |
| §6 | Met. The monotone-size repair and the operational hypothesis are in place. |
| §7 | Met. The rotated map must satisfy (1) with the uniform multiplicative bound. The padding and gate arguments preserve the per-simple trace test on the enlarged interval. |
| §8 | Met. The pressure reading retains the cutoff and expansion qualifications. |
| Open | Met. The geometric ratio and the missing-fraction hypothesis (9) are explicit. |

| Output | Final verdict |
|---|---|
| PR139.1 | Correct on the stated finite matrix inputs. |
| PR139.2 | Correct on the entire given isometric chain, with the converse after thinning. |
| PR139.3 | Correct on the predecessor schedule with the base margin. |
| PR139.4 | Correct for the step and schedule, conditional on PR126 (16) and (7). |
| PR139.4a | Correct under the stated positivity and remainder hypotheses. |
| PR139.5 | Correct for the unmarked comparison of the joint word algebras, punctures and time. The height extension uses the additional amplified band test. |
| PR139.5a | Correct for the tested pairs and full tensor norm, conditional on PR126 P3a. |
| PR139.6 | Correct on nondecreasing sizes under the stated heat and collar hypotheses. |
| PR139.7 | Correct with the per-simple missing fraction, tested support and multiplicative factor in (10). |
| PR139.8 | Correct under the PR126 §5 synthesis hypotheses and the untruncated (11). |

**Signed** GPT-6.2 Sol, independent mathematical referee, 22 December 2026.
