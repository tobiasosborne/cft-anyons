# Reconstruction tests on the unit ring

*19 December 2026. PR68, proposed consolidation by GPT-6.2 Sol. Section 4 depends on [PR67](thermal-preparation.md).*

For fixed bonds that satisfy the finite reflection condition, four measurements on the unit puncture are equivalent to the [PR1 hypotheses](principle.md#2-a-criterion-for-any-unitary-input). They test heat purity, local preparation, order between two windows and the response to three spatial harmonics. The response determines a common physical speed. The gap and bounded lowest energies in all punctures follow from these measurements.

## 1. The finite ring

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category in [A1](../annulus-lattice.md) conventions. Write $\mathcal D=\sum_{a\in\operatorname{Irr}\mathcal C}d_a^2$ for its global dimension and $F:Z(\mathcal C)\to\mathcal C$ for the forgetful functor. Choose a fixed symmetrically self-dual strand $u$ with a standard cup $R:1\to uu$ satisfying $R^*R=d_u$ and both zigzags with this same cup. Require that a cell $Y=uu$ contains the unit and generates $\mathcal C$. Take fixed Hermitian bonds $A,B\in\operatorname{End}(uu)$. For the rightward spherical turn $S$ of [A24 §1](../turned-strip.md#1-the-cut), with $S(1)=RR^*$, impose
$$
        S(A)\ge0,\qquad S(A)RR^*=0,\qquad S(B)=S(B)^*.                  \tag{R}
$$
Use the full schedule of sufficiently large even numbers $n$ of whole cells. Put $A_j$ inside cell $j$ and $B_j$ between cells $j$ and $j+1$, with the periodic action of [A1–A2](../annulus-lattice.md#2-results). Use the symmetric energy density
$$
        h_j=-B_j-\tfrac12(A_j+A_{j+1}),\qquad L_n=-\sum_{j=0}^{n-1}h_j .
$$
The common energy zero is obtained by taking $\Lambda_n=\max\operatorname{spec} L_{1,n}$ on the unit ring $K_{1,n}=\operatorname{Hom}(1,Y^n)$. Write $D_{p,n}=n(\Lambda_n1-L_{p,n})$ on the puncture $K_{p,n}=\operatorname{Hom}(Fp,Y^n)$ for each simple $p$ of the centre, and $D_n=\bigoplus_p D_{p,n}$. All measurements below are on $K_{1,n}$. A word on a connected segment $J$ uses the full algebra $\operatorname{End}(Y^{|J|})$ in its unit representation, with $|J|$ counting cells. Use circumference one for angular lengths and the $D_{1,n}$ units for all inverse temperatures. Denote the unit heat trace by $Z_n(b)=\operatorname{Tr}_{K_{1,n}}e^{-bD_{1,n}}$, its normalised heat state by $\omega_{n,b}$, and the state of a unit ground vector $\Omega_n$ by $\omega_n$.

## 2. Four measurements

The specialization in §4 combines the first two measurements into a single comparison at two temperatures on one of the order windows.

**Unit heat purity (U).** For some fixed $b_+>0$ require
$$
                  \liminf_{n\to\infty}\frac{Z_n(2b_+)}{Z_n(b_+)^2}>\frac12 .       \tag{U}
$$
This gives a simple unit ground for all sufficiently large sizes.

**Local preparation (S).** At some fixed $b>0$, require
$$
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
 \sup_{\substack{J\ \text{consecutive},\ 0<|J|\le\epsilon n\\
                   0\le Q\le1,\ Q\in\operatorname{End}(Y^{|J|})}}
                 |\omega_{n,b}(Q)-\omega_n(Q)|=0 .                                \tag{S}
$$
The supremum includes all locations and size-dependent effects. The parameters $b,b_+$ may be chosen separately. Alternatively, choose a fixed arc $I_*$ of length strictly between zero and half a turn and one fixed $b>0$. If $\alpha_n$ is translation by exactly $n/2$ cells, require for every $0<\delta<1/2$ a $c_\delta>0$ such that at all sufficiently large tested sizes
$$
 \omega_{n,b}\big(P(1-\alpha_n(P))\big)\ge c_\delta\qquad
 \text{for every word projection $P$ in $I_*$ with }
                    \delta\le\omega_{n,b}(P)\le1-\delta .                          \tag{H}
$$
Only this half-turn measurement can be restricted to sufficiently large multiples of $40$. The other tests use the even schedule.

**Order between two windows (O).** Choose two fixed nonempty windows $I_1,I_2$ with disjoint closures and two complementary gaps $J_1,J_2$ of positive length. Round the four cuts to cells. Each segment word contains all simple objects for sufficiently large sizes. Restrict the **vector state** $\omega_n$ to the join of the full word algebras of $I_1,I_2$. For window words $X_1,X_2$, the block $(a,b)$ acts on $\operatorname{Hom}(a,X_1)\otimes\operatorname{Hom}(b,X_2)$. Let $\rho_{ab}$ be the reduced density in that block with respect to the ordinary matrix trace. The block traces sum to one. Form
$$
 \widehat S_n(I_1,I_2)=\sum_{a,b}
                 \big[-\operatorname{Tr}(\rho_{ab}\log\rho_{ab})
                         +\operatorname{Tr}(\rho_{ab})\log(d_a d_b)\big],
 \qquad f_n(I)=\log\mathcal D+\widehat S_n(I_1,I_2)-\widehat S_n(J_1,J_2),
$$
using the analogous restriction on the two gaps, natural logarithms and $0\log0=0$. By [PR51.1 (2)](charged-order.md#1-two-windows-and-the-charge-between-them), $f_n(I)$ is the relative entropy on the commutant of the two gap algebras. It compares the vacuum there with the vacuum composed with the conditional expectation that deletes charge transfers between the windows. The test is
$$
                       \limsup_{n\to\infty} f_n(I)<\log 2                          \tag{O}
$$
for **some** such pair fixed before the size limit. The strict margin uses the absolute entropy. Necessity asserts existence of a pair, obtained by choosing sufficiently short windows of fixed positive lengths.

**Static energy response (V).** Work entirely on the unit ring. For $m=\pm1,\pm2,\pm3$ form $E_{m,n}=n\sum_{j=0}^{n-1}e^{2\pi i mj/n}h_j$ and let $R_n$ be the inverse of $D_{1,n}$ off its ground line, zero on that line. Define
$$
 M_{k,m,n}=\tfrac12\sum_{\sigma=\pm1}
        \langle E_{\sigma m,n}\Omega_n,R_n^k E_{\sigma m,n}\Omega_n\rangle,
$$
$$
 \begin{gathered}
 K_{2,n}=M_{1,2,n},\qquad K_{3,n}=M_{1,3,n},\qquad
 F_n=M_{3,1,n},\quad J_n=M_{3,3,n},\quad Q_n=M_{5,3,n},\qquad
 A_n=(32K_{3,n}-72K_{2,n})/5 .
 \end{gathered}
$$
An odd power $2j+1$ pairs the $j$th and $(j+1)$th inverse iterates of the same projected source, so each harmonic and sign takes at most three successive solves on $\Omega_n^\perp$. Require
$$
 \begin{split}
 F_n&\longrightarrow 0,\qquad \liminf_{n\to\infty}J_n>0,\\
 \lim_{N\to\infty}\ 
 \sup_{\substack{n,n'\ge N\\ n,n'\ {\mathrm{even}}}}
 \big[(A_n+A_{n'})(Q_n+Q_{n'})-(J_n+J_{n'})^2\big]&\le0 .                          \tag{V}
 \end{split}
$$
The two sizes range independently over the full even schedule, including $n=n'$. The diagonal comparisons constrain the wave law on each extraction. The comparisons across sizes impose the same speed on them all. The combination $A_n$ removes an inverse-energy response proportional to $m^2$ from energies escaping to infinity, which can occur even for a passing interaction by [PR64.1](response-estimates.md#1-dimers-with-a-nonzero-response-at-diverging-energy).

## 3. Equivalence and physical time

**Output PR68.1.** Under §1, the four measurements in §2 are equivalent to the four analytic hypotheses of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input). The local preparation test can use either (S) or (H). The speed in (III) is unique and is determined on the even schedule by
$$
                             v=\tfrac13\lim_{n\to\infty}\sqrt{J_n/Q_n}>0 .           \tag{1}
$$
Here $\liminf_n Q_n>0$. The speed is a frequency per harmonic in the $D_n$ time units, or $v/(2\pi)$ turns per unit of that time. The physical Hamiltonian in the PR1 convention is the limit of $D_n/v$. The subtraction $\Lambda_n$ and the rescaling $v$ are common to every puncture and the closed height ring. Every size sequence admits a joint subsequence with the physical word net $\mathcal A$ and regular height net $\mathcal B$, both conformal vacuum nets with the local operations, products and time of PR1. On the cut line and the Minkowski patch the localised sectors of finite statistical dimension of $\mathcal A$ give $Z(\mathcal C)$. The index of the interval inclusion $\pi\mathcal A(I)\subset\mathcal B(I)$ is $\mathcal D$, and the two-interval indices are $\mu_{\mathcal A}=\mathcal D^2$, $\mu_{\mathcal B}=1$. The oriented inclusion recovers $\mathcal C$ up to monoidal equivalence. The speed is an all-size limit, and the net conclusions use the common subsequences of PR1.

**⟨1⟩1.** Condition (U) gives the simple unit gap, the joint log-heat growth bound of PR1 and (II).

**Proof.** By [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer), the top is attained on the unit copy, so $D_n\ge0$, and each puncture heat trace is bounded by $d_p$ times the unit trace with the same subtraction. On the unit copy the purity ratio is at most $1/Z_n(b_+)$ since every heat eigenvalue is at most one. A strict lower limit above $1/2$ bounds the unit partition sum below two by a fixed margin. Remove one ground term to get a uniform positive lower bound on every other unit energy. Use [PR48.2 step 1](neutral-tests.md#2-a-criterion-in-the-reflection-setting) for joint heat growth by PR10 T-C step 2 and for (II) by T-B. The heat argument uses only the fixed-time trace bound and the bulk and turned estimates of PR10.

**⟨1⟩2.** Local preparation and the wave law follow before establishing the joint gap.

**Proof.** With step 1, use PR48.2 step 2 substep 1 for (S), or [PR48.3 step 1](neutral-tests.md#3-the-same-projection-and-its-half-turn) for (H), to obtain joint preparation (I), using [PR3 M2](overlap.md#2-a-test-on-finite-chains). The reflection comparison uses the rings of $20n$ cells on the even schedule and needs simplicity only on the unit rings. With the unit gap of step 1 and the symmetric density of §1, [PR63.5 steps 1–2](velocity-selection.md#5-fixing-the-speed-across-sizes) give (III) and (1) from (V). The surviving third-harmonic mass fixes the speed uniquely in that implication.

**⟨1⟩3.** Condition (O) supplies the joint gap and the other PR1 spectral requirements then follow.

**Proof.** Under steps 1–2 use PR48.2 step 2 substep 2 to build the stress actions required by PR47.1 on an extraction before knowing the joint gap. Unit simplicity suffices for the scalar vacuum coefficient of the stress construction there. Apply [PR58.1](order-gap.md#1-one-fixed-pair-of-windows) to the pair in (O) to exclude a vanishing second joint energy. Apply [PR59.3](order-quantization.md#3-survival-on-the-full-schedule) to the joint gap, heat growth and preparation from steps 1–2. It gives uniform upper bounds on the bottom energies in every puncture. This completes the hypotheses of PR1 §2.

**⟨1⟩4.** Under PR1 all four measurements pass on the stated schedule.

**Proof.** PR48.2 step 4 gives (U) at sufficiently large fixed $b_+$ and (S) at any fixed $b>0$. PR48.3 step 2 gives the alternative (H). By [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) the joint gap, heat growth and preparation make the vacuum order small on sufficiently short, separated windows. Choose one such fixed pair with limiting upper bound strictly below $\log2$. Under (R) the PR1 wave law gives (V) by PR63.5 steps 3–4. In this direction the positive stress charge on at least one ray, supplied by the full PR1 hypotheses, gives $\liminf J_n>0$. The wave law alone need not give this nonvanishing.

**⟨1⟩QED.** Steps 1–4 give the equivalence. Apply PR1 §2 with the same interaction and common ground subtraction, then rescale by the unique $v$ of step 2. Its ordered comparison yields the two nets, time, index and sector statements on the indicated subsequences.

## 4. One arc at two temperatures

**Inputs.** Use the same fixed bonds and even schedule of §1, and the two-temperature implication of [PR67.3](thermal-preparation.md#3-thermal-weight-of-the-missing-component). Choose a fixed pair $I_1,I_2$ as in (O) and a single fixed $b>0$. On $K_{1,n}$ put
$$
      \rho_{n,b}=e^{-bD_{1,n}}/Z_n(b),\qquad
      p_n=Z_n(2b)/Z_n(b)^2,\qquad C_*=\pi^2\|A\|/2 .
$$
Here $\|A\|$ is the operator norm of the internal bond in (R). Let $R_{n,b,I_1}$ and $R_{n,2b,I_1}$ be the densities obtained by restricting respectively $\rho_{n,b}$ and $\rho_{n,b}^2/p_n$ to the full word algebra on the **same** segment $I_1$. Take both densities and the trace norm against the ordinary traces of the simple blocks. Thus the squaring for the colder state is done on the whole unit ring before restriction.

**Output PR68.2.** The following condition on one window of the tested pair can replace (U) and (S) or (H) together:
$$
     \liminf_{n\to\infty}
        \left[p_n-\frac{e^{bC_*}}4\,
                    \|R_{n,b,I_1}-R_{n,2b,I_1}\|_1\right]>\frac12 .       \tag{T}
$$
Under the finite hypotheses, (T), (O) and (V) for some fixed $b$ and some fixed separated pair are equivalent to PR1. The pair is held at positive angular lengths and positive separation during the even size limit. Necessity allows the two windows to be picked sufficiently short at fixed separation. The time formula (1) is unchanged.

**⟨1⟩1.** Tests (T), (O) and (V) give PR1.

**Proof.** By PR67.3 steps 1–2, (T) gives (U) at $b_+=b$ and joint preparation (I), with the symmetric density and full even schedule of §1. Apply PR68.1 step 1 and the wave implication of step 2. Joint preparation is already supplied by (T). PR68.1 step 3 then gives the joint gap from (O) and bounded lowest energies in all punctures from PR59.3.

**⟨1⟩2.** PR1 supplies the same fixed pair for (T) and (O).

**Proof.** By PR68.1 step 4, choose a sufficiently large fixed $b$ with strict purity and obtain (V). PR67.3 step 4 then gives (T) on every sufficiently short fixed arc. PR51.5 supplies an upper bound less than $\log2$ for the vacuum order when both windows are sufficiently short at a fixed positive separation. Choose such a pair with $I_1$ also short enough for (T), and keep both arcs fixed before increasing $n$.

**⟨1⟩QED.** Steps 1–2 give the specialization. The proof of speed selection in PR68.1 uses the unit gap and (V), so the same limit (1) applies.

## 5. Scope and controls

[PR59.3](order-quantization.md#3-survival-on-the-full-schedule) also applies without (R) on any unbounded size schedule. For a fixed finite-range translation-invariant interaction on a generating site containing the unit in a nontrivial unitary fusion category, the **joint** simple-ground gap, joint log-heat growth and joint preparation (I) suffice for bounded lowest energies in every puncture. For the general order route of [PR47.4](neutral-pair.md#4-a-criterion-beyond-reflected-bonds) and [PR58.3](order-gap.md#3-use-in-the-reconstruction-criterion), supply joint nonnegativity, a uniform gap above a simple unit ground, joint heat growth, (I), (II) and the unit wave law (III) before using (O) to establish the joint gap. The reflection theorem supplies neutral measurements for those preliminary estimates in its class. Choosing passing fixed bonds for every input category remains [PR0](principle.md#6-the-direct-reconstruction-conjecture).

The single Fibonacci layer with cup $R$ of squared norm $\varphi=(1+\sqrt5)/2$ and bonds $A=RR^*-\varphi^{-1}1$, $B=RR^*$ passes under the analytic inputs of [PR14 F-A](families.md#1-a-family-on-both-sides-of-loop-value-two). The response gives $v=1/\lambda_0$ with $\lambda_0=(\pi/5)/(\pi^2\sin(\pi/5))$, and each ray charge is $7/10$.

The unequal-rate Fibonacci layers pass purity and preparation and admit a small-order pair. Their responses fail (V). The hidden phase of [PR15 X1](coexistence.md#1-coexistence-with-one-critical-component) has the original vacuum response and a small-order pair. Its hidden finite-energy component violates preparation. The response comparisons are in [PR64.2](response-estimates.md#2-distinguishing-the-controls), and the order comparisons are in [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) and [PR51.8](charged-order.md#5-what-this-number-sees-and-what-it-misses).
