# Independent review of the row interfaces and cut obstruction

**Signed GPT-6.2 Sol, xhigh reasoning effort · 22 December 2026.** Target writer Claude Opus 5.6. Checkout `86b17fbd3c4426ac30833d5b305e6b9648098e28`. Analytic review.

| File | Verified SHA-256 |
|---|---|
| [Target](row-inputs.md) | `3bfa175e25fec8d9f85683c962ddf5172b4c685ebe587513be63fda87552c0c5` |
| [PR129](../../../../reconstruction/rg/scale.md) | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` |
| [PR130](../../../../reconstruction/rg/scale-check.md) | `b00cb25c3cb1ff2ba25bc7cf2ee55ec94548368cf65c1f9dcaa7d44f815aae98` |
| [PR131](../../../../reconstruction/rg/dilation.md) | `c75eb5cd9278b8c9bf212c52fff4e4ecded90a53f936e4b48a65c227eebc3d52` |
| [PR132](../../../../reconstruction/rg/dilation-check.md) | `93f2b913837905d9fba1a7f971f77580341c2165301fbb204517aa720684148a` |
| [PR133](../../../../reconstruction/rg/synthesis-check.md) | `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed` |
| [Transfer summary](../transfer/README.md) | `df250ce11e854366074036dd963ce69f08c653433dbaa99b40f4ef141de6a4c4` |
| [Ternary review](../transfer/ternary.md) | `84aa8d6be91d2457da892f83542646e8385327c8144f44a836966cf3e57af25d` |
| [Ternary supplement](../transfer/ternary-supplement.md) | `0925b1fa66ed4c54f7b1b3cb47ce684945eedf27eaa7ac9af783f09eeb335c04` |
| [Supplement check](../transfer/supplement-check.md) | `6c23c52d48680cb602662446d0370dc0354d3813535a9bab0ddca328e8282558` |
| [Spectral review](spectral-review.md) | `0b52c07c04931cec385c040ac4791617135df90a07d1563f3638ac26277f400f` |
| [Repairs](repairs.md) | `84fb44d87125dee85d94f67c6bfd2620d6d8db72be1205d7ccd902de2b55fa91` |
| [Repairs recheck](repairs-recheck.md) | `b41283a628818530b8920824e3c160fbeebd672bac61154af43558c147ad97e9` |
| [PR126](../../../../reconstruction/rg/physical.md) | `06bd87175d930cfaff022f6f27175d463d85fea3dbb0863ae6b0096efb0e981f` |
| [PR126 review](../geometry/physical.md) | `205de0be52f11ee179635a411ede0f215134a2413fe6a15831a02741c9d45286` |
| [PR1](../../../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR3](../../../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR10](../../../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |

| Item | Verdict | Exact scope |
|---|---|---|
| A1 | **Accept** | PR10 (R) and its full late even schedule, fixed S2 parameters with $P\ge20$, joint row at upper working size $n$. Premise (15) and the independent count and gap tests require neither (H) nor (G). The DIL4 signed-scalar implication retains DIL1 and DIL3a and requires passing the signed test for the fixed-limit conclusion. |
| A2 | **Accept** | PR10 (R), (H), fixed $b,h>0$, S2 parameters with $P\ge20$, admissible matched lists in one run of upper size $qn$. Unit or ordinary joint trace and one common arrow convention throughout. The rate holds before (G). |
| A3 | **Accept** | (R), (H), (G) and joint PR1 (I), the SC2 matched chains and a single tested system throughout. The use of P3 is for shifts chosen afresh for each finite composition. The blocked conclusion uses the rate in A2. |
| Closing section | **Accept with stated repair** | The stated independence from the S8 marked-product estimate and the S4 strip-positivity assertion holds. Qualify the last bullet to the inter-size overlap test. |

## Findings by step

- **A1 ⟨1⟩1–2 and QED.** The signed transfer scopes agree with the table. The first two lines of (S3) are puncturewise and apply jointly by the direct-sum norm. The relative Schatten estimate in line 3 is signed for the joint list and unit puncture, with T3 giving the maximum-with-one bound in other punctures. For $b$ the last level, $4q_b\le n<12q_b$. Four even widths fill that entire even interval. With $t_b=hq_b/q_0$ this gives the stated width. Here the total is the working size $n$ and the scalar is $e^{t_b e_n}$ with $e_n$ the actual unit energy. On $E^\perp$ both positive blocks are bounded by $e^{-\tau_n\Lambda}$, so their difference has that norm bound, which is superpolynomially small. The count transfer uses a bounded cutoff with fixed positive slack over $L_n^\circ$. The gap transfer uses the second ordinary joint eigenvalue with zero padding and a uniform upper margin below one. Both use the full schedule through the reviewed DIL4 min–max comparisons.
- **A2 ⟨1⟩1–2 and QED.** The signed T5 check explicitly covers the joint extension with one joint normalization. Its cutoff is $rK_0\log^2(qn)/8$ and its scalar is $e^{t_{\rm level}e_r}$ at each actual total $r=n,qn$. The first total is strictly smaller than the working size. Calibration scalars with $e_{4x}$ in PR129 §6 do not replace either subtraction. Both aspects are bounded above and below by constants times $n^{-1/2}$ uniformly in the lists and ratios. T5 uses (H) at the fixed aspect $b/4$ and the unit zero for the normalization lower bound on both tested systems. R1 ⟨1⟩2–3 need the positive normalized roots and product placements supplied here. The width, operator error and power-trace bounds in (E) belong to R1 ⟨1⟩1. S4 ⟨1⟩1 gives the matching cups for the real convention. R1's repaired convex decomposition and the score estimate act on one finite direct sum with a common arrow and yield the uniform rate.
- **A3 ⟨1⟩1–2 and QED.** The largest fine width divided by $n_j$ is at most $3q_{\rm level}/n_{j-1}<9n_{j-1}^{-1/2}$. PR10 T-A and T-C give joint heat growth from (H), and PR3 M2 permits restriction of the joint domination test to recut arcs inside slightly larger original proper arcs. Independent whole-cell shifts preserve the Gibbs states, so they preserve each step's distance even if the shifted maps are outside the chosen real optimization convention. P3 (8) applies at fixed ancestor and band cutoff. The recheck sends the terminal size to infinity before removing that cutoff. Its lower bound on every late tail forces the original divergence, and A2 costs only a summable $O_b(n_{j-1}^{-1/4})$ in square-root losses.
- **Closing dependencies.** DIL4 uses the row operator estimate. SC2 uses the row positivity, placements and row bounds. SC3 ⟨1⟩3 and DIL5 use whole outputs and the L60, L83 and L88 arguments. PR132 B2 has its own marked comparison on the original rings. Even the alternative PR130 §D (D2) uses the row sandwich and leakage for its norm estimate. The strip test there is a separate canonical-generator output.
- **Reference.** The target's `verdict.md` link is unresolved at this checkout. The reflected setup and the definitions of (H) and (G) are in the [spectral review](spectral-review.md).

## Repair to the closing scope

**Inputs.** PR129 §1 ⟨1⟩1 and §2 (S3) on their stated schedules. For each fixed microscopic time $T>0$, the spatial list consists of nonnegative real entries $r_i(T)$ with finite sums at the scheduled powers. On each allowed list at total size $r$ the lifted physical row acts on the original finite ring space at $r$.

**Output.** Replace the final bullet by “The PR129 row estimates used here compare each row with the original heat on its own circumference. The vanishing lower mean of the inter-size overlap losses remains a hypothesis.”

**⟨1⟩1.** PR129 contains scalar cross-size comparisons.

**Proof.** From §1 ⟨1⟩1, for two sufficiently large even powers $l\le n$ the same list gives $G_1(n,T)^{1/n}\le G_1(l,T)^{1/l}$ by monotonicity of sequence norms. Section 11 S11a also uses cross-size power monotonicity from PR10 T-C.

**⟨1⟩2.** The uses of the physical row bounds in A1 and A2 are same-size comparisons.

**Proof.** In (S3) both sides act at total size $r$. A1 takes $r=n$. A2 applies T5 separately at $r=n$ and $r=qn$ and then compares each Gibbs root with its own normalized row in the two optimization scores.

**⟨1⟩QED.** The replacement gives the dependency at the required scope.

**Proof.** Step ⟨1⟩1 qualifies the broad wording. Step ⟨1⟩2 and A2 give agreement of the two lower-mean tests, with the vanishing lower mean still supplied by SC1 (1).
