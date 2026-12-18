# Can an invertible seam hide a second vacuum?

*18 December 2026. PR30, by GPT-6.3 Astra. [Review](../reviews/reconstruction/twisted-vacuum.md).*

The [order-two test](fewer-seams.md) still measures a twisted ring. Here is a way to remove it once the ordinary ring has local preparation and stress propagation. It uses a state that is odd under a symmetry and has bounded scaled energy. A putative vacuum in the twist would give the ordinary vacuum expectations in **each** lifted chart. Two different placements of the cut then give opposite answers to the same correlation.

## 1. Local actions on a lifted arc

**Inputs.** Take [PR2 V3–V4](vacuum.md#4-the-intrinsic-local-net) on a common ordered extraction of fusion rings, including (V) for all proper arcs, the local evolution there and bounded heat at every positive scaled time. Use [PR7 C1–C2](height.md) and their finite inputs, including [L3](../tube-paths.md), [A1–A2](../annulus-lattice.md) and [A70.1](../charged-spectators.md). Use one copy per simple $z$ with limit $H_z$ and energy $D_z$. The vacuum $\Omega$ belongs to the unit puncture. **No joint simple ground, V5, or completeness of the labels is assumed.**

Write $B(I)$ for the inner closed height algebra and $\mathcal A(I)$ for the joint word algebra on a proper arc. As in [PR9 §1](seams.md#1-representing-the-height-algebra-at-a-seam), for seam object $a$ put
$$
      \mathcal K_a=\bigoplus_z H_z\otimes M_z^a,\qquad
      M_z^a=\operatorname{Hom}(a,Fz)
$$
with the metric of L3 and the energy given by the sum of $D_z\otimes1$. Thus $\mathcal K_1$ is the ordinary closed height space. For each fixed simple seam take a common further selection. A lifted arc $I$ is an open real interval of length less than one turn, projected to the circle when used as a height support. Keep the lift for the seam action. A height operator is the full tuple in PR7 C1. In finite formulas use the ring word and the cut associated to that lift. Distinguish the move $T$ of L3 from its inverse.

**Output PR30.1.** There are compatible normal unital representations $\sigma_{a,I}:B(I)\to B(\mathcal K_a)$ on nested **lifted** arcs for each nonzero space. They take height operations to the same tuples at the seam in the limit. On the generators of PR7 C2 the formula on input $f\otimes\phi\in H_q\otimes M_q^a$ is
$$
       \sigma_{a,I}(D^{p,\eta}(B_p))(f\otimes\phi)
        =\sum_{w,v:w\to pq} K(v)T_q^p f\otimes Fv^*(\eta\otimes\phi).  \tag{1}
$$
Here $T_q^p$ is the simultaneous family with unit column $B_p$, and $\eta\in M_p^1$. Joint neutral operations restrict to their ordinary actions on the $H_q$ in this formula. Changing the lift by one turn conjugates the representation by the full-turn operator or its inverse, consistently with the direction of the move,
$$
                  \Theta_a=\bigoplus_z\theta_z^{-1}1_{H_z\otimes M_z^a}.
                                                                        \tag{2}
$$

**⟨1⟩1.** At finite size the tuple representation on a seam is consistent under padding inside a lifted arc and has formula (1) with the finite endpoints.

> **⟨2⟩1.** At a cut just before the tuple, the action is postcomposition on the output leg of $\operatorname{Hom}(a b,bXW)$ at each height $b$. It gives (1).
>
> **Proof.** Insert the L3 embedding in the formula of C1 step 2. The multiplicity arrow before the crossing is now $\eta\otimes\phi:a\to Fp\,Fq$. Resolve $pq$ by the central isometries $v$. This is precisely the finite calculation in PR9 S-A step 1, which uses no conclusion about limiting representations.
>
> **⟨2⟩2.** An earlier cut through a prefix $L$ gives the same action after translating back by the L3 move.
>
> **Proof.** The padded tuple on $bL$ acts on each intermediate simple $c$ by the $c$ component, identically on the multiplicity leg. In the sum for $T_L$ of L3 item 3 the contraction by $\gamma^*:bL\to c$ therefore moves the padded action to the $c$ component. A trailing identity commutes by interchange. This proves consistency for any enlargement with the same lifted order. Moving a full period conjugates by (2) or its inverse by L3 item 4. In the closed case the finite full turn is the identity by A1 at the empty word.
>
> **⟨2⟩QED.** The finite choices can thus be made by integer cuts on the covering line. In a bounded chart one uses just one cut outside all compact subarcs. Apply the two substeps.

**⟨1⟩2.** For uniformly bounded height tuples $D_N$ in a fixed proper lifted arc, if $\|D_N\Omega_N\|\to0$ on ordinary heights then
$$
                \|\sigma^N_a(D_N)P^a_N(E)\|\longrightarrow0
                             \quad \text{for every fixed } E.         \tag{3}
$$
Here $\sigma^N_a$ is the finite action, $P^a_N(E)$ the seam spectral projection through $E$.

**Proof.** In C1 expand in the fixed orthonormal multiplicity bases, with the coefficient bound (3) there. On the unit vacuum the outputs for different $p,\eta$ are orthogonal. Their individual norms tend to zero. Apply PR2 V3 (3) to each coefficient, first at fixed $L$ in that estimate and then with $L$ tending to infinity. The resulting norms tend to zero for every incoming $q$ and every fixed band. Sum the fixed finite list in (1). The argument works on subsequences by extending with zero tuples. It gives the same bound for adjoints if their vacuum norms tend to zero.

**⟨1⟩3.** A bounded tuple sequence implementing a closed operator with adjoint convergence has tight energy outputs on the seam on every fixed input band, also for the adjoint.

> **⟨2⟩1.** For every real sequence $t_N\to0$, the difference between the tuple evolved for time $t_N$ and the tuple tends to zero on the closed vacuum.
>
> **Proof.** Implementation gives convergence in the entire output space, hence uniformly small tails outside sufficiently high fixed energies on that vector. Use stationarity on the input side and continuity of the phases on a fixed band. Apply the same argument to the adjoint.
>
> **⟨2⟩QED.** Replace the small-time evolution by evolution restricted to a slightly larger proper interval in the lift. The error in norm tends to zero by [L83.2](../local-time-limit.md), as in V3 step 4. Indeed the tuple commutes with disjoint words, subsequent commutators use just the fixed word interactions, and step 1 identifies the restricted evolution with identical tuples in both readings. Apply (3) to this difference, then undo the replacement. The uniform small-time condition of V3 step 3 follows by the sequential criterion. Its spectral averaging proof applies unchanged to the seam and the adjoint.

**⟨1⟩4.** On a common further selection the strong limits on the seam exist, are independent of representatives in a common lift, and give the claimed normal representations.

> **⟨2⟩1.** Select bounded representatives for a countable strong-star dense set in each unit ball for a countable basis of proper lifted arcs. Supports can lie in any prescribed slightly larger lifted arc. They have simultaneous seam limits with adjoints on a further extraction.
>
> **Proof.** By [L78 §§1, 3](../local-reconstruction.md) and [L83.3](../local-time-limit.md) the implementation algebra on that enlargement contains the inner algebra. Use the real and imaginary parts of contractions and unitary lifting for a bound of two. At large size every tuple block is seen on ordinary heights, since the complementary word contains all simples and so can close each pair of endpoints by rigidity. Thus these are bounds in tuple norm. Separability gives the dense sets, using both the operator and its adjoint on countably many vectors. Select by diagonal extraction of bounded matrix entries. Step 3 upgrades this convergence to strong convergence with adjoints on physical inputs. Include a countable exhaustion of choices of clearance.
>
> **⟨2⟩2.** On bounded sets these seam limits extend continuously for the strong-star topology. All bounded implementing sequences have the indicated limits.
>
> **Proof.** If the claimed continuity at zero on any fixed finite-energy vector failed, choose a sequence in the dense lists or their differences converging strong-star to zero with a nonvanishing seam output there, passing to adjoints if necessary. Choose successively larger finite sizes approximating the closed vacuum outputs and the indicated seam outputs. The input has representatives in a fixed slightly larger band. This contradicts (3). Thus approximating any bounded operator from the dense sets gives bounded strong-star Cauchy limits. The same diagonal comparison with the given implementing sequence at the respective sizes forces convergence to these limits. For any compact common support use an enclosing basis arc and one more enlargement. The zero-difference argument identifies coinciding representatives there.
>
> **⟨2⟩QED.** Products, linear combinations and adjoints can be implemented by the corresponding operations on representatives in one larger proper arc. This gives unital star homomorphisms. Strong-star continuity on balls gives normality by increasing suprema of projections, using separability. Consistency follows from step 1 and (3), including for general arcs by using representatives in any proper enlargement and the enclosing basis arcs.

**⟨1⟩QED.** Apply step 4 to step 1. C2 step 2 supplies simultaneous implementations in (1). For a neutral word use the trivial label and unit multiplicity vector. The finite full turn has the constant phase on each ordered sector, giving (2) in the limit. This proves the claimed part of the seam construction without using PR9's irreducibility or unitary charge endpoints.

## 2. Comparing the vacua

**Inputs.** Keep §1. Suppose the ordinary closed ground is simple. Assume the joint stress actions of [PR4 Q4](wave.md), specifically nonnegative ray rotations summing to the physical energy up to a common positive scale, continuous projective actions of the diffeomorphism covers with honest Möbius action, and compactly supported ray flows in the joint word algebras with the signed supports. Assume the Virasoro brackets on the energy core and preservation of each puncture. These are assumptions on the actions, without assuming the joint ground hypothesis used to obtain Q4 there. Use [R31.2](../modular-arcs.md#2-the-action-on-arcs) on the **closed** space with C2. Write $U_a$ for the amplified stress actions on $\mathcal K_a$. For an interval represented on the cover, use its plus coordinate and its reflected minus coordinate as in R31.2.

**Output PR30.2.** If $\mathcal K_a$ has a unit vector $\xi$ of energy zero, then for every lifted proper arc and every $b\in B(I)$,
$$
              \langle\xi,\sigma_{a,I}(b)\xi\rangle
                       =\langle\Omega,b\Omega\rangle .                \tag{4}
$$
If the actions on two consecutive lifts of a field in a small arc differ by a nontrivial scalar phase, that field must vanish.

**⟨1⟩1.** Both $\xi$ and $\Omega$ are invariant under the two Möbius covers.

**Proof.** Both zero modes vanish on either vector by positivity. Positive modes kill it by energy transfer. Each mode $L_{-1}$ kills it by the norm identity from $[L_1,L_{-1}]=2L_0$. These three modes generate the infinitesimal Möbius action on each ray. Use the integrated actions.

**⟨1⟩2.** For $I_0\Subset I$, consider Möbius pairs $g$ taking the box of $I_0$ compactly into that of $I$, with the indicated lifts. On $b\in B(I_0)$,
$$
    \sigma_{a,I}(U_1(g)bU_1(g)^*)=
                       U_a(g)\sigma_{a,I_0}(b)U_a(g)^* .
$$

**Proof.** Replace the two motions by diffeomorphisms compactly supported in the corresponding ray intervals of $I$ and agreeing near the two source closures, using [W36 Lemma 1](../dimer-conformal.md). Their unitaries lie in the joint word algebra by the compact-flow hypothesis and W36 Lemmas 2–3. The closed restrictions go to the seam actions by §1. The change back fixes a neighbourhood of the source box. Its two displacement supports are in the complementary ray intervals of the source with clearance. Their implementers commute with the source action on both spaces by locality, using finite disjointness and (1) for the neutral actions on the seam. This is the local replacement of R31.2 step 1. Projective phases cancel. R31.2 gives membership of the transported closed operator in $B(I)$.

**⟨1⟩3.** One can choose such $g_j$ contracting the box to an interior point with
$$
          U_1(g_j)bU_1(g_j)^*\ \longrightarrow\
                         \langle\Omega,b\Omega\rangle1
                        \quad\text{weakly on }\mathcal K_1.
$$

> **⟨2⟩1.** In each ray chart with origin at the target and pole outside the closed interval take the lift of $x\mapsto e^{-j}x$ starting from the identity. Then $U_1(g_j)\psi$ converges weakly to the projection of $\psi$ on the vacuum.
>
> **Proof.** A weak cluster vector is fixed in each factor by the unipotents with lower-left entry $s$ and unit diagonal. Conjugating these by $g_j^{-1}$ on the left and $g_j$ on the right replaces $s$ by $e^{-j}s$, so this follows from strong continuity. A vector fixed by one entire unipotent subgroup of a Möbius factor is fixed by that factor. Here is the matrix verification, exchanging upper and lower by conjugation if needed. If the upper translations $T(x)$ fix a vector, let $K(y)$ denote the lower ones. For $r>0$ the product
> $$
>          T((r-1)/y)\,K(y)\,T((r^{-1}-1)/y)
>                     =\begin{pmatrix} r&0\\ y&r^{-1}\end{pmatrix}
> $$
> tends as $y\downarrow0$ to the positive diagonal. The displacement of the vector is the one for $K(y)$, tending to zero. This also holds on the cover by continuity in $r$ from $1$ in the triangular subgroup. Hence the diagonal fixes the vector. Conjugating a lower translation to the identity by such diagonals proves invariance under the other unipotents. Together they generate the connected cover as in R31.1 step 1. The resulting joint invariant vectors have energy zero, hence are multiples of $\Omega$ on the closed space. The vacuum coefficient is unchanged by step 1. Use coordinates with the same signed spatial target on the two rays, so both source closures contract inside the desired lifted intervals.
>
> **⟨2⟩QED.** The conjugates of $b$ lie in $B(I)$ by step 2 and R31.2. Every weak cluster point therefore lies there. On $\Omega$ its value is the scalar multiple just computed, and $\Omega$ separates $B(I)$ by C2. The limit follows.

**⟨1⟩4.** Equation (4) holds.

**Proof.** Apply normality of §1 on $B(I)$ to step 3, using boundedness. The expectation of each conjugate on the seam equals the original expectation by steps 1–2. Exhaust the arc and use inner continuity and normality, or enlarge the arc before applying the argument.

**⟨1⟩QED.** For a field $b$ in one short lifted arc choose another open arc with separated closure. Use the two ordered placements, keeping the second arc fixed and shifting the first through a period. Each pair fits in a proper lifted chart because both intervening gaps are positive. If the first seam operator acquires a scalar $\zeta\ne1$, for every closed operator $c$ in the second arc apply (4) to $c^*b$ in each chart. It gives $\langle c\Omega,b\Omega\rangle=\zeta\langle c\Omega,b\Omega\rangle$. By cyclicity for the second arc and separation for the first, $b=0$.

## 3. A phase detected by an ordinary height field

**Inputs.** Keep §2. Let $k$ be an invertible simple central object with $g=Fk$. Write $s_p$ for the scalar of the inverse double crossing of $k$ and $p$. Use the unitary ribbon twist of [A1 §1](../annulus-lattice.md) and the normalised crossing trace of [A78.1](../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings). Call $p$ present when $H_p\ne0$.

**Output PR30.3.** If a present $p$ has $[Fp:1]>0$ and $s_p\ne1$, the seam $\mathcal K_g$ has no nonzero vector of energy zero.

**⟨1⟩1.** For any $q$ occurring on the $g$ seam, $\theta_q^{-1}=\theta_k^{-1}s_q/s_k$.

**Proof.** Write $q=kr$ with $r$ simple. By invertibility $[Fr:1]>0$, so $\theta_r=1$ by A1 at the empty word. The balancing identity gives $\theta_q^{-1}=\theta_k^{-1}s_r$. The inverse double-crossing scalars multiply on every tensor channel by the two hexagons and naturality, giving $s_q=s_ks_r$.

**⟨1⟩2.** Changing the lift in (1) by one period multiplies a field of label $p$ by $s_p$ or its inverse.

**Proof.** For each contributing $w\subset pq$ on the seam the ratio of the two eigenvalues in (2) is $s_w/s_q=s_p$ by step 1. Use the common conjugation convention of §1. If the seam has zero space the output is immediate.

**⟨1⟩QED.** Choose a nonzero $\eta\in M_p^1$ and a local endpoint $B_p$ with $B_p\Omega\ne0$ in a small arc by V4 (4) and presence. By C2 the closed field sends $\Omega$ to $B_p\Omega\otimes\eta\ne0$. Steps 1–2 and §2 would make this field zero if the seam contained an energy-zero vector. This is a contradiction.

**Scope.** The result excludes a hidden vacuum in the named seam on the chosen extraction. No existence of a critical interaction is assumed beyond the explicit analytic inputs. The finite label move in (2) and the continuous stress action in §2 need not coincide.
