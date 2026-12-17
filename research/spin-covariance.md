# Does the spin extension give a full spacetime CFT?

*16 December 2026. W71, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/spin-covariance.md).*

**Question.** Could the odd intertwiners of [W69](spin-extension.md) pick up an undetermined relative phase under conformal transformations? Phases on the two parity spaces separately drop out of the even algebra but need not drop out of a spin field.

**Result under the inputs below.** For the W69 data the neutral spin tower gives the time-zero net, vacuum and time evolution of a local Haag-dual conformal net on the Einstein cylinder, with $c_L=c_R=\dim V$. The physical punctures of [W70](spin-sectors.md) are its localisable covariant representations, and give all simple DHR sectors on the Minkowski patch. The full spatial turn on the physical puncture $(g,\pi)$ is $\pi(g)$. This uses [W68](flux-covariance.md), especially its **common** implementers for compactly supported flows. It does not assert a chiral realisation.

## 1. Common local implementers

Use W68's spatially oriented lifted coordinates $y_+,y_-$ with unit period. The deck transformation adds one to both coordinates. Write $O(I)$ for a time-zero diamond, lifted to the square over one lift of $I$. Use the geometry of [W36 Lemma 6](dimer-conformal.md), reflecting the second light coordinate and rescaling as in W68. Every double cone is a conformal image of such a diamond, even a Möbius image. Write $h$ for a pair of lifted chiral diffeomorphisms.

By W68 take the common projective representation on the sum of all the mode spaces and restrict to the two parity components of each physical puncture. Write $U$ on the spin vacuum tower and $U_X$ on a simple W70 representation. The spatial deck acts by $\pi(g)$ on **both** components by W69 §1. It is the identity in the vacuum. Thus the respective adjoint actions are well defined on the cylinder. The Möbius covers act unitarily, with the vacuum vector fixed, nonnegative chiral rotations and positive light translations. The energy and spatial generators agree with the W69 dynamics and sampled rotations. Uniqueness of the vacuum follows from the W69 gap to the odd block and uniqueness on the NS block.

Write $j(A(O))$ for the even net in the vacuum and odd W68 charts together, as in W69. Its spacetime action is already covariant, including on each puncture. For $h$ supported compactly inside the lifted arc $J$ in both coordinates, meaning identity off compact subsets and their integer translates, there is a representative of $U(h)$ in $j(A(J))$. Its image by $\pi_X$ represents $U_X(h)$. For flows this follows from W68 §4. The smooth lattice sums have support in that same chart with a two-site margin and their exponentials on all the parity blocks are images of the same even spin operator. Equivalently, on the full twisted Fock spaces the change of trivialisation equal to one on the chart carries each exponential to the NS one. For a general such $h$, apply [W36 Lemma 2](dimer-conformal.md) to each coordinate. Take products of the flows, choosing common phases for strong convergence on the finite direct sum by strong projective continuity. The assertion follows by weak closure and local normality. In particular it holds for supports in arcs crossing the cut.

**Pointwise fixers.** Use the W36 geometry, the common local implementers above, the W69 (3) description of the time-zero algebras and the normal W70 chart representations. If $h$ fixes $O(I)$ pointwise on the cylinder, its adjoint action fixes $B(I)$ and fixes $\pi_X(B(I))$ under the sector implementer.

**⟨1⟩1.** Adjust the lift by the common deck so both coordinates of $h$ fix the chosen lift of $I$ pointwise.

**Proof.** Each point of the lifted diamond is carried to itself plus an integer common deck translate. The integer is locally constant and the lifted diamond is connected. The adjustment changes the implementers by scalars on the vacuum and each physical puncture.

**⟨1⟩2.** Fix any $K\Subset I$. There is an arc $J\Subset K'$ containing the supports of both adjusted coordinates in the complementary lift, and a proper arc containing $J\cup K$.

**Proof.** By ⟨1⟩1 the supports lie in the closed complementary arc of $I$, which is compactly contained in $K'$. Enlarge that closed arc slightly to obtain $J$. A gap between $J$ and $K$ supplies a cut for the common proper arc.

**⟨1⟩3.** The adjoint action fixes $B(K)$ and $\pi_X(B(K))$.

**Proof.** The common local implementation in $j(A(J))$ applies by ⟨1⟩2, and the same representative acts through $\pi_X$. Spin locality in the common proper arc gives commutation in the vacuum. The compatible normal representation of that arc preserves it in the puncture.

**⟨1⟩QED.** The algebras $B(K)$ for $K\Subset I$ generate $B(I)$ by W69 (3), inner continuity of $A$ and one odd unitary in a smaller arc. Use ⟨1⟩3, normality and fixed adjoint actions to extend the equality to $B(I)$ and its image.

## 2. Transporting an odd generator

Suppose $hO(I)\subset O(J)$. We claim
$$
 \operatorname{Ad}U(h)(B(I))\subset B(J),\qquad
 \pi_X(\operatorname{Ad}U(h)(b))
 =\operatorname{Ad}U_X(h)(\pi_X(b))\quad (b\in B(I)).                   \tag{1}
$$
This is known for $j(A(I))$ from W68. By W69 (3) it remains to treat one odd unitary $U_K$ supported in an arbitrarily short interval $K$ with closure in $I$, away from the seam.

Choose $K$ so short that a proper arc $D$ contains $\overline K$ and $\overline J$ in its interior. Indeed leave a gap in the open complement of $\overline J$ longer than $K$ and choose a cut there outside $\overline K$. In a lift of $D$ adjust $h$ by a common deck so both images of $\overline K$ lie in the chosen lift of $J$. This is possible since the lifted square lands in one component of the preimage of $O(J)$. In each coordinate replace $h$ by a diffeomorphism agreeing on a neighbourhood of $\overline K$ and supported compactly in $D$. To see this, interpolate on each gap between the prescribed interval and the identity near the outer endpoint. Choose a smooth positive derivative matching the endpoint germs on short collars, with integral the required positive image length. One can first make the integral smaller than required by shrinking the collars and using a small positive interior constant, then add a nonnegative interior bump. Integrate and extend periodically.

Write $k$ for the resulting pair. Then $k^{-1}h$ fixes a neighbourhood of $\overline K$. By §1 it acts trivially on $U_K$, also in $\pi_X$. It follows that
$$
 \operatorname{Ad}U(h)(U_K)=\operatorname{Ad}U(k)(U_K)\in B(D).
$$
This operator commutes with $j(A(J'))$ because $h^{-1}O(J')$ is inside the complementary diamond of $O(I)$ and the even net transforms covariantly. It also commutes with any odd unitary in $D'$ by locality. The two together generate $B(J')$ by W69 (3). Thus the operator belongs to $B(J)$ by time-zero duality. Applying $\pi_X$ within $B(D)$ and using the common local implementer of $k$ gives the second part of (1). Scalar choices for the spatial deck cancel in this comparison.

## 3. The net and its sectors

Define $\mathcal B(hO(I))=\operatorname{Ad}U(h)(B(I))$ and use the same transport with $U_X$ for the representation maps. Equation (1) gives independence of presentation and isotony by composing lifted transformations. Covariance is immediate. The complement of $hO(I)$ is $hO(I')$, so W69 duality gives spacetime duality and locality. The pointwise-fixer condition follows by conjugating §1. Vacuum cyclicity and separation on every diamond follow from W69 and Möbius covariance. Together with §1 these give the cylinder axioms of [W24, S5 and item 6](dirac-net.md). The common central charges are those of W68.

The parity-fixed algebra on a diamond is exactly $j(A(O))$, by covariance and W69 (3). By [W50 item 3](symmetry-hopping.md) it is generated by the smaller time translates of time-zero even algebras there. This generation also holds on the odd block by local normality. One such smaller time translate supplies an odd unitary. Any odd element times its adjoint is even, so these time translates of spin arcs generate the full diamond algebra. In this way the net is determined by the lattice time-zero algebras and the limiting dynamics.

On the patch $0<y_\pm<1$ the bounded time-zero diamonds are cofinal, giving exactly the line quasilocal algebra of W70. Patch duality follows by splitting the complementary cylinder diamond into the two patch wedges as in W68 §3. They already generate its even algebra by that proof and any one smaller diamond in a wedge supplies an odd unitary. W70 gives localisation on the complementary time-zero diamond. Transport to arbitrary diamonds by the vacuum and sector Möbius implementers as in W68 §3, using (1) and patch duality. Conversely any patch DHR sector restricts to a line DHR sector by localisation inside arbitrarily chosen time-zero diamonds. There are no further representations or intertwiners in this class since the quasilocal algebra is the same. The ordered exchange is computed with time-zero separated localisations, giving W70.

**Scope.** The conclusion is for the full two-dimensional model and a specified symmetric input with its chosen representation. The result uses the untwisted centre and covers groups with no involutions. The finite spin Hamiltonian is nearest neighbour. The growing support of the refinement gates and the choice of common comparison coordinates in W69 are separate from that interaction range.
