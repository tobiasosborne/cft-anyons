# Writer's check on the ten-legged box

*15 December 2026. Writer's record for [H21](../ten-leg.md), by Opus 5.5. This is not a review. H21 stays proposed until a different model checks it.*

## What was checked

- Items 1 to 6 are written as identities of morphisms. The one dimension input is the multiplicity of $V_a$ in $V_1^n$, counted by $A_{29}$ walks. No binomial count past the alcove is used.
- The coefficient in the brief, $Z=\frac{[6]}{d_5}f_6(Z_5\otimes1)f_6$, is correct. It was derived from the $t$ block and confirmed numerically. The new identity is $\mathrm{ptr}\,Z=d^{-1}Z_5$.
- The transport weight is $d_b$. It is derived in Step 5. It also matches the sector norms of the numerically found kernel vectors and the H16 weights of $v_{P_0}$.
- Run

~~~
OPENBLAS_NUM_THREADS=4 python3 -B -m unittest tests.test_ten_leg -v
~~~

It takes about 70 s. The full suite was not run, as instructed.

## Gaps for the reviewer

1. **Grading under tensor products (Step 1).** The claim that $f\otimes1$ and $1\otimes f$ keep the grade uses the KO monoidal structure of $F$ through a braiding $c_{A,W}$, and only its naturality in $A$. Check this against [KO §1](https://arxiv.org/pdf/math/0101219v3) for the side conventions. The claim that duality maps of $u$ are images under $F$, used for $\mathrm{Tr}$ and for $\rho$, should be checked too.
2. **The shift formula (Step 5).** $(S\varphi)_{b'}=\sum((\alpha^*\otimes1)\varphi_b\otimes1)\alpha$ is read off from the cyclic vertex spaces of virasoro §5. Check that H19's ring and its Pasquier seam use the same cyclic convention, so that $S$ is the plain label shift. The numerics assume this and agree.
3. **Phases $\sigma_a$ (Step 5).** The argument that Pasquier positivity plus the zigzag sign $\nu$ make $\sigma$ constant on even vertices should be checked, including the normalisation $\eta^*\eta=d$ against H19's $\eta$.
4. **Rotating the arc (Step 6).** The step uses $S^2\Omega=\Omega$ to move $q$ to the cut. H16 Step 5 gives invariance up to a positive scalar, so the scalar is one, and $\Omega$ is positive.
5. **Chirality.** Two mutually orthogonal, complex-conjugate, invariant $11$-dimensional spans pass every numerical test at $2N=12$. The proof does not need to know which one is $\iota W_{10}$. Any statement of the rotation phase on $\beta$ must fix the braiding used in $F$.

## Not done

- $Z_q$ was not built at heights $b\neq1$. That would need $1_b\otimes p_t$, so the ring diagnostics fit within the transported span.
- No seam formula on $\mathrm{Hom}_{\mathcal B}(V_{10},V_1^{2N})$ in terms of braiding past $V_{10}$ was written out, and no eigenvalue of $H$ on $\iota W_{10}$ was computed.

## Suggested register row

| H21 | Through the free-module functor every morphism of $u$-words has a charge grade in $\{0,10,18,28\}$. Caps, seam and rotation have grade $0$. The total-unit disk space splits orthogonally into open Temperley–Lieb modules $W_a\cong\mathrm{Hom}(V_a,V_1^{2N})$, with $W_0$ the disk span. On five strands grade $10$ is the line of the uncappable box $Z_5=p_5-\frac{d_5}{[6]}f_5$, and $Z=\frac{[6]}{d_5}f_6(Z_5\otimes1)f_6$. The weights $d_b$ give an isometry, up to scale, onto the H19 ring that intertwines all caps and the cell rotation. So the orbit of $Z_q\Omega$ under the ring algebra is exactly $\iota W_{10}$. | Half-$E_8$ as $SU(2)_{28}$ modules over the commutative $E_8$ algebra, even H19 ring, $N\ge6$. Uses the KO monoidal structure of $F$, not page-checked. The cell-rotation phase on the box, $e^{\pm2\pi i/5}$, is numerical and its sign depends on chirality. No energies and no continuum statement. Settles the seam question of G3 §4. | H16, H18, H19, G3, G7 | proposed | [study](ten-leg.md), [checks](reviews/ten-leg.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept H21 at finite size for the module conventions stated in the paper. I checked [Kirillov–Ostrik, Theorem 1.6 and its proof](https://arxiv.org/pdf/math/0101219v3#page=7) and the [algebra table](https://arxiv.org/pdf/math/0101219v3#page=30). Their convention has the algebra leg on the **left**. I changed the adjunction and tensor formulas consistently. The only required property of the crossing is naturality for the summand projection in $A$. The duality maps used for closing strands are in the image up to scalars, by the one-dimensional cup spaces. The trace and the grade decomposition follow. G7 applies to the path rooted at an end even past the first truncation, so open-cap multiplicities are the alcove walk counts. A zero multiplicity is not an irreducible representation.

I checked the coefficient on the $t$ block and recomputed the partial trace through the squared trace norms. On ten strands the orthogonal complement to grade zero is a line and capping takes it to a missing summand. In the passage to the closed height ring I rederived the factor $d_b$ from L3's $\sqrt{d_b}$ and the conversion from trace to path norm. The one-strand formula changes shading and the two-strand one preserves it. In particular on the even part the shift intertwines the translated seam cap. Positivity fixes the ratios of the cup entries and the conjugate equation makes their remaining phase constant on the even vertices. I also checked H19's nonvanishing threshold.

The ring diagnostic now obtains the common kernel from the sum of positive caps and verifies each residual individually. The two conjugate spans remain possible with only the real path data. The proof does not identify a spin, a continuum energy or the amount of rescaled spectral weight that survives.
