# Strips, junctions and boundary fusion on the golden ring

*15 December 2026. L4 by Claude Opus 5.5, reviewed at integration by GPT-6.3 Astra. [Checks](reviews/strip-junctions.md).*

**Question.** A Fibonacci line can end on the height line in three ways. Which of these are operators on periodic paths? What do they do to a strip whose boundaries are objects of the regular module, and do they survive the cup refinement of [F2](golden-refinement.md)?

**Answer in brief.** Cutting the ring at a gap gives the fixed-boundary strip. The only boundary term is the deletion of one bond. The closed line of [L1](golden-lines.md) is the sum of three junction blocks at that gap. Each block intertwines strip Hamiltonians, and one of them embeds the $(1,1)$ strip isometrically into the $(\tau,\tau)$ strip. This gives an exact decomposition at every $L$, $S(\tau,\tau)\cong S(1,1)\oplus S(1,\tau)$. The blocks commute with cup insertion. A circuit using only interior bonds retains the intertwining. The full F2 ring circuit can mix the heights at the cut.

## Setting

Use the conventions of [L1](golden-lines.md): $L\ge4$ even, full periodic paths $\mathcal H^\circ_L$, bonds $P_j$ at height $j$, and the loop $D_L$. Fix a gap $i$. Let $\Pi^m_i$ be the projection onto height $m$ there, and put $H_i=-\sum_{j\ne i}P_j$. For the regular module $\mathcal M=\mathrm{Fib}$ the strip space is
$$
S_L(m,n)=\operatorname{Hom}_{\mathcal M}(n,m\triangleleft\tau^{L}),
$$
the paths of $L$ edges from height $m$ to height $n$. A junction of the line $F=\tau\otimes-$ on the height line is a nonzero space $\operatorname{Hom}(F(c),a)$. The pairs $(c,a)$ are $(1,\tau)$, $(\tau,1)$ and $(\tau,\tau)$. These are the module junctions of [L2 §4](golden-lines.md#4-physical-endpoints-and-actual-boundaries).

## Result

**L4.** At every even $L\ge4$ and every gap $i$ the following hold.

1. *Cut and boundary term.* Rotating to start at $i$ gives a unitary $\Pi^m_i\mathcal H^\circ_L\cong S_L(m,m)$. It carries $P_j$ for $j\ne i$ to the interior bonds of the strip. $\Pi^m_i$ commutes with $H_i$. Hence the strip with both ends fixed to $m$ is the block of the ring with the single bond $P_i$ deleted.
2. *Three junctions.* $D_L=\sum_{(c,a)}\Pi^a_iD_L\Pi^c_i$ over the three junction pairs, and the $(1,1)$ block is zero. Each block commutes with every $P_j$, $j\ne i$. It therefore intertwines the strip Hamiltonians $H_i$ on $S_L(c,c)$ and $S_L(a,a)$. The $(\tau,\tau)$ block is the pinned once-around tube $C_i^*U^LC_i$ of L1.
3. *Boundary fusion.* $\Phi=\Pi^\tau_iD_L\Pi^1_i$ is an isometry $S_L(1,1)\to S_L(\tau,\tau)$. With $Q=\Phi\Phi^*$,
$$
\Pi^\tau_iD_L\Pi^\tau_i=Q-\varphi^{-1}(\Pi^\tau_i-Q).
$$
The range of $\Pi^\tau_i-Q$ is isomorphic to $S_L(1,\tau)=\operatorname{Hom}(\tau,\tau^L)$ as a module of the strip bonds. So, multiplicities included, the $(\tau,\tau)$ strip spectrum of $H_i$ is the union of the $(1,1)$ and $(1,\tau)$ spectra.
4. *Open ends against periodic paths.* A segment $O_{i,l}$ with $l<L$ leaves heights outside its arc unchanged. With a junction $(c,a)$ where $c\ne a$, the mark would carry $c$ on its left and $a$ on its right. So the segment is a map into the space with an extra marked leg, not an operator on $\mathcal H^\circ_L$. Among the three junctions only $(\tau,\tau)$ gives operators $O_{i,l}$ on periodic paths. At $l=L$ the two ends share the gap and all three channels close, which gives item 2.
5. *Cup refinement.* Let $a(i)$ be as in L1 and $J$ the cup insertion. Then $J\Pi^m_i=\Pi^m_{a(i)}J$ and
$$
\Pi^a_{a(i)}D_{2L}\Pi^c_{a(i)}\,J=J\,\Pi^a_iD_L\Pi^c_i
$$
for all three junctions. So $J$ restricts to strips, $S_L(m,m)\to S_{2L}(m,m)$, and transports the boundary-changing intertwiners.

*Proof.* Item 1: $P_j$ changes only height $j$ and reads heights $j\pm1$, so it commutes with $\Pi^m_i$ for $j\ne i$. Rotation is a relabelling of paths. Item 2: the $\Pi^m_i$ resolve the identity. The $(1,1)$ block vanishes because $1\notin\tau\otimes1$. Commutation follows from $[D_L,P_j]=0$ (L1) and item 1. For $(\tau,\tau)$, the telescoping factor of L1 §3 equals $1$ on a full turn with equal channel at both ends. The move then reproduces the loop tensors with the index at $i$ fixed. Item 3: cut at $i$ so that the cut label is the boundary height. In the proof of L1 §2, resolve $X=\tau^L$ by total charge $c$. On $c=1$ copies the loop acts on the cut label by $N_\tau=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)$ in the basis $1_a\otimes f$. So $\Phi(1_1\otimes f)=1_\tau\otimes f$, which is isometric, and the $(\tau,\tau)$ entry is $1$. On $c=\tau$ copies only $a=\tau$ occurs, with eigenvalue $-\varphi^{-1}$. These copies form $\operatorname{Hom}(\tau,\tau\otimes\tau)\otimes\operatorname{Hom}(\tau,X)\cong\operatorname{Hom}(\tau,X)$. Interior bonds act on $X$ alone, which gives the intertwining. Item 4 is the definition of the segment with heights unchanged outside the arc. Item 5: cups are inserted away from retained gaps and return to the outer height, so the retained heights are preserved. Combine this with $D_{2L}J=JD_L$ (L1). $\square$

**Scope.** These statements are finite and specific to Fibonacci and its regular module. The boundary is a pinned height with one bond deleted. That is the simplest local boundary term, but nothing shows it is a critical or conformal boundary condition. Item 3 is a finite counterpart of boundary-state fusion $\tau\times\tau=1+\tau$. No continuum statement or reference was checked here. Twisted tubes and the tube algebra are not treated.

## Open claims

- **Vacuum transport on a strip.** The fitted F2 circuit contains gates on the bond at the mark and mixes boundary heights in the diagnostic. Omitting every gate involving that bond restores the exact intertwining by items 2 and 5, since all remaining gates are polynomials in interior bonds. Whether the resulting circuit transports the ground vectors of the strips is open.
- **Other modules and half-$E_8$.** For a general module category $\mathcal M$ and line $F\in\operatorname{Fun}_{\mathcal C}(\mathcal M,\mathcal M)$, one hopes that the blocks of the line's MPO at a gap realise the decomposition of $S(Fm,Fm)$ that semisimplicity predicts. Here it is proved only for $\mathcal M=\mathcal C=\mathrm{Fib}$. Half-$E_8$ is not computed.
- **Physical survival.** Whether the strip spectra of $H_i$ converge to boundary characters after accounting for the bulk and boundary energies is untested.

## Diagnostics

The [record](reviews/strip-junctions.md) lists the numerical checks, at $L=6,8,10,12$ for items 1–3 and through one doubling of $L=4,6$ for item 5.

The [regression checks](../tests/test_golden_strings.py) also compare the original circuit with [the strip version](../scripts/golden_wavelet.py) at four and six coarse strands. With the saved 24 angles the operator norm of the height intertwining defect ranges from 0.223 to 0.423 after rounding outwards. With the cut specified, the defect is below the numerical tolerance.
