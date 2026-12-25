# Batch T2 · The universal local transfer and the construction through the centre

Reader: Claude Opus 5.6, 25 December 2026. Slots 01a, 01b, 09a, 09b, all read in full. Records: [01a](01a.md), [01b](01b.md), [09a](09a.md), [09b](09b.md). Nothing here is a verdict.

**No draft constructs a passing rule. PR151 stays open.** What the batch gives is a much sharper map of where a passing rule cannot be, a better test for one, and one new constructive mechanism.

## Ranked results

### GOLD (crux survived my check, if review agrees the handoff changes)
1. **09a Lemma 1 and Theorem 5.** With past heat and a unit gap Δ at one size, charges with levels ≤ Δ−ε, or one access on an exact half, for a sufficient set force a joint gap. Replaces ½Δ−ε, arcs below half and a window of unit gaps in PR165 and PR180. Conditional.
2. **01a Outputs 3–5 and 7**, with 01b M10–M11. Any positive self-turned rule fails if its compression to the letters outside a proper fusion subcategory costs a factor 24 per edge. Signs, heat and backgrounds are arbitrary. A passing rule must meet the opposite bound at every block length. Unconditional.
3. **01b M15–M16.** Under bounded heat, evolved neutral operations have local lifts on all punctures at once, and charged endpoints from the unit space have local lifts with adjoints. Extends PR175. Conditional on a supplied face.
4. **01b M7–M8.** Heat and a joint gap at one size make every charge accessible from every arc, uniformly. With PR180 this turns a sufficient test into an equivalence at late sizes. Conditional.

### SILVER
5. **09b M1–M4 with M1a.** Multiplication of faces, transposition, S-matrix deficit, and one passing product from faces that each remove some charges. Conditional, but the best constructive idea here.
6. 09b M13–M16. Failure of braided faces with a protected charge, classification of persistent charged zeros, finite criterion for words.
7. 09a Theorems 10–11 and 01b M12–M14.1. Exact modular averages on arcs, and pressure at all block lengths, can both hold while the joint test fails. Unconditional.
8. 09a Lemmas 2–4, Theorem 12. Comparison of nearby circumferences, transport of the zero algebra.
9. 01b M17–M20. Arbitrarily many independent local outputs, finite selection of the operations.
10. 01b M9. Every nonzero self-turned positive face has nonzero transfers, with a bound. Unconditional.
11. 09a Lemma 6, Corollary 7, Theorem 8, Lemma 9 and 09b M6–M8. Chiral axes suffice. Charged endpoints under descent.
12. 09b M2, M2b. Heat from one chiral column with threshold 2.
13. 01b M1–M6. Product tests for joint functionals, one-scale strip estimates.
14. 09b M9–M12. Moving witnesses with two traces, with the caveat below.
15. 01a Outputs 1, 2 and 6. Relative edge norms, charges trivial on a subcategory, exact splittings of a collapsing loop family.

## Answers to the coordinator's questions

**1. Where a passing face cannot be.** Let h be the transfer norm per edge. For *any* proper fusion subcategory 𝓑 of the given 𝒞 (an auxiliary choice, with multiples of the unit always allowed), split u^r = v ⊕ w with v in 𝓑. If the all-w compression has norm per block edge ≤ h/24 at late orbit sizes, for one r, the test fails. Excluded in particular:
- a relative neighbourhood of every face supported on 𝓑 letters with nonzero transfer, with increments of any sign and singular backgrounds. For unit letters an explicit ball of radius b⁰/626 in norm (01b M11);
- all of PR171 (W), and small perturbations of the whole PR177 PW6 path;
- any rule whose exact block at some scale enters these sets;
- on modular input, any product of rules that all protect one charge a (09b M13).

What is left. A passing rule carries order-one weight on non-𝓑 letters at *every* scale and for *every* 𝓑, with free-energy cost at most 4 log 24 per block, uniformly in r. This is necessary and far from sufficient. Static criteria do not select either (item 7).

**2. The explicit family of 01a.** F(a) = vacancy + hopping of w + pair creation + a dense term, on u = 1 ⊕ w, with w all nonunit simples and their duals. It uses only planar cups and the crossing eigenvalues t_{pi}, no braiding of 𝒞. It is a dilute gas of loops. An unwanted charge separates from the vacuum only by a loop winding round the space circle, of probability about a^{2n} per time slice. So the joint gap is exponentially small and the ratio fails. It is chosen inside the contracting set. The formula names the missing estimate: at time comparable to n, a winding loop must have probability bounded below at every scale, with bounded heat. No draft proves that for larger a.

**3. The threshold.** Exact statement in the 09a record. The crux is dimension-free and short: put one projection on both halves of the ring, estimate the compressed positive map by its diagonal corners, which are neutral, and use equal probabilities on the two halves. Overlap ≥ (v−b)/(1−b+2v) > 0 exactly when e < Δ. I checked every line and found no gap. 04b reaches the same threshold by another route.

**4. Modular data.** 09a's cancellation and 09b's multiplication are compatible. The former concerns arc distributions at equal time and leaves the sector traces W unchanged. The latter multiplies W. The constructive use is 09b M3: the identity W = S*PS turns a light chiral charge on a long ring into an upper bound below one for a whole row of W. 09a Lemma 14 gives the matching test on one face through two braided closures. The lesson is that S must be applied to *propagated, whole-ring* data.

**5. Draft 01b.** Complete through M20, contrary to its status. Three studies in one: access and preparation at a finite witness, no-go and warnings, local lifts. It was auditing M19 when cut off. Only the closing section is missing.

**6. Best current candidate mechanism.** Unproved. On each modular factor of the centre, do not look for one face that passes. Look for a finite list of faces, each with controlled chiral axes (09b (5)). For every nonunit a and every late size, some member should let one chiral charge x with nontrivial monodromy with a keep a fixed fraction of the unit trace on a longer ring (09b (7)). The product then passes, and PR163 descends it to 𝒞. The physical content of (7) is that loops detecting a wind at every scale. A dilute or dense loop face on arbitrary letters at order-one coupling, as in 01a §6, is the natural place to try to prove it. What is missing is a scale-uniform lower bound for winding (a crossing estimate) *together with* the axis bounds. No draft has any argument for this. By the no-go the coupling cannot be small, and by PR177 continuity in the coupling will not supply it.

## Twins and neighbours
- **01a and 01b** agree on the no-go. The same inequality |h − h₀| ≤ h₁ and nearly equal constants (24 against 1/b ≈ 21 for the blocking bound). 01a is broader (all 𝓑) and exhibits the low states. 01b's proof for unit letters goes through confinement of twisted charges.
- **01a, 01b, 09b** and, by its introduction, **04b B13** each extend PR171. Four separate arguments, one conclusion. 09b M13 and 01a coincide in range on modular input.
- **01b and 09a** found the same decoupled cup dressing independently.
- **09a Theorem 5 and 01b M7–M8** are converse to each other.
- **01b M7** and the coordinator's CA1–CA3 have the same content by different proofs.

## Conflicts
No contradiction between drafts. One tension: 09b presents M11–M12 as its strongest result, but the bound L_n(n) ≤ 9/8 is impossible in any limit whose square matrix factorises, since then L = √D q ≥ √2 (its own M2a). I would not pursue the 9/8 route before showing its hypotheses can be met. The version (5) with (7) does not have this defect on its face.

## Ideas to carry across the batch
- Measure on both halves before taking powers (09a).
- Square a charged correlation through the doubled transfer, and separate channels with Σ_v B_v ⊗ B̄_v (01b).
- Entropy sum rule: a missing charge on one pair of windows costs order on the other (01b).
- Combine partial successes by multiplication, not by compactness (09b).
- The dressed trivial rule as a standard check: a proposed criterion that it satisfies cannot select a vacuum (01b, 09a).

## Proposed review order
1. 09a §§1–4, together with 04b B1–B7. Attack Lemma 1 ⟨1⟩1 and Lemma 2 ⟨1⟩3–4.
2. 01a §§1–5 and 7, merged with 01b M9–M11 and compared with 04b B13. Attack Output 3 ⟨1⟩3–4.
3. 09b M1–M4 with M1a. Attack the reflected seam and tensorator.
4. 01b M15–M16. Attack formula (19) and LM1 on the doubled system.
5. 01b M1–M8 against CA1–CA3. Attack M2 ⟨1⟩3 and M4 (use of PR166 Lemma S and PR181 AT8 at one scale).
6. 09b M13–M16, 09a §§5–9, 01b M12–M14.1 and M17–M20.
7. 09b M9–M12 and 01a §6.

## What I did not check
Imports were read in the register and, for PR151, PR171 TW2, PR51, PR137.3 and PR175, in the cited sections. I did not open PR166 Lemma S, PR167.1, PR169 Lemma 3, PR180.3.1 or PR164 T1 themselves. 09b M15 and 01a §6.2–6.3 were followed without recomputing every estimate. Of 04b I read only the introduction, B1 and the session summary.
