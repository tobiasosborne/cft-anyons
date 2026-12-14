# Commutator range of chiral densities and the central charge

*14 December 2026. [Independent review and scope](reviews/range.md).*

**Question.** If lattice Virasoro modes are Fourier sums of one fixed local density, how far must that density reach for a nonzero central charge, and what does chiral transport then fix?

## 1. Setting

On the $N$-cell ring put $\theta=2\pi/N$, $\kappa=N/(2\pi)$ and, for $s=\pm$,
$$L^s_{m,N}=\kappa\sum_{j\in\mathbb Z/N}e^{is\theta mj}\,h^s_{j,N}+\delta_{m,0}a^s_N,\qquad a^s_N\in\mathbb R,$$
with $h^s_{j,N}$ bounded and self-adjoint, the **same** density for every $m$, and $\sup_{j,N}\|h^s_{j,N}\|<\infty$. Say the density has **commutator range** $R$ if $[h^s_{j,N},h^s_{l,N}]=0$ for cyclic $|j-l|>R$. A density on two adjacent sites has range $1$. Let $\Omega_N$ be unit vectors and
$$f^s_N(m)=\langle\Omega_N,[L^s_{m,N},L^s_{-m,N}]\Omega_N\rangle,\qquad b^s_r(N)=\frac1N\sum_{l}\langle\Omega_N,[h^s_{l+r,N},h^s_{l,N}]\Omega_N\rangle .$$
No translation invariance is assumed. The scalars $a^s_N$ drop out of every commutator. For a normalised vacuum the Virasoro relations give $f(1)=2\langle L_0\rangle=0$ and $f(2)=4\langle L_0\rangle+\tfrac c2=\tfrac c2$.

## 2. Results

**R3 (accepted).** Assume (V3): $f^s_N(1)\to0$ and $f^s_N(2)\to c^s/2$.

(a) If the range is $1$ then $c^s=0$.

(b) If the range is $2$ then $b^s_2(N)\to\dfrac{i\,c^s}{48\pi s}$ and $b^s_1(N)+2b^s_2(N)=O(N^{-2})$. Moreover $|c^s|\le96\pi\sup\|h^s\|^2$.

For the half-$E_8$ comparator $c=8$ of H7 in [half-e8-channel.md](half-e8-channel.md) this demands $b^s_2\to i/(6\pi s)$.

**R4 (accepted).** Let $e_j$ be bounded self-adjoint with $[e_j,e_l]=0$ for cyclic $|j-l|\ge2$, $N\ge3$. Put $q_j=i[e_j,e_{j+1}]$, $h^s_j=\alpha e_j+s\beta q_j$ with fixed real $\alpha$ and $\beta\ne0$, and $H_N=L^+_{0,N}+L^-_{0,N}$. Fix $m\ne0$ and write $D_{m,N}=L^+_{m,N}-L^-_{-m,N}$. Suppose there are lifts $\psi_N,\phi_N$ with

- (T) $\langle\psi_N,([H_N,L^s_{n,N}]+nL^s_{n,N})\phi_N\rangle\to0$ for $(s,n)=(+,m)$ and $(-,-m)$;
- (D) $\langle\psi_N,D_{m,N}\phi_N\rangle\to d\ne0$.

Then $\beta=-2\alpha^2$.

**R4′ (accepted, corollary).** In the setting of R4 suppose (V3) for both signs in the **same** $\Omega_N$. With
$$A_N=\frac1N\sum_l\langle[e_{l+2},q_l]\rangle,\qquad B_N=\frac1N\sum_l\langle[q_{l+2},q_l]\rangle,$$
one has $\beta^2B_N\to\frac{i(c^+-c^-)}{48\pi}$ and $\alpha\beta A_N\to\frac{i(c^++c^-)}{48\pi}$. So $c^+=c^-=c$ forces $B_N\to0$ and $\alpha\beta A_N\to\frac{ic}{48\pi}$; with $\beta=-2\alpha^2$ this reads $A_N\to-\dfrac{ic}{96\pi\alpha^3}$, i.e. $-\dfrac{i}{12\pi\alpha^3}$ at $c=8$.

## 3. Proofs

**R3.** Put $r=j-l$. Since $\langle[h_{l-r},h_l]\rangle$ summed over $l$ is $-Nb_r$, the $b_r$ are odd in $r$, and imaginary as expectations of anti-Hermitian operators. Pairing $\pm r$,
$$f_N(m)=\kappa^2\sum_{j,l}e^{is\theta m(j-l)}\langle[h_j,h_l]\rangle=2is\kappa^2N\sum_{r=1}^{R}b_r\sin(rm\theta).$$
For $R=1$, $\sin2\theta=2\cos\theta\sin\theta$ gives $f_N(2)=2\cos\theta\,f_N(1)$ identically. The limit is $c/2=0$.

For $R=2$ the same combination removes $b_1$:
$$f_N(2)-2\cos\theta f_N(1)=2is\kappa^2N\,b_2\,(\sin4\theta-2\cos\theta\sin2\theta)=4is\kappa^2N\sin2\theta(\cos2\theta-\cos\theta)\,b_2 .$$
The prefactor is $-24\pi is+O(N^{-2})$, because $\kappa^2N\theta^3=2\pi$. The left side tends to $c/2$, so $b_2\to\frac{c}{2}\cdot\frac{1}{-24\pi is}=\frac{ic}{48\pi s}$. Next $f_N(1)=2is\kappa^2N\sin\theta\,(b_1+2b_2\cos\theta)$ with $\kappa^2N\sin\theta\sim N^2/(2\pi)$, so $b_1+2b_2\cos\theta=o(N^{-2})$ and $b_1+2b_2=O(N^{-2})$. Finally $|b_2|\le2\sup\|h\|^2$. $\square$

**R4.** *Identity.* For $x^N=1$, nearest-neighbour commutation and a cyclic shift give
$$\Big[\sum_le_l,\sum_jx^je_j\Big]=\sum_jx^j[e_{j-1}+e_{j+1},e_j]=(x-1)\sum_jx^j[e_j,e_{j+1}].$$
Put $x=e^{i\theta m}$, $E(x)=\sum_jx^je_j$ and $Q(x)=\sum_jx^jq_j$, so $[E(1),E(x)]=-i(x-1)Q(x)$. The phase of $L^-_{-m}$ is $e^{-i\theta(-m)j}=x^j$, so
$$L^+_m+L^-_{-m}=2\alpha\kappa E(x),\qquad D_m=2\beta\kappa Q(x),\qquad H=2\alpha\kappa E(1)+\text{scalar}.$$
Hence, exactly,
$$[H,L^+_m+L^-_{-m}]=4\alpha^2\kappa^2[E(1),E(x)]=\frac{2\alpha^2}{\beta}\,\gamma_N\,D_m,\qquad\gamma_N=-i\kappa(x-1)\to m .$$
By (T) the left side in $\langle\psi_N,\cdot\,\phi_N\rangle$ is $\langle-mL^+_m+mL^-_{-m}\rangle+o(1)=-m\langle D_m\rangle+o(1)$. Thus $(2\alpha^2\gamma_N/\beta+m)\langle\psi_N,D_m\phi_N\rangle\to0$, and (D) gives $2\alpha^2m/\beta+m=0$. $\square$

**R4′.** By locality $[q_{l+2},e_l]=0$ and $[e_{l+2},e_l]=0$, so
$$[h^s_{l+2},h^s_l]=s\alpha\beta[e_{l+2},q_l]+\beta^2[q_{l+2},q_l],\qquad b^s_2=s\alpha\beta A_N+\beta^2B_N .$$
Also $[h_{l+3},h_l]=0$, so the range is $2$. R3(b) gives $b^+_2\to\frac{ic^+}{48\pi}$ and $b^-_2\to-\frac{ic^-}{48\pi}$. Take sum and difference. $\square$

The same split of $b^s_1+2b^s_2\to0$ gives two further necessary conditions, $A^{(1)}_N+2A_N\to0$ and $\alpha^2E^{(1)}_N+\beta^2B^{(1)}_N+2\beta^2B_N\to0$, where $E^{(1)},A^{(1)},B^{(1)}$ are the averages of $[e_{l+1},e_l]$, $[e_{l+1},q_l]+[q_{l+1},e_l]$ and $[q_{l+1},q_l]$.

## 4. Scope and caveats

- **Chiral densities, not $H$.** In R4 the Hamiltonian density $h^++h^-=2\alpha e_j$ is nearest-neighbour while each chiral density has range $2$. R3(a) excludes $c\ne0$ only for chiral densities of range $1$.
- **Necessary, not sufficient.** R3(b) and R4′ are conditions on $\Omega_N$ and the seed. They give no construction, no vacuum and no convergence.
- **Escapes from R3(a).** A mode-dependent regulator (coefficients depending on $m$, e.g. factors $1/m$), commutator tails beyond range $1$, quasi-local densities, or different states or densities for different $m$ are not covered.
- **Signs.** $\beta=-2\alpha^2$ is relative to the orientation $q_j=i[e_j,e_{j+1}]$, the phase $e^{is\theta mj}$ and $[H,L^s_n]=-nL^s_n$ for both $s$. Reflection $j\mapsto-j$ flips $q$ and the sign of $\beta$. The relation is invariant under $e\mapsto\lambda e$.
- **Half-$E_8$.** For one copy of each simple, any self-adjoint seed $e\in\mathrm{End}_{\mathcal C}(X^{\otimes2})=M_4\oplus M_9\oplus M_{14}\oplus M_6$ (see [virasoro.md](virasoro.md) §5) fits R4, and $A_N,B_N$ are then well-posed tests of a proposed family $\Omega_N$. The mode study describes a cyclic realisation of the local operators. No vacuum satisfying these tests has been constructed.

## References

- [virasoro.md](virasoro.md), §1 for the mode convention and §5 for the two-site algebra of half-$E_8$.
- [half-e8-channel.md](half-e8-channel.md), H7, for the conditional comparator $c=8$.
