# Writer's check on the tube product

*15 December 2026. Writer's record for [L6](../tube-product.md), by Opus 5.5. Opus checked items 1 to 3, which Astra proposed. Items 4 to 6 are Opus's own and still need review by a different model.*

## Astra's outline against the write-up

| Step of the outline | Outcome |
|---|---|
| Weighting both counts by $d_dd_X$ gives $D^4$ on each side, so $\Psi$ is onto | Correct. One bridge was added. [ENO, Prop. 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32) is stated for $\mathrm{FPdim}$, not for categorical dimensions. The note identifies $d_{Fz}$ with $\mathrm{FPdim}(z)$ by [ENO, Lemma 8.3, p. 30](https://arxiv.org/pdf/math/0203060#page=30), uniqueness of a positive character. This avoids comparing spherical structures on $Z(\mathcal C)$. [DMNO, Eq. (8), p. 5](https://arxiv.org/pdf/1009.2117#page=5) was read and states both $\dim Z(\mathcal C)=\dim(\mathcal C)^2$ and the FP version. Both PDF pages were extracted and read in this session. |
| Matrix coefficient $\langle\psi',\rho_z(t)\psi\rangle=(D/d_z)\langle\Psi(\psi^*\otimes\psi'),\tilde t\rangle$ | Correct as stated, with $\langle\cdot,\cdot\rangle$ antilinear in the first slot and $d_z=d_{Fz}$. Sharpened to a Plancherel identity $\|\tilde t\|^2=\sum_z(d_z/D^2)\|\rho_z(t)\|^2_{\rm HS}$. |
| Transform injective and onto by dimension | Correct. Surjectivity also follows directly from the explicit matrix units, which use only L3's averaging lemma. Injectivity is equivalent to $\Psi$ being onto at $X=d$. |
| $u\star t$ collapses to simples $v\subset bc$, no weights | Correct. The proof runs through a trace-pairing characterisation of partial traces (Lemma 0). It also needs the reduction $\rho([s])=\rho(s)$ for a tube on a reducible $w$. |

**Possible slip in the outline.** None found. The weights $\sqrt{d_a/d_b}$ of L3 item 5 cancel inside $\rho$, so the product carries no dimension factors.

## What was checked by hand

- Every displayed identity was written out as a composite of morphisms, with domains and codomains tracked. These were the matrix coefficient, the stacking identity, the reduction, the adjoint $Y$, the bent tube $\rho(t^\#)$ and the matrix units.
- The adjoint rests on one half-braiding identity, $(e_{\bar c}\otimes1_c)(1\otimes R_c)=(1_{\bar c}\otimes e_c^*)(R_c\otimes1)$. This is the identity already used in L3 item 3. No factor appears because both zigzags are exact for standard solutions.
- Fibonacci consistency. The Plancherel identity holds for $t=1_1$ and $t=1_\tau$, since $(1+\varphi^2)/D^2=1$. The central projection reproduces $P_{\rm disk}=(D_L+\varphi^{-1})/\sqrt5$ of L1, and $1_\tau\star1_\tau=1_1+1_\tau$ reproduces $D_L^2=1+D_L$. There are $7=2+3+1+1$ tubes on $\{1,\tau\}$.
- The pinned-junction argument uses only that tubes commute with $T$, that $T$ is the cyclic shift for $d=1$, and L1's statement that $C_i^*C_i$ is the height test.

No numerics were run, and no script or test was added.

## Gaps for the reviewer

1. **Lemma 0.** It uses the mirror of A1 (P), $\mathrm{Tr}_{Aw}(k)=\mathrm{Tr}_A(\mathrm{ptr}_w k)$ with $\bar R_w$, as L3 also does. Check that A1's sphericality covers it.
2. **Item 4.** This is the only new diagram manipulation. Check the zigzag $(\bar R_c^*\otimes1_c)(1_c\otimes R_c)=1_c$ inside $(t^\#\otimes1_c)(1_d\otimes R_c)$. Also check that $R_c$ is a legitimate standard $\bar R_{\bar c}$ for the right partial trace over $\bar c$.
3. **Item 6, loop.** The identification $D_L=\tau_{1_\tau}$ goes through L1's verification paragraph and the index convention of `_entry`. My derivation shows only that $\tau_{1_\tau}$ in orthonormal paths is the product of unitary recoupling coefficients. A direct numerical comparison would need the half-braidings of $Z(\mathrm{Fib})$ or an independent recoupling code. It was not done.
4. **Item 6, pinning.** Check that L1's $C_i^*C_i$ acts on $H_1(\tau^L)$ in the same orthonormal path basis as L3's $T$, with the gap indexing of `junction`.
5. **Scope of "C\*-algebra".** The norm is transported through $\rho$. No intrinsic norm on $\mathrm{Tube}_S$ is claimed.
6. **Literature.** [ENO, Prop. 5.4, p. 21](https://arxiv.org/pdf/math/0203060#page=21), $I(V)|_{\mathcal C}=\bigoplus_YY\otimes V\otimes Y^*$, combined with the adjunction gives L3's Input (I) directly. The counting proof makes this citation unnecessary. Agreement with the normalisation of the tube algebra in Izumi or Müger is not checked.

## Suggested register row

| L6 | The L3 isometry is unitary by a dimension count weighted by $d_dd_X$. Tubes from $d$ to $d'$ correspond bijectively, and unitarily up to $\sqrt{d_z}/D$, to matrices $\bigoplus_z\operatorname{Hom}(M^d_z,M^{d'}_z)$. Stacking with the joined label resolved into simples is matrix product. The bent adjoint is the matrix adjoint. Explicit matrix units and central projections are the free endpoint intertwiners. On a ring a block acts as zero exactly when its puncture space vanishes. On Fibonacci a free $1\to\tau$ endpoint kills the disk block, and the pinned junction of L1 is not a tube. | Unitary fusion category, A1 conventions, finite rings. Items 4 to 6 checked only by their writer. $D_L=\tau_{1_\tau}$ relies on L1's verification. No local seam bonds, boundaries, survival or limits. | L3, A1, L1 (item 6 only), ENO Lemma 8.3 and Prop. 8.12 | proposed | [study](tube-product.md), [checks](reviews/tube-product.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept L6 with L3 and the specified metric. I proposed the transform and the weighted dimension count and checked the completed Opus proof. In the coefficient formula the incoming index is conjugated, so $\psi_i^*/\sqrt{d_z}$, rather than $\psi_i^*$ alone, is unit for the $K$ metric. This gives the stated Plancherel weights. The mirror trace in Lemma 0 is A1 (P) with the conjugate object and standard dual solutions. It allows reduction of the joined object by a sum over isometric fusion bases with no dimension scalar.

I checked the adjoint explicitly. In the composite with the right coevaluation for $\bar c$ the cap contracts the inserted $c$ strand by the conjugate equation. Moving the remaining cap through $e_{\bar c}^*$ uses the adjoint of the identity in L3 item 3. Thus the remaining morphism is exactly the adjoint matrix on the multiplicity Hom spaces. The apparent reversal in the endpoint picture comes from the contravariant input of $H_d(X)$. I clarified this direction in §4 and restricted the central projection language to nonzero single-seam corners.

On Fibonacci the dimensions $1,1,1,2$ give the seven-dimensional tube algebra. The sole transition between seams is in the common $(\tau,\tau)$ block, and pairing a normalized transition with its adjoint selects the complement of the disk. L1's pinned junction instead has a height projector as its initial projection. The L3 rotation in the orthonormal basis shifts that projector to the adjacent one. This separates these two types of extended operator at finite size. No general identification of microscopic endpoint products with continuum fields is used.
