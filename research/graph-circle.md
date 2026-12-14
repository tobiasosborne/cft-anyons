# Disk expectations on every bipartite graph

*14 December 2026. [Independent review](reviews/graph-circle.md). Proof by GPT-6.3 Astra, refereed and written up by Opus 5.5.*

**Question.** [H16](disk.md) fixes all ground expectations of Temperley–Lieb words by $\delta$ and $N$, but only on trees. On a graph with cycles the height chain splits into winding sectors. Can one of them compete with the disk sector for the ground state?

**Answer in brief.** No (G4). The walks whose edge words cancel to nothing carry the disk vectors and form one flip-connected block. Every other block is annihilated by the product of the odd caps. Closing a word to a torus bounds its trace on the walk space by a constant times its value in the disk module. Removing the odd product from $L^N$ then strictly lowers the Perron value of the disk module, and so every other block lies strictly below the disk block.

## 1. Setting

Let $G$ be a finite connected bipartite multigraph with at least one edge. Each edge $e$ from $a$ to $b$ has a reverse $\bar e$ from $b$ to $a$. Let $A$ count edges between vertices, $\delta\ge1$ its Perron value and $d>0$ its Perron vector, so $\sum_b A_{ab}d_b=\delta d_a$.

Put $2N\ge2$ points on a circle, indexed by $\mathbb Z/2N$, and let gap $j$ lie between points $j$ and $j+1$. A walk assigns to each point $j$ an edge from the label of gap $j-1$ to the label of gap $j$. The sector $s$ is the colour of gap $0$, and $K_s$ has the walks of sector $s$ as orthonormal basis. Point $i$ and point $i+1$ form a *backtrack* if their edges are $e$ and $\bar e$. The operator $U_i$ annihilates a walk unless points $i,i+1$ form a backtrack. With outer label $a$ and inner label $b$ it replaces $(e,\bar e)$ by any $(f,\bar f)$ with $f$ from $a$ to $b'$, with entry $\sqrt{d_bd_{b'}}/d_a$. The seam is not special. Put $L=\sum_iU_i$, a symmetric nonnegative matrix.

A walk is *null* if its cyclic edge word reduces to the empty word by deleting backtracks, cyclically adjacent pairs included. Equivalently the closed walk is null-homotopic in $G$. Inserting or deleting a backtrack preserves the reduced cyclic word, so $L$ preserves the null subspace $K_s^0$ and its orthogonal complement $K_s^{\rm w}$ within $K_s$.

For a noncrossing perfect matching $P$ let $v_P$ be the sum, with the weights $\prod_Rd_{a_R}^{1-\deg R/2}$ of H16, over labellings that give each region $R$ one vertex $a_R$ and each chord one edge between the labels of the two regions it separates. Its support is the set of null walks whose cancellation pattern is $P$. Let $\hat U_i$, $M$, $P_0$, $r$ and $J$ be as in H16 Step 4, with $\rho$ the Perron value of $M$.

## 2. Result

**G4.** For every such $G$ and sector $s$ the following hold.

1. $U_iJ=J\hat U_i$ for every $i$.
2. $L$ has a simple top eigenvalue $\rho$ on $K_s$. Its eigenvector $\Omega$ is $Jr$ up to a scalar and is strictly positive exactly on the null walks.
3. If $K_s^{\rm w}\ne0$, its top eigenvalue is strictly less than $\rho$.
4. Hence every conclusion of H16 holds for $G$. Each $\langle\Omega,w\,\Omega\rangle$ equals $l\,\hat w\,r/l\,r$ and depends only on $\delta$, $N$ and the word. It agrees on all such graphs with the same $\delta$, trees included, and is invariant under the one-step shift.

No bound on the gap in item 3 that is uniform in $N$ is claimed.

## 3. Proof

**Step 1 (intertwining).** H16 Step 3 goes through with edge labels. At a paired bond the leaf carries $\sqrt{d_b}$, and summing over edges $e\colon a\to b$ gives $\sum\sqrt{d_b}\sqrt{d_bd_{b'}}/d_a=\delta\sqrt{d_{b'}}$. At a reconnection, points $i$ and $i+1$ carry the edges of chords $(i,j)$ and $(i+1,k)$. The walk survives only if these are $e$ and $\bar e$, so the merged chord $(j,k)$ inherits $e$ and the new chord $(i,i+1)$ takes the new edge $f$. The bijection and the weight ratio are those of H16. This is item 1.

**Step 2 (the null block).** Every null walk lies in the support of $v_P$ for its cancellation pattern $P$. By [H19](field.md) Step 3, $\hat U$-words reach every $P$ from $P_0$ with coefficient one, so $v_P=w_Pv_{P_0}$. All entries are nonnegative, so each walk in that support is joined by flips to the support of $v_{P_0}$. That support consists of walks with one label $a$ on all even gaps and an exact backtrack at each odd gap. Odd flips first make every odd gap equal to one neighbour $b$ through one edge $g$. The flips $U_{2j}$ then move each even gap in turn to any $a'\sim b$ through any edge, and the result again has one even label. Two-step moves reach every vertex of colour $s$, since $G$ is connected. So $L$ is irreducible on $K_s^0$. The vector $Jr$ is nonnegative, nonzero, supported in $K_s^0$ and satisfies $LJr=\rho\,Jr$. Perron–Frobenius makes $\rho$ the simple top eigenvalue of $L$ on $K_s^0$, with $Jr$ strictly positive there.

**Step 3 (torus trace).** A word $w$ is an annular Temperley–Lieb diagram. Its trace on the span of all walks is a sum over labellings of the torus obtained by gluing top to bottom. Each region of the complement of the loops gets a vertex and each loop gets an edge joining the labels on its two sides. A loop with the same region on both sides therefore contributes nothing. A cap or cup enclosing label $b$ inside label $a$ contributes $\sqrt{d_b/d_a}$, and vertical strands contribute nothing. With $R$ on the left, a horizontal tangency of a boundary curve turns towards $R$ exactly when $R$ is the enclosed side. So the exponent of $d_{a_R}$ is half the signed count of horizontal tangencies along $\partial R$. That is $(2\pi)^{-1}\oint_{\partial R}k_g$ in the flat metric, which is $\chi(R)$ by Gauss–Bonnet. Removing an innermost contractible loop sums $d_b/d_a$ over edges and returns $\delta$, with the outer region's characteristic restored. What remains is either an empty torus contributing $|V|$ or $e\ge1$ parallel essential loops bounding annuli contributing $\mathrm{Tr}A^e$. Both are at most $|V|\delta^e$. Writing $\ell_T(w)$ for the number of loops on the torus,
$$\mathrm{Tr}_{K_s}(w)\le|V|\,\delta^{\ell_T(w)}.$$
Capping both ends of the cylinder with $P_0$ instead gives a sphere with $\ell_S(w)$ loops, and $\langle P_0,\hat wP_0\rangle=\delta^{\ell_S(w)}$ for the sphere form $\langle P,Q\rangle=\delta^{\ell(P,Q)}$ on matchings. Closed loops inside the cylinder appear in both closures. Every other torus loop passes through one of the $2N$ glued points. Since $\delta\ge1$,
$$\mathrm{Tr}_{K_s}(w)\le|V|\,\delta^{2N}\langle P_0,\hat wP_0\rangle .$$

**Step 4 (strict separation).** Let $\Pi=U_1U_3\cdots U_{2N-1}$ and $B=L^N-\Pi$. Expanding $L^N$ over ordered index sequences and deleting one sequence for $\Pi$ shows that $B$ is a sum of words. The same deletion gives $\hat B=M^N-\hat\Pi\ge0$. A walk survives $\Pi$ only if all odd gaps are backtracks, which makes it null. So $\Pi K_s^{\rm w}=0$ and $B=L^N$ on $K_s^{\rm w}$. If the complement is empty there is nothing to compare. Otherwise let $\lambda$ be the spectral radius of $L$ on $K_s^{\rm w}$. Since $L$ is symmetric and $B^{2m}$ has nonnegative entries,
$$\lambda^{2Nm}\le\mathrm{Tr}_{K_s^{\rm w}}B^{2m}\le\mathrm{Tr}_{K_s}B^{2m}\le|V|\delta^{2N}\langle P_0,\hat B^{2m}P_0\rangle .$$
Taking $2m$th roots and using the spectral radius formula gives $\lambda^N\le\rho(\hat B)$. Every matching has an adjacent pair, so $M$ has a positive diagonal entry. Being irreducible by H16 Step 4, it is primitive and $M^N$ is irreducible. Now $0\le\hat B\le M^N$ with $\hat B\ne M^N$, so Perron–Frobenius gives $\rho(\hat B)<\rho^N$. Hence $\lambda<\rho$. This is item 3.

**Step 5 (conclusion).** By Steps 2 and 4, $\Omega=Jr$ up to a scalar. It is strictly positive on null walks and vanishes elsewhere. So $\langle\Omega|J$ is a positive left eigenvector of $M$, and H16 Steps 4 and 5 apply unchanged. $\square$

## Example and checks

In the two-vertex graph with two parallel edges, a walk alternating the two distinct edges returns to the same vertex after two steps but contains no backtrack. Every bond kills it. Dropping the edge identifiers would falsely put it in the null block.

[Exact checks](../tests/test_general.py) verify the reconnection and Gram identities for the double edge, the square and the four-leaf star, all at $\delta=2$. In the Gram calculation of [H17](height.md), gluing forces a common edge label along each loop. Summing that choice contributes the multiplicity $A_{ab}$ between its two heights, precisely the factor in the transition matrix of H17. Thus the same Gram matrix holds up to the common factor $\sum_{a\in s}d_a^2$.

## Limits

The proof gives no size-independent lower bound on the gap. It treats the negative sign and expectations of words in the bonds. A general graph alone supplies no categorical algebra of extra observables.

## References

- [H16](disk.md) Steps 3–5 and [H19](field.md) Step 3, for $v_P=w_Pv_{P_0}$.
- Perron–Frobenius, including strict monotonicity of the spectral radius under an irreducible upper bound, and Gauss–Bonnet for compact flat surfaces with boundary, are standard. No source was consulted and novelty is not assessed.
