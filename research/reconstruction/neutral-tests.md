# Can all four reconstruction tests be made on the unit ring?

*19 December 2026. PR48, proposed.*

[PR47](neutral-pair.md) gives a charge response that rules out extra zero energies and detects surviving charges. Its square can be measured by a word effect in the unit ground. With the reflected-bond hypotheses this gives a criterion on one ring for any nontrivial unitary fusion category.

## 1. Measuring the pair with a neutral word

**Inputs.** Use the finite setup and time units of [PR47 §3](neutral-pair.md#3-fixed-positive-time-tests). Fix the measured arc $I$, an enclosing proper arc $J$ with $\overline I\subset J$, the segment words $X_n$ and $X'_n$ in these arcs, and a cut just before $J$. For each simple $p$ set $a=Fp$. Pad $s:aX_n\to X_n$ to a coupon $s':aX'_n\to X'_n$ using [A54.2 step 4](../arc-fields.md#2-a-local-coupon-and-its-conjugate). Write $G_{J,n}$ for the operator on $X'_n$ given by the scaled sum of the fixed word interactions supported wholly in $J$, without a scalar, and set $V_n(u)=e^{iuG_{J,n}}$. Define the averaged coupon and the word effect on $X'_n$ by
$$
 \overline s_{n,\tau}=\frac1\tau\int_0^\tau V_n(u)s'(1_a\otimes V_n(u)^*)\,du,
 \qquad
 Q_{p,n,\tau}(s)=\frac1{d_p}\operatorname{ptr}^L_a
                      (\overline s_{n,\tau}^{\,*}\overline s_{n,\tau}) .           \tag{1}
$$
The partial trace is the spherical one of [A1 (P)](../annulus-lattice.md). The measured maximum is
$$
                   R^{\mathrm{loc}}_{p,n}(\tau)=\max_{\|s\|\le1}
                      \langle\Omega_n,\pi_{1,n}(Q_{p,n,\tau}(s))\Omega_n\rangle,  \tag{2}
$$
where $\pi_{1,n}$ is unit-puncture word action.

**Output PR48.1.** There is $\tau_0>0$ depending on the collar and the interaction bounds so that $0\le Q_{p,n,\tau}(s)\le1$ for every admissible $s$ and
$$
 \sup_{0<\tau\le\tau_0}\left|R^{\mathrm{loc}}_{p,n}(\tau)-R_{p,n}(\tau)\right|
                          \longrightarrow0                                         \tag{3}
$$
for each simple $p$. Formula (2) uses the category data, local word dynamics and the neutral ground. The measurement requires no charged spectrum or evaluation in a twisted ring.

**⟨1⟩1.** The effect in (1) is positive and contractive. Its expectation is $\|B_{p,n}(\overline s_{n,\tau})\Omega_n\|^2/d_p$.

**Proof.** Padding by unitary crossings and unitary evolution preserve the coupon bound by A54.2 step 4. The integral is an average, so $\overline s_{n,\tau}^{\,*}\overline s_{n,\tau}\le1_{aX'_n}$. The left partial trace is positive and sends this identity to $d_p1_{X'_n}$. The expectation formula is [A70.1 (1)](../charged-spectators.md#1-the-finite-family) on the unit input.

**⟨1⟩2.** Uniformly for $\|s\|\le1$ and $0\le u\le\tau_0$, the finite endpoint of the integrand in (1) differs by $o(1)$ in operator norm from
$$
                      e^{iu D_{p,n}}B_{p,n}(s)e^{-iu D_{1,n}}
$$
in common cut coordinates.

**Proof.** Pad with positive clearance inside $J$ and use the off-diagonal propagation estimate of [PR2 V3 step 4](vacuum.md#3-what-to-measure-in-a-fusion-chain), the finite part of that step. The initial norm is at most $\sqrt{d_p}$ by A70.1 and the coupon intertwines all disjoint interactions. Choose $\tau_0$ so that the propagation distance in [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) is strictly smaller than the collar width, allowing the rounding of the cell segments. This is the norm estimate before any vacuum or heat assumption. The common subtraction cancels between the two sectors.

**⟨1⟩QED.** On $\Omega_n$ the average of the exact translate in step 2 is $\Phi_\tau(D_{p,n}) B_{p,n}(s)\Omega_n$. Integrate the uniform error and compare squared norms of vectors bounded by $\sqrt{d_p}$. Taking the two maxima costs at most the uniform error in their objectives. This proves (3).

## 2. A criterion in the reflection setting

**Inputs.** Use the fixed interaction, densities and size schedule of [PR1 §4](principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) with $\dim\mathcal C>1$ and the finite hypothesis (R) of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Sizes are all sufficiently large even numbers of whole cells. Use $D_n=n(\Lambda_n1-L_n)$ as in PR10, with $\Lambda_n$ read from the unit copy by T-A. With $Z_{1,n}(b)=\operatorname{Tr}_{K_{1,n}}e^{-bD_{1,n}}$, impose the following tests.

1. At one fixed $b_+>0$ the unit heat purity satisfies
   $$
          \liminf_n\frac{Z_{1,n}(2b_+)}{Z_{1,n}(b_+)^2}>\frac12 .        \tag{U}
   $$
2. At one fixed $b>0$, impose the shrinking-window test (S) of [PR11 W3](windows.md#3-the-vanishing-window-test) on the full word matrices in the unit puncture, with the unit ground and normalised unit heat.
3. Impose [PR1 (III)](principle.md#2-a-criterion-for-any-unitary-input) at some fixed $a,t,v>0$ on the unit ground. Equivalently use (P) in [PR1 §3](principle.md#3-one-positive-time-comparison), or the static two-profile response of [PR34.2](ground-response.md#2-two-profiles-and-no-time-evolution) measured on the unit puncture.
4. For some fixed $0<\tau\le\tau_0$, impose (7) of [PR47.3](neutral-pair.md#3-fixed-positive-time-tests) with $R^{\mathrm{loc}}$ in place of $R$. One may instead use (6), or the weighted variant there, on any fixed simple generating set $P$ of $Z(\mathcal C)$.

**Output PR48.2.** Under the finite hypotheses, these four tests are equivalent to the full hypotheses of PR1 §2. The tests use one and the same interaction, ground subtraction and time units as PR1. The conclusion recovers both local nets, their oriented inclusion, the localised sectors and physical time by PR1.

**⟨1⟩1.** The unit purity implies a uniform gap above the simple unit ground, the joint heat growth of PR10 (5) and PR1 (II).

> **⟨2⟩1.** The unit heat at $b_+$ is at most $2-\delta$ for some $\delta>0$ and all large even sizes.
>
> **Proof.** T-A makes $D_n\ge0$ on all punctures and gives a unit ground. Each term of $Z_{1,n}(2b_+)$ is at most the corresponding term of $Z_{1,n}(b_+)$. The strict lower limit of (U) gives the bound.
>
> **⟨2⟩2.** The unit ground is simple with uniform positive gap, and the dimension-weighted joint heat at $b_+$ is uniformly bounded.
>
> **Proof.** After removing one ground term the unit sum in ⟨2⟩1 is at most $1-\delta$. Each remaining scaled energy is at least $-b_+^{-1}\log(1-\delta)$, decreasing $\delta$ into $(0,1)$ if necessary. T-A gives $Z_{z,n}(b_+)\le d_z Z_{1,n}(b_+)$ for every simple $z$ with the common subtraction. Sum over the finite list.
>
> **⟨2⟩QED.** Apply T-C step 2 using the bound in ⟨2⟩2, the turned representation T-A and the bulk bound T-B (3). This step of T-C only uses the fixed-time trace bound from its preceding step. The compressed energy estimate of T-B gives (II).

**⟨1⟩2.** The unit window test implies joint preparation, and the vacuum propagation test supplies the joint stress actions before establishing the joint gap.

> **⟨2⟩1.** The hypotheses used in PR11 W1–W2 and in the sufficient direction of W3 hold with just (U) in place of the two ratios.
>
> **Proof.** As in [PR31 §1 step 2](closed-test.md#1-before-assuming-a-gap-on-all-punctures), the reflected insertion comparison W1 uses T-A, the common bulk estimate of T-B and the joint heat bound of T-C (5) from step 1. W2 uses these estimates and the finite propagation and implementation arguments to lift stationary projections on a chart to the unit ring at $20n$. W3 steps 1–3 use simplicity only on the unit ring, which holds there by step 1. W3 steps 4–5 transfer the triviality of the stationary projections to the target joint arcs and yield (V), using positivity and the chosen vacuum. Missing charges and extra joint zero vectors are permitted in those steps.
>
> **⟨2⟩2.** One can take the common extractions and obtain the stress hypotheses of PR47 §1.
>
> **Proof.** Use V3–V4 and [PR3 M2](overlap.md) on (V) from ⟨2⟩1, giving PR1 (I). Use the proof of [PR31 §1 step 3](closed-test.md#1-before-assuming-a-gap-on-all-punctures) for Q1–Q4 with this preparation, the heat bound and (II) from step 1 and (III) in the inputs. The modes and their energy transfers preserve each sector. In Q3 the leading coefficient of zero transfer therefore acts by a scalar on $\Omega$ by simplicity in $H_1$. Q4 gives the stress actions and physical time using positivity, the energy core and the brackets, as detailed in PR31. Allow vanishing stress fields at this stage. All the named steps concern the common extraction before invoking V5.
>
> **⟨2⟩QED.** Joint preparation and the stress hypotheses follow from ⟨2⟩1–2. The equivalence of the two profile tests with (III) is on the unit space, using step 1 for the gap and compressed energy estimate. For the static test, apply the proof of PR34.2 to the unit spectral resolution.

**⟨1⟩3.** The four tests imply PR1.

**Proof.** By PR48.1 the local pair measurement has the same strict test at the chosen fixed $\tau$ as in PR47.3. Apply PR47.3 with steps 1–2 to obtain the uniform joint gap and survival with bounded lowest energies in all punctures. Steps 1–2 give joint heat growth, (I) and (II). Test 3 is (III). These are the four hypotheses of PR1 §2.

**⟨1⟩4.** Under PR1 the unit purity, windows and propagation tests hold with the stated parameter choices.

**Proof.** By the joint gap and heat at time one, the unit heat remainder over the single ground is bounded by $C e^{-g(b_+-1)}$ for $b_+\ge1$. The numerator of (U) is at least one, so sufficiently large fixed $b_+$ gives the strict purity. For (S) use W3 step 6 with V4–V5 and [PR6 G2](puncture.md): on an extraction weak limits of shrinking word effects on the unit space commute with all arcs avoiding the limiting point, hence are scalar. The trace tails from PR1 and convergence on the vacuum give the same expectations at each fixed $b>0$. This proof of necessity only uses the heat and gap estimates already supplied by PR1 and does not use either strict ratio. The vacuum propagation condition is the same condition on the unit column used in PR1.

**⟨1⟩QED.** Under PR1, use PR47.3 (8) and PR48.1 to obtain test 4 at arbitrarily small fixed positive $\tau$ with positive slack, including the generating-set variants there. Steps 3–4 give the other assertions.

## 3. The same projection and its half-turn

**Inputs.** Keep §2 with the finite reflection assumptions and test (U). Fix $b>0$ and the word projections in one arc of length strictly between zero and half a turn, with the exact half-turn and normalised unit heat as in [PR13 B2](antipode.md).

**Output PR48.3.** The half-turn inequality of B2 may replace (S) in PR48.2. It suffices to test that inequality on sufficiently large multiples of $40$. The unit purity and reflection inputs retain their even schedule.

**⟨1⟩1.** The half-turn bound implies (V) on all proper joint arcs.

**Proof.** Step 1 of §2 gives the joint heat bound and unit simplicity used for W1–W2. Without (V), [PR12 B1 step 1](shared.md) then gives a nontrivial stationary projection on the larger unit rings of $20n$ cells, implemented with adjoints in every proper arc. That proof uses the fixed-time trace bounds and the stationary lift of W2, as in §2 step 2 substep 1. The exact half-turn extraction and join in B2 step 2 use the unit simple ground and finite multiplicities on that larger ring. The rounding and trace argument in B2 step 3 and QED applies with the same heat bounds. It gives a sequence violating the half-turn inequality on those sizes, which are divisible by $40$.

**⟨1⟩2.** PR1 implies the half-turn bound.

**Proof.** Apply B1 steps 4–5 and step 3 to the chosen opposite arcs. Their necessity uses (V), the joint gap and heat growth to get V4–V5, G2–G3 and the separated product comparison [PR5 P3](separation.md), all supplied by PR1. These steps do not use the spatial cylinder purity. They exclude effects agreeing with probability tending to one at a nontrivial mean. If the bound fails, the two translated projections have equal means in $[\delta,1-\delta]$ and their disagreement probability is twice the left hand side in B2 (1). Extract the means to contradict the exclusion, as in B2 step 1.

**⟨1⟩QED.** Use step 1 in place of the deduction of (V) from (S) in §2. Step 2 gives the converse under PR1. The divided chart in the sufficient direction uses the rings of $20n$ cells for all large even $n$.

**Open.** The neutral criterion applies to every nontrivial unitary input under the stated finite reflection assumptions. It leaves the selection of a fixed interaction, its strict unit purity, the preparation estimate, the wave law and the local pair response to be proved. The categorical thresholds in (6) can be computed without a CFT. The filtered maxima depend on the actual finite Hamiltonian and must be estimated at a time fixed before the size limit.
