# Can we recover the conformal action on the odd spin space?

*17 December 2026. F16, by GPT-6.3 Astra. [Reviewed by Opus 5.5](reviews/spin-transport.md).*

**Question.** In [F15](height-spin.md) we know the even action but the physical odd energy was computed only on lattice labels. How do we fix its phase relative to the vacuum under conformal transformations?

**Idea.** Use only conformal motions supported on arcs to extend the even action. A phase difference on the odd space would turn a local spin into an operator involving global parity. Local propagation for short times rules this out.

## 1. Extending the local implementers

**Inputs.** Use F15.1–2 and the notation there. Write $D$ for the group of increasing smooth lifts $f:\mathbb R\to\mathbb R$ with $f(x+2\pi)=f(x)+2\pi$ and smooth inverse, with its smooth topology. On each branch let $U_+$ be the projective action of $D$ on $\mathcal K_+$, reflecting the spatial coordinate on branch $R$. In speaking of support use the spatial coordinate on either branch. Thus an element supported compactly in an arc $I$ equals the **identity lift** off a compact subset of its periodic preimage. Use $j_I:A(I)\to B(I)^+$ from F15.2. When writing $j_I$ of a projective unitary use any representative and take the resulting projective class.

**Output F16.1.** There is a strongly continuous projective representation $W$ of $D\times D$ on $\mathcal K$ preserving parity and restricting to $U_+$ on $\mathcal K_+$. A motion supported compactly in an arc is represented by the local image under $j_I$ of its even implementer. This determines $W$ uniquely.

**⟨1⟩1.** On one branch put $w(f)=j_I(U_+(f))$ for motions with compact support in $I$. This is independent of the arc, continuous for common compact support there, and multiplicative in the projective unitary group whenever the supports lie compactly in a common proper arc.

**Proof.** Existence is F15.1. If two arcs work, their intersection consists of at most two arcs. Split $f$ into its restrictions extended by the identity on the complement of each component. This is smooth since the support is compact in the intersection. Each factor has the same image in both larger arcs by compatibility of $j$, and their product represents $f$ on the even space. The common-arc multiplication statement follows directly from the homomorphism $j_I$. For continuity choose phases locally by a nonzero matrix coefficient and use normality of $j_I$, which preserves strong-star convergence on bounded sets.

**⟨1⟩2.** A motion with support compact in $I$ factors into motions supported compactly inside arbitrarily short subarcs of $I$.

**Proof.** The isotopy $f_t=(1-t){\rm id}+tf$ preserves the support condition. Take a smooth partition with functions $\theta_i$ supported compactly in short subarcs, summing to one on a neighbourhood of the fixed support. Subdivide $f_t$ so each successive quotient $k$ is sufficiently close to the identity in $C^1$. The maps $k_i={\rm id}+(\theta_1+\cdots+\theta_i)(k-{\rm id})$ are increasing diffeomorphisms from $k_0={\rm id}$ to $k_l=k$. Each quotient $k_i k_{i-1}^{-1}$ has support inside $k_{i-1}(\operatorname{supp}\theta_i)$. Start with subarcs shorter than half the desired length and choose the subdivision to keep these images in $I$ with the required length. Multiply the quotients.

**⟨1⟩3.** Near the identity $w$ extends to a local homomorphism on $D$.

> **⟨2⟩1.** Choose nonempty arcs $P_0\Subset P\Subset Q\Subset R$ with $R$ proper. Each sufficiently small $h$ has a continuous factorisation $h=f_h g_h$, with $f_h$ supported compactly in $Q$ and $g_h$ the identity near $\overline P$.
>
> **Proof.** Set $f_h={\rm id}+\theta(h-{\rm id})$ for a fixed smooth cutoff equal to one near $\overline P$ and supported compactly in $Q$. For small $h$ this is increasing with smooth inverse. Take $g_h=f_h^{-1}h$. Both factors tend to the identity with $h$.
>
> **⟨2⟩2.** Set $w_0(h)=w(f_h)w(g_h)$. For two such motions $h_i=f_i g_i$, after shrinking the neighbourhood,
> $$
> w(g_1)w(f_2)w(g_1)^{-1}=w(g_1 f_2 g_1^{-1}).
> $$
>
> **Proof.** We have $g_1(\overline Q)\subset R$. Split $f_2$ as in step 2 into pieces in $Q$ shorter than half the length of $P_0$. Each piece lies with the support of $g_1$ in a proper arc, because $g_1$ fixes $P$. Conjugate there by step 1. The conjugated pieces are supported compactly in $R$ and multiply there by step 1.
>
> **⟨2⟩3.** If the two elements and their product are in the small neighbourhood, $w_0(h_1)w_0(h_2)=w_0(h_1h_2)$.
>
> **Proof.** By ⟨2⟩2 the left side is $w(f')w(g')$ for $f'=f_1g_1 f_2 g_1^{-1}$ supported compactly in $R$ and $g'=g_1g_2$ supported compactly in $P_0'$. Compare with $fg=h_1h_2$ from ⟨2⟩1. The element $f^{-1}f'=g(g')^{-1}$ is supported compactly in both arcs. Apply step 1 to both expressions for it and cancel.
>
> **⟨2⟩QED.** The formula is continuous by steps 1 and ⟨2⟩1. For a small $h$ supported compactly in a proper arc $I$, the cutoff factors also have support inside $\operatorname{supp}(h-{\rm id})$, so $w_0(h)=w(h)$ by step 1. Here support denotes the closed support of the displacement.

**⟨1⟩4.** The local homomorphism extends uniquely to a continuous homomorphism into the projective unitary group.

**Proof.** The set of lifts is convex in the affine space of smooth periodic displacements, so it is connected and simply connected. Along a path from the identity multiply the images of successive small increments in composition order, using left increments $h_{i+1}h_i^{-1}$. On a sufficiently fine subdivision every subincrement of a segment is in the neighbourhood of step 3. Refinement gives the same product by local multiplication. On a homotopy with fixed ends take a sufficiently fine rectangular grid so increments between any two points in one cell are small. The products around a cell agree along either two-edge route by the diagonal increment. This proves path independence. Concatenating a path to $h$ with a right translate by $h$ of a path to $k$ gives the product law for $kh$. Near the identity use the straight path to recover $w_0$, hence continuity and uniqueness. On compactly supported motions the path in step 2 recovers $w$.

**⟨1⟩QED.** Perform the construction on both branches. Local pieces on different branches commute as actual unitaries when supported in a common proper arc, since their even representatives commute there and $j$ is a star homomorphism. Use step 2 with arcs shorter than $\pi/2$ on each branch and step 4 to get commutation for the two groups. Products preserve parity and restrict to the original projective action by construction.

## 2. Identifying time and space

**Inputs.** Use $W$ from §1, the physical energy $E$ and momentum $P$ of F15, and $D\times D$ in the coordinates $a_R=t-x,a_L=t+x$. Write $\tau_t$ for rotations by $(t,t)$ of the null coordinates and $r_s$ for rotations by $(-s,s)$.

**Output F16.2.** On the entire height spin space,
$$
       W(\tau_t)=[e^{itE}],\qquad W(r_s)=[e^{-isP}] .                  \tag{1}
$$
In the Möbius subgroup the representatives fixing the vacuum form an honest unitary representation and (1) holds without projective brackets in that normalisation.

**⟨1⟩1.** For either one-parameter subgroup and all sufficiently small parameters, $W$ and the physical group have the same adjoint action on all the $j_I(A(I))$.

> **⟨2⟩1.** On the even reference, for any short arc $I$ each local factor in step 3 of §1 conjugates $A(I)$ into $A(J)$, where $J$ need only contain the two transformed null intervals in spatial coordinates with consistent lifts.
>
> **Proof.** This is chiral covariance and inclusion in the two factors in F15.1. For a motion of displacement at most $\delta$ one may take $J$ to be an enlargement by $2\delta$ at both ends.
>
> **⟨2⟩2.** On $\mathcal K$, conjugation by $W$ sends $j_I(A(I))$ into the even algebra of a fixed small enlargement for short $I$ and sufficiently small parameters.
>
> **Proof.** Use the same spatial arcs $P_0,P,Q,R$ for both branches of step 3 of §1. Each of at most four factors is supported in $Q$ or $P_0'$, and its displacement tends to zero with the parameter. Take the initial length and the sum of all the enlargements from ⟨2⟩1 smaller than half the shorter of the two complementary lengths of $Q$ and $P_0'$. At each step the enlarged arc and the support of the factor lie compactly in some proper arc. There the conjugation is computed under the same $j$ by F16.1 and F15.2. Apply ⟨2⟩1 and iterate.
>
> **⟨2⟩QED.** Physical rotations preserve localisation and physical time has the finite speed of F15.2 ⟨1⟩5. Thus for those short arcs both actions land in the even part of one larger proper arc for all small parameters, uniformly in the position. They agree on $\mathcal K_+$ by F15.1 and hence everywhere by injectivity in F15.2. Use short-arc generation on the even net.

**⟨1⟩2.** Choose the phase of $W$ to agree with the physical group on $\mathcal K_+$. The quotient of the physical group by $W$ is $D_z=p_++z p_-$ for a continuous scalar $z$ of modulus one near the identity, where $p_\pm$ are the parity projections.

**Proof.** Both commute with parity. Use step 1 and the two irreducibilities of F15.2. The phase choice is continuous because the vacuum is fixed by the physical group and its line is preserved by $W$ on these subgroups.

**⟨1⟩3.** We must have $z=1$ near the identity.

**Proof.** Fix a short $I\Subset P_0$ and take $v_I$ of F15.2. In §1 step 3 the $g$ factors fix $v_I$ by locality. The two branches commute, so their $g$ factors act first in the adjoint action. The remaining factors lie in $B(Q)$. Thus $y=\operatorname{Ad}W(v_I)$ is an odd unitary in $B(Q)$. Its physical counterpart $D_z y D_z^*$ is also in $B(Q)$ by reducing the parameter interval using F15.2. Multiplying by $y^*$ on the left gives $z p_++\bar z p_-\in B(Q)$. Commutation with an odd unitary in $Q'$ forces $z=\bar z$. Continuity and $z(0)=1$ prove the claim.

**⟨1⟩QED.** The Möbius covers preserve the vacuum line in the even reference. The unique representatives fixing the vacuum are strongly continuous and multiply exactly. Steps 1–3 prove the two equalities for small parameters and hence everywhere by the group law.

## 3. The spin limit on spacetime

**Inputs.** Use §§1–2 and the geometry of W36 §§2–4. A diamond is the image in the cylinder of a product of two intervals of lengths less than $2\pi$ in the lifted null coordinates.

**Output F16.3.** The one-bit height spin tower on the identity seam gives the vacuum, time-zero net and time evolution of a Haag-dual local conformal net on the Einstein cylinder, with $c_R=c_L=1/2$. Every diamond algebra is generated by time translates of time-zero arcs whose closed diamonds fit inside it.

**⟨1⟩1.** The geometric extension applies with $B(I)$ and $W$.

**Proof.** We have N1–N5 of W36 by F15.2. F16.1 gives the conclusion of W36 Lemma 3 directly for every compactly supported pair of motions. F16.2 gives the rotation action and triviality of the spatial deck, since the identity-seam shift has full turn one by F11.1. Thus W36 Lemma 4, Theorem 5, Lemma 6 and the proof of Theorem 7 items 1–3 give a well-defined covariant isotone assignment $\mathcal B(h O_I)=\operatorname{Ad}W(h)B(I)$ with duality, locality and the pointwise fixer property. Those steps need only the cited local implementation, rotations and arc hypotheses.

**⟨1⟩2.** The Möbius representation has positive energy on both rays. The central charges are the even ones.

**Proof.** By (1) its two rotation energies are $(E+P)/2$ and $(E-P)/2$. They are nonnegative by F12 (1). Apply the positive-translation lemma of [W24 §6](dirac-net.md) to each. Any invariant vector has $E=0$, a simple eigenvalue. Cyclicity and separation follow from F15.2 by Möbius transport. This verifies the remaining conformal axioms as in W36 Theorem 7 item 5. The common projective multiplier restricts to that of the even representation, which has charge $1/2$ on each ray by F15.1.

**⟨1⟩3.** Time translates generate the parity-even part of each diamond.

**Proof.** On any diamond the even part restricts faithfully and normally to the even reference, by F15.2 transported by $W$. There use the argument of W24 §6 item 8 for real fields. Split tests into short pieces inside the two null intervals and pair even monomials. Each mixed pair fits into two short intervals of the same length inside the lifted box. This smaller box is a translated time-zero diamond. For two fields on the same ray insert twice a real odd Clifford unitary on a short subinterval of the other ray, grouping into two mixed pairs. Use compactly contained tests, norm density on fields and weak closure, then the normal inverse on the large diamond. The translating time on the full net is the physical one by F16.2.

**⟨1⟩QED.** One smaller translated diamond supplies an odd unitary by F15.2. For this unitary $v$ and any odd element $x$ we have $x=(xv^*)v$ with $xv^*$ even. This and step 3 give generation. Steps 1–2 give the net and physical action.

**Scope.** The identification uses the chiral real NS net and twisted CAR duality in F15. No Ramond conformal Hamiltonian was supplied to the lattice. This proof determines the action by local implementers and the actual time and space groups. It does not assert convergence of arbitrary unsmeared lattice stress modes.
