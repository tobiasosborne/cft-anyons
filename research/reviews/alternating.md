# Review of `research/alternating.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of G5 and supplied it as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [generator.md](../generator.md), [two-edges.md](../two-edges.md), [parity.md](../parity.md), [field.md](../field.md), [disk.md](../disk.md), [first-excess.md](../first-excess.md) and [multiplication.md](../multiplication.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G5, items 1 to 4 | **Accepted with corrections**, for a finite unitary rigid C$^*$ 2-category with simple units, hypothesis (D) of the study, any 1-morphism $u$ and $\mathcal C=\langle u\bar u\rangle$. |
| G5, item 5 | **Accepted conditionally**. The compression $\Pi T_q\Pi=\Pi E(T)_q\Pi$ is proved. That it gives $\langle\Omega,T_q\Omega\rangle=\langle\Omega,E(T)_q\Omega\rangle$ rests on G4, which was not examined. |
| Fallback and half-$E_8$ | **Accepted as kinematic statements**, with the inherited inputs named below. |

## What was checked

- **Reversal.** $g^*_ig_j=\frac{d_a}{d_b}\mathrm{ptr}_u(f_if_j^*)$ and (D) with Schur give $\langle f_j,f_i\rangle1_a$. The factor $\sqrt{d_a/d_b}$ is the only one that normalises. The map $f\mapsto g_f$ is an antilinear bijection by Frobenius reciprocity.
- **Even caps.** $(1_a\otimes R^*)F^b_{ij}=\delta_{ij}\sqrt{d_b/d_a}1_a$, the expansion of $1_a\otimes R$ has norm$^2$ $\sum m_{ab}d_b/d_a=d$, and $UF=\delta_{ij}\sum\sqrt{d_bd_{b'}}/d_a\,F$. The vector $1_a\otimes R$ is an eigenvector of eigenvalue $d$, which is the Perron equation again.
- **Odd caps.** The first zigzag gives $(1_b\otimes\bar R^*)(g_{ba,i}\otimes1_u)=\sqrt{d_a/d_b}f_{ab,i}^*$. The result is the same formula, not its transpose.
- **Graph.** Two even vertices share an odd neighbour exactly when one lies in the other times $Y$. Every $a'\subset b\bar u$ lies in $aY\in\mathcal C$, which closes the Perron equation at odd vertices. Without this the odd rows would not sum to $d\,d_b$.
- **Boundary.** $m^*m=1_u\otimes\bar R\bar R^*\otimes1_{\bar u}=U_{2j}$, $mm^*=d$, and both unit laws are zigzags. The orientations $R:1_A\to u\bar u$ and $\bar R:1_B\to\bar uu$ were tracked in every cap.
- **Cut and words.** The coefficient of $d_b(1_b\otimes\iota_P)$ is $d_b\prod\sqrt{d_{\rm in}/d_{\rm out}}$. Counting exponents gives $d_a^{1-\deg R/2}$ in every region, so the vector is the vector of H16 and does not depend on the cut. The cup moving left by $U_{2N-2},\dots,U_i$ shifts strands by two places, which keeps the letters $u,\bar u$ in position.
- **Closure.** $\mathrm{ptr}(x\otimes1)=dx$ and $\mathrm{ptr}(xU_{n-1}y)=xy$ by a snake, so the closure of $K\in\mathrm{TL}_{2N}$ stays in $\mathrm{TL}^{\rm int}_k$.

## Corrections to the brief

1. *Weights.* H19 left the cut weights $c_b$ free. The pairing identity holds for any $c_b$. The weights $d_b$ are needed so that $V$ is independent of the cut and equals the span G4 uses. The study fixes them.
2. *Simplicity.* H19 used $\mathrm{End}(u)=\mathbb C$ to make $\mathrm{ptr}(U_{n-1})$ a scalar. The snake identity shows it equals $1$, so simplicity of $u$ is not used. This matters for the fallback, where $F(Z)$ is not simple.
3. *Trace.* Step 7 uses $\mathrm{Tr}(ab)=\mathrm{Tr}(ba)$ for $a\colon w\to1_A$ and $b\colon1_A\to w$. The brief said "tracial". The study now states cyclicity across different 1-morphisms in (D).
4. *Connectivity.* The brief gave the graph as connected. It follows from generation by $Y$ only through the equivalence $a'\subset aY$ of Step 2, which the study now proves.
5. *Gauge.* The brief spoke of compatible gauges. The study makes the gauge canonical, $g$ is the reversal of $f$, so no tree and no phase choice appear.
6. *Larger subcategory.* A chosen subcategory strictly larger than $\langle Y\rangle$ gives several components, each with value $d$. The study records this and does not extend item 5.

## Attempts to break it

- *Cycles.* The positivity of the entries does not need a tree. But [H14](../parity.md) Step 2 and [H16](../disk.md) Step 1 do need one. On the test graph at $N=3$ the flip graph has $37$ components, sizes $188,54^4,12^4$ and singletons. Walks keep their free homotopy class. G4 must therefore compare sectors, and G5 uses only $\Omega\in V$.
- *Self-dual $u$.* With $\bar R=\nu R$ the zigzag scalar of the pair $(R,R)$ is $\nu$, and $\bar R\bar R^*=RR^*$. So the caps agree, and the sign cancels, but only if the pair is used consistently.
- *Multiplicities.* A unitary $W$ on the basis of $\mathrm{Hom}(b,au)$ acts as $\bar W$ on $g$. The condition $e'=\bar e$ is invariant.
- *Non-simple $u$.* Nothing but simplicity of $a,b$ is used. The unit multiplicity of $Y$ is $\dim\mathrm{End}(u)$, and $v=RR^*/d$ is a rank-one projection onto the copy given by $R$. G1 is stated for simple $u$, so detection is conditional.
- *Seam.* The rule is local, and the cell form $U_{2N}=m^*m$ on cells $N,1$ is the cyclic arc map.

## Diagnostics, not proofs

The scratch script `alt_check.py` in the session scratchpad is not committed. For a bipartite multigraph on $3+3$ vertices with edge counts $\begin{smallmatrix}2&1&0\\1&0&1\\0&1&2\end{smallmatrix}$, which has cycles and double edges, the Perron value is $d=2.7320508$ and $\psi>0$. At $2N=6$ with $480$ closed walks the operators were symmetric, $U^2=dU$, $UU'U=U$ and distant caps commuted, all to $3\times10^{-15}$, with the seam included. The five noncrossing matchings obey $U_kv_P=dv_P$ or $v_{P'}$ to $10^{-15}$ at every $k\in\mathbb Z/6$, and the region formula equals the cut form to $3\times10^{-16}$. The lowest eigenvalue $-10.5538$ of $-\sum U_k$ on the full space equals that on the disk span, and lies in the component of $188$ walks. This is one graph and one size. It checks the graph-level claims only. The categorical identification and G4 were not tested.

## Not checked

- G4, G1 and G2, assumed as stated.
- That $F(\mathrm{coev}_Z)$ is a standard solution for $F(Z)$, and the equality of the standard dimension with $\mathrm{FPdim}$ in a unitary fusion category. Both are standard and were not page-checked.
- Frobenius reciprocity, the diagram calculus for standard solutions and the Temperley–Lieb reduction of words, all standard.
- The literature on Pasquier's operators and path algebras. Novelty is not assessed and none is claimed.
- A real 2-category with cycles. No $F$-symbols were computed.

## Integration check

Astra checked the reverse basis, both orientations of the cap and the paired cut formula. In Step 7 the factor $\sum_b d_b^2$ multiplies the partial trace as well as the unclosed trace. The expression is the spherical closure of $T$, since $\iota_Q\iota_P^*$ is a cup diagram. Hence it gives the same positive common factor for every arc beginning at a cell boundary. The graph is connected by Step 2 and the backtrack rule of Step 3 uses the same edge identifier on reversal. These are precisely the inputs of [the independently reviewed G4](graph-circle.md), so its ground vector supplies the remaining input for item 5. All five items are accepted. The central lift uses the unitary forgetful tensor functor, preserving the conjugate solution norms at the same intrinsic dimension.
