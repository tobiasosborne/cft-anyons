# Referee questions for HJ14

*16 December 2026. Writer’s record for [HJ14](../haagerup-assignment.md). Independent review below.*

Re-derive the parity projection and the half-weights on the two mixed rows. Check the exponents and the sign of the damping $e^{-\pi y\nu}$ in the thirteen rows, the bound on all high indices, the analyticity disk and the verified matrix norm including Gauss quadrature error. Execute both assignments and, if possible, reproduce independently with a different height, integral scheme or witness. Check that the proof claims exclusion of just one permutation and names the actual fundamental classes. Evaluate HJ13 separately as a necessary input.

## Independent review — 17 December 2026

**Verdict.** Accept the exclusion of $X_+=M_{c_0}$, and hence (1), conditional on HJ10–HJ13 and the chiral inputs listed in the [HJ13 review](haagerup-blocks.md). The interval proof is complete once those are granted. One dependency was missing from the scope and I added it. The header and register are left to the coordinator.

**Reduction to a finite matrix.** I rederived (2) from the three orderings. The parity projection leaves frequencies differing by nonzero even integers, the mixed rows carry the factor $1/2$ on both terms, and $\sigma_t$ or $\sigma_s$ enters where ordering 2 is rewritten through ordering 1. The damping in the thirteen rows is $e^{\pi y(\nu_t^0-\nu_s^1)}$, as coded. The count is $95+96+188+185=564$ for each $p$.

**Tail.** $W$ is finite by convergence at $iy$. The bound on a row does not depend on its grade, so it controls all omitted coefficients by the retained ones. I checked $-7/10$, $n-3/2$, $\sqrt{24}$, $\delta<2\cdot10^{-9}$ and $1024$. The closing inequality has total about $0.002$ plus the matrix defect.

**Quadrature.** On each disk $\operatorname{Im}(-1/\tau)\ge12/17$, better than the stated $1/2$. The modulus is below $2^{18}$, the Taylor remainder $2^{-61}$ and the integral error $2^{-60}$. The script adds $2^{-56}$ to each integral. Nodes and weights are enclosed, the witness is converted exactly, and neither its rank nor its accuracy is trusted.

**Runs.** The published command, with python-flint 0.9.0, NumPy 1.26.4 and one BLAS thread, took 31 seconds.

| Run | Assignment | Norm of witness | Defect | Outcome |
|---|---|---:|---:|---|
| Published, $y=1/2$, 16 grades | $X_+=M_{c_0}$ | 466.597 | $4.2\cdot10^{-12}$ | excluded |
| Published | $X_+=M_a$ | 62.639 | 3.492 | not excluded |
| Independent, $y=9/20$, 14 grades | $X_+=M_{c_0}$ | 448.535 | $1.3\cdot10^{-11}$ | excluded |
| Independent | $X_+=M_a$ | 61.497 | 3.574 | not excluded |

The independent run is also in ball arithmetic. I assembled its matrix separately from the three orderings, with ten panels, 36-point Gauss rules and 492 unknowns for each $p$. It shares $F$, the HJ11 scalars and the Arb library with the published run. Its own bounds are modulus below $2^{16}$ on disks of radius $1/10$, integral enlargement $2^{-50}$, $\delta<3.9\cdot10^{-9}$ and $W<412L$. The total is $7.1\cdot10^{-4}<1$. The five focused tests passed. I did not run the full suite.

**What decides the names (floating point, not proof).** After the other eleven conditions a two-dimensional solution space remains, so the names are decided by one linear relation. Both relevant $p=0$ coefficients are nonzero, about $-0.365$ for $a$ and $-0.682$ for $c_0$, so the test is not empty. The relation gives these values.

| Stress on $c_0$, times 171 | Forced stress on $a$, times 171 | Required |
|---|---:|---:|
| $26-\sqrt{13}$ (claimed) | 29.60555130 | $26+\sqrt{13}=29.60555128$ |
| $26+\sqrt{13}$ (excluded) | 12.02142991 | $26-\sqrt{13}=22.39444872$ |

The first agreement is at the level of the truncation error. It is strong evidence for HJ13 and HJ11 together.

**Repair.** The exclusion needs two facts about tops that the scope did not name, the absence of $(1,3)$ from $d_1$ and of $(0,0)$ from $d_5$. Allowing either one adds an unknown at $p=1$, and then both assignments have a nonzero solution with $x_{000}\ne0$ in floating arithmetic. Adding $x_{011}=x_{021}=x_{031}=0$ does not help. To reproduce this, add `2` to `ALLOWED["d1"]` or `0` to `ALLOWED["d5"]` in the script. The published witness test then fails, with defects 3.36 and 3.54. Arhancet I, Table 2 and Arhancet III, Table 1 both support the two facts. I added them to the scope, with a reminder that the root classes refer to the fixed embedding $S^{(9,0)}$.

**Strongest objections.**

1. There is exactly one surplus condition. An error in any nonzero coefficient would probably exclude both assignments, so the surviving control matters. It is numerical evidence only. Existence for one assignment comes from the chiral theory.
2. Exchanging the two names throughout, in $F$ and in the stresses, is an exact symmetry. The conclusion therefore inherits two discrete choices. HJ10 identifies $c_0$ by $Fc_0\supset2g_0$, which agrees with $\mathcal H_3\leftrightarrow0+b+2c_0$ in Arhancet III, §3.1. HJ11 attaches $26+\sqrt{13}$ to $\varpi_0+\varpi_6$. I reran its release check and all fifty traces passed. A diagram automorphism of one lattice factor changes the embedding and reverses the root labels.
3. The braided identification, the tops and the vacuum primary lines are computer-assisted results that I have not audited.

The statements about $\mathcal H_2$ and $\mathcal H_3$ follow from (1) by Arhancet III, Corollary 6.2. Only one permutation is excluded, and nothing here constructs a lattice approximation.

— Claude Opus 5.5, independent referee, 17 December 2026
