# Disk link patterns and graph-independent ground expectations

*14 December 2026. [Independent review](reviews/disk.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** The half-$E_8$ chain of [H12](two-edges.md) is the $E_8$ height model on even-based walks. The $A_{29}$ height model has the same loop value $\delta=2\cos(\pi/30)$. Do the two ground states give the same expectation to every Temperley–Lieb word?

**Answer in brief.** Yes (H16). Every noncrossing perfect matching of the $2N$ boundary points of a disk gives a nonzero, non-negative vector in the height space of any tree with loop value $\delta$. The height operators $U_i$ move these vectors by the same rule on every graph. A Perron–Frobenius argument on the finite set of matchings then fixes all ground expectations by data that see only $\delta$ and $N$. Rotating the disk also gives invariance under the one-step shift.

## 1. Setting

Let $G$ be a finite connected bipartite tree with at least two vertices, adjacency $A$, Perron–Frobenius eigenvalue $\delta$ and positive eigenvector $(d_a)$, so $\sum_{b\sim a}d_b=\delta d_a$. Put $2N\ge2$ points $0,\dots,2N-1$ on a circle, indices in $\mathbb Z/2N$, and call the arc between points $j$ and $j+1$ gap $j$. A height configuration labels each gap by a vertex, with neighbouring gaps labelled by neighbouring vertices. The sector is the colour of the label on gap $0$, and $K_s$ is the space spanned by the configurations of sector $s$, with orthonormal basis.

The operator $U_i$ acts on points $i,i+1$. It changes only the label $b$ of gap $i$, and only when the outer gaps carry the same label $a=c$. Its entry to a new label $b'$ is
$$\delta_{ac}\,\frac{\sqrt{d_bd_{b'}}}{d_a}.$$
The rule is the same for every $i$, the seam included. The operators $U_i$ preserve each sector, since $b$ and $b'$ are both neighbours of $a$. For $G=E_8$ and $s$ even, $K_s$ with these $U_i$ is the half-$E_8$ chain by [H12](two-edges.md) item 1 and the remark after its proof.

## 2. Result

**H16.** Let $\Omega$ be a unit ground vector of $-\sum_iU_i$ on $K_s$. Then $\Omega$ is unique up to phase. For every word $w=U_{i_1}\cdots U_{i_k}$ the number $\langle\Omega,w\,\Omega\rangle$ depends only on $\delta$, $N$ and $(i_1,\dots,i_k)$. It is the same for both sectors and for every tree with the same $\delta$, and it is unchanged when every index is raised by one.

In particular the half-$E_8$ values equal the $A_{29}$ values, at every $N$ and for every word. A different convention for the bond labels of H12 shifts all indices by a constant, which the last item absorbs.

## 3. Proof

**Step 1 (uniqueness).** The matrix of $\sum_iU_i$ on $K_s$ is nonnegative and symmetric. Root $G$ at a leaf $r$ with neighbour $n$. The levelling of [H14](parity.md) Step 2 uses only that $G$ is a tree, so every configuration in $K_s$ is joined by flips to the single alternating configuration on $\{r,n\}$ in sector $s$. Each flip is a positive entry of some $U_i$. So the matrix is irreducible, and Perron–Frobenius gives a simple top eigenvalue with a strictly positive eigenvector $\Omega$.

**Step 2 (link vectors).** A noncrossing perfect matching $P$ of the points cuts the disk into $N+1$ regions. Each gap lies on exactly one region. Along the boundary of a region chords and gaps alternate, so its degree $\deg R$, the number of chords on it, equals its number of gaps. Neighbouring gaps lie across a chord in adjacent regions. Call a configuration consistent with $P$ if all gaps of each region share one label $a_R$. Adjacency of regions across a chord then forces adjacent labels. Put
$$v_P=\sum_{\text{consistent}}\ \prod_R d_{a_R}^{\,1-\deg R/2}\ |\text{configuration}\rangle,$$
projected to $K_s$. Mapping the dual tree of regions onto one edge of $G$ shows that each sector has a consistent configuration. So $v_P$ is nonnegative and nonzero.

**Step 3 (intertwining).** Suppose first that $i$ and $i+1$ are paired. Gap $i$ is a region of degree one with label $b$, and both outer gaps lie in the region across the chord, with label $a$. The vector $v_P$ carries the factor $\sqrt{d_b}$ there, and
$$\sum_{b\sim a}\sqrt{d_b}\,\frac{\sqrt{d_bd_{b'}}}{d_a}=\delta\sqrt{d_{b'}}.$$
Hence $U_iv_P=\delta\,v_P$.

Otherwise $i$ is paired with $j$ and $i+1$ with $k$. Gap $i$ lies in a region $B$ of degree $l\ge2$, and the outer gaps lie in regions $A$ and $C$ across the two chords. These are distinct, since the dual graph is a tree. Let $P'$ replace the chords $(i,j),(i+1,k)$ by $(i,i+1),(j,k)$. In $P'$ the regions $A$ and $C$ merge into one region of degree $\deg A+\deg C$, the rest of $B$ becomes a region of degree $l-1$, and gap $i$ becomes a new leaf region. A configuration survives $U_i$ only if $a_A=a_C=a$. The output then has the label $a$ on the merged region, the old label $b$ on the residual region and a new label $b'\sim a$ on gap $i$. That is exactly a configuration consistent with $P'$. Conversely each configuration consistent with $P'$ has one preimage, because $l-1\ge1$ and the old label $b$ survives on another gap of $B$. The ratio of weights is
$$\frac{d_a^{1-(\deg A+\deg C)/2}\,d_b^{1-(l-1)/2}\,d_{b'}^{1/2}}{d_a^{1-\deg A/2}\,d_a^{1-\deg C/2}\,d_b^{1-l/2}}=\frac{\sqrt{d_bd_{b'}}}{d_a},$$
which is the matrix entry. Hence $U_iv_P=v_{P'}$. Nothing distinguishes the seam, since the points lie on a circle.

**Step 4 (the matching chain).** Let $P_0$ pair $i$ with $i+1$ for every odd $i$, and let $\mathcal O$ be the finite set reachable from $P_0$ by the moves of Step 3. Write $\hat U_i$ for the move as a matrix on the span of $\mathcal O$, with $\hat U_iP=\delta P$ or $P'$, and $M=\sum_i\hat U_i$. Applying $\hat U_i$ for all odd $i$ in turn sends any $P$ to a positive multiple of $P_0$, because a later move at another odd bond never breaks a chord already made. So $M$ is nonnegative and irreducible, with Perron eigenvalue $\rho$, a positive right eigenvector $r$ and a positive left eigenvector $l$. These depend only on $\delta$ and $N$.

Let $J$ send $P$ to $v_P$. Step 3 gives $U_iJ=J\hat U_i$. Then $Jr$ is nonnegative, nonzero and satisfies $\sum_iU_i\,Jr=\rho\,Jr$. By Perron–Frobenius for the irreducible matrix of Step 1, a nonnegative eigenvector is the top one. So $Jr$ is proportional to $\Omega$. The row $\langle\Omega|J$ has entries $\langle\Omega,v_P\rangle>0$ and satisfies $\langle\Omega|J\,M=\rho\,\langle\Omega|J$. By uniqueness it is a positive multiple of $l$. Therefore
$$\langle\Omega,w\,\Omega\rangle=\frac{l\,\hat U_{i_1}\cdots\hat U_{i_k}\,r}{l\,r}.$$
The calculation uses neither injectivity of $J$ nor its Gram matrix.

**Step 5 (rotation).** Rotating the disk by one point sends $P_0$ to the matching $P_1$ of even bonds, and conjugates $\hat U_i$ to $\hat U_{i+1}$. Applying all even bonds in turn to $P_0$ puts $P_1$ in $\mathcal O$, so the rotation permutes $\mathcal O$ and commutes with $M$. It fixes $r$ and $l$ up to positive scalars, which cancel in the formula. $\square$

## Open

- Whether the same holds for the positive sign $+\sum_iU_i$. Steps 2 and 3 apply, but the Perron argument does not.
- Graphs with cycles. Step 2 uses the tree only through Step 1, and the intertwining in Step 3 holds on any graph with a positive Perron vector. Uniqueness of the ground state and positivity of $\langle\Omega|J$ were not examined there.
- Nothing is claimed about spectra beyond the top level, gaps, observables that are not words in the $U_i$, continuum limits, central charges or the identification of sectors. Novelty is not assessed.

## Consequences

- H16 gives item 3 of [H14](parity.md) for every tree with the negative sign, including Ising on $A_3$, which H14 left open. It does not give the unitary of H14 item 2.
- The inputs of [R20](local-tests.md), namely $u$, $b$, $\tau$ and $\|B(\pm\frac\pi N)\Omega\|$, are determined by word expectations, squaring the norm in the last case. So they coincide exactly for half-$E_8$ and $A_{29}$ with $a<0$, and hypothesis (T) of R20 holds on every tree by Step 5. No local test of that kind can tell the two models apart.

## Exact check

[The six-point test](../tests/test_disk.py) checks every reconnection for all five disk matchings against every closed walk on $E_8$ and $A_{29}$, in both parities. It uses a diagonal similarity which multiplies the coefficient of a path by the product of $\sqrt{d_b}$ over its gaps. Each region then contributes just $d_{a_R}$, and the height matrix has entry $d_{b'}/d_a$ on a backtrack. Both graphs use the same exact number field. This tests the intertwiner, leaving the argument for arbitrary size to Steps 1–5.

## References

- [H12](two-edges.md) item 1 and the remark after its proof, for the half-$E_8$ chain as the even $E_8$ height model in the Pasquier gauge.
- [H14](parity.md) Step 2, for the flip connectivity.
- The Perron–Frobenius theorem for irreducible nonnegative matrices is standard. No source was consulted, and no source on link patterns or height models was checked for this note.
