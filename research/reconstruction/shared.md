# Can two distant intervals read the same random bit?

*18 December 2026. PR12 (B1), by GPT-6.3 Astra. [Review](../reviews/reconstruction/shared-review.md) · [Proof guide](README.md).*

Only a single equilibrium state on the ordinary unit ring is needed for this test. Classical bits can reveal the obstruction, provided the two binary measurements may be arbitrary quantum operations within their intervals. This gives another way of attacking the short-window problem without ground-state boundary conditions.

## 1. Two intervals at one temperature

**Inputs.** Take [T-A through T-C](pressure.md) with (R), the two strict cylinder ratios and every sufficiently large even number of cells. No stress or vacuum response assumption is made. Fix once and for all two nonempty open arcs $I,J$ with disjoint closures and one $b>0$. Use the unit puncture state
$$
      \omega_n(X)=\operatorname{Tr}(e^{-bD_{1,n}}X)/
                           \operatorname{Tr}e^{-bD_{1,n}} .
$$
Use all local word matrices of the cells inside the indicated arcs. Let $R_n$ represent the state on the tensor product of the two arc algebras obtained by evaluating $A\otimes B$ at $AB$. Let $S_n$ represent the product of its two marginals. Densities are against the ordinary block traces. Exact faithfulness of the product representation at finite size is unnecessary.

**Output B1.** Each of the following is equivalent to the local preparation requirement (I) of [the main result](principle.md). One may choose the arcs and the positive temperature parameter arbitrarily, once.

- **No common bit.** There is no subsequence with local effects $0\le A_n,B_n\le1$ in the two arcs such that
$$
 \omega_n(A_n)\to p\in(0,1),\qquad
 \omega_n\big(A_n(1-B_n)+(1-A_n)B_n\big)\to0 .                       \tag{1}
$$
- **A fixed-arc overlap.** The product state is asymptotically absolutely continuous with respect to the joint state in the following sense:
$$
      \lim_{\epsilon\downarrow0}\liminf_n
                \operatorname{Tr}(S_n^{1-\epsilon} R_n^\epsilon)=1.   \tag{2}
$$
- **Factorisation on shrinking arcs.** Pick one interior point of each arc. Take intervals about these points containing $l_n$ cells each, with $l_n/n\to0$, allowing arbitrary such sequences. For the two densities on these smaller intervals,
$$
        \|R_n^{\rm small}-S_n^{\rm small}\|_1\to0 .                    \tag{3}
$$
Equivalently in (3) require only $\operatorname{Tr}(\sqrt{R_n^{\rm small}}\sqrt{S_n^{\rm small}})\to1$. There is no smallness requirement on correlations of fixed positive angular widths in (2).

**⟨1⟩1.** If (I) fails, then on a sequence of larger unit rings there exists a nonzero projection $P\ne1$ implemented with adjoints by positive contractions in every fixed open arc.

**Proof.** By [M2](overlap.md) and T-C a violation is a violation of (V). Use the proof of [W3 step 5](windows.md) starting from the offending effects on a fixed proper arc. A nonzero limiting positive operator kills the vacuum. Its support is contained in the nonzero stationary join there on a slightly larger proper arc, still killing the vacuum, so the join is proper. By W2 step 4, using only the divided-chart geometry described in W3 step 4, it has a stationary projection lift to a short arc on the unit rings of $20n$ cells. A unital homomorphism sends that lift to the nonzero proper projection, so the lift is itself nonzero and proper. W3 steps 1–2 and step 3 substep 1 place this lift in every unit arc and give the claimed representatives. These parts of W3 use neither (S) nor (V). The larger rings are on the same allowed schedule.

**⟨1⟩2.** Either the no-common-bit condition or (3) implies (I).

**Proof.** Otherwise choose two positive representatives of the same $P$ of step 1 on inner arcs of $I,J$. Their means and joint expectation all converge to $p=\operatorname{Tr}(e^{-bD}P)/\operatorname{Tr}e^{-bD}$ on this unit limit, with $0<p<1$ by faithfulness. This follows by strong implementation, bounded products and T-C trace tails. Thus (1) holds. The same argument applies to each pair of fixed smaller arcs about the chosen points. Taking a diagonal subsequence with shrinking angular widths, using equal cell counts and padding the representatives with identities, gives joint expectation tending to $p$ and product expectation tending to $p^2$. Extend the size-dependent lengths off that subsequence by one cell. This violates (3).

**⟨1⟩3.** Equation (2) implies the no-common-bit condition.

**Proof.** The disagreement effect on the tensor product in (1) lies between zero and one. The second marginal mean would tend to $p$ too, since the absolute difference of means is bounded by the disagreement probability. Thus the product probability tends to $2p(1-p)>0$ while the joint probability tends to zero. This contradicts [M1 (2)](overlap.md) with the states in the indicated order, since for any effect $T$ one has $\operatorname{Tr}S_n T\le L\operatorname{Tr}R_n T+\operatorname{Tr}(S_n-LR_n)_+$.

**⟨1⟩4.** Assuming (I), the product and joint expectations of any sequence of tensor contractions on $I,J$ have a common limiting description after selection.

> **⟨2⟩1.** On a common extraction, the individual unit arc algebras $N(U)$ are factors. On fixed slightly larger separated arcs $I',J'$ the product map $m:N(I')\bar\otimes N(J')\to N(I')\vee N(J')$ is a normal isomorphism.
>
> **Proof.** Apply M2, T-C and [V4–V5](vacuum.md), then [G2–G3](puncture.md). A central element of $N(U)$ commutes with the complementary arc by locality and with every other arc by strong additivity at the two endpoints. It is scalar by G2. Use [P3 steps 3–4](separation.md) for the product. The separate unit comparison has the same inner algebras by the restriction argument and converse in [D1 step 1, substep 2 and QED](inclusion.md), which uses no stresses.
>
> **⟨2⟩2.** For tensor contractions $X_n$ take a further weak compression limit $X$ on the ordered tensor square. It is in $N(I')\bar\otimes N(J')$ and, with $\omega$ the limiting unit heat state,
> $$
>          \operatorname{Tr}(R_n X_n)\to\omega(m(X)),\qquad
>          \operatorname{Tr}(S_n X_n)\to(\omega\otimes\omega)(X).       \tag{4}
> $$
>
> **Proof.** The slice argument of P3 step 5 puts $X$ in that spatial tensor product. P3 QED identifies the weak limit of the products with $m(X)$, uniformly in the number of terms in a presentation. Apply the trace-norm convergence of the normalised heat and of its tensor square, using T-C at half the stated time. The unit net can be extracted jointly with these choices. Lifting a finite unit block by zero preserves the bound.
>
> **⟨2⟩QED.** The two scalar limits in (4) are computed on the same tensor $X$. They need not be equal.

**⟨1⟩5.** Under (I), (2) holds.

**Proof.** Otherwise M1 provides a sequence of effects on a subsequence with product expectation bounded below and joint expectation tending to zero. Indeed use the positive spectral projection of $S_n-LR_n$ along a diagonal with $L\to\infty$ and positive-part trace bounded below. In (4) this implies $X\ge0$ and $\omega(m(X))=0$. Faithfulness of the heat and injectivity of $m$ force $X=0$, contradicting the second limit.

**⟨1⟩6.** Under (I), (3) holds.

**Proof.** Take any sequence of tensor contractions on the shrinking arcs. In step 4 every slice on the first leg commutes with all unit arcs avoiding its limiting point, by disjointness and implementation on the exterior. It is scalar by G2. The same is true on the other leg. Hence $X$ is scalar, and both expectations in (4) have the same limit. Taking contractions attaining trace norm on any offending subsequence gives (3).

**⟨1⟩QED.** Steps 2–6 give all equivalences. For states $R,S$ put $q=\operatorname{Tr}(\sqrt R\sqrt S)$. The square-root inequality in [L78.2 step 2](../local-reconstruction.md) gives $2-2q\le\|R-S\|_1$. Conversely expand the difference of the squares and apply Hilbert–Schmidt Cauchy–Schwarz to obtain $\|R-S\|_1\le 2\sqrt{2-2q}$. This proves the last equivalence.

**Use.** A sufficient analytic estimate is a strict lower bound on the disagreement in (1) for each fixed $\delta\le\omega_n(A_n)\le1-\delta$, uniform for large sizes but allowed to depend on $\delta$. No lower bound uniform down to rare events is required. Under the cylinder conditions, failure of (I) produces one and the same nontrivial random variable readable with arbitrarily small error in every fixed interval on a common subsequence. The two intervals can be chosen very far apart. No comparison to an infinite-volume state or to a different candidate CFT is involved.
