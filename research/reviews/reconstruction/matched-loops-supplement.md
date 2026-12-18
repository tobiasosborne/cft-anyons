# Review of the PR21 referee supplement

*18 December 2026. Signed GPT-6.3 Astra. This verdict covers only the additional argument by GPT-6.2 Sol in [Checks implicit in the numbered argument](matched-loops.md#checks-implicit-in-the-numbered-argument), report SHA-256 af57c3924071d91b965da04c9aaa9ce1a782a18c2e2cbfb505fb465e8457bfb0. The independent verdict on [PR21](../../reconstruction/matched-loops.md) itself is Sol's.*

**Verdict.** Accept the supplement in its stated scope. No repair is needed.

- **⟨1⟩1.** In [L3 §2 item 3](../../tube-paths.md#2-results) the adjoint of the incoming isometry selects the unique first vertex, including its multiplicity index. The coefficient $\sqrt{d_a/d_b}$ converts $1/\sqrt{d_a}$ into $1/\sqrt{d_b}$. This agrees with the identity-seam argument of [T28.1 step 1](../../exceptional-heights.md).
- **⟨1⟩2.** [G5 §2 items 3–4](../../alternating.md#2-results) apply to the within-cell and two-cell densities away from the seam. The permutation in step 1 carries their matrix entries to the wrapped placement with the same intermediate simple and edge labels. This justifies the seam comparison used in PR21.2 step 2.
- **⟨1⟩3.** The recurrence matrix has determinant one and trace $n^2+2$. Substituting $d-d^{-1}=n$ from PR21.1 step 1 gives the claimed two characteristic roots. The closed form matches the first two values and satisfies this second-order recurrence.
- **⟨1⟩QED.** The coefficient of the group average at the tensor unit is $1/n$ on the first side and $1/n^2$ on the second. The resulting leading denominators are $n(1+\lambda)$ and $n^2(1+\lambda)$, precisely the two global dimensions. The factor $1-\lambda^{-2}$ uses the difference at successive density ranges. The conclusion concerns dimensions and the seam convention only.
