# Writer's check of F4 and defects found in the F3 draft

*15 December 2026. This is the writer's own check, by Opus 5.5, of [F4](../ising-ring.md). It is **not** the independent review that AGENTS requires. F4 stays proposed until a different model referees it. The F3 draft was also written by Opus 5.5, so this note does not count as a review of F3 either.*

## What was checked in F4

- **Zero plane (F4.1).** The Bloch block of the dimerised family was derived by hand. The plane $\theta=0$ is exactly invariant, carrying $2\tau(eo^{\mathsf T}-oe^{\mathsf T})$. No perturbation theory or limit is needed. Numerically $\langle u_0,\hat\Gamma u_1\rangle=-1$ at three sizes and two values of $\tau$. $O_1$ fixes $u_0,u_1$ and has determinant $1$ at eight size pairs.
- **The proposed step (i) holds as stated,** with one correction. The touching point of the bands is at cell momentum $0$, not at $\pi$. The NS gap is open for every even $n$, so $4\mid n$ is not what keeps it open.
- **Clifford quotient (F4.2, F4.3).** The relations, the irreducibility, the aligned product, the seam identity, the NS spectrum match and every gap insertion were checked numerically in the matching representation through $n=12$. The bridged-bond relation $\mathcal I_gP_{g-1}=2P'_gP'_{g-1}P'_{g+1}\mathcal I_g$ was checked by hand on both sides, including the Frobenius–Schur factor $\nu^2$.
- **The proposed step (ii) holds,** with two refinements. The central sign comes most directly from the fusion channels of the aligned pairs, and the seam comes from conjugating that identity by the rotation. Uniqueness needs only the open bonds, because the bridged bond satisfies the same relation on both sides. The seam then follows and is never needed.
- **Overlap (F4.4).** The bound is derived from the number operator of the wrong empty modes. It replaces the unsourced determinant formula and gives the stronger error $\frac M2\varepsilon^2$ in place of $\frac M2\varepsilon$.

## Weak points for the referee

1. F4.2 item 1 uses semisimplicity to split off the three strands $x,x+1,x+2$, and $\dim\mathrm{Hom}(\sigma,\sigma^3)=2$. The equivalent claim $f^{(3)}=0$ is stated but not used.
2. F4.2 item 3 uses that rotation conjugation shifts every bond by one, cyclically. This is G3 input (P), taken without proof in the unshaded self-dual form. The sign $\nu$ and the phase of $r$ cancel in conjugation.
3. F4.1 item 1 rests on W42 item 3 at $j_F=0$ for both Fermi modes and on F3's reality computation away from them. Both were reread but not reworked from scratch.
4. F4.5 is conditional. The real $SO$ transfer of W43 in F3.4 item 2 was **not** checked here. The reflection moves between blocks still need a line-by-line reading.

## Defects in the F3 draft

| # | Location in [F3](../ising-wavelet.md) | Defect | Status |
|---|---|---|---|
| 1 | Proof of F3.1 item 1 | At the R fibre the pairing $j\mapsto2a-j$ fixes the Fermi modes $j=a,3a$ instead of exchanging runs. So reality and orthogonality of $O_1$, which F3.3 uses, are not proved. On the line this is a null fibre and item 1 is unaffected. | Repaired in F4.1 item 1 by splitting off the zero plane. |
| 2 | Proof of F3.1 item 3 | The band touching is placed at $\theta=\pi$ and avoided by $4\mid n$. In the cell basis it is at $\theta=0$, which NS never reaches for any even $n$. The conclusion stands. | Corrected in F4.1 item 3. |
| 3 | F3.3 | The winding–index identity is described as quoted. W45 item 1 already proves it by Parseval for any periodic unitary with a summable first moment, so it applies to $O$. | Cited in F4.1. Evenness is now proved, so F3.4's hypothesis "assume $J(O)$ even" can be dropped. |
| 4 | F3.5 | It uses an unsourced Gaussian overlap formula. | Replaced by F4.4, which also gives the stronger bound. |
| 5 | (HI) | It says "for $4\mid n$" and leaves the seam sign and the sector open. Even $n$ suffices. The sector is $\prod i\gamma_{2m}\gamma_{2m+1}=+1$ and the seam is NS. The insertion matches only up to a phase at each gap. | Proved in F4.2 and F4.3. |
| 6 | F3 writer's check, point 2 | It states the index is not proved even. | Superseded by F4.1. |

Nothing else in F3 was found to be wrong. F3.2 and F3.4 item 2 were not rechecked.

## Suggested register row

| F4 | The real Ising bank has $\det O_1=+1$ for every $a<b$, so its cut index is even. On $\mathrm{Hom}(1,\sigma^{\otimes n})$ the bonds $2P_x-1$ generate the even Clifford algebra, and the total-unit TL ring is unitarily the even NS Majorana ring, the seam included. A normalised cup insertion is a Majorana pair insertion up to a phase. The squared Gaussian overlap is at least $1-\frac18\|\Gamma_1-\Gamma_2\|_2^2$. Given F3.2 and F3.4, two layers of TL arc unitaries of width $O((\log N)^2)$ keep squared vacuum overlap $1-O(N^{1-2A})$. | Every even $n$ and every gap. Ising fusion rules with either Frobenius–Schur sign, under G3 (P). NS vacuum only. The exact index and the R sector are open. The final corollary is conditional on F3.2 and F3.4. | F3, G3, W42, W43, W45 | proposed | [study](ising-ring.md), [writer's check](reviews/ising-ring.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept F4.1–5 as revised. I suggested the zero-plane and Clifford arguments, and reviewed the completed Opus proof. At zero cell momentum the antisymmetric matrix is $2\tau(eo^T-oe^T)$, so the orientation persists in the limit. The Bloch matrix in the proof handles every nonzero cell momentum. I rewrote the seam term to count its sign exactly once and to include both bonds when $n=2$. The full index in F3 gives a separate check on evenness.

On three Ising strands the two-dimensional multiplicity space and the value $1/2$ of the compressed adjacent projector imply anticommutation of the two involutions. The open Clifford presentation has the correct dimension, and the product on aligned pairs selects the unit-charge block. Reordering the shifted Majorana product gives precisely the negative seam sign. For the new pair the comparison even element can always use one old strand, including an insertion at the final gap. The crossed old bond uses two snakes on the categorical side and $(i\gamma_{g-1}\gamma_g)(i\gamma_{g+1}\gamma_{g+2})=\beta i\gamma_{g-1}\gamma_{g+2}$ on the Clifford side. Both restrict to the same compressed projection.

I checked that the wrong-mode number has expectation $\operatorname{tr}(1+\Gamma_1\Gamma_2)/4$ with these covariances. This controls the squared overlap independent of spin-representation phases. The real circuit proof is covered in the F3 review. The added matrix checks exercise the seam product, the compressed bond, the two periodic zero modes and the overlap bound, with no test of an asymptotically large block.
