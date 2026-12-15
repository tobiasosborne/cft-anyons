# A two-site dimer probe and its Ramond overlaps

*15 December 2026. W38. Argument by GPT-6.3 Astra, written by Opus 5.5 and checked independently by Sonnet 5.5. The [review](reviews/dimer-probe.md) includes the correction from the word norm to the physical norm.*

**Question.** On the penalised ring of [W31](dimer-spectrum.md), take a fixed self-adjoint observable $Z$ on the two sites $0,1$ that reads the dimer pattern. What does $Z$ do to the Neveu–Schwarz ground state, exactly at each $n=4L$, and how large are its overlaps with the two lowest Ramond states?

**Answer in brief.** Both sites occupied, $Z$ acts on the word part through labels $1,2$ only and swaps the two dimer bands with coefficient $(1-u^2)^{-1/2}$, where $u=\langle\eta,\zeta\rangle=O(d^{1-L})$. The same-band part is $O(d^{1-L})$ and the part orthogonal to the dimer plane has word norm tending to $\sqrt{2/(d^2-1)}$. Its physical norm includes the probability amplitude for the two sites to be occupied. On the orbital side the overlap of the NS sea $S$ with an integer level set $R$ and the insertion $n_0n_1$ are both closed forms. A Cauchy determinant gives $\langle R|S\rangle$ with its phase, and a two-pole interpolation gives the ratio $\langle R|n_0n_1|S\rangle/\langle R|S\rangle=\frac14[(1-\rho)^2+\rho|\tau|^2]$ exactly. For the two lowest Ramond words this yields
$$n^{1/4}\,(-1)^L\,\big\langle\Theta(R_{\pm1/2}\otimes\chi^-),Z\Omega_n\big\rangle\longrightarrow\frac{\sqrt{C_0}}4\,e^{\pm3\pi i/4},\qquad C_0=\sqrt\pi\,e^{-(1+\gamma)/2-2\Sigma}=0.737390\ldots,$$
with $\Sigma=\sum_{j\ge1}(jb_j-\frac1{4j})$ and $b_j=-\log(1-\frac1{4j^2})$. The ratio of the two overlaps is exactly $i$ at every $n$. The sign $(-1)^L$ is a common phase and does not converge.

## 1. Setting

Notation is that of [W31](dimer-spectrum.md) §1 with $n=4L\ge16$, $p=n/2=2L$ and $h=L$. Write $\beta$ for the unit cup, $P=\beta\beta^*\in\mathrm{End}(B^2)$, $e=d^{-2}$, $\eta=\beta^{h}$, $\zeta=C\eta$ and $\chi^\pm=(\eta\pm\zeta)/\lVert\eta\pm\zeta\rVert$ in $M_p$. By [W27](dimer-local.md) item 1 and its signs, $u=\langle\eta,\zeta\rangle=\nu^hd^{1-h}$ is real with $\nu\in\{\pm1\}$. For $1\le i<p$ write $X^{[i]}$ for $X\in\mathrm{End}(B^2)$ acting on the letters $i,i+1$.

**The probe.** Let $Z\in\mathrm{End}(Y^{\otimes2})$ vanish on $1\otimes1$, $1\otimes B$ and $B\otimes1$, and equal
$$Z_{BB}=\frac{2P-(1+e)\,1}{1-e}$$
on $B\otimes B$. It is self-adjoint with eigenvalue $1$ on $P$, $-\frac{1+e}{1-e}$ on $1-P$, and $\lVert Z\rVert=\frac{d^2+1}{d^2-1}$. It acts on $K_{1,n}$ as $Z\otimes1$ at sites $0,1$.

**Orbitals.** Put $z_v=e^{2\pi iv/n}$ and $|V\rangle=u_{\kappa_1}\wedge\dots\wedge u_{\kappa_p}$ with $\kappa_k=2\pi v_k/n$ for $V=\{v_1<\dots<v_p\}$, always in increasing order. Let $S=\{-L+\frac12,\dots,L-\frac12\}$, so $|S\rangle=\Omega_n^+$. For half-integer $\alpha$ with $|\alpha|\le L-\frac12$ let $R_\alpha=S+\alpha\subset(-\frac n2,\frac n2]$. Then $|R_{1/2}\rangle=\Omega_n^-$, and $R_{-1/2}$ is $\Omega_n^-$ with the zero mode $(+,0)$ emptied and $(-,0)$ filled. For $R\subset\mathbb Z$ and $S'\subset\mathbb Z+\frac12$ of equal size put
$$\rho=\frac{\prod_{s\in S'}z_s}{\prod_{r\in R}z_r},\qquad\tau=\sum_{s\in S'}z_s-\sum_{r\in R}z_r,\qquad D(R)=|\langle R|S\rangle| .$$

**States.** $\Omega_n=T_ne_{(+,\emptyset)}=\Theta(\Omega_n^+\otimes\chi^+)$ is the NS ground state of W31 item 3. Put $\Psi_\alpha=\Theta(|R_\alpha\rangle\otimes\chi^-)$, an R-band vector in the block $p=n/2$.

## 2. Results

**W38.** Let $n=4L\ge16$.

1. *Two-site formula.* For every $p\ge2$, $\Phi\in\Lambda^p\mathbb C^n$ and $m\in M_p$,
$$Z\,\Theta(\Phi\otimes m)=\Theta\big(n_0n_1\Phi\otimes Z_{BB}^{[1]}m\big).$$
No $F$-move enters.
2. *Band compression.* In the orthonormal basis $\chi^+,\chi^-$ the compression of $Z_{BB}^{[i]}$ to $\mathrm{span}\{\eta,\zeta\}$ is
$$\begin{pmatrix}\frac u{1+u}&\frac{(-1)^{i-1}}{\sqrt{1-u^2}}\\[2pt]\frac{(-1)^{i-1}}{\sqrt{1-u^2}}&-\frac u{1-u}\end{pmatrix}.$$
The same-band entries do not depend on $i$. The off-band entry carries the parity of the label. At $i=1$ it is $+(1-u^2)^{-1/2}$. The leakage $\ell=(1-Q)Z_{BB}^{[i]}\chi^+$, with $Q$ the projection onto $\mathrm{span}\{\eta,\zeta\}$, has
$$\lVert\ell\rVert^2=\frac{1+e+u-ue}{(1+u)(1-e)}-\frac{u^2}{(1+u)^2}-\frac1{1-u^2}\xrightarrow[L\to\infty]{}\frac2{d^2-1}.$$
The physical leakage on the NS ground state is $\Theta(n_0n_1\Omega_n^+\otimes\ell)$, with norm $\sqrt{\kappa_n}\,\|\ell\|$, where
$$\kappa_n=\|n_0n_1\Omega_n^+\|^2=\frac14-\frac{1}{n^2\sin^2(\pi/n)}.$$
3. *Orbital amplitudes.* For $R\subset\mathbb Z$ and $S'\subset\mathbb Z+\frac12$ of equal size $q$, each in ascending order with pairwise distinct residues modulo $n$,
$$|\langle R|S'\rangle|=n^{-q}\frac{\prod_{r<r'}|\sin\frac{\pi(r'-r)}n|\prod_{s<s'}|\sin\frac{\pi(s'-s)}n|}{\prod_{r,s}|\sin\frac{\pi(r-s)}n|},\qquad\frac{\langle R|n_0n_1|S'\rangle}{\langle R|S'\rangle}=C(R)=\frac{(1-\rho)^2+\rho|\tau|^2}4 .$$
4. *Shifted seas.* For $\alpha=\pm(m+\frac12)$ with $0\le m<L$,
$$\langle R_\alpha|S\rangle=(-1)^{\binom{2L-m}2}e^{i\pi\alpha/2}D(R_\alpha),\qquad C(R_\alpha)=\frac{(1-e^{-i\pi\alpha})^2+4e^{-i\pi\alpha}\sin^2\frac{\pi\alpha}n\csc^2\frac\pi n}4 .$$
In particular $\langle R_{\pm1/2}|S\rangle=(-1)^Le^{\pm i\pi/4}D(R_{1/2})$ and $C(R_{\pm1/2})=\pm\frac i4\big(2-\sec^2\frac\pi{2n}\big)$. Moreover $D(R_{-\alpha})=D(R_\alpha)$ and, for $\alpha\ge\frac12$,
$$\frac{D(R_{\alpha+1})}{D(R_\alpha)}=\prod_{v=-\alpha}^{\alpha}\Big|\tan\frac{\pi v}n\Big|\qquad(v\in\alpha+\mathbb Z).$$
So $n^{\alpha^2-1/4}D(R_\alpha)/D(R_{1/2})\to\pi^{\alpha^2-1/4}\prod_{\beta=1/2}^{|\alpha|-1}\prod_{v=-\beta}^{\beta}|v|$ for fixed $\alpha$.
5. *Base constant.* $\sqrt n\,D(R_{1/2})^2\to C_0$ with $C_0$ as above.
6. *Overlaps.* Exactly, $\langle\Theta(w\otimes\chi^+),Z\Omega_n\rangle=\frac u{1+u}\langle w|n_0n_1|S\rangle$ for $w\in\Lambda^{p}\mathbb C^n$, and
$$\langle\Psi_\alpha,Z\Omega_n\rangle=\frac{\langle R_\alpha|S\rangle\,C(R_\alpha)}{\sqrt{1-u^2}},\qquad\langle\Psi_{\pm1/2},Z\Omega_n\rangle=\frac{(-1)^Le^{\pm3\pi i/4}}{4\sqrt{1-u^2}}\Big(2-\sec^2\frac\pi{2n}\Big)D(R_{1/2}).$$
Hence $\langle\Psi_{-1/2},Z\Omega_n\rangle=i\,\langle\Psi_{1/2},Z\Omega_n\rangle$ and $n^{1/4}(-1)^L\langle\Psi_{\pm1/2},Z\Omega_n\rangle\to c_\pm=\frac{\sqrt{C_0}}4e^{\pm3\pi i/4}$, with $|c_\pm|=0.21468\ldots$.
7. *Relation to $T_n$.* Once $n/2\ge p_0$, $\Psi_{1/2}=T_ne_{(-,\emptyset)}$. Let $\lambda_0=(-,\{(+,0),(-,0)\})$. Then $T_ne_{\lambda_0}=-\Psi_{-1/2}$ with the W31 convention, where $a(u_{\pi/2})$ acts first, and $T_ne_{\lambda_0}=+\Psi_{-1/2}$ if the creator $a^*(u_{-\pi/2})$ acts first.

**Corollary (heat collar).** Assume (N), (A), (T) of W31, and let $b>0$ with $b\Lambda_n-\frac14\log n\to\infty$. Then
$$n^{1/4}\Big\lVert e^{-bK_n}Z\Omega_n-\tfrac1{\sqrt{1-u^2}}\,e^{-bK_n}\Theta(n_0n_1\Omega_n^+\otimes\chi^-)\Big\rVert\to0 .$$
[W30](hopping-gap.md) gives a constant $g_n$ and hence the hypothesis for every $b>0$. A polylogarithmic loss as in [W29](hopping-comparison.md) also suffices. The bare condition $ng_n\to\infty$ of W31 does not.

## 3. Proofs

**Item 1.** $\Theta(e_J\otimes m)=\iota_Jm$ is $m$ followed by the inclusions $i_B$ at $J$ and $i_0$ elsewhere. $Z$ kills $i_0\otimes i_B$, $i_B\otimes i_0$ and $i_0\otimes i_0$, and $(Z\otimes1)(i_B\otimes i_B\otimes\cdots)=(i_B\otimes i_B\otimes\cdots)(Z_{BB}\otimes1)$. If $0,1\in J$ they carry the letters $1,2$, since no site lies to their left. So $Z\iota_Jm=\iota_JZ_{BB}^{[1]}m$ if $0,1\in J$ and $0$ otherwise, which is $n_0n_1e_J\otimes Z_{BB}^{[1]}m$. $\square$

**Item 2.** Exactly one of $\eta,\zeta$ pairs the letters $i,i+1$, namely $\eta$ for odd $i$ and $\zeta$ for even $i$. Call it $b_1$ and the other $b_2$. Then $Pb_1=b_1$. In $b_2$ the letters $i,i+1$ lie in two different cups, and capping them is one zigzag, $(\beta^*\otimes1)(1\otimes\beta)=(1\otimes\beta^*)(\beta\otimes1)=\nu d^{-1}$, which leaves an isometric image of a unit vector. For $i=1$ this is the snake lemma of W27 applied to $\zeta=\nu(1\otimes\beta^{h-1}\otimes1)\beta$. So $\langle b_2,Pb_2\rangle=e$, and $\langle b_1,Pb_2\rangle=\langle Pb_1,b_2\rangle=u$. Hence $\langle b_1,Zb_1\rangle=1$, $\langle b_2,Zb_2\rangle=-1$ and $\langle\eta,Z\zeta\rangle=u$. With $\lVert\eta\pm\zeta\rVert^2=2\pm2u$,
$$\langle\chi^\pm,Z\chi^\pm\rangle=\frac{\pm2u}{2\pm2u},\qquad\langle\chi^-,Z\chi^+\rangle=\frac{\langle\eta,Z\eta\rangle-\langle\zeta,Z\zeta\rangle}{2\sqrt{1-u^2}}=\frac{(-1)^{i-1}}{\sqrt{1-u^2}} .$$
For the leakage, $\langle\chi^+,P\chi^+\rangle=\frac{1+2u+e}{2+2u}$ and $Z^2=P+\big(\frac{1+e}{1-e}\big)^2(1-P)$ give $\lVert Z\chi^+\rVert^2=\frac{1+e+u-ue}{(1+u)(1-e)}$. Subtract the two squared entries. At $u=0$ the result is $\frac{1+e}{1-e}-1=\frac2{d^2-1}$. For the physical norm, $n_0n_1$ is a projection. In the Slater determinant its mean is the determinant of the sea projection on sites 0 and 1, by the two-point minor identity. The diagonal is $1/2$ and the off-diagonal has modulus $1/(n\sin(\pi/n))$ by the geometric sum. This proves the formula for $\kappa_n$. $\square$

**Item 3.** Write $f_s=u_{2\pi s/n}$ and $g_r=u_{2\pi r/n}$. Since $(z_s/z_r)^n=-1$,
$$O_{rs}=\langle g_r,f_s\rangle=\frac1n\sum_{y=0}^{n-1}\Big(\frac{z_s}{z_r}\Big)^y=\frac2n\,\frac{z_r}{z_r-z_s},$$
and $\langle R|S'\rangle=\det O=(2/n)^q\prod_rz_r\det A$ with the Cauchy matrix $A_{rs}=(z_r-z_s)^{-1}$. Cauchy's formula $\det A=\prod_{r<r'}(z_{r'}-z_r)\prod_{s<s'}(z_s-z_{s'})/\prod_{r,s}(z_r-z_s)$ and $|z_a-z_b|=2|\sin\frac{\pi(a-b)}n|$ give the modulus, the powers of $2$ cancelling. In particular $\det O\ne0$.

For the insertion let $\Gamma(X)$ denote second quantisation and $E_x=|e_x\rangle\langle e_x|$. Then $\Gamma(1+aE_x)=1+an_x$ on every $e_J$, so $\Gamma(1+aE_0+bE_1)=(1+an_0)(1+bn_1)$. Also $\langle R|\Gamma(X)|S'\rangle=\det[\langle g_r,Xf_s\rangle]$. With $V_{ry}=\langle g_r,e_y\rangle$ and $W_{xs}=\langle e_x,f_s\rangle$ the matrix determinant lemma gives
$$\det\big(O+V\,\mathrm{diag}(a,b)\,W\big)=\det O\,\det\big(1+\mathrm{diag}(a,b)\,G\big),\qquad G=WO^{-1}V .$$
Comparing the coefficients of $ab$ gives $C(R)=\det G$, and $G_{xy}=\frac12\sum_{s,r}z_s^x(A^{-1})_{sr}z_r^{-y-1}$. Thus $2G_{xy}$ is the coefficient of $z^{-x-1}$ at infinity of the unique $Q_y(z)=\sum_sc_s/(z-z_s)$ with $Q_y(z_r)=z_r^{-y-1}$ for all $r$. Put $H(z)=\prod_r(z-z_r)/\prod_s(z-z_s)=1+\tau/z+O(z^{-2})$, so $\rho=1/H(0)$ and $(\log H)'(0)=\bar\tau$. Then
$$Q_0=\frac{1-\rho H(z)}z,\qquad Q_1=\frac{1-\rho(1-\bar\tau z)H(z)}{z^2}.$$
Both interpolate since $H(z_r)=0$. Both vanish at infinity and have simple poles only at the $z_s$, because $\rho H(0)=1$ and $\frac d{dz}[\rho(1-\bar\tau z)H]_{z=0}=\rho H(0)(\bar\tau-\bar\tau)=0$. Expanding at infinity,
$$2G=\begin{pmatrix}1-\rho&\rho\bar\tau\\-\rho\tau&1-\rho+\rho|\tau|^2\end{pmatrix},\qquad\det G=\tfrac14\big[(1-\rho)^2+\rho|\tau|^2\big].\qquad\square$$

**Item 4.** *Phase.* Write $r_i=s_i+\alpha$ and $z_a-z_b=2i\,e^{i\pi(a+b)/n}\sin\frac{\pi(a-b)}n$. All differences inside $R_\alpha$ or $S$ lie in $(0,\frac n2)$ and all $|r_i-s_j|<n$, so each sine has the sign of its argument. Collecting the factors of $\det O$, the powers of $e^{i\pi/n}$ add to $\sum r-\sum s=p\alpha$, and the constants give $i^{-p}(-1)^{\binom p2}(-1)^{N}$, where $N=\#\{(i,j)\colon r_i<s_j\}$. For $p=2L$ the first two factors are $(-1)^L(-1)^L=1$, and $e^{i\pi p\alpha/n}=e^{i\pi\alpha/2}$. Now $r_i<s_j$ iff $j-i>\alpha$, so $N=\binom{p-m}2$ for $\alpha>0$ and $N=p^2-\binom{p-m}2$ for $\alpha<0$. At $m=0$, $\binom{2L}2=L(2L-1)$ has the parity of $L$.

*$C$.* For $R_\alpha$, $\rho=e^{-2\pi ip\alpha/n}=e^{-i\pi\alpha}$ and $\tau=(1-z_\alpha)\sum_sz_s$ with $\sum_sz_s=\sin\frac{\pi p}n\csc\frac\pi n=\csc\frac\pi n$. At $\alpha=\pm\frac12$, $\rho=\mp i$, $(1\pm i)^2=\pm2i$ and $|\tau|^2=\sec^2\frac\pi{2n}$.

*Ratio.* Reflection $v\mapsto-v$ maps $S$ to itself and $R_\alpha$ to $R_{-\alpha}$, so $D(R_{-\alpha})=D(R_\alpha)$. By translation the two Vandermonde factors of $D(R_\alpha)$ do not depend on $\alpha$, and the cross factor is $\prod_{|k|<p}|\sin\frac{\pi(k+\alpha)}n|^{p-|k|}$. Shifting $\alpha$ by one changes each weight $p-|k|$ by $\pm1$, so
$$\frac{D(R_{\alpha+1})}{D(R_\alpha)}=\frac{\prod_{k=1-p}^0|\sin\frac{\pi(k+\alpha)}n|}{\prod_{k=1}^p|\sin\frac{\pi(k+\alpha)}n|}=\prod_{v=\alpha+1-p}^{\alpha}\Big|\tan\frac{\pi v}n\Big|,$$
using $\sin(x+\frac\pi2)=\cos x$ for the shift by $p=\frac n2$. The involution $v\mapsto-v-p$ preserves $\{\alpha+1-p,\dots,-\alpha-1\}$ without fixed points, and $|\tan\frac{\pi v}n\tan\frac{\pi(-v-p)}n|=1$. Only $-\alpha\le v\le\alpha$ remain. The limit follows from $n\tan\frac{\pi v}n\to\pi v$ and $\sum_{\beta=1/2}^{\alpha-1}(2\beta+1)=\alpha^2-\frac14$. $\square$

**Item 5.** At $\alpha=\frac12$ the cross factor is $\sin^p\frac\pi{2n}\prod_{j=1}^{p-1}\big(\sin\frac{\pi(j-1/2)}n\sin\frac{\pi(j+1/2)}n\big)^{p-j}$, so
$$\log D(R_{1/2})=-p\log\big(n\sin\tfrac\pi{2n}\big)+\sum_{j=1}^{p-1}(p-j)\log\frac{\sin^2\frac{\pi j}n}{\sin\frac{\pi(j-1/2)}n\sin\frac{\pi(j+1/2)}n}.$$
Let $F(x)=\log\frac{\sin\pi x}{\pi x}$, smooth and even on $(-1,1)$. Each summand is $b_j+\Delta_j$ with $\Delta_j=2F(\frac jn)-F(\frac{j-1/2}n)-F(\frac{j+1/2}n)$. The first term is $-p\log\frac\pi2+O(p/n^2)$. Wallis gives $\sum_{j\ge1}b_j=\log\frac\pi2$, so the $b$-part is
$$-p\sum_{j\ge p}b_j-\sum_{j<p}jb_j=-\tfrac14-\tfrac14(\log p+\gamma)-\Sigma+o(1),$$
from $b_j=\frac1{4j^2}+O(j^{-4})$ and $jb_j-\frac1{4j}=O(j^{-3})$. Taylor's theorem gives $\Delta_j=-\frac1{4n^2}F''(\frac jn)+O(n^{-4})$, and the weights $p-j=n(\frac12-\frac jn)$ turn the sum into a Riemann sum,
$$\sum_{j<p}(p-j)\Delta_j\to-\frac14\int_0^{1/2}\big(\tfrac12-x\big)F''(x)\,dx=-\frac14\big(F(\tfrac12)-F(0)-\tfrac12F'(0)\big)=\frac14\log\frac\pi2 .$$
So $\log D(R_{1/2})=-\frac14\log p-\frac{1+\gamma}4-\Sigma+\frac14\log\frac\pi2+o(1)$, and with $p=n/2$, $\log(\sqrt nD^2)\to\frac12\log\pi-\frac{1+\gamma}2-2\Sigma$. $\square$

**Item 6.** By items 1 and 2, $Z\Omega_n=\Theta\big(n_0n_1\Omega_n^+\otimes(\frac u{1+u}\chi^++\frac1{\sqrt{1-u^2}}\chi^-+\ell)\big)$ with $\ell\perp\chi^\pm$. Pair with $\Theta(w\otimes\chi^\pm)$ and use item 3. At $\alpha=\pm\frac12$ multiply item 4's phase by $\pm i=e^{\pm i\pi/2}$. The two values differ by $e^{-3\pi i/2}=i$. Item 5 gives the limit. $\square$

**Item 7.** $\Omega_n^-$ is the increasing wedge over $j=-L+1,\dots,L$, which is $R_{1/2}$. Removing its last factor $u_{\pi/2}$ costs $(-1)^{p-1}=-1$, and then $a^*(u_{-\pi/2})$ prepends the smallest level, giving the increasing wedge of $R_{-1/2}$. In the other order the creator acts first, and removing the factor now in place $p+1$ costs $(-1)^p=+1$. $\square$

**Corollary.** $K_n\ge0$ by W31 item 3, so $e^{-bK_n}$ is a contraction and the NS term has norm at most $\frac{|u|}{1-|u|}\le2d^{1-L}$. The leakage $\Theta(n_0n_1\Omega_n^+\otimes\ell)$ lies in $D_n^\perp\subset\mathcal S_n^\perp$, which reduces $K_n$ with $K_n\ge\Lambda_n$ by W31 items 1 and 4. So its contribution is at most $e^{-b\Lambda_n}\sqrt{\kappa_n}\lVert\ell\rVert\le \frac12e^{-b\Lambda_n}\lVert\ell\rVert$, and $n^{1/4}(2d^{1-L}+e^{-b\Lambda_n}\lVert\ell\rVert)\to0$. $\square$

## 4. Scope and what is not claimed

- **Hypotheses.** Items 1 to 6 need only W11 slot calculus and W27 item 1. They hold at every $n=4L\ge16$, item 5 as a limit, and use no transfer input. Item 7 uses only the definition of $T_n$. The corollary needs (N), (A), (T) of W31 and the stronger rate $b\Lambda_n-\frac14\log n\to\infty$.
- **Orientation.** The clean form holds for the ordered pair $(0,1)$, whose letters are $1,2$. On a pair $(y,y+1)$ inside the ring the off-band entry carries the factor $(-1)^{N_{[0,y)}}$ of the particles to its left, a string seen from the seam. The seam pair $(n-1,0)$ is not treated.
- **Leakage.** The part outside the dimer subspace has norm tending to $\sqrt{1/4-1/\pi^2}\sqrt{2/(d^2-1)}$. Its norm as a fraction of $\|Z\Omega_n\|$ tends to $\sqrt{2/(d^2+1)}$. It is removed only by heat through the gap of W31. Nothing is claimed for $e^{-bK_n}$ at $b=0$.
- **Common phase.** $(-1)^L$ does not converge. Only $(-1)^L$ times the overlaps converges, and the relative phase $i$ is exact.
- **Signs.** $u$ is real with sign $\nu^h$. Its sign enters only $O(d^{1-L})$ terms.
- **Not here.** Partitions, excited R words beyond the shifted seas, the full two-point amplitude, angular laws and descendants are left to W39. No field operator, no CFT, no $n$-point function and no recovery of the input category is claimed. Item 3 holds for any $R$ and $S'$ but is used here only at $R_\alpha$.

## 5. Diagnostics

Not evidence for the proofs. Scripts were kept in session scratch and not committed.

- *Item 3.* Brute-force $\sum_{J\ni0,1}\overline{\langle e_J|R\rangle}\langle e_J|S\rangle$ at $L=2,3,4$ agreed with $\det O\cdot C(R)$ for $\alpha=\pm\frac12,\pm\frac32$ to $3\times10^{-16}$. At 60 digits and $L=13,16,21$ the formula for $C$ and the phase $(-1)^{\binom{2L-m}2}e^{i\pi\alpha/2}$ agreed with direct inversion for $\alpha\in\{\pm\frac12,\frac32,-\frac52\}$ to $10^{-56}$.
- *Ratio.* The $\tan$ product matched $|\langle R_{\alpha+1}|S\rangle/\langle R_\alpha|S\rangle|$ for $\alpha=\frac12,\frac32,\frac52$ at $L\le8$ to $10^{-9}$, limited by double precision.
- *Base constant.* $\Sigma=0.0441972498293\ldots$ and $C_0=0.7373907117661888\ldots$. The exact sum gave $\sqrt nD^2=0.7368013,\,0.7373537,\,0.7373884,\,0.7373906$ at $L=4,16,64,256$, with $n^2(\sqrt nD^2-C_0)\to-0.15162$. Numerically $C_0=\sqrt\pi\,G(\frac12)^2G(\frac32)^2$ to 30 digits, with $G$ Barnes' function. This is not proved here.
- *Item 2.* In the model $B=\mathbb C^N$, $\beta=N^{-1/2}\sum e_i\otimes e_i$, $C$ moving the last letter to the front, $N=2,3$ and $h=2,3$, the four entries and $\lVert\ell\rVert^2$ matched for $i=1,2$, including the sign flip of the off-band entry. This tests the algebra and nothing categorical.
- *Not tested.* The corollary, any categorical instance, and the seam pair.

## 6. Dependencies

[W11](hopping.md) for slots and the bend. [W20](dimer-bank.md) Lemma 1(a) and [W27](dimer-local.md) item 1 for $\zeta$, $u$ and the zigzag. [W31](dimer-spectrum.md) §1 for notation and items 1, 3, 4 for the corollary only. Cauchy's determinant, the matrix determinant lemma and Wallis's product are standard and their short proofs are not repeated.
