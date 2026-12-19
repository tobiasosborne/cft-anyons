# Can finite-volume tests select one fixed interaction?

*19 December 2026. PR49, proposed.*

The limits in the reconstruction tests matter to a variational prescription. A compact interval of reflection-admitting interactions can have an infimum of zero for the asymptotic testing cost, without a passing point. For one fixed interaction there is a separate size comparison that reduces how many circumferences need to be tested for the two cylinder inequalities.

## 1. A compact family with zero testing cost

**Inputs.** Use the Fibonacci layer of [PR14 F-A](families.md#1-a-family-on-both-sides-of-loop-value-two) with its stated [R63](../uniform-conformal.md) inputs. Set $d=d_\tau$ and $v_0=1/\lambda_0$ in the frequency convention of [PR1 §1](principle.md#1-the-underlying-data). Let $A^\tau=U_\tau-d^{-1}1$ and $B^\tau=U_\tau$ be the internal and boundary heat bonds of that layer. Use the first layer of [PR15 X1](coexistence.md#1-coexistence-with-one-critical-component) at a fixed $J$ large enough for its conclusions, with strand $u_X=1\oplus\tau$ and bonds $A^X,B^X$ given by PR15 (1). Write $P_{11}$ for its projection onto the two unit strands. Work in $\mathcal C=\mathrm{Fib}\boxtimes\mathrm{Fib}$ with $u=u_X\boxtimes\tau$, $Y=uu$, and all sufficiently large even numbers of whole cells. For $0\le\lambda\le1$ take the affine bond family
$$
 \begin{split}
 A(\lambda)&=A^X\boxtimes1+(1+\lambda)1\boxtimes A^\tau,\\
 B(\lambda)&=(B^X-\lambda P_{11})\boxtimes1+(1+\lambda)1\boxtimes B^\tau .
 \end{split}                                                        \tag{1}
$$
Use the common subtraction and densities of [PR10 T-A and T-B](pressure.md#1-bonds-measurements-and-the-spatial-transfer). For fixed $b,a,t>0$ and $0<r<1$, let $S_{n,\rho}(\lambda)$ be the supremum of the probability differences in [PR11 (S)](windows.md#3-the-vanishing-window-test) over word segments of at most $\rho n$ cells, taking the supremum to be zero over an empty list. Let $R_n(\lambda)$ be the norm in [PR1 (P)](principle.md#3-one-positive-time-comparison), with speed $v_0$.

**Output A.** There is a compact interval $0\le\lambda\le\lambda_*$, with $\lambda_*>0$, on which PR10 (R), both strict cylinder inequalities and PR1 spectral control and energy regularity hold, with uniform constants and common positive aspects. At $\lambda=0$ the vacuum propagation test holds and PR1 (I) fails. At each fixed $\lambda>0$ the shrinking-window test holds and PR1 (III) fails at every speed. In particular
$$
 \inf_{0\le\lambda\le\lambda_*}
    \max\left\{\lim_{\rho\downarrow0}\limsup_n S_{n,\rho}(\lambda),
                            \limsup_n R_n(\lambda)\right\}=0         \tag{2}
$$
and each value inside the infimum is strictly positive. For any $0<c<C<\infty$, use $\lambda_n=1/n$ on **every** even circumference $l\in[cn,Cn]$ once $n$ is large enough. Then
$$
 \lim_{\rho\downarrow0}\limsup_n \sup_{l\in[cn,Cn],\ l\ \mathrm{even}}
       S_{l,\rho}(\lambda_n)=0,\qquad
 \lim_n \sup_{l\in[cn,Cn],\ l\ \mathrm{even}} R_l(\lambda_n)=0.       \tag{3}
$$
The two cylinder inequalities retain their uniform strict margins on those rings. All scales and tests use the same coefficient at a given parent size $n$, including a spatial doubling or the comparison to $20n$ when the window of lengths contains it.

**⟨1⟩1.** The site is generating and (1) satisfies (R). The joint Hamiltonian is the sum of the two indicated layer Hamiltonians with addition of ground energies.

**Proof.** Each factor site contains all simples in its category, and product spaces, word actions, turns, seam bends and dimensions factor as in PR14 F-A step 1. The turn of $P_{11}$ is the corresponding unit cup projection by PR15 X1 step 1. The turned internal term is a sum with positive coefficients of two positive tensors, with the turned identity equal to a positive multiple of a cup projection in the opposite factor. Each term annihilates the product cup. The turned boundary terms are Hermitian. The tensor sum, including the seam, follows from the factorised word actions. On each ring both individual tops are attained in the respective unit punctures by PR10 T-A.

**⟨1⟩2.** In the first layer there is a reducing Fibonacci subspace with centred energy $D_n^\tau$, a reducing all-unit subspace with energy $\kappa_n+\lambda n^2$, and a reducing mixed subspace with energy at least $\eta n$ for a fixed $\eta>0$. Here $\kappa_n\to\kappa>0$. The ground and the spectrum on the Fibonacci subspace are independent of $\lambda$.

> **⟨2⟩1.** The first two subspaces and their energies are as stated.
>
> **Proof.** PR15 X1 step 2 decomposes the first layer into strand patterns in every puncture. The additional $B$ term is diagonal and scalar on each pattern by its definition. It vanishes on the all-$\tau$ subspace and reduces the heat generator by $\lambda n$ on the all-unit subspace. At zero bias the top and the all-unit value differ by $\kappa_n/n$ with $\kappa_n\to\kappa>0$, by the PR15 inputs and X1 steps 2 and 4. Thus the same all-$\tau$ top is attained for all $\lambda\ge0$. The additive scalars from PR15 and from $A^\tau$ cancel in the common subtraction.
>
> **⟨2⟩2.** At every fixed $s>0$, the dimension-weighted trace of the mixed subspace in the first layer at scaled time $s$ is bounded by $C_s e^{-s\eta n/2}$, uniformly in $\lambda$.
>
> **Proof.** Take $J$ as in PR15 with the strict positive deficit in X1 (2). The centred mixed spectrum is at least $\eta n$ for all large sizes at $\lambda=0$, using $\kappa_n\to\kappa$. The extra $B$ term decreases the generator there. The common top is unchanged by ⟨2⟩1, so the trace at $s/2$ is bounded by that at zero bias. PR15 X1 step 3 and PR10 T-C (5) bound the latter at every fixed $s/2>0$. Extract $e^{-s\eta n/2}$ from the heat of each mixed level.
>
> **⟨2⟩QED.** The pattern decomposition of PR15 and the substeps give the assertions on all large rings. In the unit puncture the all-unit block has dimension one.

**⟨1⟩3.** There are common aspects $b_+,b_->0$ and a positive $\lambda_*\le1$ for both cylinder inequalities, with uniform slack. The spectral and compressed energy bounds are uniform on this interval.

> **⟨2⟩1.** The first test holds at sufficiently large $b_+$, uniformly for $0\le\lambda\le1$.
>
> **Proof.** The first layer's dimension-weighted trace at $b_+$ is bounded by its zero-bias value with the same subtraction, and the second layer's trace is bounded by the single Fibonacci trace at $b_+$. PR15 X1 and PR14 F-A give uniform simple ground gaps and bounded heat at time one by PR10 T-C. Thus each of these upper bounds tends to one uniformly in large $n$ as $b_+\to\infty$. The product trace has a common ground term one. Its ratio is bounded below by the inverse square of its weighted trace at $b_+$. Choose $b_+$ with strict slack.
>
> **⟨2⟩2.** For all sufficiently small fixed $b_->0$, the first layer's spatial ratio is arbitrarily close to one in the lower limit, uniformly in $\lambda$.
>
> **Proof.** Divide its unshifted unit trace by the pure Fibonacci contribution, including the additive constant per cell in the all-$\tau$ block. At $T=b_-n$ the resulting factor is at most
> $$
>    1+\frac{e^{-b_-\kappa_n}+C_{b_-}e^{-b_-\eta n/2}}
>                  {Z_{1,n}^\tau(b_-)},
> $$
> by step 2 and $\lambda\ge0$, where $Z_{1,n}^\tau$ is the centred pure Fibonacci unit trace. In the numerator of the spatial ratio at $2n$, retain just the all-$\tau$ subspace. The additive constants cancel, so the resulting lower bound is the pure Fibonacci spatial ratio divided by the square of the displayed factor. By PR15 X1 step 3, substep 3,
> $\lim_{b_-\downarrow0}\liminf_n Z_{1,n}^\tau(b_-)=\infty$. By PR14 F-A step 2 the pure spatial ratio tends to one in the same order with upper and lower limits in size.
>
> **⟨2⟩3.** The second layer's spatial ratio is also sufficiently close to one at the chosen $b_-$ after restricting $\lambda_*$.
>
> **Proof.** It is the pure Fibonacci ratio at aspect $b_-(1+\lambda)$. For fixed $b_->0$, its logarithm is uniformly Lipschitz in the aspect on
> $[b_-,2b_-]$. Indeed it equals
> $$
>     u n(\Lambda_{2n}^\tau-2\Lambda_n^\tau)+
>          \log Z_{1,2n}^\tau(u/2)-2\log Z_{1,n}^\tau(u)-\log\mathcal D_{\mathrm{Fib}}.
> $$
> The first derivative is bounded by PR10 T-B (3). The other derivatives are bounded by the heat at a smaller positive time, using $x e^{-s x}\le C_s e^{-s x/2}$ on $x\ge0$ and denominators at least one. Choose $b_-$ so the lower limits of the first layer in ⟨2⟩2 and of the second at zero bias have product strictly above $1/2$. The Lipschitz estimate preserves strict slack on a sufficiently small compact interval $0\le\lambda\le\lambda_*$. The product ratio factors as in PR14 F-A step 2.
>
> **⟨2⟩QED.** The two subspace gaps of step 2 and the pure Fibonacci gap give the uniform joint gap of the product. Weighted heat is bounded by the product of the bounds at zero bias. The lowest energy in every puncture is bounded above by that in the all-$\tau$ component of the first factor and the pure second factor, using [A48.2](../charged-heat.md#2-two-temperatures-on-the-torus) and $1+\lambda\le2$. The constant in PR10 T-B (2) is bounded uniformly in (1). This supplies PR1 (II) with the fixed scalar convention.

**⟨1⟩4.** For fixed positive bias, and for the moving bias in (3), the window test holds in the asserted order. At zero bias the limit of the window defects is strictly positive, and PR1 (I) fails.

> **⟨2⟩1.** The window defects are bounded by the pure product window defects at the two factor temperatures, plus $e^{-b(\kappa_n+\lambda n^2)}+C_b e^{-b\eta n/2}$.
>
> **Proof.** In the first layer's unit trace the all-$\tau$ component has weight at least one before normalisation. The total probability of its complement is at most the two displayed terms by step 2. Thus testing any effect in the unit thermal state differs from testing its all-$\tau$ compression in the normalised pure heat by at most that probability. On the vacuum the all-$\tau$ compression is exact. The compression of a word is an effect on the same segment of the pure word algebra because it is composition with the product of the strand inclusions. The pure temperatures in the two factors are $b$ and $b(1+\lambda)$. Use tensor product of word restrictions and telescope the trace norms of their thermal and ground densities, with probability differences given by half the trace norms.
>
> **⟨2⟩2.** The pure defects vanish in the window limit uniformly for the second factor's temperature in $[b,2b]$.
>
> **Proof.** PR14 F-A step 3 gives the pure window test at each fixed aspect. By the heat bound at (b/2), the normalised pure heat densities are Lipschitz in trace norm on this interval with a constant independent of size. This follows by differentiating $e^{-sD_n^\tau}/Z_{1,n}^\tau(s)$, bounding its trace norm derivative by $2\operatorname{Tr}(D_n^\tau e^{-bD_n^\tau})$, and using $Z_{1,n}^\tau(s)\ge1$. Restriction to local word algebras is contractive in state norm. A finite temperature net then gives the uniform window limit.
>
> **⟨2⟩3.** One local projection detects the failure at zero bias.
>
> **Proof.** On an internal pair of first-layer strands use $P_{11}$ and tensor it with the identity in the second layer. The vacuum probability is zero. In the unit thermal state the all-unit first-layer vector has weight $e^{-b\kappa_n}/Z^X_{1,n}(b)$, bounded below by a positive constant by steps 2–3. The projection is supported on one whole cell and accepts that vector. A proper arc containing this cell likewise has a positive joint thermal probability by the presence of the same state tensored with the second-layer unit ground and the joint heat bound. By [PR3 M2](overlap.md#2-a-test-on-finite-chains) this violates (I).
>
> **⟨2⟩QED.** At fixed $\lambda>0$ the two errors in ⟨2⟩1 vanish. At common bias $\lambda_n=1/n$ on lengths $l\in[cn,Cn]$ the first error has exponent at least $b\kappa_l+b c^2 n$. The bounds in ⟨2⟩1–2 hence give the first part of (3). At zero bias use ⟨2⟩3 for every $\rho>0$ and all sufficiently large $n$.

**⟨1⟩5.** The Poisson comparison holds at zero bias. Its asymptotic norm at speed $v_0$ tends to zero as the bias tends to zero, and it tends to zero along (3). Every fixed positive bias fails PR1 (III) at any speed.

> **⟨2⟩1.** On the vacuum, every fixed nonzero harmonic eventually has the same two orthogonal active components as the pure product with rates $1,1+\lambda$.
>
> **Proof.** The ground lies in the all-$\tau$ sector of the first layer and the modes preserve every strand pattern. There the added term annihilates the vacuum and the scalar per cell disappears from nonzero harmonics for $n>|m|$. Thus the first-layer energy and mode are exactly the pure ones and the second-layer energy and mode are multiplied by $1+\lambda$. Apply PR14 F-A step 4, substep 1, for orthogonality also after damping.
>
> **⟨2⟩2.** At positive fixed $\lambda$ the fixed second harmonic violates (III) for every $v>0$.
>
> **Proof.** PR14 F-A step 4, substep 2, uses the single-layer second-harmonic mass, which is positive in both factors by R63.1 as used in PR14. Its two limits are concentrated respectively at $2v_0$ and $2(1+\lambda)v_0$ in the units of $D_n$. By ⟨2⟩1 the squared defect is the sum of two nonnegative squared defects. A zero limit would require $e^{-2tv}=e^{-2tv_0}=e^{-2t(1+\lambda)v_0}$ for the same $t>0$.
>
> **⟨2⟩3.** For each finite harmonic cutoff the vacuum test vectors converge to zero in norm in the order $\lambda\downarrow0$ after the upper size limit, and also if $\lambda=\lambda_l\to0$ as the circumference $l$ tends to infinity.
>
> **Proof.** At zero bias use PR14 F-A step 4, including vanishing of the first harmonics. For a fixed harmonic, the only change in the defect from increasing $\lambda$ is in the scalar function of $D_l^\tau$ in the second component. This function is a linear combination of
> $(1+\lambda)e^{-a(1+\lambda)x}$ and $(1+\lambda)e^{-(a+t)(1+\lambda)x}$, with coefficients depending on the fixed harmonic and profile. Its change is bounded by $C_m\lambda(1+x)e^{-a x}$ for $x\ge0$, by differentiation on $0\le\lambda\le1$. Summing on the bands $[j,j+1)$ with the pure (II) gives a norm bound $C'_m\lambda$ independent of size. This also applies when the harmonic is $\pm1$, using the first-harmonic coefficient of PR1 §3.
>
> **⟨2⟩QED.** The cutoff tail of the Poisson test is uniformly small by PR1 §3 step 1 and the uniform (II) of step 3, including aliases. Combine with ⟨2⟩3, using $l\ge cn$ and the common bias $1/n$ for the second part of (3). The positive-bias failure at the prescribed speed follows by ⟨2⟩2 and PR1 §3.

**⟨1⟩QED.** At fixed $\lambda>0$, step 4 gives zero window cost and step 5 gives strictly positive propagation cost. As $\lambda\downarrow0$ through positive fixed values the latter has upper limit zero by step 5. At $\lambda=0$ step 4 gives strictly positive window cost. This proves (2) with the indicated order, proves (3) and excludes every member as a PR1 interaction. The spectral comparisons and their uniformity come from step 3.

The perturbation of one local coefficient can change a whole-phase level by $\lambda n^2$ in the chosen scaled units, while the perturbation of a stress frequency is only of order $\lambda$. The example uses two genuine categorical factors and serves as a control for interaction selection. It leaves open variational prescriptions with additional hypotheses that prevent these two limits from coming apart.

## 2. Testing the cylinders on a mesh of circumferences

**Inputs.** Fix one choice of category, site and bonds in [PR10 T-A and T-B](pressure.md#1-bonds-measurements-and-the-spatial-transfer), including (R) for every sufficiently large even circumference. Write $f$ for the bulk heat density of T-B, $\Lambda_n$ for the common top, $F_1(n,T)$ for the unshifted unit trace and $W(n,T)$ for the unshifted dimension-weighted trace. For $T>0$ put
$$
  \mathscr P(n,T)=\frac{W(n,2T)}{W(n,T)^2},\qquad
  \mathscr Q(n,T)=\frac{F_1(2n,T)}{\mathcal D F_1(n,T)^2},\qquad
  Z_W(n,s)=e^{-sn\Lambda_n}W(n,sn).
$$
Here $T$ is microscopic time and $s$ is scaled time. Suppose $m_j$ is a strictly increasing unbounded sequence of even integers, $\sup_j m_{j+1}/m_j<\infty$, and $\liminf_j\mathscr P(m_j,b_+m_j)>1/2$ at some fixed $b_+>0$.

**Output B.** The joint heat obeys $\log Z_W(n,s)\le C/s$ for $0<s\le1$ on all sufficiently large even $n$. For any compact positive aspect interval $[a,b]$, there is $C_{a,b}$ such that at $a\le u\le b$ and sufficiently large even $m\le n\le2m$,
$$
 \left|\log\mathscr P(n,un)-\log\mathscr P(m,um)\right|
 +\left|\log\mathscr Q(n,un)-\log\mathscr Q(m,um)\right|
                  \le C_{a,b}\frac{n-m}{m}.                         \tag{4}
$$
If also $m_{j+1}/m_j\to1$, the lower and upper limits of either ratio at any fixed positive aspect on the mesh equal those on all even circumferences. In particular if $\liminf_j\mathscr Q(m_j,b_-m_j)>1/2$ at some $b_->0$, both strict cylinder inequalities of PR10 T-C hold on every sufficiently large even ring at the indicated aspects. As a separate ground energy assertion requiring only the finite T-A and T-B hypotheses, $w_n=\Lambda_n-fn$ is convex, nonnegative and nonincreasing on the even rings, with $|w_{n+2}-w_n|\le C/n^2$.

**⟨1⟩1.** At fixed $T>0$, $\log W(n,T)$ and $\log F_1(n,T)$ are convex in even $n$. The sequence $(W(n,T)/\mathcal D)^{1/n}$ is nonincreasing in even $n$.

> **⟨2⟩1.** Before the time mesh is removed these traces are positive weighted sums of $n$-th powers of fixed nonnegative numbers.
>
> **Proof.** By PR10 T-A steps 2–3, $W/\mathcal D$ is read by the turned unit trace, and $\mathcal D F_1$ by the dimension-weighted sum of turned traces. The eigenvalues of each Hermitian matrix can be replaced by their absolute values because $n$ is even. Each matrix is independent of $n$.
>
> **⟨2⟩QED.** For convexity use Cauchy–Schwarz on the powers at $n-2,n,n+2$, with the same weights. For monotonicity use the ordinary $\ell^p$ norm comparison for the unit trace, whose eigenvalues occur with unit multiplicities. Both inequalities pass to the fixed-size mesh limits of T-A. The direct traces on all large rings are strictly positive since the unit space is nonempty.

**⟨1⟩2.** The assertion on $w_n$ holds.

**Proof.** At each fixed $n$ send $T\to\infty$ in step 1 after taking the logarithms and dividing by $T$. The limit of $T^{-1}\log W(n,T)$ is $\Lambda_n$ by T-A. Then $\Lambda_n$ is convex on the even rings and $\Lambda_n/n$ is nonincreasing to $f$ by T-B (3). Thus $w_n\ge0$, and it is convex with $w_n\to0$ by T-B (3). A positive discrete slope would contradict this limit by convexity, so its slopes are nonpositive. For large $n$ take an even integer $k$ nearest to $n/2$. The slope $(w_{n+2}-w_n)/2$ is at least $(w_n-w_k)/(n-k)\ge -K/(k(n-k))$ by convexity and T-B (3). This proves the claimed remainder bound on successive differences.

**⟨1⟩3.** The first mesh test implies the heat bound globally.

> **⟨2⟩1.** The weighted heat $Z_W(m_j,b_+)$ is bounded by a fixed $C_+<2$ for all large $j$.
>
> **Proof.** Each term $e^{-b_+ E}$ with $E\ge0$ is at most one by the common ground subtraction of T-A. Thus $\mathscr P(m_j,b_+m_j)\le1/Z_W(m_j,b_+)$, by bounding each squared heat eigenvalue by itself in the numerator. The strict lower limit gives the claim.
>
> **⟨2⟩2.** For $0<s\le b_+$ and $T=sn$ large enough, the largest mesh point $m\le T/b_+$ satisfies $m\le n$ and $b_+\le T/m\le Mb_+$, where $M=\sup_j m_{j+1}/m_j$.
>
> **Proof.** The next mesh point is larger than $T/b_+$ and at most $Mm$. Choose $T$ sufficiently large that $m$ lies in the tail where ⟨2⟩1 holds. The bound $m\le n$ follows from $T=sn$ and $s\le b_+$.
>
> **⟨2⟩3.** For these $n,T,m$, the logarithm of $Z_W(n,s)$ is bounded by a constant times $1+1/s$.
>
> **Proof.** Put $G_1(l,T)=W(l,T)/\mathcal D$. Step 1 gives
> $$
> e^{-Tfn}G_1(n,T)\le
>            \big(e^{-Tfm}G_1(m,T)\big)^{n/m}.
> $$
> The term in parentheses is $e^{T w_m} Z_W(m,T/m)/\mathcal D$. Bound $T w_m$ by T-B (3) and $T/m\le Mb_+$. Bound the heat by ⟨2⟩1 and positivity since $T/m\ge b_+$. Now $n/m\le Mb_+/s$, and the factor returning to $Z_W(n,s)$ is $\mathcal D e^{-T w_n}$, bounded by step 2.
>
> **⟨2⟩QED.** At bounded $T$ the exponential dimension bound from the fixed generating site gives $\log Z_W(n,s)\le C n \le C'/s$, since the scaled energies are nonnegative and $n=T/s$. At $s>b_+$ use monotonicity and the bound at $b_+$. This and ⟨2⟩3 give the stated heat estimate for $0<s\le1$.

**⟨1⟩4.** For the two functions
$$
   U(n,T)=\log W(n,T)-Tfn,\qquad V(n,T)=\log F_1(n,T)-Tfn,
$$
the values are uniformly bounded in absolute value at $T/n$ in a compact positive interval. Their changes in $T$ are bounded by $C|T-T'|/n$ while both aspects stay in that interval.

**Proof.** Either centred logarithm is $T w_n+\log Z(n,T/n)$ where $Z$ is the corresponding weighted or unit heat with ground subtraction. The first term is bounded by T-B (3). The second is bounded above by step 3 and monotonicity, and bounded below by zero because the unit ground contributes one. The derivative in $T$ is $w_n$ minus $n^{-1}$ times the mean scaled energy. For $T/n\ge a>0$ the mean is bounded by a constant times $Z_W(n,a/2)$, using $x e^{-a x}\le C_a e^{-a x/2}$ and partition function at least one. Use step 3 and $w_n=O(n^{-1})$ to bound the derivative and integrate.

**⟨1⟩5.** At fixed $T/m\in[a,b]$ and $m\le n\le2m$, the changes from $m$ to $n$ of $U,V$ are bounded by $C_{a,b}(n-m)/m$.

**Proof.** For every even $l$ between an even integer nearest $m/2$ and $4m$, the aspect $T/l$ stays in a compact positive interval depending only on $a,b$. Thus the corresponding values of each function are bounded by a common $K$ by step 4. Each is convex as a function of even length by step 1 and subtraction of a linear term. Any discrete slope between $m$ and $2m$ lies between the secant toward the left sample at approximately $m/2$ and the secant toward the right sample at $4m$. Their magnitudes are bounded by $2K$ divided by a distance at least $m/3$ for large $m$. Sum the resulting discrete slope bounds.

**⟨1⟩QED.** For the temporal ratio, the bulk term cancels, leaving $U(n,2un)-2U(n,un)$. For the spatial ratio the centred expression is $V(2n,un)-2V(n,un)-\log\mathcal D$. In each entry compare lengths at the same time and then times at the same length by steps 4–5. The aspects used in those steps lie in a fixed compact positive interval for $u\in[a,b]$ and $m\le n\le2m$. This gives (4). If $m_j\le n<m_{j+1}$ with $m_{j+1}/m_j\to1$, the changes tend to zero uniformly in that interval of aspects. The limiting extrema therefore agree. Apply PR10 T-C on the resulting full even schedule for its spectral conclusions.

For example, even squares $m_j=2j^2$ suffice for the two cylinder inequalities of one fixed interaction. Before the mesh comparison the reflection hypotheses apply on all large even rings. The proof uses the unmarked traces and gives no comparison of shrinking-window measurements or vacuum energy profiles at skipped lengths. Its constants come from one interaction and its sampled heat bounds. Fitting different interactions at the sample sizes is the difficulty in §1.
