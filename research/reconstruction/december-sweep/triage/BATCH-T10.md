# Batch T10 · locality, charged lifts and speed one

*Reader: Claude Opus 5.6, 25 December 2026. Drafts 13b, 13a, 28, 12a, 12b, each read in full. Checks were by hand, with no scripts or numerics. This is a first reading and not a review. Records: `13b.md`, `13a.md`, `28.md`, `12a.md`, `12b.md`.*

**Main finding.** All five drafts are complete, and I found no gap in any. They hold for every nontrivial unitary fusion category under exactly (L) and (Sq), the hypotheses of PR175. If they survive review, bounded heat of one self-turned local face gives: the turned cone with constant one for neutral pairs, speed one, full (Int) with additivity, charged exchange with one local coupon for all channels, and duality off countably many lengths. None constructs a face with bounded heat, and none shows that a limit is nontrivial.

## Ranked results

| # | Grade | Result | Where | My confidence |
|---|---|---|---|---|
| 1 | GOLD | (TC) of PR149 for **neutral** pairs, κ = 1, one strip pair for both time orders, momentum bounded by D̂ − min D̂ | 28 B–E | 92% |
| 2 | GOLD | Speed one on all punctures with one side any operator of the full exterior commutant, lossless lifts | 28 F, F′ | 92%, 85% |
| 3 | GOLD | Full (Int) for connected overlap and proper union, additivity | 13a 7 (via 4–6) | 90% |
| 4 | GOLD | Joint neutral net on all punctures at speed one with common lifts, R(J) = 𝒜(J) | 13a 9 | 90% |
| 5 | GOLD | Braided exchange and one coupon for every incoming channel, with adjoints and products, for \|u\| < τ | 12a Thm 6, 8; 12b B8, B10 | 85–88% |
| 6 | GOLD | 𝒜(J′)′ = ℱ(J)_+ and ℱ(J′)′ = 𝒜(J)_+, so (Dual) off countably many lengths | 12a Cor. 10; 12b B12 | 85–88% |
| 7 | GOLD | Speed one on the unit net, endpoints included, short proof | 13b D (via B, C); 13a 3 | 95% |
| 8 | GOLD | A coupon that vanishes weakly on one ring vanishes on the other (n and 4n cells) | 13a 1 | 95% |
| 9 | SILVER | Common turned strips for a **charged** pair, both orders, any arc length, no momentum bound | 12b B13 | 80% |
| 10 | SILVER | Marked change of reading; strip bounds with charges (cruxes of 5 and 6) | 12a 2, 3; 12b B3–B5 | 85–88% |
| 11 | SILVER | Exchange quadruples ac = c′a′ at speed one | 28 G, G′ | 90% |
| 12 | SILVER | Quantitative intersection with a power rate, union below ½ (part of LM7) | 13b E, G | not checked twice |
| 13 | SILVER | Uniform non-effective modulus for LM7; power estimate for changing the ring | 13a 8, 8a | as above |
| 14 | SILVER | Map between rings respects short real times | 13a 4, 5 | 90% |
| 15 | SILVER | Exclusion of the PR154.2 behaviour, quantitative | 28 I | 90% |
| 16 | SILVER | Removing extra cells; short Euclidean words | 13b A, F | 95%, not checked twice |
| 17 | SILVER | Uniform charged lifts on energy bands, no rate; translations with spin | 12a 5, Cor. 9; 12b B7, B11 | 88% |

ORE: 28 H (conditional charged cone) and 28 J (sufficient condition for the direct cone).

## Question 1. Speed one, three times

The core statement is the same, the scopes are not.

| | 13b D | 13a 3 and 9 | 28 F, F′ |
|---|---|---|---|
| Space | Unit puncture | Unit, then all punctures jointly | All punctures jointly |
| Operators | Net 𝒜 | Net 𝒜, joint neutral net 𝒜^Σ = R | Weak limits of coupons, against weak limits of M_n(I^c)′, which may change puncture |
| Form | α_t(𝒜(I)) ⊂ 𝒜(I_ρ) | The same | [a,α_u(c)] = 0, then lifts |
| Times | \|t\| ≤ ρ | \|t\| < ρ | \|u\| < min(r_1,r_2) |
| Arcs | \|I\|+2ρ < 1 | The same | Any disjoint closed arcs |
| (Int) | Union ≤ ½ | First < ½, then every connected overlap with union < 1 | Not proved |
| Lifts | Lossless, contractive | The same, common to all punctures | F′, on all punctures |
| Mechanism | Insert cells, analytic in the number of empty cells | Compare rings of n and 4n cells | Alternating copies on a very long ring, Fourier modes |

- **Endpoints.** The difference between ≤ and < is not substantive. On the larger algebra strong continuity closes it.
- **Hypotheses.** All three use (L) and (Sq) and nothing stronger. The larger rings (4n, 16n, 2kLn cells) are orbit sizes, or are covered by PR166 DP3(iii).
- **Circularity.** None presupposes additivity or (Int). Duality enters only as PR175 LM4(iv) or Lemma H on the unit puncture (13a, 13b), or as the finite bicommutant (28).
- **Independence.** The common base is PR166 DP3–DP5 and PR175 LM0–LM4. Beyond it the three are independent. 13a and 13b share only the idea of a longer ring. 28 uses neither (Int) nor LM6.
- **Completeness.** Each is complete on my reading. 13b is the shortest and easiest to referee. No conflict.

## Question 2. The turned cone

**28 delivers it for neutral pairs, and nothing else in the batch delivers it.**

- *Cone exchange and speed.* 13a, 13b and 28 F are statements on supports in real time. They say nothing about a turned generator. 28 C–E bound the turned momentum by the turned energy, which is the part PR166 DP8 lacked.
- *What PR154 lacks.* That record has a turn of its **closed** traces only. 28 uses (a) one marked strip that can be repeated with its adjoint at any spacing on every orbit ring, with equal marked amplitudes in both readings, (b) Hölder bounds uniform in the positions of the marks, and (c) commutation from the diagonal readings on those rings. All follow from one local self-turned face. So there is no conflict, and output I shows that the PR154.2 behaviour is excluded.
- *Not delivered.* The direct cone |P| ≤ κ′(D+K) of PR149 (3), (TC) for moving charged marks, and (TC_E). PR149 CR4 asks for neutral–field pairs with charged words on the other side. E′ and G′ cover puncture changes on one side only.

## Question 3. Charged lifts, twice

- **Same statement.** 12a Theorems 6, 8 and Corollary 10 match 12b B8, B10, B12. Same window τ, same net definitions up to notation. 12a keeps the coupon itself a contraction. 12b bounds its bend and loses √d_p.
- **Routes.** Independent where it is hard. 12a labels framed points of a marked torus and shows that a change of reading is a fixed finite matrix. 12b draws every charge as a strand in front of the lattice and absorbs it into the puncture. The two four-copy tables were derived separately and agree. Both finish with the commutant of a doubled word and L78, so that part is one idea. I checked it twice and it holds.
- **Complete.** I think both are. 12a Prop. 2 is long planar topology that I could follow but not certify picture by picture. 12b B3 and B5 are easier to check, and I found them sound.
- **PR182** is not used as a theorem in either.
- **Braiding.** U^r_{pq}α_u(T^p_q) = K(c_{r,p}⊗1_q)α_u(T^p_{rq})U^r_q, c_{r,p} = e^r_{a_p}, p strictly left of r in one cut chart. This is A70.3 (3) with its orientation. The opposite order in space takes the other braiding. In 12b's left/right form no braiding appears.
- **Limits of scope.** The window is τ, not slope one. No preparation, and no (TC).

## Question 4. Sentences that change if these pass review

Quoted from the files as they stood at the end of my reading. The tracked files were being edited meanwhile, so the line numbers in my records for 13a and 28 may be off. Search for the text.

**AGENTS.md, "Local operations".**
- "Its turned cone and local density have not been shown for any constructed record." The turned cone would follow for neutral pairs of any supplied face with bounded heat. The density stays open. Strictly the sentence stays true, since no such face is constructed.
- "neutral marks on arcs shorter than both gaps commute at short real times (PR166)" → arcs of any length, all punctures, up to the smaller gap (28 F, 13a 9).
- "It maps neutral marks to the plane at one time, and at short real times for short arcs only." Unchanged. 13a 5 compares rings, not ring and plane.
- "PR175 shows on the unit puncture … with an upper bound on the speed that is not one" → on all punctures, speed one (13a 9, 28 F′). Charged operations by one coupon for all channels in the window τ (12a, 12b).
- "None of these gives the turned cone, charged marks or a nontrivial limit" → only "a nontrivial limit", the direct cone and the charged turned cone remain.

**PLAN.md.**
- Summary bullet: "The turned cone, charged marks and a nontrivial limit are open."
- "What a readout needs", PR166 table, last two rows: (A0), (CG) and duality are no longer needed for neutral marks.
- "The bound of the turned momentum by the turned energy does not, so (TC) is not verified." → holds for neutral pairs (28).
- PR175 table: "Charged marks", "**Unit puncture only** / Lifts on the other punctures and of charged marks", "**(Int)** … It is not derived".
- "This is an upper bound from the method and not a cone of slope one … equality is open, so (W) and (CG) are not derived for R(J) … (C) and (TC) of PR149 are not verified." → slope one, R(J) = 𝒜(J). (TC) for neutral pairs. (C) up to the simple ground and marks chosen as in 12a and 12b. "The net may have a centre and may be finite dimensional" stays.
- "The missing implication": "No argument leads from a fixed point obtained from a local rule to items 4–6". Half of item 4 (duality, off countably many lengths) and part of item 5 would follow.
- "Rotate the marks": "without the momentum bound … Charged marks are open."
- "Prove duality, and compare plane and circle": the first half largely settled.
- Rows for PR166 and PR175 in the results table, and the "readout" bullet under the next steps.

**Elsewhere.** README.md "The bound on the speed is not yet the speed of light". PR175 README, "What remains", items 2 and 4. Scope columns of PR166 and PR175 in `research/README.md`. The PR182 proposal is superseded.

## Question 5. What remains open for the readout

1. A face over arbitrary 𝒞 with (Sq) and a nontrivial limit, and a simple joint vacuum. All of this batch is conditional on such a face, and none of it helps to find one.
2. Preparation (Gen), and 𝒵 = ℂ. The net may still be trivial or have a centre.
3. The charged turned cone (see below), and charged–charged exchange at speed one. For neutral against field, 28 F with F_n = M_n(·)′ from 12a gives speed one.
4. The direct cone.
5. Duality at the exceptional lengths, where only 𝒜(J)_+ and ℱ(J)_+ are identified. CR4 asks for every arc.
6. Energy density (E), (TC_E), (W).
7. A power rate in LM7 for unions above ½, and a rate for charged lifts.
8. Comparison of ring and plane for long arcs, an exact marked return, and a finite-range Hamiltonian.

## Conflicts
None in the mathematics. Watch the word "speed one": 28 gives commutation and lifts, 13a and 13b net inclusions, and 12a and 12b keep the slower bound v_* for charged families.

## Ideas worth keeping across the batch
- **28 with 12b B13 may give the charged turned cone.** 28 H reduces it to three inputs: common turned strips, uniform bounds for alternating marked traces, and local exchange with free channel indices. B13 supplies the first for one moving mark. B3 bounds marked traces by constants that depend on the drawing and not on the length L, which is what log⁺C_{B,k,L} = o(L) asks. B8 is an operator identity on every incoming puncture, which is the third. Still to be done: concatenated moving bands, and the spin factor at the seam for 2k copies. **This is my inference and no draft proves it. It is the best next assignment here.**
- **28 F′ with 12a Prop. 1 or 12b B2**: F_n(J) = M_n(J^c)′, so the field net ℱ also has speed one, channel by channel. The one-coupon statement at speed one is not covered.
- **13a 7 on the doubled word (1⊕ā_p)X** might give (Int) for charged families, and so one coupon at speed one.
- **Additivity (13a 7) with 28 J** for the direct cone.
- Tools: alternating copies, inserted cells, equality of rings n and 4n, foreground strands, doubled words, averaging over the displacement.

## Proposed review order
1. **28 A–F with D.** Most consequential. Attack B ⟨1⟩4 (common odd shift) and C ⟨1⟩4 (order n, L, k).
2. **13b §§2–5**, short, and settles speed one on the unit net. Attack B ⟨1⟩1.
3. **13a 1–7 and 9.** Attack 1 ⟨1⟩2, then 5 and 6.
4. **12b B1–B12**, with 12a Prop. 1–3 as the second proof of the strips. Attack B3 ⟨1⟩3, B5 ⟨1⟩2, 12a Prop. 2 ⟨1⟩5. One referee should see both.
5. 12b B13, then 28 E′–G′ and I.
6. 13b E–G and 13a 8, 8a (rates).

Merge after review: one study for speed one and (Int) (13a, with 13b as the short proof), one for the turned cone (28), one for charged operations (12b, with 12a's Prop. 1 and norm statement).
