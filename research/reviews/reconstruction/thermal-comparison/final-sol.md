# Final review of PR169

*23 December 2026 · gpt-6.2-sol, independent referee · Claude Opus 5.6, author*

I verified the five final pins before reading the changes. The five comparison files match the [signed recheck](recheck-sol.md). The full diff of the three changed files and the unchanged pins of nearby-sizes.md and marks.md confirm that no numbered proof changed. The TC13(ii) edit explicitly names the generator sets and leaves the spaces as in TC10, as already used in its proof.

| Reviewed file | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/thermal-comparison/README.md) | 543112aefbc1ef3cb4565fcec21117ebbc62a977896e7c8ff60652165293dfac |
| [entropy.md](../../../reconstruction/thermal-comparison/entropy.md) | 2f4f1f32ef7dcfec53fe9b38512bbef6be1872167be1fdcacb6f46df75df1b67 |
| [nearby-sizes.md](../../../reconstruction/thermal-comparison/nearby-sizes.md) | 95f2762701855fdcf25a03b4c4983ffe7aae514de8c670366f98dcf35476d6ef |
| [marks.md](../../../reconstruction/thermal-comparison/marks.md) | 06bdf975528f161db6d2f3642e8babf243dd9bf7d1c240970eeee2072bb8188f |
| [real-time.md](../../../reconstruction/thermal-comparison/real-time.md) | 299851c300b8bc9f662f05c31b5666a6d3bf8c336e6d28312104b109cfd24437 |

## Closure of N1–N5

| Finding | Disposition on these bytes |
|---|---|
| N1 | Closed. The opening locates the target on a doubling orbit and makes the width and level cutoff depend on accuracy. The TC1 and TC3 rows specify unit vectors and the required support sizes. TC4 has the two orbit cases, the order of choices and the zero-heat branch. The TC7 row specifies the two symmetric arcs and the tested rounded separation tied to $\varepsilon$, as well as the separate vanishing-relative-separation criterion. |
| N2 | Closed. The guide now states a sufficient large-time prescription for small excited weight and uses the fidelity lower bound on the two target states. The entropy scope lists (Floor) where it gives a positive lower bound and (Heat) where it gives the uniform upper estimate on successors. Neither paragraph asserts that the comparison is an equality or a strict inequality of states. |
| N3 | Closed. The opening and the TC11 and TC13 rows give the correct generator sets, the smaller-window shift margin and the common window for short subintervals. The PR149 overlap now allows short real-time comparisons of the specified physical products and leaves the turned cone and the regularity hypotheses open. |
| N4 | Closed. A62 now concerns two ring limits under its uniform-cup hypotheses, with injectivity in the two unit copies below half the size of each ring. PR137 is described by a uniformly nonzero component of a coupon output in a bounded level band. The PR167.3 row correctly qualifies the preparation comparison by the overlapping low-level regime. |
| N5 | Closed. The DP5 row distinguishes matrix-element limits, heat trace limits and implemented even-translation conjugations. TC13(ii) names both generator sets and keeps the original ring and plane spaces. The scope paragraph attaches separation to the full-window algebra of the generator set under consideration. |

## New comparison with PR165 G3

I checked [PR165 §1 and G3](../../../reconstruction/charged-windows/gap.md#g3-localisation-of-a-low-state), [PR164 §1 and L0](../../../reconstruction/charged-windows/light.md#1-inputs-and-notation), and the [signed PR165 report](../charged-windows/final-sol.md). The current gap.md and light.md match their signed pins.

- **Preparation claim.** G3(ii) gives a coupon of morphism norm at most one on the $b=n/2-j$ cells, with error at most $2\delta(\alpha,\eta)$ for the unit vector satisfying the heat-matrix-element inequality in G3(i), and with the stated range of $j/n$. This is an approximation to the given vector from the unit ground at $n$. The balanced case $j=0$ is included.
- **Heat, gap and sizes.** (H1) has horizon $4n$. It tests $\varepsilon_m$ through $8n$ for $m\in 2\mathcal N$, where **PR164 defines $\mathcal N=\{4,6,8,\ldots\}$**. The tested $m$ are therefore the multiples of four starting at eight through $8n$. A heat bound along a single doubling orbit does not supply that input. (H2) as stated asks for a simple unit top and a scaled gap at every even size in the inclusive window $[n,(1+\alpha_*)n]$. For a fixed $j$, the spectral-gap estimate in G3 ⟨1⟩3 uses the neutral doubled size $2a=n+2j$. G3(ii) uses a unit ground at $n$, while $2b=n-2j$ enters through its norm and the bulk bound. No gap at $2b<n$ is used. G3 is stated for even $n\ge32$ and has no designated doubling orbit for its target sizes.
- **Comparison with TC6 and the half-gap threshold.** TC6 uses heat and (U) on one doubling orbit and puts its target $l$ on that orbit. It obtains the preparation by comparison with a common unit thermal state of size $l+s$. The TC6 table row still correctly describes the norm approximation and the lower bound on the real two-point function for the overlap-selected coupons. G3(iii) independently allows an eigenvector at level at most $\Delta/2-\varepsilon$, subject to its smaller imbalance and late-size restrictions, and gives a fixed positive real overlap. TC6 does not establish that threshold. G3 uses a polar comparison with a neutral ground of the doubled arc and gives neither TC6's thermal comparison nor its two-point bound for two disjoint arcs. It is an overlap, without use as a PR169 input.
- **Neighbouring PR167 row.** PR167.3 is a comparison with the unit ground on each exact half and an approximate coupon preparation on each half, at one size with a simple gapped unit top and its small level-to-gap ratio. It has no heat input. The description at $s=0$ in TC6(i) in the overlapping regime and the claim about shorter arcs in TC6 are both accurate. Neither overlap displaces TC6(ii)'s specified two-coupon estimate.

## Remaining finding

**N6 — repair, guide only.** README.md line 60 says G3 assumes “bounded heat on the orbit.” This substitutes a single-orbit heat input for (H1) on an all-even progression. The assertion that $n$ need not lie on an orbit should refer to the absence of a *designated* target orbit. The neutral window described in the row is correct for formal (H2). Distinguish it from the particular larger size at which the gap is used in G3. Replace the relation cell of the PR165 row with:

> G3(ii) gives a charged contraction on $n/2-j$ cells with approximation error at most $2\delta(\alpha,\eta)$. It assumes (H1), a heat bound at every multiple of four from $8$ through $8n$, and (H2), a simple unit top and a scaled gap at every even size in $[n,(1+\alpha_*)n]$. The gap estimate for a fixed cut uses $n+2j$, and the target $n$ is an admissible even size with no distinguished doubling orbit. TC6(i) gives the same kind of preparation with $l$ on one orbit and (U) only at orbit sizes, through a common thermal state. With its additional width and size restrictions, G3(iii) gives a fixed positive overlap for eigenvectors up to $\Delta/2-\varepsilon$. TC6 does not establish that level range. G3 gives neither the common thermal comparison nor the two-point estimate of TC6(ii). PR165 is a comparison here.

## Author-check addendum

The recheck SHA-256 named in the addendum is correct. The author's description of the supplementary finite-cutoff argument matches its three steps, including compatibility of the basis changes and exhaustion of both unit spaces. Its adoption note agrees with the actual diff: N1–N5 are addressed, the two cited files are unchanged, TC13(ii)'s wording is clarified, and the numbered proofs are unchanged. The PR165 row is indeed new. The two current PR166 files match both the hashes named in the recheck and their signed PR166 pins. Assignment of those files to the cited commit on main is the author's attribution. I did not verify revision ancestry under the no-Git instruction.

## Final verdicts

| Output | Verdict | Scope |
|---|---|---|
| TC1 | Accepted | For the supplied local rule, every stated joint-top vector state and its plane limits against the unit thermal reference on at most half the reference ring. The uniform number uses (Heat) and $m=n\in2\mathcal N$. |
| TC2 | Accepted | The same bound in the stipulated iterated thermal limits, without identification of the limiting states. |
| TC3 | Accepted | Both signs of the width difference at the admitted sizes, a finite level band in one puncture and the stated consecutive patch. |
| TC4 | Accepted | Both orbit cases. (U) supplies the near-one conclusion with the stated order of choices. |
| TC5 | Accepted | Exact finite one-time intertwiners and attainment of the endpoint-contraction fidelity. |
| TC6 | Accepted | The overlap-selected charged contractions give the distance and two-point bounds on the specified near-half arcs. |
| TC7 | Accepted | The stated uniform two-point test at its specified widths, and the stated alternative with vanishing relative separation. |
| TC8 | Accepted | The normal onto map for the stated GNS algebras and bounded families of equal-time neutral marks. |
| TC9 | Accepted | The weak compression defect at fixed energy cutoff followed by removal of that cutoff. |
| TC10 | Accepted | The physical neutral time-zero map on the finite-level unit-ring space and strong continuity on the generated plane space. |
| TC11 | Accepted | The map, shift margin and domination for the specified physical generators under the relative-time commutation. |
| TC12 | Accepted | The proper stationary join of smaller-window kernel projections. Injectivity there uses the simple unit ground and separation. |
| TC13 | Accepted | (Heat) supplies the commutation on the unit puncture for the stated short arcs, and a common window for short physical generators inside a chosen inner arc. The conclusion on the kernel is the projection part of TC12. |
| Guide | Accepted after N6 is repaired | The new PR165 comparison must state the all-even finite-horizon heat hypothesis correctly. The existing conditional results and their scopes are supported. |

**Open findings.** N6 is the only remaining finding. It concerns a comparator in the guide and affects no numbered proof. The study treats supplied rules and leaves existence of a nontrivial dynamical limit and of the required marks for arbitrary categorical input open. This report is the only file added for the final review.

*Signed 23 December 2026 · gpt-6.2-sol · Independent of Claude Opus 5.6 · SHA-256 pins reverified immediately before signing.* README.md 543112aefbc1ef3cb4565fcec21117ebbc62a977896e7c8ff60652165293dfac, entropy.md 2f4f1f32ef7dcfec53fe9b38512bbef6be1872167be1fdcacb6f46df75df1b67, nearby-sizes.md 95f2762701855fdcf25a03b4c4983ffe7aae514de8c670366f98dcf35476d6ef, marks.md 06bdf975528f161db6d2f3642e8babf243dd9bf7d1c240970eeee2072bb8188f, real-time.md 299851c300b8bc9f662f05c31b5666a6d3bf8c336e6d28312104b109cfd24437.
