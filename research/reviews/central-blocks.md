# Referee questions for L26

*16 December 2026. Writer’s record for [L26](../central-blocks.md). Independent review pending.*

- Check the distinction between lifting the entire microscopic block and finding a summand, and between a vacancy in the centre and a vacuum after forgetting. In half-$E_8$ test the split vertices and the choice of a new crossing on two cells.
- For Haagerup the author used [Grossman and Snyder, pp. 4 and 15](https://arxiv.org/pdf/1102.2631#page=4) for the ring and the [matrix (3.2) and twists (3.4), p. 14](https://arxiv.org/pdf/2601.20012#page=14) for the double. The forgetful list in [Arhancet, p. 10](https://arxiv.org/pdf/2611.03560v2#page=10) concerns $\mathcal H_2$. Verify the $\mathcal H_3$ restrictions independently by conjugation and dimension, and check the column normalisation in (2). No computation of crossing data was replayed.
- Try to break the Perron argument on a nonsymmetric fusion matrix, the integral rounding with dependent columns, the universal exponent with a nilpotent part, and the residue test when the forgetful lattice is a subring but no ideal.
- In the $A_5$ example check naturality with diagonal representations and the everywhere nonzero line bundle, especially the direction of $gy=x$. Verify the obstruction for every power and the signed lift for three copies on stabiliser characters, beyond dimension matrices alone.

The [tests](../../tests/test_central_blocks.py) take the fusion data as input. They use the sign orbits in $\mathbb Z/13$ from [Theorem 5.1 and (5.4)](https://arxiv.org/pdf/2609.25185v1#page=16) in a free ordering of the six labels. For these fusion products one can use the untwisted $\mathcal H_2$ side by [Grossman and Snyder, Lemma 2.21, p. 15](https://arxiv.org/pdf/1102.2631#page=15) and transport across the centre equivalence. The finite theorem supplies multiplicity space for [L24](../net-carriers.md). Its proof does not require the proposed analytic tower.
