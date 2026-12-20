# Independent referee report on PR111.5 and PR111.6

20 December 2026. **Signed Opus 5.5**. Reviewed [ising-trace.md](../../reconstruction/ising-trace.md) at SHA-256 `7de4fdfe03ef71428ea3e058805158ef282eaeec968fd7b8689592c442f18e0f`, an untracked file over repository revision `d5f7a65`. Sections 1–7 are by GPT-6.3 Astra. The short answer, §8 and the scope are by an Opus coordinator. I did not read the second report.

## Verdicts

| Output | Verdict | Scope |
|---|---|---|
| PR111.5, estimate (T) | **Pass, no required repair** | The three stated traces, $u=s,2s$, even $n\ge N_s$, complex $\lvert\lambda\rvert<\lambda_s$. The interval is not computed and may shrink as $s\to0$ or $s\to\infty$. |
| PR111.6 | Correct in my **opinion** | The same model family wrote it, so this is not an acceptance. Another model must check it, with the short answer and the scope. |

I looked for a wrong power, a constant that depends on $\delta$ where it may not, and a logarithm. I found none.

## Required repairs

None.

## Clarifications that change no statement

1. **Short answer.** It is the logarithms of the traces that differ by $AB(\lambda)$ and $O(|\lambda|)$. The phrase "at every value below the free limit" should say that the coupling interval and the smallest size depend on the chosen value $g$, as PR111.6 does.
2. **§2 ⟨1⟩1.** Say that each annulus has $Rd\ge1$ up to a factor two, because $\delta rd\ge1$. This is what turns $(1+LR)(1+\beta R)$ into $c'AR^2$ with no $\delta$ in $c'$.
3. **§4, constants.** The constants of (10) depend on $h$, through $h^2$, $h^4$ and $(hB_0)^6$. This is harmless because $h$ is fixed before $\delta$. The high step has $\alpha=r_0$, which may exceed $\alpha_h$. It therefore uses (11) and not (10), as §6 ⟨1⟩1 says.
4. **§4 ⟨1⟩3 ⟨2⟩2.** For $RD_y\le1$, say that each leg weight may be centred at the base, at $y_i$ or at any point between, at the cost of a constant.
5. **§5 ⟨1⟩1.** Say why the labels pair off. No allowed momentum is its own negative: $\omega=0$ is absent in antiperiodic time, and $k=0,\pi$ are absent in antiperiodic space because $L$ is even.
6. **The margin.** The argument uses the fourth power only through two facts. The factor $c\delta^{-1}$ in (18) must be beaten by $\delta^{-p}$, and $\sum_j(r_jd)^{2-p}$ must be bounded. Both hold for every moment $p>2$. At $p=2$ a factor $J_*\sim\log n$ would appear. A remark would help the reader.
7. **Companion study.** It still calls (T) open and PR111.4 conditional. Update it only after both outputs are accepted.

**Optional extension of PR111.6 (Opus, unreviewed).** One may take $n_0(g)=2$.

**⟨1⟩1.** At $\lambda=0$ every even $n\ge2$ has a simple zero in $\mathrm{NS}_+$ and all other levels above $\pi/4$.

**Proof.** The R bottoms are $2n\tan(\pi/8n)>\pi/4$ by PR95 (13). The lowest NS increment is $4n\sin(\pi/4n)\ge8\sin(\pi/8)>\pi/4$.

**⟨1⟩2 (QED).** The claim follows.

**Proof.** Only finitely many even $n<n_0(g)$ remain. For each, the eigenvalues in each puncture are continuous in $\lambda$. Shrink $\lambda_0(g)$ finitely often.

## What I re-derived

**§1.** $[S_n(0),\gamma_x]=2i(\gamma_{x+1}-\gamma_{x-1})$, so $(\partial_t+4\sin k)C=2\delta$ and $D=(i\omega+4\sin k)/2$. Cycling gives $C(0^-)=\tau C(\beta^-)$ with $\tau=-1$ for $A$ and $+1$ for $P$. The recursion denominator is $1+\sigma e^{\beta e}$. It vanishes only for the parity trace on periodic space, which is excluded. Later times stand to the left in $e^{tS_n(0)}e^{-tS_n(\lambda)}$, so (1) has the right sign. Its first-order term gives $c_1^2+c_1c_3=16/(3\pi^2)$, in agreement with PR111.3. One contraction gives the speed change $32/(3\pi)$ found there.

**§2.**
- The shell $G_r$ vanishes where both cutoffs are one. The remainder is exactly $C_{\delta r}(Z)$, and $H+C_{r_0}(0)=D^{-1}$.
- The absolute Fourier sum is a geometric sum of $cR$ over annuli. It is independent of $\delta$ on the plane and on the torus.
- For $H$ the jump $J$ has multiplier $-2i\omega/(1+\omega^2)$ and the rest is $O((1+|\omega|)^{-2})$ with all derivatives.
- The last line of (3) holds for all lifts. For $|z|<d/2$ it follows from the image sum, and beyond that from $(1+r|z|)/(rd)\ge1/2$.
- The chronological Pfaffian bound holds, including the average over ties. I recomputed the extra periodised kernel for both time signs. Its factors are bounded since $\beta\ge1$. The bounds per index add under the subset expansion, so they survive both interpolations.

**§3.**
- A non-tree edge is rejected exactly when its priority is below every priority on its tree path. Its conditional law is therefore the path minimum. Parallel pairs and loops are covered, and the probabilities sum to one over trees. The path minima form a Gram matrix of unit vectors.
- The powers of $r$ in (9) add to $D_0/2-2m$. The combinatorial cost is $c_0^{D_0}$ with the Pfaffian constant only. At $m=1$ there is no tree line, so the linear constant in (7) and in the Lipschitz bound is free of $\delta$ once $h\ge4c_0$.
- In step 4 each vertex collects $\xi(\ell_i)^{b_i}=1$ from its tree legs, remaining legs and outer legs together. A tree turns edge images into vertex lifts bijectively.
- In step 5 the marked entry supplies the missing factor $r$ and $(rd)^{-4}(1+r|z|)^4$. The product of fourth-power weights along one tree path dominates the last factor. Since the output carries no weight, each input and each line uses its fourth moment once. This also covers a pair inside one vertex. The bound (8) is correct.

**§4.**
- Antisymmetry gives a zero value at both nodes. Staggered reflection gives $\widehat M(k,\omega)=\widehat M(\pi-k,\omega)$. Only $a$ and $b$ survive. One-site translation forbids a mixing term, so there is no mass.
- At arity four two of the four node labels agree. After all centres are moved to the base, the two smeared fields are proportional and their product vanishes. This holds at each fixed base and offset list, before any integral. The two ranges of $RD_y$ give $c\alpha(1+rD_y)^4$.
- At arity two the sign of the gradient term is right. Long displacements cost $c(R|y|)^4\le c\alpha^4(r|y|)^4$, so no higher incoming moment is needed.
- The scale factors are $\alpha^{-1}$, $1$ and $\alpha^{b/2-2}$. They give a net $\alpha$ on the plane and at worst $\alpha^{-1}$ on the torus.
- The weight at scale $R$ is supplied by the new leg kernels. The fourth moment therefore enters and leaves each step with the same index and one fixed constant. It does not accumulate, because (18) contracts $w_j$.

**§5.** The substitution $P_R\psi$ is exact because $P_R=1$ on the support of $\chi_R$. With $C$ and $M$ in Fourier space, $1-CM=(1-\chi_RZ_i/D)/(1-\chi_RZ_{i-1}/D)$ and the new covariance is $\chi_R/(D-\chi_RZ_i)$. The torus error $E_i$ contains all of $K^T-\Pi K$, so plane jets on the torus are exact bookkeeping. Formula (15) telescopes as stated, also for $J_*=0$.

**§6.** The order is $r_0,\chi,z_*$, then $h$, $\alpha_h$, $\delta$, $b$, $M_0$, $M_1$, $M_2$, $\lambda_*$. No later choice enters an earlier one. The relevant quadratic inside $E$ grows by $c\delta^{-1}$ per step, and its allowance $t_j$ grows by $\delta^{-4}$. Hence $(c+1)\delta^3\le1/2$ closes the third line of (18). The source costs $\delta^3c_\delta M_0$, which the choice of $M_2$ absorbs. At the last scale $t_j\le1$, so $E$ stays in the ball.

**§7.** Regrouping at equal $Z_j$ gives (20), and the term $U_{r_0}^T(0)$ vanishes. Each difference in (21) is smooth and supported in $\delta r_j\le R\le2r_j$, so the image sum applies. The errors sum to $(A/d^2)\sum_j(r_jd)^{-2}$, which is geometric from its last term, so there is no logarithm. The missing plane tail is $O(Ar_{J_*}^2)$. In the terminal block the smallest momentum is at least $\pi/\max(L,\beta)$, from time in the R trace and from space in the NS parity trace. Its mode count is bounded in terms of $s$ and $\delta$. The trace ratio is entire in $\lambda$ and has the same Taylor coefficients as the analytic right side, so they agree on the disc.

**§8 (opinion).** Reality of $B$ follows since $A|\operatorname{Im}B|\le C_s|\lambda|$ and $A\to\infty$. The hypotheses of PR111.4 are then met at $u=s,2s$. The scope section is accurate.

## Numerical checks

These are my own scripts and were not committed. They support identities and scaling and prove no estimate.

| Check | Result |
|---|---|
| Tree formula against all connected pairings, arities $(2,2,2)$, $(4,2,2)$, $(2,4,4)$, $(4,4)$, random complex covariance | Relative error at most $2\cdot10^{-15}$ |
| Gaussian update with the determinant, six generators, random quartic and sextic | Relative error $4\cdot10^{-16}$ |
| Shell Fourier mass over $r$, $\delta=1/8,1/32,1/128$ | $0.387,0.428,0.438$ on the plane. At most $0.60$ on tori at the scale limit |
| Largest $\lvert C^T-C\rvert(rd)^4/(r(1+r\lvert z\rvert)^4)$, $\delta=1/8$, $rd=8$ to $64$, three characters | At most $249$, with no growth between $rd=32$ and $64$. The plane was replaced by a much larger torus |
| Arity four with offsets $0,1,2,3$, Monte Carlo at $R=0.19,0.095,0.0475$ | $4.9(5),\ 1.12(13),\ 0.276(27)$, so order $R^2$. Without antisymmetry there is no gain |
| Arity two remainder, fourth moment, including displacement $40$ | Consistent with $c\alpha^2(1+r\lvert y\rvert)^4$ |
| Second-order coefficient of the log trace, Wick sums against exact spectra, $n=2,4$, $u=1,2$ | The differences between spin structures agree to all four decimals printed |

The second order is the sharpest test of (T). Below are the differences between spin structures of the $\lambda^2$ coefficient. No bulk term has to be fitted, and a logarithm or a power of $n$ would show.

| $u$ | Difference | $n=8$ | $n=16$ | $n=24$ | $n=32$ |
|---|---|---|---|---|---|
| $1$ | $(-,P)-(-,A)$ | $-10.1735$ | $-10.2440$ | $-10.2571$ | $-10.2617$ |
| $1$ | $(+,A)-(-,A)$ | $-3.4859$ | $-3.5228$ | $-3.5296$ | $-3.5320$ |
| $2$ | $(-,P)-(-,A)$ | $-1.7118$ | $-1.7165$ | $-1.7174$ | $-1.7177$ |
| $2$ | $(+,A)-(-,A)$ | $-0.2036$ | $-0.2300$ | $-0.2349$ | $-0.2366$ |

The bulk second coefficient fitted from the two largest sizes is $0.01186$ at both $u=1$ and $u=2$, as one common $B$ requires. From exact spectra at $n=2,4,6$ and $\lambda=0.02,\pm0.05,0.1$, the same differences and the combination $\log F(2s)-2\log F(s)$, each divided by $\lambda$, stay bounded and settle with $n$.

## The step I trust least

The comparison (8), with the third line of (18). All finite-size control rests on it, because $E$ contains a relevant quadratic that is never subtracted. It needs one fourth power of $1/(rd)$ from a single marked pair, and a linear constant free of $\delta$. I checked both separately and found them correct. The margin in clarification 6 makes me more confident.

## Outside this review

- The proofs of F7.1, PR95, PR108 and PR111.1–PR111.4. I checked that their statements cover the uses made here.
- The size of $\lambda_s$, $C_s$ and $N_s$, strong coupling, and limits in which $s$ varies with $n$.
- Conditions (I), (II) and (III) of PR1 and the heat bound at small $s$, which the study does not claim.
- Numerical checks at third order and above beyond $n=6$. I ran no test suite.
