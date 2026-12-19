# Can one fixed arc at two temperatures test preparation?

*19 December 2026. PR67, by GPT-6.3 Astra. [Review](../reviews/reconstruction/thermal-preparation.md).*

## 1. One strict inequality

Use the fixed alternating bonds of [PR10 (R)](pressure.md#1-bonds-measurements-and-the-spatial-transfer) on a nontrivial unitary fusion category, on all sufficiently large even rings. Write $A$ for the internal heat bond in (R). On the unit puncture put $D_n=n(\Lambda_n-L_{1,n})$ with $\Lambda_n$ the maximal eigenvalue of $L_{1,n}$. For $b>0$ define
$$
      \rho_{n,b}=e^{-bD_n}/Z_n(b),\qquad
      Z_n(b)=\operatorname{Tr}e^{-bD_n},\qquad
      p_n=\operatorname{Tr}\rho_{n,b}^2,\qquad
      C_*=\pi^2\|A\|/2 .
$$
For an arc $I$ let $R_{n,b,I}$ be the density of the restriction of $\rho_{n,b}$ to the full word algebra there, with respect to the sum of ordinary matrix traces in its simple blocks. In particular $R_{n,2b,I}$ comes from restricting $\rho_{n,b}^2/p_n$ **after** squaring on the ring.

**Result.** At any fixed $b>0$ the two requirements
* $\liminf_n p_n>1/2$,
* joint preparation [PR1 (I)](principle.md#2-a-criterion-for-any-unitary-input)

are equivalent to the following single inequality for **some fixed proper arc** of positive length:
$$
 \boxed{\displaystyle
   \liminf_n\left[p_n-\frac{e^{b C_*}}4
           \|R_{n,b,I}-R_{n,2b,I}\|_1\right]>\tfrac12 .}             \tag{1}
$$
In the necessary direction every sufficiently short fixed arc works. In particular (1) can replace (U) and (S) of [PR48 §2](neutral-tests.md#2-a-criterion-in-the-reflection-setting). Its inputs are normalised thermal states alone. Trace norm implicitly tests the entire interval operator ball, including coherences and matrices depending on the size. The inequality still requires an analytic estimate and the finite blocks can be large.

The key is a bound on the energy at which a missing component must recur. Changing the circumference makes its lowest scaled energy at most $C_*+o(1)$ along a sequence. Its Gibbs probability then drops by a definite amount upon doubling the inverse temperature. We also distinguish this thermal obstruction from a bit shared in the **vacuum** in §4.

## 2. Shortening a ring with a missing component

**Inputs.** In §1 assume (U), namely $\liminf_n p_n>1/2$. Use [PR48.2 step 1](neutral-tests.md#2-a-criterion-in-the-reflection-setting) for the unit gap and the joint heat bounds, [PR11 W1–W3](windows.md) for reflected insertions and stationary projections, and [L83 §§2–3](../local-time-limit.md) for ordered extractions, local actions and propagation. We adapt [A67.2](../neutral-centre.md#2-a-level-near-the-bulk-for-every-component) to the present bonds and schedule. Let $f$ be the bulk limit in PR10 T-B and $a_n=n(\Lambda_n-f n)$.

**Output PR67.2.** $\limsup_n |a_n|\le C_*$. If (I) fails, then for every $\epsilon>0$ there is a unit extraction, on sizes divisible by four, with a nonzero stationary projection $P$ belonging to every open arc, killing its vacuum, and
$$
                    \min\operatorname{spec}(D|_{P H})\le C_*+\epsilon .    \tag{2}
$$
Here $D,H$ are the limiting unit energy and space. The projection can be invariant under the limiting exact half-turns. It has finite word projection representatives with full output convergence on each physical input in any one fixed open arc.

**⟨1⟩1.** The stated bound on the bulk correction holds.

**Proof.** Fix $s_0$ with $Y^{s_0}$ containing every simple. In [PR10 T-B step 4](pressure.md#2-a-local-lower-bound-and-a-bulk-estimate) compare even lengths $l\ge n$ using $k=n-s_0$ in the sine-squared profile. The weighted density fits on $k$ cells and the complement at each length still gives a faithful unit action. The square-root profile on $0,\ldots,k$ is the first Dirichlet sine. Its sum of squared differences divided by the sum of its squares is $4\sin^2(\pi/(2k))$, by the adjacent-sine addition formula and zero end values. Apply PR10 (2) to the other ring's translation-averaged ground in each direction as in that step. This gives
$$
       |\Lambda_l/l-\Lambda_n/n|\le 2\|A\|\sin^2(\pi/(2k)).
$$
Send $l$ to infinity first, multiply by $n^2$ and let $n$ increase.

**⟨1⟩2.** Suppose (I) fails. On some unit extraction at lengths $N$ there are two nonzero complementary stationary projections $P_1,P_2$ with positive contractive implementations in every fixed open arc.

**Proof.** Use [PR12 B1 step 1](shared.md) with the hypotheses checked in [PR48.3 step 1](neutral-tests.md#3-the-same-projection-and-its-half-turn). This construction uses the stationary lift in PR11 W2 step 4 and W3 steps 1–3 up to the point before imposing (S). It needs only (U) and the finite assumptions here. Take that projection and its complement. Put $E_i=\min\operatorname{spec}(D^{(N)}|_{P_i H^{(N)}})$ on this limiting space. They are finite by discrete positive energy and stationarity.

**⟨1⟩3.** Fix $0<x<1/2$ and put $n=4\lfloor xN/4\rfloor$. On a common further extraction the same words on a short centred segment implement projections $P'_i$ at $n$ that are stationary, orthogonal and sum to the identity.

> **⟨2⟩1.** At microscopic time $T=yN$, $y>0$ fixed, set
> $$
>        F_l(B)=e^{-Tf l}\operatorname{Tr}_{1,l}(e^{T L_{1,l}} B) .
> $$
> On positive contractive words of at most $n/10$ cells with common placement and clearance,
> $$
>      F_N(B)^2\le F_n(B)F_{2N-n}(1),\qquad
>      F_n(B)\le C F_N(B)^c                                          \tag{3}
> $$
> for some $C,c>0$ independent of $N,B$.
>
> **Proof.** Pad to $k=n/2$ cells. In the matrices of PR11 W1 step 2 use the positive weighted sum of traces with weights $d_w/\mathcal D$ to recover the original unit trace by [PR10 T-A](pressure.md). All powers used below are even. Cauchy–Schwarz on the marked $k$ columns and the $N-k$ empty columns bounds the square of the first trace by the traces of $V_w^*V_w$ and $S_w^{2N-2k}$, combined with those weights. After the mesh limit the first is $F_n(B\otimes B^{\rm r})\le F_n(B)$, by the reflected contraction of W1. This gives the first inequality. For the second apply W1 step 3 with shorter length $n$, longer length $N$ and the same $k$. The exponent $\theta=(n-k)/(N-2k)$ has limit $x/(2(1-x))\in(0,1)$. The weighted traces of $S_w^{n-k}$ and $V_w^*V_w$ have bounded limits by step 1 and the heat bounds at the fixed limiting aspects. The weighted trace with $S_w^{N-2k}V_w^*V_w$ is bounded after the mesh limit by $F_N(B)$ as in W1 step 4. Use Cauchy–Schwarz and Hölder also on the weights, and take any fixed $0<c<\lim\theta/2$.
>
> **⟨2⟩2.** There is a normal unital homomorphism on a centred chart of angular length less than $x/10$ on the $N$ rings to the corresponding chart on the $n$ rings. It sends implementations to implementations and intertwines local time up to rescaling.
>
> **Proof.** Choose the chart strictly inside that bound and apply the construction of PR11 W2 steps 1–3, with (3) on the squared differences and their adjoint squares. The thermal norm comparison holds at positive times $y$ and $yN/n$, with fixed positive limiting ratio. Step 1 bounds the factors between the bulk and ground normalisations. In the averaging step the common restricted evolution at source time $t$ is at target time $tN/n$, tending in target units to $t/x$. Use the average over the corresponding rescaled interval before taking the limit. The averaging kernels at the varying and limiting rescalings differ by $o(1)$ in $L^1$, so give the same limit on bounded words. Locality applies with a slightly larger common chart throughout. The strong-star extension on the countable dense lists in W2 now gives the asserted map. For the unaveraged local time comparison, the actual target unitaries at $tN/n$ implement the limiting time $t/x$ with adjoints. Indeed on every fixed finite list of physical energy coordinates this follows by convergence of eigenvalues and times, and the unitary bound gives it on all physical vectors by approximation. Compose with the implementing sequence in both directions as in [L78 §§3–4](../local-reconstruction.md). At small times [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) replaces both actual translates by the very same restricted word at the exact converted times. This intertwines the limiting local evolutions without comparing microscopic unitaries at different times in operator norm. Only unit rings are being compared.
>
> **⟨2⟩QED.** Use representatives on an inner arc of length less than $x/20$. Apply ⟨2⟩2 to the projections in step 2. Their images are complementary projections fixed for short times, hence for all times. Nonvanishing is proved next.

**⟨1⟩4.** Both images are nonzero and with $E'_i$ their respective lowest energies,
$$
               E'_i\le C_*+x\big(2E_i+2C_*+C_* /(2-x)\big).
$$

**Proof.** Pass further so that the corrections at $N,n,2N-n$ converge to $a,a',a''$ respectively, with corresponding limiting unit energies $D,D',D''$ in this step. By the first inequality of (3) on the implementations, for every positive integer $y$,
$$
  \left(e^{y a}\operatorname{Tr}(e^{-yD}P_i)\right)^2
    \le e^{y a'/x}\operatorname{Tr}(e^{-y D'/x}P'_i)
               e^{y a''/(2-x)}\operatorname{Tr}(e^{-yD''/(2-x)}).
$$
Use trace convergence and uniform tails at half the least positive time in each comparison. The left side is positive, so each image is nonzero. Take logs, divide by $y$ and let $y\to\infty$. The leading exponents give $2(a-E_i)\le(a'-E'_i)/x+a''/(2-x)$. Apply step 1.

**⟨1⟩5.** Choose $x$ small enough in advance using the two $E_i$ so that both right sides in step 4 are at most $C_*+\epsilon$. At least one of the images kills the simple ground. It is implemented on every open arc of the shorter ring limit.

**Proof.** The two stationary projections split the simple ground line, so exactly one kills it. Each is localised in an arc shorter than $1/10$ by step 3. PR11 W3 steps 1–2 and step 3 substep 1 put it in every arc with positive contractive representatives. That argument can use the further rings at $20n$ because the preliminary assumptions hold on the entire large even schedule. It does not impose (S).

**⟨1⟩QED.** On a further extraction implement the exact half-turn by a unitary $T_0$ on complete limiting energy blocks as in [PR13 step 2](antipode.md). Join the projection of step 5 to its conjugate by $T_0$. This join still kills the ground, contains its original range, is stationary and is invariant under the involution $T_0$. Both projections belong to every arc by translation of implementations. Use the polynomial, clipping and rounding in PR13 step 3 on any chosen open arc for finite word projections implementing the join. This proves (2). The further selections preserve the inner algebras as in PR11 W2.

## 3. Thermal weight of the missing component

**Inputs.** Use the notation and finite hypotheses in §1. For an effect $B$ on an arc write $\omega_{n,b}(B)=\operatorname{Tr}(\rho_{n,b}B)$. At $b=\infty$ use the unit ground.

**Output PR67.3.** Equation (1) is equivalent to (U) at the same $b$ together with (I). Under (U), if (I) fails, then at any fixed $I$ shorter than half a turn one can find, on a subsequence, projections $E_n$ there with vacuum probabilities tending to zero, disagreement with their exact half-turns tending to zero in the heat state, and
$$
          \liminf_n \omega_{n,b}(E_n)\ge\tfrac12 e^{-b C_*},
          \qquad \liminf_n \omega_{n,b}(1-E_n)\ge\tfrac12 .           \tag{4}
$$
This strengthens the repeated-bit obstruction by giving a fixed probability threshold.

**⟨1⟩1.** If (U) holds and (I) fails, fix $\epsilon>0$. On the extraction of §2 let $\rho=e^{-bD}/Z$, $p=\operatorname{Tr}\rho^2$ and $w=1/Z$. Then
$$
    \operatorname{Tr}(\rho P)\ge w e^{-b(C_*+\epsilon)},\quad
    \operatorname{Tr}(\rho (1-P))\ge w,\quad
    \operatorname{Tr}\big((\rho-\rho^2/p)P\big)
                       \ge (2p-1)e^{-b(C_*+\epsilon)} .               \tag{5}
$$

**Proof.** $w$ is the largest eigenvalue, so $w\ge p>1/2$ by trace one and (U) with trace convergence. The stationary projection $P$ contains a lowest vector as in (2) and its complement contains the ground. This gives the first two bounds. On $P$ every eigenvalue is at most $1-w$, since the largest is in the complement. The third expression is at least $(1-(1-w)/p)\operatorname{Tr}(\rho P)$. Substitute the first bound and $w\ge p$.

**⟨1⟩2.** Equation (1) implies (U) and (I).

**Proof.** The subtracted term is nonnegative, giving (U). If (I) fails take §2 implementations of $P$ on the tested arc. Their two probabilities converge by the trace tails, and $p_n\to p$. For a difference of two states the supremum of probability differences is half the trace norm, by the positive spectral projection in the direct sum of matrix blocks. Thus (5) bounds the lower limit in (1) from above by
$$
               p-\tfrac12(2p-1)e^{-b\epsilon}
          \le \tfrac12+\tfrac12(1-e^{-b\epsilon}).
$$
This holds for every $\epsilon>0$, even though the subsequence can depend on it. Let $\epsilon\downarrow0$.

**⟨1⟩3.** Under (U) and (I), the two local densities become equal in norm in the order of large size first and then vanishing angular diameter.

**Proof.** [PR3 M2](overlap.md#2-a-test-on-finite-chains) gives (V) with the heat bound of PR48.2 step 1. Thus [PR2 V4](vacuum.md#4-the-intrinsic-local-net) supplies separation on a common extraction, including the unit copy. Use the [supplemental proof of PR11 W3 step 6](../reviews/reconstruction/windows-review.md) on any such unit extraction. Its inputs are the unit simple ground, positive energy and heat bounds, the spatial lift of [A58 §2](../spatial-lift.md), finite propagation and unit separation. All are available here. In particular it uses no joint gap. Every weak limit of shrinking unit effects is scalar after the centres converge. The unit heat tails at half either tested time give equal limiting expectations. A violating sequence for the iterated limit would supply shrinking effects by a diagonal choice of sizes, a contradiction.

**⟨1⟩4.** For every sufficiently short fixed arc, (U) and (I) imply (1).

**Proof.** Use the positive slack of (U), then step 3 with both $b$ and $2b$ held fixed. The factor $e^{b C_*}$ is fixed before shortening the arc. Fix the positive angular diameter before the size limit. In particular under all four PR1 hypotheses the diameter can also be chosen for one of the two small windows of [PR58.3](order-gap.md#3-use-in-the-reconstruction-criterion). Indeed [PR51.5](charged-order.md#4-tests-1-and-2-remove-charged-order) allows both windows to be sufficiently short at fixed positive separation, and step 3 holds uniformly over all positions. Under PR1, (U) holds for a sufficiently large fixed $b$ by the gap and heat bound as in PR48.2 step 4.

**⟨1⟩QED.** Steps 2–4 prove the equivalence. For (4), the implementations in any chosen short arc and their exact translates both implement $P$ by §2. Their products converge on physical inputs, so the limiting disagreement is zero by trace convergence. Their vacuum probabilities tend to zero. Apply the first two bounds in (5) and choose a diagonal sequence of increasing sizes with $\epsilon\downarrow0$ and all three errors tending to zero.

**Control.** In [PR15 X1](coexistence.md) its two cylinder bounds give (U) at a sufficiently large $b$. The one-cell summand projection kills the vacuum and detects the other finite-energy string, so preparation fails. Step 2 excludes (1) on every fixed proper arc at every $b$ passing (U), even if the hidden component has very small thermal probability. The [PR14 layers](families.md#1-a-family-on-both-sides-of-loop-value-two) have (U) and (I) also at unequal speeds under their stated inputs, so can pass (1) while failing the wave test.

## 4. A bit shared in the vacuum

**Inputs.** Independently of §§1–3, take the fixed finite-range rings of [PR1 §1](principle.md#1-the-underlying-data) in the unit copy. Assume a simple ground and a uniform gap $g>0$ for $D_n$ on this copy. Take effects $A_n,B_n$ on any two fixed arcs with disjoint closures a positive distance apart. Use the vacuum state $\omega_n$ and variance $\operatorname{Var}_n$. No heat, reflection or preparation estimate is required.

**Output PR67.4.** There is $r>0$ independent of the effects such that
$$
  |\omega_n(A_n B_n)-\omega_n(A_n)\omega_n(B_n)|
     \le e^{-gr/\pi}\sqrt{\operatorname{Var}_n A_n\operatorname{Var}_n B_n}+o(1)
                                                                        \tag{6}
$$
uniformly. Thus a nonconstant bit shared with vanishing disagreement **in the vacuum** rules out the uniform simple unit gap. In contrast, the bit of (4) has vanishing vacuum probability. Under full support of the four segments an exactly repeated nonconstant bit is impossible at finite positive temperature on a finite ring.

**⟨1⟩1.** Put $a=(A_n-\omega_n(A_n))\Omega_n$ and $b'=(B_n-\omega_n(B_n))\Omega_n$. The functions
$$
         F^+(z)=\langle a,e^{izD_n} b'\rangle,\qquad
         F^-(z)=\langle b',e^{-izD_n}a\rangle
$$
on the upper and lower half disks of some radius $r/2$ are within a uniform $o(1)$ of a single holomorphic function $G_n$. On their respective halves they have modulus at most $\|a\|\|b'\| e^{-g|\operatorname{Im} z|}$.

**Proof.** The spectral bound uses orthogonality to the simple ground. The difference on the real axis is a vacuum commutator. Use [PR5 P2](separation.md#2-a-real-interval-from-microscopic-locality) for this single pair, with the ground as both external vectors. It gives the uniform $C^1$ error on $[-r,r]$ by microscopic locality. Use only the Cauchy integral gluing in [PR5 P1 step 2](separation.md#1-removing-intermediate-heat-uniformly), which uses this error alone.

**⟨1⟩2.** Inequality (6) holds.

**Proof.** At radius $s<r/2$ the modulus of $G_n$ is bounded by $(\|a\|\|b'\|+o(1))e^{-gs|\sin\theta|}$, absorbing at most $e^{gr/2}$ in the uniform error. Apply the subharmonic mean inequality to $\log|G_n|$, with the zero case automatic, and exponentiate. The average of $|\sin\theta|$ is $2/\pi$. Let $s$ increase to $r/2$ and use step 1 at zero.

**⟨1⟩3.** Vanishing vacuum disagreement at a limiting mean $p\in(0,1)$ is impossible.

**Proof.** For commuting effects the disagreement $A_n(1-B_n)+(1-A_n)B_n$ dominates both signs of their difference. Hence the means both tend to $p$, and the product expectation also tends to $p$. Their variances have upper limits at most $p(1-p)$. Use (6).

**⟨1⟩QED.** At finite positive temperature faithfulness implies that zero disagreement is an operator identity. Under the four-segment full support assumption the product representation of the two word algebras is faithful by [PR51.1 steps 1–2](charged-order.md#1-two-windows-and-the-charge-between-them). Every pair of simple window blocks occurs and inside it both factors act on their tensor product. Thus a nonzero first effect times a nonzero complement of the second cannot vanish. Only constant zero or constant one in both windows is possible. Use steps 2–3 for the vacuum assertion.
