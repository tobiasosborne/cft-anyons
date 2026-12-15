# T12 writer's check

*15 December 2026. This is the writer's record for [the branching limit](../branching-limit.md), by the writing model (Claude Opus 5.5). It is not an independent review. Acceptance needs a different model.*

## What was checked

- **Inputs used.** The proof uses [T2](../tricritical-filter.md), [T4](../tricritical-fib.md), [T4′](../tricritical-short.md), [T5](../tricritical-oar.md), [W28](../dimer-gap.md), [W28′](../dimer-range.md), [W30](../hopping-gap.md), [W37](../dimer-character.md), [W18](../periodic-bank.md) and [H10](../generator.md), all reviewed. T8 supplies only the definitions. T10.1 is used only for the corollary.
- **Where $f$ enters.** Each step of T2, T4′ and T5 was reread for the number six. Every occurrence is either a flavour count or a constant: the $f$ copies of the grid, $E_n$, the arc $\pi/4f$, the counts $fn+1$, $\Xi^f$, $2^{2f}$, $p\ge fn/9$, the $fn/2$ inserted labels, $|B|=4fw$ and the $2fn$ defect. Others are parity dependent: the reference count needs $4\mid n$, and a filled pair has even degree $2f$. T5's phrase "degree six" was the one parity-sensitive sentence.
- **Periodic constant.** The diagonal of $\mathfrak g_{\rm imp}$ equals the additive $m\times R$ matrices. The dimensions are $(m-1)+R=m+R-1$. Every $u_\alpha+v_c$ is reached after shifting the mean into $v$. The projection formula is the two-way ANOVA identity, checked by expanding $\langle q,\Pi q\rangle$. For $(3;7)$, column sums of three half-odd entries are half-odd, so $\sum\kappa^2/m\ge7/12$. Row sums of seven half-odd entries are also half-odd, giving the weaker $3/28$.
- **Half-$E_8$ numbers.** $d=1+2\cos(\pi/15)\approx2.95630$, $d^2\approx8.7397$, $d^3\approx25.836$, $\log(2+d^2)\approx2.374$. With block length $7$ ($k=3$), W28 item 5 gives a block gap at least $1/8$, and $p_0=42$, as in W28′'s passage to W30.
- **Bend fibres.** W28 item 2 states $C\zeta_p=\eta_p$ for both signs of $\lambda$. So the requirement in T10 §3 that the Frobenius–Schur indicator be $+1$ is not needed for the eigenvalues $\pm1$ of $\chi^\pm$.
- **Common phase.** The orbital bank is $U\otimes1_V$ with $U$ exact on stable orbitals, with coefficient one (W42 item 3). The phase is that of the reference wedge, by $\Lambda(U)a^\#(\phi)\Lambda(U)^*=a^\#(U\phi)$. The word layer contributes exactly $+1$ on $\chi^+$, up to normalisation $O(d^{-p/2})$. This does not compare different twists or words.
- **Free grade.** Only $D=\sum|j|$ and $\mathcal K_0=\mathbb C\Omega$ are used. No coset $L_0$ enters the theorem.

## Falsification attempts

- *Does a non-commuting fusion projector break the heat bound?* No. Only the inequalities of W30 are used. The commuting family $A_1$, $1-P$, $H-E$ is built from $T_p$, which commutes with $C$.
- *Is $P$ used at the wrong $p$ or $n$?* $P$ is zero for odd $p$ and $p<p_0$. Those words lie in the gapped complement. Stable labels have $p\ge fn/9$. For $n\equiv2\bmod4$ and $f$ odd the construction genuinely fails (§5), and it is excluded by (I5).
- *Do the periodic words survive at half-$E_8$?* No. $m$ and $R$ are both odd, so no half-odd matrix has zero margins.
- *Could the kernel be larger than expected without hurting the theorem?* It could, and the theorem would be unaffected. The statement is about whatever $\mathcal K\otimes\mathcal K$ is. This is why no coset is named.

## Limits and what was skipped

- The constant $c_{\rm loc}$ for $x^{\otimes14..16}$ and W30's $C_*$ are not computed. This would need half-$E_8$ $F$-symbols.
- No numerics at $f=21$. The T4′ transfer with an arc of width $\pi/42$ was not re-derived line by line. It relies on T4′'s reviewed claim that any open deep arc suffices.
- T5 §2's insertion position for the fusion word against the slot order was taken from the reviewed T5 and was not re-derived.
- No net, local generators or limit of charged sectors.

## Proposed register row

| T12 | For the T8 chain with $f=mR$ slots, the T4′ three-slot fusion cost and the T2 filter, the positive-time heat converges in trace norm on labels to $e^{-tD}$ on the NS joint kernel $\mathcal K\otimes\mathcal K$ of the imposed currents. The ground state is unique. The T5 doubling with $f$ slots gives the GNS representation, support of the heat, real-time dynamics and rotations. Half-$E_8$, with $f=21$ and $(3;1,3,3)$, is included, with periodic constant $c_*=7/12$. | $d_b>\sqrt2$ (or four slots at equality), $m$ or $R$ odd, $4\mid n$, filled cells in adjacent pairs, and a central lift with central vacancy for the embeddings. The kernel is not identified, and there is no net or local generator. The constants $c_{\rm loc}$ and $C_*$ are not evaluated. The first level $2$ with multiplicity $s(s-1)$ is conditional on T10.1. | T2, T4, T4′, T5, T8, T10, W18, W28, W28′, W30, W37, H10 | proposed | [study](branching-limit.md), [check](reviews/branching-limit.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept T12 as a statement about the kernel, the spectrum and the tower, conditional on its cited estimates. The orbital one-body operator is unitarily the direct sum of $f$ identical length-$n$ rings. Its deep arc on the slot grid has half-width $\pi/(4f)$. W30 uses this arc only for the hole bound and the one-sided approximation, which works on any fixed nonempty open subarc. The two cuts use half of the full slot count. The comparison terms commute after decomposition into count and bend. This argument never assumes that all the physical penalties commute. The W37 trace factor at coefficient $nc_3$ uses parameter $12\pi t c_3$ in its product. I corrected this conversion in the study.

For the periodic exclusion, the additive projection formula dominates either marginal contribution. In the orthonormal convention this gives $7/12$ on each branch at $(3;1,3,3)$. The coefficient $12/7$ in the squared norm estimate was specific to this example. I used $1/c_*$ in general. For the tower the two adjacent filled cells give even total degree, including when $f$ is odd. The word error contains the orthogonal-control term as well as a normalisation term. The one-body error costs at most $2fn$ on exterior powers. The phase is common by conjugation of the stable operators. The free spectral compactness and quasimodes therefore apply with $f$ fixed and the physical projection as in T5. The infinite-codimension assertion also follows by retaining arbitrarily many distinct nonzero branch charges in the full NS tower.

For a single block the proof gives a vacuum with no grade-two state. The first-level corollary now requires at least two blocks, and the eigenvalue convention covers a finite-dimensional kernel. I checked no all-grade branching identification, local field construction or uniform bound on the model parameters. Those assertions are outside the result.
