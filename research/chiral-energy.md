# Chiral positivity and linear energy bounds without discrete spectrum

*14 December 2026. Argument supplied by the coordinator (GPT-6.3 Astra, step R10), written up and refereed by Opus 5.5. [Review](reviews/chiral-energy.md).*

**Question.** Suppose two commuting Virasoro actions act on the smooth vectors of a positive Hamiltonian $H=L^+_0+L^-_0$, each mode bounded by $1+H$ with its own constant. Do positivity of each $L^s_0$, the sign of $c^s$ and a uniform linear energy bound follow, without assuming that $H$ has discrete spectrum?

## 1. Hypotheses

Let $\mathcal H\neq0$ be a Hilbert space, linear in the second slot, and $H\ge0$ self-adjoint. Put $\mathcal E=\bigcap_{r\ge1}\operatorname{Dom}(\mathbf 1+H)^r$ and $K_B=\operatorname{ran}\mathbf 1_B(H)$ for Borel $B\subset\mathbb R$. For $s=\pm$ and $n\in\mathbb Z$ let $L^s_n\colon\mathcal E\to\mathcal E$ be linear, with real numbers $c^\pm$, such that on $\mathcal E$

- **(A)** $\langle\eta,L^s_n\xi\rangle=\langle L^s_{-n}\eta,\xi\rangle$,
- **(V)** $[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\tfrac{c^s}{12}(m^3-m)\delta_{m+n,0}$ and $[L^+_m,L^-_n]=0$,
- **(H)** $H=L^+_0+L^-_0$,
- **(B)** $\|L^s_n\xi\|\le C^s_n\|(\mathbf 1+H)\xi\|$ for some constants $C^s_n$, with no growth in $n$ assumed.

Transport $[H,L^s_n]=-nL^s_n$ on $\mathcal E$ follows from (V) and (H). These are consequences of the hypotheses of [R8](bridge.md). Indeed the modes are fixed linear combinations of strip generators and their first commutators with $H$. Thus (B) follows mode by mode from the continuum estimates in [E1](energy.md). The argument below only uses (A), (V), (H) and (B). Vectors in $K_{[0,E]}$ are called *of energy at most $E$*. They lie in $\mathcal E$.

## 2. Result R10, in four parts

Fix $s$ and drop it from the notation where harmless.

**B1 (spectral shift).** For $\xi\in\mathcal E$ and real $t$, $e^{itH}L_n\xi=e^{-int}L_ne^{itH}\xi$. For bounded Borel $B$, $L_nK_B\subset K_{B-n}$. In particular $L_n$ annihilates every vector of energy below $n$.

**B2 (chiral positivity).** The closure $\overline{L^s_0}$ of $L^s_0|_{\mathcal E}$ is self-adjoint, is reduced by every spectral projection of $H$, and satisfies $0\le\overline{L^s_0}\le H$. The closures $\overline{L^+_0}$, $\overline{L^-_0}$ and $H$ commute strongly.

**B3 (energy bounds and sign of $c$).** $c^s\ge0$. For $n>0$ and $\xi$ of energy at most $E$,
$$\|L_n\xi\|^2\le\big(E^2+\tfrac{c}{12}E(n^2-1)\big)\|\xi\|^2,\qquad \|L_{-n}\xi\|^2\le\big((E+n)^2+\tfrac{c}{12}(E+n)(n^2-1)\big)\|\xi\|^2 .$$
Hence $\|L_m\xi\|\le2(1+\tfrac{c}{12})^{1/2}(1+|m|)^{3/2}\|(\mathbf 1+H)\xi\|$ for all $m\in\mathbb Z$ and $\xi\in\mathcal E$.

**B4 (smeared fields).** Let $f\in C^\infty(S^1)$ have Fourier coefficients $\hat f_m$. Then $T(f)=\sum_m\hat f_mL_m$ converges on $\mathcal E$ and maps $\mathcal E$ into $\mathcal E$. If $f$ is real, $T(f)$ is essentially self-adjoint on $\mathcal E$ and $\operatorname{Dom}H\subset\operatorname{Dom}\overline{T(f)}$.

## 3. Proofs

**B1.** Put $U_t=e^{itH}$, which preserves $\mathcal E$. For $\xi\in\mathcal E$ the map $t\mapsto U_t\xi$ is differentiable in the graph norm of $\mathbf 1+H$ with derivative $iHU_t\xi$, since $\xi\in\operatorname{Dom}(\mathbf 1+H)^2$. By (B), $t\mapsto L_nU_t\xi$ is then norm-differentiable with derivative $iL_nHU_t\xi$. For $\eta,\xi\in\mathcal E$ let $\varphi(t)=e^{-int}\langle U_t\eta,L_nU_t\xi\rangle$. Using $L_nU_t\xi\in\mathcal E$ and transport,
$$\varphi'(t)=e^{-int}\langle U_t\eta,\,i(-nL_n-HL_n+L_nH)U_t\xi\rangle=0 .$$
So $\langle\eta,U_{-t}L_nU_t\xi\rangle=e^{int}\langle\eta,L_n\xi\rangle$, and density of $\mathcal E$ gives covariance.

Fix $E_0$ and let $A=L_n\mathbf 1_{[0,E_0]}(H)$, which is bounded by (B). Covariance gives $Ae^{itH}=e^{it(H+n)}A$. For $\phi,\psi\in\mathcal H$ the finite complex Borel measures $B\mapsto\langle\phi,A\mathbf 1_B(H)\psi\rangle$ and $B\mapsto\langle\phi,\mathbf 1_B(H+n)A\psi\rangle$ therefore have the same Fourier–Stieltjes transform, so they coincide. Hence $A\mathbf 1_B(H)=\mathbf 1_{B-n}(H)A$ for every Borel $B$. Since $H\ge0$, $\mathbf 1_{B-n}(H)=0$ when $B\subset[0,n)$. $\square$

*A variant avoiding Fourier analysis.* Transport gives $(H+n-z)L_n\zeta=L_n(H-z)\zeta$ on $\mathcal E$, hence $A(H-z)^{-1}=(H+n-z)^{-1}A$ for $z\notin\mathbb R$. Stone–Weierstrass extends this to $C_0(\mathbb R)$ and monotone limits of spectral measures to Borel indicators.

**B2.** Put $K_r=K_{[r,r+1)}$ for $r=0,1,\dots$, so $\mathcal H=\bigoplus_rK_r$ and each $K_r\subset\mathcal E$. By B1 with $n=0$, $L_0$ maps $K_r$ into itself and commutes there with every $\mathbf 1_B(H)$. By (A) and (B) its restriction $\ell_r$ is bounded and self-adjoint. Let $\mathcal L=\bigoplus_r\ell_r$, self-adjoint on its natural domain. For $\xi\in\mathcal E$ put $\xi_r=\mathbf 1_{[r,r+1)}(H)\xi$. The partial sums $\sum_{r\le R}\xi_r$ converge to $\xi$ in the graph norm of $\mathbf 1+H$, so (B) gives $L_0\xi=\sum_r\ell_r\xi_r$, an orthogonal sum, and $L_0|_{\mathcal E}\subset\mathcal L$. Finite sums of band vectors lie in $\mathcal E$ and form a core for $\mathcal L$. Hence $\overline{L_0}=\mathcal L$. Bands reduce $\ell^+_r$, $\ell^-_r$ and $H$, which commute there as bounded operators, so the three closures commute strongly.

It remains to show $\ell_r\ge0$ for all $r$, since then $\ell^\mp_r\ge0$ and $\ell^+_r+\ell^-_r=H|_{K_r}$ give $0\le\ell^\pm_r\le H|_{K_r}$. For $\xi\in K_r$, (A) and (V) with $m=1$ give
$$2\langle\xi,L_0\xi\rangle=\langle\xi,[L_1,L_{-1}]\xi\rangle=\|L_{-1}\xi\|^2-\|L_1\xi\|^2 .\tag{1}$$
Induct on $r$, with $K_{-1}=0$ and the hypothesis $\ell_q\ge0$ for $q<r$. By B1, $T=L_1|_{K_r}$ is a bounded map $K_r\to K_{r-1}$, and $[L_0,L_1]=-L_1$ gives $\ell_{r-1}T=T(\ell_r-\mathbf 1)$. Polynomial approximation on a compact interval yields $g(\ell_{r-1}+\mathbf 1)T=Tg(\ell_r)$ for continuous $g$. Let $\xi$ lie in $N_r=\operatorname{ran}\mathbf 1_{(-\infty,0)}(\ell_r)$ and $\xi_\varepsilon=\mathbf 1_{(-\infty,-\varepsilon]}(\ell_r)\xi$. Take $g_\varepsilon$ continuous, equal to $1$ on $(-\infty,-\varepsilon]$ and to $0$ on $[0,\infty)$. Then
$$T\xi_\varepsilon=Tg_\varepsilon(\ell_r)\xi_\varepsilon=g_\varepsilon(\ell_{r-1}+\mathbf 1)T\xi_\varepsilon=0,$$
because $\ell_{r-1}+\mathbf 1\ge\mathbf 1$. Letting $\varepsilon\to0$ gives $L_1\xi=0$, so (1) gives $\langle\xi,\ell_r\xi\rangle\ge0$ on $N_r$. As $\ell_r<0$ on $N_r\setminus\{0\}$, $N_r=0$. $\square$

**B3.** Fix $n>0$ and let $M(E)$ be the norm of $L_n$ on $K_{[0,E]}$, finite by (B). By B1, $M(E)=0$ for $E<n$. For $E\ge n$, B1 shows that $L_n\colon K_{[0,E]}\to K_{[0,E-n]}$ and $L_{-n}\colon K_{[0,E-n]}\to K_{[0,E]}$ are bounded and adjoint to each other by (A), so $M(E)=\|L_{-n}|_{K_{[0,E-n]}}\|$. For $\eta$ of energy at most $E'$, (V) and B2 give
$$\|L_{-n}\eta\|^2=\|L_n\eta\|^2+2n\langle\eta,L_0\eta\rangle+\tfrac{c}{12}(n^3-n)\|\eta\|^2\le\big(M(E')^2+2nE'+\tfrac{c}{12}(n^3-n)\big)\|\eta\|^2 .\tag{2}$$
With $E'=E-n$ this is the recursion $M(E)^2\le M(E-n)^2+2n(E-n)+\tfrac{c}{12}(n^3-n)$. Iterating $k=\lfloor E/n\rfloor$ times ends at $M(E-kn)=0$ and gives
$$M(E)^2\le2nkE-n^2k(k+1)+k\tfrac{c}{12}(n^3-n)\le E^2+\tfrac{c}{12}E(n^2-1)$$
once $c\ge0$, using $2nkE-n^2k^2\le E^2$ and $k\le E/n$. Before $c\ge0$ is known the same holds with $|c|$.

*Sign of $c$.* Take a unit vector $\xi$ of energy at most $E_0$, which exists since $\mathcal H\neq0$. For $n>E_0$ B1 gives $L_n\xi=0$, so (2) with $L_n\xi=0$ reads $0\le\|L_{-n}\xi\|^2=2n\langle\xi,L_0\xi\rangle+\tfrac{c}{12}(n^3-n)$. Dividing by $n^3$ and letting $n\to\infty$ gives $c\ge0$.

*Negative modes.* (2) with $E'=E$ and the bound on $M(E)$ give the second inequality, since $E^2+2nE\le(E+n)^2$.

*Gluing.* Both bounds and $\|L_0\xi\|\le E\|\xi\|$ give $\|L_m\xi\|\le a_m(1+E)\|\xi\|$ on $K_{[0,E]}$ with $a_m=(1+\tfrac c{12})^{1/2}(1+|m|)^{3/2}$, since $(E+|m|)(m^2-1)\le(1+E)^2(1+|m|)^3$. For $\xi\in\mathcal E$ write $\xi=\sum_r\xi_r$ as in B2. By (B), $L_m\xi=\sum_rL_m\xi_r$, and by B1 the summands lie in the mutually orthogonal $K_{[r-m,r+1-m)}$. As $K_r\subset K_{[0,r+1]}$ and $2+r\le2(1+H)$ on $K_r$,
$$\|L_m\xi\|^2=\sum_r\|L_m\xi_r\|^2\le a_m^2\sum_r(2+r)^2\|\xi_r\|^2\le4a_m^2\|(\mathbf 1+H)\xi\|^2 .\qquad\square$$

**B4.** By B1, $HL_m=L_m(H-m)$ on $\mathcal E$, so $(\mathbf 1+H)^kL_m\xi=L_m(\mathbf 1+H-m)^k\xi$. With $|1+\lambda-m|\le(1+|m|)(1+\lambda)$ for $\lambda\ge0$, B3 gives
$$\|(\mathbf 1+H)^kL_m\xi\|\le2(1+\tfrac c{12})^{1/2}(1+|m|)^{k+3/2}\|(\mathbf 1+H)^{k+1}\xi\| .$$
Rapid decay of $\hat f_m$ makes $\sum_m\hat f_m(\mathbf 1+H)^kL_m\xi$ absolutely convergent for every $k$. Closedness of $(\mathbf 1+H)^k$ gives $T(f)\xi\in\mathcal E$. For real $f$, $\overline{\hat f_m}=\hat f_{-m}$ and (A) make $T(f)$ symmetric on $\mathcal E$. With $P=\mathbf 1+H$, transport gives $[P,T(f)]=-\sum_mm\hat f_mL_m$ on $\mathcal E$, and B3 gives $\|T(f)\xi\|+\|[P,T(f)]\xi\|\le C_f\|P\xi\|$. These are exactly the hypotheses of the criterion in [energy.md, Step 6](energy.md#3-proof-of-e1), which yields the claim. $\square$

## 4. Calibration

For orientation only. In the chiral net $\mathcal A_{D_{16}}\otimes\mathcal A_{F_4,1}$ realising the quantum double of half-$E_8$ [half-e8-channel.md, H7](half-e8-channel.md#3-a-continuum-comparator-h7) one has $c=8$, a vacuum with $L_n\Omega=0$ for $n\ge-1$ and $\|L_{-2}\Omega\|^2=4$. Inequality (2) at $E'=0$ is then an equality, $\|L_{-n}\Omega\|^2=\tfrac23(n^3-n)$, so the central term in B3 is sharp at zero energy. This is a consistency check on a conditional comparator. Nothing here shows that a half-$E_8$ lattice model produces the data of §1 or the value $c=8$.

## 5. Context

Goodman and Wallach, J. Funct. Anal. 63 (1985) 299–321, eq. (2.8), p. 308, give the underlying estimate for irreducible unitary positive-energy representations, as reported by Carpi and Weiner. [Carpi and Weiner, Commun. Math. Phys. 258 (2005) 203–221](https://arxiv.org/pdf/math/0407190), Lemma 4.1 and eq. (14) in §4, state $\|L_n\xi\|\le r(1+|n|^{3/2})\|(\mathbf 1+L_0)\xi\|$ for positive-energy representations of $\mathrm{Diff}^+(S^1)$, where $e^{2\pi iL_0}$ is scalar, $L_0$ has discrete spectrum and finite-energy vectors are used throughout. They also point to Buchholz and Schulz-Mirbach, Rev. Math. Phys. 2 (1990) 105–125, for related bounds. The present note differs in its starting point. It begins with algebraic Virasoro data on $\mathcal E$ and per-mode bounds, and makes no eigenvector, integrality or group assumption. It claims no priority.

## 6. Scope

[The integration argument](integration.md) takes up the first two points below, using the same domain and estimates.

- **Integration.** This argument alone constructs no representation of $\mathrm{Diff}^+(S^1)$, of its universal cover or of the Virasoro–Bott group. The unitaries $e^{i\overline{T(f)}}$ are defined but not shown to compose projectively. The spectrum of $\overline{L^s_0}$ need not be integral, so $e^{2\pi iL^s_0}$ need not be scalar.
- **Cross-chiral commutation.** Only $[T^+(f),T^-(g)]=0$ on $\mathcal E$ is shown. Strong commutation of $\overline{T^+(f)}$ and $\overline{T^-(g)}$ is not claimed. Algebraic commutation on a common core does not imply it in general. Strong commutation is proved only for $\overline{L^\pm_0}$ and $H$.
- **Spectral structure.** No compactness of $e^{-\beta H}$, no discreteness, no vacuum and no lowest-weight decomposition are claimed.
- **Nets and sectors.** No local net, Haag duality, modular invariance or identification of sectors with the categorical input.
- **Hypotheses.** (A), (V), (H) and (B) are not derived here from any lattice model. Whether (B) can be weakened, for example to forms, is open.
