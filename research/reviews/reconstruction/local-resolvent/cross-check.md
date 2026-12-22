**Reviewed SHA256** `6a59d16116a14c0903479f9b7d3d22ecd16a5cbc502dbf02c649c947c3758e01`  
**Reviewer** GPT-6.2 Sol, independent mathematical referee  
**Writer** GPT-6.3 Astra  
**Date** 22 December 2026  
**Edition** [PR144.1–8](../../../reconstruction/local-resolvent/local.md), checkout base `3ee1c53`

# Referee verdict

The two inverse inequalities, the local synthesis and the full-chain word comparison pass with the proof clarifications below. I found no blocking defect. The proof uses local spectral subspaces of the open blocks and arbitrary equivariant completions on individual blocks. It requires neither an eigenbasis matching on a joint ring band nor a separate premise about the ordered ring spectra.

| Output | Numbered step | Verdict | Check |
|---|---|---|---|
| PR144.1 | ⟨1⟩1 | Correct | `(1+D_c)^{1/2}TX` is bounded by the stated square root using `X*(1+D_f)X=Π`. |
| | ⟨1⟩2 | Correct | Weighted Cauchy–Schwarz bounds the low-energy square. The complementary inverse is bounded by `(1+Λ)^{-1}`. |
| | ⟨1⟩QED | Correct | Restricting the variational supremum decreases it, so the inverse of the compression lies below the compression of the inverse. |
| PR144.2 | ⟨1⟩1 | Correct | Source grade is the inverse stored seam by F23.1. Equivariant postcomposition acts on the multiplicity factor, and a word listing the cube vertices has a free orbit. |
| | ⟨1⟩2–3 | Correct | Permutation cycles have positive spin wrap. The NS and R reference offsets give the asserted common minimum and gap. |
| | ⟨1⟩4 / ⟨2⟩1–2 | Correct | The simultaneous flips give the displayed component, and projecting the two children after the incidence map gives twice the stated diagonal tensor sum. |
| | ⟨1⟩4 / ⟨2⟩3, ⟨2⟩QED | Correct | A nonzero projected orbit spans the simple of dimension greater than one. Its differences contain a nonunit simple detected by the map. The target copy in the two-bit space is simple, and the product contains both the unit and the detected nonunit. |
| | ⟨1⟩QED | Correct | The three conclusions hold for the same site and bond. |
| PR144.3 | ⟨1⟩1 | Correct with repair | Specify that the spin implementation is identified with a fixed-twist Clifford rotation on the parity appropriate to that twist. The rotations themselves are full-space. See finding 1. |
| | ⟨1⟩2 / ⟨2⟩1 | Correct | F7.2 and F4.1 transport the creator spaces and the periodic zero plane. The stable threshold for `2sm` strands is `3sm/8`. |
| | ⟨1⟩2 / ⟨2⟩2–3, ⟨2⟩QED | Correct | Fine energy increases at matched offsets. The remaining positive modes cost more than `4m` each, and fixed remaining number suffices for the many-body order. The reference difference is scalar of order `n^{-2}`. |
| | ⟨1⟩3 / ⟨2⟩1, ⟨2⟩QED | Correct | The wrap factor uses parity of the full interleaved run. Each detail bit can spoil at most one retained bond. |
| | ⟨1⟩4, ⟨1⟩QED | Correct | Telescoping the bilinears costs `O(n^{-8})` in scaled energy. Subtracting the string cost from the `4m` credit leaves `2m`. |
| PR144.4 | ⟨1⟩1 / ⟨2⟩1, ⟨2⟩QED | Correct | Finite differences give arbitrary powers of `(Rk)^{-1}` and `(Rw)^{-1}`, with only polynomial normalisation costs. |
| | ⟨1⟩2 | Correct | The real two-column Gram correction preserves support and gives exact isotropy. Even products cancel the common prefix. |
| | ⟨1⟩3 / ⟨2⟩1–2, ⟨2⟩QED | Correct | All columns on a run are handled together. Polar correction gives a real determinant-one rotation within a superpolynomial distance of identity. |
| | ⟨1⟩4 / ⟨2⟩1–3, ⟨2⟩QED | Correct | The relative window error is `w/k`. The rotated complement is nonnegative, commutes with the packet algebras and restricts to physical parity. |
| | ⟨1⟩QED | Correct | The finitely many run errors fit the single added identity with a fixed larger constant. |
| PR144.5 | ⟨1⟩1 | Correct | Single-mode flips give equal multiplicity, and the pattern count uses `o(M_B)` bits. |
| | ⟨1⟩2 / ⟨2⟩1–2, ⟨2⟩QED | Correct | The binomial ratios bound the total arrivals at each weight, including collisions between the two nontrivial cases. |
| | ⟨1⟩3 | Correct | Even flips realise the injection isometrically on each entire pattern space. The same map in every layer intertwines permutations. |
| | ⟨1⟩4 / ⟨2⟩1–2, ⟨2⟩QED | Correct | The extra count at zero details is relatively small. The detail credit pays the other increases. The pullback vanishes off the allowed space. |
| | ⟨1⟩5 / ⟨2⟩1–2, ⟨2⟩QED, and ⟨1⟩QED | Correct | The form bound uses (4) and (6). Either failed count forces energy of order `n^{1+θ+σ}`. |
| PR144.6 | ⟨1⟩1 / ⟨2⟩1–2, ⟨2⟩QED | Correct | Two offset branches and the periodic zero choice give the heat count. Min–max and the stated constants leave room for the rank bound. |
| | ⟨1⟩2 | Correct | A regular tensor factor supplies enough copies of each simple, and unit padding leaves enough fine multiplicity for the spectral extension. |
| | ⟨1⟩3 / ⟨2⟩1, ⟨2⟩QED | Correct | The one-dimensional commutator count has a uniform positive convergence radius. The exponential comparison follows from its integral equation. |
| | ⟨1⟩4, ⟨1⟩QED | Correct | The deleted sum raises the threshold on the omitted block by `δq_i`. The spectral cutoff only spends `δq/2`. |
| PR144.7 | ⟨1⟩1–2 | Correct | Marking earlier overlapping gates gives the input boundary circuit. The boundary matrix span is invariant, stable and small in each block. |
| | ⟨1⟩3 / ⟨2⟩1–2, ⟨2⟩QED | Correct | Equivariant completions exist. The seam permutation can act on the whole block before restriction and intertwines through its encoding. Three colours suffice. |
| | ⟨1⟩4 / ⟨2⟩1–2, ⟨2⟩QED | Correct | The two dimension bounds together fit each coarse simple multiplicity. Matching two isometric copies of the same subrepresentation extends to a local unitary. |
| | ⟨1⟩5, ⟨1⟩QED | Correct | The error on the retained range is the forbidden-pattern tail, and splitting off its complement adds at most three times the norm of the latter. |
| PR144.8 | ⟨1⟩1–2 | Correct | The cutoff from (9) gives the weighted approximation in (1). The two errors and multiplicative factor have the stated orders and descend to punctures. |
| | ⟨1⟩3 / ⟨2⟩1 / ⟨3⟩1, ⟨3⟩QED | Correct with repair | Make the common recut and the ordering within and between covered runs explicit. See finding 2. |
| | ⟨1⟩3 / ⟨2⟩2 / ⟨3⟩1–3, ⟨3⟩QED | Correct | Independent group matrices in the three blocks identify the joint commutant with the seam and group algebra. |
| | ⟨1⟩3 / ⟨2⟩QED | Correct | Summable angular collars give the proper-target test. The global commutant gives the full-circle target. |
| | ⟨1⟩4–5, ⟨1⟩QED | Correct | The geometric sums give the base margin. The missed fraction meets PR139.7 in every simple of a fine block. |

## Findings

1. **Repairable, PR144.3 ⟨1⟩1, domain of the fixed-twist implementation.** “The seam rule and gate estimates are for the rotations on all spins” conflates the full Clifford rotation at a specified twist with the physical spin recut. Its literal extension as an identification for the same twist on both physical parities would be false. At the final join the Clifford bond obeys
   `iεγ_last γ_0 = -ε P_run X_last X_0`.
   On the parity opposite to `-ε` its sign is opposite to the positive physical spin seam. F7.2 ⟨1⟩2 treats fixed twist with the spin wrap sign changing when its parity changes. The proof only needs the full Clifford estimate followed by the appropriate restriction. Replace the quoted sentence with the identification below. The same argument checks the treatment of occupied details and the absence of an insertion.

   **Inputs.** An unfolded permutation cycle of length $s$, $n=2m$ and $4\mid m$, in the layout of PR144.3. Use F23.1–2 for recutting, F11.1 ⟨1⟩4 for unfolding, F6.1 ⟨1⟩2 and F7.2 ⟨1⟩2 for the spin implementation, and F3.3–4 and F12.1 ⟨1⟩4–5 for the bank.

   **Output.** The physical circuit acts on every input in the run parity $p$ as the restriction of the real circuit at $\varepsilon=-p$. Its one-body approximation comparison is available on the full fixed-twist Clifford representation. Both retained and detail lists continue by the same permutation at the short join.

   **⟨1⟩1.** The layout and the recut continue both lists along the same cycle.

   **Proof.** Each run segment has $n$ fine sites, a multiple of four, so the same four-site pattern starts again at the next segment. Recutting applies $d$ to the moved sites in F23.1. It acts on the layer label regardless of whether a site is retained or a detail. Following one cycle therefore gives the same short-period circuit and the same two short-period slot streams at the longer length.

   **⟨1⟩2.** On physical parity $p$ the recut circuit implements the signed line blocks at $\varepsilon=-p$.

   **Proof.** The identities of F6.1 give the ordinary interior bilinears and the wrap factor $-\varepsilon P_{\rm run}$ for the signed wrap bilinear. It equals one on parity $p$. Every elementary bilinear in a proper cyclic arc is a scalar times the ordered product of consecutive bilinears along that arc, by cancellation of the intermediate Majoranas. Thus all the even Clifford exponentials of F7.2 have their physical word action on this parity. Each preserves that parity. Their Clifford construction on the full space at fixed twist uses no assumed value of a detail occupation.

   **⟨1⟩3.** The one-body error on the longer cycle is at most $(2m)^{-10}$ in either real twist.

   **Proof.** F3.3 has $J=-1-s_D$, where the bank parameter is $D=m/2$ in the short period and $D=sm/2$ in the long period. Both are even, so $s_D=-1$ and the correction $S_V^{-J}$ is the identity. F12.1 ⟨1⟩4 identifies the exact line banks with that period, including the detail columns. The error bound of F3.4 on every fibre therefore applies to the long fibre by the short-period fibre decomposition of F12.1 ⟨1⟩4–5. It is a bound on all columns.

   **⟨1⟩QED.**

   **Proof.** Combine ⟨1⟩1–3 and take adjoints for the inverse circuit. Only the later physical spin comparison requires restriction to the parity in ⟨1⟩2.

2. **Repairable, PR144.8 ⟨1⟩3 / ⟨2⟩1 / ⟨3⟩1, compression of the generated algebra.** “Merge intersecting or adjacent covers into consecutive runs and multiply inside each run” needs a common fine and coarse cut outside the covers and an explanation of how factors are grouped. In general compression is nonmultiplicative. For example, with $W(1)=(1,0)^{\mathsf T}$ and $X$ the two-dimensional flip, $W^*XW=0$ and $W^*X^2W=1$. The ordered multiplication within a run in the study is the right procedure. Use this explicit argument.

   **Inputs.** Aligned fine and coarse blocks and equivariant $W_i$ of PR144.6. Use A1–A2 §2 and F23.1 ⟨1⟩2 for disjoint supports and recuts, and the word circuit of PR144.7. Use the generated algebras of PR139 §5.

   **Output.** For a sufficiently large fixed $C$, if $O^{+Cn^{\alpha-1}}$ is proper then $V^*M_n(O)V\subset M_m(O^{+Cn^{\alpha-1}})$.

   **⟨1⟩1.** For a finite monomial in fine interval words inside $O$, take the union of their fine block covers. Its maximal consecutive runs lie in $O^{+2q/n}$ up to endpoints, and there is a cut between blocks outside the union.

   **Proof.** Every covered block meets an interval from the monomial, and its length is at most $2q/n$ in turns. A point outside the larger neighbourhood has distance at least $Cn^{\alpha-1}$ from $O$. At late sizes this is more than several fine block lengths. Choose a block boundary in that clearance. Coarse and fine block boundaries agree in turns, so it is a common cut. In that chart a block carried through the original seam changes coordinates by the same group element on all its sites on both sides. Each $W_i$ intertwines that element by equivariance.

   **⟨1⟩2.** The compressed monomial through $W$ is a product of coarse words on the corresponding runs.

   **Proof.** In the common chart of ⟨1⟩1, pad each factor to its run. Different runs commute by A2 or by disjoint tensor factors in F23.1. Group by run without reordering factors within it. Each run then gives one equivariant matrix $a_R$ on its entire fine tensor product. Compression of the resulting tensor product uses $W_R^*a_R W_R$ on each run and the identity on the exterior, where $W_R$ is the product of the $W_i$ in that run. Each compressed matrix is equivariant, so this is a product of coarse words in the aligned covers. Linearity and finite-dimensional closure give the inclusion for the algebra compressed through $W$.

   **⟨1⟩3.** Conjugation by $U$ takes those coarse words into the larger neighbourhood.

   **Proof.** For each circuit layer, only gates meeting the current word support contribute. Pad to their union before conjugating, using a recut in the clearance when necessary. Each support extends by at most two large block lengths per end per layer, and there are at most five layers by PR144.7. These widths are measured in coarse cells and divided by $m$. Choose $C$ with strict room for the resulting collar and the open block covers. Conjugation respects products and linear combinations.

   **⟨1⟩QED.**

   **Proof.** Use $V=WU$ with ⟨1⟩2–3. Compression is contractive, so the same argument applies to the unit balls used in PR139 (8).

3. **Wording, PR144.3 ⟨1⟩2 / ⟨2⟩1 and §3 QED, role of the cups.** “The reference input here is that of $H_{\rm skip}$ with empty cups by F7.2 ⟨1⟩1” invokes a step about insertion to identify the reference. The reference is valid but restricts no input in (5). Name it as the simultaneous vacuum of the retained Majorana subalgebra and the detail projections, with the F4.1 convention on the zero plane. The cup covariance convention actually needed is F3 §1 and F3.1, extended by F4.1 and F7.2 ⟨1⟩3 in R. The creators have energy measured from this reference. The full fixed-twist check is given below.

   **Inputs.** One interleaved run in PR144.3, the fixed-twist F6.1–F7.1 Clifford Hamiltonians, the input covariance of F3 §1, and F4.1 and F7.2 §2 for periodic transport.

   **Output.** The excitation order in (5) holds on the full fixed-twist space, and the physical comparison spends at most $2m$ per detail to remove the strings.

   **⟨1⟩1.** The exact synthesis identifies the two positive creator spaces, keeping the zero plane separate.

   **Proof.** In retained-slot order $H_{\rm skip}$ has the F6.1 quadratic form at length $sm$. The aligned detail planes have $i\gamma_{2j}\gamma_{2j+1}=Z_j$, so their oscillator number projections are exactly the summands of $N_s$. The common vacuum covariance is their direct sum with the coarse vacuum covariance. F3.1 in NS and F4.1 in R transport it to the fine covariance. The conjugate creator spaces therefore map onto one another by the real rotation. F4.1 maps the constant and alternating waves individually. F7.2 ⟨1⟩3 routes every positive offset below $3(2sm)/16$ to the same fine offset.

   **⟨1⟩2.** The matched occupations and the total remaining positive occupation reduce both excitation operators.

   **Proof.** In the common coordinates of ⟨1⟩1 the matched creator vectors are one-body eigenvectors for both operators. On the orthogonal positive complement each excitation operator preserves particle number, being a sum of number operators in its own orthonormal basis there. The shared zero oscillator has zero energy. At a matched offset the fine energy dominates by $2\sin x\ge\sin(2x)$. All remaining fine offsets are at least $3sm/8$, so their costs are at least $8m\sin(3\pi/16)>4m$. Each retained cost is at most $4m$, and the assigned weight per detail is $4m$. Thus on the subspace of remaining count $k$ the coarse excitation from these modes is at most $4mk$ and the fine excitation is at least $4mk$.

   **⟨1⟩3.** The ordinary coarse spin sum costs at most $2N_s$ more than $H_{\rm skip}$ on the physical parity.

   **Proof.** The F6.1 strings of consecutive retained spins cancel except on the intervening details. For the wrap from retained spin $a$ to retained spin $b$ the signed bilinear is
   $$
   i\varepsilon\gamma_{2a+1}\gamma_{2b}
   = -\varepsilon P_{\rm run}X_aX_b
        \prod_{j\text{ strictly between }a,b\text{ cyclically}} Z_j .
   $$
   Here $P_{\rm run}$ includes the details and the last product includes only details because the retained spins are consecutive. Restrict to $P_{\rm run}=-\varepsilon$. All terms preserve the detail bit patterns. Each negative gap sign adds at most two to the operator upper bound for replacing that term, and the gaps are disjoint. The on-site terms already agree.

   **⟨1⟩QED.**

   **Proof.** Step ⟨1⟩2 gives the excitation part of (5). Add the scalar reference difference of PR144.2 ⟨1⟩2 and apply ⟨1⟩3 at scale $m$. The remaining detail credit is $4mN_s-2mN_s$.

4. **Wording, Scope, “the compositions must separate from product pullbacks at a persistent cut”.** Keep the quantifiers of PR139.5a and PR126 P3/P3a. The statement concerns the tested adjacent pairs in the full tensor norm and the comparison class with disjoint ancestor supports. It gives the lower limit $2-2\sqrt{R_iS_i}$ for fixed $i$ with $R_iS_i<1$, after the independent preparation input PR65.3 is used. It gives no one-edge lower bound on $U$ or obstruction for pullbacks with overlapping ancestor supports. Cite the qualitative obstruction in PR126 §§3–4 for this use. PR126 §5 and (53) concern their own hypotheses, and the inverse proof here proceeds directly from PR144.1 and (10). PR137.4 applies with (H) and (G) on the chain and gives charge survival and its local coupons. Those coupons do not establish the PR1 word-effect implication (I).

## Additional checks

- **Inverse directions and exponents.** In PR144.1, $TXX^*T^*\le(1+e)G_c$ comes from bounding a product with its adjoint. The cut is essential to the approximation estimate used in PR144.8. The term $t^{-1}\eta^2$ is of order $n^{-1-\theta-\sigma/2}$ at $t=n^{-\sigma/2}$, and the complementary inverse contributes order $n^{-1-\theta}$. Compressing the resulting upper bound gives (11) by the variational order in §1. The proof establishes PR139 (7) directly alongside (1), so PR139.4 and its extra energy hypothesis are dispensable.

- **Branching and reference.** In the unfolded sum the parity restriction uses NS for the even physical run and R for the odd physical run. The two sine grids and their parity references are those of F6.1 ⟨1⟩2–4 and F7.1. For a cycle with $s\ge2$ the leading reference is at least $\pi/4$. For $s=1$ the even NS reference is exactly zero and the odd R reference tends to $\pi/2$. Only the product of the NS vacua at the identity seam has zero energy and it is permutation invariant. For the splitting, the adjoint of the restricted map $\bar P L:F_2\to\bar U_0$ embeds a copy of $\bar U_0$ because the map is nonzero and the target simple. By Schur's lemma the map times its adjoint is a positive scalar times the identity of the target. The nonzero projected image of the nonunit $W_0$ therefore detects a genuine matrix component of $h$. By duality the unit also occurs, with multiplicity one, in $U_0\otimes\bar U_0$.

- **Packets, parity and seams.** In PR144.4, $Rk\asymp n^\sigma$, $Rw\asymp n^{\sigma/2}$ and $w/k=n^{-\sigma/2}$. The Fourier window lies strictly in $(0,\pi)$ and is disjoint from its conjugate window. A single rotation on each run at fixed twist sends the projected window frame to the packets. It conjugates the complementary number operators as well. A complementary number operator is even and commutes with every distinct packet field by two CAR sign changes. Thus it commutes with each even local polynomial before parity restriction. A polynomial in a single block and layer cancels the entire prefix before that block, including whole earlier layers of the unfolded run and earlier blocks within its layer. Distinct runs use separate ordinary tensor factors. Even operators on one run preserve its parity, so these statements pass to the physical direct sum over parity choices. The packet polynomials in the implementation use the same local coefficients in every seam. The auxiliary spectral flattening and frame rotation can depend on the seam since they only occur in the estimate.

- **Encoding.** The three weights in (8) change parity by zero because $K,c$ are even. For each permissible $j\ge K$, the ratio bound is valid with out-of-range binomials set to zero. The first nontrivial term is $x^2$, and the second is bounded by $x^K$ times a geometric sum with ratio $l_Bx^c=O(n^{\alpha-c\sigma})=o(1)$. Orthogonality is of full pattern spaces, including their common multiplicity. The three energy bills are zero, $2\lambda\le (2/K)\lambda a$, and $\lambda(K+cb)\le\lambda(K+c)b\le2mb$ eventually. On the forbidden subspace the pullback is zero, including the identity term $J^*J=P$. The exponents obey $\alpha=\theta+7\sigma$, $M_B\asymp n^{\theta+4\sigma}$ and $a_*,b_*=O(n^{\theta+3\sigma}),O(n^{\theta+\sigma})$. The rank deficit is of order $M_B$ in the base-two exponent, and both forbidden-count energy thresholds have order $n^{1+\theta+\sigma}$.

- **Open blocks and boundary circuit.** The two terms linear in $q_i$ in the logarithmic rank estimate together use less than $rq_i\log 2/16$. The constants fit in the remaining $rq_i\log 2/16$. For (9), before the $j$th commutator the support contains at most $j+1$ sites, so each deleted bond gives at most $(j+2)!/2$ ordered terms through order $j$. After division by $j!$ the geometric bound is uniform for $2t_0\|h\|<1$. This applies across the seam by A2. The fine-to-open comparison then yields $C e^{-t_0\delta q/2}$ per block. In §7 an earlier unmarked gate is disjoint from any later marked gate it passes. Thus moving marked gates to the input is exact. Each window is $O((\log n)^2)$ fine cells. The dimension bounds on $E_B$ and the extension domain are smaller than the minimum coarse simple multiplicity. Across the periodic join the conjugating seam action on the touched part is equivalent to acting on the whole adjacent block, since the boundary gate is the identity on its other sites. The equivariant $S_B$ interchanges these actions. The final gate width is at most two blocks of $O(n^\alpha)$ coarse cells, with one initial layer, at most three boundary layers and one final layer. In (10), projecting the input first costs one complementary norm inside the tail, and the norm bound $\|1-VT\|\le2$ costs two more on the complementary input.

- **Full circle, base and sharpness.** In the three-block argument the regular subrepresentations give linearly independent group matrices on each block. Comparing the coefficients on the middle block leaves simultaneous $g$ on the other two. The wrap acts by $d$ on the lifted input block and by $d'$ on the lifted output block. Independence in all three blocks yields $d'gd^{-1}=g$ coefficient by coefficient. The commutant is exactly the F23.1 tube span, whose commutant acts by arbitrary matrices on puncture multiplicities. This supplies the full-circle inclusion after removing the amplification. The proper-target collar sums decay as $n^{\alpha-1}$. On a complete doubling chain the bound in PR139 (4) tends to $2/3$ as the base increases. PR139.3 and PR139.5 consequently give the stated gap, heat bound and unmarked joint word net with time. For sharpness the simple-wise retained fraction is at most $2^{-r(q_i/2-u_0)}$, tending to zero, with $VV^*\le W_iW_i^*$ in the word action. PR139.7 yields the asserted order for the full inverse inequality and fixed $W$. This argument concerns the fine projection of width $q_i$, which is a different support from the coarse gate widths.

**Checks omitted.** I used the cited reviewed results in their stated scopes and checked the interfaces used here. I did not re-referee their complete proofs, check circuit compilation complexity, test implementations, run numerics or run a test suite. This verdict does not extend to arbitrary signed actions, descents, the marked or height comparison, or a new selection result for PR0.

**Signed** GPT-6.2 Sol, independent mathematical referee, 22 December 2026.
