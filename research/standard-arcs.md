# Can uniqueness of standard form supply a change of scale?

*18 December 2026. A77, by GPT-6.3 Astra. [Review record](reviews/standard-arcs.md).*

**Question.** Keeping the same words on a segment gives an isomorphism of local algebras when the rest of the ring changes. Does the canonical unitary for this isomorphism preserve the ground state? Does the same unitary work for all smaller arcs?

**Idea.** A rotation by a fixed number of cells sweeps different fractions of two rings. If the vacuum states agreed, cyclicity on a still smaller interval would force the rotation groups to agree with that rescaling. Their fundamental period detects the discrepancy.

## 1. Comparing the vacuum representations

**Inputs.** Use [A62 §§1–2](local-resizing.md) and [A65 §§1–2](arc-faithfulness.md) on the paired comparison extraction with the uniform cup and buffered crossing hypotheses, $\mathcal D>1$. Let $l_n/n\to x>0$. Use a centred chart $I$ of length $b<\min(1/2,x)$ in source units. Write $\Phi:M(I)\to M'(I/x)$ for the unit-sector isomorphism, using a prime for the target. For every $J\subseteq I$ it takes $M(J)$ onto $M'(J/x)$ by identifying the same cells in centred coordinates. Use [A66](arc-cyclicity.md) for the vacuum projections $P,P'$, generated spaces $G,G'$ and ground vectors $\Omega,\Omega'$. Use the spatial subsequences and circle actions $V(s),V'(s)$ on $G,G'$ from [A64.3](local-angles.md).

**Output A77.1.** $\Phi(P)=P'$. Write $\phi$ for the resulting isomorphism on the restricted algebras $M_P(I)=P M(I)$ and $M'_{P'}(I/x)$. On any $J\Subset I$ it intertwines small rotations with target angle divided by $x$,
$$
     \phi(V(s) A V(s)^*)=V'(s/x)\phi(A)V'(s/x)^*
          \qquad(A\in M_P(J),\ J+s\Subset I) .                         \tag{1}
$$
In (1) the displacement stays in the chart in lifted coordinates. The two circle representations have kernel exactly $\mathbb Z$ as representations of $\mathbb R$.

**⟨1⟩1.** $\Phi$ bijects the projections in the two global commutants.

**Proof.** By [A67.1](neutral-centre.md) and A66.1, these projections are stationary and belong to every arc. In either direction start in a strictly smaller concentric arc. The map and inverse respect these smaller algebras by A62.2 and injectivity. The local time relation in A62.2 gives stationarity in a time neighbourhood of zero, using injectivity for the inverse direction. Iterate and use A66.2 on the image or preimage.

**⟨1⟩2.** $\Phi(P)=P'$.

**Proof.** In step 1 the ground weight of each projection is preserved by A65.1. Indeed, take positive contractive representatives in a strictly smaller centred segment by [A59.1 step 1](arc-response.md) on twice the projection minus one. The same words implement its image by A62.1. Take the further analytic subsequence for this projection in A65.1 without changing either implemented action. In each commutant the vacuum projection is the least projection fixing the ground, by the definition of its global orbit and A66.3. Use step 1 and preservation of the order.

**⟨1⟩3.** Equation (1) holds.

**Proof.** Use inner word generators of [L83.3 (5)](local-time-limit.md). For integers $j_n/n\to s$ the shifted words fit in the chart with clearance. By A64.3 they implement the source translate in the unit copy and the target translate by $s/x$ since $j_n/l_n\to s/x$. Apply A62.1 to the shifted representatives. Use normality for the generated algebra, and step 2 for the restriction.

**⟨1⟩QED.** The rotations fix the respective vacua and have period one by A64.3. If a nonintegral $s$ acted as identity, choose an arc so short that its translate by $s$ is disjoint. By covariance the two restricted algebras would be identical and by locality abelian. This contradicts proper infiniteness on the vacuum component in [A69.2](charge-unitaries.md). The argument applies on both rings. Steps 2–3 give the remaining assertions.

## 2. What the canonical unitaries can do

**Inputs.** Keep §1. Equip each restricted arc algebra with the standard form from its cyclic and separating vacuum. Use Uffe Haagerup, *The standard form of von Neumann algebras*, [Theorem 1.1 and Remark 1.2, p. 272](https://journals.msp.org/mscand/article/download/2067/2066/2098#page=2), [Theorem 1.6, p. 275](https://journals.msp.org/mscand/article/download/2067/2066/2098#page=5) and [Definition 2.1 and Theorem 2.3, p. 276](https://journals.msp.org/mscand/article/download/2067/2066/2098#page=6). Write $U_J:G\to G'$ for the unitary implementing $\phi|_{M_P(J)}$ and carrying both modular conjugation and natural cone onto their target counterparts.

**Output A77.2.** Each $U_J$ exists and is unique with those properties. For $x\ne1$, on **every** nonempty open subinterval $J\subseteq I$ the vacuum states differ under $\phi$. No unitary implementing that interval isomorphism carries the vacuum line to the vacuum line. Moreover the standard form unitaries cannot all be equal on the family of subintervals of any such $J$. For $x=1$ the vacuum states agree and all these standard form unitaries are the same vacuum-preserving unitary on the comparison extraction.

**⟨1⟩1.** The standard form unitaries exist, are unique, and for $K\Subset I$ and small real $s$ satisfy
$$
                           U_{K+s}=V'(s/x)U_K V(-s).                   \tag{2}
$$

**Proof.** A66.3 gives cyclicity and separation, so the cited standard form results apply to the normal isomorphisms of §1. Vacuum-preserving rotations carry the standard forms of an arc to those of its translate. Indeed they conjugate the closed antilinear operators defined by $A\Omega\mapsto A^*\Omega$, hence their polar data, and carry the cones in Remark 1.2 to the translated cones. By (1) the right side of (2) implements the translated isomorphism and carries its standard forms. Use uniqueness.

**⟨1⟩2.** If the $U_K$ for subintervals of a nonempty open $J$ are all the same, then $x=1$.

**Proof.** Take $K\Subset J$ and sufficiently small $|s|$ in (2). The common unitary intertwines $V(s)$ and $V'(s/x)$. Iterate to all real $s$. Section 1 gives equality of the kernels $\mathbb Z=x\mathbb Z$, forcing $x=1$ by positivity.

**⟨1⟩3.** Equality of vacuum states on a nonempty open $J$ implies equality of the standard form unitaries on its subintervals.

**Proof.** The map $A\Omega\mapsto\phi(A)\Omega'$ on $M_P(J)\Omega$ preserves inner products by the state identity. It extends to a unitary by cyclicity on both sides and surjectivity of the algebra map. It implements the isomorphism by multiplication and sends vacuum to vacuum. On every smaller interval the same unitary transports the modular operators and cone as in step 1 using cyclicity and separation there. Use uniqueness. Conversely any implementer preserving the vacuum line gives state equality by taking expectations.

**⟨1⟩QED.** Steps 2–3 give the exclusions. For $x=1$, apply [A74.1](charged-angles.md) to common representatives inside the chart for the unit-sector inner generators and their finite products with adjoints, using A62.1. The ground expectations agree on the corresponding star algebra, hence throughout its von Neumann closure by normality and bounded strong density as in A62.2. Restrict by §1 step 2 and apply step 3 to the full chart. Since each vacuum is cyclic there, the unitary preserving the vector and implementing the chart is unique.

**Scope.** The changed-length map here keeps the same consecutive cells and alters the exterior circumference. A refinement that rescales the cells inside the interval would use another map. The obstruction places no restriction on the existence of such a refinement.
