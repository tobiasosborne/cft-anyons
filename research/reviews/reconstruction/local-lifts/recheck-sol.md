# Final recheck of PR175

*23 December 2026 · gpt-6.2-sol, xhigh reasoning effort, independent referee · Claude Opus 5.6, author*

All eight files matched the supplied pins before review. I compared the complete five study files against the edition in the [first review](review-sol.md) by reversing the identified edits in memory and reproducing all five earlier hashes. The numbered arguments outside those edits retain the first review's checks. The four PR166 imports also match the pins in their [signed final review](../diagonal-propagation/final-sol.md).

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/local-lifts/README.md) | 542b0f69c7692429c50b741758ac30a1ea366759637615545e2dc501ae8f6246 |
| [commutation.md](../../../reconstruction/local-lifts/commutation.md) | 062925889626d65fde09f319895066849f6b4e8144f79a121b33659823d62037 |
| [lifts.md](../../../reconstruction/local-lifts/lifts.md) | 2f8fb00bd8e0a16d9baf636d747631973a0002b3f248cc65a444c7d1de5de75d |
| [rate.md](../../../reconstruction/local-lifts/rate.md) | 68a6a133df0c16eda6a4f4ce6ba550cf100a39e254aebb729ec35f4abfdbeb5f |
| [intersection.md](../../../reconstruction/local-lifts/intersection.md) | 6ca450b7d0862f643e884a573178e3cdcce8a42c0437639b42d36006392ae3d9 |
| [author-check.md](author-check.md) | 6c7a6bc5e179dff11d84dd2c143ccc410fc49bca0298672589798e421b391d86 |
| [provenance.md](provenance.md) | dc70329924979dc0843198378ddd7ea849aae4ff393617818d8a2a449e2341e7 |
| [review-sol.md](review-sol.md) | 83d199d523d93f240f9cc1e8bbe9a8a939a3e5045c14728a0337d7d9a9e66aa7 |

## Verdicts on the pinned edition

| Output | Verdict | Scope |
|---|---|---|
| LM0 | Accepted | Two clear clusters with a short moving mark and the stated time bound on the other box, including each puncture trace. |
| Fact T | Accepted | Homogeneity, concavity, separate monotonicity and the bound with $v_*<1.783$. |
| LM1 | Accepted | All disjoint closed arcs and neutral marks on every puncture, in the strict $\tau$ window. |
| Lemma H | Accepted | Exact complementary duality on the finite unit Hom space. |
| Lemma W | Accepted | All four claims for the unit space and a fixed ultrafilter. |
| LM2 | Accepted | Lossless unit-space lifts with adjoints, the comparison (2) for lossless input lifts, and the fixed finite products. |
| LM3 | Accepted | The uniform bounded-cut approximation (3) on sufficiently large sizes of the orbit. |
| LM4(i) | Accepted | Lifts, isotony, locality and generation from compactly contained arcs on the unit space. |
| LM4(ii) | Accepted | Evolution inclusions for the stated strict windows in $\mathcal A$. |
| LM4(iii) | Accepted | Spatial covariance on all proper open arcs for the chosen $V$. |
| LM4(iv) | Accepted | Duality up to outer continuity and a countable exceptional set of lengths. |
| LM4(v) | Accepted | Abelian global centre, atomic part commuting with $D$, and mutually inequivalent irreducible components of the combined algebra. |
| Lemma P | Accepted | Fixed $r\ge2$ of the stated clear clusters on all sufficiently large even square sizes. |
| LM5 | Accepted | The two-sided Hilbert–Schmidt comparison (1) with its norm factors, stated widths and even time shifts, on the sum of punctures. |
| Lemma F | Accepted | Finite intersection on the unit space under all three cell counts and the connected-overlap condition. |
| LM6 | Accepted | Conditional on (Int) with the thresholds of LM6 and the hypotheses of LM4. |
| LM7 implication | Accepted | LM7 in its revised domain implies the stated (Int) conditions. The estimate conjectured in LM7 remains open. |
| README | Accepted with a wording correction | Restore the norm factors or specify contractive coupons in the LM5 row, as in remaining finding 1. |

Every mathematical verdict above is final on these pins under the output's stated hypotheses. LM6 and the LM7 implication retain the mathematical premises named in the table. The remaining findings are wording corrections.

## Closure of the first review findings

| Finding | Status | Recheck |
|---|---|---|
| 1. LM0 coordinates | Closed | The map $(t,x)\mapsto n(-t,x)$ sends the lattice shadow coordinates to $n(-\eta,-\xi)$. Formula (0) uses its inverse for displacements. The larger compact rectangle leaves a positive uniform clearance which absorbs rounding. The parity condition leaves a grid of vanishing mesh and yields an even spatial translation for DP5 ⟨1⟩3. Its QED applies both separate strip estimates by reflection and exchange. |
| 2. Scope of H | Closed | The postscript and guide now allow a proper containment in a general puncture and preserve the invertible-source finite block check. A1 recuts the charged Hom space, and $\bar x a_p$ are pairwise distinct simple objects when $a_p$ is invertible. This verifies the check C cited in both files. The lift theorem continues to use the unit puncture. |
| 3. LM5 signs and margins | Proof closed | Checked the rewritten proof below. Its headline now compares two positive Euclidean orderings at opposite signed offsets, and distinguishes exact equality at $k=0$ from the estimate as $k/n$ decreases. The guide still needs the qualification in remaining finding 1. |
| 4. Guide hypotheses and windows | Closed for the scope of the results | The tables now give the strict commutation and support windows, the unit-space scope of lifting and inclusion, the finite $f$, and the even generating-site orbit. The LM0 strip estimate factors the mark norms. The introduction of the intersection part now gives the three finite cell requirements and the connected-overlap premise. |
| 5. Comparison with earlier work | Closed | DP2(iii)–(iv) are described by their membership premises. For short marks, the original abstract (DR) covers the test pattern in check E. For longer exterior marks LM0 supplies the reading. The guide identifies the first equality of L78.3 as the ultrafilter adaptation and just the countability step of L83.4 as the import. The PR149 comparison correctly distinguishes neutral heat and covariance from the complete (C) and (TC) inputs. |
| 6. Proper arcs in LM7 | Closed | The union length bound makes $M_\eta$ proper for $0<2\eta<\delta$. The stronger $0<4\eta<\delta$ in the implication makes $M_{2\eta}$ proper and leaves a strict collar around $\overline{M_\eta}$. At fixed $\eta$ take the size limit first at fixed $\Lambda$, then $\Lambda\to\infty$ with its uniform constant, then shrink $\eta$. The $M_{2\eta}$ are cofinal among arcs containing $\bar M$. The smaller of the two LM6 thresholds gives its required (Int). |
| 7. LM3 comparison | Closed | The prose now uses both cutoff projections, states that the phase factors only act on finite levels in the comparison, and matches the order of quantifiers for $L'$. It reserves lossless lift assertions for LM2. |

## Check of the rewritten LM5 argument

| Step | Check |
|---|---|
| ⟨1⟩1 | The powers of $T_n$ on either side of $a$ in $X(k)$ have total exponents $p,p'$ for either sign of $k$. Reversing $X(k')$ gives $a^*$ at $2p'$ and $c^*$ at $2p'-k'$. The signed times become negative lattice times around the time circle of length $2\ell_n$. Small $\delta$ leaves the outer powers positive, and $T_n^0=1$ gives the common comparison at zero. |
| ⟨1⟩2 | The strip width leaves both cuts strictly in the gaps. The two bands are independent of the order of the four marks in direct time. The outside trace after reflection has sides $2(n-\ell_n)$ and $2\ell_n$, both sufficiently large with bounded aspect. Hölder and DP3(iii) give the unchanged outside-strip bound. |
| ⟨1⟩3 / ⟨2⟩1 | A52.1 ⟨1⟩1 makes the adjoint of the space-read strip its reflection in an integer column with adjoint coupons. In the direct frame this is time reflection with adjoints followed by a half-turn, the transposed version of PR166 Lemma S ⟨1⟩4 ⟨2⟩3. Thus $\Theta$ takes the composite $KbK$ to $\Theta(K)\Theta(b)\Theta(K)$ with the appropriate order of cells. Since $\Theta$ preserves positivity and fixes $F$, uniqueness of the positive root gives the same split factors and the coupon norm. Centring puts the reflected spatial centre at displacement $\ell_n+O(1)$ on the doubled spatial circle. Reflection keeps each lattice time. |
| ⟨1⟩3 / ⟨2⟩2 | At zero shifts the time of the second pair is $-\ell_n/2$, so those two centres are at offsets $\pm\ell_n/2$ in either diagonal, modulo $2\ell_n$. The shadow gap is at least $(\ell_0/2-\lvert I\rvert)n-o(n)=2\theta n-o(n)$. Every base centre moves by at most $\delta n$ in each coordinate, and one additional variable mark can move by another $\delta n$. The claimed loss of at most $4\delta n$ suffices. For example $4\delta<\theta/2$ leaves slack after the $o(n)$ error. |
| ⟨1⟩3 / ⟨2⟩3 | A rise of two in signed time is two lattice steps $(-2,0)$ and $(0,-2)$, with one intermediate spatial shift of one cell. The $O(1)$ step lengths fit in the slack from ⟨2⟩2. The strict padding gives Cauchy radii proportional to $n$ in the interpolation index. The separation $\theta n$ is at least a fixed positive fraction of $N=2\ell_n$. Lemma P applies to this even square with $r=4$ and retains constants independent of coupon choice. The derivative estimate is $C\|c\|^4/n$ per unit of interpolation index. Sum the steps and use the exact Hermitian symmetry for the other variable. |
| Both QED steps and consequence | The unchanged four-term identities take squared differences, first for $\gamma$ and then for $X$. Pairing the strip differences with the outside norm bound yields the square-root exponent for $\mathcal K$ and the fourth-root exponent for (1). At fixed positive limiting time shift one has strictly positive direct heat intervals. After that limit the shift goes to zero with positive outer heat, giving the weak-mark commutator consequence. |

## Remaining findings

1. **Wording · README Outputs, LM5 row.** The rate in the summary must read $C(k/n)^{1/4}\|a\|\|c\|$, or the summary must restrict to contractive $a,c$. The proof and rate statement already give the norm factors. For a self-contained summary also include that $k$ is even and $0\le k\le\delta n$ at sufficiently large orbit sizes.
2. **Wording · author-check.md, row B ⟨1⟩1.** The set of shadow centres is unchanged by the time sign at the nominal zero shifts. With nonzero $k_1,k_2,k'$ the individual centres move. The relevant conclusion is preservation of the uniform clearance in the allowed window, as checked at LM5 ⟨1⟩3 ⟨2⟩2. This does not affect the sign check or the acceptance of argument B.

The other author-check entries A–E agree with the referee arguments and distinguish author verification of those additions from independent review of the study. Provenance identifies the superseded edition and its status, the PR166 pins, and the repaired locations. The local links and heading targets in the eight files resolve. The guide preserves the three levels of conclusion, namely commutation on punctures, unit-space lifting, and support inclusions for $\mathcal A$. Slope one retains its intersection hypothesis. The selection of a nontrivial face remains open.

## Review limits

The verdict takes the upstream lemmas in their signed scopes. The private note, same-model report, provenance commit identifier, external literature and priority, existence of a nontrivial dynamical limit, the conjectured LM7 bound itself, and charged insertions lie outside this recheck.

*Signed 23 December 2026 · gpt-6.2-sol, xhigh reasoning effort. All eight SHA-256 pins in the table were reverified immediately before signing.*
