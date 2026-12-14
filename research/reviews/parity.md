# Review of `research/parity.md`

*Referee: Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of H14 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted: [AGENTS.md](../../AGENTS.md), [half-e8.md](../half-e8.md), [virasoro.md](../virasoro.md), [generator.md](../generator.md). Nothing in `archive/` was used. R16 was not read.*

## Verdict

| Label | Verdict |
|---|---|
| H14 | **Accepted with corrections**, within the stated scope of the negative sign on $K_{\rm even}$. The corrections below are now in the study. |

## What was checked

- **Rank-one form.** $U_i$ vanishes unless $a_{i-1}=a_{i+1}$, and on the backtrack block at $b$ it is $d|v_b\rangle\langle v_b|$, because $\mathrm{Hom}(b,b\otimes1)$ is one-dimensional. Off-diagonal entries of $S$ come from a single $U_i$, so no cancellation can occur.
- **Nonzero coefficients.** $(w_{ba}^*\otimes1_u)v_b=c_{b,a}w_{ab}$ and Frobenius reciprocity is bijective, so $c_{b,a}\ne0$.
- **Gauge.** The phase equations reduce to $\alpha_a-\alpha_b=\theta_{ba}-\theta_{ab}$ on edges, which a tree always solves. The vector phase $\alpha_b$ is needed. Edge phases alone fix only the symmetric sums $\psi_{ab}$. The gauge is per oriented edge, so the shift stays a permutation.
- **Connectivity.** The levelling argument was checked, including that the grandparent exists and differs from $a_i$ and that the two terminal walks lie in opposite sectors.
- **$T_w$.** Independence of bases, additivity, unit and $T_wT_v=T_{w\otimes v}$ were rederived from the cyclic formula. Commutation with $U_i$ follows from contracting the inner vertex and the interchange law, and the cyclic definition covers the seam with no rotation argument.
- **Inverse.** The characteristic polynomial of the $E_8$ adjacency was computed exactly as $z^8-7z^6+14z^4-8z^2+1$, so $T_u^{-1}=-(T_u^7-7T_u^5+14T_u^3-8T_u)$.
- **Polar part.** $[U_i,T_u]=0$ and $U_i=U_i^*$ give $[U_i,T_u^*]=0$, hence $V$ commutes with $U_i$. No formula for $T_u^*$ is needed.
- **Numerics.** For $L=4,6,8$ the ground expectations of six words agree under all shifts to $10^{-10}$, and both sectors share their lowest eigenvalue. This is a diagnostic only.

## Corrections to the brief

1. *Inner product.* $K$ must carry the unweighted path inner product, $f^*g=\langle f,g\rangle1_a$ on each $\mathrm{Hom}(a,a\otimes u^{L})$. With weights $d_a$ the shift is not a permutation and is not unitary without rescaling.
2. *Gauge.* Edge phases alone do not suffice. The phase of $v_b$ at each vertex is a separate unknown, and it is what makes the tree recursion close.
3. *Left multiplication.* The path formula with cyclically closed indices is preferable to the partial-trace route. It gives the seam by the same local step as every other bond.
4. *Self-adjointness of $T_u$.* It is not needed and was not checked. The polar part argument uses only that $U_i$ is self-adjoint.
5. *Sign.* Step 3 and Step 4 do not use the sign of $S$. The conclusion holds for any simple eigenvalue on $K_{\rm even}$. Only uniqueness uses the negative sign.
6. *Scope of the input.* The tree property is used twice and invertibility of $u$ once. For Ising ($A_3$) $T_\sigma$ is singular, so the argument does not transfer as written. This is stated as open.

## Attempts to break it

- *Frobenius–Schur sign.* $V_1$ has indicator $-1$, so a natural choice of $w_{ba}$ from $w_{ab}$ by rotation can give negative coefficients. On a tree the gauge absorbs this, and the numerics confirm a positive Perron vector.
- *Small $L$.* For $L=2$ the two bonds act on the same pair of edges in opposite order. Every step still holds.
- *Commutativity.* All eight simples are self-dual, so left and right multiplication by $u$ are both the adjacency. Step 4 uses only the left regular matrix, so commutativity is not essential.

## Not checked

- Unitarity of $\mathcal B_A$ and the identification of the $E_8$ graph, inherited from [half-e8.md](../half-e8.md).
- The moduli $|c_{b,a}|^2=d_a/(d\,d_b)$ used in the numerics.
- Any gap, continuum statement, or the use of H14 in R16.

## Integration check

Astra checked the edge gauge recursion, the cyclic sum over resolutions of the identity and the unitary polar part. The coefficient modulus follows by tracing the overlap projection and using the normalised right partial trace. This supplies the path matrix in H12. The polynomial inverse is in the complexified fusion ring and makes no claim that $u$ is invertible as a simple object. H14 is accepted.
