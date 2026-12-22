# What must a fixed transfer satisfy before a physical dynamics can be read from it?

*PR149 · 22 December 2026 · Claude Opus 5.6. [Claim register](../../README.md) · [Programme](../../../PLAN.md#fixed-point-first)*

**Question.** Suppose a Wilsonian argument has produced a fixed family of positive marked transfers. Which properties of that family force one physical time, a local algebra and a conformal energy density? No Hamiltonian, target spectrum or conformal theory may be used as an input.

**Answer.** An exact marked return fixes one generator, and nothing more about locality. One simple ground and the quarter turn of the closed traces add all charges and exact heat growth. Locality needs a further property of the marks, a turned reading with a cone. A conformal energy density needs a local density with that reading and a vacuum law. Each implication is proved in the scope below. The locality and density properties have not been verified for any constructed record.

**Scope.** Everything here is an implication from stated properties of transfer data. The existence of such data for a general fusion category is not shown. No finite-range interaction on a finite site is obtained. [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.

The verdict on the present editions is the final one. The [first](../../reviews/reconstruction/transfer-readout/review-sol.md) and [second report](../../reviews/reconstruction/transfer-readout/recheck-sol.md) concern earlier editions and contain the step checks. The [list of repairs](../../reviews/reconstruction/transfer-readout/repairs-opus.md) says what changed and who wrote it. A part without a signed verdict on its present edition is a proposal.

| Part | Output | Verdict |
|---|---|---|
| [RT1–RT4](return.md) | An exact marked return has one generator on the positive-time support of its vacuum words. Closed traces with a quarter turn and one joint ground force all charges, exact heat growth and an infinite-dimensional limit. What an approximate return keeps. | [final verdict](../../reviews/reconstruction/transfer-readout/final-sol.md) |
| [PL1–PL5](plane.md) | Reflection positivity in four directions gives $\lvert P\rvert\le H$ and commutation outside the unit cone. The vacuum waves of a turn-odd weight-two mark lie on the two rays. A counterexample without such a mark. | [final verdict](../../reviews/reconstruction/transfer-readout/final-sol.md) |
| [CR1–CR5](circle.md) | From a turned reading of the marks, exchange outside a cone, preparation by every arc and normal products. With a local energy density, a conformal vacuum net. | [final verdict](../../reviews/reconstruction/transfer-readout/final-sol.md) |

## The conditional readout

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category and let a record satisfy the following.

1. **Return.** The marked return (R) of [RT1](return.md#1-the-data-and-their-generator) with (Vac), (Pos), (Bd) and the zero-time condition of RT1(iii).
2. **Matching.** The Hilbert space of RT1 is the joint space $\mathcal H=\bigoplus_p\mathcal H_p$ of data (C) in the [circle part](circle.md#1-the-circle-data), with the same $D$, vacuum and marks. The closed sector traces of the record are the heat traces of the $D_p$, with one common scalar.
3. **Turn and ground.** Those traces satisfy (Turn). The joint ground is simple and lies in the unit puncture.
4. **Preparation and duality.** (Gen) for all marks and for the neutral marks, and (Dual).
5. **Cone.** The direct cone (3), and the turned form (TC) for the exchange pairs in question, including all neutral–field pairs.
6. **Density.** Forms $E_m$ with $E_0=D/2\pi$ that satisfy (E), (TC$_E$) and (W).

**Output.** The generator is unique, $D=-L\log T(1/L)$ for every $L$ (RT1). Every charge of $Z(\mathcal C)$ is present, $\mathcal H_1$ is infinite dimensional and $\log\operatorname{Tr}_{\mathcal H_p}e^{-bD}=\kappa_0/b+O(1)$ with one $\kappa_0>0$ (RT3). The listed pairs commute or exchange outside the cone (CR1). Neutral multiplication on separated arcs is normal (CR3, with (H) from RT3). The unit puncture carries a local conformal net with two commuting Virasoro families, not both of central charge zero, whose zero modes add up to $D/2\pi$ (CR4).

**⟨1⟩1.** The generator is unique, all charges are present, and the heat formula and (H) with exponent one hold. In particular $\mathcal H_1\ne\mathbb C\Omega$.

**Proof.** Item 1 is the input of RT1, whose condition (iii) gives $\mathcal H_{\rm f}=\mathcal H_\omega$. By item 2 its $D$ is the one in the closed traces, so item 3 is the input of RT3. Since $\mathcal C$ is nontrivial, $\mathcal D>1$. Sum the finitely many sectors for (H).

**⟨1⟩2.** The statements on exchange and on normal products hold.

**Proof.** (Gen) and (3) give irreducibility of the words of each arc by CR2. With (TC) this is the input of CR1. For neutral pairs CR1 gives the real commutation interval of CR3, and step 1 gives (H).

**⟨1⟩QED.** Items 4–6 and step 1 are the inputs of CR4 (i)–(iii).

The matching in item 2 is a condition on the record. A circle Hilbert space with its own $D$, $J$ and density beside the vacuum words gives no readout of that record.

**What an exact return does not imply.** It implies neither item 5 nor item 6. The rotation-invariant field at the end of [PL5](plane.md#6-what-the-reflections-alone-do-not-give), the case $\varepsilon=0$, has an exact semigroup on the circle and exact dilations, and there is no nonconstant weight-two Wick mark. Its heat grows like $\zeta(3)/s^2$ in the logarithm, so it fails (Turn) as well. The case $\varepsilon>0$ is a plane example with a preferred direction. Two decoupled layers with speeds $v$ and $1/v$ can satisfy (Turn) for scalar traces, because the turn exchanges the layers. A cone with $\kappa=1$ excludes them for $v\ne1$.

**Exact and asymptotic returns.** For an exact return no uniformity is needed beyond the items above. For an approximate one, [RT4](return.md#4-a-return-that-holds-only-asymptotically) lists the extra control for each property. Convergence of the records is the essential input. Small errors with compactness alone allow a cycle, and a uniform heat bound alone allows spectral weight to escape. A continuum limit with growing edges alone gives a semigroup at each circumference and no relation between circumferences.

## Do PR148 and PR149 compose?

Only in part. This compares [PR148](../transfer-existence/README.md), reviewed at `b66e5017…` ([1–3](../transfer-existence/blocking.md)), `e9a0c8d7…` ([4–5](../transfer-existence/limit.md)) and `7a7ba6c0…` ([6–8](../transfer-existence/conformal.md)). It concerns $\mathrm{Vec}_A$ with $A$ finite abelian, nontrivial and with trivial associator.

| PR149 input | What the PR148 records supply |
|---|---|
| (Return) | **Supplied.** Trace the open return (4) of PR148.1 over the retained space, for the fixed record (14) of PR148.5. |
| (Vac), (Pos), (Bd), zero time | **Supplied** by PR148.4–5. Ground-subtracted heat converges in trace norm to the simple joint top, reflected matrices are positive, the letters are unitary and the heat is strongly continuous at zero. |
| Matching with the vacuum words | **Supplied.** The retained probes in PR148.1 (1) include all bounded operators on the zero variables and finitely many oscillators. They prepare a dense set from the joint top. So the space of RT1 is the joint space and $D=E$. |
| (Turn), (Ground) for scalar labelled traces | **Supplied.** PR148.5 step 6 with the matrix (10) of PR148.3, whose unit column is $1/\lvert A\rvert=d_p/\mathcal D$, and PR148.4. The subtracted scalar is $r\pi/6$, which enters RT3 as $\kappa_0$. |
| Direct cone (3) | Stated in PR148.8 as $\lvert P_{\rm ang}\rvert\le E$, with $\kappa=1$. |
| (C), (Gen), (E), (W) | **Not matched here.** PR148.6–8 contains close statements. The charged letters move covariantly on the lifted circle, which is why (C) uses lifted arcs. The definitions have not been compared line by line. |
| (Dual) | **Not asserted there.** The form without the projections $e_p$ is false for the graded algebras of a fixed lift, by [CR5](circle.md#6-when-the-commutant-hypothesis-holds)(i). For the present form CR5(ii) asks for duality on the unit space and unitary letters of every grade. PR148.7 step 5 has such letters. Duality is not claimed in PR148. |
| (TC), (TC$_E$) | **Not supplied.** PR148.3 (10) and PR148.5 step 6 are identities of scalar traces with turned split-edge defects. They give no common operator form for both signs of $\sigma$. |
| (M), (Reg), four reflections | **Not supplied.** PR148 tests positivity with each axis as time. There is no plane functional and no diagonal reflection. |

So RT1 and RT3 apply to the PR148 record. RT1 returns its generator $E$, which PR148.5 step 7 recovers with more detail. RT3 certifies the role of the scalar $r\pi/6$ and the presence of all charges, which PR148.4 also computes. Neither adds a new property of that record. The plane part and CR1–CR4 do **not** apply to it on the present evidence. PR148.6–8 proves conformality by explicit currents, a separate route that neither uses nor tests CR1–CR4.

## Where a finite range was used in PR1

The [PR1 chain](../principle.md#2-a-criterion-for-any-unitary-input) uses the interaction range at the places below. The last column says what the present study does about each, for the returned record.

| Use | Purpose | Status here |
|---|---|---|
| [L83.2–3](../../local-time-limit.md), V3 step 4 | propagation, local time averages | CR1 gives a commutation interval for the listed exchange pairs. The norm-controlled local replacements on finite rings and their comparison with limits are **not** replaced |
| V4 cyclicity and separation | every arc prepares | CR2 and CR4 step 1, under (Gen) and (Dual) |
| [P2](../separation.md#2-a-real-interval-from-microscopic-locality), P3 | a real commutation interval, then normal products | CR1 and CR3 for normal multiplication. Not for microscopic cluster points |
| [Q1 step 2](../wave.md#1-tests-on-the-finite-matrices) | locality of the smeared density | CR4 steps 2–4, under the separate hypotheses (E), (Dual) and (TC$_E$). (W) serves to remove the time smearing |
| [G2 step 2](../puncture.md#2-operators-localised-at-a-point) | endpoint correlations at small real time | **open.** CR1 would need the paired exchange identities and the higher commutants |
| [G3](../puncture.md#3-strong-additivity-on-the-unit-space), P4, C2 | strong additivity, complementary heights | **open**, see step 1 below |

## What remains unproved

1. **Sectors and the category.** The conclusions D1–D5 on the index, exhaustion of sectors and the oriented inclusion also need the exact form of operations commuting with two gaps ([G1](../puncture.md#1-cutting-the-commutant-at-two-gaps), with its uniform tensor bounds) and the commutant of the height algebra. On finite rings these are exact. For a fixed record they are extra hypotheses on the marks, and the substitution in G2–G3, P4 and D has not been carried out.
2. **The turned cone on the circle.** PL1 proves the cone on the plane from reflections. We do not derive (TC) or (3) from the plane, nor from a limit of finite boxes on a ring.
3. **The plane functional.** PL3 assumes a translation invariant limit of the boxes and a scaling limit compatible with supports and reflections. Agreement with the ring limits is not shown.
4. **The energy density.** A natural source is the first variation of the fixed transfer under a stretch of time against space, which is odd under the quarter turn. That this variation is a local mark is an assumption on the fixed point.
5. **The vacuum law on the circle.** PL4 gives it for the plane vacuum. Passing to the circle needs a comparison of the two local representations. The condition $E_{\pm1}\Omega=0$ and the relation of $\kappa_0$ to $c_++c_-$ are also open.
6. **A finite-range interaction.** $D$ is the generator of the fixed theory. A finite-range interaction on a finite categorical site with this limit has not been constructed.

## Which properties to aim for in the existence problem

- Show that the joint ground of the fixed record is simple and lies in the unit puncture, and that the turned traces are those of the joint generator with one scalar. With (Turn) this settles all charges and the heat growth at once.
- Keep the marks inside the turn. (TC) asks for one pair of Hilbert–Schmidt strips that serves both time orders.
- Prove duality on the unit space and a complete local preparation of each charge. By CR5 this gives (Dual).
- For a network of one face, impose $F>0$ and $S(F)=F$. All four reflections then hold on finite boxes, before any limit.
- Show that a stretch of the fixed transfer is a local insertion.

No numerical evidence is used in any proof. One elementary sum was evaluated to check the exponent and constant $\zeta(3)$ quoted in PL5.
