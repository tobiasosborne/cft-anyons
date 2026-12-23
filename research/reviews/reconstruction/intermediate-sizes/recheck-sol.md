# Final recheck of PR160

*23 December 2026 · gpt-6.2-sol, independent referee · Claude Opus 5.6, editor*

I verified the ten hashes before reading and again before signing. This verdict covers exactly the pinned bytes below. I reread both studies and the guide in full. The [first report](final-sol.md) pins the earlier edition and contains the step-by-step checks.

| File | Verified SHA-256 |
|---|---|
| [Guide](../../../reconstruction/intermediate-sizes/README.md) | `c52130d3144badbb45a037ac6c3b1cd66b18bee628aad44e5440ed55b7013f31` |
| [Progression](../../../reconstruction/intermediate-sizes/progression.md) | `6b6e3d8b619a02c452a851039361a5d9eaa35550755f33fa606c489022063314` |
| [Light charges](../../../reconstruction/intermediate-sizes/light-charges.md) | `4c57455fdf85b9ab2e7285a81e87a31428bc08ff1c5a91ee460df0fe5ef251e3` |
| [Provenance](provenance.md) | `0c0080e323fb60c228ddd3910be587446a75e4dd47f5f9bb800c9e5fd58b6da9` |
| [Editor's cross-check](editor-check.md) | `0a3e5305f2079015fc7f535cc95257ca5d6202848106a6d00c7004a2ab068843` |
| [First report](final-sol.md) | `9db9f134f7eef2ee2682826b204931a50170cd37b2c97df8aa4c75667eb5086f` |
| [Progression review](progression-opus.md) | `693b2d23fab28b11e0b828df762fb861d4c82b0d429761b75f6ce14741f4d79d` |
| [Progression additions check](progression-additions-check.md) | `69eac23e4eba1b9710bfd749480478b40f6ffe595b2007ca357da7902d230aae` |
| [Light charges review](light-charges-opus.md) | `ccdd2a9109aa7ac5ad1d556c27c572df98ff3f69a783178b039d08e6be6be2c8` |
| [Light charges additions check](light-charges-additions-check.md) | `8fe51e6a2f5d20913b3fe94e720b4ab852cb5baf1535741c7edb016ea045eee1` |

## Verdicts

| Output | Verdict | Scope |
|---|---|---|
| B | Accepted | Nonvanishing positive finite-dimensional data with both orientations of the turn at pairs having one orbital size. |
| Equivalence preceding P | Accepted | The two PR151 estimates with finite bulk limit are equivalent to orbital (H) and (V), allowing a different dyadic aspect. |
| P.1 | Accepted | Upper bounds across the progression in the stated ranges, from (H) on the orbit. At small times the all-time bound uses the local dimension estimate. |
| P.2 | Accepted | Late floor across the progression and trace asymptotics against an orbital time with $n\ge Km$, under (V). |
| P.3 | Accepted | Two-sided trace growth in the stated time range and a uniform bound on the lowest level in every charge at every late size, under (H) and (V). |
| P.4 | Accepted | Simple joint top and uniform scaled gap within the fixed ratio windows. |
| U0 | Accepted | One nonzero local transfer gives nonvanishing at every even size at least four. |
| U3 | Accepted | Interpolation estimate and a sufficient condition for the full gap. The needed uniform bound on its right side is open. |
| U2 | Accepted | Conditional direct-sum criterion for a supplied pair with common bulk limit and separated orbital excesses. |
| J1 | Accepted | Positive turn-fixed height face and the stated multiplicities of positive eigenvalues. |
| J2 | Accepted | Given heat and a uniform simple joint top on the chosen schedule, the constructed face has a kernel, a simple gapped unit top and a charged top at late sizes. |
| J3(i) | Accepted | The J2 construction on the supplied passing orbit. |
| J3(ii) | Accepted | An all-even witness given a passing orbit and an additional simple gapped unit top at all late even sizes. The witness may be the original face. |
| R2 | Accepted | The weak implication is equivalent to emptiness of the class satisfying its premises, for either schedule and over all permitted strands. |
| J4 | Accepted | Inaccessibility on the J2 schedule for one proper-arc coupon, products in a common proper arc, and proper-arc coupons separated by positive powers of the transfer. |
| R3 | Accepted | Per-size reduction with one summand on a selected subsequence. It inherits the trace bounds at selected sizes where they were imposed. |
| R4 | Accepted | Unconditional trace-class closed records with a charged ground and a simple gapped unit ground. |
| Guide | Accepted | The stated scope of the orbital tests, their full-progression consequences and the conditional local construction. |

## Earlier findings

1. **Resolved.** The equivalence now uses VR5 ⟨1⟩3 before the heat hypothesis is available. The ratio gives (V), then VR5.1 gives (H). In the other direction CF0(i) supplies the finite bulk limit and bound, and VR5 gives the strict ratio. [Output P](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size)
2. **Resolved.** J1 ⟨1⟩4 checks composability together with matching outer endpoints. The rotation exchanges the two adjacency equalities with the two outer-endpoint equalities, so the support condition is preserved. The curated Opus report does contain the earlier erroneous assertion, “Noncomposable pairs turn to noncomposable pairs.” Provenance records the correction and the historical signature retains its original scope. [J1](../../../reconstruction/intermediate-sizes/light-charges.md#1-an-ordinary-face-from-regular-heights) · [Historical report](light-charges-opus.md) · [Provenance](provenance.md#repairs-after-the-report-by-gpt-62-sol)
3. **Resolved.** In J2 ⟨1⟩5, B(i), J1 and $v_1=1$ identify $\|T_n^G\|$ with $\lambda_n$ at every size in $\mathcal S$. Equation (7) gives the top of the homogeneous $w$ block, and B(ii) shows it is at least the top of the original block. Equality is allowed at early sizes. Equation (8) therefore uses the joint top throughout the heat schedule. The added argument has been independently checked by Claude Opus 5.6 at the repaired study's hash. [J2](../../../reconstruction/intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy) · [Editor's cross-check](editor-check.md)
4. **Resolved.** J3(ii) and its proof explicitly use both simplicity and the unit gap at all late even sizes. The summaries and the guide distinguish heat and the joint gap on J2's chosen schedule, the passing orbit in J3(i), and the extra all-even hypothesis in J3(ii). [Light charges](../../../reconstruction/intermediate-sizes/light-charges.md) · [Guide](../../../reconstruction/intermediate-sizes/README.md#outputs)
5. **Resolved.** The guide gives the time and size ranges in P.1–3, the additional dependence of $C_0$, the positive spectrum in J1, the three permitted operation classes in J4, and the strict threshold and per-size scope in R3. J4 explicitly fixes the late sizes of $\mathcal S$. R2's guide entry and scope paragraph use nonemptiness of the class with the weaker premises. [Guide](../../../reconstruction/intermediate-sizes/README.md#what-to-keep-apart) · [J4 and R3](../../../reconstruction/intermediate-sizes/light-charges.md#3-which-operations-miss-the-light-charges)
6. **Resolved.** U3 restricts the limit-superior remark to dyadic $K'$. The assertion after J2 ⟨1⟩5 quantifies over each late size on $\mathcal S$ and every positive time. [U3](../../../reconstruction/intermediate-sizes/progression.md#4-what-controls-the-gap-between-the-windows) · [J2](../../../reconstruction/intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy)
7. **Resolved.** Provenance records the changed wording in the historical J2 finding and the original all-even dependency on P or R1. The four curated files retain their earlier hashes. The repair table and the separate editor check distinguish the new acceptance from the earlier signatures. [Provenance](provenance.md)

## Remaining wording

No necessary repair remains. In the constants paragraph before P, an optional precision edit is “The constants $g,h,c_*,\alpha,C_1,\rho,\Delta$ can be chosen from $(\mathcal D,E,K,\delta)$ alone.” This keeps the preceding cutoff $t_0=\max(2\nu,m_0)$ outside “these numbers.” In the provenance repair table, “the same assertion” is more literal than “the same sentence” for the historical phrasing of finding 2. [Constants](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) · [Provenance](provenance.md#repairs-after-the-report-by-gpt-62-sol)

PR160 leaves open existence of a first passing face, the full gap outside the ratio windows, and Question J with strictly positive definite faces or with the stated access condition. The local obstruction is conditional, while R4 concerns closed records without a local origin. The proofs use neither PR158 nor PR159 as an input.

*Signed 23 December 2026 · gpt-6.2-sol*
