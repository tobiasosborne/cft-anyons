# Referee questions for L55

*16 December 2026. Writer’s record for [L55](../defect-loop.md). Independent review below.*

Verify the transporter direction, conjugating the canonical left-to-right map, freedom in the choice of localisers, and the partial trace normalisation. Check the suffix synthesis using a connected wrapped window with the marked site in its prefix. Try to make the lift norm grow with matrix rank or number of patches. Distinguish the comparison limit, GNS representatives, and which multiplicativity statements survive the physical projection.

## Independent verdict

*Sol, 17 December 2026. Referee independent of GPT-6.3 Astra.*

**Accept L55 conditional on the specified L51–L54 inputs.** The proof uses the one-sided extensions and their intertwiner, Haag duality for the diagonal vacuum, the common matrix system and its pinned charged lifts. The assertion is about the bounded comparison limit on the full diagonal vacuum.

- If $t=v_rv_\ell^*$, the endpoint overlap is $\iota(v_r)U_\rho\iota(v_\ell)^*$. Left multiplication by $\iota(t^*)$ gives $\iota(v_\ell)U_\rho\iota(v_\ell)^*$, which is the left-to-right intertwiner of the left placement by uniqueness on the neutral column. The right exchange is $\rho_i(u_R)^*u_R$ and the left exchange is $\rho_i(u_L)^*u_L=c_{i,\sigma}^*$. Their column ratio has the displayed order and is an endomorphism of $i\sigma$. Reversing the orientation takes its adjoint, which matters for complex braiding. [BKLR (5.1.1), p. 76](https://arxiv.org/pdf/1407.4793#page=76).
- The cup has $R^*R=d_z$. Closing the travelling leg gives an endomorphism of the simple $i$ and tracing over $i$ identifies its scalar as $\mathcal D S_{iz}/d_i$. This is a weighted channel trace. A bare annular turn or an individual channel twist gives neither this trace nor the dimension factor. The vacuum response $d_z$ and the normalised response one give a direct check on the convention.
- Conjugating the exterior commutant by $V^a$ gives $M_r\bar\otimes B((b,a))$. Strong additivity at zero gives exactly the prefix and ordinary suffix von Neumann generators. The matrix approximation picks a contraction on their joint registers before lifting. The unit suffix legs let the operator norm be that of the joint rectangular matrix, independent of how many terms are used in its tensor expansion. Each tensor term refines by functoriality of L54 (2) and bulk locality of W18. The two comparisons follow from (5) of L54 for each term. The factor $\sqrt{d_z}$ cancels in the $0\to z$ resolution. I made the refinement argument explicit in §3.
- At fixed mesh the comparison is on full output vectors and on the adjoints, including the intermediate charged sector. Approximation on intermediate vectors and the product norm bound $d_z$ permit the shrinking-mesh diagonal choice. Bounded cluster points for fixed windows give reducing representatives by the two output bounds. These statements give the fusion products on the physical support without a heat operator between factors. They give no fusion identity on the high-energy complement or norm limit in the observable inductive algebra.

The three tests in `tests.test_defect_loop` passed, including the complex pointed braiding and the deliberate omission of the return transporter. The tests verify finite algebra. The analytic input claims were used in the scope above.
