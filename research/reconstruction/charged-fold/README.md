# Which closed-trace estimates would exclude charged vacua and unbounded heat?

*PR157 and PR158 · 23 December 2026 · GPT-6.3 Astra, with additions by Claude Opus 5.6. [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** The [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) asks for a face $F\ge0$ with $S(F)=F$, for every nontrivial unitary fusion category, that has bounded heat and a strict joint trace ratio along one doubling orbit. Which finite comparison bounds the charged levels, and which single trace bounds the heat?

**Answer.** Two sufficient tests, each for an arbitrary unitary fusion category with $\mathcal D>1$.

- **PR157.** On a strictly positive face, the return over $n$ periods on $2n$ sites splits into two completely positive maps on one entire half-ring. If a positive part of this return traces the half-ring out at both ends, a charge loses norm by an averaged half-braiding. Suppose that at each late size of an orbit there are such terms, admissible in the sense of (9) on **all** central blocks and the seam. Suppose also that the scaled unit gap $\mathsf g_n$, the averaged crossing loss $1-\eta_n$ and the weight $\mathsf m_n$ in the unit vacuum have positive lower bounds that do not depend on the size. Then (10) keeps every charged level a uniform scaled distance above the vacuum. Positive values at each single size are not enough. The full orbit criterion, with its separate heat bound, is stated by the [three hypotheses of E](#what-each-condition-covers).
- **PR158.** If the turn holds on a full arithmetic progression of sizes, $\limsup q_n(n)<1+1/\mathcal D$ bounds the scaled finite-size energy and the heat.

**No face is shown to satisfy all three hypotheses of E.** The contracting projection of [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) satisfies the square threshold, with $q_n(n)=1$ and a constant limit that has charged ground states. No other face is shown to satisfy it. No fixed member, conformal limit, marked return, preparation or readout is constructed. The PR151 conjecture and [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stay open.

**Review.** Acceptance and the hashes of the files are recorded only in the [review directory](../../reviews/reconstruction/charged-fold/). The [change log](../../reviews/reconstruction/charged-fold/provenance.md) compares this edition with the texts that were first reviewed. Until a signed verdict there accepts an output of this edition, the edition is proposed.

## Outputs

Here $\lambda_n=\|T_n\|$, $\Lambda_n=\log\lambda_n$, $q_n(t)=\lambda_n^{-t}\operatorname{Tr}T_{1,n}^t$ and $f=\lim\Lambda_n/n$. The bounds of $F$ are $0<aI\le F\le bI$.

| Output | Statement | Scope |
|---|---|---|
| [A](fold.md#1-inputs-and-the-two-folds) | $LR'$ on the row of $p$ is similar to $T_{p,n}^n$, for two completely positive maps $L,R'$ on $\operatorname{End}(XZ)$, $X=u^n$. | Strict $F=S(F)$, every even $n\ge4$, every simple $p$ |
| [B](fold.md#2-a-loss-fixed-by-the-category) | The average of the crossing of $p\ne1$ with weights $d_i^2/\mathcal D$ vanishes. So $\eta(\omega)\le1-\min_i\omega_i\mathcal D/d_i^2$. | Categorical. The vanishing is a case of [L6 §1 (E)](../../tube-product.md#1-setting) |
| [C](fold.md#3-a-contribution-to-the-transfer-that-mixes-charges) | $\max_{p\ne1}\|T_{p,n}\|^{2n}\le\operatorname{spr}\big(P_1-(1-\eta)D_1\big)$. | One size, under (4) on **all** central blocks |
| [D](fold.md#4-finite-simplicity-and-a-lower-bound-with-its-size-dependence) | Simple unit top for even $n\ge4$, with $(\lambda_n^{(2)}/\lambda_n)^n\le1-(a/b)^{2n^2}$. Simple joint top for even $n\ge2r$, with loss at least $(1-\eta_0)(a/b)^{3n^2}$ in $2n$ periods. | One size. No uniformity in $n$ |
| [E](fold.md#5-a-scale-independent-comparison-if-the-unit-vacuum-sees-a-positive-contribution) | $\max_{p\ne1}(\|T_{p,n}\|/\lambda_n)^{2n}\le1-\frac12\min(\mathsf g_n,1-\eta_n)\,\mathsf m_n$, with $\mathsf m_n$ tested by unit traces up to $q_n(ln)-1$. | One size, under (9) on **all** central blocks. For an orbit, conditional on three uniform hypotheses |
| [R1](fold.md#6-in-the-contracting-chamber-the-third-hypothesis-fails) | Every $\mathcal C$ has strict faces that satisfy hypotheses 1 and 2 of E and for which $(1-\eta_n)\mathsf m_n\le17\mathcal D\varepsilon_n\to0$ for **every** choice of terms. | The contracting chamber of PR151 VR3 |
| [S](square.md#1-square-test) | $f$ is finite. If $\sup n(\Lambda_n-fn)=\infty$ then $\limsup q_n(n)\ge1+1/\mathcal D$. The strict reverse inequality gives (Heat) and a uniform scaled *unit* gap. | Data (F), nonzero with exact turn at **all** pairs of sizes of a full arithmetic progression |
| [T](square.md#2-sharpness-when-a-fixed-involution-implements-the-turn) | A local positive face with $q_n(n)\to1+1/\mathcal D$, $\pi_n(K)\to1$ and $1+\varepsilon_n\sim d_u^n$. | $S(F^\sharp)$ is a **conjugate** of $F^\sharp$ by a fixed involution, and $S(F^\sharp)\ne F^\sharp$. Outside the literal cone |
| [P1–P3](additions.md) | P1. A lower bound $1+2e^{-4\pi}$ on the square trace under a Virasoro limit. P1.1. When the time unit is fixed. P2. S fails for data on one doubling orbit. P3. The literal companion of T. | Additions by the referee, used by no other output |

## What each condition covers

- **All blocks.** (4) and (9) compare completely positive maps on $\operatorname{End}(XZ)$ with every central label and the seam crossing. Unit traces measure the weight of a contribution that is already admissible. They do not test admissibility. For (4) the ordinary word inequalities $x\otimes x^\vee\le M$ and $y^\vee\otimes y\le M$ suffice.
- **The marked contribution** in PR157 is a completely positive lower part of the unchanged transfer. It is no charged insertion and no marked return.
- **The three hypotheses of E** are $q_n(n/2)\le B_{\rm h}$, $q_n(Kn)\le2-\delta$, and terms in (9) with $1-\eta_n\ge\epsilon$ and $\mathsf m_{n,l}-(q_n(ln)-1)\ge\epsilon$, with all constants fixed before the size. By R1 the third carries the content.
- **Sizes.** E and the charged exclusion use one doubling orbit. S uses a full progression, and P2 shows that dyadic data are not enough for its conclusion.
- **The turn.** S uses the exact turn of closed traces. The PR151 conjecture concerns the literal condition $S(F)=F$ on the face. T satisfies the first and violates the second.

## What failed or stays open

- **Strict positivity.** It gives a simple joint vacuum at each large size, with a margin of order $\exp(-O(n^2))$. By R1 it gives no uniform joint gap.
- **The strict square threshold for large $\mathcal D$.** Suppose the unit levels along some sizes have a limit list that contains the spectrum of $2\pi(L_0+\bar L_0)$ on $V_c\otimes\bar V_{\bar c}$, the unitary positive-energy vacuum modules with $c,\bar c>0$, in units with speed one. The two nonzero, independent descendants $L_{-2}\Omega$ and $\bar L_{-2}\Omega$ then force $\limsup q_n(n)\ge1+2e^{-4\pi}$. The threshold is violated once $\mathcal D\ge\frac12e^{4\pi}\approx143\,376$. So under this normalisation the test cannot prove heat for all categories. See [the conditions](square.md#3-application-and-limits).
- **The ratio without heat.** T shows that the joint ratio and a fixed unscaled joint gap do not give (Heat) for general data (F). Whether this can happen for $S(F)=F$ is open.
- **A uniform weight.** No simultaneous all-size lower bound on $\mathsf m_n$ and $1-\eta_n$ is proved here for any face. This is the missing estimate for PR157.

## Dependencies

| Input | Used in |
|---|---|
| [A1, A2 item 1](../../annulus-lattice.md#2-results), [A24 §1](../../turned-strip.md#1-the-cut) | A, C, T, P3 |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) through [PR151 VR0](../vacuum-return/closed.md#1-families-of-transfers) | A, E, S, T, P2 |
| [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), existence of $u$ | A, T |
| [PR103 §1](../branching-turn.md#1-two-cuts-and-a-positive-eigenmatrix), [PR125 S4](../rg/spatial.md#4-the-square-recursion-and-its-actual-cylinder), cuts and the diamond | A |
| [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [VR3](../vacuum-return/doubling.md#1-the-inequality), [VR5, VR5.1](../vacuum-return/limits.md#2-the-joint-test) | E, R1, S, T, P2, P3 |
| [A73.2 ⟨1⟩3 ⟨2⟩2](../../turned-components.md#2-how-many-different-labels-see-the-vacuum) through [PR155.0 ⟨1⟩6](../finite-return-rank/README.md#1-complete-two-way-presentations), [PR140.2](../gap-heat/README.md#3-doubling-the-strand) | T |

Overlap with PR119 C, PR123 §1, PR124 Output 8, PR125 S6a and L6 is stated at the [comparison after D](fold.md#4-finite-simplicity-and-a-lower-bound-with-its-size-dependence) and at [Output B](fold.md#2-a-loss-fixed-by-the-category). No literature search was made and no numerics were used.
