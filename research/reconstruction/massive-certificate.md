# Can two cylinder sizes certify a massive band?

*19 December 2026. PR66, proposed. The two-moment argument is due to Opus 5.5 (private U3). The doubling argument, full even-size comparison and coexistence example are by Sol.*

Two circumferences and two microscopic times suffice under the finite reflection hypothesis and a condition on the proposed puncture ranks. The same interaction then gives an exponentially narrow band, separated from the rest of the spectrum by a fixed positive unscaled gap. A path connecting different certified rank vectors has a parameter outside all the certificates. An explicit example shows that its only such parameter can be a coexistence point.

## 1. The finite-scale criterion

**Inputs.** Use the fixed reflected bonds and even-ring conventions of [PR10 T-A](pressure.md#1-bonds-measurements-and-the-spatial-transfer). The strands and the bonds are fixed at every size and in every puncture. Write $L_{z,N}$ for the heat generator in simple puncture $z$, $\Lambda_N$ for the joint top attained in the unit puncture, and

$$
 F_z(N,T)=\operatorname{Tr}e^{T L_{z,N}},\qquad
 G(N,T)=C F(N,T),\qquad D_{z,N}=N(\Lambda_N-L_{z,N}).
$$

Here $T>0$ is microscopic time, $C$ is the invertible torus turn, and $F,G$ are ordinary trace vectors. Use all even $N\ge n_*$ from T-A. Put $\mathcal D=\dim\mathcal C$, so $C_{1z}=d_z/\mathcal D>0$. Fix a nonnegative integer vector $m$ on the simple punctures with $Cm=m$ and $m_1=1$. Let $J=\{z:m_z>0\}$ and impose the finite condition

$$
 x\ge0,\quad x_1=0,\quad x_{J^c}=0,\quad (Cx)_{J^c}=0
 \quad\Longrightarrow\quad x=0 .                                      \tag{1}
$$

Call $(n,t)$ certified with error $\delta$ if $n\ge n_*$ is even, $t>0$, and the following comparisons hold at $N\in\{n,2n\}$ and $T\in\{t,2t\}$.

$$
 \max_z\left|\frac{F_z(N,T)}{F_1(N,T)}-m_z\right|\le\delta,\qquad
 \frac{F_1(N,2t)}{F_1(N,t)^2}\ge1-\delta,\qquad
 \frac{G_1(2n,T)}{G_1(n,T)^2}\ge1-\delta.                                \tag{2}
$$

The second ratio doubles time at the same size, and the third doubles size at the same microscopic time. Neither contains a further dimension factor.

**Output PR66.1.** There are $K\ge1$, $0<\delta_0<1/2$, with $K\delta_0<1$, depending only on $(C,m)$, such that (2) with $0\le\delta\le\delta_0$ implies (2) at $(2n,2t)$ with error $K\delta^2$. For a fixed successful seed there are a bulk constant $f\in\mathbb R$ and constants $c,A,g>0$ with the following conclusions on every sufficiently large even $N$.

- $0\le\Lambda_N-Nf\le A e^{-cN}/N$. In label $z$ exactly $m_z$ eigenvalues of $L_{z,N}$, counted with multiplicity, have deficit at most $A e^{-cN}/N$ from $\Lambda_N$. Every other eigenvalue has deficit at least $g$.
- On each compact interval of positive aspects $T/N$, the complementary heat after the common top subtraction is exponentially small, and $e^{-TNf}F_z(N,T)=m_z+O(e^{-c' N})$ for some $c'>0$ uniform on that interval and on the labels. In particular $\operatorname{Tr}e^{-bD_{z,N}}\to m_z$ exponentially for every fixed $b>0$.

The proof uses the same unit top in all labels. A one-dimensional unit band means a simple unit ground. The unscaled gap in the output is to the complement of the entire puncture band.

**⟨1⟩1.** For fixed $T>0$, there is a number $y(T)>0$ such that, at each even $N\ge n_*$,

$$
 y(T)^N\le G_1(N,T),\qquad G_1(2N,T)\le y(T)^N G_1(N,T).
                                                                         \tag{3}
$$

> **⟨2⟩1.** At fixed time and mesh let $y_M=\|R_{1,M}(T)\|$, with the PR10 T-A transfer matrices. All absolute eigenvalues in all labels are at most $y_M$.
>
> **Proof.** This is PR10 T-A step 4. The traces at even sizes are the sums of the corresponding powers of the absolute eigenvalues.
>
> **⟨2⟩2.** The sequence $y_M$ has one positive limit.
>
> **Proof.** At any fixed even $N' > N\ge n_*$, comparison of the two unit mesh powers gives
> $$
> \left(\frac{G_1(N',T)}{G_1(N,T)}\right)^{1/(N'-N)}
> \le\liminf_M y_M\le\limsup_M y_M\le G_1(N',T)^{1/N'}.
> $$
> The first bound at $N'=2N$ is positive by the unit row formula and the nonzero unit heat. The sequence $G_1(N',T)^{1/N'}$ for even $N'>N$ is bounded above by $G_1(N,T)^{1/N}$, by the monotonicity of the $\ell^p$ norms before the fixed-size mesh limit. It is bounded below by the positive lower bound just obtained for $\liminf_M y_M$. The ratio of the right and left endpoints in the display is $\big(G_1(N,T)^{1/N}/G_1(N',T)^{1/N'}\big)^{N/(N'-N)}$. It tends to one as even $N'\to\infty$.
>
> **⟨2⟩QED.** The unit mesh sum contains a maximal power, and its $2N$-th moment is at most its $N$-th moment times $y_M^N$. Pass to the fixed-size mesh limit using ⟨2⟩2 to get (3).

**⟨1⟩2.** Suppose (2) holds with $\delta$ sufficiently small depending only on $(C,m)$. Fix $L\ge2$. At $T=t,2t$ and every even $N$ with $1\le N/n\le L$,

$$
 \frac{F(N,T)}{y(T)^N}=m+O_L(\delta),\qquad
 \frac{G(N,T)}{y(T)^N}=m+O_L(\delta).                                    \tag{4}
$$

If $N/n\ge2$, then the turned entries in the unit and off $J$ differ from $m_w$ by $O_L(\delta^2)$. Here and below the constants in $O_L$ also depend on $(C,m)$, and vector estimates use the maximum norm.

> **⟨2⟩1.** Formula (4) holds at the two input sizes.
>
> **Proof.** For $T=t,2t$, (2) and (3) give $1\le G_1(n,T)/y(T)^n\le(1-\delta)^{-1}$. The same ratio at $2n$ lies between one and the ratio at $n$. At both sizes the unit row of $C$ applied to $F/F_1$ gives $G_1/F_1=(Cm)_1+O(\delta)=1+O(\delta)$. The first comparison of (2) and the turn give both estimates in (4).
>
> **⟨2⟩2.** The spatial moments interpolate by the same transfer matrices.
>
> **Proof.** At fixed $T$ and sufficiently fine mesh, use the list $s_i=(|\xi_i|/y_M)^n\in[0,1]$ in label $w$, where $\xi_i$ are the transfer eigenvalues. The limits of $\sum_i s_i$ and $\sum_i s_i^2$ are both $m_w+O(\delta)$ by ⟨2⟩1 and ⟨1⟩1. For $1\le\theta\le L$ and $0\le s\le1$,
> $$
> 0\le s-s^\theta\le \max(1,L-1) s(1-s).
> $$
> For $\theta\le2$ this follows by monotonicity in $\theta$. For $\theta\ge2$ use the derivative bound on $s^{\theta-1}$. Take $\theta=N/n$ and let the mesh tend to zero. The difference of the first and second moments gives the error at the interpolated power.
>
> **⟨2⟩3.** For $\theta\ge2$ the off-support error and the unit error are quadratic.
>
> **Proof.** Off $J$ the first moment has limit $O(\delta)$ and $\sum_i s_i^\theta\le (\sum_i s_i)^2$. In the unit remove one entry equal to one. The first moment of the remaining entries has limit $O(\delta)$ by ⟨2⟩1 and obeys the same bound after raising entries to the power $\theta$.
>
> **⟨2⟩QED.** Apply $C^{-1}$ to the turned estimate of ⟨2⟩2. Use ⟨2⟩3 for the improved turned entries.

**⟨1⟩3.** Under the same bounds on $N/n$, let $q_i=\exp(-t(\Lambda_N-E_i))\in(0,1]$ for the eigenvalues $E_i$ in any puncture $z$. For sufficiently small $\delta$ depending on $(C,m,L)$, exactly $m_z$ of these entries exceed $1/2$. Uniformly in the labels,

$$
 \sum_{q_i>1/2}(1-q_i)+\sum_{q_i\le1/2}q_i=O_L(\delta),\qquad
 N\log y(t)-t\Lambda_N=O_L(\delta).                                     \tag{5}
$$

> **⟨2⟩1.** The ratio of the two spatial scales in the heat obeys $y(2t)^N/y(t)^{2N}=1+O_L(\delta)$.
>
> **Proof.** The unit temporal ratio at $n$ lies in $[1-\delta,1]$. The upper bound follows by squaring the sum of the positive heat weights. Apply (4) at $n,t$ and $n,2t$ to obtain the desired ratio with exponent $n$. Raising it to $N/n\in[1,L]$ preserves a linear bound by the mean value theorem on a fixed positive interval around one.
>
> **⟨2⟩2.** At both times the normalisation can be returned from the spatial scale to the common unit top.
>
> **Proof.** Put $\kappa=y(t)^N e^{-t\Lambda_N}$. By (4) and ⟨2⟩1, the sums $\sum_i q_i$ and $\sum_i q_i^2$ in label $z$ are $\kappa(m_z+O_L(\delta))$ and $\kappa^2(m_z+O_L(\delta))$. In the unit label the first sum is at least one, since one $q_i=1$, and the second is at most the first. Since $m_1=1$, these bound $\kappa$ below and above by $1+O_L(\delta)$. Decreasing the error threshold gives the logarithm bound in (5) and both normalised sums $m_z+O_L(\delta)$.
>
> **⟨2⟩QED.** The difference of the sums in ⟨2⟩2 is $\sum_i q_i(1-q_i)=O_L(\delta)$. For $q_i>1/2$, $1-q_i\le2q_i(1-q_i)$, and for $q_i\le1/2$, $q_i\le2q_i(1-q_i)$. The resulting bound is (5). The first moment and (5) place the integer count of entries above $1/2$ within $O_L(\delta)$ of the integer $m_z$. Choose the threshold so that this error is less than $1/2$.

**⟨1⟩4.** For $N=2n,4n$ and $T=2t,4t$,

$$
 e^{-T\Lambda_N}F_z(N,T)=m_z+O(\delta^2).                                \tag{6}
$$

> **⟨2⟩1.** The deficits $a_z=\sum_{q_i>1/2}(1-q_i^2)$ form a nonnegative vector supported on $J$ with $a_1=0$, and $e^{-2t\Lambda_N}F_z(N,2t)=m_z-a_z+O(\delta^2)$.
>
> **Proof.** Apply (5) with $L=4$. The unit entries above $1/2$ consist of the lone entry equal to one. On the complement of the band, the sum of the squares is at most the square of the remaining sum from (5).
>
> **⟨2⟩2.** The vector $a$ is $O(\delta^2)$.
>
> **Proof.** The turned normalised trace $e^{-2t\Lambda_N}G_w(N,2t)$ is $O(\delta^2)$ off $J$, by the improved part of step 2 and the bounded factor $y(2t)^N e^{-2t\Lambda_N}$ of step 3. Turn the formula of ⟨2⟩1 and use $Cm=m$ to obtain $(Ca)_{J^c}=O(\delta^2)$. If the cone of nonnegative vectors supported on $J$ with zero unit entry contains a unit vector, (1) and compactness give a positive minimum of $\|(Cx)_{J^c}\|_\infty$ on its unit sphere. Otherwise $a=0$. In the former case homogeneity gives $\|a\|_\infty=O(\delta^2)$ as well.
>
> **⟨2⟩QED.** The heat weights at $T=2t,4t$ are the second and fourth powers of $q_i$. The complement contributes at most its second moment, and on the band $1-q_i^4\le2(1-q_i^2)$. Use ⟨2⟩1–2.

**⟨1⟩5.** The certificate propagates from $(n,t)$ to $(2n,2t)$. In this propagation,

$$
 0\le 2\Lambda_{2n}-\Lambda_{4n}=O(\delta^2/t).                          \tag{7}
$$

> **⟨2⟩1.** The spatial ratio at sizes $2n,4n$ and time $2t$, normalised by the two actual top factors, differs from one by $O(\delta^2)$ before and after the top factors are removed.
>
> **Proof.** Before removing them, the turned unit powers at both sizes divided by the corresponding powers of $y(2t)$ are $1+O(\delta^2)$ by the unit improvement of step 2. Thus their ratio is $1+O(\delta^2)$. After removing the actual top factors, both turned traces are $1+O(\delta^2)$ by (6) at $2t$ and $(Cm)_1=1$.
>
> **⟨2⟩2.** The bound (7) holds and the spatial ratio at $4t$ is at least $1-O(\delta^2)$.
>
> **Proof.** At any time $T$, even-power comparison gives $G_1(4n,T)\le G_1(2n,T)^2$. At fixed sizes the unit row of $C$ is positive and the common joint top lies in the unit puncture. Taking $T^{-1}\log$ and sending $T\to\infty$ gives the sign in (7). By ⟨2⟩1, $\exp[-2t(2\Lambda_{2n}-\Lambda_{4n})]=1+O(\delta^2)$. Take logarithms to get the upper bound in (7). The spatial ratio at $4t$ is $\exp\!\big[-4t(2\Lambda_{2n}-\Lambda_{4n})\big]\big(1+O(\delta^2)\big)$ by (6) and $Cm=m$.
>
> **⟨2⟩QED.** Formula (6) gives both forward comparisons in (2) with error $O(\delta^2)$. The preceding substeps give both spatial comparisons. Take $K\ge1$ at least all constants in these comparisons with $L=4$. Decrease $\delta_0$ to meet their error thresholds and $K\delta_0<1$.

**⟨1⟩6.** The conclusions about spectra and bulk energy hold on the entire even schedule.

> **⟨2⟩1.** At $n_j=2^j n$, $t_j=2^jt$, the certified error is at most $\delta_j=K^{-1}r^{2^j}$, where $r=K\delta<1$.
>
> **Proof.** Iterate step 5. A seed with zero error can be used with any strictly positive $\delta\le\delta_0$, so take $r>0$ below.
>
> **⟨2⟩2.** For $n_j\le N<2n_j$ even, the band near the common top has the stated widths and complement gap.
>
> **Proof.** Use (5) with $(n,t)=(n_j,t_j)$ and $L=2$. For $q_i>1/2$, $-\log q_i\le2(1-q_i)$, so the deficits are $O(\delta_j/t_j)$. For $q_i\le1/2$, $q_i\le C_2\delta_j$ for a fixed $C_2>0$, by (5). Thus the deficits are at least $|\log r|/(2t)$ for all sufficiently large $j$. The band width bound follows since $t_j=t n_j/n$ and $\delta_j=K^{-1}\exp(-n_j|\log r|/n)$.
>
> **⟨2⟩3.** The dyadic bulk density $\Lambda_{n_j}/n_j$ converges to an $f$ with $|\Lambda_{n_j}-n_j f|=O(\delta_j/t_j)$.
>
> **Proof.** For $j\ge1$ apply (7) at the preceding seed in ⟨2⟩1. It gives $0\le2\Lambda_{n_j}-\Lambda_{n_{j+1}}\le C_3\delta_j/t_j$, since $\delta_j=K\delta_{j-1}^2$ and $t_j=2t_{j-1}$. Divide by $2n_j$ and sum over $j$ and its successors. The summable tail is $O(\delta_j/(t_j n_j))$ since both lengths double and the errors decrease. This gives the claimed convergence and rate.
>
> **⟨2⟩QED.** For an even $N$ between consecutive dyadic sizes, the last relation of (5) applied with the same $t_j$ at $n_j$ and $N$ gives $|\Lambda_N-(N/n_j)\Lambda_{n_j}|=O(\delta_j/t_j)$. Along with ⟨2⟩3 this gives the bulk estimate on all even $N$. Its sign follows from the same even-power comparison as in ⟨1⟩5 ⟨2⟩2 at $N,2N$. The densities along the doublings of that $N$ decrease to the just established limit $f$.

**⟨1⟩7.** The heat estimates hold on every compact interval $[a,B]$ of positive aspects, where $a>0$.

**Proof.** Write $b_0=t/n$. For any sufficiently large even $N$ choose the largest $n_j\le N\min(1,a/b_0)$. Then $N/n_j$ lies in $[1,2\max(1,b_0/a)]$ and $t_j=b_0 n_j\le aN\le T$ on this aspect interval. The ratios $T/t_j$ are bounded above by $2B\max(1,b_0/a)/b_0$. Apply (5) at $(n_j,t_j)$ with that fixed size-ratio bound. The complementary heat sum at $T$ is at most its sum at $t_j$. The sum of the band deficits of the heat entries grows by a factor at most $T/t_j$, by $1-q^s\le s(1-q)$ for $q\in[0,1]$, $s\ge1$. These errors are exponentially small in $N$ because $n_j$ is bounded below by a positive multiple of $N$. The band is the same band as in step 6 since it consists of the $m_z$ largest heat entries in each label. Passing from the top subtraction to $Nf$ costs another factor $1+O(e^{-cN})$ by step 6 and $T\le BN$.

**⟨1⟩8.** If the category is nontrivial, both dimension-weighted purity comparisons of [PR10 T-C (4)](pressure.md#3-two-strict-purity-tests) tend to $1/\mathcal D$ for a certified interaction at any respective fixed positive aspects. The joint scaled gap required by PR1 §2 fails.

**Proof.** By the unit row of $C$, $\sum_z d_z m_z=\mathcal D$. Step 7 gives $e^{-TNf}\sum_z d_z F_z(N,T)\to\mathcal D$ and $e^{-TNf}F_1(N,T)\to1$, uniformly on compact positive aspects. The bulk exponential cancels in each comparison of T-C (4), yielding the displayed limits. Nontriviality gives $\mathcal D>1$, so there is a nonunit $z$ with $m_z>0$ since $m_1=1$. Step 6 puts that label's lowest scaled energy within $O(e^{-cN})$ of zero.

**⟨1⟩QED.** Step 5 proves propagation with constants independent of the seed size, time and bond norms. Steps 6–7 give the spectral, bulk and heat conclusions. The estimates use the microscopic time convention of PR10, with $T=bN$ for scaled inverse temperature $b$.

## 2. Rank vectors supported on twist-one labels

**Inputs.** Use the turn matrix of PR66.1, with the double-crossing convention of [A78.1](../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings). Let $J$ consist of labels with twist one. Use the normalised modular matrices $S_{\mathrm{mod}},\Theta$, where $\Theta$ is the diagonal twist matrix in the convention of the modular relation. Its fixed-coordinate subspace is the same if the twists are inverted. The relation $(S_{\mathrm{mod}}\Theta)^3=S_{\mathrm{mod}}^2$ follows from the modular relations and trivial multiplicative central charge of a unitary centre. [Bakalov–Kirillov, (3.1.17), p. 51](https://ncatlab.org/nlab/files/BakalovKirillov-Ch3-ModularTensorCategories.pdf#page=5), [Davydov–Müger–Nikshych–Ostrik, Lemma 5.27 and its proof, p. 28](https://arxiv.org/pdf/1009.2117#page=28)

**Output PR66.2.** Condition (1) holds for this $J$.

**⟨1⟩1.** If both $v$ and $S_{\mathrm{mod}}v$ are supported on $J$, then $S_{\mathrm{mod}}v=v$.

**Proof.** From the modular relation, $S_{\mathrm{mod}}\Theta S_{\mathrm{mod}}=\Theta^{-1}S_{\mathrm{mod}}\Theta^{-1}$. Apply it to $v$. By support, $\Theta$ fixes both $v$ and $S_{\mathrm{mod}}v$. Thus $S_{\mathrm{mod}}^2v=S_{\mathrm{mod}}v$, and invertibility gives the claim.

**⟨1⟩2.** If both $x$ and $Cx$ are supported on $J$, then $Cx=x$.

**Proof.** By A78.1 the two orientations use the normalised modular matrix and its inverse. In the first case use step 1 with $v=x$. In the second use it with $v=Cx$, for which $S_{\mathrm{mod}}v=x$.

**⟨1⟩QED.** For $x$ in (1), the previous step and the positive unit row of PR10 T-A give $0=x_1=(Cx)_1=\mathcal D^{-1}\sum_z d_z x_z$. All $d_z$ are positive and all $x_z$ nonnegative, so $x=0$.

For Haagerup the three Lagrangian rank vectors of [HJ29 §4](../haagerup-extensions.md#4-relative-classification-for-the-haagerup-input) have twist-one support, so their cone comparisons require no numerical test. The middle rank vector is the arithmetic mean of the other two. Thus at exact coexistence a sum of the two outer rank vectors and two copies of the middle one give the same leading unmarked trace vector.

## 3. A fixed parameter outside the certificates

**Inputs.** Keep the site and category fixed. Let $\lambda\mapsto(A_\lambda,B_\lambda)$ be norm-continuous on a connected parameter space, with the PR10 reflection hypothesis and its fixed even schedule at every $\lambda$. For each admissible $m$ from §1, let $U_m$ consist of the parameters for which some $n,t$ satisfy (2) with $\delta<\delta_0(m)$. Use the constants and thresholds of PR66.1.

**Output PR66.3.** Each $U_m$ is relatively open, and the $U_m$ are pairwise disjoint. If at least two of them are nonempty, some fixed $\lambda_*$ is outside their union. At this parameter (2) fails for every admissible $m$, every seed $n,t$ and every $\delta<\delta_0(m)$.

**⟨1⟩1.** The sets $U_m$ are open.

**Proof.** At a witness $n,t$, the spectra and traces arise from finite matrices depending continuously on the bonds. The denominators in (2) are positive by PR10 T-A. Pick any number strictly between the witness error and $\delta_0(m)$. The finitely many inequalities persist with the larger error in a neighbourhood.

**⟨1⟩2.** The sets are disjoint.

**Proof.** On each one PR66.1 gives $\lim_{N\to\infty}\operatorname{Tr}e^{-D_{z,N}}=m_z$ on all large even sizes for all labels. The common unit subtraction at each parameter makes these vectors unique. The catalog of admissible vectors is finite because $m_1=1=(Cm)_1$ implies $\sum_z d_z m_z=\mathcal D$.

**⟨1⟩QED.** If two of the sets are nonempty, coverage by disjoint relatively open sets would disconnect the parameter space. Any point in the complement works with the same interaction on every ring.

**Scope.** The conclusion concerns exclusion from a sufficient finite-size test. Obtaining critical dynamics at such a point requires spectral estimates beyond this exclusion, including distinguishing a finite positive scaled excitation from exact or asymptotically degenerate vacua. The local preparation and physical time requirements of [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) remain separate. The example in §5 isolates the coexistence obstruction.

## 4. One solvable seed in every reflected category

**Inputs.** Use any symmetrically self-dual PR10 strand $u$ of dimension $d$, with $Y=u u$ generating. Take the cup $R:1\to u u$ of PR10, $P=RR^*/d$, and heat bonds $A=dP-d^{-1}1$, $B=0$. Put $m_z=\dim\operatorname{Hom}(Fz,1)$. Use [A1 §2](../annulus-lattice.md#2-results) and the empty torus of [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace).

**Output PR66.4.** For each even $n\ge n_*$ these bonds satisfy (2) for $m$ with error tending to zero as $t\to\infty$ at fixed $n$.

**⟨1⟩1.** The bonds satisfy (R), and $m$ meets the finite conditions of §1.

**Proof.** By [A24.1](../turned-strip.md#1-the-cut), the turned internal bond is $1-P$. The empty torus has trace $m_z$ in either reading, so $Cm=m$ by A52.1. Also $m_1=1$. If $m_z>0$, the cut bend at the empty word is identity on a nonzero $\operatorname{Hom}(Fz,1)$ space and equals $\theta_z^{-1}$ there by A1 item 4. Hence $\theta_z=1$. Apply PR66.2.

**⟨1⟩2.** For every allowed $N$, the joint top is $N(d-d^{-1})$, with rank vector $m$ and a gap of at least $d$ to the complement.

**Proof.** There are only the disjoint internal cup bonds. Each local top projection is $P$ with gap $d$, and their product has image $\operatorname{Hom}(Fz,1)$ after contraction with the $N$ normalised cups. In particular the product has nonzero unit image. The complementary spectrum of the commuting projections loses at least one local reward $d$.

**⟨1⟩QED.** At the two fixed sizes send $t\to\infty$ in the top-subtracted traces. They tend to $m$ by step 2, and the turned traces have the same limits by step 1. The bulk top is exactly linear in $N$, so all factors from the top cancel in the purity ratios. This proves (2).

## 5. A phase-changing path with only massive coexistence in the complement

**Inputs.** Work in the untwisted $\mathrm{Vec}_{\mathbb Z_2}$, in the grade basis. Let $u=(1\oplus g)_a\oplus(1\oplus g)_b$, where $g$ is the nontrivial grade, and $Y=u u$. Use its real standard cup $R=R_a+R_b$, where $R_c=|c,0;c,0\rangle+|c,1;c,1\rangle$ and $|c,\epsilon\rangle$ is the basis vector of grade $\epsilon$ in summand $c$. Write $P_c$ for the projection onto that strand summand. Let $Z_a$ be the grade sign on summand $a$, extended by zero, and let $X_b$ flip the grade on summand $b$, extended by zero. Its tensor square is grade-preserving. Put $Q=P_a-P_b$ and $P_{=}=P_a\otimes P_a+P_b\otimes P_b$. For a fixed $J_0>0$ take the PR10 bonds

$$
 \begin{split}
 A&=J_0 P_{=}+X_b\otimes X_b-\tfrac{J_0}{2}1,\\
 B_\lambda&=J_0 P_{=}+X_b\otimes X_b+Z_a\otimes P_a+P_a\otimes Z_a
               +\tfrac{\lambda}{2}(Q\otimes1+1\otimes Q),\qquad -1\le\lambda\le1 .
 \end{split}                                                            \tag{8}
$$

Use [A1–A2](../annulus-lattice.md#2-results), the cup turn of [A24.1](../turned-strip.md#1-the-cut), and the modular formula of [A78.1](../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings). Use one simple puncture for each $(\ell,\chi)$, with total grade $\ell\in\mathbb Z_2$ and half-braiding character $\chi$ on the grade group. The notation $+$ and $-$ refers to the value $\chi(g)$. The unit puncture is $(0,+)$.

**Output PR66.5.** The family satisfies (R). Every $\lambda>0$ is in $U_{m^a}$ and every $\lambda<0$ is in $U_{m^b}$, where

$$
 m^a_{(\ell,\chi)}=1_{\{\ell=0\}},\qquad
 m^b_{(\ell,\chi)}=1_{\{\chi=+\}}.                                       \tag{9}
$$

The complement in PR66.3 is exactly $\{0\}$. At $\lambda=0$ the joint top has exact rank vector $m^a+m^b$ and the gap to its complement is at least $2\min(1,J_0)$ on every allowed ring. In particular the two unit vacuum levels coincide at all sizes. The top energy per cell is $3J_0/2+2+|\lambda|$, with a jump in its derivative at zero.

**⟨1⟩1.** Formula (8) satisfies (R), and the cell contains the unit and generates.

> **⟨2⟩1.** The turn of $A$ is positive and annihilates the cup.
>
> **Proof.** On real grade-basis matrices the A24.1 turn of $M\otimes N$, whenever this tensor is grade-preserving, is $|(1\otimes M)R\rangle\langle(1\otimes N)R|$ by expanding the two bends in the grade basis. Thus $S(P_c\otimes P_c)=|R_c\rangle\langle R_c|$ and the turn of $X_b\otimes X_b$ is the positive rank-one operator on $(1\otimes X_b)R\perp R$. The sum of the first two rank-one operators has eigenvalue two on the span of $R_a,R_b$. The turn of the scalar subtraction is $-J_0 |R\rangle\langle R|/2$, which removes exactly the eigenvalue $2J_0$ on the line of $R$, since $\|R\|^2=4$.
>
> **⟨2⟩2.** The turn of $B_\lambda$ is Hermitian.
>
> **Proof.** Use the same matrix identity. The two field terms turn to a rank-one operator and its adjoint, and the two bias terms do the same. The remaining turned terms are Hermitian by ⟨2⟩1.
>
> **⟨2⟩QED.** Combine the substeps. Both grades occur in $Y$, directly from the two grades in $u$.

**⟨1⟩2.** The labelled strand-summand strings give reducing blocks. In a block with both labels present, the heat top before the scalar subtraction is at most

$$
 N(2J_0+2+|\lambda|)-2J_0 .                                              \tag{10}
$$

> **⟨2⟩1.** The heat sum preserves every fixed string and the seam changes the sign of only a wrapped $X_b\otimes X_b$ bond when $\chi(g)=-1$.
>
> **Proof.** In this category a simple central object has one grade $\ell$, since the half-braiding preserves grade and multiplicativity makes its simple action a character. A1 on the grade basis moves a fine strand cyclically and multiplies by $\chi(g)^\epsilon$ for the moved grade $\epsilon$. This follows by contracting the basis vector in the cup of A1 §1. A wrapped coupon is therefore conjugated by the character on its moved leg. This fixes the diagonal terms and multiplies the one flipped leg in the wrapped $X_b\otimes X_b$ term by $\chi(g)$. All the local matrices and the character preserve the strand summand labels on their respective factors. The puncture retains total grade $\ell$.
>
> **⟨2⟩2.** Mixed strings lose at least $2J_0$ from the sum of the $J_0P_{=}$ terms.
>
> **Proof.** A cyclic string with both labels has at least two unequal adjacent pairs, and their contribution to $P_{=}$ is zero.
>
> **⟨2⟩3.** The field and flip terms together contribute at most $2N$ to the heat top on any mixed string.
>
> **Proof.** Each $a$ strand receives at most one grade-sign term, because the $B_\lambda$ pairs are disjoint. If there are $n_b$ strands of label $b$, there are at most $n_b$ adjacent $bb$ bonds. Each flip term on such a bond has norm one, also when the seam changes its sign. The total is bounded by the sum of the two label counts, which is $2N$.
>
> **⟨2⟩QED.** The bias contributes at most $N|\lambda|$, since each strand appears exactly once in a $B_\lambda$ pair. Add the previous bounds.

**⟨1⟩3.** In the all-$a$ and all-$b$ blocks respectively, before the scalar subtraction, the largest possible energies are $N(2J_0+2+\lambda)$ and $N(2J_0+2-\lambda)$, with rank vectors $m^a,m^b$ at those energies. Every other eigenvalue within each block is below its corresponding energy by at least two.

> **⟨2⟩1.** The all-$a$ block has the claimed energy and ranks.
>
> **Proof.** The field terms sum to the grade signs on every strand. All signs are positive on the all-grade-zero string, which belongs to degree zero and obeys either seam. Any negative grade sign lowers the energy by two. The other contributions are the constant $2NJ_0+N\lambda$.
>
> **⟨2⟩2.** The all-$b$ block has the claimed energy and ranks.
>
> **Proof.** Before imposing the grade, diagonalise the commuting single-strand flips in their two eigenvectors. An assignment of flip eigenvalues $x_i\in\{1,-1\}$ has bond signs $x_i x_{i+1}$ and seam bond sign $\chi(g)x_{2N}x_1$. Their product is $\chi(g)$. Thus all bond signs can be positive only for $\chi(g)=1$, in which case there are exactly two such assignments. Global grade parity interchanges them, producing one vector in each grade. Every other assignment loses at least two in the sum of the bond signs. Restricting to the grade subspaces cannot add spectral values. The remaining constant is $2NJ_0-N\lambda$.
>
> **⟨2⟩QED.** These computations give both claims. The scalar in $A$ subtracts $NJ_0/2$ from every value and is restored below.

**⟨1⟩4.** The nonzero parameters have the stated certificates.

**Proof.** The double crossing formula gives $C_{(\ell,\chi),(k,\psi)}=\chi(k)\psi(\ell)/2$. Summing those entries over either support in (9) gives $Cm^a=m^a$ and $Cm^b=m^b$. Their twists are one by A1 item 4 applied to the grade and character, and both vectors have unit rank one. Thus they satisfy PR66.2. At any fixed nonzero $\lambda$ the larger pure-block energy wins, with its rank vector by step 3. By (10) the mixed strings are uniformly lower. The competing pure block has deficit at least $2N|\lambda|$. In both tested sizes the common top is exactly linear in $N$ after the scalar is restored. Send $t\to\infty$ at these two fixed sizes. The top-subtracted traces approach the winning vector, and the turned traces do also. As in §4, the purity ratios approach one because the top is linear in $N$ and the unit entry is one.

**⟨1⟩QED.** At zero bias both pure-block tops attain the same energy, with the ranks of step 3. The other pure states and the mixed strings have the asserted fixed gap by steps 2–3. The finite top is $N(3J_0/2+2+|\lambda|)$. In the unit puncture at $\lambda=0$ at least two heat entries equal one after top subtraction. The temporal ratio in (2) is at most the reciprocal of the sum of the normalised heat entries, since every entry is at most one. This ratio is at most $1/2$ for every size and time. Since $\delta_0<1/2$, the parameter zero belongs to none of the $U_m$. Apply step 4 everywhere else.
