# When do successful fits give one fixed interaction?

*19 December 2026. PR50, proposed.*

[PR49 §1](variational-selection.md#1-a-compact-family-with-zero-testing-cost) shows that small changes in a local coefficient can change scaled heat and local preparation by order one. A two-sided estimate on the bulk pressure removes the part of this sensitivity due to a competing extensive energy. It gives a comparison of the centred energies and energy modes on their energy form domains. In the case of locally affine bulk pressure the comparison works for couplings converging at any rate.

## 1. Comparing the centred energy forms

**Inputs.** Fix the site, category, punctures and alternating geometry of [PR10 T-A and T-B](pressure.md#1-bonds-measurements-and-the-spatial-transfer). Let $x$ belong to the closed ball $\|x\|\le r_*$ of a finite-dimensional real normed vector space. Take affine Hermitian bonds $A(x),B(x)$ on that ball satisfying (R) there. Use the same cell, density convention of PR10, and all sufficiently large even rings for the entire ball. Denote the heat generator by $L_l(x)$, its common top by $\Lambda_l(x)$, the bulk heat density of T-B by $f(x)$, and $D_l(x)=l(\Lambda_l(x)1-L_l(x))$. Use $E_{m,l}(x)$ as in [PR1 §1](principle.md#1-the-underlying-data), with exactly this density and subtraction. All operators at fixed $l$ act on the same joint space, with the same simple puncture summands.

Let $x_n$ be a sequence in the ball, indexed by sufficiently large even $n$. Assume there are a real linear functional $q$, radii $0<2r_n\le r_*$ and a finite $M$ such that
$$
  n^2\sup_{\|x\|\le 2r_n}|f(x)-f(0)-q(x)|\le M,\qquad
                   \epsilon_n:=\frac{\|x_n\|}{r_n}\longrightarrow0.    \tag{1}
$$
The two-sided ball in (1) is in the chosen affine family. It may have smaller dimension than the full bond space. Fix any $0<c<C<\infty$, and use the same $x_n$ at all even circumferences $l\in[cn,Cn]$.

**Output PR50.1.** With $Q_l=1+D_l(0)$, uniformly on these $l$, there is $K<\infty$ such that
$$
 \begin{split}
 \left|l\big(\Lambda_l(x_n)-\Lambda_l(0)-lq(x_n)\big)\right|
                             &\le K\epsilon_n,\\
 \left\|Q_l^{-1/2}\big(D_l(x_n)-D_l(0)\big)Q_l^{-1/2}\right\|
                             &\le K\epsilon_n.                         \tag{2}
 \end{split}
$$
For $0<|m|<l$ the same comparison of $E_{m,l}(x_n)$ and $E_{m,l}(0)$ has upper bound $K(1+m^2)\epsilon_n$.

**⟨1⟩1.** There is a uniform $K_0$ such that $|\Lambda_l(x)-lf(x)|\le K_0/l$ on the ball and all sufficiently large even $l$. The functions
$$
             F_l(x)=l\big(\Lambda_l(x)-lf(0)-lq(x)\big)
$$
are convex and bounded in absolute value by $K_0+C^2M$ on $\|x\|\le2r_n$, for the $l$ in the asserted comparison.

**Proof.** In PR10 T-B step 4, the shared word and the size threshold depend on the site and geometry. The error in (2) there is proportional to $\|A(x)\|$, which is bounded on the closed ball. The proof of (3) there therefore gives the first assertion with one constant. Convexity holds because the common top is the supremum of affine expectations of $L_l(x)$ by T-A. Subtract the affine function and apply (1) with $l/n\le C$.

**⟨1⟩2.** On the segment from $-r_n\xi_n$ to $r_n\xi_n$, where $\xi_n=x_n/\|x_n\|$ when $x_n\ne0$, the slope of $F_l$ along the segment has absolute bound $2(K_0+C^2M)/r_n$.

**Proof.** For any two points in the indicated segment, convexity bounds their divided difference between the secants from $-2r_n\xi_n$ and to $2r_n\xi_n$, whose denominators are at least $r_n$. Use step 1 for the numerators. When $x_n=0$ the comparisons at $x_n$ are identities, so assume $x_n\ne0$ in the following estimates.

**⟨1⟩3.** The two scaled energy assertions of (2) hold. Also $D_l(\pm r_n\xi_n)+1\le K_1 Q_l$ for a fixed $K_1$.

> **⟨2⟩1.** Write $W_l(\xi_n)$ for the linear part of $L_l(x)$ in direction $\xi_n$ and put $V_l=l(W_l(\xi_n)-lq(\xi_n)1)$. Then
> $$
>      -D_l(0)-2(K_0+C^2M)1\ \le r_n V_l\le\
>             D_l(0)+2(K_0+C^2M)1 .
> $$
>
> **Proof.** For either sign, affineness gives the identity
> $$
> D_l(\pm r_n\xi_n)
>     =D_l(0)+(F_l(\pm r_n\xi_n)-F_l(0))1\mp r_nV_l .
> $$
> Both left sides are positive by T-A. Use the bound in step 1 on the scalar differences.
>
> **⟨2⟩QED.** The first line of (2) is step 2. In $D_l(x_n)-D_l(0)$, subtract $\|x_n\|V_l$ from this scalar difference and use ⟨2⟩1. The endpoint form bound follows from the same identity and ⟨2⟩1 at both signs.

**⟨1⟩4.** At $x=0,\pm r_n\xi_n$ the form $E_{m,l}(x)$ conjugated by $Q_l^{-1/2}$ has norm at most a fixed constant times $1+m^2$ for $0<|m|<l$.

> **⟨2⟩1.** For either the cosine or the sine of the mode $m$, let $H_{m,l}(x)$ be the Hermitian mode with that real weight. For a common $K_2$,
> $$
>       -2D_l(x)-K_2m^2 1\ \le H_{m,l}(x)\le\
>                 2D_l(x)+K_2m^2 1 .
> $$
>
> **Proof.** In PR10 T-B (2) choose the weights $t_j=1\pm g_j/2$, for $g_j$ the real trigonometric weight. Their mean is one since the mode is nonzero and $|m|<l$. All $t_j\ge1/2$. Their adjacent differences are at most $K|m|/l$, and the square root is Lipschitz on this interval of positive weights. The right side in (2) is at least $-K'm^2 1$ uniformly because $\|A(x)\|$ is bounded. Its left side is $D_l(x)\pm H_{m,l}(x)/2$. Use both signs.
>
> **⟨2⟩QED.** Conjugate the last inequalities by $Q_l^{-1/2}$ and use the endpoint form bound of step 3. Add the cosine form and $i$ times the sine form.

**⟨1⟩QED.** The nonzero mode has no scalar subtraction by its definition. It is affine in the bonds, so
$$
 E_{m,l}(x_n)-E_{m,l}(0)
       =\epsilon_n\big(E_{m,l}(r_n\xi_n)-E_{m,l}(0)\big).
$$
Use step 4 and apply step 3 to the energy assertions.

## 2. Passing from moving tests to fixed tests

**Inputs.** Use PR50.1 on all sufficiently large even $n$. Put $Z_{z,l}^x(s)=\operatorname{Tr}_{K_{z,l}} e^{-sD_l(x)}$ and $Z_{W,l}^x(s)=\sum_z d_z Z_{z,l}^x(s)$. Denote the unshifted cylinder ratios of [PR10 T-C (4)](pressure.md#3-two-strict-purity-tests) by $\mathscr T_n^x(b_+)$ and $\mathscr S_n^x(b_-)$. Both lengths $n,2n$ in $\mathscr S_n^x$ use the same $x$. Assume a fixed positive time $b_0$ at which $Z_{W,n}^{x_n}(b_0)$ is uniformly bounded, and a uniform positive gap above a simple unit-puncture ground for $D_n(x_n)$ within that puncture. The weighted temporal purity with a strict lower limit above $1/2$ supplies both inputs by the pointwise argument of T-C step 1. The unit temporal purity above $1/2$ supplies them as well, using the pointwise bound $Z_{z,n}^x\le d_z Z_{1,n}^x$ of T-A to bound the joint heat.

**Output PR50.2.** The fixed interaction $x=0$ has bounded joint heat $\log Z_{W,n}^0(s)\le C_0/s$ for $0<s\le1$ and a simple unit ground with a uniform positive unit gap. For every fixed $s>0$,
$$
 \left\|e^{-sD_l(x_n)}-e^{-sD_l(0)}\right\|_1\longrightarrow0
                  \qquad(cn\le l\le Cn,\ l\text{ even}),              \tag{3}
$$
uniformly on the indicated $l$ for each fixed $c,C$. The centred unit ground lines, the two cylinder ratios at fixed aspects, the unit temporal purity, the window test (S), and the vacuum propagation test at fixed $a,t,v>0$ have vanishing comparison errors at $x_n$ and $0$. The window errors are uniform in the size and position of the measured segment and over all its effects. In particular if the four tests of [PR1 §4](principle.md#4-a-shorter-criterion-when-a-bond-can-be-turned) hold in their stated orders with $x_n$ at the $n$th comparison, they hold for the single interaction $x=0$ on the entire large-even schedule.

**⟨1⟩1.** The asserted heat bounds hold for $x=0$ and at each fixed $s>0$ also for the moving $x_n$, uniformly at all even $l$ in the comparison. The unit gaps are bounded below uniformly at both coefficients.

> **⟨2⟩1.** The eigenvalues of $1+D_l(0)$ and $1+D_l(x_n)$ in each ordered puncture block are comparable by factors $1\pm K\epsilon_n$.
>
> **Proof.** Apply PR50.1 (2), conjugate back by $Q_l^{1/2}$, and use the finite min-max principle on each invariant summand. The same ground subtraction is used in each puncture, and the respective common subtraction is always from the top in the unit puncture of that interaction by T-A.
>
> **⟨2⟩2.** The fixed weighted trace at $2b_0$ is uniformly bounded on the full even schedule.
>
> **Proof.** Use ⟨2⟩1 at $l=n$. For all large $n$ the fixed eigenvalues of $D_n(0)$ are at least one half the moving eigenvalues of $D_n(x_n)$ minus one. Hence $Z_{W,n}^0(2b_0)\le e^{2b_0} Z_{W,n}^{x_n}(b_0)$. Apply the assumed bound.
>
> **⟨2⟩3.** Both unit ground lines are simple and both unit gaps are bounded below on comparable lengths $l$.
>
> **Proof.** First take $l=n$. The upper comparison for the moving energy plus one bounds the second unit eigenvalue of the fixed energy plus one from below by $(1+g)/(1+K\epsilon_n)$ if the moving unit gap is $g$. This gives a fixed positive gap on every large even length. Now use the lower comparison in ⟨2⟩1, at any $l$ in the comparison, from the fixed gap to the moving gap, and use T-A for a unit ground with exactly zero energy.
>
> **⟨2⟩QED.** Apply the proof of PR10 T-C step 2 to the fixed interaction, using ⟨2⟩2 as its fixed-time trace bound. This step uses T-A, T-B (3) and that bound. The lower comparison in ⟨2⟩1 then bounds each $Z_{W,l}^{x_n}(s)$ by $e^{sK\epsilon_n} Z_{W,l}^0(s/2)$ for all large $n$, giving the stated heat bounds. Use ⟨2⟩3 for the gaps.

**⟨1⟩2.** The comparison also gives
$$
 \|Q_l^{1/2}(e^{-sD_l(x_n)}-e^{-sD_l(0)})\|\longrightarrow0
$$
at each fixed positive $s$. If a continuous scalar function $a$ on $[0,\infty)$ has limit zero at infinity, the difference $a(D_l(x_n))-a(D_l(0))$ tends to zero in operator norm. Both limits are uniform on the comparable lengths.

> **⟨2⟩1.** Both $Q_l^{1/2}(P_l^{-1}-Q_l^{-1})$ and $P_l^{-1}-Q_l^{-1}$ have norm $O(\epsilon_n)$, where $P_l=1+D_l(x_n)$.
>
> **Proof.** Write $P_l=Q_l^{1/2}(1+K_l)Q_l^{1/2}$, with $\|K_l\|\le K\epsilon_n$ by PR50.1. Thus $Q_l^{1/2}(P_l^{-1}-Q_l^{-1})=((1+K_l)^{-1}-1)Q_l^{-1/2}$. The inverse difference is $O(\epsilon_n)$ since $K\epsilon_n\to0$ and $Q_l\ge1$. Multiplying by $Q_l^{-1/2}$ on the left gives the other bound.
>
> **⟨2⟩2.** For any fixed polynomial $p$,
> $$
>       \|Q_l^{1/2}\big(p(P_l^{-1})-p(Q_l^{-1})\big)\|
>                                                               \longrightarrow0 .
> $$
>
> **Proof.** Telescope the difference of each power, placing all $P_l^{-1}$ powers before the single inverse difference and all $Q_l^{-1}$ powers after it. If there are no powers on the left, use the weighted bound of ⟨2⟩1. Otherwise $\|Q_l^{1/2}P_l^{-1}\|\le(1-K\epsilon_n)^{-1}$ by the inverse formula there. The remaining powers are contractions. The unweighted bound of ⟨2⟩1 then suffices for those terms.
>
> **⟨2⟩3.** The heat approximations by polynomials can be made uniformly accurate in the weighted norm in this step.
>
> **Proof.** For $0<y\le1$ write $f_s(y)=e^{-s(y^{-1}-1)}$, with $f_s(0)=0$. The function $f_s(y)/y$ has continuous extension zero at zero. Approximate it uniformly by a polynomial $p(y)$, for instance by Bernstein polynomials, whose error is controlled by the modulus of continuity and the binomial variance bound $1/(4k)$ at degree $k$. Then $y p(y)$ approximates $f_s(y)$ with error at most a prescribed constant times $y$. By functional calculus the error in either heat, multiplied by $Q_l^{1/2}$ on the left, has norm at most this constant times $\|Q_l^{1/2}Q_l^{-1}\|$ or $\|Q_l^{1/2}P_l^{-1}\|$. Both are bounded by ⟨2⟩1 and positivity. Apply ⟨2⟩2 for the chosen polynomial before increasing its accuracy.
>
> **⟨2⟩QED.** The heat assertion is ⟨2⟩3. For the unweighted assertion approximate the continuous function on $[0,1]$ equal to $a(y^{-1}-1)$ for $y>0$ and zero at $y=0$, again by polynomials. Use ⟨2⟩2 with $Q_l^{-1/2}$ on the left. All inverse estimates are uniform in the comparison.

**⟨1⟩3.** The trace-norm comparison (3) holds, and the unit ground vectors can be phased so that
$\|Q_l^{1/2}(\Omega_l(x_n)-\Omega_l(0))\|\to0$ uniformly on the comparison.

> **⟨2⟩1.** The heat comparison holds in trace norm.
>
> **Proof.** At fixed $s>0$, multiply the heat function by a continuous cutoff equal to one on $[0,E]$ and vanishing above $E+1$. By step 1 the rank of each cutoff is bounded uniformly in $l$, since the count at energy at most $E+1$ is at most $e^{s(E+1)/2}Z_{W,l}^x(s/2)$ for either coefficient. Use step 2 for the operator norm difference of these cutoff heats. The difference has rank at most the sum of their ranks. The trace-norm tails before the cutoff comparison are bounded by $e^{-sE/2}Z_{W,l}^x(s/2)$. Increase $E$ after the size limit.
>
> **⟨2⟩2.** The phase-adjusted ground vectors have vanishing distance in the indicated form norm.
>
> **Proof.** Since $P_l\Omega_l(x_n)=\Omega_l(x_n)$ and $P_l\ge(1-K\epsilon_n)Q_l$, their moving ground has fixed energy expectation at most $K\epsilon_n/(1-K\epsilon_n)$. The fixed unit gap of step 1 now bounds the squared norm off $\Omega_l(0)$ by a constant times $\epsilon_n$. Choose the phase to make their inner product real and nonnegative. Then their Hilbert space distance tends to zero. The squared $Q_l^{1/2}$ distance is the squared Hilbert distance plus the fixed energy expectation on $\Omega_l(x_n)$, since $D_l(0)\Omega_l(0)=0$.
>
> **⟨2⟩QED.** Apply the two substeps, retaining the positive time $s$ and the length interval fixed.

**⟨1⟩4.** The two cylinder ratios, the unit temporal purity and the shrinking-window defects have vanishing errors at the two coefficients.

> **⟨2⟩1.** The cylinder comparisons have vanishing logarithmic errors.
>
> **Proof.** In the time-doubling ratios the top exponential cancels, so use (3) and the bounds $Z_{1,l}^x(s),Z_{W,l}^x(s)\ge1$. For the spatial ratio its logarithm is
> $$
>     b_- n(\Lambda_{2n}(x)-2\Lambda_n(x))+
>         \log Z_{1,2n}^x(b_-/2)-2\log Z_{1,n}^x(b_-)-\log\mathcal D.
> $$
> Compare $x=x_n$ to $0$. In the change of the first term the linear slope $lq(x_n)$ cancels, and the remaining change is $O(\epsilon_n)$ by (2) at $l=n,2n$. Compare the centred traces at those lengths by (3), again with denominators at least one. Dimension weights are fixed in the temporal ratio, so (3) controls the weighted trace difference as well.
>
> **⟨2⟩2.** The window defects differ by a quantity tending to zero uniformly over all word effects and segments.
>
> **Proof.** The normalised unit heat densities are close in trace norm by (3) and the unit traces at least one. The unit vacuum vector states are close by step 3. Restriction to any word algebra is contractive in state norm. Testing both differences on an effect and taking suprema thus gives the claim, with the same estimate regardless of the window scale.
>
> **⟨2⟩QED.** Use ⟨2⟩1 to retain strict lower limits, and use ⟨2⟩2 before sending the window width to zero. The spatial comparison uses the same $x_n$ at both lengths.

**⟨1⟩5.** The damped vacuum outputs $e^{-sD_l(x)}E_{m,l}(x)\Omega_l(x)$ have vanishing error at $x_n,0$ for every fixed $s>0,m\ne0$.

**Proof.** At either coefficient the output is
$$
   \big(Q_l^{1/2}e^{-sD_l(x)}\big)^*
   \big(Q_l^{-1/2}E_{m,l}(x)Q_l^{-1/2}\big)
                         Q_l^{1/2}\Omega_l(x).
$$
The first factor has bounded norm and vanishing difference by step 2 and the bounded function $\sqrt{1+y}e^{-sy}$ for the fixed $D_l(0)$. The second factor has bounded norm and vanishing difference by PR50.1 steps 4 and QED. The third has the stated bounds by step 3. Subtract the products, replacing one factor at a time. The phases from step 3 are used for both vacuum columns.

**⟨1⟩QED.** Step 5 at $s=a,a+t$ transfers each fixed harmonic in (III) of PR1, including the first-harmonic vanishing. To compare the entire profile (P), use PR1 §3 step 1 with the common (II) from PR10 T-B on the compact bond ball, and then compare a finite harmonic cutoff by step 5. The tail bound includes all aliases, which permits taking the size limit before increasing the cutoff. Step 4 transfers the two strict ratios and the local test in the needed order. Apply PR1 §4 at the single interaction $x=0$ when the moving tests satisfy those conditions.

**Neutral consequence, with the inputs of PR47–PR48.** Suppose instead that the unit purity (U), (S), the vacuum condition and a neutral pair inequality of [PR48 §2](neutral-tests.md#2-a-criterion-in-the-reflection-setting) hold in the stated orders at $x_n$, at common positive parameters. The choice of $\tau$ is within the collar propagation bound uniformly on the ball. Then the conclusion of PR1 again holds at $x=0$.

**⟨1⟩1.** For each fixed simple $p$ and fixed $\tau>0$, the global pair response $R_{p,n}(\tau)$ of [PR47 (5)](neutral-pair.md#3-fixed-positive-time-tests) has vanishing difference at $x_n,0$.

**Proof.** The scalar function $\Phi_\tau(y)=\tau^{-1}\int_0^\tau e^{ity}\,dt$ is continuous and tends to zero as $y\to\infty$. Apply PR50.2 step 2 on the $p$ block. The maximal response compares the same finite coupons at both interactions. Their column operators $B_{p,n}(s)$ are independent of $x$ and have norm at most $\sqrt{d_p}$ on the unit input for $\|s\|\le1$ by [A70.1 (1)](../charged-spectators.md#1-the-finite-family). Use PR50.2 step 3 to compare their ground inputs. The filtered vector errors, and hence the squared-norm errors, tend to zero uniformly over these coupons. Taking maxima retains that bound.

**⟨1⟩2.** The local neutral response has the same comparison error tending to zero.

**Proof.** Apply [PR48.1](neutral-tests.md#1-measuring-the-pair-with-a-neutral-word) at each coefficient. The finite estimate in its step 2 is uniform here because the propagation hypotheses of [L83.2](../local-time-limit.md#2-a-speed-estimate-on-general-site-sets) have the same finite interaction range and a uniform norm bound on the ball, with the same positive collar. Thus each local response differs from the corresponding global response by $o(1)$. Use step 1.

**⟨1⟩QED.** PR50.2 step 4 transfers (U) and (S), and its step 5 and QED transfer the wave test. Step 2 preserves any of the strict pair inequalities because the probes are a finite list with the same categorical obstruction weights. Apply PR48.2 under its stated finite hypotheses to the fixed interaction.

## 3. Attainment on an affine pressure region

**Inputs.** Use the common reflected-bond family of §1 on an open region and suppose its bulk pressure is affine there. Let $K$ be a compact subset of that open region. Fix positive parameters for the two cylinder ratios and for the unit window and Poisson tests of PR1 §4. Write $S_{n,\rho}(x)$ for the defect of the unit window test at width at most $\rho n$, and $R_n(x)$ for the norm of the Poisson comparison. Suppose there are coefficients $x^{(j)}\in K$ and $\eta>0$ such that at each fixed $j$ both cylinder ratios have lower size limit at least $1/2+\eta$ at the prescribed aspects. Assume
$$
 \lim_{j\to\infty}
    \max\left\{\lim_{\rho\downarrow0}\limsup_{n\to\infty}
                   S_{n,\rho}(x^{(j)}),\
                  \limsup_{n\to\infty}R_n(x^{(j)})\right\}=0.         \tag{4}
$$
The two limits in size in (4) concern the same fixed coefficient at every sufficiently large even $n$, with no uniform starting size required across $j$.

**Output PR50.3.** Every accumulation point $x_*$ of $x^{(j)}$ gives a single fixed interaction satisfying all tests of PR1 §4, with the indicated common parameters on all sufficiently large even rings.

**⟨1⟩1.** There are size-uniform form estimates between $x^{(j)}$ and $x_*$, with errors tending to zero as $j\to\infty$ along a subsequence converging to $x_*$.

**Proof.** Translate the origin to $x_*$, choose a fixed two-sided ball in the open region around it and then choose a fixed radius $r$ with its doubled ball inside that region. In (1) use the affine bulk slope and $r_n=r$. The supremum there is identically zero. The finite inequalities of PR50.1 give (2) and the form bound for modes with $K\|x^{(j)}-x_*\|/r$ at all sufficiently large lengths. Their proof of these finite inequalities only uses $\|x^{(j)}-x_*\|/r\le1$, so the constant and starting size are uniform in large $j$.

**⟨1⟩2.** The joint heat and the positive unit gap admit uniform bounds on the full even schedule at $x_*$ and at all sufficiently close $x^{(j)}$.

**Proof.** Choose one sufficiently large index $j_0$ for which the relative form error in step 1 is small compared to the positive gap implied by the first purity and its slack $\eta$. At this fixed $j_0$ the strict purity gives an eventual uniform heat bound at one time and a uniform gap by PR10 T-C step 1. The proof of PR50.2 step 1, substeps 1–3, gives the fixed bounds at $x_*$ because it uses just the small form bound and the heat and gap of $x^{(j_0)}$. Its final substep gives the fixed full heat growth from T-C step 2. Compare back to every sufficiently close $x^{(j)}$ using step 1 and the fixed heat and gap, as in PR50.2 step 1. This gives bounds independent of $j$ on the same eventual schedule.

**⟨1⟩3.** The limiting ratio errors, window defect errors and Poisson norm errors tend to zero as $j\to\infty$ along the chosen subsequence.

**Proof.** In PR50.2 steps 2–5 the estimates at finite energy and harmonic cutoffs depend on the uniform heat and gap of step 2 and the uniform form errors of step 1. Apply those proofs with $j$ the comparison variable. At fixed cutoffs the errors tend to zero as $j\to\infty$, uniformly in sufficiently large size. The tails of the heat and of the profiles are bounded using the same constants for all these $j$. First compare at the fixed cutoffs, then increase them. For the cylinder ratio with doubled length use the same coefficient $x^{(j)}$ at both lengths and the affine top subtraction as in PR50.2 step 4, substep 1. For the window defect its error is uniform in $\rho$ by PR50.2 step 4, substep 2, so the estimate passes to the ordered $\rho$ and size limits in (4).

**⟨1⟩QED.** The ratio slack at $x^{(j)}$ is uniform. Step 3 retains a strictly positive slack at $x_*$. Each limiting defect at $x_*$ is bounded by the corresponding defect of $x^{(j)}$ plus the comparison error from step 3. Send $j$ to infinity using (4). These are the tests of PR1 §4 for the fixed interaction. Use the same argument for any accumulation point.

## 4. Pressure conditions and two controls

**Two-sided pressure conditions.** If the pressure has the expansion $f(x)=f(0)+q(x)+O(\|x\|^2)$ on a two-sided neighbourhood, (1) holds with $r_n=1/n$ after omitting finitely many sizes, for any moving coefficients $x_n=o(1/n)$. If $f$ is only differentiable at zero, define
$$
  \omega(r)=\sup_{0<\|x\|\le r}
     \frac{|f(x)-f(0)-q(x)|}{\|x\|}.
$$
It tends to zero as $r\downarrow0$, so there are radii $r_n$ with $n^2r_n\to\infty$ and $n^2r_n\omega(2r_n)$ bounded. For these radii a sufficient drift is $x_n=o(r_n)$. An open region of exactly affine pressure has no rate requirement beyond convergence within that region.

**⟨1⟩1.** The stated radii follow from the pressure expansions.

**Proof.** In the quadratic case $n^2\sup_{\|x\|\le2/n}|f(x)-f(0)-q(x)|$ is bounded. In the differentiable case, for each positive integer $k$ choose a size threshold beyond which $2k/n^2\le r_*$ and $k\,\omega(2k/n^2)\le1$. Choose these thresholds strictly increasing and tending to infinity. Between two successive thresholds put $r_n=k/n^2$ for the corresponding $k$. Then $n^2r_n=k\to\infty$ and the first inequality of (1) holds with $M=2$. The drift condition is exactly its second requirement. In the affine case choose a fixed radius inside the region.

**⟨1⟩2.** The pressure on the positive-rate Fibonacci products of PR14 F-A is affine in the rates. The pressure of the family in PR49 §1, extended across its left endpoint, has a cusp there.

> **⟨2⟩1.** In the first family the pressure is $f_\tau\sum_i v_i$ for the rates $v_i>0$ of PR14.
>
> **Proof.** The formula for the unit Hamiltonian and its top follows from the factor decomposition in PR14 F-A step 1. Any fixed scalar per cell in the chosen single-layer bond convention is part of $f_\tau$. Divide the top by circumference and take its T-B limit. Thus any compact positive box of rates is inside an affine pressure region. With one layer fixed at rate one, a sequence passing the approximate tests of §3 at its physical speed can accumulate only at all rates equal to one, by PR50.3 and PR14 F-A step 4.
>
> **⟨2⟩2.** In the PR49 extension the pressure takes the form $f(x)=f(0)+a x+\max(0,-x)$ near $x=0$ for a constant $a$.
>
> **Proof.** Keep precisely the affine bonds of PR49 (1), allowing small negative $x$ while the second rate $1+x$ stays positive. In the first layer the all-$\tau$ pattern has unchanged top and the all-unit pattern gains $-xn$. At $x=0$ the mixed top is below the common bulk term by the strictly positive microscopic deficit of PR15 X1 step 2. Its gain is at most $\max(0,-x)n$ because $\sum_j P_{11,j}$ is positive and bounded by $n1$. Thus the first-layer bulk is the larger of the two constant-pattern bulk values. The pure second layer adds a linear pressure by ⟨2⟩1. This proves the formula.
>
> **⟨2⟩QED.** The first result follows from exact decomposition, while the second identifies the differing slopes in the two-sided pressure test. The negative coefficients only enter the two-sided pressure test.

**⟨1⟩QED.** For the cusp, evaluate $f(x)-f(0)-q(x)$ at $x=\pm2r$. The two values sum to $2r$ for any linear $q$, so the maximum of their absolute values is at least $r$. Hence (1) would require $r_n=O(n^{-2})$ and excludes the $x_n=1/n$ of PR49. The positive-rate family obeys (1) with a fixed radius in the interior, by step 2. Combine with step 1 for the remaining pressure cases.

**Open.** For a general category this comparison gives a task for a variational construction. Find an interior region where the common bulk pressure has sufficiently small two-sided remainder and produce approximate passing tests there with the drift in (1), or find an affine region and obtain (4) with common strict spectral margins. The estimates here transfer such tests to a fixed interaction. For a new category, the pressure estimate and the existence of approximately passing interactions remain open.
