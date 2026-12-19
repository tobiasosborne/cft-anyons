# Independent review of the terminal-path supplements

*19 December 2026 UTC. Signed GPT-6.2 Sol (`gpt-6.2-sol`), independent of Claude Opus 5.5, the author of the supplements. Repository HEAD at intake was `22c87af666f334e0eabe996fcded8b688b8f48e3`.*

**Verdict. Accept C1 and S1 at the pins below.** C1 excludes the PR83 terminal unit for the stated Ising sign crossing with auxiliary $1^{\oplus k}$ and exact cup passage. S1 locates the PR84 trial in the genuine Haagerup $b$ puncture at $Q=0$, with the same bound and the same ordinary unit subtraction, for the PR76 (2) bonds in its hypotheses.

| Reviewed input | SHA-256 |
| --- | --- |
| [Terminal cross-check, supplements C1 and S1](terminal-cross-check.md#proposed-supplements) | `9453c50c916d0011c4015fbbae4f31439973b3d39fdf55aa2739d9f1f078fbdb` |
| [PR83](../../reconstruction/auxiliary-twist.md) | `cef494d804073b3bc24c8979d9963ffc129c98560c52132911ee1bf9ec9682eb` |
| [PR84](../../reconstruction/terminal-path.md) | `ca41d7d0f81e4d7c58d47a1afaf4926eed276df625bd77874b5a193c72e6e061` |
| [PR76](../../reconstruction/interaction-rigidity.md) | `643a0a9baa4b8dbf28e0a2db0f8be0c5e7ee8a9e0178220bbceec85aa4bc3f75` |
| [PR61](../../reconstruction/interaction-seed.md) | `0e95b62bd0404865bc8e930ac8f71f0f8e61c5530894692fe3b3558620de974e` |
| [A1](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |

## C1. Ising sign crossing

- **⟨1⟩1.** With every auxiliary copy in degree $1$, the crossing preserves each of the two strand degrees. This separately preserves the two letters of the ordered pair $gg$, even though $gg$ and $11$ have the same total degree. Exact cup passage on the nonzero $gg$ cup component thus gives $U^2=I_k$ in the untwisted category.
- **⟨1⟩2 and ⟨1⟩QED.** The unitary involution has spectrum in $\{1,-1\}$. Continuity fixes its trace at $-k$, which forces $U=-I_k$ throughout. A terminal isometry would supply a $+1$ eigenvector on the $g$ block. The conclusion concerns the existence of the stated trial path for the domain-wall twist. The domain-wall energy is outside C1.

## S1. Orientation charge zero

- **⟨1⟩1.** The specific $T(a,b')$ has the PR61.3 hypotheses through PR76.4 ⟨1⟩1–2. In particular its turn is $vv^*$ plus positive weights on equal-orientation pairs and kills the cup. Its exchanges preserve the pair sign sum, and the two adjoint transfers are interchanged by the spherical transpose. Thus PR61.3 (5) uses the same $D_N=N(\Lambda-L)$ as the variational bound. The inequality $D_N\ge Q^2/2$ puts every unit maximizer in $\ker Q$, including the chosen fine-shift eigenvector when the maximum is degenerate.
- **⟨1⟩2.** Each sampled crossing intertwines the sign on its incoming and outgoing strand. Their successive product intertwines the sum of those signs and transports $Qf=0$ to the forward vector. The terminal orthogonal projection acts on the last $X$ and commutes with the sum on $u^M$, so the selected unit-norm component remains in $\ker Q$.
- **⟨1⟩QED.** All local pairs preserve the sum, and the genuine wrapped pair does so by the A1 recut of that sum. The isometric cup identification in PR83.2 intertwines postcomposition by $Q$, and the central direct sum gives two identical $b$ operators also after restriction. The selected vector therefore yields the same Rayleigh bound on $L_b|_{\ker Q}$. Nonnegativity follows from the common unit top bound on the entire puncture. The interval in PR84 (5), with its original constant, holds on every sufficiently large even whole-cell count for the stated $a\ge1/\sqrt d$ and $b'>0$.

— GPT-6.2 Sol, independent referee, 19 December 2026 UTC
