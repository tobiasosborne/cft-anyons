# Independent review of the Opus proposal and joint consequences

**PR123 · Proposal · 22 December 2026.** Historical independent check by GPT-6.3 Astra of PR119. The new arguments P1–P6 are proposals. See [§7](#7-consolidated-answer-to-the-selection-question) for the exact combined scope. The signed findings apply to the pinned submission. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Submission pins.** Repository `ec61d4bb6b8ecfb5d64f2be3de688800abb9de18`. O means [opus.md](opus.md), SHA-256 `3f87e57a5a9b49b4742c8648fca41fd677102cd32391e2915db8b0c6185c1f49`. N means [neon.md](neon.md), SHA-256 `1eaab832c72ab039f2848136368ef49d618192fd6f96ba4742348ccecc69a8db`. AF means [astra-followup.md](astra-followup.md), SHA-256 `7c6c75877c695c4c40254e5aee52646d166ad47b3749c832e9dae0fe6f2a8482`. Line numbers refer to the submissions and are preserved here. Register citations use that repository revision.

## 1. Signed verdict on C(a–d), A(a–e) and B

**C(a), O 278–370, accepted.** This is the strongest affirmative uniform finite-size result in the draft. It works for all categories and arbitrary multiplicities, even when the strand does not contain the unit, provided its square generates. It concerns a strict inequality at each size. It does not assert a uniform scaled lower bound.

* Step 1, O 299–309. For fixed strand and cup the openness and density assertions are correct relative to (R). One can cut both opposite internal links precisely on the even-cell schedule. The polynomial on each complementary block is nonzero at $B=rr^*$. A scalar addition to the two cut bonds shifts the energy and the reference equally. For a strict point of the one-strand cone, the elementary Schur complement at the one-dimensional cup line permits the scalar addition in O 274.
* Step 2, O 311–316. The PR103.1 vectorisation uses only the adjoint-transpose matching of the two open halves and the actual cut bond. The half braiding stays on the wrapped cut. The two inequalities follow by inserting $Q\ge q_0$ and $rr^*\le D1$ at $J_Z$. The physical block here uses a spectator containing the unit and the listed label. The sum-of-squares calculation works for any central direct sum.
* Step 3, O 318–336. Subtracting the normalised left partial trace erases every term supported strictly on the remaining tail. The scalar in the centred boundary term is arbitrary. It changes just the first row of the turned operator in the cup decomposition, with determinant slope $D$ times the complementary determinant. Invertibility of the resulting turn is enough to cancel it after bending. The remaining cup closes to $D^{-1}\operatorname{ptr}^L$ as stated. This is stronger than requiring the highest spectral projection of the centred bond to have invertible turn.
* Steps 4–6, O 338–356. The Lie product limit does preserve the cone of positive matrices. Zero diagonal compression of a positive cut term kills the mixed compression, and the two comparisons in (11) identify exactly the support of the partial trace. The commutant induction then makes the support full. The singular positive linear combination excludes two independent Hermitian maxima. The $\tau$ identity at (10) is the PR103.2 identity on **eigenmatrices**. For a general vector its correct polarisation is given in §2 below.
* Step 7, O 358–370. The two successive crossings are important. After tracing down to $e_u^*(1_u\otimes g)e_u=g'\otimes1_u$, inserting $g'$ at the input of the cap formula for $e_u^*$ leaves $g$ on the auxiliary output. This gives the other passage equation, so $g$ passes $uu$. Naturality extends from generating powers of $uu$ to all simple summands. No choice of a unit inside $u$ was used.

**C(b), O 376–423, accepted.** The constants recompute as follows. With $t=\|T\|$, $k=\|\kappa\|$, the two bounds in step 2 need at most $1+t$ and $t+5t^2+4kt$, both covered by $C_1$. Step 3 follows by telescoping the propagators using these two vector bounds and $\|\exp(s\mathcal R)\|\le e^{st}$. At the smoothing time $y^{1/4}$, step 4 gives exactly the three coefficients $\sqrt5,C_2,\sqrt2t$ multiplying $y^{1/4}$. Step 5's two positive trace comparisons give $D\sqrt{DC_3}$, hence the $1/8$ exponent. At each change of cut the deficit increases by at most a factor two, absorbed as $+2$ in $C_5$. The geometric sum of powers of $1/8$ is $8/7$. These bounds apply to the stated repeated strand bond with on-site term. They do not prove preparation on an arc of positive macroscopic length.

**C(c–d), O 427–460, accepted with the displayed density.** Formula (1) at O 60–64 is the direct one-leg turn identity. In C(c) step 1 the two conjugate terms account for opposite legs, and taking a partial trace of O 444 shows the difference is scalar. The remaining scalar is fixed by the cup component. The hermitised $f+f^\vee$ and $\kappa$ supply each strand exactly once on the inter-cell bonds, with $2c_0$ per cell. The physical density is $-B_j-(A_j+A_{j+1})/2$, and the energy scale is the number of **whole cells**. No assertion about a different distribution of the same sum is justified. Equation (14) follows from PR10 T-B (2) with the two signs at amplitude $1/2$, the square-root Lipschitz bound on $[1/2,\infty)$ and twice the numerical radius. Nonzero aliases are handled by the full norm. PR68.1 applies on the full even-cell schedule.

**A(a–c), O 71–159, accepted.** These give a stronger obstruction than simply observing that a fixed lattice density has no vacuum wave. They allow positive pieces depending on size, provided each ignores a fixed arc.

* A(a) steps 1–2. A failure supplies the required extraction, and PR2 V4 (4) and V5 supply the nontrivial unit sector and vacuum accessibility from any strictly smaller arc. A nontrivial unitary fusion category has nontrivial centre by its dimension, so the mere fact of this nontriviality does not require the hypothetical trivial-centre case.
* Steps 3–4. The exponential rate is the one inside L83.2 step 2. Choose site supports by a common mesh convention, or take an intermediate arc with strictly smaller clearance when rounding the cell endpoints. The omitted scalar in the Hamiltonian has no commutator. Both Fourier multipliers used on the vacuum are bounded and continuous.
* Step 5. The graph-norm orthogonality identity is correct. The bounded positive-energy matrix coefficient has an analytic extension to the upper half-plane and continuous boundary values. The difference with the explicit two-exponential solution has zero boundary values on a real interval, so local Schwarz reflection and analytic continuation apply even though the subtracted exponentials are not globally bounded. The density argument uses the full-output V4 representatives.
* Step 6. The square-root bound against $D_n+\epsilon_n$ uses positivity of *all* the summands. The time-localisation error beats the $O(n)$ norm of their square roots. The approximation is fixed before $n\to\infty$ and only then improved. The same eigenvector works for the finitely many arcs.
* A(b). At an open boundary of a complementary arc of length exactly $2/r$, closed grid endpoints need not lie inside it. The **middle open half** of a grid interval does lie strictly inside, which is all that is used. The sum in (4) is finite or converges with finite negative defect. In the latter case the regrouped positive series converges in finite dimension. A(c) adds the two square-root profiles with the correct factor $\pi^2/[2(1-2\delta)]$ by integration. This is a joint-space upper estimate, whereas the lower bound is already forced on the unit space.

**A(d–e), O 161–187, accepted.** The nonzero cosine and sine combinations are orthogonal by *relative* shift characters, without requiring the vacuum to have eigenvalue one. The normalised damped vector has limiting energy $2v$ in mean by applying the bounded multiplier $D_ne^{-aD_n}$ to the first damped vector. The compression has the displayed two-by-two matrix. For A(e), the PR34.1 bound is the one on the real test, with $1/8$ multiplying the discrete Dirichlet form. The energy of the PR34.2 limit and lower semicontinuity then give the claimed bound by first taking the size limit at fixed $m$.

**B(a–b), O 195–253, accepted in the specified scopes.** The open direct sum has the ordered multiplicity labels stated there. The weighted lower dimension follows from the dimension of induction as in L48 §1. The trace bound is scalar eigenvalue order, with no operator-monotonicity assertion about the exponential. Taking the subsequence for the norm liminf is legitimate because the pressure uses a lower limit. Under reflected PR1 the weighted cold trace approaches one uniformly as the inverse temperature goes to infinity by the gap and the heat bound at one shorter time, so the first PR10 ratio needed for heat exponent one is indeed available. B(b) is for the raw sum, without the arbitrary unitary conjugations in B(a).

**Scope limitations.** I did not review the literature survey or the entire proof of C(e), including its distance estimate (18), in this sign-off. Neither a sum of squares without a verified common zero nor an additional arbitrary clock program is automatically covered by A(b). The two-temperature and separate-window tests should stay distinct. In particular PR15 supplies a hidden-phase failure of preparation even when the particular order witness can be small, as noted in PR68 §5. It is not justified to say that (O) alone detects hidden phases at O 775.

## 2. Two new consequences of the review

### 2.1 Mesoscopic averaging has a diverging scaled positivity defect

**Inputs.** Use O A(d), with the same $w_{r,n}$, $\ell_n=o(n)$ and $\eta_n$. Use PR1 §2 and PR4 Q1–Q4 with one speed $v>0$.

**Output P1, proposed.** One has $n^2\eta_n\to+\infty$ along the entire passing schedule.

**⟨1⟩1.** On a fixed common extraction and for every fixed integer $m\ge2$,
$$
 \liminf_n n^2\eta_n\ \ge\
   \frac v2\left(\sqrt{m^2+\frac{c_++c_-}{12}(m^3-m)}-m\right).
$$

**Proof.** In A(d) replace the profile by $1+\cos(2\pi m x)$. Its averaged multiplier is $\sum_r w_{r,n}e^{-2\pi i m r/n}\to1$. Use the normalised output of $e^{-2aD_n}(E_{m,n}+E_{-m,n})$ on the vacuum. The bounded-band convergence of PR4 Q1 and the heat tail estimate of PR1 §3 step 4 give the same convergence as at O 172. By Q4 the sum of the two limiting squared undamped norms is $v^2(c_++c_-)(m^3-m)/12$. The two-by-two compression has diagonal entries $0,vm$ in the limit and off-diagonal modulus half the square root of that number. The other entries involving a mode inside the two output momenta vanish for $n>3m$. Use its lowest eigenvalue and the pointwise lower bound.

**⟨1⟩QED.** On an extraction of any putative bounded subsequence the same charges occur at every fixed $m$, with strictly positive sum. Send $m$ to infinity after taking the size limit. Step 1 contradicts boundedness. No rate uniform in growing $m$ is used.

### 2.2 The exact subspace and an all-vector two-cut inequality

The qualification in O (23), lines 742–746, is consequential. On the full auxiliary algebra $\tau(F)=0$ allows extra exact zero modes. Even after removing them, the quadratic form for a general $F$ uses a different metric from the usual spectral form. There is an exact correction using an auxiliary scalar integral.

**Inputs.** Use O C(a), (10) and $Z=\bigoplus_z Fz$ with each central simple once and its prescribed crossing. Put $\mathscr B=\operatorname{End}(XZ)$ with categorical Hilbert–Schmidt inner product. Let $p_1$ project the output to the distinguished central unit summand with $1_X$ understood. Write
$$
 P=A_0\otimes1_Z,\quad C=P^{1/2},\quad
 \mathcal H=\Lambda-\mathcal L_Z,\quad R(B)=P^{-1}BP,\quad
 F=C^{-1}BC^{-1}.
$$
The lower-case $b$ below indexes the left and right cuts. Use $\tau$ and $D_b$ as in (10). Take $2N$ literal strands and scaling by $N$ cells.

**Output P2, proposed.** In the full auxiliary space the excitation subspace is
$$
  \mathscr H_0=
   \{B:\operatorname{Tr}((P(1_X\otimes g))^*B)=0
                   \quad\text{for all }g\in\operatorname{End}_{Z(\mathcal C)}(Z)\}.
$$
In the physical row it is $\mathscr H_0^{\rm phys}=p_1\mathscr B\cap\mathscr H_0$, equivalently $p_1F=F$ and $\tau(F)=0$. In the full space the corresponding condition on $F$ is $\tau((1_X\otimes g)^*F)=0$ for every such $g$. Identifying $Z$ with its central direct sum in the endomorphism subscript, the joint scaled gap at least $g_*>0$ is equivalent to the following inequality on either stated excitation subspace, for **every** $B$ there:
$$
 \int_0^\infty \sum_{b=L,R}\tau(D_b(F_s)^*D_b(F_s))\,ds
                 \ \ge\ \frac{g_*}{N}\|B\|_2^2,\qquad
             F_s=C^{-1}(e^{-sR}B)C^{-1}.                           \tag{P2}
$$
This integral is at a fixed ring size. There is no uniform assertion about truncating it.

**⟨1⟩1.** The auxiliary block from $Xa$ to $Xb$ is unitarily identified with the ring at central input $a\bar b$ by bending the outgoing spectator. Here $a,b$ also denote the underlying objects.

> **⟨2⟩1.** Send $B:Xa\to Xb$ to
> $$
>      \check B=(1_X\otimes\bar R_b^*)(B\otimes1_{\bar b})
>                    : X a\bar b\to X .
> $$
> This is a trace-metric unitary by the standard partial trace and the zigzag. It intertwines the open halves and left cut.
>
> **Proof.** Close the last $\bar b$ in $\check B^*\check B$ by A1 (P). The trace of the cup-cap on its other leg gives $1_b$, leaving $\operatorname{Tr}B^*B$. The inverse is the opposite bend. All the indicated operators leave the outgoing spectator untouched.
>
> **⟨2⟩2.** The right cut is intertwined as well.
>
> **Proof.** In PR103.1 QED use $j_b=(1_X\otimes(e_{uu}^b)^*)(j_1\otimes1_b)$. Centrality of the evaluation gives
> $$
> (1_{uu}\otimes\bar R_b^*)(e_{uu}^b\otimes1_{\bar b})
>     =(\bar R_b^*\otimes1_{uu})(1_b\otimes(e_{uu}^{\bar b})^*).
> $$
> Insert this in the bend of $j_b^*(B\otimes Q)j_a$. Pass $Q$ by naturality. The remaining map adjoining the cut on the input side is
> $(1_{Xa}\otimes(e_{uu}^{\bar b})^*)(j_a\otimes1_{\bar b})=j_{a\bar b}$
> by multiplicativity. Thus the result is $j_1^*(\check B\otimes Q)j_{a\bar b}$.
>
> **⟨2⟩QED.** Apply O C(a) step 2 to the resulting row and resolve the central direct sum $a\bar b$. This gives the physical sectors with multiplicities. Every sector also occurs with $b=1$.

**⟨1⟩2.** The kernel of $\mathcal H$ is exactly $P(1_X\otimes\operatorname{End}_{Z(\mathcal C)}(Z))$.

**Proof.** O C(a) step 7 gives the inclusion. Conversely a central endomorphism passes all the crossings and the open sum. Multiplying the ground $P$ by it preserves the eigenvalue. Cyclicity of the trace gives the stated conditions on $F$, and in the physical row only the diagonal unit component pairs with the kernel. A nontrivial weighted traceless linear combination of two central label projections gives an explicit $F$ with $\tau(F)=0$ in the full algebra and zero right side of (10). Thus the proposed sufficient estimate on all $\tau$-traceless auxiliary operators is impossible in that reading.

**⟨1⟩3.** For a general $F$ the cut sum equals $\langle B,(R\mathcal H+\mathcal H R)B\rangle_2$.

**Proof.** Use the product identity of PR103.2 step 2 *before* inserting the eigenmatrix hypothesis, with $\mathcal M(F)=-C^{-1}\mathcal H(B)C^{-1}$. Invariance of $\tau$ gives the sum of squares as $-2\operatorname{Re}\tau(F^*\mathcal M(F))$. Substituting $B=CFC$ gives $2\operatorname{Re}\operatorname{Tr}(B^*P^{-1}\mathcal H(B)P)$. Left and right multiplication by the positive matrices $P^{-1}$ and $P$ commute and are self-adjoint in trace metric. The displayed polarisation follows.

**⟨1⟩4.** The left side of (P2) is exactly $\langle B,\mathcal H B\rangle_2$.

**Proof.** The superoperator $R$ is strictly positive in this finite-dimensional Hilbert space. Apply step 3 to $B_s=e^{-sR}B$. The integrand is $-\frac{d}{ds}\langle B_s,\mathcal H B_s\rangle_2$. The form vanishes at infinity. Also $\int_0^\infty 2\tau(F_s^*F_s)\,ds=\int_0^\infty2\langle B_s,R B_s\rangle_2\,ds=\|B\|_2^2$. Both subspaces in the statement are invariant under $R$, which fixes the kernel projections multiplied by $P$ and preserves the physical row.

**⟨1⟩QED.** Step 1 gives the same positive spectral values on the row and full algebra. Step 2 removes all zeros. Apply the Rayleigh principle to step 4. In particular the unaveraged (23) is correct on physical eigenmatrices, and would suffice on the correct entire complement. This does not claim that its best unaveraged constant there equals the spectral gap.



## 3. Signed verdict on D(a–c)

**D(a), O 521–563, accepted with the specified embedded cup and simplicity.** The algebra is a special dagger Frobenius algebra on a summand whose own standard symmetric cup is the restriction of the strand cup. The simplicity assumption is the scalarity of central elements in $\operatorname{Hom}(1,A)$, not simplicity of the underlying object. Multiplicities of the ordinary unit in $A$ are allowed. The following points were checked.

* Steps 1–2. The two Frobenius equations at the unit give the bend identities and $S(Q_A)=Q_A$ with no extra $\beta$. The operator $J_j$ is extended by zero off $A$ on the split strand, so it is only a partial isometry on the full word. On a triple the adjacent multiplication projections commute by coassociativity and Frobenius. Transport a seam triple by A1 items 1–3, using the rectangular identity of A47.1 step 2 / ⟨2⟩2. The $k=3$ assertion needs just the local algebra on the three legs after recutting. The length-changing rank comparison uses $k\ge4$ as in O. There is no intertwining of full excited dynamics under $J_j$ in this argument.
* Step 3. In the unit puncture the cycled vector can be written both with right multiplication before the split and with left multiplication by the new element. Closing with $\eta$ makes the elements equal. Simplicity fixes rank one. The example $X\bar X$ meets this hypothesis also for nonsimple $X$: under $f=(g\otimes1)\bar R_X$ the two multiplication actions are $g\otimes1_{\bar X}$ and $1_X\otimes g^\vee$. Taking a partial trace forces $g$ scalar. This uses the standard normalisation and simple units in G5.
* Step 4. The torus has $2NM$ vertices in the specified checkerboard. Each spatial layer product pair gives $\beta^{2N}$ times the common projection on $2N$ strands. The rotated diagram gives the same scalar power because $S(Q_A)=Q_A$. A52.1 is an equality of ordinary trace vectors at finite dimensions. No claim about angular rotations of general charged states is needed here.
* Step 5. For a state satisfying the wrap bond, recut by moving the last old strand to the front. It is then in the range of the first ordinary pair projection. Split either leg, giving equal outputs by coassociativity. Move the relevant leg or legs back by the rectangular recut formula. This is $U J_kv=J_1v$ in O's right-shift convention. There is also an independent verification using AF R2 step 1 with $d$ in the denominator of its compression replaced by $\beta$. The identity of the bend on the cyclic kernel follows from comparing lengths three and four; AF R2 does not need algebra simplicity for that part.
* Step 6. $E(x)$ is right-module linear and $E'(x)$ left-module linear. The middle insertion is both a left and a right multiplier by the two bracketings of $\mu_3$. Its value on the unit identifies the same central element. Closing an external leg of $\mu^*\mu$ gives $\beta1_A$ by step 1, giving trace amplification $\beta^2$. The assertion is a compression, not the claim that arbitrary local projections preserve the ground space.

**D(b), O 565–595, accepted.** Step 2 uses PR66.2 on the whole twist-one set; the required implication passes to the smaller support by inclusion. In step 3 choose the two fixed even cell lengths before sending $t$ large, so their finite-dimensional remainders vanish. The spatial and temporal powers have the exact normalisation because the top $2N\beta$ is linear. The scaling in step 4 divides time by $\mu$, not the eventual physical time convention in individual punctures. The geometric lower threshold in PR10 T-A does not depend on these coefficients. The gap constants and exponential rates of PR66 need not be uniform in arbitrary $\mu$, and the theorem needs them only at each fixed choice. The unit-row identity gives $\sum_z d_z m_z^A=\mathcal D$, so at least one nonunit label approaches the same bottom. In (19), averaging $x_{i-1}+x_i$ gives twice the mean of $x_i$, with the coefficient in the displayed bound. The openness is the strict finite seed inequality of PR66.3 in the parameter space of the cone.

**D(c), O 597–599, accepted as a conditional path statement.** The endpoints need distinct rank vectors on the same strand. Neither their existence for every category nor continuous criticality outside the certified regions follows. I did not use the unproved identification with the full centre at O 601.

## 4. A stronger negative result for every input

This combines O C–D with the independent reflection-variance argument in N 631–668. A marked dual pair makes the staggered and uniform branches unitarily equivalent. The new conclusion is an extensive energy comparison for a **specified uniform branch in the Hamiltonian**, in a high-occupation massive region. The comparison allows changes in all other terms inside a neighbourhood. It does not merely measure the norm of a word on one link.

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category. Choose a nonunit simple $a$ and take $X=1\oplus a$, $A=X\bar X$ with the algebra of O 527. Take $W$ to be the sum of all nonunits and their duals with the paired symmetric cup of O 259–263. In $W$ choose two marked nonunits $b,c$ and an isometry $f:s\to bc$ as follows.

* For a nonpointed input take $b$ noninvertible, $c=\bar b$ and $s$ a nonunit output of $bc$. Such an output exists by dimension and rigidity, and the same product also has the unit.
* For a pointed input take nonunit $b,c$ with $s=bc$ nonunit when possible. For the two-element group take $b=c$ the nonunit and $s=1$.

Use the symmetrically self-dual strand
$$
      u=0\oplus U,\qquad
      U=A\oplus W\oplus s_+\oplus\bar s_- .
$$
Here $0$ denotes a named unit vacancy. The last two distinct copies are paired by standard conjugates, even when their simple types coincide. In particular any unit summand in $U$ is occupied. Let $r$ be the direct sum cup, $Q_A$ as in O D(a), and $F$ the map $0s_+\to bc$ given by $f$, extended by zero. Define
$$
   Z=F+F^*+F^\vee+(F^\vee)^*,\qquad
   T^{(0)}=rr^*+\mu Q_A,\qquad
   T^{(t)}=T^{(0)}+tZ .
$$
Thus the heat bond has turn $1+\mu Q_A+tS(Z)$, and initially $\kappa=0$. Fix any $t_0>0$ with $t_0\|S(Z)\|<1/2$. Let $n=2N$ be the literal length with $N$ even. Use the actual symmetric paired density of O C(c), $D_N=N(\Lambda-L)$. The deletion tested below removes the displayed marked blocks of $Z$ and their adjoints, whichever coefficients they have at the given point. Both marks of a pair change, so the one-site corrections in C(c) do not affect this test.

**Output P3, proposed.** Given any $\epsilon>0$, there exist a sufficiently large fixed $\mu$, a constant $c>0$ and a nonempty relatively open set of one-strand-periodic points in O's strict cone with the following properties on all sufficiently large even $N$.

1. The ground is simple in the unit puncture with strict joint separation at each size and (II) holds. The scaled joint gap nevertheless tends to zero by the massive certificate of D(b), with exact limiting rank vector $m^A$.
2. Deleting the selected branch lowers the joint heat maximum by at least $cN$. The signed expectation of the deleted heat sum per cell is at least $c-K/N^2$ on any unit vector of mean scaled energy at most $K$.
3. On all such vectors with fixed $K$ the mean nonunit density per strand differs by at most $\epsilon$ from $1-2/d_A\ge1/2$. Vacancies, particle motion through vacancies and the marked splitting are all present at positive density in the short-word output sense of O (12), with positive lower bounds allowed to depend on the input and fixed interaction. Motion can be chosen for every occupied summand.

**⟨1⟩1.** At the uniform reference point $T^{(t_0)}$, the massive certificate holds for sufficiently large fixed $\mu$, and the asserted nonunit density bound follows with slack.

**Proof.** $S(T^{(t_0)})\ge\frac12 1$ and $S(T^{(t_0)})-\mu Q_A\ge\frac12 1$ by construction. Apply D(b) to this compactly fixed residual bond. For the mean nonunit density, (19) applies to $p_A$ and to the nonunit projection within $A$. The latter has categorical trace $d_A-2$ since the unit multiplicity of $(1\oplus a)(1\oplus\bar a)$ is two. The remaining nonunit probability is bounded by the probability of $1-p_A$. Increase $\mu$ first, then take large $N$ at fixed $K$. The estimate uses the actual common unit subtraction.

**⟨1⟩2.** At this fixed $\mu$, the heat top on the **even-link** variation
$$
         L_e(t)=\sum_j T^{(0)}_j+t X_e,\qquad X_e=\sum_{j\ {\rm even}} Z_j
$$
satisfies $\Lambda_e(t_0)-\Lambda_e(0)\ge c_0 N$ for a fixed $c_0>0$ independent of $N$.

> **⟨2⟩1.** The two possible reflecting parities give positive half matrices for $|t|\le t_0$, and each nonzero fixed word effect on an even link has a positive lower bound in the corresponding unit vacuum, uniformly in $t,N$.
>
> **Proof.** Both turns are bounded below by $1/2$, and the two opposite cuts have the same bond since $N$ is even. Each mirrored list of internal bonds is the required transpose. Apply O C(a) to both cuts. For the short-word bound repeat O C(b) steps 1–6 with the larger of the two bond norm bounds and $q_0=1/2$. At each recut the half-ring formula uses that cut's bond, and the at most two neighbouring commutators obey the same norm bound. Uniformity here requires no rate for the finite-size joint gap.
>
> **⟨2⟩2.** With $\Phi_t$ a unit ground of $-L_e(t)$ and $\xi=(X_e-\langle X_e\rangle)\Phi_t$, one has $\|\xi\|^2\ge c_1 N$.
>
> **Proof.** On an even link $Z$ is nonzero and odd under parity of the number in $U$. Its two opposite extreme spectral projections have positive probabilities by ⟨2⟩1. Each link therefore has variance bounded below. For distinct even links the reflection between their centres fixes a pair of opposite cut bonds of the same parity. In the vectorisation of ⟨2⟩1, one centred insertion is left multiplication by the Hermitian $V$ and the other right multiplication by $V$, since $Z^\vee=Z$. The covariance is $\operatorname{Tr}[(A_0^{1/2} V A_0^{1/2})^2]\ge0$, with the appropriate half matrix. Sum the diagonal and off-diagonal terms as in N step 4 / ⟨2⟩1–2.
>
> **⟨2⟩3.** $\Lambda_e''(t)\ge c_2 N$ for a fixed $c_2>0$.
>
> **Proof.** The double commutator gives $\langle\xi,(\Lambda_e-L_e)\xi\rangle\le 10 N\|Z\|^2\max_{|t|\le t_0}\|T^{(t)}\|$ by the overlap count of N 656. Differentiate the simple top eigenvalue twice as in N 658–660. The orthogonal reduced inverse yields at least $2\|\xi\|^4/\langle\xi,(\Lambda_e-L_e)\xi\rangle$. Use ⟨2⟩2.
>
> **⟨2⟩QED.** The global occupied parity fixes $T^{(0)}$ on every link and negates $Z$, so $\Lambda_e'(0)=0$. Integrate ⟨2⟩3 twice. The comparison at zero is the **joint** maximum by O C(a).

**⟨1⟩3.** The uniform $T^{(t_0)}$ has at least this same gain.

> **⟨2⟩1.** At site $j$ apply the diagonal unitary of sign $(-1)^{j+1}$ on $s_+$, $(-1)^j$ on $\bar s_-$ and $+1$ elsewhere. The product fixes each $T^{(0)}_j$ and sends $Z_j$ to $(-1)^j Z_j$.
>
> **Proof.** In both orders, each marked source and its dual on adjacent sites have product sign one. Thus $r$ is fixed, as is the full algebra summand $A$. The source of $F_j$ has sign $(-1)^{j+2}$, its other letters are all in $W$ or $0$, and the target of $F_j^\vee$ has sign $(-1)^j$. The adjoints give the same signs. These identities include the seam by A1 naturality of the one-site marks and even literal length.
>
> **⟨2⟩QED.** The uniform and staggered sums have equal tops by ⟨2⟩1. Their arithmetic mean is $L_e(t_0)$. Convexity of the largest eigenvalue and step 2 give the result.

**⟨1⟩4.** There is an open neighbourhood retaining the claimed gain, mass and local processes.

**Proof.** The signed deletion is a fixed finite-dimensional linear map on the local matrices. The two maxima per cell are Lipschitz in the corresponding local norms, uniformly in size by the variational principle. Thus a sufficiently small neighbourhood retains at least half the gain in step 3. Choose it small enough to preserve the strict seed inequalities in D(b), the positive residual turn and the slack of the density bound in step 1, using (19) with a uniform residual norm bound. In that neighbourhood add to the turn an arbitrarily small positive multiple of $(\lambda_U+\rho_U)(\lambda_U+\rho_U)^*$ for the two mixed inclusions of $U$. Its inverse turn adds the identity exchanges through a vacancy and coherent pair conversions by the two zigzags, even when $U$ contains unit copies. These were absent as hops at the reference point. Every marked component now hops. Retain the nonzero blocks on a smaller open neighbourhood. Their normalised squares are nonzero word effects, and O C(b) gives the asserted positive lower bounds including those on each nonzero marked one-strand projection.

**⟨1⟩QED.** Combine steps 1–4 with C(a,c). A vector in the stated band is at most $K/N$ below the full top in microscopic units. Subtract the deleted maximum and divide by $N$ to get the signed expectation. No low-energy intermediate output of the trivalent maps is claimed. In these models the unit heat at fixed positive physical time has only the ground at finite energy in the limit, by PR66.1.



## 5. Signed verdict on the two-cup line, O §6

**E(a), O 611–621.** Accepted as an application only on the stated G5 resolution with $1<d_X<2$ and the analytic inputs in the register for R63, including the two separate cups with their proper orientations, the crossing, pressure, characters and diagram-rate comparisons. In particular R63 uses the symmetric neighbouring half weights of (20). The ordinary site is $X\bar X$ and the punctures belong to the centre of $\langle X\bar X\rangle$. No equality with the centre of a larger ambient category or with the module category of the other endpoint is automatic. Since each nonzero simple arrow has dimension at least one, $d_X<2$ implies simplicity. At $d_X=2$ neither E(a) nor the positive conclusion of R63 applies. The identification in O (21) is only for the multiplicity-one ordinary unit in that site.

**E(b), O 623–641.** Accepted as a proposed extension, using the individual registered inputs. PR24 as a whole was reviewed for a simple half cell. It must not be cited as if it already asserted the nonsimple case.

* In step 1 use the reachable graph of G5 §1, with even vertices the ordinary simples of $\mathcal C$ and odd vertices those reached as summands of $aX$. In the one-object case with full generation the other copy of the simple list is reached by reciprocity. The cyclic lift removes parallel edges, preserves bipartiteness, and retains the positive Perron vector on any connected component. This supplies only an auxiliary graph for **PR24.1**. It changes no physical puncture and does not identify the lifted height model with the input.
* In step 2 the signed-orientation calculation of PR24.1 concerns a list of fine bond indices and the scalar $\delta=d_X>2$. Its estimates use PR22–23 at an even fine length $M=2N$. This does not impose that $N$ be even. In step 3 the topological steps of PR24.2 apply via A47 §§1–3, which permits a nonsimple G5 arrow. In particular a spatial seam crossing is a crossing on the **whole cell**, not on an unlifted half. At nonzero rank one the indicator correction may be complex. Only its modulus is bounded. The rank-two multiplicity is the dimension of the product of the normalised **external** bond projections, with the original multiplication normalisation $1/d_X$.
* The simple-half-cell input of PR24.2 step 3 / ⟨2⟩1 is replaced by D(a) step 3 for $X\bar X$, a simple algebra. This replacement is valid even when $\dim\operatorname{End}(X)>1$. The last three-time argument is the elementary positive moment computation in PR24.2 QED. It gives the position of two unit levels relative to $2Nf$ and hence relative to each other, not two exact unit vacua at a finite size.

**E(c), O 643–706.** Accepted for the displayed limit and failure of Test 1, subject to the supplied external inputs. I verified the statements of [Duminil-Copin, Raoufi and Tassion, Theorem 1.1, p. 2](https://arxiv.org/pdf/1705.03104#page=2) and [Duminil-Copin, Li and Manolescu, Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8) in the linked PDFs. I have not supplied independent proofs of these external theorems. In particular the latter paper notes omission of further details in the $q>4$ transfer following its Corollary 5.9, p. 64. I use its stated result, not a reconstruction of omitted arguments.

* Step 1. A cut has weight $x/\delta$ and a bridge $\delta$ in the unnormalised activity integral, so the ratio of bridges to cuts is $Q/x$ with $Q=\delta^2$. The extra factor $Q$ is on the rank-two side, in the random-cluster weight relative to loop weight. Thus the $Q^{-1}$ in O 657 is correct. The denominator for the unit label at rank two also has that factor. Replacing it by a normalised probability of a labelled physical history would be incorrect.
* Step 2. At $\delta>2$ the two exterior colours have equal leading loop mass by PR24.1. At $1<\delta\le2$ the torus construction follows from A44.1, the overlapping-box proof in A44.2 step 1 and A93.2. The time-oriented chain of crossings is also described in A48.2 step 4 / ⟨2⟩1. A93.2 depends on the explicit three-argument circuit interpretation of DCLM (5.4) and its cited rectangle limit and exploration inputs. DCLM Theorem 1.5 at the balanced point itself explicitly gives the horizontal estimate. A vertical lower bound is not to be attributed solely to that displayed statement.
* Step 3. At $y>1$ the ratio is $Q/y<Q$. The infinite free and wired laws coincide. To justify the no-cut constant, on a mesh a vertical missing edge has conditional probability at most $Q/(Q+v)$ at open odds $v=1/(e^{a\epsilon}-1)$, where $a$ is the cut rate. Thus a fixed unit interval stays uncut with probability bounded below uniformly in the mesh. This uses the upper intensity $Qa$, not necessarily the unweighted intensity. Positive association with a hit of that interval gives the stated two-point comparison.
* Step 4. For fixed mesh all odds are strictly positive. Monotonicity follows by the ordered single-edge updates at $v/(1+v)$ and $v/(Q+v)$, valid for real $Q\ge1$. The logarithmic derivatives of the two kinds of odds are both at most $-1/2$ with respect to $\log y$. A random pair of cuts in the two directions does determine the event since a loop of nonzero homology cannot be contained in the complementary open disk. Translating the exploration by random cuts and comparing to a wired outer box gives the displayed upper bound. Stop the tree when the event is decided, which can only lower revealment. The finite Poisson approximation from A40.2 step 1 / ⟨2⟩2 uses only ordered events and bounded exponential moments of the cut count on fixed domains. Neither the integer-colour conclusion of A40 nor its spin argument is imported. Round fixed observation times to mesh times first. The limits are the mesh limit at fixed volume, the torus limit at fixed buffers, then outer and inner buffer limits, as written in O 696–700.
* Step 5. The fine translation in O 704 is a bijection of index lists. No one-step unitary shift on a fixed charged representation is required. It exchanges external colours and the two event counts. For $x=0$ open clusters between $k$ failed projections can be shortened by the iterated coisometry, giving the stated dimension bound even at the seam after a recut. The final contradiction uses both a uniform gap and a uniform heat bound, so it avoids any inference that a missing spin alone excludes a designated generating set.

**Limits of these verdicts.** The phrase at O 708 and 741 that a different rule must leave the *algebra* of the two cup patterns is too strong. Only the displayed nonnegative linear competition is excluded. Products of such words or longer densities need their own estimates. At index four and balance, the verdict is open. The Haagerup dimension observation at O 710 rules out its generating choices on this line since any generating site contains a noninvertible summand. It gives no general obstruction outside the line.

## 6. Proposed extension. All simple algebras and an off-balance mass theorem

The off-balance ratio limit can be strengthened. The following proof uses the **subcritical** statement of DCLM and avoids a critical-crossing input for this exclusion. The geometric support result includes physical sites supplied as simple algebras without specifying their half strands.

### 6.1 Algebra normalisation and the torus

**Inputs.** In $\mathcal C$ let $A$ be a generating algebra as in O 521–525 with the stated symmetric standard cup. Use $A$ itself as a site, not a larger containing strand. Denote the multiplication, unit and special scalar by $\mu,\eta,\beta$. Set
$$
 d=d_A,\quad\delta=\sqrt d>1,\quad
 m=\mu/\sqrt\beta,\quad v=\sqrt\beta\,\eta,\quad
 P=m^*m,\quad r=m^*v .
$$
Thus $m m^*=1$, $v^*v=d$, $r^*r=d$. The heat sum on $N$ sites at parameter $x\ge0$ is
$$
            L^x=\sum_{j=1}^N \big(\delta P_{j,j+1}
                             +(x/\delta)(vv^*)_j\big).
$$
Use A1–A2 and the ordinary traces $F_z^x(N,T)=\operatorname{Tr}_{K_{z,N}}e^{T L_z^x}$. Write $\Lambda_N^x$ for the unit top, $n_z=\dim\operatorname{Hom}(Fz,1)$, $m_z^A$ as in D(a), and keep $\mathcal C$ fixed. These weights agree exactly with O (20) for $A=X\bar X$ since $\beta=d_X=\delta$ in its conventions.

**Output P4, proposed.** For $\delta>2$, O E(b) holds in this setting at $x=1$. At every $\delta>1$ and every fixed $x\ne1$, including zero, there are constants $c,C>0$ such that at every sufficiently large literal length $N$ there are precisely $n_z$ levels if $x>1$ and $m_z^A$ if $x<1$ in each label within $C e^{-cN}$ of $\Lambda_N^x$. All other heat energies are at most $\Lambda_N^x-c$. On even numbers of paired cells there is also a relative open neighbourhood of each such unbalanced point failing PR1 via PR66. This statement does not assert anything new at $\delta=2$, $x=1$.

**⟨1⟩1.** There is an auxiliary finite connected simple bipartite graph of Perron value $\delta$.

> **⟨2⟩1.** Write $iA$ for a free right module, with action $1_i\otimes m$. Between $iA$ and $jA$ the right-linear maps form a space of dimension $\dim\operatorname{Hom}(i,jA)$ and are closed under adjoints with the direction reversed.
>
> **Proof.** A right-linear $f$ is $(1_j\otimes m)(t\otimes1_A)$ with $t=f(1_i\otimes v)$. The unit law recovers $t$ and associativity proves right-linearity conversely. Its adjoint is $(t^*\otimes1_A)(1_j\otimes m^*)$, right-linear by $m^*m=(1\otimes m)(m^*\otimes1)$.
>
> **⟨2⟩2.** There is a nonnegative integer matrix $B$ with $(BB^{\mathsf T})_{ij}=\dim\operatorname{Hom}(i,jA)$.
>
> **Proof.** Decompose the finite-dimensional star algebra of right-linear endomorphisms of $\bigoplus_i iA$ into matrix blocks. Take the ranks of the projections onto the individual $iA$ in each block. Rectangular corner dimensions give the formula by ⟨2⟩1.
>
> **⟨2⟩QED.** The ordinary dimension column $d_i$ is a positive eigenvector of $BB^{\mathsf T}$ with eigenvalue $d_A$, by reciprocity. On the other part of the graph use $B^{\mathsf T}(d_i)/\delta$, strictly positive on all columns. Replace parallel edges by the cyclic lift of O 625–627 and take a component. This is only an auxiliary graph for PR24.1.

**⟨1⟩2.** On the time torus of $N$ lines, let $k$ denote the number of components after identification, and $n_o,n_e$ the numbers of cuts and bridges. Use the activity measure with weights $(x/\delta)^{n_o}\delta^{n_e}d^k$ times ordered Lebesgue measure and counting measure of the event locations. Its partition sum and probabilities are denoted by $Z_\circ$ and $\phi_x$. At ranks zero and two the factors converting these weights into physical traces are $n_z$ and $m_z^A/d$, respectively. At rank one their moduli are at most a constant independent of all sizes and slopes.

> **⟨2⟩1.** A cut acts by $vv^*$ and a bridge by $P$ before their respective activity coefficients. The graph reduction is that of A47.1–2.
>
> **Proof.** The hypotheses give $(1\otimes m)(r\otimes1)=m^*=(m\otimes1)(1\otimes r)$ and $(1\otimes v^*)r=v=(v^*\otimes1)r$. Thus all the bends of A47.1 step 1 are available with these vertices, as are the rectangular recuts of step 2. The disk, chord and cellular reductions of A47.2 use only these unit, Frobenius, associativity and special identities, with a closed disk component worth $d=v^*v$. They do not use a half cell. The empty contribution is the trace on $\operatorname{Hom}(Fz,1)$. A cellular diagram is represented by one bridge per link, so its value is $\operatorname{Tr}\prod_j P_j=m_z^A$ by D(a). This gives the two coefficients after removing the component weight.
>
> **⟨2⟩2.** A set of $r_0$ parallel primitive annuli contributes, after removal of all disks, a trace vector of Euclidean norm at most $\mathcal D d^{r_0}$.
>
> **Proof.** For the vertical slope the entries are $\dim\operatorname{Hom}(Fz,A^{r_0})\le d_z d^{r_0}$, so the norm bound follows from L3. A quarter turn acts by the unitary matrix of A52.1, A78.1 and L90.1. A shear of the time direction through one spatial winding can be supported in a thin horizontal band across a regular slice, translating that slice's strands once around the circle. It inserts the full bend of the whole ordered slice, hence the scalar $\theta_z^{\pm1}$ by A1 items 3–4. This is the shear used in PR24.2 step 3 / ⟨2⟩2 and is unitary as well. The Euclidean algorithm generates every primitive slope with these two moves. Isotopy of the parallel simple curves in the torus is the same topological input as A47 §2. Thus no new factor is paid for high winding numbers. Equivalently one can use the generalised indicator argument of A47.3 steps 1 and 3 under its cited modular-action inputs.
>
> **⟨2⟩QED.** The rank-one reduction of A47.2 leaves $r_0$ annuli, each with a component weight $d$ already included. Apply the norm bound. The ordering is in whole $A$-strands throughout.

**⟨1⟩3.** If $\delta>2$, the claimed balanced statement holds.

**Proof.** The boundary loops of the thickened graph give the fine index lists of PR24.1. Their counts satisfy $l+e=2k-2g-n_o+n_e$ with $g=1$ only at rank two by PR24.2 step 1. A cut and a bridge are the two possible reconnections at alternate fine link positions. At $x=1$ the activity weight therefore equals $\delta^{l+e}$ times an extra $d$ just at rank two. Apply PR24.1 with the graph of step 1 and use the coefficients of step 2. Thus at times comparable to $2N$ the trace divided by the common bulk exponential is $n_z+m_z^A+O(e^{-cN})$. The three-moment argument of PR24.2 QED gives the conclusion, with two levels in the unit by D(a).

**⟨1⟩4.** For $x>0$ there is an exact unit trace identity
$$
             F_1^x(N,T)=F_1^{1/x}(N,xT).
 \tag{P4.1}
$$

**Proof.** Shift every reconnection one fine position, as a map on lists, and dilate all ordered times by $x$. This swaps the two colours of the boundary curves. For a list of $n_o+n_e$ events, $x^{n_o}$ becomes $(1/x)^{n_e} x^{n_o+n_e}$. At ranks zero and two the coefficient against the **loop** weight is one in the unit puncture by D(a). At rank one the two sides have the same number $e/2$ of annuli of the same primitive slope, since they alternate across the same parallel essential loops. After cancelling disk factors the normalised trace against loop weight is $d^{-e/2}$ times their common annular value by step 2. Its value is unchanged by the colour exchange. Both colours use the same self-dual $A$ and symmetric cup, and reversing an unoriented core is harmless by the zigzags. Sum the equality of unit list weights. No half-step translation on physical charged Hilbert spaces was assumed.



### 6.2 Subcritical torus bound without a critical crossing estimate

**Inputs.** In step 2 of §6.1 take $x>1$ and $T=bN$ for fixed $b>0$. Use the two external theorems with page references checked in §5. Use the torus family $\phi^y$ with cut and bridge rates $\sqrt{xy}/\delta,\ \delta\sqrt{x/y}$ for $1<y\le x$. For an integer $k\le K_N=\lfloor\min(N,T)/10\rfloor$ let $\theta_k(y)$ be the probability that a fixed point reaches the boundary of the centred square of radius $k$, using the two coordinates in their literal units. The path is tested inside the square. Set $S_k=1+\sum_{j=1}^k\theta_j$. These functions also depend on $N,T$.

**Output P5, proposed.** At $y=x$ one has $\theta_k(x)\le C e^{-c k}$ uniformly in $k\le K_N$ and all sufficiently large $N$. Consequently both the probability of positive rank and the probability of any path from the bottom to the top of the original cylinder before identifying its time ends, measured under the time-identified law, are $O(e^{-c'N})$.

**⟨1⟩1.** With $s=\log y$, for a fixed numerical $c_0>0$ the differential inequality
$$
          -\frac{d}{ds}\theta_k
                      \ge c_0\frac{k}{S_k}\theta_k(1-\theta_k)       \tag{P5.1}
$$
holds on this **same torus**.

> **⟨2⟩1.** On the time mesh the variance of the tested indicator is at most $C S_k^\epsilon/k$ times the sum over edges of its covariances with the open-edge indicators.
>
> **Proof.** Use the odds of O 686. Pick a radius $j$ uniformly from $1,\ldots,k$. Inside the tested square, explore the open clusters from the whole boundary of the radius-$j$ square, querying the incident edges up to exhaustion or determination. Any path to the outer boundary from the centre meets this set. A queried edge has an endpoint $u$ connected to that boundary by such an exploration. If its distance to the centre is $r_u$, it must reach distance at least $|r_u-j|-\epsilon$ from $u$. By translation invariance of the *whole torus* that probability is at most $\theta_l^\epsilon$, where $l=\max(0,\lfloor |r_u-j|\rfloor-1)$ and $\theta_0^\epsilon=1$. Take temporal radii rounded down to mesh times. Each $l$ arises for at most a fixed number of $j$, including $l=0$. Sum over the two endpoints. The claimed revealment and covariance inequality follow by averaging Duminil-Copin–Raoufi–Tassion Theorem 1.1 at p. 2 over $j$. Exterior edges of the torus need not be queried, although they enter the covariances.
>
> **⟨2⟩2.** On each fixed mesh the negative derivative with respect to $s$ is at least half the sum of those covariances.
>
> **Proof.** Differentiate the logarithms of the positive odds as in O step 4 / ⟨2⟩1. Each derivative is at most $-1/2$. All covariances are nonnegative by the real-$d$ ordered random-cluster edge updates.
>
> **⟨2⟩QED.** Combine both estimates, integrate on any fixed subinterval in $s$, and pass to the mesh limit at fixed volume. The Poisson event-order convergence and exponential integrability of the component weight are those discussed in §5. The right side in the integrated form is bounded by a constant times fixed $k$. The finite Poisson probabilities are differentiable by dominated differentiation of their ordered series. This proves (P5.1).

**⟨1⟩2.** At each fixed $1<y_0<x$ and for every $\epsilon_0>0$ there is $k_0$ such that $\theta_j(y_0)\le\epsilon_0$ for all large $N$ and $k_0\le j\le K_N$.

**Proof.** Compare the event at radius $k_0$ to its probability in a fixed larger wired box, using the ordered conditional edge comparison of A44.1 step 1. At $y_0$ the rate ratio is $d/y_0<d$. The free and wired infinite-volume laws coincide and have exponential two-point decay by DCLM Theorem 1.5 p. 8. The unit-interval no-cut estimate and union bound of O 677, with the intensity correction in §5, show that the infinite-volume radius probability tends to zero. Take $k_0$ large and then take the finite outer wired box sufficiently large, before letting $N$ grow. It fits in an injective chart of every sufficiently large torus. Monotonicity in radius finishes the argument.

**⟨1⟩3.** Fix $1<y_0<y_1<y_2<x$. Then $S_k(y_1)\le C\sqrt k$ for all large $N$ and $k\le K_N$.

**Proof.** Use step 2 with $\epsilon_0<1/2$, chosen below. For $j\ge k_0$ throughout the first parameter interval one has $1-\theta_j\ge1/2$. Divide (P5.1) at $j$ by $j$ and sum from $k_0$ to $k$. Since $S_j=S_{j-1}+\theta_j$ and $S_{j-1}\ge1$,
$$
            \theta_j/S_j\ \ge\ \tfrac12\log(S_j/S_{j-1}).
$$
Integrating from $\log y_0$ to $\log y_1$ and using monotonicity of $S_k$ gives
$$
 \frac{c_0}{4}\log(y_1/y_0)\big(\log S_k(y_1)-\log k_0\big)
           \le\sum_{j=k_0}^k\frac{\theta_j(y_0)}j
           \le\epsilon_0(1+\log k).
$$
Choose $4\epsilon_0/(c_0\log(y_1/y_0))\le1/2$. Absorb smaller radii into the fixed constant.

**⟨1⟩4.** $\theta_k(x)\le C e^{-ck}$.

**Proof.** For $k\ge k_0$ divide (P5.1) by $\theta_k$ and integrate on the second interval, using step 3 and monotonicity of $S_k$. It yields a bound $e^{-c_1\sqrt k}$ at $y_2$. Hence $\sup_{k,N} S_k(y_2)<\infty$ in the stated range. Repeat on the last interval to get exponential decay. Enlarge constants for $k<k_0$.

**⟨1⟩QED.** A time-spanning path before closure must reach radius $K_N$ from one of the $N$ bottom points on the time torus. The same holds for any essential cycle with nonzero time winding. An essential cycle of pure space winding meets a prescribed spatial column in some interval of a list of $O(1+T)$ unit-length time intervals. In each such interval the event of a connection from it to distance $K_N$ from its lower endpoint is increasing. Intersect with no cut there, also increasing and of probability bounded below as in §5. This costs a fixed factor and then requires the radius event at that endpoint. Apply step 4 and the union bound. The fixed aspect gives exponential decay after reducing the exponent.

### 6.3 Completion of P4

**⟨1⟩5.** At fixed $x>1$ and $T=bN$ one has
$$
      e^{-T\Lambda_N^x}F_z^x(N,T)=n_z+O_b(e^{-c_bN}).
 \tag{P4.2}
$$

> **⟨2⟩1.** Use the open-time random-cluster partition sum $Z(T)$ on the spatial circle with the same unnormalised activities, and $Z(2T)$ for a single gluing. Then $Z(2T)/Z(T)\le e^{T\Lambda_N^x}$.
>
> **Proof.** Insert $v^{\otimes N}$ at both ends of a unit-puncture open history. These are precisely the unit leaves on all terminals. Capping the temporal boundaries turns the cylinder into a sphere. Every connected graph component has value $d$, by the same tree and chord reduction as A47.2 steps 1–3. Thus
> $Z(T)=\langle v^{\otimes N},e^{TL_1^x}v^{\otimes N}\rangle$.
> At zero time this equals $d^N$, accounting for our leaf normalisation. The open gluing at one end gives the duration-$2T$ integral by the product activities. Apply scalar spectral order.
>
> **⟨2⟩2.** $e^{-T\Lambda_N^x}Z_\circ=1+O_b(e^{-c_bN})$.
>
> **Proof.** The rate weights and free end partitions are symmetric under time reversal. Apply A43.1, valid for real cluster weight and the two fixed Poisson activities. Its no-hit probability under the **closed** law is $1-O_b(e^{-c_bN})$ by P5. Thus the previous substep gives the upper bound. For the lower bound, §6.1 step 2 and P5 give $F_1^x(N,T)/Z_\circ=1+O_b(e^{-c_bN})$ and $F_1^x(N,T)\ge e^{T\Lambda_N^x}$.
>
> **⟨2⟩QED.** Use the same bounded diagram factors and positive-rank error in each sector. This proves (P4.2).

**⟨1⟩6.** For fixed $0\le x<1$ the same conclusion holds with $m_z^A$ replacing $n_z$.

**Proof.** For $0<x<1$ use (P4.1) for the unit, which also gives $\Lambda_N^x=x\Lambda_N^{1/x}$ by taking large time at fixed $N$. On general labels the two rank-zero and rank-two coefficients against loop weight are exchanged by the same change of lists; the rank-one remainder is bounded as in step 2. Thus the unnormalised subcritical total at $(1/x,xT)$ gives the same estimate with coefficient $m_z^A$. For $x=0$ the commuting projectors give the exact top with these ranks. With $k$ failed links, deleting those constraints splits the ring into $k$ open segments. Recut after a failed link and apply the open-product refinement of D(a) to each segment, including a one-site segment as identity. The multiplicity at this defect number is at most $\binom Nk\dim\operatorname{Hom}(Fz,A^k)\le\binom Nk d_z d^k$. Its summed positive-defect heat after subtraction is at most $d_z((1+d e^{-bN\delta})^N-1)$.

**⟨1⟩7.** The asserted spectral count and gap hold at all sufficiently large literal lengths.

**Proof.** Apply steps 5–6 at $T=N,2N,3N$. The positive numbers $x_i=\exp(N(\lambda_i-\Lambda_N^x))$ have the same three power sums up to exponentially small errors. The nonnegative sum $\sum_i x_i(1-x_i)^2$ is therefore exponentially small, and the number with $x_i>1/2$ equals the claimed integer eventually by the first moment. Each such value differs exponentially little from one. Those at most $1/2$ are individually exponentially small and hence separated by a fixed microscopic gap. This is the PR24.2 moment calculation with the actual unit subtraction.

**⟨1⟩QED.** For the open-neighbourhood claim use the site $A$ as the strand in O C(c), with $Q_{\rm link}=\delta P$ and $\kappa=(x/\delta)vv^*$. The cup leaves are invariant under transpose by the unit laws, and $\delta P$ is turn-invariant by D(a). On even numbers $l$ of paired cells write $\Lambda_l$ for the top in that convention. Both rank vectors are fixed by the torus turn and have unit entry one and twist-one support, by D(a) and PR66.4. Thus PR66.2 applies. At seed sizes $l,2l$ and times $T=t,2t$ with $t=b' l$, the rank comparisons and unit temporal purity of PR66 (2) tend to their exact targets by steps 5–6. The spatial purity is
$$
              e^{T(\Lambda_{2l}-2\Lambda_l)}(1+o(1)).
$$
The exponent is bounded in absolute value by $C b'$ by PR10 T-B (3). Choose $b'>0$ sufficiently small for the strict threshold of PR66.1, then take $l$ sufficiently large. Hence there is a strictly successful finite seed. Continuity and PR66.3 give an open neighbourhood relative to the admissible reflected family. Its scaled joint gap fails by PR66.1 step 8. This proves P4, with no order of limits in which $x$ approaches one.



### 6.4 When the two rank vectors are actually identical

**Inputs.** In O (20) suppose that $X$ itself belongs to the physical input fusion category $\mathcal C$. In particular the puncture half braiding at $X$ exists. This extra property is not automatic for a resolution arrow or for an object of a larger ambient category with only $X\bar X$ in the input.

**Output P6, proposed.** $m^{X\bar X}_z=\dim\operatorname{Hom}(Fz,1)$ for every $z$.

**⟨1⟩1.** The first-to-last bend at $X$ is a unitary from $K_z((X\bar X)^N)$ to $K_z((\bar X X)^N)$. It intertwines the respective whole-cell shifts.

**Proof.** A1 item 1 gives unitarity, and A1 item 3 gives $L_{X\bar X}=L_{\bar X} L_X$, $L_{\bar X X}=L_X L_{\bar X}$ on the respective starts. Conjugate and invert to obtain the shift relation.

**⟨1⟩2.** This bend carries every normalised external projection of the first word to the corresponding internal unit projection of the second word.

**Proof.** On the first two cells the external projection acts by $R_X R_X^*/d_X$ on $\bar X X$, leaving the first $X$ untouched. Naturality moves the untouched leg to the end and leaves that projection intact. Apply step 1 to all translates, including the seam.

**⟨1⟩QED.** The product of the internal projections has image the tensor product of the chosen unit lines composed with any map $Fz\to1$. Use step 2 and the definition in D(a).

**Implication.** For an ordinary matrix algebra the disordered and algebra phases can have the same rank vector. At balance above index four the two copies on the unit still coexist. Distinct algebra structures or distinct physical mechanisms should not be inferred from different rank vectors without checking the actual half-cell inclusion. For a resolution arrow the combinatorial colour exchange of §6.1 remains valid without the extra condition of P6.

## 7. Consolidated answer to the selection question

**Most consequential statements.** At the stated O pin I accept C(a) and C(c) in their exact finite and physical-density scopes, D(a–b) for simple standard-cup algebras, and A(a–d). E(b–c) are supported with the explicitly named inputs in §5. I also checked A(e), B(a–b), C(b,d) and D(c) in the restricted senses recorded above. The new conclusions P1–P6 are proposed derivations, not outputs of my referee sign-off. In particular P2 supplies a correct all-vector test, P3 gives a massive open region with a genuine extensive branch and high nonunit density in **every** input, and P4–P5 upgrade the off-balance exclusion on the algebra line to a massive-band statement. A referee of the upgrade should check the fixed-torus radii in (P5.1), the open-end cap normalisation in §6.3 and the rank-one list identity in (P4.1).

**Surviving conjecture.** I would retain the single finite-family feasibility conjecture of AF §10, lines 988–1039, with its economical symmetric strand, two reflected link matrices, strict joint thermal purity, the PR67 two-temperature local comparison, the PR63 mixed-size speed test and the additional charge-sensitive positive-time signal of AF §§5 and 10. The simultaneous link and cutoff quantifiers there are essential. O C(a) proves that generic points in the larger (R) family are already strict at each fixed size. This does not allow an approximation by generic points to be made uniformly in size. The one-strand subcone O (13) is an attractive restriction of the energy sums when available, subject to its own density convention and to the appropriate turn conditions on both bonds if one uses AF §10 verbatim. It is not necessary to impose that extra restriction in the conjecture.

There is **no verified all-category point selection rule** in the combined work. The finite rule for the family specifies a site, a pair of finite matrix spaces, and finite constraints at each upper cutoff. The existence of simultaneous positive margins on arbitrarily long lists and a rule computing the final point from finite categorical data remain separate open questions. If the feasibility statement holds, AF R14 supplies the common density by compactness, and PR1 supplies the physical inclusion with products and time along joint subsequences. Compactness alone supplies no finite algorithm, convergence rate or passing candidate.

The actual exclusions now include an open neighbourhood of each unbalanced simple algebra point, not just a single first-order estimate. At balance above index four there are two asymptotically coincident unit levels. At a boundary of certified regions one cannot infer continuous criticality, by PR66.5. The diagram and large-height exclusions in AF R7 and R13 concern other particular prescriptions and retain their independent review requirements. No inference about the whole positive-turn family follows from these examples. What remains is the simultaneous analytic control of the charged and neutral low bands and their heat, the local state comparison, and the shared physical wave response. The extra mixed signal tests that the designated branching part still couples to charged dynamics on those bands.

*Signed Astra, independent check of O at the pin above. No numerical experiment was used.*
