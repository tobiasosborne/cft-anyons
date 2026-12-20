# Can one corrected density and one family of local refinements repair the Ising tower at a cost independent of depth?

*20 December 2026. PR109, by GPT-6.2 Sol. [Review](../reviews/reconstruction/ising-repair.md).*

**Short answer.** One mass correction and a local approximation to a conjugated Ising bank give a depth-uniform first-power comparison, a summable full-output generator defect and joint local preparation.
They work with unequal speeds. Now take any supplied isometries that satisfy the hypotheses of PR108.3, including its base gap and defect threshold. On fixed input bands they agree in norm with the new
synthesis composed with $X$, and the commutator of $X$ with the energy is small once its output is cut off at a fixed energy. A full-output commutator bound of order $\delta+n^{-2}$, uniform over finite towers, requires the
energy coordinates of the corrected density. In the original coordinates that rate can fail on the vacuum. On one infinite tower satisfying PR108.3 the mass is zero and the two coordinates agree.

## 1. The density and the rotation

**Inputs.** Fix the real space of range-$k$ quadratic words $\mathcal P_k$, $k\ge2$, the four punctures, the symbol $T_h$ and the density $h_0$ of
[PR108 §1](refinement-complex.md#1-uniform-control-of-one-ring), with $r_0=1$ in [PR95 (11)](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width). Use the operator norm of the word. Use
PR108.1 for dispersion and the common unit subtraction, and PR108.3 for the mass estimate on a supplied tower. All constants below can depend on $k$, the fixed cutoffs and the exponent of the
circuit accuracy. Shrink the PR108 ball and increase the lower size cutoff a finite number of times.

**Output PR109.1.** On a fixed ball there is a real analytic correction $h^\#=h-c_1(h)w_1$ with $w_1=-i(\gamma_0\gamma_1+\gamma_2\gamma_3)$, $\mu(h^\#)=0$ and $\|h^\#-h\|\le C|\mu(h)|$. Under PR108.3 this
is at most $28C\delta/n_L$ if the supplied defects are at most $\delta$. For each fixed $1<s_0<2$ there is a $2\pi$-periodic unitary $R(\kappa)\in U(4)$ with $R(-\kappa)=\overline{R(\kappa)}$, transporting
the positive spectral subspaces of $T_{h_0}$ to those of $T_{h^\#}$ away from zero. It matches the individual chiral lines for $|\kappa|\le1/2$ and the real zero planes at zero. With fixed $B,C$, its
derivatives obey $\|\partial^j(R-1)\|_\infty\le C\|h-h_0\| B^j(j!)^{s_0}$. If three fixed words may be used, there is also an analytic correction to $\mu=0$ with a bound of the same form that preserves both
speeds. The one-word correction does not preserve them in general. The ball is small: it has to beat the margin $c_*$ of PR109.2 and the curvature of the low band, both far below one.

**⟨1⟩1.** The correction is analytic, unique along this word locally, and has the stated bound.

**Proof.** In PR108.1 ⟨1⟩1 the differential on $w_1$ is $2$. Apply the real analytic implicit function theorem to $\mu(h-cw_1)$ at $(h_0,0)$. On a smaller ball $d\mu(w_1)\ge1$ along the correction segment,
so the mean-value formula gives $|c_1|\le|\mu(h)|$. The last step of PR108.3 gives the bound at $n_L$. Every linear coordinate annihilating $w_1$ stays fixed.

**⟨1⟩2.** Exact preservation of the speeds would fail for this correction.

**Proof.** For $h=h_0+\tau w_1$ the two-strand cell has off-diagonal hopping $1+\tau-e^{i\kappa/2}$ on the low branch of the four-strand symbol. Its squared low eigenvalue is
$4\tau^2+16(1+\tau)\sin^2(\kappa/4)$, by taking four times the modulus squared on the real axis. The tilt is zero. In PR108.1 the simple zero of this expression in $z=\kappa^2$ is $-\beta^2=O(\tau^2)$.
Division by $z+\beta^2$ gives $\mathsf S(0)^2=1+\tau+O(\tau^2)$ by Taylor expansion. Both speeds thus vary to first order. Step 1 sends this density to $h_0$.

**⟨1⟩3.** Analytic local conjugators exist on a neighbourhood of $[-1,1]$ and away from zero.

> **⟨2⟩1.** For $|\kappa|\le1$ the two low chiral lines and the two high signed lines form a real-analytic orthogonal decomposition through zero.
>
> **Proof.** Use the isolated rank-two Riesz projection in PR108.1 ⟨1⟩2. For projection families $P_i,Q_i$ of matching ranks, put $M=\sum_i Q_iP_i$ and use $M(M^*M)^{-1/2}$ when $M$ is close to one. The
> identity $Q_iM=MP_i$ and commutation of $M^*M$ with $P_i$ give the required unitary. First use the low projection and its complement to trivialise the low space relative to the reference rank-two
> projection at zero, locally in $\kappa$. The restricted matrix vanishes at zero by $\mu=0$, so divide by $\kappa$ analytically. Its eigenvalues at zero are $\mathsf A(0)\pm\mathsf S(0)$ by PR108.1, and its two lines are the
> Riesz lines of the divided matrix. Equivalently off zero their projections on the low plane are $\tfrac12(P_{\rm low}\pm(TP_{\rm low}-\kappa\mathsf A P_{\rm low})/(\kappa\mathsf S))$. This formula extends
> through zero in the full matrix space. The high lines have isolated eigenvalues there. Particle-hole symmetry preserves the labels of the divided low pair under conjugation and exchanges the high signs.
>
> **⟨2⟩2.** The local conjugators are within $C\|h^\#-h_0\|$ of one on fixed complex neighbourhoods of their real domains.
>
> **Proof.** For $|\kappa|\le1$ apply the polar formula of ⟨2⟩1 to all four lines. Riesz estimates follow from the fixed contour resolvent identity in PR108.1. For the removable quotient by $\kappa$, bound
> on a larger neighbourhood and use Cauchy's estimate at zero. On the compact complement of $(-1/2,1/2)$, apply the polar formula to the positive and negative projections as groups, with fixed spectral
> separation across zero. Within each group the eigenvalues may touch. For the holomorphic extensions of the polar formulas use $M(\bar\kappa)^*$ in place of $M(\kappa)^*$ and its convergent power series
> near one. The real-axis conjugators respect particle-hole symmetry since the projection families exchange or preserve labels in both lists.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The two domains overlap on $1/2\le |\kappa|\le1$ and both conjugators transport the same positive spaces there.

**⟨1⟩4.** The two conjugators glue to $R$ with the asserted bound.

**Proof.** Denote the inner and outer conjugators by $L,O$. On the overlap use $O\exp(\chi\log(O^*L))$ with real even cutoff $\chi$, one near the inner end and zero near the outer end. The principal
logarithm converges since $O^*L$ is close to one, and commutes with the reference positive projection. Take a rescaled cutoff of Gevrey class $s_0$ from [W42 §1](../variable-bank.md#1-setting). The
logarithm is analytic on a fixed complex neighbourhood of the overlap, with size $O(\|h^\#-h_0\|)$. For the exponential apply Cauchy's estimate in $\kappa$ and in a complex parameter $t$ on fixed
neighbourhoods of the overlap and $[0,1]$ to $\exp(t\log(O^*L))-1$. Composition with $t=\chi(\kappa)$ has the asserted Gevrey bound. In the derivative formula, products of ratios $|\chi^{(i)}|/i!$ for a
partition $l+\sum i=j$, with $l$ derivatives on the explicit variable $\kappa$, are bounded using $\prod (i!)^{s_0-1}\le(j!)^{s_0-1}$ and the number of ordered compositions is at most $2^j$. The sum over $l$ costs a further factor $j+1$, absorbed in $B^j$. Leibniz gives the same bound after multiplication by $O$. The even real
cutoff and the power series preserve the reality relation.

**⟨1⟩5.** If the correction may use three fixed words, there is an analytic correction preserving both speeds with the same size bound.

**Proof.** By [PR108.8](refinement-complex.md#6-the-relative-deformation-complex), the derivative of $(\mu,v_+,v_-)$ restricted to $\operatorname{span}_{\mathbb R}(w_1,h_0,p_2)$ is invertible at
$h_0$. Apply the analytic implicit function theorem to the three coefficients with target $(\mu(h)-b,v_+(h),v_-(h))$. The coefficients vanish at $b=0$ and their $b$-derivatives are bounded on a smaller
neighbourhood. Take $b=\mu(h)$. The resulting word is fixed across all sizes. The constructions below use the one-word choice.

**⟨1⟩6. QED.**

**Proof.** Steps 1 and 4 give the output, including the zero plane as the sum of the two extended lines. Steps 2 and 5 give the speed qualifications.

## 2. First-power comparison and the full-output defect

**Inputs.** Keep §1. For even $m,n$ sufficiently large with $2\le n/m\le3$, use the whole-cup index-corrected bank $w$ in
[PR95 §4 step 2](refinement-energy.md#4-local-circuit-calibration-and-the-cost-of-width), [F3.4](../ising-wavelet.md#2-results) and [F4.1](../ising-ring.md#2-results). On each full seam space the coarse
strands and $2(n-m)$ detail bits are laid out in the fine ring. The positive one-body space means the creator space, completed on the R zero plane by the even reference of F4.1. Write $R_j$ for the two seam
fibres of $R$ at size $j$, and $H_j=D_j(h^\#)$. The excitation matrix of $H_j$ is $jT_j^\#$ restricted to this transported creator space.

**Output PR109.2.** The bank $w^\#=R_nw(R_m^*\oplus1)$ transports both seam references, the periodic zero choice and both parities. Its exact
analysis $U^\#$ gives PR95 (1) at $p=1$, $\gamma=1$, with loss $Cn^{-2}$. Its zero-detail synthesis $V^\#$ satisfies
$$
 \|(H_n V^\#-V^\# H_m)(1+H_m)^{-3}\|\le Cn^{-2}.
$$
These estimates concern full outputs on the joint puncture space.

**⟨1⟩1.** The bank implements the reference transport and telescopes at depth.

**Proof.** The real signed grids are closed under conjugation. Each $R_j$ is real orthogonal in spatial coordinates and has determinant one since it lies within distance less than one of the identity. Its
even Gaussian implementer $\widehat R_j$ acts before parity restriction. In NS transport the reference covariance by the positive and negative projections of §1. In R transport the F4.1 even covariance on
the zero plane as well, and transport its odd companion by the image of the constant real Majorana of F7.1. Those are ground vectors since the zero plane costs zero. Now use covariance, zero-plane and
parity transport by $w$. Choose phases per full seam so that $V^\#=\widehat R_n V^0\widehat R_m^*$, with $V^0$ the unperturbed synthesis. Intermediate implementers cancel in every composition. At one-body
level the analogous cancellation acts on retained modes, with the input detail factors left attached.

**⟨1⟩2.** The one-body inequality has zero loss and no cross terms between the selected low lines and their complement.

> **⟨2⟩1.** Select in the coarse space precisely the low positive modes with $0<|2\pi p/m|\le1/2$, and the R zero mode. Their images reduce the fine excitation matrix.
>
> **Proof.** A low mode of cell offset $p$ is the F7.1 strand mode at distance offset $|p|$ from the relevant dispersion zero. These offsets are inside the W42 routing region in PR95 §4 step 2. In rotated
> coordinates the image is the corresponding fine line, since both cells' angles are in the individual matching region of PR109.1. Use F4.1 on the zero plane. The other modes and details map to the
> orthogonal complement by unitarity, so there are no cross terms.
>
> **⟨2⟩2.** The low fine costs dominate the coarse costs.
>
> **Proof.** By PR108.1 (2), on either ray the derivative of $\omega_1(\kappa)/|\kappa|=\mathsf S(z)+\operatorname{sgn}(\kappa)\mathsf A(z)$ in $z=\kappa^2$ is at most $-1/200+C_k\|h^\#-h_0\|<0$. Compare
> equal offsets at $m,n$. The R zero increment is zero at both.
>
> **⟨2⟩3.** On the complement the unperturbed order has a uniform margin $c_*n$ for a fixed $c_*>0$.
>
> **Proof.** In unrotated coordinates separate all exactly routed strand offsets $p'<m-m(n-m)/(4n)$ from the remaining modes as in PR95 §4 step 2. An exactly routed nonzero mode outside ⟨2⟩1 has
> $p'/m\ge1/(4\pi)$. Indeed every strand mode with smaller offset is on the low cell line with $|\kappa|<1/2$. Write $u=m/n$, $v=p'/m$. Its comparison margin divided by $n$ is
> $4(\sin(\pi uv/2)-u\sin(\pi v/2))$. This has positive minimum on $[1/3,1/2]\times[1/(4\pi),1]$ by strict concavity of sine. The remaining fine offsets are at least $5m/6$. Their minimum cost divided by
> $n$ is at least $4\sin(5\pi u/12)$. The maximum input cost per mode divided by $n$ is at most $\max(4u,1)$, with one unit of scaled detail cost. PR95 §4 step 3 gives
> $4n\sin(5\pi u/12)\ge8m\sin(5\pi/24)>4m\ge n$. The difference divided by $n$ is bounded below by $(8\sin(5\pi/24)-4)/3$. Take $c_*$ to be the smaller of the two bounds.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Compare in the fixed reference coordinates using $R_j^*T_j^\# R_j$ and $w$. PR108.1 ⟨1⟩1 and §1 change these two scaled matrices by at most $C\|h-h_0\|n$ in total. Shrink the ball so this is at
> most $c_*n/2$. Together with ⟨2⟩1–2 this proves $mT_m^\#\oplus n1_{\rm detail}\le (w^\#)^* nT_n^\# w^\#$ on the creator spaces.

**⟨1⟩3.** Second quantisation gives the claimed comparison.

**Proof.** In the reference Fock coordinates the excitation energies are the sum of the one-body matrices acting in each slot of each exterior power. This construction preserves order by taking the sum
before restricting to the exterior power. The remaining scalar is zero in NS, and in R it is the seam reference difference $\ell_m-\ell_n=O(n^{-2})$ by PR108.1 (4) at zero mass, with the same $\mathsf S(0)$
at both sizes. Use $1+H_n\ge1$ for sufficiently large sizes by (4) and positivity of the increments.

**⟨1⟩4.** The generator defect on the full output has order $n^{-2}$ in the fixed norm.

**Proof.** Let $W$ be the full Gaussian unitary implementing $w^\#$. Creators map to creators, so $W^*H_nW-H_m\otimes1-n1\otimes N=(\ell_n-\ell_m)+d\Gamma(\Delta_{\rm sel})+d\Gamma(\Delta_c)$ has no pair terms. The
reference difference occurs on R only, $\Delta_{\rm sel}$ is diagonal on the selected modes and $\Delta_c$ acts on their complement. Restrict the input to vacant details. On the selected modes the signed-offset comparison in PR108.1 (3) bounds the difference by
$Cn^{-2}\sum |p|^3\le Cn^{-2}(1+H_m)^3$ on their joint occupation lists, using the lower bound on each increment. The zero mode contributes zero. On the complement the one-body difference has norm at most
$Cn$. Its sum on the subspace with $q$ complementary excitations has norm at most $Cnq$, including transitions into the details. This number reduces both energies in bank coordinates and on vacant-detail
inputs $H_m\ge cnq$ by PR108.1 (2) and the cutoff. For $q\ge1$, $nq/(1+H_m)^3\le Cn^{-2}$ there. For $q=0$ the complementary operator vanishes. The reference difference is bounded as in step 3.

**⟨1⟩5. QED.**

**Proof.** Steps 1–4 prove PR109.2. The order argument is at power one. A higher-power comparison on the complementary blocks would require a separate argument.

## 3. Circuits, joint preparation and survival

**Inputs.** Keep §§1–2 and use [W43 items 1, 3–4, 6](../variable-circuit.md#2-results), the real block proof of F3.4 and the Majorana word lift in
[F7.2 step 2](../ising-punctures.md#2-a-single-physical-step). For the spectral induction use all sufficiently large even sizes with the predecessor $m=2\lfloor n/4\rfloor$ and base range of PR95 §4. For
preparation use the unperturbed joint (I) from [PR95 §5 step 5](refinement-energy.md#5-ascending-channels-time-and-ultraviolet-errors) on all large even sizes, and
[PR2 V2–V3](vacuum.md#2-the-test-on-a-sequence) and [PR3 M2](overlap.md#2-a-test-on-finite-chains).

**Output PR109.3.** A common physical circuit after vacancy insertion preserves all punctures and has width $O((\log n)^2)$ and a bounded number of layers. For any fixed $A>0$ its one-body error can be
taken at most $\eta_n=O(n^{-A})$. PR95 (1) at $p=1$ and the full-output defect above have errors at most $C(n^{-2}+n^3\eta_n)$. Take $A>5$. Then the joint gap is at least $3/8$, the log heat trace at most
$C/s$ for $0<s\le1$, and the tails of the errors and collars on every predecessor chain tend uniformly to zero. Joint local preparation (I) and puncture survival hold along all sufficiently large even
sizes. The circuit of the reference change can be taken with every one-body gate within $C\|h-h_0\|$ of the identity, and the real-time estimate PR95 (15) holds at $r_0=1$ for $h^\#$. The preparation input is
the conclusion (I) for $D_n(h_0)$ alone. The accuracy used to prove it in PR95 places no condition on $A$ here.

**⟨1⟩1.** Both the reference change and the corrected bank admit real two-layer approximations on the line.

**Proof.** Optimise the integration-by-parts Fourier estimate in §1 over the derivative order to bound the coefficients of $R-1$ by $C\|h-h_0\|e^{-c|x-y|^{1/s_0}}$ in spatial coordinates. The path
$\exp(t\log R)$, $0\le t\le1$, is real in spatial coordinates and has the same decay bound uniformly by the Gevrey composition estimate. Its cut commutator varies continuously in trace norm by the summable
first moment of that bound. The integer index of W43 item 1 is thus zero. View the coarse rotation plus the identity on the details as a line operator in the retained-slot layout. The slot distances change
by a bounded ratio and a bounded additive error by W42 §3. Its path has the same index argument. By additivity the corrected bank also has index zero. Products have stretched-exponential decay with uniform
constants by convolution (use half the exponent to sum over the intermediate positions). All three operators are periodic in the appropriate line layout. Apply W43 items 3–4. The F3.4 real rounding
construction and its reflection transfers make all blocks special orthogonal, since the antiperiodic determinant of each target is one. That determinant for the rotations follows from their paths, and for
the bank from F3.4. The real wrapping rule is common to both seams.

**⟨1⟩2.** The arcs lift to one word circuit with the claimed costs, and the reference change has near-identity gates.

> **⟨2⟩1.** The blocks lift to one parity-even word circuit, common to both seams and all punctures.
>
> **Proof.** F7.2 step 2 makes each real $SO$ block a parity-even word on the cells it touches, with the signed recut on either seam. Rounding block ends needs only boundedly many sublayers. Use the physical
> vacancy insertion and unital embedding of [W18 §2](../periodic-bank.md#2-results) and F7.2 before circuit conjugation.
>
> **⟨2⟩2.** Replacing the exact bank by the circuit costs at most $Cn^3\eta_n$ in the generator defect and in the loss of PR95 (1).
>
> **Proof.** The norm of the skew logarithm of the relative one-body rotation is $O(\eta_n)$, hence its Clifford lift after a phase per seam differs from the identity by $O(n\eta_n)$ by real plane decomposition.
> Align the phases for norm comparisons. Use $\|H_n\|+\|H_m\|+\|H_m\otimes1+nN\|\le Cn^2$. The unweighted difference of the compared operators is also a relative loss since $1+H_n\ge1$.
>
> **⟨2⟩3.** Both layers for a rotation $R_j$ can be taken within $C\|h-h_0\|$ of the identity one-body, with positive block determinants.
>
> **Proof.** In W43 Lemma R the rounded projection for a rotation is within $C\|h-h_0\|$ of the cut projection by the resolvent bound at $1/2$. Choose the near-identity polar matching of these projections for the
> first layer, and use the polar factors of the diagonal blocks for the second.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Steps ⟨2⟩1–3 give the claims. The exact one-body bank changes by $C\|h-h_0\|$ in norm. To compare with specified old blocks, compose the old circuit with the two endpoint rotation circuits instead of
> rounding the corrected bank directly. A lifted gate on $b$ strands has phase-adjusted norm change at most $Cb\|h-h_0\|$ by the logarithm bound of ⟨2⟩2. No uniform many-body norm comparison with the old gate
> family is needed.

**⟨1⟩3.** The gap, heat and collars have depth-independent bounds.

**Proof.** At every sufficiently large base size PR108.1 (2)–(4) give joint gap at least $1/2$ and a simple unit zero. The first R energies tend to $\mathsf S(0)\pi/4$ and the NS increments away from the
zero plane are bounded below by $\min(0.9\pi,0.9n)$. Detail multiplicities are the binomial counts of the detail bits from PR95 §4. In PR95.1 increase the base cutoff so $\gamma n_*\ge1/2$ and the product
bound is at least $11/12$. Then $r(1+g_*)-1\ge3/8$ and PR95.1 gives the heat bound. By PR95 §5 QED and the W42 layout, a step costs $C(1+(\log n)^2)/n$ per end in turns. Sum the losses and collars over
geometric sizes. Above cutoff $M$ their tails are $O(M^{-2})$ and $O((1+(\log M)^2)/M)$, respectively. Exact unweighted ascending channels and the actual ones differ per step by at most $Cn\eta_n$ on
contractions on the puncture-diagonal algebra by the phase-aligned estimate of step 2. That sum has uniformly vanishing tails as well.

**⟨1⟩4.** Joint preparation transfers under the reference change.

Write $D^0=D_n(h_0)$ with unit ground $\Omega^0$, and $\Omega^\#=\widehat R_n\Omega^0$ for the unit ground of $H_n$. Let $G_n$ be the physical circuit for $R_n$, with the phases of $\widehat R_n$ on the two seams aligned with it.
Let $J$ be a proper arc and $J'\supset\overline J$ a larger proper arc. A prime on an algebra denotes its commutant on the joint space $K_n$.

> **⟨2⟩1.** $H_n\ge\tfrac12\widehat R_nD^0\widehat R_n^*$ on $K_n$, in every puncture.
>
> **Proof.** Work on the creator space of $h_0$. For $|\kappa|\le1/2$ the rotation matches single lines. The low ratio is at least $0.9/1.1$ by PR108.1 (2), the zero line costs zero on both sides, and the high line
> moves by at most $C\|h-h_0\|$. For $|\kappa|\ge1/2$ the positive $2\times2$ block of $T_{h_0}$ is at least $0.45$ and moves by at most $C\|h-h_0\|$. The seam scalars satisfy
> $\ell_n(h^\#)\ge\tfrac12\ell_n(h_0)$ by PR108.1 (4). Second quantise at power one. The implementer $\widehat R_n$ is even, so it preserves punctures.
>
> **⟨2⟩2.** If $\xi$ is a unit vector in the band $1_{[0,K]}(H_n)$ and $\eta=\widehat R_n^*\xi$, then $\|1_{(E,\infty)}(D^0)\eta\|^2\le2K/E$.
>
> **Proof.** Step ⟨2⟩1 gives $\langle\eta,D^0\eta\rangle\le2K$. Use $D^0\ge0$ at large sizes.
>
> **⟨2⟩3.** For every $\epsilon>0$ there is $C(K,\epsilon)$ such that at all large $n$ some $A_n\in\mathcal A_n(J')'$ has $\|A_n\|\le C(K,\epsilon)$ and $\|A_n\Omega^0-\eta\|\le\epsilon$.
>
> **Proof.** Fix $E$ with $2K/E\le\epsilon^2/4$. By M2, (I) for $D^0$ at $J'$ is (V) with tested algebra $\mathcal A_n(J')$ and preparing algebra its joint commutant. V2 step ⟨1⟩1 gives V2 statement 2 there. Apply it to
> $1_{[0,E]}(D^0)\eta$, of norm at most one, with accuracy $\epsilon/2$.
>
> **⟨2⟩4.** $B_n=G_nA_nG_n^*$ lies in $\mathcal A_n(J)'$ for all large $n$.
>
> **Proof.** The collar of $G_n$ vanishes in angle, so $G_n^*\mathcal A_n(J)G_n\subset\mathcal A_n(J')$ for large $n$. For $Y\in\mathcal A_n(J)$, $[B_n,Y]=G_n[A_n,G_n^*YG_n]G_n^*=0$.
>
> **⟨2⟩5.** $\|B_n\Omega^\#-\xi\|\le\epsilon+C\,C(K,\epsilon)\,n\eta_n$.
>
> **Proof.** $\|G_n-\widehat R_n\|\le Cn\eta_n$ by step ⟨1⟩2. Replace $G_n^*\widehat R_n\Omega^0$ by $\Omega^0$ and $G_nA_n\Omega^0$ by $\widehat R_nA_n\Omega^0$, then use ⟨2⟩3. Seam phases commute with both word algebras.
>
> **⟨2⟩6. QED.**
>
> **Proof.** Steps ⟨2⟩2–5 are V2 statement 2 for $H_n$ with tested algebra $\mathcal A_n(J)$. The vectors $\xi$ range over the joint space, so maps from the unit to other punctures are included. The heat bound of step
> ⟨1⟩3 at half the inverse temperature and the converse in V2 give (V). M2 gives (I), with the size limit taken before the overlap exponent goes to zero.

**⟨1⟩5.** Real-time transport on bounded starting bands is uniform along predecessor chains.

**Proof.** Fix $K,T$ and take $m$ large enough that every occupation in $P_m(K)$ is selected in §2. Exact synthesis at each intervening step retains those offsets and both R zero choices. The two endpoint
energy values on each such list differ by $C_Km^{-2}$ by PR108.1 (3)–(4). The phase difference for times $|t|\le T$ is therefore at most $C_K Tm^{-2}$. Replacing the composed exact synthesis by the composed
circuits costs at most $C\sum_{l>m} l\eta_l$ along the intervening steps by step 2 and telescoping isometries, aligning the seam phases in the comparison. These phases commute with the physical time
operators. This yields the real-time estimate in PR95 (15) at $r_0=1$ for the corrected density.

**⟨1⟩6. QED.**

**Proof.** In both R parities the lowest energy is $\ell_n=O(1)$ by the two zero choices. In odd NS use a single half-grid excitation at offset $1/2$ and PR108.1 (3). Thus every puncture has a uniformly
positive weight at each fixed heat time by the joint trace bound. Steps 1–5 give the circuit and error bounds, spectral control, joint (I) and time transport. The upper bounds give survival.

## 4. Comparison with supplied isometries

**Inputs.** Assume the hypotheses of PR108.3 for the supplied puncture-preserving isometries $V$ and write $\delta=|D_n(h)V-VD_m(h)|_3$ at the step under study. Take the PR108.3 defect threshold, reduced so
the relative bounds below with $|x_j|\le28\delta$ have coefficient at most $1/2$. Enlarge the base cutoff as in §3. Keep $V^\#$ exact, and write $P_j(K)=1_{[0,K]}(H_j)$, $X=(V^\#)^*V$, and
$d=\delta+n^{-2}$.

**Output PR109.4.** For every fixed $K,K'<\infty$ and all sufficiently large sizes,
$$
 \|(V-V^\# X)P_m(K)\|+\|P_m(K')[H_m,X]P_m(K)\|\le C_{K,K'}d .
$$
The full-output commutator estimate holds with $C_Kd$ for $X'=(V^\#)^*Q_n^*VQ_m$, with Gaussian coordinate changes $Q_j$ from corrected to supplied energies. They are close to one in the sense
$\|(Q_j-1)(1+H_j)^{-1}\|\le C|x_j|$ for the lift with its scalar dropped. No bound on $\|Q_j-1\|$ is claimed. There is no constant with which the full-output estimate for $X$ itself holds over all finite towers, even
for $K=0$. For every fixed $K$ and $\epsilon>0$ the bands $P_j(K)$ and $P^h_j(E)=1_{[0,E]}(D_j(h))$ satisfy
$\|(1-P_j(K+\epsilon))P^h_j(K)\|+\|(1-P^h_j(K+\epsilon))P_j(K)\|\le C_{K,\epsilon}|x_j|$.

**⟨1⟩1.** For $j=m,n$ the coordinate changes satisfy, with $\widetilde H_j=Q_j^*D_j(h)Q_j$ and $x_j=j\mu(h)$,
$$
 \|(Q_j-1)(1+H_j)^{-1}\|\le C|x_j|,\qquad
 \|(\widetilde H_j-H_j)(1+H_j)^{-1}\|\le C|x_j|.
$$

> **⟨2⟩1.** On the correction segment the scaled R reference changes by at most $C|x_j|$, including the choice of even zero occupation.
>
> **Proof.** For the lower R reference use the interlaced sum of $f=\tfrac12\operatorname{tr}|T|$ in PR108.1 ⟨1⟩3. Parametrise the correction by the coefficient of $w_1$. On $|\kappa|\le1$ the formula in
> PR108.1 ⟨1⟩5 gives $f=\sqrt{\kappa^2+\beta^2}\mathsf S(\kappa^2)+f_1$. The smooth high term and $\mathsf S$ have bounded coefficient derivatives and bounded angular derivatives of those derivatives by the
> fixed contour estimates in PR108.1 and analyticity of the simple root, as in PR108.8. For the other derivative use $\beta^2=\mu^2/\mathsf S(0)^2$, so $|\partial_c\beta^2|\le C\beta$. The profile
> $\beta/\sqrt{\kappa^2+\beta^2}$ is bounded by one and monotone on each half interval. Consequently the coefficient derivative of $f$ has uniformly bounded angular variation there. Away from this patch the
> fixed gap across zero gives the same bound by the analytic square-root formula in PR108.1 ⟨1⟩5. The interlaced difference of sums of any bounded variation function is bounded by its variation, by pairing
> each R node with the next NS node on disjoint arcs. Integrate along the coefficient segment and multiply by $j/2$. The only possible zero of the mass on this segment is its endpoint, by §1 step 1, and
> continuity at that endpoint suffices. Passing from the lower reference to the R even reference costs at most $|x_j|$ by PR108.2.
>
> **⟨2⟩2.** A real close rotation on the two grids matches the excitation coordinates.
>
> **Proof.** At nonzero angles use the polar formula of §1 for the signed projections, matching the high and low groups separately and the two low lines separately on $|\kappa|\le1$. The perturbation is
> $O(|\mu|)$ by §1 step 1. The fixed high gaps and the low gap $\ge c|\kappa|$ give rotation bounds $C|\mu|\max(1,|\kappa|^{-1})$ by the resolvent identity on contours scaled to the gaps. Use the same polar
> prescription at opposite angles by conjugation. At zero match the real planes and the high signed lines, and keep the transported even orientation on the small plane. On a real two-plane a skew matrix is
> a scalar times the oriented complex structure, so its contribution is a signed increment of size $|x_j|$. The remaining scaled excitation matrix changes by at most $C|x_j|$. For each matched simple line
> use Weyl's bound, and for the groups with fixed separation use the $O(|\mu|)$ rotation bound. This gives a real orthogonal map near the identity whose even Clifford lift is $Q_j$. The even reference and R
> companion are carried to their corresponding same-parity ground vectors for small $|x_j|$ by PR108.2.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Sum the one-body differences on excitation sectors and use ⟨2⟩1 and the number bound $C(1+H_j)$ to obtain the relative energy estimate. The skew logarithm of the real rotation has
> Hilbert–Schmidt norm $O(|x_j|)$ by summing the squares of the angle bounds and using $\sum_{p\ne0}|p|^{-2}<\infty$ on both grids. Its Clifford generator, with scalar dropped, has number-preserving norm at
> most $C|x_j|q$ on $q$ excitations and pair parts bounded by $C|x_j|\sqrt{q+2}$ by PR95 §4 step 4. Integrate the unitary exponential on the right-weighted inputs to get the first inequality, also for the
> adjoint.

**⟨1⟩2.** The rotated isometry $V'=Q_n^*VQ_m$ has corrected generator defect $O_K(d)$ on $P_m(K)$, with full output.

**Proof.** PR108.3 bounds $|x_m|,|x_n|\le28\delta$. For fixed $K$, at large $m$ each vector in $P_m(K)$ occupies only the low lines at bounded offsets and the possible R zero choice. This span is carried by
$Q_m$ into the analogous invariant span of $D_m(h)$, of uniformly bounded energy by step 1 and the increment comparison there. The supplied defect therefore gives
$\|(\widetilde H_n V'-V'\widetilde H_m)P_m(K)\|\le C_K\delta$ and $\|\widetilde H_n V'P_m(K)\|\le C_K$. The small relative bound of step 1, with coefficient at most $1/2$, implies
$\|(1+H_n)V'P_m(K)\|\le C_K$. Apply the second estimate of step 1 to both ends of the defect.

**⟨1⟩3.** The displayed estimate for $X$ and the full-output estimate for $X'$ hold, with constants independent of dimension.

Put $Z=1_{(K+1,\infty)}(H_n)V'P_m(K)$, $F=1_{(K+1,\infty)}(H_n)(H_nV'-V'H_m)P_m(K)$, $A=H_n|_{(K+1,\infty)}$ and $B=H_m|_{[0,K]}$.

> **⟨2⟩1.** $\|Z\|\le\|F\|$, $\|AZ\|\le(K+1)\|F\|$ and $\|F\|\le C_Kd$.
>
> **Proof.** $AZ-ZB=F$. Integrate $e^{-tA}Fe^{tB}$, of norm at most $e^{-t}\|F\|$, from zero to infinity. Then $AZ=F+ZB$. Step ⟨1⟩2 bounds $\|F\|$.
>
> **⟨2⟩2.** The fine band through $K+1$ lies in the range of $V^\#$, and on it $\|H_m(V^\#)^*-(V^\#)^*H_n\|\le C_Kn^{-2}$.
>
> **Proof.** Its occupations use selected low offsets and the R zero choice only. They are images of the same coarse lists with vacant details by PR109.2 step ⟨1⟩2. Use PR108.1 (3)–(4).
>
> **⟨2⟩3.** $\|H_m(V^\#)^*\psi\|\le C\|(1+H_n)\psi\|$ for every $\psi$.
>
> **Proof.** In the exact bank coordinates both energies preserve the selected occupation list and the complementary count $q$, and so does projection onto vacant details. On each such block the coarse maximum
> including its reference is at most $C(1+\sum|p|+nq)$, and the minimum of $1+H_n$ is at least $c(1+\sum|p|+nq)$ by PR108.1 and the angular cutoff. The fine complementary modes exclude the routed low offsets, so
> their unscaled cost is uniformly bounded below since $m/n\ge1/3$.
>
> **⟨2⟩4.** $\|(1-V^\#(V^\#)^*)V'P_m(K)\|+\|[H_m,X']P_m(K)\|\le C_Kd$.
>
> **Proof.** The first term is at most $\|Z\|$ by ⟨2⟩2. For the second write $[H_m,X']=(V^\#)^*(H_nV'-V'H_m)+(H_m(V^\#)^*-(V^\#)^*H_n)V'$ and apply step ⟨1⟩2 to the first part. Split $V'P_m(K)$ at fine energy $K+1$. On
> the lower band use ⟨2⟩2. On the upper band use ⟨2⟩3 and the bounds on $\|Z\|$ and $\|AZ\|$ in ⟨2⟩1.
>
> **⟨2⟩5.** $\|(V-V')P_m(K)\|\le C_K(|x_m|+|x_n|)$.
>
> **Proof.** $V-V'=Q_nV'(Q_m^*-1)+(Q_n-1)V'$. Use the first estimate of step ⟨1⟩1, also for the adjoint, and $\|(1+H_n)V'P_m(K)\|\le C_K$ from step ⟨1⟩2.
>
> **⟨2⟩6. QED.**
>
> **Proof.** Steps ⟨2⟩4–5 bound $(1-V^\#(V^\#)^*)VP_m(K)=(V-V^\#X)P_m(K)$. After compression by $P_m(K')$ the commutator with $X-X'$ costs at most $(K+K')\|(X-X')P_m(K)\|$. Use $|x_m|,|x_n|\le28\delta$ from PR108.3.

**⟨1⟩4.** The two cross-band norms are at most $C_{K,\epsilon}|x_j|$.

> **⟨2⟩1.** Both $H_j$ and $D_j(h)$ are nonnegative for sufficiently large $j$.
>
> **Proof.** PR109.3 step ⟨1⟩3 gives this for $H_j$. PR108.3 gives $y_j\le28\delta_0/0.98$ by PR108.1 (2). In PR108.1 (4), $w\Gamma(y_j)$ is bounded below by a positive constant on this interval. At large $j$ the R
> reference is positive. All increments are nonnegative and the NS reference is zero by PR108.1 item 3.
>
> **⟨2⟩2.** In the rotated coordinates the two cross-band norms are $O_{K,\epsilon}(|x_j|)$.
>
> **Proof.** By ⟨2⟩1 the complementary bands start above $K+\epsilon$. Apply step ⟨1⟩3 substep ⟨2⟩1 with gap $\epsilon$ in each direction. The forcing term is the relative energy difference of step ⟨1⟩1 on the low
> input band. There $1+H_j$ is bounded by $1+K$, or by $2(1+K)$ on the rotated supplied band, using the relative bound with coefficient at most $1/2$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Undo $Q_j$ using the two graph bounds of ⟨2⟩2 and the weighted estimates on $Q_j-1$ and $Q_j^*-1$ of step ⟨1⟩1. The margin $\epsilon$ is needed since a sharp cutoff placed on an eigenvalue can change
> rank. For example, on a fixed large NS ring the first odd level increases under a small positive dimerisation, as seen from the squared dispersion in §1 step ⟨1⟩2.

**⟨1⟩5.** The full-output commutator bound for $X$ fails for a family of single-step towers.

> **⟨2⟩1.** There are two supplied isometries $V_+,V_-$ at $n=2m$ with the required hypotheses and with defect at most $C/n$, whose sum on the unit is $2|\Omega_n^h\rangle\langle\Omega_m^h|$.
>
> **Proof.** For each tower take the fixed density $h=h_0+\tau w_1$ at both sizes with $\tau=n^{-2}$. Its correction is $h_0$ by §1. Use PR108.5 (7), with the energy transcription there, for $V_+$. In the
> unit precompose it by the reflection equal to $+1$ on its coarse vacuum and $-1$ off it to obtain $V_-$. Leave all other blocks of the map unchanged. This reflection commutes with the coarse energy so the
> defect norm stays the same. The unit vacua match by transcription. For large sizes the base gap is at least $1/2$ by PR108.1 and $|x_m|=2m\tau\to0$.
>
> **⟨2⟩2.** The massive fine vacuum has orthogonal two-particle components of size at least $c\tau$ in at least $cn$ stable massless occupation labels of energy at least $cn$ at the coarse size.
>
> **Proof.** In the strand Fourier basis the added one-body matrix sends $f_\theta$ to $2\sin\theta\,f_\theta-2i\cos\theta\,f_{\theta+\pi}$ per unit $\tau$. This follows by applying the internal skew bond
> to the even and odd sites separately. In the ordered block $(f_\theta,f_{\theta+\pi})$ the diagonals of the full symbol are $\pm(4+2\tau)\sin\theta$ and the off-diagonal modulus is $2\tau|\cos\theta|$.
> The conjugate block pairs this positive excitation with the positive excitation at $\pi-\theta$. The diagonalising angle $b_\theta$ has $\tan(2b_\theta)=2\tau|\cos\theta|/((4+2\tau)\sin\theta)$, using
> $0<\theta<\pi/2$. In the two-mode Fock space the rotated vacuum is a normalised sum of the empty and doubly occupied vectors with coefficient moduli $\cos b_\theta,\sin b_\theta$. Indeed the transformed
> annihilators mix each annihilator with the other creator with these coefficients. Applying them to the two-term vector gives zero by anticommutation with a suitable phase. Distinct paired blocks factor,
> with no NS zero or self-paired midpoint for even $n$. Thus a two-particle component over the massless vacuum has modulus $|\langle\Omega_n^0,\Omega_n^h\rangle|\tan b_\theta$. The product vacuum overlap
> tends to one since $\sum b_\theta^2\le C(n\tau)^2$ on the half grid. For fine strand angles $1/32\le\theta\le1/16$ there are at least $cn$ pairs, $\tan b_\theta\ge c\tau$, and both members route from the
> coarse ring, by F7 and W42 at the same offsets (the coarse angle from either zero is $2\theta$). Their coarse energy is at least $cn$ by the sine dispersion.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The unperturbed exact adjoint synthesis sends those stable fine occupation vectors to distinct coarse ones up to phases. Their orthogonality gives $\|H_m(V^\#)^*\Omega_n^h\|\ge cn^{3/2}\tau$.
> The coarse unit overlap tends to one by the same product estimate. Apply the commutator with the sum $X_++X_-$ to $\Omega_m^0$, using $H_m\Omega_m^0=0$. Its norm is at least $cn^{-1/2}$. If the proposed
> full-output estimate held for both isometries, the norm would be at most $C(n^{-1}+n^{-2})$ by ⟨2⟩1, a contradiction.

**⟨1⟩6. QED.**

**Proof.** Steps 1–4 give the estimates and step 5 shows that the restriction on the commutator of $X$ is substantive for a bound uniform over finite towers. On an infinite tower below the threshold, PR108.3 gives
$\mu(h)=0$, so $h^\#=h$, $Q_j=1$ and $X'=X$, and the full-output estimate holds for $X$ itself. These estimates give no locality of $X$ or $X'$ and their constants may depend on the
fixed bands.

## Scope and open claims

The construction uses one fixed corrected quadratic density. The energy in every puncture subtracts the same corrected unit ground energy and is scaled by the same cell count. It gives the first two PR1
tests, including the upper spectral bounds for every puncture. The bank comparison and the preparation transfer allow unequal speeds. [PR108.9](refinement-complex.md#6-the-relative-deformation-complex)
gives explicit unequal-speed densities for which (III) fails. The nonzero density harmonics can also change upon adding a lattice divergence even when the energy sums are identical. Bounds for (II),
conditions for (III) at equal speeds and a vacuum stress lower bound are deferred to PR110.

The results about supplied maps concern arbitrary puncture-preserving isometries satisfying PR108.3 and use fixed input bands. The counterexample does not test a stronger defect norm or an extra locality
hypothesis on those maps. The study treats the fixed-range quadratic sector on a small ball and builds no circuit numerically.

## Diagnostics

[Test](../../tests/test_ising_repair.py). A few small checks exercise the mass slice, the unperturbed order margin and the source of the growing vacuum energy tail in §4. The diagnostic uses a cell rotation
and a small tilt for the bank order on the two seams. The vacuum tail check uses the dimerisation blocks and independent two-particle labels. Neither check supplies the uniform estimates.
