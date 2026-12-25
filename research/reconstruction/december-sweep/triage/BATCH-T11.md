# Batch T11 · stress from a local stretch, and four reflections in the plane

Reader: Claude Opus 5.6, 25 December 2026. Drafts 14a, 14b and 29, all read in full. These are first readings. Nothing here is accepted. I found no fatal error in any of the three. Records: `14a.md`, `14b.md`, `29.md` in this folder.

## The most important thing

The three drafts fit together. From bounded heat alone, 29 gives the four reflections, speed one and the exact r⁻⁴ law of the stretch **on the plane**. 14b carries the wave law from the plane to the ring, and so gets a local field with zero mode D/2π. 14a gives its normalisation κ = π(c₊+c₋)/12 from two readings of the torus. What remains supplied is a scalar saturation test, a mode bound, the state of the unit vacuum and, for 14a, more. No existence of a face is claimed.

## Ranked list

"Heat" means bounded heat on one doubling orbit for a supplied self-turned face. Every row is for an arbitrary nontrivial unitary fusion category.

| Rank | Result | Grade | Hypotheses |
|---|---|---|---|
| 1 | 29 Lemma 4, Theorem 5. Neutral marks on o(L) cells are classical, and every lattice plane state has all four reflections | GOLD | Heat |
| 2 | 29 Theorem 13. Turn-odd pairs are bounded by C c₁r⁻⁴ and converge to β cos 4φ/r⁴, β ≥ 0 | GOLD | Heat |
| 3 | 29 Theorem 7. Speed one on the plane for interval operations at every scale r = o(L) | GOLD | Heat |
| 4 | 14b J–M, R. Full unit-space wave law, locality and β > 0 for an explicit local coupon | GOLD, conditional | Heat, simple separating unit vacuum with a positive excitation, (9), (11) |
| 5 | 14a Prop. 2, Theorems 4, 11, 12. Two-reading identity, sum rule, exact vacuum waves, κ = π(c₊+c₋)/12 | GOLD, conditional | (R), (S), mode bound, (U), low-harmonic tests |
| 6 | 29 Theorem 11. Finitely many midpoint harmonics on one orbit control all separated scales on the circle | GOLD as a reduction | Heat. The test is open |
| 7 | 14b E. A bounded local operation that moves rigidly and is not stationary has speed exactly one | SILVER, top | Heat |
| 8 | 29 Lemma 1. Local trace of four copies bounds the operator on every larger ring | SILVER, top | Heat |
| 9 | 14b N. Fixed coupons have scalar limits | SILVER | Heat, simple separating unit vacuum. Largely covered by 1 |
| 10 | 14a Theorem 8, Prop. 13. Local unit action from one Gram equality | SILVER | as 5 |
| 11 | 14b G–I. Locality of the unbounded stretch by off-centre reflections | SILVER | Heat, (9), (11), simple separating unit vacuum |
| 12 | 14b A–C. One zero-momentum number controls every DP9 deficit | SILVER | Heat, F > 0 |
| 13 | 29 Lemma 8, Theorem 12. Four reflections for longer words and for normalised point marks | SILVER | Heat |
| 14 | 14a Prop. 9. Only log²n energies and log³n momenta are tested | SILVER | as 5 |

ORE: 29 Theorem 9 and Corollary 10, 14b D.

## The five questions

**1. Is there a stress field for an arbitrary category?** Yes, conditionally, in both. The operator comes from the transfer alone: n Σ_x f(x/n)K_x with K = F^{−1/2}GF^{−1/2} and G turn-odd (14a), or a fixed four-face average of it (14b).

| Property | 14a | 14b |
|---|---|---|
| Limit of the modes | assumed in (R) | derived along an ultrafilter from (9), (11) |
| Zero mode is the generator, all punctures | from the Gram equality (S) | from the three-scalar test (9) |
| Locality (unit puncture only) | Theorem 8, with preparation and a finite momentum slope | G–I, with a separating unit vacuum |
| Frequency law | vacuum waves first, then all unit entries by locality | all unit entries, by transport from the plane |
| Virasoro families, positivity | by PR149 CR4 and PR4 | by PR4, once the first harmonics kill the vacuum |
| Central term | κ = π(c₊+c₋)/12, and ‖E_mΩ‖²+‖E_{−m}Ω‖² = (κ/π)(m³−m) | nonzero, value not computed |

The saturation tests, the mode bounds and the convergent marked record are known for **no** face with a nontrivial limit. Heat is known for contracting faces, and draft 02a claims a decoupled critical one. κ_n is identified with a stress two-point function only in the limit.

**2. Do the twins agree?** Yes, no contradiction. (S) and (9) are the same idea, and (Q) and (11) are the same bound. The mechanisms for speed one are independent. 14b has fewer hypotheses and a stronger wave law. 14a has the constant, the sum rule and weaker finite tests, and avoids PR169. One harmless slip: 14b C ⟨1⟩3 has 4∫y dμ where 2∫y dμ is correct.

**3. What do four reflections give that two do not?**
- The cone |P| ≤ H and commutation at unit speed on the plane.
- Rigidity: a bounded turn-even pair function on the punctured torus is constant.
- Decay exactly r⁻⁴ with angular dependence cos 4φ for a turn-odd mark. This includes dilation covariance of **that one pair function**.
- Monotone ratios on the axes and diagonals, whose limits σ ≤ σ′ give β = 12(σ′−σ)/π.

There is no rotation covariance of the state and no dilation covariance of general marks. Nothing is unconditional for every strict face. Heat is needed throughout, and with heat the plane statements need nothing else. β = 0 is not excluded. On the circle the half translation still hides two signs.

**4. What were the cut-off provers doing?**
- **14b** had finished its main statement R. It was testing whether a bound on the spatially uniform stretch on thin rectangles controls every harmonic, which would replace (11). Resume from 29 Theorem 11 and the reduction in question 5, not from scratch.
- **29** had finished Theorem 13. It was still looking for the circle bound: E_M in (9), or the list in (14), from heat. Resume at (14) with |k| ≤ k₀, and leave the row-sum route.

**5. The next assignment.** *Reduce the stress theorem to finitely many numbers, then bound them.* Let X be the turn-odd block mark of draft 29, b₀ its insertion at a cut, and M_k = N Σ_x e^{2πikx/N}b₀(x) its modes on the ring of N block positions (constants are not tracked). First check this step, which I derived while reading and nobody has reviewed. Theorem 11 step 2 of 29 gives ‖T^{2m}b₀T^{2m}‖ ≤ K√P/m² on every ring N ≥ 8m, so ‖T^{2m}M_kT^{2m}‖ ≤ K√P N²/m² uniformly in k. The choice m ≈ cN/R then gives ‖P(R)M_kP(R)‖ ≤ K√P R² on all punctures. This is hypothesis (11) of 14b and (Q) of 14a, for the block mark. Consequently the uniform mode bound in both drafts would follow if the numbers m³C^{(m)}_{m/2}(2πk/m), |k| ≤ k₀, are bounded along one orbit. The number at k = 0 is, up to constants, the square norm of the uniform stretch, which the saturation test already bounds. The remaining problem is to bound the harmonics 1 ≤ |k| ≤ k₀ by the uniform one. The natural tool is the exact identity (6) of 14a at finite size and aspect one. In it every harmonic m ≥ 2 enters with a positive sign, against the zeroth and first harmonics and terms of the turned reading, one of which is a zero mode. The points to settle are the first harmonic, and the turned term at high spatial harmonic, perhaps by the "new maximum" argument of 29. Success would leave a local stress on the unit puncture resting on heat, the scalar test and a simple separating unit vacuum.

A second, shorter lead: 29 Theorem 7 gives commutation at slope one on the plane, and 14b §J says the plane state is faithful on short-arc ring algebras. Together they may give slope one on the ring without the arguments of 13a and 13b. The time window of the PR169 map and the matching of the two plane constructions have to be checked.

## Speed one and the turned cone

- **14a** proves speed one for the vacuum stress waves. It imports neither speed one nor (TC). It assumes |ℓ| ≤ C*(1+e+e′) with any C*. Draft 28 claims such a momentum bound and could supply it.
- **14b** needs neither. It uses PR175's slope up to 1.783 only.
- **29** proves speed one on the plane from heat. It says nothing about the ring.

None of the three depends on drafts 12, 13 or 28.

## Conflicts

None inside the batch. None found with PR171, PR177, PR159, PR160, PR153–PR155 or PR140: every result is about a supplied face, and the stress statements use marks, not closed traces alone. Bounded marks on o(L) cells becoming scalar (29, 14b N) means that any draft relying on nontrivial limits of coupons on o(n) cells with bounded norm should be checked against it.

## Fool's gold watch

- (S)/(9) is a strong hypothesis. It says the uniform anisotropy derivative **is** the generator in the limit. It is a scalar test, not a derivation.
- β cos 4φ/r⁴ holds with β = 0 for massive faces. It is not evidence of criticality without β > 0.
- 14b's filter test W_n = O(n⁻²) should be expected to fail for generic faces.
- All locality statements are neutral and, on the ring, on the unit puncture.

## Proposed review order

1. 29: Lemmas 1, 2, 4, Theorem 5, Theorem 13, then Theorem 7. Fewest hypotheses, and it would retire PR182 DL0–DL4 and the needed part of PR179.
2. 14b E and A–C, short and separate.
3. 14a Prop. 2, Prop. 3, Theorems 4, 11, 12.
4. 29 Theorem 11, with the reduction in question 5.
5. 14b G–M, O and R, with 29 in place of N and P where possible. Attack L ⟨1⟩2–4 first.
6. 14a Lemma 7, Theorem 8, Prop. 13, then a merged statement.

## What I did not check

Line-by-line estimates in 14a Lemma 7 and Prop. 9, in 14b L and in 29 Lemma 8 and Theorems 9 and 12. I checked imports against the register rows and the cited sections of PR149 CR4, PR166 DP9–DP10, PR169 TC10, PR175 LM4 and the PR179 review. I did not re-read PR4 Q2–Q4, PR166 Lemma R or PR160 B. I used no triage record from another batch. A header of the record for 28 was printed once by accident, and its content was not read.
