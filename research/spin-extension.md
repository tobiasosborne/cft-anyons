# Can we remove the parity hypothesis on the finite group?

*16 December 2026. W69, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/spin-extension.md).*

**Question.** How could the hopping prescription work for a finite group of odd order? If parity is imposed by adjoining a central involution, its own fluxes give unwanted charges. Can the ordinary local spin observables remove them?

**Result under the inputs below.** For **every** finite group $G$ take a nonzero faithful finite-dimensional unitary $V$ with $-1_V\notin V(G)$. The regular representation is a uniform choice. No trivial summand is required. When $-1_V\in V(G)$ the group already contains parity and the even theory applies directly. Use $Y=\Lambda^* V$ in ordinary $\operatorname{Rep}G$ and the single bond of [W50](symmetry-hopping.md). Keep all $G$-invariant site operators. On the whole neutral doubling tower the time-zero net is a local extension of the even observable net by a local odd unitary. It is Haag dual, irreducible and strongly additive. In particular this extends the **net**, beyond adding a second summand to the heat trace. The argument uses the proposed [W62](flux-wavelet.md), [W64](flux-gauges.md) and [W65](flux-double.md).

## 1. Two seams in one spin chain

For the proof use $\widetilde G=G\times\langle z\rangle$ with $z^2=1$ and $\widetilde V(gz^a)=(-1)^a V(g)$. This representation is faithful by the hypothesis excluding $-1_V$. Write $\eta(gz^a)=(-1)^a$ and $h=\operatorname{ord}(\det\widetilde V)$. Double from a sufficiently large multiple of $4h$. The additional group is a device for analysing parity. The physical rings have group $G$.

We use the following scope of the earlier proofs with reducible $\widetilde V$.

* W50 items 1–3 and [W61](equivariant-flux.md) use the scalar action of $z$, cancellation of the sea determinant, tensoring the orbital estimates by a finite flavour space, and the spectral decomposition of a unitary seam. These steps work without irreducibility. The first-shell count in W50 item 4 would change and is unused.
* Every simple of a subgroup occurs in some tensor power of the restricted faithful representation. Indeed its matrix entries separate points, so products and constants span all functions on the finite subgroup by interpolation. They are coefficients of the powers, so no irreducible coefficient space can be missing. To realise the unit in positive degree one may also take a determinant power. This supplies the multiplicity input of W61.2 and [W59′](charge-packets.md).
* W62 and W64 transport each spectral subspace, and the packet tests of W65 require only separation of points and the preceding multiplets. The bundle operations in [W66](flux-exchange.md), the index proof in [W67](flux-index.md) and the stress computation in [W68](flux-covariance.md) likewise use no irreducibility of the flavour space. In W66 §5 the specific irreducible example has a separate purpose.

Take the [A1](annulus-lattice.md) puncture $(g,\pi)$ for $G$. On its fibre the Hilbert space is $\operatorname{Hom}_{C_G(g)}(\pi,Y^{\otimes n})$ with W61's trace factor. Resolve **both** eigenvalues $(-1)^a$ of total particle parity. The W61.1 reordering sign on parity $a$ gives seam $-\widetilde V(z^a g)$. Equivalently the two subspaces are exactly the $\widetilde G$ multiplicities with labels $(g,\pi\eta^a)$, viewing $\pi$ as trivial on $z$. Their class sizes agree. On each use the same vacuum subtraction $-2d\csc(\pi/n)$, $d=\dim V$. The limiting Hilbert spaces, heat operators, real times and sampled rotations are the direct sums of those two W61–W62 limits. For the physical vacuum puncture denote them by
$$
 \mathcal K=\mathcal K_+\oplus\mathcal K_-,\qquad
 \mathcal K_+=\mathcal H_1^{\widetilde G},\qquad
 \mathcal K_-=(\mathcal H_z^G)_{\rm odd}.
$$
Here $\mathcal H_r$ is the full excitation space with seam $-\widetilde V(r)$. The vacuum $\Omega$ is unique since the second summand costs at least $d/4$ in the limit. The parity unitary on the direct sum will be denoted by $P$.

**Spin refinement.** On the tensor product of sites insert the W62 details in each cell, two filled and two vacant, interleaving them with the four retained sites. Conjugate by the W62 orbital circuit, whose gates are the ordinary site matrices of the corresponding local exterior unitaries. At the cut use the A1 rotation of the gate. On operators insert identities on the detail slots and conjugate by the same circuit. This is a unital $*$-homomorphism before restriction, with support enlargement $O((\log n)^2/n)$ including subsequent steps. Prepared detail pairs have even degree, so the vector insertion equals the exterior one with details wedged on the right. Their total character is trivial, and local preparation in groups of $h$ cells works as in W62. Each gate is even, so its spin action in parity $a$ is the W62 orbital gate with that seam. Thus the vector step is the direct sum above and intertwines the spin operator map, also on operators switching parity. The prefix wrapped through the cut gets $g$ on the spin tensor factors, in agreement with A1.

There is a trap here. Identity insertion in the **spin** algebra need not equal CAR insertion into retained modes. For example, putting one site between the ends of a hopping term puts that site's parity into the Jordan–Wigner formula for the retained CAR hopping. Identity insertion does not. Agreement on prepared details would give no equality on the whole Hilbert tower. We identify the represented local algebras below using both inclusions.

## 2. Two kinds of local limits

On $\mathcal K$ let $B(I)$ be the weak closure of the local spin images on arcs whose full future collars fit in $I$. One can equivalently take the join over compact subarcs with this property. Locality holds since lifts to any common finer spin stage commute for disjoint supports. Parity acts on the tower and preserves these algebras. The vector maps induce the represented spin operators on the dense increasing union of stages by acting at each later stage. They are bounded by the initial operator norm, and the same rule gives their adjoints. If $I_n$ is the vector embedding, the represented operator agrees with $I_n X_n I_n^*$ on the range of $I_n$. For a uniformly bounded family the difference tends strongly to zero, also for adjoints, since $I_n I_n^*\uparrow1$.

Write $A$ for the W50 net of $\widetilde G$ in its vacuum $\mathcal K_+$ and $j$ for its diagonal chart action on $\mathcal K$ in the vacuum and the W65 label $(1,\eta)$. This action is faithful and normal on each chart. We claim
$$
 j(A(I))\ \subset\ B(I).
$$
Indeed approximate each invariant field polynomial on compactly supported smooth tests by sampling it on the two W62 carriers in a lift of $I$. Average over $\widetilde G$. This is an even local spin matrix, read across the seam with the physical A1 rotation. By W61.1 its restrictions use the two required chart transitions. On fixed words the samples converge strongly with adjoints by the Fourier tail estimate of W62 §4 and the CAR norm bound. This uses only the vector comparison. Scalar phases cancel separately on each block. Close weakly using smooth density and normality. The same test gives the diagonal action on every other physical puncture.

**An odd unitary in every arc.** Take a compact interval $K$ with nonempty interior in $I\cap(0,1)$, away from the seam. Choose a smooth scalar unitary $q$ equal to $-1$ to its left and $+1$ to its right, changing only inside $K$. Take in $K$ a W59′ multiplet $C$ for the one-dimensional character $\eta$. It is an odd $G$-invariant **unitary**. Use the uniformly bounded odd, $G$-invariant packet contractions $C_n$ of W66 §6, with a common diagonal truncation for all the finitely many seams. They use the same unwrapped finite CAR matrix in every sector. If $V$ contains a fixed unit vector, one may simply take a Majorana $a^*(f)+a(f)$ on a smooth unit packet of that flavour and its normalised samples. Set
$$
 U_{K,n}= C_n D_n(q\,1_V).
$$
Here $D_n$ includes W64's even-site determinant. Every odd monomial of $C_n$ has the same Jordan–Wigner prefix consisting of all site parities to the left of $K$. The gauge contributes exactly that same prefix and acts trivially to the right, up to a scalar. The product is consequently an odd **spin** contraction supported in $K$, invariant under $G$.

For either output seam $r=z^ag$ extend the path by
$$
 q(x+1)1_V=\widetilde V(r)^{-1}q(x)1_V\widetilde V(zr).
$$
This is smooth because the endpoints are flat. On the W61 labels its block from $zr$ to $r$ converges strongly with adjoints to
$$
 U_K^r=\iota_r(C)D_{r\leftarrow zr}(q\,1_V).                              \tag{1}
$$
This follows from W64 and the sampling argument of W66 §6. It flips parity and commutes with $C_G(g)$. The two blocks together are unitary on the physical puncture. No finite-size odd unitary is required.

We spell out the relative phases in using (1). In W64 §6 write the tower comparison as $I_{r,n}\lambda_{r,n}J_{r,n}^*\to W_r$. There are finitely many seams. Choose a common subsequence along which all the scalars converge, and absorb their limits into the $W_r$ so that $I_{r,n}J_{r,n}^*$ converges along it. Do this equivariantly on conjugate seams, since the finite steps, label maps and sea choices are equivariant. This fixes coordinates on the **whole** towers. The subsequence is used to exhibit a bounded element of the weak closure. No step of the tower is discarded. Equation (1) now puts the odd unitary $U_K$ in $B(I)$. No assertion of a full-sequence phase for the raw $U_{K,n}$ is necessary.

## 3. Nothing else can enter

We will use
$$
 U_K j(A(I)) U_K^*=j(A(I)),\qquad U_K^2\in j(A(I))\quad (K\Subset I).     \tag{2}
$$
For an unwrapped neighbourhood this follows directly from (1). Conjugation of an even invariant polynomial is conjugation by $C$ after the change of tests by $q$. The answer on both blocks is the same local even invariant. For the square the answer is the product of $C$ with its $q$ transform, times the even implementer of the local loop $q^2$. The loop in the $r$ chart is exactly $j_r(D(q^2))$ by W64 §5, by trivialising the chart with a gauge equal to one there. The same argument applies to the inverse.

For a general arc containing $K$ split it at both endpoints of a slightly larger unwrapped interval about $K$ contained in that arc. W65 strong additivity gives the whole algebra. The remaining pieces commute with $U_K$ by spin locality. This proves (2) also for wrapped arcs. On the line $U_K$ therefore normalises $j(A)$, since every bounded interval fits with $K$ inside a larger bounded interval.

For any proper arc $I$, choose another such unitary $U_L$ in the interior of its complement $I'$. An **even** operator $X$ commuting with $j(A(I'))$ and $U_L$ has vacuum block $x\in A(I)$ by W50 duality. The even difference $X-j(x)$ vanishes on $\mathcal K_+$ and commutes with $U_L$, which takes $\mathcal K_+$ onto $\mathcal K_-$. Hence $X=j(x)$. An odd operator with these commutations becomes even upon right multiplication by $U_K^*$ for $K\Subset I$. The commutant is parity stable, so this proves simultaneously
$$
 B(I)=j(A(I))+j(A(I))U_K=B(I')',\qquad B(I)^P=j(A(I)).                 \tag{3}
$$
In fact the two displayed summands belong to $B(I)$, which by locality is in the commutant just computed. The argument compares operators on the entire tower, including all details.

Strong additivity follows from (3) and W65 by choosing $K$ on either side of the removed point. The vacuum is cyclic on each arc since $j(A(I))\Omega$ is dense in $\mathcal K_+$ and $U_K$ maps it onto a dense subset of $\mathcal K_-$. Locality gives separation. On the line the two $A$ sectors are irreducible and inequivalent by W65, and the odd unitary interchanges them, so the spin net is irreducible. Splitting the complementary arc at infinity also gives line Haag duality. This proves the proposed time-zero result.

**Limit.** The extra summand here is prescribed by the physical spin sites. Dropping it would leave the $\widetilde G$ fixed points. This study alone does not classify the spin charges or identify a chiral holomorphic theory.

**Diagnostic.** The [exact sign tests](../tests/test_spin_extension.py) use $G=C_3$ and $V=1\oplus\chi$. On all 256 words of four sites they check the cancellation for a fixed-flavour Majorana. A bare field has a string only to its left. A separate three-mode test detects the failure of retained CAR insertion on an occupied detail. These are local tests and do not use sea divisibility.
