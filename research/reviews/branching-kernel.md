# T10 writer's check

*15 December 2026. Writer's record for [the branching kernel](../branching-kernel.md), by the writing model (Claude Opus 5.5). This is not an independent review. Acceptance needs a different model.*

## What was checked

- **Grade-two count.** The proof has four steps: stress splitting, invariant theory in one block, the tensor product, and the rank of the mode-one matrix. The Casimir values in the normalisation $C(\theta)=2m$ were rechecked by the Young-diagram formula $C=\sum_k\lambda_k(\lambda_k-2k+1)+Nm-N^2/m$. This gives $2m$ for $\theta$, $4m+4$ for $2\theta$ and $4m-4$ for $\omega_2+\omega_{m-2}$. For $m=2$, $2\theta$ is spin 2 with $C=12$. For $m=3$, $\Lambda^2\otimes\Lambda^{2*}=\mathbf1\oplus\theta$.
- **Mode-one matrix.** Recomputed from $[J^b_{i,1},J^a_{i,-1}]=J^{[b,a]}_{i,0}+r_i\delta_{ab}$ and $\sum_a[T^a,[T^a,T^b]]=2mT^b$. It agrees with T8 §4. The pairwise stresses $T_{ij}\Omega$ are in its kernel. Check: $T_{ij}$ has $v_{ii}$-coefficient $\tfrac1{2(m+r_i)}-\tfrac1{2(m+r_i+r_j)}$ and $v_{ij}$-coefficient $-\tfrac1{m+r_i+r_j}$. The $i$-row of the matrix then gives $(m+r_i)\big(\tfrac1{m+r_i}-\tfrac1{m+r_i+r_j}\big)-\tfrac{r_j}{m+r_i+r_j}=0$.
- **Charges for half-$E_8$.** $c(\mathfrak{su}(3)_k)=8k/(k+3)$ gives $c_{12}=2+4-32/7=10/7$. This equals the $W_3$ minimal value $2(1-12/42)$. Also $c_{(12)3}=32/7+4-28/5=104/35$, and the sum is $22/5$.
- **Periodic arithmetic.** Half-odd matrices with zero margins exist iff $m,R$ are both even. The parity identity uses $4\mid n$.
- **Finite Fock diagnostics** ([test](../../tests/test_branching_kernel.py)). Each check builds the NS or R chiral Fock space, imposes every nonnegative imposed mode exactly, and takes a numerical rank.
  - The grade-one kernel is $0$ for $(2;1,2)$, $(2;1,1)$ and $(3;1,1)$.
  - The grade-two kernel is $1$ for $(2;1,2)$ and $(2;1,1)$, and $0$ for the single block $(2;1)$.
  - The R ground kernel is $1$ for $(2;1,1)$, and $0$ for $(2;1,2)$ and $(3;1,1)$.
  - A single slow run gives $3=s(s-1)/2$ for $(2;1,1,1)$ at grade two.
  - Runs of $(3;1,2)$ at grade two and of the R sectors $(2;2,2)$ and $(2;1,3)$ did not finish within the session and are not claimed.

## Falsification attempts

- *Could $\mathfrak{gl}(r_i)$-invariant grade-two states outside the row module survive?* Ruled out by the Casimir match. This is the step that would fail at higher grade, for example when $C(\lambda)=2N(m+r_i)$ has new solutions. The all-grade statement is therefore marked conditional on level-rank.
- *Could the diagonal $\mathfrak{su}(m)$-invariants exceed $s(s+1)/2$?* No, since $\operatorname{End}(\theta)=\mathbb C$. The level-one null vector $(J^\theta_{-1})^2\Omega$ lies in type $2\theta$ and never meets the singlet.
- *Does the extra weight-two space for $s\ge3$ merely reflect the stress?* No. For $s=3$ the space has dimension three and contains the commuting pair $T_{12},T_{(12)3}$.
- *Is the parity at the seam an extra obstruction?* Checked: zero-margin words automatically have even $p$. So it is neither an obstruction nor a loophole.
- *Is (P) necessary?* No. Diagonal zero modes cannot exclude when $m,R$ are even, but the full kernel can. Example: two blocks with $r_1\ne r_2$ have no R-ground survivor. Excited levels were not classified. $(2;1,1)$ is a genuine survivor, both by hand and in the finite check.

## Limits and what was skipped

- No numerical check at $f=21$. The half-$E_8$ count rests on the proof only.
- The level-rank and field-identification references in §4 were not re-read. The page numbers for Hasegawa and Frenkel are not verified. §4 is conditional.
- The seam convention assumes Frobenius–Schur indicator $+1$. With indicator $-1$ the twist would be $\pm i$, which is not covered here.
- The constant $c_{m,\mathbf r}$ and the 21-flavour version of the T4 §5 estimates are not written out.
- No lattice, net or limit statement is made.

## Proposed register row

| T10 | Through grade two the doubly constrained chiral kernel of $m\times\sum r_i$ NS fermions (diagonal row, separate column and number currents) is spanned by the $s(s-1)/2$ pairwise coset stresses: three states for half-$E_8$ $(3;1,3,3)$, only the stress for $(2;1,2)$. On the even periodic seam sector the diagonal zero modes exclude it iff $m$ or $R$ is odd; for $(2;1,1)$ a periodic state survives all imposed modes. | One chirality, $r_i\ge1$, $m\ge2$; FS indicator $+1$ for the seam. All-grade kernel and R branching conditional on cited level-rank decomposition. No net or limit. | T1, T4, T8 | proposed | [study](branching-kernel.md), [check](reviews/branching-kernel.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept T10.1 through grade two and T10.2 at the level of the zero-mode test and the stated periodic example. I checked the Sugawara reduction by the trace-normalised traceless-matrix completeness identity, including the absent column triplet when $r_i=1$. At grade two the symmetric-square Cartan component is unavailable at column multiplicity one, and for $m=2,3$ the exterior square gives no new type. The surviving invariant matrix has one rank contribution per diagonal block and one independent kernel vector per unordered pair. I fixed the one-block case, for which the whole grade and the coset stress are zero. I also corrected the assertion about the sign of the cup. Rotating a pair of full dimers works for either sign.

For periodic diagonal charges the common nullspace is exactly the zero row and column sums. The half offsets in the two branches cancel in the total count and the two-block spin singlet survives in the continuum. An exponentially accurate zero-mode test is not a literal projection at finite size. I removed the unsourced general level-rank and periodic excited-state assertions from the proof. Neither is needed.

I replaced the dense floating-point diagnostic by sparse exact elimination of the stacked current map on the weight-zero configurations. Through grade two, every NS configuration of total number zero uses only the four displayed levels. In the 21-flavour case the two particle–hole alternatives give $42$ matched pairs and the two-pair sector gives $210+126$ ways to match row and column multisets. The resulting $378$ columns have rank $375$ over the rationals. This checks one instance of the finite-grade result and says nothing about the lattice limit.
