# Gluing annuli along the dyadic tower

*14 December 2026. [Independent review](reviews/annulus-gluing.md). Argument by GPT-6.3 Astra, refereed and written up by Sonnet 5.5.*

**Question.** Fixed packets of vectors sit on each ring of a dyadic tower. What exact data make them converge to nonzero limits, and can a block map carry the vacua along?

**Answer in brief.** Same-level Gram matrices cannot decide. The cross-shell overlap does, through an exact residual, and summable residuals give nonzero Cauchy limits whose windows are inherited on their span only (A8.1–5). In the negative cup model, however, the fine vacuum keeps weight on a projection that every block map $W^{\otimes N}$ annihilates, so no such tower carries the vacua (A8.6). No state convergence is claimed.

## 1. Setting

For a simple puncture $z=(a,e)$ and a site $Y$ let $K_{z,N}=\mathrm{Hom}(a,Y^{\otimes N})$ with $\langle f,g\rangle=\mathrm{Tr}_a(f^*g)$, and let $U=L_Y^{-1}$, $\Pi_s$ be the rotation and momentum projections of [A1, A2](annulus-lattice.md). Take $W\colon Y\to Y^{\otimes2}$ with $W^*W=1$ and $V_Nf=W^{\otimes N}f$, an isometry. Put $N_j=2^jN_0$, $K_j=K_{z,N_j}$, $V_j=V_{N_j}$, and let $H_\infty$ be the Hilbert direct limit with isometries $\iota_j$, $\iota_{j+1}V_j=\iota_j$.

Take nonzero packets $X_j\colon\mathbb C^m\to K_j$. Put $G_j=X_j^*X_j$, $M_j=X_{j+1}^*V_jX_j$, $P_j=X_jG_j^+X_j^*$ and
$$R_j=G_j-M_j^*G_{j+1}^+M_j,\qquad\varepsilon_j=\|(1-P_{j+1})V_jP_j\|.$$
For the vacuum take $z=1$, $Y=u\bar u$ and the unit ground vector $\Omega_N$ of $-\sum_iU_i$ on $K_{1,N}$ ([G3](vacuum-circle.md)). The algebras $A_r,T_r$ and projection $f_r$ are those of [G1](first-excess.md), and $w_N$ is the weight of §2 item 6. Write $G^+$ for the Moore–Penrose inverse and $G^{+1/2}$ for its positive square root.

**Fixed columns.** If the basis and phases of the candidates matter, use
$$(V_jX_j-X_{j+1})^*(V_jX_j-X_{j+1})=G_j+G_{j+1}-M_j-M_j^*.$$
Summability of the square roots of the norms on the right makes the embedded columns Cauchy by the triangle inequality. If $G_j\to G>0$, their limit has Gram $G$. On a column with fixed spin $s$, [A3](annulus-test.md) then carries $e^{-tD_j}U_j^{l_j}X_j$ to the corresponding limiting column times $e^{-t\Delta+is\varphi}$ when $2\pi l_j/N_j\to\varphi$ and the same-size radial test holds. This is a statement on those columns only.

The following version allows the basis to move. The projection recursion tracks subspaces, so it need not preserve individual labels.

## 2. Results

**A8.**

1. *Seam.* $V_NU=U^2V_N$. For simple $z$, $V_N\Pi_s=(\Pi_s+\Pi_{s+N})V_N$, where the right projections live on $K_{z,2N}$.
2. *Residual.* $\|(1-P_{j+1})V_jX_jc\|^2=c^*R_jc$ and $\varepsilon_j^2=\|G_j^{+1/2}R_jG_j^{+1/2}\|\le\|R_j\|/\lambda^+_{\min}(G_j)$.
3. *Limits.* Let $\varepsilon_j<1$ and $\sum_j\varepsilon_j<\infty$. Put $\psi_0=X_0c$ and $\psi_{j+1}=P_{j+1}V_j\psi_j$. Then $\iota_j\psi_j$ is Cauchy with limit $\Psi c$, and $\kappa\|X_0c\|\le\|\Psi c\|\le\|X_0c\|$ for $\kappa=\prod_j(1-\varepsilon_j^2)^{1/2}>0$.
4. *Windows.* Let $Q_j$ project $K_j$ onto a spin set and an energy window of the commuting $D_j,\Pi_s$. Then $\limsup_j\mathrm{dist}(\Psi c,\iota_jQ_jK_j)\le\limsup_j\|(1-Q_j)\psi_j\|$. If $\mathrm{ran}(X_j)\subseteq Q_jK_j$ for every $j$ this vanishes, and the radial defect obeys $\|(1-Q_{j+1})V_j\psi_j\|\le\varepsilon_j\|\psi_j\|$. So $\Psi(\mathbb C^m)\subset S_Q=\{\xi:\mathrm{dist}(\xi,\iota_jQ_jK_j)\to0\}$, a closed subspace. If $D_j\ge0$, $X_j=e^{-bD_j}\Phi_j$ for fixed probes $\Phi_j$ with $\|\Phi_j c^{(j)}\|\le B\|\psi_0\|$, then the energy-only window $[0,E]$ has right side $\le Be^{-bE}\|\psi_0\|$, where $\psi_j=X_jc^{(j)}$.
5. *Gram alone.* Let $K_j=\mathbb C^2$, $V_j=1$, $X_j=e_{1+(j\bmod2)}$. Then $G_j=1$ for all $j$, $M_j=0$, and every sequence in $\mathrm{ran}\,X_j$ that converges tends to $0$.
6. *Block obstruction.* Let $v\colon Y\to Y^{\otimes2}$ insert a cup, so $v^*v=1$, and let $f_4$ project on the common kernel of the three caps of $Y^{\otimes2}$.
   - (a) If $A_4=T_4$ and $f_4\ne0$ then $f_4W=0$ for every morphism $W\colon Y\to Y^{\otimes2}$. Hence $V_Nf$ is killed by $f_4$ on every aligned pair of fine cells, for every $z$.
   - (b) If $A_2=T_2$, $W^*W=1$ and $\mathrm{Tr}f_4>\mathrm{Tr}Y$, then with $Q=WW^*$, $\kappa'=1-\mathrm{Tr}Y/\mathrm{Tr}f_4$ and $E$ the trace-preserving expectation onto $T_4$, $E(1-Q)\ge\kappa'f_4$.
   - (c) For $z=1$, $2N\ge5$ fine cells and an aligned pair $I$, $w_N=\langle\Omega_{2N},(f_4)_I\Omega_{2N}\rangle\ge2C(\delta,4)\,\mathrm{Tr}f_4>0$ by [G8](construction.md), uniformly in $N$. So in case (a), $|\langle\Omega_{2N},V_N\psi\rangle|^2\le1-w_N$ for unit $\psi$. In case (b) the bound is $1-\kappa'w_N$.

## 3. Proofs

**Item 1.** [A1](annulus-lattice.md) items 2 and 3 give $L_Y^2=L_{Y^{\otimes2}}$ and covariance in $T\in\mathrm{End}(V)$. Item 2 holds for a morphism $W\colon X\to X'$ in place of $S$: the proof uses only (T) and naturality of $e$ (referee check, see the review). Writing $W^{\otimes N}f=(1\otimes T)(W\otimes1)f$ with $T=W^{\otimes N-1}$, $L_{Y^{\otimes2}}W^{\otimes N}f=(T\otimes1)(1\otimes W)L_Yf=W^{\otimes N}L_Yf$. Invert for $U$. For momenta, $\Pi^{(N)}_s=\frac1N\sum_{l<N}e^{-2\pi isl/N}U^l$, so $V\Pi_s^{(N)}=\frac1N\sum_le^{-2\pi isl/N}U^{2l}V=(\Pi_s^{(2N)}+\Pi_{s+N}^{(2N)})V$, since odd powers cancel in the sum.

**Item 2.** $P_{j+1}=X_{j+1}G_{j+1}^+X_{j+1}^*$ is the projection onto $\mathrm{ran}X_{j+1}$, so $\|P_{j+1}V_jX_jc\|^2=c^*M_j^*G_{j+1}^+M_jc$, while $\|V_jX_jc\|^2=c^*G_jc$. Since $R_j\le G_j$, the supremum of $c^*R_jc/c^*G_jc$ over $c\perp\ker G_j$ is $\varepsilon_j^2$.

**Item 3.** $\psi_j=X_jc^{(j)}$ with $c^{(j+1)}=G_{j+1}^+M_jc^{(j)}$, linear in $c$. Then $\|\iota_{j+1}\psi_{j+1}-\iota_j\psi_j\|=\|(1-P_{j+1})V_j\psi_j\|\le\varepsilon_j\|\psi_j\|\le\varepsilon_j\|\psi_0\|$, and $\|\psi_{j+1}\|^2=\|\psi_j\|^2-\|(1-P_{j+1})V_j\psi_j\|^2\ge(1-\varepsilon_j^2)\|\psi_j\|^2$. Summability gives Cauchy, and $\sum\varepsilon_j^2<\infty$ with $\varepsilon_j<1$ gives $\kappa>0$.

**Item 4.** $\|\Psi c-\iota_j\psi_j\|\le\sum_{i\ge j}\varepsilon_i\|\psi_0\|\to0$ and $\mathrm{dist}(\iota_j\psi_j,\iota_jQ_jK_j)=\|(1-Q_j)\psi_j\|$. If $\psi_{j+1}\in Q_{j+1}K_{j+1}$ then $\|(1-Q_{j+1})V_j\psi_j\|\le\|V_j\psi_j-\psi_{j+1}\|$. For the collar, $\|1_{(E,\infty)}(D_j)e^{-bD_j}\Phi_jc^{(j)}\|\le e^{-bE}\|\Phi_jc^{(j)}\|$.

**Item 5.** A convergent $\psi_j=a_je_{j\bmod2}$ has $\|\psi_{j+1}-\psi_j\|^2=|a_j|^2+|a_{j+1}|^2\to0$.

**Item 6.** (a) By [G7](fork.md) $A_4=T_4$ gives $A_2=T_2$, so [G1](first-excess.md) §3 Steps 1 and 4 apply: $v^*v=1$, $f_4v=0$, $f_4\in T_4$ is central and $f_4T_4f_4=\mathbb Cf_4$. So $f_4A_4=f_4T_4=\mathbb Cf_4$, and $f_4Wv^*=\lambda f_4$. Then $f_4W=f_4Wv^*v=\lambda f_4v=0$. Block $j$ acts by postcomposition away from the seam, so $(1\otimes f_4\otimes1)W^{\otimes N}f=(1\otimes f_4W\otimes1)\cdots=0$.

(b) $Q$ is a projection with $\mathrm{Tr}Q=\mathrm{Tr}Y$. By [G1](first-excess.md) Step 6, $E(Q)=cf_4+pE(Q)p$ with $c\,\mathrm{Tr}f_4=\mathrm{Tr}(f_4Q)\le\mathrm{Tr}Q$. So $E(1-Q)\ge(1-c)f_4\ge\kappa'f_4$.

(c) The bound on $w_N$ uses the [G2](rainbow.md) argument with the concrete common-kernel projection, exactly as in [G8](construction.md) Step 4. That step requires only a nonzero $f_4$, its positive trace and the disk pairing from G3. It does not require the first excess to occur at four strands. In (a), $\xi=V_N\psi$ has $(f_4)_I\xi=0$, so $\langle\Omega,\xi\rangle=\langle(1-(f_4)_I)\Omega,\xi\rangle$ and $|\langle\Omega,\xi\rangle|^2\le1-w_N$. In (b), $\xi=Q_I\xi$ and compression ([G3](vacuum-circle.md) item 5) gives $\|(1-Q_I)\Omega\|^2=\langle\Omega,E(1-Q)_I\Omega\rangle\ge\kappa'w_N$. $\square$

## 4. Half-$E_8$

$A_4=T_4$ by [H18](probe.md), and $f_4$ is the central projection onto $y$, which occurs once in $Y^{\otimes2}=2\cdot1+3x+y$ and not in $Y=1\oplus x$. Condition (b) also holds since $\mathrm{Tr}f_4=[5]=\sin(\pi/6)/\sin(\pi/30)\approx4.783$ exceeds $\mathrm{Tr}Y=d^2\approx3.956$, so $\kappa'\approx0.173$. The constant is $w_N\ge6.3\times10^{-47}$.

## 5. Scope

- **Check hierarchy.** Exact algebra for A8.2–6 given the cited statements. Imported without recheck: A1, A2, G1, G3, G7, G8. Numbers only in Diagnostics.
- **Exceptions.** Item 6 leaves overlapping filters open. Other GNS representations, scaling states and $z\ne1$ are outside the stated lower bound. Item 6 is for unit vectors. Collared normalised vectors, which can tend to $\Omega$, are not covered. Blocks shrink with $N$, so no pulled-back coarse state is bounded.
- **Companion.** [A7](annulus-vacuum.md) excludes number-preserving isometries. Item 6 allows number change but only block maps.
- With $m=1$, $X_j=\Omega_{N_j}$ gives $\varepsilon_j^2\ge w_N$, so item 3 fails for vacuum packets.
- The condition $A_4=T_4$ holds exactly when the first fork $s\ge5$ ([G7](fork.md)). Nothing here gives a limit net, dynamics or $D_j\ge0$.
