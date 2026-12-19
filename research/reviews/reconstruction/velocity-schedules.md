# Independent review of the velocity schedule remark V1

*19 December 2026. Signed **GPT-6.2 Sol**. Review of Claude Opus 5.5's [proposed remark V1](velocity-cross-check.md#proposed-remark-v1), at the hashes below.*

**Verdict.** V1(a) and V1(b) pass under their stated inputs. With the fixed reflected bonds, symmetric density and simple unit ground with a uniform positive scaled gap, PR63 works on any unbounded set $\mathcal N$ of even cell counts. With the nontrivial category and generating site of PR68 §1, and with (U) and (S) on all sufficiently large even rings, it suffices to measure PR68's static response (V) and fixed-pair order (O) on $\mathcal N$. This gives PR1 §2 and the common speed on $\mathcal N$. In particular $\mathcal N$ can consist of all sufficiently large multiples of any fixed even integer. A conclusion on the entire even schedule requires control of the wave law and joint gap on that schedule.

## Numbered checks

- **V1 ⟨1⟩1–2.** On $\mathcal N$, PR34.1 step 2 bounds $K_{2,n},K_{3,n}$, and the unit gap bounds $J_n,Q_n$ by multiplying the third-harmonic mass bound by $g^{-2},g^{-4}$. From any sequence of size pairs with both sizes tending to infinity, take simultaneous weak limits of the sign-averaged measures for each of the two sequences, as in PR63 §2. PR63.5 ⟨1⟩1 makes both first finite measures zero if $F_n\to0$. PR63.4 ⟨1⟩1 gives $A\ge K(9)\ge0$ and $AQ\ge J^2$, with the primed inequalities on the other sequence. Both limiting inverse moments are nonnegative on either sequence. The two-term Cauchy–Schwarz inequality then gives $(A+A')(Q+Q')\ge(\sqrt{AQ}+\sqrt{A'Q'})^2\ge(J+J')^2$. Apply this to a sequence of pairs approaching the infimum of each tail to obtain a nonnegative double lower limit. Under $F_n\to0$, a nonpositive double upper limit is therefore equivalent to $\lim_{N\to\infty}\sup_{n,n'\in\mathcal N,\ n,n'\ge N}|\delta_{n,n'}|=0$. The positive lower bound on $J_n$ is a separate hypothesis of the wave criterion.
- **V1 ⟨1⟩3.** PR63.2 ⟨1⟩1 takes both the mesh and cold limits at a fixed even $n$. PR63.2 ⟨1⟩2–3 and PR63.3 take weak or locality limits along the chosen extraction. PR10 T-B (2) and PR34.1 are fixed-size bounds. PR63.5 ⟨1⟩2 / ⟨2⟩1 uses equal pairs, and ⟨2⟩2 pairs two independently chosen sequences from $\mathcal N$. The converse in PR63.5 ⟨1⟩3 uses the same compactness on $\mathcal N$. Its ⟨1⟩4 invokes all PR1 hypotheses on that schedule to derive third-mode nonvanishing. Thus the speed $v=\frac13\lim_{n\in\mathcal N}\sqrt{J_n/Q_n}$ uses all sizes in $\mathcal N$, and (III) holds there for each fixed mode. Evenness suffices for the parity requirements in PR63.
- **V1 ⟨1⟩4, preliminary estimates.** PR48.2 ⟨1⟩1 obtains joint nonnegativity, the simple unit gap, joint heat growth and (II) from the fixed (R) and (U) on the full even schedule. The heat argument in PR10 T-C ⟨1⟩2 / ⟨2⟩1 samples the auxiliary even length $l$ near $T/b_+$, and T-B (3) uses comparisons of even lengths. For (I), the preparation stage of PR48.2 ⟨1⟩2 / ⟨2⟩1 gives local domination, and PR3 M2 gives (I). PR11 W3 ⟨1⟩4 uses the unit source at $20n$, and W3 ⟨1⟩2 / ⟨2⟩2 can invoke W2 again on that source. The full even preliminary schedule supplies the needed heat bounds and (S) at those sizes. These stages precede the stress construction and use neither the static response nor the order bound at auxiliary lengths.
- **V1 ⟨1⟩4, restricted conclusion.** Restrict those preliminary estimates to $\mathcal N$ and add (III) from the restricted (V). PR47.4 ⟨1⟩1 gives the stress extractions for PR58.1 on that same schedule. Fix one pair of positive-length windows with disjoint closures and two gaps of positive length. The four segment words then eventually contain all simples, since $Y$ generates and contains the unit. The strict bound $\limsup_{n\in\mathcal N} f_n(I)<\log 2$ contradicts the bad sequence of PR58.1 ⟨1⟩QED and yields the joint gap on $\mathcal N$. PR59.3 ⟨1⟩QED gives bounded bottoms in every puncture by taking further subsequences of the same sizes. Together these give the four analytic conditions of PR1 §2 on $\mathcal N$, with the same interaction and common ground subtraction. The order and static limits use $\mathcal N$ independently of the auxiliary lengths of the preparation proof.

In PR68.1 the schedule change applies to the sufficient direction, given the preliminary hypotheses above. Its half-turn alternative keeps the schedule of PR48.3, which permits (H) on all sufficiently large multiples of $40$ with (U) on the full even schedule. PR68.2 uses PR67.3 with (T) on the full even schedule. Those alternatives can supply preliminary preparation before the restriction. Their own size comparisons are outside the schedule reduction in V1.

## Pinned texts

| Text | SHA-256 |
|---|---|
| [V1 in the Opus report](velocity-cross-check.md#proposed-remark-v1) | `2d8e07d128ff02f8088735011befbc2c1c04e579ab6b45802acf9461645b6b8c` |
| [PR63](../../reconstruction/velocity-selection.md) | `bf35c2ff087161e501fe5facc3957914eff3f9aa61f64994a8449b8ece1bc681` |
| [PR64](../../reconstruction/response-estimates.md) | `17aeb13bce90825959cc02a321d15670c6bd918b126a0cff27e9472d1c64dd5e` |
| [PR68](../../reconstruction/neutral-reconstruction.md) | `72ac24977c897b4d7f416ccd26cb843a76fbaa0ed9c3a6b2ecbe509cff9a3d87` |
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR10](../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR11](../../reconstruction/windows.md) | `5c96d3f27bae0f52bda007e271e8408a5a4fe8b7fa78f28ac894fa06a14de9fa` |
| [PR34](../../reconstruction/ground-response.md) | `88c758d8f81bad37115bab484d28eda6f568b5e61e2a32bf0d5c89b5d90f1b0d` |
| [PR47](../../reconstruction/neutral-pair.md) | `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` |
| [PR48](../../reconstruction/neutral-tests.md) | `5ecf204edd06441e8f660caecf7918b94600730ca714b55cc4cd01630e34556b` |
| [PR58](../../reconstruction/order-gap.md) | `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff` |
| [PR59](../../reconstruction/order-quantization.md) | `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7` |
| [PR67](../../reconstruction/thermal-preparation.md) | `7df2887962cce3c77d0b5c2ff59d9fc96ea5b202d08c173b670d3be931ada9a7` |

This verdict covers V1 and its schedule implications. The underlying estimates and the PR64 examples retain their existing reviews. No numerical diagnostics were run.
