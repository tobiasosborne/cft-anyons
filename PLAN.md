# Physical reconstruction from fusion data

*Research plan and handoff · 18 December 2026*

## Current handoff

**Goal.** Prove the [direct reconstruction conjecture PR0](#direct-reconstruction-conjecture) for every nontrivial unitary fusion category. The [inverse theorem L94](#the-uniform-inverse-construction) is the established starting point. The open task is to choose a single finite-range interaction from categorical data and prove the physical limit it produces.

**Next unanswered question.** Can a bound on the influence of boundary states across successive annuli prove the [half-turn inequality](#the-half-turn-test) for a family beyond ordinary cups? Begin with the full quantum algebra of one interval. The [coexistence example](research/reconstruction/coexistence.md) proves that a spectral argument and the vacuum response alone cannot settle this.

**First deliverable.** State a checkable hypothesis on the local weights or the conditional boundary states. Prove a bound uniform in the ring length and in the interval projection, or exhibit a family of projections that violates it. Check the hypothesis on an ordinary cup example and explain where the coexistence example fails it. In parallel, use the [closed ring experiment](#the-order-four-experiment) for the two-cell $3^{\mathbb Z_4}$ interaction of PR20. At one fixed nonzero coupling seek a dominant ordinary vacuum and an odd excitation of energy comparable to $1/N$.

Start with the [programme](notes/programme.md), the [proof map](research/reconstruction/README.md) and the [claim register](research/README.md). Check the worktree and active assignments before taking a row. The [old handoff](archive/2026-12-18/PLAN.md) preserves eleven earlier projects. Its priorities and assignments have expired.

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

The reviewed vacuum prescription starts from a supplied conformal net and dynamics. Use the universal site of L48 and the finite-index time-zero input of L76, with a trivial second light ray for a diffeomorphism-covariant chiral net. The full input retains single-interval Haag duality, split, strong additivity, local spatial diffeomorphisms and the two positive light translations with their wedge inclusions. The local refinements, trace-norm heat limit, interval algebras and physical products and time follow from L38–L42 and L57. A22 gives a clock-free carrier under the same continuum hypotheses. [L48](research/universal-site.md) · [L76 and its review](research/reviews/rational-time-zero.md) · [L57](research/physical-time.md) · [A22](research/static-limit.md)

L49 additionally realises all chiral punctures with a common local interaction using Möbius covariance and sectorwise heat traces. L68 supplies state refinements and represented physical time under local diffeomorphism covariance. The neutral full result includes the fields that connect summands of its vacuum representation. Matching full-theory sectors to charged lattice punctures is a separate task. Keep target selection and fixed microscopic interactions in the direct construction programme. [Chiral inverse theorems](notes/inverse.md#chiral-sectors) · [Full-theory scope](notes/inverse.md#full-net-input)

The [L94 theorem](research/uniform-inverse.md) and [review](research/reviews/uniform-inverse.md) collect the common hypotheses and the spacetime conclusion. The construction permits sparse sizes, logarithmic interaction range in sites and growing couplings. The direct problem below fixes the microscopic interaction once.

## Direct reconstruction conjecture

**[PR0, open](research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture).** For every nontrivial unitary fusion category $\mathcal C$, choose from its finite categorical data a generating object $Y$ containing the tensor unit, positive integers $k,q$ and a Hermitian $h\in\operatorname{End}_{\mathcal C}(Y^{\otimes k})$. The same translation-invariant sum of $h$ in every simple puncture must satisfy all four tests of [PR1 §2](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input) on all sufficiently large multiples of $q$.

Choose $Y,k,q,h$ independently of size. Use one ground subtraction from the unit puncture and one time scale for all labels. Supply neither a continuum Hamiltonian nor a target spectrum, charged energy offsets or a clock programme. Try a multiplicity-free $Y$ first. That strengthening is optional. For the trivial category a nontrivial chain needs site multiplicity. A modular category used as input still needs an identification with a centre for this formulation.

PR0 asks for existence by a uniform analytic prescription. A particular CFT or uniqueness of the continuum limit is not prescribed. The [marked comparison](research/reconstruction/comparison.md) across all sizes is a further goal.

**19 December 2026.** [PR52](research/reconstruction/group-transport.md) verifies all four tests for $\operatorname{Rep}G$ and untwisted $\mathrm{Vec}_G$ for every finite nontrivial $G$. Choose a faithful signed action on $m$ bits, for example the permutation of coordinates indexed by $G$ by left multiplication. For $\operatorname{Rep}G$ use the cube permutation representation $V$ and a two-site density. For $\mathrm{Vec}_G$ use $\bigoplus_{g\in G}g\otimes R$, with the smallest positive multiplicity admitting $V\hookrightarrow\ell^2(G)\otimes R$. The three-site density reads two internal heights and their outgoing copy indices. A penalty of $4m+1$ per site in the complement lifts those states out of every fixed scaled energy band. A free cube action makes the embedding onto, including a choice for each finite $2$-group.

The two constructions use one unit ground subtraction and the common $v=4\pi$ on all sufficiently large even rings. The buffered binary crossing input gives preparation on the entire local matrix algebra, and the Fourier estimate uses the actual word density. This supplies direct all-even-size estimates for both word algebras alongside the earlier selection and refinement-tower results. The regular height inclusion and physical time follow on joint subsequences. A nontrivial associator remains a separate case. [A39](research/selection.md) · [F25](research/faithful-double.md)

**19 December 2026.** [PR56](research/reconstruction/permutation-layers.md) and [PR57](research/reconstruction/permutation-cups.md) give a multiplicity-free construction for $(\mathrm{Fib}^{\boxtimes r})^K$ when $K$ acts faithfully by permutations. Take the square of the equivariant strand $\tau^{\boxtimes r}$ and sum the layer cup bonds. Under the recorded Fibonacci crossing, pressure, character and diagram-rate inputs, the fixed range-two density passes PR1 on all sufficiently large even rings with $c_+=c_-=7r/10$. For transitive actions with $r\ge3$, every generating site containing the unit in that equivariantization has $d_Z\ge1+\varphi^3>4$, which excludes $Z=a\bar a$ with $d_a\le2$ there.

The separate [compatible-action construction](research/reconstruction/permutation-cups.md#4-a-compatible-action-on-another-input) starts with (R), two strict ratios and the window and wave tests on the input. The coherent unitary action must preserve the chosen strand and cup and both bonds. Adjoin $r$ faithfully permuted critical bits to the strand and use its square as site. This multiplies the underlying site dimension by $4^r$ and adds $r/2$ on each ray. Rescale the spin bonds by $v/(2\pi)$ to preserve the input's speed. The new bonds satisfy (R), with multiplicities allowed in this construction.

## Next analytic steps

The first two rows can proceed together. The reflection method in rows 1–3 is sufficient. An interaction outside its hypotheses can still be tested by the four general conditions.

| Priority | Question and evidence | What to produce or rule out |
|---|---|---|
| 1. Local preparation | Can two opposite arcs read a common random bit? [PR11](research/reconstruction/windows.md), [PR12](research/reconstruction/shared.md), [PR13](research/reconstruction/antipode.md) | Prove the half-turn bound below under explicit local assumptions. An alternative is trace-norm factorisation of two distant sublinear windows. Check off-diagonal matrix elements as well as classical path events. [PR43](research/reconstruction/annular-preparation.md) gives a conditional shell criterion and Ising controls. |
| 2. Selecting interactions | Which categorical features give a generating $Y$ and fixed $h$? [PR19](research/reconstruction/testbed.md), [PR20](research/reconstruction/cut-bonds.md), [A24](research/turned-strip.md), [A39](research/selection.md), [A48](research/charged-heat.md) | PR20 supplies the finite turn for the first new interactions in the testbed. Choose the coefficient analytically and record the resolution, any blocking and the remaining symmetries. A general rule still needs a way to choose the input data. |
| 3. Spectral control | Does one leading contribution dominate in both readings of a cylinder? [PR10 §§2–3](research/reconstruction/pressure.md#3-two-strict-purity-tests) | In general seek both strict lower limits above $1/2$. When [PR31](research/reconstruction/closed-test.md) applies, test the closed purity and generator weight on one ring instead. The full reduction needs local preparation and propagation too. Outside the reflection class prove the spectral and energy estimates directly. |
| 4. Physical time | Is there one speed on the whole physical space? [PR1 §3](research/reconstruction/principle.md#3-one-positive-time-comparison), [PR4](research/reconstruction/wave.md) | Prove the positive-time Poisson comparison, including the first harmonic. Check it rejects the [unequal-speed layers](research/reconstruction/families.md#1-a-family-on-both-sides-of-loop-value-two). No exact microscopic energy-current conservation is required. |
| 5. Physical reconstruction | Which observables and charges survive together? [PR2](research/reconstruction/vacuum.md), [PR5–PR9](research/reconstruction/README.md#proof-map) | Apply the conditional theorem with the estimates from the same model. Identify states, interval operations, adjoints, products, physical time, the oriented inclusion and its sectors. State exactly where extractions enter. |
| 6. All sizes | Are the marked operations compatible across different extractions? [PR17](research/reconstruction/comparison.md) | Establish the Hausdorff Cauchy property of the joint three-insertion tables at one heat spacing. Keep charge labels and repeated choices aligned. Mark damped energy modes too if identifying stresses by this route. |

**19 December 2026.** [PR44](research/reconstruction/annular-controls.md) transfers all four PR1 tests from a passing interaction on a nontrivial unitary fusion category to a nontrivial partner in a supplied compatible PR14 §2 Morita context. The new site $bV\bar b$ may have multiplicities. A fixed local penalty isolates one chosen unit copy at each join. The surviving sector has the original energy and translations in the corresponding punctures, with the original subtraction, common time scale and size schedule. Applying PR1 gives the target word and regular height inclusion with its products and time on joint subsequences. For a finite categorical selection rule, the context and a passing source interaction must both come from the finite input. The next step is to verify the spherical data and crossings for a concrete new application.

**19 December 2026.** [PR49](research/reconstruction/variational-selection.md) gives an analytic control for variational selection. In a compact family, one endpoint fails preparation and every positive parameter fails common-speed propagation. The joint cost can approach zero and both defects can vanish on moving size windows. These small defects alone do not ensure a passing fixed interaction. [PR50.2](research/reconstruction/pressure-stability.md#2-passing-from-moving-tests-to-fixed-tests) gives conditions under which moving estimates do suffice. PR0 remains open.

For one fixed PR10 interaction, with reflection on all large even rings, bounded consecutive mesh ratios and a strict temporal limit on the mesh give all-size heat control. When the consecutive ratios tend to one, both cylinder limits agree with their all-even-size limits. Take for example the even sequence $m_j=2j^2$ for $j\ge1$. The spatial test uses the same microscopic time at $m_j$ and $2m_j$. To invoke PR10 T-C require $\mathcal D>1$ and both strict lower limits above $1/2$. Keep the shrinking-window and vacuum wave estimates separate.

**19 December 2026.** [PR50](research/reconstruction/pressure-stability.md) transfers moving tests to a fixed interaction when the two-sided pressure remainder on a ball of radius $2r_n$ is $O(n^{-2})$ and the coefficient drift is $o(r_n)$. The heat and ground comparisons also use a uniform heat bound at one positive time and a uniform simple unit gap along the moving sequence. The spatial comparison uses the same coefficient at $n$ and $2n$, so choose $cle1$ and $Cge2$ for the comparison window. Use $mathcal D>1$ when applying PR1 §4.

In an open region of affine pressure, approximate feasibility on a compact interior subset gives a passing interaction at each accumulation point. At each fixed coefficient take the size limits first, with common test parameters and a uniform strict margin above $1/2$ for both cylinder ratios. The shrinking-window limits and wave defects must then tend to zero along the coefficients. The positive-rate PR14 Fibonacci products provide affine pressure on compact positive boxes. The [bounded-drift addendum and its independent review](research/reviews/reconstruction/pressure-drift.md) show that an order-$r_n$ drift at the PR49 cusp can prevent convergence of the PR50.1 centred energy forms. For a new category, the pressure estimate and approximate feasibility remain to be shown.

## The half-turn test

The original PR13 reduction uses the [alternating bonds and reflection hypotheses](research/reconstruction/principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) with $\dim\mathcal C>1$ and both strict cylinder tests on **all sufficiently large even rings**. The transfer proof compares $N$ and $20N$ cells. Restricting the preliminary estimates to a sparse subsequence would lose that comparison.

Fix one arc of length strictly between zero and half a turn, for example one tenth. Use the normalised unit-puncture heat state $\omega_{N,b}$ for the scaled Hamiltonian at one fixed $b>0$. Let $\alpha_N$ translate by exactly $N/2$ cells. For each $0<\delta<1/2$, find $c_\delta>0$ such that
$$
 \omega_{N,b}\!\left(P(1-\alpha_N(P))\right)\ge c_\delta
 \quad\text{if}\quad
 \delta\le\omega_{N,b}(P)\le1-\delta .
$$
The bound must hold for every projection in the full interval word algebra, including size-dependent choices. The probability of disagreement is twice the left hand side. No uniformity as $\delta\downarrow0$ is needed. Under the preliminary hypotheses [PR13](research/reconstruction/antipode.md) allows this last test alone to be restricted to large multiples of 40.

**19 December 2026.** [PR43](research/reconstruction/annular-preparation.md) bounds the heat–ground difference on all contractive local matrices by the errors from two lists of shells. The overlap on each shell must survive conditioning on the pins. After averaging, the remaining tail is measured in the unpinned heat state. Critical Ising layers satisfy the bound under the buffered crossing input. At equal rates, an explicit spin transfer gives fixed-arc preparation for fixed finite sets of signed permutation seams containing the identity. To extend the annular argument, verify the pinned overlap and success count for a new positive height model, or find a replacement for the conditional square roots where positive half-heat amplitudes are unavailable.

**If the reflection route fails**, test directly whether an event whose vacuum probability vanishes can retain appreciable weight on a fixed energy band. Use [PR2 §2](research/reconstruction/vacuum.md#2-the-test-on-a-sequence) or the [reduced-density overlap](research/reconstruction/overlap.md#2-a-test-on-finite-chains). Failure of a sufficient finite sign test alone excludes only that route.

**19 December 2026.** [PR47](research/reconstruction/neutral-pair.md) and [PR48](research/reconstruction/neutral-tests.md) give another route with the fixed reflection hypothesis (R) on all sufficiently large even rings. Use one interaction, the unit ground subtraction and the same time units throughout. The four measured tests are:

1. At a fixed $b_+>0$ the lower limit in size of $Z_{1,n}(2b_+)/Z_{1,n}(b_+)^2$ exceeds $1/2$.
2. At a fixed $b>0$ compare the thermal and vacuum states on the full word matrices of shrinking windows. The half-turn inequality above can replace this test and may by itself be checked on large multiples of 40.
3. At fixed positive times test the vacuum Poisson response at one common speed.
4. Choose a sufficiently short fixed $\tau>0$ inside the propagation collar. In the unit ground measure the local filtered pair effect for each charge $p$ and maximise over its coupon unit ball. The lower limit in size of the average of these responses, with weights $d_p^2/\mathcal D^2$, must exceed $1/2$. The alternative generator tests use the double-crossing thresholds. For necessity the lower limit in size is taken first at fixed $\tau$, and the responses tend to one as $\tau\downarrow0$.

For an arbitrary unbounded schedule without (R), PR47.4 supplies the missing joint gap and charged bottom-energy bounds from the pair test, given a simple gapped unit ground, the unit wave test, and joint nonnegativity, heat growth, preparation and compressed energy bounds. The choice of an interaction passing the tests remains a separate task.

## Physical reconstruction

Keep three objects distinct in every report.

1. **States.** Take the support of the limiting positive-time heat with the same subtraction in all punctures. Survival is a spectral statement.
2. **Operations.** Use all local word endomorphisms for the net $A$ and the regular closed path heights for $B$. Track the output and adjoint on each physical input, including leakage in ordered products and time translates. A list of limiting energies cannot identify either net.
3. **Comparison across scales.** The [conditional theorem](research/reconstruction/principle.md) gives joint subsequences. Record the chosen comparisons and whether they preserve the inclusion, charges and their products. No exact nesting of the finite algebras is part of PR0.

Writing $\mathcal D=\sum_i d_i^2$, the expected outputs under the four tests are
$$
 \operatorname{DHR}(A)\simeq_{\rm br} Z(\mathcal C),\qquad
 [B(I):\pi A(I)]=\mathcal D,\qquad
 \mu_A=\mathcal D^2,\quad \mu_B=1.
$$
Here the sector assertion concerns localised representations on the cut line and the Minkowski patch. The [oriented inclusion](research/reconstruction/inclusion.md#5-fixing-the-tensor-order) and the multiplication of its local fields distinguish the original category within its Morita class. The regular height choice supplies that information microscopically. [Physical seams](research/reconstruction/seams.md) give a second calculation in the stated class of representations.

## Controls and open cases

- **Positive controls.** Use [half-$E_8$](research/generator.md) with $Y=1\oplus x$ and the [ordinary Fibonacci cups](research/uniform-conformal.md). PR16 identifies the [closed height nets](research/reconstruction/minimal.md) at $144/145$ and $7/10$ per ray, respectively. Their unmarked height comparison holds on the full sequence. The individual puncture decompositions and the full marked comparison remain separate.
- **Two independent failures.** [PR15](research/reconstruction/coexistence.md) has both cylinder ratios and the desired vacuum response, yet a bounded-energy state is orthogonal to every proper-arc preparation. [PR14](research/reconstruction/families.md) preserves preparation at unequal speeds and fails the propagation test. These are controls for proposed implications.
- **Beyond the cup range.** The [crossing estimates at $d=2$](research/endpoint-crossings.md) leave preparation and the stress estimates open there. A product of Fibonacci layers can have a generating strand of dimension above two. The threshold for one cup sum is not a categorical obstruction.
- **Haagerup.** Use [junction weights](research/positive-heights.md) or the [sum of simples](research/sum-vertex.md) to challenge a general rule. Require estimates at the needed aspect ratios. Neither [fixed-time winding](research/winding-transfer.md) nor a [commuting transfer](research/vertex-transfer.md) supplies them. The [supplied Haagerup theory](research/haagerup-vector.md) remains a benchmark.

## Subfactor testbed

**18 December 2026.** Use [PR19](research/reconstruction/testbed.md) for the resolutions and source checks. The first interval length below counts original $Y=1\oplus x$ cells. The number of extra directions is the real dimension of the Hermitian complement of the internal Temperley–Lieb algebra there. Changing the site can change this number. Keep half-$E_8$ as the running positive control and PR0 as the goal across categories.

| Supplied example | First length and extra directions | Experiment |
|---|---|---|
| $3^{\mathbb Z_4}$ | 2 cells, 2 directions | Split $r_2$ from $r_1,r_3$. Use [ordinary closed heights](#the-order-four-experiment) at fixed nonzero field. |
| $2221$, classical Izumi–Xu | 2 cells, 17 directions | Known chiral control in the orientation of [Bischoff, Remark 4.8 p. 11](https://arxiv.org/pdf/1506.02606#page=11). Keep its complex conjugate separate. Withhold the chiral input when selecting the interaction. |
| Izumi–Xu near-group systems $\mathbb Z_4+4$ and $(\mathbb Z_4\times\mathbb Z_4)+16$ | 2 cells, 29 and 329 directions | Test estimates on the full repeated channel. Keep the two order-four systems distinct when using associators. Use the specified order-16 system in PR21. |
| Asaeda–Haagerup $\mathcal{AH}_2$ | 3 cells, 1 direction | Contrast $\alpha\pi$ and $\eta$ with categorical trace weights. Check the four-cell reflection construction and leakage from the bounded energy bands. |
| Extended Haagerup $\mathcal{EH}_2$ | 4 cells, 1 direction | Resolve the two depth-eight summands $P,Q'$ in the original principal even part. Compare with the other rank-22 centre above. |

### The order-four experiment

**18 December 2026.** On $Y=1\oplus\rho$ set $Z=p_{r_2}-(p_{r_1}+p_{r_2}+p_{r_3})/3$. Add $-\lambda Z$ on each disjoint pair of original cells to the uniform negative cup sum. [PR20](research/reconstruction/cut-bonds.md) supplies the finite turn and compressed energy bound. Use all sufficiently large even numbers $N$ of **blocked** cells and the same fixed $\lambda$ everywhere. The stronger one-original-cell translation symmetry is a separate question.

**Next decisive test.** Use [PR31](research/reconstruction/closed-test.md) on ordinary closed heights, with $D_N=N(H_N-E_{0,N})$, $U$ the order-two tube of [PR29 (3)](research/reconstruction/fewer-seams.md#2-the-order-two-seam-suffices) and $Z_N(b)=\operatorname{Tr}e^{-bD_N}$. Find an analytic nonzero $\lambda$ and a fixed $b>0$ with
$$
    \liminf_N\frac{Z_N(2b)}{Z_N(b)^2}>\frac12,\qquad
    \liminf_N\frac{\operatorname{Tr}((1-U)e^{-bD_N})}{2Z_N(b)}>0 .
$$
The first condition requires separation of the vacuum and a heat bound. With it, the second is equivalent to an odd state of bounded scaled energy. The odd space consists of two copies of a single tensor generator of the centre. Then prove [PR31 (S)](research/reconstruction/closed-test.md#1-before-assuming-a-gap-on-all-punctures) on the full height matrices of shrinking intervals and the [vacuum profile comparison](research/reconstruction/principle.md#3-one-positive-time-comparison). Together these tests are equivalent to PR1 here. [PR30](research/reconstruction/twisted-vacuum.md) uses the local and stress estimates to exclude a hidden twisted vacuum. If retaining both original cylinder comparisons, [PR29](research/reconstruction/fewer-seams.md) separately reduces them to ordinary heights and one invertible seam.

**Evidence and failures.** [PR22](research/reconstruction/hyperbolic-row.md) and [PR23](research/reconstruction/massive-count.md) give the periodic band above loop value two. At $\lambda=0$ [PR24](research/reconstruction/cup-cylinders.md) gives both original ratios $1/(80+32\sqrt5)$ in the limit. The two closed quantities above tend to $1/13$ and $6/13$. The [low band](research/reconstruction/seven-punctures.md) contains two unit states and only seven different labels. [PR26](research/reconstruction/weak-channel.md) excludes the spatial ratio up to a sufficiently small constant times $N^{-1/2}$ in either new direction. This window shrinks. [PR27](research/reconstruction/channel-response.md) proves a strictly quadratic change in the bulk near zero, with a nonzero signed density at every fixed nonzero field. [PR25](research/reconstruction/strong-channel.md) gives both strong-field bonds and controls leakage. Bulk bounds alone leave $1/N$ splittings unresolved. No fixed nonzero coupling is certified.

**19 December 2026.** [PR45](research/reconstruction/field-selection.md) controls compression in the zero-field band and gives filtered local estimates along blocked paths. Using them, [PR46](research/reconstruction/field-controls.md) excludes a fixed neighbourhood of the order-four cup point. Keep the cut bond fixed and change the interior by $tV$, where $V$ is Hermitian, transpose-invariant and has norm at most one. The bound $0le tleeta$ has an existential radius with no numerical estimate. On all sufficiently large even rings the closed purity is at most $1/5+o(1)$ and the lowest odd deficit is rapid. At a fixed interaction the ordinary count is 5, 8 or 13. The unscaled gap above that surviving band is uniform on the dyadic schedule. On all large even rings the scaled gap to its complement grows faster than $log N$ at a fixed interaction. The next test is to locate a change of band outside this neighbourhood. The [cross-check](research/reviews/reconstruction/field-stability-cross-check.md) also links a finite compressed-bond diagnostic used in the next study.

**Large fixed fields.** [PR53](research/reconstruction/compressed-dynamics.md) gives a conditional obstruction in either sign. For the compressed bond the dimension-weighted heat, divided by its bulk factor and by $mathcal D$, must be exponentially close to one at $bN,2bN,3bN$ for one fixed $b>0$. The total off-support mass at $bN$ must tend to zero in both readings of the cylinder, with the finite modular condition of PR53.1. Those estimates remain open for both signs. The conditional rapid heat uses multiples of four, extending to all even lengths with the one-period endpoint, and the uniform unscaled gap above the band is dyadic. For the positive sign the explicit compressed bond and finite-volume simplicity on ordinary closed heights hold unconditionally. The next test is the three compressed trace estimates and the complementary support bound for that bond.

**A direct way to reject a field.** The [exact local matrix](scripts/four_arms.py) uses the four-arm graph, with $U$ adding two to the arm labels. [PR32](research/reconstruction/four-arms.md) rules out diagonal rephasing to positive weights for every nonzero contrast. Its time reversal for the chosen splitting and the [repeated-label bound](research/reconstruction/repeated-labels.md) require $c_L=c_R\ge1$ on success. Modulate each energy density by $1+x\cos(4\pi j/N)$. The squared norm of the ground-vector derivative orthogonal to the ground line must have lower limit at least $1/16$. In the weak window it vanishes. Under the closed gap, [PR34 §2](research/reconstruction/ground-response.md#2-two-profiles-and-no-time-evolution) gives an equivalent two-profile test for the full wave condition.

**What a cup measurement misses.** [PR21](research/reconstruction/matched-loops.md) changes the $3^{\mathbb Z_4}$ site to $\rho\bar\rho$ and compares it with the order-16 near-group site $1+x$. The two negative cup vacua give identical experiments built from cups and their Hamiltonians. Their centres have 26 and 304 simples. A test sensitive only to the loop value cannot identify the target. Include the local projections and sector traces before drawing a conclusion.

No matching chiral net was verified in the other cases in the [dated source check](research/reconstruction/testbed.md#1-which-cft-question-is-open). PR1 would recover the centre on the cut line and the Minkowski patch. Constructing a single chiral net realising it requires a further argument.

### The separate chiral candidate at eight

**18 December 2026.** [PR35](research/reconstruction/order-four-characters.md) gives all possible unflavoured character vectors at $c=8$ with the order-four data and a unique weight-zero vacuum. [PR36](research/reconstruction/order-four-positivity.md) proves all three pass nonnegative integrality. Under the unitary VOA and labelled Zhu hypotheses of [PR37](research/reconstruction/order-four-currents.md) only $x=0$ survives. The vacuum begins $q^{-1/3}(1+4q+65q^2+460q^3+\cdots)$. The currents form $\mathfrak{sl}_2$ at level four and one abelian direction normalised to squared length ten. See the [guide](notes/order-four.md), [quartic restrictions](research/reconstruction/order-four-quartic.md) and [ambient lattice](research/reconstruction/order-four-lattice.md). Realisation remains open. Do not feed these chiral characters into the PR20 Hamiltonian.

**Next construction test.** Work in the lattice $L=\{m\in\mathbb Z^8:\sum m_i\in4\mathbb Z\}$. Start with the four fixed currents, the conformal vector and the [charge-five pair](research/reconstruction/order-four-fields.md#2-two-charged-fields-and-their-products). Determine the remaining multiplets in [PR40 (1)](research/reconstruction/order-four-fields.md#1-the-weight-two-space) by imposing closure of their singular products, starting with the unique charge-four singlet line. Test against the [stress split](research/reconstruction/order-four-coset.md). An extra current or an extra weight-two state rules out the proposed choice. A consistent low-grade space still requires all products, strong rationality and ribbon equivalence.

**A second route.** In the separate order-two extension, [PR42](research/reconstruction/order-four-rank-four.md) determines the commutant of the charge-four Virasoro algebra. It is the rank-four lattice theory of determinant 25 in (1) there. Determine the complementary charge-four theory and the allowed extension of their product. Keep the order-two extension separate from the order-four fixed lattice inside $E_8$.

## Review queue

The [register](research/README.md) governs mathematical status. The following earlier proposals still await independent review. Resume one when it bears on the current question or a claim needs checking.

| Proposals | Scope still to verify |
|---|---|
| [A89](research/intermediate-rigidity.md), [A90](research/full-cup-limit.md), [A91](research/fusion-phase.md), [A92](research/full-charge-limit.md) | Rigidity, adjacent sizes, phase choices and simultaneous marked charged products |
| [R66](research/commuting-sectors.md), [R67](research/chiral-parts.md), [R68](research/virasoro-branches.md), [R69](research/golden-spectrum.md), [R70](research/exceptional-rays.md), [R71](research/exceptional-spectrum.md) | Chiral extensions, matching and individual puncture spectra. PR16 does not use this chain. |
| [R72](research/massive-rows.md), [R73](research/square-interfaces.md), [A109](research/cellular-charges.md) | Uniformity in arrow flux, torus periods, rank-two contributions and winding on squares |
| [C2](research/particle-current.md), [C3](research/current-compression.md), [C4](research/sum-current.md) | One-site conserved endpoints, placements, partial traces and twist signs. These labels belong to the older current studies. |

[L2](research/golden-lines.md#4-physical-endpoints-and-actual-boundaries) on actual boundaries and [T8](research/branching-coset.md) on coset selection remain open. Retain the distinction between an open conjecture and a proof awaiting review.

## Decisions across projects

**18 December 2026.** The common inverse construction is a reviewed achievement. PR0 is the active goal. Focus on analytic inequalities, with no large numerical searches. Previous studies are available as tools and controls. The [archive](archive/2026-12-18/README.md) records the superseded work plan, including failed approaches and earlier decisions.

The coordinator updates this handoff and the [claim register](research/README.md) when results land. Record the precise hypotheses, verdict, failure mode and next decisive test. Follow [AGENTS.md](AGENTS.md) for proof and review conventions and the [README](README.md#running-the-checks) for checks.
