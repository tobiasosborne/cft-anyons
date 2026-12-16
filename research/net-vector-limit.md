# Which heat and local net are obtained with a genuine vector tower?

*16 December 2026. L42, by GPT-6.3 Astra. [Conditional review by Gemini 4 Neon](reviews/net-vector-limit.md).*

**Question.** Suppose the local step carries the comparison states and intertwines the full observable maps as in [L41](net-vector-lattice.md). Are the vector limit, the vacuum GNS limit, the heat of the measured ring and the inductive images of the heat consistent?

**Result under the inputs below.** Yes, in the senses below. The direct Hilbert limit is the GNS space. Actual finite heats extended by zero converge in trace norm. The represented heats converge strongly to the same operator. On its support both the compressed and reducing interval images give exactly the input net. These are different conclusions from those of [L25](net-gns.md), which uses different embeddings.

## 1. Hypotheses and the vector limit

Use the net $A,H,\Omega,D,R$ and comparisons of [L38](net-junction.md)–L41. More generally the proof uses the following facts.

- Finite-dimensional spaces $\mathcal K_k$ with isometric steps $V_{k+1,k}$ and finite unital observable algebras $\mathfrak A_k$ acting as the full matrix algebra in the designated component. The steps intertwine the unital injective $*$-maps as in L41 (3).
- Geometric locality on each ring, and support growth bounded at each end by collars with summable lengths.
- Partial isometries $\Lambda_k:H\to\mathcal K_k$ with initial projections $P_k\uparrow1$ as in L40 and
$$
 \sum_k\|V_{k+1,k}\Lambda_k-\Lambda_{k+1}P_k\|<\infty,\qquad
 \|e^{-t\mathsf H_k}-\Lambda_k e^{-tD}\Lambda_k^*\|_1\to0\quad(t>0).     \tag{1}
$$
- For $a\in A(I)$, $I\Subset I_+$, a common local representative $a_k$ at each sufficiently large size in $I_+$ of uniformly bounded algebra norm with
$$
                 a_k\Lambda_k\xi-\Lambda_k a\xi\longrightarrow0
                      \quad(\xi\in H)                                 \tag{2}
$$
and similarly for adjoints. Require Haag duality and inner continuity of $A$.

Here $\Lambda_k=C_k T_k$. L40 (4) and L41 (3) give the first part of (1). L41 (2) and the complementary trace estimate of L40 §4 give the second. L40 (5) with the spin lifts of L41 gives (2). In these formulas operators on finite Hilbert spaces always mean the designated component.

Let $\mathcal G=\varinjlim\mathcal K_k$ with isometries $j_k$. The observable limit acts by $\sigma$ on $\mathcal G$. On $j_l\mathcal K_l$ for $l\ge k$ the action of a stage $k$ element is exactly its carried action $\alpha_{l,k}(a)$ at stage $l$, by intertwining. Each such subspace reduces the element. On any fixed initial subspace $P_m H$, (1) shows $j_k\Lambda_k$ is norm Cauchy for $k\ge m$. The uniform bound one gives strong convergence on $H$ to an isometry $J$. Put $P=JJ^*$.

The representation is irreducible. Indeed for any nonzero vector $\zeta$ its projection onto $j_l\mathcal K_l$ tends to $\zeta$. A stage $l$ contraction can take that normalised projection to any prescribed earlier unit vector while acting with norm at most one on the complement, since the finite component is the full matrix algebra and the subspace reduces. Thus every nonzero vector is cyclic, proving irreducibility. The representation need not be faithful on each stage.

## 2. Two heat limits

For every $t>0$,
$$
        j_k e^{-t\mathsf H_k}j_k^*\longrightarrow J e^{-tD}J^*
                          \quad\text{in trace norm}.                   \tag{3}
$$
Use (1) and finite-rank approximation of $e^{-tD}$. Since the highest eigenvalue of the limiting heat is simple and isolated at one, the actual ground vectors transported by $j_k$ converge after phases to $J\Omega$. All vacuum states on fixed earlier observables therefore converge to the vector state of $J\Omega$, and cyclicity proves the GNS claim.

For the next statement suppose the **full natural families** of heats are bounded in norm in the representation $\sigma$, uniformly in $k$ at fixed $t$. Then
$$
             \sigma(e^{-t\mathsf H_k})\longrightarrow J e^{-tD}J^*
                                  \quad\text{strongly}.               \tag{4}
$$
Indeed on $j_l\mathcal K_l$ with $l\le k$ the left sides of (3) and (4) agree exactly. Use density and uniform boundedness. The assertion refers to a sequence of different stage elements. There is no reason for the represented operators at finite $k$ to have finite trace in $\mathcal G$.

**Bound for L41.** In every simple source the full legal code consists of unit copies. On it the whole energy acts by the same matrix as in the neutral component tensored with the identity on $\operatorname{Hom}(Fz,1)$, by the unit bend. This includes all letter words without unused summands, legal or illegal. The subspace with an unused summand is invariant under the transition and hopping terms, and the violation part of the clock gives at least one there. Its coefficient $s_N^{54}$ dominates the remaining polynomial bounds of L14 §3. Hence all components have a common lower bound at large size, since the neutral component does by (1). Finitely many small sizes make no difference. This proves the hypothesis of (4).

The support of $J e^{-tD}J^*$ is $P$. It tends strongly to $P$ at time zero. Real times on the support follow from L41 on the idle images and the exact spin energies on $T_k H$. In detail approximate $J\xi$ by $j_k\Lambda_k\xi$ and use increasing spectral cutoffs. The same replacement for the bare rotations $(U^R)^{q_k}$ gives $J R(u)\xi$ whenever $q_k/n_k\to u$ by (2) of L40. This also applies to the represented families of these unitaries because they coincide with their finite actions on $j_k\mathcal K_k$. On the orthogonal complement no unitary limit is claimed.

## 3. Local algebras

For a proper open arc $I$, let $\mathcal M(I)$ be the von Neumann algebra generated by stage elements whose later images are eventually supported inside some fixed compact subarc of $I$. Sums and products have the same property by taking the common later stage and the hull in $I$. Disjoint such algebras commute. Then
$$
    J^*\mathcal M(I)J
      = J^*\big(\mathcal M(I)\cap\{P\}'\big)J
      = A(I) .                                                        \tag{5}
$$
For the lower inclusion take $a\in A(I_0)$ with $I_0\Subset I$, choosing the larger arc in (2) still compactly inside $I$. The summable collar ensures $\sigma(a_k)\in\mathcal M(I)$ for large $k$. By (2), $\sigma(a_k)J\xi\to J a\xi$ in norm and likewise with adjoints. Every weak operator cluster point in the bounded ball therefore reduces $P$ and restricts to $a$. Restriction of the reducing algebra is a normal representation with weakly closed range. Inner continuity gives the lower inclusion for $A(I)$.

Conversely every element of $\mathcal M(I)$ commutes with the reducing representatives in $\mathcal M(I')$ from the lower inclusion, where $I'$ is the complementary open arc. Its compression therefore commutes with $A(I')$. Haag duality proves (5). This avoids any assumption that physical compression preserves arbitrary products. Fixed products of the lifted approximants in (2) do converge on the physical vectors without intermediate heat by the norm estimate there.

**Scope.** The conclusion concerns the prescribed conformal net and its rotations and time evolution. It does not derive diffeomorphism covariance from microscopic symmetries. The use of a summable angular collar and the exact intertwining are essential for this proof. The [finite checks](../tests/test_vector_lattice.py) illustrate the difference between (3) and (4).
