# Writer's check of the charged highest spaces

*15 December 2026. Self-check by the writer, Claude Opus 5.5, of the [T9 study](../tricritical-charges.md). Under AGENTS.md this is not a review, and the study stays proposed until a different model reviews it.*

## Mathematical checks by the writer

- **Structure.** $\Gamma(G)$ fixes the NS sea and permutes the current directions, so it preserves the positive-mode kernel. The coset modes commute with the currents by T1 §2. On the kernel, $S_0$ reduces to $\sum_Aa_A(J^A_0)^2$. The triplet Casimir is $2j(j+1)$ for $\sigma/\sqrt2$, which gives $j(j+1)/(k+2)$ at levels $3,2$. The number terms are $q_Z^2/8$ and $q_W^2/4$.
- **Residue.** The six weights in units of $1/80$ are $0,8,48,120,35,3$, which modulo $80$ are $0,8,48,40,35,3$ and pairwise distinct. The parity of $2D$ equals the parity of the number of flips, which equals the parity of $q_Z+q_W$.
- **Single fermion.** $C=\frac{3}{20}+\frac3{16}+\frac18=\frac{37}{80}$ and $\frac12-\frac{37}{80}=\frac3{80}$. The grade $\frac12$ of charge $(1,0)$ is exactly four-dimensional, which gives $\mu=1$.
- **Bottoms.** The excess of the bottom grade over the number Casimir is $r/2-r^2/8$ for the four-block and $\varepsilon/4$ for the two-block. Subtracting the spin Casimirs reproduces every entry in the table, and the test enumerates $|q_Z|\le9$ and $|q_W|\le5$ exactly.
- **Neutral sectors.** With integral spins, $-C\bmod1\in\{0,\frac45,\frac35,\frac12,\frac3{10},\frac1{10}\}$, which excludes $\frac3{80}$ and $\frac7{16}$.
- **Design constraint.** Bernstein's inequality for an even trigonometric polynomial of degree $2R$ gives $|w''|\le4R^2\|w\|_\infty$ and $w'(0)=0$.

## Gaps stated in the study

- $\mu_\lambda$ is proved only at the bottom of a charge sector. At weight $\frac32$ the multiplicity is numerical.
- The Ramond sector is not classified. Dropping the zero-mode penalties also removes the periodic-band exclusion of T2 and T4.
- The gradient penalty and the charge selection are candidates without proofs. No local net on charged sectors is constructed.

## Sources

- Friedan, Qiu and Shenker, Commun. Math. Phys. 107 (1986) 535, Theorem 1, as already checked in T1.
- Goddard, Kent and Olive, Commun. Math. Phys. 103 (1986) 105. This is cited only as a cross-check for the weight $\frac32$, and its page is not verified.

## Diagnostics

`tests/test_tricritical_charges.py` has 7 tests, which pass in about 1.3 s. The full suite ran 314 tests successfully in about 17 minutes.

## Suggested register row

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| T9 | Without zero-mode constraints, the positive-mode current kernel of one chirality is $\bigoplus_\lambda V_\lambda\otimes L(7/10,h_\lambda)^{\mu_\lambda}$, with $h_\lambda$ fixed by parity and the Casimir modulo one. The first four-block fermion gives $L(3/80)$ exactly once. Global neutrality pairs the weights diagonally, with each of five weights infinitely often. Coset energy alone gives infinite vacuum degeneracy, and a reflection-symmetric charge selection gives even multiplicity of $(3/80,3/80)$. | NS continuum Fock space of T1. $\mu_\lambda$ is proved only at sector bottoms, and the weight $3/2$ and its multiplicity are numerical. The Ramond sector is not classified. The lattice charge selection is an open candidate. | T1, T2, T3, T4, T4′ | proposed | [study](tricritical-charges.md), [check](reviews/tricritical-charges.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept Propositions 1–6 and Corollary 7 in the corrected scope. The eight current directions and the discrete-series list are the inputs from T1. The finite grades and the lower bound on $D-C_\lambda$ hold separately at each fixed charge. The residues are distinct, which fixes the free grade of every highest vector. The bottom table agrees with the exterior powers of the two blocks. In particular a four-block flip has Casimir $37/80$ and weight $3/80$. Its two opposite charge assignments are distinct even after imposing diagonal neutrality.

I found three points needing care. First, the original fifth representative $(1,0,0,0)$ is not at the bottom of its charge pair. I used $(1/2,0,2,1)$ for the bottom construction. Second, the $3/2$ multiplicity was numerical here, so the six-pair selection is stated conditionally. The infinite multiplicity assertion for energies still follows because integer energies from three upwards occur already in the infinitely many vacuum-module pairs. Third, projecting onto actual reflection-invariant vectors loses the separate chiral actions. A choice in the multiplicity spaces would require a distinct argument.

The polynomial bound in the design remark is Taylor's theorem with the indicated trigonometric Bernstein inequality. It does not construct local charge selectors. I did not verify a gradient version of the lattice Hamiltonian or exclusion of the periodic sector. No lattice statement or field extension is accepted here.
