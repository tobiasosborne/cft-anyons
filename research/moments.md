# Spectral moments and the staggered branch

*14 December 2026. Argument by the Astra coordinator, typeset and refereed by Opus 5.5. [Review and scope](reviews/moments.md).*

**Question.** A density built from fine Temperley–Lieb-type terms by a fixed filter carries a staggered copy of every Fourier mode. If the vacuum spectral targets hold, how fast must the filter suppress that copy for iterated commutators with the Hamiltonian to stay bounded on the ground vector?

**Answer in brief.** Its zero at $-1$ must have order at least $R+2$ for the $R$th commutator. So no fixed finite filter with $c>0$ meets bounds of every order, and the shortest option at second order is the five-term filter $(1,4,6,4,1)/8$.

## 1. Setting and hypotheses

On $\mathbb Z/2N$ let $U_r$ be self-adjoint with $\|U_r\|\le u$, and let $U_r,U_s$ commute at cyclic distance greater than $1$. Fix real $a\ne0$, put $S=a\sum_rU_r$ and $G=S-\min S\ge0$.

- **(G)** $\Omega$ is a unit vector with $G\Omega=0$. Write $\langle X\rangle=\langle\Omega,X\Omega\rangle$.
- **(T)** $\langle U_{r_1+1}\cdots U_{r_n+1}\rangle=\langle U_{r_1}\cdots U_{r_n}\rangle$ for all words of length $n\le2R+5$. The fine shift need not be implemented on the Hilbert space.
- **(W)** $h_j=a\sum_lw_lU_{2j+l}$ for a fixed real finite Laurent polynomial $W(t)=\sum_lw_lt^l$ with $W(1)=2$ and $W(-1)=0$. Let $m\ge1$ be the order of the zero of $W$ at $-1$ and write $W(t)=(1+t)^mV(t)$ with $V(-1)\ne0$.
- **(F)** $F_k=\langle[E_{-k},[H,E_k]]\rangle$ obeys $F_1\to0$ and $F_2\to2c$ with $c>0$.

By [R17](filter.md), (G), (T), (W) and (F) imply $m\ge3$. Its folding calculation uses only words of length three.

Here $\kappa=N/(2\pi)$, $H=\kappa G$ and $E_k=\kappa\sum_je^{2\pi ikj/N}h_j$. Since $W(\pm1)$ fix the even and odd weight sums, $\sum_jh_j=S$. Put $D(p)=\sum_re^{ipr}U_r$, so $D(p)^*=D(-p)$, and
$$M_l(p)=\frac{\langle D^*G^lD\rangle+\langle DG^lD^*\rangle}{2N}\ \ge0,\qquad p\in\tfrac\pi N\mathbb Z .$$

## 2. Results

**R18.** Assume (G), (T), (W) and (F), and fix an integer $R\ge1$.

1. $\liminf M_1(\pi)>0$.
2. $M_3(\pi+\pi/N)$ is bounded below by a positive constant for all large $N$.
3. $M_{2R}(\pi+\pi/N)$ is bounded below by a positive constant, and $\|H^RE_1\Omega\|^2+\|H^RE_{-1}\Omega\|^2\ge\gamma N^{2R+3-2m}$ with $\gamma>0$.
4. Hence if $\|\operatorname{ad}^R_H(E_{\pm1})\Omega\|$ is bounded in $N$ then $m\ge R+2$.
5. Conversely, if $m\ge R+2$ the staggered part of $\operatorname{ad}^R_H(E_{\pm1})\Omega$ has norm $O(N^{-1/2})$.

## 3. Proof

**Folding.** With $p=\pi k/N$ and $t=e^{-ip}$, splitting $r=2j+l$ by parity gives
$$E_k=\tfrac{\kappa a}2\big(W(t)D(p)+W(-t)D(p+\pi)\big).$$
The shift multiplies $D(p)$ by $e^{-ip}$ and fixes $G$, so by (T) every pairing of a $D(p)$ branch with a $D(p+\pi)$ branch acquires the factor $-1$ and vanishes. Since $G\Omega=0$, $\langle[X^*,[G,X]]\rangle=\langle X^*GX\rangle+\langle XGX^*\rangle$, and therefore
$$F_k=\tfrac{a^2\kappa^3(2N)}4\Big(|W(t)|^2M_1(p)+|W(-t)|^2M_1(p+\pi)\Big),$$
$$\|H^RE_k\Omega\|^2+\|H^RE_{-k}\Omega\|^2=\tfrac{a^2\kappa^{2R+2}(2N)}4\Big(|W(t)|^2M_{2R}(p)+|W(-t)|^2M_{2R}(p+\pi)\Big).\tag{1}$$

**Odd moments are local.** Put $Y=\operatorname{ad}^n_G D$. As $G\Omega=0$, $G^nD\Omega=Y\Omega$ and $G^nD^*\Omega=(-1)^nY^*\Omega$, so $2NM_{2n+1}=\langle[Y^*,[G,Y]]\rangle$. Now $Y=\sum_re^{ipr}X_r$ with $X_r$ a shift of $X_0$ supported within distance $n$ of $r$, and $[G,X_r]$ within $n+1$. The commutator vanishes unless $|r-r'|\le2n+2$, and (T) makes each term depend on $r-r'$ only. So on the grid $M_{2n+1}$ equals a trigonometric polynomial of degree at most $2n+2$ whose coefficients are bounded by a constant depending on $n,a,u$ only. Replacing it by its even real part changes no grid value, so we may write $M_{2n+1}=\sum_db_d\cos dp$. Its derivatives of first and second order are bounded uniformly and its derivative vanishes at $\pi$. Since $D(0)=S/a$ commutes with $G$, $M_l(0)=0$ for $l\ge1$. With $v=\sin^2\frac p2$ the degree-two case reads $M_1=v(A_N+B_Nv)$ with bounded $A_N,B_N$. Even moments have no such form, because $\langle Y^*Y\rangle$ is not a sum of local commutators.

**Moment inequalities.** $M_l(p)=\int\lambda^l\,d\mu_p$ for the positive measure $\mu_p$ made from the spectral measures of $G$ in $D\Omega$ and $D^*\Omega$, divided by $2N$. Hölder gives $M_j\le M_i^{\theta}M_k^{1-\theta}$ when $j=\theta i+(1-\theta)k$, $0\le\theta\le1$. Parseval gives $\frac1{2N}\sum_pM_0(p)=\frac2{2N}\sum_r\|U_r\Omega\|^2\le2u^2$, the sum running over the $2N$ grid points.

**Item 1.** Take $k\in\{1,2\}$. As $|W(-t)|^2\le C|p|^{2m}$ and $M_1$ is bounded, the second term in $F_k$ is $O(N^{4-2m})\to0$ since $m\ge3$. In the first, $|W(t)|^2=4+O(p^2)$ and $v=\frac{p^2}4+O(p^4)$, and $F_1$ forces $N^2A_N=O(1)$. So
$$F_k=a^2\Big(\tfrac{k^2N^2A_N}{16\pi}+\tfrac{\pi k^4B_N}{64}\Big)+o(1).$$
Subtracting four times the case $k=1$ from the case $k=2$ gives $B_N\to\frac{32c}{3\pi a^2}$, and then $A_N\to0$. So $M_1(\pi)=A_N+B_N\to\frac{32c}{3\pi a^2}>0$.

**Item 2.** Let $L>0$ bound $|M_1'|$ and $\delta=\frac12\liminf M_1(\pi)$. For large $N$, $M_1\ge\delta/2$ when $|p-\pi|\le\eta=\min\{\pi/2,\delta/(2L)\}$. Write $\mu=M_3(\pi)$ and let $C>0$ bound $|M_3''|/2$. Since $M_3'(\pi)=0$, $M_3(p)\le\mu+C(p-\pi)^2$ for every $p$. Hölder with $1=\frac23\cdot0+\frac13\cdot3$ gives $M_0\ge M_1^{3/2}M_3^{-1/2}$, and so near $\pi$
$$M_0(p)\ge\frac{(\delta/2)^{3/2}}{\sqrt{\mu+C(p-\pi)^2}} .$$
At $p=\pi$ the first moment is positive, so $\mu>0$. Use only the right half of this neighbourhood, with $p=\pi+j\pi/N$ and $0\le j\le\lfloor N\eta/\pi\rfloor$. The left rectangles of the decreasing lower bound cover $[0,\eta]$. Thus
$$2u^2\ge\frac1{2N}\sum_pM_0(p)\ge\frac{(\delta/2)^{3/2}}{2\pi\sqrt C}\operatorname{arsinh}\Big(\eta\sqrt{C/\mu}\Big).$$
The left side is fixed, so $\mu$ is bounded below by a positive constant. Then $M_3(\pi+\pi/N)\ge\mu-C\pi^2/N^2$ is bounded below too. Equivalently, along a subsequence with $M_3(\pi)\to0$ the grid average of $M_0$ would diverge logarithmically, against Parseval.

**Item 3.** At $p_*=\pi+\pi/N$ let $\mu_*$ be the bound of item 2. For $R\ge2$, Hölder with $3=\theta+(1-\theta)2R$ gives $M_{2R}\ge\mu_*^{(2R-1)/2}M_1^{-(2R-3)/2}$, and $M_1$ is bounded above. For $R=1$ use $3=\frac23\cdot2+\frac13\cdot5$, so $M_2\ge\mu_*^{3/2}M_5^{-1/2}$ with $M_5$ bounded above. Drop the first term in (1) at $k=1$. As $|W(-t)|=|1-t|^m|V(-t)|$, $|1-t|=2\sin\frac\pi{2N}\ge\frac2N$ and $V(-t)\to V(-1)\ne0$, the second term is at least $\gamma N^{2R+3-2m}$.

**Items 4 and 5.** As $H\Omega=0$, $\operatorname{ad}^R_H(E_{\pm1})\Omega=H^RE_{\pm1}\Omega$. Boundedness and item 3 give $2R+3-2m\le0$, so $m\ge R+2$. For item 5, Cauchy–Schwarz gives $M_{2R}\le\sqrt{M_{2R-1}M_{2R+1}}$, and both odd moments are bounded. The staggered part of (1) is then $O(N^{2R+3-2m})=O(N^{-1})$ in squared norm. $\square$

## 4. What follows

- **All orders.** A finite $W\ne0$ has finite $m$. So no fixed finite filter meets (F) with $c>0$ together with bounds on $\operatorname{ad}^R_H(E_{\pm1})$ at the ground vector for every $R$. The strip hypothesis (C$_\infty$) of [R8](bridge.md), read for such a density and evaluated at a lattice ground vector obeying (G) and (T), is a bound of exactly this kind.
- **Second order.** The order-two bound of [R9](two-bounds.md) needs $m\ge4$. A Laurent polynomial divisible by $(1+t)^4$ has support spanning at least five consecutive indices, with equality only for $\lambda t^s(1+t)^4$. With $W(1)=2$ the unique shortest filter is $(1,4,6,4,1)/8$ up to translation.
- **Which R9.** R8 and R9 assume $h_j$ on two neighbouring cells. In the two-edge picture of [two-edges.md](two-edges.md) such $h_j$ uses at most three consecutive $U$, so $m\le2$, which R17 already excludes. The two bullets above therefore concern the extension of the energy bounds to densities of longer fixed support. [R19](five-tap.md) proves the conditional bridge for the five-tap case. R18 uses the assumptions stated in §1.
- **Scope.** Only the staggered branch of $E_{\pm1}$ on the ground vector is controlled. Nothing is claimed for the smooth branch, for other states, or for other $k$, though item 2 extends to fixed $k$ by the same Taylor step.

## 5. The running example

[H12](two-edges.md) realises the fine bonds on the two-label half-$E_8$ site. For the negative sign [H14](parity.md) supplies an exact ground state invariant on words of every length. It supplies neither the spectral targets nor the relative energy bounds. The choice of five taps removes the staggered obstruction at order two. The small-momentum estimates remain open.

## References

- [bridge.md](bridge.md), R8 hypothesis (S) with (C$_\infty$). [two-bounds.md](two-bounds.md), R9 hypothesis (H2) at $r\le2$.
- [energy.md](energy.md), the definition of (C$_R$) as a lattice bound on every vector.
- [two-edges.md](two-edges.md), H12 for the fine generators. [parity.md](parity.md), H14.
