# Review of `research/fork.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G7 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [first-excess.md](../first-excess.md) and [probe.md](../probe.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G7 | **Accepted with corrections**, for a semisimple unitary spherical rigid C$^*$ tensor category with simple unit, or two objects of a C$^*$ 2-category with simple units and standard spherical solutions, with $u\ne0$ possibly nonsimple. |

## What was checked

- **Graph.** Edge numbers $\dim\mathrm{Hom}(b,a\otimes u)$ and $\dim\mathrm{Hom}(a,b\otimes\bar u)$ agree by Frobenius reciprocity, so the graph is symmetric. Walk counts give $m_c^{(j)}$ by recursion on $X_j=X_{j-1}\otimes L_j$.
- **Rotation.** $g\mapsto(g\otimes1)(1\otimes C)$ is a bijection $A_{j-1}\to\mathrm{Hom}(X_{j-2},X_j)$ because the last two letters are a conjugate pair and $(R,\bar R)$ solves the conjugate equations. The hypothesis is $A_{j-1}=T_{j-1}$, one step weaker than G1's $A_{j-2}=T_{j-2}$. $hh'^*=(g\otimes1)U_{j-1}(g'^*\otimes1)$.
- **Ideal.** Maps factoring through $X_{j-2}$ form the sum of the blocks of simples occurring there. Walks pad by backtracking, so these are the vertices at distance at most $j-2$ of the right parity.
- **New blocks.** $q=1-1_{J_j}\in T_j$ and $qU_i=0$ because $U_i\in J_j$. So $qT_j=\mathbb Cq$. This is the brief's "single scalar".
- **Dimension.** $\sum m^2-1$ needs only $A_{s-1}=T_{s-1}$. It is not claimed after $s$.
- **Persistence.** The reduction $U_jtU_j=(\tau(t)\otimes1)U_j$ with $\tau(T_j)\subset T_{j-1}$ gives $T_{j+1}=T_j+T_jU_jT_j$. Then $\mathrm{tr}(T_{j+1})\subset T_j$ and $\mathrm{tr}(a\otimes1)=da$. Sphericity makes left and right partial traces agree.
- **G1 for nonsimple $u$.** Rechecked every step of the G1 proof. Simplicity of $u$ is never used. Only $\mathrm{End}(1)=\mathbb C$, the conjugate equations, the scalar $R^*R=\bar R^*\bar R=d$ and faithfulness and traciality of $\mathrm{Tr}$ enter. So the claim in the brief is correct. G1 applies at $r=2\lceil s/2\rceil$ since $r-2\le s-1$.

## Corrections to the brief

1. *Missing lemma.* "Before the fork at most one new vertex with multiplicity one" is not obvious with parallel edges and cycles. A parallel edge back to the previous vertex is a legitimate forward choice for edge-nonbacktracking walks, yet it is not a shortest walk. The study proves that nonbacktracking walks of length $\le s$ are shortest, by showing that such a back edge forces an earlier fork. This also gives $\sum m_c=n_j$ at distance $j\le s$.
2. *Step 1.* The brief's hypothesis $A_{j-1}=T_{j-1}$ is right. The study states it explicitly and records the contrast with G1.
3. *Persistence.* "Partial tracing any TL operator" needs $\mathrm{tr}(T_{j+1})\subset T_j$. The study supplies this through the reduction of words with two occurrences of $U_j$.
4. *Case $j=1$.* It is the same formula with $J_1=0$, so no separate argument is needed.
5. *Path converse.* The study states only that a path rooted at an end has $s=\infty$, which is what was asked. The converse holds, since a nonbacktracking walk with at most one choice everywhere meets every vertex of the component, but it is not used.

## Attempts to break it

- *Fork at the root with a double edge.* $u=2a$ has $s=1$, $m=2$, excess $3$ as $\mathrm{End}(u)=M_2$.
- *Double edge after a path.* $0\!-\!1\!-\!2\!-\!3\!=\!4$ gives $s=4$ and excess $4-1=3$, matching the path model.
- *Cycles.* A cycle through the root gives root degree two, so $s=1$. A cycle elsewhere needs a vertex of degree three on the walk, which is the fork.
- *Parity.* With separate parities, $\mathrm{Rep}(\mathbb Z_2)$ and $u=g$ gives a two-vertex path from an end, $d=1$, no excess, as it should.
- *Infinite graphs.* Nothing uses finiteness. $s=\infty$ includes the infinite path.
- *Excess after $s$.* The formula $\sum m^2-1$ fails after $s$ in general. E8 has excess $11$ at $r=6$, not $1$. The study does not claim it.

## Diagnostics, not proofs

A path model realises $T_j$ inside $\bigoplus_c\mathrm{End}(\text{paths ending at }c)$ with $U_i$ built from the Perron–Frobenius vector and orthonormal edge labels. It was computed for $\dim A_j$, $\dim T_j$ and the G1 count $\sum(2m_cn_c-n_c^2)-1$ with $n_c$ from the common kernel.

| Graph, root | $s$ | first excess | excess at $s$ | persistence |
|---|---|---|---|---|
| $E_8$, long-arm end | 5 | 5 | 1 | $11$ at $6$ |
| $D_4$, leaf | 2 | 2 | 1 | up to $5$ |
| $D_5$, leaf | 3 | 3 | 1 | up to $5$ |
| $A_{29}$, end | none | none | none | to $5$ |
| $A_5$, end | none | none | none | to $5$ |
| two vertices, 2 or 3 edges | 1 | 1 | 3 or 8 | to $5$ |
| $0\!-\!1\!=\!2$ | 2 | 2 | 3 | to $5$ |
| $0\!-\!1\!-\!2\!-\!3\!=\!4$ | 4 | 4 | 3 | to $5$ |
| $E_8$, trivalent root | 1 | 1 | 2 | to $5$ |

The G1 formula equalled the true excess at every length where its hypothesis holds, in all these graphs, including those with parallel edges. This tests the algebra of the path model and does not show that each graph comes from a category. The script was not committed.

## Not checked

- Page references for standard solutions, sphericity and the categorical trace.
- The supertransitivity definitions. Arxiv numbers 1007.1158 and 1007.2240 come from one search, and neither page was opened. The identification with $s-1$ is the referee's reading.
- The C$^*$ 2-category version beyond the observation that only the listed structure is used.
- Any statement about which graphs are realised, any sector or continuum claim. None is made.

## Integration check

Astra checked the parallel-edge argument and the partial trace induction. On a finite path rooted at an endpoint, $n_j$ can be zero, so the proof now uses $n_j\le1$ before the first fork. The first choice on $E_8$ occurs after reaching vertex 4. In the parallel-edge example the first strand and the first cell have different excess dimensions. The precise source for the initial chain convention is [Jones, Morrison and Snyder, p. 7](https://arxiv.org/pdf/1304.6141#page=7). The earlier search-summary references were removed. The graph statement and the extension of G1 to non-simple $u$ are accepted.
