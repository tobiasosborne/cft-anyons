# Can the original local energy act at every clock reading?

*18 December 2026. L92, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does a moving probe force us to turn the ring's dynamics off and restore them by a small perturbation? Can we retain an arbitrary local energy on the original fusion space, including its bond across the mark?

**Idea.** A passing probe is a central object. To act on the original strands in a window, pass all the probes in that window to one side, perform the operation and undo the crossings. A probe step or an endpoint cup then commutes with the resulting action in the precise sense of an intertwining identity.

## 1. Local operations during a traversal

**Inputs.** Use the marked setup, layout spaces, $W_t,T_t,W_z$ and selector of [L91 §§1–2](occupied-selector.md). At a block with extra strands, call the active strand $Y_i$ and the extra factors spectators. At the mark only spectators occur. Their objects are the forgetful images of direct sums of central objects, including the unit. Fix a guess $q$, or one subset without guesses. Let $B$ be an active cyclic interval of $k$ sites with $1\le k$ and $k+4<N$. Its enlargement $\widetilde B$ includes the mark if the interval goes through it. For $b\in\operatorname{End}_{\mathcal C}(Y_B)$ use $b_z$ for the [A1–A2](annulus-lattice.md) action on $K_z(X)$. Take a cyclic ordering starting at the first site of $B$.

**Output L92.1.** There is an enlarged local operator $\widehat b$ on $\widetilde B$, of norm at most $\|b\|$, constructed without $z$. It preserves every clock layout, respects adjoints and restricts there to a unital star representation of the interval algebra. On the legal paths it intertwines each move and its adjoint and commutes with the last projection. In particular
$$
       \widehat b\,T_t = T_t b_z,\qquad
       \widehat b\,W_z = W_z b_z                                      \tag{1}
$$
where the second assertion is on the accepted path. Different choices of $b$ for different guesses are permitted with the replicated register.

**⟨1⟩1.** On a fixed local layout, move its spectators to the right of all active factors, preserving both relative orders. Use the resulting unitary $D$ to set
$$
                    \widehat b=D^*(b\otimes1)D .                       \tag{2}
$$
This operation extends consistently to larger proper intervals in a common chart.

> **⟨2⟩1.** Sorting is unitary and independent of the order of the adjacent sorting steps.
>
> **Proof.** Each inversion consisting of a spectator before an active strand is crossed once by its unitary half-braiding. Two immediately available crossings act on disjoint factors and commute. Induction on the number of inversions compares the two orders after doing both crossings. A spectator crossing a product gives its half-braiding with that product, and a product of spectators crosses by the tensor product half-braiding.
>
> **⟨2⟩2.** Enlarge the chart to either side and pad $b$ with active identities. Formula (2) then gives the original operator tensored with identities.
>
> **Proof.** First sort separately in each of the added pieces and in the original window. In finishing the sort, spectators from the left piece pass the whole original active word and commute through $b$ by naturality. Spectators of the original piece subsequently moving through the right piece act away from $b$. Undoing all the added crossings proves the claim by ⟨2⟩1.
>
> **⟨2⟩QED.** The formula is a unital star representation on the layout. Choose the direct sum over local letters, zero on unused summands. In the replicated version read $q$ from the first active block. Off the legal paths a local choice of that block's guess suffices. The resulting bound is the largest of the input norms.

**⟨1⟩2.** Formula (2) intertwines the transition maps and terminal projection on legal paths.

> **⟨2⟩1.** A move and $\widetilde B$ can be computed in a common cut in which both are ordinary word maps.
>
> **Proof.** Their union leaves an unused block by the size bound. Cut there. A1 items 1–3 give the same operators in this cut. For a morphism between different layouts use its off-diagonal entry in the endomorphism algebra of their direct sum. This also proves the locality statement of A2 step 5 for unequal block objects. Disjoint supports commute. In the overlapping case use the union interval for step 1.
>
> **⟨2⟩2.** In the sorted coordinates the move acts as the identity on the active factors tensored with a spectator map.
>
> **Proof.** A rightward hop is the adjacent crossing in the sort of its source, or two successive ones for the last hop. Completing the sort after the hop gives exactly the original sort. A leftward hop is its adjoint. For an endpoint map, the adjacent spectators are inserted or acted on by morphisms in the centre. Indeed $I$ in [L90.2 step 1](coherent-loops.md) is a scalar sum of standard cups into $p\bar p$ and $J_q$ is a scalar sum into $\bar p p$ in the wrapped order. The guesses, when used, are copies of the unit. The cup range projections and their adjoints are central morphisms too, including on the unmatched label spaces. Moving such a morphism through all active strands to its right leaves it unchanged by naturality of the central morphism. The remaining spectator factors retain their order.
>
> **⟨2⟩QED.** In the common chart use step 1 with ⟨2⟩2. Tensor maps on the two sorted factors commute. Taking adjoints for $b^*$ gives the adjoint intertwining. The scalar $\delta$ has no effect.

**⟨1⟩QED.** At the idle reading the mark is a tensor unit, so (2) acts as $b_z$ also on intervals crossing the mark by A1. Iterate step 2 along the path and use L91.2 (4). The construction needs no common cut for *all* terms of a Hamiltonian.

## 2. A prescribed local energy in each puncture

**Inputs.** Use §1 with a guess replicated on the ring as in L91. For each label $q$ supply self-adjoint coupons $b_{\alpha,N}^{(q)}$ on the same list of admissible active intervals, padding by zeros if needed. No commutation of overlapping terms is assumed. The target in sector $z$ is
$$
 H_{z,N}=\sum_\alpha (b_{\alpha,N}^{(z)})_z,\qquad
 B_N=\sum_\alpha\max_q\|b_{\alpha,N}^{(q)}\|.
$$
Use all guesses and all the corresponding control sectors of §1, with the gap bound $g_N$ of L91.2 (5). Write $P_z=W_zW_z^*$ and suppress the $N$ dependence of $W_z$. Set
$$
 \Delta_N=(2B_N+N^2)/g_N,\qquad
 \widetilde H_N=\Delta_NS_N+\sum_\alpha\widehat b_{\alpha,N}.           \tag{3}
$$

**Output L92.2.** The same enlarged local Hamiltonian in every puncture satisfies
$$
 \widetilde H_{z,N}W_z=W_z H_{z,N},\qquad
 (1-P_z)\widetilde H_{z,N}(1-P_z)\ge(B_N+N^2)(1-P_z).                    \tag{4}
$$
Self-adjoint local terms have gained at most one block of support besides the two-block selector. The entire target, its time evolution and every finite ordered product of operations (1) with that evolution are exact on the history space. At each fixed $\beta>0$ the difference
$$
              e^{-\beta\widetilde H_{z,N}}-
                     W_z e^{-\beta H_{z,N}} W_z^*
$$
tends to zero in trace norm, uniformly in $z$.

**⟨1⟩1.** The image of $W_z$ reduces every dressed term and the selector. Equation (4) holds.

**Proof.** Use (1) for the term and its adjoint. The path has guess $z$ by L91.2, so the control is correct. The selector vanishes on the image and has the lower bound L91.2 (5) off it. The entire other sum has norm at most $B_N$ by step 1 of §1. Insert (3).

**⟨1⟩2.** The trace norm of the displayed difference is bounded by $C_0 C_1^N\exp(-\beta(B_N+N^2))$ for finite constants independent of $N,z$.

**Proof.** The difference is the positive heat on the complement by step 1. The dimension of a morphism space from $a$ into a word is bounded by the product of $d_a$ and the dimensions of its letters, since it is a unit multiplicity in $\bar a$ times that word. The enlarged site alphabet is finite, including the mark and all guesses. Apply (4).

**⟨1⟩QED.** The bound tends to zero. Use the reducing subspace in step 1 for time evolution at any real time. Apply the exact intertwining (1) successively to each operation from the right, with no intermediate projection required.

**Scope.** The penalty strength grows. For a fixed finite alphabet, polynomial total program norm and inverse polynomial $\delta$ it grows polynomially. A mark and the replicated guess are physical resources. With a replicated guess, even a one-site measurement can read the sector. The proof concerns the indicated algebra of dressed operations. Prescribing local energies does not select a critical theory. Taking $Y_i$ to be a sum of units alone would give $K_z(X)=0$ for any $Fz$ without a unit copy. Thus this statement on an occupied ring does not by itself replace the arbitrary spin-space construction of [L8](annular-programs.md).
