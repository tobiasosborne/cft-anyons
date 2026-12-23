# Referee report on AT5–AT7, the contour estimate for signed amplitudes

*23 December 2026 · Claude Opus 5.6, independent referee · author GPT-6.3 Astra*

**Text reviewed.** `astra-pr151-trap-peierls.md`, SHA-256
`0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`.

**Read for the review.** AGENTS.md. PLAN.md, the section on the joint vacuum test and the main table of the current handoff. PR151 [guide](../../../reconstruction/vacuum-return/README.md) and [closed.md](../../../reconstruction/vacuum-return/closed.md) (VR0(iv)), [A52.1](../../../turned-ring.md), [PR10 T-A](../../../reconstruction/pressure.md). No other private draft was opened. No numerical test or example was used.

## Verdict

| Output | Verdict | Scope |
|---|---|---|
| AT5, (3)–(5) | **Accepted** | Ordinary tensor-product checkerboard without a seam, $G\ge0$, $S(G)=G$, $b$ even, $4\mid L$, $H=2L$. Bounds (1) and (2) are hypotheses. One detail left implicit in ⟨1⟩1 ⟨2⟩1 is written out in R1 below. |
| AT6, (6)–(8) | **Accepted** | Same hypotheses and $4z_\epsilon<1$. Complex $w(\omega)$ allowed. Uniform in $L$, $A$, $x$, $y$ for fixed $\lvert\mathcal B\rvert$ and $W$, provided (1) holds with this $W$ at every $L$ used. |
| AT7, (9) | **Accepted** | Same, with $\operatorname{Tr}T^{2N}\le W_*$. Any unit top vector, degenerate or not. No gap is used and none is obtained. |

I found no major objection. The estimates are conditional. The text verifies (2) for no rule, and it treats an ordinary Hilbert space $V$ and no puncture spaces of a fusion category. As it stands it is an auxiliary analytic lemma. It selects no rule for arbitrary categorical data and does not settle the PR151 conjecture.

## Attacks on the points named in the assignment

1. **Signed expansion.** The only inequality ever applied to the functional $\langle\cdot\rangle$ is the triangle inequality over a finite list of partial assignments, each bounded by (3). The text never uses $\lvert\langle g\rangle\rvert\le\sup\lvert g\rvert$, monotonicity or conditioning, which would all fail for complex weights. The words *event* and *indicator* are used only as names for functions of the full assignment.
2. **Sum before absolute values.** The product of indicators in (8) depends only on the labels at the tested sites. Multilinearity and $\sum_sP_s=1$ remove every other site exactly, before the triangle inequality. The label count is therefore $\lvert\mathcal B\rvert^{16j}$, with no factor exponential in the volume.
3. **Connected components and contacts.** Components are taken through shared dual vertices, so two loops touching at a vertex form one component and (7) needs no resolution of crossings. Two components can be close and share tested sites. This does no harm, since (8) bounds the whole family jointly, counts the union of tested sites and never factorises over components. Families that cannot occur together contribute zero and are only added to the upper bound.
4. **Winding components.** They are in the product (7), because the parity argument uses only the crossings with one fixed $\Gamma$. They have length at least $L$, so the case $j\ge L/4$ of ⟨1⟩3 counts them. The planar argument is applied only for $j<L/4$, where the tour closes in the lift and its bounding rectangle embeds in the torus.
5. **Counting.** Checked with the stated constants, see AT6 ⟨1⟩3 below. The count does not depend on the length of $\Gamma$.
6. **Hölder and normalisation.** The exponent per nonempty tile is $\frac{NM/m^2}{lh}=\frac{2b^2}{16b^2}=\frac18$ for both orientations. The same rate $f'$ occurs in both parts of (1), so the bulk factor cancels exactly.
7. **Doubled time.** $M=Hb=2Lb=2N$. The two marks in AT7 are $L$ slots apart on a circle of $2L$, hence at time $N$ either way round, and the denominator is $\operatorname{Tr}T^{2N}$. This matches the assumption on $W_*$.
8. **No joint gap.** (9) follows from discarding nonnegative terms in a double sum over the spectrum. It says that $P\Omega$ has little weight where $\mu^N$ is far from $1$. It does **not** say that $P\Omega$ is close to a multiple of $\Omega$. That would need a simple top and a scaled gap, which the text rightly does not claim.

## Step checks

### AT5

| Step | Finding |
|---|---|
| Inputs | Consistent. $Z(N,M)>0$ by (1), so $w$ is defined. Marks sit between consecutive factors $S_N$, because the time cut lies between the two half-layers $A^{1/2}$. |
| ⟨1⟩1 ⟨2⟩1 | Correct, with R1. Columns: $l=L/2$ or $L$, even since $4\mid L$. $\lvert\operatorname{Tr}\prod Y_i\rvert\le\prod\lVert Y_i\rVert_l$ is trace Hölder for arbitrary operators, so no positivity of the individual $Y_i$ is needed. The remark on *a single seam* is unnecessary. |
| ⟨1⟩1 ⟨2⟩2 | Correct. $b$ even puts the row cuts between integral powers $S_N^{b/2}$. Rows: $h=H$ or $H/2=L$, both even. The adjoint of $S^{b/2}M_1S^bM_2S^{b/2}$ is its time reflection because each $M_i$ is Hermitian. The reflections in space and time commute on the marks. |
| ⟨1⟩2 | Correct. In time $M/m=L/2\ge2$, in space $N/m=L/4\ge1$. The reduced torus contains one or two periods of the reflected pair in each direction, so all exponents are positive integers. The intermediate torus of size $(N,m)$ is nonnegative, which the second comparison needs. |
| ⟨1⟩3 | Correct. Each marked slot carries a product of commuting projections on disjoint blocks. |
| ⟨1⟩4 | Correct. $W\ge1$ and $\epsilon\le1$ justify replacing the actual counts of nonempty and mixed tiles by $k$ and $r$. |

### AT6

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct, including repeated traversals of a bond. For $x=y$ take the trivial path. Both sides are then $1$. |
| ⟨1⟩2 ⟨2⟩1 | Correct and generous. An even graph with $j$ edges has at most $j$ vertices and each tests the four corners of one square, so at most $4j$ sites are tested. The requirement is equivalent to *each $C$ is an entire component* because each $C$ is connected. |
| ⟨1⟩2 ⟨2⟩2 | Correct. $L$ and $H$ are even, so the four classes of bonds are the designated bonds of the four tilings. Different colours imply different labels, so these are mixed tiles for any $A$. |
| ⟨1⟩2 ⟨2⟩3 | Correct. $2^j\lvert\mathcal B\rvert^{16j}W^{16j/8}\epsilon^{j/32}=z_\epsilon^j$. |
| ⟨1⟩3 ⟨2⟩1 | Correct. The closed tour can be started at any vertex of the set, which ⟨2⟩4 uses. |
| ⟨1⟩3 ⟨2⟩2 | Correct. $L\le4j$ gives $2L^2\le32j^2$. |
| ⟨1⟩3 ⟨2⟩3 | Correct. The downward elimination keeps every square inside the bounding rectangle, and the last row vanishes because a finite even graph on a line is empty. An elementary boundary meets $\Gamma$ in the degree of the enclosed site along $\Gamma$, which is odd exactly at the two endpoints for $x\ne y$. |
| ⟨1⟩3 ⟨2⟩4 | Correct. $2(2j+6)^2=8(j+3)^2\le128(j+1)^2$ since $j+3\le4(j+1)$, and $32j^2$ is smaller. |
| ⟨1⟩4 | Correct. The product is finite on each torus and the majorant converges exactly when $4z_\epsilon<1$. |

### AT7

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $2P-1$ is the sum of the colours times the $P_s$ on that block, and the other sites sum to one. |
| ⟨1⟩2 | Correct. $P^2=P$ gives $\operatorname{Tr}T^{2N}P=\sum_{ij}\mu_i^{2N}\lvert P_{ij}\rvert^2$. The row and the column of $\Omega$ together give $\sum_j(1-\mu_j^N)^2\lvert P_{j\Omega}\rvert^2=\lVert(1-T^N)P\Omega\rVert^2$ with coefficient one. The remaining terms are nonnegative. The basis is chosen to contain the given $\Omega$, so degeneracy of the top is harmless. |

## Detail supplied for AT5 ⟨1⟩1 ⟨2⟩1

The text justifies the mirror by $S(G)=G=G^*$ and the stipulation on marked blocks. In a marked row the mark separates two half gates $G^{1/2}$. One must also know that the mirror preserves $G^{1/2}$ in the **time** reading, although $S(G^{1/2})$ need not be positive. This is true. It also shows that the hypothesis on the permutation $\pi$ is not needed for AT5–AT7.

**Status of R1.** Written by the referee. It has not been reviewed by a different model. Include it in the proof only after such a check.

**Named inputs.** $V$ is a finite-dimensional Hilbert space. $R\in V\otimes V$ is the standard cup of AT5, invariant under the flip and satisfying the zigzag. $G\in\operatorname{End}(V\otimes V)$ satisfies $G\ge0$ and $S(G)=G$. $Q$ is any orthogonal projection on $V^{\otimes2b}$. Write $X^{cd}_{ab}$ for the matrix entry with lower legs $a,b$ and upper legs $c,d$, in each case left then right, in the basis of (i). The turned reading has the left legs as input, so $S(X)^{bd}_{ac}=X^{cd}_{ab}$. A strip is the part of the marked checkerboard of AT5 between two spatial block boundaries, with the across gates there split into positive square roots in the turned reading. The external fact used is uniqueness of the positive square root.

**Output R1.** *(i) $V$ has an orthonormal basis with $R=\sum_ae_a\otimes e_a$. Let $\Theta_r$ be the antilinear map of $V^{\otimes r}$ that fixes the set of basis words and reverses each word, and put $X^\sharp=\Theta_rX\Theta_r^{-1}$. Then $G^\sharp=G$ and $(G^{1/2})^\sharp=G^{1/2}$.*

*(ii) If $Y$ is the turned operator of a strip with projections $Q$ on some blocks at marked slots, then $Y^*$ is the turned operator of the mirrored strip with the same $G$ and $G^{1/2}$, each $Q$ being replaced by $Q^\sharp$ on the mirrored block. Each $Q^\sharp$ is an orthogonal projection.*

*(iii) AT5–AT7 hold without the assumption that $P_s^\sharp$ is again one of the $P_{s'}$, if $Z_m[D]$ is defined by using $P_s^\sharp$ in the mirrored blocks.*

**⟨1⟩1.** The basis in (i) exists.

> **⟨2⟩1.** $Jv=(\langle v\rvert\otimes1)R$ is an antiunitary involution and $R=\sum_af_a\otimes Jf_a$ for every orthonormal basis $(f_a)$.
>
> **Proof.** The formula for $R$ is the expansion of its first factor. The zigzag gives $J^2=1$. Flip invariance reads $\langle w,Ju\rangle=\langle u,Jw\rangle$. With $w=Jv$ this is $\langle Jv,Ju\rangle=\langle u,v\rangle$.
>
> **⟨2⟩2. QED.** The vectors fixed by $J$ form a real form of $V$ on which the inner product is real. An orthonormal basis of it is an orthonormal basis of $V$. Use it in the formula of ⟨2⟩1.

**⟨1⟩2.** $G^\sharp=G$ and $(G^{1/2})^\sharp=G^{1/2}$.

> **⟨2⟩1.** $S(X^\sharp)=S(X)^*$ for every $X\in\operatorname{End}(V\otimes V)$.
>
> **Proof.** By definition $(X^\sharp)^{cd}_{ab}=\overline{X^{dc}_{ba}}$, so the entry $S(X^\sharp)^{bd}_{ac}$ is $\overline{X^{dc}_{ba}}$. Also $(S(X)^*)^{bd}_{ac}=\overline{S(X)^{ac}_{bd}}=\overline{X^{dc}_{ba}}$.
>
> **⟨2⟩2. QED.** By ⟨2⟩1 and the inputs $S(G^\sharp)=G^*=G=S(G)$, and $S$ is injective. The map $\sharp$ preserves products, adjoints and positivity since $\Theta_2$ is antiunitary. So $(G^{1/2})^\sharp$ is a positive square root of $G^\sharp=G$. Uniqueness gives the claim.

**⟨1⟩3.** (ii) holds.

**Proof.** In the basis of ⟨1⟩1 every contracted line in either reading identifies two equal indices. Thus an entry of $Y$ is a finite sum of products of entries of its gates, half gates and projections. Conjugate this sum and exchange the left and right boundary indices. Every interior tensor $X$ is replaced by $X^\sharp$ at the mirrored position with the time order unchanged. By ⟨1⟩2 the gates $G$ and the half gates next to the marks are unchanged. The two boundary half gates are self-adjoint in the turned reading and exchange places. $Q^\sharp$ is an orthogonal projection because $\Theta_{2b}$ is antiunitary.

**⟨1⟩4.** (iii) holds.

**Proof.** In AT5 ⟨1⟩1 the base tile at $(i,j)$ carries the original labels. Its spatial images carry the $P_s^\sharp$ by ⟨1⟩3, and its images in time are given by adjoints. The operations $\sharp$ and $*$ commute, so the reflected tiling is well defined. AT5 ⟨1⟩2–⟨1⟩4 use only that all marks are orthogonal projections on disjoint blocks. AT6 and AT7 use the marks only through (3) and through the original resolution $\sum_sP_s=1$.

**⟨1⟩5. QED.** Step ⟨1⟩1 with ⟨1⟩2 is (i), ⟨1⟩3 is (ii) and ⟨1⟩4 is (iii).

## Requested wording changes, none affecting the mathematics

1. $W$ denotes both the constant in (1) and the disagreement graph $W(\omega)$. Rename one.
2. State $4z_\epsilon<1$ in the output of AT6, since $B(\epsilon)$ is undefined otherwise.
3. State that $W$ and $\lvert\mathcal B\rvert$ stay fixed while $b$, $G$ and $L$ vary, and that (1) is assumed at each $L$ used.
4. The final scope says *square heat in AT7*. The assumption is on $\operatorname{Tr}T^{2N}$, twice the square time. A bound on $\operatorname{Tr}T^N$ implies it since $0\le T\le1$, but the two are different statements.
5. A52.1 and VR0(iv) are stated for fusion categories, and PR151 assumes more than one simple object. Here they serve as a pattern for an ordinary tensor contraction. R1, once checked, can replace the citation for the reflected strips.
6. Expand the label *AC-T*, which is not defined in the text.

## What remains open

- Hypothesis (2) for any actual family of faces and marks, with $\epsilon\to0$ at fixed $W$ and $\lvert\mathcal B\rvert$.
- The passage from an arbitrary unitary fusion category, with its punctures and seam, to the ordinary tensor-product setting. I did not examine any lift and assume none.
- Any conclusion about the number of ground states, a gap or the PR151 ratio. AT7 alone gives none.

**Signature — Claude Opus 5.6 (`claude-opus-5-6`), 23 December 2026.** AT5, AT6 and AT7 accepted in the scopes above, at SHA-256 `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`. All numbered steps were checked. R1 is a referee's supplement and awaits review by a different model.
