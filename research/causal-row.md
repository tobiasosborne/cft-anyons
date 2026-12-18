# Can a row at imaginary parameter move an observable backwards?

*18 December 2026. R55, by GPT-6.3 Astra. [Review record](reviews/causal-row.md).*

**Question.** The row is a cyclic contraction. Why should its action on a short measurement have any preferred direction? A signal could travel once around the other side of the ring.

**Idea.** In a double row the auxiliary cup passes through unchanged. The other part of the auxiliary space is precisely the fusion remainder. An exponentially small cyclic contraction of a fixed tensor gives exponentially small open contractions, even when the tensor is reducible. This controls the return around the far side.

## 1. Opening a cyclic contraction

**Inputs.** Let $V$ be a fixed finite-dimensional complex Hilbert space, $E$ another such space with a fixed orthonormal basis, and $A^{b,a}\in\operatorname{End}(V)$ for each output and input letter in that basis. At length $l$ form the open contraction $X_l$ on $E^{\otimes l}\otimes V$ with matrix entries on the physical factors
$$
                     A^{b_l,a_l}\cdots A^{b_1,a_1}.
$$
Assume the ordinary partial trace over $V$ satisfies
$\|\operatorname{Tr}_V X_{2j}\|\le C r^{2j}$ at all sufficiently large $j$, for $0\le r<1$.

**Output R55.1.** For every $\rho\in(r,1)$ there is $C_\rho<\infty$ such that $\|X_l\|\le C_\rho\rho^l$ at all lengths.

**⟨1⟩1.** Group pairs of letters and denote by $\mathcal B$ the unital matrix algebra they generate on $V$. Put
$$
       \mathcal I=\{b\in\mathcal B:
                        \operatorname{Tr}(bc)=0\text{ for all }c\in\mathcal B\}.
$$
This is a nilpotent two-sided ideal.

> **⟨2⟩1.** Each element of $\mathcal I$ is nilpotent and $\mathcal I$ is an ideal.
>
> **Proof.** Cyclicity gives the ideal condition. Every positive power of $b\in\mathcal I$ has trace zero. If any eigenvalue were nonzero, grouping the traces by distinct nonzero eigenvalues would contradict invertibility of the Vandermonde matrix on their first through last positive powers.
>
> **⟨2⟩QED.** The descending spaces $\mathcal I^j V$ stabilise at some $\mathcal B$-module $W$ with $\mathcal I W=W$. If $W\ne0$, choose a shortest finite list $w_1,\ldots,w_s$ generating it over $\mathcal B$. Then $w_s=\sum_i b_iw_i$ with $b_i\in\mathcal I$ by the ideal property. By ⟨2⟩1, $1-b_s$ has a polynomial inverse, so $w_s$ is redundant. This contradiction proves that some power of $\mathcal I$ kills $V$.

**⟨1⟩2.** In an orthogonal splitting of the filtration $\mathcal I^jV$, each diagonal block of the open contraction of $l$ pairs has norm $\le C_\sigma\sigma^{2l}$ for any fixed $r<\sigma<\rho$.

**Proof.** Each matrix entry functional of that diagonal block annihilates $\mathcal I$ on $\mathcal B$. By the definition of the kernel and finite-dimensional linear algebra it is a linear combination of $b\mapsto\operatorname{Tr}(bc)$ for fixed $c\in\mathcal B$. Each such $c$ is a finite linear combination of products of pair letters, including possibly the identity. Thus the corresponding physical matrix is a finite linear combination of blocks of the traced contraction with a fixed number of extra pairs and fixed input and output there. Their norms are bounded by the trace norm estimate in the inputs, meaning the operator norm **after** taking the auxiliary trace. Absorb the finite initial lengths in the constant and sum over the fixed block entries.

**⟨1⟩3.** All blocks at even lengths have the claimed bound.

**Proof.** Each pair matrix is triangular for the filtration. In the block expansion of a product, the filtration level changes at most $\dim V$ times. Between changes the product is the diagonal block treated in step 2. At a change use the fixed single-pair norm. Each summand is a product on successive physical intervals with auxiliary indices contracted, so its norm is bounded by the product of those bounds. The number of choices of positions and levels is polynomial in the number of pairs. Absorb this polynomial by replacing $\sigma$ by $\rho$.

**⟨1⟩QED.** At odd lengths retain one extra letter, with fixed norm. Apply step 3.

## 2. A local estimate on the path

**Inputs.** Take [R45](path-transfer.md) and [R46](transfer-strip.md) on the path of $h$ heights, with both base colours. Fix $y\in\mathbb R$ and put
$$
      v=iy,\qquad d_v=|\sin(\gamma-v)|,\qquad
          V_n=T_n(v)/d_v^n,\qquad r=|\tanh(\pi y/(2\gamma))|.
$$
Here $n=2N$ is the fine length. Use increasing indices to the right as in R45 (1). A path matrix on the interval of edges $[i,j)$ changes only the heights strictly between $i$ and $j$, with a matrix on internal paths for each fixed pair of endpoint heights, acting identically elsewhere. Use the maximum of the block norms. The convention includes diagonal dependence on the two endpoint heights. A block with no possible exterior may be set to zero.

**Output R55.2.** For $r<\rho<1$ there is $C_\rho$ independent of $n$ and the interval such that for any path matrix $B$ on $[i,j)$ of length $l<n$ and any $0\le k<n-l$ there is a path matrix $B_k$ on $[i,j+k)$ with
$$
      \|V_n B V_n^*-B_k\|\le C_\rho \rho^k\|B\|,\qquad
                             \|B_k\|\le C_\rho\|B\| .                  \tag{1}
$$
The first norm is on the closed paths. In particular no extension to the left is required.

**⟨1⟩1.** On an empty interval of $m$ columns of the two rows $T(v)T(\gamma+v)/d_v^{2n}$, the open contraction in auxiliary coordinates has block form
$$
              \begin{pmatrix} 1_{\rm path}& Z_m\\0& Q_m\end{pmatrix},
                    \qquad \|Q_m\|\le C_\rho\rho^m .                  \tag{2}
$$
Here the upper space is the span of the auxiliary cups, and $1_{\rm path}$ passes a physical path unchanged, carrying the cup at its initial vertex to the cup at its last vertex.

> **⟨2⟩1.** The column matrices have an invariant cup subspace with the displayed action.
>
> **Proof.** Use as physical letters oriented nearest-neighbour edges of the height graph. The auxiliary space has basis the paths $(b,c,a)$ of length two at a column cut, from the top height to the bottom height. An entry with specified input edge $a\to a'$ and output edge $b\to b'$ is zero unless these endpoints match the two auxiliary paths. Its nonzero entries are those of R45.2 (3) at $v,v+\gamma$, divided by $d_v^2$. The cup at height $a$ is the unit vector proportional to $\sum_{c\sim a}\sqrt{\psi_c/\psi_a}\,|a,c,a\rangle$ with norm before normalisation $\sqrt d$. By R45.2 step 2 this passes through only on identical physical edges, with scalar $\phi_1(v)/d_v^2=1$. The orthogonal splitting at each pair of endpoints gives the triangular form, and contraction enforces path adjacency.
>
> **⟨2⟩2.** The quotient product has the stated bound.
>
> **Proof.** At even length $m$ the auxiliary trace of the lower block is zero on strings that are not closed walks. On closed walks it is
> $T_m(v)T_m(\gamma+v)/d_v^{2m}-1$,
> since the upper block gives the identity there. By R45.1 the second row is the adjoint of the first. Apply R46.1 (2), and then §1 to the lower block tensor. This controls its open contraction at all lengths in operator norm on edge strings and auxiliary paths.
>
> **⟨2⟩QED.** Combine the two substeps, also taking $Q_0$ to be the identity on the lower space.

**⟨1⟩2.** On any interval with an insertion of a path matrix $B$ there between the rows, the open two-row contraction has norm at most $C_h\|B\|$ uniformly in the length. This includes the empty insertion $B=1$.

> **⟨2⟩1.** With fixed endpoints for the two physical paths of a single normalised row, its matrix has norm at most a constant depending only on the height graph, for either parameter $v$ or $\gamma+v$.
>
> **Proof.** At $v$ the two eigenvalues of $R(v)$ on a local path space are $\sin(\gamma-v),\sin(\gamma+v)$ on the identity and cup parts respectively, of equal modulus $d_v$. The ordered open product divided by $d_v$ per column is unitary between paths with the extra auxiliary edge first and last. Fixed endpoints select a submatrix. For the other row use the conjugate transpose with the endpoints exchanged. The fourth-root gauge argument can be read directly from R45.1 step 1. Swapping the walks changes the normalised face weights by the positive ratio $\sqrt{\psi_{a_j}\psi_{b_{j+1}}/(\psi_{b_j}\psi_{a_{j+1}})}$ or its reciprocal according to the direction of comparison. The product telescopes to a bounded endpoint factor. Here $\gamma+v=\gamma-\bar v$.
>
> **⟨2⟩QED.** Fix the two auxiliary paths at the ends. Their outer and middle heights fix the endpoints of the three physical paths. The matrix is the product of the upper row block, the specified block of $B$ and the lower row block. Apply ⟨2⟩1. There are only a fixed number of auxiliary entries to sum.

**⟨1⟩3.** In the cyclic contraction, one may project the auxiliary state onto the cup immediately after the $k$ empty columns following the insertion, with error at most $C_\rho\rho^k\|B\|$.

**Proof.** The complementary projection selects the bottom row of (2) for those $k$ columns. Its norm is at most $C_\rho\rho^k$. Use step 2 for the insertion block and the remaining empty interval. The operator norm of the auxiliary trace is at most the fixed auxiliary dimension times the norm before tracing. These estimates hold on the full edge-string space before restriction to closed walks.

**⟨1⟩QED.** With the projection inserted, the remaining empty columns pass the cup exactly and identify the physical paths there. At the two ends of the interval $[i,j+k)$ the only retained auxiliary vector is the cup at the common height, depending on that height alone. Thus the resulting contraction is a path matrix on precisely that interval. Its block norms are bounded by step 2 on both pieces and unit cup vectors. Step 3 gives the error.

## 3. Repeated rows

**Inputs.** Keep §2 and fix any $0<\delta<-\log\rho$.

**Output R55.3.** For some constants $C,c$ depending only on the fixed parameters, after $p\ge1$ rows the operator $V_n^p B (V_n^*)^p$ differs from a path matrix on $[i,j+k)$ by at most
$$
                           C e^{cp-\delta k}\|B\|                      \tag{3}
$$
for $0\le k<n-l$. For $p=O(n)$ the full operators are uniformly bounded by $(1+o(1))\|B\|$.

**⟨1⟩1.** One step has a linear decomposition by increments $u=0,1,\ldots,n-l$, with the last increment allowed to be a general closed-path operator. The norms of the pieces are at most $C_1\rho^u\|B\|$.

**Proof.** In §2 use the projected contraction at zero, then successive differences of the projected contractions, then the remaining error from (1). For proper intervals the block norm of a difference on extendible endpoints equals its closed-path norm by fixing any exterior. Set nonextendible blocks to zero after each subtraction. Linearity and the bound follow by (1), with a fixed factor for shifting the exponent back by one.

**⟨1⟩2.** Iterating the decomposition gives a list of terms with total right increment $s$, whose norms, multiplied individually by $e^{\delta s}$, sum to at most $C_2^p\|B\|$.

**Proof.** Use step 1 on each remaining proper interval. Once the full circle is reached keep that support and use only the operator bound $\|V_n\|^2\le C_3$ from R46.1 (2) at each subsequent step. The one-step weighted norm sum is at most $\max(C_3,C_1/(1-\rho e^\delta))$ times the preceding norm. Induct on $p$.

**⟨1⟩QED.** Retain terms of increment at most $k$. They are all on the stated interval by identity padding. Step 2 gives the remaining error. R46.1 (2) gives $\|V_n\|^{2p}\le(1+C r^n)^p$, which tends to one for $p=O(n)$.

**Scope.** The finite estimate is in the direction of the ordered updates. Its constants may grow as $|y|$ increases. A single fixed value of $y$ suffices for each application with that parameter.
