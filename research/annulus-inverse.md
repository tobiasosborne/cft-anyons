# Which local couplings reproduce prescribed annulus rates?

*14 December 2026. [Review and scope](reviews/annulus-inverse.md).*

**Question.** Prescribe radial rates first. Which finite family of local couplings makes independently fixed cap packets obey them at every size, and what does a solution prove?

**Answer in brief.** For fixed packets the generator test is convex in the couplings, with a quadratic residual and one matrix inequality (A11a). A compact ball turns feasibility at every finite truncation into one coupling for all dyadic sizes, with no claim that it exists (A11b). The residual gives a one-sided Duhamel bound for annuli with rolled seam (A11c). First moments are not enough (A11d). A linear overlap version is necessary and not sufficient (A11e). Packets, spins and velocity are extra input.

## 1. Setting

Let $B_1,\dots,B_m$ be a real basis of self-adjoint densities in $\mathrm{End}(Y^{\otimes2})$ modulo constants and divergences ([K13](densities.md)). For $b\in\mathbb R^m$ put $H_{N,z}(b)=\sum_jb_jH_{N,z}(B_j)$ on finite-dimensional sectors $\mathcal H_{N,z}$, $z\in Z$ finite and $N=2^nN_0$. The vector $b$ is common to all sectors and sizes. Each sector carries a unitary $U$ with $U^N=\theta_z$ commuting with every $H_{N,z}(B_j)$, the [translation across the seam](annulus-lattice.md).

Fix before $b$ varies a scale $\kappa_N>0$, a unit vacuum packet $y_N\in\mathcal H_{N,1}$ and packets $X_{N,z}$ with columns in $U$-eigenspaces of eigenvalue $e^{2\pi is_i/N}$. Require $\|X\|\le C$ and Gram $G=X^*X\ge\gamma_0>0$. The vacuum $y_N$ is a column with rate $0$. Nothing is an eigenvector or heat function found by fitting. A curve $X(u)$ on a finite band enters as a positive weighted sum of the same forms, with $b$-independent defect $\partial_uX+X\Delta$.

Put $D_N(b)=\kappa_N\big(H_N(b)-\langle y_N,H_{N,1}(b)y_N\rangle I\big)=\sum_jb_jD^{(j)}$, linear in $b$, with one shift for all sectors. Let $\Delta=\mathrm{diag}(\Delta_i)\ge0$ with some $\Delta_i>0$, and $R=D_N(b)X-X\Delta$ stacked over sectors. Velocity is the scale of $b$. Either fix it by one linear constraint chosen in advance or leave it free, so that $\Delta$ sets the scale.

## 2. Results

**A11a.** Let $v_j=D^{(j)}X$, $w=X\Delta$, $\Gamma_{jk}=\mathrm{Re}\langle v_j,v_k\rangle_{HS}$ and $\gamma_j=\mathrm{Re}\langle v_j,w\rangle$. Then $\|R\|_{HS}^2=b^\top\Gamma b-2b^\top\gamma+\|w\|^2$ with $\Gamma\ge0$. The unconstrained minimisers solve $\Gamma b=\gamma$, so they form $\Gamma^+\gamma+\ker\Gamma$, with minimum $\|w\|^2-\gamma^\top\Gamma^+\gamma$. The set
$$K_N(\eta,\epsilon)=\{b\mid\|b\|\le\beta,\ \|R\|_{HS}\le\eta,\ D_N(b)+\epsilon I\succeq0\text{ on every sector}\}$$
is compact, convex and cut out by a linear matrix inequality and a convex quadratic.

*Proof.* Expand. $\Gamma$ is a Gram matrix of real-embedded vectors, so $\gamma=\Gamma c$ for the coefficients of the projection of $w$ onto their real span. $\square$

Exact $D\ge0$ is not demanded. Since $\langle y_N,D y_N\rangle=0$, it would force $D^{1/2}y_N=0$, so $y_N$ would be an exact ground vector. With $\epsilon_N\to0$ no sector lies more than $\epsilon_N/\kappa_N$ below the energy of $y_N$. This does not make $\|Dy_N\|$ small, so the residual is a separate demand.

**A11b.** Let $\eta_n,\epsilon_n\downarrow0$ and $K_n=K_{2^nN_0}(\eta_n,\epsilon_n)$. If every $K_0\cap\dots\cap K_n$ is nonempty then $\bigcap_nK_n\ne\emptyset$. Every $b$ there meets the residual and matrix inequality at all dyadic sizes. If $\Gamma_{N_0}\ge g>0$ the ball is automatic with $\beta=(\eta_0+\|w_{N_0}\|)/\sqrt g$. Feasibility size by size gives no common $b$, since the $K_n$ may be pairwise disjoint.

*Proof.* The sets $K_0\cap\dots\cap K_n$ are nested, compact and nonempty. The bound on $\beta$ follows from $\|\sum_j b_jv_j\|\le\eta_0+\|w\|$. $\square$

An empty finite intersection is a finite certificate that this packet-and-rate pair fails. Agreement on a single finite truncation does not establish feasibility for the whole tower.

**A11c.** For $b\in K_N(\eta,\epsilon)$, $t\ge0$ and $l\in\mathbb Z$, with $\Theta_l=\mathrm{diag}(e^{2\pi ils_i/N})$,
$$\|e^{-tD}U^lX-X\Theta_le^{-t\Delta}\|\le te^{t\epsilon}\|R\|,\qquad\|X^*e^{-tD}U^lX-G\Theta_le^{-t\Delta}\|\le Cte^{t\epsilon}\|R\|.$$

*Proof.* Duhamel gives $e^{-tD}X-Xe^{-t\Delta}=-\int_0^te^{-(t-s)D}Re^{-s\Delta}ds$. Here $\|e^{-(t-s)D}\|\le e^{(t-s)\epsilon}$ and $\|e^{-s\Delta}\|\le1$. Since $U$ commutes with $D$ and $U^lX=X\Theta_l$ exactly, the same bound holds after $U^l$. Multiply by $X^*$ for the second. $\square$

The bound is linear in $\|R\|$, uses $X$ on one side only, and covers all widths, angles and sectors from one residual. After the shift $D+\epsilon_N\ge0$, items 3 and 5 of [A3](annulus-test.md) apply, since they use only boundedness and a small intertwining defect. Pairings across sectors or sizes are not controlled. The common $b$ is the only link between scales, and no coherence with refinement follows.

**A11d.** Let $Q$ project onto $\mathrm{ran}\,X$ and $E=X^*DX-G\Delta$. Then
$$\|R\|_{HS}^2=\mathrm{Tr}(E^*G^{-1}E)+\|(1-Q)DX\|_{HS}^2.$$
The first term is the error in the first moments. The second is independent of the target and vanishes exactly for an invariant range.

*Proof.* $QR=XG^{-1}X^*R$ and $X^*R=E$, while $(1-Q)R=(1-Q)DX$. $\square$

*Example.* For $n=1$ and one spin let $x=\sqrt{1-p}\,\psi_0+\sqrt p\,\psi_E$ with $D\psi_E=E\psi_E$, $D\psi_0=0$ and $E=\Delta/p$. Then $\langle x,Dx\rangle=\Delta$ for every $p$, while $\|R\|^2=\Delta^2(1/p-1)\to\infty$ and $\langle x,e^{-tD}x\rangle=1-p+pe^{-t\Delta/p}\to1\ne e^{-t\Delta}$. Linear first-moment equations in $b$ can hold for couplings that fail the annulus test.

**A11e.** Take $b$-independent probes $\phi_k$ with $\|\phi_k\|+\|D^{(j)}D^{(j')}\phi_k\|\le C$ for all $j,j'$. Put $\omega_{ki}(b)=\langle D(b)\phi_k,x_i\rangle-\Delta_i\langle\phi_k,x_i\rangle$, which is affine over the real couplings $b$. Assume $\|b\|\le\beta$ and the common lower floor throughout.

1. If $\|e^{-tD}X-Xe^{-t\Delta}\|\to0$ for one $t>0$ and $\epsilon_N\to0$, then $\omega_{ki}\to0$. No bound on $\|DX\|$ is needed.
2. A finite probe family need not suffice. Let $D$ have eigenvalues $0,1,3$ with orthonormal eigenvectors $y,u,v$. For $x=(u+v)/\sqrt2$ and $\Delta=2$, both probes $x,y$ give zero weak residual. Yet $\|(D-2)x\|=1$ and the heat residual at every $t>0$ is nonzero. This fixed finite example has bounded probe graph norms.
3. Take the probes $x_i$ and $D^{(j)}x_i$ for each column, within the standing bound, and $\|b\|\le\beta$. Then $\omega\to0$ for all of them is equivalent to $R\to0$. The weak form gains only when probes are smoother than the packets.

*Proof.* For item 1 put $D'=D+\epsilon_N\ge0$. By A3 item 3 with $f_E=\min(d,E)$ and $E>\max\Delta_i$, $\langle\phi,f_E(D')X\rangle-\langle\phi,X\Delta\rangle\to0$. Also $|\langle\phi,(D'-E)_+X\rangle|\le\|X\|\|D'^2\phi\|/E$. Let $N\to\infty$ and then $E\to\infty$. For item 3, $\|R_i\|^2=\sum_jb_j\langle R_i,D^{(j)}x_i\rangle-\Delta_i\langle R_i,x_i\rangle$. $\square$

## 3. Strengths and limits

- *Strength.* The prescribed rates act on the $m$ couplings, and failure at a finite size falsifies the pair of packets and rates.
- *Extra input.* Packets, spins and exact velocity are new data. Independent local caps are not constructed here, and finding them without using $b$ is a genuine open problem.
- *Too strong.* $R\to0$ is strictly stronger than the bounded-width test, by the tail example of [A3](annulus-test.md). Sharp lattice packets can have small weight at energy $\sim\kappa_N$, which can make $\|DX\|$ diverge, and finite $\Delta$ cannot hold descendant towers. Smoothing independent of $b$ and a relative bound on $D^{(j)}$ would be needed.
- *Global condition.* The matrix inequality involves sectors of exponential dimension, so a proof needs analytic ground-state bounds.
- *Not implied.* Highest weight, other states, a net and the Virasoro relations.

## 4. Half-$E_8$ and checks

For $Y=1\oplus x$ the space of $b$ has dimension $12$ before fixing velocity ([H11](densities.md)). No packets, sectors or rates are assigned here.

[A12](annulus-resolvent.md) gives an equivalent weighted test for bounded annuli within a fixed graph-norm neighbourhood. No family has yet been shown feasible.
