# Can a wider wavelet correct a fixed lattice dispersion?

*19 December 2026. PR97. Proposed.*

On the even Neveu–Schwarz Ising ring, the first gap limits the accuracy of intertwining the physical generator between sizes, for every isometry. The nearest-neighbour interaction has a sharp $N^{-2}$ error on fixed energy bands. A fixed odd hopping stencil of range $2s-1$ attains the optimal order $N^{-2s}$ for that range with the same wavelet. A separate quadratic-band example shows how high-momentum admixture can improve a compressed Hamiltonian and still give a nonvanishing full generator error.

## 1. The sharp error for a finite Majorana stencil

**Inputs.** Let $n$ run through sufficiently large multiples of four. Use [F4.2 items 3–5](../ising-ring.md#2-results) and the label convention of [F5 §1 and F5.1](../ising-limit.md#1-setting) for the total-unit Ising cup ring, with $\gamma_{x+n}=-\gamma_x$. Fix a positive integer $R$ and real coefficients $a_r$, independent of the size, and take
$$
 H_n=-\frac12\sum_{x=0}^{n-1}\sum_{r=1}^R a_r i\gamma_x\gamma_{x+r},\qquad
 f(k)=\sum_{r=1}^R a_r\sin(rk),\qquad
 K_n=\frac n{4\pi}(H_n-E_n^0).
$$
Here $E_n^0$ is the ground energy of $H_n$. Assume $f(k)>0$ on $0<k<\pi$ and $f'(0)=-f'(\pi)=1$. Distances count hops of strands. Fix $0<\delta$ and $C\ge1+\delta$, and compare $N,M$ with $1+\delta\le M/N\le C$. Use the exact mode routing and the local wavelet circuit of [F5.2 and F5.4](../ising-limit.md#2-results), with the [W42](../variable-bank.md#2-results) bank and gates of width $O((\log N)^2)$.

**Output PR97.1.** Put $s=\lceil R/2\rceil$. There is $j\in\{1,\ldots,s\}$ and a nonzero real $d$ such that the simple first positive gap is
$$g_n=1+d(\pi/n)^{2j}+O(n^{-2j-2}).$$
For every isometry $V$ and the unit first excited vector $\psi_N$,
$$\|(K_M V-V K_N)\psi_N\|\ \ge\ |g_M-g_N|\ \asymp\ N^{-2j} .                 \tag{1}$$
For each fixed $s\ge1$ the following fixed stencil of range $2s-1$ attains order $2s$:
$$
 b_l=\frac{\binom{2l}l}{4^l(2l+1)},\qquad
 f_s(k)=\sum_{l=0}^{s-1}b_l\sin^{2l+1}k.                                         \tag{2}
$$
For this stencil $d=-b_s$, and the actual F5 circuit $V$ gives
$$\|(K_M V-V K_N)1_{[0,E]}(K_N)\|=O_E(N^{-2s})                                   \tag{3}$$
for every fixed $E\ge0$. Its error on $\psi_N$ is $|g_M-g_N|+o(N^{-2s})$. The compressed error on the span of the vacuum and $\psi_N$ has the same lower bound $g_M-g_N$ for every isometry and all sufficiently large $N$. The choice $s=1$ gives the F5 interaction up to an additive scalar, with $|g_M-g_N|=(\pi^2/6)(N^{-2}-M^{-2})+O(N^{-4})$.

**⟨1⟩1.** These Hamiltonians are translation invariant with densities on $R+1$ strands, and their ground vectors and mode labels are those of F5. The excitation energies for a single occupied offset $p\in\mathbb N_{1/2}$, $p<n/4$, are
$$e_{n,0}(p)=\frac n{2\pi} f(2\pi p/n),\qquad e_{n,\pi}(p)=\frac n{2\pi} f(\pi-2\pi p/n).$$

> **⟨2⟩1.** Each term is local on $r+1$ strands, and the sum is translation invariant.
>
> **Proof.** By F4.2, $i\gamma_x\gamma_{x+r}=i^{1-r}\prod_{a=0}^{r-1}(i\gamma_{x+a}\gamma_{x+a+1})$ is a local cup word, including through the seam. The product telescopes by the CAR. Translation permutes the terms of $H_n$.
>
> **⟨2⟩2.** On the antiperiodic Fourier vector $u_k(x)=n^{-1/2}e^{ikx}$ the commutator is $[H_n,\gamma(u_k)]=2 f(k)\gamma(u_k)$.
>
> **Proof.** The CAR give
>
> $$[H_n,\gamma(u_k)]=-i\sum_{x,r}a_r\big(u_k(x+r)\gamma_x-u_k(x)\gamma_{x+r}\big)=2 f(k)\gamma(u_k).$$
>
> The antiperiodic signs of $u_k$ and $\gamma$ agree under reindexing.
>
> **⟨2⟩QED.** The F5 basis consists of the even occupations of the creators at $0<k<\pi$ acting on their common vacuum. The opposite Fourier modes annihilate this vacuum and ⟨2⟩2 shows that their commutators with $H_n$ are scalar multiples of themselves. They consequently annihilate $H_n\Omega_n$ as well, so the common vacuum line is invariant. The creation increments in ⟨2⟩2 are positive. Thus the vacuum is the unique ground state and subtracting its energy gives the two weights and their sums on labels.

**⟨1⟩2.** For all sufficiently large $n$, the simple first positive gap is $g_n=\frac n\pi f_o(\pi/n)$ with $f_o(k)=(f(k)+f(\pi-k))/2$, and the rest of the positive spectrum lies above $3/2$.

**Proof.** The function $f(k)/\min(k,\pi-k)$ is positive and extends to both endpoints with value one. It has a positive minimum, so all occupied offsets in a label of energy at most $3/2$ are bounded independently of $n$. On that finite set, the energies converge to sums of offsets by the two slope hypotheses. Among even occupation labels the vacuum is the only sum zero. The only sum one consists of offset $1/2$ on each branch. Every other nonzero sum is at least two by even parity and Pauli exclusion. The stated gap follows by adding the two weights from step 1 on this label.

**⟨1⟩3.** For some $1\le j\le s$ and $d\ne0$, one has $f_o(k)=k+d k^{2j+1}+O(k^{2j+3})$ as $k\to0$. Equation (2) is admissible and has $j=s$ and $d=-b_s$.

**Proof.** Averaging retains just the odd harmonics of $f$. An odd sine harmonic $\sin(rk)$ with odd $r$ is an odd polynomial in $y=\sin k$ of degree at most $r$. This follows by expanding $(\cos k+i\sin k)^r$ and using $\cos^2 k=1-y^2$ on its imaginary part. Thus $f_o(k)=P(\sin k)$ with $P$ of degree at most $2s-1$. The expansion of $\arcsin y$ near zero has coefficients $b_l$ at $y^{2l+1}$, by integrating the binomial series of $(1-y^2)^{-1/2}$. The linear coefficient agrees by the slopes, and the coefficient $b_s>0$ at degree $2s+1$ is absent from $P$. The first mismatch gives the claimed term since $\sin k=k+O(k^3)$. For (2) the first mismatch is $-b_s$. Its odd sine powers have only odd harmonics, and their highest nonzero harmonic is $2s-1$ by the exponential expansion of the highest power. The leading coefficient is one and both slopes have the required signs. On $(0,\pi)$ every summand of (2) is positive.

**⟨1⟩4.** Equation (1) holds, uniformly on the fixed ratio range. The lower bound for compression holds for (2) on the stated two-dimensional subspace.

**Proof.** Steps 2–3 give the gap expansion and show that the spectrum closest to $g_N$ at size $M$ is $g_M$ for all large $N$. The norm of $(K_M-g_N)V\psi_N$ is at least the distance to the spectrum by expansion in an orthonormal eigenbasis and $\|V\psi_N\|=1$. The nonzero leading difference is $d\pi^{2j}(M^{-2j}-N^{-2j})$ and $N^{2j}(N^{-2j}-M^{-2j})\ge1-(1+\delta)^{-2j}$. For (2) the leading sign gives $g_M>g_N$ eventually. In the span of the vacuum and $\psi_N$, choose a unit vector $u$ whose image under $V$ is orthogonal to the fine vacuum. Then $\langle Vu,K_M Vu\rangle\ge g_M$ and $\langle u,K_Nu\rangle\le g_N$. Their difference is a matrix element of the compressed error on that span.

**⟨1⟩QED.** For (2), any fixed energy band has uniformly bounded offsets by the argument of step 2 and hence lies in the stable window of F5.2. The exact bank transports every such label up to a common phase because step 1 gives the F5 vacuum and modes. By step 3 the same-label energies at $N$ and $M$ differ by $O_E(N^{-2s})$. The exact bank therefore has this norm bound on the band and error $|g_M-g_N|$ on $\psi_N$. Step 1 and boundedness of $f_s$ give $\|K_n\|=O(n^2)$, from at most $n/2$ occupied modes of energy $O(n)$. F5.4 gives a phase-adjusted norm difference $O_A(N^{1-A})$ between the actual circuit and the exact bank. In the two terms of the intertwining error this costs $O_A(N^{3-A})$ on the band, which is $o(N^{-2s})$ for $A>2s+3$. This proves (3), the rate on the gap vector and the matching range claim. For $s=1$ use $b_1=1/6$ and the scalar difference between $H_n$ and the F5 bond sum.

## 2. High-mode occupation and compression

**Inputs.** Let $K_N,K_M$ be finite-dimensional self-adjoint operators and $V$ an isometry, with $K_N\xi=\lambda\xi$ for a unit vector $\xi$. In the two-mode case suppose $V\xi=a u+b v$, where $u,v$ are orthonormal eigenvectors of $K_M$ with energies $e,e+\Delta$, $\Delta>0$, and $|a|^2+|b|^2=1$. Put $w=|b|^2$, $D=K_M V-V K_N$ and $C_V=V^*K_MV-K_N$.

**Output PR97.2.** In that fibre,
$$
 \langle\xi,C_V\xi\rangle=e-\lambda+\Delta w,\qquad
 \|D\xi\|^2=|e-\lambda+\Delta w|^2+\Delta^2 w(1-w).                              \tag{4}
$$
When $\Delta\asymp N$ and $|b|\asymp N^{-m}$ for $m>0$, the added energy in the compression is of order $N^{1-2m}$ and the square root of the variance is of order $N^{1-m}$. To keep these contributions individually at order $O(N^{-2s})$ requires $m\ge s+1$ and $m\ge2s+1$, respectively, for integer $m$. If $\lambda-e\asymp N^{-2s}$ is positive, an unrestricted two-mode mixture can cancel the compressed shift exactly, with a full error of order $N^{1/2-s}$. In the general case $\|(1_{[\gamma N,\infty)}(K_M))V\xi\|=O(N^{-2s-1})$ is necessary for full error $O(N^{-2s})$ when $0\le\lambda\le E$ and $\gamma,E>0$ are fixed.

**⟨1⟩1.** Equation (4) holds, and its cancellation with $w\in[0,1]$ is possible precisely when $0\le\lambda-e\le\Delta$.

**Proof.** Expand the mean of $K_M$ on $V\xi$ and expand $\|(K_M-\lambda)V\xi\|^2=(1-w)(e-\lambda)^2+w(e+\Delta-\lambda)^2$. Subtract the square of the mean minus $\lambda$ to get the variance. The unique weight cancelling the mean difference is $(\lambda-e)/\Delta$. The exact operator decomposition is $D=V C_V+(1-VV^*)K_M V$ with orthogonal ranges. If the fine fibre is orthogonal to $V(\xi^\perp)$, the second term has norm on $\xi$ equal to the square root of the variance.

**⟨1⟩2.** If the fine model has a commuting number operator $B$ counting occupied modes of energy at least $\gamma N$, and $K_M\ge\gamma N B$ with $K_M\ge0$, then for $0\le\lambda\le E<\gamma N$,
$$\|D\xi\|\ge(\gamma N-E)\|B V\xi\|.$$

**Proof.** In the joint eigenbasis, each component with integer $B=b\ge1$ has energy at least $\gamma N b$, so its distance from $\lambda$ is at least $(\gamma N-E)b$. Square and sum these bounds, keeping the contribution at $b=0$ nonnegative.

**⟨1⟩QED.** For $\Delta\asymp N$, the two orders and the integer thresholds follow by substitution into (4). Exact mean cancellation for $\lambda-e\asymp N^{-2s}>0$ has $w\asymp N^{-2s-1}$, so (4) yields the full error stated. For the general high-energy projection, restrict $(K_M-\lambda)V\xi$ to the spectral subspace with energies at least $\gamma N$, where its norm is at least $(\gamma N-E)$ times the norm of the projected vector. Step 2 gives the number-weighted version when available. It applies to the Majorana labels from §1 with a fixed positive angular cutoff from both zeros by compact positivity of $f$.

## 3. A local filter that improves compression at quadratic scaling

**Inputs.** On $\ell^2(\mathbb Z/L\mathbb Z)$ with periodic twist, use the same range-three hopping at every size $L$, with symbol
$$q(k)=4t(1+t-\tfrac43 t^2),\qquad t=\sin^2(k/2),$$
and scaled energy $A_L=L^2q$ in Fourier space. Use the four-tap isometry $S$ of [W3 §3, Proposition 2](../four-tap.md#3-the-four-tap-bank), with its two layers periodized on the $2N$ ring, to compare $N$ and $2N$. Write $e_{N,p}$ for the normalized coarse Fourier wave with integer index $p$, and $Q_P$ for the projection onto the fixed indices $|p|\le P$.

**Output PR97.3.** On this fixed band, $\|(S^*A_{2N}S-A_N)Q_P\|=O_P(N^{-4})$. For every fixed $p\ne0$,
$$\|(A_{2N}S-S A_N)e_{N,p}\|\longrightarrow\frac{8\sqrt3}{3}\pi^2 p^2.$$
For every fixed $T$, $\sup_{|\tau|\le T}\|(e^{i\tau A_{2N}}S-S e^{i\tau A_N})Q_P\|=O_{P,T}(N^{-2})$.

**⟨1⟩1.** Each coarse Fourier wave goes to the two fine momenta $k=\pi p/N$ and $k+\pi$. Its squared weight at the second momentum is
$$w(k)=\tfrac12-\tfrac9{16}\cos k+\tfrac1{16}\cos(3k)=3t^2-2t^3.$$

**Proof.** W3 gives the fine column at $2j$ with weights $h_a$ on the sites $2j-1+a$ for $0\le a\le3$. Both gate layers are orthogonal with the periodic seam pair included. The Fourier transform of the column sum vanishes unless $2k$ agrees with the coarse wave number. At a permitted momentum $v$ the squared coefficient is $|\sum_a h_a e^{-iva}|^2/2$. For the taps of W3 the correlations at lags $0,1,2,3$ are $1,9/16,0,-1/16$, respectively, by direct multiplication. Evaluate at $v=k+\pi$ and write $\cos k=1-2t$.

**⟨1⟩2.** At fixed $p$ the difference between coarse and fine low energies is $2N^2 k^4+O(N^2 k^6)$. The increase in the mean from the second momentum is also $2N^2 k^4+O(N^2 k^6)$.

**Proof.** The symbol is a polynomial of degree three in $\cos k$ and $1+t-4t^2/3\ge2/3$ on $0\le t\le1$ by concavity. Thus it is a nonnegative range-three symbol with its zero at $k=0$. Expanding gives $q(k)=k^2+k^4/6+O(k^6)$ and $q(\pi)=8/3$. The energy difference is $N^2(q(2k)-4q(k))$. The high-mode gap is $\Delta=4N^2(q(k+\pi)-q(k))=\frac{32}{3}N^2+O(N^2 k^2)$, since $q$ is even about $\pi$. Step 1 gives $w(k)=3k^4/16+O(k^6)$, so $\Delta w(k)=2N^2 k^4+O(N^2 k^6)$.

**⟨1⟩QED.** Different coarse indices have disjoint fine momentum pairs. By steps 1–2 and (4), the compressed defect is diagonal with entries $O(N^2 k^6)$, and the full defect on a fixed wave has norm tending to the limit of $\Delta\sqrt{w(k)(1-w(k))}$, namely $\frac{8\sqrt3}{3}\pi^2 p^2$. For bounded-time evolution the low-momentum coefficient of the difference has modulus at most $|\tau|$ times the coarse-to-fine low energy difference. The high coefficient has modulus at most $2\sqrt{w(k)}$. Both are $O_{P,T}(N^{-2})$, and orthogonality of the momentum pairs gives the operator norm bound on the band.

## Scope

The range bound in §1 concerns fixed translation-invariant quadratic Majorana hoppings with two zeros, positive dispersion between them and common slope, on the total-unit rings. The wavelet estimate concerns fixed energy bands. The two-mode law in §2 assumes a high-mode gap of order $N$. Section 3 concerns a periodic one-particle band with a quadratic zero and time scale $L^2$. Extending the spectral comparison to interacting densities or other punctures is open. The related estimates on occupancy sectors, vacuum support and stress modes use the hypotheses of W14, W17 and W34, respectively. [W14 §2, part 7](../wavelet-vacuum.md#2-results) · [W17](../faithful.md) · [W34](../dimer-stress.md)
