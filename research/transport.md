# Virasoro relations from energy transport, positivity and locality

*14 December 2026. [Review and scope](reviews/transport.md).*

**Question.** [R1](virasoro.md) needs the Möbius Ward identities against every mode. Can these be replaced by energy transport, positivity of the total energy and locality across scales?

## 1. Setting

Keep (L) and (V) of [virasoro.md](virasoro.md) §1: self-adjoint densities $\ell^s_{j,N}$ of range $R$ with $\|\ell^s_{j,N}\|\le CN$, modes $L^s_{m,N}=\sum_j\omega^{smj}\ell^s_{j,N}+\delta_{m,0}a^s_N$ with $a^s_N\in\mathbb R$, isometries $J_N$, and one-mode convergence on lifts of a dense subspace $\mathcal D$ that every $L^s_m$ leaves invariant. As in R1, Step 1, this gives $(L^s_m)^*\supset L^s_{-m}$ on $\mathcal D$ and convergence of $\langle\eta_N,[L^s_{m,N},L^{s'}_{n,N}]\xi_N\rangle$ to $\langle\eta,[L^s_m,L^{s'}_n]\xi\rangle$. Replace (O) and (W) by the following. An *arc* is an open arc of the circle whose closure is not the whole circle.

- **(T) Transport and positivity.** $H=L^+_0+L^-_0$ satisfies $\langle\xi,H\xi\rangle\ge0$ on $\mathcal D$. On $\mathcal D$, for every $n$ and both signs, $[H,L^s_n]=-nL^s_n$ and $[L^s_1,L^s_{-1}]=2L^s_0$.
- **(N) Local net.** For continuous $g$ on the circle put
$$C^s_N(g)=\sum_{j,l}g(l/N)\,(\omega^{s(j-l)}-1)^3\,[\ell^s_{j,N},\ell^s_{l,N}],\qquad T^s_N(g)=J_NC^s_N(g)J_N^* .$$
There are von Neumann algebras $\mathcal M(I)$ on $\mathcal H$, one for each arc $I$, with $\mathcal M(I)\subset\mathcal M(J)'$ whenever $\bar I\cap\bar J=\emptyset$ and $\big(\bigcup_I\mathcal M(I)\big)'=\mathbb C\mathbf 1$. If $\operatorname{supp}g$ is a compact subset of $I$, every weak operator limit of $T^s_N(g)$ lies in $\mathcal M(I)$.

Positivity of the separate $L^s_0$ is not assumed, and neither are $[L^s_{\pm1},L^s_n]=(\pm1-n)L^s_{\pm1+n}$ for $|n|\ge2$. If $a^+_N+a^-_N$ makes $H_N=L^+_{0,N}+L^-_{0,N}$ nonnegative, positivity of $H$ follows from (V). It must then be compatible with the normalisation of $L^s_0$ fixed by $[L^s_1,L^s_{-1}]=2L^s_0$.

## 2. Result

**R2.** Under (L), (V), (T) and (N) there are real $c^\pm$ such that on $\mathcal D$
$$[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\frac{c^s}{12}(m^3-m)\delta_{m+n,0},\qquad[L^+_m,L^-_n]=0 .$$
Moreover $c^s=2a^s$, where $T^s_N(g)\to a^s\int g$ weakly for every continuous $g$.

## 3. Proof

**Step 1. Cubic brackets.** By the fourth-difference bound of R1, Step 2, the operators
$$F^s_k(m)=[L^s_m,L^s_{k-m}],\qquad G_k(m)=[L^+_m,L^-_{m-k}]$$
on $\mathcal D$ are polynomials in $m$ of degree at most three. For $G_k$ the $(j,l)$ phase is $\omega^{m(j-l)}\omega^{kl}$, and the diagonal $j=l$ carries the factor $(\omega^0-1)^4=0$. By Lagrange interpolation the coefficients are finite combinations of brackets, so they are operators that leave $\mathcal D$ invariant.

**Step 2. Opposite chiralities commute.** Jacobi on $\mathcal D$ and (T) give $[H,G_k(m)]=[[H,L^+_m],L^-_{m-k}]+[L^+_m,[H,L^-_{m-k}]]=-(2m-k)G_k(m)$. Write $G_k(m)=\sum_{p\le3}m^pP_p$. The coefficient of $m^p$ gives $[H,P_p]=kP_p-2P_{p-1}$, with $P_4=0$. For $p=4$ this is $P_3=0$. Then $P_{p-1}=\tfrac12(kP_p-[H,P_p])=0$ for $p=3,2,1$. So $[L^+_m,L^-_n]=0$ for all $m,n$, and $[L^s_0,L^s_m]=[H,L^s_m]=-mL^s_m$.

**Step 3. Bounded local averages.** Pairs with $1\le|j-l|\le R$ contribute, and $|\omega^{j-l}-1|\le2\pi R/N$, so
$$\|C^s_N(g)\|\le\frac KN\sum_l|g(l/N)|,\qquad K=4RC^2(2\pi R)^3. \tag{3.1}$$
With $g_k(x)=e^{2\pi iskx}$, $C^s_N(g_k)$ is the lattice third difference at $m=0$ of $[L^s_{m,N},L^s_{k-m,N}]$ (R1, Step 2). By Step 1 of R1 these converge on $\mathcal D\times\mathcal D$, and by (3.1) they are uniformly bounded. R1, Step 4, then gives bounded operators $A^s_k=C^s(g_k)$ that agree on $\mathcal D$ with $\Delta^3F^s_k(0)$, and weak limits $C^s(g)$ of $T^s_N(g)$ for every continuous $g$, linear in $g$. The limit of (3.1) gives $\|C^s(g)\|\le K\|g\|_1$, the $L^1$ norm on the circle of length one.

Relabelling $j\leftrightarrow l$ in $C^s_N(g)^*$ replaces $g(l/N)$ by $\bar g(j/N)$, at a norm cost $O(\sup_{|x-y|\le R/N}|g(x)-g(y)|)$. Hence $C^s(g)^*=C^s(\bar g)$ and $(A^s_k)^*=A^s_{-k}$.

**Step 4. All averages commute.** Take continuous $g,h$ and $M\ge5$. Let $\tilde I_a$ be the arc of half-width $3/4M$ centred at $a/M$, $a\in\mathbb Z/M$. These arcs cover the circle. Overlapping arcs are cyclic neighbours or equal, and for $|a-b|\ge2$ the closures are at distance at least $1/2M$. Let $\{\phi_a\}$ be a continuous partition of unity with $0\le\phi_a\le1$ and $\operatorname{supp}\phi_a\subset\tilde I_a$ compact, so $\int\phi_a\le3/2M$. By linearity $C^s(g)=\sum_aC^s(\phi_ag)$. By (N), $C^s(\phi_ag)\in\mathcal M(\tilde I_a)\subset\mathcal M(\tilde I_b)'$ for $|a-b|\ge2$. The $3M$ remaining ordered pairs satisfy $\|[C^s(\phi_ag),C^s(\phi_bh)]\|\le2K^2\|g\|_\infty\|h\|_\infty(3/2M)^2$, so
$$\|[C^s(g),C^s(h)]\|\le\frac{27K^2}{2M}\|g\|_\infty\|h\|_\infty\to0 .$$
Every $C^s(g)$ commutes with every other, and each $A^s_k$ is normal. The $L^1$ bound is what makes the sum of $3M$ terms small. A bound by $\|g\|_\infty$ alone would not.

**Step 5. Lowering.** $A^s_k$ leaves $\mathcal D$ invariant, and (T) gives $[H,A^s_k]=-kA^s_k$ on $\mathcal D$, since $[H,F^s_k(m)]=-kF^s_k(m)$ for every $m$. The same holds for both signs $s$.

*Lemma.* Let $H\ge0$ be symmetric on a dense subspace $\mathcal D$ that it leaves invariant. Let $A$ be bounded and normal, with $A\mathcal D\subset\mathcal D$, $A^*\mathcal D\subset\mathcal D$, $[H,A]=-kA$ and $[H,A^*]=kA^*$ on $\mathcal D$, where $k>0$. Then $A=0$.

*Proof.* Put $Q=A^*A$, so $Q\mathcal D\subset\mathcal D$ and $[H,Q]=0$ on $\mathcal D$. For $\delta>0$ let $f(t)=1/\max(\delta,\sqrt t)$ and choose real polynomials $p_r\to f$ uniformly on $[0,\|Q\|]$. Set $V=Af(Q)$ and $V_r=Ap_r(Q)$. Each $V_r$ leaves $\mathcal D$ invariant and obeys $[H,V_r^n]=-nkV_r^n$. For $\xi\in\mathcal D$,
$$0\le\langle V_r^n\xi,HV_r^n\xi\rangle=\langle V_r^n\xi,V_r^nH\xi\rangle-nk\|V_r^n\xi\|^2 .$$
Since $V^*V=Qf(Q)^2\le1$ and $V_r\to V$ in norm, letting $r\to\infty$ gives $nk\|V^n\xi\|^2\le\|\xi\|\|H\xi\|$. Normality makes $A$ commute with $Q$, so $(V^n)^*V^n=(Qf(Q)^2)^n\ge\mathbf 1_{[\delta^2,\infty)}(Q)$. Hence $nk\|\mathbf 1_{[\delta^2,\infty)}(Q)\xi\|^2\le\|\xi\|\|H\xi\|$ for every $n$, so the spectral projection annihilates the dense set $\mathcal D$ and vanishes. As $\delta$ is arbitrary, $Q=0$. $\square$

So $A^s_k=0$ for $k>0$, and $A^s_{-k}=(A^s_k)^*=0$. A lower bound on $H$ in place of $H\ge0$ works equally well.

**Step 6. Scalar centre.** For a trigonometric polynomial $g$, $C^s(g)=A^s_0\int g$, and the $L^1$ bound extends this to continuous $g$. Choosing $g$ with compact support in an arc $I$ and $\int g=1$ puts $A^s_0$ in $\mathcal M(I)$ for every arc $I$. For any arc $J$ there is an arc $I$ with $\bar I\cap\bar J=\emptyset$, so $A^s_0\in\mathcal M(I)\subset\mathcal M(J)'$. Hence $A^s_0$ commutes with $\bigcup_J\mathcal M(J)$ and equals $a^s\mathbf 1$. As $A^s_0$ is self-adjoint, $a^s\in\mathbb R$.

**Step 7. The polynomial.** Since $F^s_k(k-m)=-F^s_k(m)$, $F^s_k$ is odd about $m=k/2$, so $F^s_k(m)=\alpha(m-\tfrac k2)+\beta(m-\tfrac k2)^3$ with $6\beta=A^s_k$. For $k\ne0$, $\beta=0$ and $F^s_k(0)=-kL^s_k$ give $F^s_k(m)=(2m-k)L^s_k$. For $k=0$, $\beta=a^s/6$ and $F^s_0(1)=2L^s_0$ give $F^s_0(m)=2mL^s_0+\tfrac{a^s}6(m^3-m)$, so $c^s=2a^s$. $\square$

If $\Omega\in\mathcal D$ is a unit vector with $L^s_n\Omega=0$ for $n\ge-1$, then $a^s=\|L^s_{-2}\Omega\|^2$ as in R1, Step 7. No vacuum is needed for R2.

## 4. Realising (N)

Same-level commutation does not give (N). Two ways to a common space do.

*Cross-level locality.* Suppose all levels act on $\mathcal H$. A level-$N$ local operator supported in $S$ is $J_NXJ_N^*$ with $X$ local on $\mathcal H_N$ and supported in $S$. Assume that for each $d>0$ there is $N_d$ such that level-$N$ and level-$N'$ local operators with supports at distance at least $d$ commute for $N,N'\ge N_d$. Let $\mathcal X(K)$ be the set of weak limit points of bounded sequences of such operators supported in a compact arc $K$, and let $\mathcal M(I)$ be generated by the $\mathcal X(K)$ with $K\subset I$. If $X_N\to X$ and $Y_{N'}\to Y$ weakly with $[X_N,Y_{N'}]=0$ for large $N,N'$, then $X_NY=YX_N$ by taking $N'\to\infty$ at fixed $N$, and $XY=YX$ by taking $N\to\infty$. Hence $\mathcal M(I)\subset\mathcal M(J)'$ for $\bar I\cap\bar J=\emptyset$. For $g$ supported in a compact subset of $I$, $T^s_N(g)$ is a bounded level-$N$ local operator supported in a fixed compact subarc of $I$ for large $N$, so its weak limits lie in $\mathcal M(I)$. Only the irreducibility $(\bigcup_I\mathcal M(I))'=\mathbb C\mathbf 1$ remains to be assumed.

*Inductive limit.* Let $\alpha^N_{N'}$ be unital injective $*$-homomorphisms of the lattice algebras with $\alpha^N_{N'}(\mathcal A_N(I))\subset\mathcal A_{N'}(I_{\varepsilon_N})$, where $I_\varepsilon$ is the $\varepsilon$-neighbourhood and $\varepsilon_N=\sum_{n\ge N}r_n$ is the tail of a summable series. Let $\pi$ be an irreducible representation of the limit algebra on $\mathcal H$ such that $J_N^*\pi(\alpha^N_\infty(X))J_N=X$, with $e_N=J_NJ_N^*\to\mathbf 1$ strongly. Then $J_NXJ_N^*=e_N\pi(\alpha^N_\infty(X))e_N$, and for $\|X_N\|\le B$
$$\big|\langle\eta,(\pi\alpha^N_\infty(X_N)-J_NX_NJ_N^*)\xi\rangle\big|\le B\big(\|(1-e_N)\eta\|\|\xi\|+\|\eta\|\|(1-e_N)\xi\|\big)\to0 .$$
Compressed and uncompressed operators have the same weak limits. Operators at supports of distance $d$ and levels with $\varepsilon_N,\varepsilon_{N'}<d/2$ have images in disjoint arcs at a common finer level, so $\pi\circ\alpha^N_\infty$ commutes across levels by multiplicativity. This is the cross-level locality above, and it gives membership of the weak limits in the corresponding arc algebras. For irreducibility require that the images supported in proper arcs generate irreducibly. This follows from irreducibility of $\pi$ if such patches generate the represented limit algebra, which must be checked when a seam or global degrees of freedom are present.

*Why not same-level.* Let $E_N$ be multiplication by the indicator of $\{\sin2\pi Nx>0\}$ on $L^2(S^1)$ and let $a,b$ be non-commuting matrices. Then $X_N=a\otimes E_N$ and $Y_N=b\otimes(1-E_N)$ commute at each $N$, yet their weak limits $\tfrac12a\otimes1$ and $\tfrac12b\otimes1$ do not. This only shows that weak limits are not multiplicative. The operators have interlaced supports and are not a lattice counterexample. A weakly convergent sequence times a strongly convergent one converges weakly to the product of the limits, but two weakly convergent factors need not. The former is how R1 uses (O). Here one needs a reason why disjointly supported weak limits commute, as furnished by (N).

## 5. Half-$E_8$ diagnostic

The half-$E_8$ densities of [virasoro.md](virasoro.md) §5 have $R=2$ and $C=\kappa/(2\pi)$ with $\kappa=|\alpha|+\tfrac12|\beta|$. The explicit sum over separations $\pm1,\pm2$ is sharper than the generic $K=4RC^2(2\pi R)^3=128\pi\kappa^2$. It gives $\|C^s_N(1)\|\le K=36(2\pi)^3C^2=72\pi\kappa^2$, as in R1 §5.

Suppose each chirality of a scaling limit realised Bischoff's comparator H7 of [half-e8-channel.md](half-e8-channel.md), with $c=8$. Step 6 then predicts $a^s=c/2=4=\|L^s_{-2}\Omega\|^2$, so $\langle\xi_N,C^s_N(1)\xi_N\rangle\to4$ for any normalised lift. Then $4\le K$ forces $\kappa\ge(18\pi)^{-1/2}\approx0.133$. This is a necessary condition on the normalisation only. Modular data fix $c$ only modulo $8$, so another realisation would change the prediction.

Nothing here verifies (V), (T) or (N) for the half-$E_8$ chain.

## 6. Scope and what remains to construct

- Normality is essential. On $\ell^2(\mathbb N)$ the backward shift lowers the number operator by one and is bounded. Step 4 is the only source of normality.
- R2 trades R1's Ward identities for $|n|\ge2$ for (T) and the cross-level locality of §4. It does not weaken R1 in every respect.
- The positivity used here is that of $H=L_0^++L_0^-$. No assumption is made on the sign of the momentum $L_0^+-L_0^-$.
- One route is to construct lattice densities and a Hamiltonian $H_N\ge0$ whose limit has exact transport $[H,L^s_n]=-nL^s_n$ for all $n$ together with $[L^s_1,L^s_{-1}]=2L^s_0$; (ii) common lifts with one-mode convergence (V); (iii) a common Hilbert space or irreducible representation of an inductive limit in which local operators at different fine levels commute (§4). No lattice model is shown to satisfy any of these.
- As in R1, self-adjointness, positive-energy integration and modes with coefficients depending on $m$ are not addressed.

## References

- [virasoro.md](virasoro.md): Steps 1, 2, 4 and 7, and §5 for the half-$E_8$ densities.
- [half-e8-channel.md](half-e8-channel.md): H7, for the comparator with $c=8$ and $\|L_{-2}\Omega\|^2=4$.
