# Batch T7 · the vacuum algebra across scales, near-half access, and preparation

*Reader: Claude Opus 5.6, 25 December 2026. Slots `30`, `31`, `26`, all read in full. All three sessions finished. This is a first reading and not a referee's verdict. Every result is conditional on a supplied local self-turned rule. None constructs one. All hold for every nontrivial unitary fusion category.*

I found no fatal or repairable error in any of the three. For `30` I took PR168.4, PR167.4, PR164 L0–L1 and PR160 B/P.1 as quoted. For `26` I did not open A54.2, A68, A69, A70.3, PR2, PR3 or `circle.md` of PR149.

## Ranked results

| Rank | Result | Grade | One line |
|---|---|---|---|
| 1 | `30` C10 | GOLD | Given heat and a neutral gap at all intervening even sizes, each charge of a sufficient set may be tested at its own size, arbitrarily late and on any arc fraction below one, and the joint gap follows at the smaller size $n$. Light levels persist with label and rank |
| 2 | `30` C9 | GOLD | The algebra of vacuum charges at $n$ embeds as a labelled algebra into that at any later $N$, by the same coupons. With an eventual neutral gap it is one algebra at all scales |
| 3 | `30` C7–C8 | GOLD | Every relation that kills the vacuum propagates to all multiples. This is the engine of C9 |
| 4 | `30` C5 | GOLD | A charge outside $S(A)$ is invisible from every proper arc, for any fixed fraction below one. PR180 had below one half |
| 5 | `30` C11 | GOLD | Heat is needed only up to the last size, and moving witnesses give joint slack at every cluster point. Same conclusion as `10a`/`10b`, with labels |
| 6 | `26` M10 | GOLD | After passing on one orbit, the states reached from the vacuum are $Q\mathcal H$ with $Q$ independent of the arc, and present charges have local unitary columns there |
| 7 | `26` M9 with M5–M7 | GOLD | Under a test on neutral projections in the unit puncture, local words from the vacuum give exactly the joint heat space on all punctures |
| 8 | `26` M8 | SILVER | A uniform margin of the second unit level above $\kappa_n$ suffices for that test |
| 9 | `31` D | SILVER | Complete proof of PR174.17 with an explicit bound, without PR174 or PR181 |
| 10 | `31` A, B and `30` C1 | SILVER | One comparison inequality between two sizes from one unit gap, found twice independently |
| 11 | `26` M2–M4 | SILVER | Ring-to-ring maps for weak marks, stationary projections in every arc, and the exact binary criterion |
| 12 | `26` M1 | SILVER | A face with a kernel can pass PR151 and still have positive levels no local mark reaches |
| 13 | `26` M11–M12 | SILVER | Short-time covariance of charged families, (C), (Gen) and most of (Dual) of PR149 on matched limits |
| 14 | `31` E | SILVER | Explicit commutator estimate for a near-zero coupon across a cut |
| 15 | `30` C2–C3 | SILVER | Rigidity of the vacuum algebra over a bounded ratio of sizes |
| 16 | `26` M14, M13 | SILVER | Matching as a uniform finite-size overlap condition, and a bound on hidden components |
| 17 | `31` C, C.1 | SILVER | Explicit access on a shorter fraction of a larger ring, with PR174.16 |
| 18 | `30` C6 and `31` F, G | SILVER | Tests pooled over a bounded range of sizes. Mostly superseded by `30` C10 |

The GOLD grades for `26` depend on imports I did not open.

## Cross-comparison

- **`30` and `31`.** `30` C1 and `31` A/B are the same inequality. `31` is explicit and `30` works in the limit. For probes beyond half a ring they use mirror-image arguments. `30` is stronger in arc length and range of sizes. `31` has effective constants and needs no neutral gap below $n$.
- **`26` and the other two.** They are complementary. `30` and `31` concern charges at zero energy and end at the joint gap. `26` starts from a passing orbit and concerns states hidden at positive energy.
- **PR180.** `30` C10 is a real strengthening: any arc fraction below one, a separate and arbitrarily late size for each charge.
- **PR181.** `30` C10 gives persistence with the same label and rank. PR181 allows the charge to change. `30` C10 does not follow from PR180 with PR181, because the label is lost there. If C10 is accepted, the sentence "The charge label may change" in AGENTS.md and the register needs an addition.
- **`10a`/`10b`.** I read only their opening parts and `10a` §§9–10. `30` uses the same inputs and the same first-exit idea, but propagates every relation and hence products. This gives the embedding of algebras, which is more than an algebraic restatement. `10a` has weaker sampled hypotheses on heat and gap, so neither contains the other.
- **PR174.17.** It is now a corollary of PR181 with PR160 P.1. `31` D remains useful as an elementary proof with constants. The recheck of that item of PR174 is no longer needed.
- **PR183 and PR184.** They supersede nothing here. PR184 CA3 gives one accessible direction per charge once the joint gap holds, which is close to a converse of `30` C10. `26` adds density of prepared states, under its test.

## Conflicts

None between the three drafts, and none found with reviewed results. `26` M1 does not contradict PR184 CA3: M1's hidden levels are extra levels beside an accessible one.

## Excluding every nontrivial étale algebra for a supplied face

The best current route is this.

1. Assume bounded heat on one doubling orbit and a simple unit ground with a uniform unit gap at **every** late even size.
2. By `30` C9 there is one labelled algebra $A$ at all late sizes.
3. By `30` C10, $A=1$ if each charge of one sufficient set gives, at arbitrarily late sizes that may depend on the charge, either a level at most $\frac12\Delta-\epsilon$ or a uniformly positive signal from the vacuum on a fixed proper arc fraction.

Given step 1, the one hypothesis left is **recurrent visibility of a sufficient set of charges from the vacuum on a proper arc**. An equivalent form is one uniform joint inequality at arbitrarily late sizes (PR181, `30` C11, `10a`/`10b`). With PR184 CA3 the visibility also appears to be necessary. That last remark is mine, is in no draft and is unreviewed.

Step 1 is itself unproved for any rule. The unit gap between the orbit windows of PR160 is a separate input. No draft in this batch removes it. After $A=1$, states hidden at positive energy are the subject of `26`.

## Ideas worth keeping

- Compare sizes by relations that kill the vacuum, and recover products from them, instead of following one low vector (`30` C7–C8).
- Test on a larger ring than the one about which one concludes (`30` C10, `31` F).
- Hidden states always come from stationary local projections, visible to neutral marks on the unit puncture (`26` M4, M10).
- Move from short arcs on a unit ring of $4n$ cells to all arcs and punctures at $n$ (`26` M3).
- Saturation of charged channels from the simple vacuum of a doubled system (`26` M7).
- Combine PR184 CA3 with `26` M10. If the coupons of CA3 are admissible marks, every charge is present on the visible part and only $Q\ne1$ remains. Unreviewed.
- Open and well posed: does strict positivity $F>0$ force $Q=1$? `26` M1 uses the kernel essentially.

## Proposed review order

1. `30` C1–C5 and C7–C10, with `31` A, B and D merged in as the explicit bounded-ratio section. Attack C7 ⟨1⟩4, then C8 ⟨1⟩3–6, then C5 ⟨1⟩3. Priority high.
2. `30` C11 together with `10a` and `10b`, to settle one statement and one set of hypotheses. High.
3. `26` M2–M7, M9 and M10. Attack M2 ⟨1⟩3 and M7 ⟨1⟩4–7, then M6 ⟨1⟩1–2 and the use of Lemma W in M5 ⟨1⟩4, then the imports from A69 and A70. High.
4. `26` M8 and M13. Medium.
5. `26` M1 as a short addition to PR160. Medium.
6. `26` M11, M12 and M14, and `31` E. Medium.
7. `30` C6 and `31` F, G as remarks. Low.
