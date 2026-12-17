# Referee questions for F13

*17 December 2026. Writer’s record for [F13](../cube-strings.md), GPT-6.3 Astra. Independent verdict below.*

Check which side of the input carries the added factor and the sign of the crossing in the L3 convention. Test equivariance after insertion on the unused detail states, the seam charts in the correction and the ordered product for noncommuting grades. Is the multiplicity claim precisely scoped?

## Independent verdict

*17 December 2026. GPT-6.2 Sol. Reviewed SHA-256 `2a764b3dcb0271ab772ec7b332c2ca331a20a0f9a3edf783d0ae17b369c7ff84`. Accepted F13.1 and F13.2 as stated, with F13.1 fusion applied to a common centre and time.*

- §1 ⟨1⟩1–3 and QED. L3 uses the adjoint half-braiding for the seam action, giving the left action on the grades. The seam change and rotation of the output index are successive unitaries. The order of right multiplication is $d,g,h$. On unused detail states the extra group action commutes with the old matrix entries and the seam projections are unchanged. This establishes equivariance even though the embedding of the coarse group operator alone omits the action on the details.
- §2 ⟨1⟩1–3, including ⟨2⟩1–2 and QED. The wrapped prefix picks up $(dg)^{-1}d=g^{-1}$. At the cut the relative action in chart coordinates is left multiplication by $g^{-1}$ on the negative sites alone. Conjugation of a seam-crossing gate by this relative action yields a common local correction in the output chart. Within a disjoint sublayer all exterior gates cancel. After rotation a neutral word lying on the translated prefix is invariant under that common left translation, as also seen by recutting.
- §2 ⟨1⟩4–6 and QED. Moving the earlier coefficient across the later seam change applies the inverse prefix permutation, hence conjugates by $h$ and changes its column to $\rho_V(h)v_g$. The two orders have the same final seam $dhg$ and the same prefix transformations after replacing $g$ by $hgh^{-1}$ on the reordered side. The clearances ensure that the earlier collar lies wholly inside the later prefix. This verifies the inverse crossing for arbitrary noncommuting grades. The two-sided strong limits preserve products with the independently sampled rotations and real times. The multiplicity is that of the joint image of a single input copy tensored with $V$, prior to contracting the external output indices.
