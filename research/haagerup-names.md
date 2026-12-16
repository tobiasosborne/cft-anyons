# Can the two equal-character Haagerup sectors be named from finite data?

*16 December 2026. HJ7, by GPT-6.3 Astra. [Conditional review by Gemini 4 Neon](reviews/haagerup-names.md).*

**Question.** The local measurement of [HJ5](haagerup-tops.md) distinguishes two representations without saying which is $a$ and which is $c_0$ in the centre. Is the extra bit in [HJ4](haagerup-annulus.md) a necessary input?

**Result under the inputs below.** It can be recovered by a terminating procedure under the preprint assumptions of HJ4, given the finite algebraic embedding there and computable unitary tensor and braiding data for the labelled centre. The key is to start with a single different sector $b$ which is present in the ambient vacuum and whose square contains every simple once. We give the algorithm and proof of termination. We have **not** run the full algorithm to output the sign.

## 1. Find the first transition inside the lattice vertex algebra

Use the embedding $S\subset V'=V_{E_6\oplus A_2}$ of HJ4, including the compatible algebraic PCT data. In addition to HJ4 §1 we use [Arhancet II, Theorem 5.6(2), p. 30](https://arxiv.org/pdf/2611.03560v2#page=30) with [III, Theorems 5.1 and 6.1, pp. 23–25](https://hexagonmath.org/pdf/2611.00164v1#page=23). These identify the restriction of the vacuum of $\mathcal A_{V'}$ to $\mathcal A_S$ as $0\oplus b$ with $b$ irreducible. Here $b$ has lowest energy one, top dimension 80 and statistical dimension $1+3d_\rho$. It is uniquely identified before choosing the order of $a,c_0$.

All needed inclusions on these two summands can be computed grade by grade. Use the algebraic oscillator basis of $V'$ and take the orthonormal span of the strong words of $S$ of the given weight, using HJ4 §1. It is finite and directly computable. Take the orthogonal complement in the same ambient grade. Use **this** model for the $b$ sector, whose closed smeared operators are the restrictions by the above comparison. The ambient net has computable local contractions by [L19](net-resolvents.md) in the vacuum, applied to the Cartan and root currents with the estimate from HJ4 §2. The simultaneous contractions for $S$ are likewise computable in this model and in all remaining irreducibles by [L20](net-algebraic.md) and L19. These computations use no label of the ambiguous pair.

For each small rational arc search for an ambient local contraction with a nonzero column from the vacuum of $S$ into the $b$ summand. [L28 §3](net-localisers.md) gives termination, and §§1–2 then compute a unitary localiser for $b$. There is no assumption of a bounded field creating a prescribed primary vector exactly.

## 2. Split the square

As verified from the central matrix in [L26 §3](central-blocks.md),
$$
                 b\otimes b\simeq\bigoplus_{k\ \text{simple}} k .
$$
Thus the multiplicities for the first application of [L29](net-fusion-computation.md) are known in the **unordered** list. The twelve graded bases are available from §1 and HJ4. Their rotations have common period 39 in turn units. All are chiral Möbius covariant, including the stated energy normalisation, by III, Theorems 5.1 and 6.1. Compute the decomposition of $\rho_b^2$ by L29, separately in each desired small arc. The adjoints of the resulting columns give the initial seeds for L28 in all twelve sectors.

For all remaining tensor products the fusion integers are still known without resolving the pair. In the [central modular matrix (3.2), p. 14](https://arxiv.org/pdf/2601.20012#page=14), the two trivial-twist objects of dimension $1+d_\rho^2$ (rows and columns 3–4, the pair $\{a,c_0\}$) form a $2\times2$ submatrix with diagonal $2+2d_\rho^2$ and off-diagonal $-1-d_\rho^2$, and have identical entries towards all ten remaining objects ($1+d_\rho^2$ towards $0,b$, $-1-d_\rho^2$ towards the nontrivial-twist pair $\{c_1,c_2\}$, and $0$ towards $d_1,\ldots,d_6$). Transposing these two objects simultaneously on both axes therefore preserves both $S$ and $T$, and hence preserves every fusion coefficient by Verlinde. Use either assignment for the integers of L29. Now compute the isometry frames for every product.

## 3. Recover the permutation

First order the two algebraic tops by their values of $o(\omega_2)$ at $H''_0=6$, using HJ5 (1). The coefficient operations take place in the given lattice presentation and its Zhu algebra. Equivalently, use the actual lattice modules of HJ5 §1 as the two representations. Their ground vectors have the stated signs. An unordered pair of abstract Zhu blocks can be aligned with them by the distinct values of this one operator.

Run [L30](net-labelling.md) with the two assignments and, if needed, both choices of the side used to compute the exchange. Compare with the **full unitary category**, including isometry bases or equivalent finite data, for the supplied centre. Such bases can also be found by finite linear algebra in an algebraic unitary fusion presentation with the central simple half-braidings. Namely solve the equations for an arrow $F k\to F i\otimes F j$ to intertwine crossings past every downstairs simple. These suffice by direct sums and naturality. Its inner product with another solution is obtained from their adjoint composite on the simple central source. Orthonormalise and evaluate (1)–(2) of L30 with the supplied associator and braiding.

At least one comparison succeeds by the chiral equivalence of III in the orientation matching the twists. The reversed choice cannot give an additional assignment preserving the specified twists since the $c_1$ twist is non-real. Finally two successful permutations in the correct orientation would differ by a braided autoequivalence of the centre permuting its simples. This is impossible by [Arhancet III, immediately after Theorem 6.1, p. 25](https://hexagonmath.org/pdf/2611.00164v1#page=25), using the trivial Brauer–Picard group in [Grossman and Snyder, Theorem 1.5, p. 5](https://arxiv.org/pdf/1102.2631#page=5). Therefore one permutation is excluded after finite precision and the other gives the intrinsic names. This is precisely where a modular-data comparison alone would stop.

**What changes for the lattice.** In HJ4 and [HJ6](haagerup-tower.md) one may replace the naming bit by this finite procedure. The chiral realisation, including its algebraic embedding and the external mathematical inputs, is still used. There is no cost bound or direct numerical identification of the positive sign here. The terminal exclusion is justified by compactness, independently of any reasonable practical runtime.
