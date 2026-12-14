# Review of `research/insertion.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of H20 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [disk.md](../disk.md) and [parity.md](../parity.md). The companion H18 and H19 notes were not read. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| H20 | **Accepted** as the uniform lower bound $\|\Pi\Omega\|\ge\epsilon_1e^{-19\delta}$ for $2N\ge20$. The step to H19 is conditional on definitions not read. |

## What was checked

- **Indexing.** Flip $U_i$ moves $a_i$. The event fills $a_t,\dots,a_{t+6}$ and the five operators $U_{t+1},\dots,U_{t+5}$ vanish on it. The block $a_{t-6},\dots,a_{t+12}$ has seventeen interior flips, two endpoint flips and $2N-19$ exterior flips. The flips at $t+11$ and $t+13$ differ by two, so interior and exterior sums commute, also at $2N=20$ where the exterior sum has one term.
- **Signs.** The entries of $U_i$ are nonnegative, the endpoint term only adds nonnegative entries, and $\Omega>0$ by [H14](../parity.md). So $e^{sL}\ge e^{sL_{\rm in}}e^{sL_{\rm out}}$ holds entrywise.
- **Fibres.** The interior block depends on $(b,c)$ only, so there are finitely many matrices whatever $N$ is. The floor uses $\ell^1\ge\ell^2$ on nonnegative vectors.
- **Connectivity.** The slide $x,y,z,y\to x,y,x,y$ is a legal flip, and a backtrack-free walk on a tree is geodesic, so the canonical form is unique. Existence of an event walk needs $d(b,0)\le6$ and $d(6,c)\le6$ with even parity, which holds since the diameter is $6$.
- **Energy.** $U_i^2=\delta U_i$, so $\|U_i\|=\delta$ and nineteen omitted terms cost at most $19\delta$. The Cauchy–Schwarz and Jensen steps are valid for the symmetric $L_{\rm out}$.

## Corrections to the brief

1. The loop value and the floor were both called $\delta$. The study calls the floor $\epsilon_s$.
2. The bound needs $2N\ge20$, since at $2N=18$ the two endpoints coincide.

## Not checked or not claimed

- That $f_6$ of H18 is the orthogonal projector onto the common kernel, and the identity of H19. The bound reaches H19 only through these.
- Anything about rescaled energy windows or field identification. The constant is far from sharp.

## Diagnostics, not proofs

Breadth-first search over interior flips confirmed connectivity for all $16$ even endpoint pairs, with an event walk in each. At $2N=12,16,20$ the weight $\|\Pi\Omega\|^2$ was $1.4\times10^{-11}$, $7.3\times10^{-11}$ and $1.3\times10^{-10}$, consistent with the bound and no evidence of decay. Numerics do not stand in for the proof.

## Integration check

Astra checked the two end positions at the shortest allowed length, the slide with fixed endpoints and the norm estimate fibre by fibre. The inequality for exponentials is entrywise in the positive basis. H18 characterises $f_6$ by the common kernel and H19 proves the fluctuation identity, so both inputs to the corollary now hold. H20 is accepted. No bound on a low-energy spectral projection follows.
