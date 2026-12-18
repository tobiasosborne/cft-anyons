# Can one vacuum test all the operations of a region?

*18 December 2026. PR2 (V1–V5), by GPT-6.3 Astra. [Review](../reviews/reconstruction/vacuum-review.md) · [Proof guide](README.md).*

The question is whether every state that remains at bounded energy is accessible from the vacuum inside any open arc. This is a question about bounded **operators**. They need not be unitary. A contraction can be used as one outcome of a local instrument. Its success probability matters. All bounds below may depend on the target accuracy and arc.

## 1. A finite inequality with no continuum coordinates

**Inputs.** Let $K$ be a nonzero finite-dimensional complex Hilbert space, $M\subset B(K)$ a unital star algebra, $\Omega$ a unit vector, and $G\ge0$ an operator. Use the ordinary trace. Write $G=\sum_j g_j|\xi_j\rangle\langle\xi_j|$ in an orthonormal basis. The accessible algebra for this question is $M$. Write $D=M'$ for its full commutant. For $L>0$ define
$$
 \delta_D(G,L)=\sup_{F\in D,\;0\le F\le1}
 \{\operatorname{Tr}(GF)-L\langle\Omega,F\Omega\rangle\}.
$$
The densities of the two functionals on $D$ are taken against the sum of the usual traces on its simple matrix blocks. If they are $R$ and $S$ respectively, then $\delta_D(G,L)=\operatorname{Tr}(R-LS)_+$. Define
$$
 e_M(G,L)=\min_{\substack{A_j\in M\\\sum_j A_j^*A_j\le L1}}
              \sum_j\|\sqrt{g_j}\,\xi_j-A_j\Omega\|^2 .
$$
Here and below the notation $\operatorname{Tr}(R-LS)_+$ means trace of the positive part. The ordinary finite matrix block coordinates are those of [L78 §2](../local-reconstruction.md). Neither commutativity of the densities nor full rank is assumed.

**Output V1.** With $Z=\operatorname{Tr}G$,
$$
 e_M(G,L)\ \le\ \delta_D(G,L)\ \le\ 2\sqrt{Z e_M(G,L)} .               \tag{1}
$$
In particular for $G=e^{-\beta H}$, $H\ge0$, there is a linear choice $\xi\mapsto A(\xi)$ on $1_{[0,E]}(H)K$ satisfying, on its unit vectors,
$$
 \|A(\xi)\|\le e^{\beta E/2}\sqrt L,\qquad
 \|A(\xi)\Omega-\xi\|\le e^{\beta E/2}\sqrt{\delta_D(G,L)} .          \tag{2}
$$

**⟨1⟩1.** In $K=\bigoplus_s L_s\otimes R_s$ with $M=\bigoplus_s B(L_s)\otimes1$, let $O_s:\overline{R_s}\to L_s$ be the coefficient matrix of the vacuum and $X_s:\overline{R_s}\to\bigoplus_j L_s$ the stacked coefficient matrices of $\sqrt{g_j}\xi_j$. Then
$$
 \delta_D(G,L)=\sum_s\operatorname{Tr}(X_s^*X_s-L O_s^*O_s)_+ .
$$

**Proof.** The densities on the right factors are the conjugates of these two column Gramians in the chosen bases. The positive spectral projection maximises the pairing over effects on each block. Conjugation preserves eigenvalues. The description includes the case of one-dimensional blocks.

**⟨1⟩2.** On each block there is a contraction $[B_s\ C_s]$ such that
$$
 X_s=\sqrt L B_s O_s+C_s D_s,\qquad
 D_s=(X_s^*X_s-L O_s^*O_s)_+^{1/2}.
$$

**Proof.** Set $T_s v=(\sqrt L O_s v,D_s v)$. The inequality $X_s^*X_s\le T_s^*T_s$ makes $T_s v\mapsto X_s v$ well-defined and contractive. Extend it by zero on the orthogonal complement of the range. Split the two domain summands.

**⟨1⟩3.** The first inequality of (1) holds.

**Proof.** Use the rows of $\sqrt L B_s$ as the block entries of $A_j$. Their square sum is at most $L1$. The sum of the squared Hilbert–Schmidt errors is at most $\sum_s\|D_s\|_2^2$ by step 2. Apply step 1.

**⟨1⟩4.** For any allowed column and effect $F$,
$$
 \sqrt{\operatorname{Tr}(GF)}-\sqrt{L\langle\Omega,F\Omega\rangle}
 \ \le\ \left(\sum_j\|\sqrt{g_j}\xi_j-A_j\Omega\|^2\right)^{1/2}.
$$

**Proof.** Apply $F^{1/2}$ componentwise to the two columns. It commutes with every $A_j$. The second column after application has norm at most $\sqrt L\|F^{1/2}\Omega\|$. Use the triangle inequality and contractivity.

**⟨1⟩5.** The second inequality of (1) holds.

**Proof.** When the difference in step 4 is positive the sum of the same two square roots is at most $2\sqrt Z$. Multiply and take the supremum, then minimise over columns. Both optimisations are on compact sets.

**⟨1⟩QED.** For $\xi=\sum_{E_j\le E}c_j\xi_j$ put $A(\xi)=\sum_{E_j\le E} c_j e^{\beta E_j/2}A_j$ using the column in step 3. The coefficient vector has norm at most $e^{\beta E/2}$ for $\|\xi\|=1$. Apply Cauchy–Schwarz once to the column on arbitrary inputs and once to its errors on $\Omega$. This proves (2). Steps 3 and 5 give (1).

## 2. The test on a sequence

**Inputs.** At stage $N$ take $K_N,M_N,D_N=M_N',\Omega_N$ as in §1 and an energy $H_N\ge0$, with $H_N\Omega_N=0$. Here $H_N$ is measured in physical units. Put $Z_N(t)=\operatorname{Tr}e^{-tH_N}$ and $P_N(E)=1_{[0,E]}(H_N)$. Test
$$
 \lim_{L\to\infty}\limsup_{N\to\infty}
       \delta_{D_N}(e^{-\beta H_N},L)=0.                              \tag{V}
$$
Use one fixed $\beta>0$. No rank bound is imposed on the complement or on an effect.

**Output V2.** Test (V) implies $\sup_N Z_N(\beta)<\infty$ and both equivalent statements below.

1. For each fixed finite $E$, every sequence of effects $F_N\in D_N$ with $\langle\Omega_N,F_N\Omega_N\rangle\to0$ satisfies $\|P_N(E)F_N P_N(E)\|\to0$.
2. For every $E<\infty$ and $\epsilon>0$ there is $C(E,\epsilon)<\infty$ such that at all sufficiently large $N$ every unit vector in $P_N(E)K_N$ lies within $\epsilon$ of $A_N\Omega_N$ for an $A_N\in M_N$ of norm at most $C(E,\epsilon)$.

Conversely, given $\sup_N Z_N(\beta_0)<\infty$ for some $\beta_0<\beta$, either statement implies (V) at $\beta$.

**⟨1⟩1.** (V) bounds the heat trace and gives statement 2.

**Proof.** Take $F=1$ and one sufficiently large fixed $L$ to bound all sufficiently late traces. For statement 2 first fix $E,\epsilon$, then choose a larger fixed $L$ in (2), and then take $N$ large.

**⟨1⟩2.** Statement 2 gives statement 1.

**Proof.** For any of the test vectors $\xi$, $\|F_N^{1/2}\xi\|\le\epsilon+C(E,\epsilon)\|F_N^{1/2}\Omega_N\|$ by commutation. Take the supremum over $\xi$, then the upper limit in $N$, then $\epsilon\downarrow0$.

**⟨1⟩3.** Statement 1 gives statement 2 even without heat bounds.

**Proof.** Otherwise take offending unit vectors $\xi_N$ on a subsequence and let the permitted norm increase through the positive integers. Apply (1) to $G=|\xi_N\rangle\langle\xi_N|$ and $L$ equal to the squared permitted norm. The positive-part projection has expectation at least $\epsilon^2$ in $\xi_N$ and at most $1/L$ in the vacuum. Set it to zero off the subsequence. This contradicts statement 1.

**⟨1⟩QED.** If (V) fails with the smaller-time trace bound, choose an increasing subsequence, $L\to\infty$, and effects with defect at least $\eta>0$. Their vacuum probabilities tend to zero since $Z_N(\beta)$ is uniformly bounded. Choose fixed $E$ with $e^{-(\beta-\beta_0)E}\sup_N Z_N(\beta_0)<\eta/2$. The remaining heat contribution is at most $Z_N(\beta)\|P_N(E)F_N P_N(E)\|$, contradicting statement 1. Steps 1–3 give the other implications.

**Interpretation.** This is uniform absolute continuity, in one direction, of the restricted thermal functionals with respect to the vacuum. Different limiting expectations are allowed. A single fixed domination constant, finite relative entropy at every lattice size, or indistinguishability of all finite-energy states would be stronger requirements. The thermal state can have infinite relative entropy with respect to the restricted vacuum if the latter has deficient rank. No finite-size inverse of its reduced density is used.

## 3. What to measure in a fusion chain

**Inputs.** Let $\mathcal C$ be any unitary fusion category in [A1 §1](../annulus-lattice.md) conventions. Use any fixed generating site $Y$ containing the unit. This is possible, for example by taking one of each simple, with two copies of the unit allowed for the trivial category. One may block a fixed number of strands first. No lift of $Y$ to the centre is required for these comparisons. For a simple $p$ of $Z(\mathcal C)$ put $a_p=Fp$ for the forgetful functor $F$, and use
$$
 K_{p,N}=\operatorname{Hom}(a_p,Y^N),\qquad K_N=\bigoplus_p K_{p,N}.
$$
Use the categorical trace scalar product and one copy per simple. Let $\mathcal A_N(J)$ be the represented **joint** algebra of word morphisms in a consecutive segment $J$, including its recut via A1–A2. In (V) use $D_N=\mathcal A_N(J)$ and $M_N=D_N'$ on this joint space. Test all fixed proper arcs $J$ with nonempty interior and positive complement. It suffices to cover their closures by larger proper basis arcs. Use one common subtraction and physical time unit, $H_N=\bigoplus_p H_{p,N}\ge0$, with ground $\Omega_N$ in the unit copy.

For an interior segment $X$ and complementary word $W$, put the cut before $X$. An endpoint is a coupon $t:a_p X\to X$ with actions
$$
 T_q(t) f=(t\otimes1_W)(1_{a_p}\otimes f),\quad f\in K_{q,N},\qquad
 B_p(t)=T_1(t).
$$
The output $K_{pq,N}$ uses the orthogonal simple resolutions, including multiplicities. Use [A54 §2](../arc-fields.md) and [A70 §1](../charged-spectators.md) for bends, conjugate $t^\sharp$, isometric channel inclusions $v:w\to pq$ and coordinate projections $K(v)$. These finite proofs use only standard duality, not the cup Hamiltonian. For time translation suppose that $H_N$, apart from its scalar, is a sum of the same word interactions in every sector, of fixed finite range, at most $cN$ terms of norms at most $cN$, with bounded overlap. The angular spacing in turns is $1/N$. A band of energy at most $E$ always means the full spectral subspace through $E$. Use positive temperatures in the sense $\beta,\beta_0>0$.

**Output V3.** Passing (V) on the exterior gives bounded endpoint preparations as in (2) in the complement, including the neutral case. For any compactly supported sequence of such coupons with uniformly bounded norm one has
$$
 \|T_q(t_N)P_{q,N}(E)\|^2
 \le e^{\beta E}\left[
    L\|B_p(t_N)\Omega_N\|^2+
    d_p\|t_N\|^2\,\delta_{\mathcal A_N(J)}(e^{-\beta H_N},L)
 \right] ,                                                          \tag{3}
$$
where $J$ here contains the **coupon** support and $P_{q,N}(E)=1_{[0,E]}(H_{q,N})$. Thus a local difference tending to zero on the vacuum tends to zero uniformly on every fixed energy band on all incoming charges. If in addition (V) holds on all proper arcs, it suffices to check output-energy tightness on $\Omega_N$ for the two sequences $B_p(t_N)$ and $B_{\bar p}(t_N^\sharp)$ to get it on every fixed input band for all channels and their adjoints.

**⟨1⟩1.** A desired vector of charge $p$ in (2) can be prepared by $B_p(t)$, with $\|t\|\le\sqrt{d_p}\,e^{\beta E/2}\sqrt L$.

**Proof.** Compress $A(\xi)$ to its $p,1$ entry. The finite charge projections commute with the exterior, and the incoming vector is neutral. [A54.2 steps 1–2](../arc-fields.md) express this exterior intertwiner by a coupon on the other segment with cost at most $\sqrt{d_p}$. For a prescribed open preparation arc use a smaller one and an exterior containing its complementary cells. Round cuts inside the free margins.

**⟨1⟩2.** Inequality (3) holds.

**Proof.** By A70.1 (1), $T_q^*T_q$ is the $q$-action of one and the same positive word $D=t^\sharp t^{\sharp *}$ in every incoming label, with $\|D\|\le d_p\|t\|^2$. The scalar on the vacuum is $\|B_p(t)\Omega_N\|^2$. Its heat pairing bounds $e^{-\beta E}\|P_{q,N}(E)\pi_{q,N}(D)P_{q,N}(E)\|$ from above by positivity and the spectral theorem. Apply the definition of the defect, scaling by the norm bound. The zero coupon is immediate.

**⟨1⟩3.** For uniformly bounded operators $A_N$ between two sectors, output-energy tightness on a fixed input band is equivalent to
$$
 \lim_{s\downarrow0}\limsup_N\sup_{|u|\le s}
       \|(\tau_u(A_N)-A_N)P_{q,N}(E)\|=0 ,
$$
where $\tau_u(A_N)=e^{iuH_{\rm out}}A_N e^{-iuH_{\rm in}}$. Tightness means that the norm above output energy $R$ has upper limit tending to zero as $R\to\infty$.

**Proof.** Removing input evolution costs at most $s E\sup_N\|A_N\|$. On the output up to $R$ the evolution difference costs at most $sR$ times this norm bound. Higher outputs cost at most twice their norms. For the reverse, average the squared output difference on a unit input over $[-s,s]$. At output energy $h>2/s$ the multiplier $2(1-\operatorname{sinc}(s h))$ is at least one. Take the supremum over inputs. The same proof works on the single ground vector.

**⟨1⟩4.** For small $|u|$ the translate in step 3 of the whole family is approximated in norm by one coupon in a fixed slightly larger arc, uniformly in those times.

**Proof.** Pad the coupon using A70.1 step 3. Evolve by the interactions restricted to this larger arc. Their common word unitary $U$ sends the padded $t$ to $Ut(1_{a_p}\otimes U^*)$ and respects conjugation by A54.2 step 4. To bound the error, embed source and the simple output channels in a finite direct sum. The initial off-diagonal map commutes through all disjoint interactions by A70.1. In [L83.2 steps 1–2 and QED](../local-time-limit.md), this commutation gives the zero initial commutators and its norm gives the other initial bounds. The subsequent commutators are between word interactions. The same Duhamel estimate applies, exactly as in A54.3 step 2. A common scalar cancels. There are finitely many channels.

**⟨1⟩QED.** Use (3) on the difference of the padded and restricted coupons. Hold $L$ fixed as $N$ tends to infinity and $s$ decreases to zero. The first term tends to zero by steps 3–4. The second can then be made arbitrarily small by increasing $L$. Apply step 3 on each band. Repeat for the conjugate. A70.1 (1) expresses the channel adjoints as fixed multiples of rotated conjugate channels. This proves the assertion. Given weak convergence on an ordered heat extraction, tightness in both directions gives full output convergence with adjoints and all fixed products at bounded times by [L60 §2](../thermal-probes.md). A vacuum norm alone does not determine the phases of weak limits.

## 4. The intrinsic local net

**Inputs.** Use the fusion chains of §3 with (V) on every proper arc for one common $\beta$, and let $N$ tend to infinity through any sequence. An ordered heat comparison keeps finite limiting ordered energies on a subsequence and extends matrices by zero on missing indices, as in [A48.3 step 3](../charged-heat.md). Write $H_q$ for the limiting Hilbert spaces, $H=\bigoplus_q H_q$, $D_q$ for their energies, $\Omega$ for the chosen unit ground and $e_q$ for the summand projections. Zero spaces are allowed. Use $\mathcal A(I)$ for the joint inner net in [L83.3 (5)](../local-time-limit.md) and $N(I)$ for its restriction to $H_1$. Implementation always means convergence in the entire output space on each physical input, also for adjoints, as in [L78 §§1, 4](../local-reconstruction.md). Inner supports have positive clearance inside the stated arc.

**Output V4.** On a common further extraction the vacuum is separating for $\mathcal A(I)$, restriction to $H_1$ is a normal isomorphism onto $N(I)$, and
$$
 \overline{\{B\Omega : B \text{ implemented by charge-}p
                     \text{ endpoints inside } I\}}=H_p               \tag{4}
$$
for every $I,p$. For $p=1$ the endpoints are neutral words. One may require simultaneous implementation of all incoming channels and adjoints, with fixed products and physical times. Conversely, if every size sequence admits such an extraction with (4), and $\sup_N Z_N(\beta_0)<\infty$, (V) holds at each $\beta>\beta_0$.

**⟨1⟩1.** Heat and the joint inner net admit the indicated common extraction.

**Proof.** V2 bounds $Z_N(\beta)$. Order eigenvectors with the specified ground first in its sector. Extract all eigenvalues in $[0,\infty]$. At $t>\beta$ the tail after index $m$ in each sector is at most $Z_N(\beta)(Z_N(\beta)/(m+1))^{(t-\beta)/\beta}$. This gives trace-norm heat convergence, including the zero limit on a missing sector. Apply L83.2–3 to the joint sum. The assumptions hold for the algebras generated by all contained word intervals, by [A2 items 1–2](../annulus-lattice.md) and the bounds of §3. They give a strongly continuous positive time evolution with the fixed-speed inclusion L83.3 (6).

**⟨1⟩2.** Every $A\in\mathcal A(I)$ is implementable on any slightly larger proper arc. If $A\Omega=0$ then $A=0$.

**Proof.** The algebra of implementable actions there is weakly closed by [L78.3 (4)](../local-reconstruction.md). It contains the inner generators of $\mathcal A(I)$ by L83.3. Apply V2 to the squares of bounded representatives divided by a fixed squared norm bound. They are positive words in the larger arc. The norms on the ground tend to zero, hence their action before squaring tends to zero on each fixed energy input band. This gives $A=0$ by density. The unit restriction is therefore injective, and the inverse is normal since a faithful normal isomorphism preserves increasing suprema in both directions.

**⟨1⟩3.** If $\overline{I^c}\subset J$ then every map in $e_p\mathcal A(J)'e_1$ has bounded endpoint representatives with support compactly inside $I$.

**Proof.** Choose a proper arc $K$ with $\overline{I^c}\subset K\Subset J$. In [L78.3 (4)](../local-reconstruction.md), the weak cluster algebra of $\mathcal A_N(K)$ is contained in $\mathcal A(J)$ by L83.3 (5) with an intermediate basis region. Thus the finite commutants implement all of $\mathcal A(J)'$. Take the indicated rectangular block and apply A54.2, as in [A68.3 step 2](../charge-support.md). This uses a common comparison on all sectors. If the desired operator is supported in more than one chart, this argument is applied separately on the chosen chart.

**⟨1⟩4.** Equation (4) holds for the vacuum column.

**Proof.** The projection onto $\overline{\mathcal A(J)'\Omega}$ belongs to $\mathcal A(J)$ and fixes $\Omega$. Separation in step 2 makes it the identity. Apply $e_p$ and step 3. For $p=1$ the endomorphism algebra is precisely neutral postcomposition by A54.2.

**⟨1⟩5.** The simultaneous families obey the polarised identities (1) of A70.1 with the right sides given by the common neutral lifts, and the composition and exchange formulas of A70.3.

> **⟨2⟩1.** One can select all needed weak tuples on a common subsequence.
>
> **Proof.** For a countable basis of lifted arcs, finitely many simple labels and all integral norm bounds, take the compact sets of weak compressed tuples of the coupon and its conjugate on all inputs. Pass diagonally to Hausdorff limits in the bounded weak balls, which are compact metrizable on the separable comparison spaces. As in L83.3 step 2, any further cluster tuple then has weak representatives on the entire selected sequence. Choose supports and cuts in a common chart before using the tuple. Countably many cuts suffice for a basis of the circle. Further selection preserves the inner net by both inclusions in L83.3 (5).
>
> **⟨2⟩2.** Each such tuple has a simultaneous implementation with arbitrarily small additional clearance.
>
> **Proof.** Average at fixed small time width on the larger arc by step 4 of V3. [L60 §3](../thermal-probes.md) applies to these bounded matrices with the heat limit at any $t>\beta$. In a missing output space the Fourier multiplier in that proof has norm tending to zero, since the entire bottom energy tends to infinity. A missing input has no vectors to test. Apply the same reasoning to adjoints. Let the widths decrease after the size limit by diagonal selection on dense inputs and all finitely many coordinates. The real averaging kernel preserves the conjugate. This works also for an endpoint in step 3 by taking weak cluster coordinates of its other actions first.
>
> **⟨2⟩3.** The full unit-sector operator determines the entire simultaneous family. Knowing its value on the vacuum also suffices by applying step 2 to its lifted neutral square.
>
> **Proof.** The square and mixed products converge by L60 §2. Their joint neutral lifts are determined by the unit coordinate by step 2 and L83.3. If the unit column is zero, the first identity of A70.1 makes the full family zero. The last identity then kills the conjugate. Apply this to differences after padding into a common chart.
>
> **⟨2⟩QED.** The finite resolutions and conjugations of A70.1 pass to the limits by ⟨2⟩2–3. Substitution of $t(1_{a_p}\otimes u)$ for the composite and naturality of the crossing for separated coupons give [A70.3 (2)–(3)](../charged-spectators.md) exactly as in its steps 1–3. The only analytic inputs to that calculation are now supplied by steps 1–2 and ⟨2⟩2–3. Time translations and fixed products need no intervening heat. This argument reuses the numbered finite computations, without assuming any specific transfer model.

**⟨1⟩QED.** Steps 1–5 give the forward assertions. For the converse, a failure of V2 statement 1 gives a fixed energy bound, a sequence of positive exterior effects with vanishing ground probability and a subsequence of unit vectors at energy at most that bound having uniformly positive probabilities. On a further extraction these vectors converge on a fixed finite set of ordered coordinates because the smaller-time trace bounds the ranks. By (4), approximate the limiting vector within any prescribed accuracy by a finite sum of endpoint outputs from the vacuum on a strictly disjoint arc. Use their implementing sequences. Each intertwines the exterior effect and its square root, so its exterior probability tends to zero by boundedness. The triangle inequality and then arbitrary accuracy give a contradiction. V2 finishes the converse.

**Important distinction.** The limit procedure may replace a sequence by local time averages in arbitrarily small collars. It gives existence of bounded representatives in a fixed physical region. The number of lattice sites in that region grows. It does not repair every microscopic sequence, bound its energy derivatives or construct a scale-by-scale circuit.

## 5. How many charges need a separate upper energy bound?

**Inputs.** Use V4, with one additional spectral assumption. There is $g>0$ such that $H_N\ge g(1-|\Omega_N\rangle\langle\Omega_N|)$ for all sufficiently large $N$ in the common units. A label is present on a fixed extraction if $H_p\ne0$. Let $\pi_q$ denote the restriction to $H_q$ of the inverse lift of V4 on any arc. We use tensor products in $Z(\mathcal C)$, including its duals. Write $T_q^p$ for the action of a chosen endpoint and $S_q$ for that of its conjugate. For partial traces, standard solutions and the order of the products use [A70.1](../charged-spectators.md). For finite von Neumann algebras and comparison of projections use [A69 §§1, 3](../charge-unitaries.md) with the sources specified there.

**Output V5.** The present labels form a full fusion subcategory. If a set of simple tensor generators of $Z(\mathcal C)$ has uniformly bounded lowest energies, every simple eventually has uniformly bounded lowest energy. If there is a nonunit present label, every present space is infinite-dimensional. For such an extraction there is a unitary endpoint $U_p:H_1\to H_p$ in each open arc for every present $p$. Its simultaneous action $T_q^p:H_q\to H_{pq}$ is unitary for every input, including equality of zero spaces. The conclusion concerns physical unitaries, not finite-size unitaries.

**⟨1⟩1.** On each $H_p$ the positive-energy complement of the unit ground has lower bound $g$. If $p$ is present, $\pi_p$ is faithful on each arc.

> **⟨2⟩1.** The spectral assertion holds and a stationary projection in a proper $N(J)$ is zero or one.
>
> **Proof.** Pass the gap to the ordered limits. A projection fixed by the unit time acts as zero or one on the simple ground. Separation in V4 gives the assertion.
>
> **⟨2⟩2.** On an arc $J$, let $Q$ be the join of the kernel support projections for $\pi_p$ on $N(I)$ over $I\Subset J$. Then $Q$ is stationary and is killed by $\pi_p$ on $J$.
>
> **Proof.** The kernel of each normal homomorphism is generated by its largest kernel projection, by taking the supremum of the spectral support projections in this weakly closed ideal. Compatibility gives the assertion about the join by normality. The image of each inner kernel projection under sufficiently short time translates is still a kernel projection on a slightly larger inner region by L83.3 (6) and V4. Thus its translated range lies in $QH_1$ for these times. For each vector in that range and each vector orthogonal to $QH_1$ the corresponding time matrix entry extends holomorphically to the upper half-plane by positive energy. Vanishing on a real interval forces identical vanishing by reflection, as in [A63.1 step 2](../vacuum-motion.md). Take closed spans and both signs of time.
>
> **⟨2⟩QED.** The join is zero by ⟨2⟩1–2 and unitality on the nonzero representation. Enlarge any tested arc to such a $J$.

**⟨1⟩2.** If a nonunit $p$ is present then $\dim H_1>1$.

> **⟨2⟩1.** Suppose $\dim H_1=1$. A unit-norm endpoint $B:H_1\to H_p$ has conjugate $C$ with $\|C\|^2\ge1/d_p$. For any orthonormal list of outputs $B_i\Omega$ in one arc, $\sum_i\|C_i\|^2\le d_p$.
>
> **Proof.** By V4 the joint word algebra on each proper arc is scalar. In the rotated-vertex formula of A70.1 with the normalised unit channel, $T_{\bar p,v_0}^*=C/\sqrt{d_p}$, where $v_0=\bar R_p/\sqrt{d_p}:1\to p\bar p$. Applying the same identity to the conjugate gives $\|B\|^2/d_p\le \|S_p\|^2=\|C\|^2$. The orthonormal list gives $T_{i,\bar p}^*T_{j,\bar p}=\delta_{ij}1$ by the polarised square. Compress the sum of their orthogonal range projections to the unit channel. This is the finite-list argument of [A72.1 step 3](../charged-simplicity.md).
>
> **⟨2⟩2.** This forces $H_p$ finite-dimensional and every vector of $H_p$ attainable in a fixed arc.
>
> **Proof.** The endpoint outputs are a linear space by common padding and addition. Its dimension is at most $d_p^2$ by ⟨2⟩1 and Gram–Schmidt. Apply (4).
>
> **⟨2⟩QED.** Take $B\Omega$ a unit eigenvector with energy $h\ge g$. Its short translates equal $e^{ith}B$ since $H_1$ is one-dimensional. V4 gives conjugate translates $e^{-ith}C$ in a common larger chart. Hence $C\Omega$ is nonzero and has energy $-h$, impossible.

**⟨1⟩3.** If $\dim H_1>1$, every $N(J)$ is properly infinite.

> **⟨2⟩1.** The join $R$ of the range projections of commutators in the inner arc algebras $N(I)$, $I\Subset J$, is the identity.
>
> **Proof.** The stationary-join argument of step 1 applies to the commutators, so $R=0$ or $1$. If zero, take a self-adjoint $A$ in an inner arc and its sufficiently short translates. They commute. The vacuum commutator integrated from $0$ to $s$ gives $\sum_{h>0}\|P_h A\Omega\|^2(1-\cos(sh))/h=0$ up to a nonzero constant, with $P_h$ the energy projections. This follows by termwise integration of the absolutely convergent sine series. Each summand is nonnegative, so variation of $s$ gives $A\Omega\in\mathbb C\Omega$. This contradicts (4) for that arc at $p=1$.
>
> **⟨2⟩2.** A finite central summand $zN(J)$ would be abelian.
>
> **Proof.** The projected vacuum is cyclic and separating for the summand, and cyclic for each smaller $zN(I)$ by V4 and centrality. If $z\ne0$ normalise the projected vector and apply [A69.1](../charge-unitaries.md) to conclude $zN(I)=zN(J)$. Two disjoint inner arcs give commuting copies.
>
> **⟨2⟩QED.** A nonzero such summand would annihilate $R$, contrary to ⟨2⟩1. Absence of finite central summands is proper infiniteness.

**⟨1⟩4.** For every present $p$ there is a unitary endpoint $U_p$ on any prescribed arc $I$, if $\dim H_1>1$.

**Proof.** Choose $J\supset\overline{I^c}$ proper. In $\mathcal A(J)'$, $e_1,e_p$ have central support one by step 1 and V4. Their corners contain the respective images of a disjoint interval algebra, unital and properly infinite by step 3. Hence these projections are equivalent by the separable comparison argument of [A69.3 steps 1–2 and QED](../charge-unitaries.md). Step 3 of V4 implements the resulting partial isometry. Use $U_1=1$.

**⟨1⟩5.** For $T=T^p$ of such a unitary, $T_q^*T_q=1_{H_q}$, the ranges are stationary and $S_1^*S_1=d_p 1_{H_1}$.

> **⟨2⟩1.** The range projection of $T_q$ is the same for any two unitary endpoints in a common chart.
>
> **Proof.** The polarised square in V4 gives the isometry identity and $T_q^*T'_q=\pi_q(U_p^*U'_p)$, a unitary on $H_q$. Thus $(1-T_qT_q^*)T'_q=0$ and conversely. This includes a zero domain.
>
> **⟨2⟩2.** The conjugate $S_1$ is nonzero and $S_1\Omega\ne0$.
>
> **Proof.** Vanishing of $S_1$ would kill both simultaneous families by V4 step 5 applied to the conjugate, contradicting $U_p$ unitary. Its square is a local neutral operator. Use separation.
>
> **⟨2⟩3.** The range of $T_{\bar p}$ contains $K(v_0)^*\Omega$.
>
> **Proof.** Small time translates of a unitary endpoint remain unitary, and have the translated family on a slightly larger chart by V4 and V3. By ⟨2⟩1 all ranges are stationary, by iteration. The zero-energy line in $H_{p\bar p}$ is exactly the displayed line by the gap and simplicity. Its overlap with the range is nonzero by ⟨2⟩2 and $T_{\bar p}^*K(v_0)^*=S_1/\sqrt{d_p}$. The stationary projection therefore fixes it.
>
> **⟨2⟩QED.** Compress that projection to the unit channel. The result $S_1^*S_1/d_p$ fixes $\Omega$ and belongs to a proper arc. Apply separation. This also proves presence of the dual.

**⟨1⟩6.** Every $T_q$ is onto $H_{pq}$.

**Proof.** At fixed output $w$ the last identity of A70.1 in V4 and step 5 give
$$
 \sum_{q,v:w\to pq}\frac{d_q}{d_w}
       (1_{H_w}-T_{q,v}T_{q,v}^*)=0 .
$$
Here $\sum_q N_{pq}^w d_q=d_p d_w$ by rigidity. Each difference is the compression of the positive defect $1-T_qT_q^*$ to a channel. Each weight is strictly positive, so each compression vanishes. The channel injections span the output. This is [A71.1 step 5](../charged-fusion.md) with the support projections replaced by identities.

**⟨1⟩7.** Every simple summand $w$ of the product of two present simples $p,q$ is present.

**Proof.** By rigidity $q$ occurs in $\bar p w$. The unitary family adding the present dual $\bar p$ carries $H_w$ onto $H_{\bar p w}$ by step 6. The target contains the nonzero $H_q$. This also covers any multiplicity.

**⟨1⟩QED.** If no nonunit is present the subcategory is trivial. Otherwise steps 1–7 apply and all present spaces are infinite-dimensional by steps 3–4. A uniformly bounded lowest energy ensures presence on every extraction. If a generated label had unbounded lowest energies, take a subsequence with its bottom tending to infinity and apply the result on a further extraction. This would give both absence and presence, a contradiction.

**Scope.** The joint defect still tests all labels. Only the *lower heat weights* need be checked separately on generators. One simple need not generate a given centre. The gap hypothesis excludes other states converging to zero in the common physical units. For the trivial centre one needs an independent nontriviality test, for instance a bounded second scaled unit energy.
