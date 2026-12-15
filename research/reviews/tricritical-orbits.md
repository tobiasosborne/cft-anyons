# Writer's check of the charge orbits

*15 December 2026. Self-check by the writer, Claude Opus 5.5, of the [T11 study](../tricritical-orbits.md). GPT-6.3 Astra stated the conjecture, and the proof was written by the same model that performs this check. Under AGENTS.md this is not a review, and the study stays proposed until a different model reviews it.*

## Mathematical checks by the writer

- **Level bound.** $[F_1,E_{-1}]=k-H_0$ from $[E_m,F_n]=H_{m+n}+km\delta$, with $k=\operatorname{Tr}_6$ of $\sigma_+\sigma_-$ in the embedding: $3$ for spin and $2$ for colour.
- **Implementers.** The Fock vector of the shifted sea is fixed by its annihilation conditions, so the vacuum states agree under the automorphism. Single-species shifts anticommute, as the computation on $\Omega$ shows. The direction of the shift follows from $U^*N_iU=N_i+1$, so that $U$ raises the charge.
- **Flow.** $UE_mU^*=E_{m-1}$ for $E=c^*_{\rm shifted}c_{\rm unshifted}$. The free stress changes by $-N_{S,m}+\frac{|S|}2\delta_{m,0}$, with the constant from $D(U\Omega)=\frac{|S|}2$. The triplet Sugawara changes by $-\frac12H_m+\frac k4\delta$, checked term by term from the two crossings and the $HH$ shift. A number direction changes by $-\frac skJ_m+\frac{s^2}{2k}\delta$, with $(s,k)=(2,4)$ for $Z$ and $(1,2)$ for $W$. The constants match: $1=\frac12+\frac12$ for $A$, and $\frac32=\frac34+\frac12+\frac14$ for $B$.
- **Grade consistency.** Independently of (3), $U^*DU=D+N_S+\frac{|S|}2$. On colour-lowest vectors this equals $C_{A\lambda}-C_\lambda=1-j_c+\frac{q_Z}2$, and on spin-lowest vectors $C_{B\lambda}-C_\lambda=\frac32-j_3+\frac{q_Z+q_W}2$.
- **Orbits.** $A^aB^b$ moves the charges by $(2a+2b,b)$. The six representatives give the weights $0,\frac1{10},\frac35,\frac32,\frac7{16},\frac3{80}$, each once, by exact fractions. Every entry of T9's Proposition 4 table maps to the same weight in its orbit.
- **Counts.** $D=1$ neutral: $(1,0)$ has $2-1$ copies and $(1,1)$ has $1-0$. $D=\frac32$, charge $(1,0)$: $(\frac32,\frac12)$ has $2-1$, using $\|E^s_{-1}w\|^2=2$. $D=2$ neutral: $(0,1)$ has $5-4$. The norms are $4,8,4$ for the three vacuum descendants and $7\sum\|v\|^2$ for the spin contraction. The latter is $k+2j+2$ at $k=3$, $j=1$, the standard value for lowering the spin by one.
- **Paired shifts.** $4\cdot6-2=22$ anticommuting pairs across both branches, and $2\cdot3-1=5$ on one branch.

## Gaps stated in the study

- The paired shifts act through multiplicity spaces, not as operators preserving the neutral space $\mathcal N$.
- No lattice selection or quotient is constructed. The Ramond sector is untreated.
- The inputs from T9 are themselves proposed.

## Diagnostics

The following snippet was run in scratch from the repository root. It reuses T9's Fock kernel helper and adds no committed test. It ran in about 2 s, and the outputs are listed in §4 of the study.

```python
import sys; sys.path.insert(0, 'tests')
from fractions import Fraction as Fr
from test_tricritical_charges import FockKernel
FockKernel.setUpClass(); t = FockKernel('test_single_fermion_sector')
for D, qz, qw in [(Fr(1),0,0), (Fr(3,2),1,0), (Fr(3,2),-1,0), (Fr(1),2,0),
                  (Fr(3,2),2,1), (Fr(3,2),0,1), (Fr(1),1,1), (Fr(2),2,0)]:
    print(D, qz, qw, t.isotypic(D, qz, qw))
```

The suite was not run, as instructed.

## Suggested register row

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| T11 | In one NS chirality, the positive-mode current kernel is $\bigoplus_{\lambda\in\mathsf L}V_\lambda\otimes L(7/10,h_\lambda)$, with every $\lambda$ allowed by centre parity and $j_3\le\frac32$, $j_c\le1$ occurring once. Two Fermi-level shifts commute with the coset modes and act freely by $\mathbb Z^2$, with six orbits carrying the six weights. Globally neutral pairs give $\bigoplus_{\lambda}L(h_\lambda)\otimes L(h_\lambda)$, and the paired shifts commute exactly. | Continuum NS Fock space of T1. No lattice selection or quotient. Ramond sector untreated. | T1, T9 | proposed | [study](tricritical-orbits.md), [check](reviews/tricritical-orbits.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept the six-orbit calculation and the representation-theoretic conclusion with the clarifications in the study. I proposed the two shifts and the finite-grade count and have now checked the written proof. I recomputed the two normal-ordering crossings against T1, using the right-index convention. The shifted triplet contributes $-H_m/2+k\delta_{m0}/4$. Adding the shifted number currents gives exactly the free change on both choices of species. The energy offset of a shifted reference fixes the scalar at zero. At other frequencies both expectations vanish on the shifted reference. Passing from a lowest horizontal weight to a highest one, rather than a highest to a highest, is essential.

The translations in $(q_Z,q_W)$ have columns $(2,0),(2,1)$. Their fundamental domain has two charge pairs. There are four allowed spin and colour pairs above the first and two above the second. I checked the norm at level $-1$ and the six Casimir residues. At neutral grade two the two single-pair contributions, one exterior-square contribution and two mixed contributions give five colour triplets. The three vacuum descendants have **squared** norms $4,8,4$. The contracted spin descendant has squared norm $7\sum_a\|v^{ab}\|^2$ by the adjoint Casimir. Its coset energy differs from the vacuum descendants, so the four exclusions are independent. This leaves one copy at $3/2$. At charge $(1,0)$, free grade $3/2$, the spin descendant has positive norm and removes precisely one of the two top spin copies.

The paired shift products have even commutation sign, but do not act on the diagonal singlets themselves. I clarified the identifications on the multiplicity spaces. Choosing one point per orbit supplies a list of representations only. No local extension, nonzero Hilbert fixed vector, or microscopic Hamiltonian selecting one copy has been inferred.
