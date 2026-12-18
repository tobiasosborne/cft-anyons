# Can the physical inclusion recover the fusion category itself?

*18 December 2026. PR8 (D1–D5), by GPT-6.3 Astra. [Review](../reviews/reconstruction/inclusion-review.md) · [Proof guide](README.md).*

The neutral word net and the closed height net have different tasks. The first carries the centre as charges. The second keeps the multiplication needed to identify which fusion category gave that centre. The identification is from the **inclusion**. The abstract larger net alone is not the datum used here.

## 1. Common inputs and the two nets

**Inputs.** Take a unitary fusion category $\mathcal C$, its canonical spherical conventions and the fixed-site, fixed-range word rings in [V3–V5](vacuum.md), with one common scalar subtraction, positive time unit and translation symmetry under one cell. Write $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$. Require the following hypotheses.

- The vacuum test (V) on all proper arcs at one inverse temperature, the V5 uniform gap on the **whole joint sum**, eventual uniform upper bounds for the lowest energies of simple tensor generators of $Z(\mathcal C)$, and a bounded second scaled unit energy if the centre is trivial.
- The uniform heat bound (H) of [P1](separation.md) in all simple labels. The constants can be common since there are finitely many labels.
- Local stress actions on the joint spaces as in [C3](height.md). Require the integration and energy hypotheses of [R34.1](../cup-conformal.md), including common projective multiplier, positivity, compactly supported neutral implementers and the actual time on every label. Require in particular that each ray generator on the common finite-energy span be the sum of its local stress smearings for a smooth partition of unity, essentially self-adjoint on that span. Sufficient lattice tests are [Q1–Q4](wave.md) or [E-A through E-C](energy.md). Spatial turns in this note are the ones from the stresses unless otherwise specified.

Use a common further extraction in V4–V5, P1–P4, [G1–G3](puncture.md) and [C1–C3](height.md). Write $A(I)$ for the neutral word net on $H_1$, $\pi_p$ for its action on $H_p$, $B(I)$ for the closed height net on $\mathcal H^{\mathrm{cl}}$, and $\pi=\bigoplus_p\pi_p\otimes1_{M_p}$ there. Use $\operatorname{Hom}(1,Fp)$ with the L3 rescaling as $M_p$. A fixed point is removed from the spatial circle to give a real line. All line intervals used for localisation have closure away from the removed point.

**Output D1.** Both nets extend to conformal vacuum nets with the original physical time. $A$ is strongly additive. Both nets obey single-interval Haag duality and the split property. Their single-interval algebras are properly infinite factors. The inclusion $\pi A(I)\subset B(I)$ is irreducible. Multiplication identifies each pair of separated arc algebras in a given vacuum net with their spatial product. On two complementary alternating pairs $E,F$, $B(E)=B(F)'$ and hence $[B(F)':B(E)]=1$.

**⟨1⟩1.** All labels are present, $H_1$ is infinite-dimensional, and the unit comparison on its own has the same inner algebras as restriction of the joint net.

> **⟨2⟩1.** All labels are present and $H_1$ is infinite-dimensional.
>
> **Proof.** V5 gives presence and the claim on dimension in the nontrivial case. For a trivial centre the extra energy bound makes $\dim H_1>1$. V5 step 3 applies.
>
> **⟨2⟩2.** Every inner generator of the separately compared unit net lies in $A(I)$.
>
> **Proof.** Work in an inner arc and use the weak cluster description of [L83.3 (5)](../local-time-limit.md). Lift any finite unit contraction to a joint word contraction by zero on unrepresented matrix blocks. Pass to a further weak compression limit in the other finitely many labels. Its unit coordinate is the specified one. The joint limit belongs to the joint algebra on the slightly larger arc. The restricted range is weakly closed by V4.
>
> **⟨2⟩QED.** Conversely every implemented joint inner generator restricts to an implemented unit one, since the finite coordinate projections agree with the comparisons on the unit input. Take the joins on both sides. One may make the L83.3 extraction for both choices at once. This supplies the unit restriction used in G3.

**⟨1⟩2.** The unit and height nets have the asserted vacuum and covariance properties. The sector actions on the unit net extend to covariant representations on the cylinder.

> **⟨2⟩1.** Both vacuum nets obey single-interval duality and geometric covariance.
>
> **Proof.** The unit arc algebras have cyclic separating vacuum by V4. The local stress implementers, inner continuity, locality, finite energy multiplicities and the honest Möbius action give [R31.2](../modular-arcs.md). Use [W36 Theorem 7 and Proposition 8](../dimer-conformal.md) as in R34.2. For the heights use C2 and C3 steps 1–2 with the stated full joint gap, without using factoriality or any numerical index.
>
> **⟨2⟩2.** On the joint sum, a pair $g$ of lifted diffeomorphisms mapping the box of $I$ into the box of $J$ takes $\mathcal A(I)$ into $\mathcal A(J)$ by conjugation if both intervals lie compactly in a common lifted proper arc $K$.
>
> **Proof.** For an inner subarc of $I$ replace each motion by one supported compactly in the corresponding signed $K$, agreeing near the closed source ray interval, by W36 Lemma 1. The unused diffeomorphism fixes the source pointwise, so acts identically there by compact support of its displacement in the complement of each still smaller arc, W36 Lemmas 2–3 and locality. The replacements act by joint neutral unitaries in $\mathcal A(K)$. On the unit component the image belongs to $A(J)$ by ⟨2⟩1. The lift to $\mathcal A(K)$ is unique by V4, hence coincides with the lift to $\mathcal A(J)$. Use inner continuity.
>
> **⟨2⟩3.** This holds for arbitrary box inclusions on the cover.
>
> **Proof.** First take equality of boxes. Linearly interpolate the two ordered lifted endpoints from source to target. Lengths stay in a compact subinterval of $(0,2\pi)$ in radians. A subdivision makes successive pairs fit compactly in a common arc. Transport each pair by two Möbius lifts, applying ⟨2⟩2 in both directions. The discrepancy from $g$ stabilises the target box, again treated by ⟨2⟩2. For containment, compose with the inverse of a map carrying the source box onto the target. What remains takes the source into itself.
>
> **⟨2⟩QED.** The spatial deck shift preserves each joint time-zero algebra by ⟨2⟩3, and acts trivially on it by restriction to the unit and V4. Thus a vacuum element $U_1(g)aU_1(g)^*$ on a moved diamond is represented on $H_p$ by $U_p(g)\pi_p(a)U_p(g)^*$ with $U_p(g)$ here denoting the stress action. The assignment is consistent with all inclusions by the same uniqueness of the lift, since the inclusions lift up to a deck shift by W36 Lemma 6. This is the argument of R34.3. All local representations are normal by V4.

**⟨1⟩3.** $A$ is strongly additive, and the global bounded commutant of $A$ on the unit space, even with one point removed, is scalar.

**Proof.** The first statement is G3, using step 1 for the comparison. The second is G2 with $p=1$. The physical maps $\pi_p$ are unital normal faithful on each interval by V5 step 1.

**⟨1⟩4.** $A(I)$ is a properly infinite factor, and $\pi A(I)'\cap B(I)=\mathbb C1$ where the prime is on the represented algebra.

> **⟨2⟩1.** The centre of $A(I)$ is scalar.
>
> **Proof.** It commutes also with its complementary interval by locality. The two algebras together generate all arcs by strong additivity at both endpoints. Use step 3. Proper infiniteness is V5 step 3.
>
> **⟨2⟩2.** A bounded element $b$ of the indicated relative commutant commutes with the physical time on the closed space.
>
> **Proof.** It commutes with the represented neutral algebra on the complementary interval by locality, hence with the represented algebras on all arcs by strong additivity and local normality. In particular it commutes with the compactly supported stress flows. Partition each constant ray field into a finite sum of real smooth fields of short support. Differentiating each commuting unitary group shows $b$ preserves the generator domain and commutes there. The sum on the intersection of these domains is symmetric and extends the essentially self-adjoint sum on the finite-energy core. It is therefore contained in the closure of that core sum, by taking adjoints. Hence on the core $b$ maps into the domain of the closed sum and commutes with it. Approximation in the graph norm and closedness give this on its entire domain. Apply this to both rays and then to time. This spells out the domain point raised by Opus in [S1](../reviews/reconstruction/sectors-review.md). Equivalently use the inclusion argument of [R65.1 step 1](../time-zero-index.md).
>
> **⟨2⟩QED.** The simple closed ground makes $b\Omega$ a scalar multiple of $\Omega$. This vacuum separates $B(I)$ by C2. Thus the relative commutant is scalar. The centre of $B(I)$ lies inside it, and $B(I)$ contains a properly infinite unital subfactor.

**⟨1⟩QED.** Apply P3 to each pair of interval factors, using step 1 for the neutral net. For a smaller interval compact in a larger one, pair it with the open complement of the larger one. By duality and the factor criterion in [KLM p. 6](https://arxiv.org/pdf/math/9903104v2#page=6), the tensor identification gives the split property. Apply P4 on the full heights. The complementary equality is between factors by step 4 and the two tensor products. This gives the factor-index interpretation required in C3.

## 2. Localised charges before counting

**Inputs.** Keep §1. Let $\mathfrak A$ be the norm closure of the increasing union of bounded line-interval algebras of $A$. Use the exchange convention in [A75 §2](../charged-braiding.md), so exchange is the identity when the first charge is already on the right. For simple $p$ choose the unitary endpoint $U_p:H_1\to H_p$ of V5 in an arbitrarily small fixed line interval and put $U_1=1$. Use $K(v)$ of [A70.1](../charged-spectators.md) and the standard transpose $f^\vee$ of A1, with the coherent duality identifications.

**Output D2.** These sectors and their finite sums and subobjects give a full unitary braided copy of $Z(\mathcal C)$ among the transportable localised endomorphisms of the line, with all bounded intertwiners. The label $x$ uses puncture $\bar x$. Its local statistical dimension is $d_x$.

**⟨1⟩1.** For a simple $x$, set $p=\bar x$ and $\rho_x(A)=U_p^*\pi_p(A)U_p$. This gives a locally normal, localised transportable endomorphism, and each label is irreducible on the line and inequivalent to the others.

> **⟨2⟩1.** The endomorphism and transporter assertions hold.
>
> **Proof.** Exterior intertwining holds for every finite coupon by A70.1, and passes to the limit by V4. On a common larger chart the neutral sandwich and polarised products in V4 step 5 put $\rho_x(A)$ and the change of localisation $U'_p{}^* U_p$ in the unit algebra there. The sandwich is the finite word $\operatorname{ptr}_{Fp}^L(t^* A_N t)$ before passage to the limit. Use normality on each arc, then norm continuity on the directed union, as in [A71.2 step 1](../charged-fusion.md).
>
> **⟨2⟩2.** Every bounded intertwiner on the line between these endomorphisms belongs to an enclosing line arc.
>
> **Proof.** By strong additivity at the deleted point, the two open exterior rays of that enclosing arc generate its circle complement. The intertwiner commutes with that generated algebra by localisation and normality. Apply interval duality of D1.
>
> **⟨2⟩3.** If $X:H_p\to H_r$ intertwines the puncture representations on the line, then $X$ vanishes for $p\ne r$ and is scalar for $p=r$.
>
> **Proof.** Here is the contraction argument of [A82.2 steps 1–4](../line-arrows.md) with the full spaces of V4–V5. Take unitary endpoints $U$ adding $\bar p$ supported arbitrarily near the removed point $o$ on one fixed side. Write $T$ for their families and $v_0:1\to\bar p p$ for the normalised cup. The map
> $$
>            Y=T_r X T_p^* K(v_0)^*: H_1\longrightarrow H_{\bar p r}
> $$
> is independent of the endpoint. Indeed $U'=U A$ with $A=U^*U'$ a local neutral unitary and $T'_q=T_q\pi_q(A)$ by V4 polarisation and V5 unitarity, so the extra factors cancel. Taking the support inside each test gap makes every channel of $Y$ intertwine all neutral intervals avoiding $o$. By G2 the range of this linear assignment has dimension at most $[1:\bar p r]=\delta_{pr}$.
>
> **⟨2⟩4.** The assignment in ⟨2⟩3 is injective.
>
> **Proof.** If $Y=0$, V5 and A70.1 give $X U^\sharp=0$ for every such $U$, using $T_p^*K(v_0)^*=U^\sharp/\sqrt{d_p}$. Take a unitary endpoint $L$ into $H_p$ on that side. The product $U^*L^\sharp$ is a local neutral operator and a linear combination of unitaries in a slightly larger line interval there. Thus $L^\sharp$ is a linear combination of unitary endpoints into $H_{\bar p}$, by multiplication by $U$. The family rule for these products follows from V4 step 5. Conjugate and use double conjugation to obtain $XL=0$. Hence $X=0$. This supplies the injectivity for the dimension conclusion of ⟨2⟩3. The possible normalised identity cup and its phase are fixed by the coherent duality.
>
> **⟨2⟩QED.** The dimension claim of ⟨2⟩3 uses the injectivity proved separately in ⟨2⟩4. The identity attains the upper bound for $p=r$. Conjugate the bounded arrows by the chosen $U$'s and apply the four substeps.

**⟨1⟩2.** The prescribed endomorphisms carry the tensor maps, all their arrows and the braiding.

> **⟨2⟩1.** For a word $x=(x_1,\ldots,x_k)$ put $a_x=\bar x_k\cdots\bar x_1$, and $T_q^x$ equal to the successive endpoint maps, adding the punctures in the order $\bar x_1,\ldots,\bar x_k$. Put $W_x=T_1^x$. Then $W_x^*\pi_{a_x}(A)W_x=\rho_{x_1}\cdots\rho_{x_k}(A)$.
>
> **Proof.** V5 gives unitarity including all summands, and V4 step 5 gives $T_q^{p*}\pi_{pq}(A)T_q^p=\pi_q(U_p^*\pi_p(A)U_p)$ for a single endpoint adding $p$. Iterate on a common chart and then use norm continuity.
>
> **⟨2⟩2.** The linear assignment
> $$
>       f:X\to X' \ \longmapsto\ L(f)=W_{x'}^*K(f^\vee)W_x
> $$
> is a fully faithful unitary tensor functor on words, where $X$ and $X'$ are their products in the centre.
>
> **Proof.** Resolve $a_x$ by central isometries $v:w\to a_x$. The operators $W_x^* K(v)^*U_w$ are local by the resolved composition and polarisation of V4 step 5, and their range projections are orthogonal with sum one. They split the product into simple representations by ⟨2⟩1. Step 1 gives exactly the matrix units between equal simple labels. This proves bijectivity. The two contravariances cancel in composition and adjoints are preserved. For tensoring, $T_q^{xy}=T^y_{a_x q}T_q^x$ and precomposition on $q$ is natural by A70.1. On a product of two words this moves $K(f^\vee)$ past the second family, leaving $K(g^\vee\otimes f^\vee)$ for the tensor of arrows $f,g$. More explicitly, for $h:a_{y'}\to a_y$ the common lift of $W_{y'}^*K(h)W_y$ is $T_q^{y' *}K(h\otimes1_q)T_q^y$ by the same simple resolution and polarised squares. Substitute this in $L(f)\rho_x(L(g))$ as in [A75.1 step 4](../charged-braiding.md).
>
> **⟨2⟩QED.** Moving the first charge to the right of the second, the exchange in the separated configuration is the identity because V4 gives $W_{yx}=K(c_{a_x,a_y})W_{xy}$ by consecutive interchanges. The central transpose identity $(c_{X,Y})^\vee=c_{\bar X,\bar Y}$ is [A75.2 step 2](../charged-braiding.md). The formula in ⟨2⟩2 therefore sends the braiding to that identity in the separated order. Use the local changes of endpoint of step 1 and naturality to undo the separation. Finite sums use orthogonal isometries in the properly infinite local factors as in A75.2 QED. Fullness splits the subobjects.

**⟨1⟩QED.** On an interval containing the chosen localisations, the restrictions of $\rho_x$ and its conjugate are irreducible endomorphisms of the factor by line duality and strong additivity at the endpoints. Indeed a relative commutant element there also commutes with the exterior, hence is a line intertwiner. Bring the balanced conjugate solutions of step 2 to that interval. Their squared norms are $d_x$ and the equations restrict there. For irreducible homomorphisms such solutions are standard, and the index is $d_x^2$ by [BKLR §2.2, pp. 9–10](https://arxiv.org/pdf/1407.4793#page=9). This is the dimension argument of [A88.2 step 1](../all-cup-sectors.md) with no character assumption.

## 3. Counting by the inclusion

**Inputs.** Use D1–D2. Use minimal index, additivity of dimension under finite sums and multiplicativity under composition as in [BKLR §2.2, Lemma 2.1 and Corollary 2.2, pp. 9–10](https://arxiv.org/pdf/1407.4793#page=9), commutant invariance and finiteness for intermediate factors as in [Bartels, Douglas and Henriques, Corollary 5.17, p. 316](https://ems.press/content/serial-article-files/36793#page=28) and [Lemma 7.8, p. 334](https://ems.press/content/serial-article-files/36793#page=46). Use [ENO, Proposition 5.4, p. 21](https://arxiv.org/pdf/math/0203060#page=21) and [Proposition 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32) for induction and centre dimension.

**Output D3.** For the multiplicities $m_p=\dim M_p$ and every pair $E$ of separated arcs with complementary interior $F$,
$$
 [B(I):\pi A(I)]=\mathcal D,\qquad
 \mu_A=[A(F)':A(E)]=\mathcal D^2 .
$$
The transportable localised sectors of finite statistical dimension on the time-zero line have braided category $Z(\mathcal C)$, and there are no other irreducible localised sectors. The same holds for DHR sectors on the Minkowski patch.

**⟨1⟩1.** On the unit space, $\pi$ is equivalent as a representation of the neutral net to a sum $\theta$ of dimension $\mathcal D$, localised compactly inside any prescribed $I$.

**Proof.** The closed space carries $m_p$ copies of $\pi_p$. Use the unitary endpoints of V5 in a smaller arc and orthogonal isometries summing in range to one in its unit factor to transport this finite sum to $H_1$. The sum acts identically on the exterior. It is an endomorphism there in the line sense, with normal arc actions. Its dimension on $A(I)$ is $\sum_p m_p d_p$ by D2 and additivity. This equals $\sum_i d_i^2$ by applying ENO Proposition 5.4 to the unit and using preservation of the positive dimension by $F$. The result holds for any choice of cut in the exterior.

**⟨1⟩2.** $[B(I):\pi A(I)]=\mathcal D$.

**Proof.** When the deleted point lies in $I^c$, strong additivity there expresses $A(I^c)$ as the join of the two exterior half-lines. Each is generated by line intervals on which the transported action in step 1 is the identity. Normality gives the same on the join. By interval duality for $A$ the inclusion $\pi A(I)\subset(\pi A(I^c))'$ becomes $\theta(A(I))\subset A(I)$ in step 1. Its index is $\mathcal D^2$. Insert the factor $B(I)=B(I^c)'$ by D1. The two intervening indices are finite, and the upper one is $[B(I^c):\pi A(I^c)]$ by commutant invariance. Spatial Möbius covariance of the pair makes the two equal. Multiply and take the positive square root.

**⟨1⟩3.** The two-interval index is $\mathcal D^2$.

> **⟨2⟩1.** $[(\pi A(F))':\pi A(E)]=\mathcal D^4$.
>
> **Proof.** Insert $B(E)=B(F)'$ by D1. Each of the two indices is $\mathcal D^2$ by step 2, commutant invariance and the spatial tensor structures in D1. For the represented subnet on two components, its multiplication is the restriction of the split product for $B$ to two faithfully normally represented individual factors. Tensor indices multiply here because the two one-interval inclusions are irreducible, their tensor is irreducible by the tensor commutant rule and the tensor of the two balanced conjugate solutions is then standard.
>
> **⟨2⟩QED.** Localise $\theta$ from step 1 in the first component of $E$. The inclusion of ⟨2⟩1 becomes $\theta(A(E))\subset A(F)'$. The lower step to $A(E)$ costs $\mathcal D^2$ by split and the dimension in step 1. Indeed the action on the other tensor leg is identity, and each summand tensored by identity remains irreducible with the same balanced conjugate solution. Divide to obtain the asserted index.

**⟨1⟩4.** The line net is completely rational with modular PCT in [Kawahigashi, Longo and Müger (KLM), Definition 8, p. 10 and (4), p. 11](https://arxiv.org/pdf/math/9903104v2#page=10).

**Proof.** Strong additivity at infinity identifies the two half-lines with the circle complement in the duality statement and identifies the indices on the line. Irreducibility, duality, strong additivity, split and finite two-interval index follow from D1 and step 3. Use the two continuous commuting light translations of D1 step 2. They fix the vacuum, and their generators are nonnegative by W36 Theorem 7(4), equivalently by the parabolic limit of positive conjugates of ray rotations. In light coordinates the right wedge is $(0,\infty)\times(-\infty,0)$, so positive first-ray translations take it inside itself. Positive second-ray translations do the same for the opposite wedge. Every relatively compact box there fits in a time-zero diamond of a bounded interval in the corresponding half-line. Thus the wedge joins are the half-line algebras, with cyclic separating vacuum. Physical energy has simple ground and trace-class heat at all positive times by (H). Only the modular reflection argument is needed from [L76 §2](../rational-time-zero.md) and [A88.1 steps 1–2 and QED](../all-cup-sectors.md), using real line coordinates on the two rays. No positivity of spatial momentum is required.

**⟨1⟩5.** The punctures exhaust the localised sectors.

**Proof.** By [KLM Theorem 33, p. 24](https://arxiv.org/pdf/math/9903104v2#page=24) the sum of squared dimensions of all finite-dimensional irreducible sectors is $\mu_A$. The inequivalent simples of D2 already contribute $\sum_p d_p^2=\mathcal D^2$ by ENO Proposition 8.12. [KLM Corollary 39, p. 27](https://arxiv.org/pdf/math/9903104v2#page=27) gives decomposition into finite-dimensional sectors. Use D2 for the braiding.

**⟨1⟩QED.** In the Minkowski patch, time-zero diamonds are cofinal, and the exterior wedges of each such diamond are generated by the diamonds of the two exterior half-lines. Thus a patch-localised representation satisfies the line selection criterion. The line representations just found extend by D1 and are equivalent to the vacuum on the exterior by V5. Move a time-zero diamond onto any prescribed bounded double cone by independent affine transformations on the light rays. The intertwiner and exchange statements then agree on the cofinal algebra as in [A88.2 step 3 and QED](../all-cup-sectors.md). Steps 1–5 give the other conclusions.

## 4. Which fusion category has this centre?

**Inputs.** Use the inclusion and line category in D1–D3. Write $I_\mathcal C$ for the right adjoint of $F$. For endomorphisms localised in a fixed arc with clearance use the field space
$$
 \Phi(\rho)=\{b\in B(I) : b\pi(\rho(a))=\pi(a)b\quad(a\in\mathfrak A)\}.
$$
For an arrow $T:\rho\to\sigma$, the contravariant map is $b\mapsto b\pi(T)$. For $\rho,\sigma$ use the product $(b,c)\mapsto c b$ in $\Phi(\rho\sigma)$. Intertwiners needed for this definition lie in $A(I)$ by D2. Use [Davydov, Müger, Nikshych and Ostrik (DMNO), Lemma 3.5 and (13)–(14), pp. 8–9](https://arxiv.org/pdf/1009.2117v2#page=8) for the representable functor and [§3.3, (16), p. 9](https://arxiv.org/pdf/1009.2117v2#page=9) for the right-module tensor convention.

**Output D4.** On transporting the physical category by D2, the functor with its unit and product is naturally isomorphic to
$$
        X\longmapsto\operatorname{Hom}_{\mathcal C}(FX,1)
$$
with ordinary tensoring of morphisms. Thus the represented algebra object is the canonical $I_\mathcal C(1)$ as an algebra. Taking its right modules with the DMNO tensor convention recovers $\mathcal C$ up to monoidal equivalence.

**⟨1⟩1.** For simple $x$, $p=\bar x$, the map $\eta\mapsto D^{p,\eta}(U_p)$ of C2 identifies $M_p$ with $\Phi(\rho_x)$.

> **⟨2⟩1.** The displayed fields satisfy the required intertwining relation.
>
> **Proof.** The polarised sandwich in V4 and unitarity in V5 give $\pi_{pq}(a)T_q^p=T_q^p\pi_q(\rho_x(a))$. Resolve by the maps $K(v)$ which intertwine every neutral action. Use C1 (2) on every incoming multiplicity vector. C2 gives membership in $B(I)$.
>
> **⟨2⟩QED.** For any $b\in\Phi(\rho_x)$, restrict its input to the unit summand and precompose by $U_p^*:H_p\to H_1$. The result intertwines $\pi_p$ into $\pi$ on the whole line. D2 gives exactly $\xi\mapsto\xi\otimes\eta$ for a unique $\eta\in M_p$, including zero multiplicity. By C2 the displayed field has this same restriction before precomposition. The difference kills the separating vacuum of $B(I)$.

**⟨1⟩2.** For arbitrary tensor words the field at $\eta:1\to Fa_x$ on the unit input is the contraction of $W_x$ with $\eta$, and precomposition by $L(f)$ takes $\eta'$ to $F(f^\vee)\eta'$.

**Proof.** For a resolution $v:w\to a_x$ this contraction sends $k\in H_{a_x}$ to $\sum_{w,v} K(v)k\otimes Fv^*\eta$. It is independent of basis by opposite unitary changes on the two legs. The resolved endpoint $K(v)W_x$ is a local charge-$w$ endpoint by V4 step 5. With the multiplicity vectors just given, C2 constructs the field in $B(I)$ and the same intertwining argument as step 1 applies. Every field has this form by the matrix-unit decomposition of D2 on its vacuum column. For $f:X\to X'$, substitute $W_{x'}L(f)=K(f^\vee)W_x$. Resolving both words and contracting the ordinary matrix coefficients of $f^\vee$ gives the asserted map, since precomposition on $K$ places the arrow on the other multiplicity leg without complex conjugating its coefficients. Equality on the vacuum column determines the fields by separation.

**⟨1⟩3.** Under $\eta\mapsto\eta^\vee:FX\to1$ the multiplication in the input becomes the tensor product of the two downstairs arrows.

**Proof.** For $X,Y$ the new source is $\overline{XY}=\bar Y\bar X$. By C1 (4) and V4, applying the $X$ field first and the $Y$ field second contracts the family for $XY$ with $\eta_Y\otimes\eta_X$. Its transpose is $\eta_X^\vee\otimes\eta_Y^\vee$ by nested evaluations. The transpose is linear and uses the coherent double-dual identification. Likewise the rule in step 2 transposes to precomposition by $Ff$. The unit field is the identity. Add finite sums and split subobjects by the matrix units of D2.

**⟨1⟩4.** The physical product is natural and unital.

**Proof.** With $b\in\Phi(\rho)$ and $c\in\Phi(\sigma)$, $cb\,\pi(\rho\sigma(a))=\pi(a)cb$ by the two intertwining identities. For $T:\rho\to\rho'$, $S:\sigma\to\sigma'$ and $b,c$ for $\rho',\sigma'$, one has $c\pi(S)b\pi(T)=cb\pi(\rho'(S)T)=cb\pi(T\times S)$. The tensor of arrows has exactly this order by D2. Multiplication in $B(I)$ gives associativity and the unit. This is the calculation of [S2](../reviews/reconstruction/sectors-review.md).

**⟨1⟩QED.** By steps 1–4 the multiplication in DMNO (13)–(14) is exactly the one just measured. This identifies the represented algebra object with $I_\mathcal C(1)$ as an algebra. The last, oriented reconstruction assertion uses the braided part of D2 and the following independent calculation.

## 5. Fixing the tensor order

**Inputs.** Let $\mathcal Z=Z(\mathcal C)$, $Q=I_\mathcal C(1)$ with multiplication $m$, unit $u$ and counit of adjunction $\epsilon:FQ\to1$. Use $F(c_{X,Y})=e^X_{FY}$ with $e^X_a:FX\,a\to a\,FX$ in the convention of A1. This is also the convention explicitly used in [DMNO Lemma 3.5, last lines of pp. 8–9](https://arxiv.org/pdf/1009.2117v2#page=8). Take right modules with left action on a right module $M$ given by $r_M c_{M,Q}^{-1}$, the minus convention of DMNO (16).

**Output D5.** With the exchange convention of D2, the recovered right-module category with this tensor product is monoidally equivalent to $\mathcal C$ in the original order.

**⟨1⟩1.** The physical braiding transports to $c$ with these half-braidings.

**Proof.** Place $x$ on the right, $y$ on the left. Put $p=\bar x,r=\bar y$. The naturality identity $e^p_X(1_{Fp}\otimes t)=(t\otimes1_{Fp})(1_{Fr}\otimes e^p_X)(e^p_{Fr}\otimes1_X)$ for a left coupon $t:Fr\,X\to X$ gives $T^p_r U_r=K(c_{p,r})T^r_p U_p$ by the common-chart comparison of V4 and A70.3 (3). Thus $W_{yx}=K(c_{\bar x,\bar y})W_{xy}$. By the transpose identity of A75.2 step 2 and D2, $L(c_{x,y})$ is the identity in this separated configuration. This is the chosen physical exchange, and transport takes it to general configurations.

**⟨1⟩2.** On free right modules $XQ$ the assignment $XQ\mapsto FX$ is fully faithful when a map $XQ\to YQ$ determined on generators by $a:X\to YQ$ is sent to $(1_{FY}\otimes\epsilon)F(a)$.

> **⟨2⟩1.** This gives a linear bijection of arrow spaces.
>
> **Proof.** The module map is $(1_Y\otimes m)(a\otimes1_Q)$, recovered from its restriction along $1_X\otimes u$. Bend $Y$ to identify $\operatorname{Hom}_{\mathcal Z}(X,YQ)$ with $\operatorname{Hom}_{\mathcal Z}(\bar Y X,Q)$. Apply adjunction to obtain $\operatorname{Hom}_{\mathcal C}(F(\bar Y X),1)$, then bend back to $\operatorname{Hom}_{\mathcal C}(FX,FY)$. These three bijections give the displayed arrow by naturality of the evaluation.
>
> **⟨2⟩QED.** The identities $\epsilon F(m)=\epsilon\otimes\epsilon$, $\epsilon F(u)=1$ follow from D4 or DMNO (13). Applying them to the composite on generators gives the composite of the displayed arrows and preserves identities.

**⟨1⟩3.** The product of free modules is $XQ\otimes_Q^- YQ\simeq XYQ$ and the induced arrow tensor has the original order under step 2.

> **⟨2⟩1.** The identification is induced by $(1_{XY}\otimes m)(1_X\otimes c_{Y,Q}^{-1}\otimes1_Q)$ on $XQYQ$.
>
> **Proof.** On $YQ$ the left action is $(1_Y\otimes m)c_{YQ,Q}^{-1}=(1_Y\otimes m)(c_{Y,Q}^{-1}\otimes1_Q)$ by the hexagon and $m c_{Q,Q}^{-1}=m$. The displayed map is balanced by associativity of this action. Its inverse inserts the unit in the first module and takes the balanced quotient. The two composites are identity by the unit and balancing, respectively. The associativity and unit diagrams commute since on generators with inserted units both ways give the identity on the ordered generator word, and these generate the free module.
>
> **⟨2⟩QED.** For generators $a:X\to X'Q$ and $b:Y\to Y'Q$, tensor and then apply ⟨2⟩1 to their targets. After forgetting, use $\epsilon F(m)=\epsilon\otimes\epsilon$ and
> $$
>        (1_{FY'}\otimes\epsilon)F(c_{Y',Q}^{-1})
>                         =\epsilon\otimes1_{FY'} .
> $$
> This is naturality of the inverse $e^{Y'}_{FQ}$ at the downstairs arrow $\epsilon:FQ\to1$. The result is the tensor of the step 2 images of $a,b$ in that order. The unit maps to $1$.

**⟨1⟩QED.** Every right module is a summand of a free one by semisimplicity and the action map, using DMNO Lemma 3.5 and §3.3. Every downstairs simple $i$ is a summand of $F I_\mathcal C(i)$ by [ENO Proposition 5.4, p. 21](https://arxiv.org/pdf/math/0203060#page=21). Split idempotents in the fully faithful tensor functor of steps 2–3. This gives the equivalence in the indicated order, independent of choices of splittings up to monoidal isomorphism.

**Scope.** This is reconstruction from the represented inclusion, with the two exterior components used for localisation. It is not a classification of solitons with arbitrary behaviour at infinity. No chiral character list, chiral rationality, spectral identification of an individual named CFT, preferred continuum basis or exact inter-size embedding is asserted. The unitary fusion data enter in the microscopic observables, and the analytic hypotheses constrain the Hamiltonian. This implication supplies no general rule to find such a Hamiltonian.
