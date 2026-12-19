# Can a neutral ring detect a charged vacuum?

*19 December 2026. PR47, proposed.*

Create a charge in an interval and test how much of its output stays at low energy. Even though the endpoint has a charged output, the squared response of a suitable local time average is a neutral word measurement. The obstruction comes from double crossing. A charge of energy zero can be placed on either side of the endpoint without changing its action on the vacuum. When this is possible, only the part of a crossed cup fixed by double crossing can contribute to the response.

## 1. Comparing the unit vacuum with a charged zero

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category in the conventions of [A1 §1](../annulus-lattice.md#1-setting) and $\mathcal Z=Z(\mathcal C)$, with forgetful functor $F$. Use the rings, common subtraction $D_n\ge0$, bounded finite-range word dynamics and chosen unit ground $\Omega_n$ of [PR1 §1](principle.md#1-the-underlying-data). On a common ordered heat extraction suppose [PR2 V3–V4](vacuum.md#4-the-intrinsic-local-net) hold. Denote the physical spaces by $H_q$, the energy in the $D_n$ units by $D_q$, and the unit ground by $\Omega\in H_1$. Write $\mathcal A(I)$ for the joint word algebra on a proper arc and $N(I)$ for its restriction to $H_1$. Let $\pi_q:N(I)\to B(H_q)$ be the restriction of the inverse lift of V4. For nonsimple $q$ take the direct sums over simple resolutions with their channel coordinates $K(v)$ of [A70.1](../charged-spectators.md#1-the-finite-family).

Assume $\ker D_1=\mathbb C\Omega$. Assume the stress actions used in [PR30 §2](twisted-vacuum.md#2-comparing-the-vacua) on the joint spaces: the energy-core brackets, two commuting actions $\mathscr U$ preserving the punctures, nonnegative ray rotations summing to $D/v$ for a common $v>0$, strongly continuous projective diffeomorphism-cover actions with honest Möbius restrictions, and compactly supported ray flows in the joint word algebras with the signed supports. These are assumptions on the actions. Allow zero spaces and extra zero energies in the other punctures.

**Output PR47.1.** If $z$ is simple and $\xi$ is a unit vector in $\ker D_z$, there is an isometry $U:H_1\to H_z$ with $U\Omega=\xi$ intertwining the representations of the neutral words on every proper arc. It has local endpoint representatives in every open arc. On a common cut line its simultaneous family $U_q:H_q\to H_{zq}$ is independent of the chosen placement inside the chart, and every $U_q$ is an isometry.

**⟨1⟩1.** The two states induced by $\Omega$ and $\xi$ agree on every proper joint word algebra.

> **⟨2⟩1.** Both vectors are Möbius invariant.
>
> **Proof.** Use PR30 §2 step 1 with $H_1,H_z$ in place of its two spaces. Positivity kills each zero mode and all positive modes. The $1,-1$ bracket kills the two modes at $-1$ on these vectors.
>
> **⟨2⟩2.** For $I_0\Subset J$ choose the Möbius pairs $g_j$ contracting the box of $I_0$ inside that of $J$, as in PR30 §2 step 3. For $A\in\mathcal A(I_0)$ the joint conjugates $A_j=\mathscr U(g_j)A\mathscr U(g_j)^*$ belong to $\mathcal A(J)$.
>
> **Proof.** Use the local replacement in [R31.2 step 1, substeps 1–2](../modular-arcs.md#2-the-action-on-arcs) on the joint algebras. This step uses only the signed compact-flow hypothesis, inner continuity and joint locality, with the local replacements from [W36 Lemmas 1–3](../dimer-conformal.md). Whole-box covariance and cyclicity on the joint space are unnecessary for this step.
>
> **⟨2⟩3.** The restriction $A_j|_{H_1}$ tends weakly to $\langle\Omega,A\Omega\rangle 1$.
>
> **Proof.** On $H_1$ the only joint Möbius-invariant vectors lie in $\ker D_1$. The contraction argument of PR30 §2 step 3 substep 1 therefore gives $\mathscr U(g_j)|_{H_1}\to |\Omega\rangle\langle\Omega|$ weakly. By ⟨2⟩1 this computes the weak limit on the vacuum. All cluster points of the restricted conjugates are in $N(J)$ by ⟨2⟩2 and have the same value on $\Omega$. Separation from V4 identifies this scalar operator as their only cluster point.
>
> **⟨2⟩QED.** The maps $\pi_z$ on $N(J)$ are normal by V4. They preserve bounded weak convergence, so ⟨2⟩3 gives the same scalar expectation on $\xi$. Invariance in ⟨2⟩1 made every expectation of $A_j$ on $\xi$ equal to that of $A$. Use an enlargement for any given proper arc.

**⟨1⟩2.** The densely defined rule $b\Omega\mapsto\pi_z(b)\xi$ on any $N(I)\Omega$ extends to the same global isometry $U$ on $H_1$ for every proper arc $I$, and $U b=\pi_z(b)U$ there.

**Proof.** Apply step 1 to $b^*b$ for well-definedness and isometry. The domain is dense by V4 (4) for the unit. On overlapping arcs the extensions agree on the dense set from a nonempty overlap by isotony. Join any two arcs by overlapping arcs on the circle. Taking $b b'$ on the dense local domain proves the intertwining identity for each $b$.

**⟨1⟩QED.** For any prescribed support arc choose a proper exterior arc containing its closed complement. The extension of $U$ by zero is in the corresponding rectangular corner of the joint commutant by step 2. Apply V4 step 3, then V4 step 5 for simultaneous implementation. Two placements inside one proper chart give the same unit column, hence the same family by V4 step 5 substep 3 after padding there. The square identity of A70.1 and the unital neutral lift give $U_q^* U_q=\pi_q(U^*U)=1_{H_q}$, including on reducible inputs by direct sums.

## 2. The double crossing bound

**Inputs.** Use §1 with a charged zero $\xi\in H_z$ and its family $U^z=U$. Fix a proper chart, in which a smaller arc has positive clearance on both sides. Work with endpoints supported compactly in that smaller arc. For simple $p$ let
$$
  M_{z,p}=c_{p,z}c_{z,p}\in\operatorname{End}_{\mathcal Z}(zp),\qquad
  P_{z,p}=1_{\{1\}}(M_{z,p}),\qquad
  \beta_{pz}=\frac{\operatorname{Tr}_{zp}P_{z,p}}{d_zd_p} .              \tag{1}
$$
Here $c$ is the braiding of the centre, $P_{z,p}$ is its double crossing projection at eigenvalue one, $d_a$ is categorical dimension, and the trace is categorical. These definitions are also used for $z=1$. Suppose $B:H_1\to H_p$ has a simultaneous endpoint family and $T=T^{\bar p}$ is its conjugate family, so $B$ is the unit column of the conjugate of $T$. Assume $T_p:H_p\to H_{\bar p p}$ is contractive.

**Output PR47.2.** For each such endpoint,
$$
                            \|B\Omega\|^2/d_p\le\beta_{pz}.           \tag{2}
$$
If $z\ne1$, the dimension-squared weighted mean of $\beta_{pz}$ over all simple $p$ is at most $1/2$.

**⟨1⟩1.** The range of $U_p$ is fixed by $K(M_{z,p})$.

> **⟨2⟩1.** For every endpoint family $V^p$ supported inside the smaller arc,
> $$
>     V^p_z U_1=K(c_{p,z})U_p V^p_1,\qquad
>     U_p V^p_1=K(c_{z,p}) V^p_z U_1 .
> $$
>
> **Proof.** Place $U$ first strictly to the left of the support and then strictly to the right, using §1. Apply [A70.3 (3)](../charged-spectators.md#3-composition-neutral-action-and-exchange) by V4 step 5 on the unit input. The two placements of $U$ give the same maps on the common chart by PR47.1.
>
> **⟨2⟩QED.** Compose the two relations using contravariant precomposition. This gives $K(M_{z,p})U_p V^p_1=U_p V^p_1$. Apply both sides to $\Omega$ and use the density of these outputs in $H_p$ by V4 (4). In particular $K(P_{z,p})U_p=U_p$ by finite functional calculus for the central unitary $M_{z,p}$.

**⟨1⟩2.** Write $r=\bar p$ and $j=K(v_0)^*:H_1\to H_{rp}$ for $v_0=R_p/\sqrt{d_p}:1\to rp$. If $W=K(c_{r,z}\otimes1_p)U_{rp}$ and $\Pi=K(1_r\otimes P_{z,p})$, then
$$
       T_p^*j\Omega=B\Omega/\sqrt{d_p},\qquad
       W^*W=1_{H_{rp}},\qquad \Pi W T_p= W T_p .                     \tag{3}
$$

**Proof.** For charge $r$ added to input $p$ at output $1$, the vertex bend of A70.1 sends $v_0$ to $1_p$ by the conjugate equations. Its adjoint identity gives the first equality. The second uses §1 and unitarity of the crossing. Place $U$ left of $T$ in (3) of A70.3 on input $p$ to get $W T_p=T_{zp}U_p$. Naturality of $T$ on the nonsimple input $zp$ and step 1 give the last identity.

**⟨1⟩3.** The squared norm $\|\Pi W j\Omega\|^2$ equals $\beta_{pz}$.

> **⟨2⟩1.** For the arrow $C:z\to rzp$ defined by
> $$
> C=(c_{r,z}^*\otimes1_p)(1_z\otimes R_p)
>      =(1_r\otimes c_{p,z})(R_p\otimes1_z),
> $$
> one has $W j\Omega=K(C)^*\xi/\sqrt{d_p}$.
>
> **Proof.** Apply naturality of the family $U$ at the cup $v_0^*$ to commute $U_{rp}$ through $j$, and use $U_1\Omega=\xi$. Then apply contravariance and preservation of adjoints of $K$. The second expression for $C$ follows from $c_{rp,z}(R_p\otimes1_z)=1_z\otimes R_p$ and the hexagon expansion of $c_{rp,z}$.
>
> **⟨2⟩2.** The central expression $C^*(1_r\otimes P_{z,p})C$ is $d_p\beta_{pz}1_z$.
>
> **Proof.** The expression is scalar by simplicity of $z$. Substitute the second expression for $C$ from ⟨2⟩1. By the spherical partial trace of A1, the result is the left partial trace over $p$ of $c_{p,z}^*P_{z,p}c_{p,z}$ on $pz$. Taking the full categorical trace gives $\operatorname{Tr}_{zp}P_{z,p}$ by cyclicity. Divide by $d_z$.
>
> **⟨2⟩QED.** Conjugating $\Pi$ by $K(C)^*$ in the squared norm takes the central expression of ⟨2⟩2 to its $K$ action on $H_z$. Divide by $d_p$ and use $\|\xi\|=1$.

**⟨1⟩4.** For $z\ne1$,
$$
       \sum_p \frac{d_p^2}{\mathcal D^2}\,\beta_{pz}\le\frac12,
                 \qquad \mathcal D=\sum_{a\in\operatorname{Irr}\mathcal C}d_a^2 .   \tag{4}
$$

**Proof.** On the spectrum of the unitary $M_{z,p}$, the indicator of one is bounded above by $(1+\operatorname{Re}M_{z,p})/2$ in operator order. Take the normalised categorical trace. The real part of that trace on $M_{z,p}$ is $\mathcal D\operatorname{Re} C_{zp}/(d_z d_p)$ for the torus matrix $C$ by [A78.1](../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) and cyclicity, which also removes the inverse-crossing convention in the real part. [A52.1 (1)](../turned-ring.md#1-changing-the-direction-of-the-trace) gives $C\mathbf d=\mathcal D e_1$, $\mathbf d=(d_p)_p$. Thus the weighted mean of those real parts is zero for $z\ne1$. The weights sum to one by the dimension of the centre, equivalently A78.1 with the trivial subcategory.

**⟨1⟩QED.** By (3), $T_p^*j\Omega=(WT_p)^*\Pi W j\Omega$. Its norm is at most $\|\Pi W j\Omega\|$ since $T_p$ is contractive. Apply step 3 for (2) and step 4 for (4).

## 3. Fixed positive-time tests

**Inputs.** Use the finite setup of §1 on an unbounded size schedule. Assume a uniform positive gap above the simple ground in the **unit** puncture and a uniform bound on the joint heat trace at each positive time. Assume every sequence of sizes has a further extraction with the hypotheses of §1. Fix any nonempty proper open arc $I$ with positive complementary length. At size $n$ let $X_n$ be its segment of whole cells and let $B_{p,n}(s):K_{1,n}\to K_{p,n}$ be the endpoint of a coupon $s: Fp X_n\to X_n$. For $\tau>0$ define
$$
 \Phi_\tau(x)=\frac1\tau\int_0^\tau e^{itx}\,dt,
 \qquad
 R_{p,n}(\tau)=\max_{\|s\|\le1}
        \frac{\|\Phi_\tau(D_{p,n}) B_{p,n}(s)\Omega_n\|^2}{d_p}.     \tag{5}
$$
Here $D_{p,n}$ is the restriction of $D_n$ to the $p$ puncture. The maximum is over the finite morphism space with the categorical operator norm. The bound $\|B_{p,n}(s)\|\le\sqrt{d_p}$ from A70.1 gives $0\le R_{p,n}\le1$.

**Output PR47.3.** A sufficient condition for a uniform joint gap above the unit ground and uniformly bounded lowest energies in **all** punctures is that for one fixed $\tau>0$ and some nonempty set $P$ of simple probes,
$$
     \liminf_{n\to\infty} \min_{z\ne1}\max_{p\in P}
                \big(R_{p,n}(\tau)-\beta_{pz}\big)>0 .              \tag{6}
$$
In particular one can instead test
$$
        \liminf_{n\to\infty}\sum_p \frac{d_p^2}{\mathcal D^2}
                 R_{p,n}(\tau)>\frac12 .                           \tag{7}
$$
Conversely if the four PR1 conditions hold, then
$$
                \lim_{\tau\downarrow0}\liminf_{n\to\infty}
                                 \min_p R_{p,n}(\tau)=1.             \tag{8}
$$
Thus (6) is necessary at some fixed $\tau$ whenever $P$ generates $\mathcal Z$. More generally any positive weights $w_p$ with $\sum_{p\in P}w_p=1$ on such a generator set give an equivalent test at some fixed $\tau$ by replacing (7) with $\liminf_n\sum_{p\in P} w_p R_{p,n}(\tau)>\max_{z\ne1}\sum_{p\in P} w_p\beta_{pz}$. These necessity claims refer to the current hypotheses and PR1. The proof of (8) needs only PR1 itself and the finite setup.

**⟨1⟩1.** On an extraction as in §1, if $\ker D_z\ne0$ for a simple $z$, then every simple $p$ has $\limsup_n R_{p,n}(\tau)\le\beta_{pz}$ there. If $H_p=0$ on an extraction, then $R_{p,n}(\tau)\to0$ there.

> **⟨2⟩1.** Along a subsequence realising the upper limit for a fixed $p$, the optimisers $s_n$ have a weak tuple limit which V4 implements with its conjugate on a slightly larger arc.
>
> **Proof.** The maximum exists by compactness at each finite size. Include $s_n^\sharp$ and all the incoming channels in the weak tuple of V4 step 5 substep 1. The norms of $s_n$ and $s_n^\sharp$ are bounded by $1$ and $\sqrt{d_p}$ by A54.2. Choose the larger arc inside a proper chart with room on both sides. Use V4 step 5 substep 2 to implement that limit. The limit family of $s_n^\sharp$ is contractive on all inputs, since its original finite squares are $\pi_{q,n}(s_ns_n^*)\le1$ by A70.1. Weak compression convergence alone suffices for this bound.
>
> **⟨2⟩2.** The norms in (5) along this subsequence converge to $\|\Phi_\tau(D_p) B\Omega\|^2/d_p$, where $B$ is the limiting unit column.
>
> **Proof.** For any fixed cutoff $E$ outside the limit spectrum, the energies at most $E$ lie in a fixed finite set of ordered coordinates by the heat bounds. On these coordinates the weak tuple and the multiplier both converge. The higher output norm is at most $\sqrt{d_p}\min(1,2/(\tau E))$, since $|\Phi_\tau(x)|\le\min(1,2/(\tau |x|))$ for $x\ne0$. Let $E$ increase with $\tau$ fixed. If the physical output is zero the same estimate, with the low band eventually empty at every cutoff, gives the assertion for the absent space uniformly in $s_n$.
>
> **⟨2⟩QED.** The limiting multiplier is contractive. For a charged zero use §2 on the implemented pair of ⟨2⟩1 and the limit of ⟨2⟩2. The absent case was established in ⟨2⟩2.

**⟨1⟩2.** Under (6) there is a uniform joint gap.

**Proof.** If the joint gap fails, some sequence of second energies tends to zero, with the second eigenvalue counted with multiplicity. By the unit gap and the finite label set, one fixed nonunit $z$ has bottom tending to zero on a further sequence. Take the extraction of §1 there. It has $\ker D_z\ne0$. By step 1 and finiteness of $P$, the upper limit of $\max_{p\in P}(R_{p,n}(\tau)-\beta_{pz})$ is at most zero on this extraction. This contradicts (6).

**⟨1⟩3.** Under (6), the probes present on every extraction generate $\mathcal Z$, and the lowest energies of all labels stay bounded on the full schedule.

> **⟨2⟩1.** On any extraction the fusion subcategory $\mathcal E$ generated by the present probes is all of $\mathcal Z$.
>
> **Proof.** If $\mathcal E$ is proper, its centraliser contains a simple $z\ne1$ by A78.1 and $\dim\mathcal Z=\mathcal D^2$. For a present probe $p$, centralisation gives $\beta_{pz}=1\ge R_{p,n}(\tau)$. For an absent probe, step 1 bounds the upper limit by zero, and $\beta_{pz}\ge0$. Use this $z$ in (6).
>
> **⟨2⟩QED.** Use the joint gap in step 2 and V4 from the hypotheses to apply [PR2 V5](vacuum.md#5-how-many-charges-need-a-separate-upper-energy-bound) on each extraction. By ⟨2⟩1 all simple labels are then present there. If any bottom energy were unbounded on the full schedule, pass to sizes along which it diverges and repeat the argument. Its space would be zero on the resulting extraction, a contradiction.

**⟨1⟩4.** Both weighted conditions imply (6) for the corresponding lists of probes.

**Proof.** For each $z$, the maximum over $P$ in (6) bounds the weighted average of the same differences from above. For (7), take the full list and use (4) for its obstruction bound. For the other weighted condition use its maximum over $z$ directly.

**⟨1⟩5.** Under PR1, (8) holds.

> **⟨2⟩1.** On any common PR1 extraction and for each $p$ one can implement a family adding $r=\bar p$ by coupons $t_n$ compactly supported inside $I$ and $s_n=t_n^\sharp$ such that $\|B_{p,n}(s_n)\Omega_n\|^2\to d_p$. The outputs have vanishing tails above increasing energy cutoffs, with size taken first.
>
> **Proof.** All labels are present by PR1 §2. Choose the unitary family adding $r$ from V5 in an inner subarc and use the simultaneous representatives with adjoints from V4. The limit satisfies $T_p^* K(v_0)^*\Omega=B\Omega/\sqrt{d_p}$ by the adjoint identity in (3), which is independent of the existence of a charged zero. Since $T_p$ and the cup injection on the unit channel preserve the relevant norms, $\|B\Omega\|=\sqrt{d_p}$. Here $T_p^*$ is unitary by V5. Full output convergence yields the norm limit and the tails in ordered coordinates. Extend the finite coupons to $X_n$ using A54.2 and A70.1.
>
> **⟨2⟩2.** The coupons $s_n$ in ⟨2⟩1 can be taken contractive without loss of these limits.
>
> **Proof.** By A70.1 the first square of $T(t_n)$ is the joint action of $s_n s_n^*$. On every physical input it converges to the identity by the full implementation with adjoints and unitarity. Put $E_n=\max(1,s_n s_n^*)^{-1/2}$ by functional calculus on $X_n$. The joint actions of $E_n$ converge strongly to the identity by uniform polynomial approximation on a fixed bounded spectrum. The coupons $E_n s_n$ are contractions, and the change to $B_{p,n}(s_n)\Omega_n$ tends to zero in norm by the strong limit of $E_n$ on the already convergent vectors. This preserves the tails.
>
> **⟨2⟩3.** Given any sequence of size–time pairs $(n_j,\tau_j)$ with $n_j\to\infty$, $\tau_j\downarrow0$, every PR1 extraction admits these contractions for which the filtered squared output divided by $d_p$ tends to one.
>
> **Proof.** On a fixed energy band $\Phi_{\tau_j}$ tends to one uniformly. Off the band the error in the filtered vector is bounded by twice the tail from ⟨2⟩1–2. Increase the cutoff after taking $j\to\infty$.
>
> **⟨2⟩QED.** If (8) failed, choose such size–time pairs and, by finiteness, one fixed $p$ with $R_{p,n_j}(\tau_j)$ bounded away from one along them. Apply the common PR1 extraction and ⟨2⟩3 to contradict the maximum in (5).

**⟨1⟩QED.** Steps 2–4 prove sufficiency. If $P$ generates, every nonunit $z$ fails to centralise some $p\in P$ by the hexagons and A78.1. For that $p$, $\beta_{pz}<1$ by faithfulness of the categorical trace. Thus both the minimum over $z$ of the maximum positive excess at $R_p=1$ and the weighted slack at $R_p=1$ are positive. Apply (8) to obtain the necessity at sufficiently small fixed $\tau$. For (7) the slack at $R_p=1$ is $1/2$.

## 4. A criterion beyond reflected bonds

**Inputs.** Use the finite setup of [PR1 §§1–2](principle.md#2-a-criterion-for-any-unitary-input) on an arbitrary unbounded schedule with $\dim\mathcal C>1$. Keep $D_n\ge0$ on the joint sum and the heat growth bound of spectral control, but impose the uniform simple-ground gap only in the unit puncture. Assume joint (I), (II) and the unit-column condition (III).

**Output PR47.4.** Under these assumptions the four PR1 conditions are equivalent to (7) of §3 for some fixed positive $\tau$, or to the generating-set variants of §3. The pair response may be measured by the neutral word of [PR48.1](neutral-tests.md#1-measuring-the-pair-with-a-neutral-word) at a sufficiently short fixed time.

**⟨1⟩1.** The hypotheses of PR47.3 hold.

**Proof.** The joint heat growth gives every fixed positive-time bound. Apply [PR3 M2](overlap.md) to (I) and take V3–V4 extractions. Under (II) and (III) the proof of [PR31 §1 step 3](closed-test.md#1-before-assuming-a-gap-on-all-punctures) obtains Q1–Q4 with simplicity in just the unit. This step uses the joint heat and preparation bounds from the preceding steps of PR31, which are given here. In Q3 the leading coefficient preserves the unit sector and its zero space. It acts by a scalar on the vacuum by unit simplicity. No reflection property is needed in this stress argument.

**⟨1⟩QED.** The missing gap and upper energies are exactly the sufficient conclusions of PR47.3. Under PR1, (8) gives the pair test at arbitrarily small fixed positive times, in particular within the propagation collar in PR48.1. Use (3) there for the neutral measurement in either implication, at a time within that collar.

**Scope.** The upper bound in §2 comes from the full double crossing projection and applies to noninvertible $z$. For a pointed centre each $\beta_{pz}$ is zero or one, since $zp$ is simple. A single probe suffices in (6) when it generates the centre. [PR48](neutral-tests.md) also obtains the preliminary joint heat, preparation and compressed energy estimates from unit-ring tests in the reflection setting.
