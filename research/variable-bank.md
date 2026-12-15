# A bank of any ratio with one phase for both seas

*15 December 2026. W42 and the decay estimate used in W43. GPT-6.3 Astra proposed the construction. Opus 5.5 tried to break it, proved what survived and wrote this study. Sonnet 5.5 then read it independently, reran the bank, the phase and the kernel from scratch and repaired one proof step, as recorded in the second part of the review. The [index correction and circuit](variable-circuit.md) are separate. See the [review](reviews/variable-bank.md).*

**Question.** Doubling of [W19](fermi-bank.md) and [W22](fermi-routing.md) requires $M=2N$. Is there an exact one-body bank from $N=4a$ to $M=4b$ sites for every $a<b$ that carries the half-filled sea and filled details onto the fine sea at every twist? Does it route modes near the Fermi points in one step and give the antiperiodic and periodic references the same phase? Is the resulting operator on the line local with constants uniform in the ratio, with no common denominator?

**Answer in brief.** Yes to all four, on a compact range of ratios $1+\delta\le M/N\le C_r$. Each run of modes is shifted by $\pm D$ with $D=b-a$, and a smooth rotation by the angle $t=\frac\pi2G(j/h)$ mixes the two shifts near the band centre and the band top. The missing fine modes come from details, with a phase $e^{i\pi s_DG}$ and $s_D=(-1)^{D+1}$. The relative phase of the two references is exactly $+1$ for every $D$, because $G(-x)=1-G(x)$ and the parity of the number of mixing columns cancels. Integrated over all twists, the bank is a unitary on $\ell^2(\mathbb Z)$ whose kernel is a Fourier transform of compact Gevrey windows. Its entries decay as $\exp(-c|y-z|^{1/s_0})$ with constants depending only on $s_0$, $\delta$ and $C_r$.

## 1. Setting

**Plane waves.** For a ring of $n$ sites and $0<\alpha\le1$ put $\eta=e^{2\pi i\alpha}$ and, for $j\in\mathbb Z+\alpha$ and $y\in\mathbb Z$,
$$e^n_j(y)=n^{-1/2}e^{2\pi ijy/n}.$$
Then $e^n_j(y+n)=\eta\,e^n_j(y)$ and $e^n_{j+n}=e^n_j$. Restricted to $y=0,\dots,n-1$ they form an orthonormal basis whenever $j$ runs once through each class modulo $n$. With $\kappa=2\pi j/n$ they are the $u_\kappa$ of [W31](dimer-spectrum.md), so $h_nu_\kappa=-2\cos\kappa\,u_\kappa$ and the W11 shift acts with seam factor $\gamma=\bar\eta$. Thus $\alpha=\frac12$ is Neveu–Schwarz with $\gamma=-1$ and $\alpha=1$ is Ramond with $\gamma=1$. [W11](hopping.md) and [W30](hopping-gap.md) write plane waves with the opposite sign in the exponent.

**Sizes and runs.** Fix integers $1\le a<b$ and put $N=4a$, $M=4b$, $D=b-a$, $u=a/b$. The fibre spaces are the coarse ring $\mathcal C=\ell^2\{0,\dots,N-1\}$, two detail rings $\mathcal D_0,\mathcal D_1=\ell^2\{0,\dots,2D-1\}$ and the fine ring $\mathcal F=\ell^2\{0,\dots,M-1\}$, all at the same twist. Write $d^\delta_q=e^{2D}_q$ in $\mathcal D_\delta$. Every coarse class has one representative in $(-a,3a]$. *Run* $\delta\in\{0,1\}$ consists of the coarse indices $j+2\delta a$ with $j\in(-a,a]$ and the fine indices $q+2\delta b$ with $q\in(-b,b]$. Each run has $2a$ coarse and $2b$ fine indices at every $\alpha$. The detail indices are taken in $[-D+h,D+h)$, which also holds exactly $2D$ of them.

**Cutoff.** Fix $s_0>1$ and let $\rho(x)=e^{-x^{-p}}$ for $x>0$ and $0$ otherwise, $p=1/(s_0-1)$, as in [W19′](fermi-width.md) §3.2. Put $\beta(x)=\rho(1+x)\rho(1-x)$ and $G(x)=\int_{-1}^x\beta/\int_{-1}^1\beta$. Then $G$ is smooth, $G=0$ on $(-\infty,-1]$, $G=1$ on $[1,\infty)$, and $G(-x)=1-G(x)$ since $\beta$ is even. Put
$$h=\frac{aD}{4b},\qquad g(j)=G(j/h),\qquad t(j)=\tfrac\pi2g(j),\qquad \varphi(j)=\pi s_Dg(j),\qquad s_D=(-1)^{D+1}.$$
Note $h/a=D/4b<\frac14$ and $h/D=a/4b<\frac14$. Write $\Phi=\sin(\frac\pi2G)$ and $\Psi=\cos(\frac\pi2G)$, so $\Psi(x)=\Phi(-x)$.

**The bank.** For each run $\delta$ define $Q_\alpha\colon\mathcal C\oplus\mathcal D_0\oplus\mathcal D_1\to\mathcal F$ on basis vectors by

- (B1) $Q_\alpha e^N_{j+2\delta a}=\cos t(j)\,e^M_{j-D+2\delta b}+\sin t(j)\,e^M_{j+D+2\delta b}$ for $j\in(-a,a]$,
- (B2) $Q_\alpha d^\delta_q=e^M_{q+2\delta b}$ for $-D+h\le q\le D-h$,
- (B3) $Q_\alpha d^\delta_q=e^{i\varphi(j)}\big(-\sin t(j)\,e^M_{j-D+2\delta b}+\cos t(j)\,e^M_{j+D+2\delta b}\big)$ for $D-h<q<D+h$ and $j=q-D$.

At a grid point $j=\pm h$ one has $t\in\{0,\frac\pi2\}$ and $e^{i\varphi(h)}=-1$, so (B3) at the closed endpoints agrees with (B2). The choice of endpoint convention therefore only has to avoid counting a class twice, which the half-open window does.

**References.** For $\alpha\in\{\frac12,1\}$ let $\Omega^\alpha_n$ be the wedge of the $e^n_j$ with $j\in(-n/4,n/4]$ in increasing $j$. These are $\Omega^+_n$ and $\Omega^-_n$ of W31, the second with the upper zero mode $j=n/4$ filled. Let $\Delta=\delta_0\wedge\cdots\wedge\delta_{2D-1}$ be the filled detail in the site order of $\mathcal D_0$. Labels $w^n_\lambda$ and the mode order are those of W31, with a mode $(\varepsilon,j_F)$ at index $j=\varepsilon n/4+j_F$. For a unitary $Q$ write $\Lambda(Q)$ for its action on exterior powers.

**Layout on the line.** Group $M$ physical sites into $b$ cells of four. Merge the retained groups $i=0,\dots,a-1$ at preferred positions $bi/a$ with the detail groups $l=0,\dots,D-1$ at $bl/D$, retained first at ties, and give the $k$th entry cell $k$. Hence retained group $i$ sits in cell $c_i=i+\lceil Di/a\rceil$ and detail group $l$ in cell $c'_l=l+\lfloor al/D\rfloor+1$. Coarse slot $x=4i+r$ is site $4c_i+r$, filled detail $u=2l+r$ is site $4c'_l+r$ and vacant detail $u=2l+r$ is site $4c'_l+2+r$, for $r$ in the obvious ranges. Repeat with period $M$, so slot $x+mN$ is site $mM$ plus the site of $x$, and likewise for details with period $2D$. The order of slots within each stream is the physical order.

**The line operator.** Let $\mathfrak B$ be the Bloch transform for translation by one period, $(\mathfrak Bv)_\alpha(\bar x)=\sum_me^{-2\pi i\alpha m}v(\bar x+mn)$ on each stream of period $n$, unitary onto $L^2((0,1];\mathbb C^n)$. Applied to the three input streams and to the fine line it gives
$$Q=\mathfrak B^{-1}\Big(\int^\oplus_{(0,1]}Q_\alpha\,d\alpha\Big)\mathfrak B,$$
a unitary on $\ell^2(\mathbb Z)$ of physical sites, input labelled by the layout and output plain. It commutes with translation by $M$ sites.

## 2. Results

**Theorem W42.** Let $1\le a<b$ and $0<\alpha\le1$.

1. *Unitary.* $Q_\alpha$ is unitary. In each run it is a direct sum of entries $1$ and of one $2\times2$ block $\begin{pmatrix}\cos t&-e^{i\varphi}\sin t\\ \sin t&e^{i\varphi}\cos t\end{pmatrix}$ of determinant $e^{i\varphi(j)}$ for each $j\in(\mathbb Z+\alpha)\cap(-h,h)$.
2. *Fills.* $Q_\alpha$ maps run $0$ of $\mathcal C$ plus $\mathcal D_0$ onto run $0$ of $\mathcal F$, and run $1$ of $\mathcal C$ plus $\mathcal D_1$ onto run $1$ of $\mathcal F$.
3. *Routing.* For $j\in[h,2a-h]$ one has $Q_\alpha e^N_j=e^M_{j+D}$, and for $j\in[-2a+h,-h]$ one has $Q_\alpha e^N_j=e^M_{j-D}$. In Fermi coordinates $e^N_{\varepsilon a+j_F}\mapsto e^M_{\varepsilon b+j_F}$ with coefficient $1$ whenever $|j_F|\le a-h$, in particular on the W31 stable range $|j_F|<3a/4$. Each image component of every coarse mode has angular distance to the nearer fine Fermi point at most $\rho(u)=u\frac{5-u}{3+u}<1$ times the angular distance of the mode to the nearer coarse Fermi point.
4. *One phase.* For $\alpha\in\{\frac12,1\}$,
$$\Lambda(Q_\alpha)\big(\Omega^\alpha_N\wedge\Delta\big)=c_\alpha\,\Omega^\alpha_M,\qquad c_\alpha=\overline{\det V_{2D}}\;e^{-i\pi(\alpha-D)(2D-1)}\;e^{i\pi s_D[\alpha=1]/2},$$
where $V_{2D}$ is the unitary Fourier matrix $(2D)^{-1/2}(e^{2\pi iky/2D})_{y,k}$. Hence $c_1=c_{1/2}$ for every $D\ge1$. For every W31 label $\lambda$ at scale $N$ whose modes have $|j_F|\le a-h$, $\Lambda(Q_\alpha)(w^N_\lambda\wedge\Delta)=c_\alpha w^M_\lambda$.
5. *Physical order.* If each filled pair $\delta_{2l},\delta_{2l+1}$ occupies two adjacent physical slots in this order, then for every $\Phi\in\Lambda\mathcal C$ the vector $\Phi\wedge\Delta$ equals the same configuration written in physical slot order. So item 4 holds verbatim in the physical basis of the layout.

**Theorem W43, first part.** Fix $s_0>1$, $\delta>0$ and $C_r\ge1+\delta$.

1. $Q$ is unitary on $\ell^2(\mathbb Z)$, commutes with translation by $M$ and has fibres $Q_\alpha$. It carries the coarse Fermi projection $\mathbf 1_{(-\pi/2,\pi/2]}(k)$, with $k$ the momentum in the slot coordinate $x$ of the coarse stream, plus all filled details onto the fine Fermi projection $\mathbf 1_{(-\pi/2,\pi/2]}(k)$, with $k$ the momentum in the physical coordinate $y$.
2. With $W_+(j)=\Phi(j/h)\Psi((j-2a)/h)$, $W_-(j)=W_+(j+2a)$ and $V(q)=E_2((q+D)/h)E((q-D)/h)$, where $E=e^{i\pi s_DG}\Psi$ and $E_2=-e^{i\pi s_DG}\Phi$, the kernel is
$$\langle\delta_y,Q\,\delta_{c(x)}\rangle=\frac{1}{\sqrt{NM}}\int_{\mathbb R}\Big(W_+(j)e^{2\pi i(j+D)y/M}+W_-(j)e^{2\pi i(j-D)y/M}\Big)e^{-2\pi ijx/N}\,dj,$$
$$\langle\delta_y,Q\,\delta_{d_\delta(u)}\rangle=\frac{(-1)^{\delta y}}{\sqrt{2DM}}\int_{\mathbb R}V(q)\,e^{2\pi iq(y/M-u/2D)}\,dq,$$
for coarse slot $x$ and detail slot $u$ of stream $\delta$. All three windows are smooth with compact support and modulus at most $1$.
3. There are $c,C>0$ depending only on $s_0,\delta,C_r$ such that for all $1\le a<b$ with $1+\delta\le b/a\le C_r$ and all $y,z\in\mathbb Z$
$$|\langle\delta_y,Q\,\delta_z\rangle|\le C\exp\!\big(-c\,|y-z|^{1/s_0}\big).$$

Nothing depends on $\gcd(a,b)$. The restriction $s_0<2$ named for the later circuit layers is not used here.

## 3. Proofs

**Item 1.** Fix a run. For $j\le-h$, $t=0$ and (B1) gives $e^M_{j-D}$. For $j\ge h$ it gives $e^M_{j+D}$. Coarse $j\in(-a,-h]$ fill the fine indices $(-b,-D-h]$, coarse $j\in[h,a]$ fill $[D+h,b]$, (B2) fills $[-D+h,D-h]$, and the pairs $\{$coarse $j$, detail $j+D\}$ with $|j|<h$ fill $\{j-D,j+D\}$. These five sets partition $(-b,b]$ because $h<D$, and their sizes match because the inputs run once through each class. The $2\times2$ block is a rotation followed by a phase on its second column, of determinant $e^{i\varphi}$. $\square$

**Item 2.** Run $\delta$ is mapped into fine run $\delta$ by item 1, and the counts agree. $\square$

**Item 3.** In run $0$ the coarse $j\in[h,a]$ go to $j+D$. In run $1$ write $j=j'+2a$. For $j\in(a,2a-h]$ one has $j'\le-h$ and (B1) gives $j'-D+2b=j+D$. So $j\in[h,2a-h]$ goes to $j+D$, and the two runs meet at $j=a$ with the same coefficient $1$. For $j\in[2a+h,3a]$ one has $j'\ge h$ and the image $j'+D+2b=(j-N)-D+M$, which is the index $(j-N)-D$ modulo $M$. Together with run $0$ on $(-a,-h]$ this covers $[-2a+h,-h]$ modulo $N$. With $j=a+j_F$ the image is $b+j_F$. Routed modes keep their index distance to the nearest Fermi point, so the angle ratio is $u$. A mixing column $|j|<h$ has index distance $a-|j|$, and its images $j\mp D$ have index distances $a\pm j$ from $\mp b$, so the ratio is at most $u\frac{a+h}{a-h}=u\frac{5-u}{3+u}$, using $h/a=(1-u)/4$. The run-$1$ case near $2a$ is the same. Finally $\rho(u)<1$ is $(u-1)(u-3)>0$. $\square$

**Item 4.** Only run $0$ enters. Order the detail indices by the window $W=(-D,D]\cap(\mathbb Z+\alpha)$, increasing from $q_0=\alpha-D$. Then $\delta_y=\sum_{q\in W}\overline{d_q(y)}\,d_q$ gives $\Delta=\overline{\det F_\alpha}\bigwedge_{q\in W}d_q$ with $F_\alpha=(d_{q_0+k}(y))_{y,k}=\mathrm{diag}(e^{2\pi iq_0y/2D})V_{2D}$, so
$$\det F_\alpha=e^{2\pi iq_0D(2D-1)/2D}\det V_{2D}=e^{i\pi(\alpha-D)(2D-1)}\det V_{2D}.$$
Let $T$ be the matrix of the images of the coarse vectors in increasing $j$ followed by the detail vectors in the order of $W$, in the fine basis in increasing $q$. Then $\Lambda(Q_\alpha)(\Omega_N\wedge\Delta)=\overline{\det F_\alpha}\det T\,\Omega_M$. Pair columns with rows by $\pi$, which sends coarse $j<h$ to $j-D$, coarse $j\ge h$ to $j+D$ and detail $q$ to the row where (B2) or the second column of (B3) puts it. Then $\det T=\operatorname{sgn}\pi\prod_{|j|<h}e^{i\varphi(j)}$.

To count inversions note that the coarse images below $h-D$ lie below every detail image, the coarse images from $h+D$ upward lie above every detail image, and both coarse lists increase. A coarse column from $h+D$ upward precedes all $2D$ detail columns and has a larger row than each, so it makes $2D$ inversions and these add an even number. The detail images increase, except that the $m=\#\big((0,h)\cap(\mathbb Z+\alpha)\big)$ indices $q\in(-D,-D+h)$ go to $q+2D\in(D,D+h)$, above the other $2D-m$. So $\operatorname{sgn}\pi=(-1)^{m(2D-m)}=(-1)^m$.

The grid $(\mathbb Z+\alpha)\cap(-h,h)$ is symmetric about $0$ and contains $0$ only for $\alpha=1$, where $g(0)=\frac12$. Since $g(-j)=1-g(j)$ the sum of $g$ over it is $m+\frac12[\alpha=1]$. As $s_D=\pm1$, $(-1)^me^{i\pi s_Dm}=e^{i\pi m(1+s_D)}=1$. This gives the formula for $c_\alpha$, and
$$\frac{c_1}{c_{1/2}}=e^{-i\pi(2D-1)/2}e^{i\pi s_D/2}=(-1)^De^{i\pi(1+s_D)/2}=(-1)^D(-1)^{[D\ \mathrm{odd}]}=1.$$
For labels, annihilators of coarse modes kill $\Delta$, so $w^N_\lambda\wedge\Delta$ is the same word in $a^\sharp(e^N)$ applied to $\Omega_N\wedge\Delta$. Since $\Lambda(Q)a^\sharp(v)=a^\sharp(Qv)\Lambda(Q)$ and item 3 sends each mode $(\varepsilon,j_F)$ to $(\varepsilon,j_F)$ with coefficient $1$, the word is carried to the same word at $M$, in the same order. $\square$

**Item 5.** A product $\delta_{2l}\wedge\delta_{2l+1}$ is even, so it commutes with every vector of the exterior algebra. Moving each pair to its physical place among the coarse slot vectors therefore costs no sign, and the coarse slots are already in physical order. $\square$

**W43, item 1.** Unitarity, periodicity and the fibres hold by construction. The projection statement is item 2 fibrewise, and the coarse run $0$ over all $\alpha$ is $k=2\pi j/N\in(-\pi/2,\pi/2]$. $\square$

**W43, item 2.** For $x\in\mathbb Z$ one has $\langle e^N_j,(\mathfrak B\delta_x)_\alpha\rangle=N^{-1/2}e^{-2\pi ijx/N}$, because $j-\alpha\in\mathbb Z$ absorbs the period offset, and dually on the output. As $\alpha$ runs over $(0,1]$ the indices $j\in(\mathbb Z+\alpha)\cap(-a,3a]$ run once over $(-a,3a]$, so the kernel is an integral over $j$ of the (B1) amplitudes. On $(-a,a]$ the amplitude to $j+D$ is $\sin t(j)=W_+(j)$ and to $j-D$ is $\cos t(j)=W_-(j)$. On $(a,3a]$ with $j'=j-2a$ the amplitude to $j'-D+2b=j+D$ is $\cos t(j')=W_+(j)$. The amplitude $\sin t(j')$ goes to $j'+D+2b=(j-N)-D+M$. On integer sites $e^{2\pi i(q+M)y/M}e^{-2\pi i(j-N)x/N}$ equals $e^{2\pi iqy/M}e^{-2\pi ijx/N}$, so it is the amplitude $W_-$ at $j-N\in(-3a,-a]$. Each window is identically $1$ or $0$ where the other factor moves, since $h<a$, so the product formulas hold and the windows join with all derivatives at $\pm a$, where the two runs meet. For the details (B3) sends detail $q$ to $q$ with amplitude $E((q-D)/h)$ and to $q-2D$ with amplitude $E_2((q-2D+D)/h)$. Relabelling the detail index by $-2D$ changes no detail plane wave, so all output indices equal the detail index. At $q=\pm(D-h)$ the windows equal $1$ because $e^{i\pi s_D}\cdot(-1)=1$. Run $1$ adds $2b$ to every output index, which is the factor $(-1)^y$. $\square$

**Fourier lemma.** Let $f$ be smooth on $\mathbb R$, zero outside $[-1,1]$, with $|f|_R<\infty$ on $[-1,1]$ in the norm of W19′ §3.1 with $s=s_0$. Integrating by parts $n$ times gives $|\hat f(\eta)|\le2|f|_R(n!)^{s_0}(2\pi R|\eta|)^{-n}$. The choice of $n$ in W19′ §3.4 gives
$$|\hat f(\eta)|\le2e^{s_0}|f|_R\exp\!\big(-\kappa|\eta|^{1/s_0}\big),\qquad\kappa=\tfrac{s_0}e(2\pi R)^{1/s_0}.$$
By W19′ §3.2 $\rho$ lies in the class $\mathcal G$ of §3.1 on every interval, so $G'=\beta/\int\beta$ does on $[-1,1]$. By the product and analytic-function rules of §3.1 so do $\Phi,\Psi,e^{i\pi s_DG}$ and hence the six derivatives $\Phi',\Psi',E',E_2'$ for $s_D=\pm1$, all products with the factor $G'$. Take a common $R$ and let $F_*$ be the largest of the six constants $2e^{s_0}|f|_R$. Then $F_*,R,\kappa$ depend only on $s_0$.

**W43, item 3.** Each window $W$ is constant outside two transition intervals of length $2h$, and $W'=h^{-1}f_1((\cdot-A)/h)+h^{-1}f_2((\cdot-B)/h)$ with $f_i$ among the six. Integrating by parts once,
$$|\hat W(\xi)|=\frac{|\widehat{W'}(\xi)|}{2\pi|\xi|}\le\frac{F_*}{\pi|\xi|}e^{-\kappa(h|\xi|)^{1/s_0}}.$$
For a coarse slot put $\Delta=y-Mx/N$. The kernel is $(NM)^{-1/2}\big(e^{2\pi iDy/M}\hat W_+(\xi)+e^{-2\pi iDy/M}\hat W_-(\xi)\big)$ with $\xi=x/N-y/M=-\Delta/M$, and $h/M=u(1-u)/16$. Hence
$$|\langle\delta_y,Q\delta_{c(x)}\rangle|\le\frac{2F_*}{\pi}\sqrt{C_r}\,\frac{1}{|\Delta|}\exp\!\Big(-\kappa\big(\tfrac{u(1-u)}{16}|\Delta|\big)^{1/s_0}\Big).$$
For a detail slot the same bound holds with $\Delta=y-Mu/2D$, $\frac{F_*}\pi\sqrt{2b/D}$ in front and $b/D\le(1+\delta)/\delta$. On the compact ratio range $u(1-u)$ is bounded below. For $|\Delta|<1$ use that entries of a unitary are at most $1$.

It remains to compare $\Delta$ with $y-z$. From the merge, $c_i-bi/a\in[0,1)$ and $c'_l-bl/D\in(0,1]$. So a coarse slot $x=4i+r$ sits at $z$ with $z-Mx/N=4(c_i-bi/a)+r(1-b/a)\in[-3(C_r-1),4)$, and detail slots sit within $6+2(1+\delta)/\delta$ of $Mu/2D$. These offsets are invariant under the period. Thus $|y-z|\le|\Delta|+K$ with $K$ depending on $\delta,C_r$, and $(|\Delta|+K)^{1/s_0}\le|\Delta|^{1/s_0}+K^{1/s_0}$ gives the stated bound. $\square$

## 4. Scope

- **Free one-body bank.** Everything is a statement about one-particle unitaries and their exterior powers. The categorical lift, dimer words, bend eigenvalues and the observable embedding of W18 and W32 are not treated.
- **Exact only per twist.** W42 is exact on each fibre and at every size $a<b$. No composition rule between different routes $N\to M\to M'$ is claimed.
- **References only at $\alpha=\frac12,1$.** The occupied subspace is carried onto its counterpart at every twist. The relative phase calculation compares only these two references.
- **Locality of the kernel.** The second theorem gives a quasi-local unitary on the line. The correction on vacant details and circuit approximation are in W43. See [W45](variable-routes.md) for the exact index and a choice of phase that makes it zero.
- **Compact ratio range.** The constants blow up as $u(1-u)\to0$, that is as $M/N\to1$ or $M/N\to\infty$. No claim is made there.
- **No dynamics.** Nothing is said about Hamiltonians, rotations on the full ring, densities or continuum limits beyond the explicit routing of item 3.

## Diagnostics

Floating-point checks with $s_0=\frac32$. They test the statements and prove nothing. The scripts are not committed.

- $Q_\alpha$ was unitary to $4\cdot10^{-12}$ at $\alpha\in\{0.13,\frac12,0.77,1\}$ for $(a,b)=(1,2),(4,5),(5,12),(11,19),(29,47),(101,208),(1,3),(2,3),(3,7),(7,9),(8,10),(13,40),(16,17)$. In all these $c_1/c_{1/2}=1$ to $3\cdot10^{-12}$ and the closed formula for $c_\alpha$ matched to $4\cdot10^{-11}$.
- Grid points exactly at $\pm h$, at $(a,b)=(4,8),(8,16),(2,4),(6,12)$, gave the same results.
- Breaking tests. With $s_D=+1$ for even $D$ the ratio at $(7,9)$ was $-1$. With the asymmetric cutoff $G(x-0.3)$ it was $e^{0.40\pi i}$ at $(7,9)$ and $e^{0.11\pi i}$ at $(11,19)$. Both hypotheses of item 4 are therefore used.
- A ring of six periods assembled from the fibres was unitary to $10^{-13}$ and agreed with the line kernel of W43 item 2 near the diagonal to $3\cdot10^{-5}$ for coarse columns and $3\cdot10^{-3}$ for detail columns at $(7,9)$, where the decay is slowest. The residual is consistent with wrap-around on a short ring.
- The largest coarse kernel entry at distance $d$ was about $10^{-2},10^{-3},10^{-5},10^{-7},10^{-10}$ at $d=50,100,200,400,800$ sites for $(5,12)$, $(1,2)$ and $(29,47)$. The logarithms grow by a factor between $1.4$ and $1.8$ per doubling, against $2^{2/3}\approx1.59$ from the exponent $1/s_0$. The onset scale $16/u(1-u)$ is about $64$ sites at ratio two. Quadrature was unreliable at $d=1600$ and that point is discarded.
