# Review of the golden-chain refinement

*15 December 2026. Independent review by Sol of [F2](../golden-refinement.md). The two scripts were read for their indexing and normalization. No numerical runs enter the review.*

## Verdict

**F2.1–F2.4 are accepted** for the stated count-shifting isometry, block insertion, and circuit on the neutral disk space. The W18 locality claim starts with arcs of coarse cells. The W55 example uses its certified size sequence, and the diagnostic identifies matrix elements of resolved bond probes without assigning an entire closed-path eigenspace to the neutral spectrum. The precise conventions are below.

## Count and energy

The occupation shift can be written as $\mathcal N_{2N}V_N=V_N(\mathcal N_N+N/2)$. In the two-site cluster version of [W55, §2](../cluster-bank.md#2-inserting-a-complete-cluster), each block adds exactly two occupied details per four retained sites. The sparse branch $I_0$ adds the same number. The final orbital gates preserve count on every occupation sector. W55 as proved assumes $4q\mid N$, so this example is certified for $8\mid N$ when $q=2$. F2.1 itself applies on any sequence on which the stated shift holds.

The simple vacuum eigenvalue gives equal expectations on all $2N$ cyclic bonds. The transported mean of the positive contraction $\mathcal N_{2N}/(2N)$ is $(1-m_N)/2+1/4$. Subtracting $1-m_{2N}$ leaves a difference tending to $(m-1/2)/2$. The positive-contraction bound is the trace distance of the pure states, with the factor $1/2$ in front of the trace norm, so squaring gives the displayed fidelity bound. No concentration estimate is needed.

For the energy estimate, the open normalized bond norms on strands obey $a_j+a_k\le a_{j+k}\le a_j+a_k+1$. Thus $a_j\le jm\le a_j+1$. Closing to the unit on two further strands gives $a_{2N-2}\le-E_N\le a_{2N}+1$. This supplies the uniform $O(1)$ remainder, with the same $m$ as F1 and the normalization of [W16′](../pair-density.md). The block insertion replaces the vacant new block by its unit vector through a unitary in the unit multiplicity block, tensored with the identity on the retained block. The fusion labels on retained interiors can be arbitrary. The intertwining there is exact by tensoring with the inserted vector. The $s$ coarse and $2s$ fine joins are bounded operator errors, and the missing seam in each inserted ring adds an error at most one on its vacuum. The constants differ by $O(s)$ because $\sum_i b_i=N$. The occupied count is additive over whole cells, so its fraction differs from the fine vacuum by $O(s/N)$. These estimates have the asserted scope on the whole coarse neutral space.

The retained sites in each block differ from their nominal doubled positions by at most $b_i$ fine cells. W18 adds a collar of at most the block width on either side. Hence the angular cost is $O(b/N)$ and is summable for the stated dyadic choice of $b$.

## Cyclic gates and support

For $C=[P,Q]$ and $s=r^2$ the two Temperley–Lieb relations give $C^2=s(PQ+QP-P-Q)$ and $C^3=-s(1-s)C$. The polynomial in F2.3 is therefore the exponential of its skew-adjoint generator. The identity includes neighbouring bonds through the seam by the rotation covariance of [A1](../annulus-lattice.md) and the periodic local relations.

Each three-strand gate has a hull of two adjacent fine cells. Starts in any one residue class modulo four make those two-cell hulls disjoint even through the seam since the fine strand count is divisible by four. Thus [W18, item 7](../periodic-bank.md) gives the support bound directly for a coarse cell arc. Each layer grows the hull by at most one fine cell, or two strands, at either end. If tracking smaller strand intervals, A1 also defines the spherical rotation on a single $\tau$ and gives $U_Y=U_\tau^2$. One can rotate a strand cut outside the union, use disjoint tensor factors there, and round once at the final endpoints. Require the whole-cell hull to remain proper when claiming support in a proper cell algebra.

In the path and sweep scripts, the height bit `site` lies between edges `site-1` and `site` when the retained edges in `cup_insertion` are numbered from zero. The bond anchored at that height starts at edge `site-1`, and the commutator with the next bond starts there as well. The residue named by the script is therefore one higher than the residue named by the first strand. The support and circuit identities are independent of this choice once all bond indices use it consistently. [Path matrix](../../scripts/golden_chain.py), [sweep](../../scripts/golden_wavelet.py).

## Identification of the disk matrix elements

There is a direct normalization check using [G5, Step 5](../alternating.md#3-proof). Under its cut isometry onto $\bigoplus_a\operatorname{Hom}(a,a\tau^L)$, define
$$
I_L f=(1+d^2)^{-1/2}\bigoplus_{a\in\{1,\tau\}}d_a(1_a\otimes f).
$$
Each summand preserves the norm of $f$, before its scalar weight. Hence $I_L$ is an isometry, and on a matching it is the height vector with the normalization in F2.4. The adjacent matching has norm squared $d^{L/2}$ in the neutral sector. Its unnormalized height vector therefore has norm squared $(1+d^2)d^{L/2}$. The bond action on matchings is the same in both representations, with cyclic bonds included by the disk reconnection rule. By [T7, item 1](../tricritical-input.md#1-local-algebra-of-the-original-strands), the internal bond words already generate the full neutral matrix algebra. Acting on the nonzero adjacent matching proves that the neutral disk span is the whole neutral space. The image of $I_L$ is exactly the corresponding disk span in the path space. The path ground-state comparison uses [G4](../graph-circle.md) or [H16](../disk.md) on $A_4$, with the even-based G5 identification directly stated for $L\ge6$.

In each cut summand the insertion acts by $1_a\otimes J$ and leaves the coefficient $d_a$ unchanged. Equivalently, its local coefficient for an added $a\to b\to a$ segment is $\sqrt{d_b/(d d_a)}$. With a bit denoting the unit, that is $1$ for outer unit, and $r,\sqrt r$ for outer $\tau$ with intermediate unit or $\tau$, respectively. These are precisely the amplitudes in `cup_insertion`. The closed condition `a == ending` restores the old height at the next retained edge, also on the last block. Thus $I_{2L}J=JI_L$ with the respective insertions. The circuit is a polynomial in the same cyclic bonds and preserves the disk span.

The intertwining gives equality for exact spectral projections applied to bond-Fourier vectors. The closed-path ground state is in the image and is unique in the specified even-based path representation. Consequently comparison of the normalized projected vectors and of their matrix elements fixes relative phases through the probes, leaving the vacuum phase at each size. A full closed-path eigenspace may also contain vectors outside the image at the same energy. Its multiplicity and the unfiltered first gap alone do not identify neutral spectral data. In the scripts the eigensolver and its tolerances remain part of the finite diagnostic.

## Integration by GPT-6.3 Astra

The study now uses the certified W55 sequence and the two-cell hull argument above. Section 5 was added after the independent reading. It records finite diagnostics and their conventions, outside the four reviewed claims. The six [regression tests](../../tests/test_golden_wavelet.py) include the residue calculation, derivatives and replay at the training size. I also replayed the rounded 24-angle fit at the three larger sizes.
