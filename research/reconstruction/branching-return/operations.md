# Where are the word and regular-height operations in the returned theory?

*PR150.11–12 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Readout](readout.md) · [Completeness](inclusion.md)*

**Question.** The criterion [PR1 §2](../principle.md#2-a-criterion-for-any-unitary-input) applies after [PR150.10](readout.md#3-filtered-energy-modes-and-the-common-speed). Does one obtain the algebras of the fixed mark operators themselves? Here we construct three vacuum nets using these operators and the same time. [PR150.13–14](inclusion.md) compare them with arbitrary local finite operations. We use no tower of identifications with another model.

## 1. Three local algebras

**Inputs PR150.11.** Use PR150.1–6, PR150.8–9, [L3 §2 items 1–3](../../tube-paths.md) on ordinary closed paths, and [PR7 C1](../height.md#1-a-finite-decomposition-including-the-product) for the meaning of fixed endpoints. Keep the ordinary source multiplicities on $\mathcal H=\Pi\mathcal K$. Write $\mathcal H_g$ for its summand of grade $g$ **including both physical parities**. On the finite grade sum the spin coordinates are $\bigoplus_g Y^{\otimes n}$. The vacuum $\Omega$ is in $\mathcal H_1^G$.

Use all products of the line-local sources of PR150.9 in an interval $I\Subset(0,1)$. Their grade is the ordered product $h$ of the grades. An operator of this grade maps $\mathcal H_g$ to $\mathcal H_{hg}$. Include finite linear combinations within the grade. Call their group average the sum of simultaneous conjugates divided by $|G|$. A compactly supported line product may be translated by conjugation with $e^{2\pi i sP}$, (20). Place the translated product in any arc containing its translated compact interval in its interior. In this rule one may always begin with a smaller interval compact in $I$ containing all supports. Use all real lifts of translations. Here are the three von Neumann algebras generated on a proper arc $J$.

| Algebra | Generators, including the indicated translates | Representation space |
|---|---|---|
| $\mathcal C_0(J)$ | Grade-one products, no average | $\mathcal H_1$ |
| $\mathcal A(J)$ | Group averages of grade-one products | $\mathcal H_1^G$ |
| $\mathcal B(J)$ | Group averages of products of every grade | $\mathcal H^G$ |

Also use $\mathcal A_{\rm all}(J)$, the same word generators on $\mathcal H$, with restriction $\pi$ to $\mathcal H^G$. The notation $\mathcal C_0$ is for the unrestricted spin algebra in the untwisted grade. It is an auxiliary algebra, distinct from the input fusion category. No global seam test or arbitrary retained probe is counted as a local generator in this table.

**Output PR150.11.** Each row of the table is isotone, local and inner continuous, with cyclic separating vector $\Omega$. The three rows are obtained by strong convergence with adjoints from ordinary spin matrices, categorical word matrices and **regular closed height matrices**, respectively. The same holds for the represented word inclusion $\pi\mathcal A_{\rm all}(J)\subset\mathcal B(J)$. The word action on the vacuum determines the joint word action faithfully. This holds along the whole sequence $4\mid n$ in the slot comparisons for (1) or (19).

**⟨1⟩1.** Each unwrapped grade-$h$ product has finite representatives of the form (21) with a single matrix acting on the designated interval, independent of input grade and parity.

**Proof.** This is PR150.9 step 3. Enlarge the common interval by including the extra part of the prefix in its matrix. Products and adjoints have the same form by multiplication of the prefix actions and the corresponding left changes of grade. The matrices are uniformly bounded for a fixed product by PR150.5. At grade one they are ordinary local spin matrices. Their averages are exactly the action of invariant word matrices. At all grades use PR150.5, PR150.8 steps 3 and 5, and (20) with $j_n/n\to s$ for translation, using the same product and its adjoint. The sampled coefficients of a fixed compact test eventually fit inside every prescribed open collar. All finite spaces below are extended by zero as in PR150.2.

**⟨1⟩2.** On group invariants the grade-changing averages give regular height matrices.

> **⟨2⟩1.** The isometry of L3 for the closed height space is, on equivariant vectors $v=(v_g)_g$,
> $$
> \Psi(v)_a=\sqrt{d_a/|G|}\sum_{g\in G} a(g)\otimes v_g
>       \ \in\operatorname{Hom}_G(a,aY^{\otimes n}),                      \tag{24}
> $$
> where $a$ runs over irreducible representations with $d_a=\dim a$. The same letter $a$ here denotes the incoming height, independent of the earlier parity index.
>
> **Proof.** In L3 the multiplicity $\operatorname{Hom}(1,Fp)$ is zero unless the centraliser representation is trivial. On a class with trivial centraliser representation choose the invariant sum of grade basis vectors. Its squared norm is the class size, exactly L3's unit-vector convention after rescaling. The map on the orbit taking the vector at $g$ to $v_g$ has squared trace norm $\sum_g\|v_g\|^2$ on that orbit by equivariance. The half-braiding on $a$ acts by $a(g)$. L3 items 1–3 give (24), surjectivity, and the same word and positive shift actions. The trace norm here is the Hilbert norm from the categorical trace inner product.
>
> **⟨2⟩2.** For a line product with internal matrix $M$ on word $X$ and grade $h$, the averaged operation at the entrance height $a$ is
> $$
> \frac1{|G|}\sum_{k\in G}
>   a(khk^{-1})\otimes X(k) M X(k)^*\ \in\operatorname{End}_G(aX).         \tag{25}
> $$
>
> **Proof.** Begin at the cut. In (24) the left multiplication of the grade by $khk^{-1}$ factors $a(khk^{-1})$ out on the left of $a(g)$. The group conjugate of $M$ acts on $X$. Averaging gives (25), which is invariant by reindexing $k$. With preceding word $W$, (21) additionally acts by $W(khk^{-1})$. Thus one uses exactly the same formula on $aW$ before $X$. Decomposing $aW$ into simples leaves their multiplicities untouched and uses (25) on each incoming simple. This is the extension convention of PR7 C1 step 1, so both endpoints of the segment are fixed.
>
> **⟨2⟩QED.** The bound on (25) is $\|M\|$. Use L3 item 3 to translate actual path operations. The $G$ action and its invariant projection are exact under the chosen slot embeddings by PR150.5 step 5. Thus the restrictions converge strongly with adjoints on $\mathcal H^G$.

**⟨1⟩3.** All three nets have isotony, inner continuity and locality. The joint word operators commute with every separated local charged product, averaged or not.

**Proof.** The generators have compact support by definition. For locality pass the exact finite commutations to the limit by steps 1–2. In the first row the positive shift in grade one is the usual spin rotation. In the last row disjoint height segments act on disjoint path indices with common endpoints fixed. For the last assertion rotate the charged product back to its unwrapped chart and apply PR150.9 step 4, valid for arbitrary finite word matrices including across the cut. The fixed positive separations needed for these arguments follow by using compact supports in disjoint open arcs. Pass to the generated von Neumann algebras by commutation.

**⟨1⟩4.** Every indicated vacuum is cyclic and separating, and restriction to the word vacuum space is faithful on $\mathcal A_{\rm all}(J)$.

**Proof.** Inside any $J$ choose a nonempty interval compact in the original line chart. The proof of PR150.9 steps 1–2 gives a dense orbit in each grade from products of precisely that grade. The grade-one assertion includes its odd physical sector. Averaging operator products on the invariant vacuum projects their vectors onto the $G$-invariants, giving the last two cyclicities. Locality gives separation by using another open arc. On the joint word algebra a vacuum-annihilating operator commutes by step 3 with all charged products in that other arc, whose vectors are dense in $\mathcal H$. It vanishes. The vacuum restriction is a faithful normal representation. Its image is the von Neumann algebra of the restricted generators, since the space reduces it.

**⟨1⟩QED.** Combine steps 1–4. In (25) the $h=1$ case gives the common word operation on all heights. This also fixes the inclusion on their actual spaces.

## 2. A common local stress

**Inputs PR150.12.** Use the three nets of PR150.11, (3), (9), (20) and the canonical anticommutation relations of the recovered fields. For the passage from modes to flows use [R10 §§1–3](../../chiral-energy.md) and [R11 §§1–3, I1–4](../../integration.md). For the geometric conclusions use [R31.2](../../modular-arcs.md#2-the-action-on-arcs) and [W36 §4, Theorem 7 and Proposition 8](../../dimer-conformal.md#4-the-net-on-the-cylinder), in the general hypotheses of W36 §1, without its optional V4. The mode convention below is also used in [W68 §1](../../flux-covariance.md#1-integrate-on-all-the-mode-spaces-together). We give the argument in the present signed tie convention and prove locality inside the returned fields.

**Output PR150.12.** The three vacuum nets extend to Haag-dual local conformal nets on the cylinder. The same two diffeomorphism covers act projectively on the joint spaces, with central charges $D=2|G|$ on both rays. Their positive rotation generators sum to $E/(2\pi)$ and differ by $P$. The projective action preserves grade and commutes with the simultaneous group action. The implementers of compactly supported flows are in the joint local word algebra, simultaneously on all labels. Actual time in turns is $e^{itE}$. The spatial deck transformation on $(g,\pi)$ is $\pi(g)$.

**⟨1⟩1.** On the unrestricted two-branch twisted spaces use ray angle $\theta=2\pi(t+\varepsilon x)$ for $\varepsilon=\pm1$ in turns. At $t=0$ the waves of (9) on this ray are $e^{-i\ell\theta}$, $\ell=\varepsilon(r+\alpha)$. For one eigenline and branch write $c_\ell^*$ for the physical creator. Fill $\varepsilon r<0$. On finite flips put
$$
 L_m^\varepsilon=\sum_{\text{eigenlines}}
 \left(\sum_{\ell}(\ell-m/2):c_{\ell-m}^* c_\ell:
                +\tfrac12\alpha^2\,1_{\{m=0\}}\right).                   \tag{26}
$$
Normal ordering subtracts the filled-reference expectation. On the physical space these preserve the sectors, are adjoint under $m\mapsto-m$ as forms, and satisfy the two Virasoro brackets with charge $D$ apiece.

> **⟨2⟩1.** The sums on each finite word have only finitely many contributing indices. The zero modes sum to $E/(2\pi)$ and differ by $P$.
>
> **Proof.** At nonzero $m$, apart from indices meeting a changed slot, a shift can act only across the end of the filled run. At zero subtract the unchanged occupations. A flip changes its ray energy by $|\ell|$ even at either zero-mode convention. The two constant halves add to $\alpha^2$ and cancel in the difference. Use (3) and (20). The formulas are independent of eigenbases in each assigned eigenspace and are even in the fields, so they respect parity and the simultaneous transport of flavour spaces. Adjoints follow by reindexing.
>
> **⟨2⟩2.** The commutator on a ray is
> $$
> [L_m,L_j]=(m-j)L_{m+j}+
>          (D/12)(m^3-m)1_{\{m+j=0\}} .
> $$
>
> **Proof.** The single-field commutator shifts the index of a creator by $-m$ with coefficient $\ell-m/2$. Substituting twice gives the coefficient $(m-j)(\ell-(m+j)/2)$ for the commutator, and adjoints give the annihilator case. Thus the bracket difference commutes with all flip fields on the finite span and is scalar there by the common vacuum kernel argument of PR150.5 step 4. Work on each unrestricted seam before parity restriction. The transfer in the zero-mode sum is $-(m+j)$, so only $j=-m$ remains. For $m>0$ the raising mode creates the $m$ pairs across the filled boundary. Their squared norms sum per eigenline to
> $$
> \sum_{l=0}^{m-1}(l+1/2+\varepsilon\alpha-m/2)^2
>      =(m^3-m)/12 + m\alpha^2 .
> $$
> The opposite mode kills the reference. Subtract $2m$ times the reference zero mode in (26), and use antisymmetry. The two rays commute by evenness on disjoint slots.
>
> **⟨2⟩QED.** Sum over the $D$ eigenlines and restrict to the physical blocks.

**⟨1⟩2.** These modes give the common projective action on the joint space.

> **⟨2⟩1.** With $H=E/(2\pi)$ one has $\|L_m^\varepsilon\xi\|\le C_m\|(1+H)\xi\|$.
>
> **Proof.** For flip annihilators $b_\ell$ the squared sum $\sum(1+|\ell|)\|b_\ell\xi\|^2$ is bounded by $C_D\langle\xi,(1+H)\xi\rangle$, since each eigenline has at most one $|\ell|<1/2$. Same-side terms in (26) are flip bilinears up to sign and transpose. Apply Cauchy–Schwarz against a test vector with weights $1+|\ell|,1+|\ell-m|$, whose geometric mean bounds $|\ell-m/2|$ up to a constant depending on $m$. The crossing terms and constants are a bounded finite sum for each $m$. This is a form bound by $C_m(1+H)$ in the two half-energy norms. On input energy $e$ the output has energy $e-m$, so testing on that eigenspace gives an operator bound by $C'_m(1+e)$. Distinct input energies give orthogonal outputs.
>
> **⟨2⟩2.** The hypotheses of R10 and R11 hold, and the Möbius lifts fixing $\Omega$ are honest unitary actions.
>
> **Proof.** The fixed energy transfer and ⟨2⟩1 extend the formulas from finite vectors to $\bigcap_k\operatorname{Dom}(1+H)^k$ by graph-norm convergence of energy truncations. This supplies (A), (V), (H), (B) of R10 §1. Apply R10 B1–4 and R11 I1–4 on the full physical sum. The unit vacuum has $\alpha=0$ and is killed by modes $0,\pm1$ on both rays, by (26) and the pair sum in step 1. The Möbius generators thus preserve its line. Choosing phases fixing it gives a strongly continuous homomorphism, as in W36 Theorem 7 item 4.
>
> **⟨2⟩QED.** Each generator respects grade and the simultaneous group action by step 1. The same holds for the flows and the integrated action by R11 I3–4. The zero modes give the time and spatial action, including the twist by PR150.8 step 5.

**⟨1⟩3.** For smooth real $h(\theta)=\sum_m h_m e^{im\theta}$ supported compactly in a proper ray arc, the unitaries of $\overline{L^\varepsilon(h)}$ lie in the corresponding joint local word algebra. Here $L^\varepsilon(h)=\sum_m h_m L_m^\varepsilon$ and the spatial arc at time zero is obtained by $\theta=2\pi\varepsilon x$.

> **⟨2⟩1.** Use a real even smooth bump of mass one, supported in $(-1,1)$, with Fourier transform $j(v)=\int e^{ivx}\psi(x)\,dx$. Smoothing a ray field by the rescaled bump of radius $\eta$ in radians gives multiplier $j(\eta\ell)$. For each small enough $\eta$, the bounded second-quantised bilinear with one-body matrix
> $$
>   j(\eta i\partial_\theta)
>       \frac{h\,i\partial_\theta+i\partial_\theta\,h}{2}
>   j(\eta i\partial_\theta)
>                                                                         \tag{27}
> $$
> summed over flavour is in the joint local word algebra.
>
> **Proof.** Work in a lift of the arc, extending the bump tests by the twisted transition of (9). The first term in (27) integrates over points in $\operatorname{supp}h$ a rank-one kernel formed from the translated bump and its derivative, weighted by $h$, using the derivative of the smoothed function at that point. The second term is its adjoint. Convolution here uses Lebesgue mass one, equivalently bumps multiplied by $2\pi$ against $d\theta/(2\pi)$. Replacing a rank-one matrix $|v\rangle\langle w|$ by $c^*(v)c(w)$ gives a bounded operator of norm at most $\|v\|\|w\|$. The integral is a norm limit of sums by norm continuity of the tests. The flavour sum is invariant and uses the same local tests in all sectors. Each term after that sum belongs to the algebra of PR150.11. Indeed unwrapped supports use exactly (9), and rotation of tests by (20) implements the folded profiles by the phases on each Fourier mode. This includes arcs through the cut. For fixed $\eta$ the Fourier expansion is absolutely summable in matrix entries by the rapid decay of $j$, justifying the one-body calculation without an infinite unnormalised sea sum.
>
> **⟨2⟩2.** Subtract the **same** expectation in the unit vacuum from (27) in every block. The scalar left after normal ordering tends to $\tfrac12 h_0\sum\alpha^2$ on each seam.
>
> **Proof.** The diagonal per eigenline is $h_0\ell |j(\eta\ell)|^2$. The occupied indices are $-(l+\delta)$ for $l\ge0$, $\delta=1/2-\varepsilon\alpha\in[0,1]$. Write $g(y)=y|j(y)|^2$ on $[0,\infty)$. Then
> $$
> -\eta^{-1}\sum_{l\ge0}g(\eta(l+\delta))
> =-\eta^{-2}\int_0^\infty g(y)\,dy
>    +\tfrac12(\delta^2-\delta+1/6)+O(\eta).
> $$
> To verify it, expand the sample minus the cell mean as in PR150.2 step 2, using $g(0)=0$, $g'(0)=1$ and vanishing at infinity. The sum of suprema of $|g'''|$ over cells is $O(\eta^{-1})$ by rapid decay, so the summed third-order remainder before the outer factor is $O(\eta^2)$. Telescoping gives $\eta\sum g'=-\eta^2\sum g''/2+O(\eta^2)$ and $\eta\sum g''=-1+O(\eta)$ at the left endpoints. Substituting yields the display, including $\delta=0,1$. Subtract the value for $\delta=1/2$ and multiply by $h_0$.
>
> **⟨2⟩3.** The subtracted operators converge on finite flip vectors to $L^\varepsilon(h)$.
>
> **Proof.** Off the scalar term normal ordering gives exactly (26) with the two multipliers $j(\eta\ell)j(\eta(\ell-m))$. For a fixed finite flip pattern, the number of contributing terms is $O_\xi(1+|m|)$ and their indices are $O_\xi(1+|m|)$ by step 1. The multipliers are uniformly bounded and converge to one. Sum with rapid decay of $h_m$ and use ⟨2⟩2.
>
> **⟨2⟩QED.** The finite span is a core for the real stress by R10 B3–4 and spectral truncation. For a bounded operator $Z$ commuting with the word algebra, pair the commutation with the self-adjoint approximants between two core vectors. By ⟨2⟩3 this gives $\langle L^\varepsilon(h)\xi,Z\zeta\rangle=\langle\xi,ZL^\varepsilon(h)\zeta\rangle$ on the core. Thus $Z$ preserves the closed operator domain and commutes there, first on core inputs by the adjoint-domain criterion and then by closure. The resolvents and unitaries belong to the word algebra by taking the double commutant. The same conclusion holds on the reducing representations in the table.

**⟨1⟩4.** The three vacuum systems have the claimed geometric action and duality.

**Proof.** PR150.11 gives the time-zero net assumptions of R31.2 on each space. Step 2 supplies its projective action and honest vacuum Möbius representation with nonnegative ray rotations. The heat of PR150.2 gives pure point total energy with finite multiplicities. Step 3 supplies the compact flow hypothesis, since the common words act also as (25) with $h=1$ in the group notation. Apply R31.2 to obtain single-interval duality, generation by short intervals and box covariance. The spatial full turn is one on each of the three spaces, by (20) and group invariance for the nonidentity grades. These verify W36 N1–5, V1–3 with the two ray names ordered as there. W36 Theorem 7 and Proposition 8 give the cylinder nets and generation by time translates of time-zero arcs. For the represented words on $\mathcal H^G$, the same geometric inclusion follows by lifting from the vacuum on a common larger arc as detailed in [PR150.13](inclusion.md).

**⟨1⟩QED.** Steps 1–4 give the local stresses, time and spatial actions on the three vacuum systems. The common local implementation and the faithful joint word action in PR150.11 are the inputs for the represented inclusion and for charged fields in the next part.
