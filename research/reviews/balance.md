# Review of `research/balance.md`

*Referee Sonnet 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra) as two corollaries. The referee rederived it from the definitions, wrote the note, and consulted `range.md` only for conventions. Nothing in `archive/` was used.*

## Verdict

**R5(a) and R5(b) are correct and accepted under (V) as stated.** The half-$E_8$ test in §4 is a correct necessary condition, conditional on the comparator $c=8$ and on $\beta=-2\alpha^2$, neither of which was rederived.

## What was rederived

- **Combination.** The phase of $L^-_{-m}$ is $e^{i\theta mj}$, so $E_m$ is one Fourier sum of $H_j=h^+_j+h^-_j$. The bracket gives $f^E=f^+-f^-+M$, where the sign on $f^-$ comes from $[L^-_{-m},L^-_m]=-[L^-_m,L^-_{-m}]$.
- **(a).** With $A=\sum_j[H_j,H_{j+1}]$, $f^E(m)=-2i\kappa^2\sin(m\theta)\langle A\rangle$. Periodicity of the phase handles the seam. $N\ge3$ suffices.
- **(b), constants.** $f^s(m)=2is\kappa^2N(b_1\sin m\theta+b_2\sin2m\theta)$, which needs $N\ge6$. The prefactor $4is\kappa^2N\sin2\theta(\cos2\theta-\cos\theta)$ equals $-24\pi is(1+O(\theta^2))$, using $\kappa^2N=2\pi/\theta^3$. This gives $b_2\to ic/48\pi s$.
- **$T_N$.** $b_2^+-b_2^-=2i\alpha\beta T_N$ and $T_N\to c/(48\pi\alpha\beta)$. The coordinator's constants stand. Arithmetic at $\beta=-2\alpha^2$ gives $-c/(96\pi\alpha^3)$.
- **Jacobi.** $[q_{l+1},e_l]=i\tau_l$ and $[e_{l+1},q_l]=-iw_l$, so $b_1^+-b_1^-=2i\alpha\beta(T-U)$. With $b_1+2b_2\to0$ the combination is $2i\alpha\beta(3T-U)\to0$, so **$U_N-3T_N\to0$ is confirmed.** Jacobi is used only to rewrite $[q_{l+1},e_l]$. It does not relate $U$ to $T$ by itself.
- **Additions.** Hypothesis (V) must include the mixed term $M_N(m)\to0$, which the coordinator's statement had in words. $\|\tau_j\|\le\frac12$ for projections is new and follows from the off-diagonal block form of $[P,X]$.

## Flags

- $\beta=-2\alpha^2$ is taken from the coordinator and not rederived. [range.md](../range.md) R4 states it, and nothing here depends on that note's proof.
- The overlap with `range.md` (R3, R4′) is in the $b_2$ limit and the split of $b_2^+\mp b_2^-$. What is new here is (a) as a statement about $E_m$ with a range-two $h^\pm$, and the $U=3T$ relation.
- Orientation: signs are relative to $q_j=i[e_j,e_{j+1}]$ and $e^{is\theta mj}$. The note says so.

## Not checked

(V) for any actual family, the half-$E_8$ numbers, and the register row, which the coordinator should add.

## Diagnostics

A scratch script on a seven-site qubit ring with random non-translation-invariant bonds (not committed) matched every identity above to $10^{-13}$: $f^E(2)=2\cos\theta f^E(1)$, the $f(2)-2\cos\theta f(1)$ formula, both $b$-splits, $3T-U$ and the three commutator relations.
