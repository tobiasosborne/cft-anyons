# Folding two fine bonds into one cell

*14 December 2026. Argument and repair by GPT-6.3 Astra. First typeset by Opus 5.5, revised and re-checked by Sonnet 5.5. [Review and scope](reviews/folding.md).*

**Question.** A chain of $2N$ fine bonds is grouped into $N$ cells and its Virasoro modes are taken at cell momenta, as in [R8](bridge.md). If the ground state is invariant under one fine step, can the mode-one and mode-two vacuum brackets of [R5](balance.md) hold with $c\ne0$?

## 1. Setting

Let $N\ge6$, $\theta=2\pi/N$, $\kappa=N/(2\pi)$. On $\mathcal H_N$ let $U_r=U_r^*$, $r\in\mathbb Z/2N$, with $\|U_r\|\le u$ and $[U_r,U_s]=0$ at cyclic distance greater than $1$. Fix real $a\ne0$ and put
$$S=a\sum_rU_r,\qquad h_j=a\Big(U_{2j}+\tfrac12\big(U_{2j-1}+U_{2j+1}\big)\Big),\qquad q_j=i[h_j,h_{j+1}].$$
The $h_j$ commute at cyclic cell distance greater than $1$ and $\sum_jh_j=S$. Define $E_{k,N}$, $P_{k,N}$, $L^s_{m,N}=\frac12(E_{sm,N}-sP_{sm,N})$ and $H_N=E_{0,N}=\kappa S+e_N$ as in [R8](bridge.md) §1. Lemma 0 there gives $[H_N,E_{k,N}]=\gamma_N(k)P_{k,N}$ with $\gamma_N(k)=-i\kappa(e^{ik\theta}-1)\to k$. Note that $\gamma_N(k)$ is **not real**.

**Hypotheses.**

- **(G)** $\Omega_N$ is a unit eigenvector of $H_N$ for its least eigenvalue.
- **(T)** Its expectation $\omega_N$ is invariant under one fine step on words of length three, $\omega_N(U_{r+1}U_{s+1}U_{t+1})=\omega_N(U_rU_sU_t)$. The shift need not be implemented on $\mathcal H_N$.
- **(V)** The condition (V) of [R5](balance.md) for $\Omega_N$ requires $f^s_N(1)\to0$, $f^s_N(2)\to c^s/2$ and $M_N(m)\to0$, $m=1,2$. Here $f^s_N(m)=\langle[L^s_{m,N},L^s_{-m,N}]\rangle$, and $c^s/2=\frac{c^s}{12}(2^3-2)$ is the Virasoro value.

## 2. Results

Put $F_{k,N}=\langle[E_{-k,N},[H_N,E_{k,N}]]\rangle$.

**R16a (Folding lemma) [reviewed].** Under (G) and (T), $F_{k,N}\ge0$ and $F_{2,N}\le28\,F_{1,N}$ for every $N\ge6$ ($N\ge3$ suffices).

**R16b [reviewed].** Under (G), (T) and (V), $c^+=c^-=0$.

**R16c [reviewed].** Assume the hypotheses of [R9](two-bounds.md) and a unit $\Omega$ with $H\Omega=0$. If $J_N\Omega_N\to\Omega$ for vectors obeying (G) and (T), then $c=0$.

## 3. Proofs

**Folding.** Let $D(p)=\sum_re^{ipr}U_r$ for $p\in\frac\pi N\mathbb Z$, so $D(p)^*=D(-p)$. For $p=\pi k/N$ one has $e^{ik\theta j}=e^{2ipj}$, and the coefficient of $U_{2j+1}$ in $E_{k,N}$ is $\frac{a\kappa}2e^{2ipj}(1+e^{2ip})=a\kappa\cos p\,e^{ip(2j+1)}$. Splitting into even and odd bonds gives, exactly,
$$E_{k,N}=a\kappa\Big(\cos^2\tfrac p2\,D(p)+\sin^2\tfrac p2\,D(p+\pi)\Big).\tag{1}$$

**The spectral weight.** Let $M(p)=\langle[D(-p),[S,D(p)]]\rangle$. With $S\Omega_N=\lambda\Omega_N$ by (G) and $S'=S-\lambda$,
$$M(p)=\|S'^{1/2}D(p)\Omega_N\|^2+\|S'^{1/2}D(-p)\Omega_N\|^2 .$$
Here $S'\ge0$ because $\Omega_N$ is a least eigenvector of $H_N=\kappa S+e_N$ and $\kappa>0$, whatever the sign of $a$. So $M\ge0$ and $M(-p)=M(p)$. Expanding, $M(p)=\sum_dC_de^{ipd}$ with $C_d=a\sum_{s,r}\omega_N([U_{s-d},[U_r,U_s]])$. Only $r=s\pm1$ and $|d|\le2$ survive, and $2N>4$ makes these residues distinct. Evenness and reality give real $C_d=C_{-d}$, and $D(0)=S/a$ gives $M(0)=0$. With $v=\sin^2\frac p2$, $1-\cos p=2v$ and $1-\cos2p=8v(1-v)$, so there are real $A_N,B_N$ with
$$\frac{M(p)}{2N}=v\,(A_N+B_Nv),\qquad M(p+\pi)=2N(1-v)\big(A_N+B_N(1-v)\big).\tag{2}$$

**Mixed terms vanish.** The cross term $\langle[D(-p),[S,D(p+\pi)]]\rangle$ is a sum of $e^{-ipt+i(p+\pi)s}\,\omega_N(W_{t,r,s})$ over words $W$ of length three. Shifting every index by one is a bijection of $(\mathbb Z/2N)^3$, the phases are $2N$-periodic and (T) fixes $\omega_N(W)$. So the sum equals $e^{i\pi}$ times itself and vanishes. The same holds with $p$ and $p+\pi$ exchanged. As $H_N=\kappa S+e_N$, (1) gives
$$F_{k,N}=a^2\kappa^3\Big(\cos^4\tfrac p2\,M(p)+\sin^4\tfrac p2\,M(p+\pi)\Big),\qquad p=\tfrac{\pi k}N.\tag{3}$$

**R16a.** Put $v_k=\sin^2\frac{\pi k}{2N}$, $t_k=v_k(1-v_k)$, $K=2Na^2\kappa^3$ and $g(u)=A_N+B_Nu$. Inserting (2) in (3),
$$F_{k,N}=K\,t_k\,g(2t_k).$$
Both terms of (3) are $\ge0$. $M(\pi/N)\ge0$ and $M(\pi)\ge0$ give $g(v_1)\ge0$ and $g(1)\ge0$, hence $g\ge0$ on $[v_1,1]$ since $g$ is affine.

Now $v_2=4t_1$ and $t_2=4t_1(1-2v_1)^2$, so $t_2\le4t_1$. Put $x_k=2t_k$. Then $v_1<x_1\le x_2\le\frac12$ for $N\ge3$, since $x_1-v_1=v_1(1-2v_1)$ and $t_2/t_1=4\cos^2\frac\pi N\ge1$. So $g(x_1),g(x_2)\ge0$. If $B_N\le0$, $g(x_2)\le g(x_1)$. If $B_N>0$, $g(v_1)\ge0$ gives $B_N\le g(x_1)/(x_1-v_1)$, hence
$$g(x_2)\le g(x_1)\,\frac{x_2-v_1}{x_1-v_1}=g(x_1)\Big(8(1-v_1)(1-2v_1)-\frac1{1-2v_1}\Big)\le7\,g(x_1),$$
because $\frac1{1-2v_1}\ge1+2v_1$, so the bracket is at most $7-26v_1+16v_1^2\le7$. In both cases $F_{2,N}=Kt_2g(x_2)\le K\cdot4t_1\cdot7g(x_1)=28F_{1,N}$. $\square$

The choice $g(u)=u-v_1$ gives a ratio tending to $28$ as $N\to\infty$. Thus the constant is sharp within this class of affine functions. Attainability in a physical state is open.

**R16b.** For $k=1,2$ and $N\ge6$, $E_k=L^+_k+L^-_{-k}$ and $P_k=L^-_{-k}-L^+_k$ exactly. Expanding,
$$[E_{-k},P_k]=[L^+_k,L^+_{-k}]+[L^-_k,L^-_{-k}]+Y-Y^*,\qquad Y=[L^+_k,L^-_k],$$
since $(L^s_m)^*=L^s_{-m}$ gives $Y^*=[L^-_{-k},L^+_{-k}]$. The first two brackets are self-adjoint, and $\langle Y-Y^*\rangle$ is purely imaginary. Also $[E_{-k},P_k]=\gamma_N(k)^{-1}[E_{-k},[H_N,E_k]]$, so $\langle[E_{-k},P_k]\rangle=F_{k,N}/\gamma_N(k)$. Since $\gamma_N(k)=2\kappa\sin\frac{k\theta}2\,e^{ik\theta/2}$, $\operatorname{Re}\gamma_N(k)^{-1}=\frac\pi N\cot\frac{\pi k}N$, which tends to $1/k$. Taking real parts, with no assumption on $Y$,
$$\tfrac\pi N\cot\tfrac{\pi k}N\;F_{k,N}=f^+_N(k)+f^-_N(k).\tag{4}$$
Here $F_{k,N}=\|(H_N-\lambda_N)^{1/2}E_{k,N}\Omega_N\|^2+\|(H_N-\lambda_N)^{1/2}E_{-k,N}\Omega_N\|^2\ge0$ is real by (G). By (V), (4) gives $F_{1,N}\to0$ and $F_{2,N}\to c^++c^-$. R16a gives $0\le F_{2,N}\le28F_{1,N}\to0$, so $c^++c^-=0$. As $h_j$ has range one, R5(a) under (V) gives $c^+=c^-$. Hence both vanish. $\square$

**R16c.** By (H2) of R9 and E1(3), $\|X_Nz\|\le C\|(1+H_N)z\|$ uniformly in $N$ for $X_N\in\{E_{\pm k,N},P_{\pm k,N}\}$, $k=1,2$, the currents through $P_{k,N}=\gamma_N^{-1}[H_N,E_{k,N}]$. Let $x_N$ be R9's lift of $\Omega$. Then $\|x_N-\Omega_N\|=\|J_Nx_N-J_N\Omega_N\|\to0$ and $\|H_Nx_N\|\to\|H\Omega\|=0$. The least eigenvalue obeys $\lambda_N\le\langle x_N,H_Nx_N\rangle/\|x_N\|^2\to0$. So $\|(1+H_N)(x_N-\Omega_N)\|\to0$, and $X_N\Omega_N$ has the limit of $X_Nx_N$, which R9 Step 2 identifies. As $E_{-k,N}^*=E_{k,N}$, $F_{k,N}=\gamma_N(k)(\langle E_k\Omega_N,P_k\Omega_N\rangle-\langle P_{-k}\Omega_N,E_{-k}\Omega_N\rangle)$. By R9 §4, $L^s_n\Omega=0$ for $n\ge-1$, so $E_k\Omega=P_k\Omega=L^-_{-k}\Omega$ and $E_{-k}\Omega=-P_{-k}\Omega=L^+_{-k}\Omega$. With $\|L^s_{-k}\Omega\|^2=\frac c{12}(k^3-k)$,
$$F_{k,N}\to k\big(\|L^-_{-k}\Omega\|^2+\|L^+_{-k}\Omega\|^2\big)=\tfrac c6k(k^3-k).$$
This is $0$ at $k=1$ and $2c$ at $k=2$. R16a gives $0\le F_{2,N}\le28F_{1,N}\to0$, so $c=0$. $\square$

## 4. Scope [O]

- **What is excluded.** Cell-momentum modes of this folded density, in exact ground vectors invariant under one fine step, cannot carry the mode-one and mode-two vacuum brackets of any $c\ne0$. Exact conservation of $\sum_jq_j$, as R14 of [flux.md](flux.md) gives for Temperley–Lieb bonds, does not help. Only locality, positivity and one-step invariance on three-letter words are used, with no Temperley–Lieb relation.
- **What is not excluded.** A weak low-energy limit in which (V) fails, other densities with the same $S$ (see [densities.md](densities.md) §6), modes at fine momenta, mode-dependent regulators, approximate ground states outside R16c, and ground vectors without (T), for instance only two-step invariant. Nothing is said against the model itself.
- **Examples.** [parity.md](parity.md) (H14) establishes one-step invariance of the even ground state of the odd $E_8$ chain on Temperley–Lieb words. Whether that chain meets the rest of the hypotheses here, including (V), is not studied.

## Checks and references

[The reading note](../notes/folding.html) presents the argument. [Exact tests](../tests/test_filter.py) check finite Fourier identities, alternating moments and the affine inequality on rational inputs.


- [bridge.md](bridge.md), §1, Lemma 0 and Step 6. [two-bounds.md](two-bounds.md), (H2), Steps 1–2 and §4.
- [balance.md](balance.md), (V) and R5(a). [energy.md](energy.md), E1(3).
- [flux.md](flux.md), R14, for the same density. [parity.md](parity.md), H14.
