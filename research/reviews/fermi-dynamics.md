# Review of `research/fermi-dynamics.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the proof idea for W21 in a coordinator brief. The referee rederived every step and wrote the study, so this is a referee pass on the idea and not an independent review of the written proof. Consulted were [AGENTS.md](../../AGENTS.md), [the Fermi-sea bank](../fermi-bank.md), Theorem W19 items 1, 3 and 5 and its power-law corollary, [E1](../energy.md) and the register. [W19′](../fermi-width.md) was not used. Nothing in `archive/` was used.*

## Verdict

**The idea is sound and W21 items 1 to 8 are proposed with proofs.** The brief's mechanism is right. Near both Fermi points the exact W19 unitary is a dilation by two with phase exactly one, creation and annihilation operators on those modes are intertwined by the wedge isometry with filled detail pairs, and finite bands of words map onto bands. Three points needed repair or sharpening, and one consequence is stronger than the brief expected. ~~W21 must stay proposed until a model other than Opus reads the study.~~ *(stale, a second model has read it, see the [second review](#second-review-sonnet-55-15-december-2026) below)*

## What was checked

- *Four cases.* For $k=\sigma\frac\pi2+\frac{2\pi j}n$ the Bloch point is $\theta=8\pi|j|/n$ for $j>0$ and $2\pi-8\pi|j|/n$ for $j<0$. The labels are $a=1,0,-1,-2$ for $(+,+),(+,-),(-,+),(-,-)$, with $m=1$ for $j>0$ and $m=\sigma_x$ for $j<0$. The images $\hat\psi_2,\hat\psi_1,\hat\psi_{-2},\hat\psi_{-3}$ have $\kappa=\sigma\frac\pi2+\frac{2\pi j}{2n}$ in all four cases. The Bloch normalisations agree, so the phase is one with no further convention.
- *Window.* The brief said $g$ is constant near the endpoints. The precise condition is $8\pi|j|\le\varepsilon n$, where $g$ is flat on intervals of length $\varepsilon$. The window grows linearly in $n$, so a fixed label enters it after finitely many steps and stays.
- *Wedge intertwining.* $a(Pf)\omega=0$ because $Pf$ is orthogonal to the detail slots, and the antiderivation rule gives $V a(f)=a(\tilde QPf)V$. The filled pairs sit to the right, and with $n/2$ even factors their position does not matter.
- *Energies and exhaustion.* $e_n(j)=\frac n{2\pi}\sin\frac{2\pi|j|}n$, with $|j|-\frac{2\pi^2}3|j|^3n^{-2}\le e_n\le|j|$ and $e_n\ge\frac2\pi|j|$ since every momentum is within $\pi/2$ of a Fermi point. A level $\le\Lambda$ uses at most $\pi\Lambda$ letters with $|j|\le\pi\Lambda/2$.
- *Units.* $D_n=\frac n{4\pi}(H_n-E_n)$ with $v=2$ makes $t$ the angle on a circle of circumference $2\pi$ at light speed one. Lattice time is $\tau=nt/4\pi$, and heat at $t$ is lattice inverse temperature $nt/4\pi$.
- *Bottom holes.* $k=\pm\pi/n$ map to $\pm\pi/2n$ with phase one. The two-hole vector has $D_n$-eigenvalue $\frac n\pi\cos\frac\pi n$.
- *Direct limits.* The two-sided comparison $U$, $U'$ was checked against $J_j=J_{j+1}V_j$, and $\|UJ_j-J^G_j\|$ is bounded by the tail of the step errors.

## Corrections to the brief

1. *Levels.* In the even sector every word has an even number of letters, so the limit levels are the integers. "Away from levels" means $\Lambda\notin\mathbb Z$.
2. *Projectors.* For the exact tower they do not merely converge. $J_iP_{n_i,\Lambda}J_i^*$ is constant from some scale on. Norm convergence, with the tail rate, is what survives for the circuit tower.
3. *Heat is better than expected.* $J_ie^{-tD_{n_i}}J_i^*\to e^{-tD}P_{\rm phys}$ in norm on the full limit for each $t>0$, with no summability argument, because the band and the limit share an eigenbasis. As $t\downarrow0$ the limit is $P_{\rm phys}$ strongly and not in norm.
4. *Dynamics is worse off the physical subspace.* The brief asked only for convergence on the physical subspace, which holds. Off it the unitary dynamics does not converge strongly. On the two bottom holes the matrix element is $e^{-itc_{n_i}}$ with $c_n\approx n/\pi$, which converges only when $tn_0/2\pi^2$ is a dyadic rational. This is the honest content of "lost heat". The heat sees the vector and kills it, while the dynamics only spins its phase faster.
5. *Wedge constant.* At coarse size $n$ the inputs have at most $3n/2$ particles, so $\|V^G_n-V_n\|\le\frac32n\delta_n$. The brief's $n\delta_n$ is right up to this constant. The price of a bound on the whole Fock space is a factor $\sqrt n$ over the vacuum bound of W19 item 4. So power-law blocks need $k\beta>1$ here instead of $k\beta>\frac12$ there.
6. *Graph errors.* $O(n^3\delta_n)$ is correct, with $\|D_n\|\le n^2/2\pi$, but the theorem does not need it. The unitary of direct limits needs only $\sum n_i\delta_{n_i}<\infty$, and heat and dynamics transfer through bounded functional calculus.
7. *E1.* (N) fails on the full limit, by exactly $\|\xi\|^2-\|P_{\rm phys}\xi\|^2$. E1's conclusion that $J_ne^{itA}J_n^*$ converges strongly on all of $\mathcal H$ fails too, by correction 4. On the finite-energy inductive system, with band cutoffs rising slowly, (M), (N) and (C$_R$) hold for the single lapse $p=0$ and E1 applies.
8. *Parity.* Single letters leave the even sector, so the step isometry is defined on the full Fock spaces and restricted afterwards.

## Attempts to break it

- *Modes near $0$ and $\pi$.* They also lie in flat pieces of $g$ but are dilated about $0$ and $\pi$, not about the Fermi points. A first numerical run that tested only $\theta$ failed on them, as it should. The window is about $|j|$, not about $\theta$.
- *A band label outside the window at the start.* Such words are first mixed with detail modes. The theorem starts each band only at $n_\Lambda$, so nothing is claimed for them before that.
- *Phase drift.* Different phase conventions for the fine vacuum would give a scale-dependent global phase. Fixing $\Omega_{n_{i+1}}=V_i\Omega_{n_i}$ removes it once and for all, and item 2 then carries no other phase.

## Not checked

- Items 2 to 8 were not tested numerically.
- The W19 inputs used are items 1, 3 and 5(a) of Theorem W19 and its power-law corollary. They are not re-proved here.
- Whether the W19 circuit can be chosen periodically at every scale, which would give exact rotation covariance of the circuit tower.

## Status

*(stale, replaced by the verdict of the second review below)* W21 depends on W19 and, for item 8 only, on E1.

## Second review (Sonnet 5.5, 15 December 2026)

*Referee Sonnet 5.5, a different model from Opus 5.5, who wrote the study and the first review, and from GPT-6.3 Astra, who supplied the idea. Read were [AGENTS.md](../../AGENTS.md), the README, the overview, the register, the study, the first review, [W19](../fermi-bank.md) with its reviews and [E1](../energy.md) with its statement and proof. Nothing in `archive/` was used and no scratch file of an earlier pass was used. The numerical checks come from new scripts written from the definitions. They are kept outside the repository and are not evidence for any proof.*

### Verdict

**W21 items 1 to 8 are accepted as repaired.** No mathematical error was found. Four shortcuts were tightened and one remark on scope was added. The result depends on W19, which this reading accepts with its own repairs, and for item 8 on E1.

| Item | Verdict |
|---|---|
| 1 Exact window | **Accepted.** Phase one is exact and was reproduced to $3.2\cdot10^{-15}$. |
| 2 Words | **Accepted.** |
| 3 Energies | **Accepted.** No violation for $n$ up to $1024$. |
| 4 Bands | **Accepted.** The condition $4\pi^2\Lambda\le\varepsilon n_\Lambda$ is stronger than needed and harmless. |
| 5 Finite-energy limit | **Accepted.** |
| 6 Lost heat | **Accepted with a repair.** The step from $\mathrm{dist}(2^ix,\mathbb Z)\to0$ to a dyadic rational is now proved. |
| 7 Local banks | **Accepted with a repair.** The identity $U'J^G_m=J_m$ was written as an equality and holds only up to the tail. Initial scales may use the exact map. |
| 8 Reading of E1 | **Accepted with a scope remark.** It restates 5(a) and 5(c) and tests none of the commutator hypotheses of E1. |

### What was checked

- *Window table.* For $k=\sigma\frac\pi2+\frac{2\pi j}n$ the point $\theta$, the label $a$, the value of $m$ and the image $\hat\psi_b$ in all four cases, and that $\kappa_b=\sigma\frac\pi2+\frac{2\pi j}{2n}$ in each. The Bloch normalisations $\sqrt L/2$ and $\sqrt L/\sqrt8$ agree with the factors $L/\sqrt n$ and $L/\sqrt{2n}$. Numerically $\|QP\phi^{(n)}_{\sigma,j}-\phi^{(2n)}_{\sigma,j}\|\le3.2\cdot10^{-15}$ for every window label and for $k=\pm\pi/n$ at $L=8,16$.
- *Wedge map.* $a(Pf)\omega=0$, the antiderivation rule and the evenness of $\omega$ give $V_na^\sharp(f)=a^\sharp(\tilde QPf)V_n$. Applied letter by letter with item 1 this gives the word identity with phase one, once $\Omega_{n_{i+1}}:=V_i\Omega_{n_i}$.
- *Energies.* $e_n(j)=\frac n{2\pi}\sin\frac{2\pi|j|}n$, its three bounds, the bound on the number and size of letters, and the integrality of $\sum|j_s|$ in the even sector.
- *Bands.* The exclusion argument of item 4. A word with $D_n\le\Lambda$ has $|j_s|\le\pi\Lambda/2$, so the lower bound for $e_n$ applies, and $\sum|j_s|\ge\lfloor\Lambda\rfloor+1$ would give $D_n>\Lambda$. The range of $P_{2n,\Lambda}$ lies in that of $V_n$, so there is no leakage into the band from outside it.
- *Limit.* $J_iP_{n_i,\Lambda}J_i^*=J_{i+1}P_{n_{i+1},\Lambda}J_{i+1}^*$, the spectral decomposition of $D$, and the norm estimate of 5(a). The decomposition holds on all of $\mathcal H$ because $P_\Lambda\mathcal H\subset\mathrm{ran}\,J_i$ once $n_i\ge n_\Lambda$. Items 5(b) and 5(c) follow.
- *Units.* The Fermi velocity is $2$ since $\frac{d}{dk}(-2\cos k)=2$ at $\frac\pi2$. Then $\tau=nt/4\pi$ and the angle swept is $2\pi v\tau/n=t$. The heat is at $\beta=nt/4\pi$, that is $t=2\pi\cdot2\beta/n$. $D_n$ is dimensionless and its first excitations are the half-integers of the Neveu–Schwarz sector, integers in the even sector.
- *Two holes.* $k=\pm\pi/n$ is the label $(+,\,-(\frac n4-\frac12))$ and its mirror, not a window label of item 2, which is why item 1 has the extra clause. $D_n=\frac n\pi\cos\frac\pi n$ was confirmed by brute force at $n=16,64,256$. The phases $e^{-itc_n}=e^{-i\alpha2^i}+O(t/n_i)$ with $\alpha=tn_0/\pi$ follow from $0\le\frac n\pi(1-\cos\frac\pi n)\le\frac\pi{2n}$.
- *Comparison of limits.* The sequence $J^G_mV_{m\leftarrow j}\xi$ is Cauchy with increments bounded by $\eta_m\|\xi\|$ and the factor $\frac32n$ is the particle number $p+\frac n2\le\frac{3n}2$. $U$ and $U'$ are mutually inverse isometries. The transfer inequality $\|J^G_iTJ^{G*}_i-UJ_iTJ_i^*U^*\|\le2\|J^G_i-UJ_i\|\|T\|$ holds for contractions $T$. The bound $\|D_n\|\le n^2/2\pi$ and the constant $\frac{15}{4\pi}$ are right.
- *E1.* Strong convergence $J'_ie^{-D_{n_i}}J'^{*}_i\to e^{-D}$ on $\mathcal H_{\rm phys}$ follows from 5(a) and $P_{\Lambda_i}\uparrow P_{\rm phys}$. (N) holds on $\bigcup_\Lambda P_\Lambda\mathcal H$ by the sufficient condition of E1. (C$_R$) holds for $r\ge1$ because $H_n$ commutes with $P_n$ and for $r=0$ with $c=1$. On the full limit $\ker X_0=\mathcal H_{\rm phys}^\perp\ne0$, which is what E1 Step 1 forbids under (N).

### Attempts to break it

- *Two holes.* A single hole is odd and is not in $\mathcal F_n$. The same argument applies to any even set of modes at fixed distance from $k=0$ or $k=\pi$, since they are dilated about $0$ and $\pi$ with phase one and stay at fixed index. So $\mathcal H_{\rm phys}^\perp$ is infinite dimensional. This is a remark and not a claim of the study.
- *Phase.* A convention that multiplies each mode by a scale-dependent phase would change item 2 and not the heat. The exact bank has phase one for every window label at once. The fixing $\Omega_{n_{i+1}}:=V_i\Omega_{n_i}$ is consistent with the W19 corollary after its repair, in which $\lambda_j$ multiplies $\Omega_{N_j}$.
- *Dyadic criterion.* The first text said that $\alpha2^i\to0$ modulo $2\pi$ "means" that the digits are constant. This needs the step now written. If two consecutive digits after the point $p$ differ then $\{2^px\}\in[\frac14,\frac34]$. A Liouville-type $x=\sum2^{-k!}$ has $\mathrm{dist}(2^ix,\mathbb Z)$ near $\frac12$ at infinitely many $i$, so it is excluded.
- *Window labels at the start.* Labels outside the window at scale $n_0$ are mixed with detail modes, and nothing is claimed for them before $n_\Lambda$. This is consistent with 5(a), which is an operator-norm statement on all of $\mathcal H$ and needs no knowledge of those vectors.
- *Small scales.* The circuit needs $\ell\ge2$ and $L\ge2\ell$. The theorem needs only the tail of the scales, so finitely many scales may use $\tilde Q_n$.
- *E1.* The finite-energy reading satisfies E1 trivially. It would not survive a second lapse, such as a Koo–Saleur mode, and the study says so.

### Limits of this review

- Items 2 and 4 to 8 were not tested in a many-body space. The words are determinants, and the identity of subspaces $\tilde Q(P(S_n\ominus A\oplus B)\oplus\mathfrak d)=S_{2n}\ominus A'\oplus B'$ follows from item 1 and W19 item 1, but no word was applied numerically.
- W19 items 1, 3, 5(a) and 5(b) and the power-law corollary were taken from [the second review of W19](fermi-bank.md#second-review-sonnet-55-15-december-2026). Item 7 inherits the vacuous constants of W19 for any size that can be tested.
- E1 was read for its statement and for Steps 1 and 2. The remaining steps were not rechecked here.
- No statement outside $\mathrm{Vec}_{\mathbb Z_2}$, the neutral sector, $4\mid n$ and doubling is covered. No local net, field or Virasoro statement is made or implied.

### Consequences for other studies

- Numbering and definitions are unchanged. W21 is cited by [fermi-routing.md](../fermi-routing.md) only as motivation and nothing there needs to change. The heat statement 5(a) and the lost-heat vector of item 6 are exactly what W22 repairs by routing every mode to a Fermi point.
- The register row of W21 reads "The first bank preserves low particle–hole words but loses part of the Hilbert space in the limit of the heat operators". That is accurate. Its scope sentence lists W19 and E1 as dependencies, which is right. Whether to change the status is for the coordinator.
