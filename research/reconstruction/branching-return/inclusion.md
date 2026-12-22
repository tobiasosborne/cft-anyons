# Are all local actions obtained in the same comparison?

*PR150.13–14 · Proposed · GPT-6.3 Astra, 22 December 2026. [Guide](README.md) · [Readout](readout.md) · [Word and height generators](operations.md)*

**Question.** Could arbitrary sequences of local matrices add further observables to the nets of [PR150.11–12](operations.md), or make their products depend on the choice of size subsequence? Work in their slot comparisons on the ordinary multiplicity space. This part treats both the original row family of (1) and the density (19), always after recovery on the full physical space. There is no product assertion for a single retained partial trace.

## 1. Completeness and charged covariance

**Inputs PR150.13.** PR150.1–6, PR150.8–12. For a lifted line arc $I\Subset(0,1)$ let $\mathcal F_h(I)$ be the weak operator closed linear span on $\mathcal H$ of its line-local products of grade $h$, **without** group averaging. Use compact supports inside $I$. Here $1$ as a subscript on $\mathcal F$ denotes the identity group element. $\mathcal F_1(I)$ acts on the whole joint space and need not be invariant under $G$ element by element. For other lifts transport by (20) from a line interval, keeping its lift. Use [W36 Lemmas 1–3 and 6](../../dimer-conformal.md), [R31.2](../../modular-arcs.md#2-the-action-on-arcs) and the bounded strong-star approximation argument of [T28.3 step 4](../../exceptional-heights.md#3-what-common-heat-makes-accessible) using Kaplansky density and continuous clipping.

**Output PR150.13.**

1. On a lifted arc the $\mathcal F_h$ are precisely the inner limits of the bounded families (21). On ordinary arcs the joint word and closed height inner limits are precisely $\mathcal A_{\rm all}$ and $\mathcal B$ of PR150.11. Here inner limits allow **all** subsequential weak limits of bounded operations supported in compact subarcs, taking the weak closed linear span. Each resulting contraction has representatives on the whole schedule, in the indicated open arc, converging strongly with adjoints. On a smaller fixed arc these representatives may be chosen inside any prescribed slightly larger arc. The same holds for all fixed products and for time translates in the full physical comparison.
2. With the common projective representation of PR150.12, any pair $f$ of lifted orientation-preserving circle diffeomorphisms satisfying $f O_I\subseteq O_J$ on the cover gives
$$
 \operatorname{Ad} U(f)\,\mathcal F_h(I)\subseteq\mathcal F_h(J),
 \qquad O_I=I\times(-I)                                                 \tag{28}
$$
in the two ray coordinates in turns. The represented word net is covariant on all sectors and its inclusion in the regular-height net is covariant. Equation (28) transports the actual charged fields as members of the indicated local spaces. It does not assert that a transformed smooth source remains a single polynomial times a gauge path.

**⟨1⟩1.** The prescription on lifted arcs is consistent. The restriction $\mathcal F_1(I)|_{\mathcal H_1}$ is $\mathcal C_0(I)$ on the untwisted spin space.

> **⟨2⟩1.** Translation without winding in the line chart gives the corresponding translated profiles.
>
> **Proof.** Translate a line product with compact support by $s$ so that both its original and translated supporting intervals lie in $(0,1)$ in the chosen lift. First take $s_n=j_n/n\to s$. In (21), a positive shift wraps a prefix of cells that were on the right, with output and input group matrices $Y(hg)$ and $Y(g)^*$. Their product is $Y(h)$ on the new prefix. No support cell crosses the cut. In the internal spin matrix every test and the changing part of the path are translated by $s_n$. The plateau is extended constantly. For a negative displacement the inverse shift cancels that same prefix. This is the shifted unwrapped rule. For varying $s_n$ the fields converge by PR150.5 step 1 with uniformly converging profiles. The translated paths converge smoothly, and (12) is uniform by its derivative bounds. The subsequence argument of PR150.5 steps 3–4 therefore gives the limit for the translated path including its phase. Use (20) on the other side of the finite translation identity.
>
> **⟨2⟩2.** Translating from different line charts to the same lifted arc gives the same spaces.
>
> **Proof.** Subtract the two real displacements in ⟨2⟩1 to compare the original line intervals. The same argument with compact subarcs proves isotony for each grade in the lifted order. On $\mathcal H_1$ the full spatial turn is identity. Thus for grade one acting on that space, allowing all translates as in PR150.11 gives exactly the restriction of the line-generated algebra. It is a von Neumann algebra there since $\mathcal F_1$ is a unital star algebra after weak closure by separate weak continuity and the restriction is to a reducing subspace.
>
> **⟨2⟩QED.** The displacements in ⟨2⟩2 are real on the cover. A full winding need not be identity for arbitrary charged products.

**⟨1⟩2.** In any one line chart the restriction in step 1 is faithful. For any one pure path $V_h=D(q_h)$ in the arc with $b=0$ and grade $h$,
$$
       \mathcal F_h(I)=V_h\mathcal F_1(I).                               \tag{29}
$$

**Proof.** A pure grade-$g$ path strictly to the left of $I$ identifies $\mathcal H_1$ unitarily with $\mathcal H_g$. It commutes with all grade-one products in $I$ by (11), since the right-hand grade is one. This proves faithfulness and the same identification on every smaller interval. For (29), multiply by $V_h^*$ on the left. Products of line-local marks and their adjoints remain local, and grades multiply, also in weak spans by separate weak continuity. Apply these statements in both directions. The assertion transports to every lifted chart by step 1.

**⟨1⟩3.** All subsequential weak limits in output 1 belong to the stated spaces.

> **⟨2⟩1.** For (21) in a line chart first take grade one.
>
> **Proof.** A weak cluster operator preserves each input grade. On $\mathcal H_1$ it commutes with $\mathcal C_0(I')$ for the open complementary arc by ordinary spin locality and the strongly converging representatives of PR150.11. Indeed one passes one weakly and one strongly converging factor through the commutation, using strong convergence of adjoints as well. By PR150.12 duality the restriction lies in $\mathcal C_0(I)$. In each other grade it has the same identification by the pure path strictly to the left in step 2, since (21) of grade one acts only on its own segment and is the same matrix on every input grade. Thus the cluster operator is the lift in $\mathcal F_1(I)$.
>
> **⟨2⟩2.** For a nonidentity grade multiply by the adjoint of a fixed path inside $I$ with that grade.
>
> **Proof.** Its finite matrices are (21) unitaries, converge strongly with adjoints, and cancel the prefix, leaving precisely the case of ⟨2⟩1. Use (29) and then step 1 to transport the argument to any prescribed lift using the corresponding integer shifts.
>
> **⟨2⟩3.** The assertion holds for all categorical words and closed height matrices.
>
> **Proof.** On $\mathcal H_1^G$ and $\mathcal H^G$ respectively the same complementary commutation as in ⟨2⟩1 applies by PR150.11 and gives the result by PR150.12 duality. For the joint word limit, lift its vacuum restriction by the faithful representation of PR150.11 step 4. Both this lift and the cluster operator commute with every charged line product compactly inside the complementary arc by PR150.11 step 3 and the finite commutation of PR150.9. Their difference kills $\Omega$. Density by PR150.9 step 2 gives equality.
>
> **⟨2⟩QED.** This uses only compact support of the testing generators in the complement. It applies along any subsequence with the slot comparisons specified in the inputs.

**⟨1⟩4.** The resulting spaces admit the claimed bounded representatives, with the full product assertions.

> **⟨2⟩1.** For the algebras $\mathcal F_1,\mathcal A_{\rm all},\mathcal B$, a contraction is the strong-star limit of clipped finite polynomials in the respective local generators.
>
> **Proof.** Use the two-by-two self-adjoint form of Kaplansky density as in T28.3 step 4 and its polynomial approximation argument. Approximate a contraction by polynomials of limiting norm $\le1+o(1)$ and clip each $X$ to $X/\max(1,|X|)$ by right functional calculus. This changes those polynomials by $o(1)$ in norm. A sequence suffices on the separable Hilbert spaces, by testing operators and adjoints on a countable dense list. For a lifted chart first use the unwrapped generators and then translate by step 1.
>
> **⟨2⟩2.** The same clipping at each finite size works, first with a polynomial fixed.
>
> **Proof.** For each polynomial all finite supports eventually fit inside a compact subarc, and the operators are uniformly bounded in size for that polynomial by PR150.11. Products at a compact union of supports are ordinary local operations in a containing compact subarc. For (21) at grade one these are ordinary spin matrices shared by the grades. For heights use the matrix algebra at the fixed endpoints. Clipping preserves the respective finite algebra. It passes to the limit by uniform polynomial approximation of $1/\max(1,\sqrt t)$ on the bounded spectral interval, including under zero extension. Choose increasing size thresholds for accuracy $1/k$ on the first $k$ test vectors for operator and adjoint of the $k$th approximant. This gives contractions with the stated convergence on the whole schedule.
>
> **⟨2⟩QED.** For (21) of any grade use (29) with a fixed unitarily implemented path. For a contraction in a compactly contained arc the supports may all be taken within a fixed larger compact subarc of the requested open interval. The local generators themselves are in the subsequential weak inner limits, and their finite polynomials have the same property. This proves equality with the weak spans in output 1. Bounded strong-star convergence gives convergence of products by telescoping. For real-time factors use PR150.2 step 5 or PR150.8 and compactness of each limiting orbit over a bounded time interval for uniform convergence on vectors.

**⟨1⟩5.** Equation (28) holds locally for grade one on $\mathcal H$ and for the represented words.

> **⟨2⟩1.** If the lifted intervals $I,J$ have closures in a common lifted proper interval $K$, the verifying motion can be chosen compactly supported in $O_K$ in the sense of the two ray supports.
>
> **Proof.** First localise the input to an interval compactly inside $I$. Apply [W36 Lemma 1](../../dimer-conformal.md#2-diffeomorphisms-supported-in-an-arc) on each ray to replace the motion by one supported compactly in $K,-K$ agreeing on a neighbourhood of this smaller box. The remaining motion fixes it there. Its two displacement supports lie in the complementary arcs of the smaller support, with clearance. W36 Lemmas 2–3 and PR150.12 step 3 give word implementers there that commute with **all** charged products in the smaller box. Thus the replacement acts identically on those products. The replacing implementer belongs to $\mathcal A_{\rm all}(K)$ by the same lemmas. Every joint local word on this chart lies in $\mathcal F_1(K)$ by step 3 applied to its compact generators and their finite word representatives.
>
> **⟨2⟩2.** Lift the vacuum inclusion to the common chart.
>
> **Proof.** In $\mathcal F_1(K)$ apply PR150.12 to the restriction on $\mathcal H_1$. Its image is contained in $\mathcal C_0(J)$. The lift in $\mathcal F_1(K)$ is unique by step 2 and is therefore the lift from $\mathcal F_1(J)$. In $\mathcal A_{\rm all}(K)$ apply PR150.12 on $\mathcal H_1^G$ and PR150.11 step 4 in precisely the same way. All these restrictions have their actual Möbius and diffeomorphism actions because the sectors reduce the common implementers. Extend from compact supports by normality.
>
> **⟨2⟩QED.** This proves the two local inclusions, and the argument for grade one works on the whole lifted spin chart.

**⟨1⟩6.** The same local assertion holds for arbitrary grade $h$.

> **⟨2⟩1.** Take $I,J$ as in step 5. For an input product $X$ compact in $I$ of grade $h$, let $k$ be the replacing motion of step 5 and $Z=\operatorname{Ad}U(k)X$. With a pure grade-$h$ path $V_h$ inside $J$, $V_h^* Z\in\mathcal F_1(K)$.
>
> **Proof.** Work in a translated common line chart. Make the replacement agreeing on a slightly larger closed interval $I_0$ around the support with $k O_{I_0}\subset O_J$, using the interiors for open boxes. The implementer is a grade-one word of $K$. Apply (29) and multiplication of grades.
>
> **⟨2⟩2.** On the untwisted spin space the restriction of $V_h^*Z$ commutes with the spin algebra of $J'$.
>
> **Proof.** First take $W\in\mathcal F_1(V)$ for a compactly contained gap interval in $K$ on the right or left of $J$. Then $\operatorname{Ad}U(k)^* W$ belongs to the corresponding gap between $I_0$ and the endpoint of $K$. Indeed the two inverse images in the lifted coordinates $(x_+,x_-)=(t+x,x-t)$ lie on that side of $I_0$ by monotonicity and $k O_{I_0}\subset O_J$. Both images fit in one compactly contained interval of that gap. Apply step 5 with a slightly larger outer chart if needed. If $W$ lies on the right, (11) gives commutation with $Z$ after transporting back. On the left it gives $Z W=(h\cdot W)Z$, since the group action commutes with the implementer. The path $V_h$ obeys the identical relations. Thus $V_h^*Z$ commutes in either gap with all such $W$. Their restrictions give the full ordinary spin algebras there by step 1. These gap tests are also available on enlarging $K$ slightly within the same line chart. Outside the original $K$ commutation on $\mathcal H_1$ follows from ⟨2⟩1 and locality. Together these open sets cover $J'$. They generate $\mathcal C_0(J')$ by inner continuity and generation by arbitrarily short intervals from R31.2, using a Lebesgue number on each compact subarc.
>
> **⟨2⟩QED.** Haag duality on $\mathcal H_1$ gives membership in $\mathcal C_0(J)$. Lift by step 2 inside $K$ and multiply by $V_h$ as in (29). This gives $Z\in\mathcal F_h(J)$. Use step 5's replacement and weak continuity for arbitrary $X$.

**⟨1⟩QED.** For general lifts, carry $O_I$ to $O_J$ first by a chain of equality moves with source and target compact in common lifted intervals, using both directions of steps 5–6. Interpolate the ordered endpoints linearly and subdivide since the lengths remain strictly below one, using a pair of Möbius lifts for each equality. The given inclusion motion composed with the inverse of that chain takes $O_J$ into itself, handled again by steps 5–6. This proves (28) and joint word covariance, which descends on the represented words by their single-valued definition on arcs. The height covariance was proved in PR150.12. The two actions use the same implementers on $\mathcal H^G$. Steps 1–4 give the other assertions.

## 2. Arbitrary fusion channels and the oriented pair

**Inputs PR150.14.** PR150.1–6, PR150.8–13 and the finite convention of [A70.1](../../charged-spectators.md#1-the-finite-family). Use [PR1 §§1–3](../principle.md#2-a-criterion-for-any-unitary-input), its inner-limit construction [PR2 V3–5](../vacuum.md) and its categorical conclusions [PR8 D2–5](../inclusion.md) for the readout (19).

**Output PR150.14.** In a fixed lifted chart the inner limits of the charged coupon families adding a central object $p$ are exactly the equivariant families
$$
       \xi_h\in(Fp)_h\longmapsto Z(\xi_h)\in\mathcal F_h(I)                \tag{30}
$$
linear on $Fp$, with $F$ here the forgetful functor. Equivariance means $Z(k\xi_h)=k\cdot Z(\xi_h)$ with the action of PR150.5. Every such family has uniformly bounded finite coupon representatives converging simultaneously on all labels with adjoints, in the open interval or a slightly larger chart for a compact inner support. Weak cluster statements require uniform bounds on the finite coupons. These claims concern availability of representatives, with no fixed norm budget for a specified family.

On the full schedule $4\mid n$ the fixed transfer and (19) give the same physical time, labelled word and regular-height algebras and oriented inclusion, with the bounded local product convention of PR150.13. In particular with $\pi$ the faithful common word representation on the closed height space the inclusion is irreducible on intervals,
$$
 [\mathcal B(I):\pi\mathcal A(I)]=|G|,\qquad
 \mu_{\mathcal A}=|G|^2,\qquad\mu_{\mathcal B}=1 .
$$
Here $\mathcal A$ is identified with $\mathcal A_{\rm all}$ by faithful vacuum restriction, and $\mu$ denotes the two-interval index as in PR1. The punctures exhaust the irreducible localised word sectors on the cut line and the Minkowski patch. The finite-statistical-dimension sector category is braided equivalent to $Z(\operatorname{Rep}G)$ in PR8's convention, with the first object on the right and its **dual puncture** for the covariant assignment. The oriented inclusion recovers $\operatorname{Rep}G$ in its given tensor order. The abstract sector and inclusion theorem is invoked on a joint subsequence. The identifications of the concrete algebras and generator on the fixed slot spaces are independent of this extraction. No assertion about a single chiral theory or norm-constrained convergence of every finite table is made.

**⟨1⟩1.** At finite size a charged family on all the grade summands is the same data as a coupon $t:Fp X\to X$ on the segment word $X$.

> **⟨2⟩1.** Its component at $\xi_h$ has form (21) with $M=t(\xi_h\otimes\cdot)$, and the converse holds for linear equivariant components of that form.
>
> **Proof.** At the cut use [A70.1](../../charged-spectators.md). With preceding word $W$ the extension $(1_W\otimes t)(e^p_W\otimes1_X)$ acts by $W(h)$ on the prefix because the half-braiding is that of [W66 §1](../../flux-exchange.md). Tensor grades multiply on the left. Conversely choose these matrices on a homogeneous orthonormal basis of $Fp$, and assemble a linear map by the indicated formula. Equivariance of the family is exactly the intertwining identity for $t$. The components have norm at most $\|t\|$, and $\|t\|$ is bounded by the square root of the sum of their squared norms. Indeed prefix actions are unitary and the full grade summands contain all spin inputs.
>
> **⟨2⟩2.** Passing from these components to the resolved A70.1 channels and back uses fixed finite linear combinations of matrix entries on the source multiplicities.
>
> **Proof.** With the ordinary trace inner product on $K_q$, the isometry of a simple isotypic summand is $\operatorname{ev}_q(f\otimes u)=\sqrt{d_q}f(u)$ on homogeneous vectors, placed in the corresponding grade. Schur's lemma gives this normalisation as in PR150.1 step 1. For central isometries $v:w\to pq$ the action of the component on this vector is
> $$
> \sum_{w,v}\sqrt{d_q/d_w}\,
>  \operatorname{ev}_w\big(K(v)T_q(t) f\ \otimes\ (Fv)^*(\xi_h\otimes u)\big).
> $$
> Use the extended coupon of ⟨2⟩1 when there is a prefix. This follows by resolving the identity of $pq$. Conversely substitute a finite expansion of $Fv\,z$ in place of $\xi_h\otimes u$, for a unit vector $z\in Fw$, and use orthogonality of the central isometries. This recovers the indicated channel, with its scalar removed.
>
> **⟨2⟩QED.** The same identities hold in rotated charts by the recut of A70.1 step 3. Multiplicities and changes of coupling basis are retained throughout. For a nonsimple source use its finite direct sum.

**⟨1⟩2.** Equation (30) gives precisely the inner limits in the assertion.

**Proof.** Apply PR150.13 to each of the finitely many components of step 1. For a fixed lift the same sequence of rotations is used on input and output to place the chart. Equivariance passes to weak cluster limits because the finite simultaneous action is exactly the slot action on the boxes. Conversely take uniformly bounded strong-star representatives for a homogeneous basis of (30) and extend linearly. Enlarge the finitely many approximating supports at each size to one common segment in the prescribed interval. Each component still has (21) there. Average the family by $|G|^{-1}\sum_{k\in G}k\cdot Z_n(k^{-1}\,\cdot\,)$, where the outer dot denotes conjugation on the whole operator. This preserves the prescribed grades, support, uniform boundedness and strong-star limit. Apply step 1 in reverse and then its channel formula. Products use bounded strong convergence with adjoints. Smooth marks, their products and linear combinations give a weakly dense set in each grade by construction, with arbitrary finite resolutions implemented by this averaging.

**⟨1⟩3.** A PR1 extraction for (19) can be placed in these very same label spaces without changing any of its inner algebras.

> **⟨2⟩1.** After a further subsequence the ordered comparison of each simple $p$ is unitarily identified with the corresponding slot multiplicity space.
>
> **Proof.** The flip embedding is grade- and $G$-equivariant by PR150.5, so it induces multiplicity isometries by step 1. Every fixed bounded-energy band lies in a fixed finite box by PR150.9 step 5. Conversely every fixed finite list of patterns is eventually present at bounded energies and their isotypic components have that property. On a given label each fixed ordered energy index that remains bounded therefore has a convergent subsequence of unit eigenvectors in the slots. Extract diagonally over such indices and the finite label set. Their limits are orthonormal eigenvectors with the same limiting energies by the finite-box diagonal convergence of PR150.8. There is no missing subspace. Indeed any fixed pattern in a multiplicity basis lies in a bounded band, whose rank is uniformly bounded by the heat estimate, so only a fixed finite initial list of ordered eigenvectors is needed. Passing to the limit puts the pattern in their span. Such a pattern basis can be obtained by decomposing each finite orbit of occupation subspaces under the finite group, keeping all equal-energy degeneracies, or by taking the finite-dimensional energy eigenspaces within the boxes. These decompositions are independent of size on a fixed box when made at fixed occupations in the $\alpha$ eigenspaces. Increasing boxes exhaust the multiplicity spaces.
>
> **⟨2⟩2.** The change of comparisons preserves weak limits of bounded families, and strong limits with adjoints.
>
> **Proof.** Identify limiting vectors by ⟨2⟩1. On each finite linear combination of ordered basis vectors the finite change of coordinates converges in norm by that construction. Its adjoint converges on their limiting images by the same norm estimate. Extend by density and the contraction bound. In matrix entries this identifies all weak cluster operators, and it identifies norm convergence on each physical input in both directions. Use identical changes on the spectator multiplicities and on the fixed closed copies in (24).
>
> **⟨2⟩QED.** By PR150.13 the weak inner limits on **every** subsequence give exactly the displayed algebras and admit simultaneous strong-star representatives. Thus the inner algebra convention in PR1 §2 and PR2 V4 gives that same result after the identification. The common time in radians is $E/(2\pi)$ by PR150.8. In turns it is $E$.

**⟨1⟩4.** The index, sector, orientation and spacetime assertions follow for these concrete nets.

**Proof.** Apply PR1 §2 to (19) by PR150.8–10. Its algebraic consequences use the physical operations, including the fixed multiplicity product of PR7 C1, and its right-module reconstruction in PR8 D4–5. They transfer by step 3 with $\mathcal D=\sum_{\rho\in\operatorname{Irr}G}(\dim\rho)^2=|G|$. The covariant variance is PR8 D2 step 1. The time-zero algebras and the time determine the diamond algebras by W36 Proposition 8 as used in PR150.12. Hence the spacetime assertions concern the same pair. By PR150.6, PR150.8 and PR150.13 the same limiting words, algebras and time are obtained from the original marked transfer family, including products of chosen representatives with their adjoints.

**⟨1⟩QED.** Steps 1–2 establish the channel comparison. Steps 3–4 use an extraction only to invoke the categorical theorem for an already identified pair. The full schedule statement concerns that pair in the prescribed slots. It does not identify raw bounded weakly convergent products with products of their weak limits.
