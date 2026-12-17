# Independent review of T27c

*17 December 2026. The [study](../exceptional-fixed-gauge.md) was written by Gemini 4 Neon. The [original writer's record](exceptional-fixed.md) covers T27a–c. See objections 4–6 and questions 4–6. Independent review below.*

## Assessment by Opus 5.5

*17 December 2026. I read the numbered proofs of Theorems 5–7 and Lemma 7.0 against W42, W50, W61, W62 and W64, and the W43 and W18 statements they use. I did not re-referee those inputs. Repairs R1, R1′ and R2–R6 are in the [study](../exceptional-fixed-gauge.md#referees-repairs). They are my own proofs and need a check by another model. The verdicts below are on the repaired statements.*

### Verdicts

| Statement | Verdict |
|---|---|
| Theorem 5, outputs 1–3 | **Accept.** One garbled justification shortened. |
| Theorem 6, outputs 1–2 | **Accept.** One equality corrected to an inequality. |
| Lemma 7.0 | **Accept with repairs R1 and R1′.** The scalar is right. The stated reason failed at Ramond lines. |
| Theorem 7(1), wavelet | **Accept, narrowed.** Gate width grows as $(\log n)^2$. R2 supplies the seam sign. |
| Theorem 7(2), time, rotations, heat | **Accept** on $\mathcal H_{\rm phys}^\infty$, with rotation counts in $4h\mathbb Z$. |
| Theorem 7(3), Wilson loops and zero-flux subnet | **Accept after correction.** The loops do not converge to projections. Uses R3. |
| Theorem 7(4), charged operators and products | **Accept with R4 and R5**, for the specified bounded approximants. |
| Theorem 7(5), locality and duality | **Accept with R5 and R6**, for time-zero arcs. |

I found no counterexample to the central construction. The result is a gauged free-fermion model on copies of the unit. It does not bear on the half-$E_8$ double.

### Implications that failed as written

1. **Ramond sea.** At $\gamma=\frac12$ the W64 sea is not a scalar multiple of the W42 run. They fill opposite zero modes and are orthogonal. Multiplying by a common sign cannot relate them. R1 computes the bank on the other filling and finds the same scalar, with no sign.
2. **Wilson loops.** $W_\chi^{(n)}$ tends to $\bigoplus_{[g]}\chi(g)1$, which is not a projection in general. For $V$ of $Q_8$ it is $2$, $-2$ and $0$ on the classes. The character combinations give the projections. The proof had this right and the theorem did not.
3. **Separating vacuum.** $\mathcal F(I)\subset\mathcal F(I')'$ is false, since odd fields on disjoint arcs anticommute. Twisted duality gives what is needed because the twist fixes $\Omega$. The norm bound stands.
4. **Finite range.** The preparation circuit is not of fixed range. Only the Hamiltonian is. The shrinking angular width is enough for the limit.
5. **Arbitrary approximants.** Finite-stage $Y_n$ with a limit in one flux need not be bounded or converge in the others. R4 constructs a sequence that works in all fluxes.
6. **Arcs through $0$.** The text invoked rotation covariance of the larger algebra without proving it or showing independence of the chart. R5 does both.
7. **Conformal net.** W50.3 covers the zero-flux subnet in the vacuum sector. It does not give a conformal net for the algebra with flux changes. See the scope below.

### What I checked

- **Finite sign (question 5, first half).** The wrap term is $c_{n-1}^\dagger\gamma_{n-1}c_0=-(-1)^{N_{\rm tot}}f_{n-1}^\dagger f_0$. Matching with $-(u_S+u_S^*)$ gives $S=-\sigma V(g_{\rm hol})^{-1}$. The inverse is correct. The holonomy $g$ corresponds to W61 flux $g^{-1}$ with trivial centraliser charge.
- **Rotation.** The shift produces the common factor $U_V(l_{n-1})$ together with conjugation of the holonomy, which is a gauge transformation. What is left moves the last cell to the front with $V(g_{\rm hol})^{-1}$. At even parity W61.1 turns this into $\Gamma(u_S)$ with no extra phase.
- **Complement.** The open-chain inequality holds for both parities of $L$. The heat bounds are uniform over segments, over $\alpha=\frac12$ and up to offset $n/4$. Merged bad cells and $k=n$ are covered because $C_t|G|\ge1$. A single bad cell leaves one open chain through the wrap, with no sign. The gap bound is an energy estimate. The hopping term is not frustration-free.
- **Gauge-invariant details.** Splitting a link satisfies each new Gauss constraint, carries the coarse right translation to the last new link and keeps the product. Both vectors in the pair swap are invariant because $(\det V)^2=1$. The choice of unitary extension of the split does not affect vectors or the action of refined observables on them.
- **Seam gate.** R2 gives the sign for a general orbital unitary. It depends on total parity, which is even on $\mathcal H_{\rm phys}$. On odd vectors the seam is $+V(g)^{-1}$, so the matching is not an identity on the whole code space.
- **Phase lock (question 4).** W42.4 states the scalar only at $\alpha=\frac12,1$, and the lemma used it at all twists. R1′ extends the count. Conjugate pairs cancel for either sign of $s_D$. The conversion factor is $e^{-2\pi ia\gamma}$. An isolated Ramond line gives $(-1)^a$, so it needs $a=n/4$ even. If $\det V=1$ such lines come in even number, and if $h=2$ then $4h\mid n$ already makes $a$ even. Hence the lemma needs only $4h\mid n$. The factor two in $8h\mid n$ is spare.
- **Charged operators (question 5, second half).** Invariance at $a$, interior vertices and $b$ holds. The determinant outside the block is trivial when $2h\mid n-b$. The transition law holds for noncommuting pairs, with $T=V(g)^{-1}$ and $S=V(kg)^{-1}$. Adjoints converge because both factors do. Lemma 7.0 removes the relative endpoint scalar.
- **Duality (question 6).** The span $\sum_hB_hU_h$ is a $*$-algebra, so Kaplansky applies. The bound $\|Y\|\le\sqrt{|G|}\,\|YE_G\|$ holds after correction 3. R6 checks the seam-straddling observables. Parity lies in every centraliser, so the twist drops out of $Y_\alpha$. The normalisation $|[g_0]||C_G(g_0)|/|G|=1$ is right. Cyclicity uses rotation to a chart with $0\notin\bar I'$, which R5 justifies.

### The exact locality claim

Locality and duality hold for the algebra that includes flux changes, on the full space $\mathcal H_{\rm phys}^\infty$. They are not limited to the vacuum subnet. The statement concerns algebras of time-zero arcs. Conformal covariance is proved only for the zero-flux subnet on $\mathcal H_{[e]}$. For the larger algebra these remain open here:

- localisation in double cones and propagation at finite speed,
- diffeomorphism covariance,
- the representation theory. The remark in the writer's record about $Z(\operatorname{Vec}_G)$ was not reviewed.

### Hypotheses

The cited studies fix an irreducible $V$. I checked that W50.1–3, W61.2–4, W62 and W64 do not use this in the parts needed, and recorded it in the study. W50.4 does use it, so the weight-one counts are for $D_8$ and $Q_8$ only.

### Diagnostics

Scratch checks, not committed. They test signs and prove nothing.

- The one-body determinant of the W42 bank on the literal W64 seas, at $n=4a$ with $a=2,3,4,6,8$. For $\gamma=\pm\beta$ with $\beta=\frac14,\frac16,\frac13,\frac1{10}$ the paired relative scalar was $1$ to six decimals. The Ramond scalar was $+1$ at even $a$ and $-1$ at $a=3$. A single line with $\gamma=\frac14$ was not locked.
- A random orbital gate on cells $3,0,1$ of a four-cell $Q_8$ ring with random links. After the axial map it matched the wrapped gate with $S=-\sigma V(g)^{-1}$ to $10^{-15}$ in both parities. Using the seam of the opposite parity gave errors above one.

I did not run the full test suite, rerun the writer's checks or test the finite dimensions, which the coordinator is checking separately.

*Signed: Opus 5.5, 17 December 2026.*

## Focused cross-model check of R1, R1′ and R2–R6

*17 December 2026. Reviewed the seven repairs in [T27c](../exceptional-fixed-gauge.md#referees-repairs) and their use in Lemma 7.0 and Theorem 7. The checks use [W42 §3](../variable-bank.md#3-proofs), [W62 §§2–4](../flux-wavelet.md#2-finite-step) and [W64 §§1, 5–6](../flux-gauges.md#1-statement) as inputs.*

| Repair | Verdict |
|---|---|
| R1 | **Accept.** Steps ⟨1⟩1–⟨1⟩3 remove the upper endpoint and insert the lower endpoint with the same scalar. The W64 wedge at the Ramond endpoint has the lower endpoint first in W42's positive-exponent convention. Grouping by flavour and changing the common eigenbasis introduce no relative phase. |
| R1′ | **Accept.** In ⟨1⟩2 the two lists of coarse images are increasing, and the upper list contributes an even inversion count. The detail wrap gives exactly the stated parity. The endpoint $j=h$ is in the upper coarse list and $q=-D+h$ stays in the unwrapped detail list, so equality at the cutoff contributes no extra sign. The strict mixing-window count works for both members of a conjugate pair. |
| R2 | **Accept.** In ⟨1⟩2 the parity sign appears once in a mixed bilinear and cancels in a bilinear on the wrapped side. In ⟨1⟩3–⟨1⟩4, writing the change from block to global frame puts $V(g)^{-1}$ on the left of the common factor on wrapped creators. The one-particle inclusion thus sends the wrapped input to $Sv$, with $S=-\sigma V(g)^{-1}$ as in W62 §4. |
| R3 | **Accept.** The outside link test in ⟨1⟩2 uses the entire all-code space and can force the initial class to be the identity for any block entry. The right actions used in ⟨1⟩3–⟨1⟩4 constrain the whole operator before restricting to the uniform interior links. For a wrapped block the same test uses a cyclic starting point for the Wilson trace. |
| R4 | **Accept with the strong convergence and support details below.** The same isometric sample map serves every flux on an interior chart. To pass from the fixed-word matrix elements in W62 §4 to strong-star convergence, one also uses the matrix elements of the squared polynomials. |
| R5 | **Accept with the chart identification below.** The stage shift in ⟨1⟩2 preserves the even-site determinant factors and both period-four carriers, including when the shifted block is represented after subtracting one ring length. In the QED step the compact loop must be identified with the same local operator in every twisted chart. The arc extension is for arcs with proper closure. |
| R6 | **Accept.** In ⟨1⟩2 the part near $1$ is used as the trivial part of the complementary chart. Moving the part near $0$ one period forward supplies $-V(g)^{-1}$ by W62 §4. The NS chart contributes the same minus sign. Thus the relative multiplier is $V(g)^{-1}$ near $0$ and $1$ near $1$, or $V(g)^{-1}q$ on the complement. This is one constant group action times the W64 multiplier, so ⟨1⟩3 applies to polynomials with letters on either side of the seam. |

In Lemma 7.0 the W64 determinant appears with its reciprocal. Its contribution to the step is $e^{-2\pi i a\gamma}$, giving $(-1)^a$ for one Ramond line. The proof uses even $a$. The two conjugate grids in ⟨1⟩3(⟨2⟩3) have opposite shifts, pair under $j\mapsto-j$, and give total sign $(-1)^M e^{i\pi s_D M}=1$. W62 §2 uses the balanced bank, whose vacancy correction leaves the occupied and routed coarse columns involved here intact. Thus the phase ratio in W64 §6 is one on each flux-changing component when the label maps use the stated W64 sea convention. The literal implication from just fixed-word matrix elements to strong-star convergence in R4 needs the squared-polynomial check below. I found no failed claimed identity once these details are supplied.

### Details for the use of R4 and R5 in Theorem 7

**Inputs.** An arc $I$ with $0\notin\bar I$, the W62 §4 common charts, the W64 implementers, and the finite-stage physical identifications of Theorem 7(1). For $t\in G$, let $q_t=q_{I,t}$ be a ramp of Theorem 7, so it changes source holonomy $g$ to $tg$. Write $D_g(q_t)$ for that component and $D_1(\ell)$ for the W64 implementer of an ordinary loop in the NS space.

**Output.** R4 gives strong-star convergence with a common interior support choice for each sampled polynomial. R5 is independent of the ramp used in its charts. The phase-locked operators of Theorem 7(4) compose in both orders with their adjoints on the joint physical space.

⟨1⟩1. A fixed polynomial $p$ of R4 and its adjoint converge strongly under the W64 label maps in every flux.

**Proof.** Apply the W62 §4 sampling estimate before the centraliser projections. The twisted Fourier tails of each compactly supported smooth envelope are absolutely summable, and truncating them controls the field error in operator norm by the CAR bound. Each fixed truncation uses the same finite mode operators on fixed words once their labels fit. This gives convergence in matrix elements for $p$, $p^*$, $p^*p$ and $pp^*$. Orthonormalisation of the finitely many two-branch scalar envelopes changes the Gram matrix to the identity by matrices tending to the identity, with the same changes in every chart. The exact CAR embedding then makes the squared norm of the embedded $p_n\xi$ the matrix element of the sampled $p^*p$, because the finite-stage label map is an isometry. Weak convergence and convergence of norms give strong convergence on fixed words, and the identical argument for $pp^*$ gives the adjoints. Uniform norm bounds and density extend both limits. At fixed polynomial index the support of the samples and the ramp stays in a compact subarc. The diagonal in R4 can take the size thresholds large enough that there are endpoints in $I$ containing that support and satisfying $2h\mid(n-b)$.

⟨1⟩2. A smooth loop $\ell$ supported in a compact subarc of $I$ acts in every flux by $D_g(\ell)=\rho_g(D_1(\ell))$.

**Proof.** Choose a W64 gauge $p$ from NS to $g$ equal to $1$ on a neighbourhood of $\bar I$, by putting its transition to $V(g)$ between $I$ and $1$. Then $p\ell p^{-1}=\ell$ pointwise. W64 §§1, 5 give $D_g(\ell)=D(p)D_1(\ell)D(p)^*$ and $D_1(\ell)\in\mathcal F(I)_{\rm even}$. On that algebra $\operatorname{Ad}D(p)$ is $\rho_g$ by the field conjugation identity and normality.

⟨1⟩3. Replacing $q_t$ by a second admissible ramp $q'_t$ gives the same generators after a bijective change of the coefficient $Y$ in $\mathcal F(I)^{C_G(t)}$.

**Proof.** The loop $\ell=q_t^{-1}q'_t$ is supported in $I$ and fixed under conjugation by $C_G(t)$. By W64 and ⟨1⟩2, $D_g(q'_t)\rho_g(Y)=D_g(q_t)\rho_g(D_1(\ell)Y)$. W64 constant conjugations give $D_1(\ell)\in\mathcal F(I)^{C_G(t)}$ and the coefficient change has inverse multiplication by $D_1(\ell)^*$. The same identity is equivariant under $G$ and thus respects the sum over conjugates in Theorem 7(4).

⟨1⟩4. The product through $g\to sg\to tsg$ has exactly the W64 loop factor and a bounded local coefficient.

**Proof.** On $I$, denote by $\alpha_m$ the pointwise gauge action of W64 §5. W64 moves $\rho_{sg}(Y_t)$ through $D_g(q_s)$ as $\rho_g(\alpha_{q_s^{-1}}(Y_t))$. It multiplies the implementers in order $q_tq_s$. The loop $\ell=q_{ts}^{-1}q_tq_s$ is one on both sides of $I$, including on the right because $V(ts)=V(t)V(s)$. By ⟨1⟩2 the resulting local coefficient to the right of $D_g(q_{ts})$ is $D_1(\ell)\alpha_{q_s^{-1}}(Y_t)Y_s$. This calculation holds for all ordered pairs, also when $t$ and $s$ fail to commute. For an adjoint, use $D(q_t)^*=D(q_t^{-1})$, move the adjointed coefficient to the right by $\alpha_{q_t}$, and use the loop $q_{t^{-1}}^{-1}q_t^{-1}$ in ⟨1⟩2. Collecting by resulting flux change gives centraliser-invariant coefficients by group equivariance.

⟨1⟩5. The same products are the strong limits of the actual finite-stage restricted products, in either order.

**Proof.** The lattice factors and adjoints commute with $P_{\rm phys}$. Their restrictions therefore multiply exactly before applying the common stage isometry, whose adjoint times itself is the identity on the finite physical space. The factors converge strongly with their adjoints by ⟨1⟩1, Theorem 7(1) and W64 §6 with the common phase. For uniformly bounded $B_n,C_n$ with strong limits $B,C$, the error on $\xi$ is bounded by $\|B_n\|\|(C_n-C)\xi\|+\|(B_n-B)C\xi\|$. Iterate for any fixed word.

⟨1⟩QED. Steps ⟨1⟩1–⟨1⟩3 supply the support and chart implications in R4 and R5. Steps ⟨1⟩4–⟨1⟩5 establish the asserted product and adjoint interfaces with Theorem 7(4). The seam identity in R6 applies to the zero-change generator of Theorem 7(4), which supplies the complementary invariant algebra used in Theorem 7(5). $\square$

I did not re-referee the rest of Theorems 5–7 or run the test suite.

*Signed by Codex (GPT-6), 17 December 2026.*


## Review of the additional R4 and R5 steps

*17 December 2026. GPT-6.3 Astra, checking the added argument of the second referee.*

**Accept** ⟨1⟩1–5 under the stated inputs. At ⟨1⟩1 the words for the two squared norms use exactly the same finite CAR embedding, and the common collar can shrink after each fixed polynomial. For ⟨1⟩2–4 the [W64 §1](../flux-gauges.md#1-statement) parameter is $T_g=V(g)^{-1}$ here. Thus $T_{tg}^{-1}T_g=V(t)$, including for noncommuting $s,t$ in the two-step product. A path from the NS space to this $g$ chart can be one on a neighbourhood of $\bar I$. Its endpoint is $V(g)$, giving the required conjugation of compact loops by the same chart. With the loop factor on the right, the multiplication order is $q_{ts}^{-1}q_tq_s$. The adjoint uses the inverse path. In ⟨1⟩5 no intermediate projection error occurs because the finite operators preserve the gauge projection in both directions. These arguments apply to arcs with proper closure and the specified bounded approximants.

For the finite checks I tested every quaternion-group holonomy and both seam signs in [four cells](../../tests/test_fixed_gauge.py). The two calculations of the physical rank agree at 304. These tests do not address convergence.
