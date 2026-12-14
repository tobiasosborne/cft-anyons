# Review of `research/probe.md`

*Referee: Opus 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of H18 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted: [AGENTS.md](../../AGENTS.md), [half-e8.md](../half-e8.md), [generator.md](../generator.md), [two-edges.md](../two-edges.md), [parity.md](../parity.md), [virasoro.md §5](../virasoro.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| H18 | **Accepted with corrections**, within the stated scope of internal caps on at most three cells and single proper arcs. The corrections below are now in the study. |

## What was checked

- **Functor.** $F_A$ is a tensor functor for commutative $A$ and is faithful because the unit of $A$ splits. It sends caps to caps up to a scalar fixed by $d_{V_1}=d_u$. So the internal algebra is the faithful image of the $SU(2)_{28}$ diagram algebra.
- **Induction.** The bending bijection $\mathrm{End}(V_1^{\otimes r-1})\to\mathrm{Hom}(V_1^{\otimes r-2},V_1^{\otimes r})$, the ideal of maps factoring through $V_1^{\otimes r-2}$ as the sum of full blocks of old charges, and the rank-one residual for $V_r$ were rederived. The argument needs $r\le28$ only so that $V_r$ exists, and $r=6$ is far inside.
- **Counts.** $V_1^{\otimes6}=5V_0+9V_2+5V_4+V_6$ and $Y^{\otimes3}=5+9x+6y+t$, so $132$ against $143$. For $k=1,2$ the counts $2$ and $14$ agree on both sides.
- **$F(V_6)=y\oplus t$.** Both Hom spaces are lines, and $[7]=[5]+\varphi$ was checked numerically to $10^{-12}$, which closes the decomposition.
- **Codimension.** The image is $M_5\oplus M_9\oplus(M_5\oplus\mathbb C)\oplus\mathbb C$ with the two scalars tied. The missing $11$ complex dimensions are ten off-diagonal entries and one diagonal difference. The brief's "one real diagonal and ten real off-diagonals" is correct for the selfadjoint part, and the study says so.
- **Probe.** $\mathrm{Tr}(PT)=0$ for every $T$ in the image, $P$ is nonzero on the $t$ block, and a nonzero selfadjoint element $\mathrm{Tr}$-orthogonal to a unital $*$-subalgebra lies outside it.
- **Arcs.** Faithfulness for $N\ge k+3$ follows from the arc formula of virasoro §5 with $Y$ in place of $X$, as K11 allows, and from $\Sigma_3=\mathrm{Irr}$.
- **Heights.** On the all-vacancy configuration $\omega_b$ every proper arc operator has the same diagonal entry $i^{*\otimes k}Ti^{\otimes k}$ for every $b$, while $\Pi_a$ has $\delta_{ab}$. The shortcut is sound.

## Corrections to the brief

1. *Trace.* "Trace-orthogonal" must name the trace. The coefficient $d_t/(d_y+d_t)$ belongs to the categorical trace. With other block weights $w_c$ it becomes $w_t/(w_y+w_t)$.
2. *Selfadjointness of $f_6$.* The brief wrote "projected top Jones–Wenzl idempotent". Define $f_6$ by the Jones–Wenzl recursion in the $U_i$. It is then a selfadjoint idempotent in $\mathcal B_A$ itself, and no unitarity of $F_A$ is needed.
3. *Sharpness.* $N\ge k+3$ is sufficient only. For $k=3$, end labels $x,y$ already give faithfulness at $N=4$.
4. *Scope of item 5.* It excludes single proper arcs only. Products of arcs whose union is the whole ring are not covered, and $\Pi_a$ might lie in the algebra they generate. This is listed as open.
5. *Citation.* The tensor property of $F_A$ is cited to [KO] §1 without a page check, which the study says.

## Attempts to break it

- *Hidden extra generators.* The intra-cell caps $U_{2j-1}=d\,v_j$ are included. All five caps were used in the numerics, and the result is still $132$.
- *Twisted image.* If $F$ mapped $V_6$ to a single simple, there would be no defect. The line $\mathrm{Hom}(V_6,V_4\otimes V_{10})$ rules this out.
- *Order of $k$.* Since $\dim\mathcal T_{2k}$ equals the full count for $k\le2$, no smaller probe exists.

## Diagnostics

A scratch script, not committed, generated the cap algebra on the $E_8$ walks from the unit. It reproduced $2,14,132$ against $2,14,143$, checked that $f_6$ is idempotent and symmetric with rank one on the $y$ and $t$ ends, and confirmed $P$ is orthogonal and independent. These checks do not replace the proof.

## Not checked

- Unitarity of $\mathcal B_A$ and the $E_8$ data, inherited from [half-e8.md](../half-e8.md).
- Any vacuum expectation, primary property or scaling behaviour of $P$.
- Generation by caps outside the arc.

## Integration check

Astra checked the induction by writing each product of factored maps explicitly with the last cap in the middle. This also characterises $f_6$ as the common kernel projection without invoking a recursion. The image of the two-strand unit idempotent is intrinsic since $u^2$ is multiplicity-free. The empty configuration is built from $1_b\otimes i$ with $i$ the same vacancy inclusion for each $b$. H18 is accepted.
