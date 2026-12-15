# How far must a Fermi-sea bank spread?

*14 December 2026. W19′. The base construction W19, with its weighted block lemma, is due to Fable 5.2 and is written up in [the Fermi-sea bank](fermi-bank.md). The strengthening W19′ was argued by GPT-6.3 Astra. Sonnet 5.5 refereed it and wrote this study. On 15 December Opus 5.5 read it a second time against the committed text of W19, including the passages marked (referee) there and here, and made the repairs listed in the second part of the [review](reviews/fermi-width.md).*

**Question.** W19 carries the half-filled hopping sea on $N$ sites, together with product details, to the sea on $2N$ sites. How large a support must a one-particle bank have for the fidelity to survive as $N\to\infty$?

**Answer in brief.** Nearly logarithmic. For every $s>1$ a support of length $O((\log N)^s)$ gives fidelity tending to one. For a one-particle bank whose $N/2$ vacant slots land on arcs, a support of length at least of order $\log N$ is necessary for any positive limiting fidelity. The exact exponent is not decided.

## 1. Setting

For even $N$ put $M=2N$. A ring of $n$ sites carries the functions $u(y+n)=-u(y)$ with hopping $h_nu(y)=-u(y+1)-u(y-1)$, and $S_n$ is the span of its negative energy modes. So $S_M$ is spanned by $\psi_\kappa(y)=M^{-1/2}e^{i\kappa y}$ with $\kappa=\pi(2m+1)/M$ and $|2m+1|<N$. An *arc of length $\sigma$* is a set of $\sigma$ cyclically consecutive sites, possibly through the seam. For a subspace $R$ of the fine ring with $\dim R=N$ the *fidelity* is the squared overlap of the two determinant states, $F=\prod_k\cos^2\theta_k$, where the $\theta_k$ are the principal angles between $R$ and $S_M$.

**The W19 data.** Here $N=4L$. Each fine cell $X\in\mathbb Z/L$ holds eight sites $8X+\rho$. The input $\mathcal I_N$ consists of $S_N$ placed on slots $8X,\dots,8X+3$ and filled details on $8X+4$ and $8X+5$. Slots $8X+6$ and $8X+7$ are vacant, $N/2$ of them in all. Fix a smooth $g\colon[0,2\pi]\to[0,1]$ equal to $0$ near $0$ and to $1$ near $2\pi$, and put $a(\theta)=\theta/4-\pi g(\theta)/2$,
$$w_r(\theta)=e^{-i\theta\sigma_z/4}\,e^{-i\pi r\sigma_x/8}\,e^{i\pi g(\theta)\sigma_z/2}\,e^{-i(\theta-\pi)r\sigma_x/8},\qquad r=0,1,2,3,$$
$$c_r=\tfrac12\mathrm{tr}\,w_r,\qquad X_r=f(c_r)\,\frac{w_r-w_r^*}{2i},\qquad f(c)=\frac{\arccos c}{\sqrt{1-c^2}}.$$
Here $\sigma_x,\sigma_z$ are Pauli matrices. Let $\Theta$ be the operator on the fine ring whose Bloch symbol is $\hat\Theta=\bigoplus_r(a+X_r)$, acting on the pairs of slots $(r,r+4)$. We use two results of [W19](fermi-bank.md). W19 fixes one cutoff built from $e^{-1/x}$. Its proofs of items 1 and 2 use only that $g$ is smooth with values in $[0,1]$, zero near $0$ and one near $2\pi$, so they hold verbatim for the cutoff of §3.2. W19 writes $\alpha$ for $a$, $w$ for $\nu$ and $Q_0$ for $Q$.

- **Exact bank.** $a$, $w_r$ and $X_r$ extend smoothly with period $2\pi$, and $c_r>-1$. There are cell-local unitaries $H_{\rm cell},C_{\det}$, independent of $g$, such that $Q=e^{i\Theta}H_{\rm cell}C_{\det}$ satisfies $Q\,\mathcal I_N=S_M$ for every $L$.
- **Block lemma.** Let $\nu\ge1$ be a nondecreasing weight on $\mathbb N$ with $\nu(0)=1$ and $\nu(a+b)\le\nu(a)\nu(b)$. Let $\|\cdot\|_\nu$ be the larger of the two weighted Schur sums over cells. For $H=H^*$ and $2\le\ell\le L/2$, partition the cells into arcs of lengths in $[\ell,2\ell)$. There are a Hermitian $H_A$ supported blockwise on these arcs and a unitary $W'$, block diagonal on the windows straddling adjacent arcs, with
$$\big\|e^{iH}-e^{iH_A}W'\big\|\le\frac{\|H\|_\nu\,e^{2\|H\|_\nu}}{\nu(\lfloor\ell/2\rfloor+1)}.$$
This is W19 Lemma F with item 3. Below only the weaker denominator $\nu(\lfloor\ell/2\rfloor)$ is used.

Moreover, if $t(z)$ are the Fourier coefficients of $\hat\Theta$, then $\|\Theta\|_\nu\le K_\nu=\sum_{z\in\mathbb Z}\|t(z)\|\,\nu(|z|)$ for every $L$.

## 2. Results

**Theorem W19′.**

1. *Upper bound.* Let $s>1$. There is a cutoff $g$, depending only on $s$, such that for every $A>0$ there are constants $C,C'$ with the following property. For every $N=4L$ there is a unitary $G$ with $\|G-Q\|\le C'N^{-A}$. For all but finitely many $N$ it is made of three layers of unitaries on disjoint proper arcs of at most $C(\log N)^s$ cells. For the remaining $N$ it is $Q$ itself, on a ring of at most $C(\log N)^s$ cells. For $R=G\,\mathcal I_N$ one has $1-F\le 2C'^2N^{1-2A}$.
2. *Lower bound.* Let $N$ be even and $1\le\sigma\le N$. Let $R$ be any $N$-dimensional subspace of the fine ring whose orthogonal complement contains $m$ orthonormal vectors, each supported on an arc of length at most $\sigma$. Then
$$F\le\exp\!\big(-m\,(8e)^{-2\sigma}\big).$$

**Corollary.** Let $G_N$ be a unitary on the fine ring and $R$ the image of an $N$-dimensional input. Suppose at least $N/2$ orthonormal vacant slots, orthogonal to the input, have their images on arcs of length at most $\sigma_N$. Then $F\le\exp(-\tfrac N2e^{-\gamma\sigma_N})$ with $\gamma=2\log(8e)$, whenever $\sigma_N\le N$. So if $\liminf F>0$ along sizes $N\to\infty$, then $\sigma_N\ge\gamma^{-1}\log N-O(1)$.

The circuit of part 1 satisfies the hypothesis of the corollary with $\sigma_N\le8(4\ell-2)=O((\log N)^s)$ sites, since a slot spreads over at most two adjacent blocks. Here $\sigma$ counts sites, while the arcs of part 1 count cells of eight sites. No covariance and no circuit structure is assumed in part 2.

## 3. Proof of the upper bound

### 3.1 A norm for Gevrey functions (referee)

Fix $s>1$. For a smooth matrix function $f$ on a closed interval $J$ and $R>0$ put
$$|f|_R=\sum_{n\ge0}\frac{R^n}{(n!)^s}\sup_J\|f^{(n)}\|.$$
Let $\mathcal G$ contain the $f$ with $|f|_R<\infty$ for some $R>0$.

- **Products.** $|fg|_R\le|f|_R\,|g|_R$. In the Leibniz formula the coefficient of $\frac{R^k}{(k!)^s}\|f^{(k)}\|\cdot\frac{R^{n-k}}{((n-k)!)^s}\|g^{(n-k)}\|$ is $\binom nk^{1-s}\le1$. It follows that $|e^f|_R\le e^{|f|_R}$, and also $|f^*|_R=|f|_R$.
- **Integrals.** If $F'=f$ then $|F|_R\le\sup\|F\|+R\,|f|_R$.
- **Small radius.** For $R\le R_0$ one has $|f|_R\le\sup\|f\|+(R/R_0)|f|_{R_0}$.
- **Analytic functions.** Let $f\in\mathcal G$ be scalar and let $\varphi$ be analytic near $f(J)$. Then $\varphi\circ f\in\mathcal G$. Near $x_0$ expand $\varphi(z)=\sum_ka_k(z-f(x_0))^k$, with radius of convergence larger than $r>0$. By the small radius bound there are a subinterval $V$ about $x_0$ and an $R>0$ with $|f-f(x_0)|_{R,V}<r$. The product bound then gives $|\varphi\circ f|_{R,V}\le\sum_k|a_k|r^k<\infty$, and the series may be differentiated term by term. Finitely many such $V$ cover $J$.

### 3.2 A cutoff

Let $p=1/(s-1)$ and let $\rho(x)=e^{-x^{-p}}$ for $x>0$ and $\rho(x)=0$ otherwise. Choose $c\in(0,1)$ so small that $\mathrm{Re}\,(1+\zeta)^{-p}\ge\frac12$ for $|\zeta|\le c$. On the disc $|z-x|\le cx$ about $x>0$ this gives $|e^{-z^{-p}}|\le e^{-x^{-p}/2}$. Cauchy's estimate and the substitution $v=x^{-p}$ give
$$|\rho^{(n)}(x)|\le\frac{n!}{c^n}\,x^{-n}e^{-x^{-p}/2}\le\frac{n!}{c^n}\max_{v>0}v^{n(s-1)}e^{-v/2}=\frac{n!}{c^n}\Big(\frac{2n(s-1)}{e}\Big)^{n(s-1)}.$$
Since $(n/e)^n\le n!$, the right side is at most $C_0^n(n!)^s$ with $C_0=(2(s-1))^{s-1}/c$. The same bound shows that every derivative tends to $0$ at $x=0$, so $\rho$ is smooth and $\rho\in\mathcal G$ on every interval.

Put $b(\theta)=\rho(\theta-1)\,\rho(5-\theta)$ and $g(\theta)=\int_0^\theta b\,/\int_0^{2\pi}b$. Then $g$ is $0$ on $[0,1]$ and $1$ on $[5,2\pi]$, and $g\in\mathcal G$ by the product and integral bounds.

### 3.3 The symbol

The function $\theta$ lies in $\mathcal G$ on $[0,2\pi]$. By the product and exponential bounds so do $a$, $w_r$, $w_r^*$ and $c_r$. The values of $c_r$ form a compact subset of $(-1,1]$. The function $f$ is analytic near this set, including at $c=1$, because $f(\cos\phi)=\phi/\sin\phi$ is an analytic function of $\phi^2$ and hence of $\cos\phi$ near $\phi=0$. So $f(c_r)\in\mathcal G$, hence $X_r\in\mathcal G$ and $\hat\Theta\in\mathcal G$. Put $B=|\hat\Theta|_R<\infty$ for a suitable $R>0$.

### 3.4 Decay and block length

Since $\hat\Theta$ is smooth and periodic, integrating by parts $n$ times gives, for $z\ne0$,
$$\|t(z)\|\le\frac{\sup\|\hat\Theta^{(n)}\|}{|z|^n}\le B\,\frac{(n!)^s}{(R|z|)^n}.$$
Take $n=\lfloor(R|z|)^{1/s}/e\rfloor$. Then $(n!)^s\le n^{ns}$ and $n^s\le e^{-s}R|z|$, so the right side is at most $Be^{-sn}$. Hence for all $z$
$$\|t(z)\|\le Be^s\,e^{-2\mu|z|^{1/s}},\qquad\mu=\frac{sR^{1/s}}{2e}.$$
The weight $\nu(d)=e^{\mu d^{1/s}}$ is admissible, because $x\mapsto x^{1/s}$ is subadditive. It gives $K_\nu\le Be^s\sum_ze^{-\mu|z|^{1/s}}=:K<\infty$.

Now set $\ell=2\lceil(A\log N/\mu)^s\rceil$. If $2\ell\le L$, the block lemma applied to $\Theta$ gives $G=e^{i\Theta_A}W'H_{\rm cell}C_{\det}$ with $\|G-Q\|\le Ke^{2K}N^{-A}$. So $C'=Ke^{2K}$ depends on $s$ through $g$ and $R$ and not on $A$, while $C$ depends on $s$ and $A$. Here $\ell\ge2$, as W19 requires. If $2\ell>L$, which happens for finitely many $N$ only, take $G=Q$. It acts on the whole ring of fewer than $2\ell$ cells, which is not a proper arc. Otherwise blocks and windows have at most $2\ell-1=O((\log N)^s)$ cells, and the image of a vector on one cell lies in two adjacent blocks, at most $8(4\ell-2)$ sites.

Finally let $\Pi$ be the projection on $\mathcal I_N$, of rank $N$. Then $\|P_R-P_{S_M}\|_{\rm HS}\le2\|(G-Q)\Pi\|_{\rm HS}\le2\sqrt N\,\|G-Q\|$. The left side squared equals $2\sum_k\sin^2\theta_k$, and $1-F\le\sum_k\sin^2\theta_k$. $\square$

## 4. Proof of the lower bound

**Vacant orbitals cost fidelity.** Let $v_1,\dots,v_m$ be orthonormal in $R^\perp$ and $P=P_{S_M}$. Then
$$F=\prod_k(1-\sin^2\theta_k)\le\exp\Big(-\sum_k\sin^2\theta_k\Big),\qquad\sum_k\sin^2\theta_k=\mathrm{tr}\,P(1-P_R)\ge\sum_{i=1}^m\|Pv_i\|^2.$$

**Lemma.** If $u$ is a unit vector on the fine ring supported on an arc of length $\sigma\le N$, then $\|Pu\|^2\ge(8e)^{-2\sigma}$.

*Proof.* Translation is unitary on antiperiodic functions and commutes with $h_M$, so the arc may be taken to be $\{0,\dots,\sigma-1\}$. Put $p(\zeta)=\sum_{y<\sigma}u(y)\zeta^y$. Then $\langle\psi_\kappa,u\rangle=M^{-1/2}p(e^{-i\kappa})$. The occupied nodes $e^{-i\kappa}$ are $N$ consecutive points $\zeta_0,\dots,\zeta_{N-1}$ at angular spacing $2\pi/M$.

Let $t=\lfloor N/\sigma\rfloor\ge N/(2\sigma)$. The sets $x_j=\zeta_{b+jt}$, $0\le j<\sigma$, for $0\le b<t$ are disjoint. Within one set the half angle $\pi|j-k|t/(2N)$ is below $\pi/2$, so by concavity of the sine
$$|x_j-x_k|=2\sin\frac{\pi|j-k|t}{2N}\ge\frac{2|j-k|t}{N}\ge\frac{|j-k|}{\sigma}.$$
Lagrange interpolation on one set, with $|\zeta-x_k|\le2$ for $|\zeta|=1$, gives
$$\max_{|\zeta|=1}|p|\le\Lambda\max_j|p(x_j)|,\qquad\Lambda=\sum_{j<\sigma}\frac{(2\sigma)^{\sigma-1}}{j!\,(\sigma-1-j)!}=\frac{(4\sigma)^{\sigma-1}}{(\sigma-1)!}.$$
The mean of $|p|^2$ on the circle is $\|u\|^2=1$, so the left side is at least $1$. Thus each of the $t$ sets contributes at least $\Lambda^{-2}$ to $\sum_{a<N}|p(\zeta_a)|^2$. Therefore
$$\|Pu\|^2\ge\frac{t}{M\Lambda^2}\ge\frac{1}{4\sigma\Lambda^2}.$$
Finally $\Lambda\le(4e)^\sigma$ by $(\sigma-1)!\ge((\sigma-1)/e)^{\sigma-1}$, and $4\sigma\le4^\sigma$. $\square$

The two displays give part 2. For the corollary, the images of the vacant slots are orthonormal and orthogonal to $R$, so $m\ge N/2$. If $0<\delta\le F$ with $\delta<1$ and $\sigma_N\le N$, then $(8e)^{2\sigma_N}\ge N/(2\log(1/\delta))$. If $\sigma_N>N$ there is nothing to prove. $\square$

The range $\sigma\le N$ in the lemma cannot be enlarged (referee). The polynomial $\prod_a(\zeta-\zeta_a)$ has degree $N$, so its normalised coefficients give a unit vector $u$ on $N+1$ consecutive sites with $Pu=0$. Since $N+1<M$ this is a proper arc. So part 2 is false at $\sigma=N+1$, already for $R=S_M$ and $m=1$, where $F=1$ (second reader). Its bound there lies within $(8e)^{-2N-2}$ of one, so the failure costs nothing of substance.

## 5. Scope and open questions

- **One-particle banks only.** Nothing transfers to non-Gaussian circuits, to entangled details or to Bogoliubov maps that change the particle number.
- **Arcs.** The lower bound uses supports on consecutive sites with no tails. Supports on $\sigma$ scattered sites are not treated.
- **Exponent.** The bounds are $\log N$ and $(\log N)^s$ for every $s>1$. The constants in the upper bound depend on $s$ through $g$, and no limit $s\downarrow1$ is claimed. Whether $O(\log N)$ is attainable, for instance with a cutoff depending on $N$, is open.
- **Constants.** $8e$ is far from optimal.
- **No category.** This is free hopping. It says nothing about the cup vacuum, anyonic labels, a Hamiltonian or a limit theory.

## Diagnostics

These are sanity checks in floating point, not part of the proofs. The scripts are uncommitted scratch.

- The least eigenvalue of $P$ compressed to an arc, at $N=8,16,32$, stayed above the floor of the lemma for all tested $\sigma\le N$, by many orders of magnitude. At $N=32$, $\sigma=32$ it was $1.9\cdot10^{-30}$. At $\sigma=N+1$ it vanished to working precision.
- The node inequality held for all $N\le400$ divisible by four and all $\sigma\le N$.
- With the cutoff of 3.2 at $s=2$, the exact symbol carried the coarse data to the fine sea to $3\cdot10^{-15}$. The norms $\|t(z)\|$ were $6.4\cdot10^{-3}$, $9.8\cdot10^{-9}$ and $7.8\cdot10^{-15}$ at $z=4,64,256$.
