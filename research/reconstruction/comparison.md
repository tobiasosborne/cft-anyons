# Can vacuum measurements at one time separation compare every lattice size?

*18 December 2026. PR17 (J1–J3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/comparison-review.md) · [Proof guide](README.md).*

Even if every extracted theory is a CFT with the desired category, two such theories might be inequivalent. A comparison should detect products and their relative phases, without fixing continuum coordinates. Here is a sufficient test using only scalar vacuum data. The price is uniformity over simultaneous choices of operations. This is a different condition from convergence of the heat spectrum.

## 1. The data

Take the fixed word rings, conventions and analytic hypotheses of [D1](inclusion.md) on a size sequence. The local stress inputs there need only hold after further selection from each subsequence. In particular one can impose [Q1–Q4](wave.md) at finite size to get them. Work on one copy of each puncture, $\mathcal K_N=\bigoplus_q K_{q,N}$, write $D_N$ for its physical Hamiltonian and $\Omega_N$ for its unit ground. Use $P_{q,N}$ for the coordinate projections, and $G_N=e^{-aD_N}$ for one fixed $a>0$.

Use countably many proper arcs $I$ with rational endpoints in turns, on charts with a fixed cut for each, enough to exhaust all open arcs. Use the same lifted chart convention at all stages. One can include every rational choice of cut and a countable basis in any additional prescribed chart. In a finite list repetitions are allowed. Each tag $(I,p)$ allows a local coupon $t:Fp X\to X$ on the cells of $I$, of norm at most $\sqrt{d_p}$, subject to $\|B_p(t)\|\le1$ with $B_p=T_1^p$ from [V3](vacuum.md). Keep the whole tuple
$$
          \big(T^p_{q,v}(t)=K(v)T_q^p(t)\big)_{q,w,v:w\to pq},
$$
using fixed central isometries in each fusion space. Include the canonical coordinate on the unit input, written $B_i$ for the choice at tag $i$. View rectangular maps as operators on the direct sum via zero extension. For $p=1$ the tuple is the action of a neutral word on each label. Each component of a tuple is bounded by $d_p$ by [A70.1](../charged-spectators.md). The bound on $B_i$ itself is one.

Record the following finite table for each simultaneous choice of the tuples. Put $B_0=1$, and let $A$ run through $1$, the $P_{q,N}$, and every component of every chosen tuple. Record for all $i,k$, including zero,
$$
            \langle G_N B_i\Omega_N,\ A G_N B_k\Omega_N\rangle .       \tag{1}
$$
This uses at most three insertions with the same two positive-time gaps. In particular the row of entries with $A=1$ is the Gram matrix. The set of all tables for a fixed list $\ell$ is a compact subset $\mathcal T_N(\ell)$ of a fixed finite-dimensional complex box.

**Test (C).** For every finite list $\ell$, $\mathcal T_N(\ell)$ is Cauchy in Hausdorff distance. Equivalently, for each fixed polynomial with rational coefficients in the real and imaginary entries, its maximum on the set has a unique limit. For the latter reading, it suffices to use the negatives of squared distances to rational points of the box. This test is about compact sets of joint data, not separate ranges of their entries.

## 2. Why triples suffice

**Inputs.** An abstract comparison consists of a separable Hilbert space $\mathcal H$, a positive self-adjoint energy $D$ with $G=e^{-aD}$ injective trace class, a fixed unit vector $\Omega$ at zero, specified bounded projections $P_q$, and a countable collection of compact sets of bounded operator tuples, in the weak operator topology. Each tag includes a specified contraction component $B$. Suppose the vectors $B\Omega$ with $\|B\Omega\|=1$, across the tags, together with $\Omega$, have total linear span. Assume $D$ commutes spectrally with the projections. Use (1) with these data. Equivalence means conjugacy by one unitary preserving all the indicated structures and carrying every tuple set onto its counterpart. A tuple set is labelled by its tag, not by an individual member.

**Output J1.** If the compact table sets agree for every finite list in two such comparisons then the comparisons are equivalent.

**⟨1⟩1.** Choose a countable dense list in each tuple set of the first comparison, enlarged to include a countable choice of norm-saturating columns with total vacuum span. There are tuples in the second comparison giving the same entries for this entire countable choice.

**Proof.** The bounded weak balls are compact metrizable on separable spaces. Every condition in (1) is continuous on their finite products because fixed compact $G$ takes weakly convergent bounded vectors to norm-convergent vectors. Products of the compact tag sets of the second comparison thus have the finite intersection property for the desired equalities by the input. Take a point in the intersection. Totality can be tested with a countable list by separability.

**⟨1⟩2.** There is an isometry $J:\mathcal H\to\mathcal H'$ with $J\Omega=\Omega'$,
$$
 JG B_i\Omega=G'B'_i\Omega',\qquad J^*A'J=A
$$
for each corresponding entry, including the fixed projections.

**Proof.** The unprimed heated vectors are total since the unheated ones are total, $G$ is bounded, self-adjoint and injective. The Gram equality defines the isometry. The zero column gives the vacuum. All the remaining matrix entries on this total set give compression.

**⟨1⟩3.** $G'J=JG$.

**Proof.** For a chosen saturated column, $J^*B'_i\Omega'=B_i\Omega$ has norm one. The primed column is contractive, so it has no component normal to the range of $J$ on that vector. Consequently $B'_i\Omega'=JB_i\Omega$. Combine with step 2 and extend by the assumed totality.

**⟨1⟩4.** $J$ is unitary.

**Proof.** Step 3 gives $\operatorname{Tr}G\le\operatorname{Tr}G'$. Interchange the two comparisons to obtain the reverse inequality. The trace on the orthogonal complement of the range is zero. Positivity and injectivity of $G'$ make this complement zero. Spectral calculus for the positive exponential then intertwines $D,D'$.

**⟨1⟩5.** The conjugation in step 4 sends every tuple set into its counterpart. In fact the images equal their counterparts.

> **⟨2⟩1.** The inclusions hold and there are reverse inclusions by a second unitary $K$.
>
> **Proof.** Step 2 and surjectivity give equality on the matched tuples. Pass to closures of the dense lists by weak continuity of conjugation. Interchange the two comparisons.
>
> **⟨2⟩2.** On the first comparison $KJ$ carries each tuple set onto itself.
>
> **Proof.** It commutes with the compact injective $G$, so it is in a countable product of finite-dimensional unitary groups. Positive powers have a subsequence converging strongly with adjoints. Choose its exponents with successive differences tending to infinity. Powers at those differences tend to the identity, so powers one less tend to the inverse. Each nonnegative power preserves inclusion of each compact set by ⟨2⟩1, and so does the inverse by weak closedness. This proves equality.
>
> **⟨2⟩QED.** The two nested inclusions for $KJ$ have equal ends. Undo $K$.

**⟨1⟩QED.** Steps 2–5 give one unitary for all the tuple sets, the projections, the vacuum and the actual time. The middle insertion in (1) was essential for the compression in step 2. No dimension bound on degenerate levels other than finite multiplicity has been assumed.

## 3. Application to the physical family

**Inputs.** Use §1 and condition (C), with one common tensor basis and label convention along the sequence. Use [V4–V5](vacuum.md) and [C1–C3](height.md). The individual $N$ here may be the lengths of any specified cofinal schedule.

**Output J2.** A single sequence of label-preserving isometries into the joint physical Hilbert space can be chosen, sending the vacuum to the same vector, with these properties on the entire schedule.

- The positive-time heat converges in trace norm at every positive time. The actual real times converge strongly with adjoints, uniformly on bounded time intervals.
- The compact marked tuple sets converge in the weak operator topology as sets. The corresponding weak inner algebras and the algebras implemented with adjoints on physical inputs agree, both for the words and for the heights.
- Every simultaneous charged family obtained on a selected extraction with fixed compact support inside a chart can be implemented with adjoints on that schedule inside any slightly enlarged open arc in that chart. Fixed composable products, including at real times, converge on physical vectors. The closed path comparison is the same one with the fixed multiplicity factors.

This concerns comparison with the physical net. Exact homomorphisms from one whole finite algebra to the next, circuit complexity and convergence of arbitrarily rounded bare rotations are separate assertions.

**⟨1⟩1.** Every subsequence has a further selection with ordered energies converging, a physical comparison as in §2 and compact tuple sets converging in the bounded weak balls.

> **⟨2⟩1.** On each label use an infinite coordinate space with vacuum first on the unit label. The finite eigenbases embed as initial segments. Pad energies by infinity and operators by zero.
>
> **Proof.** The diagonal selection of V4 gives all ordered limits and D1 step 1 gives infinitely many finite limiting coordinates on every label, using V5 step 3 also for the trivial-centre case. Hence each fixed coordinate eventually belongs to the stage and has a finite limiting energy. The heat bound gives trace-norm convergence of the diagonal heats at all positive times by V4 step 1 using the bound at $\min(t/2,1)$ for desired time $t>0$. At each fixed coordinate exponentiation at real times is uniform on compact time sets. Approximate a general vector by a finite list.
>
> **⟨2⟩2.** Take simultaneous Hausdorff limits of the tuple sets for all tags on a further subsequence.
>
> **Proof.** Finite products of bounded weak balls are compact metrizable. Compact subsets have convergent subsequences for the induced Hausdorff metric by extracting the distance functions on finite nets, as in [L83.3 step 2](../local-time-limit.md). Use a countable diagonal. Make also the selections for V4, the closed-path comparison and the assumed stress identification. Conjugate coupon coordinates are fixed linear functions of adjoints up to the rotated-vertex constants of A70.1, so convergence of all the indicated coordinates suffices.
>
> **⟨2⟩QED.** The sets of tables on the selection converge to the compact sets (1) of these limiting tuples. Indeed the endpoint columns converge weakly on the vacuum, and multiplication by the norm-converging compact heats gives norm convergence of the two test vectors. The middle operators are uniformly bounded. Every limiting tuple choice is approximated simultaneously along the selection by Hausdorff convergence, and conversely every sequence of choices has a convergent subsequence. These give both Hausdorff inclusions.

**⟨1⟩2.** The limiting comparisons have the norm-saturation totality of J1.

> **⟨2⟩1.** A unitary endpoint localised strictly inside a tag can occur as its limiting unit column. This includes the products of that unitary on the right by neutral local unitaries in a still smaller arc.
>
> **Proof.** Use V5 step 4 and exterior intertwining. In the proof of V4 step 3 choose the representative in the finite commutant contractive by the functional calculus truncation of [G3 step 1](puncture.md). Its rectangular block is contractive. [A54.2](../arc-fields.md) then gives the bound $\sqrt{d_p}$ on a coupon. Its unit action is the prescribed one. Take compact cluster coordinates for its other channels. For the right products, the same exterior intertwining holds with the support enlarged to contain both choices. On the unit label one uses ordinary local unitaries. Padding and recutting preserve both norms.
>
> **⟨2⟩QED.** Choose one such unitary $U_p$ for each label. The neutral arc is cyclic on $H_1$ by V4. The linear span of its unitaries contains the whole algebra, by splitting self-adjoint contractions into averages of unitaries. Thus the vectors $U_p V\Omega$ for local neutral unitaries $V$ are total on $H_p$. Each has norm one.

**⟨1⟩3.** Every limiting comparison lies on a single compact unitary orbit of the marked data in ordered coordinates.

**Proof.** The common table limits from (C) identify any two by J1 and steps 1–2. In particular the ordered energy lists coincide since the identifying unitary preserves labels. Therefore the lists converge on the full schedule, by the subsequence criterion. In these coordinates the identifying group lies in the product of unitary groups within fixed label and energy blocks, fixing the vacuum. Use the entire such product, compact for strong convergence with adjoints by finite multiplicities. Conjugation on bounded weak balls is jointly continuous for this group topology. Thus the orbit of one countable list of compact sets is compact.

**⟨1⟩4.** Applying one change of comparison per size makes the tuple sets converge to a single reference list.

**Proof.** In a bounded summably weighted product of the Hausdorff metrics, minimise the distance to the chosen reference over the compact group of step 3. The minima tend to zero. Otherwise a subsequence with a fixed positive lower bound has a further selection from steps 1–3, and one fixed group element then brings that selection to the reference, a contradiction. Use the chosen unitaries after the original isometries. These preserve the limiting heat and real times. The trace-norm estimate is unchanged by conjugation. For the strong assertion, first work on finitely many complete limiting energy blocks and then approximate, since the group preserves those blocks.

**⟨1⟩5.** The full-schedule assertions on the operations hold.

> **⟨2⟩1.** The inner algebras are the ones on the chosen extraction.
>
> **Proof.** For neutral words the tag $p=1$ is the entire joint word ball, its diagonal coordinates retained together. V4 step 5, substeps 1–2, now needs no further selection since all compact sets already converge. In particular all weak inner generators admit strong implementations with adjoints in any slightly larger region. Conversely every weak inner limit belongs to the same inner algebra by equality of the compact sets. For heights use the finite sum C1 (2), its uniform inverse bound and both directions of C2 steps 2–3. Increase coupon bounds by a fixed scalar where necessary. A finite list of such rescaled tuples can be realised together since each member is approximated at every sufficiently large size.
>
> **⟨2⟩2.** Every specified compactly supported family can be implemented simultaneously on all incoming labels.
>
> **Proof.** Use the identification from J1 for a family first given on another extraction. Enclose its given supports inside a cofinal basis tag of the same chart, recutting in the original stage coordinates. A bounded family can be scaled into the two norm bounds by a constant depending on that family. Its tuples therefore belong to the limiting compact set. Approximate them weakly along the full schedule by step 4. Use V4 step 5, substep 2, on this full sequence, with the original common physical heat comparison and an arbitrarily small extra collar. This gives strong convergence on physical inputs including adjoints. Restore the original constant.
>
> **⟨2⟩QED.** Products with real times now follow by [L60 §2](../thermal-probes.md). For closed paths amplify the isometries by the multiplicity identities and use the exact finite decomposition [L3 §2](../tube-paths.md).

**⟨1⟩QED.** Steps 1–5 give the assertions. If two extractions agree as unmarked abstract nets, (C) can still ask more by fixing charge and arrow conventions. The criterion makes that stronger comparison explicit.

## 4. What makes this an analytic test

**Inputs.** For each finite list use the bounded finite-dimensional box of §1 with Euclidean distance. For a compact table set $K$ and rational vector $x$, put $s_x(K)=\max_{y\in K}(-\|y-x\|^2)$.

**Output J3.** The compact-table condition is equivalent to convergence of all the $s_x$. It is sufficient that the Hausdorff diameters of the sets of tables over successive overlapping dyadic ranges $2^j\le N\le 2^{j+1}$ be summable for each list on the whole integer sequence.

**⟨1⟩1.** Convergence of all the $s_x$ gives the Hausdorff Cauchy condition.

**Proof.** Take negative square roots in the sense $\sqrt{-s_x}$ to obtain the distance functions at rational points. They are uniformly one-Lipschitz. A finite rational net of arbitrarily small mesh gives uniform Cauchy convergence on the box. The supremum norm of the difference of distance functions equals Hausdorff distance by the triangle inequality and testing points of the two sets.

**⟨1⟩2.** Conversely every continuous maximum converges under the Hausdorff condition.

**Proof.** Use uniform continuity on the compact box and take points of the other set within the Hausdorff distance of any maximiser.

**⟨1⟩QED.** Join two large sizes by the intervening dyadic endpoints. The triangle inequality bounds the distance by a tail of the summable series. The test proposes an estimate, not the numerical search for maximisers at exponentially large sizes.
