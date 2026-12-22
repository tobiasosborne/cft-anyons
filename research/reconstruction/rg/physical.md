# What must cross a cut when we change the scale?

**PR126 · Proposal · 22 December 2026.** Proposals by GPT-6.3 Astra. [PR129 §8](scale.md#8-the-open-spatial-comparison-and-physical-products) specifies the conditions for the product comparison. [PR133 §3](synthesis-check.md#3-lost-weight-returns-and-the-obstruction-at-a-persistent-cut) puts the overlap test alongside the persistent-cut obstruction. All new results await a different-model review. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Question.** Can a rotation-invariant positive face be refined back to the same physical chain with increasingly accurate, independent maps on its sides?

**Answer for independent maps.** There is an obstruction even if the side spaces grow. A single cut left open at every step suffices. The two sides of that cut must build arbitrarily strong correlations, already under the joint gap, heat growth and preparation. Sections 1–3 prove this using a charge transporter. Sections 4–5 apply it to whole-space estimates and the open-energy maps of [the spatial draft](spatial.md). We also distinguish changes of scale that are allowed to cross every cut.

The positive alternative starts in §6 with two unmarked rectangles. Section 7 tests preparation along one doubling sequence, and §10 gives a formula for the first harmonic using pressures. Section 12 gives a sufficient spectral inequality for retained variables with a crossing circuit.

The earlier, unregistered [Neon follow-up §4](../clock/neon-followup.md#4-universal-all-category-schmidt-tail-and-cut-respecting-refinement-obstruction-proposed-pending-independent-review) proposed a strictly positive tail beyond each fixed Schmidt rank and excluded exact binary trees with aligned intervals. Here the weight of the first $r$ Schmidt coefficients **tends to zero** for every fixed $r$. We test an arbitrarily short arc on either side of one point, allow arbitrary finite ancestor spaces, and account for losses in iterated comparisons. No result from that follow-up is assumed.

## 1. Two intervals that meet at a point

**Inputs.** Use [PR1 §§1–2](../principle.md) on any unbounded schedule for a nontrivial unitary fusion category $\mathcal C$. Use a generating site $Y\supset1$, one fixed finite-range Hermitian density, the translation invariant sum $S_n$ on $K_n=\bigoplus_z\operatorname{Hom}(Fz,Y^n)$ with one copy per simple central label, the unit ground subtraction $e_n$ and $D_n=n(S_n-e_n)$. Require just

* $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ for a unit ground $\Omega_n$ and $g>0$,
* $\log \operatorname{Tr}\exp(-sD_n)\le C s^{-p_0}$ for $0<s\le1$,
* joint preparation (I) at one fixed $b>0$ on every proper arc.

These will be called the three inputs. All constants are uniform on the large scheduled sizes. Neither reflection nor (II) nor (III) is required.

Take the common ordered physical comparison of [PR2 V4–V5](../vacuum.md), with the spatial lift of [A58 §2](../../spatial-lift.md). Write $H=H_1$, $N(J)\subset B(H)$ for its neutral interval algebras and $\pi_p$ for the action on $H_p$. Choose two open intervals $L=(a,o)$, $R=(o,b_0)$ in one proper arc $I=(a,b_0)$, using a fixed lifted chart. Write $M=N(L)$, $P=N(R)$.

**Output P1.** There is no nonzero bounded $T:H\to H\otimes H$ with
$$
        Txy=(x\otimes y)T\qquad(x\in M,\ y\in P).                 \tag{1}
$$
This is disjointness of two representations of the algebraic tensor product. It concerns a point of contact. The multiplication of algebras on intervals with **positive separation** is spatial under [PR5 P3](../separation.md).

**⟨1⟩1.** There is a nonunit simple $p$ with a unitary endpoint $U_J:H\to H_p$ in every open subinterval $J$. We have
$$
    N(I)=M\vee P,\qquad
    \mathcal L_o(1,p)=0,                                            \tag{2}
$$
where $\mathcal L_o(1,p)$ consists of bounded maps intertwining the neutral actions on every arc whose closure avoids $o$.

**Proof.** [PR3 M2](../overlap.md) gives (V). [PR59 §3](../order-quantization.md) supplies bounded lowest energies in all punctures. Nontriviality gives a nonunit simple of the centre since its global dimension is $(\dim\mathcal C)^2$, as used in PR59 §3. Apply PR2 V4–V5, with the whole joint gap. Apply [PR6 G2–G3](../puncture.md) using the spatial lift, the same gap and the heat bound on every sector. Their use of local propagation comes from the fixed finite-range hypothesis. These inputs also give strong additivity at every other interior point.

**⟨1⟩2.** Choose $U_L,U_R$ in strictly interior subintervals of the indicated arcs. There is a unitary
$$
     C=U_L^*U_R\in M\vee P,\qquad Cx=\rho(x)C,\quad
     \rho(x)=U_L^*\pi_p(x)U_L\in M\quad(x\in M).                      \tag{3}
$$

**Proof.** Pad both endpoint coupons into a common interior arc of $I$ using [A54 §2 steps 3–4](../../arc-fields.md). Their mixed product is neutral there by PR2 V4 step 5, so use (2). For $x$ on a compactly contained subarc of $L$, multiplying the endpoint by the local word on its output is again an endpoint inside $L$. Use the same mixed product and PR2 V4 steps 2 and 5. This gives membership for all $x\in M$ by normality and inner generation. The right endpoint intertwines the exterior $M$ by A54 §2 and implementation including adjoints. This proves (3) by unitarity.

**⟨1⟩3.** If (1) holds and $T\ne0$, then there is a nonzero $C_0$ in the spatial von Neumann tensor product $M\bar\otimes P$ with
$$
                   C_0(x\otimes1)=(\rho(x)\otimes1)C_0.             \tag{4}
$$

> **⟨2⟩1.** Write $B=M\bar\otimes P$. For $d_i,d_j\in B'$ the operators $T^*d_i^*d_j T$ commute with $M\vee P$.
>
> **Proof.** Commute each $x$ and $y$ through $T$ by (1), through the middle by the commutant property, then through $T^*$ by the adjoint of (1). Take the von Neumann join.
>
> **⟨2⟩2.** The prescription on finite sums
> $$
>             \sum_i d_i T\xi_i\ \longmapsto\ \sum_i d_i T C\xi_i
> $$
> is an isometry.
>
> **Proof.** Expand the squared norms. The resulting matrices of pairings agree by ⟨2⟩1 and (3). Thus the prescription is well defined. Its range on the span is the whole span since $C$ is unitary.
>
> **⟨2⟩QED.** The closed span reduces $B'$ by construction, and $M\otimes1,1\otimes P$ by (1). Extend the isometry by zero on the orthogonal complement. It commutes with $B'$ and thus belongs to $B$. Here the von Neumann algebra generated by a family is its double commutant. It is nonzero since the span contains $TH$. Equation (4) follows on the displayed span from (1) and (3), and on the complement by reduction.

**⟨1⟩4.** There exists $0\ne w\in M$ such that $w x=\rho(x)w$ for every $x\in M$.

**Proof.** Slice $C_0$ on the second tensor factor by a vector pair giving a nonzero slice. Such a pair exists since simple tensors span densely. The slice commutes with $M'$ by the commutation with $M'\otimes1$, hence belongs to $M$. Slice (4).

**⟨1⟩QED.** The nonzero map $U_Lw:H\to H_p$ intertwines $M$ by (3) and step 4. It intertwines the open complement of $\overline L$ by locality and exterior intertwining. Every testing arc avoiding $o$ in its closure is covered by these two tests, possibly after deleting $a$ from its interior. In that case use strong additivity at $a$ from step 1 and normality of the local actions. Thus $U_Lw\in\mathcal L_o(1,p)$, contradicting (2). This proves P1.

## 2. A finite measurement around just one cut

**Inputs.** Keep the three inputs of P1. Take disjoint left and right segments at a chosen cell boundary, each of fixed positive angular length less than $1/4$. Denote their word algebras by $M_n,P_n$ and write $\mathcal B_n=M_n\otimes P_n$. Their product representation is faithful on the unit ring for large $n$. Indeed the unused contiguous complement contains every simple by generation and unit padding, so every pair of simple word blocks occurs by bending. Use [A1–A2](../../annulus-lattice.md) for all actions, including recuts. The common boundary can be moved at each size by translation.

Fix $K<\infty$. Let $\omega_n$ be any state on the joint spaces supported on $1_{[0,K]}(D_n)$, restricted to $\mathcal B_n$. Allow also the normalized heat at any fixed $s>0$ on the joint sum. Let $\theta_n$ be states on $\mathcal B_n$ obeying, as positive functionals,
$$
             \theta_n\le C_0' (\phi_n\otimes\psi_n)                 \tag{5}
$$
for arbitrary states $\phi_n,\psi_n$ on the two sides, and some fixed finite $C_0'$.

**Output P2.** Uniformly in these choices for fixed $K$ or $s$, fixed lengths and fixed $C_0'$,
$$
        \|\omega_n-\theta_n\|_1\ \longrightarrow\ 2 .                 \tag{6}
$$
This is the norm on the full joint algebra of the two segments, using ordinary block traces. One may omit $o(n)$ cells next to the boundary on either side. The statement concerns the limit with touching supports. The witness may depend on the pair of states and involve linear combinations of many products.

**⟨1⟩1.** It suffices to treat the unit vacuum and $\theta_n=\phi_n\otimes\psi_n$.

**Proof.** Suppose for these two states there are effects $F_n$ with vacuum expectation tending to one and product expectation tending to zero. Equation (5) transfers the latter limit. The union of the segments fits strictly inside a fixed proper arc after translation. Apply PR3 M2 and PR2 V2 statement 1 there to $1-F_n$ to transfer the first limit to every bounded band. At fixed heat time $s$, the tail at energy above $K$ has normalized mass at most $e^{-sK/2}\operatorname{Tr}e^{-(s/2)D_n}$. Send $K$ to infinity after the size limit. A probability difference tending to one gives norm tending to two, by testing $2F_n-1$. Conversely the positive part of the difference of two states realizes half its trace norm on a projection. Thus it suffices to produce the two probability limits on a further extraction of every proposed violating sequence.

**⟨1⟩2.** On a further extraction there are two unital star algebras $\mathcal E_L,\mathcal E_R$ of formal words, each on countably many generators, with representations $\pi_L,\pi_R$ on $H$ and $\sigma_L,\sigma_R$ on Hilbert spaces $G_L,G_R$, having these properties.

* The physical images $\pi_L,\pi_R$ generate $M,P$ of P1 on adjoining intervals strictly shorter at their outer ends than the tested segments.
* For every finite sum of products $d\in\mathcal E_L\odot\mathcal E_R$, its finite representative $d_n\in\mathcal B_n$ is uniformly bounded in $n$. Its vacuum and product expectations converge respectively to the vector expectations in $\pi(x\otimes y)=\pi_L(x)\pi_R(y)$ at $\Omega$, and $\sigma=\sigma_L\otimes\sigma_R$ at a unit vector $u\otimes v$.

> **⟨2⟩1.** Choose the generators by representing a countable generating family of each physical algebra using bounded words with supports compactly inside its side.
>
> **Proof.** Use the P1 extraction and exhaust each open interval from inside. Its algebra is the join of the inner algebras. Each has a countable strong-star dense subset of its unit ball by separability of $H$ from the ordered heat comparison. PR2 V4 step 2 supplies implementations on slightly larger inner arcs, including adjoints. Every fixed chosen generator fits for all sufficiently large $n$, even after the stated omissions. Fill finitely many earlier entries by zero. Each formal polynomial is bounded uniformly in size and has vacuum convergence by full-output implementation and multiplication.
>
> **⟨2⟩2.** Both marginal sequences converge on the monomials after further selection and define vector state representations.
>
> **Proof.** Use diagonal selection and linearity. On each formal algebra with limiting state $l$, complete the quotient by null vectors for $\langle x,y\rangle=l(x^*y)$. Left multiplication by $x$ is bounded by $\sup_n\|x_n\|$ by the finite inequalities. It induces a star representation and the class of the identity is a unit vector.
>
> **⟨2⟩QED.** Multiply the two marginal expectations on each elementary tensor, then sum. This proves the claimed product convergence. The algebras are formal so no factorization of the marginal states through the physical images has been presumed.

**⟨1⟩3.** There is no nonzero bounded intertwiner $W$ from $\pi$ to $\sigma$.

> **⟨2⟩1.** Every slice $w_i=(1\otimes\langle i|)W:H\to G_L$ with $i\in G_R$ intertwines $\pi_L$ with $\sigma_L$. The slices $v_j=(\langle j|\otimes1)W$ with $j\in G_L$ have the analogous property on the right.
>
> **Proof.** Use the two elementary representations in step 2 with identity on the unsliced input algebra's opposite leg.
>
> **⟨2⟩2.** If $W\ne0$ there is some $T=(w_i^*\otimes v_j^*)W\ne0$.
>
> **Proof.** Let $G_L^0,G_R^0$ be the closed spans of the respective slice ranges. All slices land there, so $WH\subset G_L^0\otimes G_R^0$. The elementary products of the slice ranges span densely in that tensor product. Orthogonality to all of them would imply $W=0$.
>
> **⟨2⟩QED.** By ⟨2⟩1 and adjoints the operator $T$ satisfies (1) on the generators. The equations extend separately to their von Neumann algebras by weak continuity of fixed matrix elements and weak density of the generated star algebras. This contradicts P1.

**⟨1⟩4.** There are finite effects on the two segments separating the vacuum and product state with probability difference arbitrarily close to one on the extraction.

> **⟨2⟩1.** On $H\oplus(G_L\otimes G_R)$ let $Q$ be the projection onto $H$. It belongs to the double commutant of the image of $\pi\oplus\sigma$.
>
> **Proof.** All off-diagonal entries of a commuting operator vanish by step 3 and its adjoint.
>
> **⟨2⟩2.** For any $t>0$ and $\eta>0$ there is a self-adjoint formal polynomial $d$ whose image $D$ satisfies
> $$
>         \|(D-t)\Omega\|<\eta,\qquad \|D(u\otimes v)\|<\eta ,
> $$
> writing the vectors in their respective summands.
>
> **Proof.** For clarity, an element of a unital star algebra's double commutant is strongly approximable on any finite vector list by the algebra. Indeed the projection onto the closure of the list's simultaneous orbit under the algebra in the finite direct sum has entries in the commutant, since that closure reduces the diagonal action. It therefore commutes with the diagonal copy of the double-commutant element, and fixes the original list. This proves the approximation, also giving the weak density used in step 3. Apply it to $tQ$. Taking real parts gives weak approximation by self-adjoint elements. On the two-vector list the real linear subspace of outputs has the same weak and norm closures by orthogonal projection in the real Hilbert space. Take a self-adjoint lift by another real part.
>
> **⟨2⟩QED.** Use $F_n=f(d_n)$ with $f(x)=x^2/(1+x^2)$. The limiting probabilities are those for $f(D)$, by step 2 and polynomial approximation on a common bounded interval for this fixed $d$. For example expand $(1+x^2)^{-1}$ by a geometric series after dividing $1+x^2$ by its maximum on the interval. The product probability is at most $\eta^2$. The vacuum probability is at least $(1-4\eta^2/t^2) f(t/2)$ by the spectral bound on $|D-t|\ge t/2$. Let $t$ increase and $\eta$ decrease after taking the size limit.

**⟨1⟩QED.** Step 4 gives trace norm tending to two along the chosen extraction. Choose the optimal projections there and apply step 1. A violating sequence for uniformity would have such an extraction, proving P2.

### Fixed Schmidt ranks

**Inputs.** Use P2 at any fixed proper arc $J$ and its complement, both of positive length. The two tested segments of P2 can be chosen near just one endpoint. Let $s_{1,n}\ge s_{2,n}\ge\cdots$ be the eigenvalues of the unit vacuum density restricted to the word algebra of $J$, in ordinary block traces.

**Output P2a.** For each fixed $r$,
$$
                       \sum_{i=1}^r s_{i,n}\to0.                     \tag{7}
$$
The corresponding assertion holds uniformly on bounded-energy states, in all punctures.

**⟨1⟩1.** The square root of the largest vacuum eigenvalue is attained as the absolute overlap with a unit vector whose restricted state on the two segments is a product.

**Proof.** Resolve $Y^{|J|}$ and $Y^{|J^c|}$ into simples and multiplicities with isometries. The unit space is the orthogonal direct sum of $H_a\otimes G_{\bar a}$ with $H_a=\operatorname{Hom}(a,Y^{|J|})$, $G_{\bar a}=\operatorname{Hom}(\bar a,Y^{|J^c|})$, using the cup of norm one for each simple pair. This is the two-piece version of [PR51 §1 step 1](../charged-order.md). The two algebras act on the two factors, with conjugate centre labels. Apply singular value decomposition in the maximizing block. A product vector in it restricts to a product on the chosen segments. No independence of the two central labels in the original vacuum is required.

**⟨1⟩QED.** P2 and the pure vector norm formula $2\sqrt{1-|\langle u,v\rangle|^2}$ force that overlap to vanish. The formula follows by diagonalizing the difference of the two rank-one projections on their span. Bound the fixed sum by $r s_{1,n}$. For any other bounded-energy state, take its maximizing local projection of total block rank $\le r$. Its vacuum probability tends to zero by what was just proved. PR3 M2 and PR2 V2 statement 1 on a slightly enlarged proper arc give the claim.

## 3. Lifting through an arbitrary sequence of changing block partitions

Use sizes $n_0<n_1<\cdots$ tending to infinity, all on the schedule. The maps can change at every step. Write $V_j:K_{n_{j-1}}\to K_{n_j}$ for isometries, $V_{J:i}=V_J\cdots V_{i+1}$. These can also be taken on the unit spaces alone. In the joint version the estimates do not require any choice of charge basis in the ancestor.

**Inputs.** At the $j$th step partition the fine ring into consecutive blocks of positive lengths $q_{j,h}$ and the coarse ring into corresponding blocks of positive lengths $l_{j,h}$. Use independent isometries
$$
      W_{j,h}:Y^{l_{j,h}}\longrightarrow Y^{q_{j,h}}
$$
and take their tensor product, acting by postcomposition, as $V_j$ in the corresponding cut charts. Allow separate cyclic shifts of the input and output of each $V_j$. Write $u_j=\max_h q_{j,h}/n_j$ and require $\sum_{j\ge1} u_j<\infty$. The shifted maps can be chosen afresh for each finite composition. This freedom is legitimate in translation invariant estimates as checked below.

**Output P3.** For every sufficiently large fixed $i$ and every $J>i$ one can choose shifts so that for a pair of adjacent segments at the fine size, each of fixed length $1/16$ of a turn up to rounding, the entire image of $V_{J:i}$ has restricted states satisfying (5) with $C_0'$ depending only on $n_i,Y$. The marginals can even be chosen independently of the input state. Consequently, assuming the three inputs of P1,
$$
       \|V_{J:i}^*1_{[0,K]}(D_{n_J})\|\to0
                  \qquad(J\to\infty,\ i,K\ \text{fixed}) .           \tag{8}
$$
In the unit version use the unit band. Thus the image of any fixed ancestor becomes orthogonal to the physical bands for these placements.

The same assertions hold for any fixed placements with the following property. There is a chosen adjacent pair at the fine size as above and, at each step down to $i$, disjoint coarse segments to which the two algebras pull back by a **tensor product of unital completely positive maps**, with this equality on their entire tensor product. A gap between successive segments on either side is allowed. Assume the representations of the tensor products are the stated word representations, or take an abstract tensor product and evaluate by multiplication. In this more general version arbitrary finite ancestor spaces suffice.

**⟨1⟩1.** At a single step with normalized fine segment lengths $s_1,s_2$, a placement exists with a block boundary between them such that their disjoint parent covers have total normalized coarse length at most
$$
                              s_1+s_2+4u_j .                           \tag{9}
$$
Here assume the right side is below one and the two segments are adjacent.

> **⟨2⟩1.** Interpolate the cumulative normalized coarse lengths linearly over the successive normalized fine lengths, obtaining an increasing lift $g$ with $g(x+1)=g(x)+1$.
>
> **Proof.** The lengths are positive and total one on both sides. Thus $g(x)-x$ is periodic and the average over a period of
> $g(x+s_2+2u_j)-g(x-s_1-2u_j)$ is the right side of (9).
>
> **⟨2⟩QED.** Take a point with value at most this average. Move it to a nearest fine block boundary by at most $u_j$, use this as the shared endpoint, and enlarge each outer end to the next block boundary by at most $u_j$. The two block covers are disjoint and the total coarse length obeys (9). The shared endpoint on the parent is a genuine block boundary. This argument uses no rounding regularity of the $l_{j,h}$.

**⟨1⟩2.** On the two entire side algebras, pullback through this placement factors exactly through separate unital completely positive maps to their parent covers.

**Proof.** Pad each observable with identities to its block cover. Compress on its own side by the tensor of the indicated $W_{j,h}$. On an elementary product the two tensors are disjoint. The remaining factors cancel by isometry, giving the product of the two compressions. Extend linearly. This is a calculation of word endomorphisms by tensor interchange before evaluation in a puncture. At the recut the half-braiding commutes through each morphism by naturality, by A1–A2. No factorization of a ring **state** across the cuts was used.

**⟨1⟩3.** The pullback of the fixed fine pair through all steps to $i$ factors through two parent algebras. The other end of the ring is never reached.

**Proof.** Choose $i$ with $4\sum_{j>i}u_j<1/4$. Start with the two lengths rounded down at $n_J$. Descend, choosing the new shared endpoint of step 1 by the available output shift, after the current segment lengths have been fixed by the previous pullback. Use the resulting coarse endpoint as the next common origin. The total lengths stay below $1/2$ by (9). Thus the two outer ends need no compatible choice of a second cut on the far side of the circle. Compose step 2 on both sides. Under the alternative hypothesis use the given product pullbacks.

**⟨1⟩4.** All restricted image states are dominated by a fixed multiple of a product state on the final two side algebras.

**Proof.** At the ancestor evaluate the tensor product of its two segment algebras by multiplication in the actual charge spaces. Commuting actions give a representation and any ancestor state pulls back to a state on that tensor product. A multiplicity block need not be represented. For each of the two abstract finite algebras use the ordinary sum of matrix traces divided by the sum of matrix sizes $r_L,r_R$, respectively. The density of the pulled-back state in the unnormalized product trace is positive of trace one and hence at most the identity. Thus the product of these two trace states dominates it with factor $r_Lr_R$. This counts all simple blocks even when the parent state coherently superposes charges or remembers both exterior endpoints. The two sums of matrix sizes are bounded in terms of $n_i,Y$ by finiteness. Pull the domination through the two maps from step 3. They are unital and their tensor product is positive, as follows also by taking the tensor of the implementing compressions or of matrix Kraus representations. This gives (5) with the same factor.

**⟨1⟩QED.** Apply P2 uniformly to fine band vectors and to the restricted image states from step 4. The full vector state distance can only be larger. Use the pure vector formula in P2a to obtain (8). This proof requires a pinned cut only on the two small segments throughout the descent. In particular crossing gates far from them are harmless under the alternative hypothesis.

### Approximate pullbacks

**Inputs.** Use the three inputs at the fine sizes and the two tested segments of P3. Suppose the pullback on their full tensor product through a finite comparison to a fixed ancestor differs by at most $e$ in operator norm of maps from a product pullback as in P3. Thus for every tensor of norm at most one the error on its full operator is at most $e$. Allow unital completely positive maps in place of vector isometries. The reference product pullback uses actual disjoint ancestor algebras as in P3.

**Output P3a.** Any bounded-band state or normalized joint heat at fixed $s>0$ has restricted trace distance at least $2-e-o(1)$ from every state obtained from that ancestor by the given comparison. For isometries the limiting upper bound on the squared overlap in (8) is $1-(1-e/2)^2$ when $0\le e\le2$. One may take $e=\sum_{j=i+1}^J e_j$ for step errors of this kind on the successive side algebras, measured after multiplication in the next ring.

**⟨1⟩1.** The step errors add.

**Proof.** Telescope using the ideal product channels down to each replacement and the actual channels thereafter. Unital completely positive maps and their tensor products preserve the unit ball by the positive $2$ by $2$ matrix with identity diagonal and an operator and its adjoint off diagonal. The expression being replaced at each step therefore has norm at most one on its full tensor product.

**⟨1⟩QED.** The pushed ancestor state differs from its product-pullback version by at most $e$ as a functional. Use P3 step 4, P2, the triangle inequality and the vector formula of P2a. A bound on single elementary products with constants growing in the length of a sum is insufficient here.

## 4. Repeated losses on the same Hamiltonian

**Inputs.** Use the three inputs and P3. Assume there is a step comparison on the same scaled Hamiltonians, for some fixed $p>0$, $c_j>0$ tending to infinity and $\epsilon_j\ge0$,
$$
 V_j(1+D_{n_{j-1}})^p V_j^* + c_j(1-V_jV_j^*)
       \ \le\ (1+\epsilon_j)(1+D_{n_j})^p .                        \tag{10}
$$
It suffices to have it on the unit copies. Use the full fixed density and common subtraction. The [PR95 §1 (1)](../refinement-energy.md) hypothesis gives (10) with $c_j=(1+\gamma n_j)^p$ under current nonnegativity. Indeed the whole zero-detail subspace belongs to the analysis image, and positive details cost at least this much. Their projections compress to $V_jV_j^*$ and its complement.

**Output P4.** For every sufficiently large fixed $i$,
$$
 \liminf_{J\to\infty}\prod_{j=i+1}^J(1+\epsilon_j)
                     \ \ge\ \inf_{j>i} c_j .                        \tag{11}
$$
In particular $\sum_j\epsilon_j=\infty$. If only the approximate product hypothesis of P3a holds with $e\le e_i<2$ uniformly for every $J>i$, multiply the right side by $(1-e_i/2)^2$. Again summability is impossible if $\limsup_i e_i<2$.

**⟨1⟩1.** The placement freedom of P3 leaves (10) unchanged.

**Proof.** For any independent powers of the fine and coarse shifts replace $V_j$ by $T_{n_j}^k V_j T_{n_{j-1}}^l$. Both shifts commute with the corresponding energies by A1–A2 and one-cell translation invariance. Conjugate (10) by the fine shift. This argument applies separately to every step and every terminal length. For comparisons without this symmetry use only the actually allowed product pullbacks.

**⟨1⟩2.** For a chosen placement put $\xi_J=\Omega_{n_J}$ and $\xi_{j-1}=V_j^*\xi_j$. Then
$$
  \sum_{j=i+1}^J c_j\|(1-V_j V_j^*)\xi_j\|^2
               \le \prod_{j=i+1}^J(1+\epsilon_j) .                   \tag{12}
$$

**Proof.** Put $a_j=\langle \xi_j,(1+D_{n_j})^p\xi_j\rangle$. Testing (10) gives $a_{j-1}+c_j\|(1-V_jV_j^*)\xi_j\|^2\le (1+\epsilon_j)a_j$. Multiply each inequality by $\prod_{k=i+1}^{j-1}(1+\epsilon_k)\ge1$ and sum. The energies telescope, $a_i\ge0$ and $a_J=1$. No norm error proportional to $\sqrt{\epsilon_j}$ is added.

**⟨1⟩QED.** Without $c_j$ the sum of squared losses is exactly $1-\|V_{J:i}^*\Omega_{n_J}\|^2$ by Pythagoras. Use P3 with step 1 or P3a and take the lower limit in (12). This gives (11) and its variant. For summable $\epsilon_j$ the tail products tend uniformly to one as $i$ tends to infinity, whereas the required lower bound diverges.

### Actual cylinder or state comparison

**Inputs.** Use P3 and the three inputs. Take normalized fixed-$s$ joint heats $\rho_j=e^{-sD_{n_j}}/\operatorname{Tr}e^{-sD_{n_j}}$, or the vacuum states. Suppose step channels $\Phi_j$ on observables from fine to coarse are unital completely positive, and have the P3 product pullbacks on the two sides. For placement choices require the stated estimates at those placements. In particular full-ring trace errors between translation invariant states are unchanged under the independent shifts.

**Output P4a.** Write $\Phi_{j*}$ for the dual action on states. For every sufficiently large fixed $i$,
$$
  \liminf_{J\to\infty} \sum_{j=i+1}^J
        \|\rho_j-\Phi_{j*}\rho_{j-1}\|_1\ge2.                        \tag{13}
$$
The errors cannot be summable. It suffices to bound the individual errors on the successive two-side tensor algebras used in the descent. Approximate product pullbacks as in P3a at whole-comparison cost $e_i$ give the lower bound $2-e_i$ for full-state errors.

**⟨1⟩QED.** Test an arbitrary contraction in the fine pair. Telescope the expectation down the chain, using contraction on each ideal product pullback in the exact case. This bounds the restricted norm difference from the pushed ancestor by the sum of errors. For general step channels and full-state errors use their actual contractions. Apply P3 step 4 and P2 or P3a. For unnormalized heats, a summable trace norm error also implies a summable error after normalization when the traces are bounded below by one, by the triangle inequality and the trace difference. No such deduction is made from agreement of scalar partition functions.

**Scope.** These conclusions impose a necessary information transfer through every possible persistent cut. They do not exclude an occasional independent step. An arbitrary circuit crossing cuts, a spatial average of channels, or a family with a collar that reaches the other end of the circle need not have P3's product pullback. For ordinary disjoint block isometries with the step comparisons in P4 or P4a, the widths can grow as $\lceil A\log n_j\rceil$ or $n_j^\theta$ for $0<\theta<1$ on geometric chains. The number of different basis choices inside each block is immaterial.

## 5. The open-energy proposal cannot return with summable errors

**Inputs.** In [the spatial draft §§1–3,11](spatial.md) consider nearest-neighbour $h=h^*$, $\|h\|\le J_0$, the open sum $A_i$ on block $i$ and $a_i=\min\operatorname{spec} A_i$ in the abstract word algebra. Within a single step write $n$ for fine length, $m$ for predecessor length, $D=D_n$, and use $q\le q_i\le2q$ with at least three blocks. Take **any** disjoint synthesis $V$ as in P3, with each range projection $P_i$ commuting with $A_i$ and containing
$$
                 1_{(-\infty,a_i+\delta q_i]}(A_i)                  \tag{14}
$$
for a fixed $\delta>0$. Let $P=VV^*=\prod_i P_i$, $Q_i=1-P_i$ and $Q=1-P$. Require the unit ground subtraction to be a joint minimum. Use the same hypothesis on the predecessor. Write $\delta_{n,m}(V)$ for the nonnegative part of
$$
       \sup_{\|\xi\|=1}
           \frac{\langle \xi,(D_m-V^*D_nV)\xi\rangle}
                {1+\langle V\xi,D_n V\xi\rangle}                   \tag{15}
$$
as in the spatial draft (22). Here $D_m=m(S_m-e_m)$ is from the **original** density at the smaller size.

**Output P5.** There are $c,\gamma,C>0$ depending only on the site, category, $J_0$ and $\delta$ such that at every sufficiently large $q$,
$$
      P(1+D)P+\gamma n q Q
            \le(1+C/q^2+C n^2e^{-c q})(1+D).                       \tag{16}
$$
On any infinite increasing chain of these steps satisfying
$$
      \sum_j\left(q_j/n_j+1/q_j^2+n_j^2e^{-c q_j}\right)<\infty,
$$
where $q_j$ now denotes the step's minimum length parameter, the three inputs of P1 imply
$$
                    \sum_j\delta_{n_j,n_{j-1}}(V_j)=\infty .           \tag{17}
$$
In particular this holds on geometric chains for $q_j=\lceil A\log n_j\rceil$ with $A$ sufficiently large. It concerns a fixed passing Hamiltonian and every allowed choice of the open-energy spaces and their bases. We give the form estimate directly, so the implication uses no unreviewed spectral propagation, detail-space identification or heat comparison from the spatial draft.

**⟨1⟩1.** Every simple $x$ has an open eigen-copy in block $i$ with energy at most $a_i+C_0$ for fixed $C_0$.

**Proof.** By generation and unit padding, $Y^{r_0}$ contains all simples for some fixed $r_0$. An open minimum on $q_i-r_0$ letters in some simple $y$ can be extended to $x$ by a copy in $yY^{r_0}$, using any simple in $\bar y x$ and rigidity. The $r_0$ new bonds cost at most $r_0J_0$. The old minimum is at most $a_i+r_0J_0$ by the same norm estimate. Minimize in the $x$ block and put $C_0=2r_0J_0$.

**⟨1⟩2.** On each block set
$$
 f_i=(1+\exp[-2s(A_i-a_i-\delta q_i/2)])^{-1/2},\quad
 g_i=(1-f_i^2)^{1/2}.
$$
For sufficiently small fixed $s>0$ and any incident boundary bond $M$,
$$
    Q_i\le 2f_i^2,\qquad
    \|f_i^{-1}M f_i\|,\ \| f_i M f_i^{-1}\|\le C_1 .                \tag{18}
$$

**Proof.** The first bound follows from (14) and commutation. In the $k$th nested commutator with $A_i$ there are at most $k!$ nonzero lists of internal bonds, since the overlapping segment starts at the end and grows by at most one at each step. Each has norm at most $J_0(2J_0)^k$. Therefore $\|e^{-s A_i} M e^{s A_i}\|$ is uniformly bounded for $2sJ_0<1$. Expand the squared norm $\| f_i^{-1}M f_i\xi\|^2$ using $f_i^{-2}$ and move the exponential through $M$ with this bound. The factor $e^{-s(A_i-a_i-\delta q_i/2)}f_i$ is contractive. Take the adjoint for the other estimate. A1–A2 justify the commutations through the seam.

**⟨1⟩3.** For constants $b,c,C_2>0$ and all large $q$,
$$
              D\ge b n q\sum_i f_i^2-C_2 n^2 e^{-c q}.               \tag{19}
$$

> **⟨2⟩1.** Resolve $A_i$ by simple eigen-isometries $s_l:x_l\to Y^{q_i}$ and let $u_x$ be a least eigen-copy of $x$ from step 1. The map
> $$
>    \mathcal E_i(X)=g_iXg_i+\sum_l
>       (u_{x_l}s_l^* f_i)^* X (u_{x_l}s_l^* f_i)
> $$
> is unital completely positive on observables and preserves the actual puncture. It lowers $A_i$ by at least $b_1 q_i f_i^2-C_3 q_i e^{-c q_i}$.
>
> **Proof.** The displayed operators are supported block endomorphisms with squared Kraus sum $g_i^2+f_i^2=1$. The energy decrease on each eigen-copy is its excess over its simple minimum times $f_i^2$. If the excess over $a_i$ exceeds $\delta q_i/4$ use step 1 and $q_i$ large. Otherwise $f_i^2\le e^{-s\delta q_i/2}$ and the decrease is nonnegative. For example take $b_1=\delta/8$.
>
> **⟨2⟩2.** The cost on each incident boundary bond satisfies $\mathcal E_i(M)-M\le C_4 f_i^2$.
>
> **Proof.** The summation term is at most $J_0 f_i^2$. For the other terms, write $g_i M g_i-M=(g_i-1)M g_i+M(g_i-1)$. Sandwich by $f_i^{-1}$ and use $1-g_i=f_i^2/(1+g_i)$ and (18). The resulting operator has uniformly bounded norm.
>
> **⟨2⟩QED.** Apply all the block maps to $S_n$. On each boundary telescope the two changes, since the second map fixes the first block's bound and is positive. Absorb the at most two costs per block into the savings for large $q$. The resulting observable still dominates $e_n$ because the product map is positive and unital. Multiply by $n$ and sum $q_i e^{-c q_i}\le q_i e^{-c q}$ to obtain (19).

**⟨1⟩4.** For every $t>0$ there is $C_t$ independent of $n,q$ with
$$
  2|\langle Q\xi,D P\xi\rangle|
       \le t n q \sum_i\|Q_i\xi\|^2+
                        C_t (n/q)\sum_i\|f_i\xi\|^2 .               \tag{20}
$$

**Proof.** All internal energies commute with $P$. For a boundary bond $M$ joining $i,k$, the component outside $P$ of $M P\xi$ lies in the sum of the two orthogonal projections $Q_i$ and $P_i Q_k$. For the first,
$$
   \|Q_i M P\xi\|\le \sqrt2\|f_i M f_i^{-1}\|\|f_i\xi\|,
$$
using commutation of $f_i$ with $P$. For the second drop $P_i$ and use $k$ in this bound. Pair with $Q_i\xi$ and $P_i Q_k\xi$ respectively. Sum, paying each end at most twice, then use $2uv\le r u^2+v^2/r$ with $r$ proportional to $t q$ and multiply by $n$.

**⟨1⟩5.** Inequality (16) holds.

**Proof.** By (19), (18), and $Q_iQ=Q_i$, the diagonal form on $Q\xi$ is at least $(b/2)nq\sum_i\|Q_i\xi\|^2-C_2 n^2e^{-c q}\|\xi\|^2$. Subtract (20) with $t=b/4$. Bound its remaining term by (19) on the full $\xi$, at cost $C/q^2$ times $D$ and $C n^2 e^{-c q}$ times identity. Use $\sum_i Q_i\ge Q$, keep $P(1+D)P$, and take $\gamma=b/4$.

**⟨1⟩QED.** Equation (15) implies
$$
       V(1+D_m)V^*\le (1+\delta_{n,m}(V)) P(1+D_n)P .
$$
Thus (10) holds for $p=1$, $c_j=\gamma n_j q_j$, and $1+\epsilon_j=(1+\delta_{n_j,n_{j-1}}(V_j))(1+C/q_j^2+C n_j^2 e^{-c q_j})$. The P3 angular losses are summable because the largest block is at most $2q_j$. If the series in (17) converged the resulting $\epsilon_j$ would be summable, contrary to P4. This proves P5.

**Remarks on the earlier draft.** Hypothesis (14) is exactly the part of S1 required here. Its charge-wise filling and real basis are immaterial to the obstruction. The estimate in (19) uses a charge-preserving replacement as in S2. Equation (20) instead treats the single product projection directly and does not require the S2 flags. It is consistent with S3's high one-step fidelity to a *different* Hamiltonian. For example, on $D\le K$, (19) and (18) bound the squared discarded norm by $2(K+C_2n^2e^{-cq})/(bnq)$. This can be very small at each step even though (17) holds. The proof gives no per-step lower bound bounded away from zero.

## 6. A different iteration using two rectangles

**Question.** Can one propagate a finite, strict seed with changes of scale that never identify the two sides of a spatial point independently? For the spectrum the answer takes a scalar form. With exact rotation there are just two shapes. With a fixed microscopic sum one needs either additional comparisons to those shapes or their two readings separately. The hypotheses on increments below are **infinite estimates**. A finite seed by itself has no such consequence.

### Data and measurements

Use a nontrivial unitary fusion category, $\mathcal D=\dim\mathcal C\ge2$, and the conventions of P1 for the central labels, $d_z=\dim Fz$. Choose a symmetrically self-dual strand $u$ with a standard cup, $Y=u^2\supset1$ generating. Here $n$ counts pairs of strands. Use one of the following settings.

* **Row.** Fix a strictly positive face $F\in\operatorname{End}(uu)$ with $S_u(F)=F$ in [A24 §1](../../turned-strip.md) conventions. Let $T_{z,n}=A_F^{1/2} B_F A_F^{1/2}$ in puncture $z$, with the alternating layers on the two matchings. Set $L_{z,n}=\log T_{z,n}$. Use integer times for diagrams and real spectral powers for heat bounds. Put $\tau=1$.
* **Hamiltonian.** Take fixed bonds with [PR10 §1 (R)](../pressure.md) and its symmetric density $h_j=-B_j-(A_j+A_{j+1})/2$. Let $L_{z,n}=-S_{z,n}$ be the heat generator of this sum. Choose any one fixed $\tau>0$ in microscopic time units. Use all sufficiently large even rings. The row case does not imply these hypotheses on any particular choice such as a logarithm of the **face**.

In either case put
$$
 F_z(n,t)=\operatorname{Tr}\exp(t L_{z,n}),\quad G(n,t)=C F(n,t),
 \quad G_1(n,t)=\mathcal D^{-1}\sum_z d_z F_z(n,t),
$$
where $C$ is the rightward turn of [A52 §1](../../turned-ring.md) with the orientation of PR10. The letter $F$ for the face is separate from $F_z$ for the trace and from the forgetful functor. Use $\Lambda_n=\max\operatorname{spec} L_{1,n}$, $D_{z,n}=n(\Lambda_n-L_{z,n})$, $Z_{z,n}(s)=\operatorname{Tr}e^{-sD_{z,n}}$ and $W_n(s)=\sum_z d_z Z_{z,n}(s)$.

Fix an integer $B_0\ge1$ and put $\beta=\tau B_0$. For $a=1,2$ compare the unshifted rectangles
$$
 X_a(n)=G_1(n,a\beta n),\qquad
 Y_a(n)=F_1(a B_0 n,\tau n),\qquad
 p_U(n)=\frac{U_2(n)}{\mathcal D U_1(n)^2}
                  \quad (U=X,Y).                                  \tag{21}
$$
In the row case $X_a=Y_a$ exactly. The $X$ ratio is $W_n(2\beta)/W_n(\beta)^2$. The $Y$ ratio is the transverse weighted purity on circumference $B_0 n$ at microscopic time $\tau n$.

### Finite seed and estimates to be supplied at all scales

Fix an even integer $N$ sufficiently large for the finite reflection and size conventions. In the Hamiltonian case take $N\ge2s_0+4$ where $Y^{s_0}$ contains every simple. Denote the sampled rays by
$$
       n=2^k r,\qquad k\ge0,\qquad N\le r<2N,\quad r\text{ even}.     \tag{22}
$$
Use all these rays for $X$. For $Y$ it suffices to use the single ray $r=N$. In the row case no separate $Y$ measurements are required.

1. **Finite seed.** On each required base $r$ evaluate the indicated $p_U(r)$. Supply uniform lower budgets $p_*,s_*>1/2$ for the $X,Y$ ratios after errors. In the row setting one may take $s_*=p_*$.
2. **Every doubling on the indicated rays.** Supply $\epsilon_U(n)\ge0$ such that
$$
 \log U_2(2n)-\log U_2(n)
          \ge 2\big(\log U_1(2n)-\log U_1(n)\big)-\epsilon_U(n).    \tag{23}
$$
Require $p_X(r)\exp(-\sum_{k\ge0}\epsilon_X(2^k r))\ge p_*$ on each base and the corresponding $Y$ bound $\ge s_*$. An analytic upper bound on the sum suffices. For example $\epsilon_U(n)\le A_0 n^{-\delta_0}$ costs at most $A_0 r^{-\delta_0}/(1-2^{-\delta_0})$ along that ray.
3. **Area control in the row case.** On every sampled $X$ doubling require a uniform upper bound
$$
                       4\log X_1(n)-\log X_1(2n)\le H_0               \tag{24}
$$
with $H_0\ge0$. Use $K=(H_0/3+\log\mathcal D)/\beta$ in this case. In the Hamiltonian case take $K=2\pi^2\|A\|$ with $A$ the centred internal heat bond of (R). No (24) is needed there.
4. **Resolution of the finite seed.** Use constants in items 1–3 such that
$$
                        \log(2p_*)>14\beta K/N.                       \tag{25}
$$

The dimension coefficient and the **same area factor** at the two heights matter. An arbitrary scalar per rectangle can always change the test. The uniform upper bound (24) is a second test on one shape, invariant under one fixed rescaling of the microscopic face.

### Output P6

On **all sufficiently large even $n$**, there are $f\in\mathbb R$, $g,c,C'>0$ independent of size with
$$
 \begin{split}
   c/n&\le\Lambda_n-n f\le C'/n,\\
   D_n&\ge g(1-|\Omega_n\rangle\langle\Omega_n|),\qquad
        \log\operatorname{Tr}e^{-s D_n}\le C'/s\qquad(0<s\le1),\\
   g&\le \min\operatorname{spec}D_{z,n}\le C'\qquad(z\ne1).
 \end{split}                                                       \tag{26}
$$
The joint ground is a unit line. In particular every nonunit bottom in unscaled deficits is of order $1/n$. This fixes the exponent $z_{\rm dyn}=1$ for any common time rescaling that keeps such a bottom bounded above and separated from zero. It gives no dispersion relation or single speed. For the Hamiltonian the same conclusions **except the upper bounds on nonunit bottoms** follow from $X$ alone, with (II) in either Hamiltonian version.

**⟨1⟩1.** At the stated integer times in the row setting, and all positive times in the Hamiltonian setting, both trace vectors are nonnegative, the joint top is attained in the unit puncture, and for large even $m\le n$,
$$
 G_1(n,t)\le G_1(m,t)^{n/m}.                                        \tag{27}
$$
Both $\log G_1(n,t)$ at fixed $t$ and $\Lambda_n$ are convex on the even size lattice. In the row setting $G_z(n,t)=F_z(t,n)$ for integer $t\ge3$ in the matching orientation.

> **⟨2⟩1.** For the row, the geometry of [A97 §2 step 2](../../square-detector.md) applies to $F$.
>
> **Proof.** Cyclicity replaces the sandwich inside a trace of integer powers by successive alternating layers. In the checkerboard of periods $(2n,2t)$ the quarter turn interchanges the periods and fixes every coupon by $S_u(F)=F$. The standard symmetric cups identify the reversed legs. Apply A52 §1 with these labels and cuts. Any change of starting matching inside the trace is cyclic. Thus $G_1(n,t)$ is a sum of $n$th powers of eigenvalues of the positive unit row of circumference $t$. Both directions have nonzero positive unit traces. The unit-row formulas of [A60 §1](../../cup-pressure.md) bound $d_z F_z(n,t)\le \mathcal D^2 F_1(n,t)$ by applying the two readings, so taking $t$th roots gives the asserted top.
>
> **⟨2⟩2.** In the Hamiltonian setting $G_1(n,t)$ is a limit of sums of $n$th powers of absolute eigenvalues of the same transverse unit matrix at fixed time and mesh, for all even sizes.
>
> **Proof.** Apply PR10 T-A steps 1–4 at fixed $t$. Those steps also give nonnegativity in the two readings and the joint top. In particular the matrix can have negative eigenvalues before taking even powers.
>
> **⟨2⟩QED.** For either list of powers use monotonicity of the ordinary sequence norms for (27), and Cauchy–Schwarz at the adjacent even exponents for log convexity. Pass to the fixed-size mesh limit when necessary. Next take $t\to\infty$ at fixed sizes in $t^{-1}\log G_1(n,t)$ for convexity of $\Lambda_n$.

**⟨1⟩2.** The limit $f=\lim \Lambda_n/n$ exists and $w_n=\Lambda_n-n f\ge0$. In the Hamiltonian case $w_n\le K/n$ eventually, including $n\ge N$ in (22) under the stated sizing. In the row case that upper estimate holds at every sampled size.

> **⟨2⟩1.** In the Hamiltonian case apply PR10 T-B and its sine-profile comparison.
>
> **Proof.** More explicitly, compare $n$ to a larger even ring using support length $k=n-s_0$ in T-B step 4, as in [PR67 §2 step 1](../thermal-preparation.md). The common supported word is faithful in the unit copies by the chosen complement. The quotient of the sum of squared adjacent differences of the square-root sine-squared profile by the sum of the profile is $4\sin^2(\pi/(2k))$. Thus $|\Lambda_n/n-f|\le2\|A\|\sin^2(\pi/(2k))\le K/n^2$ for $k\ge n/2$. Nonnegativity also follows by (27) at $n,2n$ after taking $t\to\infty$ and iterating.
>
> **⟨2⟩2.** In the row case [A98 §1](../../isotropic-scale.md) applies.
>
> **Proof.** Step 1 gives its turned unit identity at all integer sizes and heights at least three. If the least face eigenvalue is $a_0>0$, then $T_{1,n}\ge a_0^{2n}1$ by the two layer bounds. Thus the logarithmic lower bound of A98 holds. This gives existence of $f$ and nonnegativity of $w_n$.
>
> **⟨2⟩3.** In the row case at a sampled $m$ one has $\log X_1(m)\le\beta f m^2+H_0/3$.
>
> **Proof.** At every size,
> $$
>    \beta m\Lambda_m-\log\mathcal D
>     \le\log X_1(m)\le \beta m\Lambda_m+O(m).
> $$
> Use step 1 and the unit ground term for the first bound. For the second, the dimension of $\operatorname{Hom}(Fz,Y^m)$ is at most $d_z d_Y^m$ since each simple dimension is at least one, or by resolving $\overline{Fz}Y^m$. Thus $\log X_1(m)/m^2\to\beta f$. Iterate (24) forward after division by $4$, summing $H_0\sum_{j\ge1}4^{-j}=H_0/3$.
>
> **⟨2⟩QED.** The lower bound in ⟨2⟩3 gives the required $w_m\le K/m$ there. In both settings convexity in step 1 and $w_n/n\to0$ make $w_n$ nonincreasing on large even sizes, since any strictly positive slope would persist. Thus in the row case $w_n\le2K/n$ between successive sampled sizes by comparison with a preceding one within a factor two.

**⟨1⟩3.** All sufficiently large even $n$ have
$$
                 W_n(\beta)\le M_0:=e^{14\beta K/N}/p_*<2 .           \tag{28}
$$

> **⟨2⟩1.** On the sampled rays $W_m(\beta)\le 1/p_*$.
>
> **Proof.** In (23) subtract twice the increment of the first logarithm. Telescope and use item 2 to get $p_X(m)\ge p_*$. Every Boltzmann eigenvalue after ground subtraction is at most one by step 1. Thus $W_m(2\beta)\le W_m(\beta)$ and the bound follows.
>
> **⟨2⟩2.** For any sufficiently large even $n$ choose $m=2^k r\le n$ with $k\ge1$ in (22), $n/m\le1+2/N$. Then
> $$
>                 (n/m)\Lambda_m-\Lambda_n\le7K(n-m)/m^2 .
> $$
>
> **Proof.** Take $k$ so $n/2^k\in[N,2N)$ and round this quotient down to an even $r$. Both $m$ and $m/2$ are sampled. The secant of $w$ between $m/2$ and $m$ is at least $-6K/m^2$ by step 2. Bound $w_m-w_n$ by convexity using this secant. Add $(n/m-1)w_m$.
>
> **⟨2⟩QED.** Take $t=\beta m$ in (27). By monotonicity of the subtracted heat in its time,
> $$
> W_n(\beta)\le\mathcal D\left(W_m(\beta)/\mathcal D\right)^{n/m}
>               \exp\big(t((n/m)\Lambda_m-\Lambda_n)\big).
> $$
> Use $W_m(\beta)<2\le\mathcal D$, ⟨2⟩2 and (25).

**⟨1⟩4.** The joint gap and heat bounds in (26) hold.

> **⟨2⟩1.** A unit ground term of weight one is present. Every remaining joint eigenvalue $E$ satisfies $e^{-\beta E}\le M_0-1<1$.
>
> **Proof.** Use (28) and all weights $d_z\ge1$. This gives the simple line and a uniform positive lower bound.
>
> **⟨2⟩2.** For $s<\beta$ with $sn$ sufficiently large use $t=sn$ for the Hamiltonian and $t=\lfloor sn\rfloor$ for the row. Let $l$ be the largest even integer $\le t/\beta$.
>
> **Proof.** Then $l\le n$, $\beta\le t/l\le2\beta$, and $n/l\le4\beta/s$ once $sn$ is sufficiently large. Step 2 and (28) give $e^{-t f l}G_1(l,t)\le e^{4\beta K}M_0/\mathcal D$. Apply (27), with the bulk factors cancelling exactly. Since $w_n\ge0$, this bounds $W_n(s)$ by $\mathcal D\exp(C_1 n/l)$ for a fixed positive $C_1$.
>
> **⟨2⟩QED.** For bounded $sn$ use the dimension bound of step 2 and $n=O(1/s)$. For $s\ge\beta$ use (28). The ordinary joint trace is at most $W_n(s)$.

**⟨1⟩5.** The lower Casimir bound in (26) holds.

**Proof.** Choose a fixed integer $k$ so large that $(1+(M_0-1)^k)^2<\mathcal D$. By step 4, $W_n(k\beta)\le1+(M_0-1)^k$ by bounding each excited term at the extra time. Apply (27) to $n,2n$ at $t=k\beta n$, keeping only the unit ground on the larger ring. Thus
$$
          e^{t(2\Lambda_n-\Lambda_{2n})}
             \ge \mathcal D/W_n(k\beta)^2 > 1
$$
with a fixed strict margin. Since $w_{2n}\ge0$, this proves the lower bound.

**⟨1⟩6.** The single $Y$ ray supplies upper bounds on every charged bottom on the whole schedule.

> **⟨2⟩1.** For any sufficiently large target even $l$ take $m=2^k N$ so that $B_0 m\le l<2 B_0 m$. At time $t=\tau m$ the sum of turned nonunit traces obeys
> $$
>                   \sum_{z\ne1}d_z G_z(l,t)
>                         \le \eta G_1(l,t),\quad \eta=s_*^{-1}-1<1. \tag{29}
> $$
>
> **Proof.** Telescope (23) on the $Y$ ray to obtain $p_Y(m)\ge s_*$. In the turned reading at this $t$, use the lists of absolute eigenvalues in all sectors to power $B_0m$ from step 1. Before a Hamiltonian mesh limit these lists exist with maximal value in the unit sector by PR10 T-A step 4. In the row setting this follows from step 1. The purity at these powers is the weighted sum of their squares divided by the square of their weighted sum, by the inverse unit row of A60 §1. It is $p_Y(m)$, or tends to it in the mesh limit. Divide the list by a maximal unit entry, so the sum of squares is at most the sum. Therefore the sum excluding this one entry is at most the reciprocal purity minus one. For exponent $l/(B_0m)\ge1$ each normalized entry decreases or stays constant. Keep the same unit entry and pass to the fixed-size mesh limit if applicable. This gives (29).
>
> **⟨2⟩2.** For $s_l=t/l\in(\tau/(2B_0),\tau/B_0]$,
> $$
>                    Z_{z,l}(s_l)\ge d_z(1-\eta)/(1+\eta).
> $$
>
> **Proof.** Apply the first bound of PR3 M3 using (29) and the inverse turn entry bound of [A78 §1](../../present-dimensions.md) as in PR10 T-A. The common normalization cancels, and $Z_{1,l}(s_l)\ge1$. Only the finite ratio inequality is being used here, allowing $s_l$ to vary.
>
> **⟨2⟩QED.** The upper bound $Z_{z,l}(s_l)\le e^{-s_l\min D_{z,l}/2}\operatorname{Tr}e^{-s_l D_l/2}$ and step 4 give the required uniform bound. An empty sector would already contradict ⟨2⟩2.

**⟨1⟩QED.** Combine steps 2, 4–6. Step 6 is the only use of the $Y$ ray. For the Hamiltonian PR10 T-B supplies (II) for the actual symmetric density. No logarithm of a row has been asserted to be local.

### What the increments require of a proposed blocking

**Inputs.** In P6 suppose a proposed scale change of the actual cylinders gives, on each required ray, a common number $b_{U,n}$ for the two heights of a reading, with
$$
 \log U_1(2n)\le\log U_1(n)+b_{U,n}+e_{U,n},\qquad
 \log U_2(2n)\ge\log U_2(n)+2b_{U,n}-e'_{U,n},                     \tag{30}
$$
where $e,e'\ge0$. The two readings may have different numbers. In the row case still require (24), or a lower bound $\log X_1(2n)\ge4\log X_1(n)-H_0$ from the actual rule, which is exactly (24).

**Output P6a.** In (23) one can take $\epsilon_U(n)=2e_{U,n}+e'_{U,n}$. A comparison to a row also works as follows. Suppose the row has ratios $p_X(n)\ge p_0>1/2$ at the sampled sizes. For a fixed microscopic Hamiltonian write $U_a^h$ for either actual reading (21) with its own $\tau$. If
$$
 \log U_1^h(n)\le \log X_1^{\rm row}(n)+c_{U,n}+d_{U,n},\qquad
 \log U_2^h(n)\ge \log X_2^{\rm row}(n)+2c_{U,n}-d'_{U,n},           \tag{31}
$$
then the Hamiltonian ratios on these samples are at least $p_0 e^{-2d_{U,n}-d'_{U,n}}$. Uniform lower bounds from this formula can replace items 1–2 for the Hamiltonian if they satisfy the same strict requirements. No summation of the comparison errors in (31) is necessary. For $Y$ only the indicated one ray matters.

**⟨1⟩QED.** Subtract twice the first inequality from the second in (30), then separately in (31). The common numbers cancel. The P6 proof uses the increments and base measurements only through the lower bounds on sampled purities. A scalar allowed to depend freely on $a$ would destroy this deduction.

**Scope of the reduction.** Formula (23) is exactly a one-sided drift estimate for a purity, not an automatic consequence of positivity. The reduction buys the extension from finitely many dyadic rays to the whole schedule, control of short times, a charged upper bound from one transverse ray, and the absence of a scale hypothesis on low unit levels. A proposed map must prove (30) with summable costs fitting the strict finite seed budget, or supply other bounds that give those sampled purities. The area estimate removes the uncontrolled leading scale of the row. P6 has no implicit velocity matching between a row and a Hamiltonian. For $F=e^{tT}$ the local sum $\sum T_j$ generates a different finite-step operator from the sandwich in the row setting in general. The time-mesh comparison of PR10 takes the mesh limit at each fixed size and time. It gives no estimate like (31) for a fixed finite step.

## 7. A single sparse ray for preparation

We now specialize to the **fixed Hamiltonian**. One stronger scalar margin suffices to rule out a hidden component. There is also a test using only two separated windows when that margin is too strong.

**Inputs.** Use the Hamiltonian setting of P6 with just its $X$ tests. More generally, use fixed (R) with the symmetric density, all large even sizes, a uniform joint gap and the $O(1/s)$ log heat bound. Thus $a_l=l(\Lambda_l-fl)$ satisfies $0\le a_l\le K$ at late sizes by P6 steps 1–2. Let $\mathcal R$ be any increasing sequence of multiples of four with consecutive ratios bounded by a fixed $R_0$. Write $E_{2,l}$ for the second scaled energy in the **unit** copy. For a state on that copy write $\omega_{l,b}$ for normalized heat at scaled inverse temperature $b>0$, and $\omega_{l,\infty}$ for the vacuum. Use a fixed pair of separated open windows $I,J$ of positive lengths both strictly inside a common arc of length less than $1/10$.

**Output P7.** If (I) fails, the following both hold.

* For any fixed $b>0$ there is a subsequence in $\mathcal R$ and effects $A_l,B_l$ supported in $I,J$ such that
$$
     \omega_{l,b}(A_l)\to p\in(0,1),\qquad
     \omega_{l,b}(A_l(1-B_l)+(1-A_l)B_l)\to0.                        \tag{32}
$$
* There is a unit excitation at or below the actual bulk threshold in the sense
$$
             \liminf_{l\in\mathcal R,\ l\to\infty}(E_{2,l}-a_l)\le0. \tag{33}
$$

In particular excluding (32) along one dyadic ray suffices for (I) on all large even rings. The same holds for a strict positive margin in the reverse direction of (33). The pressure bound used here depends on the **actual** $a_l$, even if it is much smaller than the universal upper bound based on $\|A\|$. This uses the shortening mechanism of [PR67 §2](../thermal-preparation.md) with a varying target length restricted to the prescribed sparse ray.

**⟨1⟩1.** If (I) fails there are source sizes $M\to\infty$ and a limiting unit heat space with two nonzero complementary stationary projections $P_1,P_2$ implementable by positive contractive words in every fixed open arc. Let $e_i$ be the lowest energy on the range of $P_i$, finite.

**Proof.** The joint gap and log heat bound give (U) of [PR48 §2](../neutral-tests.md) at a sufficiently large fixed temperature parameter by suppressing the excitations at additional time. Use [PR12 B1 step 1](../shared.md) with the hypotheses checked in PR48 §3 step 1, as in PR67 §2 step 2. This uses the full even schedule, including $20n$, before testing the sparse ray. The implementing projections act on the unit heat extraction. The limiting spectrum is discrete with finite multiplicities by heat growth.

**⟨1⟩2.** Fix $0<\delta<1/2$. Choose $l\in\mathcal R$ to be the largest size at most $\delta M$. On a further extraction $l/M\to x\in[\delta/R_0,\delta]$. For any fixed $y>0$ put $T=y l$ and
$$
       f_j(D)=e^{-T f j}\operatorname{Tr}_{1,j}(e^{T L_{1,j}}D).
$$
For positive contractive words $D$ in a common chart supported in at most $l/10$ consecutive cells with clearance, the comparisons
$$
       f_M(D)^2\le f_l(D) f_{2M-l}(1),\qquad
       f_l(D)\le C_y f_M(D)^c                                        \tag{34}
$$
hold for late sizes with $c>0$, $C_y<\infty$ independent of the word. In this display $D$ denotes an insertion.

> **⟨2⟩1.** All empty traces at sizes $l/2,l,M,2M-l$ are bounded at this fixed $y$.
>
> **Proof.** The selection gives the stated compact range of ratios by the bound on consecutive sizes. Each empty trace is $e^{(T/j)a_j}Z_{1,j}(T/j)$, with $T/j$ in a compact positive interval eventually. Use the heat bound and $0\le a_j\le K$.
>
> **⟨2⟩2.** The first comparison of (34) follows by reflecting a band of $k=l/2$ columns.
>
> **Proof.** Use [PR11 W1 step 2](../windows.md) at this fixed-size mesh and time. Only (R) and the finite turn are used to construct the matrices. Sum the traces against $d_w/\mathcal D$ to obtain the original unit sector. Hilbert–Schmidt Cauchy–Schwarz against the $M-k$ empty columns gives the product of the empty trace of length $2M-2k$ and the reflected marked trace of length $2k$ in the mesh limit. The second insertion is a commuting reflected contraction, so the latter trace is at most $f_l(D)$. This proves the first inequality.
>
> **⟨2⟩QED.** For the other direction use PR11 W1 step 3 with shorter size $l$, longer size $M$ and the same even $k$. The exponents of the empty powers are even. The interpolation exponent $(l-k)/(M-2k)$ tends to $x/(2(1-x))\in(0,1)$. Applying Hölder also to the weights gives the bounded empty factors of ⟨2⟩1 and a reflected insertion in the longer ring bounded by $f_M(D)$ as in ⟨2⟩2. Choose $0<c<x/(4(1-x))$. This proves (34). All mesh limits precede size limits.

**⟨1⟩3.** Choose two implementations of $P_1$ on the source ring, both with adjoint convergence. They can be placed so that the same words $A_l,B_l$ on the target fit in $I,J$, and all the insertions needed below fit in the chart of step 2.

**Proof.** Choose a common origin inside the chart and use inner portions of $I,J$ scaled by $x$ on the source. The ratio tends to $x$ and all clearances are fixed and positive in the corresponding angles. Take $1-A_l$ for the implementation of $P_2$ in the first window. Integer rounding is absorbed by the clearances. Identity padding joins the two supports inside a word of length less than $l/10$.

**⟨1⟩4.** For each fixed $y>0$, with $A_{1,l}=A_l$, $A_{2,l}=1-A_l$, one has
$$
  \liminf f_l(A_{i,l})\ge
   \frac{\exp[-y x(2e_i+K/(2-x))]}{H(y x/(2-x))}>0 ,              \tag{35}
$$
where $H(t)=\exp(C_2\max(1,1/t))$ for a common heat constant $C_2$. The disagreement in (32) has $f_l$ tending to zero.

**Proof.** At the source $T/M\to yx$. The ordered heat and implementations give the limiting ground-normalized marked traces $\operatorname{Tr}(e^{-yxD^{\rm lim}}P_i)\ge e^{-yxe_i}$. The comparison at varying times follows first on finitely many energy coordinates and then by the uniform half-time tails. The bulk factor is at least one since $a_M\ge0$. Bound $f_{2M-l}(1)$ by the heat bound $H$ and $a_{2M-l}\le K$ and apply (34). For the disagreement, the two positive contractions commute on disjoint segments. The disagreement is an effect and its source implementation is $2P_1-2P_1^2=0$. Apply the second part of (34). Taking $y=b$ and using step 2 with $f_l(1)\ge1$ gives (32) after subselection.

**⟨1⟩5.** After a further selection one of the two first-window effects, say $A_{i,l}$, has vacuum probability tending to zero.

**Proof.** The vacuum disagreement tends to zero since it is bounded by the unnormalized disagreement at $y=b$ after removal of the bulk factor. If the limiting probability were in $(0,1)$, the fixed positive separation and the unit gap would contradict PR67 §4, the vacuum covariance estimate for general effects. Pass to a convergent subsequence of probabilities and take the vanishing choice. This single choice works at every fixed $y$ in (35).

**⟨1⟩6.** If (33) fails, then for some $d>0$ one has $E_{2,l}-a_l\ge d$ eventually on the prescribed sequence. In that case $\limsup f_l(A_{i,l})\le e^K H(1)e^{-(y-1)d}$ for all fixed $y\ge1$.

**Proof.** The vacuum contribution vanishes in the limit for fixed $y$ by step 5 and $a_l\le K$. For every other term, keep time one to sum the trace and pay at least $d$ per additional unit of time relative to the bulk.

**⟨1⟩QED.** Given such $d$, choose $\delta$ in step 2 small enough that $\delta(2\max_i e_i+K)<d$. The source energies were fixed before this choice. Since $x>0$, $H(yx/(2-x))$ remains bounded as $y\to\infty$. Sending $y$ to infinity along integers after the size limits contradicts (35) and step 6. This proves (33), and step 4 gives (32).

### An unmarked scalar substitute for the two-window test

**Inputs.** Keep P7, and use one dyadic ray $m=2^k r$ with $r$ divisible by four. For the Hamiltonian take either the weighted reading $U_a=X_a$ of (21), $d=\mathcal D$, or the additional unit reading $U_a=F_1(m,a\beta m)$, $d=1$. For the unit reading alone $\beta>0$ can be chosen afresh. Assume on that ray at all late doublings
$$
    4\log U_1(m)-\log U_1(2m)\le H_0,\qquad
    U_2(m)/(d U_1(m)^2)\ge p_0,\qquad
                    d e^{H_0/3}(1-p_0)<1 .                          \tag{36}
$$
The lower ratio can be supplied exactly as in P6 item 2 with $d$ in place of $\mathcal D$. For a weighted ray already used there, $p_0$ can be its propagated lower bound. For either reading this is an upper area estimate on the actual Hamiltonian cylinders, beyond the minimal $X$ requirements for (28). An estimate $0\le a_m\le K$ need not be sharp enough to verify (36).

**Output P7a.** Condition (36) gives (I) on the full even schedule. Thus for the fixed Hamiltonian, P6 with the $X$ tests alone and (36) gives **all of PR1 except (III)**. For the weighted choice the only required unmarked shapes are the two $X$ rectangles and their changes of scale. One does not need the $Y$ ray for this implication.

**⟨1⟩1.** On the selected ray the excited part of the unit trace relative to the bulk is at most $d e^{H_0/3}(1-p_0)$.

**Proof.** The proof of P6 step 2 / ⟨2⟩3 used only the top, the dimension bound, the bulk limit and the area estimate. It gives $e^{-\beta f m^2}U_1(m)\le e^{H_0/3}$. Put $Z=d e^{-\beta m\Lambda_m}U_1(m)$ and $p=U_2(m)/(d U_1(m)^2)$. The corresponding ground-normalized trace at twice the time is at most $Z$, so $p\le1/Z$. Since one unit ground is present, $Z-1\le Z(1-p)$. Multiply by $e^{\beta a_m}$ and retain the excited unit terms, using the positive weights.

**⟨1⟩QED.** One of these terms is $e^{-\beta(E_{2,m}-a_m)}$. Hence $E_{2,m}-a_m$ has a uniform positive lower bound on this ray, contradicting P7 (33) if (I) fails. The $X$ tests already supplied the joint gap, heat growth and (II). Apply PR59 §3 for survival. This proves P7a.

**Restriction.** The weighted choice forces *every* nonunit bottom above the bulk on that ray as well. This can unnecessarily exclude legitimate low charges. The unit choice avoids that restriction but can still exclude low unit primaries. No converse to these sufficient tests is proved. The next test has no spectral threshold relative to the bulk.

## 8. Transport of a form on two separated windows

**Inputs.** Use P7 and one ray $m_j=2^j r$, $r$ divisible by four. Keep $b,I,J$ as in P7. Start with $r$ large enough that the two windows and both gaps contain every simple, by generation and padding. Use the actual unit heat $\omega_j=\omega_{m_j,b}$. Let $\mathcal V_j$ be the **real** Hilbert space of pairs $u=(X,Y)$ of self-adjoint word operators in the respective windows, each with mean zero in $\omega_j$, with squared norm and form
$$
     \|u\|_j^2=\omega_j(X^2+Y^2),\qquad
     Q_j(u)=\omega_j((X-Y)^2).                                      \tag{37}
$$
Finite heat is faithful on the represented algebra and the two-window tensor product is faithful by [PR51 §1 steps 1–2](../charged-order.md).

At **every** doubling suppose there is a contraction $A_j:\mathcal V_{j+1}\to\mathcal V_j$ for these norms and there are constants $c_0>0$, $0<r_j\le1$ with $\prod_{j\ge0}r_j>0$, such that the following real matrix inequality holds for all $u$:
$$
        Q_{j+1}(u)\ge r_j Q_j(A_j u)
                 +c_0\big(\|u\|_{j+1}^2-\|A_ju\|_j^2\big).          \tag{38}
$$
A block diagonal map from separate unital completely positive maps preserving the two marginals is a contraction by the Schwarz inequality. Contractivity also follows by compressing a positive $2$ by $2$ block with entries $1,X,X,X^2$ and using its Schur complement. General real contractions suffice. No isometry across rings or assertion about arbitrary products is made by (38). Both windows lie in one small chart and stay separated. The use of independent maps on them would not leave an unbridged cut between *touching* windows.

**Output P8.** The inequality (38) gives (I) at all large even sizes. Neither a uniform positive lower bound for $Q_0$ across possible base sizes nor an absolute error budget derived from that lower bound is needed. The infimum of $Q_0$ on its unit sphere is strictly positive by the finite setting alone.

**⟨1⟩1.** If $Q_0(X,Y)=0$, then $X=Y=0$.

**Proof.** Faithfulness gives $X\otimes1=1\otimes Y$ in the two-window product algebra. Slicing by any state on the second factor makes $X$ scalar, then $Y$ the same scalar. Centring removes it.

**⟨1⟩2.** There is $g_0>0$ with $Q_j(u)\ge g_0\|u\|_j^2$ for all $j$.

**Proof.** Take any finite positive lower bound on the base sphere, available by step 1 and compactness, with an arbitrary positive choice on the empty sphere. Take its minimum with $c_0$ and multiply by the infinite product of $r_j$. Induct first with the partial products. The discarded part of the squared norm costs at least the new lower coefficient because $c_0$ is at least that coefficient. This gives the stated uniform bound.

**⟨1⟩QED.** For commuting effects $A,B$ the disagreement is
$$
       (A-B)^2+A(1-A)+B(1-B).
$$
If (32) held, all three nonnegative expectations would vanish in the limit. The two means converge to the same $p\in(0,1)$, by the first term. Thus the centred pair has squared norm tending to $2p(1-p)>0$ but its $Q$ tends to zero, contradicting step 2. Use P7.

**How to test a proposed map.** Choose any prescribed contractions, for example induced by interval maps on the full word spaces. Form the two finite Gram matrices (37) and the matrix of the difference in (38). Verify positivity at the fixed $c_0$ and $r_j$ or find a negative direction. There is real work in the discarded-variance term. The zero map would simply demand the uniform bound one is trying to prove. Without the term the zero map always works. Nothing here proves (38) for a specific interaction. This sufficient condition can detect rare, very strongly correlated fluctuations even when the binary test (32) would ignore their vanishing probability.

## 9. Passing a local identity between different sizes

The remaining test is (III). In the reflected setting, pressure and the response at only a sparse set of sizes suffice. We first give the estimate needed for unbounded fields.

**Inputs.** Use the Hamiltonian setting of P7, including the full even schedule. Let $n,M$ be even sizes tending to infinity with $\rho=n/M\in[1/4,1/2]$. Work only on the unit spaces in this section. Put $H_l=D_{1,l}/v$ with any fixed $v>0$. Use $\mathcal P_l(K)=1_{[0,K]}(H_l)$ and real time $\alpha_t^l=\operatorname{Ad}e^{itH_l}$. Use $a_l=l(\Lambda_l-fl)$ and write
$$
 E_l(g)=\frac1v\sum_{k\in\mathbb Z}\widehat g_k E_{k,l}
      =\frac l v\left(\sum_j g(j/l)h_j+\Lambda_l\widehat g_0\right),
 \qquad \mathcal T_l(g,w)=\int w(t)\alpha_t^l(E_l(g))\,dt,            \tag{39}
$$
with $E_{k,l}$ from PR1 and smooth circle profiles $g$, smooth compactly supported time kernels $w$. The plus sign in the local expression comes from $e_l=-\Lambda_l$. The zero mode is exactly $H_l$ under this convention. In a common chart take a centre at a cell gap with coordinate zero on both rings, allowing signed spatial coordinates. For a profile supported in an inner short interval around it write $g^\rho(x)=g(x/\rho)$, using zero outside the scaled support, and $w^\rho(t)=w(t/\rho)/\rho$.

Allow fixed finite sums and products of (39), scalar identities with uniformly bounded coefficients, and extra finite time smearings or translations of the resulting expressions. Profiles and kernels may vary in compact sets for the smooth topology. Suppose the total propagation collars of the expressions fit with clearance in a common word of length at most $n/10$ at both sizes, using [L83 §2](../../local-time-limit.md). For example take a fixed support interval of length below $1/40$ at the smaller size and all times sufficiently small, with the finite number of factors fixed.

**Output P9.** Matching the same local operator from the $n$ ring on the $M$ ring is given by the substitutions
$$
  \mathcal T_n(g,w)\quad\longleftrightarrow\quad
   \rho\mathcal T_M(g^\rho,w^\rho)
        + b_{n,M}\widehat g_0\int w,\qquad
   b_{n,M}=\frac{a_n-\rho^2a_M}{v} .                                \tag{40}
$$
An outer time $t$ becomes $\rho t$, with the same change of variables for an outer kernel. If the matched expression $A_M$ tends to zero in full output norm on every fixed energy band, then the original $A_n$ tends to zero in that same sense on every fixed energy band. This is a one-direction assertion. It does not identify the two vacua.

**⟨1⟩1.** For $j,k\ge0$ use unit-width energy projections $P_j=1_{[j,j+1)}(H_l)$. Uniformly for the profiles and kernels in the inputs, for every integer $d\ge0$,
$$
   \|P_j\mathcal T_l(g,w)P_k\|\le C_d(1+j+k)^2(1+|j-k|)^{-d}.          \tag{41}
$$

**Proof.** PR10 T-B gives (II). Sum the individual mode bounds against the rapidly decreasing Fourier coefficients of $g$. In the time integral on this pair of bands remove the scalar $e^{it(j-k)}$ from the integrand. The remaining matrix is propagated by $H_l-j$ on the left and $H_l-k$ on the right, of norms at most one on the indicated projections. Every fixed derivative in $t$ of that integrand is bounded by the same polynomial in $j+k$ times kernel seminorms, without a rank cost. Integrate by parts $d$ times for $j\ne k$ and use the direct bound near the diagonal.

**⟨1⟩2.** Finite products of these operators, their adjoints and extra bounded-time translations or integrals have uniformly bounded output in every fixed power of $1+H_l$ on each bounded band. On an ordered extraction with entry limits of all energy modes, the products converge in full output on fixed retained coordinates if the data converge smoothly and the scalar coefficients converge. The same is true with these graph weights.

> **⟨2⟩1.** For every integer $p\ge0$ one has
> $$
> \|(1+H_l)^p\mathcal T_l(g,w)\xi\|\le C_p\|(1+H_l)^{p+2}\xi\|.
> $$
>
> **Proof.** Insert the two energy weights in (41) and use $(1+j)/(1+k)\le1+|j-k|$. Take $d>p+4$. The scalar matrix of norm bounds is dominated by convolution on the band indices with a fixed summable kernel. Its norm on the square sum is bounded by that kernel's sum by the triangle inequality for shifted sequences. Translations preserve the weights. Adjoint smearings have conjugate data.
>
> **⟨2⟩QED.** Iterate ⟨2⟩1 for any fixed product. To prove convergence, truncate intermediate and output energies successively at regular cutoffs. Tails tend uniformly to zero by the same bounds with one higher graph power, allowing two more powers for each later untruncated factor. At fixed cutoffs the heat bounds give stabilized finite ranks and entry convergence follows from the individual modes, (II), smooth profiles and time integration. Take the cutoffs to infinity after size. This also proves convergence for extra time integrals by bounded convergence on fixed finite coordinates.

**⟨1⟩3.** The operators on the two sides can be replaced by one and the same word up to errors smaller in norm than any inverse power of the smaller size.

**Proof.** On the chosen chart $g(j/n)=g^\rho(j/M)$ and $\widehat {g^\rho}_0=\rho\widehat g_0$. Subtract $\rho E_M(g^\rho)$ from $E_n(g)$ as formal local words and use $n\Lambda_n-\rho^2 M\Lambda_M=a_n-\rho^2a_M$. This gives the scalar in (40). The generators of the two restricted evolutions at $t$ and $\rho t$ agree up to a scalar at identical microscopic supports. Restricted evolutions are calculated in the abstract local algebra before evaluating on either ring. L83 §2 replaces each actual evolution by the restricted one with exponentially small error for sufficiently small times and the strict clearance. The norm of one unsmoothed smearing costs $O(l^2)$ and the bounds on any fixed finite product are polynomial, so the replacement errors remain smaller than any inverse power. For nested time integrals combine the actual translates first by the group and multiplication laws. This proves (40) and the common word assertion.

**⟨1⟩4.** For any common word effect $B$ with this support, vanishing of its normalized source expectation at time $T=y n$ implies vanishing of the normalized target expectation at the same microscopic time.

**Proof.** Use the second comparison of (34) with $l=n$. For even $n$ not divisible by four, pad to $k=2\lfloor n/4\rfloor$ columns in PR11 W1 step 3. The empty powers $n-k,M-2k$ are even, and $2k=n$ or $n-2$. All required lengths have ratios to $n$ bounded above and below. The exponent $(n-k)/(M-2k)$ is bounded strictly between zero and one uniformly at the stated size ratios. The proof of (34) therefore applies with constants independent of both sizes. Passing between the bulk and normalized states costs bounded factors by the heat bounds and $0\le a_l\le K$ with $K$ here the pressure constant.

**⟨1⟩QED.** Let $A$ be the common word of step 3 and $Z=A^*A$. Apply step 4 to the effect $B=Z/(1+Z)$. Its source thermal expectation tends to zero by the input, $B\le Z$, boundedness of $B$ and the heat tails, since $T/M$ is in a fixed positive interval. On the target, vanishing thermal expectation at $T/n=y$ gives $\langle \xi,B\xi\rangle\to0$ uniformly on each bounded band. For instance on $\mathcal P_n(L)$ the normalized heat dominates that projection times $e^{-yv L}/Z_{1,n}(y)$. By spectral Cauchy–Schwarz,
$$
       \|A\xi\|^4\le \langle\xi,B\xi\rangle
                     \big(\|A\xi\|^2+\|A^*A\xi\|^2\big).
$$
The second factor is bounded there by steps 2–3 even for the common word, since the finite raw operator norms grow at most polynomially. Thus the output vanishes. Undo the word replacement. This proof uses neither operator-norm convergence of the unbounded fields on the full space nor a convergence assumption on their microscopic products.

## 10. From one doubling sequence to the full wave test

**Inputs.** Take the fixed Hamiltonian of P9. Assume also (I). These hypotheses are available, for example, under the $X$ tests of P6 and either P7a or P8. Fix an even $r$. Assume just on the sequence $m=r2^j$ that (III) holds at one speed $v>0$. This is an extra hypothesis on the selected sums. A sufficient local recursion for measuring it is given in §11.

For a large even $n$ choose the dyadic $m$ with $m\le n<2m$. Define
$$
   I_m(n)=\frac{4m^2-n^2}{3m^2}\,m\Lambda_m
      +\frac{n^2-m^2}{3m^2}\,2m\Lambda_{2m}.                         \tag{42}
$$
This interpolates $l\Lambda_l$ affinely in $l^2$. Thus the bulk $fl^2$ cancels in $I_m(n)-n\Lambda_n$.

**Output P10.** For every fixed $a,t>0$ and every fixed integer $k\ne0$ on **all** large even sizes,
$$
       \|(e^{-tD_n}-e^{-tv|k|}) e^{-aD_n} E_{k,n}\Omega_n\|\to0.
                                                                       \tag{43}
$$
For the two first modes there is the more precise relation
$$
  \frac{e^{2av}}{v^2}\sum_{k=\pm1}\|e^{-aD_n} E_{k,n}\Omega_n\|^2
       -\frac{2}{v}\big(I_m(n)-n\Lambda_n\big)\ \longrightarrow\ 0 .  \tag{44}
$$
Consequently (III) on the full schedule at that speed is equivalent to the one-sided pressure condition
$$
                 \liminf_{n\to\infty,\ n\ {\rm even}}
                           (n\Lambda_n-I_m(n))\ \ge0 .              \tag{45}
$$
The opposite one-sided condition is already forced by (44). In particular $a_l=l(\Lambda_l-fl)$ converging to a constant on the even schedule suffices. No convergence of $a_l$ is assumed in (43)–(44).

**⟨1⟩1.** On an arbitrary sequence of these $n$ there is a joint further extraction at $l=n,m,2m,M=4m$ with $a_l$ and all $l/M$ convergent, and with limiting energy modes on each unit finite-energy span in the sense of entries. At the $M$ sizes the limiting modes obey the stress laws of [PR4 Q1–Q4](../wave.md) at energy $H=D/v$.

**Proof.** The joint gap, heat growth and preparation supply PR59 §3, PR2 V4–V5 and the nontriviality inputs of PR4. PR10 T-B supplies (II) on every size. Use ordered coordinates, diagonal extraction by (II), and the pressure bounds of P6 step 2. At $M$ the assumed (III) gives the two PR4 Q1 tests with time multiplied by $v$ and energy modes divided by $v$. PR4 is applied there on the full joint extraction, then restricted to the unit space. No other size uses the wave conclusion of PR4 before transport.

**⟨1⟩2.** On the three smaller sizes $l=n,m,2m$ every limiting mode of index $k$ has only energy transfers $\pm k$ for the Hamiltonian $H$.

> **⟨2⟩1.** For a smooth profile $g$ of short support, real $u$ close to zero and a small smooth kernel $w$, the expression
> $$
>  (\alpha_u^l+\alpha_{-u}^l)\mathcal T_l(g,w)
>        -\mathcal T_l(g_u+g_{-u},w),\qquad
>               g_u(x)=g(x-u/(2\pi)),                                 \tag{46}
> $$
> tends to zero on every fixed unit band.
>
> **Proof.** Use P9 with $\rho=l/M$ and the chart small enough for all translations. The scalar in (40) cancels since the shifted integrals agree. Scaling $g_u$ gives $(g^\rho)_{\rho u}$ with no wrap at the chart ends. The source expression is $\rho$ times (46) at $M$ with scaled data. Its limit vanishes by the exact $\pm k$ transfers at $M$ and Fourier expansion. This implies full output convergence to zero on every fixed band by (41), P9 step 2 and a regular cutoff just above the band. The varying data converge smoothly after extraction. P9 QED applies.
>
> **⟨2⟩2.** This holds for every smooth $g$ when $u$ and the support of $w$ are sufficiently small.
>
> **Proof.** Use a fixed finite smooth partition into profiles with short support and sum (46). For a chart centred away from the origin, recut by a nearest cell to the centre at $l$ and use a common origin on $M$. The translated profiles in the recut coordinates converge smoothly. Translation preserves the energy bands, so the estimate after undoing the recut holds in norm independently of any convergence of these shifts.
>
> **⟨2⟩QED.** Use $g(x)=e^{2\pi i k x}$. For a fixed limiting matrix entry at energy difference $d$, choose $w$ with transform nonzero at $d$ and sufficiently short support. The entry must vanish unless $\cos(du)=\cos(ku)$ for every sufficiently small $u$. This forces $d=\pm k$. The zero mode is $H$ by definition. This argument uses only the first wave comparison after transport.

**⟨1⟩3.** In each of the four limits write $E(g)$ for the limiting Fourier field of (39), with modes $E_k$ in the $H$ convention. These fields and their commutators with $H$ preserve smooth energy vectors. At the source $M$, put $\Gamma=(c_++c_-)/12$, the sum of the two PR4 Q4 charges divided by twelve on that extraction. With $\partial=(2\pi i)^{-1}d/dx$ and $p(g,h)=-(\partial^2 g)h+(\partial g)(\partial h)$ the source identity on the finite-energy span is
$$
 [[H,E(g)],E(h)]=E(p(g,h))
             -\Gamma\int_0^1 ((\partial^4-\partial^2)g)h\,dx .        \tag{47}
$$

> **⟨2⟩1.** For fixed $k$, $E_k$ has a bound by a fixed polynomial in $1+K+|k|$ on the band through $K$.
>
> **Proof.** By step 2 and the source transfer rule, its output stays below $K+|k|$. Apply (II) at that larger cutoff to finite lists of ordered entries. The discrete limit bands have finite ranks. On multiplication the next energy cutoff increases by at most the next absolute mode index. For a graph bound on arbitrary smooth vectors decompose into unit-width bands and sum by Cauchy–Schwarz with one extra power of $1+H$. Thus rapid Fourier decay suffices for smooth profiles, commutators and every fixed product on smooth energy vectors.
>
> **⟨2⟩2.** At $M$ the monomial coefficient of the left side in (47) is
> $$
>      [[H,E_k],E_j]=-k(k-j)E_{k+j}
>                      -\Gamma(k^4-k^2)1_{k+j=0}\,1 .
> $$
>
> **Proof.** By Q4, $E_k=L_k^++L_{-k}^-$ including $k=0$. The inner commutator is $-kL_k^++kL_{-k}^-$. Insert the two commuting Virasoro brackets.
>
> **⟨2⟩QED.** Sum using ⟨2⟩1. This gives (47) including the scalar and the zero-mode case.

**⟨1⟩4.** For a smaller size $l$ with ratio limit $\rho$ and limiting scalar $b=\lim b_{l,M}$ of (40), the corresponding identity in its own limit is
$$
    [[H,E(g)],E(h)]= E(p(g,h))
       -\Gamma\int (\partial^4 g)h
       +(\Gamma\rho^2+2b)\int(\partial^2 g)h .                       \tag{48}
$$
In this formula $\Gamma$ is from $M$. There is no assumption of a Virasoro representation on the target.

> **⟨2⟩1.** For a real even smooth time kernel $w$ of integral one supported near zero put $J_w g=\int w(t)g_t\,dt$. In any of these limits $\mathcal T(g,w)=E(J_wg)$ and $i\mathcal T(g,w')=[H,E(J_wg)]$.
>
> **Proof.** Use the two transfer possibilities in step 2 and evenness of $w$. Integration by parts with $\alpha_t=\operatorname{Ad}e^{itH}$ gives the second formula. Entry limits suffice by P9 step 2. In particular we need no convergence of unfiltered microscopic commutators.
>
> **⟨2⟩2.** For $g,h$ supported together in a short inner chart, (48) holds with $g,h$ replaced by $G=J_wg$, $J=J_wh$, and the whole identity averaged under $\alpha_s$ with any sufficiently short real even smooth unit-integral kernel $u(s)$.
>
> **Proof.** Use as a finite left side
> $$
>      \int u(s)\alpha_s^l\Big[ i\mathcal T_l(g,w'),\mathcal T_l(h,w)\Big]ds
> $$
> and as the first term on the right use $\mathcal T_l(p(G,J),u)$. The extra smearing on both sides is needed for full output estimates. Take the two scalar terms with the actual $\rho_l=l/M$, $b_{l,M}$ and fixed $\Gamma$. Under (40) the left side goes to the same expression at $M$ with scaled profiles and kernels times $\rho_l^3$. Indeed $(w')^{\rho_l}=\rho_l(w^{\rho_l})'$ and the second input's scalar commutes. The first term on the right goes to
> $$
>       \rho_l^3\mathcal T_M(p(G^{\rho_l},J^{\rho_l}),u^{\rho_l})
>                     + b_{l,M}\int p(G,J).
> $$
> Here $J_{w^{\rho_l}}g^{\rho_l}=G^{\rho_l}$ and the analogous statement for $h$ hold by substitution. The derivatives in $p$ cost $\rho_l^{-2}$. The added scalar is $-2 b_{l,M}\int(\partial^2 G)J$ by integration by parts. It cancels the $2b_{l,M}$ term in the transported right side. The fourth and second derivative integrals on scaling cost $\rho_l^{-3}$ and $\rho_l^{-1}$ respectively. Thus the remaining scalar is exactly $\rho_l^3$ times the scalar in (47) on the scaled profiles. In the source limit (47), ⟨2⟩1 and the outer average now make the difference zero. Full output convergence on all fixed bands follows by P9 step 2 for these products. Transport the difference by P9 QED, then take target entries using ⟨2⟩1.
>
> **⟨2⟩3.** For short supports in a common chart the unsmoothed identity follows, and it also holds for separated supports.
>
> **Proof.** Shrink first the outer kernel and then $w$ in ⟨2⟩2 **after** the size limits. Use step 3 / ⟨2⟩1 for the smooth-profile and graph convergence on finite-energy inputs. For separated supports use sufficiently small times so that the two restricted evolutions are supported in disjoint enlargements. The commutator of the finite time smearings tends to zero in norm by the exponential locality error of P9 step 3 with polynomial costs. The scalar and local terms on the right vanish for disjoint supports. Pass to the limits and then shrink the kernels.
>
> **⟨2⟩QED.** Partition $g,h$ into a fixed finite number of short profiles, chosen so every pair with touching closures fits in a short chart with room for the collars. Use ⟨2⟩3 and bilinearity. The common recuts are justified as in step 2 / ⟨2⟩2, using the full-band vanishing obtained before taking the target entries. This yields (48).

**⟨1⟩5.** At each smaller size sequence $l$,
$$
       \|E_1\Omega\|^2+\|E_{-1}\Omega\|^2
        = \Gamma(1-\rho^2)-\frac2v\lim(a_l-\rho_l^2a_M).
                                                                       \tag{49}
$$

**Proof.** In (48) use the opposite first monomials. The vacuum expectation of $E(p(g,h))=-2H$ vanishes. The left side paired against the vacuum is $-\langle E_{-1}\Omega,H E_{-1}\Omega\rangle-\langle E_1\Omega,H E_1\Omega\rangle$ by adjoints. Both outputs have only energy one by step 2. This gives (49) with the stated sign.

**⟨1⟩6.** The affine expression
$$
            L_M(x)=\tfrac v2\Gamma(1-x)+x a_M
$$
obeys $L_M((m/M)^2)-a_m\to0$ and $L_M((2m/M)^2)-a_{2m}\to0$ along this extraction.

**Proof.** The first modes kill the limiting vacuum at $m,2m$ by the second requirement of the sampled (III), since the damping is strictly positive on every finite energy. Apply (49). Here both powers refer to the same $M$ and its one value of $\Gamma$.

**⟨1⟩QED.** Interpolate between the two nodes of step 6 at $x=(n/M)^2$. Subtract $a_n$ and cancel the bulk to get $L_M(x)-a_n=I_m(n)-n\Lambda_n+o(1)$. By (49) the limit of twice this expression divided by $v$ is the sum of the two limiting vacuum norms squared. At every fixed harmonic, damping the microscopic output by $e^{-aD_n}$ gives full norm convergence from entry convergence by (II) summed on unit-width bands with the exponential weights, as in PR1 §3 step 4. Step 2 gives (43) and the multiplier $e^{-av}$ on the first modes. This proves (44). Every original sequence has such a further extraction, so both limits hold on the whole even schedule. The nonnegative sum in (44) must vanish exactly under (45). This proves P10.

## 11. Measuring the remaining scalars and repeating the test

**Inputs.** In P10 retain all preliminary estimates but omit the sampled (III) hypothesis at first. Use the static quantities of [PR63 §1](../velocity-selection.md). To distinguish them from trace symbols write
$$
     F_l^{\rm st}=M_{3,1,l},\quad J_l=M_{3,3,l},\quad Q_l=M_{5,3,l},
       \quad A_l^{\rm st}=(32M_{1,3,l}-72M_{1,2,l})/5,
$$
where $M_{j,k,l}$ averages the two vacuum matrix elements of the $j$th power of the unit reduced inverse of $D_l$ between $E_{\pm k,l}\Omega_l$. Use $m=r2^j$ with one fixed even $r$. For $v>0$ put
$$
     R_m(v)=F_m^{\rm st}
          +[A_m^{\rm st}-18v^2 J_m+81v^4 Q_m]_+ .                    \tag{50}
$$
This is an inequality on a given speed, which may be chosen by the local data. Alternatively one can eliminate that parameter below. The subscript $+$ here is scalar positive part.

**Output P11.** On this doubling sequence (III) at $v$ is equivalent to $R_m(v)\to0$. No added lower bound on $J_m$ is required with the present preliminary hypotheses. One sufficient recursion is
$$
             R_{2m}(v)\le\theta R_m(v)+d_m,\qquad
                   0\le\theta<1,\quad d_m\ge0,\quad d_m\to0         \tag{51}
$$
at every late doubling. Without a chosen speed one can instead use (51) for $F_m^{\rm st}+[A_m^{\rm st} Q_m-J_m^2]_+$, together with a summable bound on $|J_{2m}/Q_{2m}-J_m/Q_m|$ from some fixed stage at which the ratios are defined on the tail.

After either sampled test succeeds, any of the following additional tests gives full (III) at the same speed.

1. The scalar pressure floor (45).
2. On each additional ray $l=r3^j2^k$, with $j\ge1$ **fixed before** $k\to\infty$, require only $F_l^{\rm st}\to0$. It suffices to prove a recursion of the form (51) for that quantity on each such ray. Allowed constants and starting sizes may depend on $j$.
3. On those additional rays instead require $I_m(l)-l\Lambda_l\to0$, $m\le l<2m$ as in (42).

There is also a consequence on the original doubling sequence. The $a_m$ there obey $a_{2m}-a_m\to0$, and on every PR1 extraction of these sizes with limiting ray charges,
$$
                       a_m\longrightarrow v(c_++c_-)/24             \tag{52}
$$
on the extraction. The full sequence need not have been assigned a limiting central charge.

**⟨1⟩1.** If $F_m^{\rm st}\to0$, then $\liminf J_m>0$ and $\liminf Q_m>0$ under the present hypotheses.

> **⟨2⟩1.** If also $J_m\to0$ on a subsequence, every finite positive energy vacuum measure in [PR63 §2](../velocity-selection.md) vanishes on a further extraction.
>
> **Proof.** Use the sign-averaged measures $\eta_{k,m}$ there on $[g,\infty]$. They have bounded mass at each fixed $k$ by [PR34 §1 step 2](../ground-response.md). The first and third limiting measures vanish on finite energies since their inverse-square integrals vanish. For $s=0$ in PR63 §2 (3) and §3 (7), the quantity $H_0(9)$ equals the finite third mass divided by eight. It is zero. Its positive pole representation is an integral of $9/(9+t)$ against a finite measure on $[0,\infty)$, so that measure vanishes. By the same formulas the finite masses vanish at every square node $k^2\ge4$. The contact term at infinity cancels by PR63 §3 step 2. These uses are extraction statements on an arbitrary even schedule as checked in [the PR63 supplement V1](../../reviews/reconstruction/velocity-schedules.md).
>
> **⟨2⟩2.** This is impossible.
>
> **Proof.** PR63 §5 step 1 now gives (III) at any one fixed $v>0$ on this extraction. Together with the preliminary estimates and PR59 §3 this gives PR1 on that extraction. PR1 §§2–3 then give a further extraction with at least one strictly positive second-mode damped norm, contradicting ⟨2⟩1 by the same positive-time multiplier. This argument uses no prior nonvanishing hypothesis.
>
> **⟨2⟩QED.** Thus $\liminf J_m>0$. Cauchy–Schwarz gives $J_m^2\le M_{1,3,m}Q_m$ with a bounded first factor by PR34, giving the other claim.

**⟨1⟩2.** The sampled wave assertions follow.

**Proof.** On each extraction with $F_m^{\rm st}\to0$, the limiting $A,J,Q$ satisfy $AQ\ge J^2$ by PR63 §4 step 1. Put $b_1=9v^2$. The limiting expression inside the positive part of (50) is
$$
                 A-J^2/Q+Q(b_1-J/Q)^2 .
$$
Step 1 gives $J,Q>0$. Thus vanishing requires $AQ=J^2$ and $J/Q=9v^2$. PR63 §§4–5 give (III) at that $v$ and conversely give these equalities from (III). In the parameter-free version the residual gives $AQ=J^2$ and summability gives one limit of $J_m/Q_m$, positive and finite by step 1, the gap and PR34. Take the positive square root divided by three. Iteration of (51) kills the initial value by $\theta^j$ and the vanishing errors by the geometric bound on each tail after discarding its finite prefix.

**⟨1⟩3.** Formula (52) holds.

> **⟨2⟩1.** On the dyadic sequence,
> $$
>                    (a_{4m}-a_{2m})-4(a_{2m}-a_m)\to0 .
> $$
>
> **Proof.** Apply P10 steps 1–6 with source $M=4m$. The three values at $m,2m,4m$ lie up to $o(1)$ on the single affine function of squared ratio in P10 step 6, which is exactly $a_M$ at one. Their squared spacings have ratio four. A violation would persist on an extraction to which this argument applies.
>
> **⟨2⟩QED.** For $b_m=a_{2m}-a_m$, write $b_m=b_{2m}/4+o(1)$ and iterate any fixed number of times. Boundedness gives $\limsup |b_m|\le 4^{-k}\sup |b_m|$ for each fixed $k$, hence $b_m\to0$. Now apply P10 (49) to a source extraction at $M$ with its immediate predecessor $M/2$. The two pressure corrections agree in the limit, the first modes vanish, and $\rho=1/2$. It follows that $a_M\to v\Gamma/2$ with $\Gamma$ from that extraction. Any subsequence of it has a further extraction with this conclusion, giving (52).

**⟨1⟩4.** For large dyadic $m$ the residual $B_l=I_m(l)-l\Lambda_l$ on even $m\le l\le2m$ obeys
$$
                 |B_l-B_{l'}|\le C_3 |l-l'|/m
                       \qquad(m\le l,l'\le2m)
$$
with one $C_3$ independent of $m$.

**Proof.** The bulk cancels. The slope of the convex nonincreasing $w_l=\Lambda_l-l f$ is between $-6K/m^2$ and zero on this interval by the argument of P6 step 3. Thus $a_l=l w_l$ obeys the required bound. The interpolant between $a_m,a_{2m}$ does too by boundedness and $|l^2-(l')^2|\le4m|l-l'|$.

**⟨1⟩5.** Under item 2 of the output the pressure residual tends to zero on every one of the additional rays.

**Proof.** In the measure conventions of PR63 §2, the sum of the two damped first-mode norm squares is $2\int e\exp(-2ae)\,d\eta_{1,l}(e)$, with $e$ here the energy variable. Since $e^3\exp(-2ae)$ is bounded for fixed $a>0$, this is at most a constant times $F_l^{\rm st}$. Use P10 (44) on this subsequence.

**⟨1⟩6.** Under item 3 the pressure residual tends to zero uniformly in each dyadic interval.

**Proof.** The fractional parts of $j\log_2 3$, $j\ge0$, are dense. Indeed the number is irrational by the parity of integer powers. Pigeonholing finitely many fractional parts gives a positive integer multiple arbitrarily close to an integer, at nonzero distance. Its successive positive multiples, up to the first wrap in the direction of that short displacement, give arbitrarily fine finite nets. Exponentiating gives finite nets of $[1,2]$ including the endpoint two if needed. For $m=r2^h$ and fixed $j$, the point in $[m,2m)$ at relative position $2^{\{j\log_2 3\}}$ is exactly $r3^j2^{h-\lfloor j\log_2 3\rfloor}$ for sufficiently large $h$. On any fixed finite net the residual tends to zero by item 3 and the zero endpoint values. Use step 4, then make the mesh arbitrarily fine. The limits do not require uniform estimates in $j$.

**⟨1⟩QED.** Steps 5–6 give (45) under either of the two extra-ray tests. Apply P10. Steps 1–3 give the sampled assertions.

**Optional cylinder reading of the floor.** In (42) and (45) one may replace each $l\Lambda_l$ by $t^{-1}\log F_1(l,tl)$, using $l=m,2m,n$ and the same $t$. Take the lower size limit at fixed $t$ and then $t\to\infty$.

**⟨1⟩QED.** The replacement adds $t^{-1}\log Z_{1,l}(t)$. By the uniform gap and the heat bound this is at most $C_4 e^{-(t-1)g}/t$ for $t\ge1$, uniformly on all late sizes. The interpolation weights are nonnegative and sum to one. The total error therefore vanishes in the stated order. The same proof works with any $t=t(n)\to\infty$.

## 12. Handoff for a Wilsonian map

**What survives a genuine crossing circuit?** There is an estimate on a single projected matrix, with no need to identify the discarded spaces with a tensor product or to check a higher energy moment.

**Inputs.** Take one fixed nearest-neighbour density in P5 which is also the symmetric density of a fixed PR10 (R) Hamiltonian in cells. Use all sufficiently large even sizes with a finite set of bases. Every other size $n$ has a smaller scheduled predecessor $m$, with all chains ending in the bases. Use (14) with one fixed $\delta>0$ and $q=q(n)\to\infty$ at every step. Choose any puncture-preserving unitary $U_m^{(n)}$ on the retained ring and take
$$
      \widetilde V_n=V_n U_m^{(n)},\qquad
      C_{n,m}=(U_m^{(n)})^* V_n^*D_n V_n U_m^{(n)} .
$$
A physically local choice could use several staggered layers of categorical word unitaries, including gates crossing the boundaries of consecutive retained blocks. Require on the **whole joint retained space**
$$
          1+D_m\le (1+d_n)(1+C_{n,m}),\qquad d_n\ge0 .               \tag{53}
$$
This is (15) with the rotated synthesis. The finite-ring right side uses the original common subtraction, with no adjustable scalar. Put $c_n=\gamma n q(n)$, $1+\epsilon_n=(1+d_n)(1+C/q(n)^2+C n^2 e^{-c q(n)})$ using the constants of (16). Require
$$
        R_*:=\inf_{\text{chains}}\prod_{n\text{ on steps}}
                          (1+\epsilon_n)^{-1}>0 .
$$
For example this follows from a uniform finite sum of the three error terms on each chain. These are estimates to prove at all steps. At the finite bases assume a unit ground with joint second scaled energy at least $g_0>0$, with
$$
             R_*\min(1+g_0,\inf_{n\text{ on steps}} c_n)>1 .           \tag{54}
$$

**Output P12.** Equations (53)–(54) give a simple joint unit ground, a uniform positive scaled gap, joint $O(1/s)$ log heat growth and (II). With P8 or P7a before its final application of P6, and the sampled and extra tests of P11, they give PR1. Thus (53) can replace the unmarked spectral part of the rectangle tests. In the P7a option (36) must still be supplied. The argument keeps the same microscopic density at every size and introduces no spectral matching data from a continuum model.

**⟨1⟩1.** There is an operator lower bound
$$
      (1+D_n)\ge (1+\epsilon_n)^{-1}\big(
           \widetilde V_n(1+D_m)\widetilde V_n^*+c_n Q\big),
                 \qquad Q=1-\widetilde V_n\widetilde V_n^* .
$$

**Proof.** $\widetilde V_n\widetilde V_n^*=V_n V_n^*$, and $\widetilde V_n C_{n,m}\widetilde V_n^*=P D_n P$. Use (53), $1+d_n\ge1$ and (16). PR10 T-A gives the nonnegativity used there.

**⟨1⟩2.** All second eigenvalues of $1+D_n$ are at least the left side of (54).

**Proof.** The bracket of step 1 has spectrum the union of the predecessor spectrum of $1+D_m$ and copies of $c_n$. Min–max bounds the second eigenvalue by the scaled minimum of those two candidate second levels, since $c_n>1$. Iterate from the bases. A unit zero of $D_n$ always exists, so the resulting lower bound greater than one proves the claim about the gap.

**⟨1⟩3.** Writing $Z_n(s)=\operatorname{Tr}e^{-s D_n}$ and $r_n=(1+\epsilon_n)^{-1}$, the joint heat satisfies
$$
       Z_n(s)\le e^{s(1-r_n)}\left(Z_m(r_ns)
                         +C_1 d_Y^n e^{-r_n s c_n}\right).
$$

**Proof.** Apply min–max to all levels in step 1 and sum, bounding the discarded multiplicity by the full dimension as in P6 step 2.

**⟨1⟩4.** There is a uniform finite bound on $Z_n(1)$.

**Proof.** Iterate step 3 from $s=1$. The positive scalar costs telescope to at most $e$. All inverse temperatures after multiplication by any encountered factors are at least $R_*$. The base term is bounded by the maximum of the finite base dimensions. Every other term at a size $l$ costs at most $C_1 d_Y^l\exp(-R_*\gamma l q(l))$. The chain has distinct sizes and the series over sizes converges since $q(l)\to\infty$. This step needs only one positive time. The discarded dimension bound alone has not been used to assert the small-time rate.

**⟨1⟩QED.** The weighted heat at time one is at most $\max_z d_z$ times step 4. Use PR10 T-C step 2 with this bound, or P6 step 4 / ⟨2⟩2 with $\beta=1$ and that constant in place of $M_0$. This gives the full heat bound by reflection and the actual bulk estimate on all large even sizes. PR10 T-B supplies (II). Now P7, P7a or P8, PR59 §3, and P10–P11 apply as specified. This proves P12.

**A necessary distinction about circuits.** A unitary change at every intermediate coordinate system can cancel in the composition. The next assertion concerns *actual* compositions and requires the support property in its input. It prevents using that cancellation as the putative crossing mechanism.

**Inputs.** Use P3 with its placements already fixed so there is a cut and a small adjacent pair pulling back separately all the way to a fixed ancestor. Assume the property on slightly larger windows as well, or take smaller windows inside the given ones. Let $C_l$ be ring unitaries whose conjugation pulls every interval word back to a word in a collar of $o(l)$ sites, with the same bound on both sides. Take the actual synthesis to be $C_{n_j} V_j C_{n_{j-1}}^*$ with the same $C_{n_j}$ at both occurrences of an intermediate size.

**Output P12a.** On this path the obstruction of P3–P4 still holds. In particular crossing gates that merely telescope away do not rescue (10) with summable errors.

**⟨1⟩1.** The composed synthesis is $C_{n_J}V_{J:i} C_{n_i}^*$.

**Proof.** Adjacent inverse factors cancel.

**⟨1⟩QED.** At the fine size omit from either side next to the fixed cut slightly more than the collar width, and shorten each outer end to keep positive clearance there. The two words after conjugation are in the original two disjoint segments. Conjugation respects products and gives separate unital homomorphisms on the two segments. Apply P3 step 4 since the final ancestor unitary only changes its input state. P2 permits precisely the $o(n_J)$ omissions, so (8) holds. Now use P4 steps 2 and QED for this actual path. No assumption of shift covariance of a changing circuit chart was invoked.

### What to demand from a fixed point

A concrete proposal can test the following targets, separately.

* **Reflection and orientation.** Verify the local turn and positivity in both readings at each use. Compression by a real isometry on individual sides is compatible with the turn of a square, as in the geometry of the spatial draft §4. A unitary on retained variables leaves $P$ unchanged and preserves positivity of an ordinary conjugated transfer. It need not preserve spatial reflection in the original word chart. If using a dressed reflection, specify its physical observable algebra and show how the next iteration returns to the fixed microscopic density. P12 makes no assertion of quarter-turn invariance of $C_{n,m}$.
* **Spectral fidelity.** Prove the two unshifted rectangle comparisons (30), with (24) for the row and (31) or its direct analogue for the fixed sum. Alternatively use P12 on the actual fixed sum. Making (53) work by a circuit that crosses every persistent cut would go beyond P5. Even a high-accuracy square equation with a free scalar has no such implication by itself.
* **Local access.** Test the single-ray cost (38) on genuinely separated windows, or the stronger unmarked bound (36) if physically appropriate. The first allows independent maps on separated windows and says nothing about a partition through a point. P1–P4 forbid extending those independent maps to a fidelity claim across a common endpoint. One successful scale can be used again with a different spatial circuit. What is excluded is the existence of even one persistent product pullback of a small touching pair with the stated control.
* **Time and the physical operations.** Test the residual (50) on a doubling sequence. Then (43) propagates the speed. The first harmonic still needs (45) or the additional rays of P11. Under the combined tests, [PR1 §2](../principle.md) gives the physical word and regular-height nets on joint subsequences, including products and the common time, and the oriented inclusion recovering $\mathcal C$. The comparison maps in P8 or P12 are not claimed to implement the full marked operations themselves. Neither the mixed charged branch response of the clock packet nor the additional full-sequence condition of PR17 has been derived.

**Open.** P10 leaves a precise pressure floor when only one doubling sequence has been tested. One possible way to remove it would be to compare the geometric spatial translations generated by the stresses with the actual shifts carried through the local comparisons. A residual internal symmetry can survive a full turn of a limiting spatial lift by [A58 §2](../../spatial-lift.md). We have no proof removing that ambiguity or identifying every changed-circumference representation with the vacuum representation.

These reductions do not produce a passing all-category fixed interaction, prove existence of a physical fixed point, or supply uniform errors for a concrete renormalization rule. No cross-model review has been carried out.
