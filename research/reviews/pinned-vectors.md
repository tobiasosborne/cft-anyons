# Referee questions for L58

*16 December 2026. Writer’s record for [L58](../pinned-vectors.md). Independent review below.*

1. Does §1 use any two-interval duality outside the stated first case? Check the KLM hypotheses on the pasted circle representation, the side of the conjugate, transport direction and the extension from the line to seam windows.
2. Audit (2)–(3) with completely arbitrary phases on the exterior unitaries. Check that the input and the output use the same vacuum isometry and no superselection record persists in a discarded ancilla.
3. Try to make (5) fail using the moving $x_k$ or a nonuniform tail on the cutoffs. Check gate depth and window sizes on the dyadic partitions.
4. Distinguish the asserted support through zero from a strictly one-sided prefix and test whether a seam localiser in the second case could reach a distant bulk interval.

## Independent verdict

*17 December 2026. Sol. Reviewed under the stated net and exterior-identification hypotheses, with the circle extension in §1 made explicit.*

- The dyadic refinement needs a bounded number of layers. Shrinking old charts uses two colours and each insertion acts on a disjoint pair. In the rational case, KLM Corollary 39 applies to the pasted, locally normal, separable circle representation. Appendix B, Proposition 50 gives the line and circle correspondence. If $X$ is a summand of $\lambda_0$, the required isometry is its inclusion composed with the normalised coevaluation into $X\bar X$. The correction composes on the right, and $u_k\eta_k(b)=\eta_{k+1}(b)u_k$ gives the left gate $\lambda_{k+1}(u_k)$. To justify composition on an arbitrary wrapped arc, I amended §1 to transport the correcting charge into that arc's complement and then extend normally from the line pieces. On the first old cell the two localisations lie inside the cell and Haag duality gives the claimed bounded support for the correction. [KLM, Corollary 39](https://arxiv.org/pdf/math/9903104v2#page=27) and [Proposition 50](https://arxiv.org/pdf/math/9903104v2#page=38).
- The exterior frames can have independent phases at every size and source. The identity $d_{z,k}V_z^{a_k*}=V_z^{a_{k+1}*}$ cancels them at the step. On an exterior corner, $V_w^{a_k*}TV_z^{a_k}$ commutes with the vacuum algebra of the complementary arc, and the same frame identity gives the reverse comparison for $T^*$. A wrapped corner may use both sides of zero. One vacuum range $W_kH_0$ serves every sector; the frame changes act within it.
- The polar errors are controlled in operator norm on each whole finite cutoff. The possible motion of $x_k$ costs at most its uniform norm times the old projection error. After applying the exact infinite-spin identity, the remaining error on a fixed input is controlled by $TP_{z,k}-P_{w,k}T$ applied to that input, which tends strongly to zero. This applies to adjoints and full outputs. The independent finite-spin gate approximations are made on a finite-dimensional input at each stage, with the same choices for all common gates.

The focused frame test in `test_pinned_time.py` passed. It exercises unrelated frame phases and detects a missing last gate. The normal extension and summable cutoff estimates are analytic arguments.
