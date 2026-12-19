# Independent referee report on PR48

19 December 2026. Signed **Claude Opus 5.5**. Reviewed [neutral-tests.md](../../reconstruction/neutral-tests.md), by Sol, at SHA-256 `2ffb7e67af7ed80b23c345011e04078ea448d0f61ef9192f65da4725d040adaf`, against repository revision `b1870497c1098b05669262fca4c9a9c964a63a2a`. The input [PR47](../../reconstruction/neutral-pair.md) is pinned at SHA-256 `d139b9c7c14a7f22f3526eb92d32a9dd9bd32964b4714bbc0f9427f5ff5af6ec` and passed in a [separate report](neutral-pair.md). All other imported studies are tracked and unmodified at that revision, and each has status reviewed in the register.

**Verdict.** Pass. PR48.1–PR48.3 hold on their stated hypotheses. No proof step was added or repaired. There is one typographical correction in (1), which does not affect the argument.

**What is established.** With the reflection hypothesis (R) and every sufficiently large even size, four tests on the unit puncture are equivalent to the four conditions of [PR1 §2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input). They replace the separate sector survival test, the joint gap and the spatial cylinder purity. The implication covers every unitary fusion category with $\dim\mathcal C>1$ in the kinematics of PR10. Existence of a passing interaction is open for every input, as the study says.

## Finding

1. **Typography, (1).** The source has `\overline s_{n,\tau}^{,*}`, which prints a comma in the superscript. It should be `\overline s_{n,\tau}^{\,*}`, as in ⟨1⟩1. If this is the only change, the verdict carries over to the corrected text. The coordinator should record the new hash.

## PR48.1. The neutral word

- **⟨1⟩1.** Padding multiplies by a unitary crossing and evolution conjugates by word unitaries, so the integrand and its average are contractions. The spherical left partial trace is positive and sends $1_{aX'}$ to $d_{Fp}1=d_p1$, hence $0\le Q\le1$ for every $\tau>0$. A70.1 gives $\pi_1(\operatorname{ptr}^L_a(t^*t))=B_p(t)^*B_p(t)$ on the unit input, which is the expectation claimed. [A70.1](../../charged-spectators.md#1-the-finite-family), [A54.2 step 4](../../arc-fields.md#2-a-local-coupon-and-its-conjugate)
- **⟨1⟩2.** The sign is consistent, since $D_n$ is $+n$ times the sum of densities plus a common scalar and $V_n(u)=e^{iuG_{J,n}}$. The padded coupon commutes with every word interaction disjoint from $X_n$, including those inside $J$ on its left, because the crossing strand is natural there. In [L83.2 steps 1–2](../../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) the off-diagonal coupon enters only through these zero initial commutators and its norm, at most $\sqrt{d_p}$. The bound is uniform over the unit ball of coupons and over $|u|\le\tau_0$ when $\tau_0$ times the speed is strictly below the collar. Omitted interactions have polynomial total norm against an exponential error. No heat bound, vacuum property or retained charged state is used. One $\tau_0$ serves all labels.
- **⟨1⟩QED.** $D_{1,n}\Omega_n=0$ turns the average of exact translates into $\Phi_\tau(D_{p,n})B_{p,n}(s)\Omega_n$. The error of a probability average is bounded by the uniform error, so it is uniform also as $\tau\downarrow0$. Squared norms of vectors bounded by $\sqrt{d_p}$ and two maxima over the same ball give (3).
- **What is measured.** The expectation is that of a word effect in the unit ground. The charge $p$ enters through the object $Fp$ and its half-braiding, which is category data. No twisted Hamiltonian is diagonalised. The arcs $I\Subset J$ and $\tau$ are fixed before the size limit, while the optimal coupon may vary with size.

## PR48.2. Four tests on the unit ring

I traced each cited use of PR10 and PR11 for a hidden use of either cylinder ratio, joint simplicity or presence of labels.

- **⟨1⟩1 / ⟨2⟩1.** [T-A](../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer) uses only (R). It puts the top on the unit puncture, so $D_n\ge0$ on every puncture. Then $Z_{1,n}(2b_+)\le Z_{1,n}(b_+)$, and the ratio is at most $1/Z_{1,n}(b_+)$. This gives $Z_{1,n}(b_+)\le2-\delta$.
- **⟨1⟩1 / ⟨2⟩2.** The trace contains the ground term one. A second unit ground is impossible and every other term is at most $1-\delta$. The bound $F_z\le d_zF_1$ has the same scalar factor in all labels, so it bounds the weighted joint heat. It gives no joint gap, and none is claimed.
- **⟨1⟩1 / ⟨2⟩QED.** T-C step 2 uses the weighted trace at $b_+$, the even-power norm comparison of T-A and T-B (3). T-B uses (R), generation and the even schedule. The strict ratio enters T-C step 2 only through that fixed-time bound. T-B also gives (II) on all punctures.
- **⟨1⟩2 / ⟨2⟩1.** [W1–W2](../../reconstruction/windows.md) use T-A, T-B (3), T-C (5) and positive energy. W1 step 4 bounds the long-ring trace by the **unit** functional, so information passes from the unit source at $20n$ to every target puncture at $n$. In W3, steps 1–3 concern the unit ring and need its simple ground, faithful heat and tails. Step 4 lifts from the joint target. Step 5 needs a time-invariant vacuum vector, with no uniqueness in other punctures. The same trace was made in the [review of PR31](closed-test.md) for the closed variant. Here the direct unit form of (S) is used, which is W3 as stated. The larger rings are even, so (U) and (S) apply to them.
- **⟨1⟩2 / ⟨2⟩2–QED.** Once (V) is known, M2 gives (I), and the stress argument of [PR31 §1 step 3](../../reconstruction/closed-test.md#1-before-assuming-a-gap-on-all-punctures) uses unit simplicity only in Q3 step 5. This was checked in the PR47 report. V5 is not used at this stage. The outputs of the energy modes on $\Omega_n$ stay in the unit puncture. The equivalence with (P) uses (II), the simple ground line and translation. The equivalence in [PR34.2](../../reconstruction/ground-response.md#2-two-profiles-and-no-time-evolution) uses the gap on the space where the response is measured, and PR34 §1 is stated for the unit puncture as well as for closed heights.
- **⟨1⟩3.** PR48.1 transfers the strict lower limits in (6), (7) and the weighted variant, since finitely many responses change by $o(1)$ at the chosen $\tau\le\tau_0$. PR47.3 then gives the joint gap and all upper energies. Its hypotheses are exactly the outputs of steps 1–2. There is no circular use of the joint gap.
- **⟨1⟩4.** PR1 bounds the joint heat at time one. The unit remainder at $b_+\ge1$ is at most a constant times $e^{-g(b_+-1)}$, so one large fixed $b_+$ gives (U). For (S), W3 step 6 uses V4–V5 and G2, all available under PR1. The [PR11 review](windows-review.md) also has a proof of this step from V4 separation and unit simplicity. Neither uses a cylinder ratio.
- **⟨1⟩QED.** By PR47.3 (8) a sufficiently small fixed $\tau$ has positive slack. Choosing it at most $\tau_0$ gives test 4 for $R^{\mathrm{loc}}$. The parameters $b_+$, $b$, $(a,t,v)$ and $\tau$ are existential in the converse and need not agree.

## PR48.3. One projection and its half-turn

- **⟨1⟩1.** [B1 step 1](../../reconstruction/shared.md) uses the M2 equivalence, W3 step 5 up to the stationary join, the W2 lift and W3 steps 1–2 and step 3 substep 1. None of these uses (S), a strict ratio or a joint gap. They need the unit simple ground and T-C (5), both from (U). [B2 steps 2–3](../../reconstruction/antipode.md) work on the unit extraction at $20n$. The isolated finite energy blocks are invariant under exact half-turns, the ground block is one-dimensional, and the two commuting copies of the projection have a proper nonzero join. Its rounded representatives violate the inequality at a fixed $\delta$. Since $n$ is even, the violating sizes are multiples of $40$.
- **⟨1⟩2.** The two translated projections commute and have equal means, so their disagreement probability is $2\omega_n(E(1-\alpha_n(E)))$. An arc shorter than half a turn and its antipode have disjoint closures. B1 steps 4–5 and step 3 use (V), V4–V5, G2–G3, P3 and heat tails, all supplied by PR1. The spatial ratio is not used.
- **⟨1⟩QED.** The replacement affects only the route to (V). The reflection input and (U) must still hold on all sufficiently large even sizes, as stated.

## Scope of the alternatives for an arbitrary category

- The threshold (7), the maximum test (6) on a generating set and the weighted test apply to every unitary $\mathcal C$ with $\dim\mathcal C>1$. They use only the dimensions and double crossings of $Z(\mathcal C)$, with the full projection at eigenvalue one for noninvertible charges.
- The half-turn and window alternatives require (R). The kinematics $u=w\bar w$, $Y=uu$ of PR10 exist for every unitary input. They do not give a bond pair satisfying the tests. For an interaction without (R) the correct statement is PR47.4, where (I) and (II) and $D_n\ge0$ remain joint conditions.
- "All four tests on the unit ring" is accurate for the measured states and Hamiltonian. The finite hypothesis (R) is a condition on the bonds, and test 4 uses the charged objects as coupon labels.

## Links

All 21 relative links and their anchors resolve in the live tree.

The verdict covers only the bytes with the hash above, with the correction in finding 1 allowed.
