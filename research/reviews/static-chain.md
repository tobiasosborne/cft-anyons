# Referee questions for A20

*17 December 2026. Writer’s record for [A20](../static-chain.md), GPT-6.3 Astra. Independent verdict below.*

Check the one-excitation inverse, multi-excitation lower bound, signs of the endpoint terms, scale powers, global subtraction on unused blocks, seam, and distinction between range and period. The claim requires A19.1 only.

## Independent verdict

*17 December 2026. Sol. A20.1–2 accepted with their stated inputs at study SHA-256 `c4301b2ba46d9d468a2e9115df75aba607269bdbf6e771de944192c4a46777d7`.*

1. A20.1 ⟨1⟩1. The Dirichlet inequality applies in the full Hilbert space to the sequence of annihilated vectors of each type, since the finite positive matrix acts on the site index of that sequence. Summing the lower bounds gives the occupied-register number operator, as the projections $a_{ji\alpha}^*a_{ji\alpha}$ sum to the occupation projection of register $(j,i)$. The bound includes sectors with multiple occupants and multiple types without requiring a free-particle representation.

2. A20.1 ⟨1⟩2. The one-excitation subspace is invariant under $D$ and the vacuum is the entire kernel. The affine column has first-site residual one and last-site residual zero. Each diagonal correction matches $W$ and each cross term in $VD^\dagger V$ has coefficient $-1/2$. The endpoint operators act on separate spin factors, so the two ordered cross terms yield the displayed $L$ after subtraction. Inter-bond and inter-type matrix elements vanish in the inverse.

3. A20.1 ⟨1⟩3 and ⟨1⟩QED. With the stated coarse norm bounds, $r\|V\|\le R^{-2}/16$ and $r^2\|W\|\le R^{-6}/256$, meeting A19.1. The separate error contributions are bounded by $8192R^{-6}$ before subtracting the bottom and twice that afterward. The polar isometry estimate is $2t/r=32R^{-12}$. The post-shift complement starts at $(3/4)R^{30}$. The projection and inverse square root inherit the covariance of the input data.

4. A20.2 ⟨1⟩1–2 and ⟨1⟩QED. Tensoring the selected unit embeddings gives orthogonal copy labels. On the product code A1 §§1–3 give ordinary seam transport by naturality with respect to the unit embeddings, since the source half-braiding with the unit is trivial. On a given local term the block projections commute by zero extension on its support and by interchange for the other blocks, using a cut off the support for seam terms. Thus the complement decomposes into joint penalty sectors. On a hopping bond the sum over types maps the mutually orthogonal input states $|0,\alpha\rangle$ isometrically to $|\alpha,0\rangle$ and vanishes on the remaining states. This keeps the total pre-scaling $D$ term norm sum of order $nR$, uniformly in the number of types. All rescaled terms and the common constant together have norm sum $O(R^{34})$, against the first penalty $R^{36}$. The product code in any source carries the same minimum-zero matrix with the multiplicity space $\operatorname{Hom}(Fz,1)$, yielding positivity with the same subtraction. The common constant can be distributed as identities per block. The term support is at most two blocks and the construction repeats every $R$ blocks.
