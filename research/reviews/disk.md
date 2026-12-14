# Review of `research/disk.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of H16 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [parity.md](../parity.md), [two-edges.md](../two-edges.md), [ade.md](../ade.md) and [local-tests.md](../local-tests.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| H16 | **Accepted with corrections**, for connected bipartite trees, the sign $-\sum_iU_i$ and words in the $U_i$. The corrections below are in the study. |

## What was checked

- **Regions.** Chords and gaps alternate along each region, so degree equals the number of gaps and the degrees sum to $2N$. Neighbouring gaps lie in adjacent regions. Consistent configurations are exactly graph maps from the dual tree to $G$, and each sector has one.
- **Paired bond.** The factor $\sqrt{d_b}$ and $\sum_{b\sim a}d_b=\delta d_a$ give $U_iv_P=\delta v_P$. This is the only place the Perron vector is used.
- **Reconnection.** $A\ne C$ because the dual graph is a tree. The new regions and their degrees were rederived, including $l=2$, where the residual region becomes a leaf. The labelling map is a bijection onto configurations consistent with $P'$, with inverse fixed by the surviving gap of $B$. The weight ratio is exactly $\sqrt{d_bd_{b'}}/d_a$.
- **Irreducibility.** Odd-bond moves commute in their effect on chords already made, so any $P$ reaches a positive multiple of $P_0$. Every point of $\mathcal O$ is reachable from $P_0$ by definition.
- **Perron step.** A nonnegative nonzero eigenvector of an irreducible nonnegative matrix is its top eigenvector. Strict positivity of $\Omega$ from Step 1 makes $\langle\Omega|J$ strictly positive, which is what pins it to $l$. Injectivity of $J$ is never used.
- **Tree hypothesis.** Rooting at a leaf makes H14 Step 2 work for any tree. The terminal walk in each sector alternates between the leaf and its neighbour.
- **Half-$E_8$.** H12 gives the even $E_8$ walks with Pasquier entries, and expectations of words are invariant under the identifying unitary. $A_{29}$ has $\delta=2\cos(\pi/30)$, the same as $E_8$.

## Corrections to the brief

1. *Reference matching.* Odd bonds send any $P$ to the matching of odd bonds, not to an arbitrary adjacent matching. The study takes that matching as $P_0$. With the even-bond matching one round is not enough.
2. *Rotation.* The orbit is closed under rotation because $P_1\in\mathcal O$. That needs saying before the rotation can act on $r$ and $l$.
3. *Convention.* A constant shift between the bond labels of H12 and those here is absorbed by the shift invariance, so the half-$E_8$ statement needs no convention check.
4. *Scope.* The result covers words in the $U_i$ only. Local height observables are not words and do differ between graphs.

## Attempts to break it

- *Spectra.* The ground energies agree, but the gaps differ by a factor about sixteen at $2N=8$. The result says nothing about excited states, and the study claims nothing.
- *Small rings.* At $2N=2$ both bonds act on the single chord and every step holds.
- *Cycles.* The intertwining needs only a positive Perron vector. On a graph with cycles Step 1 may fail, so the study leaves it open.

## Diagnostics, not proofs

$E_8$ and $A_{29}$ in both sectors for $2N=4,\dots,10$. Twelve words agree to $10^{-12}$ across graphs, sectors and the shift. At $2N=8$ the matching set has $14$ elements, $U_iJ=J\hat U_i$ holds to $10^{-13}$, $Jr$ coincides with $\Omega$ and the formula $l\hat w r/lr$ reproduces a word.

## Not checked

- Unitarity of $\mathcal B_A$ and H12 itself, inherited.
- Any literature on link patterns or height models. Novelty is not assessed.
- The positive sign and graphs with cycles.

## Integration check

Astra checked the two reconnection cases and the positivity of $Jr$ and $\langle\Omega|J$. The orbit contains the rotated pattern by applying all even bonds. The diagonal similarity in [the exact finite test](../../tests/test_disk.py) converts the ratio of disk weights to $d_{b'}/d_a$, with no square roots. The proof uses the negative sign and does not identify the full spectra. H16 is accepted.
