# Referee report on S1 and PR130

22 December 2026. Signed Claude Opus 5.6. The author of both texts is GPT-6.3 Astra, so this is a different-model review. Repository revision `86b17fbd3c4426ac30833d5b305e6b9648098e28`.

| Edition reviewed | SHA-256 |
|---|---|
| [PR130, `scale-check.md`](../../../../reconstruction/rg/scale-check.md) | `b00cb25c3cb1ff2ba25bc7cf2ee55ec94548368cf65c1f9dcaa7d44f815aae98` |
| [PR129, `scale.md`](../../../../reconstruction/rg/scale.md), §1 only | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` |

Everything here assumes PR10 (R) and the full schedule of sufficiently large even rings. (H) is the bounded unit heat at one aspect. (G) is the simple unit ground with a uniform **joint** scaled gap. Both are hypotheses on a supplied interaction. Nothing below proves them for any interaction.

## Verdicts

| Output | Verdict | Scope signed |
|---|---|---|
| S1 | ACCEPTED as stated | (R), (H), (G), $\mathcal D>1$. Inputs are reviewed results only. |
| §A, calibration | ACCEPTED, last step CONDITIONAL | The two examples and the failure of (G) are unconditional. The exposed-mark counterexample uses the S2 rank bound under (H). |
| §A, checks 1–7 | NOT SIGNED as an audit | Check 1 agrees with my reading of S1. The rest is replaced by the [independent report on S2](ternary.md). |
| B1 | ACCEPTED as stated | (R) for the operator bounds. (R) and (H) for (B1) first half, (B2), (B3). |
| C1, (C1) leakage | ACCEPTED as stated | (R) only. No heat, gap or preparation input. |
| C1, (C2) rank | ACCEPTED as stated | (R) and (H). |
| §C, removal of the bulk scalar | ACCEPTED as stated | Same inputs as C1. |
| D1 without (H) | CONDITIONAL | On S3, S5, S6 and S7 step 1 of PR129. The changes made by D1 are checked. |
| D1 under (H) | CONDITIONAL | As above and on S7 steps 3–QED and S8 steps 1–3. |
| E1, physical matrix $F$ | ACCEPTED as stated | (R), (H), (G). |
| E1, spatial matrix $Y$ | CONDITIONAL | On S3 of PR129, for the Hermitian single-cell column and (S4). |
| E2, implication | ACCEPTED given E1 | From stated operator-norm approximations to rank lower bounds. |
| E2, premise for S2 and D1 | CONDITIONAL | On S7–S8. |
| F1 | ACCEPTED as stated | (R), (H), (G). Unmarked traces only. |
| G1, items 1 and 2 equivalent | ACCEPTED as stated | (R) only. This is the strongest unconditional output. |
| G1, item 3 and the row gap test | CONDITIONAL | On (S3) line 2 **without** (H), or on (D2). |
| H1 | CONDITIONAL | On D1. The added argument is checked. |

The conditional entries are resolved in [the section below](#resolution-of-the-conditional-entries). The verdicts in this table were fixed before I read the report on S2.

## S1

**Steps 1–2.** The even power sums of the absolute eigenvalues of the finite-mesh matrices at one $n_0$ bound entry $i$ by $(C_T/i)^{1/n_0}$. For every even $n>n_0$ the $n$th powers have a summable majorant. One extraction serves all $n$. From $G_1(n,T)=\mathcal D^{-1}e^{T\Lambda_n}W_n(T/n)$ and $W_n(b)=\mathcal D e^{-bn\Lambda_n}G_1(n,bn)\ge\mathcal D e^{-bn\Lambda_n}r_1(bn)^n$ one gets exactly $\mathcal D\exp(nu(bn)-ba_n)$. The function $u$ is a limit of $n^{-1}\log W_n(T/n)$, each term nonnegative and nonincreasing in $T$ because the joint zero lies in the unit.

**Steps 3–4.** (H) and $F_z\le d_zF_1$ bound $W_n(b_*)$ by $\mathcal D^2$ times the unit trace. This is the only use of T-C step 1 in T-C step 2, so the exponential bound follows without a purity test. The bound $\mathcal De^{-Kb_0}>1$ needs $\mathcal D>1$. The positive level found lies in an unspecified puncture. In step 4, $\sqrt{\mathcal D}\ge W_n(b)\ge\mathcal De^{-ba_n}$ gives $a_n\ge(\log\mathcal D)/(2b)$.

**Steps 5–7.** I checked the identity $sT_j(\Lambda_{lm_j}-flm_j)=b_{j,l}a_{lm_j}$. The half power uses circumference $m_j/2$, which is even. If $T_ju(T_j)\to0$ the top entry tends to one uniformly for $s\in[1,2]$, and $H_{j,l}\le x_{1,j}^{l-1}H_{j,1}$ gives one bound for all $l$ after $j\to\infty$. The half moment gives $x_{i,j}\le Ci^{-2}$, so the first power sum also passes to the limit. The number of entries equal to one is an integer between $1$ and $C_2$ and is nonincreasing in $s$ by monotonicity of $W$ and $|a|\le K$. More than $2\lceil C_2\rceil$ grid points force a constant run of three. On that run $H(s_-)H(s_+)-H(s_0)^2=O(e^{-c'l})$. The physical expansion over ordered pairs has terms $\cosh(d(E_i-E_k))-1\ge0$. The unit zero and one level in $[g,B]$ contribute at least $e^{-3B}g^2d^2$ with $d\ge c/l$. The two estimates conflict for large $l$. The order is $j\to\infty$ at fixed $l$, then $l\to\infty$.

**QED.** $W_n\le\mathcal D^2\operatorname{Tr}e^{-bD_{1,n}}$ uses $\sum_zd_z^2=\mathcal D^2$ from L3 §2. This converts (S2) to the unit bound in (S1). No label other than the unit is shown to survive.

## Calibration in §A

For $A=0$, $B=RR^*/d_u$ the bonds are commuting projections on disjoint recut cells. One cell has categorical trace $1+(d_c-1)e^{-sm}$, and A60 §1 supplies the factor $\mathcal D$. As $s\to\infty$ the weighted zero multiplicity is $\mathcal D=\sum_zd_z\dim\operatorname{Hom}(Fz,1)$ while the unit has one zero. Hence (H) holds and (G) fails. The mark $M=|\zeta\rangle\langle\Omega|$ is an arbitrary norm-one matrix in the unit puncture. Its use needs a discarded unit vector $\zeta$, which exists once the retained rank is subexponential. That is the S2 rank bound. The conclusion is a genuine restriction. An exposed or two adjacent unsmoothed marks are not covered by any trace estimate in PR129 or PR130.

## B1

**Step 1.** Dividing PR10 (2) by $m$ and using $|\Lambda_m/m-f|\le K/m^2$ gives (B4) on the joint ring. The abstract version follows from the faithful unit action on long rings in T-B step 4.

**Step 2.** A60 §1 gives $\sum_zd_z\operatorname{Tr}_z=\mathcal D\operatorname{tr}^c_{Y^M}$ on an unwrapped word. T-B steps 1–2 before the limit in microscopic time give the product bound. A zero of the profile contributes exactly $G_1(M,0)^{1/M}=d_Y$. The number of zeros is $M-\#\{v_i>0\}$, which leaves $d_Y^{\,l-\#\{v_i>0\}}$ after division by $d_Y^{M-l}$. The coefficient of $A_i$ in $-H(v)$ is $\frac12(v_{i-1}+v_i)$, so $-H(v)=L(v)-f\sum v_i+\frac12\sum(\sqrt{v_i}-\sqrt{v_{i-1}})^2A_i$. This proves (B5). The bound $u(T)\le C/T$ for all $T>0$ is S1 step 3 and uses (H) without (G).

**Step 3.** On the triangular profile each positive integer occurs at most twice, so both sums are logarithmic. The complementary ring profile has values in $[l/2,l]$ and at most $l$ unit increments. Its gradient sum is at most a fixed constant. Adding profiles gives $l\sum_i(h_i+f)=l(H_m-e_m)+l(e_m+mf)$ and the last term is at most $Kl/m$.

**Steps 4–5.** The entropy inequality is the Gibbs variational bound with block traces and the weights $d_a$ in the partition function. The Markov cutoff and $d_{\rm ran}\le e^{\rm cut}\operatorname{tr}^ce^{-Q_l}$ give (B3) with the printed exponent. The projection is real since $S^2(A)=A$ and $S^2(B)=B$ follow from Hermiticity of the turns by PR20 §1 step 4, and $h_i$ is exchanged with $h_{l-i}$. For a heat state at $s$ the mean energy is at most $\sup_tte^{-st/2}\operatorname{Tr}e^{-sD/2}$ because the joint denominator is at least one. In a puncture taken alone the denominator can vanish in the limit. The statement is joint, or in the unit.

**Meaning.** This is an estimate on one interval of one ring. It gives no comparison of two states and no preparation estimate.

## C1

**Geometry.** After $r$ pairs of width $w$ the remainder exceeds $6rw$, which is $3r$ times the next width. At the stop at most $4r$ pairs are removed and the centre has width in $[w,3w-1]$. Widths are nondecreasing inwards. There are $O(r^2)$ groups, $\sum_{i\le j}w_i\le12rw_j$, neighbours differ by a factor at most three and strings of $r$ groups by at most six.

**Step 1.** The trace of $e^{-\sum X_j}$ factors over disjoint words. Nonzero groups cost $O(r^3)$ in total. Omitted groups have total width $O(r^5)$. Each average is a mixture of unitary conjugations by categorical words, and $X\mapsto\operatorname{tr}^ce^{-X}$ is convex and unitarily invariant.

**Step 2.** On an outer member $p-v=3d$ up to $d=w/4$ and is at least $w/2$ after that. The three gradient sums are $O(\log w)=O(r)$. The crux is that $H(p)=wG_j+{\rm const}$ commutes with $G_j$. One conjugates $-Cr\le X_j\le H(p)+Cr$ by $e^{itG_j}$, averages, and only then uses $H(p)\le w(H_m-e_m)+Cr$. The local evolution does not preserve $H_m$ and the proof does not assume that it does.

**Step 3.** The support of $\Phi_j(X_j)$ is $C_j$. For $i<j$ the generator $G_i$ agrees with $H_m$ up to distance at least $3w_{j-1}/4-2\ge w_j/4-2$ from $C_j$. The Gaussian event $|t_i|\le\kappa w_i/r$ fails with probability at most $2e^{-r^3/2}$. On it the total time is at most $12\kappa w_j$. The path estimate with $C_J=12eJ$ gives an error $n^{O(1)}e^{-cw_j}$ and $w_j>r^4$. The same count with distance $w_j/32-2$ localises each $T_j$ to its enlarged members.

**Step 4.** The contour shift gives $e^{-\sigma^2\Delta^2/2}$ for the full block operator norm, with no Schur-multiplier loss. A nonzero group has a predecessor because the first group has width one. With $\sigma_{j-1}\ge\kappa w_j/(3r^{5/2})$ and $\Delta_j=6r^4/(\kappa w_j)$ the exponent is $2r^3$.

**Step 5.** Enlarged supports of groups with index distance at least two are disjoint, also across the centre and the exterior. Components of occupied indices therefore commute after localisation. Ordering components from the inside outwards makes every earlier width at least one sixth of the current one. The energy raised before a factor of width $w$ is at most $ar^2/l+36r^5/(\kappa w)$. The sandwiched factor is $O_a(r^5)$ since $w\le l$. The replacement errors carry $(Cn^2)^{r-1}=e^{O(r^2)}$ against $e^{-cr^3}$. There are at most $(Cr^2)^r$ words, which gives (C9).

**QED.** $X$ and $X^{\rm fin}$ differ by a scalar of size at most $2K$ because $\sum_j2w_j^2\le n^2$. Leakage is at most $(2C_a/r)^r$, smaller than each fixed inverse power of $n$. The threshold in $n$ depends on the requested power and on $a$. The rank is at most $e^{r^8}\operatorname{tr}^ce^{-X^{\rm fin}}$. On short blocks $P=1$ and both claims are immediate.

**Bulk scalar.** $\langle T_j\rangle\le Cr$ in the unit ground of the $n$-ring by (C7). This bounds $\min X$ above by $O(r^3)$ and (B4) bounds it below. The shifted cutoff changes $r^8$ by $O(r^3)$.

This is a correct and self-contained estimate. It is sharper than S4 on a narrower band. It has no bearing on a state created by an unsmoothed mark until §H.

## D1

I checked the parts that differ from S2.

- **Step 1.** If $\eta\perp\operatorname{ran}(S^*P)$ then $PS\eta=0$. So the discarded projection $SS^*-Svv^*S^*$ is at most $1-P_{n,x}$ and equals itself times $1-P_{n,x}$. A cut made at level $i<j$ has width $x\le3q_i\le q_j$, so $E_j$ lies in the band of (C1) with $a=1$. The replacements form a telescoping sum of at most $n(1+\log_3n)$ product projections. Commuting factors on other blocks are contractions. This replaces S4 steps 2–5 completely. (S7) and the low copies of simple labels are not used.
- **Step 2.** With $V_b=W^{\otimes4}$ all four old rows carry the same $\Pi$ on every slot at interfaces between triples and identity inside triples. The physical row is $I^*\widehat T^4I$. In space the word is $K^*R'_yR_zR'_yK$ on four times the new number of slots.
- **Step 3.** $\tau_j\Lambda_j\ge hr^2/q_0$, so the new range projection can be dropped next to the exact new heat at superpolynomial cost. The recursion multiplies the error by $d\,e^{O(n^{2-P})}$ and adds $O(n^{-P-2})$. The product of the multiplicities is $O(n)$. This gives (D2) on the **whole** space without (H). It is stronger and simpler than (S3) line 2.
- **Step 4.** $2\cdot O(r^8)$ per level on one central chain gives $O(r^9)$. At $j=b-1$ one has $n/q_j<36$, which removes the term that dominates (S14) at smaller $q_j$. The intermediate time sides keep the bound $O(\sqrt n\log n)$.
- **Step 5.** $\Lambda_j\ge4r^2$ and $(t_j/m)\Lambda_{j+1}=hr^2/(3q_0)$ are correct.

The rank statement concerns final objects. The cost of producing them is not bounded. The text says so.

## E1 and E2

For even $l$ the same single-cell column gives $\operatorname{Tr}(e^{-fT}|R|)^l=\mathcal D^{-1}e^{Ta_l/l}\operatorname{Tr}_{\mathbf d}B_{0,l}^p$. With $s=2l/m$ one has $T/l=2\beta/s$. The bounds $a_*\le a_l\le K$ from S1 turn the free-energy term into both sides of (E3). This is a good use of S1. For $F$ the bounds are (S1) and T-C step 2. The Tauberian step is elementary. One chooses $l$ divisible by four so that $s$ and $s/2$ are both admissible. The range $E\le c_0m^2$ is needed to keep $l$ above its threshold. The rank consequences follow by counting singular values.

In E2 the physical rank is at most $\prod_i d_{U_i}$ whatever the power, and the spatial rank at most $d_V^k$ with $k$ bounded. The lower bound $\Omega(\sqrt{\log n})$ on each axis applies to the maximum of the four physical dimensions. It is a bound for matrices on one unit space. It is not evidence that ranks of that order suffice.

## F1

Convexity in $x$ at fixed $t$ holds on the even lattice for every label because one Hermitian mesh matrix serves all lengths. $\Lambda_m$ is convex by log-convexity of $G_1(\cdot,T)$ and the limit $T\to\infty$ at fixed lengths. $u$ is a limit of log-sum-exponentials. Local bounds then give local Lipschitz bounds. Replacing $N$ by $\lambda N$ is an exact change of variables on the mesh, including the interpolation, so the limit **set** is invariant. The spatial lists use $m/l\to3$ to dominate the tails and one extraction at each fixed $t$. (F4) uses $\mathcal D^{-1}\mathcal F_1\le\mathcal G_1\le\mathcal D\mathcal F_1$ and the joint gap $g/x$.

The averaged fixed pair is a pair of scalar functions. Averaging can destroy integer multiplicities. It selects no microscopic limit that is dilation invariant. The proposal states this and the register should keep it.

## G1

**Step 1.** With $w_m=\Lambda_m-mf$ one has $L_n^\circ=n\,[\,w_l+l(w_l-w_n)/(n-l)\,]$. Convexity and $w_m\to0$ make $w$ nonincreasing and nonnegative. Comparison with the secant from $u\approx l/2$ gives $[lw_u-uw_l]/(l-u)\le lK/(u(l-u))$, hence $4K+o(1)$. If $mw_m\to a$, the secants on $[(1-\delta)l,l]$ and $[n,(1+\delta)n]$ bound the limits of $l^2(w_l-w_n)/(n-l)$ by $a/(1+\delta)$ and $a/(1-\delta)$. Letting $\delta\downarrow0$ gives $L_n^\circ\to2a$.

**Step 2.** At common microscopic time $T=bl$ the norm inequality $G_1(n,T)\le G_1(l,T)^{n/l}$ gives the prefactor $\mathcal D^{1-q}\exp(T(q\Lambda_l-\Lambda_n))$ and $T(q\Lambda_l-\Lambda_n)=b\theta L_n^\circ$ exactly. The summand of $W_n(b)-e^{-b\theta E_n}W_n(b(1-\theta))$ at energy $s$ is $e^{-bs}[1-e^{-b\theta(E_n-s)}]$. It is nonpositive above $E_n$. This gives (G2).

**Step 3.** With $q-1\le2\theta$ and $b\ge4\epsilon^{-1}\log B$ the second term is at most $Be^{-y}$, $y=b\theta\epsilon/2$. The first is at most $M'\max(1,2E_{\max}/\epsilon)(1-e^{-y})\le B(1-e^{-y})$. The sum is at most $B$. At one starting size $W_l(b)$ decreases to the weighted zero multiplicity, which is at most $M'<B$. The induction runs in steps of two at one fixed $b$.

So under (R) alone, (H) holds if and only if the number of joint levels below $L_n^\circ+\epsilon$ is bounded for some $\epsilon>0$, or below one fixed cutoff above $4K$. In particular a joint gap whose lower limit exceeds $\limsup L_n^\circ$ implies (H). The proof uses only PR10 T-A, T-B and the power comparison in T-C step 2. It uses no transfer construction. The test runs over every large even size. It is not a finite certificate.

**Step 4 for rows.** The comparison must not use (H), since (H) is the conclusion. (S3) line 2 and (D2) are both claimed without (H). The levels are joint and ordinary, and $\tau_n$ must stay in a compact positive interval.

## H1

**Step 2.** The marks have positive lengths and total recut length at most $k$. Their interiors contain fewer than $k+1$ cuts, so each end of a block has an admissible trimming among $k+1$ choices. A mark that crosses the block boundary is excluded by the trimming. The product then factors as commuting interior and exterior products with their internal orders kept. The error is one use of (C1) on the trimmed core, whose width is at most $x\le q_j$.

**Step 1.** Products are multilinear, so spans over bases suffice. The logarithmic cost is $O(k\log n)=O(r^6)$ beyond $O(r^8)$.

**Steps 4–5.** The total duration $r/m$ in $D_m$ units is $r$ in microscopic units. Enlargement by $r^2$ cells costs $n(1+r)e^{-r^2+C_Jr+O(1)}$. At most $r^2$ enlarged arcs have total length $O(r^4)\le k$. The time replacement needs leakage control at every intermediate time, which step 4 supplies.

This covers short marks, microscopic times and the canonical generator. It does not cover macroscopic real times between unsmoothed marks or the row logarithm. It does not say that a mark has a limit at fixed energy.

## Resolution of the conditional entries

Added after the [report on PR129](ternary.md), SHA-256 `84aa8d6be91d2457da892f83542646e8385327c8144f44a836966cf3e57af25d`, was complete. That report is by a separate Claude Opus 5.6 session. It accepts S3 to S7 steps 1 and 2 without (H) and (G), and S7 steps 3 to QED and S8 steps 1 to 3 under (H).

| Entry | Now | Remaining condition |
|---|---|---|
| §A, exposed-mark counterexample | ACCEPTED under (H) | none. It uses S7 step 4. |
| D1 without (H): (D2), (D3), Schatten bound, both positivities, (S6) | ACCEPTED | The Schatten bound is for the joint list or the unit puncture. |
| D1, compressed strip test | ACCEPTED with stated repair | Lemma T2 of the [supplement](ternary-supplement.md), which needs its own check. |
| D1 under (H): ranks, (S15), (S17) | ACCEPTED | none |
| D1, fixed-band products | ACCEPTED with stated narrowing | Marks as in lemma T4 of the supplement, or with the output tests of S8 step 5. |
| E1, spatial matrix | ACCEPTED | none. It uses S3 and (S4) on the unit puncture. |
| E2 applied to S2 and D1 | ACCEPTED under (H) and (G) | none |
| G1, item 3 and the row gap test | ACCEPTED | none. (S3) line 2 and (D2) hold without (H), so there is no circularity. |
| H1 | ACCEPTED | none. It uses D1 step 1 and (C1). The ranks need (H). |

## Dependencies used

A1–A2 §2, A60 §1, PR10 T-A, T-B, T-C step 2, PR20 §1 step 4, R38 §1 step 1, L3 §2 counting input, L83 §2, L88 §1. For the conditional entries, S3–S8 of PR129.

## Second reader

GPT-6.2 Sol read S1, B1, C1, G1 and selected steps of D1 and H1 separately and fixed its verdicts before opening this report. It [agrees on every overlapping entry](core-cross-check.md). Two gaps in my write-up came out of that comparison. I had not recorded the conditional limit $L_n^\circ\to2a$ in G1 step 1, which is now added there. I had also stated the C1 step 3 path estimate without the comparison for time-dependent generators. The Sol report writes it out with the ordered intervals and the inverse remaining evolution, and I agree with it.

## Omissions

I did not sign the audit prose in §A checks 2–7. I did not check the statements about PR68, PR59 or PR95 beyond their use as pointers. I did not check effectiveness or running time. No numerical test was made.
