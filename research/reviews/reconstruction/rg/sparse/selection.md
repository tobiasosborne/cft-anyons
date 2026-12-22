# Independent review of PR134

**Signed Claude Opus 5.6 · 22 December 2026.** Writer of the reviewed text: GPT-6.3 Astra. Repository base `86b17fbd3c4426ac30833d5b305e6b9648098e28`. Hand check of every numbered step. No numerics.

| Text | SHA-256 |
|---|---|
| [PR134 · selection.md](../../../../reconstruction/rg/selection.md), reviewed | `10b4a21aef221c9a94a6f29bee405d3d7740858b27f74d09152908f7f13b1908` |
| [PR131 · dilation.md](../../../../reconstruction/rg/dilation.md), used | `c75eb5cd9278b8c9bf212c52fff4e4ecded90a53f936e4b48a65c227eebc3d52` |
| [PR132 · dilation-check.md](../../../../reconstruction/rg/dilation-check.md), used | `93f2b913837905d9fba1a7f971f77580341c2165301fbb204517aa720684148a` |
| [PR133 · synthesis-check.md](../../../../reconstruction/rg/synthesis-check.md), used | `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed` |

## Verdict

**SEL1–SEL5 are correct as stated.** One sentence in SEL3 needs rewording (finding 1). No hypothesis has to be added and no estimate has to be replaced.

| Output | Verdict | Hypotheses and scope |
|---|---|---|
| SEL1 | Accept | (R), (H), (G) on the full late even schedule. Limits $m/n\to x\in(0,1/2)$, and separately equal sizes for words on fewer than half the cells. (S) is used only at $N_i$ and only in ⟨1⟩4. |
| SEL2 | Accept | Adds (S) or joint (I), and (P) or (III), at $N_i$. Even shifts, unit puncture only. |
| SEL3 | Accept, with the wording of finding 1 | Fixed $0<x<1/2$, target the unit puncture at even $m_i$. The label $p$ may depend on the further extraction. |
| SEL4 | Accept | All $x>0$, all labels, along the chosen extraction. Uses DIL1, D1, DIL3 (13), DIL3a steps 3–4, D2 step 1 and SC1's identity, see the last section. |
| SEL5 | Accept | $0<x<1/2$. Identifies the unit nets with vacuum line and time. No statement on charged coupons. |

**Strongest general statement supported by this text.** Take (R) with symmetric strand and unit-containing generating cell $Y=uu$, $\mathcal D>1$, (H) and (G) on all late even rings. If (S) and (P) hold on one sequence of even $N_i\to\infty$, however sparse, then along an extraction of the $N_i$ all labelled spectra are fixed under all dilations with $\alpha(x)=a_0/x$, $a_0=v(c_++c_-)/24$, and the unit net at every ratio $0<x<1/2$ is the source unit net with the same vacuum and time. PR134 itself does not give (I) or (III) at the sizes $m_i$. [PR138](../../../../reconstruction/sparse-wave/README.md) proposes that they follow at **every** ratio $x\in(0,\infty)$. That proposal has its own review.

## Numbered checks

### SEL1

- **⟨1⟩1.** T-A gives $Z_{z,n}\le d_zZ_{1,n}$ in the common subtraction, so (H) bounds $\sum d_zZ_{z,n}(b_*)$. T-C step 2 needs that bound at one aspect together with T-A and T-B only. The purity test enters T-C through this bound alone. (II) is T-B step 3.
- **⟨1⟩2 / ⟨2⟩1.** With $k/m\to a$ the exponent tends to $(1-a)/(1/x-2a)$. It is below one exactly when $x(1+a)<1$, which holds for $x<1/2$ and $a<1$. The width $2k$ fits since $2ax<1$. The exponents $m-k$ and $n-2k$ are even, so the signs of the eigenvalues of $S_w$ do not matter.
- **⟨1⟩2 / ⟨2⟩2.** $\operatorname{Tr}S^{n-k}V=\operatorname{Tr}S^{n/2}(VS^{n/2-k})$ by cyclicity. Hilbert–Schmidt Cauchy–Schwarz gives $\operatorname{Tr}S^n$ and $\operatorname{Tr}S^{n-2k}V^*V$. The half powers may have negative eigenvalues and an odd exponent, which is harmless because only the two even powers survive.
- **⟨1⟩2 / ⟨2⟩QED.** The inverse unit row $d_w/\mathcal D>0$ and $0\le X^{\rm r}\le1$ on disjoint support give W1 step 4 at both sizes. The factors $e^{T(\Lambda_l-fl)}$ are bounded above and below by T-B (3), since $T/l$ stays in a compact set.
- **⟨1⟩3.** The thermal parameters are $ym/n\to yx$ on the source and $y$ on the target. Microscopic time $ns$ reads $s$ on the source and $ns/m\to s/x$ on the target. The stationary lift allows the time neighbourhood to depend on the projection, which suffices for the positive-energy continuation of one matrix entry at a time.
- **⟨1⟩4 / ⟨2⟩1.** The lifts use the rings $20N_i$ and $400N_i$ at ratio $1/20$. This is why the global hypotheses are needed on the full schedule and (S) is not. W3 steps 1–2 give a central projection in every short source arc, and compatibility returns it to the corresponding target subarcs.
- **⟨1⟩4 / ⟨2⟩2–QED.** The size limit is taken at fixed arc before the arc shrinks. The heat probability of a nonzero projection does not depend on the arc, so (S) is contradicted. The passage from the unit to the joint space uses (2) at equal size on arcs below half a turn, which ⟨2⟩1 supplies.
- **⟨1⟩QED.** This is W3 step 5, PR2 V2 and PR3 M2 on an unbounded schedule. None of them compares two members of it.

### SEL2, reflection and translations

- **⟨1⟩1.** PR59 §3 is stated for any unbounded schedule and supplies the charged bottoms. PR1 §3 turns (P) into (III). PR4 and PR8 then act on one extraction.
- **⟨1⟩2 / ⟨2⟩1.** (R) makes $S(A),S(B)$ Hermitian. With $S(T)^*=S^{-1}(T^*)$ and $T=T^*$ this gives $S(T)=S^{-1}(T)$, hence $T^\vee=S^2(T)=T$. The reflection through the centre of $A_0$ sends cell $j$ to $-j$, $A_j$ to $A_{-j}$, $B_j$ to $B_{-j-1}$ and $h_j$ to $h_{-j-1}$. Therefore $\Theta E_m\Theta=e^{2\pi im/n}E_m$, where antilinearity conjugates the Fourier phase. The scalar adjustment of $U_n$ respects $\Theta U\Theta=U^{-1}$ because $\Theta(\lambda U)\Theta=\bar\lambda U^{-1}=(\lambda U)^{-1}$.
- **⟨1⟩2 / ⟨2⟩QED.** The cuts lie in the internal layers $A_0,A_{n/2}$, which are the positive ones after turning. Equation (4) is $\operatorname{Tr}V_w^*V_w\ge0$ summed with the positive inverse unit row, followed by $T\to\infty$ at fixed $n$. The identity is sesquilinear, so $X$ need not be positive. No parity of $n/2$ is used.
- **⟨1⟩3.** $VE_mV^*=e^{-2\pi imu}E_m$ on finite blocks. The component $A_m^\sigma$ is selected by energy transfer, so $V$ multiplies it by a phase and $\Theta$ fixes it. The bracket $L_0^\sigma=\frac12[A_1^\sigma,A_{-1}^\sigma]$ is then invariant under both. This gives $VR=RV$ and $\Theta R(s)\Theta=R(-s)$.
- **⟨1⟩4.** For $\operatorname{Ad}D(X)=\lambda X$ the vector $\Theta X^*\Omega$ has $D$-eigenvalue $\bar\lambda$. If $\lambda\ne\bar\lambda$ then $B(X,X)=0$, and positivity, cyclicity and separation give $X=0$. The Cesàro mean stays in $\mathcal A(J)$ because $D$ preserves every interval algebra. Thus $D^2=1$.
- **⟨1⟩QED.** Squares remove the remaining sign. The restriction to even shifts is genuine for this argument. It is enough later because $m_i$ is even.

### SEL3, the whole circle and the missing cut

- **⟨1⟩1 / ⟨2⟩1.** $h_{I,*}$ acts by the same spatial map on both rays, written with the reflected coordinate on the minus ray. Two choices of $h_I$ that agree on $I$ differ by a pair fixing the ray intervals of $I$, and W36 Lemma 4 applies. The source interval algebra is a factor, so the onto normal unital map is injective.
- **⟨1⟩1 / ⟨2⟩2.** This is the decisive comparison. I recomputed it in the form given in finding 1. It uses three facts: R31 §2 for the trivial $2\pi$ rotation on the unit, SEL2 for the shift by $km_i$ cells with $m_i$ even, and $U_m^m=1$ on the target unit by A1–A2. The character adjustment of $U_n$ cancels in $\operatorname{Ad}$.
- **⟨1⟩1 / ⟨2⟩QED.** The remark that a comparison on the cut line alone would not be normal across the cut is right. Without ⟨2⟩2 step ⟨1⟩3 would not start.
- **⟨1⟩2.** The slopes of $h_J$ and of the target conversion are both $x$, so source time $xt$ becomes target time $t$ exactly in the limit. The bound $\delta_{I,J}$ is uniform over the algebra.
- **⟨1⟩3.** ⟨2⟩1 needs only finite complementary commutants on the unit (A54 §2), L78.3–4 and factoriality from ⟨1⟩1. No Haag duality of the target is assumed. ⟨2⟩2 uses strong additivity of the **source** and local normality. ⟨2⟩3 is the type III comparison of A69 §3 on separable spaces.
- **⟨1⟩4.** PR8 D3 steps 4–5 exhaust arbitrary irreducible localised representations, so finite index of $\rho$ is an output.
- **⟨1⟩QED.** The two one-parameter groups implement the same local flow. Scalar joint commutant makes their quotient a character. The target unit ground has energy zero, which fixes $c=-\min\operatorname{spec}H_p$.

### SEL4, normalisations

- **⟨1⟩1.** $\mathcal F_1(x,t)=e^{t\alpha(x)}Z(x,t/x)$ because the microscopic time $T=N_it$ is the aspect $T/m\to t/x$ in the units $D_m=m(\Lambda_m-L_m)$. The candidate set is finite because $\operatorname{Irr}Z(\mathcal C)$ is. $Z(\cdot,b)$ is continuous by DIL1, hence constant on $(0,1/2)$.
- **⟨1⟩2.** The factor $e^{t\alpha(x)}$ cancels in (8). The numerator and denominator are positive finite sums of exponential series in $x$ and in $1/x$, analytic in the right half plane. The identity theorem gives (8) for all $x>0$. With $b=t/x$ this is $u(2b)=u(b)^2$, and $u\to1$ at infinity by (G).
- **⟨1⟩3.** D1 applies verbatim. Its input $|\alpha(x)|\le K/x$ is T-B (3).
- **⟨1⟩QED.** The base is chosen after the side $h$. The compact range of $l/N_i$ covers every outgoing edge of the square.

### SEL5, the affine correction

- **⟨1⟩1.** With $C=(c_++c_-)/24$ the brackets are $[Y(u),X(w)]=X(q)+2iC\langle(u''+u)w'\rangle$ and $q=u'w-uw'$. After conjugation the scalar form is $\langle(u''+x^{-2}u)w'\rangle$. Subtraction gives $\kappa(q)=2C(x^{-2}-1)\langle uw'\rangle=C(1-x^{-2})\langle q\rangle$, using $\langle q\rangle=-2\langle uw'\rangle$. The two rays add because $Y$ and the reflected cocycle each change sign on the minus ray. Equality of $c_\pm$ is not used.
- **⟨1⟩2–3.** On the target $q(2\pi j/n)=x_nq_{x_n}(2\pi j/m)$, so the sum becomes $E_m(q_{x_n})/v$ and the scalar is
$$
 \frac nv\Big(\Lambda_n-\frac{\Lambda_m}{x_n}\Big)\langle q\rangle
   =\frac{a_n-a_m/x_n^2}{v}\langle q\rangle
   \longrightarrow\frac{a_0}{v}(1-x^{-2})\langle q\rangle,
 \qquad a_l=l(\Lambda_l-fl).
$$
  The extensive terms cancel exactly. The second moment in (11) is uniform by (II) and the smooth time average.
- **⟨1⟩4.** Comparing first moments gives $h_p/x^2+C(1-x^{-2})=(a_0/v)(1-x^{-2})$, which is (12).
- **⟨1⟩QED.** The left side of (12) has finite range on $(0,1/2)$ and the right side is a multiple of $x^2-1$. Hence $a_0=vC$ and $h_p=0$. The joint gap leaves $p=1$.

**A second derivation of the coefficient.** [PR126 (49)](../../../../reconstruction/rg/physical.md) expresses the first-mode weight at ratio $x$ as $2C(1-x^2)-\frac2v(a_x-x^2a_1)$. Inserting SEL3's representation gives $2h_p$ on the left. Together with (9) this reproduces (12) without the exponentials of SEL5. The two routes agree in sign and normalisation.

## Findings

1. **Wording, SEL3 ⟨1⟩1 / ⟨2⟩2.** The sentence “Subtracting $k$ from the output lift” describes the wrong side. Replace it by the following. *Near $\bar I$ one has $h_{I+k}(s+k)=xs+kx$. To compare the two maps at the same point of the circle, precompose the lift $h_{I+k}$ with the deck translation $s\mapsto s+k$ on the input. That deck translation acts trivially on the unit by R31 §2. The remaining motions differ on the output by $R(kx)$.* The conclusion $\Phi_{I+k}\circ\operatorname{Ad}R(kx)=\Phi_I$ and everything after it is unchanged. **Rechecked** with this wording.
2. **Dependence on extraction.** The label $p$ in SEL3 and the source charges depend on the extraction. SEL4 and SEL5 use one source extraction and a finite set attached to it, as they must. A reader should not infer convergence of $c_\pm$ along the whole sequence $N_i$.
3. **What is not proved, as the text says.** No (I), (III) or marked comparison at $m_i$, no summable tower and no existence of a passing bond.
4. **Unequal speeds.** The layers of [PR14 F-A](../../../../reconstruction/families.md) meet (R), (H), (G) and (S) and fail (P) at every size. PR134 is vacuous for them. Its spectral conclusion can hold there for other reasons.

## Uses of PR131–PR133

I checked the following steps directly, because SEL4 consumes them. DIL1, including the plateau argument for $\liminf Tu(T)>0$. DIL3 (13). DIL3a steps 1–4 in the unit. D1 steps 1–2 and QED, with the countable coefficient set and the continuity of integer multiplicities. D2 step 1 and the mean of the log differences. The identity $2(1-f)=\|\sqrt Q-V\sqrt\rho V^*\|_2^2$ behind SC1. All are correct as used. The parallel [spectral review by GPT-6.2 Sol](../dilation/spectral-review.md) accepts the same outputs. Its repairs to DIL4 and to the audit remark on (10) do not touch any step used by PR134. I make no claim on the other parts of PR131–PR133.

PR1–PR6, PR8, PR10, PR11, PR59, A1–A2, A24, A52, A54, A58, A62, A69, L60, L78, L83, R11, R31, R35 and W36 are reviewed rows of the [register](../../../../README.md). I checked that their hypotheses hold at each citation. I did not re-review the line theorems of Kawahigashi, Longo and Müger behind PR8 D3.
