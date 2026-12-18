# Does closing an ordinary path commute with taking the physical limit?

*18 December 2026. PR7 (C1–C3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/path-review.md) · [Proof guide](README.md).*

An endpoint on a punctured ring becomes a genuine local height matrix when its central line can start in a copy of the tensor unit. The same calculation works in every fusion category with the unitary conventions below. The Hamiltonian does not acquire a seam term, a mark or a register.

## 1. A finite decomposition including the product

**Inputs.** Let $\mathcal C$ be a unitary fusion category, $F:Z(\mathcal C)\to\mathcal C$ the forgetful functor. Use spherical duals and the half-braiding $e^p_a:Fp\,a\to a\,Fp$ of [A1 §1](../annulus-lattice.md). Let $X$ be the word in a segment, $W$ the remaining word, and
$$
 \mathcal K(XW)=\bigoplus_a\operatorname{Hom}(a,aXW)
      \simeq\bigoplus_{p\ \mathrm{simple}}\operatorname{Hom}(Fp,XW)\otimes M_p,
 \qquad M_p=\operatorname{Hom}(1,Fp).
$$
Use the unitary $\Psi$ and scalar products of [L3 §2, items 1–4](../tube-paths.md). In particular an orthonormal basis vector $\eta\in M_p$ satisfies $\eta^*\eta=d_p1$ with $d_p=d_{Fp}$. A height matrix on $X$ is a tuple $D=(D_a)_a\in\bigoplus_a\operatorname{End}(aX)$ acting by postcomposition, with identity on $W$. This fixes both endpoints of the segment and the exterior. Use [T28.1 step 1](../exceptional-heights.md) for the path interpretation and [A70.1](../charged-spectators.md) for $T_q^p(t)$, adding a charge by $t:Fp X\to X$. Use $v:w\to pq$ in an orthonormal resolution of $pq$ by central isometries, and $K(v)$ for precomposition by $Fv$.

**Output C1.** Put
$$
 D_a^{p,\eta}(t)=(1_a\otimes t)(e^p_a\otimes1_X)(\eta\otimes1_{aX}).
                                                                    \tag{1}
$$
This has norm at most $\|\eta\|_{\mathcal C}\|t\|$, where the first norm is the morphism norm before the $M_p$ rescaling. The action in the puncture decomposition on input $f\otimes\phi$ of label $q$ is
$$
   \sum_{w,v:w\to pq} K(v)T_q^p(t)f
                        \ \otimes\ Fv^*(\eta\otimes\phi).             \tag{2}
$$
Here $Fv^*$ denotes $(Fv)^*$. For chosen bases of the $M_p$ every height matrix is a unique sum of (1). Its coefficients obey
$$
 \|t_{p,\eta}\|\le\sqrt{d_p}\,\max_a\|D_a\|.                          \tag{3}
$$
In a common segment, the product $D^{p,\eta}(t)D^{r,\zeta}(u)$ has charge-$w$ contributions obtained by summing
$$
       D^{w,Fv^*(\eta\otimes\zeta)}
             \big(t(1_{Fp}\otimes u)(Fv\otimes1_X)\big),
               \qquad v:w\to pr .                                  \tag{4}
$$
The formula is linear in the displayed multiplicity vector, even when it is not normalised.

**⟨1⟩1.** Equation (1) is local with the asserted bound. Its enlargement to the left by $L$ agrees with using the extended coupon $(1_L\otimes t)(e_L^p\otimes1_X)$.

**Proof.** Each entry is an endomorphism of $aX$ by the types. Use the unitary crossing for the bound. On $aLX$ the two crossings combine to $e^p_{aL}$. Decompose $aL$ into simples by isometries and use naturality on these isometries. This acts by (1) at the intermediate height, leaving the preceding path unchanged. Extension to the right tensors the identity.

**⟨1⟩2.** The action is (2).

**Proof.** Apply (1) to the $a$ entry of $\Psi(f\otimes\phi)$. Remove the common scalar $\sqrt{d_a}/\sqrt{\dim\mathcal C}$, where $\dim\mathcal C=\sum_a d_a^2$. The composite is
$$
 (1_a\otimes T_q^p(t)f)e^{pq}_a((\eta\otimes\phi)\otimes1_a).
$$
Indeed $e_a^{pq}=(e_a^p\otimes1_{Fq})(1_{Fp}\otimes e_a^q)$ and $f$ acts on the $Fq$ leg. Insert $\sum_v Fv\,Fv^*=1_{F(pq)}$ after $\eta\otimes\phi$, pass $Fv$ through the crossing by centrality and restore the scalar. Apply L3 item 1 on each output. No extra dimension weight occurs.

**⟨1⟩3.** All tuples have the asserted unique expansion.

**Proof.** Bend $D_a$ into $(D_a\otimes1_{\bar X})(1_a\otimes\bar R_X)\in\operatorname{Hom}(a,aX\bar X)$ and multiply by the same nonzero scalar as in step 2. Bending is bijective by the conjugate equations. On (1) this is exactly L3 item 1 for the word $X\bar X$, with vector $(t\otimes1_{\bar X})(1_{Fp}\otimes\bar R_X)$ and multiplicity $\eta$. This second bend is also bijective. Apply unitarity of L3 on the sum.

**⟨1⟩4.** The inverse bound (3) is independent of the word length.

> **⟨2⟩1.** For the expansion in step 3 and an auxiliary complementary word $W$ containing every simple,
> $$
> \sum_{p,\eta} t_{p,\eta}^\sharp t_{p,\eta}^{\sharp *}
>                  \le (\max_a\|D_a\|)^2 1_X .
> $$
>
> **Proof.** Restrict the input to the unit puncture in step 2. The different $p,\eta$ outputs are orthogonal with the L3 normalisations. By A70.1 their squared norm operators on the unit input are the represented summands in this formula. The representation of $\operatorname{End}(X)$ on $\operatorname{Hom}(1,XW)$ is faithful because every simple of $X$ has its dual in $W$. Use contractivity of postcomposition by the tuple after dividing by its norm, treating zero separately.
>
> **⟨2⟩QED.** The expansion belongs to the segment alone, so the auxiliary $W$ may be a direct sum of all simples. Positivity bounds each $\|t^\sharp\|$ by the tuple norm. The double conjugation of [A54.2 (3)](../arc-fields.md) costs at most $\sqrt{d_p}$ on the way back.

**⟨1⟩QED.** Multiply (1) twice. The second application introduces $Fp$ to the left of the $Fr$ leg, so the result uses $e_a^{pr}$ and $t(1_{Fp}\otimes u)$. Insert the central resolution as in step 2. This gives (4). Steps 1–4 prove the remaining claims.

## 2. The algebra of operations after closure

**Inputs.** Take the spatially local word Hamiltonian and joint extraction in [V3–V4](vacuum.md), with the simultaneous families there. Equivalently for the next argument one may start directly with the conclusions of [A68.1 and §3](../charge-support.md), [A70.2–3](../charged-spectators.md) and [A85.2](../vacuum-exhaustion.md) for the ordinary uniform cups below two. Use a single choice of coordinates in each puncture, with the same copy attached to each multiplicity. On the closed ring the Hamiltonian is the cyclic sum of the same words and uses the same scalar subtraction. The physical closed space is
$$
 \mathcal H^{\mathrm{cl}}=\bigoplus_p H_p\otimes M_p,\qquad
 D^{\mathrm{cl}}=\bigoplus_p D_p\otimes1_{M_p} .
$$
Let $\mathcal B(I)$ be the inner physical algebra from all finite height operations in the arc, with the two equivalent definitions of [L83.3 (5)](../local-time-limit.md). For an endpoint $B:H_1\to H_p$ implemented with its family inside $I$ let $D^{p,\eta}(B)$ denote (2) using that family. The letter $D$ with a charge superscript denotes a field, distinct from the energy $D^{\mathrm{cl}}$.

**Output C2.** On a common extraction, $\mathcal B(I)$ is generated by the $D^{p,\eta}(B)$ on compact subarcs. The vacuum is cyclic and separating for every such $\mathcal B(I)$. Fixed ordered products, adjoints and physical time translates are implemented with no intermediate energy projection. Their equal-chart multiplication is (4) with the corresponding resolved physical composites. On the unit-puncture input the action of a generator is exactly $\xi\mapsto B\xi\otimes\eta$.

**⟨1⟩1.** The stated closed space and Hamiltonian are the heat comparison, and the two definitions of the inner algebra can be used.

**Proof.** L3 items 1–4 intertwine the unwrapped and periodic terms, including the ordinary path rotation, with the direct sum of the puncture Hamiltonians. Use finite multiplicities for the trace-norm heat limit and physical time. Height operations on separated arcs commute by the fixed-endpoint path description of C1. Apply L83.2–3 on a further extraction preserving the same ordered coordinates. One may simultaneously keep the inner nets already chosen, by the two inclusions in L83.3 (5).

**⟨1⟩2.** Each generator in the output is implemented, including its adjoint and products.

**Proof.** Choose bounded simultaneous coupon representatives as in V4 step 5 or A70.2. The finite sum (2) involves fixed linear maps on the multiplicity spaces. Full-output convergence of each channel and adjoint gives the same for this sum. Products and real-time translates follow by [L60 §2](../thermal-probes.md). For common charts (4) passes by the composition statement of V4 or A70.3. On $q=1$ the canonical resolution of $p1$ gives the claimed unit input.

**⟨1⟩3.** Every weak cluster point from a compact subarc belongs to the generated algebra on $I$.

**Proof.** For sufficiently large $N$ the complementary word contains all simples by generation and the unit summand. Thus the represented segment algebra is faithful by decomposition into endpoint heights, or one lifts finite contractions by zero on unrepresented summands. Apply C1 with its fixed finite list and bound (3). Select all weak tuple limits on a further subsequence. V4 step 5 or the compact-ball selection and averaging in A70.2 steps 1–2 implements these tuples on the selected comparison with supports still inside $I$. By (2) their sum is the original weak limit, including every multiplicity. For a support crossing a chosen cut use a chart whose cut is elsewhere. The countable basis can include charts with a countable dense set of cuts and the actual recut finite maps in the same original Hilbert coordinates. All equalities are in a chosen chart. No assertion identifying endpoint choices after winding is needed.

**⟨1⟩4.** The vacuum is cyclic and separating.

**Proof.** With $q=1$ apply V4 (4) or A85.2 for each $p$ and each basis vector in $M_p$. Their orthogonal direct sum gives density from any open arc. Commutation with the operations in a disjoint open arc gives separation.

**⟨1⟩QED.** Steps 2–3 give the two inclusions by the inner descriptions. Steps 1, 2 and 4 give the other conclusions. The neutral generators are the represented common words. The additional generators use the local height at the entrance and the multiplicity maps in (2), not any global sector test.

## 3. Conformal consequence

**Inputs.** In C2 impose the V5 gap with a simple isolated unit ground on the whole joint sum and the local stress actions of [R34.1](../cup-conformal.md) on the joint spaces. More precisely, require strongly continuous projective actions of the two diffeomorphism covers preserving each $H_p$, an honest Möbius restriction fixing $\Omega$, nonnegative ray rotation generators summing to the actual physical energy, and compactly supported ray flows implemented in the joint neutral interval algebras. Use the local stress and integration conditions of [W36 §1, V1–V3](../dimer-conformal.md) where applicable, with V1–V2 verified below. Assume the heat bound (H) of [P1](separation.md) for the final duality conclusion.

**Output C3.** The full height algebra gives a conformal vacuum net on the cylinder with the actual physical Hamiltonian and single-interval duality. Under (H) the two complementary joins are equal to one another’s commutants. With the factor property of D1 this gives two-interval index one. In particular the ordinary uniform cup prescription with the input and assumptions of [R63](../uniform-conformal.md) gives these conclusions on joint subsequences. No chiral branching rule is assumed.

**⟨1⟩1.** All hypotheses of [R31.2](../modular-arcs.md) hold on the closed space.

**Proof.** Amplify each sector's action by $1_{M_p}$. The projective multiplier is common since the action was on the joint space. All local implementers belong to the height net by C2, including the neutral generators. C2 gives cyclicity and separation. Inner continuity, isotony and locality follow from C2 step 1. Finite multiplicities of energy follow from the heat comparison. The only ground is the unit ground, since $\dim M_1=1$ and the other sectors have the assumed positive gap.

**⟨1⟩2.** The height net has the claimed conformal action and time.

**Proof.** Apply R31.2 for geometry, generation by short intervals, duality and the identity spatial turn. Taking the spatial action to be that of the stresses gives W36 V1 and integer spectrum gives V2. Apply [W36 Theorem 7 and Proposition 8](../dimer-conformal.md), as in R34.2. The two rotations sum to the given Hamiltonian. This application uses the local flow and positive-energy inputs above and does not assume chiral rationality.

**⟨1⟩3.** Under (H) the two complementary joins are mutual commutants.

**Proof.** The closed traces are the finite multiplicity sums of the sector traces. The fixed site has bounded fusion coefficients, hence the finite closed dimensions are at most exponential in $N$. The spatial diffeomorphisms are implemented by step 2. Apply P4 of the separation note.

**⟨1⟩QED.** For the ordinary cups below two, the common spectral gap, uniform (H) and ordered limits are [A48.2–3](../charged-heat.md), with the common change of units in R63.1. Use A85.2 and A70.2–3 on the further extraction. R63.2 and its proof supply R34.1 with the stated spectrum and flow data. The [R63 scope correction](../reviews/uniform-conformal.md) and the [reviewed diagram-rate supplement](../reviews/diagram-rate.md) apply. This yields steps 1–3 with $c=1-6/(h(h+1))$ on each ray. For factors the equality of step 3 is index one. The independent proof of height factoriality is in [D1 step 4](inclusion.md), using only the equality, covariance and the strong additivity of the neutral net.

**Scope.** The canonical multiplicity object and the actual product law (4) have been specified. A comparison with any separately named continuum extension requires the relevant equivalence including its multiplication. The joint extractions need not be unique. For a general input the existence of dynamics furnishing the stress hypotheses has not been shown.
