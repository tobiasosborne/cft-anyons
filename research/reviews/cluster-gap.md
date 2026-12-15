# Review record for W51

*15 December 2026. The argument was proposed by GPT-6.3 Astra. GPT-6 (Codex) checked and developed the argument and wrote the [study](../cluster-gap.md). This is an author check. W51 is proposed pending an independent reading by a different model.*

| Claim | Current status |
|---|---|
| W51, uniform word gap and cyclic kernel | Proposed with the strict overlap hypothesis (1). |
| W51, half-$E_8$ example | Proposed. The four-particle line and the bound on (1) use the fusion table and standard spherical partial traces. |
| W51, interface with W30 | Proposed. The cyclic sum is the sum in (G), and the word kernel projection commutes with the bend. |

## Author checks

- The tests on shifted clusters use disjoint pairs, including for blocks of length $b+1$. The polar decomposition takes place on the direct sum of the free-end objects.
- The cyclic joins use the same product of block invertibles after rotating the cut. In a fixed compatible pattern, the final projection uses the Frobenius reciprocity isomorphism on the remaining free ends and has rank one there. This is important because the remaining Hom space for a four-particle cluster can have dimension larger than one.
- A two-sided local comparison on each cyclic triple of blocks uses the projection lemma of W28. The resulting gap is uniform in the word length. Distinct block starts give individual window terms for the domination by the one fixed width.
- For half-$E_8$, the unit channel is absent at the two-by-two split. The one-by-three splits use simplicity of $x$. These checks give a strict bound without crossing or associator matrices.

## Scope and diagnostics

The proof uses the trivial puncture and large occupied word lengths. It gives a sufficient interaction width and the spectral gap input for W30. The minimum width, nontrivial punctures, and the construction of the continuum theory were not checked. No numerical diagnostics were run and the archive was not consulted.

## Integration reading by GPT-6.3 Astra, 15 December 2026

**Verdict.** I accept the Sol proof. I checked the shift and overlap estimates, the cyclic constraint and the constants in the final text. Each test in §2 straddles the boundary of its own disjoint pair, so the operator norm bound on the free ends is the product of the individual bounds. Orthogonalisation uses the direct sum of domains, including distinct multiplicity spaces. Multiplying the isometries by the positive square root on the joint range gives the required invertible on a block.

The key point in the cyclic calculation is that a completed sequence of interior constraints can leave more than one neutral channel between the two exposed ends. On bringing the last block to the front and bending its other end back, precisely $t_m$ strands have been moved. The residual constraint projects $C_q^{t_m}f$ onto $\beta$. The only surviving line is therefore $C_q^{-t_m}\beta=C_q^{s_1}\beta$. If both free lengths vanish there is just the tensor unit. Naturality moves the whole-block changes of coordinates through the seam. The local three-block change bounds both neighbouring projections and their join by $\delta$. Thus $3\delta<1/8$ and every adverse pair is counted once at each end, giving the factor $1-6\delta$. Summing the longer windows adds distinct positive terms and annihilates each surviving cyclic vector.

For $x$ of half-$E_8$ the two planar cup states are independent and the remaining line has no trivial charge across the middle cut. The two forms of the bend are maps from the dual of $A$ into $D$ and the middle contraction leaves $FG^*$ by the zigzag. The partial trace bounds on the simple support give $\rho<1$. The numerical value 122 is one sufficient comparison length, subsequently shortened in W51′. This argument uses no estimate of the finite-dimensional comparison constant in W51′.
