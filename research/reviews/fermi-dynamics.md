# Review of `research/fermi-dynamics.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied the proof idea for W21 in a coordinator brief. The referee rederived every step and wrote the study, so this is a referee pass on the idea and not an independent review of the written proof. Consulted were [AGENTS.md](../../AGENTS.md), [the Fermi-sea bank](../fermi-bank.md), Theorem W19 items 1, 3 and 5 and its power-law corollary, [E1](../energy.md) and the register. [W19′](../fermi-width.md) was not used. Nothing in `archive/` was used.*

## Verdict

**The idea is sound and W21 items 1 to 8 are proposed with proofs.** The brief's mechanism is right. Near both Fermi points the exact W19 unitary is a dilation by two with phase exactly one, creation and annihilation operators on those modes are intertwined by the wedge isometry with filled detail pairs, and finite bands of words map onto bands. Three points needed repair or sharpening, and one consequence is stronger than the brief expected. **W21 must stay proposed until a model other than Opus reads the study.**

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

Proposed. The coordinator should obtain a reading by a model other than Opus before W21 is marked reviewed. W21 depends on W19 and, for item 8 only, on E1.
