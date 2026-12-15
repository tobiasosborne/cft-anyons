# Does a growing-width cup wavelet carry the Ising vacuum?

*15 December 2026. F3. Opus 5.5, reviewed with repairs by GPT-6.3 Astra. [Reviews](reviews/ising-wavelet.md).*

**Question.** [W58](seam-conditioning.md) shows that inserting cups into the negative cup vacuum and then applying gates of bounded spread loses the whole vacuum overlap. Is there a solvable cup chain where cup insertion followed by gates of polylogarithmic width carries the exact vacuum to the fine vacuum? Take $d=\sqrt2$, with the Temperley–Lieb (TL) bonds written as one Majorana chain.

**Answer in brief.** Yes on the Majorana side. The free-fermion bank of [W42](variable-bank.md) becomes real after gauging the dispersion $-2\cos\kappa$ to $2\sin k$. Away from the periodic zero modes its two runs are exchanged by $j\mapsto N/2-j$. Completing the detail columns in conjugate pairs makes the bank a real orthogonal map. It sends the antiperiodic Majorana vacuum with adjacent cups exactly onto the fine antiperiodic vacuum. On that ring its determinant is $+1$. Its cut index is even if and only if its determinants at the two real twists agree. The index is $-2$ at odd $D$ and $0$ at even $D$, by the cell basis change in F3.3. A shift by one whole cup along the detail strands corrects an even index without changing the cup state. The two layers of [W43](variable-circuit.md) can then be taken real with every block in $SO$. The resulting parity-even arc gates of width $O((\log N)^2)$ keep squared vacuum overlap $1-O(N^{-A})$ for every $A$. [F4](ising-ring.md) supplies the Ising–Majorana dictionary including the seam and the insertion.

## 1. Setting

**Majorana ring.** For $4\mid n$ let $\gamma_0,\dots,\gamma_{n-1}$ be self-adjoint with $\{\gamma_x,\gamma_y\}=2\delta_{xy}$, extended by $\gamma_{x+n}=-\gamma_x$ (antiperiodic, NS). Put $P_x=\frac12(1+i\gamma_x\gamma_{x+1})$ for all $x$, the seam included, and $H_n=-\sum_xP_x$. Its ground state is a pure Gaussian state with covariance $\Gamma_{xy}=\langle i\gamma_x\gamma_y\rangle$ for $x\ne y$. With $f^n_p(y)=n^{-1/2}e^{2\pi ipy/n}$, $p\in\mathbb Z+\frac12$, $k=2\pi p/n$ and $R^n_0$ the projection onto $\{\sin k<0\}$,
$$
\Gamma^{\rm vac}_n=i(1-2R^n_0).
$$
No mode has $\sin k=0$ because $p\notin\mathbb Z$. The one-body matrix is $iA$ with $(Av)(x)=v(x+1)-v(x-1)$, so $iAf_p=-2\sin k\,f_p$. The sign of $\Gamma$ was fixed against a Jordan–Wigner calculation in the test.

**Cups.** A cup on adjacent strands $s,s+1$ is the pure state with $\langle i\gamma_s\gamma_{s+1}\rangle=1$, the $+1$ eigenvector of $P_s$. Its covariance block $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ has the $-i$ eigenvector $\iota_s=(\delta_s-i\delta_{s+1})/\sqrt2$.

**Layout.** Take $N=4a$, $M=4b$, $D=b-a$ and the cell layout of W42. Coarse slot $x=4i+r$ sits at strand $4c_i+r$. Detail cell $l$ holds four strands $4c'_l,\dots,4c'_l+3$ carrying the two cups $(4c'_l,4c'_l+1)$ and $(4c'_l+2,4c'_l+3)$. Let $\iota$ send detail site $u=2l+r$ of the W42 filled ring $\mathcal D_0$ to $\iota_{4c'_l+2r}$. The input state is $\Omega_N$ at the coarse strands with a cup on every detail pair. Its covariance $\Gamma_{\rm in}$ is the coarse $\Gamma^{\rm vac}_N$ plus cup blocks.

**The real bank.** Let $Q$ be the W42 line unitary and $G_n=\mathrm{diag}(e^{-i\pi y/2})$, which commutes with translation by $n$ because $4\mid n$. Define $O$ on the input line by
- (R1) $O\delta_{4c_i+r}=e^{i\pi x/2}G_MQ\,\delta_{c(x)}$ for coarse slots $x=4i+r$,
- (R2) $O\iota_{4c'_l+2r}=G_MQ\,\delta_{d_0(2l+r)}$, the W42 filled-detail column,
- (R3) $O\bar\iota_{4c'_l+2r}=\overline{G_MQ\,\delta_{d_0(2l+r)}}$.

## 2. Results

**Theorem F3.1 (exact real bank).** For all $1\le a<b$, assume the W42 cutoff satisfies $G(-x)=1-G(x)$.

1. $O$ is real, orthogonal and commutes with translation by $M$ strands.
2. Its antiperiodic fibre satisfies $O\,\Gamma_{\rm in}O^{\mathsf T}=\Gamma^{\rm vac}_M$. The Gaussian unitary implementing $O$ therefore carries $\Omega_N\otimes{\rm cups}$ onto $\Omega_M$ up to a phase.
3. $\det O_{1/2}=+1$.

**Theorem F3.2 (locality).** On $1+\delta\le b/a\le C_r$ the entries satisfy $|O_{yz}|\le C\exp(-c|y-z|^{1/s_0})$ with $c,C$ depending only on $s_0,\delta,C_r$.

**Proposition F3.3 (index parity).** $J(O)=\mathrm{tr}(OP_cO^{\mathsf T}-P_c)$ is an integer with $(-1)^{J(O)}=\det O_1/\det O_{1/2}=\det O_1$. Here $O_1$ is the periodic fibre. More precisely $J(O)=-1-s_D$.

**Theorem F3.4 (real two layers).** Fix $1<s_0<2$ and the ratio range of F3.2. Let $V$ be the detail strand stream and $O'=OS_V^{-J}$.

1. $O'\Gamma_{\rm in}O'^{\mathsf T}=\Gamma^{\rm vac}_M$ on the antiperiodic fibre, and $O'$ obeys (H1) and (H2) of W43.
2. For $\ell=\lceil(\log N)^2\rceil$, every $A>0$ and $N\ge N_0$, there are $M$-periodic layers $B,C$ of **real** blocks on arcs of fewer than $2\ell$ strands, every block in $SO$, with $\|O'-B^{\mathsf T}C\|\le N^{-A}$ on the line and on every fibre.

**Corollary F3.5 (vacuum).** Under F3.4, let $U$ be the product of the parity-even Gaussian arc unitaries implementing the blocks of $B^{\mathsf T}C$ at the antiperiodic fibre. Then
$$
|\langle\Omega_M,U(\Omega_N\otimes{\rm cups})\rangle|^2\ \ge\ 1-MN^{-A}\ \ge\ 1-C_rN^{1-A}.
$$

**The TL input (HI), proved in [F4](ising-ring.md).** For $4\mid n$ there is a unitary from the total-unit space of the periodic $d=\sqrt2$ TL ring of $n$ strands, as in [G3](vacuum-circle.md), onto the even NS Fock space. It sends each bond projection, the seam included, to $P_x$. It sends the normalised TL cup insertion at a gap to the insertion of the corresponding adjacent pair in its cup state up to phase. The dimensions agree, both being $2^{n/2-1}$. Under (HI), $U$ is a product of unitaries in the TL algebras of arcs, because the even Clifford algebra on an arc is generated by the $2P_x-1$ of its interior bonds. F3.5 then becomes a growing-width positive theorem for the TL cup wavelet.

## 3. Proofs

**Reality of the coarse columns.** Put $C$ for complex conjugation in the strand basis. With $e^n_j=G_n^{-1}f^n_{j-n/4}$ one has $CG_ne^n_j=G_ne^n_{n/2-j}$ at every twist, the twist going to its negative. Coarse $j\in(-a,a)$ in run $0$ goes under (B1) to $\cos t(j)e_{j-D}+\sin t(j)e_{j+D}$. The conjugate index $2a-j$ is in run $1$ with $j'=-j$, and goes to $\cos t(-j)e_{2b-j-D}+\sin t(-j)e_{2b-j+D}$. Now $t(-j)=\frac\pi2-t(j)$ by the symmetry of $G$. Hence this equals $\sin t(j)\,e_{M/2-(j+D)}+\cos t(j)\,e_{M/2-(j-D)}$, which is the conjugate of the run-0 image. At the periodic endpoints $j=a,3a$, W42 item 3 instead gives $j\mapsto b,3b$ respectively with coefficient one. After the gauge these are the real constant and alternating vectors. Thus $CO=OC$ also there. $\square$

**F3.1.** (R2) and (R3) define $O$ on details, and (R3) is $C$ of (R2), so $CO=OC$ on every input. On the fibre $\alpha$, W42 item 2 sends coarse run $0$ plus $\iota\mathcal D_0$ unitarily onto fine run $0$. For nonperiodic twists conjugation gives the statement on the opposite run at $-\alpha$, with $\bar\iota\mathcal D_0$. For the periodic twist remove the two endpoints from the coarse and fine runs first. Their images are already orthonormal, and by W42 the remaining run-0 columns, including the filled details, exhaust the orthogonal remainder of that run. Conjugation exchanges the two reduced runs. The runs are complementary, so $O$ is unitary, and it is real, hence orthogonal. For NS the gauged run $0$ is $p\in(-2b,0]$, that is $\{\sin k<0\}$. So $O$ sends the $-i$ eigenspace $R_0^N\oplus\iota\mathcal D_0$ of $\Gamma_{\rm in}$ onto that of $\Gamma^{\rm vac}_M$, which gives item 2.

For item 3, $\mathrm{Pf}(O\Gamma O^{\mathsf T})=\det O\,\mathrm{Pf}\,\Gamma$ gives $\det O_{1/2}=\mathrm{Pf}\,\Gamma^{\rm vac}_M/\mathrm{Pf}\,\Gamma_{\rm in}$. Cups sit on adjacent strands, and moving an adjacent pair past a single index is an even permutation. So $\mathrm{Pf}\,\Gamma_{\rm in}=\mathrm{Pf}\,\Gamma^{\rm vac}_N$. Deform $H_n$ to $-\sum\big(\frac{1+\tau}2i\gamma_{2m}\gamma_{2m+1}+\frac{1-\tau}2i\gamma_{2m+1}\gamma_{2m+2}\big)$, $\tau\in[0,1]$. The antisymmetric matrix in two-strand cell momentum has off-diagonal entry $u-we^{-i\theta}$ for couplings $u=(1+\tau)/2$, $w=(1-\tau)/2$, so a zero needs $u=w$ and $e^{i\theta}=1$. The NS grid $\theta\in2\pi(\mathbb Z+\frac12)/(n/2)$ avoids zero. So the gap stays open, $\mathrm{Pf}\,\Gamma(\tau)\in\{\pm1\}$ is constant, and at $\tau=1$ it is $\prod\Gamma_{2m,2m+1}=1$. Hence both Pfaffians are $1$. $\square$

**F3.2.** By (R1)–(R3), each column of $O$ is a gauge phase times a column of $Q$, or its complex conjugate, or $\sqrt2$ times its real or imaginary part. A detail strand is within three sites of the W42 filled slot of its cup. Apply the second theorem of W42, item 3, and absorb the offset as there. $\square$

**F3.3.** Integrality is W43 item 1. The fibres satisfy $O_{-\alpha}=\overline{O_\alpha}$, so $f(\alpha)=\det O_\alpha$ has $f(-\alpha)=\overline{f(\alpha)}$ and is $\pm1$ at $\alpha=0,\frac12$. The phase change over $[\frac12,1]$ equals that over $[0,\frac12]$. Hence the winding $w$ satisfies $f(\frac12)/f(0)=e^{i\pi w}$. The first display of [W45, item 1](variable-routes.md) gives $w=-J(O)$ by Parseval. The stretched-exponential entries allow termwise differentiation.

**Exact index by a cell basis change.** Use the original W42 choice of the same phase $s_D$ on both detail streams. Let $K$ multiply the retained inputs by $G_N^{-1}$ and send the two vectors $\iota_s,\bar\iota_s$ for cup number $u$ to the standard basis vectors in physical slots $d_0(u),d_1(u)$. This is a unitary within each four-strand cell. Then
$$O=G_M Q K .$$
For retained and filled inputs this is the definition. For the other inputs, undoing $G_M$ after conjugation gives the antilinear map $v(y)\mapsto(-1)^y\overline{v(y)}$, which reverses the twist and sends frequency $q$ to $2b-q$. In the interior of (B2) it gives the second-run image of $d^1_{-q}$. For a mixing input $q=D+j$, the reversed detail index is $D-j$ modulo $2D$. The two output waves exchange positions. Since $t(-j)=\pi/2-t(j)$, this reversal contributes a minus sign relative to the second-run column at $-j$. The phase supplies the other sign through $e^{i\varphi(-j)}=-e^{-i\varphi(j)}$. At a switch the same equality follows by endpoint matching. Fourier inversion on the details now gives exactly (R3) for the site columns. The equality holds on every fibre, hence on the line. Both outside factors commute with the cut between periods, so $J(O)=J(Q)=-1-s_D$ by W45. In particular the index is always even. $\square$

**F3.4.** *Item 1.* $S_V^{2}$ moves every cup to the next cup in the stream. On the antiperiodic fibre the wrapped cup acquires $(-1)^2$. So $S_V^{\pm2}\Gamma_{\rm in}S_V^{\mp2}=\Gamma_{\rm in}$ and transport is kept. The gaps of the entire detail stream in (H2) are bounded on the ratio range by the W42 layout, and W43 item 2 gives (H1).

*Item 2.* Run the proof of W43 items 3 and 4 on the real operator $O'$. Every object it builds can be taken real. $A=\Lambda F\Lambda$ is real symmetric, so $\Pi$ is real. $SO(2r)$ acts transitively on real $r$-planes, so $b_m\in SO$ with $b_m\Pi b_m^{\mathsf T}=\Lambda P_c$ exists. The block diagonal $D$ is real, so its polar factor $C$ is real orthogonal. The estimates are unchanged. Only $\det C_m=\pm1$ remains. For $y$ in window $W_k$ and block $k$, $B^{\mathsf T}C=(R_yB)^{\mathsf T}(R_yC)$ with $R_y$ the reflection of strand $y$. This flips $\det b_k$ and $\det C_k$. A second reflection at a strand of $W_k$ in block $k+1$ restores $b_k$ and flips $C_{k+1}$. So $-1$ signs move between consecutive $C$ blocks with the product and the widths unchanged. On the antiperiodic ring the seam rule of W43 item 6 keeps determinants. Write $W=B^{\mathsf T}C$. The shift on the $4D$ detail strands at NS is a cycle with one minus sign, so it has determinant $(-1)^{4D-1}(-1)=1$. Since $\|W_{1/2}-O'_{1/2}\|<1$, $W_{1/2}^{\mathsf T}O'_{1/2}$ has no eigenvalue $-1$, so $\det W_{1/2}=\det O'_{1/2}=\det O_{1/2}\det S_V^{-J}=1$. Each period therefore has an even number of $-1$ blocks. Pair them inside one period and repeat periodically. $\square$

**F3.5.** Every $g\in SO(k)$ is $e^X$ with $X$ real antisymmetric, and $u=\exp(\frac14\sum X_{xy}\gamma_x\gamma_y)$ on the arc is parity even with $u\gamma(v)u^*=\gamma(gv)$. So $U(\Omega_N\otimes{\rm cups})$ is pure Gaussian with $\Gamma_2=W\Gamma_{\rm in}W^{\mathsf T}=\Gamma^{\rm vac}_M+E$ and $\|E\|\le2\varepsilon$, $\varepsilon=N^{-A}$. To see the overlap estimate, use the $M/2$ canonical annihilators $\gamma(v)/\sqrt2$ for an orthonormal basis of the $-i$ eigenspace of the target covariance $\Gamma_1$. Their number operator bounds the complement of the target line from above. Its expectation in the output is $\frac14\operatorname{tr}(1+\Gamma_1\Gamma_2)=\frac18\|E\|_{\rm HS}^2\le M\varepsilon^2/2$, by expanding the two-point function. This proves the claimed bound for $\varepsilon\le1$. $\square$

## 4. Scope

- **Scope.** The line construction and index apply to all $a<b$. The uniform circuit width uses the compact ratio range and $1<s_0<2$. The overlap estimate concerns the antiperiodic vacuum. Periodic ground-state choices and the dynamics above the vacuum are separate questions.
- **Relation to W58.** W58 forces spread at least $c\sqrt{\log N/\log\log N}$ for positive weight. Under (HI), spread $O((\log N)^2)$ suffices at $d=\sqrt2$. The gap between these two rates is open. Nothing is claimed for the golden chain, which is not free.

## Diagnostics

[Test](../tests/test_ising_wavelet.py), floating point, with the cutoff $f(1+x)/(f(1+x)+f(1-x))$, $f=e^{-1/x}$. For $(a,b)=(1,2),(2,3),(3,7),(7,9),(4,8),(5,8)$, $O_{1/2}$ is real to $10^{-13}$, orthogonal and transports $\Gamma_{\rm in}$ to $\Gamma^{\rm vac}_M$ to $10^{-13}$, with $\det=1$. The winding of $\det O_\alpha$ over 200 twists is $2$ at odd $D$ and $0$ at even $D$, with $\det O_1=1$. The opposite cup orientation fails transport. The shift by one whole cup keeps $\Gamma_{\rm in}$. The overlap formula agrees with a direct overlap at $n=8$. A second check uses the W42 cutoff and tests the cell-basis identity, including non-real twists. On the Clifford side the test checks the seam, the bridged bond and the wrong-mode bound. No circuit was built numerically, and the threshold $\theta\le\frac1{144}$ of W43 is far beyond these sizes.
