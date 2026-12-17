# Can all twelve chiral Haagerup charges carry the actual OAR time?

*16 December 2026. HJ26, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-chiral-time.md).*

**Question.** Can we do for the chiral theory with its nontrivial superselection sectors what [HJ18](haagerup-vector.md) does for the full diagonal vacuum? How much generality does the answer have?

**Result under the inputs below.** With the imported chiral input, one cyclic family reaches all twelve chiral representations with actual state refinements, physical time, bare rotations and a common reducing local algebra. Charged operations have the qualifications in §2. This also applies to the twisted finite-group doubles of [L50](chiral-groups.md). It gives no chiral net existence theorem for a previously unrealised centre.

## 1. Haagerup

Use [HJ4 §1](haagerup-annulus.md), including the external strongly local chiral theory of charge $c=8$, its complete rationality, heat traces and a matched braided identification in the Connes-fusion orientation. Strong locality gives the conformal net with local diffeomorphism implementers by [Carpi, Kawahigashi, Longo and Weiner, Theorem 6.8, p. 53](https://arxiv.org/pdf/1503.01260v4#page=53). Use the actual assignment of $a,c_0$ in the given identification. Existence of the assignment suffices here.

For outgoing $X$ and incoming $z=X^\vee$, take
$$
      \mathcal K_{z,k}
        =\operatorname{Hom}_{\mathcal H_3}(Fz,\rho^{\otimes 2m_NN}),
                \qquad N=n_kR_k,\qquad n_k=32\cdot2^k .
$$
Use $Y=\rho^2$ with lift $\mathbf1\oplus d_i$ from [L26 §3](central-blocks.md). Its square upstairs contains two central units, and its ordinary square contains every simple downstairs. Thus $1\oplus Y$ works as the probe of [L68](chiral-vector.md). Take all central trials and their unitary half-braidings. The common Hamiltonian has range at most $4m_N=O(\log N)$ particles and period $2m_NR_k$. The heat and physical real-time limits on that source are $e^{-\beta D_X}$ and $e^{itD_X}$, with the latter understood on the physical image. Both observation-size and represented stage evolutions work. A rotation by one period acts exactly on the comparison as $e^{2\pi i D_X/n_k}$. On an eigenlabel of weight $h$ the bare full turn is therefore $e^{2\pi i h}$.

The two-interval equality used to find the vacuum in L38 cannot be assumed on this chiral net. [L62](chiral-cells.md) instead places a conjugate charge in a single cell, finding a vacuum copy first, then every other sector. [L63](chiral-bins.md) compares these choices through an operation supported in an arbitrarily short exterior interval. This is what ties the representations of the local observables together. The vacuum interval algebra on the heat support is the given chiral algebra. The simultaneous **reducing** interval image is exactly the same algebra represented in all twelve sectors. A projection detecting the trial in a small arc gives an explicit extra joint compression, so the reducing qualification cannot be dropped.

These twelve Hilbert spaces are chiral superselection sectors. In HJ18 the twelve **paired summands** all occur *inside one vacuum space* and are coupled by local fields. The nontrivial punctures of a full diagonal theory with a defect line are a third problem, addressed separately in [HJ23](haagerup-time.md).

## 2. Charged operations

Take any two sectors $X,Y$ and a proper arc $I$. A bounded map $T:H_X\to H_Y$ satisfying
$$
           T\pi_X(a)=\pi_Y(a)T\qquad (a\in A(I'))
$$
has actual charged lattice representatives by [L69](chiral-endpoints.md). One can take a simple incoming strand $q$ and an isometry $Y^\vee\to qX^\vee$. The compressed maps tend strongly with adjoints to $T$. To obtain **full outputs** use a separate time average of width $1/n_k$ for each insertion. This gives products of the chosen maps and their adjoints at arbitrary times on physical states. Before averaging, an exterior projection seeing the new mark forbids full norm convergence whenever $X\ne Y$ and the transfer is nonzero. The event-restricted equal-time test of L69 §4 has its own single normalisation.

For example take $X=0$, choose the nonvacuum sector $Y=b$, localise it in $I$ and take a unitary $T:H_0\to H_b$ identifying the exterior representations. With $q=b^\vee$ the fusion arrow at the hole is the identity. The two transfers, with separate shrinking averages, give the vacuum amplitude
$$
               \langle T\Omega,e^{-itD_b}T\Omega\rangle .
$$
At $t=0$ it is one, with no intermediate heat. This need not be a single exponential since $T\Omega$ need not be a lowest-weight vector. Inserting a full rotation yields the twist. For $b$ it is one since its lowest weight is one. Choosing one of the $d_i$ instead tests a nontrivial twist. These numbers alone do not measure the braided equivalence.

## 3. Other fusion categories

The proof of L68–L69 only needs the [L49](chiral-realisation.md) inputs with the local diffeomorphism covariance of L62, and the site of [L48](universal-site.md) suffices. For the group-theoretical case the sector traces and centre identification come from L50. Here are details ensuring that the additional covariance is available even if the extension step of the construction there is initially read as Möbius covariant only.

Take the indicated permutation fixed point net $A$ of the holomorphic lattice tensor power. Its diagonal diffeomorphism implementers commute with permutations and the local ones belong to the fixed interval algebra. Restriction to its vacuum subspace gives diffeomorphism covariance there. Let $A\subset B$ be the finite-index irreducible local extension used in L50 §3. Write $\pi$ for the representation of $A$ on the vacuum space of $B$. The Möbius unitaries $U_B$ preserve the subsystem, and $\pi$ has finite multiplicities and finitely many irreducible summands as in L50 §1.

For diffeomorphisms supported in an interval, the projective class of the local implementer in $A$, mapped by $\pi$, is a continuous projective representation of that subgroup. For closed supports use a slightly larger proper interval to apply $\pi$, consistently by isotony. By [Henriques, Theorem 11, p. 12](https://arxiv.org/pdf/1706.08471#page=12) these compatible maps into the projective unitary group define a continuous homomorphism on the universal cover of the orientation-preserving diffeomorphism group. Its values lie in the projective image of the globally represented Virasoro algebra, since the local implementers generate that subnet. They implement the correct action on $\pi(A)$ by checking inside the supporting interval and outside, then using strong additivity.

On the covering Möbius group let $[W(g)]$ denote these projective implementers. The class $[U_B(g)W(g)^*]$ is in $\operatorname{U}(\pi(A)' )/\mathbb T$, where the commutant is taken over all intervals. The two implementations give the same action on $\pi(A)$, and $W(g)$ commutes with that commutant since it is in the global represented Virasoro algebra. Consequently the ratio is a continuous homomorphism to a compact Lie group, by the finite multiplicity result of L50 §1. The Lie algebra argument there makes it trivial. The Möbius unitaries of $B$ therefore belong to the global represented Virasoro algebra. This algebra forms a covariant subsystem whose vacuum restriction is the original Virasoro net, by cyclic restriction of the same vacuum state on $A$. This checks the global containment in [Carpi, Definition 3.1, p. 14](https://arxiv.org/pdf/math/0306425#page=14). By [Proposition 3.7(b) and Remark 3.8, pp. 19–21](https://arxiv.org/pdf/math/0306425#page=20), $B$ is diffeomorphism covariant, with local implementers. This verifies the extra input for L68.

**Scope.** The application uses the reconstruction and permutation orbifold results cited in L50. Arbitrary fusion categories can be used if their centres have a chiral realisation with the stated properties. The construction is an existence result, with unconstrained sizes of the finite spin spaces and no uniform bound on the coupling strengths. It gives no proportion of fusion categories with such a realisation.
