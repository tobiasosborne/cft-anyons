# Checks on strips and junctions

*15 December 2026. Writer's record for [L4](../strip-junctions.md), by Claude Opus 5.5. An independent check follows the initial record.*

## Numerical checks

These were run from a scratch script that is not committed. It used `scripts.golden_chain`, `scripts.golden_strings` and `scripts.golden_wavelet` unchanged, with `PYTHONPATH=.` and NumPy dense matrices.

| Item | Check | Sizes | Largest error |
|---|---|---|---|
| 2 | Each block $\Pi^a_iD\Pi^c_i$ commutes with $P_j$, $j\ne i$ | $L=6,8,10,12$, gaps $0,3$ | $1\times10^{-15}$ |
| 2 | $(1,1)$ block is zero | same | exactly $0$ |
| 2 | $C_0^*U^LC_0$ equals the $(\tau,\tau)$ block of $D_L$ | $L=6,8,10,12$ | $1.2\times10^{-15}$ |
| 3 | $\Phi^*\Phi=\Pi^1_i$ | $L=6,\dots,12$ | $4\times10^{-15}$ |
| 3 | $\Pi^\tau D\Pi^\tau=Q-\varphi^{-1}(\Pi^\tau-Q)$ | same | $5\times10^{-15}$ |
| 3 | Multiplicities of $1$ and $-\varphi^{-1}$ are $\dim S(1,1),\dim S(1,\tau)$ | $5,8$; $13,21$; $34,55$; $89,144$ | exact |
| 5 | Block intertwining with cup insertion $J$ | $L=4,6$, every gap | $6\times10^{-16}$ |

**Negative check.** Apply the 24-layer F2 circuit, $\|\Pi^m_{a(i)}GJ-GJ\Pi^m_i\|$ is $0.40$–$1.10$ in the Frobenius norm at $L=4,6$. The dressed refinement does not keep the boundary height. The properties of the ground vector after dropping the crossing gates remain open.

## Limits

No test was added to `tests/`, because this task allowed no code edits. Item 4 is a definitional remark, not a computation. No check concerns spectra in the scaling limit, other module categories or half-$E_8$.

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept L4 for the specified regular module, cut and junctions. For $j\ne i$, even when the height at $i$ enters the coefficient of $P_j$, that height is unchanged. The height projections and $D_L$ therefore all commute with the deleted-bond Hamiltonian. For $c=1$ the fusion-by-$\tau$ matrix from L1 has first column $(0,1)$, with the scalar inner product convention on each simple source. Thus $\Phi^*\Phi=1$ on that strip, and the range projection picks out precisely the unit-channel copies in the other strip. At $c=\tau$ the remaining copies carry the other scalar and interior bonds act on the right-hand multiplicity space. This proves the module and spectral assertions, including multiplicities. Closing the pinned channel makes the endpoint factors cancel, whereas the other two junctions change the height at the mark. The restriction on an open segment in item 4 uses unchanged cut heights and no additional boundary degrees of freedom.

Retained heights are unchanged under $J$, including a gap just after an inserted cup. Conjugating the loop and the two height projections using these identities proves item 5. The remark about keeping only gates on interior bonds is an immediate application of item 2. I checked the small cases independently and distinguished the original Frobenius norm (maximum 1.102) from the operator norm (maximum 0.423 rounded up). The latter cannot exceed one here. Tests are now committed for these claims. The boundary dynamics and strip scaling questions remain open.
