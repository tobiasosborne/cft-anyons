# Physical reconstruction from fusion data

*Research plan and handoff · 23 December 2026*

## Fixed point first

**Order of work, corrected on 22 December 2026. It is mandatory for current research.** Construct a conformal fixed point first. Read the dynamics off it afterwards. [PR0](#direct-reconstruction-conjecture) stays the ultimate goal.

**What counts, corrected by the project owner on 22 December 2026. This rule is binding.** Only analytic results for **arbitrary** unitary fusion categories count towards the current problem. A result for an example or a subclass counts as **no progress**, however large the class. This includes $\operatorname{Rep}G$, abelian groups, Ising, Fibonacci, half-$E_8$ and Haagerup. No further work is done on examples or subclasses, and none is a test or a stepping stone for the universal problem. The rule overrides every earlier instruction in this plan to calibrate, test or experiment on particular categories. Those passages are kept as a record of what was done.

**The leading unknown** is a family of positive, reflection-positive Euclidean transfer data with charged insertions, built from the finite data of a unitary fusion category. A fixed point is a family that the Wilsonian step below reproduces.

**The Wilsonian step.** This is the project owner's definition of the task. It asserts no existence.

1. Fine-graining defines the theory up to a UV cutoff.
2. A change of scale moves details above the cutoff.
3. Those degrees of freedom are integrated out, which returns the theory to the **same reference variables**.
4. Repeat.

The unknown on which this loop acts is the transfer data, or a larger family closed under the step. Such a family includes the returns from the eliminated states and the closed and marked amplitudes whenever they are needed. A continuum limit reached only by letting the edges grow does not close the loop, because the data never come back to the same variables.

**Order of the two problems.**

1. **Existence, for an arbitrary unitary fusion category.** Prove from the categorical data, by a Wilsonian argument, that a genuine conformal fixed point exists.
2. **Readout, PR149.** From such a fixed point recover the local dynamics and the physical operations. Work on this implication runs in parallel. It yields a theory only once a fixed point is available. The reviewed implication and its hypotheses are [below](#what-a-readout-needs).

**State on 23 December.** The existence problem is open for arbitrary input. Nine universal results are reviewed. None constructs a local fixed point.

- **PR151, reviewed.** [A test for a simple joint vacuum](#the-joint-vacuum-test), for every nontrivial unitary fusion category. It concerns closed traces along one doubling orbit. No rule is known to pass it from the data of an arbitrary category.
- **PR153, reviewed.** [The closed trace inputs of RT3 can be met](#what-closed-traces-leave-open) for every nontrivial unitary fusion category, with ordinary integer multiplicities. The spectra are built from supplied Gaussian costs or theta series.
- **PR154, reviewed.** For every such category, items 1–4 of the PR149 readout with the direct cone do not imply the turned cone. The record that shows this is engineered and nonlocal.
- **PR152, reviewed and conditional.** [When an average over scales contains one fixed vacuum profile](#average-profile-and-transfer), for every nontrivial unitary fusion category. No rule is shown to have the required properties, and a fixed profile is less than a marked return.
- **PR155, reviewed.** [What an exact return of the complete unit trace costs in rank](#average-profile-and-transfer), for every unitary fusion category. A nonzero finite-size energy forces exponential growth of the turned weighted rank. Finite retained variables with unbounded memory are not excluded.
- **PR156, reviewed.** [A floor or fast decay for the scaled finite-size number](#the-floor-for-the-finite-size-number), for every nontrivial unitary fusion category, on closed spectra along one doubling orbit with bounded heat. It assumes no return. No family with the floor is supplied, and the floor is weaker than the slack of PR151.
- **PR157 and PR158, reviewed.** [Two sufficient tests](#selecting-the-vacuum), for every nontrivial unitary fusion category. One keeps the charges above the vacuum and one bounds the heat. No face is shown to meet the hypotheses of the first, and the second cannot serve every category if ordinary conformal limits at unit speed are the goal.
- **PR159, reviewed.** [Witnesses that move with the size](#selecting-the-vacuum) do not by themselves give one passing member. This is unconditional for trace-class closed data and needs a supplied passing seed for finite-dimensional data and local rules.
- **Existence, open.** No existence result for arbitrary input has been accepted. The [handoff](#current-handoff) states the leading question and the active lines.

[PR149](research/reconstruction/transfer-readout/README.md) is a reviewed conditional readout for any nontrivial input. No constructed record has been shown to satisfy its turned cone and its local density. [PR148](research/reconstruction/transfer-existence/README.md) and [PR150](research/reconstruction/branching-return/README.md) construct fixed records for untwisted finite abelian groups and for $\operatorname{Rep}G$. They are background on restricted classes and count as no progress on the problem. [What they do and do not show](#what-the-first-class-shows)

**What has to be shown.** These are the central gaps. The list prescribes no method. Every gap is open for a general category. The [joint vacuum test](#the-joint-vacuum-test) gives a criterion for part of the fourth and fifth, at the level of closed traces. Consistent closed traces [exist for every category](#what-closed-traces-leave-open) and fill none of these gaps by themselves. [PR152 and PR155](#average-profile-and-transfer) say what a single fixed member needs and what an exact return costs, and they fill none of these gaps either. [PR156](#the-floor-for-the-finite-size-number) gives a compactness criterion for one lower bound in a supplied family and fills none of them. [PR157–PR159](#selecting-the-vacuum) say what would select the vacuum and fill none of them. A [later section](#what-the-first-class-shows) says what PR148 settles for its class.

- **A nonempty domain.** A class of transfer data that the step maps into itself, with at least one member built from the category.
- **Compactness.** Limits within the class exist and keep positivity, reflection positivity and finite heat.
- **Marks.** The charged insertions and their products pass through the step and the limit together with the traces.
- **Nontriviality and charges.** The limit is not a trivial theory, and every charge of the centre is present.
- **Exclusion of other phases.** The limit is neither massive nor a coexistence of several phases.
- **The readout.** The fixed data determine a local algebra, its products and its physical time. How they yield the fixed finite-range interaction that PR0 asks for is part of this gap.

### The joint vacuum test

[PR151](research/reconstruction/vacuum-return/README.md) applies to every nontrivial unitary fusion category. Take positive transfers $T_n=\bigoplus_pT_{p,n}$ on finite-dimensional spaces, not all zero at any size, whose closed traces are exchanged exactly by the categorical quarter turn. Follow one orbit of doubled sizes $n=\nu2^k$ and compare aspects and punctures only. With $\lambda_n=\|T_n\|$ and $K=2^J$, $J\ge1$, put
$$
 1+\varepsilon_n=\frac{\operatorname{Tr}T_{1,n/2}^{\,n}}{\lambda_n^{n/2}},\qquad
 \pi_n(K)=\frac{\operatorname{Tr}T_{1,2Kn}^{\,n}}{\mathcal D\,(\operatorname{Tr}T_{1,Kn}^{\,n})^2}.
$$

The first is defined when $n/2$ is also on the orbit.

**Criterion.** Suppose $\varepsilon_n$ is bounded along the orbit. Then the following are equivalent.

- $\liminf_n\pi_n(K)>\frac12$ for some fixed $K$.
- Every closed spectral limit has a simple joint ground, in the unit puncture.
- The top eigenvalue is eventually simple and lies in the unit puncture, with a uniform joint gap in units of the inverse size.

If they hold, every limiting sector is present and infinite dimensional, and the logarithm of its heat trace is of order $1/b$. This holds also for limits that the doubling does not fix.

| Point | Scope |
|---|---|
| Conditions that do not suffice | Positivity, the turn, an exact return and a simple unit ground, for any category (VR2) |
| Heat | Under the ratio test, bounded $\varepsilon_n$ is equivalent to a finite bulk limit $f$ with $n(\log\lambda_n-fn)$ bounded (VR5.1). The ratio alone was not shown to bound the heat. |
| Against PR10 | [PR10](research/reconstruction/pressure.md) uses two strict ratios for Hamiltonian bonds under its condition (R). One ratio replaces them here only together with bounded $\varepsilon_n$ or the bulk bound. |
| Aspects | Only dyadic aspects are turned. RT3 of PR149 assumes the turn at every aspect. |
| Below the threshold | If $\varepsilon_n\le\varepsilon_0(\mathcal C)$ at one size, the traces converge to a constant record. Such a rule fails the test (VR3). |
| Not covered | Retained variables, marked words, a scale cycle among the limits, and a further component that starts at positive energy |

**The missing argument.** Every category has local rules $F\ge0$ with $S(F)=F$, where $S$ is the quarter turn. A contracting projection is one, so the cone of these rules contains failures for every category. What is missing is a reason, valid for every category, why some rule in the cone keeps $\pi_n(K)$ above one half with uniform slack and keeps the bulk remainder bounded, with nonzero transfers. The [conjecture in the guide](research/reconstruction/vacuum-return/README.md#the-remaining-obstruction) states this precisely. A proof would still leave a fixed member of the limit set, the return of marked words, preparation from the vacuum and the readout.

### The floor for the finite-size number

[PR156](research/reconstruction/casimir-floor/README.md) applies to every nontrivial unitary fusion category in the setting of the joint vacuum test. Take positive finite-dimensional transfers, not all zero at any size, with the exact quarter turn at all pairs of sizes of **one doubling orbit** and $\varepsilon_n\le E$ at every size where it is defined. Put
$$
 \Lambda_n=\log\lVert T_n\rVert,\qquad f=\lim_n\Lambda_n/n,\qquad \kappa_n=n(\Lambda_n-fn),\qquad \gamma_n=n\log(\lambda_n^2/\lambda_{2n}).
$$

**Floor or decay (CF3).** There is $\theta_1>0$ depending only on $\mathcal C$ and $E$ such that exactly one of these holds.

- **Floor.** $\kappa_n>\theta_1$ at **every** size of the orbit.
- **Decay.** $\kappa_n\le\theta_1$ at one size. Then $\kappa_n$ tends to zero faster than every power of $n$. It may rise above $\theta_1$ again for a bounded number of doublings, so the decay need not start at once.

The threshold comes from a compactness argument and is not computed. Under decay every closed limit is a finite sum $\sum_\alpha v^\alpha e^{-\varphi_\alpha\cdot\mathrm{area}}$ with $v^\alpha=Cv^\alpha$ (CF4).

**One member from varying witnesses (CF5).** Let $\mathcal X$ be a nonempty compact parameter space with such data on the same orbit, on spaces that do not depend on $x$, continuous in $x$ and with **one** $E$ for all $x$ and all sizes. Then some single $x\in\mathcal X$ has the floor at all sizes if and only if
$$
 \limsup_{n}\ \sup_{x\in\mathcal X}\gamma_n(x)>0 .
$$
So it is enough to have one $c>0$ and infinitely many sizes $n$, each with its own $x_n\in\mathcal X$ such that $\gamma_n(x_n)\ge c$. It is also enough to have one $K=2^J$, $J\ge1$, one $\alpha_0>0$ and infinitely many $n$, each with its own $x_n$ such that $\lvert\alpha_n(K;x_n)\rvert\ge\alpha_0$, where $\alpha_n(K)=\log\big(Z_1(n,Kn)/Z_1(Kn,n)\big)$. In both cases the member with the floor may differ from every $x_n$. Nothing follows about $\alpha_n$ or about the ratio $\pi_n(K)$ of PR151 at that member.

| Point | Scope |
|---|---|
| Against the joint test | Under bounded heat the joint test of PR151 implies the floor. The floor does not imply the joint test. From a supplied family with the floor, duplication $T\oplus T$ keeps every $\kappa_n$, replaces $1+E$ by $2(1+E)$ and fails the test (CF6). No counterexample at the original $E$ is given. |
| Against PR155 | [PR155](#average-profile-and-transfer) gives the rank cost of a finite-size energy and follows it under an exact or approximate return. PR156 assumes no return under a change of scale. It uses the exact turn and bounded heat along the orbit. |
| Supplied | The transfers, the turn, the common heat bound and, in CF5, compactness and continuity. None is proved for a rule from arbitrary data, and no family with the floor is exhibited. |
| Does not follow | A nontrivial physical phase, a simple joint ground, the charges, locality, marks, a member fixed by doubling, or the exclusion of a scale cycle. |

**Use.** The floor turns a lower bound at varying members into one member of a compact family. The priority stays a local construction from arbitrary data that gives the uniform slack of PR151 together with local marks. For that, the slack has to be shown at the member itself.

### Selecting the vacuum

*23 December 2026.* [PR157 and PR158](research/reconstruction/charged-fold/README.md) and [PR159](research/reconstruction/moving-witness/README.md) apply to every nontrivial unitary fusion category. They say what would suffice for the [joint vacuum test](#the-joint-vacuum-test) and what does not. No rule that passes is constructed.

**A bound on the charges (PR157).** Take a strictly positive face with $S(F)=F$ and an even size $n\ge4$. The return over $n$ periods on $2n$ sites splits into two completely positive maps on one entire half-ring. Suppose a lower completely positive part of it traces the half-ring out at both ends. A nonunit charge then loses norm by an averaged crossing. If this part is admissible on **all** central blocks and through the seam,
$$
 \max_{p\ne1}\Big(\frac{\lVert T_{p,n}\rVert}{\lambda_n}\Big)^{2n}\le1-\tfrac12\min(\mathsf g_n,1-\eta_n)\,\mathsf m_n .
$$
Here $\mathsf g_n$ is the scaled gap in the unit puncture, $1-\eta_n$ the averaged crossing loss and $\mathsf m_n$ the weight of the part in the unit vacuum.

- **What suffices on an orbit.** Bounded heat, a uniform unit gap, and admissible parts with $1-\eta_n$ and $\mathsf m_n$ bounded below at all late sizes of one doubling orbit. This is a sufficient condition with no converse.
- **Heat and the unit gap do not give the weight (R1).** Every category has strict faces with both, for which $(1-\eta_n)\mathsf m_n\to0$ for every admissible choice.
- **What unit traces show.** They bound the weight of a part already known to be admissible. They do not test admissibility.

**A bound on the heat (PR158).** Let $q_n(n)=\lambda_n^{-n}\operatorname{Tr}T_{1,n}^n$. For nonzero finite-dimensional transfers with the exact turn at all pairs of sizes of a **full arithmetic progression**, $\limsup q_n(n)<1+1/\mathcal D$ gives bounded heat and a uniform scaled gap in the unit puncture. It excludes no charged ground state.

| Limit of the square test | Scope |
|---|---|
| Sizes | One doubling orbit is not enough for general turned data (P2). For a strict literal face this is open. |
| Large $\mathcal D$ | Suppose the unit levels have a limit list that contains the positive-energy Virasoro vacuum spectrum with $c,\bar c>0$ at speed one. Its two level-two descendants give $\limsup q_n(n)\ge1+2e^{-4\pi}$, so the threshold fails once $\mathcal D\ge\frac12e^{4\pi}\approx143\,376$. The test cannot prove heat for all categories if such limits are the goal. |
| Sharpness (T) | One local face attains the constant with unbounded heat while its joint ratio tends to one. Its quarter turn is only **conjugate** to it, so it lies outside $S(F)=F$ and says nothing against the PR151 conjecture. |

**Moving witnesses (PR159).** Suppose a compact continuous family with one heat bound has a member that passes at each late size, with one aspect and one margin. Does one fixed member pass at all of them?

| Class | Answer |
|---|---|
| Closed traces of trace class | No, unconditionally. The seed is supplied by PR153 and has no spatial support. |
| Finite-dimensional data and nonnegative local rules | The counterexample needs a supplied passing seed, and none is known for general input. What holds unconditionally is that selection by compactness is false or its hypothesis is never met. |
| Positive definite local rules | Open. The joint top is simple at every even size, with nothing uniform. A nonempty open set of such rules has bounded heat and fails the test, for every category. |

One fixed member does pass if the tested number at size $2n$ is compared with that of another member at size $n$, with errors that sum to at most a quarter of the margin over all later sizes, **and** passing windows of unbounded length exist with one aspect and one margin. Both the comparison and the windows are supplied. An exact comparison with windows of bounded length does not suffice in the trace-class example. These comparisons concern numbers and return no variable or marked word.

**What is missing.** For PR157, a uniform weight for one face at all late sizes. For PR159, a set of rules mapped into itself by an actual local step, with a proved comparison and summable errors.

### What closed traces leave open

[PR153 and PR154](research/reconstruction/rectangular-traces/README.md) apply to every nontrivial unitary fusion category.

**The closed equations can be solved (PR153).** There are nonnegative generators $D_p$ with trace-class heat and ordinary integer multiplicities, a joint ground that is simple and lies in the unit puncture, and one $\kappa>0$ with
$$
 \mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p},\qquad \mathcal Z(b)=S\,\mathcal Z(1/b)\qquad\text{for all }b>0 .
$$
Two methods prove this independently. PR153.2 also gives positive transfers with the exact turn on every finite rectangle, on infinite-dimensional spaces. The spectra are designed through supplied Gaussian costs or theta series and chosen integers. Nothing in them has a place in space. A solution can be changed by a scalar factor, so the closed equations select neither a spectrum nor a central charge. Only the quarter turn is proved, and no covariance under a shear.

**Return, duality and the direct cone do not give propagation (PR154).** One engineered record for each category carries the traces of PR153.4 and satisfies items 1–4 of the [readout](#what-a-readout-needs) with the direct cone. Its turned cone fails at every constant, for some neutral pair and test at each constant. Its marks act in space, but its eigenvectors are allocated by a chosen nonlocal order. It is no evidence that anything selects a conformal theory, and no obstruction to other marks or transfers.

| Statement | Hypotheses and limits |
|---|---|
| PR154.4, a lower momentum bound | Stands alone. One nontrivial self-adjoint vacuum response with speed $v$ on an arc of width $w$, $D$ and $P$ strongly commuting with $e^{iP}=1$, discrete $D$ with finite multiplicities and a simple ground. It then has weight at momenta above $\alpha T$ and energies up to $T$ for all late $T$, if $\alpha L(w+v\delta)<\delta$. Every $\alpha<1/v$ is reached only by responses on **arbitrarily short arcs** with one $v$. |
| The product bound $\kappa_{\rm d}v\ge1$ | The direct bound $\lvert P\rvert\le\kappa_{\rm d}(D+K)$ and such responses on arbitrarily short arcs. The constants $\kappa_{\rm d}$, a time per distance, and $v$, a distance per time, are distinct. PR149 uses one letter for both cones. |
| PR154.6, analytic time dependence | Stands alone. Trace-class heat, a simple vacuum, and an exterior star algebra whose positive-time words prepare a dense set. A bounded operation that commutes with that exterior for short times and has real analytic matrix elements between **all** vectors is scalar. |
| S1, the empty vacuum | On the marks of PR154.1, finite propagation fails on every arc of width below $1/2$ for every nonnegative $D$ that commutes with rotations, fixes the empty vacuum and has pure point spectrum with finite multiplicities. The spectral hypotheses are needed. |
| S2, any vacuum | On the same marks and space the complete list of inputs of PR149 CR4 cannot hold. Whether the turned cone alone can hold for another vacuum is open. |

Both tests in the table are necessary conditions and neither is sufficient.

**What stays missing.** PR151 asks for a finite-dimensional local rule with the exact turn at each size and uniform slack. PR153 does not supply one, since its spaces at fixed circumference are infinite dimensional and carry no spatial support. The finite rules of PR154.2 act on cell spaces, but nonlocally, and turn only in the limit. The traces, the vacuum representation and the marked operations are chosen separately in these records. A construction has to obtain them together from one local transfer.

### Average, profile and transfer

[PR152](research/reconstruction/coherent-return/README.md) applies to every nontrivial unitary fusion category and [PR155](research/reconstruction/finite-return-rank/README.md) to every unitary fusion category. Both are general statements about a Wilsonian return. Neither constructs one. Three objects have to be kept apart.

| Object | What it is | What it lacks |
|---|---|---|
| An average | A probability on profiles that every change of scale preserves. A nonempty compact family invariant under all real scale factors has one, under continuity. | Its members may all keep moving with the scale. |
| A fixed profile | One normalised vacuum functional on one word algebra, the same at every circumference | Closed amplitudes and the comparison maps of probes. It is weaker than the marked return of [RT1](research/reconstruction/transfer-readout/return.md#1-the-data-and-their-generator). |
| A fixed transfer | An exact marked return with its closed amplitudes and comparison maps, as in RT1 | Duality, the turned cone and the density of the [readout](#what-a-readout-needs) |

**From an average to a fixed profile (PR152.4).** Take one word algebra for all circumferences and a nonempty compact family of vacuum profiles. Let it be invariant under **all** real scale factors, continuous in the circumference and with a simple vacuum in every member at every circumference. It contains a fixed profile if and only if some invariant average has finitely many vacua in its own word representation. This is a criterion under those hypotheses and no existence theorem.

- One factor and its powers do not suffice. A profile periodic in the logarithm of scale is fixed by them and can still move.
- PR151 does not supply these inputs. It follows one doubling orbit of closed traces and gives no action of all scale factors on marked words and no continuity. Its simple joint ground would give simple word vacua only with the Matching of PR149.
- Averages of the members' closed traces can be finite when the trace over the word representation of the averaged state is infinite. Closed traces alone can miss the multiplicity.
- Fusion relations in a common word algebra and exact closed returns with fixed comparison maps hold for averages too, so on their own they do not exclude an average.

**Further conditional facts (PR152).**

| Statement | Hypotheses and limits |
|---|---|
| PR152.1, blockwise returns on a fixed site | Exist exactly when every simple of $Y^{\otimes s}$ lies in $Y$. For nonintegral input with full-support $Y$ and fixed $Y,s$, the multiplicativity defect on two coarse cells has a positive lower bound over all categorical block Kraus families. |
| PR152.2 and PR152.3, half-line information | A clustering vacuum that returns exactly has the same information at every gap from the minimum gap on, equal to zero or infinity. For blockwise returns with a correlation across one cell the spherical block entropy is unbounded along $s^k$. Nothing follows for approximate returns or for the dynamics. |
| PR152.5, closed traces at fixed aspect | The turn at all real circumferences and times with bounded heat gives analyticity in the logarithm of scale. A cycle of one factor has an absolute bound on its oscillation, and cycles are not excluded. |
| PR152.6, the trace of a conserved tensor | Its separated two-point function vanishes for almost every member of an invariant law and every member of a minimal compact invariant set, under translation and rotation covariance, conservation, canonical scaling and scalar reflection positivity. The mixed functions with the trace vanish there when **joint** reflection positivity holds as well. Scalar reflection positivity alone does not give this. Other marks may keep moving. |

**What an exact return costs (PR155).** Take a face pair that is positive in both readings. Its unit amplitude vanishes identically or is a complete power trace in both directions at **all** integer rectangles, with finite ranks. Let $r_N$ be the forward rank, $r'_M$ the turned rank weighted by $d_w/\mathcal D$, and $c_N=\ell(1)-\ell(N)/N$ the finite-size energy, where $\ell(N)$ is the logarithm of the largest forward eigenvalue. An exact return by $b$, after one common area factor $e^{-\beta NM}$ is removed, preserves these ranks in the sense that the new ones are $r_{bN}$ and $r'_{bM}$. Moreover
$$
 \liminf_{M\to\infty}\frac1M\log r'_M\ge\lvert c_N\rvert .
$$

- **Consequence.** A nonzero finite-size energy forces the turned weighted rank to grow exponentially. If exact returns by one factor hold at every step and both lower exponential rank rates vanish, all finite-size energies vanish and the normalised amplitudes decrease to a positive integer.
- **Errors.** Fix rank bounds at every size and the weights. Errors that tend to zero in each shape then force the finite-size energies to zero. An initial $\lvert c_N\rvert$ above a prescribed threshold, at one of finitely many sizes, forces an error floor somewhere within a fixed finite number of steps. No single step is excluded, and the floor is not uniform in the rank bounds.
- **What stays possible.** The ranks count the levels of the complete transfer and not the variables a step retains. An exact return of words on fixed visible variables with unbounded memory of the eliminated states is not excluded, and its existence is not shown. Limits with infinitely many levels are not excluded either.
- **Scope.** Closed unit amplitudes without marks and one bulk scalar. This gives no obstruction to PR0 and no theorem about it.

**What to look for.** One local selection from arbitrary categorical data that passes the [joint vacuum test](#the-joint-vacuum-test) with uniform slack and whose marks are local for the same rule. Let the memory of eliminated states grow with the scale. Then show that the outcome is one fixed profile, and that the closed amplitudes and comparison maps return with it.

### What the first class shows

**Background on restricted classes.** This section records PR148 and the closed calibration PR150. Neither counts towards the arbitrary-category problem, and no continuation of either is planned.

The unknown in [PR148](research/reconstruction/transfer-existence/README.md) is a rule for all ring sizes at once. It assigns an operator on the retained variables to every ordered word of time intervals, charged letters and bounded probes. The step evaluates the current rule on a larger ring, restores the units and traces out the extra shell after the whole word has been formed.

| Gap | In the class of PR148 |
|---|---|
| Domain | Nonempty and invariant. One positive square cost per cyclic factor defines the seed at every size. |
| Compactness | The closed set generated by the listed seeds is compact, with one fixed record that attracts all its orbits. The proof is an explicit convergence, uniform in the shapes at each fixed coordinate. It is no general compactness argument, and arbitrary nearby records are not covered. |
| Marks | Letters, adjoints and their products pass to the limit with the traces, and the record recovers the full operators. Under the quarter turn only scalar labelled traces are controlled. |
| Charges | Every charge of the centre has a bounded lowest energy, and the letters of any open arc prepare a dense set in it. The letters give a braided copy of $Z(\mathrm{Vec}_A)$. Exhaustion of the localised sectors is not proved. |
| Other phases | The chosen quadratic costs depend only on differences and omit vortices, so mass terms and vortices are excluded by assumption. Within that family an explicit computation gives a simple joint vacuum, a uniform scaled gap and nonzero levels proportional to the inverse circumference. |
| Conformality | The diffeomorphisms of both light rays act projectively and move every charged letter covariantly. Both ray charges equal the number $r$ of cyclic factors. This is an explicit computation in the Gaussian class. It exhibits no general mechanism that forces conformality. |
| Readout | The positive semigroup, the bounded letters and their products are recovered, with local word and height nets on the cylinder. No finite site or finite-range interaction is obtained, no PR1 condition is verified, and Haag duality and complete rationality are not proved. |

**What is supplied.** The circle lifts, the absence of vortices, the Gaussian square costs, the stiffness, the bulk subtraction and the cyclic presentation of $A$. The step does not select the stiffness, since every positive value has its own fixed record. Different presentations of one group can have different central charges. The eliminated modes affect the retained words only through scalars, so this class does not test a return that couples the retained variables.

**What is new.** [PR69](research/reconstruction/group-theoretical.md) already gives these inputs a fixed finite-range interaction. PR148 adds a mechanism that starts from the transfer and returns to the same cutoff variables. Several steps on a seed give the same rule on a finer lattice. The return to fixed variables with the closed traces and the marks is what goes beyond that lattice limit.

**PR150, closed.** [PR150](research/reconstruction/branching-return/README.md) does the same for $\operatorname{Rep}G$, with $G$ finite nonabelian, its ordinary fibre functor and a site with repeated labels. PR150.1–14 are reviewed.

- **What is proved.** The step returns whole charged words to one finite cutoff space, with one attracting record on the closed seed orbits. A chosen range-two density has the same marked limit and passes the four PR1 tests. The word and height nets and their time are identified along all sizes divisible by four.
- **What is chosen.** The bulk is free. The zero of the hopping difference, its slope, the units and the subtraction are inputs. The record determines neither the density nor its split into cells.
- **What the channel test misses.** Neutral flavours or a charge factor without energy cost can reproduce its number, so it does not detect intrinsic branching. With fixed intervals, sources and probes the influence of the last shell vanishes.
- **What it leaves untouched.** It uses the fibre functor throughout and offers no mechanism for another category. [PR69](research/reconstruction/group-theoretical.md) already gave these inputs an interaction.

### What a readout needs

[PR149](research/reconstruction/transfer-readout/README.md) proves an implication from properties of transfer data. It constructs no such data. Its [combined statement](research/reconstruction/transfer-readout/README.md#the-conditional-readout) takes a nontrivial unitary fusion category and a record with **all** of the following.

1. **Return.** An exact marked return at the same cutoff, with one vacuum limit, positivity, bounded letters and the zero-time condition of RT1.
2. **Matching.** The space rebuilt from the vacuum words is the joint space of all punctures, with the same generator, vacuum and marks. The closed sector traces are the trace-class heat traces of that generator at every aspect, with one common scalar.
3. **Turn and ground.** Those traces are covariant under the categorical quarter turn. The joint ground is simple and lies in the unit puncture.
4. **Preparation and duality.** The rotated marks generate the space from the vacuum, also with neutral marks on the unit space. The commutant of the neutral algebra of an arc is generated by the charged marks of the complement and the sector projections.
5. **Cone.** A direct bound of momentum by energy, and a turned operator form of the marked torus with its own cone for every exchange pair used.
6. **Density.** Local energy forms with a quadratic bound, the same turned form and a vacuum wave law, whose zero mode is the generator.

**Conclusion.** The generator is unique. Every charge is present, every sector is infinite dimensional and the logarithm of each heat trace is $\kappa_0/b+O(1)$ with one $\kappa_0>0$. The listed pairs exchange outside the cone, products on separated arcs are normal, and the unit puncture carries a local conformal net with two commuting Virasoro families.

| Part | What it uses | What to watch |
|---|---|---|
| RT1 | Item 1 | The generator is unique on the positive-time support of the vacuum words. It acts on the whole word space exactly when the zero-time condition holds. |
| RT2 | A retained block of the semigroup | The logarithm of one compressed step is not the generator unless nothing leaks out of the block. |
| RT3 | Items 2 and 3 | The scalar $\kappa_0$ is an input. RT3 fixes its sign and its role in the heat. |
| PL1–PL5 | A translation invariant plane functional with (M), (Reg) and reflection positivity in four directions | This gives a unit cone on the plane. A positive face equal to its quarter turn has the four reflections on finite boxes, but its scaling limit is assumed. Nothing transports the cone to the circle. A turn-odd weight-two mark is a further hypothesis. |
| CR1–CR5 | Items 4–6 on the circle | These are hypotheses on the marks and do not follow from an exact return. By PR154 the turned cone does not follow from items 1–4 and the direct cone either. |

**What applies to PR148.** Only RT1 and RT3 do at present, and they add no new property of that record. PR148 computes the scalar $r\pi/6$ and supplies it to RT3. Its conformal action is proved separately from explicit currents and does not test CR1–CR4.

**What applies to PR154.2.** Items 1–4 and the direct cone hold for this engineered record, for every nontrivial unitary fusion category. Duality holds there partly because every resolved channel map counts as a mark. The turned cone fails, and the density is not addressed.

**The missing implication.** No argument leads from a fixed point obtained from a local rule to items 4–6, and items 1–4 with the direct cone do not suffice for the turned cone. A further property of the marks is needed. Three steps remain.

- **Rotate the marks.** The quarter turn must act on words with marks, by one pair of strips that serves both time orders. PR148 turns scalar labelled traces only.
- **Make the stretch local.** Show that stretching time against space changes the fixed transfer by a local insertion that is odd under the turn. This is the natural source of the energy density.
- **Prove duality, and compare plane and circle.** Duality on the unit space with a complete local preparation of each charge would give the commutant condition. The plane cone and vacuum law need a comparison with the ring.

Exhaustion of the localised sectors, the oriented inclusion and a finite-range interaction on a finite site remain open even then.

### What does not establish existence

- A Hamiltonian prescribed as an input. Testing one chosen in advance decides at most the fate of that choice.
- A single face fitted by an adjustable truncation. [PR125](research/reconstruction/rg/spatial.md) shows how flexible that equation is.
- An average that mixes several theories. An invariant probability over scales is one of these unless it is shown to sit on a [single fixed member](#average-profile-and-transfer).
- A contraction of time bins at a fixed generator. In [PR127](research/reconstruction/rg/wilson.md) such a family leaves the generator free and also exists for massive inputs.
- A continuum limit with growing edges alone. It need not return to the same reference variables, so it supplies no fixed point of the step.

The reviewed recognition and compression results below are supporting evidence with unchanged scope. They say what a supplied family or interaction must satisfy and what a compression loses. None of them constructs the fixed point.

## Current handoff

**Priority.** Only analytic results for arbitrary unitary fusion categories count towards the current problem. Examples and subclasses, $\operatorname{Rep}G$ included, count as no progress and receive no further work. [The rule](#fixed-point-first)

**State on 23 December 2026.** Research is active again. PR157–PR159 are reviewed and integrated, after the clock, Wilsonian and fixed-point studies of 22 December. The [claim register](research/README.md) governs status and scope. No earlier reviewed result changes.

| Studies | State |
|---|---|
| [PR117 and PR119–123](research/reconstruction/clock/README.md) | Reviewed output by output, with repairs. [Verdict](research/reviews/reconstruction/clock/reconciliation-opus.md) |
| [PR118](research/reconstruction/clock/neon.md) | §2 is reviewed. Theorems 4–6 remain proposed. |
| [PR141](research/reconstruction/clock/positive-turn.md) and [PR142](research/reconstruction/clock/confinement-criterion.md) | New and reviewed. Coefficient tests that confine the charges for bonds with positive turns. |
| [PR124–126](research/reconstruction/rg/README.md) | Reviewed with checked scope repairs. [Geometry reports](research/reviews/reconstruction/rg/geometry/local.md) |
| [PR131–133](research/reconstruction/rg/README.md) | Reviewed with checked repairs. The vanishing mean loss is a hypothesis. [Dilation verdict](research/reviews/reconstruction/rg/dilation/verdict.md) |
| [PR139](research/reconstruction/crossing-maps/crossing.md) | New and reviewed. A one-step test for maps that cross cuts. [Final review](research/reviews/reconstruction/crossing-maps/final.md) |
| [PR137](research/reconstruction/charged-recovery/README.md) | New and reviewed. The joint gap and joint heat growth make every charge survive, with local preparation at bounded energy. No reflection or (I) is used. [Final reviews](research/reviews/reconstruction/charged-recovery/survival-final-sol.md) |
| [PR134](research/reconstruction/rg/selection.md) | Reviewed. Two unit tests on one sparse sequence fix the labelled spectra. Read SEL3 with the [erratum](research/reconstruction/rg/README.md#7-a-second-route-from-sparse-physical-data). [Review](research/reviews/reconstruction/rg/sparse/selection.md) |
| [PR138](research/reconstruction/sparse-wave/README.md) | New and reviewed. Preparation and one speed pass between comparable reflected rings. A separate theorem treats finitely many speeds. [Final review](research/reviews/reconstruction/sparse-wave/final.md) |
| [PR136](research/reconstruction/scale-selection/response.md) | New and reviewed. A drift test on each ring separately, under (R), (H) and (G), and a [positive mixture of dispersions](research/reconstruction/scale-selection/vacuum.md) below the ring size under (R) alone. [Final attestation](research/reviews/reconstruction/scale-selection/pins.md) |
| [PR140](research/reconstruction/gap-heat/README.md) | New and reviewed. A uniform joint gap does not bound the heat. Under (R) the heat bound is a pressure law together with a sparse level count. [Final review](research/reviews/reconstruction/gap-heat/final.md) |
| [PR144](research/reconstruction/local-resolvent/README.md) | New and reviewed, auxiliary. A local crossing map for the solved $\operatorname{Rep}G$ chains of PR52 with pure permutation actions, on late doublings $m\to2m$ with $4\mid m$. Read it with its [errata](research/reconstruction/local-resolvent/README.md#errata-to-the-pinned-text). [Review](research/reviews/reconstruction/local-resolvent/local.md) |
| [PR143](research/reconstruction/speed-support/README.md) | New and reviewed, auxiliary. On one extraction, bounded vacuum frequencies (B), vanishing first modes (F) and one count over finitely many harmonics give a common finite list of speeds. The list may contain several speeds. A counterexample outside (B) and (F) shows that the other tests alone give no list. [Final review](research/reviews/reconstruction/speed-support/final.md) |
| [PR135](research/reconstruction/intrinsic/README.md) | New and reviewed, auxiliary. A passing interaction transfers between finite group extensions of one category with the same bimodule classes. With the ordinary cup inputs this covers every finite group extension of the ADE even parts, except possibly over $A_7$ and $D_{10}$. It supplies no new seed and no fixed point. [Final check](research/reviews/reconstruction/intrinsic/final-check.md) |
| [PR148](research/reconstruction/transfer-existence/README.md) | New and reviewed. **A conformal fixed point of the marked transfer step** for $\mathrm{Vec}_A$, $A$ nontrivial finite abelian and untwisted, with supplied lifts, no bulk vortices, square Gaussian costs, stiffness and subtraction. It attracts the listed seeds and their orbits. Time acts conformally on the actual charged letters with $c_+=c_-=r$, the number of cyclic factors. Final verdicts on [1–3](research/reviews/reconstruction/transfer-existence/blocking-final.md), [4–5](research/reviews/reconstruction/transfer-existence/limit-final.md) and [6–8](research/reviews/reconstruction/transfer-existence/conformal-final.md) |
| [PR149](research/reconstruction/transfer-readout/README.md) | New and reviewed, **conditional**. From an exact marked return with matched turned traces, a simple unit ground, duality, marked cones and a local density, one generator, all charges and a conformal vacuum net. Only RT1 and RT3 apply to PR148 at present. [What is missing](#what-a-readout-needs). [Final verdict and pins](research/reviews/reconstruction/transfer-readout/final-sol.md#addendum-the-repaired-wording) |
| [PR150](research/reconstruction/branching-return/README.md) | New and reviewed, **closed calibration, no progress on the arbitrary-category problem**. A free-bulk marked return for $\operatorname{Rep}G$, one electric channel test, and a chosen range-two density with the same limit. The fixed operations are identified on the full sequence $4\mid n$. Indices, sectors and the recovery of $\operatorname{Rep}G$ apply PR1 on joint subsequences to the pair already identified. Last verdicts on [11–12](research/reviews/reconstruction/branching-return/operations-opus.md) and [13–14](research/reviews/reconstruction/branching-return/inclusion-opus.md) |
| [PR151](research/reconstruction/vacuum-return/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. With bounded heat along one doubling orbit, a strict uniform ratio of unit traces is equivalent to a simple joint vacuum in every closed spectral limit. No rule passing it is selected, and marks are not treated. [Statement and missing argument](#the-joint-vacuum-test). [Verdict and pins](research/reviews/reconstruction/vacuum-return/recheck-sol.md) |
| [PR153](research/reconstruction/rectangular-traces/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. The closed trace inputs of RT3 can be met with ordinary integer multiplicities, a simple joint ground and the exact turn at all aspects. One method gives positive transfers on every finite rectangle. The spectra are designed, with no spatial content. [Scope](#what-closed-traces-leave-open). [Final verdict and pins](research/reviews/reconstruction/rectangular-traces/edition-sol.md) |
| [PR154](research/reconstruction/rectangular-traces/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. Items 1–4 of PR149 with the direct cone do not imply the turned cone, by one engineered nonlocal record. A lower momentum bound and an analyticity lemma stand alone. [Scope](#what-closed-traces-leave-open). [Final verdict and pins](research/reviews/reconstruction/rectangular-traces/edition-sol.md) |
| [PR152](research/reconstruction/coherent-return/README.md) | New and reviewed, **conditional, for every nontrivial unitary fusion category**. A criterion for a fixed vacuum profile inside a compact family invariant under all scale factors, a zero or infinity law for half-line information, analytic closed traces and the vanishing of a recurrent tensor trace. No fixed theory is constructed. [Scope](#average-profile-and-transfer). [Final verdict and pins](research/reviews/reconstruction/coherent-return/final-sol.md) |
| [PR155](research/reconstruction/finite-return-rank/README.md) | New and reviewed, **for every unitary fusion category**. Exact returns of the complete unit trace preserve its ranks, and a nonzero finite-size energy forces exponential growth of the turned weighted rank. Retained variables with unbounded memory are not excluded, and PR0 is not obstructed. [Scope](#average-profile-and-transfer). [Final verdict and pins](research/reviews/reconstruction/finite-return-rank/final-sol.md) |
| [PR156](research/reconstruction/casimir-floor/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. Under the exact turn and bounded heat on one doubling orbit, $\kappa_n$ has a floor at every size or decays faster than every power. A compact continuous family with one heat bound has a member with the floor exactly when $\sup\gamma_n$ does not tend to zero. Closed spectra only, and no such family is supplied. [Scope](#the-floor-for-the-finite-size-number). [Final verdict and pins](research/reviews/reconstruction/casimir-floor/recheck-sol.md) |
| [PR157](research/reconstruction/charged-fold/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. A sufficient bound on the charged levels of a strictly positive self-turned face. It needs a lower part of the return, admissible on all central blocks, with a uniform weight in the unit vacuum. Heat and a unit gap do not give this weight, and no face is shown to have it. [Scope](#selecting-the-vacuum). [Final verdict and pins](research/reviews/reconstruction/charged-fold/verdict-sol.md) |
| [PR158](research/reconstruction/charged-fold/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. $\limsup q_n(n)<1+1/\mathcal D$ on a full arithmetic progression gives heat and a unit gap. For large $\mathcal D$ the threshold excludes limits with two positive Virasoro vacuum descendants at speed one. The sharp example has a conjugate turn only. [Scope](#selecting-the-vacuum). [Final verdict and pins](research/reviews/reconstruction/charged-fold/verdict-sol.md) |
| [PR159](research/reconstruction/moving-witness/README.md) | New and reviewed, **for every nontrivial unitary fusion category**. Moving witnesses in a compact family need not give one passing member, unconditionally in trace class and from a supplied passing seed in finite dimension or for local rules. The compact positive definite case is open. A supplied comparison of sizes with long windows does give one member. [Scope](#selecting-the-vacuum). [Final verdict and pins](research/reviews/reconstruction/moving-witness/recheck-sol.md) |
| [PR146, lemma J](research/reconstruction/ring-response/README.md) | Proposed and unreviewed, auxiliary. Under (R) the vacuum of every larger ring is compared with a low-energy state on a small ring. The assigned conjecture of PR136 part II §5 is not proved, and its constant $4\pi^2m$ is unsupported and not refuted. |
| [PR145.1](research/reconstruction/vacuum-exhaustion/README.md) | Proposed and unreviewed, auxiliary. For a supplied interaction with (H) and (G), preparation (I) is equivalent to stability of the joint gap under averaged perturbations of size $n^{-2}$ in the density. |

**Where the reviewed results leave the existence gap.** [PR151–PR159](research/README.md#fixed-points-of-the-transfer-step) narrow the question and do not answer it. [PR151](#the-joint-vacuum-test) turns the simple joint vacuum into one uniform ratio of unit traces under bounded heat. [PR153 and PR154](#what-closed-traces-leave-open) show that closed traces can be solved for every nontrivial category and do not give locality. [PR152](#average-profile-and-transfer) separates an average from a fixed profile, [PR155](#average-profile-and-transfer) gives the rank cost of an exact return, and [PR156](#the-floor-for-the-finite-size-number) gives a floor from witnesses that vary with the size. [PR157 and PR158](#selecting-the-vacuum) give sufficient tests for the charges and the heat, and [PR159](#selecting-the-vacuum) shows that varying witnesses alone do not give the ratio test. None supplies a rule.

**Leading unknown.** One rule from arbitrary categorical data that has the uniform slack of PR151, bounded heat and spatial marks together. None is known. A precise question towards it has two parts.

- Does some construction from the finite data of an arbitrary nontrivial unitary fusion category give a compact, continuously parametrised family of genuinely local self-turned transfers with one common heat bound and the size-dependent witnesses of [CF5](research/reconstruction/casimir-floor/proof.md#7-cf5-compact-families)?
- Which further mechanism in the same family gives the stronger ratio of PR151 and the spatial marks? CF5 gives neither, so this part needs its own argument. For the ratio, PR157 asks for a uniform weight and PR159.3 for a comparison of sizes with long passing windows.

**Active work, 23 December 2026.** Four lines are under way, all for arbitrary unitary fusion categories and all ordered by the [fixed point first](#fixed-point-first). They have no recorded result until a signed review and a register row exist.

- **Universal construction.** One local rule from the finite data of an arbitrary category.
- **Vacuum selection.** Why some rule passes the joint test with uniform slack and bounded heat, given what [PR157–PR159](#selecting-the-vacuum) do and do not supply.
- **Control of memory.** What a step has to remember of the eliminated states, which [PR155](#average-profile-and-transfer) leaves open.
- **Local geometry.** Spatial marks, their propagation and the turned cone for the same rule.

**Deferred or open since 22 December.** Each item keeps its own status.

- **Deferred and unreviewed.** Two directions for a conditional readout. One takes Virasoro moments under a supplied interaction and a finite-speed profile. The other takes a modular reconstruction of wedges under a supplied regular plane limit. Neither is a result, and neither addresses existence.
- **Paused.** PR147, a clock chain selected in advance, with no place in the current priority. It has no study and no register row.
- **Left open by PR145.** Whether a strictly positive turned interaction with (H) and (G) must have $Q=1$, and hence preparation (I).

**Ultimate goal.** [PR0](#direct-reconstruction-conjecture) asks for one fixed finite-range interaction chosen from any nontrivial unitary fusion category, with the same ground subtraction and time convention in every puncture. The [group-theoretical case PR69](research/reconstruction/group-theoretical.md) and the [supplied-theory inverse theorem L94](#the-uniform-inverse-construction) remain reviewed. The all-category selection problem is open.

**What PR137 changes.** Take a nontrivial category and one fixed finite-range interaction with one common subtraction. Suppose the joint scaled energy has a uniform simple gap (G) and joint heat growth (H), meaning $\log\operatorname{Tr}e^{-sD_n}\le Cs^{-p_0}$ for $0<s\le1$ on all punctures together.

- Every charge then survives on any unbounded schedule. Every open arc has bounded coupons that send a fixed amount of the vacuum into a bounded energy band of each puncture. For reflected bonds the first strict test of PR10 suffices. So does (G) with the unit heat bound called (H) in the [Wilsonian section](#the-comparison-between-sizes). These two reflected versions are PR137.5, which uses PR10 separately. The general result PR137.4 does not.
- The separate bound on charged energies in PR1 condition 1 is redundant for nontrivial input. Preparation (I) need only be tested on one arc.
- With (II) and (III) the PR1 conclusions hold on the space reached from the vacuum. Adding (I) on one arc gives them on the full space. Hidden states as in [PR15](research/reconstruction/coexistence.md) remain possible without it.

PR1 and PR59 keep their reviewed statements. Results that cite (I) for other purposes still need it. PR137 takes (H) and (G) as hypotheses and proves them for no interaction, so the selection problem stays open. For dynamics read off a fixed point, these are the first two bounds to test.

**Two estimates, not one.** The gap does not supply the heat bound. By [PR140](research/reconstruction/gap-heat/README.md), a reflected interaction with both can be changed into one that keeps (R), the common subtraction and a uniform simple joint gap while its unit heat diverges at every aspect. The change doubles the strand, and the case of a simple strand is open. For reflected bonds the heat bound is equivalent to a low-temperature pressure law $u(T)\le C/T$ **together with** a bounded count of unit levels near the bulk line on one sequence of lengths with bounded ratios.

**Next decision.** From what single local rule, built from an **arbitrary** unitary fusion category, do the transfer, its vacuum representation and the marked operations come together? PR153 shows that consistent closed traces exist for every category, so closed traces alone cannot decide the choice. PR154 shows that an exact marked return, duality and the direct cone can still miss propagation. The first test of such a rule is [PR151](#the-joint-vacuum-test). Its transfers must be finite dimensional with the exact turn, keep the ratio $\pi_n(K)$ above one half with uniform slack and keep the bulk remainder bounded. No rule with this property is supplied for arbitrary data. By [PR156](#the-floor-for-the-finite-size-number) a compact continuous family with one heat bound needs only one common lower bound on $\gamma_n$ at infinitely many sizes, with witnesses that may vary, to contain one member with a floor for $\kappa_n$. This is weaker than the ratio test at that member, which still has to be shown. By [PR159](#selecting-the-vacuum) passing witnesses that vary with the size are not enough for it in trace class, and for positive definite local rules the question is open. The marks must then turn with the same rule. By PR155 an exact return of the complete unit trace with a nonzero finite-size energy forces the turned weighted rank to grow exponentially. So do not ask the complete ranks to stay bounded. The rule may retain a fixed set of variables, with a memory of eliminated states that grows with the scale. PR155 gives no estimate of that memory. An argument that ends with an invariant average still has to reach [one fixed profile and then one fixed transfer](#average-profile-and-transfer). PR152 gives conditional tests for the first of these steps, and no constructed rule is shown to meet their hypotheses. An argument that works for one category or one class does not answer any of this. Start with the [gaps](#fixed-point-first) and [the ordered questions](#next-analytic-steps). The [scale test](#the-comparison-between-sizes) and the [crossing map](#a-map-that-crosses-cuts) apply to a supplied interaction and remain available to check whatever is read off.

**Why this matters.** A rotation-invariant face can reproduce itself after compression and still have a massive physical limit. A critical neutral mode can coexist with confined fusion charges. A disappearing multiplicative defect can hide a whole discarded sector. Each has a separate test below. [Uniform repair](#small-implies-near) and the direct choice of a bond are secondary to the fixed point. The [Ising investigation](#reassessment-after-pr115-and-pr116) ended with the reviewed PR115 and PR116.

[Proof map](research/reconstruction/README.md) · [Review queue](#review-queue) · [Physical reconstruction](#physical-reconstruction) · [Formalisation handoff](notes/formalisation.md) · [18 December record](archive/2026-12-18/PLAN.md)

## The Wilsonian programme

*22 December 2026. These are the hypotheses, conclusions and open problems of the studies. Their reviewed scope is in the [register](research/README.md#reflection-positivity-and-wilsonian-blocking). The reports use local lemma numbers, so cite the PR number and section together.*

### What should be iterated?

The [leading problem](#fixed-point-first) iterates the transfer data themselves, with their charged insertions, and has no Hamiltonian among its inputs. The studies in this section solve a different problem. They start from a **supplied Hamiltonian**, which specifies microscopic locality, energies and the physical time scale. They use the **transfer operator** with boundary states, marks and closed sector traces to eliminate fluctuations. A generator compressed onto retained states and the logarithm of a compressed transfer can differ. The proposed comparison is on physical energies and outputs.

For an isometry $V$ from coarse to fine states put $\Phi(X)=V^*XV$, $P=VV^*$ and $Q=1-P$. With self-adjoint transfer $T$, the compressed powers $G_k=V^*T^kV$ satisfy
$$
 G_{i+j}-G_iG_j=V^*T^iQT^jV .
$$
The first discrepancy is the multiplicative-domain defect. At zero defect $T$ preserves the retained space. A complete calculation must still count histories entirely in $Q$. [L88 §1](research/filter-defect.md) adds transported defects. [A15 §2](research/annulus-overlap.md) measures the retained heat, the defect and the missing thermal weight. [PR127 §6](research/reconstruction/rg/wilson.md) keeps the return amplitudes by a resolvent and also keeps the closed traces. Some individual corrections lose positivity across a spatial cut.

| Step | What it supplies | What to check before using it |
|---|---|---|
| [PR117–123, clock and branching](research/reconstruction/clock/README.md) | Simultaneously minimising the local propagation terms faces a general obstruction. Coherent addition in a spatially turned bond allows hopping and trivalent splitting. | The selector in L94 carries prescribed dynamics with growing penalties and range. The fixed-density obstructions have different hypotheses. Even extensive branch activity can accompany a massive phase, by the reviewed PR123 P3. |
| [PR124, one face](research/reconstruction/rg/local.md) and [PR125, a square](research/reconstruction/rg/spatial.md) | Quantitative rigidity for balanced, strictly positive faces under time doubling. Freedom to make a neighbourhood of faces fixed by choosing a boundary isometry in a three-by-three square. | Exact symmetry at one width, positivity of the turned heat at all widths, and physical scale invariance are different statements. Check [A24 §5](research/turned-strip.md#5-is-the-turned-heat-positive-for-all-times). |
| [PR126, changing the ring size](research/reconstruction/rg/physical.md) | A cut left uncrossed at every step obstructs summable comparison back to a fixed ancestor under the stated spectral and preparation assumptions. [PR139](research/reconstruction/crossing-maps/crossing.md) gives a one-step test for maps that cross cuts. | A good single block compression can change the density. A comparison on recentered finite grids need not compose along an infinite ray. |
| [PR127–128, transfer and returns](research/reconstruction/rg/wilson-check.md) | For the reflected class, time-bin integration gives finite matrix product operators and a log estimate for the whole row. The time iteration fixes a family with the infinitesimal data supplied. | Keep the distinction between positive even spatial steps and the extra condition for a positive single step. Apply the interface correction in PR129 §10. |
| [PR129–130, both axes](research/reconstruction/rg/scale.md) and [rank estimates](research/reconstruction/rg/scale-check.md) | Reflected, nested reductions on all large even circumferences can reach a fixed physical time. A one-temperature heat bound controls boundary dimensions and interval entropy. | Cutoffs and boundary spaces can grow with the target. For local algebras use intermediate levels with shrinking angular collars and full-output control for marks and adjoints. Rank bounds alone give no complexity estimate. |
| [PR131–133, fixed spectra](research/reconstruction/rg/synthesis-check.md) and [PR134, sparse alternative](research/reconstruction/rg/selection.md) | Conditional fixed limits for both cylinder readings, retaining integer multiplicities. | The overlap estimate below is open. The sparse alternative needs both a shrinking-window test and a vacuum wave profile on the same unbounded subsequence. Neither argument establishes an all-size local dilation action. |
| [PR138, comparable sizes](research/reconstruction/sparse-wave/README.md) | Under (R), (H) and (G) on all late even sizes, the same two tests on one complete doubling sequence give all four PR1 conditions on every late even size. | One good size is not enough and there is no rate. The theorem on finitely many speeds has separate hypotheses and does not derive that the list is finite. [PR143](research/reconstruction/speed-support/README.md) replaces the list by (B), (F) and a finite count on one extraction. |
| [PR136, one ring at a time](research/reconstruction/scale-selection/response.md) | Under (R), (H) and (G), a signed number on each ring, averaged with weight $1/n$, replaces the maps between rings. A lower mean at most zero gives a dilation-fixed subsequential limit in every label. Below the ring size, (R) alone makes the vacuum energy response a positive mixture of linear dispersions at almost every logarithmic scale. | No new interaction is shown to pass. The version with two vacuum numbers needs $\limsup a_n$ below the lower limit of the scaled gap. The mixture may vanish, hold several speeds or drift, and it does not reach the ring size. |
| [PR140, gap and heat](research/reconstruction/gap-heat/README.md) | Doubled strands separate (G) from (H). An equivalent form of (H) under (R). | Both parts of the equivalent form are needed. The construction starts from an interaction with (R), (G) and (H). |

### The comparison between sizes

Use the full even schedule and the symmetric density of [PR10](research/reconstruction/pressure.md) with its quarter-turn hypothesis (R). Retain two global inputs. **(H)** bounds the unit heat trace at one fixed positive aspect. **(G)** gives a simple joint unit ground and a uniform positive gap above it in scaled units. The first strict weighted purity inequality in PR10 suffices for both. The gap is on the joint space even when the following measurement is made on the unit ring.

Take $D_{1,n}=n(H_{1,n}-e_n)$ on the unit ring, with $e_n$ the ground energy used in every puncture. For a fixed $b>0$, set
$$
 B_n=\frac{e^{-bD_{1,n}/2}}{\sqrt{\operatorname{Tr}e^{-bD_{1,n}}}},
 \qquad f_{n,q}=\operatorname{Tr}(B_n V_{n,q}^* B_{qn} V_{n,q}),\quad q=2,3 ,
$$
for isometries from size $n$ to size $qn$. Normalise on the full unit space **before** compression. On $n=n_0 2^a3^k$ with a fixed sufficiently large even $n_0$, the sufficient test is
$$
 \liminf_{L\to\infty}\frac{1}{2L^2}
       \sum_{0\le a,k<L}\ \sum_{q=2,3}(1-f_{n,q})=0 .
$$
Include both outgoing edges at the boundary. [PR133 SC1–3](research/reconstruction/rg/synthesis-check.md) compare this loss with the multiplicative defect, the missed weight and the optimised overlap on matched intermediate blocks. [PR132 D2](research/reconstruction/rg/dilation-check.md) gives a sufficient signed energy estimate. Under the hypotheses, a **subsequence** would have simultaneous dilation-invariant labelled traces in both orientations after removal of the common bulk term. This is stronger than fixing a convex average. Empty nonunit lists remain possible. Transport of charged operations, path consistency, local preparation and the one-speed test have additional requirements.

[PR131 DIL7a](research/reconstruction/rg/dilation.md) gives a separate consequence of (R), (H) and (G) alone. Each Galois conjugate of the dimension character labels a sector in which every fixed ordered energy stays bounded in scaled units. These labels generate the centre exactly when its only integral simple is the unit. This gives only the unit for integral inputs. [PR137.5](research/reconstruction/charged-recovery/survival.md#6-consequences) extends the bound to every nonunit label under the same hypotheses. Neither the overlap nor this survival argument proves that a chosen branching operation participates in the low-energy dynamics.

### A map that crosses cuts

*A tool for a supplied interaction. Since the correction of 22 December 2026 it is not the next goal.* The criterion is as follows. Let $W$ embed the retained open-energy states of a partition into blocks of about $q$ cells, as in [PR139 §4](research/reconstruction/crossing-maps/crossing.md#4-adding-a-crossing-unitary-to-open-energy-blocks). Find a puncture-preserving unitary $U$ on the coarse ring, local on shrinking collars, with $V=WU$ and
$$
 (1+V^*D_nV)^{-1}\le(1+d_n)\big((1+D_m)^{-1}+\delta_n'\big)
$$
for one fixed branching interaction, where $d_n\le Cn^{-\tau}$ and $\delta_n'\le Cn^{-1-\theta}$ on a geometric schedule. Together with the base test and blocks of width of order $n^\theta$, the reviewed PR139.4 and PR139.3 then give the joint gap and heat growth on the whole schedule. Locality on bounded bands gives one word net with time by PR139.5. Preparation, (II) and (III) remain.

- **One worked case.** [PR144](research/reconstruction/local-resolvent/README.md) constructs such a $U$ for the $\operatorname{Rep}G$ interaction of PR52 with a faithful pure permutation action on the bit layers, for late $m\to2m$ with $4\mid m$. That family was already solved. Signed actions, descents and new categories are not covered.
- **Locality is the content.** Without it the inequality for some $U$ only compares ordered eigenvalues.
- **Width bound.** By PR139.7 a bounded support width forces an error of order $1/n$ when the omitted local fraction satisfies hypothesis (9). The rate above then needs width at least of order $n^\theta$ for the omitted projection or its light cone.
- **High energies.** PR126 (53) is the case $\delta_n'=0$. It also imposes the low-temperature pressure condition of PR139.8, which PR1 does not list. With $\delta_n'\gg n^{-2}$ and $d_n$ bounded, the ordered comparison is automatic at fine scaled energies of order $n^2$.

**Haagerup calibration.** The nontrivial dimension conjugate singles out $b$ in the [L26 §3 character table](research/central-blocks.md#3-haagerup). Under the three assumptions DIL7a bounds every fixed ordered level there. The reflected branching trial still needs the joint gap and heat bounds. Keep this conditional prediction separate from the [winding upper bound](research/reconstruction/terminal-path.md) for different bonds.

## Reassessment after PR115 and PR116

*Record only. The [rule of 22 December](#fixed-point-first) replaces the priorities below.*

*21 December 2026. This section is an inventory of existing evidence. Nothing in it is a new theorem or a registered claim.*

**What the Ising bank settled.** Near the blocked Ising density, every small even interaction of fixed range needs the three tunings found for quadratic densities for the joint gap, heat and (III). The full PR1 count is open because (I) and (II) are open. The first tuning is the mass $c_*$. For quadratic densities a small refinement defect bounds the mass and cannot see the speed ratio or $b$ ([PR108](research/reconstruction/refinement-complex.md), [PR110](research/reconstruction/ising-wave.md)). For interacting densities a small defect bounds $n\lvert c_*\rvert$ ([PR113](research/reconstruction/density-repair.md)). Whether it constrains the other two tunings there is not established. The others are the speed difference and an improvement coefficient $b$. A lattice divergence changes $b$ and leaves every ring energy unchanged ([PR110](research/reconstruction/ising-wave.md), [PR115](research/reconstruction/energy-density.md), [PR116](research/reconstruction/energy-insertion.md)). On the tuned surface the uniform gap and heat bound hold. One ring measures the other two tunings. Open items are (I), (II) for all energies, interacting local maps, the fourth trace and every constant.

| | Evidence |
|---|---|
| **Transfers to a general $\mathcal C$** | The PR1 tests, PR59 survival and the PR17 comparison are categorical. So are the PR95 whole-space inequality at $p=1$ and the defect identities of the deformation complex. The telescoping identity of PR115.1 ⟨1⟩2 is universal. Its proof uses only translation covariance of the cyclic sum, which is degree 0 of the complex. A lattice divergence therefore leaves every ring energy unchanged and shifts the energy modes by an exact factor for any $\mathcal C$. Outside Ising there is no proof that this shift changes a coefficient visible in the wave test, or that a single-ring measurement detects one. That is only a hope. The proof of the reduction PR115.3 of (II) to a heat sandwich uses only $D_n\ge0$ and $\lVert E_{\ell,n}\rVert\le n^2\lVert h\rVert$. The spectral lemmas of PR111.4 and PR113 are also general: traces give gaps, and power sums give levels, with a sharp cluster loss. |
| **Depends on free or quasi-free data** | Exact diagonalisation and the Ramond-bottom mass detection (PR108–PR110). Maps by rotating a one-body symbol (PR109), rigidity of local Gaussian maps (PR114.8) and the shift symmetry of PR111. The convergent Grassmann expansion around a Gaussian fixed point (PR112, its marked form in PR116), the quadratic reference chain for every jet (PR113) and the free pair measure in (V) (PR110.2, PR115.2). No comparable expansion is available near a critical point that is not Gaussian. |
| **What branching must achieve** | Nonbranching mobile Haagerup dynamics fail the joint gap at $d>3$ (PR100, PR101). A coefficient-one branch changes the unit top extensively and is active on bounded bands (PR102). A reflected branching bond has strict finite-size margins and (II) on large multiples of four, also on an open neighbourhood (PR103, PR107). A uniform positive scaled $b$ gap requires the half-ring invertible-charge excess to be $O(1/\log M)$ (PR105). This is a necessary condition only, and the spectral lower bound remains open. Single local coupons cost at least $\exp(-C\,28^k)$ (PR106). For Fibonacci, PR99 excludes its specified synthesis images fixed in the fine unit-charge subspace. It does not prescribe a general alternative. The six seed moves cannot reach Haagerup, Asaeda–Haagerup, $2221$ or extended Haagerup (PR70). |
| **Missing** | A rule giving, from the finite data of every $\mathcal C$, a density with small defects at all depths, strict margins and nonzero stress. An analytic expansion or comparison around a non-Gaussian critical point. Local maps with summable whole-space losses outside the class excluded by PR99, together with a classification of local near-symmetries (PR114 §8). A way to determine the number of tunings for a general $\mathcal C$, which is unknown. (I) and (II) for all energies in the weakly interacting Ising family here. |

## Small implies near

*Work on the examples in this section is closed under the [rule of 22 December](#fixed-point-first). The general question stays open and is secondary to the fixed point.*

*Proposed on 19 December 2026. Nothing in this section is a theorem or a registered claim.*

Fix a nontrivial unitary fusion category $\mathcal C$, a generating site $Y$ containing the unit and an interaction range $k$. In the notation of [PR1 §1](research/reconstruction/principle.md#1-the-underlying-data), a tower consists of one density $h\in\operatorname{End}(Y^{\otimes k})$, its scaled energies $D_n$ on all punctures with the unit subtraction, and local synthesis isometries $V_n$ from the predecessor size $m$. Its generator defect is
$$
 E_n=D_nV_n-V_nD_m .
$$
There are two separate questions.

1. **A first approximation.** Does the finite data of every $\mathcal C$ supply a tower with small defects at every depth, strict spectral margins and a nonzero vacuum stress? No general rule is known.
2. **Repair.** Does every sufficiently good approximation have an admissible tower near it?

*22 December 2026.* Both questions now come after the [fixed point](#fixed-point-first).

*21 December 2026.* By user decision, question 1 led at that time, using approximations that genuinely use fusion branching. Question 2 continues alongside it. [Reassessment](#reassessment-after-pr115-and-pr116)

**Proposed repair statement.** Take a tower of any depth $L$ whose defect is at most $\delta$ at each step in a fixed physical norm. Suppose it has strict margins. For $\delta\le\delta_0$ there should be a tower on the same sizes with the following properties.

- One corrected density lies within $C\delta$ of the first. It is used at every scale and in every puncture, with the same unit subtraction and time convention.
- The new step errors are bounded by one summable sequence, chosen independently of $L$.
- The gates are local. Their widths may grow if the physical collars have a vanishing sum over the tail, as in [PR95 §5](research/reconstruction/refinement-energy.md#5-ascending-channels-time-and-ultraviolet-errors).
- The joint gap condition [PR95 (3)](research/reconstruction/refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin) and a positive lower bound on the vacuum stress survive with a fixed fraction of their margins.

The constants $\delta_0,C$ may depend on $\mathcal C,Y,k$, the size ratios and the margins. They must be independent of $L$, the ring size and the growing Hilbert space dimension.

**Choosing the norm.** The norm must weight outputs by energy, retain the full output and charge for discarded states. [PR96](research/reconstruction/wavelet-stress.md) has small stress errors on fixed energy bands and a growing defect on the whole space. [PR97](research/reconstruction/filter-tradeoff.md) shows that compression can look better while the full generator error persists. In its even NS setting it also gives a nonzero lower bound on the generator error for a fixed stencil and every isometry. The target is therefore summable error. Exact finite-dimensional Virasoro relations and exactly bounded gate widths are outside the hypotheses.

**What PR1 still requires.** The $p=1$ inequality of PR95 controls the joint gap and heat. Preparation on arcs (I), the energy modes (II) and one common speed (III) need their own estimates. Survival of every puncture follows from the joint gap and heat growth alone, by [PR137](research/reconstruction/charged-recovery/survival.md). A completed repair theorem must also deliver these inputs or say how they follow. [The four conditions](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input)

## The uniform inverse construction

> Every completely rational CFT (chiral or full, with trace-class heat) whose sectors realise $Z(\mathcal C)$ is an operator-algebraic scaling limit of local lattice models on fusion rings of $\mathcal C$, by one uniform prescription.

The reviewed vacuum prescription starts from a supplied conformal net and dynamics. Use the universal site of L48 and the finite-index time-zero input of L76, with a trivial second light ray for a diffeomorphism-covariant chiral net. The full input retains single-interval Haag duality, split, strong additivity, local spatial diffeomorphisms and the two positive light translations with their wedge inclusions. The local refinements, trace-norm heat limit, interval algebras and physical products and time follow from L38–L42 and L57. A22 gives a clock-free carrier under the same continuum hypotheses. [L48](research/universal-site.md) · [L76 and its review](research/reviews/rational-time-zero.md) · [L57](research/physical-time.md) · [A22](research/static-limit.md)

L49 additionally realises all chiral punctures with a common local interaction using Möbius covariance and sectorwise heat traces. L68 supplies state refinements and represented physical time under local diffeomorphism covariance. The neutral full result includes the fields that connect summands of its vacuum representation. Matching full-theory sectors to charged lattice punctures is a separate task. Keep target selection and fixed microscopic interactions in the direct construction programme. [Chiral inverse theorems](notes/inverse.md#chiral-sectors) · [Full-theory scope](notes/inverse.md#full-net-input)

The [L94 theorem](research/uniform-inverse.md) and [review](research/reviews/uniform-inverse.md) collect the common hypotheses and the spacetime conclusion. The construction permits sparse sizes, logarithmic interaction range in sites and growing couplings. The direct problem below fixes the microscopic interaction once.

**Why the clock is consistent with the new obstructions.** The propagation squares have a common zero. In [L14 (2)](research/mobile-sweep.md#3-energy-and-size) the Hamiltonian also includes the hopping $G$ and the supplied program $B$. The idle wave minimises $G$ at zero in the neutral convention. On the one-mark selector kernel its minimum is instead $b=2(1-Z^{-1})>0$, with $Z=1+(2N-1)\delta^2$. The scalar subtraction compensates for that mismatch in the compression. [L10 §2](research/mobile-selector.md#2-selecting-one-mark) · [L15 §2](research/sparse-sweep.md#2-kernel-and-uniform-gap-with-the-restricted-head) · [L41 §2](research/net-vector-lattice.md#2-selecting-one-offset-by-the-return-term)

## Direct reconstruction conjecture

**[PR0, open in general](research/reconstruction/principle.md#6-the-direct-reconstruction-conjecture).** From each nontrivial unitary fusion category choose a generating site containing the unit and a fixed finite-range Hermitian density. Use its translates at all sufficiently large multiples of a fixed integer, with the same unit ground subtraction and time scale in all punctures. A continuum Hamiltonian, target spectrum or clock programme is outside the input.

| Reviewed result | Exact scope |
|---|---|
| [PR69](research/reconstruction/group-theoretical.md) | Every nontrivial unitary group-theoretical input. A fixed range-three density works on all sufficiently large even rings with common physical scale $v=4\pi$. The rule selects from exact finite data and is algorithmic for exactly encoded algebraic coordinates. Its prescribed $N^N$ binary layers for global dimension $N$ can give a large site. [PR65](research/reconstruction/free-preparation.md) supplies even binary preparation. |
| [PR57](research/reconstruction/permutation-cups.md) | Faithful permutations of $r$ Fibonacci layers give a multiplicity-free site and equal charges $7r/10$ under the recorded analytic inputs. If the action is transitive and $r\ge3$, every generating site containing the unit in that equivariantization has dimension at least $1+\varphi^3>4$. |
| [PR44](research/reconstruction/annular-controls.md), [PR54](research/reconstruction/dominant-descent.md), [PR60](research/reconstruction/subcategory-transfer.md) | From a passing source, transfer through a supplied compatible Morita context, a dominant unitary tensor functor, or to a full nontrivial fusion subcategory, respectively. All preserve the common time and subtraction. Multiplicity-freeness need not survive. |
| [PR135](research/reconstruction/intrinsic/README.md) | Passing depends only on the set of bimodule classes of a nontrivial finite group extension. Every such extension of the ADE even parts below strand dimension two has range four on large multiples of eight at speed $4\pi$, except possibly over $A_7$ and $D_{10}$, under the R63 inputs of PR80.5. A category generated by one object of dimension below two whose $X\bar X$ generates the adjoint part also passes, outside three exceptional rows. The transport uses supplied critical seeds. |
| [PR70](research/reconstruction/closure-limits.md) | The six categorical moves from weakly integral, Fibonacci and half-$E_8$ seeds cannot reach Haagerup, Asaeda–Haagerup, $2221$ or extended Haagerup. Field containment works at arbitrary cup levels. The stronger exclusion allowing full subcategories at principal ADE levels needs the reviewed ancestry restriction. |
| [PR59](research/reconstruction/order-quantization.md) | Joint gap, heat growth and preparation imply uniform bounds on every puncture bottom along the given unbounded schedule. This implication uses neither the compressed energy bound nor the wave test. |
| [PR137](research/reconstruction/charged-recovery/README.md) | A separate strengthening of PR59 without preparation. It adds local coupons at bounded energy, unitary charged operations on the space reached from the vacuum, and the PR1 conclusions there under (II) and (III). |

The reconstruction conclusion preserves local products, physical time and the oriented word and regular-height inclusion on joint subsequences. The marked all-size comparison is a separate strengthening. [PR1](research/reconstruction/principle.md) · [PR17](research/reconstruction/comparison.md)

**19 December 2026.** [PR77](research/reconstruction/fluctuating-length.md) gives a fixed range-three interaction for the full Ising fusion category for either Frobenius–Schur sign. The multiplicity-free site is $1\oplus g\oplus\sigma$. Hopping conserves occupation, the number of two-strand cells. The counterterm $2/\pi$ cancels the solved strand bulk term and the coefficient $3/4$ matches the finite dispersion slopes in cell coordinates. The calculation uses no continuum spectrum and establishes the tests at those coefficients. [PR78](research/reconstruction/length-controls.md) compares arbitrary interval effects at the nearby discrete lengths. All nine punctures use the same unit subtraction and speed $4\pi$ on sufficiently large multiples of eight, with ray charges $3/2$ and reconstruction along joint subsequences. For the negative sign and this density, the [separate residue check](research/reviews/reconstruction/length-residue.md) gives a parity-lift state below the unit ground at sufficiently large $n\equiv4\pmod8$.

**19 December 2026.** [PR80–81](research/reconstruction/graded-transfer.md) transfer a homogeneous passing paired chain to a supplied faithfully two-graded category with a nontrivial even part. Require a self-dual odd generating strand of either pure sign, identical fine bonds at both positions, the paired reflection hypotheses, and PR1 at every sufficiently large even paired size. The output is range four on large multiples of eight, with speed $4\pi$ and each ray charge increased by one on simultaneous extractions. The density is tuned to the source bulk energy and speed; stability under coefficient changes is open. The examples with $1<d<2$ use the external R63 inputs, including A49 crossings, R47.1 pressure and R61.1 characters, and the A60.2 paired-to-diagram comparison. They include full $E_8$ at $289/145$ per ray from half-$E_8$ at $144/145$. The general transfer can use other passing paired inputs and has no dimension-below-two restriction.

**19 December 2026.** [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule) gives range-four dynamics for the stated Tambara–Yamagami families at speed $4\pi$ on large multiples of eight. Each elementary two-group coordinate uses the reviewed binary spin input. Each ternary coordinate uses the R63 paired cup estimates at dimension $\sqrt3$, including the external crossing input at cluster weight three. The elementary sites are multiplicity-free. The isotropic quotient transfer retains the sign and may introduce site multiplicities; it needs a passing quotient on its source schedule. The cyclic examples overlap [Theorem X](research/reviews/reconstruction/interaction-obstruction-check.md) for $n=u^2q$ with $q=1,2,3,6$, $n\ge n_0$ and its specified group of order 21. This is a different interaction on those categories, and $n_0$ is not computed. The first uncovered cyclic prime in this method is five.

## Next analytic steps

**23 December 2026.** The first two items lead, in this order. Both concern arbitrary unitary fusion categories. A step carried out for an example or a subclass counts as no progress. The [handoff](#current-handoff) records the lines now under way.

1. **Prove existence of a conformal fixed point for arbitrary input.** Use only the finite data of a unitary fusion category, with no fibre functor, group presentation or solved model. The transfer, its vacuum representation and the marked operations have to come from one local rule, since [closed traces can be solved without any](#what-closed-traces-leave-open). First find a reason, valid for every category, why some positive self-turned local rule passes the [joint vacuum test](#the-joint-vacuum-test) of PR151 with uniform slack and satisfies its heat bound. PR151 proves that this suffices for a simple joint vacuum in every closed limit, and supplies no such rule. PR156 gives a [compactness criterion](#the-floor-for-the-finite-size-number) for the weaker floor on $\kappa_n$. PR157–PR159 give [sufficient tests and the limits of compactness](#selecting-the-vacuum). The missing inputs there are a uniform weight in the unit vacuum on all central blocks, or a proved comparison between sizes with long passing windows. The marks have to be local for the same selection, and the memory of eliminated states may [grow with the scale](#average-profile-and-transfer). Then pass from an average over scales to one fixed profile, by the conditional tests of PR152 or otherwise, and from there to a fixed transfer with its marked words and closed amplitudes. The [handoff](#current-handoff) states a precise question towards the first step. The [gaps](#fixed-point-first) say what a proof must supply, including the return of marked products and the exclusion of massive and coexisting solutions by an argument that does not rest on the choice of variables.
2. **Supply the hypotheses of the readout, again for arbitrary input.** [PR149](research/reconstruction/transfer-readout/README.md) proves the implication under [listed hypotheses](#what-a-readout-needs). Missing for a local rule are the quarter turn with marks inside, a local first variation under a stretch, and duality with local preparation. By PR154 a return, duality and the direct cone do not give the turned cone, so the marked turn needs its own argument. Item 1 keeps priority, and a construction there should aim for these properties.
3. **Finish the review.** The [review queue](#review-queue) lists Theorems 4–6 of PR118 and the second readings that are still desirable. Use the reviewed studies only in the scopes of the register.
4. **Constraints on an interaction.** Items 4–6 concern an interaction that is supplied or has been read off. They are tests for later use and no starting point. The [clock selection conjecture, PR122 §10](research/reconstruction/clock/astra-followup.md) prescribes a pair of reflected bonds in advance, so it is not the current route. It specifies a family and simultaneous constraints. Compactness needs feasibility with common margins across every finite list of sizes. A path between massive regions may encounter coexistence. Three reviewed facts restrict such a bond.
   - Activity is not evidence of criticality. Density, mobility, splitting, an extensive cost of deleting the branch, (II) and a strict unit ground all hold in massive chains of [PR123 P3](research/reconstruction/clock/astra-opus-check.md).
   - Weak junctions on heavy sites confine. For one vacancy and positive turns, [PR141](research/reconstruction/clock/positive-turn.md) shows that a passing chain has a pair creation coefficient above $f/200$ or a four-leg block above $10^{-4}f$ in its stated norms. [PR142](research/reconstruction/clock/confinement-criterion.md) gives a test in explicit local budgets. Strong coherent junctions can also be massive, by PR122 R13.
   - A positive turn ties the hop to pair creation. A bond that conserves the number of occupied strands and hops cannot have a positive turn and lies outside the reflected class.
5. **Test scale selection.** For such an interaction establish (H) and (G) on all late even sizes, then prove or falsify the [mean overlap test](#the-comparison-between-sizes). By [PR130 G1](research/reconstruction/rg/scale-check.md), (H) is equivalent to a uniform count of ordered joint levels just above a cutoff made from two unit energies, over all late even sizes. PR133 SC2 reduces the product-map test to compact optimisations on matched blocks at each edge, with its [repair](research/reviews/reconstruction/rg/dilation/repairs.md). A proof must bound the sequence of optimal losses. Prove (H) separately from (G), since [PR140](research/reconstruction/gap-heat/README.md) shows that the gap alone does not give it. PR140.5 offers a pressure law with a sparse count as one route. The drift can also be tested on [single rings by PR136](research/reconstruction/scale-selection/response.md#5-a-scalar-test-at-one-aspect), with no map between sizes. If using the [sparse route](research/reconstruction/rg/selection.md), identify the common subsequence and prove both sparse inputs. By [PR138 SW5](research/reconstruction/sparse-wave/transfer.md#5-consequences), proving them on a complete doubling sequence gives PR1 on all late even sizes. The [crossing map](#a-map-that-crosses-cuts) is a second route to the comparison, with its own locality and rate requirements.
6. **Recover physical operations.** With (H) and (G), PR137 supplies survival and unitary charged operations on the space reached from the vacuum. Test (I) on one arc to exclude hidden states. Test the charged first-harmonic response of [PR122 §5](research/reconstruction/clock/astra-followup.md) with control of the high-energy tails, for one branch part fixed in advance by a categorical projection. [PR137.11](research/reconstruction/charged-recovery/response.md#13-the-proposed-test) shows that moving a multiple of the energy density into the part can reverse the verdict. Compare charged and neutral actions with adjoints across cuts. Check all remaining [PR1 conditions](research/reconstruction/principle.md#2-a-criterion-for-any-unitary-input), including preparation and one speed. A fixed cylinder spectrum alone does not establish PR0.

The [deformation complex](#the-deformation-complex) and [convex test](#the-convex-foothold) are the earlier repair programme. Use them where they address a concrete obstruction to the scale comparison. The [first deliverable](#first-deliverable) below records the Ising calibration, paused since 21 December.

### The deformation complex

Fix $\mathcal C$ and deform the dynamics and refinements relative to it. The proposed terms are as follows.

| Degree | Content |
|---|---|
| 0 | Redundancy. Unitary changes of cell and detail coordinates, scalars, the time scale, and lattice divergences $a\otimes1-1\otimes a$ in the density. [K14](research/finite-density.md) counts the remaining couplings. A divergence leaves every ring energy unchanged but can fail the wave test, so it is redundant for the energies only. [PR110](research/reconstruction/ising-wave.md) |
| 1 | Allowed changes. Hermitian finite-range changes of $h$ and local changes of the refinement maps and details. |
| 2 | Defects. The generator defect, failure of isometry or puncture preservation, and the energy cost of discarded states. |
| 3 | Identities among defects. |

For isometries the definitions already give two identities,
$$
 V_n^*E_n=E_n^*V_n,\qquad E_{n\leftarrow l}=E_nV_m+V_nE_m ,
$$
where $l$ precedes $m$ and $E_{n\leftarrow l}$ uses the composed map.

1. Write the linear maps between these terms, including the response of the unit ground energy. Prove that consecutive maps compose to zero at an exact tower. At an approximate tower bound the composition error by the defect in the chosen norm.
2. Separate defects removed by tuning finitely many coefficients of $h$ from defects that no allowed local change removes.
3. Test for a contracting homotopy on the remaining defects, bounded uniformly in size and preserving locality. Categorical averaging is the first candidate. [A13](research/annulus-cocycle.md) gives an explicit averaging proof for natural channel weights.

Davydov–Yetter vanishing and Ocneanu rigidity concern tensor data already supplied. They provide no first critical interaction and no estimate uniform in scale.

**Status in the Ising deliverable, 20 December 2026.** Item 1 is [PR108.6](research/reconstruction/refinement-complex.md#6-the-relative-deformation-complex). For item 2, [PR114](research/reconstruction/homotopy.md) §4 shows that at first order any even word forces exactly one shared coefficient, the mass, and that for $q_0$ part of the low-frequency projection is removed by no quadratic density and no tangent change of maps. For item 3 no compact group is available to average over. The time filter of PR114.1 takes its place and is an exact homotopy on a restricted complex, but it leaves a low-frequency residual and yields neither isometries nor local maps. At first order a prescribed density change forces a map change of at least $c\sqrt n$, so costs must be counted per cell. The uniform statements found are a nonlocal repair at equal speeds, a $\sqrt\delta$ obstruction to a linear rate at unequal speeds, and rigidity of local Gaussian maps up to a phase per puncture. For a general category one would need, in addition, a classification of local near-symmetries commuting with the energy, which the Ising proof takes from the linear action on Majoranas.

### The convex foothold

Fix the schedule, the analysis maps $U_n$, the detail numbers and cost, the unit vectors $\Omega_n$, the summable losses $\epsilon_n$ and the base margins of [PR95 §1](research/reconstruction/refinement-energy.md#1-one-refinement-step-and-a-finite-spectral-margin). Require each $\Omega_n$ to be an eigenvector of the unit energy sum, with eigenvalue $e_n(h)$. Then $e_n(h)$ is linear in $h$. At $p=1$ the comparison PR95 (1) and the base gap become affine matrix inequalities $F_n(h)\le0$. On a norm-bounded set of fixed-range densities they cut out compact convex sets. The question is whether one density satisfies them all.

1. **Finite alternative.** State and prove the separation argument on a finite list of sizes. When the vacuum equations have admissible solutions, the expected alternative to a common density is a list of positive matrices $W_n$ with total trace one and $\sum_n\operatorname{Tr}W_nF_n(h)>0$ for every admissible $h$. Treat an empty admissible set as a separate failure.
2. **Large scales.** Compactness should reduce failure on a whole schedule to a finite witness. If every tail of the schedule fails with the same margins, the witnesses can move to arbitrarily large sizes. Identify these escaping witnesses or exclude them by a uniform estimate.
3. **A Helly target.** If the admissible densities span $r$ real dimensions, a common point for every $r+1$ sizes should give one for the whole schedule. The $(r+1)$-tuples range over all sizes, so this supplies no bound on the sizes one must inspect.

No convexity is claimed when the maps or vacua vary, or for higher powers $p$. The wave test in PR95 uses $p=11$.

### First deliverable

The original calibration used the blocked Ising site and bank of [PR95 §4](research/reconstruction/refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width). It allowed small quadratic Majorana densities of fixed range, invariant under translation by one cell, and quadratic changes of the circuit. It included every puncture and the direction that dimerises the Majorana bonds. The table gives the original criteria.

| Outcome | Criterion |
|---|---|
| Success | An analytic theorem with explicit $\delta_0,C$ independent of depth. It names the coefficients to tune, keeps one density in all punctures and preserves the margins, collars and summable losses listed above. |
| Useful failure | A specified small defect for which every allowed correction grows with depth, needs unbounded range or closes a margin. A positive dual witness in every tail of the schedule also counts. Say whether a larger range, site or detail space removes it. |
| Incomplete | A formal linear calculation without a uniform norm bound, or checks at finitely many sizes. |

#### Status of the deliverable

*20 December 2026.* The success criterion is met for quadratic densities, with two reservations. For interacting densities of fixed range the mass part is met, with an additive error $n^{-\theta_1}$. The constants exist and are independent of depth and ring size, but they are not computed. The repair gives one nearby density and a newly built tower. The supplied maps need not be close to the new ones.

| Part | State | Next decisive test |
|---|---|---|
| Complex, obstruction and mass bound | Reviewed as [PR108](research/reconstruction/refinement-complex.md). One coefficient, the mass, is tuned by the two Ramond bottoms. The one-sided comparison alone fails: every massive density in the ball has nonlocal maps passing it with summable losses. A margin repairs this. | Whether local maps permit a weaker margin. |
| One corrected density and a local tower | Reviewed as [PR109](research/reconstruction/ising-repair.md). The correction is independent of size and depth. One local rotation of the one-body symbol transports the known bank, and it cancels between steps. The ball is very small and its radius is not computed. | An explicit radius. On the line $h_0+tw_1$ the squared bands are $4t^2+16(1+t)\sin^2(\kappa/4)$ and the same with $\cos^2$, so explicit inequalities could replace compactness. This is not carried out. |
| Closeness of the supplied maps | Reviewed in PR109.4. On fixed energy bands they agree with the new maps composed with $X$, where $X$ nearly commutes with the energy after an output cutoff. Without the cutoff no bound is uniform over finite towers. For local Gaussian maps [PR114.8](research/reconstruction/homotopy.md) shows that $X$ is a phase per puncture up to $C(\delta+\mathsf w+m^{-1})^{6/11}$. Arbitrary isometries admit only nonlocal repairs, which are not linear in $\delta$ at unequal speeds (PR114.3–PR114.4). | Whether non-Gaussian local maps are rigid up to a finite group, as conjectured in PR114 §8. |
| PR1 (II)–(III) and stress | Reviewed as [PR110](research/reconstruction/ising-wave.md). Three coefficients are needed. A lattice divergence of the mass word is the third, and no refinement defect can see it. | PR115–116 resolved the tuned wave test. The interacting all-energy estimate is paused. |
| Interacting perturbations | Reviewed as [PR112](research/reconstruction/mass-flow.md) and [PR113](research/reconstruction/density-repair.md) for every small even density of fixed range, no symmetry assumed. One analytic coefficient $c_*$ is tuned. A small defect bounds $n\lvert c_*\rvert$ up to an additive $n^{-\theta_1}$, and the repaired density has a uniform gap and heat bound. The symmetric family of [PR111](research/reconstruction/ising-trace.md) is the case $c_*=0$. For the energy modes on $c_*=0$, both [PR115](research/reconstruction/energy-density.md) and [PR116](research/reconstruction/energy-insertion.md) were proposed at the stop. *21 December 2026:* PR116 gives (V) and $(V_\times)$ and is reviewed, accepted by GPT-6.2 Sol and in a focused Claude Opus check. PR115 is reviewed after repairs checked across models. On a closed tuned subball, with PR116, (III) holds exactly when $b=0$ and $v_+=v_-$. The supplied maps, (I) and (II) are not addressed. | Stopped by user decision on 21 December 2026. See the [reassessment](#reassessment-after-pr115-and-pr116). |

#### The next decisive question

*Updated 20 December 2026.* The question posed here earlier, a tuned mass for perturbations without the symmetry of PR111, is answered by [PR112](research/reconstruction/mass-flow.md) and [PR113](research/reconstruction/density-repair.md) for every even word of fixed range. Two expectations of the earlier scoping changed. The window estimate holds with error $C_Xn^{-\theta}e^{C_Xu}$ for $4\le u\le\kappa_X\log n$, and the R splitting is read from about $\kappa\log n/\log\log n$ temperatures at once rather than from one cold trace, so no concavity argument is needed. A single level in a cluster of $m$ levels loses the exponent $1/m$, and this loss is sharp. One first-order fact from that scoping is kept because PR113 cites it. For $q_0=\gamma_0\gamma_1\gamma_2\gamma_3$ the coefficient of $w_1$ that equalises the two free R bottoms at size $n$ is $\tfrac12(3d_1-d_3)\lambda$ to first order, with $d_r=\tfrac2L\cot(r\pi/L)$ and $L=4n$. It exceeds the limit $8\lambda/(3\pi)=dc_*(0)[q_0]\,\lambda$ by $\lambda\pi^3/(480n^4)+O(\lambda n^{-6})$, so one counterterm cannot equalise the bottoms at every size. The scoping wrote $\Delta_n=b_+-b_-$, the reverse of PR113 (6). The PR113 review rechecks this expansion.

What remains for an interacting repair theorem, in order of leverage:

- **One speed and the improvement coefficient.** The repaired density can have a tilt, hence unequal speeds, which fail PR1 (III) for quadratic densities by PR14 and PR108. [PR110](research/reconstruction/ising-wave.md) found three coefficients for quadratic densities, of which the refinement defect sees only the mass. *Stopped 20 December 2026, 21:35 UTC; both studies proposed.* [PR115](research/reconstruction/energy-density.md) (GPT-6.2 Sol, unreviewed) defines the interacting improvement $b$ by a phase-free projected witness. It shows conditionally that the vacuum insertion estimate (V) gives (III) exactly when $b=0$ and $v_+=v_-$, with $\lvert b\rvert+\lvert v_+-v_-\rvert\le C(\tau_n+n^{-\theta})$ and nonzero stress. The sign of $b$ needs the cross estimate $(V_\times)$. At first order PR115 finds a contact from high pairs at the optical momenta. It is nonzero for $q_1=\gamma_1\gamma_2\gamma_3\gamma_4$, zero for tuned $q_0$ and zero on cell divergences. So $b$ is not determined by the spectral reference or by Gaussian normal ordering, although at first order it remains a single coefficient. [PR116](research/reconstruction/energy-insertion.md) (GPT-6.3 Astra) proves (V) and $(V_\times)$ by a marked extension of PR112 that stops before the last spatial scale, using cylinders of length up to $B_0\log n$. The [Sol review](research/reviews/reconstruction/energy-insertion.md) accepts it after two minor repairs and passes the temperature gate and the $q_1$ reconciliation with PR115. The advisor's required focused Opus check, covering G1, PR116.2–4, .6, .8 and G2, accepts it on 21 December 2026 ([report](research/reviews/reconstruction/energy-insertion-opus.md)). PR116 cites no PR115 result, so it is consistent with PR115.1 and does not use it. *21 December 2026:* PR115 is reviewed as well. The repaired PR115.4 ⟨1⟩2 classification was supplied by Sol, and its other repairs were cross-checked. So the interacting surface has the three tunings $c_*$, $v_+-v_-$ and $b$, and one ring measures the last two. The PR114 residual adds no leading obstruction at first order (PR115.4). The all-energy bound (II) is open. PR115.3 reduces it to $\lVert e^{-sD_n}E_{\ell,n}e^{-sD_n}\rVert\le C(1+s^{-1}+\lvert\ell\rvert)^2$ for $n^{-1}\le s\le1$.
- **Maps.** PR113 bounds the density only. Local refinement maps for an interacting density are open. The rotation of PR109 uses the one-body symbol. [PR114](research/reconstruction/homotopy.md) shows that the time filter gives no local maps, that at a fixed tuned density nonlocal band repairs exist with rate $n^{-2}+n^{-\chi/4}$, and that local Gaussian maps are rigid. Whether non-Gaussian local maps are rigid is open.
- **The fourth trace.** Parities above the R bottoms, and a tower at $c_*=0$ whose defects tend to zero, need the R trace with parity inserted. Its free value vanishes at zero mass.
- **Constants and rate.** No radius, $\theta$ or $\theta_1$ is computed. The error $n^{-\theta_1}$ is additive, so finitely many exact steps do not give $c_*=0$. A splitting differentiable in $c_*$ with error $n^{-\theta}$ would double $\theta_1$.

**Next decisive test.** *21 December 2026:* [PR116](research/reconstruction/energy-insertion.md) and [PR115](research/reconstruction/energy-density.md) are reviewed. By user decision the interacting Ising line stops here. The heat-sandwich bound of PR115.3 on full NS and R is recorded as the remaining analytic input for (II), and it is not started. The same holds for interacting preparation and maps. See the [reassessment](#reassessment-after-pr115-and-pr116).

#### Controls

Check every repair statement against known cases.

| Control | What the theory must explain |
|---|---|
| [PR95](research/reconstruction/refinement-energy.md), [PR96](research/reconstruction/wavelet-stress.md), [PR97](research/reconstruction/filter-tradeoff.md), [PR98](research/reconstruction/ascending-fields.md) | The solved Ising bank passes. The norm must accept its controlled errors and detect its whole-space stress defect. The energy primary of PR98 suggests a coefficient to tune. |
| [F1](research/fibonacci-tree.md), [PR99](research/reconstruction/detail-charge.md) | Homogeneous product splits and fixed unit-charge blocks miss the Fibonacci vacuum. A correct bond scaling factor must not hide this. |
| [PR100](research/reconstruction/mobile-winding.md), [PR101](research/reconstruction/unbranched-mobile.md) | The stated nonbranching mobile Haagerup bonds lose the scaled gap. Retuning inside that family must remain obstructed. |
| [PR14](research/reconstruction/families.md), [PR15](research/reconstruction/coexistence.md), [PR49](research/reconstruction/variational-selection.md) | Unequal speeds and a hidden component violate different PR1 tests. In the PR49 family the testing cost has infimum zero with no passing member. Name the violated repair hypothesis or the extra direction that restores it. |

**Passing to infinite depth.** A recursive, compactness or stable manifold argument must prove three things. Repairs of successive prefixes are compatible or differ by a summable amount. The accumulated changes leave the spectral and stress margins strict. Energy leaving the retained space is controlled on the whole space at every step.

**What a universal proof would still need.** The quadratic Ising theorem leaves open a first approximation for every $\mathcal C$, bounds for interacting corrections, and the remaining PR1 estimates. Record each gap in the report.

### Calibrations and secondary tasks

**Closed on 22 December 2026.** Examples and subclasses count as no progress on the arbitrary-category problem and are not used to test it. The list below records earlier plans and their decisive checks. Nothing in it is assigned. [The rule](#fixed-point-first)

| Task | Decisive check |
|---|---|
| Branching Haagerup gap | On the [reflected bond](research/reconstruction/branching-turn.md#4-a-rank-one-branching-turn-and-an-excluded-control) at $M=2N$, prove $\sum_{b=L,R}\tau(D_b(F)^*D_b(F))\ge (c/M)\tau(F^*F)$ with one $c>0$ for physical charged eigenmatrices and unit eigenmatrices off the ground. Both boundary actions enter, and the control shows that qualitative strictness alone is insufficient. Estimate the maximum Fourier mass $\chi$ in the [actual $b$ trial](research/reconstruction/branching-bond.md) for either bond as a separate upper-bound test. [PR104](research/reconstruction/branching-algebra.md) identifies the word and puncture algebras generated by individual links for both choices. The two-cut estimate still concerns the summed Hamiltonian. |
| Beyond the joint gap | Prove joint heat growth and preparation on physical arcs, including matrices mixing length or occupancy. The reflected branch satisfies PR1 (II); its short-word probability estimates leave angular-arc preparation open. Establish the vacuum wave at one common speed. The joint gap and heat growth already give bounded bottoms in every puncture, by [PR137](research/reconstruction/charged-recovery/survival.md). [Preparation](research/reconstruction/overlap.md) · [Wave](research/reconstruction/wave.md) · [Survival](research/reconstruction/order-quantization.md) |
| Broader positive sources | Seek an anisotropic Tambara–Yamagami source beyond the two- and three-group coordinates, starting with five, or a passing homogeneous paired source for a new graded input. Keep the paired hypotheses and source speed. [PR86](research/reconstruction/ty-transfer.md#5-scope-and-the-failed-minimum-dimension-rule) · [PR80](research/reconstruction/graded-transfer.md) |
| Order-four testbed | Locate a band change outside the excluded fixed small-field neighborhood, or prove the three compressed heat moments and off-support bound for a large-field bond. The charge-eight chiral constraints concern a separate existence question. [PR46](research/reconstruction/field-controls.md) · [PR53](research/reconstruction/compressed-dynamics.md) · [Chiral scope](#the-separate-chiral-candidate-at-eight) |

**Half-ring test on the reflected bond.** Use the reflected bond $T^\prime$ of PR103 (9) and PR102 (4) at $M=2N$ on sufficiently large multiples of four. In its unit ground state $\omega$, let $I_N$ project onto all invertible ordinary total charges of a contiguous $N$-site half. Put $R_M=(1+d^{-2})(\omega(I_N)-1/(1+d^2))$. For the actual unit and $b$ heat tops the common-unit deficit obeys $0<g_b=M(\Lambda_1-\Lambda_b)\le C/[R_M\log(2+MR_M)]$. A uniform positive scaled gap requires $R_M=O(1/\log M)$. If $R_M\log M$ is unbounded, $g_b$ tends to zero on a subsequence. If $R_M\ge c/\log M$ eventually for fixed $c>0$, the microscopic $b$ deficit has an $O(1/M)$ upper bound. These probability rates are open. The coefficient-one bond $T$ retains its separate PR102 Fourier trial. [PR105](research/reconstruction/branching-order.md)

**Local charged trials on the same reflected bond.** With $M=2N$, $N\ge5$, a single nonzero interval coupon $s:Y^k Fb\to Y^k$ applied to the unit ground has normalized microscopic mean deficit at least $\exp(-C\,{28}^k)$ for $0\le k\le N-2$, even when the coupon depends on $M$. A mean of order $1/M$ therefore requires $k\ge(\log\log M)/\log 28-O(1)$. A bound on the true $b$ gap still needs a spectral argument for general vectors. [PR106](research/reconstruction/local-branch-cost.md)

**Nearby reflected bonds.** [PR107](research/reconstruction/branching-stability.md) preserves finite-size unit leadership, the short-word and single-coupon estimates, and the half-ring comparison on a neighborhood of a cup perturbation of $T^\prime$. The radius is existential. Estimating the half-ring excess and the actual scaled charged gap is still the next test for this bond.

**What survives the earlier failures.** The PR87 pair-only bond has finite estimates, and PR90 and PR91 exclude its coefficients as a universal choice through specific examples. PR89 excludes a different strong-diagonal regime. Mobile hopping removes the requirement for a new pair event on every step of a winding, while the positive-turn hopping bound explains why this stronger hop is outside the reflected method. PR93 proves both terms have positive means over links on bounded scaled bands. PR100 rules out the scaled gap for the original density. PR101 shows that retuning its two positive moves and adding bounded occupancy-only potentials within its hypotheses cannot rescue it. PR84 and PR85 already bound the lowest $b$ energy from above in their respective older Haagerup models; balanced finite strictness does not control its scaled lower limit. [Pair-only obstructions](research/reconstruction/large-loop-bound.md) · [Strong diagonal regime](research/reconstruction/vacancy-order.md) · [Positive-turn hopping bound](research/reconstruction/turn-transport.md) · [Mobile bond](research/reconstruction/mobile-vacancy.md#1-the-bond-and-its-two-processes) · [Original winding obstruction](research/reconstruction/mobile-winding.md) · [Retuning scope](research/reconstruction/unbranched-mobile.md)

**Variational control.** The fixed-interaction cylinder mesh of [PR49 §2](research/reconstruction/variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences) uses, for example, even sizes $m_j=2j^2$ and spatial samples at $2m_j$, with $\mathcal D>1$ for PR10 T-C. The separate compact-family example shows why small moving defects alone are insufficient. [PR50](research/reconstruction/pressure-stability.md) transfers moving tests under two-sided pressure control, with interior compactness and uniform strict cylinder slack in its affine case. The spatial comparison includes $n$ and $2n$, so $c\le1$ and $C\ge2$ in its comparison window.

**Heat comparison for the PR93 bond.** The independently reviewed [PR93 heat supplement](research/reviews/reconstruction/mobile-supplements.md#s1-trace-comparison-and-the-uniform-heat-test) gives a sufficient criterion: control the normalized tilted zero-block heat and the sum of normalized zero-tilt heats over all nonnegative tag blocks, weighted by $d^k$, uniformly at scaled inverse times down to zero. This sufficient comparison is specific to the PR93 bond.

**Wavelets and primaries.** For a local refinement, test observable product intertwining and actual rescaled-generator intertwining separately, including the heat cost of discarded states. Then use products of scale-dependent compressions to look for a probe with nonzero physical form factors and a positive-mode Virasoro or Ward test. Reverse discovery of a primary in an interacting chain is open. F5 gives the original even NS benchmark with time. F1 shows that a bond factor of $3^{-2}$ can coexist with vanishing actual vacuum-image overlap, and PR15 controls hidden finite-energy states. [What the ascending maps measure](research/reconstruction/README.md#what-the-ascending-maps-measure) · [OAR](research/oar.md) · [F5](research/ising-limit.md) · [PR4](research/reconstruction/wave.md) · [PR15](research/reconstruction/coexistence.md)

The energy criteria and calibrations give different evidence. PR95 bounds the cost and heat of discarded states in the solved blocked-chain test. PR96 transports specified stress-mode products in full output norm on fixed neutral even NS bands, with a whole-operator obstruction along doubling. PR97 separates changing the fixed physical interaction from enlarging the gates: the fixed stencil's first gaps constrain the full generator error, even when compression looks better. [PR95](research/reconstruction/refinement-energy.md) · [PR96](research/reconstruction/wavelet-stress.md) · [PR97](research/reconstruction/filter-tradeoff.md)

**Whole-space refinement.** [PR95](research/reconstruction/refinement-energy.md) propagates the joint base margin and proves a heat bound at $p=1$ when the one-step lower inequality counts the discarded states and has summable losses. At $p=11$, decay of two specific local words, a supplied speed and exclusion of the first-harmonic near-speed resonance give a sufficient wave test. Local preparation needs a further estimate; in the all-large-even reflection setting the extra channel test gives the shrinking-window input. The two solved blocked Ising stencils calibrate these estimates. Identification of a primary in an interacting chain remains a separate problem.

**Physical stress on the F5 tower.** [PR96](research/reconstruction/wavelet-stress.md) supplies a separate result beyond the original F5 conclusion: the actual circuit intertwines fixed products of lattice stress modes on fixed neutral even NS energy bands in full output norm with error $O(N^{-2})$. Along doublings the whole-space stress defect instead grows at least linearly. A changed local density improves the physical energies to fourth order; fourth-order stress convergence also needs the separate chiral representative (8). That representative is used for the mode comparison. It is not identified with a physical continuity current for the changed interaction. Neither the Ramond sector nor an interacting-chain primary is supplied.

**Fixed-dispersion control.** [PR97](research/reconstruction/filter-tradeoff.md) proves a sharp $N^{-2s}$ full generator-intertwining error on fixed bands containing the first excitation for the optimal range-$2s-1$ Majorana stencil in the even NS F5 setting. The lower bound comes from the actual first gaps at the two sizes and applies to every isometry. The stencil and the actual F5 circuit attain the order. The separate periodic one-particle example has quadratic dispersion and $N^2$ scaling: the compressed comparison improves, while the full generator error does not vanish. This supplies a control for the wavelet direction without a result for interacting bonds.

**A solved primary selection on the F5 tower.** [PR98](research/reconstruction/ascending-fields.md) ascends fixed-coefficient centred four-strand bilinears in the physical heat quotient and obtains exact weights $1/2$ and $1/4$. Ward and vacuum form-factor tests identify the energy primary and separate its two derivatives from the two identity-family stresses. This is a fixed neutral even NS sector calculation, with no stationary finite channel or claim about other local fields. The next interacting test is to find a probe with nonzero physical form factors and verify its primary Ward data. [Ascending maps and controls](research/reconstruction/README.md#what-the-ascending-maps-measure)

**Interacting Fibonacci next test.** [PR99](research/reconstruction/detail-charge.md) excludes final fine images fixing even one proper contiguous block to unit charge, for any width and with internal entanglement allowed. The PR95 application requires a nonnegative predecessor energy. Test cut-crossing gates that mix the block charge against the fine vacuum and the whole-space energy comparison. The explicit local rotation can match one boundary bond expectation, leaving both comparisons open.

## The half-turn test

For fixed (R) bonds on all sufficiently large even rings, the reviewed unit route uses strict unit purity, shrinking-window preparation or a half-turn test, a common-speed wave test and the absolute order threshold below $\log 2$ for some fixed pair of separated windows. The wave can be tested by five static responses, with nonvanishing at the third harmonic and a comparison across independently large even sizes. When purity and shrinking-window preparation, or the two-temperature condition, hold on all sufficiently large even rings, order and static speed may be tested on a chosen unbounded even schedule. The conclusion then holds on that schedule. [Schedule supplement](research/reviews/reconstruction/velocity-schedules.md) Only the half-turn measurement can be restricted to multiples of 40. For an interaction without (R), the PR47/58 route still assumes its joint pre-gap estimates. [Unit criterion and static speed](research/reconstruction/neutral-reconstruction.md) · [Gap and survival check](research/reviews/reconstruction/order-cross-check.md)

The half-turn test excludes an appreciably nonconstant bit read with vanishing disagreement on opposite short arcs. The original PR13 reduction used both strict cylinder estimates; PR48 uses unit purity in their place. [PR67](research/reconstruction/thermal-preparation.md) can replace unit purity and preparation by the two-temperature inequality on the full interval algebra. Restrict the normalized global thermal square and fix the temperatures and arc before the size limit. A repeated thermal bit can have vanishing vacuum probability. The separate vacuum estimate excludes a repeated nonconstant vacuum bit when the unit ground is simple and uniformly gapped.

**19 December 2026.** PR43 gives a conditional shell criterion and Ising controls. PR65 proves even periodic shrinking-window preparation by finite covariances and gives fixed-arc preparation for equal-rate signed seams without a fixed-arc rate. Its even-schedule replacement does not change the odd-schedule PR43.3 argument or the other hypotheses of PR1. [PR43](research/reconstruction/annular-preparation.md) · [PR65](research/reconstruction/free-preparation.md)

The order observable measures relative entropy from deleting the charged operations between two windows. A nonunit zero forces a lower bound for each fixed separated pair under the stated pre-gap inputs. With the joint gap, heat growth and preparation, necessity gives an eligible fixed pair, not passage at every prescribed pair. The independently reviewed fixed-pair supplement S1 in the PR59 report gives a separate survival argument. [PR51](research/reconstruction/charged-order.md) · [PR58](research/reconstruction/order-gap.md) · [PR59 fixed-pair supplement](research/reviews/reconstruction/survival-supplement.md)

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

**19 December 2026.** [PR71](research/reconstruction/zero-algebra.md) gives the charged zero spaces a connected commutative special dagger Frobenius algebra structure under the PR47.1 pre-gap extraction hypotheses. For Haagerup, with a uniform simple unit gap and such extractions along every size sequence, the joint gap is equivalent to a strictly positive lower limit for the lowest scaled energy in puncture $b$. The categorical part of HJ29 ensures that a nonunit zero forces that puncture to have a zero. The test still needs the sequence hypotheses and a bound for one chosen interaction.

**19 December 2026.** [PR70](research/reconstruction/closure-limits.md) bounds what these seed constructions can reach. Starting from weakly integral, Fibonacci and half-$E_8$ seeds, all six categorical moves leave Haagerup, Asaeda–Haagerup, $2221$ and extended Haagerup outside the available outputs. The moves are Morita changes, dominant unitary functors, Deligne products, faithful finite-group extensions, equivariantizations and full subcategories. At arbitrary ordinary cup levels the all-move field statement is containment. Prime-field ancestry supplies exclusion when there are no full-subcategory moves. For standard principal ADE and weakly integral seeds, the stronger exclusion allows full subcategories provided none lies downstream of a Morita change or a general dominant functor other than de-equivariantization. These statements concern the reach of specified seeds and moves. Direct selection for the target categories remains open. [Scope recheck](research/reviews/reconstruction/closure-scope.md)

**19 December 2026.** [PR72](research/reconstruction/channel-transport.md) conditionally rules out the bare scalar response as the whole current in the stated Haagerup variant. The argument needs a positive lower limit of the simple unit scaled gap; it takes the size lower limit at fixed energy cutoff before removing that cutoff. It leaves the gap and purity of the bonds open, including the possibility of dressed effective spin degrees of freedom.

**19 December 2026.** [PR73](research/reconstruction/noninvertible-twist.md) gives a charged upper bound when a Lipschitz path of crossings on one strand satisfies both unitarities and the two-site bond identity, and its terminal lift contains the central unit. In the even-cell $S_3$ control the scaled deficit tends to $2\pi/9$, using the usual continuous $U(1)$ twist for a noninvertible puncture. A modified control has an exact charged zero. Exact-path rigidity concerns the specified single-strand endpoints; the limiting-density restriction needs the whole-trial hypotheses of §5. PR73 supplements C1 and C2 passed independent review. The path-regularity supplement C3 remains proposed pending its citation repair. [PR73 supplement review](research/reviews/reconstruction/twist-supplements.md)

**19 December 2026.** [PR74](research/reconstruction/winding-bound.md) identifies the flux punctures and the unit ground of the three-colour Potts chain. The two-sided order-$1/N$ estimate for both nonidentity classes, and the lower bound for every centraliser representation over those classes, use the two-direction critical crossing input at cluster weight three. The estimates cover all sufficiently large sizes. The equal-parameter path obstruction concerns only the two specified lifts and this bond.

**19 December 2026.** [PR76](research/reconstruction/interaction-rigidity.md) excludes the exact path for the two specified Haagerup seed bonds using the trivalent exchange. Its extension to a limiting density requires the stated density test. The balanced family reduces to a plain path on the full orientation, and unequal weights reduce to a path on the noninvertible label. The source gap and cylinder tests remain open.

**19 December 2026.** [PR79](research/reconstruction/twist-determinant.md) rules out the specified plain Haagerup lift path on the single-strand data needed by the balanced bond. Its determinant class can cancel for multiple copies. The obstruction does not rule out a conformal limit or another preparation mechanism.

**19 December 2026.** [PR75](research/reconstruction/biunitary-path.md) identifies the six phase orbits as connected components for crossings of one Haagerup $\rho$ with the specified fixed $X$. Both unitarities are imposed on the actual finite crossing maps. Compactness separates these components from the stated endpoint by a positive path defect, without a numerical margin. The exact certificate checks all 48 specified reductions, including 24 distinct ones. This local component calculation is separate from the determinant invariant of [PR79](research/reconstruction/twist-determinant.md).

**19 December 2026.** [PR82](research/reconstruction/auxiliary-stiffness.md) proves a strictly positive microscopic gap in puncture $b$ for the balanced PR76 Haagerup bond at every scheduled even size. The auxiliary twist curvature supplies a lower bound through the smaller of $1/(2N)$ and $\log((1+d_\rho)/2)$ times that response. Positivity supplies no uniform inverse-circumference lower bound. The small-size diagnostic suggests decay of the scaled response, without proving a rate. [PR85](research/reconstruction/annular-flux.md) proves the strict auxiliary inequality required by stiffness supplement S1 of the PR82 report.

**19 December 2026.** [PR85](research/reconstruction/annular-flux.md) computes the charge-zero gap of the balanced Haagerup bond as the exact finite pressure difference $G_N=P_N(D)-P_N(\mu)$, with the two weights $D=1+d_\rho$ and $\mu=1-d_\rho^{-1}$. On the inherited even schedule, the full microscopic gap in $b$ is at least $\min\{G_N,1/(2N)\}$ and at most $G_N\le C/N$ with the common unit subtraction. The pressure comparison uses the charge-zero annular matrix. The unresolved lower bound is whether $NG_N$ stays bounded away from zero.

**19 December 2026.** [PR83–84](research/reconstruction/terminal-path.md) realize a charged winding upper bound for the Haagerup tensor generator $b$. The exact finite path starts at two copies of its central crossing and ends at a noncentral auxiliary seam preserving an ordinary unit. The selected state lies in the actual $b$ puncture, with the original interaction and unit subtraction. On sufficiently large even rings the lowest $b$ energy is bounded above by a constant times $1/N$ for the cup-algebra bonds of PR84.3, including balanced and unequal couplings. This supplies the upper clause for that generator. PR82 gives strict finite positivity for the balanced bond, and PR85 gives its complementary pressure comparison; no uniform positive scaled lower bound is supplied. The trivalent and orientation-identified bonds are outside the path result. Supplement S1 of the terminal cross-check places the trial at charge zero for the stated PR76 bonds. Its supplement C1 only excludes the specific Ising sign crossing with the stated auxiliary and cup conditions. [Independent verdict](research/reviews/reconstruction/terminal-supplements.md)

**19 December 2026.** [PR87](research/reconstruction/vacancy-chain.md) gives a vacancy-and-pair-conversion family on all nontrivial inputs, with finite reflection, energy regularity and common-subtraction estimates. The prescribed coefficients (2) fail as a universal choice: [PR90](research/reconstruction/vacancy-obstruction.md) treats every tied minimum in its exponent-two pointed example, and [PR91](research/reconstruction/large-loop-bound.md) treats the positive-sign cyclic Tambara–Yamagami examples with the large-dimension and positive fusion witness hypotheses. These rule out the stated bond choice, while some overlapping categories have a different passing chain by [PR86](research/reconstruction/ty-transfer.md). The tiny adverse Haagerup diagnostic does not establish a gap failure at that dimension.

For this family [PR88](research/reconstruction/vacancy-flux.md) proves finite strict positivity in its stated setting. A positive lower limit for both scaled auxiliary gaps would supply the uniform joint gap, and the two bounds are necessary if a fusion eigenvalue is strictly between zero and $d$. At the Haagerup trial point those scaled estimates remain open. The [joined review](research/reviews/reconstruction/vacancy-cross-check.md) accepts the core theorems; its proposed S1 and S2 remain separate.

**19 December 2026.** [PR89](research/reconstruction/vacancy-order.md) excludes a separate strong-diagonal regime. Its exponentially small tilt gain requires $k\ge10^{14}$ and the specified coefficient and finite-history hypotheses. A positive proper fusion witness turns that estimate into gap failure. This gives no conclusion at the prescribed $k=1/4$.

**19 December 2026.** [PR92](research/reconstruction/turn-transport.md) bounds the end-to-end hop across a vacancy by the normalized pair-conversion matrix element divided by $\sqrt d$ for an occupied simple of dimension $d$. This needs positivity of the full turn. It is an estimate on a single bond and gives no winding or uniform gap bound.

## Subfactor testbed

*Record only. No further work on these examples is planned under the [rule of 22 December](#fixed-point-first).*

**18 December 2026.** Use [PR19](research/reconstruction/testbed.md) for the resolutions and source checks. The first interval length below counts original $Y=1\oplus x$ cells. The number of extra directions is the real dimension of the Hermitian complement of the internal Temperley–Lieb algebra there. Changing the site can change this number. Keep half-$E_8$ as the running positive control and PR0 as the goal across categories.

| Supplied example | First length and extra directions | Experiment |
|---|---|---|
| $3^{\mathbb Z_4}$ | 2 cells, 2 directions | Split $r_2$ from $r_1,r_3$. Use [ordinary closed heights](#the-order-four-experiment) at fixed nonzero field. |
| $2221$, classical Izumi–Xu | 2 cells, 17 directions | Known chiral control in the orientation of [Bischoff, Remark 4.8 p. 11](https://arxiv.org/pdf/1506.02606#page=11). Keep its complex conjugate separate. Withhold the chiral input when selecting the interaction. |
| Izumi–Xu near-group systems $\mathbb Z_4+4$ and $(\mathbb Z_4\times\mathbb Z_4)+16$ | 2 cells, 29 and 329 directions | Test estimates on the full repeated channel. Keep the two order-four systems distinct when using associators. Use the specified order-16 system in PR21. |
| Asaeda–Haagerup $\mathcal{AH}_2$ | 3 cells, 1 direction | Contrast $\alpha\pi$ and $\eta$ with categorical trace weights. Check the four-cell reflection construction and leakage from the bounded energy bands. |
| Extended Haagerup $\mathcal{EH}_2$ | 4 cells, 1 direction | Resolve the two depth-eight summands $P,Q'$ in the original principal even part. Compare with the other rank-22 centre above. |

### The order-four experiment

On $Y=1\oplus\rho$ the PR20 trial adds a fixed channel contrast on disjoint cell pairs. The ordinary closed-height test of PR31 seeks one dominant vacuum, an odd excitation at bounded scaled energy, local preparation and the wave response. [PR20](research/reconstruction/cut-bonds.md) · [PR31](research/reconstruction/closed-test.md)

| Date | Finding | Consequence for the fixed trial |
|---|---|---|
| 18 December 2026 | The zero-field chain retains only seven puncture labels at bounded scaled energy, with two nearly degenerate unit states. Shrinking fields do not repair the spatial comparison. | The uniform cup point and the measured weak window fail. [PR24](research/reconstruction/cup-cylinders.md) · [PR26](research/reconstruction/weak-channel.md) · [PR28](research/reconstruction/seven-punctures.md) |
| 19 December 2026 | With the cut held fixed, Hermitian transpose-invariant interior perturbations $tV$ with $\|V\|\le1$ fail throughout an existential interval $0\le t\le\eta$. The all-even scaled gap above the surviving band grows faster than $\log N$ at a fixed field; the uniform unscaled gap is dyadic. | The closed counts are 5, 8 or 13 at a fixed field. The next candidate needs to pass beyond this neighborhood. [PR46](research/reconstruction/field-controls.md) |
| 19 December 2026 | At large field PR53 gives a conditional obstruction and identifies the positive compressed bond on finite rings. | Test the dimension-weighted compressed heat divided by its bulk factor and by $\mathcal D$ at $bN,2bN,3bN$, and the off-support mass at $bN$ in both readings. No compressed phase presently passes those hypotheses. [PR53](research/reconstruction/compressed-dynamics.md) |

Use the [four-arm path matrices](research/reconstruction/four-arms.md) and [PR34 response threshold](research/reconstruction/ground-response.md) as independent controls. [PR21](research/reconstruction/matched-loops.md) shows why equality of cup-only vacuum measurements cannot replace the word and puncture tests.

### The separate chiral candidate at eight

**18 December 2026.** [PR35](research/reconstruction/order-four-characters.md) gives all possible unflavoured character vectors at $c=8$ with the order-four data and a unique weight-zero vacuum. [PR36](research/reconstruction/order-four-positivity.md) proves all three pass nonnegative integrality. Under the unitary VOA and labelled Zhu hypotheses of [PR37](research/reconstruction/order-four-currents.md) only $x=0$ survives. The vacuum begins $q^{-1/3}(1+4q+65q^2+460q^3+\cdots)$. The currents form $\mathfrak{sl}_2$ at level four and one abelian direction normalised to squared length ten. See the [guide](notes/order-four.md), [quartic restrictions](research/reconstruction/order-four-quartic.md) and [ambient lattice](research/reconstruction/order-four-lattice.md). Realisation remains open. Do not feed these chiral characters into the PR20 Hamiltonian.

**Next construction test.** Work in the lattice $L=\{m\in\mathbb Z^8:\sum m_i\in4\mathbb Z\}$. Start with the four fixed currents, the conformal vector and the [charge-five pair](research/reconstruction/order-four-fields.md#2-two-charged-fields-and-their-products). Determine the remaining multiplets in [PR40 (1)](research/reconstruction/order-four-fields.md#1-the-weight-two-space) by imposing closure of their singular products, starting with the unique charge-four singlet line. Test against the [stress split](research/reconstruction/order-four-coset.md). An extra current or an extra weight-two state rules out the proposed choice. A consistent low-grade space still requires all products, strong rationality and ribbon equivalence.

**A second route.** In the separate order-two extension, [PR42](research/reconstruction/order-four-rank-four.md) determines the commutant of the charge-four Virasoro algebra. It is the rank-four lattice theory of determinant 25 in (1) there. Determine the complementary charge-four theory and the allowed extension of their product. Keep the order-two extension separate from the order-four fixed lattice inside $E_8$.

**Separate comparisons.** PR16 identifies the full-sequence unmarked closed height net for the Fibonacci and half-$E_8$ cup controls under its hypotheses. It leaves the marked charged comparison to the extra joint table condition. The charge-eight order-four analysis constrains candidate characters, fields and products; a VOA construction and the full ribbon identification remain open. The [formalisation guide](notes/formalisation.md) tracks reviewed statements and their source pins independently of these existence questions. [Unmarked closed heights](research/reconstruction/minimal.md) · [Marked comparison](research/reconstruction/comparison.md)

## Review queue

The [register](research/README.md) governs mathematical status. The 22 December reviews closed PR117 and PR119–144 in their recorded scopes. They also accepted PR148.1–8, PR149, PR150.1–14, VR0–VR6 of PR151, PR152.1–6, PR153.1–4 with R1–R3, PR154.1–6 with S1–S2, PR155.0–3, and CF0–CF6 with Lemma R of PR156. The 23 December reviews accepted PR157 A–E with R1, PR158 S and T with P1, P1.1, P2 and P3, and PR159.0–6, with their guides. The present guide of PR151 contains no proof and was not refereed separately. PR150 is closed and needs no further reading. A review of a universal argument for the fixed point comes before every row below. Proposals that treat an example, a subclass or a supplied interaction have no priority and count as no progress on the arbitrary-category problem. The first rows below are what they left, together with the new proposals PR145.1 and PR146. The later rows retain the older queue.

| Proposals | Scope still to verify |
|---|---|
| [PR118 §§3–5](research/reconstruction/clock/neon.md) | Theorems 4–6 in full, with the qualifications of PR122. No reviewer has checked them line by line. |
| [PR117 J1–J4](research/reconstruction/clock/astra.md), [PR121 C1](research/reconstruction/clock/neon-critical.md) | Accepted after one reading each of J1–J4 and of the arrow count of the mixed block in C1. A second reading of both is desirable. The nonpointed remark after C1 is unchecked. |
| [PR145.1](research/reconstruction/vacuum-exhaustion/stability.md) | Not yet read by another model. Check Lemma M ⟨1⟩2 and step ⟨1⟩1 of PR145.1 first. Auxiliary, so it has no priority over the fixed point. |
| [PR146, lemma J](research/reconstruction/ring-response/README.md) | Not yet read by another model. Check step ⟨1⟩1 / ⟨2⟩2 first, which extends the turned reading of PR11 W1 to one coupon in every period. Auxiliary, with no priority over the fixed point. |
| [PR124, small sizes](research/reviews/reconstruction/rg/geometry/local-repairs.md) | A new argument by GPT-6.2 Sol extends the period exchange of Output 10.3 below $n,m\ge3$. It needs a check by another model and is not in the register. |
| [A89](research/intermediate-rigidity.md), [A90](research/full-cup-limit.md), [A91](research/fusion-phase.md), [A92](research/full-charge-limit.md) | Rigidity, adjacent sizes, phase choices and simultaneous marked charged products |
| [R66](research/commuting-sectors.md), [R67](research/chiral-parts.md), [R68](research/virasoro-branches.md), [R69](research/golden-spectrum.md), [R70](research/exceptional-rays.md), [R71](research/exceptional-spectrum.md) | Chiral extensions, matching and individual puncture spectra. PR16 does not use this chain. |
| [R72](research/massive-rows.md), [R73](research/square-interfaces.md), [A109](research/cellular-charges.md) | Uniformity in arrow flux, torus periods, rank-two contributions and winding on squares |
| [C2](research/particle-current.md), [C3](research/current-compression.md), [C4](research/sum-current.md) | One-site conserved endpoints, placements, partial traces and twist signs. These labels belong to the older current studies. |

[L2](research/golden-lines.md#4-physical-endpoints-and-actual-boundaries) on actual boundaries and [T8](research/branching-coset.md) on coset selection remain open. Retain the distinction between an open conjecture and a proof awaiting review.

## Decisions across projects

**23 December 2026, research resumed, and tests for selecting the vacuum.** Research on arbitrary unitary fusion categories is active again, with [four lines under way](#current-handoff). [PR157 and PR158](research/reconstruction/charged-fold/README.md) and [PR159](research/reconstruction/moving-witness/README.md) are reviewed for every nontrivial unitary fusion category. A [charged level stays above the vacuum](#selecting-the-vacuum) if a lower part of the half-ring return, admissible on all central blocks, keeps a uniform weight in the unit vacuum, with a uniform unit gap and crossing loss. Heat and a unit gap do not ensure that weight. A strict square trace on a full arithmetic progression bounds the heat, with a threshold that excludes ordinary conformal limits for large global dimension under the stated normalisation. Moving witnesses in a compact family do not by themselves give one passing member. No rule is shown to pass these tests with a nontrivial limit. The order of work and the restriction to arbitrary categories are unchanged. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, a floor for the finite-size number.** [PR156](research/reconstruction/casimir-floor/README.md) is reviewed for every nontrivial unitary fusion category. For exactly turned positive transfers with bounded heat on one doubling orbit, $\kappa_n$ stays above a [threshold set by the category and the heat bound](#the-floor-for-the-finite-size-number) or decays faster than every power. In a compact continuous family with one heat bound, one common lower bound on $\gamma_n$ at infinitely many sizes, with witnesses that may vary, gives a single member with the floor. It gives no family, no simple joint ground and no marks, and the slack of PR151 does not follow at that member. The priority of one local construction with that slack and local marks is unchanged, as is the restriction to arbitrary categories. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, averages, fixed profiles and the cost of an exact return.** [PR152](research/reconstruction/coherent-return/README.md) and [PR155](research/reconstruction/finite-return-rank/README.md) are reviewed. PR152 gives conditional criteria for a fixed vacuum profile inside a family invariant under all scale factors. It constructs no fixed theory, and invariance under doubling alone is not enough for it. PR155 shows that an exact return of the complete unit trace with a nonzero finite-size energy needs an exponentially growing turned weighted rank. Fixed retained variables with unbounded memory stay possible. Work therefore seeks [one local selection](#average-profile-and-transfer) that passes PR151 with uniform slack and carries local marks, with memory that may grow with the scale. The order of work and the restriction to arbitrary categories are unchanged. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, closed traces settled and separated from locality.** [PR153 and PR154](research/reconstruction/rectangular-traces/README.md) are reviewed for every nontrivial unitary fusion category. The closed trace conditions of PR149 RT3 can always be met, so finding consistent traces is no longer a goal in itself. A return, duality and the direct cone do not give the turned cone. Work therefore concentrates on one local rule that supplies the [transfer, the vacuum representation and the marked operations together](#what-closed-traces-leave-open). The finite-dimensional local rule and the uniform slack asked for by PR151 are still missing. The order of work and the restriction to arbitrary categories are unchanged. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, a test for the joint vacuum.** [PR151](research/reconstruction/vacuum-return/README.md) is reviewed for every nontrivial unitary fusion category. It replaces the question of what forces a simple joint vacuum by one uniform strict inequality between unit traces, once the heat is bounded along a doubling orbit. The open question is now [why some rule from arbitrary data passes](#the-joint-vacuum-test). The result concerns closed traces and constructs no fixed point. The order of work and the restriction to arbitrary categories are unchanged. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, arbitrary categories only.** The project owner made a binding correction. Only analytic results for arbitrary unitary fusion categories count towards the current problem. Every example and every subclass counts as no progress, and the owner named $\operatorname{Rep}G$ explicitly. There is no further work on them. The order of work stays fixed point first. Current research asks what forces a simple joint vacuum (PR151) and how one actual fixed theory rather than an average over scales can exist (PR152), beside independent analytic attempts at the whole problem. None had a result at the time of this entry. [PR150](research/reconstruction/branching-return/README.md) was complete when the correction came. It is recorded as a closed calibration for $\operatorname{Rep}G$ and is no gain towards the target. PR148 is background on a restricted class, and PR149 stays a conditional readout. This entry replaces every earlier instruction to test, calibrate or experiment on particular categories. No review status changes, and PR0 stays open.

**22 December 2026, a conditional readout.** [PR149](research/reconstruction/transfer-readout/README.md) states which properties of a fixed transfer give one generator, all charges and a local conformal vacuum net, and proves the implication. At the time of this entry none of the marked, duality or density hypotheses was verified for a constructed record. The order of work is unchanged. The fixed point comes first, with PR150 active at the time of this entry. The [missing steps](#what-a-readout-needs) are now targets for any construction. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, a first conformal fixed point.** [PR148](research/reconstruction/transfer-existence/README.md) constructs a conformal fixed point of the marked transfer step for untwisted finite abelian input, with the auxiliary choices listed under [what the first class shows](#what-the-first-class-shows). The order of work is unchanged. Existence for noninvertible fusion came first and was assigned to PR150 at the time of this entry. The readout is a conditional implication. No status of an earlier result changes, and PR0 stays open.

**22 December 2026, correction of direction.** The project owner corrected the order of work. The purpose of the Wilsonian argument is to infer the existence of a conformal fixed point, as a transfer operator, and then to read the theory off it. Testing Hamiltonians chosen in advance was not the goal. [Fixed point first](#fixed-point-first) states the unknown, the gaps and what does not count. PR148 takes the existence problem and PR149 the readout. PR147, which preselected a clock chain, is paused. The crossing map of PR139 stays as a tool. The owner then fixed the meaning of the [Wilsonian step](#fixed-point-first). Fine-graining defines the theory up to a UV cutoff, a change of scale moves details above it, and integrating them out returns to the same reference variables. A continuum limit with growing edges alone does not close this loop. This replaces the priorities in the entries below. Mathematical results, their scopes and their review statuses are unchanged, and PR0 stays the ultimate goal.

**22 December 2026, earlier entry.** The exploration moved from exact clock coherence to [reflection-positive integration of fluctuations](#the-wilsonian-programme). Keep the original local generator and the two transfer readings. Measure return amplitudes, missed states and physical products. The conjectural comparison between sizes is the next test of a category-derived interaction. Independent reviews of both collections were integrated later the same day, in the scopes of the [register](research/README.md). PR137 then removed preparation from the proof that every charge survives. The first target for a candidate interaction is therefore the joint gap with joint heat growth, in all punctures and with one subtraction. PR140 shows that these are two separate estimates. A [local map that crosses the cuts](#a-map-that-crosses-cuts) was then the proposed next goal. PR0 stays open.

**21 December 2026.** After PR115 and PR116 the user stopped the interacting Ising line and asked for a reassessment of what is missing for all fusion categories. The new broad priority is a categorical mechanism producing approximate critical dynamics that genuinely use fusion branching, pursued alongside uniform repair. The all-energy heat sandwich, interacting preparation and interacting maps are not started. Past results and review statuses are unchanged. [Reassessment](#reassessment-after-pr115-and-pr116)

**19 December 2026.** The user made the [joint compatibility theory](#small-implies-near) the top research priority within PR0. The branching, half-ring, half-turn and individual-bond tests became calibrations. Past results, their review status and the separate L94 theorem are unchanged.

**18 December 2026.** The common inverse construction is a reviewed achievement. PR0 is the active goal. Focus on analytic inequalities, with no large numerical searches. Previous studies are available as tools and controls. The [archive](archive/2026-12-18/README.md) records the superseded work plan, including failed approaches and earlier decisions.

The coordinator updates this handoff and the [claim register](research/README.md) when results land. Record the precise hypotheses, verdict, failure mode and next decisive test. Follow [AGENTS.md](AGENTS.md) for proof and review conventions and the [README](README.md#running-the-checks) for checks.
