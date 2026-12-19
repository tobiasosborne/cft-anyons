# Review of PR99 on the charge of an inserted Fibonacci block

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent review of [PR99](../../reconstruction/detail-charge.md) by Sol.*

| File | SHA-256 |
|---|---|
| PR99, reviewed (81 lines) | `079cfb793b4de0c5b7572e772e475e7beff35ea7637ddc1d2da01cd638f84cc2` |
| [F1](../../fibonacci-tree.md), input | `1e8092ffc48607052ca8925f44206431b5282871eeb44e177b3ee15d0b453d2a` |
| [F2](../../golden-refinement.md), comparison | `3d56d6ca3ea6c5ecdfa72c96796f58b9328e5c13c86585c02bbcaa812132d354` |
| [G3](../../vacuum-circle.md), input | `076001fe3525033b18189fa10c399f1894b8f108c4a04b008ccf0ca79c6c4e7d` |
| [PR95](../../reconstruction/refinement-energy.md), input | `d52f28d3555b0619a1cf8e575ddae9943e0a2895daa859e774ecc212cb7b2ce8` |
| [W58](../../seam-conditioning.md), comparison | `7776a7906fe914620176f9f24730bdb531f8a6d4efd8fde9060262b5abd7104c` |

**Verdict.** Pass PR99.1, PR99.2 and PR99.3 as stated, with no mathematical repair. The inputs were read for the statements used here and were not refereed again. The check was by hand. No numerics were run.

## PR99.1, the boundary cup

- **⟨1⟩1 passes.** Every map $1\to\tau\otimes Z$ is $(1\otimes f)\beta$ for a unique $f:\tau\to Z$. Orthonormality of the $u_a$ is therefore equivalent to $f_a^*f_c=\delta_{ac}1_\tau$. The $f$'s act on strands disjoint from $P$, so each matrix entry reduces to $h^*ll^*h=r^2=\lambda$ in the notation of F1. Off-diagonal entries vanish. Summing gives the operator identity $p_BP_jp_B=\lambda p_B$, so the cup expectation is exactly $\lambda$ for every unit vector of $\operatorname{ran}p_B$. This includes arbitrary entanglement inside the block and between its multiplicity space and the exterior.
- **Block lengths.** On $\mathcal K_L$ the projection $p_B$ is nonzero exactly for $2\le b\le L-2$, with odd $b\ge3$ included. At $b=1$ and $b=L-1$ it is zero and (1) is trivial. The cyclic convention covers blocks that cross the cut.
- **⟨1⟩2 passes.** There are $L/2$ internal cups of expectation one and $L/2$ joins of expectation $\lambda$, including the seam and the case $L=4$. The trial energy bounds $e_L$ from above and hence $m_L$ from **below**. Uniqueness of the ground and the one-strand translation give equal bond expectations.
- **⟨1⟩QED passes.** The supremum of $|\langle\Omega_L,\eta\rangle|$ over unit $\eta\in\operatorname{ran}p_B$ is $\|p_B\Omega_L\|$. The function $\sqrt{F_\lambda(m)}$ is the cosine of the difference of the two angles $\arccos\sqrt m$ and $\arccos\sqrt\lambda$. It decreases above $\lambda$, so the lower bound on $m_L$ gives an **upper** bound on the weight. Since $\lambda<(1+\lambda)/2<1$, $\delta$ is strictly positive and independent of $L$, $b$ and the position. From $p_BV=V$ follows $VV^*\le p_B$ and the bound on $\|V^*\Omega_L\|^2$ for the whole image.

## PR99.2, the energy test of PR95

- **⟨1⟩1 passes.** The zero-detail component of $U_n\Omega_L$ is $V_n^*\Omega_L\otimes0_n$. Preservation of punctures removes its nonunit part. PR99.1 bounds the remaining weight by $1-\delta$. The analysis is an isometry, so at least $\delta$ lies on nonzero detail.
- **⟨1⟩QED passes.** $B_n$ is block diagonal in the detail number. With $D_m\ge0$ the two parts contribute at least their weight times $1$ and $(1+\gamma n)^p$. The right side of PR95 (1) on $\Omega_L$ is $1+\epsilon_n$. This gives (2) with the stated sign.
- **Growing blocks.** Because $\delta$ does not depend on $b$, (2) holds at each size with any block width and position. It gives $\epsilon_n\ge\delta p\gamma n$, so even bounded errors are excluded for fixed $\gamma>0$. The blocks of F2.2 are proper intervals of fixed unit charge and fall under this result. This is compatible with the vanishing energy error per bond in F2.2, since PR95 compares energies scaled by $n$ on the whole space.
- **Hypothesis to retain.** Nonnegativity of $D_m$ is a real input on nonunit punctures. It is automatic for the neutral comparison and is supplied by the induction when PR95.1 is applied jointly.

## PR99.3, the rotation

- **⟨1⟩1 passes.** One has $C^*C=(\lambda-\lambda^2)p/(\lambda(1-\lambda))=p$, $pC=0$ and $C^2=0$. Thus $C-C^*$ is the stated rotation of the orthonormal pair $\eta,C\eta$. The gate lies in the endomorphisms of the $b+1$ strands. Since $p\ne0$ forces $b\le L-2$, this interval is proper.
- **⟨1⟩QED passes.** The entries of $P$ on the pair are $\lambda$, $\sqrt{\lambda(1-\lambda)}$ and $1-\lambda$, which give both formulas in (3). Continuity from $\lambda$ to one reaches $m_L$. The angle depends on $L$ and is independent of $\eta$. Only this one bond is matched. No statement follows on the far boundary, on other bonds or on the vacuum overlap.

## Scope

The result eliminates every refinement whose **final fine image** lies in the unit-charge subspace of some nonempty proper contiguous block. This covers F2.2 with any internal block state, and any later gates each supported inside the block or inside its complement. It concerns the unit charge only. The scalar compression does not carry over to a block of fixed charge $\tau$.

It does not eliminate a general MERA. A disentangler crossing the block boundary can move weight out of $\operatorname{ran}p_B$, and then $p_BV=V$ fails. Such a circuit must create nonunit block norm at least $\sqrt\delta-o(1)$ to transport the vacuum. That is a necessary condition. PR99.3 shows that a gate can change the charge and one bond expectation, without showing vacuum transport or the PR95 inequality. Growing circuits of this kind remain open here, as §4 of the study says. The descriptions of F1, F2.2 and W58.3 there agree with their statements.

**Optional wording.** In §3 ⟨1⟩1 it is the pair $\eta,C\eta$ that is orthonormal, rather than its span. The proof already says this and the verdict does not depend on the edit.
