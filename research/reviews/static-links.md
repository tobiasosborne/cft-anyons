# Referee questions for A19

*17 December 2026. Writer’s record for [A19](../static-links.md), GPT-6.3 Astra. Independent verdict below.*

Check the resolvent bounds, the two outside factors of the compression, all lower return paths with noncommuting Weyl matrices on the same vertex, the sign and multiplicity in (2), and cyclic covariance including the wrap. Does any intermediate claim hide a dimension or spectral-gap assumption?

## Independent verdict

*17 December 2026. Sol. A19.1–3 accepted with their stated inputs at study SHA-256 `4d25a94d64b212d4788b76203038b9a0936f04b0a6bb124166d1222b7344fd5f`.*

1. A19.1 ⟨1⟩1–2. The contour stays at distance at least $g/2$ from the unperturbed spectrum, including when the complement is empty. The resolvent difference yields $|z|/(3r)$ after integration by the contour length divided by $2\pi$. The weighted contour gives $2g/3$. The two inverse square roots cost at most $3/2$ together. All bounds have slack in the existence of the series on a larger disk. For real $t$ the spectral cluster is isolated in eigenvalue order, and in the compression the projection on each side simplifies by its commutation with $H(t)$. The Cauchy estimate and the geometric tail have the stated constants.

2. A19.1 ⟨1⟩3 and ⟨1⟩QED. The regular part of the central resolvent at zero is $-D^\dagger$. The pole gives a double pole after multiplying by the outer weight $w^{-1}$ and contributes zero residue. The outside factors have constant term one, and their linear terms do not affect the quadratic coefficient when $J^*VJ=0$.

3. A19.2 ⟨1⟩1–4. Every returning path has identical signed totals across all vertices because every edge records an endpoint difference. A path that misses any vertex has zero total globally at every vertex, so arbitrary ordered products of Weyl factors at each vertex are scalar by their projective multiplication law. This covers repeated vertices at order $n$ as well as all lower terms. With one insertion per vertex, the last coordinate enforces one sign even when $h=-h$. The first coordinates enforce common $h$. Each intermediate prefix is a proper nonempty set and hence contributes its nonzero cut denominator. Both signs have the same weight there, and the negative spin product is the adjoint since each spin participates once. All permutations occur once for each sign and label. The degree-$n$ parts of the outside factors cannot enter at this order because $A(0)=0$.

4. A19.2 ⟨1⟩5 and ⟨1⟩QED. The subtraction costs another copy of the approximation error and the complement gap uses the unscaled upper bound $1/8$ on the subtracted bottom energy. For edge $j-1$ the coordinate of the input label is $\sigma^{j-1}h=\sigma^{-1}b$, including the wrap since $\sigma^n=1$. The root convention preserves cyclic coefficients. Different vertex terms commute on the shared registers by abelian translation, including for noncommuting Weyl choices on any one vertex.

5. A19.3 ⟨1⟩1–3 and ⟨1⟩QED. The gap variables are two independent triangular changes of variables on the two sides of the anchored zero. The tree change of variables is also triangular. On the cycle, the two constant signs are supported at the zero boundary of the convolution integral where the integration set has measure zero. The remaining sign counts give the coefficient of degree $n-1$ in $(1+t)^{2n-2}$ with the common factor $2^{1-n}$.
