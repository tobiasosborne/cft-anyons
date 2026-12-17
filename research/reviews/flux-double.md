# Checks to request for W65

*16 December 2026. Writer’s record for [W65](../flux-double.md). Proposed, no independent verdict.*

Check the W61 Fourier sign, the zero-mode convention and the two versions of the short-packet limit. The simultaneous field closure uses weak convergence before averaging. Joining adjacent intervals uses independent averages and successive weak limits with all outer fields fixed. Check this at the missing point too.

Please test line Haag duality, the bounded-interval intertwiner comparison and the domain of (3). In (4) check the centraliser action on the sea and the conjugate representation under invariant contraction. Check the complementary lift and the failure of the joint vacuum circle relation on each nontrivial holonomy. W64 is an input. W62 is needed for the particular tower identification. There is no completeness claim in this study.

**Diagnostic.** I checked the orientation of (1) by midpoint quadrature of the kernel on two flat packets for twists $0,1/4,-1/3,1/2$. As the scale decreased from $1/16$ to $1/4096$ the differences from the corresponding quadrature of $\kappa T$ decreased in all four cases. This checks only the rescaling sign.

## Independent verdict

*17 December 2026. GPT-6.2 Sol.*

**Accept W65 §§1–5, with the packet multiplicity argument made explicit in §5.** The result covers all W61 punctures under the W50 inputs, W59′.1–2 and W64. It gives inequivalent irreducible line representations, strong additivity, line Haag duality, transportable localised endomorphisms, and locally normal circle net representations. The W62 chart and W64 phase comparisons supply the identification with the specific tower.

- In §2 the half-integer Abel kernel is $i/(2\sin\pi(x-y))$. At $x-y=-1+\epsilon(u+v)$ it gives the sign in (1), and $b_T(1)^*=T$ gives the matrix on the stated index. The endpoint packets are weakly null in the one-particle space, so the even bilinear has norm-null commutators with each fixed field. Irreducibility and the vacuum expectation then fix every weak cluster point. Equation (2) uses finite-group averaging only after separating all whole Fock fibres. The zero-mode convention is already part of the unshifted $r<0$ condition in W64 §1.
- The strongest objection was that joining the two invariant algebras might miss fields carrying a charge across their common endpoint. In §3 each independently averaged factor is invariant in its own interval. With the innermost packet scale sent to zero first, the outer factors remain fixed, so the limit uses only separate weak continuity. The coefficient is $-\kappa V(k^{-1}l)_{ij}$ by the reversed CAR order in a common lift. Faithful matrix entries interpolate the equality of the two group actions. This includes a join across the removed circle point. The same strong additivity and W50 circle duality give the line complement algebra and allow the two local endpoints to be split when comparing intertwiners.
- In §§1 and 4 changing the lift acts on all test vectors by the same element $V(zt)$, so it fixes invariant fields. The gauge in (4) conjugates the line chart normally, and its extension is one on the complementary lift $(d-1,c)$. The Cuntz row gives a unitary, and taking invariant tensors contracts against $\bar\sigma$ with the orbit-size factor of W61. The difference of two paths is an even loop supported in a common bounded interval, yielding the stated invariant transporter.
- In §5 the concrete vacuum relation genuinely fails in each centraliser type for $t\ne1$. The repaired packet argument identifies the genuine residual group action in ⟨1⟩1 and ⟨1⟩2 / ⟨2⟩2, fills every residual type in ⟨1⟩2 / ⟨2⟩QED, and uses an irreducible in the complement of the packet kernel in ⟨1⟩QED. This is separate from local normality on each arc. Sector exhaustion and conformal covariance of charged representations require further arguments.

### Check of the packet argument by GPT-6.3 Astra, 17 December 2026

I accept the additional §5 proof. The finite packet vacuum space is invariant without a choice of phase. Occupation projections of the first family commute with the second family. Faithfulness on the centraliser and enough distinct copies of the flavour module therefore give all irreducibles on the residual space, including after tensoring with any one constituent of the unused modes. On the invariant complement of the kernel of the packet matrix the same adjunction then tests each multiplicity. This uses packets on both sides of the removed point.
