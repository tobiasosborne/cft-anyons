# Reconstructing a fusion category from a critical chain

*18 December 2026. PR1 (§§1–5) and the open conjecture PR0 (§6), by GPT-6.3 Astra. [Review](../reviews/reconstruction/principle-review.md) · [Cross-check](../reviews/reconstruction/cross-check.md) · [Proof guide](README.md).*

**The question.** Can we give tests on an ordinary finite-range Hamiltonian that force a physical conformal field theory and allow the original fusion category to be recovered from two specified families of local operations?

**The central idea.** The object to reconstruct is an inclusion of two nets. One net remembers the centre, including transport and exchange. The larger one allows a local operator to read the incoming path height. Which of the first net's charges occur in the larger vacuum, and how the corresponding fields multiply, distinguish the original fusion category within its Morita class.

The decisive experiment is to test whether an event invisible in the vacuum can retain finite-energy weight on a proper arc. This can be expressed by a single mixed trace on that arc. For a useful class of bonds that admit reflection, the test reduces further to comparing the unit vacuum and one thermal state on windows of vanishing angular size. Two cylinder ratios and one energy response then complete the criterion. All measurements use the actual ring Hamiltonian. No target CFT, clock, list of target energies or numerical search appears in these hypotheses.

**Scope.** The implication applies to every unitary fusion category. Existence of a passing fixed interaction for every input is the conjecture in §6. The distinction matters even for finite groups. A proof that a category acts on a lattice does not fix a critical ground state. The Hilbert-space, adjoint and positivity requirements are essential. A literal extension with faithful unitary recovery of nonunitarisable categories is impossible. The Yang–Lee category is one example without a unitary structure, as noted in [Reutter, introduction, p. 1](https://arxiv.org/pdf/1906.09710#page=1).

## 1. The underlying data

Let $\mathcal C$ be a finite unitary fusion category with the standard spherical conventions of [A1 §1](../annulus-lattice.md). Choose a fixed object $Y$ containing the tensor unit and generating $\mathcal C$. A fixed block of strands may serve as a cell. The forgetful functor $F:Z(\mathcal C)\to\mathcal C$ supplies a half-braiding for a puncture. No braiding of $\mathcal C$ or central lift of the site is assumed. Use every simple central label $p$ once, including the unit $1$. Set
$$
 K_{p,n}=\operatorname{Hom}(Fp,Y^n),\quad K_n=\bigoplus_p K_{p,n},
 \quad\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2 .
$$
Choose a Hermitian word $h\in\operatorname{End}(Y^k)$, with $k$ fixed. Use its one-cell translates $h_j$ including the seam bend of A1–A2, and the same interaction in all labels. Use an unbounded size schedule. Put
$$
 S_n=\sum_{j=0}^{n-1}h_j,\quad e_n=\min\operatorname{spec} S_n|_{K_{1,n}},
 \quad D_n=n(S_n-e_n1),\qquad
 E_{m,n}=n\left(\sum_j e^{2\pi i m j/n}h_j-\delta_{m,0}e_n1\right).
$$
Thus $E_{0,n}=D_n$. Denote the unit ground by $\Omega_n$. The normalised Hamiltonian will be $H_n=D_n/v$ for **one** speed $v>0$ in the frequency convention below. In the $D_n$ units, $v$ is frequency per harmonic. In turns per unit of that time the speed is $v/(2\pi)$. Energies, gaps and heat estimates without a speed factor refer to $D_n$. For $J$ a proper arc of the spatial circle of circumference one, $\mathcal A_n(J)$ acts by **all** categorical endomorphisms of its word, jointly on the punctures. Its finite matrix blocks carry ordinary traces when states are restricted. Use intervals with nonempty interior and positive-length complement.

The second system is the familiar closed path ring
$$
 K_n^{\rm cl}=\bigoplus_{a\in\operatorname{Irr}\mathcal C}
                      \operatorname{Hom}(a,aY^n)
       \simeq\bigoplus_p K_{p,n}\otimes\operatorname{Hom}(1,Fp).
$$
Use [L3 §2](../tube-paths.md) for the unitary identification. An interval with word $X$ can now use a matrix in $\operatorname{End}(aX)$ for each incoming height $a$, fixing both endpoint heights. The Hamiltonian remains the cyclic sum of the **same words**. There is no auxiliary record of a charge. These height measurements use the regular module. This microscopic choice specifies the representative in the Morita class. The dynamics must let that information survive. Neither the energy spectrum alone nor the neutral net alone selects the representative.

## 2. A criterion for any unitary input

**Inputs.** In §1 impose the following estimates.

1. **Spectral control.** Eventually $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ on $K_n$, for a fixed $g>0$. There are $C,p_0>0$ with $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le C s^{-p_0}$ for $0<s\le1$. For a set of simple tensor generators of $Z(\mathcal C)$, the lowest energies in those punctures stay bounded above. In the case of a trivial centre require a bounded second energy on the unit sector.
2. **Local preparation.** At one fixed $b>0$, let $R_{n,J}$ be the density of the restriction of $e^{-bD_n}/\operatorname{Tr}e^{-bD_n}$ to $\mathcal A_n(J)$ and $S_{n,J}$ that of the restricted unit ground. Require
$$
 \lim_{\epsilon\downarrow0}\liminf_{n\to\infty}
      \operatorname{Tr}\!\left(R_{n,J}^{\,1-\epsilon} S_{n,J}^{\,\epsilon}\right)=1
                               \quad\text{for every fixed proper }J .   \tag{I}
$$
   The order is size first. The powers are taken **after restriction**. This compares the two states in one direction. It does not assert equality of their local expectations.
3. **Energy regularity.** With $P_n(K)=1_{[0,K]}(D_n)$,
$$
          \|P_n(K)E_{m,n}P_n(K)\|\le C'(1+K+|m|)^2
                  \qquad(K\ge1,\ m\in\mathbb Z) .                    \tag{II}
$$
   Use one constant for all sufficiently large $n$, all $K,m$ and all labels. No estimate on the norm of the full unfiltered energy output is made.
4. **Propagation at one speed.** For some fixed $a,t,v>0$ require, at each fixed $m\ne0$,
$$
  \|(e^{-tD_n}-e^{-tv|m|})e^{-aD_n}E_{m,n}\Omega_n\|\to0,\qquad
           \|e^{-aD_n} E_{\pm1,n}\Omega_n\|\to0.                     \tag{III}
$$
   These use **only the unit ground**. Section 3 gives one equivalent measurement using two profiles.

**Conditional reconstruction theorem.** Every sequence of allowed sizes tending to infinity has a common subsequence with the following conclusions.

- The positive-time heats converge in trace norm in ordered comparisons. The physical spaces retain every puncture. Each open arc can prepare a dense set in each space from the vacuum using the appropriate endpoint. Bounded representatives of local operations can be chosen with full output convergence on all physical inputs, also for adjoints and fixed products with bounded physical times. The algebras are the actual inner limits of the lattice algebras. The physical Hamiltonian is the limit in the heat and real-time sense of $D_n/v$.
- Write $A$ for the neutral word net in its unit representation and $B$ for the closed height net. Both are conformal vacuum nets on the cylinder. Their two ray central charges are shared between the two nets. At least one is positive. Equality of the two ray charges follows, for instance, if a finite symmetry exchanges the second harmonics and preserves $D_n$.
- With $\pi$ the common representation on the closed vacuum, the inclusion is irreducible on intervals. For two disjoint intervals with positive separation, and the complementary two gaps, their two-interval indices satisfy
$$
       [ B(I):\pi A(I)]=\mathcal D,\qquad
          \mu_A=\mathcal D^2,\qquad \mu_B=1 .
$$
   In the indicated exchange convention the finite-statistical-dimension DHR category of $A$ on the line and on the Minkowski patch is braided equivalent to $Z(\mathcal C)$. These punctures exhaust the irreducible localised sectors. There is no corresponding assertion for a single chiral factor.
- The **oriented inclusion** $\pi A\subset B$ determines the original $\mathcal C$ up to monoidal equivalence. A second construction uses physical line defects on the same spaces, with their prescribed seam multiplicities. The seams give the irreducible representations of the cut height net in the class whose restrictions to the word net are direct sums of the specified localised sectors. Their finite sums fuse by composition of one-sided endomorphisms, with the original tensor order on assigning the dual seam to an object.

**⟨1⟩1.** There is one common ordered comparison with the physical preparation, locality, fusion-support and strong-product assertions.

**Proof.** By [M1–M2](overlap.md), (I) is equivalent to the local domination test (V) at $b$. Its thermal bound is given by input 1. Apply [V1–V5](vacuum.md), with the fixed word interaction providing the propagation bounds. Use the full unit-sector operator in V4 step 5. If only its vacuum output is known, separation applied to the neutral square gives uniqueness. The common spectral gap includes every nonunit label. V5 gives the full simple list and infinite physical spaces, including by its step 3 in the trivial-centre case. Use the heat tail estimate of V4 at half of each desired positive time. All further selections preserve the inner algebras by [L83.3 (5)](../local-time-limit.md). The estimates use the whole output norm on fixed physical vectors. They allow different bounded representatives for different operations.

**⟨1⟩2.** The stresses exist and give the stated physical time on the entire joint space.

**Proof.** Divide $E_{m,n}$ and $D_n$ by $v$ and use the fixed positive times $av,tv$ in [Q1–Q4](wave.md). The compressed bounds change by fixed constants. Step 1 gives the separating vacuum for the joint algebras, in the sense that any joint local operator annihilating the unit ground is zero. Q1 transports the wave law to the whole energy span. Q2–Q3 make the potentially variable leading coefficient in the chiral brackets scalar. Q4 integrates the stresses with the common finite-energy core and original time. The central-charge measurement is in §3. These steps do not require exact current conservation, a prior spectrum of primary fields, or a bound $c<1$.

**⟨1⟩3.** The two net and index assertions hold.

**Proof.** Use the interval and separated-product results [P1–P3](separation.md) with ordered eigenvectors. Dimension is at most exponential by the fixed fusion matrix. The heat bound is retained with the fixed seam multiplicities. Apply [G1–G3](puncture.md) for strong additivity of the neutral net, and [C1–C3](height.md) for the actual height fields and their geometric action. Then P4 gives the complementary commutant equality. Use the full joint gap of input 1 throughout. The factor property for C3 is supplied by [D1 step 4](inclusion.md) independently of the index. D2–D3 identify all bounded arrows, the indices and the localised sectors, using their standard index and complete-rationality inputs. In particular D3 steps 4–5 require the modular reflection of L76 §2 and the line theorems of Kawahigashi, Longo and Müger to conclude exhaustion.

**⟨1⟩QED.** The local multiplicity product is [C1 (4)](height.md). Apply [D4–D5](inclusion.md) for the algebra and the oriented right-module construction. For the physical defects use [S-A through S-D](seams.md), including the explicit restrictions on the representation class. The same chosen endpoints implement the neutral endomorphisms and their one-sided extensions. Steps 1–3 give the other assertions.

## 3. One positive-time comparison

**Inputs.** Use §1 with (II), $D_n\ge0$, simple translation-invariant ground line and fixed positive $a,t,v$. For $0<r<1$ let
$$
 P_r(x)=\sum_{m\in\mathbb Z} r^{|m|}e^{2\pi i mx}
              =\frac{1-r^2}{1-2r\cos(2\pi x)+r^2},
 \qquad
 G_{r,t,v}=P_{r e^{-tv}}+2r(e^{tv}-e^{-tv})\cos(2\pi x) .
$$
Write $E_n(f)=\sum_m\widehat f_m E_{m,n}$. In the second profile the first harmonic has been sent backwards. Positive energy then forces its vacuum output to vanish. One can choose $r$ small enough to make both profiles positive.

**Output.** Condition (III) is equivalent to the vanishing of the following single squared norm for any one fixed $0<r<1$:
$$
 \boxed{\left\|e^{-(a+t)D_n}E_n(P_r)\Omega_n
             -e^{-aD_n} E_n(G_{r,t,v})\Omega_n\right\|^2\longrightarrow0}                                                                    \tag{P}
$$
In the theorem of §2 the speed is unique if it exists. Along its common extraction
$$
          c_\sigma=\frac{2e^{4av}}{v^2}
                      \lim_n\|e^{-aD_n}E_{-2\sigma,n}\Omega_n\|^2 .
                                                                    \tag{7}
$$

**⟨1⟩1.** The norm of the tail after truncation to $|m|\le L$ in the difference in (P) is bounded by $C_{a,t,v}\sum_{|m|>L}r^{|m|}(2+|m|)^2$ for $L\ge1$.

**Proof.** For each output band $[j,j+1)$, (II) bounds the undamped norm there by $C'(2+j+|m|)^2$. Sum with $e^{-aj}$, then the two profile coefficients. All alias modes are included in this estimate.

**⟨1⟩2.** The summands within any fixed truncation are mutually orthogonal eventually.

**Proof.** Under the unit shift the mode vectors have the ground character times distinct $n$th-root phases for $n>2L$. The heat factors commute with the shift. The ground-subtracted constant mode kills the vacuum.

**⟨1⟩3.** Equivalence holds.

**Proof.** For $|m|\ge2$ the summand is exactly $r^{|m|}$ times the first test vector of (III). For $|m|=1$ the multiplier on the damped output is $r(e^{-tD_n}-e^{tv})$, bounded and bounded below in modulus by $r(e^{tv}-1)>0$. Thus the two first-mode tests are equivalent to vanishing of these two summands. Step 1 gives sufficiency by truncation. For necessity bound any fixed summand by the norm of the finite sum by step 2, then by the original norm plus the tail of step 1. Take the upper limit in size and then $L\to\infty$.

**⟨1⟩4.** Formula (7) holds.

**Proof.** On each fixed mode the same band estimate as step 1 gives uniform summable heat tails. Thus entry convergence in Q1 gives full norm convergence of each damped vector to $v e^{-a v|m|} E_m^{\rm phys}\Omega$, where $E_m^{\rm phys}$ is the limit for $E_{m,n}/v$. Use Q4 at $|m|=2$. This supplies the damped-weight argument of [the stress review, R4](../reviews/reconstruction/wave-review.md) in the present normalisation. A unitary or antiunitary preserving the energy and exchanging the two modes up to phases preserves the unique vacuum line and makes the two norms equal.

**⟨1⟩QED.** If (III) holds at two different speeds, subtract the two multipliers at any fixed $|m|\ge2$. If the time pairs differ, use the norm convergence on the extraction of step 4 and its band cutoff proof at both pairs. At least one second-harmonic damped vector has nonzero limiting norm by Q4. Its limiting energy cannot be two different numbers. Steps 1–4 give the other conclusions.

## 4. A shorter criterion when a bond can be turned

**Inputs.** Suppose $\mathcal D>1$ and take the symmetrically self-dual strand $u$ of [T-A](pressure.md) with $Y=u u$ generating $\mathcal C$. Take Hermitian heat-generating bonds $A_0,B_0\in\operatorname{End}(u u)$, with rightward turn $S$, such that $S(A_0)\ge0$ annihilates the cup and $S(B_0)$ is Hermitian. Use $A_0$ inside each cell and $B_0$ across cells. In §1 take
$$
 h_j=-B_{0,j}-\tfrac12(A_{0,j}+A_{0,j+1}),\quad
 F_z(n,T)=\operatorname{Tr}_{K_{z,n}}e^{-T S_n},\quad
 W(n,T)=\sum_z d_z F_z(n,T).
$$
Use every sufficiently large even $n$, including the auxiliary rings of $20n$ cells. A sparse schedule is insufficient for this argument. Exact finite interval duality on the unit puncture uses all the word measurements of §1. Then $e_n=-\Lambda_n$ with $\Lambda_n$ the top in T-A. Impose just the following tests in addition to the stated finite conditions.

- Two cylinder ratios obey
$$
 \liminf_n\frac{W(n,2b_+ n)}{W(n,b_+ n)^2}>\frac12,\qquad
 \liminf_n\frac{F_1(2n,b_- n)}{\mathcal D F_1(n,b_- n)^2}>\frac12
$$
for some fixed $b_+,b_->0$. The second comparison keeps the microscopic time unchanged while doubling length.
- In the unit puncture at one fixed $b>0$, the restrictions of the normalised $e^{-bD_n}$ and the ground state to any word segment of $o(n)$ cells approach one another in norm, uniformly over measurements. This is (S) of [W3](windows.md).
- The single vacuum comparison (P) holds for some fixed $a,t,v>0$ and $0<r<1$.

**Equivalent thermal test.** By [B1](shared.md), under the reflection assumptions and both cylinder ratios one may replace the second bullet with the following experiment. Fix just two separated arcs of positive length. In the unit thermal state at any one fixed $b>0$, there must be no sequence, even along a subsequence, of two binary measurements on those respective arcs which agree with probability tending to one while the probability of one outcome stays bounded away from zero and one. The binary measurements can use the entire local matrix algebra. This version needs no direct comparison with the ground state for the local test. In fact [B2](antipode.md) shows that the same projection and its exact half-turn suffice.

**Output.** The conclusions of §2 follow. Only the two weighted traces in the first ratio require information from beyond the unit puncture in this version. All the remaining thermal traces, small-window probabilities and energy measurements can be evaluated in the unit sector.

**⟨1⟩1.** The two ratios give input 1 of §2, including a common positive lower gap, bounded lowest energy in every charge and heat growth with exponent one.

**Proof.** Apply [T-A through T-C](pressure.md). Even powers suffice in the rotated direction. The first ratio isolates one ground uniformly, while the second forces a positive weight in every puncture through the unit column of the inverse turn. No separate energy reference is allowed.

**⟨1⟩2.** The local test gives (I).

**Proof.** By [W1–W3](windows.md), reflection and the pressure comparison transfer null actions from the long unit ring to all sectors of the shorter ring. A stationary projection then lifts by its order interval. A missed sector would give a projection detectable on arbitrarily small angular windows in the unit copy. This contradicts (S). Apply M2. Only the sufficient direction of W3 enters.

**⟨1⟩QED.** T-B gives (II), with the subtraction sign fixed above. Apply §3 for (III) and then §2. For the first ratio one may equivalently use the turned unit trace of T-A step 2 with the factor $\mathcal D$ specified there. Neither the finite turn nor a nonzero winding probability establishes the two strict lower limits.

## 5. All sizes and examples

**Additional input.** For a full-schedule result, assume [J1–J3, condition (C)](comparison.md). In short, record the compact sets of joint tables
$$
      \big\langle e^{-aH_n}B_i\Omega_n,\,
               T_j e^{-aH_n} B_k\Omega_n\big\rangle .
$$
Here $B_i,B_k$ are contractive endpoint columns including the identity. For charge $p$ use the coupon bound $\sqrt{d_p}$ as well as the unit-input bound one, in the same fixed coordinates on every recut, as in J §1. The middle entries include the identity, the label projections and all channels of the chosen endpoints on other incoming labels. Retain the same choice at repeated appearances. Require these compact sets to be Hausdorff Cauchy for each finite list of supports and labels. Use one fixed $a>0$, a cofinal basis of intervals in each specified chart, and compatible recuts all expressed in the original stage coordinates.

**Output.** One can compare the entire size schedule with one physical inclusion, with all labelled charged operations, adjoints, fixed products and physical time, in the sense of J2. If also marking the damped energy modes as explained below one gets the same stress identification and central charges on that schedule.

**⟨1⟩1.** The hypotheses of J2 hold.

**Proof.** By §2 and D1 step 1 every simple limiting space has infinite dimension, including in the trivial-centre case by the second energy assumption. For any heat time $s>0$ the trace tails are controlled at $\min(s/2,1)$, using input 1 in the rescaled units. Unitary endpoints on the unit input, multiplied on the right by neutral local unitaries, give a total span of norm-saturating columns by V4–V5. All charts use a cofinal list of marked supports, so J2 applies. A family initially given on another extraction is transported by the identifying unitary of J1 first.

**⟨1⟩2.** One may append the bounded operators $e^{-aH_n}(E_{m,n}/v)e^{-aH_n}$, $m$ fixed, as additional prescribed middle entries in the tables for countably many $m$, requiring the same Cauchy condition on each finite sublist.

**Proof.** Between incoming and outgoing unit energy bands $i,j$ the norm of the corresponding damped block is bounded by $C_v e^{-a(i+j)}(2+i+j+|m|)^2$ by (II). This gives a uniform summable tail for the block expansion. The ordered finite blocks therefore converge in norm to their limit entries on each Q1 selection. The matching argument of J1 steps 1–4 includes these extra fixed operators because they occur between the same total lists. J2 steps 3–4 apply to the augmented data by adjoining their bounded weak balls. Convergence of such an entry on fixed limiting energies identifies the undamped mode entry by dividing by the two strictly positive heat eigenvalues. The changes of basis preserve the limiting energies. Equivalently first take limits of the damped modes on each selection, then identify the resulting undamped entries.

**⟨1⟩QED.** Step 1 and J2 give the unaugmented assertion. With step 2 the entries in Q1 agree on every fixed energy basis after the comparison. The formulas of Q2 and Q4 determine both stresses on the common finite-energy core from them. Formula (7) or the brackets determine the charges. This does not claim that microscopic rotations converge for every rounding of an angle.

**Existing nontrivial case.** For the uniform cups in the range $1<d<2$ of [R63](../uniform-conformal.md), the conclusions of §2 on joint subsequences follow under the recorded inputs, independently of any proposed full-sequence comparison or proposed chiral branching rule. Use [A48.2](../charged-heat.md) for the spectrum, [A85.2 step 1](../vacuum-exhaustion.md) and M2 for (I), [R38.2 (2)](../cup-energy-inequality.md) with the alias clarification at the end of the stress note Q for (II), and R63.1 for (III) with $v=1/\lambda_0$. In particular the ordinary half-$E_8$ resolution has $Y=1\oplus x$, $18$ central labels and ray charge $144/145$. It uses the even category for the word operations. The height ring retains the multiplicities of the induced unit. For the proof of the stress identity at these inputs one may use R63 directly, including its [external assumptions](../reviews/uniform-conformal.md) and [rate comparison](../reviews/diagram-rate.md).

**The physical height theories.** Under those inputs [K1–K3](minimal.md) identify the closed height net for Fibonacci as diagonal tricritical Ising and for half-$E_8$ as the exceptional $(A_{28},E_8)$ local conformal net. This comparison works on the whole size sequence for the height algebras and time. It does not align the marked word subnet or individually labelled charge fields across sizes. The exceptional case uses the total dimensions of just two punctures to eliminate its competitors.

**A discriminating control.** [F-A](families.md) takes $r$ ordinary Fibonacci layers. Matching their speeds gives $c_+=c_-=7r/10$, despite a generating strand dimension $\varphi^r$ unbounded in $r$. Changing just one speed when $r>1$ preserves the two purity tests and the small-window test, but (P) fails for every common speed. This rules out a general inference of a single physical light cone from charged survival and locality alone.

**A second control.** [X1](coexistence.md) passes both cylinder ratios and the entire positive-time vacuum response. Yet one extra bounded-energy state is orthogonal to every local preparation from the vacuum on a fixed proper arc. A single cell detects the obstruction in the window test.

**Changing the heights.** [F-B–C](families.md) transports the result over a supplied unitary Morita context with its compatible central crossings. The neutral word problem is shared. Different height choices recover the appropriate dual fusion category by their field multiplications. This is a result on rings with seams and does not determine critical boundary terms on open strips.

## 6. The direct reconstruction conjecture

**PR0. Conjecture, open.** For every nontrivial unitary fusion category there is a generating site $Y$ containing the unit, a fixed finite interaction range $k$ and one Hermitian translation-invariant word density $h$ such that the four conditions of §2 hold on all sufficiently large multiples of a fixed integer. They can be chosen from the finite categorical data, without prescribing a continuum Hamiltonian. The first test is the stronger version with a multiplicity-free $Y$. The additional assertion of convergence in (C) is a separate conjecture. For the trivial category a nontrivial theory requires some site multiplicity. For a general modular category the identification with a centre remains extra data.

A more restrictive route is the alternating interaction in §4. Its two ratios isolate a dominant term in both readings. The compressed bound (II) comes from a finite inequality on nonuniform positive couplings. It is the behaviour of **all quantum effects in a short window** that remains to be controlled. Testing classical height probabilities alone can miss their off-diagonal matrix elements.

One analytic route to the [half-turn test](antipode.md) under the hypotheses of §4 is the following uniform estimate
$$
 \left\|\omega_{n,b}|_J-\omega_{n,\infty}|_J\right\|
             \le C_b\,\epsilon_b\!\left((|J|+1)/n\right),
      \qquad \epsilon_b(x)\longrightarrow0\quad(x\downarrow0)
$$
on the unit word algebra of an interval, in a family beyond ordinary cups. Here $|J|$ counts cells, $b>0$ is fixed, and the norm is the functional norm on the entire operator ball. A positive power is welcome, but not necessary. The mechanism behind [A83](../height-shielding.md) and [A84](../height-vacuum.md) is shielding of the two ends of a slit in the imaginary-time sum, followed by passing from conditional probabilities to the vector of their square roots. The latter step explains the control of off-diagonal effects. The extremal-height step uses a special order on a path graph. An appropriate replacement for general data would be a contraction estimate on conditional boundary states across successive annuli. This is a suggested direction, not an asserted contraction.

**A decisive failure.** If the two ratios pass but some uniformly bounded effects on $o(n)$ cells distinguish vacuum and heat with an advantage bounded below, the local preparation requirement fails by W3. If the two ratios and the small-window test pass but the positive-time response splits between two speeds, the existence of the charged theory on those spaces is still distinct from conformal covariance with the actual time. The scalar propagation test is designed to make that failure detectable.

**Limits.** The theorem does not prove a bond choice exists for arbitrary inputs, let alone give an algorithm for choosing it. It also does not specify exact unital finite-algebra embeddings at successive sizes, convergence in the entire kinematic tower, or unsmeared products of a preassigned sequence of bare microscopic fields. A physical preparation is generally a bounded operator with a success amplitude. Unit success probability for arbitrary target states would conflict with exterior locality.
