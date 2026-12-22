# Can one power series solve the turn with every multiplicity a nonnegative integer?

*22 December 2026 · PR153.4 · Proof by GPT-6.3 Astra. This edition by Claude Opus 5.6. [Guide and status](README.md) · [First solution](grid.md) · [Review](../../reviews/reconstruction/rectangular-traces/traces-opus.md) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** Is there, for every nontrivial unitary fusion category, a vector of series in one variable with nonnegative integer coefficients, one simple ground in the unit puncture and the exact turn at every aspect?

**Answer.** Yes. The shortest vector in a signed lattice sum carries the unit puncture even when no rational multiple of the vacuum column of the turn is integral. Put the other Galois conjugates at longer lengths. The dual sum is then a complete finite Fourier sum with rational coefficients. A second lattice coordinate clears their denominators and keeps the whole dual contribution above the vacuum. A scalar multiplier invariant under the turn finally makes every ordinary multiplicity positive from the first occupied level on. So the closed hypotheses of PR149 RT3 can be met for every input, and by themselves they exclude none.

## The theorem and its proof

**Inputs.** The finite unitary spherical data of $\mathcal C$. Let $P=\mathrm{Irr}\, Z(\mathcal C)$, with unit $1$, charge conjugation $J_0$, and $e_p$ the standard coordinate vectors. Let $S$ be the turn in [PR149 RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide), with $S e_1=(d_p/\mathcal D)_p$, $\mathcal D=\sum_{i\in\mathrm{Irr}\,\mathcal C}d_i^2$. By [A52 §1](../../turned-ring.md#1-changing-the-direction-of-the-trace) and [A78 §1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) it is the normalized double crossing matrix in one of the two orientations. The canonical centre representation is in Ng–Schauenburg, [(5.1), p. 20](https://arxiv.org/pdf/0806.2493#page=20), and its entries are cyclotomic by [Proposition 5.7, p. 24](https://arxiv.org/pdf/0806.2493#page=24). Its normalization by $\dim\mathcal C$ and the relation $S^2=J_0$ are in [(1.12)–(1.13), p. 8](https://arxiv.org/pdf/0806.2493#page=8). Use [Dong–Lin–Ng, §4.1, (4.2)–(4.4), pp. 21–22](https://arxiv.org/pdf/1201.6644#page=21) for the signed permutations, applied to the centre in this canonical normalization as in their [Lemma 4.2, p. 22](https://arxiv.org/pdf/1201.6644#page=22). Their [§§1.3–1.4, pp. 7–8](https://arxiv.org/pdf/1201.6644#page=7) fix the convention for duals and give $p^+=\dim\mathcal C$ for the centre. Explicitly
$$
 S^2=J_0,\qquad \overline S= S J_0,\qquad
 S\in M_P(\mathbb Q(\zeta_N)),\qquad \sigma_u(S)=S G_u,
 \qquad G_uG_v=G_{uv},
$$
where $N$ can be enlarged to a multiple of the twist order, $N\ge3$, $\zeta_N=e^{2\pi i/N}$, $\sigma_u(\zeta_N)=\zeta_N^u$, and $G_u$ is a signed permutation for $u\in U=(\mathbb Z/N)^\times$. Here we use their inverse permutation matrices for right multiplication. Complex conjugating the representation preserves the right multiplication rule. There is no restriction on $N$. In particular $G_{-1}=J_0$. All vectors used for the rectangular amplitudes will be $J_0$-fixed, so either orientation gives the same answer.

Write $\vartheta_j(t)=\theta_j(0,e^{-\pi t})$ for $\operatorname{Re}t>0$. Use the [Jacobi products, DLMF 20.5.2–4](https://dlmf.nist.gov/20.5#i). The Gaussian summation formulas used below follow by Fourier expansion of $\sum_{k\in\mathbb Z} e^{-\pi t (x+k)^2}$ on one period. The $m$-th coefficient is the Gaussian integral $t^{-1/2} e^{-\pi m^2/t}$, by completing the square, first for positive real $t$ and then by analytic continuation. In particular inversion interchanges $\vartheta_2,\vartheta_4$ and fixes $\vartheta_3$ up to the factor $\sqrt t$ when evaluating at $1/t$.

**Output PR153.4.** A rule from these data, with auxiliary scalar theta functions and integers chosen below, gives $M,a\in\mathbb N_{>0}$ and holomorphic $Z_p(t)$ in $\operatorname{Re}t>0$ with
$$
 Z(t)=S Z(1/t),\qquad
 Z_p(t)=q^{-a}\sum_{h\ge0} m_p(h)q^h,\qquad q=e^{-\pi t/M}.
 \tag{1}
$$
The series converge absolutely, $m_p(h)\in\mathbb Z_{\ge0}$ and $m(0)=e_1$. Each $p$ has a first occupied grade $h_p$ with multiplicity one, and $m_p(h)>0$ for every $h\ge h_p$. The $h_p$ distinguish the duality orbits. This last distinction uses an auxiliary ordering of the orbits. The scalar is $\kappa_0=\pi a/M$. No shear covariance is asserted.

**⟨1⟩1.** There is an integral vector series $H(t)$ in $q$, invariant under the turn, strictly positive componentwise for $t>0$, whose first terms are as follows. Enumerate the duality orbits by $j=0,\ldots,r$, unit first. Let $u_j$ be the sum of their coordinate vectors. For large integer $K$ put $k_j=K+j$. The first term of each component in orbit $j$ is $q^{M k_j^2}$ with coefficient one.

**Proof.**

> **⟨2⟩1.** Define
> $$
> W(t)=\sum_{j=0}^r\ \sum_{n\ge1,\ (n,N)=1}
>             G_n u_j e^{-\pi k_j^2 n^2 t},\qquad
> A(t)=\vartheta_4(t/B^2)\, W(t),\qquad
> H(t)=\frac{A(t)+t^{-1} S A(1/t)}{\vartheta_3(t)^2}.
> \tag{2}
> $$
> Then $H(t)=S H(1/t)$ for every positive integer $B$.
>
> **Proof.** $G_{-1}$ commutes with every $G_n$ and fixes $u_j$. Apply $S^2=J_0$ and the inversion formula for $\vartheta_3$.
>
> **⟨2⟩2.** For $B$ divisible by a fixed integer the second term of the numerator has integer coefficients when powers are measured in a sufficiently fine common unit.
>
> **Proof.** Pair $n$ and $-n$, write the sum on each residue modulo $N$, and use Gaussian summation on the two coordinates. The second term is
> $$
> \sum_{j=0}^r\frac{B}{2Nk_j}
> \sum_{m,l\in\mathbb Z}
>   b_{jm} \exp\left[-\pi t\left(\frac{m^2}{N^2 k_j^2}
>                           +B^2(l+1/2)^2\right)\right],
> \quad
> b_{jm}=\sum_{v\in U}\zeta_N^{mv}\, S G_v u_j .
> \tag{3}
> $$
> Under $\sigma_w$ a summand goes to the summand with $v$ replaced by $wv$. Thus $b_{jm}$ is rational and periodic in $m$. Take $B$ a multiple of all $2Nk_j$ times one common denominator of these finite rational lists. There is no assumption of integral quantum dimensions.
>
> **⟨2⟩3.** For $K>r$ and $B>2k_r$ the leading terms and integrality follow.
>
> **Proof.** Take $M$ a common multiple of $4,B^2,N^2 k_j^2$ for all $j$. All exponents in (2)–(3) are now integral powers of $q$. The second numerator term starts beyond $M k_r^2$, and the terms $n\ge2$ start beyond it as well. The other scalar series and the reciprocal of $\vartheta_3^2$ have integral coefficients and constant one. The product formula makes that reciprocal holomorphic in $|q|<1$.
>
> **⟨2⟩4.** For all sufficiently large $K$, both $W(t)$ and $S W(t)$ are positive on $t\ge1/2$. More precisely
> $$
> W_p(t)\ge\tfrac12 e^{-\pi k_r^2 t},\qquad
> (S W(t))_p\ge \tfrac12\min_i S_{i1}\,e^{-\pi K^2 t}.
> $$
>
> **Proof.** All vectors are real on the $J_0$-fixed real subspace, including after applying $S$. The tails $n\ge2$ have norm bounded by $C\sum_{n\ge2}e^{-\pi n^2 K^2 t}\le C' e^{-4\pi K^2 t}$ for $K\ge1$, with constants from the finite lists. Compare first to the $n=1$ term in each direct component. In the turned components retain $j=0,n=1$ and bound the other $n=1$ terms by $C e^{-\pi(K+1)^2t}$. The indicated ratios of errors tend uniformly to zero.
>
> **⟨2⟩5.** $H$ and $S H$ are both positive on $t\ge1$ for sufficiently large allowed $B$.
>
> **Proof.** On $[1,2]$ both terms are positive in both readings by step 4 and $\vartheta_4>0$. For $t\ge2$, $\|W(1/t)\|\le C\sqrt t$ by Gaussian integration. Inversion gives
> $$
> \vartheta_4(t/B^2)\ge 2B t^{-1/2}e^{-\pi B^2/(4t)},\qquad
> \vartheta_4(1/(tB^2))\le C B\sqrt t\, e^{-\pi B^2t/4}.
> $$
> The second bound uses the geometric tail of the half-shifted sum for $B^2t\ge1$. In either reading the ratio of the absolute second numerator term to the first is at most
> $C'\sqrt t\,\exp\{\pi k_r^2 t-\pi B^2(t-1/t)/4\}$. This tends uniformly to zero for $t\ge2$ as $B\to\infty$ after fixing $K$.
>
> **⟨2⟩6. QED.** The turn gives positivity below one from step 5. Steps 1–3 give the other statements.

**⟨1⟩2.** There is a holomorphic scalar function $R(t)=R(1/t)$ with
$$
 R(t)=q^{-b} P_0(q) P_0(q^{M^2}),\qquad
 P_0(x)=\prod_{n\ge1,\ n\ {\rm odd}}(1+x^n)^{24},\qquad b=1+M^2 .
$$

**Proof.** Take $R(t)=L(t/M)L(Mt)$ with $L(s)=16\vartheta_3(s)^8/(\vartheta_2(s)^4\vartheta_4(s)^4)$. Inversion gives $L(s)=L(1/s)$. In the Jacobi products set $x=e^{-\pi s}$. The even factors $\prod_n(1+x^{2n})$ equal $\prod_{n\ {\rm odd}}(1-x^{2n})^{-1}$ by cancellation of multiples of four. Substitution gives $L(s)=x^{-1}P_0(x)$.

**⟨1⟩3.** For each sufficiently large fixed integer $m$, every component of $Z^{(m)}=R^m H$ has eventually strictly positive Laurent coefficients.

**Proof.**

> **⟨2⟩1.** Put $q=e^{-z}$ with $z=x-i\phi$, $x\downarrow0$, $|\phi|\le\pi$, so $t=Mz/\pi$. Uniformly over this circle $\|H(t)\|\le\exp(C/x)$ for a fixed $C$.
>
> **Proof.** The absolute values of the two numerator series in (2) and (3) are $O(1/x)$ by Gaussian integration. The reciprocal of the theta denominator is bounded by $\prod_{n\ge1}(1-e^{-Mnx})^{-4}$. Its logarithm is at most $4\sum_{\ell\ge1}(\ell^2 Mx)^{-1}$ by expanding the logarithm and summing the geometric series.
>
> **⟨2⟩2.** For $x\le|\phi|\le\pi$ and all sufficiently small $x$ one has $|R(t)|\le R(Mx/\pi)e^{-c/x}$ for a fixed $c>0$.
>
> **Proof.** Divide each odd factor by its radial value. The inequality $\log |(1+\rho e^{iv})/(1+\rho)|\le-\rho(1-\cos v)/4$ for $0<\rho<1$ follows by squaring. For the first $P_0$ the sum of losses before that constant is
> $$
> \sum_{n\ {\rm odd}} e^{-nx}(1-\cos n\phi)
> =\frac{1}{2\sinh x}-\frac{\sinh x\cos\phi}{2(\sinh^2x+\sin^2\phi)}.
> $$
> For $|\phi|\le\pi/2$ use $|\sin\phi|\ge 2x/\pi$ and $\sinh x\le2x$ for small $x$. Otherwise the second fraction is nonpositive. This gives a positive multiple of $1/x$. The other product only decreases the modulus ratio.
>
> **⟨2⟩3.** Write $a_m=mb-MK^2$, $A_m=\pi^2 a_m/M^2$. Choose $m$ so $A_m>0$ and $cm>C+\pi^2 K^2/M$. Then the off-centre part $|\phi|\ge x$ of $Z^{(m)}$ is $O(e^{(A_m-\epsilon)/x})$ with some $\epsilon>0$. On $|\phi|\le x$ one has
> $$
> Z^{(m)}(t)=e^{A_m/z}\big(S e_1+O(e^{-\epsilon'/x})\big).
> $$
>
> **Proof.** For the first claim use steps 1–2 and $R(Mx/\pi)=e^{\pi^2 b/(M^2 x)}(1+o(1))$ by inversion. For the second, $\operatorname{Re}(1/z)\ge1/(2x)$. Apply the turn directly to the series at $1/t$, whose first term is $q'^{-a_m} e_1$ with $q'=\exp(-\pi^2/(M^2 z))$ and a gap of at least one power. Absolute convergence on a fixed smaller disk bounds the remainder uniformly.
>
> **⟨2⟩4.** As $n\to+\infty$, the coefficient of $q^n$ is asymptotic componentwise to
> $$
>    e^{2A_m/x}\,\frac{x^{3/2}}{2\sqrt{\pi A_m}}\,S e_1,
>             \qquad x=\sqrt{A_m/n}.
> $$
>
> **Proof.** Integrate $Z^{(m)}(t)e^{nz}$ in $\phi$ with measure $d\phi/(2\pi)$. Step 3 makes both errors exponentially smaller. On the central interval the exponent after extracting $2A_m/x$ is exactly $-A_m\phi^2/(x^2 z)$. Substitute $\phi=x^{3/2}u$. Its exponential tends to $e^{-A_m u^2}$ and is bounded by $e^{-A_m u^2/2}$ throughout the expanding interval. Dominated convergence gives the displayed Gaussian integral.
>
> **⟨2⟩5. QED.** Every entry of $S e_1$ is strictly positive. All coefficients are real integers by steps ⟨1⟩1–2.

**⟨1⟩4.** A single additional nonnegative integer power $R^\ell$ gives strictly positive coefficients from the first term onwards in every component.

**Proof.**

> **⟨2⟩1.** After shifting the first term of one component of $Z^{(m)}$ to degree zero, the resulting series has a polynomial truncation $p$ strictly positive on $[0,\infty)$ and a strictly positive tail.
>
> **Proof.** The series has constant one, is strictly positive for $0<q<1$, and has eventually positive integral coefficients. Choose a truncation beyond the last exceptional index whose later positive terms outweigh all negative coefficients at $1$. Those terms dominate at every $q\ge1$ as well, by their higher degrees. The polynomial remains positive just below one. On the remaining compact interval uniform convergence gives positivity upon increasing the truncation.
>
> **⟨2⟩2.** For all sufficiently large $l$ every coefficient of $(1+q)^l p(q)$ through its degree is strictly positive.
>
> **Proof.** Write $p=\sum_{j=0}^d p_j q^j$ with $p_d>0$ and $N'=d+l$. Divide coefficient $k$ by $\binom{N'}k$. The result is
> $\sum_j p_j (k)_j(N'-k)_{d-j}/(N')_d$ with falling factorials. Uniformly for $0\le k\le N'$ this differs by $O_p(1/N')$ from $\sum_j p_j y^j(1-y)^{d-j}$ at $y=k/N'$, by expanding the fixed finite products. The latter is positive on the compact interval by step 1 and the endpoint coefficients.
>
> **⟨2⟩3. QED.** Take $24\ell$ large enough for these finitely many truncations. The positive tail covers all larger degrees. All remaining factors after extracting $(1+q)^{24\ell}$ from $q^{b\ell}R^\ell$ have nonnegative coefficients and constant one.

**⟨1⟩5. QED.** Set $Z=R^{m+\ell}H$, $a=(m+\ell)b-MK^2$ and $h_p=M(k_j^2-K^2)$ for $p$ in orbit $j$. Steps 1–4 give (1). The argument is existential in the integer thresholds. It uses no numerical tests or assumed positive character vector.

**Scope.** This is an analytic solution of the closed rectangular equations from finite data and supplied theta operations. The Galois action is fixed by the double of the input. The formula uses no fibre functor, braiding of the input or character of a supplied theory. No Hamiltonian is written down, but the spectrum is **designed**. The levels are placed by the choices of $k_j$, $B$, $M$, $m$ and $\ell$, made in the order $K,B,M,m,\ell$. The scalar multiplier and the orbit separation are choices too. A larger $\ell$ is always allowed and changes $a$, so $\kappa_0$ determines no central charge. Nothing here is evidence for modular covariance under a shear, and this is not a construction of chiral characters. No spatial coarse graining has entered.
