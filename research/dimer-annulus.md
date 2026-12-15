# Heat, rotation and descendants of a two-site insertion on the dimer ring

*15 December 2026. W39. Argument by GPT-6.3 Astra, written by Opus 5.5 and checked independently by Sonnet 5.5. See the [review](reviews/dimer-annulus.md).*

**Question.** On the penalised ring of [W31](dimer-spectrum.md) a fixed observable $Z$ on two adjacent sites acts on the exact Neveu–Schwarz ground state $\Omega_n$. What does $Z\Omega_n$ look like at low energy after heat and rotation, with which power of $n$, and is it the translation tower of a field of weights $(\frac18,\frac18)$?

**Answer in brief.** A fixed measurement on two neighbouring sites creates a specific sum of the two Ramond ground vectors and their translation descendants. Its amplitude at either lowest vector is of order $n^{-1/4}$. After this power is removed, a positive heat collar gives a norm limit of the excited vacuum vector. The proof writes each low periodic state as a shifted sea with two partitions, one for each Fermi point. An exact determinant factorisation gives their signed coefficients. The ladder relations then sum the series, including its angular dependence. This statement concerns the action of the probe on the vacuum. The dimension is selected by the Hamiltonian and its spin structures.

## 1. Setting and inputs

**Ring.** Take the setting and notation of W31 §1, with $n=4L$, $p=2L$, $\delta=\pi/n$, sites $y=0,\dots,n-1$, the slot map $\Theta$, the rotation $U$ with $U^n=1$, $K_n$ and the label map $T_n$. W31 writes $\lambda$ for a label and for the bend eigenvalue. Here a W31 label is written $\ell$ and $\lambda,\mu$ are partitions. Assume (N) and (A) of W31 and the strengthened transfer

- **(T$^+$)** (T) of W31 with $ng_n/\log n\to\infty$. So $\Lambda_n=\min\{n/7,ng_n/4\pi\}$ obeys $\Lambda_n/\log n\to\infty$. [W30](hopping-gap.md) gives $g_n$ constant and [W29](hopping-comparison.md) a loss by a fixed power of $\log n$, and both suffice. The bare condition $ng_n\to\infty$ does not, since the normalisation below grows like a power of $n$.

$\Omega_n=\Theta(\Omega^+_n\otimes\chi^+_p)$ is the ground vector of W31 item 3, with $\Omega^+_n$ the wedge in increasing momentum.

**Plane-wave sets.** Put $z_v=e^{2i\delta v}$ and $u_v(y)=n^{-1/2}z_v^{\,y}$. For a set $R$ of $p$ numbers in $(-\frac n2,\frac n2]$ let $|R\rangle$ be the wedge of the $u_r$, $r\in R$, in increasing order. Let $S=\{-L+\frac12,\dots,L-\frac12\}$, so $|S\rangle=\Omega^+_n$, and $R_\alpha=S+\alpha$ for $\alpha\in\mathbb Z+\frac12$, $|\alpha|<L$. Then $|R_{1/2}\rangle=\Omega^-_n$. The vectors $|R\rangle$ with $R\subset\mathbb Z$ form an orthonormal basis of $\Lambda^p\mathbb C^n$, and each $\Theta(|R\rangle\otimes\chi^-_p)$ is an eigenvector of $K_n$ and of $U^r$, $4\mid r$, by W31 item 1.

**Partitions.** A partition $\lambda$ has rows $\lambda_1\ge\lambda_2\ge\dots\ge0$, length $\ell(\lambda)$ and size $|\lambda|$. Its cells are $(i,a)$ with $1\le a\le\lambda_i$, and the content of $(i,a)$ is $a-i$. For $\ell(\lambda)+\ell(\mu)\le p$ let $R(\alpha,\lambda,\mu)$ be $R_\alpha$ with its $i$th largest element raised by $\lambda_i$ and its $k$th smallest lowered by $\mu_k$. For $r\ge\ell(\lambda)$ put $h_i=\lambda_i+r-i$ and
$$d_\lambda=\frac{\prod_{1\le i<j\le r}(h_i-h_j)}{\prod_{i\le r}h_i!},\qquad w_\alpha(\lambda)=d_\lambda\prod_{(i,a)\in\lambda}(\alpha+a-i),\qquad W(\alpha,\lambda,\mu)=w_\alpha(\lambda)\,w_{-\alpha}(\mu).$$
$W\ne0$, since $\alpha$ is a half-integer and contents are integers.

**The observable.** Let $\beta\in\mathrm{Hom}(1,B^2)$ be the unit cup and $Z\in\mathrm{End}(Y^{\otimes2})$ zero off $B\otimes B$ and equal to $[2\beta\beta^*-(1+d^{-2})1]/(1-d^{-2})$ there, acting on sites $0,1$. Write $\varphi_n=n_0n_1\Omega^+_n$, where $n_y$ is the occupation of site $y$.

**Inputs from [W38](dimer-probe.md).** (P1) uses items 1, 2 and 6, (P2) uses item 3 and (P3) uses items 4 and 5. The Cauchy matrix, moment difference and insertion ratio denoted there by $O,\tau,C$ are $M,\upsilon,\mathcal C$ here.

- **(P1)** $Z\Omega_n=\Theta(\varphi_n\otimes Z_{12}\chi^+_p)$, where $Z_{12}$ acts on the first two letters. With $u=\langle\eta_p,\zeta_p\rangle$, which is real with $|u|=d^{1-L}$, one has $\langle\chi^+_p,Z_{12}\chi^+_p\rangle=z_+=u/(1+u)$ and $\langle\chi^-_p,Z_{12}\chi^+_p\rangle=z_-=(1-u^2)^{-1/2}$.
- **(P2)** $\langle R|S\rangle=\det M$ with $M_{rs}=2z_r/(n(z_r-z_s))$, rows and columns in increasing order, and $\langle R|n_0n_1|S\rangle=\mathcal C(R)\langle R|S\rangle$ with
$$\mathcal C(R)=\tfrac14\big((1-\rho)^2+\rho|\upsilon|^2\big),\qquad\rho=\prod_{s\in S}z_s\Big/\prod_{r\in R}z_r,\qquad\upsilon=\sum_{s\in S}z_s-\sum_{r\in R}z_r .$$
- **(P3)** $\det M(R_{\pm1/2})=(-1)^Le^{\pm i\pi/4}D_n$ with $D_n>0$ and $\sqrt n\,D_n^2\to C_0=\sqrt\pi\exp\big(-\tfrac{1+\gamma_E}2-2\sum_{j\ge1}(jb_j-\tfrac1{4j})\big)$, $b_j=-\log(1-\frac1{4j^2})$, so $C_0=0.737390\ldots$

**Continuum side.** On $\mathcal H_-$ let $E^\pm=L^\pm_{-1}$ and $F^\pm=L^\pm_1$ be the operators of [W34](dimer-stress.md) §1, used only as definitions. In mode notation $E^+=\sum_j(j+\frac12)c^*_{+,j+1}c_{+,j}$, $F^+=\sum_j(j-\frac12)c^*_{+,j-1}c_{+,j}$, $E^-=\sum_j(-j+\frac12)c^*_{-,j-1}c_{-,j}$ and $F^-=\sum_j(-j-\frac12)c^*_{-,j+1}c_{-,j}$. $K$ and $P$ are the limit operators of W31.

## 2. Results

**Lemma 0 (chart).** For fixed $(\alpha,\lambda,\mu)$ and large $n$ there is a vector $\psi_{\alpha,\lambda,\mu}\in\mathcal H_-$, equal to $\pm$ a W31 label with a sign independent of $n$, such that $T_n\psi_{\alpha,\lambda,\mu}=\Theta(|R(\alpha,\lambda,\mu)\rangle\otimes\chi^-_p)$. These vectors are orthonormal and are exactly, up to sign, the Ramond labels with as many particles as holes. Moreover
$$K\psi_{\alpha,\lambda,\mu}=(\alpha^2+|\lambda|+|\mu|)\psi_{\alpha,\lambda,\mu},\qquad P\psi_{\alpha,\lambda,\mu}=(|\lambda|-|\mu|)\psi_{\alpha,\lambda,\mu}.$$
Write $\psi_\pm=\psi_{\pm1/2,\emptyset,\emptyset}$. Then $\psi_+$ is the label of $\Omega^-_n$, and $\psi_-=-c^*_{-,0}c_{+,0}\psi_+$.

**Lemma 1 (exact ratio).** Let $R=R(\alpha,\lambda,\mu)$, $\ell=\ell(\lambda)$, $\ell'=\ell(\mu)$, $\ell+\ell'\le p$. Then
$$\frac{\det M(R)}{\det M(R_\alpha)}=e^{i\delta(|\lambda|-|\mu|)}\,V_\delta(\lambda)V_\delta(\mu)X_\delta(\lambda,\mu)\prod_{(i,a)\in\lambda}\tan\delta(\alpha+a-i)\prod_{(k,a)\in\mu}\tan\delta(-\alpha+a-k),$$
$$V_\delta(\lambda)=\prod_{1\le i<j\le\ell}\frac{\sin\delta(h_i-h_j)}{\sin\delta(j-i)}\prod_{(i,a)\in\lambda}\frac{\cos\delta(a-i)}{\sin\delta(\ell-i+a)},\qquad X_\delta=\prod_{i\le\ell,\,k\le\ell'}\frac{\cos\delta(A+\lambda_i+\mu_k)\cos\delta A}{\cos\delta(A+\lambda_i)\cos\delta(A+\mu_k)},$$
with $h_i=\lambda_i+\ell-i$ and $A=1-i-k$. In particular
$$\det M(R_{\alpha+1})=i\prod_{v=-\alpha}^{\alpha}\tan\delta v\;\det M(R_\alpha)\quad(\alpha\ge\tfrac12),\qquad|\det M(R_{-\alpha})|=|\det M(R_\alpha)| .$$
If $E=\alpha^2+|\lambda|+|\mu|$ and $3\delta E\le1$, then the quotient
$$Q=\frac{\det M(R)}{e^{i\delta(|\lambda|-|\mu|)}W(\alpha,\lambda,\mu)\det M(R_\alpha)}$$
is a positive number with $|\log Q|\le450E^4/n^2$, and $|\det M(R_\alpha)|\le D_n(4|\alpha|/n)^{\alpha^2-1/4}$ when $4|\alpha|\le n$.

**Lemma 2 (ladder).**

1. $d_\lambda$ does not depend on $r\ge\ell(\lambda)$, $d_\emptyset=1$, $d_\lambda>0$ and $|\lambda|\,d_\lambda=\sum_id_{\lambda-e_i}$, summed over the rows $i$ for which $\lambda-e_i$ is a partition.
2. $E^+\psi_{\alpha,\lambda,\mu}=\sum_i(\alpha+\lambda_i+1-i)\,\psi_{\alpha,\lambda+e_i,\mu}$ over the rows with $\lambda+e_i$ a partition, and $F^+\psi_{\alpha,\lambda,\mu}=\sum_i(\alpha+\lambda_i-i)\,\psi_{\alpha,\lambda-e_i,\mu}$. The same holds for $E^-,F^-$ on $\mu$ with $-\alpha$ in place of $\alpha$. $E^+$ and $E^-$ commute.
3. $\displaystyle\frac{(E^+)^m(E^-)^k}{m!\,k!}\psi_{\alpha,\emptyset,\emptyset}=\sum_{|\lambda|=m,\,|\mu|=k}W(\alpha,\lambda,\mu)\,\psi_{\alpha,\lambda,\mu}$.
4. $[F^+,E^+]\psi_{\alpha,\lambda,\mu}=(\alpha^2+2|\lambda|)\psi_{\alpha,\lambda,\mu}$, $F^+\psi_{\alpha,\emptyset,\mu}=0$, and
$$\sum_{|\lambda|=m}w_\alpha(\lambda)^2=\frac{(\alpha^2)_m}{m!},\qquad\sum_\lambda w_\alpha(\lambda)^2x^{|\lambda|}=(1-x)^{-\alpha^2}\quad(|x|<1).$$

**The limit vector.** Put $c_\pm=\frac14\sqrt{C_0}\,e^{\pm3\pi i/4}$ and, for $b>0$,
$$\Psi_b=\sum_\pm c_\pm\,e^{-bK}e^{E^++E^-}\psi_\pm=\sum_\pm c_\pm e^{-b/4}\sum_{\lambda,\mu}W(\pm\tfrac12,\lambda,\mu)\,e^{-b(|\lambda|+|\mu|)}\psi_{\pm1/2,\lambda,\mu}.$$
By Lemma 2 the series converges in norm, with $\|\Psi_b\|^2=\frac{C_0}8e^{-b/2}(1-e^{-2b})^{-1/2}$. Here $e^{E^++E^-}$ is the formal series of item 3, and only the collared vector is claimed to exist.

**Theorem (W39).** Assume (N), (A), (T$^+$) and (P1) to (P3). Write $a_n(R)=\langle\Theta(|R\rangle\otimes\chi^-_p),Z\Omega_n\rangle$.

1. *Low levels.* Fix $B>0$. For large $n$ every $R\subset\mathbb Z$ with $|R|=p$ and $K_n$-eigenvalue $E_n(R)\le B\log n$ equals $R(\alpha,\lambda,\mu)$ for exactly one triple, and $\alpha^2+|\lambda|+|\mu|\le1.3B\log n+\frac14$. Its label is $\psi_{\alpha,\lambda,\mu}$, so $E_n(R)$ and its rotation phases are those of W31 item 2 with $E=\alpha^2+|\lambda|+|\mu|$ and $P=|\lambda|-|\mu|$.
2. *Amplitudes.* $a_n(R)=z_-\mathcal C(R)\det M(R)$. A W31 label of the Neveu–Schwarz band has amplitude $z_+\langle w_\ell,\varphi_n\rangle$, and labels with $p(\ell)\ne p$ have amplitude $0$. For each fixed triple
$$n^{1/4}(-1)^La_n(R(\alpha,\lambda,\mu))\to\begin{cases}c_\pm W(\pm\frac12,\lambda,\mu)&\alpha=\pm\frac12,\\0&|\alpha|\ge\frac32,\end{cases}\qquad n^{\alpha^2}|a_n(R(\alpha,\lambda,\mu))|\to|\alpha^2-\tfrac12|\sqrt{C_0}\,\Pi(\alpha)|W(\alpha,\lambda,\mu)|,$$
with $\Pi(\alpha)=\prod_{\beta=1/2}^{|\alpha|-1}\prod_{v=-\beta}^{\beta}\pi|v|$. Uniformly on $E=\alpha^2+|\lambda|+|\mu|\le B\log n$ and for large $n$,
$$\sqrt n\,|a_n(R(\alpha,\lambda,\mu))|^2\le150\,C_0(1+\alpha^2)^2q_n(\alpha)\,W(\alpha,\lambda,\mu)^2,\qquad q_n(\pm\tfrac12)=1,\quad q_n(\alpha)=\Big(\frac{4|\alpha|}n\Big)^{2\alpha^2-1/2}.$$
3. *Vector limit.* For every $b>0$
$$\big\|n^{1/4}(-1)^Le^{-bK_n}Z\Omega_n-T_n\Psi_b\big\|\to0 .$$
4. *Heat and rotation.* For $b>0$
$$\sup_{r\in4\mathbb Z}\Big|\sqrt n\,\langle Z\Omega_n,e^{-bK_n}U^rZ\Omega_n\rangle-\frac{C_0}8e^{-b/4}\big|1-e^{-b+2\pi ir/n}\big|^{-1/2}\Big|\to0 .$$
So if $4\mid r_n$ and $2\pi r_n/n\to\phi$ the amplitude tends to $\frac{C_0}8e^{-b/4}|1-e^{-b+i\phi}|^{-1/2}$. Items 3 and 4 hold uniformly for $b$ in compact subsets of $(0,\infty)$.
5. *Spin zero.* With $\Pi_n=\frac4n\sum_{k=0}^{n/4-1}U^{4k}$,
$$\sqrt n\,\langle Z\Omega_n,e^{-bK_n}\Pi_nZ\Omega_n\rangle\to\frac{C_0}8\sum_{m\ge0}\Big(\frac{(1/4)_m}{m!}\Big)^2e^{-b(\frac14+2m)}=\frac{C_0}8F(b),$$
where $F$ is the target of [A5](annulus-fields.md) with $h=\bar h=\frac18$, $\Delta=\frac14$, $s=0$. So A5.1 to A5.3 hold for the spectral measure of $K_n$ in $n^{1/4}\Pi_nZ\Omega_n$, with $A=C_0/8$. This uses site count $n$. With the cell count $N=n/4$ and the normalisation $N^{1/4}$, the amplitude in A5 is $C_0/16$.

**Remark (direct limit).** Suppose [W32](dimer-tower.md) item 4 holds, with $\tilde T_n=\lambda_nT_n$, $|\lambda_n|=1$, along its doubling sequence. There $8\mid n_0$, so $L$ is even and $(-1)^L=1$. Then $\|n^{1/4}\lambda_nJ_ne^{-bK_n}Z\Omega_n-W\Psi_b\|\le\|x_n-T_n\Psi_b\|+\|(J_n\tilde T_n-W)\Psi_b\|\to0$, with $x_n$ as in the proof of item 3. Only $\|J_n\|\le1$ and strong convergence are used.

## 3. Proofs

**Lemma 0.** For fixed data and large $n$ the set $R(\alpha,\lambda,\mu)$ differs from $R_{1/2}$ only in modes within $|\alpha|+|\lambda|+|\mu|$ of $\pm L$, all stable. A W31 word is a product of $a^\#(u_v)$ applied to $\Omega^-_n=|R_{1/2}\rangle$, and $a^\#(u_v)$ maps an increasing wedge $|X\rangle$ to $(-1)^{\#\{x\in X\colon x<v\}}|X\triangle\{v\}\rangle$. Near $-L$ this count sees only elements within a fixed distance of $-L$. Near $+L$ it is $|X|$ minus a count of the same kind, and $|X|-p$ is fixed while $p$ is even. So the sign is independent of $n$. Labels at $p$ particles are the subsets of $\mathbb Z$ of size $p$ that differ from $R_{1/2}$ in finitely many stable modes, and the counting argument in the proof of item 1 writes each as exactly one $R(\alpha,\lambda,\mu)$. That argument uses only this finiteness. For energy and momentum, $R_\alpha$ with $\alpha=\frac12+N$ moves $N$ particles from $-L+1,\dots,-L+N$ to $L+1,\dots,L+N$, at cost $2\cdot\frac{N(N+1)}2$ above $\frac14$, which is $\alpha^2$, and with $P=0$. Negative $\alpha$ is the mirror case. A unit move of a right particle from $j$ to an empty $j+1$ adds exactly $1$ to $\sum|j|$ over flips and to $P$, whether it fills a vacant mode or closes a hole, and a left move outward adds $1$ to the energy and $-1$ to $P$. The last claim is $a^*(u_{-L})a(u_L)|R_{1/2}\rangle=(-1)^{p-1}|R_{-1/2}\rangle$. $\square$

**Lemma 1.** Cauchy's determinant, $z_a-z_b=2ie^{i\delta(a+b)}\sin\delta(a-b)$ and $\prod_rz_r=e^{2i\delta\sum r}$ give
$$\det M(R)=(in)^{-p}e^{i\delta(\sum R-\sum S)}\frac{\prod_{i<j}\sin\delta(r_j-r_i)\prod_{i<j}\sin\delta(s_i-s_j)}{\prod_{r\in R,s\in S}\sin\delta(r-s)}.\tag{$*$}$$
The phase ratio is $e^{i\delta(|\lambda|-|\mu|)}$. In the Vandermonde, a moved top particle $i$ and an unmoved one at original distance $t$ give $\prod_t\sin\delta(t+\lambda_i)/\sin\delta t$ with $t$ running from $\ell+1-i$ to $p-i$. This telescopes to $\prod_{a\le\lambda_i}\sin\delta(p-i+a)/\sin\delta(\ell-i+a)$, and $\sin\delta(p-i+a)=\cos\delta(a-i)$ because $p\delta=\frac\pi2$. Pairs of top particles give $\sin\delta(h_i-h_j)/\sin\delta(j-i)$. The bottom is the mirror image. A top–bottom pair at original distance $D=p+1-i-k$ was counted with one partner unmoved on each side, and $X_\delta$ is the correction, written with $\sin\delta(D+x)=\cos\delta(A+x)$. In the Cauchy denominator each particle enters alone. One unit step of an element $y$ of $R$ upwards multiplies $\prod_{s}\sin\delta(y-s)$ by the inverse of a telescoping product, and gives the factor $\sin\delta(y-s_p)/\sin\delta(y+1-s_1)=\tan\delta(\alpha+a-i)$ for the step that creates the cell $(i,a)$. Downward steps give $\tan\delta(-\alpha+a-k)$.

For the shift take $\lambda=(1^p)$, $\mu=\emptyset$. The Vandermonde is unchanged and the product $\prod_{v=\alpha+1-p}^{\alpha}\tan\delta v$ remains, with phase $e^{i\delta p}=i$. The involution $v\mapsto-p-v$ has no fixed half-integer and $\tan\delta v\tan\delta(-p-v)=1$, which leaves $v\in[-\alpha,\alpha]$ for $\alpha\ge\frac12$. Reflection $v\mapsto-v$ preserves $S$, maps $R_\alpha$ to $R_{-\alpha}$ and changes the right side of $(*)$ only in sign and phase.

For the estimate write each factor as its leading term in $\delta$ times a positive correction, $\mathrm{sinc}\,x$, $\tan x/x$ or $\cos x$. The leading terms give $W$ since $\prod_{i<j\le\ell}(j-i)=\prod_i(\ell-i)!$ and $\prod_{a\le\lambda_i}(\ell-i+a)=h_i!/(\ell-i)!$, and the powers of $\delta$ cancel. Every argument is at most $3\delta E\le1$ in modulus, because $h_1\le2E$, $|\alpha|+|a-i|\le E+\frac12$ and $|A|+\lambda_i+\mu_k\le2E$. For $|x|\le1$ the three correction factors have logarithms at most $x^2$. There are at most $5E^2$ of them, since $\ell+\ell'\le|\lambda|+|\mu|$. So the logarithm is at most $45\delta^2E^4\le450E^4/n^2$. Finally $|\tan x|\le\frac4\pi|x|$ for $|x|\le\frac\pi4$, and the shift formula has $\sum_{\beta<|\alpha|}(2\beta+1)=\alpha^2-\frac14$ factors with $|v|<|\alpha|$, which gives the last bound with (P3). $\square$

**Lemma 2.** *Item 1.* Raising $r$ by one multiplies numerator and denominator by $\prod_i(h_i+1)$, and $d_\emptyset=1$ is the superfactorial identity. Let $Q(z)=\prod_{i\le r}(z-h_i)$ with distinct $h_i\ge0$, and $f(z)=zQ(z-1)/Q(z)$. Its residue at $h_i$ is
$$h_i\frac{Q(h_i-1)}{Q'(h_i)}=-h_i\prod_{j\ne i}\frac{h_i-1-h_j}{h_i-h_j}=-\frac{d_{\lambda-e_i}}{d_\lambda},$$
which vanishes when $h_i=0$ or $h_i-1=h_{i+1}$, that is, when $\lambda-e_i$ is not a partition. At infinity $Q(z-1)/Q(z)=\prod_i(1-\frac1{z-h_i})=1-\frac rz+\frac{\binom r2-\sum h_i}{z^2}+O(z^{-3})$, so the coefficient of $z^{-1}$ in $f$ is $\binom r2-\sum_ih_i=-|\lambda|$. The residues sum to it. $\square$

*Item 2.* The $i$th right particle of $\psi_{\alpha,\lambda,\mu}$ sits at deviation $j=\alpha+\frac12-i+\lambda_i$, and $E^+$ moves it to $j+1$ with weight $j+\frac12$ when $j+1$ is empty, that is, when $\lambda+e_i$ is a partition. By Lemma 0 and the intertwining of the orbital maps $\tau_n^\sigma$ with the stable CAR modes (W34 §1), $T_n$ of the image is $\Theta(|R'\rangle\otimes\chi^-_p)$ with $R'$ the moved set, and $a^*(u_{v+1})a(u_v)|R\rangle=|R'\rangle$ with no sign when $v+1\notin R$. So the image is $\psi_{\alpha,\lambda+e_i,\mu}$. $F^+$ is the same with weight $j-\frac12$ downwards, and on the left $E^-$ moves particle $k$ outwards with weight $-j+\frac12=-\alpha+\mu_k+1-k$. The two branches use disjoint modes, so $E^+E^-=E^-E^+$.

*Item 3.* Induction on $m$ and $k$. The coefficient of $\psi_{\alpha,\lambda,\mu}$ in $E^+\sum_{|\lambda'|=m-1}w_\alpha(\lambda')\psi_{\alpha,\lambda',\mu}$ is $\prod_{c\in\lambda}(\alpha+c)\sum_id_{\lambda-e_i}=m\,w_\alpha(\lambda)$ by item 1, because the moved particle creates exactly the removed cell.

*Item 4.* Write $X$ for the right occupied deviations $x_i=\alpha+\frac12-i+\lambda_i$, $i\ge1$. In $[F^+,E^+]$ the two orders of moving particle $i$ up and particle $k\ne i$ down are both defined exactly when $x_i+1$ and $x_k-1$ are vacant and different, and carry the same weight, so they cancel. The diagonal is
$$\sum_{x\in X,\,x+1\notin X}(x+\tfrac12)^2-\sum_{x\in X,\,x-1\notin X}(x-\tfrac12)^2 .$$
Since $(x+\frac12)^2-(x-\frac12)^2=2x$, a finite run of $X$ contributes twice its sum, and the infinite run below $x_{\ell+1}=\alpha-\frac12-\ell$ contributes $(\alpha-\ell)^2$. The finite runs are exactly $x_1,\dots,x_\ell$, because $x_\ell-x_{\ell+1}=1+\lambda_\ell\ge2$. The total is $(\alpha-\ell)^2+2\sum_{i\le\ell}(\alpha+\frac12-i+\lambda_i)=\alpha^2+2|\lambda|$. Item 2 gives $F^+\psi_{\alpha,\emptyset,\mu}=0$ and shows that $F^+$ and $E^+$ are mutually adjoint on finite combinations. Put $v_m=(E^+)^m\psi_{\alpha,\emptyset,\emptyset}/m!$. Induction gives $F^+v_{m+1}=(\alpha^2+m)v_m$, since $(\alpha^2+m-1)m+\alpha^2+2m=(m+1)(\alpha^2+m)$. Then $(m+1)\|v_{m+1}\|^2=\langle v_m,F^+v_{m+1}\rangle=(\alpha^2+m)\|v_m\|^2$, and item 3 with orthonormality gives the sum. The generating function is the binomial series. $\square$

The norm of $\Psi_b$ follows from item 4 with $\alpha^2=\frac14$, $|c_\pm|^2=C_0/16$ and $x=e^{-2b}$ on each branch.

**Item 1.** By (T$^+$) and W31 item 4, $\Lambda_n>B\log n$ for large $n$. An eigenvector with eigenvalue below $\Lambda_n$ lies in the reducing subspace $\mathrm{ran}\,T_n$. It is one of the orthonormal words that span it, so it is a stable label with $\sum|j|\le E_n/0.78$ by W31 item 2. So $R$ agrees with $R_{1/2}$ outside two windows of width $1.3B\log n$ at $\pm L$. Put $\alpha=\frac12+\#(R\cap[1,\frac n2])-L$. List the elements of $R\cap[1,\frac n2]$ downwards as $x_1>x_2>\dots$ and put $\lambda_i=x_i-(L+\alpha+\frac12-i)$. Then $\lambda_i-\lambda_{i+1}=x_i-x_{i+1}-1\ge0$, and $\lambda_i=0$ along the untouched middle, which is a run of consecutive integers ending at $1$. The elements of $R\cap(-\frac n2,0]$ give $\mu$ in the same way. This inverts the construction of $R(\alpha,\lambda,\mu)$, and the middle run separates the two partitions, so the triple is unique. Lemma 0 gives the rest. $\square$

**Item 2.** By (P1), $Z\Omega_n=z_+\Theta(\varphi_n\otimes\chi^+_p)+z_-\Theta(\varphi_n\otimes\chi^-_p)+\Theta(\varphi_n\otimes\xi)$ with $\xi\perp\chi^\pm_p$, and $\Theta$ preserves $p$. So $a_n(R)=z_-\langle R|\varphi_n\rangle$, and (P2) gives the formula. For the limits, $z_-\to1$. By (P2), $\rho(R_\alpha)=e^{-i\pi\alpha}$ and $\upsilon(R_\alpha)=(1-e^{2i\delta\alpha})\csc\delta$, so $\mathcal C(R_\alpha)\to\frac14\big((1-e^{-i\pi\alpha})^2+4\alpha^2e^{-i\pi\alpha}\big)=e^{-i\pi\alpha}(\alpha^2-\frac12)$, since $e^{-2i\pi\alpha}=-1$. This is $\pm\frac i4$ at $\alpha=\pm\frac12$ and never $0$. Moving $R_\alpha$ to $R$ multiplies $\rho$ by $e^{-2i\delta(|\lambda|-|\mu|)}$ and changes $\upsilon$ by at most $2\delta E$, while $|\upsilon(R_\alpha)|\le3|\alpha|$. Hence
$$|\mathcal C(R)|\le3(1+\alpha^2),\qquad|\mathcal C(R)-\mathcal C(R_\alpha)|\le12(1+\alpha^2)\,\delta E .$$
With Lemma 1 and (P3) this gives $n^{1/4}(-1)^La_n\to\frac{\pm i}4e^{\pm i\pi/4}\sqrt{C_0}\,W=c_\pm W$ at $\alpha=\pm\frac12$. For general $\alpha\ge\frac12$, $n^{\alpha^2-1/4}\prod|\tan\delta v|\to\Pi(\alpha)$, and reflection covers $\alpha<0$. The uniform bound multiplies $|z_-|^2\le2$, $|\mathcal C|^2\le9(1+\alpha^2)^2$, $e^{900E^4/n^2}\le2$, $\sqrt nD_n^2\le2C_0$ and the last bound of Lemma 1. $\square$

**Item 3.** Write $x_n=n^{1/4}(-1)^Le^{-bK_n}Z\Omega_n$ and split $Z\Omega_n$ as in item 2. The third term lies in $D_n^\perp\subset(\mathrm{ran}\,T_n)^\perp$, where $K_n\ge\Lambda_n$, so it contributes at most $n^{1/4}e^{-b\Lambda_n}\|Z\|\to0$ by (T$^+$). The first contributes at most $n^{1/4}|z_+|\le2n^{1/4}d^{1-L}\to0$. Expand $\Theta(\varphi_n\otimes\chi^-_p)=\sum_R\langle R|\varphi_n\rangle\Theta(|R\rangle\otimes\chi^-_p)$ in $K_n$-eigenvectors. For $0<b_0\le b\le b_1$ take $B=1/b_0$. The terms with $E_n(R)>B\log n$ contribute at most $|z_-|n^{1/4-bB}\to0$. By item 1 the others are indexed by triples in a set $\mathcal W_n$, and every triple with $E\le B\log n-1$ lies in $\mathcal W_n$ for large $n$, since $E_n\le E+\frac1{4n^2}$ by W31 item 2. Put $f_n=n^{1/4}(-1)^La_ne^{-bE_n}$ on $\mathcal W_n$ and $f=c_\pm We^{-bE}$ at $\alpha=\pm\frac12$, $f=0$ otherwise. Orthonormality of the $T_n\psi$ on stable triples gives
$$\Big\|\sum_{\mathcal W_n}f_nT_n\psi-T_n\Psi_b\Big\|^2\le\sum_{\mathcal W_n}|f_n-f|^2+\sum_{\notin\mathcal W_n}|f|^2 .$$
The second sum is a tail of a convergent series. In the first, $f_n\to f$ pointwise by item 2 and $E_n\to E$. For domination use $E_n\ge0.78(E-\frac14)$ from W31 item 2, put $y=e^{-1.56b}$ and choose $n$ so large that $4|\alpha|/n\le\kappa=\frac{1-y}2$ on $\mathcal W_n$. Then item 2 gives
$$|f_n|^2\le g=150\,C_0\,y^{-1/4}(1+\alpha^2)^2\kappa_\alpha\,W^2y^{\alpha^2+|\lambda|+|\mu|},\qquad\kappa_{\pm1/2}=1,\ \kappa_\alpha=\kappa^{2\alpha^2-1/2},$$
and Lemma 2 item 4 sums $g$ over $\lambda,\mu$ to at most $150C_0y^{-1/4}\kappa^{-1/2}(1+\alpha^2)^2(\kappa/(1-y))^{2\alpha^2}$, summable over $\alpha$ since $\kappa/(1-y)=\frac12$. Also $|f|^2\le g$. Dominated convergence on the countable index set ends the proof. Uniformity in $b\in[b_0,b_1]$ holds because $g$ may be taken at $b_0$ and $|e^{-bE_n}-e^{-bE}|\le b_1|E_n-E|$. $\square$

**Item 4.** $e^{-bK_n/2}$ is self-adjoint and commutes with $U$, so the amplitude is $\langle x_n,U^rx_n\rangle$ with $x_n$ of item 3 at $b/2$, and the phase $(-1)^L$ cancels. Put $y=\Psi_{b/2}$. Then $|\langle x_n,U^rx_n\rangle-\langle T_ny,U^rT_ny\rangle|\le\|x_n-T_ny\|(\|x_n\|+\|y\|)$ for every $r$. By W31 item 2 and Lemma 0, $\langle T_ny,U^rT_ny\rangle=\sum|y_\psi|^2e^{-i\frac{2\pi r}n(|\lambda|-|\mu|)}$ over stable triples. The same sum over all triples equals, for any angle $\theta$,
$$\sum_\pm|c_\pm|^2e^{-b/4}\sum_{\lambda,\mu}W^2e^{-b(|\lambda|+|\mu|)}e^{-i\theta(|\lambda|-|\mu|)}=\frac{C_0}8e^{-b/4}(1-e^{-b-i\theta})^{-1/4}(1-e^{-b+i\theta})^{-1/4}$$
by Lemma 2 item 4, and the unstable triples carry weight at most a tail independent of $\theta$. $\square$

**Item 5.** $U^n=1$, so $\Pi_n$ averages item 4 over $\theta=8\pi k/n$. Uniform convergence and the continuity of the target turn the average into $\frac1{2\pi}\int_0^{2\pi}$ of the target. Expanding both factors in powers of $e^{-b\mp i\theta}$ with coefficients $(1/4)_m/m!$ keeps the diagonal $m=m'$, which is the series of A5 §1 with $c_m=a_m(\frac18)^2$. A5.1 to A5.3 use only the moments $M_n(b+jt_0)$ of a positive measure, and $\Pi_n$ commutes with $K_n$. $\square$

## 4. Scope and what is not claimed

- **Conditional.** Everything rests on (N), (A) and (T$^+$) through W31, that is, on W27, W28 and W29 or W30. The fixed positive penalty of W31 meets the stronger rate by W30. The three remaining inputs are the identities of W38. The theorem uses (P2) only through $\det M$ and the formula for $\mathcal C$, and (P3) only at $\alpha=\pm\frac12$.
- **Free fermion.** On the dimer bands the ring is free hopping, and the result is the overlap of a Neveu–Schwarz sea with Ramond seas. The weights $(\frac18,\frac18)$, the exponent $\frac14$ and the tower are those of the Ramond ground states of the Dirac fermion. The category enters only through $z_+\to0$ and $z_-\to1$, which need $d>1$. No exponent is determined by the category and nothing here is new as conformal field theory.
- **Highest weights.** With [W34](dimer-stress.md) item 3, the two vectors $\psi_\pm$ have Virasoro weights $(1/8,1/8)$. Each branch of either reference occupies an initial segment in its energy-oriented momentum order. A positive mode tries to move a particle to a lower mode that is already occupied. Hence all positive modes annihilate these vectors. Only the three global generators are needed for the descendant sum.
- **Scope of the vector statement.** Item 3 identifies one collared vector, the limit of $Z\Omega_n$, as the translation tower of a combination of the two Ramond ground vectors. It says nothing about $Z$ on excited vectors, about an operator limit of unsmeared $Z$, about locality of a limiting field, or about any $n$-point function with $n>2$.
- **Normalisation.** The collar is necessary. At $b=0$ the vector $n^{1/4}Z\Omega_n$ has norm of order $n^{1/4}$ and no limit. Item 3 needs $\Lambda_n/\log n\to\infty$. A gap with only $ng_n\to\infty$ would not control the complement against $n^{1/4}$.
- **Phases.** $(-1)^L$ is the sign that the increasing charts of $\Omega^+_n$ and of the Ramond labels give to $\det M(R_{\pm1/2})$. Another phase for $\Omega_n$ or $\chi^\pm_p$ multiplies both $c_\pm$ by one common factor, and another sign for a label changes only that coefficient. The relative phase $c_-/c_+=i$ and the sign of $\psi_-$ are tied to the increasing chart of Lemma 0.
- **Rotations.** Only $4\mid r$. Spin projections other than $0$ follow the same way and are not stated.
- **Not covered.** The cubic half-$E_8$ Temperley–Lieb cup chain, other punctures, $n$ not divisible by $4$, and a uniqueness or sector statement. $Z$ is supported on exactly two sites, and no other observable is treated.

## 5. Diagnostics

Not evidence for the proofs. Scripts were kept in session scratch and not committed.

- *Lemma 1.* The exact ratio, with signs and phases, agreed with numerical determinants to $10^{-12}$ relative error for seven cases with $L\le16$, including $\alpha=-\frac52,\frac32$, mixed $\lambda,\mu$ and the full shift, where it returned $i$.
- *(P2) and (P3).* $\mathcal C$ agreed with inclusion–exclusion over $n_0n_1$ for random $R$ at $n=16,24$, to $10^{-10}$. The phase of $\det M(R_{\pm1/2})$ was $(-1)^Le^{\pm i\pi/4}$ for $L=4,\dots,8,20,21$. $\sqrt nD_n^2$ was $0.736801$, $0.737243$, $0.737354$ at $n=16,32,64$ and $0.737391$ at $n=4096$ from the product formula, against $C_0=0.7373907$. $\mathcal C(R_{\pm1/2})=\pm0.249991i$ at $n=256$.
- *Lemma 2.* In exact rational arithmetic the recursion of item 1 held for all $|\lambda|\le10$, and $\sum_{|\lambda|=m}w_\alpha(\lambda)^2=(\alpha^2)_m/m!$ held for $m\le10$ and $\alpha\in\{\pm\frac12,\frac32,-\frac52,\frac73\}$.
- *Item 2.* $n^{1/4}(-1)^La_n/z_-$ at $n=2048$ was $-0.15180\pm0.15180i$ for $\psi_\pm$ and $-0.00957+0.00963i$ for $(\frac12,(2,1),(1))$, against $c_\pm$ and $c_+W=-0.00949+0.00949i$. The error decreased like $n^{-1}$ from $n=64$, as the bound on $\mathcal C$ predicts. At $\alpha=\frac32$, $n^{9/4}|a_n|=3.71$ at $n=256$ against $\frac74\sqrt{C_0}\frac{\pi^2}4=3.708$.
- *Item 4.* The full periodic-band sum, computed by determinants at $z_-=1$, gave $0.14001$, $0.13190$, $0.13021$ at $n=64,128,256$ for $b=\frac12$, $\phi=0$, against $0.12968$, and $0.07517$ at $n=256$, $\phi=\frac\pi2$, against $0.07522$. At $b=1$, $n=128$ it gave $0.09062$ and $0.06131$ for $\phi=0,\pi$ against $0.09029$ and $0.06138$. Larger $n$ lost floating-point precision and was not used.
- *Not tested.* (A), (T$^+$), the categorical part of (P1), and the complement bound.

## 6. Dependencies and references

[W31](dimer-spectrum.md) §1, items 1 to 4 and 7, with its inputs (N), (A) and (T). W38 for (P1) to (P3). [W34](dimer-stress.md) §1 for the definition of $L^\pm_{\pm1}$ and for the orbital intertwining by $\tau_n^\sigma$ on stable modes. No relation of W34 item 3 is used, and Lemma 2 item 4 rederives the one needed. [A5](annulus-fields.md) §1 and A5.1 to A5.3 for item 5. [W29](hopping-comparison.md) and [W30](hopping-gap.md) for (T$^+$). [W32](dimer-tower.md) item 4 for the remark only. Cauchy's determinant, the binomial series and the residue theorem for rational functions are standard and are used in the form stated. Lemma 2 item 1 is the Frobenius formula for $f^\lambda/|\lambda|!$, proved here, and no symmetric-function identity is cited.
