# Can we match states on rings whose relative length difference vanishes?

*18 December 2026. A76, by GPT-6.3 Astra. [Review record](reviews/matched-rings.md).*

**Question.** What if two lattice sizes approach the same circumference, with no matching of their eigenvectors supplied? Do the same coupons identify actual vectors and products?

**Idea.** A charged state is approximated by a local preparation from the vacuum. Its norm is a ground expectation of a neutral word. The same test for a short time translation controls the energy lost in moving the preparation to the other ring.

## 1. Compactness of transported preparations

**Inputs.** Take [A68 §§1–3](charge-support.md) and [A74 §§1–2](charged-angles.md) with their uniform cup and buffered crossing hypotheses, $\mathcal D>1$. Use paired joint extractions at lengths $n,l=l_n$ where $l/n\to1$. Use a prime for the target. For a simple $z$ let $G_z=\pi_z(P)H_z$ and $G'_z=\pi'_z(P')H'_z$. Work on a common cut line with lifted positions measured in cells from the cut. In a bounded interval with positive clearance to the cut take bounded endpoint coupons $B_n$ from the unit to $z$. On the target use the identical coupons $B'_n$ at the same integer positions. Convergence of vectors to a physical vector means convergence in full norm in the ordered coordinates of [A48.3](charged-heat.md). Choose the finite ground vectors as the ground coordinates.

**Output A76.1.** If $\xi_n=B_n\Omega_n$ converges to a physical vector $\xi$, then $\xi\in G_z$ and $\xi'_n=B'_n\Omega'_n$ is relatively compact, with all cluster points in $G'_z$ of norm $\|\xi\|$. Ground inner products of any two such preparations differ by $o(1)$ between rings. All these assertions apply with the two lengths interchanged.

**⟨1⟩1.** Ground inner products agree up to $o(1)$ on the two rings, and all weak physical cluster points belong to the indicated components.

**Proof.** Any finite set of compact supports in the cut line fits with clearance into one proper interval. Use common extensions of [A54.2](arc-fields.md) and polarise A74.1 for the squared norm. For component membership take joint representatives of the lifted vacuum projection on a separated exterior arc by A68.2 step 3. They intertwine through the finite endpoint and fix the ground up to $o(1)$. Test against physical vectors on the output, using adjoint convergence of these exterior representatives. This puts each weak cluster point in the corresponding projection range. The same argument applies on both rings.

**⟨1⟩2.** For all sufficiently small fixed real $t$ one has
$$
      \lim_n\|(e^{it(n/l)D'_{z,l}}-1)\xi'_n\|^2
                              =\|(e^{itD_z}-1)\xi\|^2 .               \tag{1}
$$

**Proof.** Enlarge the common segment with positive clearance inside the cut line. Use its word dynamics with multiplier $n$ on both rings. For small times it approximates the two full endpoint translates in norm by the common collar argument of A54.3 step 2. The ground energy subtraction cancels and the ground vector is stationary. Thus the differences of translates and original maps on the two grounds are given up to $o(1)$ by the same difference coupon. Apply step 1. The source vector evolution converges by ordered spectral convergence on finite coordinates and norm approximation of $\xi$.

**⟨1⟩3.** For every $\epsilon>0$ there is $E<\infty$ such that
$$
               \limsup_n\|1_{(E,\infty)}(D'_{z,l})\xi'_n\|<\epsilon .
$$

**Proof.** Average (1) on $[-s,s]$ for sufficiently small fixed $s>0$. Bounded norms give dominated convergence. The limit tends to zero as $s\downarrow0$ by strong continuity. At energy $F$ the multiplier of the squared spectral norm on the left is $2(1-\sin u/u)$, $u=s(n/l)F$, with its continuous value at zero. It is at least one for $F\ge4/s$ at large sizes. Choose $s$ before the size limit in the tail bound.

**⟨1⟩QED.** The number of ordered indices through $E$ is bounded independently of size by A48.2. Step 3 gives relative compactness by finite-dimensional approximation. Any coordinate tending to infinite energy vanishes in each cluster point by that same bound. Use step 1 for the range and the norm. Interchanging $l,n$ preserves the ratio condition and all the clearances.

## 2. Coherent vacuum and charged unitaries

**Inputs.** Use finitely or countably many joint extractions indexed by $i$ with respective lengths $n_i(k)\to\infty$ along a common index $k$. Assume $n_i(k)/n_j(k)\to1$ for each fixed pair. Write $G_z^i,\Omega^i$ for their components and vacua. Take the implementing subsequences of [A58.2](spatial-lift.md) jointly by successive subsetting and a diagonal choice. Keep the inner algebras as in A68.1. Include the same-cut choices of A70.2 of [the spectator study](charged-spectators.md) when using those families.

**Output A76.2.** After a common further extraction there are unitaries
$$
       W^z_{ji}:G^i_z\to G^j_z,\qquad
       W^z_{hj} W^z_{ji}=W^z_{hi},\qquad W^z_{ii}=1 .
$$
They are uniquely determined there by carrying convergent local preparations to the same preparations on the other rings. The unit maps take vacuum to vacuum. They intertwine time and lifted rotations, and conjugate the restricted joint neutral net on $\bigoplus_z G^i_z$ to the corresponding net on $\bigoplus_z G^j_z$ on every proper arc. For a simultaneously implemented A70 family with compact support in the cut line, the same finite coupons on the other rings implement the conjugated family on these components with adjoints, using the direct sums of the $W$ on the outputs.

**⟨1⟩1.** There is a common countable set of preparations with norm limits on every ring sequence, dense in each $G^i_z$, with the same Gram matrices across sequences.

**Proof.** For every $i,z$ choose a countable dense set of vectors of the form $B\Omega^i$ using A68.3 in one fixed short interval strictly inside the line, with supporting representatives there. Include the unit ground via the identity and choose the interval with common room for enlargement. Transport each sequence of coupons unchanged to every other sequence. Use §1 and diagonal subselection over countably many data to make the transported vectors converge. For each fixed finite collection the supports still fit for all sufficiently late indices. Apply §1 to their pairwise inner products.

**⟨1⟩2.** The stated unitaries exist, are coherent, and implement the correspondence for every bounded preparation in any fixed bounded interval of the line whose vector converges on one ring sequence.

**Proof.** Map the dense lists of step 1 entry by entry and extend their isometries. Density on both sides gives unitarity, also for zero spaces. The composition laws follow on the lists. For any further preparation use §1 to obtain relative compactness on the other ring. Every cluster point has its inner products against the dense list fixed by step 1 and §1, giving precisely the claimed vector. Thus the entire selected sequence converges. This also proves uniqueness.

**⟨1⟩3.** The unitaries intertwine energy evolutions and lifted rotations.

> **⟨2⟩1.** For the dense lists, sufficiently small time translates are again approximated by the same bounded preparations on each fixed pair of rings.
>
> **Proof.** Use the common collar in step 1 and §1 step 2 with multiplier $n_i(k)$. The target physical time tends to the chosen time and ordered spectral convergence on norm-convergent vectors handles the varying times. The chosen components are invariant by A68.1 and stationarity of $P$.
>
> **⟨2⟩2.** The corresponding assertion holds for sufficiently small rotations.
>
> **Proof.** Displace by the same integer sequence tending to the chosen fraction on both rings. The translated preparations stay off the cut. The finite unit ground is invariant and A74.3 applies to the norm-converging input vectors on both sequences.
>
> **⟨2⟩QED.** Apply step 2 to the translates, use density on the common time and angle neighbourhoods and iterate the group laws.

**⟨1⟩4.** On each fixed pair of sequences the same jointly implemented neutral words with compact support inside a line interval implement the conjugated action on the other components, with adjoints.

**Proof.** Test on the dense lists made into converging preparations on the first sequence by step 1. Postcomposition on a common enlarged word makes a bounded endpoint coupon of the same charge. The source action on a converging vector converges by boundedness and implementation on physical inputs. Use step 2 for the product preparations, which are the products on the second sequence too. Repeat with the adjoint neutral words and extend by uniform boundedness.

**⟨1⟩5.** The net assertion holds.

**Proof.** Use step 4 on the joint inner generators of [L83.3 (5)](local-time-limit.md). On the second sequence choose a joint weak physical cluster point of the same bounded words. It belongs to the corresponding arc by that formula. Its restriction to the components is the conjugated action by step 4. Thus there is inclusion on the generated algebras, since restriction to these reducing components has von Neumann closed image by [A62.2 step 4](local-resizing.md). Reverse the pair for equality. Use step 3 and A58.2 to move any proper arc away from the cut.

**⟨1⟩6.** The correspondence holds for each simultaneous charged family.

**Proof.** In step 4 replace the neutral action by one outgoing channel of the family. For the input preparation of charge $q$ use the finite composite coupon and vertex resolution in A70.3 step 2. This only uses convergence of the prepared input vector and implementation of the acting family at the source. It gives convergent target outputs by step 2 above. For the adjoint use the rotated vertex and conjugate family in A70.1 (1). Extend from the same dense lists.

**⟨1⟩QED.** Steps 1–2 give the unitaries and composition. Steps 3–6 give the intertwining assertions.

**Scope.** The maps are fixed by the common representatives on a chosen extraction. No assertion is made for unrelated extractions, for a fixed limiting ratio different from one, for the complement of the vacuum components, or about a bounded-depth circuit on the finite lattices.
