# Local fields on the cluster labels

*15 December 2026. W53. Written by Sol from an argument by GPT-6.3 Astra, with an independent reading at integration. [Checks and review](reviews/cluster-fields.md).*

**Question.** Can one physical arc operator act as the same charge-invariant CAR polynomial on all the cluster labels? Can a unitary in that arc cycle the twists?

**Answer.** Both operations have bounded lattice realisations that converge on the joint label space together with their adjoints. A buffer distinguishes the cluster phases with exponentially small error. Preserving particle number modulo the cluster length leaves the diagram outside the operator sites unchanged. Reading the same phases coherently cancels the nonlocal part of a flux insertion.

## 1. Inputs and claim

Take the cluster input of [W51](cluster-gap.md), a unitary fusion category, a simple object $B$, a site $Y=1\oplus B$, an even $q\ge2$ and an isometry $\beta\colon1\to B^q$ with
$$
\rho=\max_{0<a<q}\big\|(1_{B^a}\otimes\beta^*\otimes1_{B^{q-a}})(\beta\otimes\beta)\big\|<1 .
$$
Use the neutral ring $K_n=\mathrm{Hom}(1,Y^n)$ and its positive rotation $U$ from [A1–A2](annulus-lattice.md). For $p\in q\mathbb N_{>0}$, let $C_p$ be the positive bend of the occupied word, $w_{p,h}=C_p^h\beta^{\otimes p/q}$ for $0\le h<q$, and $\zeta=e^{2\pi i/q}$. Write
$$
\mathcal N_{p,r}=\Big\|\sum_h\zeta^{rh}w_{p,h}\Big\|,\qquad
\chi_{p,r}=\mathcal N_{p,r}^{-1}\sum_h\zeta^{rh}w_{p,h},\qquad r\in\mathbb Z/q .
$$
The labels of [W52](cluster-spectrum.md) use $2q\mid n$, $u_r\equiv r/q\bmod1$ in $(-1/2,1/2]$, and stable modes $|j|<n/8$ with $\varepsilon=\pm1,\ j\in\mathbb Z+\frac12$. Their momenta and twists are
$$
\kappa=\frac{\varepsilon\pi}{2}+\frac{2\pi(j+u_r)}n,\qquad
\gamma_r=-\zeta^{-r},\qquad e^{i\kappa n}=\overline{\gamma_r}.
$$
The reference is the increasing wedge of modes with $n\kappa/(2\pi)=-n/4+1/2+u_r,\ldots,n/4-1/2+u_r$. Near either edge this fills precisely $\varepsilon j<0$. The full label Fock space $\mathcal F_r$ has finite flips from this reference, in the order of W52, and the relative charge $Q=\sum\delta$, where $\delta=1$ for a creation and $-1$ for an annihilation. Put $\mathcal H_r=\{Q\in q\mathbb Z\}$ and $\mathcal H=\bigoplus_r\mathcal H_r$. Write $F_{n,r}$ for transcription of stable flips to the orbital Fock space and $D_{n,r}e_J=\iota_J\chi_{|J|,r}$ for dressing an ordered position wedge, where $\iota_J$ inserts vacancies off $J$. Use $D_{n,r}=0$ for counts below a fixed $p_0$ and outside $q\mathbb Z$. The common transcription $T_n$ is $D_{n,r}F_{n,r}$ on $\mathcal H_r$. The estimates below give a uniform choice of $p_0$.

For a chart $O$ of length less than $2\pi$ with lift $\widetilde O\subset\mathbb R$, use CAR over $L^2(\widetilde O,dx/(2\pi))\otimes\mathbb C^2$. Its representation $\pi_r$ on $\mathcal F_r$ sends a creation test $(\phi,\varepsilon)$ to the creation operator with coefficients $\widehat\phi(j+u_r)$ on that branch, with $\widehat\phi(\omega)=\int\phi(x)e^{-i\omega x}\,dx/(2\pi)$. Annihilation is the adjoint. Fourier completeness on an interval of length $2\pi$ gives the isometric one-particle map. A charge-invariant polynomial is fixed by the gauge action multiplying creators by $\zeta$ and annihilators by $\bar\zeta$. Equivalently it is a sum of monomials of charge divisible by $q$, by averaging over the gauge group. Denote by $\pi_O$ the joint action of such elements on $\mathcal H$.

**W53.** For every charge-invariant polynomial $A$ of compactly supported smooth chart tests there is one uniformly bounded family $A_n$ of physical arc operators with
$$
\|(A_nT_n-T_n\pi_O(A))\xi\|+\|(A_n^*T_n-T_n\pi_O(A)^*)\xi\|\longrightarrow0
\qquad(\xi\in\mathcal H).
$$
For a polynomial the support lies in a fixed compact subarc of $O$ for large $n$. Every element of $\mathrm{CAR}(O)^{\mathbb Z_q}$ has such a bounded realisation with supports inside $O$, with a compact subarc allowed to depend on $n$. The chart action is independent of the lift and covariant for the rotation $R_x=e^{-ixJ}$, where $J=\sum\delta(j+u_r)$. Every nonempty open arc contains a compact subarc supporting a family of lattice unitaries converging in the same sense to a unitary $\Theta_g$ sending $\mathcal H_r$ onto $\mathcal H_{r+1}$ for all $r$. It commutes with the joint charge-invariant chart action on arcs outside that subarc. For any specified chart of length less than $2\pi$ the transition of $g$ and the supporting subarc can be chosen in its complementary interior.

## 2. Cutting and distinguishing clusters

For $l\ge2q$ and $0\le s<q$, let $t=(l-s)\bmod q$ in $\{0,\ldots,q-1\}$ and set
$$
v_s^l=1_{B^s}\otimes\beta^{\otimes(l-s-t)/q}\otimes1_{B^t}\colon B^{s+t}\to B^l .
$$
When $s\ne s'$, take disjoint pairs of consecutive whole $\beta$ blocks of $v_{s'}^l$. In each pair there is one whole block of $v_s^l$ crossing its middle. The product of projections onto these latter blocks fixes $v_s^l$. On $v_{s'}^l$ each test applies the contraction defining $\rho$ to its own pair. The number of pairs is at least $l/(2q)-2$, so $\|(v_s^l)^*v_{s'}^l\|\le C e^{-cl}$, with some $c>0$ also when $\rho=0$. Thus the row map $V^l=(v_0^l,\ldots,v_{q-1}^l)$ from the sum of their domains has Gram matrix $1+O(e^{-cl})$ in operator norm. For all sufficiently large $l$ its polar isometry gives entries $\widetilde v_s^l$ with mutually orthogonal ranges and $\|\widetilde v_s^l-v_s^l\|\le C e^{-cl}$.

Naturality across the bend [W11, Step 1](hopping.md#3-proofs) gives
$$
w_{p,h}=(1_{B^h}\otimes\beta^{\otimes(p/q-1)}\otimes1_{B^{q-h}})C_q^h\beta .
$$
In particular $C_p^q w_{p,0}=w_{p,0}$ by moving one whole block around the cut. In a seam-free arc let $i,l,k$ be the counts before, in and after the arc, with $l\ge2q$. Set $s=(h-i)\bmod q$, $t=(l-s)\bmod q$ in $\{0,\ldots,q-1\}$, and $p'=i+s+t+k$. Then
$$
w_{p,h}=(1_{B^i}\otimes v_s^l\otimes1_{B^k})w_{p',h}. \tag{1}
$$
Indeed the removed whole blocks are among the displayed copies of $\beta$ between the two pieces of the bent cluster when $h>0$, and among the ordinary blocks of $\beta^{\otimes p/q}$ when $h=0$. If the arc contains the entire word then $w_{p',h}=C_q^h\beta$ for $h>0$, and $w_{0,0}=1$ for $h=0$. In particular $|\langle w_{p,h},w_{p,h'}\rangle|\le C e^{-cp}$ for $h\ne h'$, by (1) with $l=p$. This gives $\mathcal N_{p,r}/\sqrt q=1+O(e^{-cp})$, uniformly in $r$, and the $p\ge p_0$ vectors $\chi_{p,r}$ have distinct bend eigenvalues $\zeta^{-r}$. Thus the transcriptions are contractions and asymptotically isometric. For bounded families we can prove convergence on finite labels, multiply limits, and recover adjoint convergence from forward convergence when the lattice operators and the limit are unitary. These facts are the norm and product estimates of [W33, Lemma 0](dimer-twist.md#2-results).

## 3. One operator for all twists

Take a seam-free arc made of a left buffer $R$ followed by operator sites $O_n$. Let $P_b=1_{\{N_R\ge b\}}$, with $b\ge p_0,2q$ large enough for the polar construction. For a finite orbital CAR operator $A$ on $O_n$ preserving count modulo $q$, take its ordered occupation matrix $A_{TS}$. It is even because $q$ is even, so the same matrix acts on the entire wedge at fixed outside occupation without an outside sign. For each buffer occupation $L$ with $|L|\ge b$ and each $S\subset O_n$, set $W_{L,S,s}=\iota_{L\cup S}\widetilde v_s^{|L|+|S|}$, using the slot isometry on this arc alone. Define
$$
\mathcal L(A)=\sum_{L,s,S,T}A_{TS}W_{L,T,s}W_{L,S,s}^* .
$$
The nonzero matrix entries have $|S|\equiv|T|\bmod q$, so $W_{L,S,s}$ and $W_{L,T,s}$ have the same domain. Their ranges for distinct triples are orthogonal. Hence $\mathcal L$ is a contractive $*$-homomorphism into a corner of the categorical arc algebra.

Let $D_h$ dress an orbital position with $w_{p,h}$ instead of $\chi_{p,r}$, with the same count cutoff. For a good buffer, fix the outside positions on both sides and the buffer occupation $L$. The residue of $|S|$ is fixed because $p$ is divisible by $q$. Equation (1) uses the same $s,t$ and same outer vector on this block for every $S$. Replacing $v$ by $\widetilde v$ therefore transports $A$ exactly on the modified vectors. The map from the block coefficients $x=(x_S)$ to the unmodified categorical vector differs from the modified map by at most $C e^{-cb}\|x\|_2$. Indeed the slot ranges of the differences are orthogonal in $S$ and the common outer vector has norm one. Both maps and $\mathcal L(A)$ preserve the fixed outside and buffer occupations, so different blocks have orthogonal outputs. It follows that $\|(\mathcal L(A)D_h-D_h A)P_b\|\le 2Ce^{-cb}\|A\|$. Summing the $q$ phases with coefficients $\zeta^{rh}/\sqrt q$ gives the same bound up to a fixed factor. Normalising this sum costs at most $C e^{-cb}\|A\|$ because the normalising multiplier differs from one by $C e^{-cb}$ on both the input and the output of $AP_b$, which retain the buffer. Altogether
$$
\max_{r}\max_{X\in\{A,A^*\}}\|(\mathcal L(X)D_{n,r}-D_{n,r}X)P_b\|\le C e^{-cb}\|A\|. \tag{2}
$$
All orbital norms in (2) are on $p\equiv0\bmod q$. The bound is uniform in the number of operator sites, as in [W27, item 3](dimer-local.md#2-results).

For large $n$, each stable orbital word contains all the filled plane waves with $|\kappa|\le\pi/8$, at least $n/9$ modes in each twist. This holds since the stable window stays within $\pi/4+O(n^{-1})$ of the edges. Thus every stable orbital vector is a fixed wedge of these waves times another vector. The Gram determinant bound of [W27, item 4](dimer-local.md#2-results) gives, on this span,
$$
\|(1-P_b)\Phi\|\le e^{b/2-(1-e^{-1})|R|/18}\|\Phi\|.
$$
Choosing $b=\lfloor |R|/64\rfloor$ and $|R|\to\infty$, $|R|/n\to0$, makes the errors in (2) and off $P_b$ exponentially small in $|R|$. The same choices will be used for a phase gate.

## 4. Charts and rotations

Let $y\in\{0,\ldots,n-1\}$ and $\hat y=y+wn$ be the site representative of the chosen lift. The sampled test is zero outside the chart, and inside it set
$$
\phi^{(r,\varepsilon)}_n(y)=n^{-1/2}\gamma_r^w e^{i\varepsilon\pi\hat y/2}\phi(2\pi\hat y/n).
$$
For $u_\kappa(y)=n^{-1/2}e^{i\kappa y}$, $\overline{u_\kappa(y)}=\overline{\gamma_r}^{\,w}\overline{u_\kappa(\hat y)}$, so the coefficient against $u_\kappa$ is the lifted Riemann sum for $\widehat\phi(j+u_r)$ on the same branch. On the other branch the sum has the extra factor $(-1)^{\hat y}$ and tends to zero by pairing consecutive sites. The norm squared tends to $\int|\phi|^2\,dx/(2\pi)$, so Parseval controls the tails after restricting to finitely many modes of the target branch. In detail the squared norm off these lattice modes is the total norm squared minus the squared coefficients in them, which tends to the corresponding Fourier tail. Each fixed finite mode test intertwines $F_{n,r}$ on finite labels once all the modes concerned are stable. The CAR norm $\|a^\#(v)\|=\|v\|$ then gives convergence for creators and annihilators on the full label Fock spaces, and hence for finite products and their adjoints. Shifting the lift by $2\pi$ and translating the tests multiplies creators by $\gamma_r$ and annihilators by $\bar\gamma_r$, both before and after the limit. Since $\gamma_r^q=1$, the invariant chart action descends.

On a chart inside the reference interval the sampled polynomial is the same orbital operator for all $r$. On its finite-dimensional test span the Gram matrix of the samples converges to the chart Gram matrix by Riemann sums on each branch and alternating sums between branches. In an orthonormal basis of this span, polar normalisation changes the samples by $o(1)$ in norm and keeps their supports. The polar isometry induces an isometric CAR map, so the resulting $A_n^{\rm orb}$ has norm $\|A\|$. Place its operator sites and left buffer in a compact subarc of the chart. Apply (2), its sparse-buffer bound, and the field limits to $\mathcal L(A_n^{\rm orb})$. This proves the joint limit there, including adjoints, with $\|\mathcal L(A_n^{\rm orb})\|\le\|A\|$. At finitely many smaller sizes one may use the zero arc operator.

For general charts, W11 represents $U$ on the $r$-dressed words by $\Gamma(s_{\gamma_r})$, where $s_{\gamma_r}e_{n-1}=\gamma_r e_0$. The reference wedge has shift eigenvalue $e^{-i\pi u_r}$, since its sum of momenta is $\pi u_r$. For any integers $d_n\in2q\mathbb Z$ with $2\pi d_n/n\to x$, the reference phase raised to $d_n$ is one. The relative contribution of the Fermi momenta is one too, since $4\mid d_n$. Thus $U^{d_n}$ converges along $T_n$ to $R_x=e^{-ixJ}$ together with its adjoint. This rotation group is strongly continuous by its action on the orthonormal labels. $J$ is integral on $\mathcal H$ because $Q\in q\mathbb Z$, every $j$ is half-integral and $q$ is even.

The exact chart rotation adds $\gamma_r^a$ to a one-particle coefficient when its base site crosses the seam $a$ times. Its lifted site increases by $d_n$, and its winding index changes from $w$ to $w+a$, giving the same phase. The test is translated by $2\pi d_n/n$. The carrier changes by $e^{-i\varepsilon\pi d_n/2}=1$. In the limit $R_x$ acts by the corresponding translated tests, since it multiplies creation coefficients by $e^{-ix(j+u_r)}$. To realise a polynomial through the seam, translate its chart into the reference interval, realise the translated tests there, and conjugate physically by $U^{d_n}$ with $2\pi d_n/n$ tending to the reverse translation. A2 moves the supporting arc exactly, with the original compact margins containing the small translation error for large $n$. The label product rule proves the claimed limit and its adjoint.

The smooth invariant polynomials are norm dense in the chart fixed-point CAR algebra by finite gauge averaging. For a general invariant element choose polynomials converging in norm with norms bounded by $\|A\|+1$. For the $m$th polynomial take its physical realisation beyond a size threshold at which the two errors on the first $m$ members of the joint label basis are at most $1/m$. Increasing the thresholds and using each realisation up to the next threshold gives the bounded family for $A$, by norm approximation and density of the finite labels.

## 5. A local unitary that cycles the twists

Choose a compact subarc $[a,b]\subset(0,2\pi)$ inside the desired open arc. Let $g=e^{i\theta}$ with $\theta=-2\pi/q$ before $a$, $\theta=0$ after $b$ on the reference interval, and a smooth transition inside. Extend by $\theta(x+2\pi)=\theta(x)+2\pi/q$, so $g=e^{ix/q}e^{if(x)}$ with $f$ smooth, real and periodic. Put $c_n=\exp(-\frac i2\sum_y f(2\pi y/n))$.

The orbital operator $c_n\Gamma(g_n)$, with $g_n(y)=g(2\pi y/n)$, converges along $F_{n,r},F_{n,r+1}$ to a charge-preserving unitary on the full Fock labels. Here are the two steps. The smooth factor is the exponential of $i(d\Gamma(f_n)-\frac12\sum_y f_n(y))$, normal ordered against every reference since each fills $n/2$ plane waves. The proof of [W33, item 2](dimer-twist.md#3-proofs) uses only a sea of $n/2$ consecutive modes, the two edges and agreement of CAR signs on fixed flips. For a Fourier shift by $m$ at most $|m|$ modes go each way across the sea. Hence on at most $l$ flips the normal-ordered generator has norm bound $\sum_m(l+2|m|)|\widehat f(m)|$, and adds at most two flips. For a trigonometric truncation the limit on finite labels is exact once all affected modes near the edges are stable. Fourier tails in the same bound and the small-time exponential series on the flip spaces give the unitary limit and its adjoint by the argument there. The second factor $\Gamma(e^{ix/q})$ raises absolute momenta by $2\pi/(qn)$. It sends the source reference wedge to the target reference wedge with unchanged mode labels for $u_{r+1}=u_r+1/q$ when this belongs to $(-1/2,1/2]$. At $u_r=1/2$, the representative wraps and $j$ rises by one on both branches. The shifted reference is the target reference with $(-,1/2)$ removed and $(+,1/2)$ added, with factor $-1$ in the word $a^*_{+,1/2}a_{-,1/2}\Omega_{r+1}$, from $n/2-1$ wedge transpositions. Applying each shifted word to the shifted reference and using the CAR gives an exact signed bijection of fixed labels for large $n$, with preservation of relative charge in both directions. The combined unitary limits on $\bigoplus_r\mathcal F_r$ restrict to a unitary $\Theta_g$ on $\mathcal H$.

To implement this limit locally, start a buffer at a site $y_0$ tending in angle to a point of $(a,b)$. For a good buffer occupation use the polar isometries of §2 on its occupied word. Define $Z_n=\zeta^s$ on each range of $\widetilde v_s$ and $1$ on the remaining range, also using $1$ on sparse occupations. This is a unitary in the buffer algebra. By (1) its action on $w_{p,h}$ differs from multiplication by $\zeta^{h-i}$, $i=N_{<y_0}$, by at most $C e^{-c\lfloor |R|/64\rfloor}$ on good occupations. Indeed $v_s$ is within that error of its polar isometry and $Z_n-\zeta^s$ has norm at most two. Summing phases sends $\chi_{p,r}$ to $\zeta^{-i}\chi_{p,r+1}$ up to the same order, including the normalisation ratio $1+O(e^{-cp})$. This bound holds in each good occupation block, and on sparse buffers the error is bounded by two. Orthogonality of occupations and §3 show exponential smallness on the stable spans.

Multiply $Z_n$ by $c_n$ and by the onsite phases $g_n(y)\zeta^{[y<y_0]}$ on $B$, with phase $1$ on vacancies. The onsite product has support in $[a,b]$, as does the buffer for large $n$. Its factor $\zeta^i$ cancels the phase in $Z_n$, leaving the operator $D_{n,r+1}c_n\Gamma(g_n)F_{n,r}$ up to the preceding error on $\mathcal H_r$. The resulting physical unitaries converge along the common $T_n$ to $\Theta_g$, and their adjoints converge by unitarity.

On a lifted chart outside the transition subarc $g=s$ for some $s\in\langle\zeta\rangle$. At a site of winding $w$, $g_n(y)=\zeta^{-w}s$, so $g_n\phi^{(r,\varepsilon)}_n=s\phi^{(r+1,\varepsilon)}_n$ exactly, including the wrap $r=q-1$ to $0$. Orbital conjugation therefore multiplies creation tests by $s$ and annihilation tests by $\bar s$, and fixes the joint action of the invariant polynomial in the limit. Gauge invariance also removes these phases when the chart lift is changed. The complementary interior of any chart of length less than $2\pi$ contains a seam-free compact subarc in which to choose the transition.

## References and scope

The results use the rotation and arc algebras of [A1–A2](annulus-lattice.md), [W11](hopping.md) items 1–2 and naturality, the occupancy estimate of [W27](dimer-local.md) item 4, and the orbital convergence argument of [W33](dimer-twist.md) item 2 and Lemma 0. Only the input and label conventions of W51 and W52 are needed here. The arguments concern bounded operators on the label space. The [reconstruction proof](cluster-net.md) identifies the interval algebra and uses the conformal action of W52. No numerical diagnostics are used in the proof.
