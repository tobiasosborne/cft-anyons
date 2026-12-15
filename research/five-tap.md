# Five taps and the nearest-neighbour route

*14 December 2026. [Independent reviews of R19 and R19′](reviews/five-tap.md).*

**Question.** [R9](two-bounds.md) is stated for a nearest-neighbour density. A zero of order four at $-1$ is the least that second-order bounds allow ([moments.md](moments.md)), and the shortest such filter has five taps. Does its chain still reach the conclusions of R9, and what is then left to prove?

## 1. Setting

On $\mathbb Z/2N$ with $N\ge8$ let $U_r=U_r^*$ obey $U_r^2=dU_r$, $U_rU_{r\pm1}U_r=U_r$ for some $d>0$, and commute at distance at least two. So $\|U_r\|\le d$. Put $\kappa=N/(2\pi)$, $z=e^{2\pi ik/N}$, $p=\pi k/N$, $C_s=i[U_s,U_{s+1}]$ and $B_s=2U_s+[U_{s+1},[U_{s-1},U_s]]$. Fix real $a\ne0$ and
$$W=\frac{t^{-2}(1+t)^4}8,\qquad Q=\frac{tW}{1+t},\qquad R=\frac{tW}{(1+t)^2}.$$
The coefficient lists are $w=(1,4,6,4,1)/8$ on $l=-2,\dots,2$, then $\widehat q=(1,3,3,1)/8$ on $-1,\dots,2$ and $r=(1,2,1)/8$ on $-1,0,1$. Define
$$h_j=a\sum_lw_lU_{2j+l},\quad q_j=a^2\sum_l\widehat q_lC_{2j+l},\quad E_k=\kappa\sum_jz^jh_j,\quad P_k=\kappa\sum_jz^jq_j,\quad R_k=\kappa a^3\sum_jz^j\sum_lr_lB_{2j+l}.$$
Put $H_N=E_0+e_N$ with a real scalar $e_N$ chosen so that $H_N\ge0$. A scalar may also be added to $P_0$. The current is the one defined by $Q$. The nearest-neighbour expression $i[h_j,h_{j+1}]$ omits possible contributions from bonds two cells apart.

Now $h_j$ lives on $U_{2j-2},\dots,U_{2j+2}$, and $q_j$ on $U_{2j-1},\dots,U_{2j+3}$. So $\ell^s_j=\frac\kappa2(h_j-sq_j)$ is self-adjoint with norm $O(N)$ and commutes with $\ell^{s'}_l$ for cyclic distance at least four. This is (L) of [virasoro.md](virasoro.md) with range $3$ in cells.

**Hypotheses.** Use the inductive spaces, positive profiles, two commutator bounds and common lifts of [R9](two-bounds.md) (H1)–(H2) for the modes just defined. In (H3) take $L^s_{m,N}=(E_{sm}-sP_{sm})/2$ with the shifted zero modes. Assume the wave and first-mode residuals in forms on those lifts. In (H4) use the local net of [R2](transport.md) in cell coordinates, with commutator range three. The zero-mode current condition follows from the exact identity below.

## 2. Result

**R19.** The first assertion is an identity of lattice operators. The second uses only convergence of the energy forms. With all the hypotheses above, the conclusions of R9 hold.

1. $[H_N,E_k]=\gamma P_k$ and $[H_N,P_k]=\bar\gamma R_k$ exactly, with $\gamma=-i\kappa(z-1)$. Also $[H_N,P_0]=0$.
2. For $k\ne0$, (R$_k$) holds iff $\langle y_N,\mathcal D_kx_N\rangle\to0$ on lifts, where $\mathcal D_k=R_k-E_k=\kappa\sum_jz^jd_j$ and
$$d_j=\tfrac a8\big[-U_{2j-2}+(2a^2-4)U_{2j-1}+(4a^2-6)U_{2j}+(2a^2-4)U_{2j+1}-U_{2j+2}+a^2(\tau_{2j-2}+2\tau_{2j-1}+\tau_{2j})\big],$$
with $\tau_i=[U_{i+2},[U_i,U_{i+1}]]$.
3. $c^+=c^-$ without a vacuum. R10 and R11 hold, and R12 holds with a vacuum.

## 3. Proof

**Step 1. Exact identities.** This is R17′ of [filter.md](filter.md). Since $Q(1)=1$ and $Q(-1)=0$, both parity sums of $\widehat q$ equal $\frac12$, so $P_0=\frac{\kappa a^2}2\sum_sC_s$, and $[\sum U,\sum C]=0$ gives conservation. Real weights and self-adjoint $C_s$ give $E_k^*=E_{-k}$ and $P_k^*=P_{-k}$.

**Step 2. R9 transfers.** Steps 1–5 of R9 use only four inputs, namely $[H_N,E_k]=\gamma P_k$ with $\gamma\to k$, the adjoint relations, the strips of (H2), and the hypotheses on residuals. The shape of $q_j$ enters nowhere else. For R2 the proof needs self-adjoint densities of norm $O(N)$ and fixed range, and the range enters only through constants. So the proofs of R9 and R2 run unchanged.

**Step 3. The residual.** From Step 1, $[H_N,[H_N,E_k]]=|\gamma|^2R_k$. Then
$$|\gamma|^2R_k-k^2E_k=|\gamma|^2\mathcal D_k+(|\gamma|^2-k^2)E_k,$$
and $|\gamma|^2=4\kappa^2\sin^2p=k^2+O(k^4N^{-2})$. The last term vanishes against a convergent form. Expanding $\sum_lr_lB_{2j+l}$ with $B_s=2U_s+\tau_{s-1}$ gives $d_j$.

**Step 4. Folding.** Only in the folding and transfer estimates write $c,s$ for trigonometric factors. Put $c=\cos\frac p2$, $s=\sin\frac p2$ and $D(\phi)=\sum_re^{i\phi r}U_r$. Define $E'_m=\kappa aD(\pi m/N)$ for every integer $m$. The splitting of [filter.md](filter.md) Step 1, with $W(t)=2c^4$ and $W(-t)=2s^4$ at $t=e^{-ip}$, gives
$$E_k=c^4E'_k+s^4E'_{k+N}.$$
The family $E'_m$ is the unshifted mode family of R8 on $2N$ bonds, for the density $\frac a2U_r$ with $\kappa_f=2\kappa$ and $\theta_f=\pi/N$. Use the same zero-mode shifts in both descriptions. Its shifted Hamiltonian is then $H_N$. In the same way $P_k=e^{-ip/2}(c^3P'_k+is^3P'_{k+N})$ with $P'_m=\frac{\kappa a^2}2\sum_re^{i\pi mr/N}C_r$, and $P_0=P'_0$.

**Step 5. The staggered branch is small for fixed $k$.** Each $\operatorname{ad}_{H_N}$ costs a factor $O(\kappa)$ and keeps a fixed support, so $\|\operatorname{ad}^r_{H_N}E'_{k+N}\|=O(N^{r+2})$. Since $s^4=O_k(N^{-4})$,
$$\|\operatorname{ad}^r_{H_N}(s^4E'_{k+N})\|=O_k(N^{r-2}),$$
which tends to zero for $r=0,1$ and is bounded for $r=2$. Hence the relative bounds $\|\operatorname{ad}^r_{H_N}E_kz\|\le c\|(1+H_N)z\|$ of (H2) hold for $E_k$ iff they hold for $E'_k$, for $r\le2$. On lifts this gives $\|E'_kx_N\|=O(1)$, then $(E'_k-E_k)x_N\to0$ in norm, and likewise $\|P'_kx_N\|=O(1)$ by $r=1$ and $(P'_k-P_k)x_N\to0$, using $|e^{-ip/2}c^3-1|=O(k/N)$ and $\|s^3P'_{k+N}\|=O(N^{-1})$. At $r=3$ this estimate is only $O(N)$ and the argument stops.

**Step 6. Equal charges.** R8 Lemma 0 on $2N$ bonds is exact, so $[E'_2,E'_{-2}]=2\cos(\pi/N)[E'_1,E'_{-1}]$. Its forms equal $\langle E'_{-k}y_N,E'_{-k}x_N\rangle-\langle E'_ky_N,E'_kx_N\rangle$. By Step 5 they converge to those of $E_{\pm k}$, which are $\langle y,[E_k,E_{-k}]x\rangle$ on $\mathcal E$ by invariance and the adjoint relation. So $[E_2,E_{-2}]=2[E_1,E_{-1}]$ on $\mathcal E$. With $E_m=L^+_m+L^-_{-m}$ and the relations of R9 this reads $4(L^+_0-L^-_0)+\frac12(c^+-c^-)=4(L^+_0-L^-_0)$, so $c^+=c^-$. R10 needs (A), (V), (H) and (B). The last holds because each mode is a finite combination of strip generators and $[H,E_k]$. R11 follows from R10, and R12 from R10 with a vacuum. $\square$

**First-mode normalisation.** The modes $L'^s_m=\frac12(E'_{sm}-sP'_{sm})$ of the fine chain differ from $L^s_m$ by a vector tending to zero on each lift, and the zero modes agree exactly. So (R$_1^s$) for five taps is (R$_1^s$) for the fine nearest-neighbour chain with coefficient $a/2$.

## 4. Half-$E_8$

Take $Y=1\oplus x=u\otimes u$ as in [two-edges.md](two-edges.md), with $d=2\cos\frac\pi{30}$. H12 gives the relations above for $N\ge3$, with $U_{2j-1}=d\,v_j$ and $U_{2j}$ the boundary cap-cup of rank $(1,1,0)$. Then
$$h_j=\tfrac a8\big(U_{2j-2}+6U_{2j}+U_{2j+2}\big)+\tfrac{ad}2(v_j+v_{j+1}),$$
supported on four cells $j-1,\dots,j+2$, and $q_j=\frac{a^2}8(C_{2j-1}+3C_{2j}+3C_{2j+1}+C_{2j+2})$ on cells $j,j+1,j+2$. The four-cell density still gives the nearest-neighbour Hamiltonian $\sum_jh_j=a\sum_rU_r$ of H12. The 12 parameters of H11 count Hamiltonians, leaving this choice of density separate. The defect $d_j$ is the one displayed in §2.

## 5. Which estimates transfer? (R19′)

Fix $k\ne0$ and use the same comparison spaces and energy shifts. The nonzero energy modes have equivalent bounds through order two by Step 5. For the perturbed profiles the additive offset is addressed below. The following two observations also apply without a vacuum.

**Wave equation as a form.** Put $T_N=s^4E'_{k+N}$ in the notation of Step 4. We need matrix elements on the common lifts $x_N,y_N$, on which $\|(1+H_N)x_N\|$ and $\|(1+H_N)y_N\|$ are bounded. The operator norm estimate for $[H_N,[H_N,T_N]]$ is only $O_k(1)$. Move the outer Hamiltonian to the test vectors instead.
$$
\begin{aligned}
|\langle y_N,[H_N,[H_N,T_N]]x_N\rangle|
&\le \|[H_N,T_N]\|\big(\|H_Ny_N\|\,\|x_N\|+\|y_N\|\,\|H_Nx_N\|\big)\\
&=O_k(N^{-1}).
\end{aligned}
$$
Also $\|T_N\|=O_k(N^{-2})$. Thus the five-tap residual as a form is $c^4$ times the fine residual plus $o(1)$. Since $c^4\to1$, one vanishes exactly when the other does. No strong convergence of the twice differentiated staggered branch is required.

**Strips.** Let $A$ be one of the positive signed profiles for a fixed real Fourier component in either prescription. Let $A+\Delta$ use the other prescription with the same coefficient and offset. Write $D_N=1+H_N$. By the zeroth relative bound for the fine mode and Step 4,
$$\|\Delta\|=O_k(1),\qquad \|\Delta z\|\le O_k(N^{-2})\|D_N z\|.$$
Here $1-c^4=O_k(N^{-2})$ and $\|E'_k\|=O(N^2)$. The real and imaginary parts use both signs of $k$. Choose a constant $b\ge\sup_N\|\Delta\|$, the same for the two profile signs. Both $A+b$ and $A+\Delta+b$ are positive. Adding $b$ changes the time-one heat operator by a scalar factor $e^{-b}$ and preserves the relative bounds.

Set $v(t)=e^{-t(A+b)}z$. The first commutator estimate gives
$$\frac d{dt}\|D_N v(t)\|^2
=-2\langle D_N v(t),(A+b)D_Nv(t)\rangle-2\operatorname{Re}\langle D_Nv(t),[H_N,A]v(t)\rangle
\le 2C\|D_Nv(t)\|^2.$$
All operators at one lattice size are bounded, even on an infinite-dimensional representation, since $H_N$, the profiles and the perturbation are finite sums of bounded operators. In particular every lattice smooth domain is the whole lattice space. Gronwall's inequality gives $\|D_Nv(t)\|\le e^{Ct}\|D_Nz\|$. Duhamel's formula and contractivity now bound the difference of the two time-one heat operators on $z$ by $O_k(N^{-2})e^C\|D_Nz\|$. Apply this to lifts of a dense set with bounded graph norm, using the common Hamiltonian alone to construct them as in R9 Step 1. The estimate $\|J_N^*x-x_N\|\le\|x-J_Nx_N\|\to0$ permits replacing the lifts by $J_N^*x$. Contractivity extends convergence to the whole Hilbert space. Thus (M) transfers up to the fixed offset adjustment. The unperturbed heat condition (N) is unchanged. The zero-mode current profiles are identical.

## 6. Scope

- [R21](flux-obstruction.md) rules out the raw first vacuum target and the joint second commutator bound on the exact vacuum for the negative Fibonacci and half-$E_8$ cup chains. With ground energy subtracted, (H2) of [R9](two-bounds.md#1-setting-and-hypotheses) at order two applies to every vector, in particular the vacuum with right-hand side bounded. Combining the cosine and sine profiles would then bound both $\operatorname{ad}_{H_N}^2(E_{\pm1})\Omega_N$, a contradiction. This concerns the vector estimate. The finite identities, conditional transfer and possibility of wave residuals vanishing as forms on energy windows remain intact.
- Locality of the limiting averages must still be justified. A common local irreducible net receiving the bounded local limits of both prescriptions suffices. The two descriptions use the same physical circle.
- Positivity of $H_N$ constrains the scalar offset for either sign of $a$. The first-mode conditions also constrain the zero-mode shifts. Their compatibility is an input.
- The calculation transfers estimates between prescriptions. It does not prove the fine estimates, fix the time scale $|a|$, identify $c$ or produce a vacuum. The [exact tests](../tests/test_filter.py) check finite Fourier identities.

## References

- [two-bounds.md](two-bounds.md) R9, [transport.md](transport.md) R2, [bridge.md](bridge.md) R8 Lemma 0.
- [filter.md](filter.md) R17′, [moments.md](moments.md) R18, [flux.md](flux.md), [two-edges.md](two-edges.md) H12.
