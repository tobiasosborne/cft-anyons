# What survives if the vacuum energy waves have several speeds?

**PR138 (SW6–SW7) · Proposal · 22 December 2026.** By Claude Opus 5.6. [Guide](README.md) · [Claim register](../../README.md)

**Answer.** Under (W$_r$) below, finitely many speeds with vanishing first modes force the energy density to split into commuting stress tensors, at most two for each speed, one per direction. The Hamiltonian is the sum of their zero modes weighted by the speeds. A common speed is then the statement that only one $|s|$ carries a nonzero central charge. The layers of [PR14 F-A](../families.md) are the simplest case, and every obstruction with finitely many speeds has this form. The two sign-resolved second-harmonic measures determine all active signed speeds and their charges.

This weakens PR1 (III) to a test with an unspecified finite list of speeds, plus one variance at $|m|=2$. It does not derive finiteness of the list from the other three PR1 conditions.

## Inputs

Use the inputs of [PR4 §1](../wave.md) apart from its wave test (W+). They are a common extraction with the V4–V5 hypotheses, $H_N\ge0$ with a simple joint ground, discrete limit $H$ with finite multiplicities on the span $\mathcal V$ of its eigenvectors, a unit excitation, $\Omega$ separating the joint algebra $\mathcal A(I)$ of every proper arc, the densities (1) and the compressed bound (Q). Write $\mathcal A(I)'$ for the commutant on the joint space, $e_m(x)=e^{2\pi imx}$, $\partial=(2\pi i)^{-1}d/dx$ on the circle in turns, and $C(f)=\sum_m\widehat f_mC_m$ for a field with modes $C_m$.

**Finite speeds.** For some $0<v_1<\cdots<v_r$, some $a,t>0$ and each fixed $m\ne0$,
$$
 \Big\|\prod_{i=1}^r\big(e^{-tH_N}-e^{-tv_i|m|}\big)e^{-aH_N}E_{m,N}\Omega_N\Big\|\to0,
 \qquad \|e^{-aH_N}E_{\pm1,N}\Omega_N\|\to0.                          \tag{W$_r$}
$$
For $r=1$, $v_1=1$ this is (W+). Put $S=\{\pm v_1,\dots,\pm v_r\}$ and $p=2r-1$. The sign of $s\in S$ is the direction of motion.

Call a field $C$ **local** if its modes have adjoints on $\mathcal V$, both change energies by at most $v_r|m|$, both have norm on the band $1_{[0,K]}(H)$ bounded by a polynomial in $K$ and $|m|$, and
$$
 \langle C(f)^*\eta,Y\xi\rangle=\langle\eta,Y\,C(f)\xi\rangle
 \qquad(\operatorname{supp}f\Subset I,\ Y\in\mathcal A(I)',\ \xi,\eta\in\mathcal V).   \tag{0}
$$
This is (2) of PR4 for general adjoint modes. Taking conjugates, (0) for $C(f)$ is equivalent to (0) for $C(f)^*$. A single operator $X$ defined with its adjoint on $\mathcal V$ is said to satisfy (0) on $I$ in the same sense.

**Output SW6a.** Local fields have the following properties.

- **(E)** Fixed finite products of smearings of local fields converge absolutely on $\mathcal V$, also after applying any power of $1+H$. If all smearings lie in one proper arc $I$, the product satisfies (0) on $I$, with the adjoint factors in reversed order.
- **(U)** If $X$ satisfies (0) on a proper arc and $X\Omega=0$, then $X=0$ on $\mathcal V$.
- **(D)** For local $C,C'$ and fixed $k\in\mathbb Z$, $\xi,\eta\in\mathcal V$, the function $m\mapsto\langle\eta,[C_m,C'_{k-m}]\xi\rangle$ is a polynomial on $\mathbb Z$.

**⟨1⟩1.** (E) holds.

**Proof.** In a product of $h$ modes with indices $m_j$ the intermediate energies exceed the input by at most $v_r\sum|m_j|$. So the product, multiplied by a fixed power of $1+H$, has norm on the band through $K$ bounded by a polynomial in $K$ and the $|m_j|$. The Fourier coefficients of the tests decay rapidly, which gives absolute convergence. Finite Fourier truncations of the intermediate vectors lie in $\mathcal V$ and converge after applying the remaining factors. Pass $Y$ through one factor at a time by (0), as in PR4 Q2 step 2.

**⟨1⟩2.** (U) holds.

**Proof.** Put $\xi=\Omega$ in (0). Then $X^*\eta$ is orthogonal to $\mathcal A(I)'\Omega$, which is dense because $\Omega$ separates $\mathcal A(I)$. So $X^*=0$ on $\mathcal V$, and hence $X=0$ there.

**⟨1⟩3.** (D) holds.

**Proof.** Smearings with disjoint supports commute as forms by PR4 Q2 step 2 / ⟨2⟩1. The entries are polynomially bounded, so at fixed $k$ they are the Fourier coefficients of a distribution in the difference variable supported at zero. The finite-jet argument of [R39.1 QED](../../three-harmonics.md) makes them polynomial.

**⟨1⟩QED.** Steps 1–3. ∎

*(E) and the energy-graph form of the definition were supplied by the [referee](../../reviews/reconstruction/sparse-wave/README.md), finding 2.*

## 1. The splitting

**Output SW6.** On a further extraction the modes $E_m$ of Q1 exist on $\mathcal V$, with $E_0=H$. There are operators $L_n^s$ on $\mathcal V$ for $s\in S$, $n\in\mathbb Z$, and constants $c_s\ge0$ with
$$
 [L_m^s,L_n^{s'}]=\delta_{ss'}\Big((m-n)L_{m+n}^s+\tfrac{c_s}{12}(m^3-m)\delta_{m+n,0}\Big),
 \quad (L_n^s)^*=L_{-n}^s,\quad L_n^s\Omega=0\ (n\ge-1),              \tag{1}
$$
$$
 E_m=\sum_{i=1}^rv_i\big(L_m^{v_i}+L_{-m}^{-v_i}\big)\quad(m\in\mathbb Z),
 \qquad H=\sum_{s\in S}|s|\,L_0^s .                                   \tag{2}
$$
Each $L_0^s\ge0$. The fields with modes $L_m^s$ for $s>0$ and $L_{-m}^s$ for $s<0$ are local. Their real smearings are essentially self-adjoint on $\mathcal V$ with closures affiliated with the arc algebras. At least one $c_s$ is positive.

**⟨1⟩1.** The limits $E_m$ exist, form a local field, and have energy transfers in $\{sm:s\in S\}$.

> **⟨2⟩1.** After smoothing in time over a short interval with $q\in C_c^\infty(\mathbb R)$, the fields $E_q(f)=\int q(u)\tau_u(E(f))du$ exist as full output limits on $\mathcal V$ and satisfy (0) on arcs containing the propagation collar. The vacuum columns $E_m\Omega$ have energies in $\{v_i|m|\}$.
>
> **Proof.** PR4 Q1 steps 1–2, which use only (Q) and locality. In step 1 the multiplier $\prod_i(e^{-te}-e^{-tv_i|m|})e^{-ae}$ vanishes exactly at $e\in\{v_i|m|\}$.
>
> **⟨2⟩2.** For $f$ of short support and $q$ of small support, $Y(q,f):=\sum_{j=0}^r(-1)^{r}\sigma_j\,E_{q^{(2r-2j)}}(\partial^{2j}f)=0$, where $\prod_i(X-v_i^2Z)=\sum_j(-1)^j\sigma_jX^{r-j}Z^j$.
>
> **Proof.** At mode $m$ and energy transfer $d$, $E_{q^{(2l)}}$ carries the factor $(-1)^ld^{2l}\int q(u)e^{iud}du$ and $\partial^{2j}$ the factor $m^{2j}$. With $l=r-j$ the sum is therefore $\prod_i(d^2-v_i^2m^2)$ times $\int q\,e^{iud}$ times the entry of $E_m$. On the vacuum $d\in\{v_i|m|\}$, so $Y(q,f)\Omega=0$. Apply (U).
>
> **⟨2⟩QED.** Write $e_m$ as a finite sum of short profiles. For a given entry of transfer $d$ choose $q$ with $\int q\,e^{iud}\ne0$. Then ⟨2⟩2 forces $\prod_i(d^2-v_i^2m^2)=0$. For $m=0$ use $E_0=H$. Now shrink $q$ after the size limit as in Q1 QED. Each mode has at most $2r$ transfers on an eigenvector, and (Q) bounds $E_m$ on the band through $K$ by $C(2+K+v_r|m|)^2$. This gives locality of $E$ without smoothing.

**⟨1⟩2.** For $m\ne0$ let $A_m^s$ be the part of $E_m$ of transfer $-sm$. Then $E_m=\sum_sA_m^s$ and $(A_m^s)^*=A_{-m}^s$. The field $D^s$ with modes $D_m^s=m^pA_m^s$ for $m\ne0$ and $D_0^s=0$ is local.

**Proof.** The numbers $-sm$ are distinct for distinct $s$. Since $[H,A_m^s]=-smA_m^s$,
$$
 \prod_{s'\in S\setminus\{s\}}(-\operatorname{ad}H-s'm)\,E_m
        =\prod_{s'\ne s}(s-s')\;m^pA_m^s ,
$$
also at $m=0$, where both sides vanish. Thus $D^s$ is a constant multiple of a polynomial in $\operatorname{ad}H$ and $\partial$ applied to $E$. Spatial derivatives of the test preserve (0). So do time derivatives, on slightly larger arcs, by PR4 Q2 step 1 applied $p$ times.

**⟨1⟩3.** For $s\ne s'$ and $m,n\ne0$, $[A_m^s,A_n^{s'}]=0$.

**Proof.** Fix $k$ and two energy eigenvectors. By (D), $m\mapsto\langle\eta,[D_m^s,D_{k-m}^{s'}]\xi\rangle$ is a polynomial. The operator has transfer $-(s-s')m-s'k$, which takes any value at most once. So the polynomial is nonzero at most once and vanishes. Divide by $m^p(k-m)^p$.

**⟨1⟩4.** Fix $s>0$ and drop it from $A,D$. There are operators $C_k$ on $\mathcal V$ for $k\in\mathbb Z$ and $R_q$ for odd $q$, $-p+2\le q\le1$, with
$$
 [A_m,A_{k-m}]=s(2m-k)A_k+m(m-k)(m-\tfrac k2)C_k\qquad(k\ne0,\ m\ne0,k),  \tag{3}
$$
$$
 S_m:=[A_m,A_{-m}]=m^3C_0+\sum_qm^qR_q\qquad(m\ne0).                    \tag{4}
$$
The field $C$ is local with $C_k^*=C_{-k}$, and $C_k$ has transfer $-sk$.

> **⟨2⟩1.** Put $b_k(m)=[D_m,E_{k-m}]$. Its entries are polynomials in $m$. For $m\ne0,k$ one has $b_k(m)=m^p[A_m,A_{k-m}]$. For $k\ne0$, $b_k(k)=sk^{p+1}A_k$.
>
> **Proof.** (D), then step 3 with $E_{k-m}=\sum_{s'}A_{k-m}^{s'}$ for $k\ne m$. At $m=k$ use $E_0=H$ and $[D_k,H]=skD_k$.
>
> **⟨2⟩2.** For $k\ne0$, $m^p$ divides $b_k(m)$. The quotient $F_k$ has degree at most three and is odd about $k/2$.
>
> **Proof.** Antisymmetry of the bracket gives $(k-m)^pb_k(m)=-m^pb_k(k-m)$ at all integers except possibly $0,k$, hence identically. The polynomials $m^p$ and $(k-m)^p$ are coprime, so $m^p\mid b_k(m)$ and $F_k(k-m)=-F_k(m)$. For fixed eigenvectors and large positive $m$ the operator $A_m$ kills $\xi$, so $\langle\eta,F_k(m)\xi\rangle=\langle A_{-m}\eta,A_{k-m}\xi\rangle=O(m^4)$ by (Q). An odd polynomial about $k/2$ of degree at most four has degree at most three.
>
> **⟨2⟩3.** Equations (3) and (4) hold.
>
> **Proof.** For $k\ne0$ let $C_k$ be the cubic coefficient of $F_k$. Oddness and $F_k(k)=skA_k$ from ⟨2⟩1 fix the rest. For $k=0$, $b_0(m)=m^pS_m$ is a polynomial, even because $p$ is odd and $S_{-m}=-S_m$, and $b_0(0)=0$. The same estimate gives $S_m=O(m^4)$. Divide by $m^p$.
>
> **⟨2⟩QED.** The coefficient of $m^{p+3}$ in $b_k(m)$ is $C_k$ for every $k$, including zero, and the degree is at most $p+3$. Let $g$ have support in a short arc and $\chi$ equal one near it. Then $(p+3)!\,C(g)=\sum_{j=0}^{p+3}(-1)^{p+3-j}\binom{p+3}j[D(\chi e_j),E(ge_{-j})]$, as in PR4 (6). By (E) the right side satisfies (0), so $C$ is local once its modes are bounded as required. The adjoint and transfer claims follow by taking adjoints in (3), (4). Interpolation of $b_k$ at $p+4$ fixed nodes $m$ gives $C_k$ as a fixed linear combination of brackets $[D_m,E_{k-m}]$, hence the polynomial norm bound in $K$ and $|k|$.

**⟨1⟩5.** $C_k=\gamma\delta_{k0}1$ with $\gamma\ge0$.

**Proof.** Repeat PR4 Q3 with energies divided by $s$. The following points use (4) in place of PR4 (5).

> **⟨2⟩1.** $\sum_{i,j}\langle\xi_i,C_{i-j}\xi_j\rangle\ge0$ for finite lists in $\mathcal V$.
>
> **Proof.** For large $n$ all $A_{n+i}$ kill all $\xi_j$, so $n^{-3}\|\sum_iA_{-n-i}\xi_i\|^2=n^{-3}\sum_{i,j}\langle\xi_i,[A_{n+i},A_{-n-j}]\xi_j\rangle$. By (3) and (4) this tends to the stated sum.
>
> **⟨2⟩2.** $0\le C_0$ and $\|C_01_{[0,K]}(H)\|\le C'(1+K)$.
>
> **Proof.** The list of odd exponents in (4) has $r+1$ members. Choose real $\lambda_1,\dots,\lambda_{r+1}$ with $\sum_j\lambda_jj^q=\delta_{q3}$ on them. This generalised Vandermonde system with distinct positive nodes is invertible. Then $n^3C_0=\sum_j\lambda_jS_{jn}$. With $n=\lfloor K/s\rfloor+1$ one has $S_{jn}=A_{jn}A_{-jn}$ on this band, of norm $O((1+K)^4)$.
>
> **⟨2⟩QED.** PR4 Q3 steps 3–5 and QED now apply to $C$. They use ⟨2⟩1, ⟨2⟩2, the transfer $-sk$, locality, simplicity of the ground and positivity of $H$. Step 4 there gives $\|C_{-n}\Omega\|^2=bn$ and step 5 gives $b=0$. Hence $C_k\Omega=0$ for $k\ne0$ and $C_0\Omega=\gamma\Omega$ with $\gamma\ge0$. For $f$ of short support $C(f)-\gamma\widehat f_0$ kills $\Omega$, so it vanishes by (U). Partition $e_k$ into such tests.

**⟨1⟩6.** $R_q=0$ for $q<0$. The field $W$ with $W_k=2sA_k$ for $k\ne0$ and $W_0=R_1$ is local.

> **⟨2⟩1.** For all $k,m$, $b_k(m)=(m^{p+1}-\tfrac k2m^p)W_k+\delta_{k0}\big(\gamma m^{p+3}+\sum_{q<0}m^{p+q}R_q\big)$.
>
> **Proof.** Steps 4–5. At $m=k\ne0$ the first term is $\frac12k^{p+1}\cdot2sA_k$.
>
> **⟨2⟩2.** $W$ is local.
>
> **Proof.** $b_k(m)-\gamma m^{p+3}\delta_{k0}$ has degree at most $p+1$ in $m$ with coefficient $W_k$ at $m^{p+1}$. Take the $(p+1)$st finite difference and interpolate as in step 4 / ⟨2⟩QED, using (E). The subtracted scalars converge absolutely and commute with everything.
>
> **⟨2⟩3.** Each $R_q$ with $q<0$ is a real scalar $r_q$.
>
> **Proof.** For $\chi,g$ supported in one arc $I$, ⟨2⟩1 gives
> $$
> [D(\chi),E(g)]=W\big((\partial^{p+1}\chi)g-\tfrac12\partial((\partial^p\chi)g)\big)
>   +\gamma\!\int(\partial^{p+3}\chi)g+\sum_{q<0}R_q\int(\partial^{p+q}\chi)g .
> $$
> The left side satisfies (0) on $I$ by (E), and so do the first two terms on the right. The finitely many bilinear functionals $\int(\partial^{p+q}\chi)g$ are linearly independent, because $\chi$ can have any prescribed jet at a point of $I$ and $g$ is arbitrary. Finite linear combinations therefore isolate each $R_q$, which satisfies (0) on $I$. $R_q$ is symmetric, since $S_m^*=S_m$, and preserves energy. Thus $R_q\Omega=r_q\Omega$ with $r_q$ real. Apply (U) to $R_q-r_q$.
>
> **⟨2⟩QED.** By (D) and ⟨2⟩2, $m\mapsto\langle\Omega,[W_m,W_{-m}]\Omega\rangle$ is a polynomial on $\mathbb Z$. For $m\ne0$ it equals $4s^2\big(m\langle R_1\rangle+\gamma m^3+\sum_{q<0}r_qm^q\big)$. A polynomial and a Laurent polynomial that agree at infinitely many points are equal. Hence $r_q=0$.

**⟨1⟩7.** For $s>0$ put $L_m^s=A_m^s/s$ for $m\ne0$, $L_0^s=(R_1^s+\gamma_s)/(2s^2)$ and $c_s=12\gamma_s/s^2$. These satisfy the brackets in (1) for one $s$.

> **⟨2⟩1.** The brackets with $m,n,m+n\ne0$ and with $m+n=0$ hold.
>
> **Proof.** (3) with $C_k=0$ gives $[A_m,A_n]=s(m-n)A_{m+n}$. By step 6, $S_m=mR_1+\gamma m^3$, so $[L_m,L_{-m}]=2mL_0+\frac{\gamma}{s^2}(m^3-m)$.
>
> **⟨2⟩QED.** Let $n\ne0$ and choose $m>|n|$. Jacobi and ⟨2⟩1 give
> $$
> [[L_m,L_{-m}],L_n]=-(m+n)(2m-n)L_n+(m-n)(2m+n)L_n=-2mnL_n ,
> $$
> so $[L_0,L_n]=-nL_n$.

**⟨1⟩8.** For $s<0$ the same holds with $L_m^s=A_{-m}^s/|s|$ for $m\ne0$. Brackets for distinct $s$ vanish, including zero modes.

**Proof.** Reflect the circle. The modes $\tilde A_m=A_{-m}^s$ have transfer $-|s|m$ and satisfy the hypotheses of steps 4–7 with $|s|$. For the mixed brackets use step 3, $L_0^s=\frac12[L_1^s,L_{-1}^s]$ and Jacobi.

**⟨1⟩9.** $L_n^s\Omega=0$ for $n\ge-1$, and (2) holds.

**Proof.** Positivity of $H$ gives the case $n\ge1$. By (W$_r$) $E_{\pm1}\Omega=0$, and its components of distinct energies vanish separately, so $L_{\pm1}^s\Omega=0$ and $L_0^s\Omega=\frac12[L_1^s,L_{-1}^s]\Omega=0$. For $m\ne0$ (2) is the definition of the $L$'s. Put $Z=H-\sum_s|s|L_0^s$. By step 6, for $s>0$ the field with modes $A_m^s$ and zero mode $sL_0^s$ is $W/(2s)$ plus a scalar multiple of $\widehat f_0$, hence local, and similarly for $s<0$. Therefore $\widehat f_0Z$ satisfies (0) for $f$ of short support. It kills $\Omega$, since $H$ and all $L_0^s$ do. Take $\widehat f_0=1$ and apply (U).

**⟨1⟩10.** $L_0^s\ge0$, and the smearings have the stated self-adjointness and affiliation.

**Proof.** $L_0^s$ commutes with $H$ and is diagonal on each finite-dimensional energy space. From an eigenvector descend with $L_1^s,L_2^s$, which lower $H$ by $|s|,2|s|$, to a nonzero vector $\phi$ killed by both, hence by all $L_n^s$, $n\ge1$. Its eigenvalue $h$ satisfies $2h\|\phi\|^2=\|L_{-1}^s\phi\|^2\ge0$, and descending lowers the eigenvalue. So $L_0^s\ge0$, and (2) gives $|s|L_0^s\le H$. Let $M_K(E)$ be the norm of $L_n^s$, $n>0$, on the finite-dimensional space where $H\le K$ and $L_0^s\le E$. Its image lies where $H\le K-|s|n$ and $L_0^s\le E-n$, and its adjoint $L_{-n}^s$ maps back. The recursion of [R10 B3](../../chiral-energy.md) thus holds with $K$ lowered by $|s|n$ whenever $E$ is lowered by $n$, and its result depends only on $E,n,c_s$. The bracket gives the bound for $-n$. Decompose a vector of $\mathcal V$ into unit-width bands of $L_0^s$. A fixed mode keeps them orthogonal, so $\|L_n^s\xi\|\le C(1+|n|)^{3/2}\|(1+L_0^s)\xi\|\le C'(1+|n|)^{3/2}\|(1+H)\xi\|$ for all $n$. With $[H,L_n^s]=-|s|nL_n^s$ the higher graph bounds follow as in R10 B4, and the modes extend to the smooth vectors of $1+H$ by energy truncation. A real smearing is symmetric and maps this domain to itself, and it and its commutator with $1+H$ are bounded relative to $1+H$. The criterion [E1 §3 step 6](../../energy.md) gives essential self-adjointness there. Truncation converges in the graph norm, so $\mathcal V$ is a core. The symmetric affiliated extension of PR4 Q1 step 2 / ⟨2⟩QED then equals this closure.

**⟨1⟩QED.** If every $c_s$ were zero, $\|L_{-n}^s\Omega\|^2=\frac{c_s}{12}(n^3-n)$ would vanish for $n\ge2$, and each local field $L^s$ would kill $\Omega$. By (U) and (2) $H=0$, contrary to the unit excitation. Steps 1–10 give the rest. ∎

## 2. When is there one speed?

**Inputs.** SW6. Let $\Xi_N=e^{-aH_N}E_{2,N}\Omega_N\oplus e^{-aH_N}E_{-2,N}\Omega_N$ and $\mathbf H_N=H_N\oplus H_N$. For the last item let $w$ be a propagation speed of [L83 (6)](../../local-time-limit.md), in the units of $S$: the time evolution over $|u|$ carries $\mathcal A(I)$ into the algebra of any arc containing the closed $w|u|/2\pi$ neighbourhood of $I$.

**Output SW7.** Let $S_+=\{s\in S:c_s>0\}$.

1. In the limit the energy distribution of $E_2\Omega\oplus E_{-2}\Omega$ is $\sum_{s\in S}\frac{s^2c_s}2\,\delta_{2|s|}$.
2. The following are equivalent on the extraction. (i) (III) holds at one speed, in the form (W$_1$). (ii) All $s\in S_+$ have the same $|s|$. (iii) The variance of $\mathbf H_N$ in the normalised vector $\Xi_N$ tends to zero.
3. $S_+\subset[-w,w]$, and for every $\beta>0$
$$
      \#S_+\le\frac{\log\operatorname{Tr}_1e^{-\beta H}}{\log(1+e^{-2\beta w})} .
$$
   This counts signed speeds and is informative at any $\beta$ with finite unit heat.

**⟨1⟩1.** Item 1 holds.

**Proof.** By (2) and $L_2^s\Omega=0$, $E_{-2}\Omega=\sum_{s>0}sL_{-2}^s\Omega$ and $E_2\Omega=\sum_{s<0}|s|L_{-2}^s\Omega$. The vector $L_{-2}^s\Omega$ has energy $2|s|$ and squared norm $c_s/2$.

**⟨1⟩2.** Item 2 holds.

**Proof.** (i)⇒(ii). Each $s\in S_+$ contributes energy $2|s|$ to the second harmonic by item 1. (ii)⇒(i). If $c_s=0$ then $L^s=0$ as in SW6 ⟨1⟩QED. So $E_m=v(L_m^v+L_{-m}^{-v})$ for the common value $v$. Then $E_m\Omega$ has energy $v|m|$, and (Q) gives norm convergence of the damped vectors as in PR1 §3 step 4. (ii)⇔(iii). By the same norm convergence, also after one or two factors of $\mathbf H_N$, the variance tends to that of the limiting measure $e^{-4a|s|}\frac{s^2c_s}2\delta_{2|s|}$, normalised. Its total mass is positive because $S_+\ne\varnothing$.

**⟨1⟩3.** If $|s|>w$ then $c_s=0$.

**Proof.** Take $s>0$, the other sign being the reflection. For real $f$ of short support, $\tau_u(L^s(f))=L^s(f_{su})$ is the translate by $su/2\pi$. It is affiliated with an arc $J$ around the $w|u|/2\pi$ neighbourhood of $\operatorname{supp}f$ by propagation. For suitable small $u$ and $f$ the support of $f_{su}$ is disjoint from $J$. For real $g$ supported near $\operatorname{supp}f_{su}$ and away from $J$ the two smearings commute as forms by PR4 Q2 step 2. The vacuum expectation of the commutator is $\frac{c_s}{12}\sum_m(m^3-m)(\widehat{f_{su}})_m\widehat g_{-m}$. By choice of $g$ it is nonzero unless $c_s=0$.

**⟨1⟩QED.** For $B\subset S_+$ put $\psi_B=\prod_{s\in B}L_{-2}^s\Omega$ in the unit space. By (1) its squared norm is $\prod_Bc_s/2>0$. Vectors for distinct $B$ have distinct joint eigenvalues of the $L_0^s$, so they are orthogonal. The energy is $\sum_B2|s|$. Hence $\operatorname{Tr}_1e^{-\beta H}\ge\prod_{s\in S_+}(1+e^{-2\beta|s|})$. Use step 3. ∎

## 3. Reading the result

* **The layers of PR14.** For two decoupled layers $E_m(\Omega_1\otimes\Omega_2)=E_m^{(1)}\Omega_1\otimes\Omega_2+\Omega_1\otimes E_m^{(2)}\Omega_2$. If each layer satisfies (III) at $v_i$, the sum satisfies (W$_2$) with $\{v_1,v_2\}$ when the speeds differ and (W$_1$) when they agree. SW6 returns the stresses of the layers. Layers with the same signed speed contribute only their sum. SW7 item 2 (iii) detects unequal speeds at one harmonic.
* **What would exclude a splitting.** By SW7 a common speed follows from (W$_r$) if the energy density has no decomposition into **finitely many** commuting local stress fields, weighted by their speeds, in which at least two different $|s|$ occur with nonzero fields. Excluding decompositions into exactly two such fields is not enough, as three layers with distinct speeds show. Nonzero unitary Virasoro charges are at least $\frac12$, by the discrete series restriction below one (Friedan, Qiu and Shenker, *Phys. Rev. Lett.* **52** (1984) 1575). So if the charges within each direction sum to less than one, each direction has at most one active speed. A symmetry of the energy density and dynamics that exchanges the directions then gives (III).
* **Indecomposable nets.** Tensor indecomposability of the limiting net is not expected to suffice. The even part of two chiral Majorana fields contains two commuting stress tensors of charge $\frac12$, and different speeds for them define local dynamics on it. This remark is not used and not proved here.
* **Open.** Derive finiteness of the speeds from (I), (II), (G) and (H). SW7 item 3 bounds the number only after (W$_r$) is known. Decide for a specific category and bond whether the second-harmonic variance tends to zero. The vanishing first modes in (W$_r$) are also an input, used only in SW6 ⟨1⟩9.
