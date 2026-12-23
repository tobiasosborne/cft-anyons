# Independent review of PR172

23 December 2026 · `gpt-6.2-sol` · reasoning effort `xhigh` · author Claude Opus 5.6

Reviewed SHA-256 hashes, verified against the shared checkout.

| File | SHA-256 |
|---|---|
| [proof.md](../../../reconstruction/neutral-response/proof.md) | `4a4ce5e40194727df254d8808fb1a8725f3aa1a3a2f19b23b2f9c0c3985fc26d` |
| [README.md](../../../reconstruction/neutral-response/README.md) | `9fdeec889de1d423837cd43f73ac325e4bfb6ed01a31741e6bed854dc4dec859` |

## Findings

**Moderate 1. The open question about any passing face is already settled in the constant case.** README line 53 asks whether any face satisfies the response bound at all late sizes. The local rule already in VR2(ii) has exactly the minimum response allowed by NR3(iv) for every admissible size. See the referee addition below. Restrict the open question to a face with a nontrivial scaling limit. The calculation checks logical nonvacuity only. The pinned proof makes the response bound an input. [VR2(ii)](../../../reconstruction/vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do)

**Moderate 2. State the scope of the introductory implication and the comparison in NR2.1.** Proof lines 5–9 and README lines 5–7 present a slow level alone as input for the steep response. State the unit trace and $\kappa_{m/4}$ bounds from NR2 there. In the README table, link NR1(ii) to (1) with $\tau=(T_{1,m}/\lambda_m)^m$. For NR2.1, “within $e$ of the top” omits the scale and the quantity compared. State that both compressed transfer norms are at least $\lambda_{Nm}^m e^{-e/N}$. The NR3 row should say the response bound is needed at **all late** orbit sizes for the conclusion about limits.

**Moderate 3. Qualify the claims about reflection and differentiability.** Proof line 103 and README line 27 describe the modification categorically as losing the self-turned face. The allowed choice $a=0$ gives precisely the original face for every $t$. State that the marked construction has the given block periods and generally changes the quarter-turn symmetry. Specify the reflection cuts used in NR1 ⟨1⟩1–3. The displayed upper bound (3) has a corner at $t_*$. The smooth bound is the intermediate $\log\|\mathbf M_t\|$ from NR1 ⟨1⟩7 ⟨2⟩3. Name that bound in README line 29. At line 50, remove the asserted need for a modified heat bound and for columns to act together. The proof leaves differentiability open.

**Minor 4. Make the zero and modulus conventions explicit.** In NR1 ⟨1⟩3 ⟨2⟩1, use $\log 0=-\infty$ for restricted histories, including $a=0,1$. In ⟨1⟩4 ⟨2⟩1 take absolute values of the individual turned traces and of the coefficients $C_{wv}$. For example take $c_2=\max_w\sum_v |C_{wv}|\dim K_{v,m/4}$. In ⟨1⟩5 ⟨2⟩3 the zero-norm case already satisfies the claimed inequality. These conventions leave the estimates unchanged.

**Minor 5. Name the support projection and the norms of the representing sequences.** NR0 ⟨1⟩1 uses $L^2$-bounded representatives for $P$ and operator-norm-bounded representatives for $\mathfrak A_\omega$. In ⟨1⟩4 the support projection exists by the elementary commutant argument below. Giving the argument makes clear that no standard-form identification is needed.

**Minor 6. Tighten the PR151 comparison and the orbit wording.** README line 44 should say a unit gap alone guarantees neither a positive $\kappa$ floor nor a bounded lowest level **in every charge**. The cited constant record itself has some charged grounds. In NR3 ⟨1⟩3, write “for all sufficiently late $m$” before asserting $m/2,m\in2\{\nu2^k\}$. Cite the VR4 ⟨1⟩2 QED alongside ⟨2⟩2 to identify the resulting level list with the given $\omega$.

## Additions by the referee

### Support projection in NR0 ⟨1⟩4

**Inputs.** The von Neumann algebra $\mathfrak M\subset B(\mathcal K)$ of NR0 ⟨1⟩1 and the vector $\Omega_A$ of ⟨1⟩3. **Output.** The smallest projection of $\mathfrak M$ fixing $\Omega_A$ exists.

**⟨1⟩1.** The projection $s$ onto $\overline{\mathfrak M'\Omega_A}$ belongs to $\mathfrak M$ and fixes $\Omega_A$.

**Proof.** The subspace reduces the star algebra $\mathfrak M'$ and contains $\Omega_A$. Thus $s\in(\mathfrak M')'=\mathfrak M$.

**⟨1⟩2. QED.** The projection $s$ is smallest.

**Proof.** Every projection $e\in\mathfrak M$ fixing $\Omega_A$ commutes with $\mathfrak M'$, so fixes $\mathfrak M'\Omega_A$ and its closure. By ⟨1⟩1, $s\le e$.

### Nonvacuity of NR3 in the constant case

**Inputs.** An arbitrary nontrivial unitary fusion category, the local projection face of [VR2(ii) §3](../../../reconstruction/vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [A1 §1 (T)](../../../annulus-lattice.md#1-setting), and the block geometry of PR172 §3. **Output.** For the VR2(ii) face, the heat and finite-size hypotheses hold with $W=1$, $\bar\kappa=E=0$, and $\mathcal R_m(F;\delta,r)=\tanh(\delta/2)$ for every admissible $m$, $\delta>0$ and $r\ge0$.

**⟨1⟩1.** $T_{1,n}$ is the rank-one projection on the all-unit word, and $\lambda_n=1$, $f=\kappa_n=0$, $\varepsilon_n=0$ where defined.

**Proof.** The local assertion and joint largest eigenvalue follow from VR2(ii). The heat number follows from VR3(i) and $\sum_w d_w v_w^0=\mathcal D$ in VR2(ii).

**⟨1⟩2.** For any allowed $a$, $\phi_a(t)=\log(1-p+pe^t)$ for some $p\in[0,1]$.

**Proof.** Let $p$ be the scalar compression of $a$ to the all-unit word of the arc. By A1 §1 (T), its mirror has the same scalar compression. The disjoint block factors compress to $(1-p+pe^t)^N$ on the all-unit word of the ring. By ⟨1⟩1 each transfer power projects onto this word. Thus $Z_t(N,M)=(1-p+pe^t)^{NM}$.

**⟨1⟩3. QED.** The response equals $\tanh(\delta/2)$.

**Proof.** The slopes in ⟨1⟩2 are constant for $p=0,1$. For $0<p<1$ put $x=t+\log(p/(1-p))$. The difference of slopes is $\sinh\delta/(\cosh x+\cosh\delta)\le\tanh(\delta/2)$. Equality occurs at $a=\tfrac12 1$ and $t=0$. Hence every $0<\eta\le1-\tanh(\delta/2)$ is admissible for this face. The record is constant, with the charged grounds of VR2(ii).

## Imports and hypotheses

- A52.1 gives $g=Cf$ for arbitrary coupons. Its ⟨1⟩1 gives the cut and band adjoint rules. A52.2 ⟨1⟩3 explicitly gives the original orientation formula $(x^*)^\vee$. PR10 §1 supplies the row of $C^{-1}$ without using (R) for this row. The same orientation is used throughout. [A52](../../../turned-ring.md#1-changing-the-direction-of-the-trace) · [PR10](../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer)
- VR0(ii), (iv) and PR160 B(ii), U0 apply as stated. U0 uses the checkerboard identity before assuming nonvanishing at every size. B(ii) is applied with $b=j_0=2$, so $f$ is the limit over all even sizes at least four. Any doubling orbit has the same $f$. [VR0](../../../reconstruction/vacuum-return/closed.md#1-families-of-transfers) · [PR160](../../../reconstruction/intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term)
- The half-ring input uses PR159.4 ⟨1⟩1 ⟨2⟩1–3 only. Those formulas hold with a kernel. The left and right actions of arbitrary half-word coupons follow from the same unitary and A1 (T). Its two tensor sides can be named $L,R$ by a cyclic recut. Positive definiteness first enters the span assertion in ⟨2⟩4. The unit crossing in the cut formulas is trivial, giving the recorded cone preservation. [PR159.4](../../../reconstruction/moving-witness/simplicity.md#1-the-top-at-one-size) · [A1](../../../annulus-lattice.md#1-setting)
- VR3(i), HF0(iii) and VR4 ⟨1⟩2 say what NR3 needs. HF0 assumes the exact turn on the orbit of $m/4$ and needs no uniform heat. VR4 uses orbit heat on the doubled orbit and gives convergence of ordered level lists after extraction. Its uniqueness step identifies those lists with the selected closed limit. [VR3](../../../reconstruction/vacuum-return/doubling.md#1-the-inequality) · [HF0](../../../reconstruction/heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) · [VR4](../../../reconstruction/vacuum-return/limits.md#1-the-set-of-limits)
- P.1 carries heat to late multiples of four and bounds $\kappa_n$ at late even sizes from (H) alone. P.4 uses (V) as well and gives the joint gap in ratio windows. J2–J3 apply relative to a supplied face with the indicated gap and heat. The result on all even sizes in J3(ii) needs the additional all-size unit gap of the supplied face. R2 is conditional on the specified class being nonempty. The README comparison is accurate within these scopes. [P](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) · [J2, J3 and R2](../../../reconstruction/intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy)

There is no missing mathematical hypothesis in the outputs. The contraction and unit trace assumptions enter NR0, then NR2. NR1(ii) needs only (1) plus the local data, and NR1(i) needs the local data alone. The bound $\rho\le\tfrac12$ is spare for NR0 and convenient later. Generation and strict $\mathcal D>1$ are inherited category hypotheses. The analytic estimates use the local turn, the recut, nonvanishing, and weights $\mathcal D,d_w\ge1$. The size restriction ensures $m/4$ lies in the even-size turn domain. Strict positivity of $F$ is unnecessary.

## Numbered steps

| Output | Step | Verdict | Check |
|---|---|---|---|
| NR0 | ⟨1⟩1 | Correct | Fix $W,\rho$ first and negate the existence of the threshold. This supplies one counterexample for each $1/i$, allowing both the algebra and trace to vary. |
| NR0 | ⟨1⟩1 ⟨2⟩1 | Correct | Left multiplication is a star representation, so the image of the bounded product is a closed $C^*$-algebra. $JxJ$ is right multiplication by $x_i^*$ at finite level. Commutation persists in the strong closure. |
| NR0 | ⟨1⟩1 ⟨2⟩2 | Correct | The positive-part projection is nonexpansive in the real Hilbert norm. Its class fixes exactly $P$. The inner products of positive pairs are real and nonnegative. Real and imaginary Hermitian parts give the complex span. |
| NR0 | ⟨1⟩1 ⟨2⟩3 | Correct | The orthogonal pair and the positive and negative parts of its difference give the displayed squared norm. The spectral projection of the difference represents the required $e$. |
| NR0 | ⟨1⟩2 | Correct | A uniformly bounded rank truncation has ultraproduct rank at most that bound, by taking the ultralimit of projections onto finite orthonormal frames or their Gram matrices. This gives norm approximation for every $\zeta>0$. The two orthonormal near-top vectors pass to eigenvectors at $1$. |
| NR0 | ⟨1⟩3 | Correct | The two substeps give orthogonal nonzero positive fixed vectors and normalization. |
| NR0 | ⟨1⟩3 ⟨2⟩1 | Correct | The $J$-fixed real form has real dimension at least two. The punctured real space is connected and $P$ and $-P$ are closed and disjoint there. |
| NR0 | ⟨1⟩3 ⟨2⟩2 | Correct | The cross term is real and nonnegative. Equality in the contraction bound fixes $\lvert\Theta\rvert$ and therefore each of its two parts. |
| NR0 | ⟨1⟩4 | Correct | The support argument above makes the smallest projection explicit. $s$ commutes with $JsJ$ and with $Js'J$. The two resulting corner projections are orthogonal. |
| NR0 | ⟨1⟩4 ⟨2⟩1 | Correct | The separating projection $e$ dominates $s$, so $e\eta=0$ gives $s\eta=0$. |
| NR0 | ⟨1⟩4 ⟨2⟩2 | Correct | Kaplansky with positive contractions and bounded strong multiplication takes the corner map into the closed cone. |
| NR0 | ⟨1⟩4 ⟨2⟩3 | Correct | Move $\tau$ across the pairing using self-adjointness, and use $s'\Omega_A=0$. Then $s\tau Q_{s'}$ annihilates $P$. Commutation and the span of $P$ give the claimed zero operator. |
| NR0 | ⟨1⟩5 | Correct | Bounded strong convergence and compactness give norm convergence on the left of $\tau$. Taking adjoints gives it on the right. Continuous functional calculus supplies positive-contraction lifts and lifts both square roots. Normalize positive representatives on an ultrafilter-large set. The norm and the two expectations therefore satisfy all three strict error tolerances on a common ultrafilter-large set. No uniformity of the approximating net is required. |
| NR1 | ⟨1⟩1 | Correct | The substeps give the strip identities with a single common turned circumference and norm estimate. |
| NR1 | ⟨1⟩1 ⟨2⟩1 | Correct | Cell-boundary cuts meet only the $B$ faces, one per period. Split each after turning into two $F^{1/2}$ factors. The ends have $2h$ strands. Keep every insertion between the original adjacent $A^{1/2}$ layers. Choose the same coupon-free transverse seam in every strip. Turned adjoint reverses the space order, keeps original insertion times, and gives $(x^*)^\vee$. Transposition fixes the original face and the original half layers. The split turned factors are self-adjoint. The unit row is $d_w/\mathcal D$. |
| NR1 | ⟨1⟩1 ⟨2⟩2 | Correct | An empty period rejoins its two $A$ halves. The turned alternate layers give a $k$th power of a positive sandwich. Interchanging the sandwich factors preserves the nonzero spectrum with multiplicities by the singular values of $G^{1/2}P^{1/2}$. |
| NR1 | ⟨1⟩1 ⟨2⟩3 | Correct | For a general contraction use $(x^*)^\vee$, as already computed in ⟨2⟩1. The reflected trace is a nonnegative weighted sum. In the original reading the combined insertions at each time have norm at most one. Trace Hölder with exponent $h$ for each transfer and $\infty$ for each insertion gives the unmarked bound. The $2j$th root has exponent $jm/(2j)=b$. |
| NR1 | ⟨1⟩2 | Correct | The padded strip has norm at most $\lambda_h^{2b}$. Adjacent mirror strips multiply to $YY^*$ in each puncture. Squaring the weighted trace uses $d_w\ge1$. Positivity of $YY^*$ needs no contraction bound on the field. |
| NR1 | ⟨1⟩3 | Correct | Joint and iterated limits, including (5), have the stated scope. |
| NR1 | ⟨1⟩3 ⟨2⟩1 | Correct | Each doubling decreases $\log(\mathcal D Z)/(NM)$ on the tail $N\ge2$. The positive matrix $X$ handles the time doubling. The two fixed-variable limits are largest-eigenvalue limits. The weighted sums have positive coefficients. The convention in finding 4 covers zero norms. |
| NR1 | ⟨1⟩3 ⟨2⟩2 | Correct | The unmarked norm gives $fm^2$. The bound on $y$ gives $\phi_s\le fm^2$. At fixed $N$ the positive-coefficient polynomial gives log-convexity in $t$ and secants in $[0,N]$, preserved by the norm supremum. The value at zero and the normalized slope bounds give a finite convex limit. |
| NR1 | ⟨1⟩3 ⟨2⟩3 | Correct | The prior two steps give (i) for every contraction in the stated order interval. |
| NR1 | ⟨1⟩4 | Correct | Both restricted pressures satisfy (2). |
| NR1 | ⟨1⟩4 ⟨2⟩1 | Correct | Cell translation brings the arc to the chosen half in (1). The positive compression gives the one-block lower bound. For singular values $\sigma_i$, $\sum_i\sigma_i\le\|X\|^{1/2}\sum_i\sqrt{\sigma_i}$. Schatten Hölder uses $(1,\infty,1)$ for the $1/2$ quasinorm and square-rooting leaves one trace factor and $\lambda_h^{b/2}$. The modulus convention in finding 4 gives a constant independent of $M$ and $s$. |
| NR1 | ⟨1⟩4 ⟨2⟩2 | Correct | The two padding contributions after division by $M$ are $fm^2/4+4\kappa_{m/4}$ and $fm^2/4$. Rearranging gives the signs in $c$. B(ii) also gives $\kappa_m\le4\kappa_{m/4}$, hence $c\ge0$. |
| NR1 | ⟨1⟩5 | Correct | The norm bound and its adjoint have the same $G$. |
| NR1 | ⟨1⟩5 ⟨2⟩1 | Correct | Cyclicity puts both square roots of a label next to one another. The spatial doubling starts at $N=2$ and has exponent $N/2$. |
| NR1 | ⟨1⟩5 ⟨2⟩2 | Correct | The two padding factors cost at most $\lambda_h^{2b}$ in the squared Hilbert–Schmidt norm. The unpadded strips glue along the two complementary halves. The reflected insertions act as the two multiplication factors of $Q_{a_{s_i}}$. |
| NR1 | ⟨1⟩5 ⟨2⟩3 | Correct | The folded trace is a trace of the $k$th power of a positive product with top at most $(\rho\lambda_m^m)^2$. Take $k\to\infty$ at fixed $N$, with $m\Lambda_h/(2k)\to fm^2$. This gives $G=e^{fm^2+\kappa_m/2}\sqrt\rho$. |
| NR1 | ⟨1⟩6 | Correct | The modulus of the cyclic product trace is bounded by the dimension times the product of pair norms. The dimension is at most the categorical dimension $d_u^{2Nm}$. Its $N$th root is $D_0$, independent of $M,s$. The norm limits are used at fixed $M$. |
| NR1 | ⟨1⟩7 | Correct | The substeps give both sides of (3). |
| NR1 | ⟨1⟩7 ⟨2⟩1 | Correct | Disjoint commuting factors preserve the field order bounds. The eigenvalue min-max inequality preserves the order of the positive power traces. |
| NR1 | ⟨1⟩7 ⟨2⟩2 | Correct | Terms can have a phase. The triangle inequality and the sector dimension bounds give the product of the column norms and $c_M$, independent of $N$. The independent history sums then factor. |
| NR1 | ⟨1⟩7 ⟨2⟩3 | Correct | Cyclic $A$ runs give $n_A=n_{AA}+r/2$, including the two constant histories. Take $N\to\infty$ to eliminate $c_M$ at fixed $M$. Then take $M\to\infty$ using $\operatorname{Tr}\mathbf M_t^M\le2\|\mathbf M_t\|^M$, valid also when the matrix is indefinite. The factor $D_0$ drops out here. |
| NR1 | ⟨1⟩7 ⟨2⟩4 | Correct | The middle matrix has norm $1+g$ for $g\ge0$. Its upper bound is $1+\gamma$. The exponent is $c+\kappa_m/2=8\kappa_{m/4}-3\kappa_m/2+2\log(1/(1-\rho))$. |
| NR1 | ⟨1⟩8 | Correct | The three cited steps cover (i) and (ii). |
| NR2 | ⟨1⟩1 | Correct | The second level $\ell$ gives $e^{-\ell}\ge1-\ell$. The choice of $\rho$ uses only $\bar\kappa,\delta,\vartheta$ and the threshold uses $W$ as well. $2\log(4/3)<1$ yields the stated bound on $c$. |
| NR2 | ⟨1⟩2 | Correct | At the crossing, the error is at most $\log(1+\gamma)\le\gamma$. Each outward secant bounds both one-sided derivatives at its outer endpoint in the required direction. $\gamma/\delta\le\vartheta$ and $\lvert t_*\rvert\le c$. |
| NR2.1 | ⟨1⟩1 | Correct | (2) and the spatial monotonicity in NR1 ⟨1⟩3 ensure all sampled limits are finite. Log-convexity before the limit gives nondecreasing dyadic secants. Their upper bound follows from $\ell(r)/r\to2\phi_s$. |
| NR2.1 | ⟨1⟩2 | Correct | Use $r=N/4$. The $4/N$ multiplier acts on a remainder $(\kappa_n-e-2\kappa_{n/2})/N$. Drop $\kappa_n\ge0$ and divide by two to get the proposed constant. |
| NR3 | ⟨1⟩1 | Correct | $\vartheta=\eta/3$ makes the rise at the permitted $t_*$ strictly greater than $1-\eta$. |
| NR3 | ⟨1⟩2 | Correct | The square identity and monotonicity bound the unit trace by $1+\varepsilon_m$. HF0 bounds $\kappa_{m/4}$ by $\log(1+\varepsilon_{m/2})$ on the orbit starting at $m/4$. |
| NR3 | ⟨1⟩3 | Correct | Every fixed shifted sequence is eventually admissible. A zero occurs at every size, and every second finite level in the limit is at least $g$. VR4 identifies the lists with multiplicities for the given limit. |
| NR3 | ⟨1⟩4 | Correct | The scalar insertion is admissible on every arc and $0$ lies in the allowed range of centers. Its logistic derivative yields the lower bound and the stated necessary parameter condition. |
| NR3 | ⟨1⟩5 | Correct | The four conclusions follow. The referee addition checks consistency of the response hypothesis in its allowed parameter range. |

## Verdicts at the pinned hashes

| Output | Verdict |
|---|---|
| NR0 | Correct. |
| NR1(i) | Correct for every $0\le a\le1$. |
| NR1(ii) | Correct under (1), with the stated constants. |
| NR2 | Correct, for both one-sided derivatives. |
| NR2.1 | Correct under the two compressed-norm hypotheses. |
| NR3(i) | Correct. The conclusion is a unit-puncture gap. |
| NR3(ii) | Correct. The two heat numbers are at the stated sizes. |
| NR3(iii) | Correct. The conclusion concerns every closed limit and scale on the given orbit. |
| NR3(iv) | Correct. The lower bound is attained in the constant case above. |
| README | Correct after findings 1–3 and 6. The exact text needs those scope repairs. |

The README separates the original and modified systems, and the four uses of the heat and finite-size bounds are correctly listed. The row on the modified heat records its absence from the hypotheses and conclusions. The neutral conclusion in NR3(iii) matches the fourth row of the PR151 guide, and the joint test is the last row. The proved conclusions concern the slope across a finite window, a growing arc, and a sufficient test for the unit gap. A kink, a first-order transition, a fixed-arc separator, a phase classification, a joint vacuum and a Casimir floor are outside those conclusions. Existence for a nontrivial scaling limit remains open here. [PR151 uniform tests](../../../reconstruction/vacuum-return/README.md#the-uniform-tests)

The dependency theorems were checked for their statements, hypotheses and the specific uses listed above. Re-refereeing those theorems, the earlier private note, response bounds for nontrivial scaling limits, and continuum reconstruction were outside this audit. No numerical checks or example categories were used.

Signed · `gpt-6.2-sol` (`xhigh`) · 23 December 2026
