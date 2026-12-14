# Review of `research/annulus-gluing.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra supplied the statements and proof sketch of A8 as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the README, [overview](../../notes/overview.md), the register, [first-excess.md](../first-excess.md), [rainbow.md](../rainbow.md), [fork.md](../fork.md), [construction.md](../construction.md), [probe.md](../probe.md), [annulus-lattice.md](../annulus-lattice.md) and [annulus-vacuum.md](../annulus-vacuum.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| A8.1, A8.6 | **Accepted** as stated, under the hypotheses written there. A8.6 uses G1, G7 and G8 as reviewed statements. |
| A8.2–A8.5 | **Accepted** as stated. The brief gave only the statements, so the referee wrote these proofs. Independence is weaker, and a third reader would be wise before the register row says `reviewed`. |

## What was checked

- **Seam.** A1 item 2 is stated for $S\in\mathrm{End}(X)$. Block maps need $W\colon X\to X'$. Rederived: $g'=g(W^\vee\otimes1)$ by (T), naturality of $e$ moves $W^\vee$ across $e_{\bar X}$, and (T) turns $(W^\vee\otimes1)R_{X'}$ into $(1\otimes W)R_X$. So $L_{X'}((W\otimes1)f)=(1\otimes W)L_Xf$. With A1.3 this gives $V_NU=U^2V_N$. The momentum identity is a finite Fourier sum.
- **Residual.** $P=XG^+X^*$ is the range projection, so $\|(1-P)Vc\|^2$ is exactly $c^*Rc$, and the relative defect is $\|G^{+1/2}RG^{+1/2}\|$. The greedy vector $P_{j+1}V_j\psi_j$ loses norm exactly by the residual, which gives the product bound $\kappa$.
- **Summability.** The brief's "square roots of residual norms" is the relative $\varepsilon_j$. In absolute terms it needs $\lambda^+_{\min}(G_j)$ bounded below, now written in A8.2.
- **Obstruction.** $f_4W=f_4Wv^*v$ and $f_4Wv^*\in f_4A_4=\mathbb Cf_4$, so $f_4W=0$. Centrality alone is not enough. One also needs $f_4T_4f_4=\mathbb Cf_4$, from G1 Step 4.
- **General condition.** $E(Q)=cf_4+pE(Q)p$ with $c\,\mathrm{Tr}f_4=\mathrm{Tr}(f_4Q)\le\mathrm{Tr}Y$. Compression through $E$ needs G8 item 1, hence $A_2=T_2$. The brief omitted this. It is automatic when $A_4=T_4$, since the first fork then has $s\ge5$ (G7).

## Remarks on the brief

1. In case (a) the obstruction is charge conservation. $f_4$ is a multiplicity-one block of a charge at distance four, which does not occur in $Y$. The new content is the uniform vacuum weight $w_N$ from G8, not the vanishing.
2. The vacuum bound holds for $z=1$ only. For $z\ne1$ only the vanishing $f_4V_N=0$ survives.
3. "Joint spectrum on that span only" is read as inclusion in the closed subspace $S_Q$ of vectors asymptotically in the windows. No limit operator and no eigenvalue equation is claimed. The heat-collar clause needs $D_j\ge0$, which A2 does not prove, and a norm hypothesis on $\Phi_jc^{(j)}$ that I added.
4. With $m=1$ and vacuum packets, item 6 forces $\varepsilon_j^2\ge w_N$, so item 3 cannot apply to vacua. This ties the two parts together.

## Not checked or not claimed

- Positivity $H_{z,N}\ge E_{\rm vac}$, any energy bound, and any limit net.
- The values of G8 constants beyond evaluating its formula at $r=4$.
- Overlapping filters, other GNS representations, collared normalised vectors, non-isometric $W$ outside case (a).

## Diagnostics, not proofs

Random isometric towers, $m=3$, seven steps: the residual formula held to $10^{-9}$ and $\|\psi_{j+1}\|^2\ge(1-\varepsilon_j^2)\|\psi_j\|^2$ at every step. The G8 constant at $r=4$, $\delta=2\cos(\pi/30)$ is $6.34\times10^{-47}$, matching the rainbow review. Exact link-module enumeration gave $\langle f_4\rangle=4.8,\,6.2,\,7.1\times10^{-4}$ at $N=5,6,7$ cells, matching $4.8\times10^{-4}$ in that review. Also $[5]=4.783>d^2=3.956$, $\kappa'=0.173$.

## Integration check

Astra checked the seam on a rectangular intertwiner, the projection recursion and its lower bound. Window inheritance uses the whole range of each packet. The fixed-column identity is the expansion before minimising over the next packet and gives the original labelled-column version by telescoping. The lower bound in item 6 uses only the rainbow part of G8 with $r=4$, and G3 supplies compression. In half-$E_8$ the numerical constant rounds down to $6.3\times10^{-47}$. A8 is accepted under these hypotheses.
