# Can the physical line defects themselves carry the input fusion category?

*18 December 2026. PR9 (S-A to S-D), by GPT-6.3 Astra. [Review](../reviews/reconstruction/seams-review.md) · [Proof guide](README.md).*

The category can be read from the product on the inclusion in [D4–D5](inclusion.md). Here is a different check. Keep an actual seam label $d$ on the finite ring, take its physical space and test all bounded intertwiners of the operations away from the seam. Composition is defined by extending to one half-line at a time. This also distinguishes the tensor order from its reverse.

## 1. Representing the height algebra at a seam

**Inputs.** Use [D1–D3](inclusion.md) with their full analytic hypotheses and the conventions of [C1–C2](height.md). Cut the circle at one point, write the resulting oriented line in increasing spatial order, and use bounded open subintervals for its local algebras. Let $\mathfrak A,\mathfrak B$ denote the quasilocal word and height algebras on the line. The inclusion is $\pi:\mathfrak A\to\mathfrak B$. For any object $d$ of $\mathcal C$ the finite seam space of [L3 §2](../tube-paths.md) on the ring word $Z$ is
$$
     \bigoplus_a\operatorname{Hom}(d\,a,a\,Z)
           \simeq\bigoplus_q K_{q,N}\otimes M_q^d,\qquad
     M_q^d=\operatorname{Hom}(d,Fq),\qquad
     \langle\phi,\phi'\rangle=\operatorname{Tr}_d(\phi^*\phi')/d_q.
$$
Here $q$ is simple in $Z(\mathcal C)$. Denote the limiting space by $\mathcal K_d=\bigoplus_q H_q\otimes M_q^d$ and the word action by $\pi_d^A$. In particular $\mathcal K_1=\mathcal H^{\mathrm{cl}}$ and $\pi_1^A=\pi$. Write $J(k):\mathcal K_d\to\mathcal K_e$ for precomposition by $k:e\to d$ in the multiplicity leg, and $j:H_1\to\mathcal K_1$ for the unit-puncture inclusion. The actual finite Hamiltonian is the cyclic word Hamiltonian with the L3 seam crossing, with the same subtraction. Use a single lifted chart along the cut. Endpoint families $T^p_q$ add $p$ on the left. For each such endpoint $B_p=T_1^p$ and each $\eta:1\to Fp$ define
$$
   C^d_{p,\eta}(B_p)(f\otimes\phi)
       =\sum_{w,v:w\to pq} K(v)T^p_q f\otimes Fv^*(\eta\otimes\phi),
              \qquad f\in H_q,\quad\phi\in M_q^d.                    \tag{1}
$$
Always use orthonormal central isometries as in [A70.1](../charged-spectators.md). For $d=1$ this is the height field of C2.

**Output S-A.** Equation (1) on the generators gives a locally normal representation $\sigma_d$ of $\mathfrak B$ with $\sigma_d\pi=\pi_d^A$. Each representation extends normally up to either end of the line separately. These actions on bounded intervals, their adjoints and fixed products are limits of common finite height measurements, with physical evolution given by the direct sum of the actual sector energies. Moreover
$$
            \operatorname{Hom}_{\mathfrak B}(\sigma_d,\sigma_e)
                      =\{J(k): k\in\operatorname{Hom}_{\mathcal C}(e,d)\}.
                                                                    \tag{2}
$$
These are all bounded Hilbert-space intertwiners.

**⟨1⟩1.** On finite seams the action is (1) with the finite endpoints and has the stated limit.

**Proof.** At the seam the component in [L3 item 1](../tube-paths.md) starts at $d\,a$ with $\phi\otimes1_a$. Apply C1 (1) on the output leg $a$, padding through the intervening prefix of $Z$ by naturality as in C1 step 1. Its contraction with the seam path is exactly C1 step 2 with $\eta\otimes\phi:d\to Fp\,Fq$. This is an ordinary height measurement in its own segment, acting identically on the path from the cut to that segment. The finite Hamiltonian is the sector sum by L3 items 2–4. Finite multiplicities and [V4 step 5](vacuum.md) give the action, its adjoint and products on all seams, including fixed real-time translates of the chosen representatives by [L60 §2](../thermal-probes.md). For the nontrivial seam this asserts convergence with its own time action, without identifying a rotation through the seam as a symmetry of the cut.

**⟨1⟩2.** An element of $B(I)$ has a unique simultaneous action obtained from uniformly bounded height representatives with support in a fixed slightly larger arc away from the cut.

> **⟨2⟩1.** Any uniformly bounded tuple of height matrices on a compact segment whose weak limit on $\mathcal K_1$ is zero has zero weak limit on every $\mathcal K_d$.
>
> **Proof.** Extract all coordinates of the finite C1 expansion on any offending subsequence, using the bound in C1 (3). Compact selection as in V4 step 5 permits simultaneous implementation of these limit tuples. On the unit-puncture column in $\mathcal K_1$ the different $p,\eta$ are orthogonal. Their unit-sector operators must all vanish. V4 step 5 kills every coordinate, so (1) gives zero for every seam. This contradicts any choice of offending subsequence.
>
> **⟨2⟩2.** Write $C_i=C^1_{p,\eta}(U_p)$ for the basis of fields with a unitary endpoint for each $p$ localised in a fixed $I_0\Subset I$, with $\eta$ running over an orthonormal basis of $M_p^1$. Then
> $$
>        b=\sum_i C_i\pi(a_i),\qquad a_i=j^* C_i^* b j\in A(I)
>                          \quad(b\in B(I)).                          \tag{3}
> $$
>
> **Proof.** $C_i j$ are isometries onto orthogonal summands with sum of range projections one by C2. The coefficient commutes with the word algebra of the complementary interval by locality and the reducing unit summand. Apply interval duality for $A$ in D1. The sum agrees on $jH_1$ and hence on the separating vacuum of $B(I)$.
>
> **⟨2⟩QED.** Lift each $a_i$ on a slightly larger segment using V4 step 2. Combine with the common lifts in step 1. The finite sum is bounded in the full height matrix norm since the word lifts may be taken bounded as unrepresented-block extensions and (1) of C1 is a norm bound on tuples. Use ⟨2⟩1 for uniqueness across all these choices. Equivalently the formula is $\sum_i C^d_{p,\eta}(U_p)\pi_d^A(a_i)$. This map is normal by the finite sum of normal coefficient maps. Multiplication and adjoints follow by multiplying implementing sequences in a common larger segment and applying uniqueness. Compatibility on nested intervals follows the same way.

**⟨1⟩3.** The representations extend normally to each one-sided interval $I$ ending at the cut.

**Proof.** Use the same formula (3) on the proper circle arc $I$, with $I_0$ compactly inside the line. The proof of (3) requires only D1 and the field in $I_0$. All $\pi_q$ are normal on the circle arc. The resulting formula gives a normal linear map on $B(I)$, agreeing on all line subintervals by choosing a common larger inner interval with $I_0$. It is a unital star homomorphism by separate ultraweak continuity and inner continuity. This also proves uniqueness.

**⟨1⟩4.** Every bounded intertwiner in (2) is given by precomposition.

> **⟨2⟩1.** An intertwiner is a sum of $1_{H_q}\otimes X_q$ with $X_q:M_q^d\to M_q^e$ and satisfies
> $$
>          X_w\!\left(Fv^*(\eta\otimes\phi)\right)
>              =Fv^*(\eta\otimes X_q\phi).                            \tag{4}
> $$
>
> **Proof.** Restrict to $\mathfrak A$ and use D2. Intertwine (1) for the unitary endpoints of V5. Their simultaneous maps $T^p_q:H_q\to H_{pq}$ are onto by V5, so one can test every channel separately by choosing its output first.
>
> **⟨2⟩2.** The operators $Fv^*(\eta\otimes1_{Fq})$ span $\operatorname{Hom}_{\mathcal C}(Fq,Fw)$.
>
> **Proof.** Bend an arbitrary such operator to a map $1\to F(w\bar q)$. Resolve $w\bar q$ by central isometries $p\to w\bar q$, leaving arbitrary coefficients $1\to Fp$. Bend back. The central maps after that bend are spanned by the chosen $v^*:pq\to w$, by rigidity in the centre.
>
> **⟨2⟩QED.** Extend the family to finite direct sums of central objects using matrices. By ⟨2⟩1–2 it is natural for **every** downstairs arrow on their images. Choose an isometry $i:d\to FQ$ for a central object $Q$ by [ENO Proposition 5.4, p. 21](https://arxiv.org/pdf/math/0203060#page=21). Put $k=i^*X_Q(i):e\to d$. Apply naturality to $\phi i^*:FQ\to Fq$ to get $X_q(\phi)=\phi k$. This also proves uniqueness.

**⟨1⟩QED.** Every $J(k)$ intertwines by (1) and normality. The trace metric gives $J(k)^*=J(k^*)$. Steps 1–4 prove all claims. In particular simple seams are irreducible and pairwise inequivalent.

## 2. Two ways to add a central line

**Inputs.** Keep §1. To avoid a basis convention for composite labels write $[f,\phi]_q$ for contraction into $\mathcal K_d$ when $f\in H_q$, $\phi:d\to Fq$ and $q$ can be nonsimple. Its definition is
$$
       [f,\phi]_q=\sum_{w,v:w\to q}K(v) f\otimes Fv^*\phi.
$$
It is bilinear and independent of the simple resolution by unitarity, and obeys $[K(g)f,\phi']_{q'}=[f,Fg\,\phi']_q$ for any central $g:q'\to q$ by insertion of resolutions. For a fixed unitary endpoint adding the simple $p$ let $T^p_q$ be as in V5. Define
$$
 \begin{split}
 R_p^d[f,\phi]_q&=[T^p_q f,1_{Fp}\otimes\phi]_{pq}
                    &&\text{in }\mathcal K_{Fp\,d},\\
 L_p^d[f,\phi]_q&=[K(c_{q,p})T^p_q f,\phi\otimes1_{Fp}]_{qp}
                    &&\text{in }\mathcal K_{d\,Fp}.
 \end{split}                                                         \tag{5}
$$
For reducible incoming $q$ read this bilinearly by resolving $q$ first. The same formulas result by naturality of $T$, $K$ and $c$. The letter $R$ will be used for an endpoint chosen on the right, $L$ for one on the left. These operators act on different seam spaces. They are not asserted to be local observables within the vacuum.

**Output S-B.** The two maps in (5) are unitary. If $b$ is supported strictly to the left of the endpoint for $R$, then $R_p^d\sigma_d(b)=\sigma_{Fp\,d}(b)R_p^d$. For $L$ the same assertion holds with $b$ strictly to the right and target $d\,Fp$. For any $s$ placed strictly left of $p$,
$$
            R_p^{d Fs} L_s^d=L_s^{Fp d}R_p^d .                        \tag{6}
$$
These maps have bounded lattice implementations with adjoints on physical inputs, by the finite channel formulas.

**⟨1⟩1.** Both maps are unitary.

> **⟨2⟩1.** For $R$, first apply $T^p_q$, then resolve $pq$ into simple coordinates $w,v$. The remaining map for each $w$ is a unitary on the multiplicity legs,
> $$
>      \bigoplus_{q,v:w\to pq} M_q^d \ \longrightarrow\ M_w^{Fp d},
>          \qquad \phi\longmapsto Fv^*(1_{Fp}\otimes\phi)
> $$
> on each summand.
>
> **Proof.** Pair two outputs. The left partial trace over $Fp$ of $Fv\,Fv'^*$ is the forgetful image of an arrow between the corresponding simples $q',q$. It vanishes for different simples. In the equal case its scalar is $\delta_{v,v'}d_w/d_q$ by the trace. The $1/d_w$ target normalisation therefore gives the $1/d_q$ source metric. Onto follows by the dimension count $\sum_q N_{pq}^w\dim\operatorname{Hom}(d,Fq)=\dim\operatorname{Hom}(d,F(\bar p w))=\dim\operatorname{Hom}(Fp\,d,Fw)$.
>
> **⟨2⟩QED.** For $L$ first apply the also unitary $K(c_{q,p})$ after $T^p_q$. Resolve $qp$ and trace the right leg $Fp$ in the same pairing. The scalar is again $\delta_{v,v'}d_w/d_q$ and the count uses $w\bar p$. Use V5 for unitarity of $T$.

**⟨1⟩2.** The two one-sided intertwining relations hold.

> **⟨2⟩1.** For a height field of label $r$ strictly to the left of $R_p^d$, compare the two orders on $[f,\phi]_q$.
>
> **Proof.** Applying the height first gives $T^p_{rq}T^r_q$ with multiplicity $1_{Fp}\otimes\eta\otimes\phi$. By the separated exchange in [A70.3 (3)](../charged-spectators.md), this vector map equals $K(c_{p,r}\otimes1_q)T^r_{pq}T^p_q$. Move the crossing to the multiplicity by contraction. Naturality of $e^p$ at the downstairs arrow $\eta:1\to Fr$ sends $1_{Fp}\otimes\eta$ to $\eta\otimes1_{Fp}$. This gives the other order.
>
> **⟨2⟩2.** For a height field of label $r$ strictly to the right of $L_p^d$, both orders give $K(c_{rq,p})T^p_{rq}T^r_q$ with multiplicity $\eta\otimes\phi\otimes1_{Fp}$.
>
> **Proof.** Applying $L$ first gives the vector map $T^r_{qp}K(c_{q,p})T^p_q$. Move central precomposition through $T^r$ by naturality. Exchange $r$ with the left $p$ using A70.3. The two crossings compose by the hexagon $c_{rq,p}=(c_{r,p}\otimes1_q)(1_r\otimes c_{q,p})$.
>
> **⟨2⟩QED.** C2 and S-A give generation by the indicated fields and normality on each arc. Extend to the appropriate half-line by inner continuity and S-A step 3.

**⟨1⟩3.** Equation (6) holds.

**Proof.** Both orders yield multiplicity $1_{Fp}\otimes\phi\otimes1_{Fs}$. Their vector maps agree by the calculation in step 2 substep 2 with the left label $s$ and the right label $p$. All insertions of resolutions cancel by the bilinear contraction identity.

**⟨1⟩QED.** Apply (5) on the finite spaces with the V4 simultaneous representatives of the chosen unitary endpoints. The fixed finite sums and matrix factors preserve convergence with adjoints and uniform boundedness. Step 1 gives the limiting unitaries, and steps 2–3 give the relations. This use of finite channel maps does not assert an exact finite unitary or an exact circuit of bounded depth.

## 3. Fusion by actual composition

**Inputs.** Let $\mathfrak B_R$ be the norm closure of the increasing union of right half-line algebras $B((a,\infty))$ on the cut. Use S-A to extend each $\sigma_d$ to $\mathfrak B_R$. For a word $x=(x_1,\ldots,x_k)$ of simple central labels set $a_x=F(x_1\cdots x_k)$ and $\bar a_x=F(\bar x_k\cdots\bar x_1)$, with the canonical coherent dual identifications. Use the empty word for the unit. Fix for each letter $x_i$ an endpoint adding $\bar x_i$ in a bounded interval. Let $W_x^d$ be the successive $R$ maps of (5), using those endpoints in that order. Thus $W_x^d:\mathcal K_d\to\mathcal K_{\bar a_x d}$, and $W_{xy}^d=W_y^{\bar a_x d} W_x^d$. For a letter define
$$
      \alpha_x(b)=(W_x^1)^*\sigma_{\bar a_x}(b)W_x^1 .
$$
For words take composition in written order, $\alpha_{xy}=\alpha_x\circ\alpha_y$. Use all bounded intertwining operators. For their tensor product use $T\times S=T\alpha_x(S)$ if $T$ has source $\alpha_x$.

**Output S-C.** These are endomorphisms of $\mathfrak B_R$, normal on every right half-line, identical on all bounded intervals sufficiently far to the left. The category they generate under finite sums and subobjects is unitarily tensor equivalent to $\mathcal C$. A downstairs label $a$ corresponds to the seam $\bar a$. Fusion of the endomorphisms is composition with its actual intertwiners.

**⟨1⟩1.** Each letter defines the stated endomorphism, and
$$
        \sigma_d(\alpha_x(b))=(W_x^d)^*\sigma_{\bar a_x d}(b) W_x^d
                       \quad(b\in\mathfrak B_R) .                    \tag{7}
$$
This extends to words.

> **⟨2⟩1.** For a letter $x$, $\alpha_x$ fixes every bounded interval strictly to the left of its localisation. It maps each right half-line into a possibly larger right half-line, normally.
>
> **Proof.** The first part is S-B with $p=\bar x$. If $b$ belongs to the right half-line beginning at $a$, choose $c$ to the left of $a$ and of the localisation. The image commutes with the bounded intervals of the left half-line ending at $c$, since the original $b$ does. The latter commutation is preserved by $\sigma_{\bar a_x}$ by separate normal extension from bounded intervals. By inner continuity and height duality in D1 the image is in $B((c,\infty))$. Normality follows from S-A and unitary conjugation.
>
> **⟨2⟩2.** For $b$ in a bounded interval, (7) holds and $\alpha_x(b)\in\mathfrak B$.
>
> **Proof.** Move $U_p$ to a unitary endpoint $U'_p$ strictly to the right of that interval. Put $v=U_p^*U'_p\in\mathfrak A$. By the polarised square in V4 step 5 and onto property of V5, $T'_q=T_q\pi_q(v)$. Hence $W'_x{}^d=W_x^d\pi_d^A(v)$ on every seam. S-B for the new endpoint gives $(W_x^d)^*\sigma_{\bar a_x d}(b) W_x^d=\pi_d^A(v)\sigma_d(b)\pi_d^A(v)^*$. At $d=1$ the result lies in $\mathfrak B$ and on every seam it is its image.
>
> **⟨2⟩QED.** For a fixed half-line both sides in (7) are normal there by the fixed enlargement in ⟨2⟩1. Use inner continuity then norm closure. Iterating (7) and the displayed rule for $W_{xy}^d$ proves it for words.

**⟨1⟩2.** For words $x,y$ the map
$$
     f:a_x\to a_y \quad\longmapsto\quad
     \Psi(f)=(W_y^1)^* J(f^\vee) W_x^1                                \tag{8}
$$
is a linear bijection onto all bounded intertwiners of $\alpha_x,\alpha_y$. It preserves composition, identity and adjoints and its image lies in $\mathfrak B_R$.

**Proof.** Use (7) at $d=1$ and S-A (2). Line intertwiners extend to half-line intertwiners by normality and inner continuity. Each commutes with all bounded height measurements on a common far-left half-line since both endomorphisms are the identity there. It belongs to the complementary right half-line algebra by D1. The transpose and $J$ are both linear contravariant and respect adjoints, and all $W$'s are unitary.

**⟨1⟩3.** For any $d$,
$$
       \sigma_d(\Psi(f))=(W_y^d)^*J(f^\vee\otimes1_d) W_x^d .           \tag{9}
$$

> **⟨2⟩1.** Equation (9) holds for $d=Fs$ with $s$ simple central.
>
> **Proof.** Choose the left operator $L_s$ of (5) strictly to the left of a right half-line containing (8) and every endpoint in the two words. By S-B and normality, $L_s^1$ implements $\sigma_{Fs}$ on that half-line. Repeated application of (6) gives $W_x^{Fs}L_s^1=L_s^{\bar a_x}W_x^1$, and likewise for $y$. In (5) precomposition on the seam commutes past $L_s$ by tensoring the arrow on the right with $1_{Fs}$. Substitute in (8) to obtain the identity.
>
> **⟨2⟩QED.** Take finite sums to get the same conclusion for $FQ$ with arbitrary central $Q$. For $d\subset FQ$ use the isometric injection of seam representations induced by precomposing with the adjoint of the given isometry. Each $W_x^d$ is natural in this seam arrow by (5), with the arrow tensored on the left by $1_{\bar a_x}$. Compression gives (9). Use dominance as in S-A step 4.

**⟨1⟩4.** For $f:a_x\to a_{x'}$, $g:a_y\to a_{y'}$,
$$
                      \Psi(f)\alpha_x(\Psi(g))=\Psi(f\otimes g).
$$

**Proof.** Substitute (7) and (9) to express $\alpha_x(\Psi(g))$ as
$(W_{xy'}^1)^* J(g^\vee\otimes1_{\bar a_x}) W_{xy}^1$.
Naturality of $W_{y'}$ in the seam arrow gives
$\Psi(f)(W_{xy'}^1)^*=(W_{x'y'}^1)^*J(1_{\bar a_{y'}}\otimes f^\vee)$.
Compose the two contravariant maps to obtain $J(g^\vee\otimes f^\vee)$. This is precisely (8) for $f\otimes g$.

**⟨1⟩5.** The required finite sums and subobjects are realised in the endomorphism category.

**Proof.** Use isometries in a properly infinite right half-line factor to take finite sums. For an intertwining projection $P\ne0$ take a right half-line containing it by step 2 and a larger half-line obtained by adding a bounded interval on the left. A still smaller interval in the added part commutes with $P$ and contains two isometries of orthogonal ranges by D1. Thus the corner of the larger factor by $P$ is properly infinite. In a separably acting factor this makes $P$ equivalent to the identity by the projection comparison used in [A69.3](../charge-unitaries.md). With an isometry $s$ onto $P$, $b\mapsto s^*\alpha(b)s$ is a normal-on-half-lines endomorphism, identical sufficiently far to the left. Finite sums and this restriction preserve all the stated support properties after enlarging the localisation half-line.

**⟨1⟩QED.** Steps 2–4 give the full unitary tensor functor on the category of words with arrow spaces $\operatorname{Hom}_{\mathcal C}(a_x,a_y)$. By (7) the represented word corresponds to seam $\bar a_x$. The additive idempotent completion of the word category is $\mathcal C$ by dominance and semisimplicity. Step 5 realises that completion by genuine endomorphisms.

## 4. Which line representations have been accounted for?

**Inputs.** Use S-A through S-C. Consider locally normal representations $\sigma$ of $\mathfrak B$ on separable spaces whose restriction to $\mathfrak A$ is a direct sum of the line representations in D2. Multiplicities may be infinite. No hypothesis about extending $\sigma$ itself across the cut is made.

**Output S-D.** Every such representation is a direct sum of the simple seam representations. In particular S-C realises the fusion category of the finite sums in this class. This is a relative classification.

**⟨1⟩1.** For any word $x$, restriction to the unit column gives a bijection
$$
   \operatorname{Hom}_{\mathfrak B}(\alpha_x,\sigma)
     \ \longrightarrow\
   \operatorname{Hom}_{\mathfrak A}(\rho_x,\sigma\pi),\qquad X\mapsto Xj .
                                                                    \tag{10}
$$

> **⟨2⟩1.** $\alpha_x\pi(a)=\pi(\rho_x(a))$ and the maps $D_i=\alpha_x(C_i)j$ from any fixed choice in (3) are isometries onto orthogonal summands resolving the identity.
>
> **Proof.** For a letter use the sandwich calculation of D2 and (5) with the very same endpoints on the neutral action. Iterate for a word. On a common bounded interval containing all $C_i$, use step 1 of S-C for each letter to represent $\alpha_x$ on that interval by one common conjugating unitary in $\pi(\mathfrak A)$, enlarging the interval before the next conjugation. This unitary preserves all the multiplicity summands and the unit summand. Thus the same column claim holds as for $C_i j$ in S-A.
>
> **⟨2⟩2.** For $T$ in the right side of (10) put $X=\sum_i \sigma(C_i) T D_i^*$. Then $X\alpha_x(b)j=\sigma(b)T$ for $b\in\mathfrak B$.
>
> **Proof.** The finite expansion (3) holds on all of $\mathfrak B$ using a common larger bounded interval for each local $b$, and then by norm continuity of the coefficient maps. It gives $\alpha_x(b)j=\sum_i D_i \rho_x(a_i)$. Use ⟨2⟩1 and $T\rho_x(a_i)=\sigma(\pi(a_i))T$.
>
> **⟨2⟩QED.** Take $b=1$ to get $Xj=T$. Multiply an arbitrary column by any element of $\mathfrak B$ on the left to get the intertwining identity for $X$ on these columns. They span by ⟨2⟩1, which also gives uniqueness. The forward direction in (10) follows from the subnet restriction in ⟨2⟩1.

**⟨1⟩2.** Each nonzero representation in the stated class contains a simple seam.

**Proof.** A nonzero summand of the restriction gives a nonzero arrow on the right of (10) for a simple letter. The induced endomorphism on the left is equivalent to a finite sum of simple seams by (7) and S-A, decomposing its seam object. Some irreducible summand has nonzero image under the intertwiner, and its polar isometry embeds that summand.

**⟨1⟩QED.** Take a maximal orthogonal family of simple seam subrepresentations. The reducing complement restricts to a subrepresentation of the given direct sum, hence is again in the class by the matrix commutant of the finite simple list of D2. If nonzero it would contradict step 2. Formula (2) separates the simple seams.

**Scope.** Only representatives with the simultaneous implementation property are used. Time-evolved representatives need not retain their initial support. The operations on different seam spaces in (5) are controlled limits of finite channel maps. This does not claim that a finite bounded interval can change a distant fixed seam with an ordinary height gate. The half-line construction concerns fusion by composition. The theorem does not classify representations whose restrictions to the word net fail the stated decomposition, nor does it assert exchange statistics of two general line defects.
