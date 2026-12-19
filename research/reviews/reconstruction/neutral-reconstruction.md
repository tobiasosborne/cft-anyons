# Independent referee report on PR68

19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [neutral-reconstruction.md](../../reconstruction/neutral-reconstruction.md), by Sol, at SHA-256 `e3b85c51aab068db9214682b3f359307ddcdd1ff2bc56e3b885398ce4fc6e5a0`, against repository revision `1f56f0f5b414c93091aa8d893d4bf22475660495`. The verdict covers those bytes, with the wording repairs below allowed.

**Verdict.**

- **PR68.1 passes.** Under the finite hypotheses of §1, on all sufficiently large even rings, (U), (S) or (H), (O) and (V) are equivalent to the four hypotheses of [PR1 §2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input). The common speed formula (1) holds. This uses PR63 at the hash below.
- **PR68.2 passes, conditional on PR67** at SHA-256 `7df2887962cce3c77d0b5c2ff59d9fc96ea5b202d08c173b670d3be931ada9a7`. I checked PR67 §§1–3 separately as a red team and found no gap. Its [Sol report](thermal-preparation.md) passes the same bytes.
- I found no mathematical error and no circular use of the joint gap, charge survival or a continuum input. One sentence in §2 claims more than its sources prove and needs rewording. It does not enter either proof.

## Repairs

1. **Required wording, §2 (S)–(H).** "Equivalently, choose a fixed arc" should read "Alternatively, choose a fixed arc". Under (U) the sources give (H) ⇒ (I) ⇒ (S). For (S) ⇒ (H) the only cited argument is [PR48.3 step 2](../../reconstruction/neutral-tests.md#3-the-same-projection-and-its-half-turn), which uses the **joint** gap through PR12 steps 4–5. That gap is unavailable at this point. I have no counterexample. The Output of PR68.1 is correct, because either test completes the list with (U), (O) and (V).
2. **Editorial, §5.** In the general order route, "a uniform unit gap" should read "a uniform gap above a simple unit ground", as in [PR47.4](../../reconstruction/neutral-pair.md#4-a-criterion-beyond-reflected-bonds).
3. **Editorial, header.** Name the author model and state that §4 depends on PR67. PR63, PR64, PR67 and PR68 have no register rows at this revision.

If these are the only changes, the verdict carries over. The coordinator should record the new hash.

## Dependencies

| input | SHA-256 | status used |
|---|---|---|
| [PR47](../../reconstruction/neutral-pair.md) | `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` | reviewed |
| [PR48](../../reconstruction/neutral-tests.md) | `5ecf204edd06441e8f660caecf7918b94600730ca714b55cc4cd01630e34556b` | reviewed |
| [PR51](../../reconstruction/charged-order.md) | `b86e2e83b2ad8244225c0522eefbd809b7b3f42049a33411341cf39fc0a43cec` | reviewed, [Sol recheck](charged-order-recheck.md) |
| [PR58](../../reconstruction/order-gap.md) | `fb706bc46fee5797bac2ced4926f4c7cf7c0b653fedc8c383f5357d2bcf73fff` | reviewed |
| [PR59](../../reconstruction/order-quantization.md) | `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7` | reviewed |
| [PR63](../../reconstruction/velocity-selection.md) | `bf35c2ff087161e501fe5facc3957914eff3f9aa61f64994a8449b8ece1bc681` | [Sol report](velocity-selection.md) passes these bytes, not yet registered |
| [PR64](../../reconstruction/response-estimates.md) | `17aeb13bce90825959cc02a321d15670c6bd918b126a0cff27e9472d1c64dd5e` | [Sol report](response-estimates.md) passes these bytes, not yet registered, used for controls only |
| [PR67](../../reconstruction/thermal-preparation.md) | `7df2887962cce3c77d0b5c2ff59d9fc96ea5b202d08c173b670d3be931ada9a7` | [Sol report](thermal-preparation.md) passes these bytes, not yet registered, used in §4 only |

PR1–PR3 and PR10–PR13 are used at their registered scope. **Independence.** PR51 and the earlier reports on PR47, PR48, PR58 and PR59 are by my own model. I checked how PR68 uses them and did not referee them afresh. I did recompute the main steps of PR63 §§2–5 and PR67 §§2–3.

## PR68 §§1–2. Finite setup and measurements

- **Signs and subtraction.** $L_n=\sum_j(A_j+B_j)$ and $e_n=-\Lambda_n$, so $D_n$ agrees with PR1. The density is the symmetric one needed for PR10 T-B and PR63. (R) fixes the scalar in $A$, since $S(A+c)RR^*=c\,d_uRR^*$. Hence $\|A\|$ in $C_*$ is well defined, and $bC_*$ is unchanged when the interaction is rescaled and $b$ is adjusted to match.
- **(U), (S), (H).** These match PR48 (U), [PR11 (S)](../../reconstruction/windows.md#3-the-vanishing-window-test) and [PR13 (1)](../../reconstruction/antipode.md). Only (H) may be restricted to multiples of 40.
- **(O).** The formula is [PR51.1 (2)](../../reconstruction/charged-order.md#1-two-windows-and-the-charge-between-them) with ordinary block traces and the weights $\log(d_ad_b)$. It needs the vector state and full simple support on all four words. Both are stated.
- **(V).** The definitions and the supremum over two independent sizes match PR63 (1). The inverse exists because (U) makes the unit ground simple at late sizes.
- **Quantifiers.** $b_+$, $b$, $I_*$ and the window pair are fixed before the size limit. The pair in (O) is existential in both directions.

## PR68.1. Step by step

- **⟨1⟩1.** $Z_n(2b_+)\le Z_n(b_+)$ bounds the ratio by $1/Z_n(b_+)$, so $Z_n(b_+)\le2-\delta$. One ground term leaves at most $1-\delta$ for the rest, which gives simplicity and the unit gap. $F_z\le d_zF_1$ from T-A bounds the weighted joint heat at $b_+$ by $\mathcal D^2Z_n(b_+)$. T-C step 2 needs only that bound and T-B (3), and gives heat growth with exponent one. T-B gives (II) on every puncture and alias. No joint gap follows here, and none is claimed.
- **⟨1⟩2, preparation.** W1 bounds every target puncture at $n$ by the **unit** functional at $20n$. Extra charged zeros and missing charges therefore do no harm. Simplicity is used only on unit rings. For (H), the violating sizes $20n$ with $n$ even are multiples of 40, so the restricted schedule suffices.
- **⟨1⟩2, waves.** PR63.5 steps 1–2 need (R), the symmetric density and the unit gap. All are available after step 1. They use neither preparation nor another puncture. The output is (III) with one $v$ on the full even schedule, as PR1 requires.
- **⟨1⟩3.** The order of deduction is sound. Steps 1–2 give (I), (II), (III), joint heat and $D_n\ge0$. PR48.2 step 2 substep 2 then gives the stress actions of PR47.1 with unit simplicity alone, before V5. PR58.1 turns a vanishing second joint energy into a nonunit zero and forces $\liminf f_n\ge\log2$ on an extraction for **every** fixed pair, which contradicts (O). PR59.3 uses the joint gap just obtained, joint heat and (I). It covers all labels on the full schedule. A nontrivial $\mathcal C$ has a nontrivial centre, so PR1 needs no separate second-energy test.
- **⟨1⟩4.** The unit remainder is at most $Ce^{-g(b_+-1)}$, so a large fixed $b_+$ gives (U). (S) holds at every fixed $b$. PR51.5 uses the joint gap, heat and (I) and allows the choice of a fixed pair with upper limit below $\log2$. The wave law makes the two-size expression in (V) tend to zero. The condition $\liminf J_n>0$ needs the positive ray charge supplied by the full PR1 theorem, and the step says so.
- **⟨1⟩QED.** The net, index, sector and time statements are those of PR1 §2 on joint subsequences. Only $v$ is asserted as an all-size limit.

## PR63 interface

- The columns are Hermitian with possibly negative eigenvalues. After centring, the Hessian at offset $r$ has weights $|X_{ab}|^2$ and the even common power $\sigma^{n-2}\ge0$. Summation gives the numerator $(1-z^n)(1-z^2)$ over $z((1-z)^2+4z\pi^2X/n^2)$. For $z<0$ the pole lies beyond $n^2/\pi^2$. Each term contributes with a positive sign to $-[0,X_1,X_m,X_l]C_s$.
- With $K(x)=C(x-1)$ the combination is $(32\cdot8-72\cdot3)C/5=8C=K(9)$. The contact term cancels because $32\cdot9=72\cdot4$. The equality case fixes $\rho_0$ at zero and then $\rho_s$ at $s^2/v^2$ by convexity of $4u/(9-5u)$.
- Equal-size comparisons allow different speeds on different extractions. The cross term $QQ'(J/Q-J'/Q')^2$ removes that freedom, so the independent sizes in (V) are essential to this proof.

## PR67 interface, checked as a red team

- **PR67.2 ⟨1⟩1, constant.** The profile has weight $k/2$ and $\sum_j(\sqrt{t_j}-\sqrt{t_{j-1}})^2=2k\sin^2(\pi/2k)$. Dividing PR10 (2) by the total weight gives $2\|A\|\sin^2(\pi/2k)$, hence $\limsup|a_n|\le\pi^2\|A\|/2$. The nonzero densities fit in $k$ cells, and the complement keeps the unit word action faithful.
- **PR67.2 ⟨1⟩3, ⟨2⟩1.** With $k=n/2$ the marked square has width exactly $n$. The powers $N-k$, $2N-n$, $n/2$ and $N-n$ are even because $4\mid n$. The inverse-turn unit row has positive weights, so both inequalities in (3) concern unit traces only. The Hölder exponents $\tfrac12$, $\tfrac{1-\theta}2$ and $\tfrac\theta2$ add to one.
- **PR67.2 ⟨1⟩3, ⟨2⟩2.** The map goes from the longer to the shorter ring, the direction supplied by the second inequality in (3). Physical time converts by $N/n\to1/x$.
- **PR67.2 ⟨1⟩4–5.** I recover $2(a-E_i)\le(a'-E'_i)/x+a''/(2-x)$ from $y\to\infty$ after the size limit at each fixed $y$. The energies $E_i$ are fixed before $x$, and $x$ before the second extraction. Both complementary images are nonzero, so one of them kills the simple ground at energy at most $C_*+\epsilon$. This does not assume a small hidden energy on the original ring.
- **PR67.3 ⟨1⟩1–2.** With $w\ge p>\tfrac12$ the probability drop is at least $(2p-1)e^{-b(C_*+\epsilon)}$. The trace norm is at least twice that. The bracket in (T) then has lower limit at most $\tfrac12+(p-\tfrac12)(1-e^{-b\epsilon})$ for every $\epsilon>0$, hence at most $\tfrac12$. The factor $\tfrac14$ is correct for the trace norm against ordinary block traces.
- **Scope of the interface.** The violating projection has representatives in any prescribed arc, so one window of the order pair suffices. Failure of (I) may start in any puncture. Its lift to the long unit ring needs only (U) and (R). No joint gap, wave law, stress or surviving charge enters.

## PR68.2. Step by step

- **⟨1⟩1.** (T) at $b$ gives $\liminf p_n>\tfrac12$, which is (U) at $b_+=b$, and PR67.3 gives (I). The rest of PR68.1 applies without (S) or (H). The colder density is obtained by squaring on the whole ring and then restricting, as PR67 requires.
- **⟨1⟩2.** The order is $b$ first, then the arc length, then the size. This matters because $e^{bC_*}$ grows with $b$. PR51.5 fixes the separation first and is uniform over both short windows, so one pair serves (T) and (O).
- **⟨1⟩QED.** The speed argument uses only the unit gap and (V), so (1) is unchanged.
- **Schedule.** (T) is proved on the full even schedule. The reduction to multiples of 40 belongs to (H) and is not claimed for (T).

## Attempts to break the equivalence

| attempt | outcome |
|---|---|
| **Sufficiency.** A charged zero invisible to unit purity and single-arc preparation | Excluded by (O). The product vacuum of [PR51.6](../../reconstruction/charged-order.md#5-what-this-number-sees-and-what-it-misses) has $f_n=\log\mathcal D$. For $\mathrm{Vec}_{\mathbb Z_2}$ this is exactly $\log2$, so strictness matters in PR58.1. |
| A hidden finite-energy phase with tiny thermal weight | Excluded by (S), (H) or (T). The factor $e^{bC_*}$ compensates for the weight. |
| Two speeds on one ring, or different speeds on different size subsequences | Excluded by the diagonal and by the cross-size part of (V), respectively. |
| A vanishing stress response, or a surviving first harmonic | Excluded by $\liminf J_n>0$ and by $F_n\to0$. |
| A puncture whose lowest energy diverges | Excluded by PR59.3 once the joint gap is known. |
| **Necessity.** Response mass escaping to infinite energy in a passing model | Harmless, since $A_n$ cancels it. The example is [PR64.1](../../reconstruction/response-estimates.md#1-dimers-with-a-nonzero-response-at-diverging-energy). |
| A badly chosen fixed pair or temperature | It may fail (O), (U) or (T). Necessity asserts only that good choices exist. |

## Scope

- The theorem covers the reflected class on **all** sufficiently large even rings. (R) is a restriction on the bonds. It is not shown to be necessary for PR1.
- All analytic measurements are on the unit puncture. The joint estimates are consequences of T-A, T-B, W1–W2, PR58 and PR59.
- The tests are asymptotic. A finite list of sizes proves none of them, and no passing bonds are supplied for a general category.
- In §5, $v=1/\lambda_0$ and ray charge $7/10$ agree with [PR14 F-A](../../reconstruction/families.md#1-a-family-on-both-sides-of-loop-value-two) at unit rate. The controls inherit the R63 inputs and are not used in either equivalence.

## Optional direct proof for PR68.2 ⟨1⟩2

*Proposed by the referee, unreviewed and not needed for the verdict.* It replaces PR67.3 steps 3–4 in the necessity direction.

**Inputs.** PR1 under §1. (S) at each fixed inverse temperature, from PR68.1 step 4. A fixed $b$ with $\kappa=\liminf_np_n-\tfrac12>0$. **Output.** (T) holds at $b$ on every sufficiently short fixed arc.

**⟨1⟩1.** For every segment $J$, $\tfrac12\|R_{n,b,J}-R_{n,2b,J}\|_1\le\sup_Q|\omega_{n,b}(Q)-\omega_n(Q)|+\sup_Q|\omega_{n,2b}(Q)-\omega_n(Q)|$ over effects $Q$ on $J$.

**Proof.** The second density restricts $\rho_{n,b}^2/p_n=e^{-2bD_{1,n}}/Z_n(2b)$. Test the difference of the two trace-one densities on its positive spectral projection and insert $\omega_n$.

**⟨1⟩2.** There is $\epsilon>0$ such that the left side in step 1 has upper limit in $n$ at most $\kappa e^{-bC_*}$, uniformly over segments with $|J|\le\epsilon n$.

**Proof.** Apply (S) at the two fixed temperatures $b$ and $2b$.

**⟨1⟩QED.** Fix an arc shorter than $\epsilon$. By step 2 the subtracted term in (T) has upper limit at most $\kappa/2$, so the lower limit in (T) is at least $\tfrac12+\kappa/2$.

## Diagnostics

Small exact diagonalisations only. They are not evidence for any limit. I used closed Fibonacci height rings of 4, 6 and 8 cells with $A=a(RR^*-\varphi^{-1}1)$ and $B=cRR^*$ at five pairs $(a,c)$, two with $c<0$, so that $S(B)$ is negative. The script was temporary and is not in the repository.

- $-[0,X_1,X_2,X_3]C_s$ was positive at 8 cells for all seven tested values of $s$. The inverse-energy mass bound held at harmonics 1–3.
- The bulk comparison of PR67.2 ⟨1⟩1 held for the three pairs of lengths.
- $F_6(B)^2\le F_4(B)F_8(1)$ held for unit traces, the identity, two bond projections and their complements, at three microscopic times.

**Not checked.** I did not rerun the repository tests or re-referee PR1–PR9, PR51.5 or PR47.1. The relative links and anchors in PR68 and PR67 resolve in the live tree.
