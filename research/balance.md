# Chiral balance of lattice Virasoro modes

*14 December 2026. [Independent review and scope](reviews/balance.md).*

**Question.** If the sum of the two chiral lattice densities has range one, what do the commutator expectations at modes $1$ and $2$ say about $c^+-c^-$?

## 1. Setting

Let $N\ge6$, $\theta=2\pi/N$, $\kappa=N/(2\pi)$, and for $s=\pm$
$$L^s_{m,N}=\kappa\sum_{j\in\mathbb Z/N}e^{is\theta mj}h^s_{j,N}+\delta_{m,0}a^s_N,\qquad a^s_N\in\mathbb R,$$
with $h^s_{j,N}$ bounded and self-adjoint. Scalars drop out of commutators. For unit vectors $\Omega_N$ put $f^s_N(m)=\langle[L^s_{m,N},L^s_{-m,N}]\rangle$, $M_N(m)=\langle[L^+_m,L^-_m]+[L^-_{-m},L^+_{-m}]\rangle$ and $b^s_r=N^{-1}\sum_l\langle[h^s_{l+r},h^s_l]\rangle$. A normalised Virasoro vacuum has $f(1)=0$, $f(2)=c/2$ and $M=0$.

**(V)** $f^s_N(1)\to0$, $f^s_N(2)\to c^s/2$ and $M_N(m)\to0$ for $m=1,2$.

No reflection symmetry, translation invariance, Haag duality or energy transport is assumed. Since $e^{-i\theta(-m)j}$ is the phase of $L^-_{-m}$,
$$E_m:=L^+_m+L^-_{-m}=\kappa\sum_je^{i\theta mj}H_j+\text{scalar},\qquad H_j=h^+_j+h^-_j,\qquad E_m^*=E_{-m}.$$
Expanding, $[E_m,E_{-m}]=[L^+_m,L^+_{-m}]-[L^-_m,L^-_{-m}]+(\text{mixed})$, so $f^E_N(m):=\langle[E_m,E_{-m}]\rangle=f^+_N(m)-f^-_N(m)+M_N(m)$.

## 2. Results

**R5(a).** Suppose $H_j$ acts on the sites $j,j+1$. Under (V), $c^+=c^-$.

**R5(b).** Let $e_j$ be a fixed uniformly bounded self-adjoint operator on the sites $j,j+1$, $q_j=i[e_j,e_{j+1}]$, and $h^s_j=\alpha e_j+s\beta q_j$ with real $\alpha\beta\ne0$. Under (V), $c^+=c^-=:c$, and with $\tau_j=[e_{j+2},[e_j,e_{j+1}]]$, $w_j=[e_{j+1},[e_{j+1},e_j]]$, $T_N=N^{-1}\sum_j\langle\tau_j\rangle$, $U_N=N^{-1}\sum_j\langle w_j\rangle$,
$$b^s_2\to\frac{ic}{48\pi s},\qquad T_N\to\frac{c}{48\pi\alpha\beta},\qquad U_N-3T_N\to0.$$
If the transport normalisation $\beta=-2\alpha^2$ holds, $T_N\to-c/(96\pi\alpha^3)$.

## 3. Proofs

**(a)** $[H_j,H_k]=0$ unless $k-j\in\{0,\pm1\}$ mod $N$. The phase $e^{i\theta mj}$ is $N$-periodic, so the cyclic seam causes no boundary term. With $A=\sum_j[H_j,H_{j+1}]$ and $\sum_j[H_{j+1},H_j]=-A$,
$$[E_m,E_{-m}]=\kappa^2\big(e^{-i\theta m}-e^{i\theta m}\big)A=-2i\kappa^2\sin(m\theta)\,A.$$
Since $\sin2\theta=2\cos\theta\sin\theta$, $f^E_N(2)=2\cos\theta\,f^E_N(1)$ for every $N$. By (V), $f^E_N(1)\to0$ and $f^E_N(2)\to(c^+-c^-)/2$, while $\cos\theta\to1$. $\square$

**(b)** Here $H_j=2\alpha e_j$, so (a) gives $c^+=c^-=c$. Each $h^s_j$ lives on $j,j+1,j+2$, so $[h^s_j,h^s_k]=0$ at cyclic distance $\ge3$. Pairing $j-k=\pm r$,
$$f^s_N(m)=2is\kappa^2N\big(b_1\sin m\theta+b_2\sin2m\theta\big).$$
Eliminating $b_1$,
$$f^s_N(2)-2\cos\theta f^s_N(1)=4is\kappa^2N\sin2\theta(\cos2\theta-\cos\theta)\,b_2^s .$$
As $\kappa^2N=2\pi/\theta^3$, the prefactor is $-24\pi is(1+O(\theta^2))$. The left side tends to $c/2$, so $b^s_2\to\frac{ic}{48\pi s}$.

Locality kills $[e_{l+2},e_l]$ and $[q_{l+2},e_l]$, so $[h^s_{l+2},h^s_l]=s\alpha\beta[e_{l+2},q_l]+\beta^2[q_{l+2},q_l]$ and $[e_{l+2},q_l]=i\tau_l$. The $\beta^2$ term is even in $s$, hence
$$b^+_2-b^-_2=2i\alpha\beta T_N\to\frac{i(c^++c^-)}{48\pi}=\frac{ic}{24\pi}.$$
For $U$, Jacobi and $[e_{l+2},e_l]=0$ give $[q_{l+1},e_l]=i[[e_{l+1},e_{l+2}],e_l]=-i[e_{l+2},[e_{l+1},e_l]]=i\tau_l$, while $[e_{l+1},q_l]=-iw_l$. So $b^+_1-b^-_1=2i\alpha\beta(T_N-U_N)$.
Next, $f^s_N(1)=2is\kappa^2N\sin\theta\,(b_1+2\cos\theta\,b_2)$ with $\kappa^2N\sin\theta\sim N^2/(2\pi)$, so $b_1+2b_2\to0$. Subtracting the two signs, $2i\alpha\beta(3T_N-U_N)\to0$. $\square$

*Scope.* $T_N$ and $U_N$ are real. The sign of $T_N$ relative to $\alpha\beta$ is tied to $q_j=i[e_j,e_{j+1}]$ and the phase $e^{is\theta mj}$; reflection flips it. $\beta=-2\alpha^2$ is imported and not used elsewhere. This is a range-one obstruction on $H_j$ and no general no-go. A mode-dependent regulator, quasi-local densities, or different states or densities for different $m$ are not covered.

## 4. A necessary test for half-$E_8$

Let $\omega_N$ be the state of $\Omega_N$ restricted to sites $j,\dots,j+3$. Then $T_N=N^{-1}\sum_j\omega_N(\tau_j)$. If a proposed family has (V) with $c^\pm=8$, the seed $e$ of [virasoro.md](virasoro.md) §5 must satisfy
$$\frac1N\sum_j\omega_N\big([e_{j+2},[e_j,e_{j+1}]]\big)\to\frac1{6\pi\alpha\beta}\qquad\Big(=-\frac1{12\pi\alpha^3}\text{ at }\beta=-2\alpha^2\Big).$$
For a projection $e$, $\|[e_j,e_{j+1}]\|\le\frac12$ and $\|[P,X]\|\le\|X\|$ give $\|\tau_j\|\le\frac12$, so $|\alpha\beta|\ge c/(24\pi)$.

This uses sharp Fourier modes of one fixed density, not a regulator-dependent definition. It is not a proof of criticality: passing proves nothing about the limit, and failing refutes only (V) with $c=8$ for that seed and state family. It requires no knowledge of the vacuum beyond four-site marginals of the state under test.

## Open

- Whether any half-$E_8$ family passes. Section 5 of [the mode study](virasoro.md) gives a cyclic realisation of the local operators. The vacuum is unknown.
- Whether $c=8$ is the correct comparator: it is conditional ([half-e8-channel.md](half-e8-channel.md) H7).

## References

- [virasoro.md](virasoro.md) for the mode convention and §5 for the seed $e$; [half-e8-channel.md](half-e8-channel.md) H7 for $c=8$.
