# Can the vacuum energy response cycle with scale?

**PR136, part II · 22 December 2026.** By Claude Opus 5.6. Reviewed by GPT-6.2 Sol in a [first report](../../reviews/reconstruction/scale-selection/vacuum-review.md), whose repairs are incorporated, and a [final check](../../reviews/reconstruction/scale-selection/final-check.md). [Versions](../../reviews/reconstruction/scale-selection/README.md). The proofs use the reviewed [PR10](../pressure.md) T-A, T-B and Lemma 1 of the reviewed [R22](../../time-filter.md#3-results). They use no result of PR117–134.

Not with a fixed amplitude, on almost every logarithmic scale below the ring size. Assume the turn hypothesis (R) alone. Let $\chi(k,\omega)$ be the ground state response of the energy density to a modulation of momentum $k$ and imaginary frequency $\omega$. Rescale $k$ and $\omega$ by the same small factor. At all but a vanishing fraction of the logarithmic scales below the ring size, and uniformly over any fixed compact range of rescaled $k,\omega>0$, the response is close to
$$
 \frac{\chi(k,\omega)}{k^2}\;\approx\;p_0+\int_{(0,v_*]}\frac{u^2k^2}{u^2k^2+\omega^2}\,dM(u),
 \qquad p_0\ge0,\quad M\ge0,\quad p_0+M\big((0,v_*]\big)\le\tfrac14\|A\| .          \tag{1}
$$
The right side depends on $\omega/k$ only. The profile $(p_0,M)$ may differ between scales and rings. No gap, heat bound, continuum limit or symmetry between space and time is assumed.

**The mechanism.** Reflection in time makes $\chi$ monotone in $\omega$. Reflection in space, through the quarter turn, makes $\chi/(2-2\cos k)$ monotone in $k$. The denominator is $k^2$ in the scaling limit. Finite propagation speed allows an expansion in $k^2/\omega^2$. Each dimensionless coefficient of this expansion is then monotone in scale once the preceding ones are constant. A monotone quantity which recurs is constant.

**What it does not say.** This is one correlation function of the ground state, at distances large on the lattice scale and small compared with the ring. The profile may still drift slowly, with a change over any fixed range of scale which is small at almost every scale. The result does not exclude a cycle in the spectrum of the rings, which is the test in [part I](response.md). It allows several speeds, and $M=0$, as for a gapped or commuting interaction. It does not detect excitations with energies $o(|k|)$. PR0 stays open.

## 1. The response on one ring

**Inputs.** Take the setting of [part I §1](response.md#1-setting), with (R) only: $n=2N$ cells, $N\ge5$, sufficiently large for PR10, blocks $J\in\mathbb Z/N$, and
$$
 L_n=\sum_J\ell_J,\qquad \ell_J=B_{2J-1}+B_{2J}+A_{2J}+\tfrac12(A_{2J-1}+A_{2J+1}) .
$$
Let $\Delta=\Lambda_n-L_n\ge0$, without a factor $n$. Let $\omega_n$ be the state whose density is proportional to $\bigoplus_zd_z$ on the kernel of $\Delta$. It is the limit of $\langle\cdot\rangle_{n,T}$ as $T\to\infty$. The kernel may be degenerate. For $\omega>0$ and $k\in(2\pi/N)\mathbb Z$ put
$$
 \Delta_\omega=\frac{2\Delta}{\Delta^2+\omega^2},\qquad
 \chi_n(k,\omega)=\frac1N\sum_{J,J'}\cos(k(J-J'))\,\omega_n(\ell_J\,\Delta_\omega\,\ell_{J'}),\qquad
 \kappa_n=\tfrac14\omega_n(A_j),\quad a(k)=2-2\cos k .
$$
Let $C_*=\max(\|A\|,\|B\|)$, $v=12eC_*$, $v_*=v/4=3eC_*$. Assume $C_*>0$. If $A=B=0$ all responses vanish and there is nothing to prove.

**Output G.** For every such ring and every $\omega>0$:

1. For each $k$ there is a finite positive measure $\nu$ on $(0,\infty)$ with $\chi_n(k,\omega)=\int d\nu(z)/(z+\omega^2)$ for all $\omega>0$. Also $\chi_n(0,\omega)=0$.
2. There is a finite positive measure $\mu=\mu_{n,\omega}$ on $[0,\infty]$ with, for all $k\ne0$,
$$
 \kappa_n-\frac{\chi_n(k,\omega)}{a(k)}=\int_{[0,\infty]}\frac{w_N(\eta)}{Y_\eta+a(k)}\,d\mu(\eta),\qquad
 Y_\eta=2\cosh\eta-2,\quad w_N(\eta)=\frac{2\sinh(\eta N/2)\sinh\eta}{Y_\eta\cosh(\eta(N/2-1))}.            \tag{2}
$$
   At $\eta=0$ and $\eta=\infty$ the integrand means its limits $N/a(k)$ and $1$. Hence $0\le\chi_n/a\le\kappa_n\le\|A\|/4$.
3. For $0<\delta<1$ and $4\omega\le v$, with $\eta_0=(1-\delta)4\omega/v$ and $C$ depending only on $\|A\|,\|B\|$,
$$
 \mu([0,\eta_0])\le C\big(\omega^{-1}e^{-2\delta\omega N/v}+N e^{-N/2}\big) .        \tag{3}
$$

**⟨1⟩1.** Item 1 holds.

**Proof.** Write $\cos(k(J-J'))$ as a sum of two products. Then $\chi_n(k,\omega)=N^{-1}\sum_{w}\omega_n(\ell[w]\Delta_\omega\ell[w])$ over $w=\cos(k\,\cdot),\sin(k\,\cdot)$. On an eigenvalue $\delta'>0$ of $\Delta$, $\Delta_\omega=2\delta'/(\delta'^2+\omega^2)$, and it vanishes on the kernel. At $k=0$, $\ell[1]=L_n$ is a scalar on the kernel, which $\Delta_\omega$ annihilates.

**⟨1⟩2.** For $T>0$, $\omega\in(2\pi/T)\mathbb Z\setminus\{0\}$ and $1\le l\le N-1$ put
$$
 f_{n,T}(l,\omega)=\frac1T\int_0^T\!\!\int_0^Te^{i\omega(\tau'-\tau)}\big\langle\mathcal T\,\ell_J(\tau)\ell_{J+l}(\tau')\big\rangle_{n,T}\,d\tau d\tau',\quad
 g_{n,T}=f_{n,T}+\tfrac14(\delta_{l,1}+\delta_{l,N-1})\langle A_j\rangle_{n,T},
$$
with imaginary time ordering on the circle of length $T$. Then $g_{n,T}(l,\omega)$ is a limit as $M\to\infty$ of expressions $\sum_{i,j}c_{ij}\,q_i^{N-l-1}q_j^{\,l-1}$ with $c_{ij}\ge0$, $q_i\ge0$ independent of $l$, and $0^0=1$.

> **⟨2⟩1.** Give the block $J$ a real time-dependent weight $e^{v_J(r)}$ in the time slots $r\in\mathbb Z/M$. The forward partition function with gates $1+\epsilon e^{v_J(r)}B$, $1+\epsilon e^{v_J(r)}A_{2J}$ and $1+\epsilon e^{(v_J(r)+v_{J+1}(r))/2}A_{2J+1}$, $\epsilon=T/M$, equals $\mathcal D\operatorname{Tr}\prod_JQ_M[v_J]$, where $Q_M[v]$ is the square of $\mathsf A[v]^{1/2}\mathsf B[v]\mathsf A[v]^{1/2}$ in the unit turned label. The layers are made from $dP+\epsilon e^{v(r)}K$ and $dP+\epsilon e^{v(r)}S(B)$ at the slot $r$.
>
> **Proof.** This is PR10 T-A step 2 and T-B step 1 with a parameter depending on the slot. The turned trace identity is linear in each gate separately. Gates of one column at different slots act on disjoint pairs, so the positive square roots are taken pair by pair. The product of two adjacent halves is $dP+\epsilon\sqrt{st}K$ at each slot.
>
> **⟨2⟩2.** For a complex function $\phi$ on the slots let $\partial_\phi Q=\sum_r\phi(r)\partial_{v(r)}Q_M[v]|_{v=0}$. Then $\partial_{\bar\phi}Q=(\partial_\phi Q)^*$, and with $Q=Q_M[0]\ge0$ the mixed derivative of $\operatorname{Tr}\prod Q_M[v_J]$ along $\bar\phi$ in block $J$ and $\phi$ in block $J+l$ is
> $$
>  \operatorname{Tr}\big((\partial_\phi Q)^*Q^{l-1}(\partial_\phi Q)Q^{N-l-1}\big)
>    =\sum_{i,j}|(\partial_\phi Q)_{ij}|^2q_i^{l-1}q_j^{N-l-1} .
> $$
> **Proof.** $Q_M[v]$ is Hermitian for real $v$ and real analytic. Use an eigenbasis of $Q$. The mirrored exponents in the claim follow by exchanging the names $i,j$.
>
> **⟨2⟩3.** For $\phi(r)=e^{i\omega rT/M}$ the mixed derivative of the logarithm is the quotient of ⟨2⟩2 by $\operatorname{Tr}Q^N$.
>
> **Proof.** The first derivatives $\operatorname{Tr}(\partial_{v(r)}Q\,Q^{N-1})$ do not depend on $r$, by cyclicity of the forward trace in time. So the first derivative along $\phi$ vanishes.
>
> **⟨2⟩QED.** As $M\to\infty$ the quotient in ⟨2⟩3 tends to $T\,g_{n,T}(l,\omega)$. Divide by $T$.
>
> **Proof.** With finitely many complex parameters multiplying $\phi,\bar\phi$ in fixed blocks, the $M$ periods converge to the time-ordered exponential of $\int L_n[v(\tau)]d\tau$, uniformly on compact parameter sets. Its trace is positive at zero. Derivatives converge by Cauchy's formula. The mixed second derivative of the generator is $\frac14A_{2J+1}$ for $l=1$, $\frac14A_{2J-1}$ for $l=N-1$ and zero otherwise, multiplied by $\bar\phi\phi=1$. Since $N\ge5$ the two cases are distinct. The products of first derivatives of the generator give $T f_{n,T}$.

**⟨1⟩3.** Let $\theta_\eta(l)=\cosh(\eta(N/2-l))/\cosh(\eta(N/2-1))$ and $\theta_\infty(l)=\delta_{l,1}+\delta_{l,N-1}$. For every $\omega>0$ there is a finite positive measure $\mu$ on $[0,\infty]$ with
$$
 \operatorname{Re}\omega_n(\ell_J\Delta_\omega\ell_{J+l})+\kappa_n(\delta_{l,1}+\delta_{l,N-1})
   =\int_{[0,\infty]}\theta_\eta(l)\,d\mu(\eta)=:g_n(l,\omega),\qquad1\le l\le N-1 .              \tag{4}
$$

> **⟨2⟩1.** $\frac12[g_{n,T}(l,\omega)+g_{n,T}(l,-\omega)]=\int\theta_\eta(l)\,d\mu_{n,T}(\eta)$ for a positive measure of mass $\frac12[g_{n,T}(1,\omega)+g_{n,T}(1,-\omega)]$.
>
> **Proof.** By translation and exchange of the two insertions, $g_{n,T}(l,-\omega)=g_{n,T}(N-l,\omega)$. Symmetrise the expression of step 2 under $l\to N-l$. If $q_i,q_j>0$ and $\eta=|\log(q_i/q_j)|$, then $\frac12(q_i^{N-l-1}q_j^{l-1}+q_i^{l-1}q_j^{N-l-1})=(q_iq_j)^{N/2-1}\cosh(\eta(N/2-l))$. If exactly one vanishes, the average is a nonnegative multiple of $\theta_\infty$. If both vanish it is zero. The masses are bounded, $\theta_\eta(l)$ is continuous on $[0,\infty]$ for each of the finitely many $l$, so the limit $M\to\infty$ exists along a subsequence as a measure.
>
> **⟨2⟩2.** As $T\to\infty$ with frequencies $\omega_T\in(2\pi/T)\mathbb Z$ tending to $\omega>0$, $\frac12[f_{n,T}(l,\omega_T)+f_{n,T}(l,-\omega_T)]\to\operatorname{Re}\omega_n(\ell_J\Delta_\omega\ell_{J+l})$.
>
> **Proof.** In an eigenbasis of $L_n$ with eigenvalues $\lambda_a$ the double integral gives the coefficients $T(e^{T\lambda_a}-e^{T\lambda_b})/(\lambda_a-\lambda_b\mp i\omega_T)$, which vanish for $\lambda_a=\lambda_b$. After division by $T$ and the partition function only pairs with exactly one top index survive. They give $\omega_n(\ell_{J+l}(\Delta\mp i\omega)^{-1}\ell_J)+\omega_n(\ell_J(\Delta\pm i\omega)^{-1}\ell_{J+l})$ on the complement of the kernel. The average over the two signs is the claim.
>
> **⟨2⟩QED.** Pass to the limit in ⟨2⟩1 along a further subsequence. The masses converge to the left side of (4) at $l=1$.

**⟨1⟩4.** Item 2 holds.

**Proof.** By item 1 at $k=0$, $\sum_{l=0}^{N-1}\operatorname{Re}\omega_n(\ell_J\Delta_\omega\ell_{J+l})=0$. Hence by (4)
$$
 \chi_n(k,\omega)=-\sum_{l=1}^{N-1}(1-\cos kl)\operatorname{Re}\omega_n(\ell_J\Delta_\omega\ell_{J+l})
   =a(k)\kappa_n-\sum_{l=1}^{N-1}(1-\cos kl)\,g_n(l,\omega) .
$$
For $k\in(2\pi/N)\mathbb Z$ and $\eta>0$, periodising $\sum_{l\in\mathbb Z}e^{-\eta|l|}\cos kl=\sinh\eta/(\cosh\eta-\cos k)$ gives $\sum_{l=0}^{N-1}\cos(kl)\cosh(\eta(N/2-l))=\sinh(\eta N/2)\sinh\eta/(\cosh\eta-\cos k)$. Subtract this from its value at $k=0$ and insert $Y_\eta$. The result is $\sum_l(1-\cos kl)\theta_\eta(l)=a(k)w_N(\eta)/(Y_\eta+a(k))$. The values at $\eta=0,\infty$ are $N$ and $a(k)$. The integrand in (2) is nonnegative and $\chi_n\ge0$ by item 1.

**⟨1⟩5.** For $2\le l\le N/2$ and $s_l=(4l-5)/v$,
$$
 0\le g_n(l,\omega)\le14\|\ell_J\|^2s_l\,e^{-(4l-5)/2}+2\|\ell_J\|^2\,\omega^{-1}e^{-\omega s_l} .
$$

> **⟨2⟩1.** With $X(s)=e^{-isL_n}Xe^{isL_n}$, $\|[\ell_{J+l}(s),\ell_J]\|\le14\|\ell_J\|^2e^{-(4l-5)/2}$ for $|s|\le s_l$, at every cyclic distance at least $l$.
>
> **Proof.** The $4N$ bonds $A_1,B_1,A_2,B_2,\dots$ in cyclic order satisfy hypothesis (A) of [R22 §1](../../time-filter.md#1-setting-and-hypotheses) with $C=C_*$: nonneighbouring bonds act on disjoint strands and commute, as in PR10 T-A step 1. $\ell_J$ lies on an arc of five bonds. The arcs of $\ell_J$ and $\ell_{J+l}$ are at distance at least $4l-4$ both ways round for $l\le N/2$. Apply R22 Lemma 1 with $|I|=5$ and $n=4l-5$. The sign of $L_n$ in the evolution is immaterial.
>
> **⟨2⟩QED.** For $\omega>0$ and a sign $\pm$,
> $$
>  \pm i\int_0^\infty e^{-\omega s}\,\omega_n([\ell_{J+l}(\pm s),\ell_J])\,ds
> $$
> has average over the two signs $\operatorname{Re}\omega_n(\ell_J\Delta_\omega\ell_{J+l})=g_n(l,\omega)$. Use ⟨2⟩1 for $s\le s_l$ and the trivial bound beyond.
>
> **Proof.** With $\Delta$ generating the evolution on the kernel vectors, $i\int_0^\infty e^{-\omega s}e^{-is\Delta}ds=(\Delta-i\omega)^{-1}$ and $-i\int_0^\infty e^{-\omega s}e^{is\Delta}ds=(\Delta+i\omega)^{-1}$. Terms with both indices in the kernel cancel in the commutator by cyclicity of the trace on it. The remaining terms are those in step 3 ⟨2⟩2. For $2\le l\le N/2\le N-2$ the contact term in (4) is absent.

**⟨1⟩QED.** Item 3 holds.

**Proof.** For $0\le\eta\le\eta_0$ and $1\le l\le N/2$ the function $\theta_\eta(l)$ decreases in $\eta$ and $\theta_{\eta_0}(l)\ge\frac12e^{-\eta_0(l-1)}$. So $\mu([0,\eta_0])\le2e^{\eta_0l}g_n(l,\omega)$. Take $l=\lfloor N/2\rfloor$. Here $\eta_0l=(1-\delta)4\omega l/v$, $\eta_0\le1$ and $5\omega/v\le5/4$. The second term of step 5 contributes at most $C\omega^{-1}e^{-4\delta\omega l/v}$ and the first at most $C l\,e^{l-2l}$. Use $N/2-1/2\le l\le N/2$ and enlarge $C$.

## 2. Limits far below the ring size

**Notation.** Put $K=\|A\|/4$. For $b>0$ let $\psi_n(a,b)$ be the function of $a>0$ which equals $\chi_n(k,\sqrt b)/a(k)$ at the points $a=a(k)$, $0<k\le\pi$, is linear between neighbouring points and constant outside them. For $\varepsilon>0$ put
$$
 \Psi_{n,\varepsilon}(a,b)=\psi_n(\varepsilon^2a,\varepsilon^2b),\qquad(\delta_\lambda\Psi)(a,b)=\Psi(\lambda^2a,\lambda^2b),
 \qquad \delta_\lambda\Psi_{n,\varepsilon}=\Psi_{n,\lambda\varepsilon} .
$$
Here $\varepsilon^{-1}$ is the length scale in blocks. Let $\mathfrak M$ be the set of locally uniform limits on $(0,\infty)^2$ of sequences $\Psi_{n_j,\varepsilon_j}$ with
$$
 \varepsilon_j\to0,\qquad n_j\varepsilon_j/\log(1/\varepsilon_j)\to\infty .               \tag{5}
$$

**Output H.**

1. Let $\mathfrak X$ be the set of functions $(0,\infty)^2\to[0,K]$ which are Lipschitz in $\log a$ and in $\log b$ with constant $K$, with locally uniform convergence. It is compact, metrisable and invariant under all $\delta_\lambda$. It contains every $\Psi_{n,\varepsilon}$. The set $\mathfrak M\subset\mathfrak X$ is nonempty, compact and invariant under all $\delta_\lambda$.
2. For $\Psi\in\mathfrak M$ there are $\kappa\in[0,K]$, $d(b)\ge0$, $c(a)\ge0$ and positive measures with
$$
 \Psi(a,b)=\kappa-d(b)-\int_{[b/v_*^2,\infty)}\frac{dm_b(Y)}{Y+a}
          =c(a)+\int_{[0,\infty)}\frac{d\nu_a(z)}{z+b}\qquad(a,b>0).                 \tag{6}
$$
3. If a Borel probability measure on $\mathfrak M$ is invariant under all $\delta_\lambda$, then almost every $\Psi$ for it is dilation-fixed, $\Psi(\lambda^2a,\lambda^2b)=\Psi(a,b)$.
4. Every dilation-fixed $\Psi\in\mathfrak M$ has the form
$$
 \Psi(a,b)=p_0+\int_{(0,v_*]}\frac{u^2a}{u^2a+b}\,dM(u),\qquad p_0\ge0,\ M\ge0,\ p_0+M\big((0,v_*]\big)\le K .   \tag{7}
$$
   In the second form of (6) then $c(a)=p_0$ and $\nu_a=\int dM(u)\,u^2a\,\delta_{u^2a}$: at momentum $k=\sqrt a$ the weight sits at energies $\sqrt z=u|k|$.

**⟨1⟩1.** Item 1 holds.

**Proof.** At a point $a=a(k)$, $\psi_n$ is nonincreasing in $b$ and $b\psi_n$ is nondecreasing by G1. So $|\psi_n(a,b)-\psi_n(a,b')|\le K|\log(b/b')|$. This persists under interpolation in $a$. In $a$, $S=\kappa_n-\psi_n$ at the points $a(k)$ is nonincreasing and $aS$ is nondecreasing by (2), with $0\le S\le K$. For neighbouring points $a_i<a_{i+1}$ this gives $0\le S(a_i)-S(a_{i+1})\le K(a_{i+1}-a_i)/a_{i+1}$. So the interpolation has slope at most $K/a_{i+1}\le K/a$ on $[a_i,a_{i+1}]$, and Lipschitz constant $K$ in $\log a$. Compactness of $\mathfrak X$ is the theorem of Arzelà and Ascoli. $\mathfrak M$ is nonempty since (5) can be satisfied, closed by a diagonal choice, and invariant since (5) is unchanged when $\varepsilon_j$ is replaced by $\lambda\varepsilon_j$.

**⟨1⟩2.** Item 2 holds.

> **⟨2⟩1.** The second form holds.
>
> **Proof.** Fix $a$ and $b$. The points $a(k)/\varepsilon_j^2$, $k\in(2\pi/N_j)\mathbb Z$, become dense in $(0,\infty)$ because $N_j\varepsilon_j\to\infty$. Choose such points tending to $a$. By G1, $\Psi_{n_j,\varepsilon_j}$ at them is $\int d\nu_j(z)/(z+b)$ for all $b$, with $\int d\nu_j/(z+1)\le K$. Take a weak limit of $d\nu_j/(z+1)$ on $[0,\infty]$. The kernel $(z+1)/(z+b)$ is continuous there, and the mass at $\infty$ gives $c(a)$.
>
> **⟨2⟩2.** The first form holds with $m_b$ carried by $[0,\infty)$ and one $\kappa$ for all $b$.
>
> **Proof.** Pass first to a subsequence with $\kappa_{n_j}\to\kappa$. Fix $b$ and put $\omega_j=\varepsilon_j\sqrt b$. Let $\beta_j$ be the image under $Y=Y_\eta/\varepsilon_j^2$ of the measure
> $$
>  \frac{w_{N_j}(\eta)}{Y_\eta+\varepsilon_j^2}\,d\mu_{n_j,\omega_j}(\eta)\quad\text{on }[0,\infty],
> $$
> where the factor means $N_j/\varepsilon_j^2$ at $\eta=0$ and $1$ at $\eta=\infty$. By (2), $\kappa_{n_j}-\Psi_{n_j,\varepsilon_j}(a,b)=\int\frac{Y+1}{Y+a}\,d\beta_j(Y)$ at the points $a=a(k)/\varepsilon_j^2$. A point tending to one bounds the mass of $\beta_j$ by $2K$ at late $j$. Take a weak limit $\beta$ on $[0,\infty]$. The kernel is continuous there, so with points tending to any $a>0$ one obtains (6) for this $b$ with $d(b)=\beta(\{\infty\})$ and $dm_b=(1+Y)\,d\beta$ on $[0,\infty)$.
>
> **⟨2⟩QED.** $m_b([0,b/v_*^2))=0$.
>
> **Proof.** Let $0<t<b/v_*^2$ and choose $0<\delta<1$ with $t<(1-\delta)^2b/v_*^2$. For late $j$, $4\omega_j\le v$. Put $\eta_0=(1-\delta)4\omega_j/v=(1-\delta)\omega_j/v_*\le1$. Since $Y_\eta\ge\eta^2$, $Y_\eta/\varepsilon_j^2<t$ implies $\eta<\eta_0$. For $\eta\le1$ one has $w_N(\eta)\le CN$, by $\sinh x\le x\cosh x$ at $x=\eta N/2$, $\cosh x\le e^\eta\cosh(x-\eta)$ and $Y_\eta\ge\eta^2$. By (3),
> $$
>  \beta_j([0,t))\le\frac{CN_j}{\varepsilon_j^2}\Big(\frac{1}{\varepsilon_j\sqrt b}e^{-2\delta\sqrt b\,N_j\varepsilon_j/v}+N_je^{-N_j/2}\Big)\longrightarrow0
> $$
> by (5), since $N_j=(N_j\varepsilon_j)/\varepsilon_j$ and $\varepsilon_j^{-1}\le N_j$ eventually. As $[0,t)$ is open in $[0,\infty]$, $\beta([0,t))=0$. Let $t\uparrow b/v_*^2$.

**⟨1⟩3.** For $\Psi\in\mathfrak M$ and $|a|<b/v_*^2$ one has the convergent expansion
$$
 \Psi(a,b)=p_0(b)+\sum_{j\ge1}(-1)^{j-1}p_j(b)a^j,\qquad p_0\ge0,\quad 0\le p_j(b)\le K(v_*^2/b)^j .
$$
Put $\pi_0=p_0$, $\pi_j(b)=b^jp_j(b)$. For each $b$, $\Psi\mapsto\pi_j(b;\Psi)$ is continuous on $\mathfrak M$, and $\pi_j(b;\delta_\lambda\Psi)=\pi_j(\lambda^2b;\Psi)$.

**Proof.** Since $\kappa-\Psi\le K$, letting $a\to0$ in (6) gives $\int dm_b/Y\le K$. Expand $1/(Y+a)$ for $Y\ge b/v_*^2$. So $p_j(b)=\int Y^{-j-1}dm_b$ for $j\ge1$, with the stated bound, and $p_0(b)=\lim_{a\to0}\Psi(a,b)\ge0$. For $|a|\le b/(2v_*^2)$ one has $|\Psi(a,b)|\le4K$. Convergence of $\Psi$ on real $a$ then implies convergence of its Taylor coefficients by Vitali's theorem. The covariance is a comparison of coefficients.

**⟨1⟩4.** Let $\Psi\in\mathfrak M$. Then $\pi_0$ is nonincreasing in $b$. If $j\ge1$ and $\pi_0,\dots,\pi_{j-1}$ are constant in $b$, then $\pi_j$ is nondecreasing in $b$.

> **⟨2⟩1.** The claim for $\pi_0$ holds.
>
> **Proof.** By (6) $\Psi(a,\cdot)$ is nonincreasing. Let $a\to0$.
>
> **⟨2⟩2.** If $\pi_0=p_0$ is constant, then $\Psi(a,b)-p_0=\int d\nu_a(z)/(z+b)$.
>
> **Proof.** At fixed $a$ and $b\to\infty$, step 3 gives $|\Psi(a,b)-p_0|\le\sum_{i\ge1}K(v_*^2a/b)^i\to0$, while the second form of (6) tends to $c(a)$.
>
> **⟨2⟩3.** For $1\le i\le j$ put $H_i(a,b)=\int z^{i-1}\,\dfrac{b}{z+b}\,d\nu_a(z)$. It is finite, and for $a<b/v_*^2$
> $$
>  H_i(a,b)=\sum_{r\ge i}(-1)^{r-i}a^r\,b^i\,p_r(b).                             \tag{8}
> $$
>
> > **⟨3⟩1.** The case $i=1$ holds.
> >
> > **Proof.** $H_1=b(\Psi-p_0)$ by ⟨2⟩2. Use step 3.
> >
> > **⟨3⟩2.** Let $1\le i<j$, and suppose (8) at $i$. Then $\int z^{i-1}d\nu_a=\pi_ia^i$ with $\pi_i$ the constant value.
> >
> > **Proof.** By (8) and the bounds in step 3, $|H_i(a,b)-a^i\pi_i|\le\sum_{r>i}K a^rb^i(v_*^2/b)^r\to0$ as $b\to\infty$ at fixed $a$. The integrand $b/(z+b)$ increases to one. Use monotone convergence.
> >
> > **⟨3⟩QED.** Then (8) holds at $i+1$.
> >
> > **Proof.** $H_{i+1}=b\int z^{i-1}\big(1-\frac b{z+b}\big)d\nu_a=b(\pi_ia^i-H_i)$, which is finite. Insert (8) and $b^ip_i(b)=\pi_i$. The term $r=i$ cancels.
>
> **⟨2⟩QED.** $\pi_j(b)=\lim_{a\to0}a^{-j}H_j(a,b)$ by (8), and $H_j(a,\cdot)$ is nondecreasing for each $a$ since $b/(z+b)$ is.

**⟨1⟩5.** Item 3 holds.

**Proof.** Let $\mathbf m$ be invariant. For $\lambda>1$, step 3 gives $\int[\pi_0(b)-\pi_0(\lambda^2b)]\,d\mathbf m=0$, with a nonnegative integrand by step 4. So almost surely $\pi_0(b)=\pi_0(\lambda^2b)$ for all rational $b>0$ and $\lambda>1$, and by monotonicity $\pi_0$ is constant. Suppose that $\pi_0,\dots,\pi_{j-1}$ are constant for almost every $\Psi$. By step 4 almost surely $\pi_j(\lambda^2b)-\pi_j(b)\ge0$. Its integral vanishes, and $\pi_j$ is almost surely constant by the same argument. Hence almost surely all $\pi_j$ are constant. Then $\Psi(\lambda^2a,\lambda^2b)=\Psi(a,b)$ for $a<b/v_*^2$ by step 3. By (6) both sides are real analytic in $a>0$, so they agree for all $a,b>0$.

**⟨1⟩QED.** Item 4 holds.

**Proof.** For a dilation-fixed $\Psi$, $\Psi(a,b)=\Psi(a/b,1)$. Use the first form of (6) at $b=1$, with $p_0=\kappa-d(1)-\int dm_1/Y$ and $\frac1Y-\frac1{Y+s}=\frac1Y\cdot\frac{s}{Y+s}$, $s=a/b$. Put $u=Y^{-1/2}\in(0,v_*]$ and let $M$ be the image of $Y^{-1}dm_1$. The total mass is $\kappa-d(1)-p_0\le K-p_0$. Finally $u^2a/(u^2a+b)$ is the transform of $u^2a\,\delta_{u^2a}$, and the representation in $b$ is unique.

## 3. On every large ring, at almost every scale

**Notation.** Let $\operatorname{dist}$ be a metric for locally uniform convergence on $\mathfrak X$, and $\mathfrak H\subset\mathfrak X$ the set of functions (7) with all $p_0,M$ as stated there. $\mathfrak H$ is compact by weak compactness of $M$ on $[0,v_*]$, where mass at $u=0$ contributes zero for $b>0$.

**Output I.** Assume (R) only. Let $n_j\to\infty$ be large even cell numbers and $I_j\subset[0,\log n_j-2\log\log n_j]$ intervals with $|I_j|\to\infty$, where $|\cdot|$ is length.

1. For every $\delta>0$ the fraction of $s\in I_j$ with $\operatorname{dist}(\Psi_{n_j,e^{-s}},\mathfrak H)>\delta$ tends to zero.
2. For every $R<\infty$ and $\gamma>0$ the fraction of $s\in I_j$ with
$$
 \max_{|\sigma|\le R}\operatorname{dist}\big(\Psi_{n_j,e^{-s+\sigma}},\Psi_{n_j,e^{-s}}\big)>\gamma
$$
   tends to zero.
3. Both statements hold as $n\to\infty$ through all large even cell numbers with $[0,\log n]$ in place of $I_j$.

So the normalised, rescaled response cannot repeat an excursion of fixed amplitude and period over a fixed positive fraction of $[0,\log n]$ as $n\to\infty$.

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** Let $\mathbf m_j$ be the image of normalised length on $I_j$ under $s\mapsto\Psi_{n_j,e^{-s}}\in\mathfrak X$. Every weak limit $\mathbf m$ is invariant under all $\delta_\lambda$.
>
> **Proof.** The map is continuous and $\delta_{e^{-\sigma}}\Psi_{n,e^{-s}}=\Psi_{n,e^{-s-\sigma}}$. Shifting $I_j$ by $\sigma$ changes the averages of a bounded function by $O(|\sigma|/|I_j|)$. Each $\delta_\lambda$ is continuous on $\mathfrak X$.
>
> **⟨2⟩2.** $\mathbf m$ is carried by $\mathfrak M$.
>
> **Proof.** Let $U\supset\mathfrak M$ be open in $\mathfrak X$. If the claim $\Psi_{n_j,e^{-s}}\in U$ failed for some $s_j\in I_j$ with $s_j\to\infty$ along a subsequence, a further subsequence would converge outside $U$. It would satisfy (5), since $n_je^{-s_j}\ge(\log n_j)^2$ and $s_j\le\log n_j$. This contradicts the definition of $\mathfrak M$. So there is $s_U$ such that $\Psi_{n_j,e^{-s}}\in U$ for late $j$ and $s\in I_j$, $s\ge s_U$. The remaining part of $I_j$ has vanishing fraction.
>
> **⟨2⟩QED.** By H3–H4, $\mathbf m(\mathfrak H)=1$, so the $\mathbf m_j$-measure of the closed set $\{\operatorname{dist}(\cdot,\mathfrak H)\ge\delta\}$ tends to zero along the subsequence. Every subsequence has such a further one.

**⟨1⟩2.** Item 2 holds.

**Proof.** The function $D_R(F)=\max_{|\sigma|\le R}\operatorname{dist}(\delta_{e^\sigma}F,F)$ is continuous on $\mathfrak X$, since $(\sigma,F)\mapsto\delta_{e^\sigma}F$ is jointly continuous for locally uniform convergence and $[-R,R]$ is compact. It vanishes on $\mathfrak H$. As $\mathfrak H$ and $\mathfrak X$ are compact there is $\delta>0$ with $D_R\le\gamma$ wherever $\operatorname{dist}(\cdot,\mathfrak H)\le\delta$. Apply step 1 and $\delta_{e^\sigma}\Psi_{n,e^{-s}}=\Psi_{n,e^{-s+\sigma}}$.

**⟨1⟩QED.** Item 3 follows with $I_n=[0,\log n-2\log\log n]$.

**Proof.** The omitted part has length $2\log\log n=o(\log n)$. The sequence of sizes in steps 1–2 was arbitrary.

## 4. Reading the result

**Scope of the profile.** For a commuting interaction the profile is zero. If all excitations reached by the energy density have energy at least a fixed $g>0$, it is a constant $p_0$. For decoupled systems the profiles add, so several speeds occur. In H4 the measure $\nu_a$ describes the finite positive rescaled energies. The constant $p_0$ can come from excitations at much larger energies, and weight at rescaled energies tending to zero is not seen at fixed $b>0$.

**Two-point function.** Off the polynomial $k^2$, the nonlocal part of (1) is $-k^2\omega^2/(u^2k^2+\omega^2)$ integrated over $M$. With the convention $dk\,d\omega/(2\pi)^2$ its Fourier transform is a distribution, given for $x\ne0$ by the convergent integral
$$
 \int\frac{3u}{\pi}\,\operatorname{Re}\frac1{(x+iu\tau)^4}\,dM(u),
$$
with $x$ in blocks. At $x=0$ it may diverge if $M$ accumulates at $u=0$. A two-dimensional conformal theory of speed $u$ and central charge $c$ on both rays has energy two-point function $\frac{u^2c}{4\pi^2}\operatorname{Re}(x+iu\tau)^{-4}$. So $dc(u)=12\pi u^{-1}dM(u)$ reads as a positive measure of central charge over the speeds in $(0,v_*]$. Its total mass is not shown to be finite. For one such conformal component of mass $m$ in $M$ the Casimir amplitude in the units $a_n$ of part I would be $4\pi^2m$. No conformal field is constructed here, and no relation to the actual $a_n$ is proved.

**Relation to part I.** For a simple joint ground, in the notation there, $s_{m,n}=N^2\chi_n(2\pi m/N,0)$, where frequency zero means the limit $\omega\downarrow0$ at fixed $n$. So
$$
 c_n=\frac{N^2}{\rho_N-1}\Big[\chi_n\big(\tfrac{4\pi}N,0\big)-\rho_N\,\chi_n\big(\tfrac{2\pi}N,0\big)\Big]
$$
is the same response read at the size of the ring and at zero frequency. Part II controls most scales with $\varepsilon n/\log(1/\varepsilon)\to\infty$ and fixed $b>0$. Part I needs $\varepsilon n$ of order one and $b=0$.

**Related results.** In relativistic field theory the monotone quantity of Zamolodchikov, *JETP Lett.* **43** (1986) 730, uses rotation invariance and conservation of the stress tensor, and scale invariance implies conformal invariance under the hypotheses of Polchinski, *Nucl. Phys. B* **303** (1988) 226. These are for orientation and are not inputs. Here rotation invariance is replaced by reflection in two directions and a finite speed, and a mixture of speeds is allowed.

## 5. Open

- **Nontriviality.** Show $M\ne0$ under (H) and (G). Part I gives a positive lower bound for the second-mode response at the ring size only.
- **One speed.** If $M\ne0$, it is a point mass exactly when $\pi_1\pi_3=\pi_2^2$ in the limit. Nothing here forces this.
- **From the vacuum to the ring.** *Conjecture.* Assume (R), (H), (G) and that the profiles converge to one function (7) with $M=m\delta_u$ on most scales. Then the logarithmic means of $a_n$ and $c_n$ both tend to $4\pi^2m$. If so, the excess in part I vanishes in mean, and E of part I gives a dilation-fixed subsequential limit when $a_+<g_-$. In this case H4 suggests that $(\partial_\tau^2+u^2\partial_x^2)h$ has no two-point function in the vacuum at separated points. One would have to show that this local combination is also negligible on the ring ground state at the scale of the ring. Such an estimate concerns one state and needs no comparison of Hilbert spaces. For general $M$ the total mass is a poor variable, since it is unstable under changes near $u=0$.
- **Other densities.** The argument may extend to the density of another exactly conserved local charge. That needs a turned source construction with Hermitian insertions and its contact terms, and is not claimed.

## 6. Diagnostics

For the free hopping chain with $N=400$ blocks the values of $4\pi^2\chi_n(k,\omega)/a(k)$ at $k=2\pi m/N$ are as follows, against (7) with $u=\frac12$ block per unit time, $4\pi^2p_0=0.7742$, $4\pi^2M=0.5236$. That is $c=12\pi M/u=1.000$. The referee's band calculation gives the exact values $M=1/(24\pi)$ and $4\pi^2p_0=\pi(\sqrt2\log(1+\sqrt2)-1)$, and an independent sum reproduces the table.

| $\omega/\sqrt a$ | $m=4$ | $m=8$ | $m=16$ | (7) |
|---|---|---|---|---|
| 0.5 | 1.0199 | 1.0327 | 1.0370 | 1.0360 |
| 1 | 0.8722 | 0.8761 | 0.8728 | 0.8790 |
| 2 | 0.8011 | 0.7962 | 0.7717 | 0.8050 |

The deviations at small $m$ come from the ring and those at large $m$ from the lattice. This checks normalisations and is no evidence for the open points.
