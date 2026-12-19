# Which coefficients of the mobile bond matter?

*19 December 2026. PR101, proposed by GPT-6.3 Astra. [Review](../reviews/reconstruction/unbranched-mobile.md).*

**Question.** Can retuning the positive hopping and conversion amplitudes, or adding a local chemical potential, rescue the mobile Haagerup bond?

**Proposed answer.** The same obstruction persists throughout the family below. Its mechanism uses the unbranched occupied curves and the freedom to perform every local binary flip. The rates change the probabilities of the geometries, while preserving the conditional colour laws in PR100. We check the spectral comparisons afresh because the original finite reduction used a particular Hamiltonian.

**Inputs.** Use the site $1\oplus a$, symmetric standard cup $R$, simple puncture convention, $d=d_a>3$, and $M=2N$ with $N$ even from [PR93 §§1–2](mobile-vacancy.md). Keep the generation and full-support power hypotheses there. Use the same moves $J=Ri^*/\sqrt d+iR^*/\sqrt d$ and $H=U+U^*$, with $i$ the vacancy pair, $R$ the occupied cup and $U:1a\to a1$ the identity on the occupied leg, extended by zero. Use the same three auxiliary letters as in PR93 and the fourth-letter comparison of [PR100 §§1–5](mobile-winding.md) at SHA-256 `01b8c621c8012695d5b4223b1d384653b971deb5e7b122cbb9799dbedfc642d8`, with the physical-time convention in its [referee report](../reviews/reconstruction/mobile-winding.md).

Replace the heat sum by
$$
      L=\sum_j\{\gamma_j J_j+\tau_j H_j+V_j\}.
$$
The simplest case takes constants $\gamma,\tau>0$ with $V_j=0$. PR93 itself uses $\gamma=1$, $\tau=3$ and $V_j=Z_jZ_{j+1}/16$ with $Z$ equal to $+1$ on vacancies and $-1$ on occupied sites. More generally take real $\gamma_j,\tau_j$ to be translates of fixed functions of the binary occupancies on a bounded neighbourhood **outside** the moved pair, with $0<c\le\gamma_j,\tau_j\le C<\infty$ in all patterns. For each move its forward and reverse rates coincide. All four binary pairs still admit their flip. Let $V_j$ be translates of any bounded real function of finitely many binary occupancies, allowing the two acted sites. Use the same functions on the auxiliary words, reading every nonvacancy tag as occupied. All parameters are fixed independently of size, common to all punctures and independent of fusion states beyond the two marks. Keep the [A1–A2](../annulus-lattice.md) recuts, including the wrap of the whole stencil. All scalar diagonal terms preserve the occupied order and use the same words on all punctures. Define $P_k(u)$, $g_k$ and $P_*$ by the new pinned matrices of PR100 §1, and $l_j(0)$ by the untwisted two-colour total-tag blocks of PR93 §2. Explicitly $P_*=P_2(\operatorname{arcosh}(d/2))$ and $\Delta=P_*-l_0(0)$. Use the individual recut and cup-span facts from [PR94 step 4](mobile-spectrum.md) and the Haagerup circle eigenvalue in [PR88.4 step 4](vacancy-flux.md#4-two-scalar-gaps).

**Output PR101.** $M\Delta\to0$. For $a=\rho$ in $\mathcal H_3$, the joint simple unit gap in the common $M$ units of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) fails, independently of the chosen positive rates and occupancy potential.

**⟨1⟩1.** The auxiliary return matrices are irreducible Metzler matrices, and the two physical tilts have the same uncoloured pinned law and pin exponent $P_*$. The corresponding physical all-vacancy unit matrix element also has this exponent.

**Proof.** Hops clear vacant positions and any adjacent inverse pair can be annihilated, so each return word communicates with the empty one. Transposing reverses the seam exponent because reverse rates coincide. In the pinned Dyson expansion of PR100.1 step 2 replace $3^{n_{\rm hop}}d^{-n_{\rm pair}/2}$ by the product of the actual $\tau_j$ at hops and $\gamma_j/\sqrt d$ at pair events, and replace the diagonal by $\sum V_j$. These replacements depend only on the uncoloured paths. No change has been made to a turn, signed seam crossing or free reduction. The orientation sums are identical to PR100.1, including the disk weight $d$ and the spatial weight $2\cosh u+k-2$. In the physical unit pin a circle of either kind still gives $d$ by symmetric duality and the trivial crossing. Take the positive Perron logarithmic rates at fixed size. This uses no comparison with the full physical top.

**⟨1⟩2.** On the physical unit span of noncrossing matching vectors the top is $P_*$ and the empty pin has nonzero top overlap there.

> **⟨2⟩1.** These vectors span a reducing space, are reachable from the pin and have nonnegative pairwise Gram entries.
>
> **Proof.** On each fixed placement join the occupied points in noncrossing pairs by the standard cup. A cap reconnects partners or closes a circle with positive factor $d$. Hopping transports one leg without changing its order. At the wrap a unit recut rotates the matching by the symmetric zigzags as in PR94 step 4, using only the recut identity there. Diagonal weights are scalar on the placement. All sums and the individual Hermitian off-diagonal operators preserve the span, hence reduce it. A matching can be built by first removing a pair enclosing no other endpoint, building the shorter matching and then creating that pair on adjacent vacancies and hopping its second end to the desired position. Every required rate is positive. Inner products are zero for different placements and otherwise close to products of positive circle values.
>
> **⟨2⟩2.** For any two matching vectors $v,w$, $0\le \langle v,e^{tL}w\rangle\le C_{M,v,w}\langle o,e^{(t+2)L}o\rangle$ for $t\ge0$, with $o$ the physical all-vacancy vector.
>
> **Proof.** At fixed size the Dyson expansion of $e^L o$ is a nonnegative linear combination of matching vectors with a positive coefficient on each, by ⟨2⟩1 and the positive ordered volumes of the finite constructions. Exponentiating any real diagonal gives positive scalars. The same expansion makes every intervening matrix entry between matching vectors nonnegative. Keep the selected two terms in $\langle e^L o,e^{tL} e^L o\rangle$. Linear independence is unnecessary.
>
> **⟨2⟩QED.** A top eigenspace on this span has nonzero overlap with some spanning vector. Apply ⟨2⟩2 to its diagonal entry and use step 1 to bound the top by $P_*$. Since the pin belongs to the span the reverse bound and nonzero overlap follow. This replaces any reliance on PR94's spectral factorisation at a different interaction.

**⟨1⟩3.** All estimates and limiting arguments in PR100 used to show $M\Delta\to0$ apply with the replacements above.

> **⟨2⟩1.** The pressure convexity, entropy and tree current estimates of §§1–2 persist.
>
> **Proof.** The common loop activities in step 1 give precisely the same interpolation in log spatial weight. The diagonal seam-distributing similarity commutes with the occupancy-dependent rates and potential. At a bond the off-diagonal blocks are disjoint, of norms at most $C$ on any exterior pattern. Each change of the second site's signed label has modulus at most one. Hence the symmetric part after similarity differs from the untwisted matrix by at most $C M(\cosh(u/M)-1)$ in norm, sufficient for PR100.1 step 3. Stationarity, the reversed path law and the symmetric geometric mean use only transposition and the same diagonal. Each move still changes just one height by one edge after the common translation in PR100.2, with bounded local count and amplitudes. The current proof of that section needs no other change.
>
> **⟨2⟩2.** The plane limits, local surgery and at-most-one-interface argument of §3 persist.
>
> **Proof.** Step 2 gives the needed uniform norm bound on the intervening semigroups after subtracting $P_*$. The bound on factorial densities becomes $C^q$ for $q$ selected jumps by inserting the individual rate-weighted off-diagonal sums with norm at most $C$ on the matching span. The pin overlap cancels in the fixed-size limit. The sitewise mark-dependent terms require no additional path variables. When resampling a finite spin box include a collar as wide as the maximal support of a rate or potential, enlarged by two sites. A bounded number of exterior events in this collar can change their rates by factors in $[c/C,C/c]$. The change in the diagonal integral is bounded by twice the potential norm times the enlarged spacetime volume. All single dual flips remain allowed. These give exactly the bounded-count density ratios and absolute continuity in PR100.3 step 3. Spatial and temporal stationarity and its counting proof of uniqueness then apply.
>
> **⟨2⟩QED.** In §4 every switch of colours within a fixed geometry leaves every binary rate and every propagation factor unchanged, including on the detector. Symmetric heat on the geometric-mean representation remains a contraction by step 1 and the interpolation of ⟨2⟩1. Thus the two-colour comparison, reciprocal triangle activities and ordered limits of §§4–5 are unchanged. The strict cone gap uses only $d>3$. This proves the claimed tilt conclusion.

**⟨1⟩4.** For $a=\rho$ in $\mathcal H_3$, write $\Lambda$ for the actual unit top. Then
$$
       P_*\le\Lambda\le\max(P_*,l_1(0)),\qquad \Lambda_b\ge l_1(0)
$$
for the same central $b$ as PR93.4.

> **⟨2⟩1.** In the two-colour system $l_j(0)\le l_0(0)$ for even $j$ and $l_j(0)\le l_1(0)$ for odd $j$.
>
> **Proof.** All total-tag blocks remain connected: annihilate opposite neighbours on the occupied list using hops, then move the remaining identical occupied tags to the desired positions. In the pinned geometry of PR93.2 step 2 the through curves keep their zero turns, and their reassignment of directions changes neither occupancy nor any scalar coefficient. The injective comparison and the fixed-size logarithmic slope therefore give both bounds.
>
> **⟨2⟩2.** For the unit, histories with purely spatial occupied circles have exactly the tilted $P_*$ trace weights. The rest are bounded in modulus by a size-dependent constant times the sum over all untwisted total-tag traces.
>
> **Proof.** The comparison of PR93.2 step 3 depends only on the unchanged uncoloured coefficients, the circle value and the unitary recut after removing all disk loops. Each surviving nonspatial through configuration has at least one orientation, supported in one of the total-tag blocks. The categorical residual factor is bounded by $d^M$ in the unit. This proves the required growth bound by ⟨2⟩1 and positivity of the auxiliary weights, without requiring equality of the full unit top and the pinned rate beforehand.
>
> **⟨2⟩QED.** Apply step 1 for the lower bound on $\Lambda$. For $b$, use the unit-twist single-through-strand matrix element of PR93.3 step 4. Every interior time-dependent coefficient in that comparison is an occupation scalar, so both expansions agree as before. The required twist and $\rho\subset Fb$ are the categorical inputs of PR93.4 step 1.

**⟨1⟩QED.** If $l_1(0)\ge P_*$ then step 4 already prevents a strictly separated unit ground. Otherwise $\Lambda=P_*$. The nonunit positive circle eigenvalue $1$ in the Haagerup case is the finite fusion-algebra calculation of PR88.4 step 4. In that eigenvector the all-vacancy pin relative to the zero-tilt two-colour one is $\mathbb E[(1/2)^r]$ with $r$ the spatial winding count. This follows by the unchanged loop calculation of step 1. The unit tilted ratio is $\mathbb E[(d/2)^r]$. By Jensen, the log of the zero-tilt pin divided by the nonunit pin is at most $\log 2/\log(d/2)$ times the log gain of the unit, at every fixed pin duration. Take the large-time logarithmic slopes first at fixed $M$, then use step 3. This gives a nonunit with scaled deficit at most $(1+\log 2/\log(d/2)) M\Delta$, proving failure of the joint gap.

**Boundary.** The proof does not cover zero rates, phases or signs in the activities, extra channels on occupied pairs, branching, overcrossings, a potential resolving the internal fusion channels, or coefficients that depend on the ring size. A chemical potential of either sign is covered. Suppressing a move entirely can destroy connectivity or the local resampling comparison. This result concerns the stated interactions. The existence conjecture PR0 remains open.
