# Virasoro relations with growing interaction range

*15 December 2026. Opus 5.5, reviewed with clarifications by GPT-6.3 Astra. [Reviews](reviews/growing-range.md).*

**Question.** [R1](virasoro.md) uses a fixed range $R$ to make the fourth difference of lattice brackets vanish. Range $R_N=O(N^\beta)$ with $\beta<1$ and density norms $O(N^a)$ give vanishing only at a high order $p$, and so allow brackets that are polynomials of high degree in the mode index. Can a vacuum, positive energy and a local net in place of (O) push the degree back down to three?

## 1. Setting

Keep R1 §1, except that (L) and (O) change as follows.

- **(L$_\beta$) Growing range.** $\|\ell^s_{j,N}\|\le CN^a$, and $[\ell^s_{j,N},\ell^{s'}_{l,N}]=0$ when the cyclic distance exceeds $R_N\le CN^\beta$, for fixed $a\ge0$ and $0\le\beta<1$. Each $\ell^s_{j,N}$ commutes with observables supported outside the $R_N$-neighbourhood of $j$.
- **(V), (W)** as in R1, with self-adjoint lattice densities and the two Fourier signs of R1. We require one-mode convergence on lifts of a dense subspace $\mathcal D$ that every $L^s_m$ leaves invariant, and $[L^s_i,L^s_n]=(i-n)L^s_{i+n}$, $[L^s_i,L^{-s}_n]=0$ for $i\in\{0,\pm1\}$, all $n$.
- **(P) Vacuum and energy.** $H=L^+_0+L^-_0$ satisfies $\langle\xi,H\xi\rangle\ge0$ on $\mathcal D$. There is a unit vector $\Omega\in\mathcal D$ with $L^s_i\Omega=0$ for $i\ge-1$ and both $s$, and $\{\xi\in\mathcal D:H\xi=0\}=\mathbb C\Omega$.
- **(E) Smearing.** For smooth $f$ on the circle with Fourier coefficients $\hat f_m$, $L^s(f)=\sum_m\hat f_mL^s_m$ converges absolutely on $\mathcal D$ and maps $\mathcal D$ into $\mathcal D$. For every $\xi\in\mathcal D$ there are $C_\xi,b_\xi$ with $\|L^s_mL^{s'}_n\xi\|\le C_\xi(1+|m|+|n|)^{b_\xi}$ for all $m,n,s,s'$.
- **(N$_\Omega$) Local net.** There are von Neumann algebras $\mathcal M(I)$ for arcs $I$. Here $\mathcal M(I)\subset\mathcal M(J)'$ when $\bar I\cap\bar J=\emptyset$, and $\Omega$ is cyclic for every $\mathcal M(J)$. For real smooth $f$ with $\operatorname{supp}f\subset I$, the closure of $L^s(f)|_{\mathcal D}$ is affiliated with $\mathcal M(\sigma_sI)$, where $\sigma_+$ is the identity and $\sigma_-$ is the reflection $\theta\mapsto-\theta$.

(E) holds, for instance, when $\mathcal D=\bigcap_r\operatorname{Dom}(\mathbf 1+H)^r$ and $\|L_m\xi\|\le C(1+|m|)^b\|(\mathbf 1+H)^q\xi\|$, since $[H,L_m]=-mL_m$ (by (W) alone, including its mixed relations with $i=0$). Affiliation in (N$_\Omega$) is the conclusion of the resolvent argument of [R13](stress-net.md). That argument currently takes B3 and B4 from Virasoro (see §4).

## 2. Result

**R23.** Assume (L$_\beta$), (V), (W), (P), (E) and (N$_\Omega$). Then there are real $c^\pm\ge0$ such that on $\mathcal D$
$$[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\frac{c^s}{12}(m^3-m)\delta_{m+n,0},\qquad[L^+_m,L^-_n]=0,\qquad c^s=2\|L^s_{-2}\Omega\|^2 .$$

No bounded local average, no coarse algebra (O) and no bound on $\|C^s_N\|$ is used. With growing range those averages need not be bounded. The vacuum and the net do their job.

## 3. Proof

Fix $s$ and write $L_m=L^s_m$. Forms and operators on $\mathcal D$ are handled as in R1, Step 1, which gives $\langle\eta,L_m\xi\rangle=\langle L_{-m}\eta,\xi\rangle$ on $\mathcal D$ and the convergence of commutator forms.

**Step 1. Finite degree.** Repeat R1, Step 2. At most $(2R_N+1)N$ ordered pairs $j\ne l$ contribute. Each commutator has norm at most $2C^2N^{2a}$, and $|\omega^{j-l}-1|\le2\pi R_N/N$. Hence
$$\|\Delta^p_m(\text{lattice bracket})\|\le 3C\,N^{1+\beta}\cdot2C^2N^{2a}\Big(\frac{2\pi CN^\beta}N\Big)^p\to0\quad\text{if}\quad p>\frac{1+\beta+2a}{1-\beta}.$$
Fix such an integer $p$ and put $d_0=p-1$. Then $F_k(m)=[L_m,L_{k-m}]$ and $G_k(m)=[L^+_m,L^-_{m-k}]$ are polynomials in $m\in\mathbb Z$ of degree at most $d_0$. Their coefficients are fixed finite combinations of the values at $m=0,\dots,d_0$ (Lagrange), so they are operators $\mathcal D\to\mathcal D$. By (E) they are polynomially bounded in $k$ on each $\xi\in\mathcal D$.

**Step 2. Mixed brackets.** R1, Step 6 uses only $i=0$ of (W) and works for any finite degree. So $[L^+_m,L^-_n]=0$ on $\mathcal D$. By Jacobi on $\mathcal D$, $[L^{-s}_0,F^s_k(m)]=0$, hence $[H,F_k(m)]=[L_0,F_k(m)]=-kF_k(m)$.

**Step 3. Covariance of the top coefficient.** Let $d$ be the least integer such that every $F_k$ has degree at most $d$, and suppose $d\ge4$. Write $F_k(m)=\sum_{q\le d}E_q(k)m^q$ and $A_k=E_d(k)$. For $j\in\{0,\pm1\}$, Jacobi and (W) give
$$[L_j,F_k(m)]=(j-m)F_{k+j}(m+j)+(j-k+m)F_{k+j}(m).$$
The coefficient of $m^{d+1}$ cancels. The coefficient of $m^d$ on the right is $jA-dj\,A-E_{d-1}+(j-k)A+E_{d-1}$, with $A=A_{k+j}$ and $E_{d-1}=E_{d-1}(k+j)$. Therefore
$$[L_j,A_k]=\big((2-d)j-k\big)A_{k+j},\qquad j\in\{0,\pm1\}. \tag{3.1}$$
So $A$ transforms like the modes of a quasi-primary of weight $3-d\le-1$. As a check, $d=1$ with $A_k=2L_k$ returns (W). For $d=3$ and $A_k=\tfrac c{12}\delta_{k,0}$, both sides vanish.

**Step 4. $A$ annihilates the vacuum.** (i) For $k>0$, Step 2 and (3.1) give $[H,A_k]=-kA_k$. Then $0\le\langle A_k\Omega,HA_k\Omega\rangle=-k\|A_k\Omega\|^2$, using $H\Omega=0$, so $A_k\Omega=0$.
(ii) By (3.1) with $j=-1$, $k=1$ we get $(d-3)A_0\Omega=[L_{-1},A_1]\Omega=L_{-1}A_1\Omega-A_1L_{-1}\Omega=0$. As $d\ne3$, $A_0\Omega=0$.
(iii) By (3.1) with $j=-1$ we get $(d-2-k)A_{k-1}\Omega=L_{-1}A_k\Omega-A_kL_{-1}\Omega=L_{-1}A_k\Omega$. For $k\le0$ the factor $d-2-k\ge2$ is nonzero, so induction downward from $k=0$ gives $A_k\Omega=0$ for all $k$.

**Step 5. Local extraction.** For smooth $g$ put $A(g)=\sum_k\hat g_kA_k$, which converges on $\mathcal D$ by Step 1. Let $g$ be supported in an arc $I$. Choose an arc $I'\supset\bar I$ with $\bar I'$ a proper subset of the circle, and smooth $\eta$ supported in $I'$ with $\eta=1$ on $\operatorname{supp}g$. Put $e_r(x)=e^{2\pi irx}$ for $r\in\mathbb Z$. The product expansion here is valid as a vector identity. To check it, pair with any $\zeta\in\mathcal D$, move the left factor to $\zeta$ using the adjoint relation for the convergent single sums, and expand both sides. By (E) the resulting double series of products also converges absolutely in norm. Density gives the identity without any exchange of an unbounded operator with a limit. Thus
$$[L(\eta e_r),L(ge_{-r})]=\sum_{m,k}\hat\eta_{m-r}\,\hat g_{k-m+r}\,F_k(m)=\sum_{m',k}\hat\eta_{m'}\hat g_{k-m'}\sum_qE_q(k)(m'+r)^q$$
on $\mathcal D$. The sums converge absolutely because the Fourier coefficients decay rapidly and $E_q(k)$ grows polynomially. This is a polynomial of degree $d$ in $r$. Its leading coefficient is $\sum_k(\widehat{\eta g})_kA_k=A(\eta g)=A(g)$. The $d$-th forward difference in $r$ at $r=0$ therefore gives
$$X:=\sum_{r=0}^d(-1)^{d-r}\tbinom dr[L(\eta e_r),L(ge_{-r})]=d!\,A(g)\quad\text{on }\mathcal D .$$
Expanding into real and imaginary parts, $X=\sum_i c_iL(u_i)L(v_i)$ is a finite sum with $c_i\in\mathbb C$ and $u_i,v_i$ real, smooth and supported in $I'$. By Step 4, $X\Omega=d!\sum_k\hat g_kA_k\Omega=0$.

**Step 6. Local products killing the vacuum vanish.** Let $J$ be an arc with $\bar J\cap\sigma_s\bar I'=\emptyset$, and let $Y\in\mathcal M(J)$. By (N$_\Omega$), $Y$ commutes with each closure $\bar L(v)$, meaning $Y\operatorname{Dom}\bar L(v)\subset\operatorname{Dom}\bar L(v)$ and $\bar L(v)Y=Y\bar L(v)$ there. Since $\Omega\in\mathcal D$ and $L(v_i)\Omega\in\mathcal D$, $\bar L(u_i)\bar L(v_i)Y\Omega=Y L(u_i)L(v_i)\Omega$. Summing gives $\sum_i c_i\bar L(u_i)\bar L(v_i)Y\Omega=YX\Omega=0$. For real $u$ the adjoint relation makes $L(u)$ symmetric on $\mathcal D$, so every $\zeta\in\mathcal D$ lies in $\operatorname{Dom}\bar L(u)^*$ with $\bar L(u)^*\zeta=L(u)\zeta\in\mathcal D$. Hence
$$0=\sum_i c_i\langle\zeta,\bar L(u_i)\bar L(v_i)Y\Omega\rangle=\sum_i c_i\langle L(v_i)L(u_i)\zeta,Y\Omega\rangle .$$
By cyclicity of $\Omega$ for $\mathcal M(J)$, $X^\dagger\zeta:=\sum_i\bar c_iL(v_i)L(u_i)\zeta=0$ for every $\zeta\in\mathcal D$. For $\zeta,\zeta'\in\mathcal D$, invariance of $\mathcal D$ gives $\langle\zeta',X\zeta\rangle=\langle X^\dagger\zeta',\zeta\rangle=0$. So $X=0$, and $A(g)=0$ as an operator on $\mathcal D$, for every $g$ supported in a proper arc.

**Step 7. Descent.** A smooth partition of unity $\{\phi_a\}$ subordinate to finitely many proper arcs gives $A(g)=\sum_aA(\phi_ag)=0$ for every smooth $g$. With $g=e_k$, $A_k=0$ for all $k$, which contradicts the minimality of $d$. Hence $d\le3$.

**Step 8. Cubic case.** Now R1, Step 3 applies verbatim, using only (W). So $F_k(m)=(2m-k)L_k$ for $k\ne0$ and $F_0(m)=2mL_0+(m^3-m)B$ for an operator $B=E_3(0)\colon\mathcal D\to\mathcal D$. The derivation of (3.1) uses only the degree bound, so it holds with $d=3$ and $A_k=E_3(k)=\delta_{k,0}B$. Thus $B$ commutes with $L_0,L_{\pm1}$ and with $H$, so $HB\Omega=0$ and $B\Omega=b\Omega$ by (P). Repeat Step 5 with $d=3$, choose $\int g=\hat g_0=1$, and set $X'=X-6b\mathbf 1$. The only $k$ with $A_k\ne0$ is $k=0$, so $X'=6(B-b)$ on $\mathcal D$, and $X'\Omega=0$. Step 6 applies unchanged to $X'$, because the scalar commutes with $Y$. So $B=b\mathbf 1$ on $\mathcal D$. As in R1, Step 5, $F_0(2)-4L_0=6B$ is a Hermitian form, so $b\in\mathbb R$. Put $c^s=12b$. R1, Step 7 gives $c^s=2\|L_{-2}\Omega\|^2\ge0$. $\square$

## 4. What is used where, and what is open

- $\beta<1$ enters only Step 1 and the need for $N>2R_N$. The exponent $a$ enters only through $p$. The degree bound $d_0$ may be large, and the argument never needs it to be small.
- Uniqueness of the zero-energy vector is used only in Step 8. Steps 3–7 use positivity, $L_{\pm1}\Omega=L_0\Omega=0$ and cyclicity.
- The mechanism is that a nonzero top coefficient would be a quasi-primary of negative weight $3-d$. Such a field cannot be local with positive energy and a cyclic vacuum.
- **Not circular only if (N$_\Omega$) is supplied independently.** R13 as written assumes R8 or R9, whose input includes Virasoro relations through R10 B3 and B4. A Virasoro-free version would need the lattice-to-continuum resolvent convergence of R13(c), with (U), a continuum polynomial tail bound replacing B3 and a core statement for $\mathcal D$ replacing B4. No such core statement is proved here. The collar of growing range is $O(R_N/N)=O(N^{\beta-1})\to0$, so the lattice smearings remain eventually supported in any neighbourhood of $\operatorname{supp}f$.
- R23 concerns smoothed modes on $\mathcal D$ only. It gives no lattice model, no self-adjointness beyond what (N$_\Omega$) presupposes, no integration, no identification of a CFT and no value of $c$.

## References

- [virasoro.md](virasoro.md) (R1), Steps 1, 2, 3, 5, 6, 7.
- [transport.md](transport.md) (R2), Step 2 for mixed brackets under transport, as an alternative to R1 Step 6.
- [stress-net.md](stress-net.md) (R13), resolvent route to affiliation, and its dependence on B3 and B4.
