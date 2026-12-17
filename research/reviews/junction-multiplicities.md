# Referee questions for L89

*17 December 2026. Writer’s record for [L89](../junction-multiplicities.md), GPT-6.3 Astra. Independent verdict below.*

Check whether the chosen list of boundary comparisons is sufficient and which direction is purely kinematic. Check the finite minimum on corners, the roles of the representation multiplicities and the unitality hypothesis, and the passage to a Gibbs probability without commutation assumptions.

## Independent verdict

*17 December 2026. Signed Claude Opus 5.5, independent referee. L89.1 and L89.2 accepted as stated, with every numbered step. No repair is required.*

- **L89.1, ⟨1⟩1.** For isometry-normalised $f,g$ one has $\langle L_\gamma f,L_{\gamma'}g\rangle=\langle f,g\rangle\langle\gamma,\gamma'\rangle$, since $f^*g$ is scalar on a simple and zero between inequivalent simples. Simplicity of $v$ makes $\gamma^*\gamma'$ scalar. Resolving $1_X$ gives surjectivity. No dimension factor is missing.
- **L89.1, ⟨1⟩2 and QED.** The stated junctions are sufficient. They span $H^{\mathcal M}_{uv}(X)$, so $T^{\mathcal M}_{uv}$ is determined by the $T_a$. The components $(1,a)$ of the regular module then give one word morphism, and it is unique because $V_a(X)$ is the whole space $\operatorname{Hom}_{\mathcal C}(a,X)$. Conversely, postcomposition commutes with precomposition by $\gamma$, so this direction is purely kinematic. For heat, a positive $e^{-tH}$ has the block form exactly when $H$ does, once the zero of energy is common to all comparisons.
- **L89.2, ⟨1⟩1–2.** A unital copy of $M_r$ on $pM_kp$ forces $r$ equivalent diagonal projections in every block, so $r$ divides each $\operatorname{rank}p_a$. The converse and the zero corner are correct. Since the retained weight is $\sum_a\operatorname{Tr}(D_{ak}p_a)$, no commutation of $p$ with $\rho_k$ is used. The maximum is the sum of the $r\lfloor m_{ak}/r\rfloor$ largest eigenvalues of each $D_{ak}$. The dimension of $R_{ak}$ enters only through $D_{ak}$.
- **L89.2, ⟨1⟩3.** $V_k^*V_k=J^*j_kj_k^*J\to1$ strongly, so L78 and L79.2 apply with $F=M_r(\mathbb C)$ unital on $\mathcal H$. In ⟨2⟩2 the compression $j_k^*J\rho J^*j_k$ is exactly $V_k\rho V_k^*$, and A15.1 supplies trace-norm convergence at $\beta$ itself. The last bound is $\operatorname{Tr}(\rho_k(1-p_k))\le\|\rho_k-V_k\rho V_k^*\|_1+\operatorname{Tr}(\rho V_k^*(1-p_k)V_k)$, and both terms vanish.
- **L89.2, QED.** The obstruction runs from recoverability to $\Delta_{r,k}\to0$. The converse is not claimed and would be false without further input, as the study says. A type III factor on a separable space contains a unital $M_r$ for every $r$. With $r=b+1$, a block with $m_{ak}\le b$ has $\lfloor m_{ak}/r\rfloor=0$ and is discarded in full, which bounds its total weight by $\Delta_{r,k}$. The factor must have unit $1_{\mathcal H}$ and lie in the lossless algebra of the tested window, as stated.

**Scope clarifications.** The regular comparisons alone impose no restriction on the matrices $T_a$. They only name them. The other strips are then forced to use the same matrices. The resulting $T$ is an arbitrary endomorphism of the whole word $X$, so L89.1 says nothing about its range when $X=Y^l$. In the half-$E_8$ example the multiplicities $2,3,1$ agree with $Y^2=2\cdot1+3x+y$, and the asserted minimum loss for $r=2$ is correct.
