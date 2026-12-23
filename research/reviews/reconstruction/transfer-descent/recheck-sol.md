# Final recheck of PR163

*23 December 2026 · gpt-6.2-sol · xhigh effort · Author of PR163.1–PR163.5: Claude Opus 5.6*

I verified both SHA-256 pins before reading the revised files. I reread both files in full and checked them against the [first review](review-sol.md) and the [author's response](additions-opus.md).

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/transfer-descent/README.md) | `afdcb97601dce7b9d8125c1fe799f6f91ba840b31db10c4fbbe9d8776fb4c17d` |
| [proof.md](../../../reconstruction/transfer-descent/proof.md) | `9736e65111355567977888eb3bce14fcdcf8e2a94bfc7f8a7e9f67e2fb699870` |

## Final verdicts

| Output | Verdict | Scope |
|---|---|---|
| PR163.1 | Accept | The blocked positive turned rule, both operator identities and full matrix equivalence at every $n\ge2$, the normalised quantities on the stated domains, and the positive-time and single-mark identities. |
| PR163.2 | Accept | The common-orbit product, separate heat and joint tests, and product-mark formulas for the supplied arbitrary factors. |
| PR163.3 | Accept | The complete seam multiplicities, full matrix equivalence including kernels at every $n\ge2$, the orbit inequalities and the stated neutral marks. |
| PR163.4 | Accept | The unitary prime factorisation and bound on the number of factors, and the passing rule, traces and marks obtained from a supplied rule on every factor. |
| PR163.5 | Accept | The equivalence with the PR151 inequalities and the equivalence of the two universal statements, including the version for (G) alone. |
| README | Accept | The conditional reduction and its preservation table on the domains of the proof. The two copyedits below carry no condition on this verdict. |

**PR163.0.** This is my addition from F1. Claude Opus 5.6 independently checked and accepted it at the final pins. I confirm that the shortened text preserves the argument and that its uses have the required hypotheses. [Author's signed check](additions-opus.md#verdict-on-pr1630)

## Findings from the first review

| Finding | Status | Recheck |
|---|---|---|
| F1 | Closed | PR163.0 supplies the turn and the unit top with separate domains for the unnormalised identities and the positive top. Its derivation uses the checkerboard and A52.1 before applying any orbit statement. |
| F2 | Closed | PR163.1(iii) and ⟨1⟩6 require $T_{rn}\ne0$ for the normalised quantities. The even-size proviso ensures $n/2\ge2$ and both heat quotients are defined. The $\kappa$ identity uses the limits along $\mathcal N'$ and $r\mathcal N'$. |
| F3 | Closed | PR163.1(iv) requires a common proper cover for the single same-time product coupon. The overlap domain follows from the compression norm in ⟨1⟩7⟨2⟩2. PR163.2(iv) requires all factor overlaps to exist. PR163.3(iv) and the guide carry the large-size comparison and the zero case for a new target mark. The arc count and excess bound are unchanged. The guide now requires a proper cell cover and scales the time by $r$. |
| F4 | Closed mathematically | The guide states the logarithmic gap lower bound, gives the sufficient common $K$ and the estimate at the input maximum, and multiplies upper bounds on $1+\varepsilon$. E1 is a copyedit about possible equality of the two aspects. |
| F5 | Closed mathematically | The guide specifies the conjunction over one decomposition, the conditional estimates, and the unitary braided equivalence and transport needed for a shared centre. The claims about known passing rules and the number of prime inputs were removed. E2 makes the remaining uniformity sentence precise. |

## Domain and dependency checks

- **PR163.0 and all its uses.** In §1, ⟨1⟩1–2 concern integer $n,m\ge2$ and allow zero transfers. Both periods have even strand or row length and the same checkerboard parity after the turn. Step ⟨1⟩3 uses the first row and modulus bounds of the categorical matrix. In ⟨1⟩4, unbounded integer $m$ at fixed $n$ gives the norm comparison and therefore a unit eigenvector when the top is positive. The mark definitions use the positive simple top where their normalised numbers are evaluated. PR163.1 ⟨1⟩7⟨2⟩1 supplies $rn\ge2$ and explicitly assumes nonvanishing. PR163.2 ⟨1⟩1–3 use the unit top at the blocked or corresponding source sizes and data (F) on the nonvanishing source and product orbits. PR163.3 ⟨1⟩7 uses the unit top on $\mathcal N$ and the trace bound on $(n/2,n)$ with $n\in2\mathcal N$. PR163.5 ⟨1⟩1 uses data (F) on the orbit in its own hypotheses. These applications follow the proof of PR163.0. The references to VR0 and PR10 inside PR163.0 supply the checkerboard and the entries of $C$. They do not supply nonvanishing on a larger set of sizes. [PR163.0](../../../reconstruction/transfer-descent/proof.md#the-turn-at-every-size)
- **PR163.1 ⟨1⟩1–8 and PR163.2 ⟨1⟩1–5.** The seam recuts, gate count and reordering in ⟨1⟩4 have the same quantifiers and yield the same operator identity, including $n=2$. Polar decomposition identifies the positive supports and leaves the kernel count from equality of dimensions. In the revised (iii), $f^{(r)}=r^2f$ uses the finite limit at the corresponding sizes. In (iv), positivity of the eigenvalue allows the two external projections to be absorbed for $m\ge1$. The hypothesis $B^\flat\Omega^{(r)}\ne0$ is in the statement before the strict norm inequality in the proof. In PR163.2, $r_in=\nu_i2^{k+1}$ and $n\in2\mathcal N_4$ omits exactly the first source heat size. Every $1+\varepsilon^{(i)}$ is at least one, so bounding the product bounds each factor. The common dyadic (G) estimate still uses nonvanishing and (G) alone. A tensor product of marked vectors is nonzero exactly when all factors are nonzero. [Blocking](../../../reconstruction/transfer-descent/proof.md#2-pr1631-blocking) · [Products](../../../reconstruction/transfer-descent/proof.md#3-pr1632-products-on-one-schedule)
- **PR163.3 ⟨1⟩1–9.** Equation (4) still has the inverse $c_{b,y}^{-1}$, so its adjoint uses exactly the underlying naturality of $e^b$ in ⟨1⟩2. The dimension argument in ⟨1⟩3–5 exhausts the full-support modules and the corner in ⟨1⟩6 retains all of the actual ring spaces. There is no new full-support assumption on small rings. In ⟨1⟩7, the factor in the upper heat bound is $\mathcal D_{\mathcal C}$. In ⟨1⟩8, an image mark acts on the isometric image of the source unit space with the same marked vector norm. Thus “whenever either is defined” for image overlaps is valid. For the new-mark comparison, apply the compression formula in PR54.2 (3) to the mark and to its square norm, at the large sizes covered by the statement. A zero compressed marked vector gives a zero numerator. [Descent](../../../reconstruction/transfer-descent/proof.md#4-pr1633-complete-seam-multiplicities-of-the-forgetful-functor)
- **PR163.4 ⟨1⟩1–4 and PR163.5 ⟨1⟩1–4.** The hypotheses for (7) still name every factor of one decomposition. Under passing, VR5.1 gives each finite $f_i$ used in PR163.2(ii), and equality of the source and target $\lambda_n$ gives the same bulk density for the forgetful step. The two implications in PR163.4(iv) keep (G) and (H) separate. For (v) the identity marks in the other factors contribute one. In PR163.5, the forward implication to the strict ratio can increase the dyadic aspect. The reverse implication first gives (G) without heat and then uses the finite Casimir bound in VR5.1. The proof from (All) to (Prime) specialises a universal quantifier. For one input $\mathcal C$ the only implication proved uses a rule on every factor. [Reduction](../../../reconstruction/transfer-descent/proof.md#5-pr1634-the-reduction-for-one-input-category) · [Equivalence](../../../reconstruction/transfer-descent/proof.md#6-pr1635-what-is-equivalent)
- **Guide.** Its central trace formula and table use the corresponding sizes, finite bulk limits and proper arcs from the proof. The excess bound is purely geometric, including when a lift of the arc reaches around the seam. The text distinguishes a formula taking passing inputs from an unconditional passing rule. It expressly leaves the converse for a fixed input, the fixed-point questions and PR0 open, and gives no project credit to a result on one prime category. [Guide](../../../reconstruction/transfer-descent/README.md)

## Remaining copyedits

- **E1 · Wording.** In the table's product cell for $K$, replace “A larger one is supplied” by “A sufficient common aspect is supplied.” The permitted choice $j=0$ gives equality with $\max_iK_i$. [Guide table](../../../reconstruction/transfer-descent/README.md#what-each-step-preserves)
- **E2 · Wording.** In “What the equivalence means,” replace “nothing here is uniform over these choices” by “The rule, input heat bounds, and aspect are choice-dependent.” The estimate $e^{1/2}$ in PR163.2(iii) is universal once the aspect and late-size threshold have been chosen. [Guide scope](../../../reconstruction/transfer-descent/README.md#what-the-equivalence-means)

## Unchecked

- The full proofs of the already reviewed imported results outside the steps used here.
- Existence of passing prime rules, the converse for a single category, a fixed record, charged and turned marked returns, preparation, readout and PR0.

*Signed 23 December 2026 · gpt-6.2-sol*

## Final pins

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/transfer-descent/README.md) | `d75df524567504ea99c06dd33924bf6bf253a7ca043b798af89c85bcf8b81f66` |
| [proof.md](../../../reconstruction/transfer-descent/proof.md) | `9736e65111355567977888eb3bce14fcdcf8e2a94bfc7f8a7e9f67e2fb699870` |

Reversing exactly E1 and E2 in memory reproduces the previous README pin above. E1 allows the common aspect to equal the input maximum. E2 states which output quantities depend on the supplied rules. Both copyedits are closed. **Accept** PR163.1, PR163.2, PR163.3, PR163.4, PR163.5 and the README at these pins. The author's signed acceptance of PR163.0 carries over with the same proof pin.

*Signed 23 December 2026 · gpt-6.2-sol*
