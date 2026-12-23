# Can a small cost for mixed coarse tiles control long-range order without positive individual histories?

*23 December 2026. Working proposal by GPT-6.3 Astra for independent review. AC-T, contour estimate. No claim of novelty or acceptance.*

**Problem.** The trace of a product of positive operators in time need not be nonnegative. A bound on a sum of unnormalised column norms can also lose a bulk factor for every column. Here the absence of a classical probability measure is handled by an exact product over connected components of a disagreement graph. The expansion specifies only sites touching selected components. The remaining insertions sum to the identity **before** any absolute values are taken.

## 1. Scalar checkerboard

**Named inputs.** $V$ is a finite-dimensional ordinary Hilbert space with symmetric standard cup, $G\in\operatorname{End}(V\otimes V)$ positive and invariant under the quarter turn. Its checkerboard on $2N$ letters has inside-square-root transfer $S_N\ge0$, with nonzero norm $\lambda'_N$. We use ordinary tensor products and ordinary traces with no seam. The two readings and reflected strips are the ordinary cup calculation of A52.1, PR10 T-A ⟨1⟩2 and PR151 VR0(iv). No lattice size is implicitly changed when taking a reflected strip.

Let $b$ be a positive even integer. Put $m=4b$. Let $N=L b$, $M=H b$, with $4\mid L$ and $H=2L$. The unmarked amplitude is $Z(N,M)=\operatorname{Tr} S_N^M$. Suppose there is one normalising rate $f'$ with
$$
 Z(N,M)\ge e^{f'NM},\qquad e^{-f'm^2}Z(m,m)\le W
 \tag{1}
$$
where $W\ge1$ is fixed. These hold in the intended application by the unmarked turn, the bulk bound and heat. The $G,b$ and even $f'$ can vary in a sequence, with the same $W$.

**Marks.** Use sites $(i,j)\in\mathbb Z/L\times\mathbb Z/H$. The spatial site $i$ is a block of $b$ cells. At time $jb$ a mark is placed at the cut between the two inside half-layers. Let $\mathcal B$ be a fixed finite set of labels and let $P_s$, $s\in\mathcal B$, be orthogonal projections summing to the identity, supported inside one block, with zero projections allowed. Translate identically to all blocks. Reflection of a labelled block in a spatial block boundary, with the adjoint convention of the turned reading, takes it to a block carrying $P_{\pi(s)}$ for an involutive permutation $\pi$. Reflection in a time cut midway between two successive marked times preserves the labels by Hermiticity. No outcome is assigned at an unused site, which means that the mark there is the identity.

For a partial assignment $\omega$ write $Z(\omega)$ for the marked trace. Its factors may be complex. For a full assignment define $w(\omega)=Z(\omega)/Z(N,M)$. Use $\langle g\rangle=\sum_\omega w(\omega)g(\omega)$ for functions of the full assignments. By multilinearity this functional is normalised and an event prescribing particular labels on a subset has value $Z(\omega_{\rm subset})/Z(N,M)$.

**Tiles.** Tile the sites by horizontal dominoes ($2$ columns and $1$ row) or by vertical dominoes ($1$ column and $2$ rows), allowing either origin parity along their long direction. The spatial cuts are block boundaries and the time cuts are midway between marked times. For any domino content $D$ with zero, one or two labels specified, let $Z_m[D]$ be the amplitude on the $m$ by $m$ torus, made by reflecting this tile repeatedly at its four boundaries. Thus labels are reflected by $\pi$ across a spatial boundary. The widths $b,2b$ and heights $b,2b$ divide $m$ with even quotient. Call the tile *mixed* when both sites are specified with different labels.

Assume $0<\epsilon\le1$ and
$$
 |e^{-f'm^2}Z_m[D]|\le\epsilon\qquad\text{for all mixed dominoes}.
 \tag{2}
$$

**Output AT5.** If $\omega$ prescribes $k$ sites and has at least $r$ mixed tiles in one of the four tilings, then
$$
 \frac{|Z(\omega)|}{Z(N,M)}\le W^{k/8}\epsilon^{r/8}.
 \tag{3}
$$

**⟨1⟩1.** If the tiling has $l$ tile columns and $h$ tile rows, then
$$
 |Z(\omega)|\le \prod_{i=1}^{l}\prod_{j=1}^{h}
                  Z_{\rm full}[D_{ij}]^{1/(lh)} ,
 \tag{4}
$$
where $Z_{\rm full}[D]$ is the amplitude of the reflected tiling by that tile on the $N$ by $M$ torus. All factors on the right are nonnegative.

> **⟨2⟩1.** In the spatial reading a tile column has an operator $Y_i$. Its mirror carries $Y_i^*$. Hence
> $$
> |Z(\omega)|\le\prod_{i=1}^l
>              \big(\operatorname{Tr}(Y_iY_i^*)^{l/2}\big)^{1/l}.
> $$
>
> **Proof.** Split every across gate at the spatial boundary into two positive square roots in the turned reading. The sites are inside the resulting strips. A single seam of that reading can be placed between marked rows. Reflection gives the Hilbert space adjoint, since $S(G)=G=G^*$ and a marked block is mirrored as stipulated. The ordinary trace contracts the columns cyclically. Use trace Hölder with all exponents $l$, which is even.
>
> **⟨2⟩2. QED.** The factor for $i$ before its $1/l$ power is a torus tiled in space by column $i$ and its mirror. In the time reading divide it into the $h$ tile rows. Each row is a product of transfers and marks, with the cut midway between marked slots. Adjoints reverse the order and preserve the Hermitian labels. Hölder with exponents $h$ gives the analogous reflected rows. The two reflections commute on the labels, so each resulting history is exactly the tiling by its selected $D_{ij}$. These traces of powers of positive products $YY^*$ are nonnegative. This proves (4).

**⟨1⟩2.** For any nonempty selected tile,
$$
 0\le Z_{\rm full}[D]\le Z_m[D]^{NM/m^2}.
 \tag{5}
$$

**Proof.** First retain the spatial width $N$. The full reflected tiling is an ordinary trace of the $h/2$ power of the positive product of one tile row with its adjoint. Reducing the time height to $m$ reduces the exponent by the factor $M/m\ge1$. The sum of powers of nonnegative numbers satisfies $\sum x_i^\alpha\le(\sum x_i)^\alpha$ for $\alpha\ge1$. Apply this comparison in time and then in space to the resulting torus, reducing its width from $N$ to $m$. The space reading is again the trace of a positive product to an integer power, by the alternating reflected columns. All sizes have an integral number of the two-row and two-column periods. This proves (5).

**⟨1⟩3.** For every tile, $0\le Z_m[D]\le Z(m,m)$.

**Proof.** Positivity is the reflection argument of ⟨1⟩1. At every marked time the product of the disjoint projections and identities is a contraction. Trace Hölder on all $m$ single periods, with the contractions in operator norm, gives the upper bound.

**⟨1⟩4. QED.** Divide (4) by $Z(N,M)$, distributing its $1/(lh)$ power to every factor. For an empty tile the ratio is exactly one. For each other tile use (1), (5) and ⟨1⟩3, using (2) when mixed. Since $lh=NM/(2b^2)$, the exponent of $W$ or $\epsilon$ per nonempty tile is $2b^2/m^2=1/8$. There are at most $k$ nonempty tiles. This proves (3).

## 2. A contour estimate for signed amplitudes

**Inputs.** Keep AT5. For a subset $A\subseteq\mathcal B$ give a vertex colour $+1$ on $A$ and $-1$ otherwise, writing $\sigma_x$ for the colour at site $x$. Put
$$
 z_\epsilon=2|\mathcal B|^{16} W^2\epsilon^{1/32},\qquad
 B(\epsilon)=\exp\left(\sum_{j\ge1}128(j+1)^2\,4^j\,z_\epsilon^j\right)-1
$$
when $4z_\epsilon<1$.

**Output AT6.** For every two sites $x,y$,
$$
 |1-\langle\sigma_x\sigma_y\rangle|\le B(\epsilon)\ \longrightarrow\ 0
 \qquad(\epsilon\downarrow0)
 \tag{6}
$$
uniformly in $L$, $A$ and the locations. The estimate does not require the weights $w(\omega)$ to be real or positive.

**⟨1⟩1.** For a full assignment let $W(\omega)$ denote the set of dual edges crossing bonds with different binary colours. It is an even graph, i.e. every vertex has even degree. Fix a primal path $\Gamma$ from $x$ to $y$. Call a connected nonempty even set of dual edges *odd for $\Gamma$* if it meets $\Gamma$ an odd number of times, counting crossings with multiplicity. For each such set $C$ let $I_C$ be the indicator that it is an entire connected component of $W(\omega)$. Then
$$
 \sigma_x\sigma_y=\prod_{C\ {\rm odd\ for}\ \Gamma}(1-2 I_C).
 \tag{7}
$$

**Proof.** Around any square the number of colour changes is even. Traversing the path multiplies by $-1$ for each colour change. Group these crossings by connected components of the dual edge set, including components that wind around the torus. This proves (7) for each assignment.

**⟨1⟩2.** Let $\mathscr F$ be a finite nonempty family of distinct sets in (7) of total length $j$. Then
$$
 2^{|\mathscr F|}\left|\left\langle\prod_{C\in\mathscr F} I_C\right\rangle\right|
 \le z_\epsilon^j.
 \tag{8}
$$

> **⟨2⟩1.** If the event is nonempty, its indicators are determined by at most $16j$ site labels.
>
> **Proof.** The specified components are pairwise vertex-disjoint. Require all dual edges of each component to be present, and every other dual edge incident to its vertices to be absent. At most $2j$ dual vertices are used, each with at most four incident edges, each edge testing two primal labels. These requirements specify exactly the event without any test elsewhere.
>
> **⟨2⟩2.** Among the $j$ required colour changes at least $j/4$ belong to disjoint tiles of one of the four permitted tilings.
>
> **Proof.** Partition primal bonds according to their orientation and the parity of the initial coordinate in the positive direction of that orientation. Each class consists of the designated bonds of a tiling by disjoint dominoes. Both endpoints of each such bond have been tested, and differing binary colours imply distinct labels.
>
> **⟨2⟩3. QED.** Expand the event into at most $|\mathcal B|^{16j}$ possible partial assignments on just the tested vertices. The values of the unspecified vertices have already been summed. Apply (3) and ⟨2⟩2 to each partial assignment, then the triangle inequality and $2^{|\mathscr F|}\le2^j$. Impossible events contribute zero. This proves (8).

**⟨1⟩3.** The number of connected even sets of length $j$ odd for $\Gamma$ is at most $128(j+1)^2 4^j$, uniformly in the torus and in the path.

> **⟨2⟩1.** Such a set can be traced by a closed walk using its $j$ edges once.
>
> **Proof.** Follow unused incident edges until returning to the starting vertex, which is the only possible first stopping point by even valency. If any edge is unused, connectedness allows splicing another such tour at an already visited vertex. Continue until all edges have been used.
>
> **⟨2⟩2.** If $j\ge L/4$, there are at most $32j^2$ choices of starting vertex.
>
> **Proof.** The entire torus has $L H=2L^2\le32j^2$ vertices.
>
> **⟨2⟩3.** If $j<L/4$, the set has a vertex within coordinate distance $j+2$ of $x$ or $y$.
>
> **Proof.** Lift the tour of ⟨2⟩1 to the square lattice. Its coordinate spans are at most $j$ and its endpoints coincide because its length is smaller than each period. The lifted even graph is a sum modulo two of elementary dual square boundaries in its bounding rectangle. To see the last statement, starting at its highest nonempty row, add modulo two the squares just below every horizontal edge of that row. This erases those edges. Even valency then erases the vertical edges descending from that row. Continue downward. On the final row a finite even graph on a line is empty. The rectangle injects into the torus. Every elementary boundary meets $\Gamma$ modulo two according to whether the enclosed primal vertex is one of its two endpoints. An odd intersection therefore requires an endpoint in the rectangle, giving the asserted distance.
>
> **⟨2⟩4. QED.** The two boxes of coordinate radius $j+2$ in ⟨2⟩3 have at most $2(2j+6)^2\le128(j+1)^2$ possible vertices. Use also ⟨2⟩2. Once a start is fixed, each of the $j$ steps has at most four choices. This bounds all possible sets via their tours.

**⟨1⟩4. QED.** Expand the finite product (7) and omit its constant term. By (8) the sum of absolute contributions is at most $\prod_C(1+z_\epsilon^{|C|})-1$, bounding even those families whose components could never occur together. Use $1+s\le e^s$ and ⟨1⟩3. This gives (6) and its uniform limit.

## 3. What the estimate gives on the stationary vector

**Inputs.** Keep the preceding assumptions. Let $P$ denote the sum of the projections in $A$ at a chosen spatial block. Let $T=S_N/\lambda'_N$ be the positive transfer of norm one, and let $\Omega$ be any Hilbert unit vector at its top. Assume
$$
 \operatorname{Tr}T^{2N}\le W_*.
$$

**Output AT7.** If $4z_\epsilon<1$,
$$
 \|(1-T^N)P\Omega\|^2\le W_* B(\epsilon)/4.
 \tag{9}
$$

**⟨1⟩1.** With $x,y$ in the same spatial column a time $N$ apart,
$$
 1-\langle\sigma_x\sigma_y\rangle
  =4\frac{\operatorname{Tr} T^N P T^N(1-P)}{\operatorname{Tr}T^{2N}}.
$$

**Proof.** Summing all other sites leaves only the two marks $2P-I$ and the two powers. Expand and use cyclicity. The numerator is nonnegative by the positive square roots of the two projections and the sandwich.

**⟨1⟩2. QED.** In an orthonormal eigenbasis of $T$ containing $\Omega$ write $\mu_i$ for the eigenvalues and $P_{ij}$ for the entries of $P$. The numerator before multiplication by four equals
$$
 \operatorname{Tr}T^{2N}P-\operatorname{Tr}T^N P T^N P
   =\tfrac12\sum_{i,j}|\mu_i^N-\mu_j^N|^2 |P_{ij}|^2 .
$$
Here $P=P^*=P^2$. The terms with one index equal to the chosen vector give the squared norm in (9). Apply (6) and the trace bound.

**Scope.** The only smallness assumption is (2) for the finitely many mixed tiles, in addition to the unmarked bounds (1) and the square heat in AT7. The estimate uses the periodic reflection of actual local marks and does not apply to a list of unmarked scalar traces without the underlying operators.
