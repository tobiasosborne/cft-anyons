# Independent referee report on PR50

19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Reviewed [pressure-stability.md](../../reconstruction/pressure-stability.md), by Sol according to the review brief (the draft names no author), at SHA-256 `371c6691845cd946fda3baf6435bad58ca23b6955168cc14ef81aebcd93764fa`, against repository revision `989c3008b3123f5a62bea5e4756251beed4474ae`. Analytic review only, with no numerical check.

**Verdict.** Pass as written. PR50.1, PR50.2 with its neutral consequence, PR50.3 and the pressure statements of §4 hold on their stated hypotheses. No step of the proof was added or repaired. There is no blocking finding. Four wording repairs are listed below. One proposed addendum on sharpness is kept separate, and the verdict does not depend on it.

**What is established.** PR50 is a transfer theorem. If interactions $x_n$ pass the tests at size $n$ and approach a limit $x_0$ inside an admissible family with two-sided pressure control, then the fixed interaction $x_0$ passes. In a region of affine bulk pressure, a testing cost with infimum zero and uniform cylinder slack is attained.

**What is not.** No new interaction is shown to pass. The existence of approximately passing interactions, the uniform slack and the pressure estimate are all inputs. PR0 is open for every input for which it was open before.

**Inputs used.** All imports are tracked, unmodified at the base and marked reviewed in the [register](../../README.md). They were read at these SHA-256 prefixes and not refereed again: [PR1](../../reconstruction/principle.md) `bc563a85`, [PR10](../../reconstruction/pressure.md) `9da4ce95`, [PR11](../../reconstruction/windows.md) `5c96d3f2`, [PR14](../../reconstruction/families.md) `85d6f01f`, [PR15](../../reconstruction/coexistence.md) `eaf88a70`, [PR47](../../reconstruction/neutral-pair.md) `d139b9c7`, [PR48](../../reconstruction/neutral-tests.md) `5ecf204e`, [PR49](../../reconstruction/variational-selection.md) `e1fc29f3`, [A70](../../charged-spectators.md) `58795f4a` and [L83](../../local-time-limit.md) `eed15b31`. The finite estimates of PR10 and the uses of PR48–49 were checked again at the points named below.

## §1, PR50.1

- **⟨1⟩1.** The constant in T-B (3) was traced. In T-B step 4 the two rings are compared with one word whose profile is fixed. The error is at most a multiple of $\|A(x)\|/n^2$, and the faithfulness threshold depends on $Y$ alone. One $K_0$ therefore serves the closed ball. The mesh thresholds in T-A depend on $x$, but they disappear in the fixed-size mesh limit. The identity $F_l=l(\Lambda_l-lf)+l^2(f-f(0)-q)$ gives the bound $K_0+C^2M$. Convexity is that of a supremum of affine functions.
- **⟨1⟩2.** Both secants have denominators at least $r_n$, so the slope bound is $2(K_0+C^2M)/r_n$. The step needs values of $F_l$ at $+2r_n\xi_n$ and at $-2r_n\xi_n$. This is where two-sidedness enters.
- **⟨1⟩3 / ⟨2⟩1.** The identity $D_l(\pm r_n\xi_n)=D_l(0)+(F_l(\pm r_n\xi_n)-F_l(0))1\mp r_nV_l$ was recomputed, including the centring $l\cdot l\,q$. Positivity at both endpoints holds on the whole joint space, because $\Lambda_l$ is the common top. With $B=K_0+C^2M$ this gives $\pm r_nV_l\le D_l(0)+2B$.
- **⟨1⟩3 / ⟨2⟩QED.** The relative form norm of $D_l(x_n)-D_l(0)$ is at most $\epsilon_n(2B+\max(1,2B))$. The endpoint bound $D_l(\pm r_n\xi_n)+1\le K_1Q_l$ follows from the same identity.
- **⟨1⟩4.** For $0<|m|<l$ the weights $1\pm g_j/2$ have mean one, and the left side of T-B (2) is exactly $D_l\pm H_{m,l}/2$. The right side is at least $-K'm^2$, uniformly on the ball. The bound $\pm H_{m,l}\le2D_l+K_2m^2$ then covers every Fourier density at $0$ and $\pm r_n\xi_n$, in all punctures. Cosine and sine are treated separately before the complex mode is formed.
- **⟨1⟩QED.** A mode with $0<|m|<l$ carries no scalar, so it is affine in $x$. The factor $\epsilon_n$ is therefore exact. Aliases are excluded here and enter later only through (II).
- **Domains.** Every space at fixed size is finite-dimensional. There is no domain issue, and no limiting form is used.

## §2, PR50.2

- **Inputs.** Both strict purities supply the stated heat and gap. The unit version gives $Z_W\le\sum_zd_z^2Z_1$ through T-A, and a gap only in the unit puncture. No joint gap is assumed or inferred from it.
- **⟨1⟩1 / ⟨2⟩1–3.** The inequalities $(1-K\epsilon_n)Q_l\le1+D_l(x_n)\le(1+K\epsilon_n)Q_l$ hold block by block. They give $Z^0_{W,n}(2b_0)\le e^{2b_0}Z^{x_n}_{W,n}(b_0)$ at every large even $n$. The gap passes from $x_n$ to $0$ at $l=n$, and then from $0$ back to $x_n$ at every comparable $l$.
- **⟨1⟩1 / ⟨2⟩QED.** The order matters and is correct. T-C step 2 compares two rings with one transfer matrix, so it cannot be applied to an interaction that moves with $n$. The draft applies it at $x=0$ and returns to $x_n$ by the form bound. T-C step 2 uses only a fixed-time trace bound, not the second cylinder ratio.
- **⟨1⟩2.** With $P_l=Q_l^{1/2}(1+K_l)Q_l^{1/2}$ both inverse estimates are correct. In the telescoping sum the weight $Q_l^{1/2}$ always meets either the inverse difference or a factor $P_l^{-1}$. The function $e^{-s(1/y-1)}/y$ extends continuously by zero, so the weighted polynomial approximation works. The unweighted assertion also covers complex functions, as needed for $\Phi_\tau$.
- **⟨1⟩3 / ⟨2⟩1.** The rank of the cutoff heat is bounded at fixed $E$, so operator-norm convergence gives trace-norm convergence. The size limit precedes $E\to\infty$.
- **⟨1⟩3 / ⟨2⟩2.** The energy of $\Omega_l(x_n)$ in $D_l(0)$ is at most $K\epsilon_n/(1-K\epsilon_n)$. Only the unit gap is used, since both grounds lie in the unit puncture. The form distance splits exactly because $D_l(0)\Omega_l(0)=0$.
- **⟨1⟩4 / ⟨2⟩1.** The spatial logarithm is correct, with $F_1(2n,b_-n)$ read at scaled time $b_-/2$. The linear terms cancel, since $n\cdot2n\,q-2n\cdot n\,q=0$. What remains is $O(\epsilon_n)$ at $l=n,2n$. Both lengths use the same $x_n$.
- **⟨1⟩4 / ⟨2⟩2.** The bound is the trace-norm distance of the two global densities. It therefore covers all effects, including off-diagonal ones, and every segment at once. The window width can be sent to zero afterwards.
- **⟨1⟩5.** In the factorisation each of the three factors is bounded with vanishing difference. This controls the damped output in norm without any bound on the undamped vector.
- **⟨1⟩QED.** Both parts of (III) follow at each fixed harmonic, with one speed. The tail of (P) uses the common (II) on the ball, including aliases, and the cutoff is removed after the size limit. PR1 §4 is then applied to one interaction on all large even sizes. Its rings of $20n$ cells need no further moving comparison.

**Neutral consequence.**

- **⟨1⟩1.** The endpoints $B_{p,n}(s)$ do not depend on $x$ and have norm at most $\sqrt{d_p}$. The multiplier $\Phi_\tau$ vanishes at infinity. The comparison is uniform over coupons, so it survives the maximum.
- **⟨1⟩2.** L83.2 is stated for sequences of Hamiltonians with common constants, so it applies to the moving sequence. The bounds on range, norm and overlap are uniform on the ball.
- **⟨1⟩QED.** The obstruction weights $\beta_{pz}$ are categorical and the probe list is finite, so strict inequalities persist. PR48.2 supplies the joint gap and survival at $x=0$. Neither is assumed at $x_n$.

## §3, PR50.3

- **⟨1⟩1.** With affine pressure the supremum in (1) is zero, so $M=0$ and the radius is fixed. The constant $K$ and the starting size depend on the ball around $x_*$ and not on $j$.
- **⟨1⟩2.** This step handles the absence of a common starting size, and it is sound. The slack $\eta$ and $b_+$ determine a gap that does not depend on $j$, so $j_0$ can be fixed first. The heat and gap of $x^{(j_0)}$ beyond its own threshold give bounds at $x_*$. The form bound carries those back to every nearby $x^{(j)}$ on one schedule. No uniformity across $j$ is smuggled in.
- **⟨1⟩3.** The errors in PR50.2 steps 2–5 depend only on $K\|x^{(j)}-x_*\|/r$, the common heat and gap, and the fixed cutoffs. They are uniform in large size. The window error is also uniform in $\rho$, which allows the order in (4).
- **⟨1⟩QED.** Each limiting defect at $x_*$ is bounded by that of $x^{(j)}$ plus an error independent of $\rho$. The lower limits of both ratios at $x_*$ are at least $1/2+\eta$.
- **Non-assumptions.** The proof does not assume that a minimiser exists at any finite size, or that low-energy spaces are rigid or converge. The attained point comes from compactness of $K$, and the estimates are then proved there.

## §4, pressure conditions and controls

- **⟨1⟩1.** In the quadratic case the supremum is at most a constant times $n^2(2/n)^2$. In the differentiable case $\omega$ is monotone, so the thresholds work between successive values of $k$ and give $M=2$. These are sufficient rates and no optimality is claimed.
- **⟨1⟩2 / ⟨2⟩1.** The commuting sum has top $\sum_iv_i\Lambda_n$ for the single-layer top, including its scalar. The pressure is affine on the open set of positive rates. Sequences $v^{(j)}$ tending to equal rates satisfy (4), so PR50.3 is not vacuous. It returns the point already known from F-A.
- **⟨1⟩2 / ⟨2⟩2.** For small negative $x$ the positive internal bond keeps (R), since only $1+x>0$ is needed there and the boundary turn stays Hermitian. The all-unit gain is $-xn$ over $n$ boundary pairs. A mixed pattern gains at most $\max(0,-x)n$ and starts below the bulk. The formula $f(x)=f(0)+ax+\max(0,-x)$ is correct.
- **⟨1⟩QED.** The two remainders at $\pm2r$ sum to $2r$ for every linear $q$. Hence (1) forces $r_n=O(n^{-2})$ and excludes $x_n=1/n$.

## Attempts to falsify

1. **One-sided control.** On $x\ge0$ the PR49 pressure is exactly affine, and the tests pass along $x_n=1/n$, yet $x=0$ fails PR1 (I). The two-sided hypothesis therefore cannot be weakened to one side. The draft does not do so.
2. **PR49 inside the interval.** PR50.3 applies at interior points. It implies that the cost is bounded below by a positive constant on each compact subinterval of $0<\lambda<\lambda_*$. This agrees with PR49, where the infimum is approached only at the cusp.
3. **The cusp with (1) satisfied.** With $r_n$ of order $n^{-2}$ the theorem still applies, and only to drifts $o(n^{-2})$. The all-unit energy then changes by $n^2x_n=o(1)$, as it should. The addendum shows that a drift of order $n^{-2}$ is too large.
4. **Missing charges.** Absent punctures and extra zero energies in nonunit punctures are compatible with every comparison in §§1–2. Survival is concluded only through PR1 §4 or PR48.2 at the fixed point.

## Suggested wording repairs

None affects a proof.

1. Add $\mathcal D>1$ to the conclusions of PR50.2 and PR50.3 that invoke PR1 §4, whose inputs require it. PR50.1 and the comparisons themselves do not need it.
2. State $c\le1$ and $C\ge2$ when the spatial ratio is compared, because (2) and (3) are used at both $n$ and $2n$.
3. In §4 ⟨1⟩2 / ⟨2⟩1, say that the sequence of rates lies in a fixed compact positive box. PR50.3 does not treat accumulation at a zero rate.
4. Give the neutral consequence and §4 their own output labels for the register, and add the author line.

When PR50 is registered, the sentence in [PLAN.md](../../../PLAN.md) on PR49 that a passing interaction “needs estimates at a single fixed parameter” should be qualified. Moving estimates suffice under the hypotheses of PR50.2.

## Proposed addendum, awaiting review by another model

This is a new statement by the referee. It is not part of the verdict.

**Inputs.** Use the family of [PR49 §1](../../reconstruction/variational-selection.md#1-a-compact-family-with-zero-testing-cost), extended to small negative $x$ as in PR50 §4, with $\kappa_n\to\kappa>0$ as there. Fix $\gamma>0$. Let $n$ be large and even, and put $x_n=\gamma/n^2$, $r_n=1/n^2$ and $Q_n=1+D_n(0)$.

**Output.** The first part of PR50 (1) holds with $M=2$ and $\epsilon_n=\gamma$ for all large $n$, while
$$
 \left\|Q_n^{-1/2}\big(D_n(x_n)-D_n(0)\big)Q_n^{-1/2}\right\|\ge\frac{\gamma}{1+\kappa_n}\longrightarrow\frac{\gamma}{1+\kappa}>0 .
$$
Thus $\epsilon_n\to0$ cannot be replaced by boundedness of $\epsilon_n$ if the relative error is to vanish.

**⟨1⟩1.** The first part of (1) holds with $M=2$.

**Proof.** Take $q(x)=ax$ in the formula of PR50 §4 ⟨1⟩2 / ⟨2⟩2. The remainder is $\max(0,-x)\le2r_n$ on $|x|\le2r_n$, and $n^2\cdot2r_n=2$. The interval lies in the chosen ball for large $n$.

**⟨1⟩2.** There is a unit vector $\psi_n$ with $D_n(0)\psi_n=\kappa_n\psi_n$ and $D_n(x_n)\psi_n=(\kappa_n+\gamma)\psi_n$.

**Proof.** Tensor the all-unit vector of the first layer in its unit puncture with the unit ground of the second layer. Its first-layer energy at $x\ge0$ is $\kappa_n+xn^2$ by PR49 §1 ⟨1⟩2. The second-layer centred energy is zero at every positive rate. The ground energies add by PR49 §1 ⟨1⟩1.

**⟨1⟩QED.** The expectation of the compressed difference on $\psi_n$ is $\gamma/(1+\kappa_n)$ by step 2. Use step 1 and $\kappa_n\to\kappa$.

## Scope of this review

Checked: every numbered step of §§1–4, the uniformity of T-B on the bond ball, the use of T-C step 2, the inputs of PR1 §4 and PR48.2, and the PR14 and PR49 examples. All ten distinct relative links and their anchors in the draft resolve. Not checked: the proofs of the imported theorems beyond the points named, the external inputs of PR14–15 and the other uncommitted drafts. The verdict covers only the bytes with the hash above.

*Signed Claude Opus 5.5, 19 December 2026.*
