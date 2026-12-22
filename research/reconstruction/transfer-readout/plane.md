# Which reflections of a transfer fixed point force one light cone?

*22 December 2026. PR149, plane part (PL1–PL5), by Claude Opus 5.6. Repaired after review. [Guide and status](README.md) · [Exact return](return.md) · [Circle part](circle.md)*

**Question.** A Wilsonian fixed point gives positive Euclidean amplitudes with marks. It names no Hamiltonian. Which of its own symmetries make the generator read off in one direction a relativistic one?

**Answer.** Reflection positivity in two perpendicular directions and in the direction halfway between them gives the exact spectral cone for the generator in that last direction. A square network of one positive face $F$ with $S(F)=F$ is reflection positive in both axis directions and both diagonals. Every regular, translation invariant scaling limit in which reflected products converge therefore has $|P|\le H$ in either reading, and bounded local operations at time zero commute outside the cone of unit speed. This is an upper bound on propagation. The constant functional on scalar marks satisfies every reflection with $H=P=0$. No rotation by a general angle is assumed. A local mark that is odd under the quarter turn, has the reflection parities stated in PL4 and scales with weight two has the two-point function of a holomorphic plus an antiholomorphic current. The same hypotheses without such a mark do not force rotation invariance.

| Output | Statement | Uses |
|---|---|---|
| PL1 | $H\ge\lvert P\rvert$ in the direction $t$ | reflections in $t$ and both diagonals |
| PL2 | commutation outside the unit light cone, density of half-plane marks | all four reflections |
| PL3 | the four reflections hold for a face with $F>0$, $S(F)=F$ | finite boxes, exact |
| PL4 | the vacuum waves of a turn-odd weight-two mark lie on the two rays, lower weights vanish | four reflections, one scale factor |
| PL5 | a scale covariant local example without rotation invariance or energy density | explicit |

The use of several reflections for analyticity goes back to the reconstruction theorems of Osterwalder and Schrader. We have not searched for an earlier statement of PL1 or PL4 in this form and make no claim of novelty.

## 1. Marked amplitudes on the plane

Points are $z=(t,x)\in\mathbb R^2$. Put
$$
 e_t=(1,0),\quad e_x=(0,1),\quad e_u=\tfrac1{\sqrt2}(1,1),\quad e_v=\tfrac1{\sqrt2}(1,-1),\qquad
 r_ez=z-2(z\cdot e)e .
$$
For $e\in\{e_t,e_x,e_u,e_v\}$ let $h_e=\{z:z\cdot e>0\}$, and write $r_t,h_t$ and so on. Two compact sets are *separated* if some line has them in its two opposite open sides.

**Data (M).** For each compact $K$ a complex vector space $\mathfrak M(K)$ of marks, isotone in $K$, with union $\mathfrak M$.

- Translations $\tau_a:\mathfrak M(K)\to\mathfrak M(K+a)$ form a linear group action.
- For pairwise separated $K_1,\dots,K_m$ there is an associative symmetric multilinear product $\mathfrak M(K_1)\times\dots\times\mathfrak M(K_m)\to\mathfrak M(K_1\cup\dots\cup K_m)$, compatible with $\tau$. A unit $1\in\mathfrak M(\varnothing)$ is included.
- For $e\in\{t,x,u,v\}$ there is an antilinear involution $\theta_e:\mathfrak M(K)\to\mathfrak M(r_eK)$ with $\theta_e\tau_a=\tau_{r_ea}\theta_e$, multiplicative on products.
- $S:\mathfrak M\to\mathbb C$ is linear, $S(\tau_aA)=S(A)$, $S(\theta_eA)=\overline{S(A)}$.

**(Reg)** For $A\in\mathfrak M(K)$, $B\in\mathfrak M(L)$ the function $a\mapsto S(A\,\tau_aB)$ is continuous where $K$ and $L+a$ are separated. For each of the four directions $e$ and each $\delta>0$ it is bounded by $C(1+|a|)^N$ on those $a$ for which a line perpendicular to $e$ separates $K$ from $L+a$ with distance at least $\delta$ on both sides.

**(RP$_e$)** $S(\theta_e(A)\,A)\ge0$ for every $A\in\mathfrak M(K)$ with $K\subset h_e$ compact.

These are amplitudes at finite separation. No operator, generator or spectrum is given.

**Reconstruction.** *Under (M), (Reg) and (RP$_e$) the form $\langle A,B\rangle_e=S(\theta_e(A)B)$ on $\mathfrak M(h_e)=\bigcup_{K\subset h_e}\mathfrak M(K)$ gives a Hilbert space $\mathcal H_e$ with classes $[A]_e$, a strongly continuous semigroup $e^{-sH_e}[A]=[\tau_{se}A]$ with $H_e\ge0$, and a commuting strongly continuous unitary group $V_e(y)[A]=[\tau_{ye^\perp}A]$, where $e^\perp$ is a unit vector perpendicular to $e$.*

**⟨1⟩1.** The form is Hermitian and positive semidefinite.

**Proof.** $\langle B,A\rangle_e=S(\theta_e(B)A)=S(\theta_e(\theta_e(A)B))=\overline{\langle A,B\rangle_e}$ by symmetry of the product and $\theta_e^2=1$. Positivity is (RP$_e$).

**⟨1⟩2.** Put $T(s)A=\tau_{se}A$ for $s\ge0$. Then $\langle A,T(s)B\rangle_e=\langle T(s)A,B\rangle_e$ and $\|T(s)A\|\le\|A\|$.

**Proof.** The first equality follows from $\tau_{-se}\theta_e=\theta_e\tau_{se}$ and invariance of $S$. Hence $\|T(s)A\|^2=\langle A,T(2s)A\rangle\le\|A\|\,\|T(2s)A\|$. If $\|A\|=0$ this gives $\|T(s)A\|=0$. Otherwise iterate to get $\|T(s)A\|\le\|A\|^{1-2^{-k}}\|T(2^ks)A\|^{2^{-k}}$. By (Reg) $\|T(2^ks)A\|^2=S(\theta_e(A)\tau_{2^{k+1}se}A)$ grows at most polynomially in $2^k$, so the last factor has upper limit at most one.

**⟨1⟩3.** $T$ and $V_e$ are strongly continuous on classes, and $V_e$ is isometric.

**Proof.** Expand $\|T(s)A-A\|^2$ and $\|V_e(y)A-A\|^2$ into values of $S$. The supports of $\theta_e(A)$ and of the translates of $A$ stay separated by $\{z\cdot e=0\}$ with positive distance. Use continuity in (Reg). Isometry holds since $r_e$ fixes $e^\perp$, so $\theta_e$ commutes with $\tau_{ye^\perp}$.

**⟨1⟩QED.** Contractions and isometries with these properties extend to $\mathcal H_e$. A strongly continuous semigroup of self-adjoint contractions has a nonnegative generator. The translations commute.

Write $V_e(y)=e^{iyP_e}$. For $e=t$ use $e^\perp=e_x$ and write $H,P$. For $e=x$ use $e^\perp=e_t$ and write $\hat H,\hat P$. This second pair is the *turned reading*.

## 2. Two perpendicular reflections give the cone between them

**Lemma T (flat tube).** *Let $h:\mathbb R^2\to\mathbb C$ be continuous. Suppose that for each real $\beta$ the function $h(\cdot,\beta)$ extends to a holomorphic function on $|\operatorname{Im}\alpha|<\pi/2$ bounded by $C$, and that for each real $\alpha$ the function $h(\alpha,\cdot)$ extends in the same way. Then $h$ extends to a holomorphic function on $\mathcal T=\{|\operatorname{Im}\alpha|+|\operatorname{Im}\beta|<\pi/2\}$ bounded by $C$.*

**⟨1⟩1.** Fix $0<\theta<\pi/2$ and $\varepsilon>0$, and put $h_\varepsilon=h\,e^{-\varepsilon(\alpha^2+\beta^2)}$ on $\mathbb R^2$. Its Fourier transform satisfies $|\widehat{h_\varepsilon}(k,l)|\le C_{\varepsilon,\theta}\,e^{-\theta\max(|k|,|l|)}$.

**Proof.** For fixed $\beta$ shift the $\alpha$ integral to $\operatorname{Im}\alpha=-\theta\operatorname{sgn}k$. The Gaussian controls the ends and has modulus $e^{-\varepsilon(\operatorname{Re}\alpha)^2+\varepsilon\theta^2}$ there. Integrating over $\beta$ gives the bound with $|k|$. Exchange the variables for $|l|$.

**⟨1⟩2.** $h_\varepsilon$ extends holomorphically to $\{|\operatorname{Im}\alpha|+|\operatorname{Im}\beta|<\theta\}$ and is bounded on each set $\{|\operatorname{Im}\alpha|+|\operatorname{Im}\beta|\le\theta'\}$, $\theta'<\theta$. For one real variable it agrees with the given one-variable extension.

**Proof.** For imaginary parts $\sigma,\rho$ the integrand of the inverse transform is bounded by a constant times $e^{-(\theta-|\sigma|-|\rho|)\max(|k|,|l|)}$, since $|k\sigma|+|l\rho|\le(|\sigma|+|\rho|)\max(|k|,|l|)$. This is integrable, locally uniformly. Inversion holds on $\mathbb R^2$ by continuity. Uniqueness in one variable gives the last statement.

**⟨1⟩3.** On $\{|\operatorname{Im}\alpha|+|\operatorname{Im}\beta|=\theta'\}$, $\theta'<\theta$, one has $|h_\varepsilon|\le Ce^{\varepsilon\theta'^2}$.

**Proof.** The imaginary part $(\sigma,\rho)$ is a convex combination $(1-\lambda)p_1+\lambda p_2$ of two adjacent points among $(\pm\theta',0),(0,\pm\theta')$. Apply the three lines theorem to $\zeta\mapsto h_\varepsilon\big((\alpha_0,\beta_0)+i((1-\zeta)p_1+\zeta p_2)\big)$ on $0\le\operatorname{Re}\zeta\le1$. It is bounded there by ⟨1⟩2. On each boundary line one variable is real and the other has imaginary part $\pm\theta'$, so the given bounds apply with the Gaussian factor at most $e^{\varepsilon\theta'^2}$.

**⟨1⟩QED.** The functions $h_\varepsilon e^{\varepsilon(\alpha^2+\beta^2)}$ agree for all $\varepsilon$ by uniqueness and define the extension of $h$. At a fixed point let $\varepsilon\downarrow0$ in ⟨1⟩3. Let $\theta\uparrow\pi/2$.

**Theorem PL1.** *Assume (M), (Reg), (RP$_t$), (RP$_u$) and (RP$_v$). Then the joint spectrum of $(H,P)$ on $\mathcal H_t$ lies in $\{|p|\le E\}$.*

**⟨1⟩1.** Let $K\subset W=\{t>|x|\}$ be compact, $A\in\mathfrak M(K)$, and $a=a_ue_u+a_ve_v$. The function $f(a)=S(\theta_t(A)\,\tau_aA)$ is defined if $a_u\ge0$ or $a_v\ge0$. There is $C$ with the following property. For each real $a_v$ the function $a_u\mapsto f(a)$ extends from $a_u>0$ to a holomorphic function on $\operatorname{Re}a_u>0$ bounded by $C$. The same holds with $u,v$ exchanged.

**Proof.** $W=\{z\cdot e_u>0,\ z\cdot e_v>0\}$ and $r_tW=-W$. If $a_u\ge0$ then $\{z\cdot e_u=0\}$ separates $r_tK$ from $K+a$, whatever $a_v$ is. Put $A'=\theta_u\theta_tA$. Its support $r_ur_tK$ lies in $h_u$. Hence for $a_u\ge0$
$$
 f(a)=S(\theta_u(A')\,\tau_aA)=\langle[A']_u,\ e^{-a_uH_u}V_u(a_v)[A]_u\rangle_u ,
$$
with $e_u^\perp=e_v$. This is bounded by $\|[A']_u\|\,\|[A]_u\|$ and extends to $\operatorname{Re}a_u>0$ with the same bound. For $v$ use $\theta_v\theta_tA$. Take the larger constant.

**⟨1⟩2.** $f$ extends to a holomorphic function bounded by $C$ on $\{|\arg a_u|+|\arg a_v|<\pi/2\}$.

**Proof.** Apply Lemma T to $h(\alpha,\beta)=f(e^\alpha e_u+e^\beta e_v)$, using ⟨1⟩1 and continuity from (Reg).

**⟨1⟩3.** For each $t>0$ the function $x\mapsto f(t,x)$, $|x|<t$, extends to a holomorphic function on the disk $|x|<t$ bounded by $C$.

**Proof.** Here $a_u=(t+x)/\sqrt2$ and $a_v=(t-x)/\sqrt2$. With $w=x/t$, $|w|<1$, the arguments of $1+w$ and $1-w$ have opposite signs or vanish. So the sum of their absolute values is $|\arg\frac{1+w}{1-w}|$, which is less than $\pi/2$ because $\operatorname{Re}\frac{1+w}{1-w}>0$. Use ⟨1⟩2.

**⟨1⟩4.** Let $\mu$ be the joint spectral measure of $(H,P)$ at $[A]_t$. Then $\int e^{-tE}\cosh(tp)\,d\mu\le C$ for all $t>0$.

> **⟨2⟩1.** $f(t,x)=\int e^{-tE+ixp}d\mu(E,p)$ for $t>0$ and real $x$.
>
> **Proof.** $K\subset W\subset h_t$, so $f(t,x)=\langle[A]_t,e^{-tH}e^{ixP}[A]_t\rangle_t$.
>
> **⟨2⟩2.** Fix $t$ and let $\nu$ be the image under $p$ of $e^{-tE}\mu$. For $0<\varrho<t$ and $k\ge0$ one has $\int p^{2k}d\nu\le(2k)!\,C\varrho^{-2k}$.
>
> **Proof.** The characteristic function $\chi(x)=\int e^{ixp}d\nu$ agrees near $0$ with the holomorphic function of ⟨1⟩3. A characteristic function with a derivative of order $2k$ at zero has finite moment of order $2k$, equal to $(-1)^k\chi^{(2k)}(0)$, by induction and Fatou's lemma applied to symmetric second differences. Use Cauchy's estimate on $|x|=\varrho$.
>
> **⟨2⟩QED.** For $0\le y<\varrho$ the series $\sum y^{2k}\int p^{2k}d\nu/(2k)!$ converges. Its sum is $\int\cosh(yp)d\nu$, the mean of the holomorphic extension at $\pm iy$, hence at most $C$. Let $\varrho\uparrow t$ and then $y\uparrow t$ by monotone convergence.

**⟨1⟩5.** $\mu$ is supported in $\{|p|\le E\}$.

**Proof.** The constant $C$ does not depend on $t$. For $\delta>0$, ⟨1⟩4 gives $\tfrac12e^{t\delta}\mu\{|p|-E\ge\delta\}\le C$ for all $t>0$. Let $t\to\infty$, then $\delta\downarrow0$.

**⟨1⟩QED.** Let $B\in\mathfrak M(K)$ with $K\subset h_t$ compact. For $s$ large $K+se_t\subset W$, and $[\tau_{se_t}B]_t=e^{-sH}[B]_t$. Its spectral measure is $e^{-2sE}$ times that of $[B]_t$, so both have the same support. By ⟨1⟩5 the spectral projection of $\{|p|>E\}$ kills every $[B]_t$. These classes are dense.

**Remarks.** The argument uses only the frame $\{e_u,e_v\}$ and the direction halfway between. Rotating it by $45°$ or $90°$ gives the cone for $(\hat H,\hat P)$ from (RP$_x$), (RP$_u$), (RP$_v$), and for the generators in the directions $u,v$ from (RP$_t$), (RP$_x$) and the reflection in the direction itself. A decoupled layer with speed $s$ has $H\ge s|P|$ sharp and turned speed $1/s$. Both cones together leave only $s=1$. The diagonal reflections already exclude $s\ne1$ because they exchange the axes.

## 3. The light cone for operations

**Inputs.** Use (M), (Reg) and all four conditions (RP). A *time-zero operation* in a compact $J\subset\mathbb R$ is a mark $A\in\mathfrak M(\{0\}\times J)$ for which
$$
 \langle[B']_t,a[B]_t\rangle_t=S(\theta_t(B')\,A\,B)\qquad(B,B'\in\mathfrak M(h_t))
$$
defines a bounded operator $a$ on $\mathcal H_t$.

**Theorem PL2.** *(i) For every $y_0\in\mathbb R$ the classes $[B]_t$ with $B$ supported in $\{t>0,\ x<y_0\}$ are dense in $\mathcal H_t$. The same holds for $\{x>y_0\}$.*

*(ii) Let $a,c$ be time-zero operations in $J,J'$ with $\sup J<\inf J'$, and $r=\inf J'-\sup J$. Then $[a,e^{i\sigma H}ce^{-i\sigma H}]=0$ for $|\sigma|<r$.*

**⟨1⟩1.** (i) holds.

**Proof.** Let $\psi$ be orthogonal to the stated classes and let $B$ have compact support in $\{t>2\delta\}$. Then $[\tau_{ye_x}B]=e^{iyP}e^{-\delta H}[\tau_{-\delta e_t}B]$. By PL1 $\|e^{iyP}e^{-\delta H}\|\le1$ for complex $y$ with $|\operatorname{Im}y|\le\delta$, and $y\mapsto\langle\psi,[\tau_{ye_x}B]\rangle$ is holomorphic for $|\operatorname{Im}y|<\delta$. It vanishes for real $y$ near $-\infty$, hence identically. Such $[B]$ are dense. Reflect the argument for the other side.

**⟨1⟩2.** Translate so that $\sup J<0$ and $\inf J'>\rho$ for a given $\rho<r$. Let $B,B'$ be supported in $\{t>\varepsilon,\ x<0\}$, $\varepsilon>0$. Put $L=\theta_t(B')AB$ and $g(s)=S(L\,\tau_{se_t}C)$ for real $s$, where $C$ is the mark of $c$. Then $g$ extends to a bounded holomorphic function on $|\operatorname{Im}s|<\rho$.

**Proof.** $L$ is supported in $\{x<0\}$ and $C$ in $\{x>\rho\}$. In the turned reading
$$
 g(s)=\langle[\theta_xL]_x,\ e^{-\rho\hat H}e^{is\hat P}[\tau_{-\rho e_x}C]_x\rangle_x .
$$
By PL1 for the $x$ direction $|\hat P|\le\hat H$. So $e^{-\rho\hat H}e^{is\hat P}$ has norm at most one for $|\operatorname{Im}s|\le\rho$ and is weakly holomorphic inside.

**⟨1⟩3.** With $\xi=[B']_t$, $\eta=[B]_t$, for $0<s<\varepsilon$
$$
 g(s)=\langle\xi,a\,e^{-sH}c\,e^{sH}\eta\rangle,\qquad
 g(-s)=\langle e^{sH}\xi,\,c\,e^{-sH}a\,\eta\rangle .
$$

**Proof.** For $0<s<\varepsilon$ the mark $\tau_{se_t}C$ lies between time zero and the support of $B$. Its action on $[\tau_{-se_t}B]_t=e^{sH}\eta$ is that of $c$. Then the semigroup by $s$ and $a$ follow. For negative times it lies between $\theta_t(B')$ and time zero. Take adjoints.

**⟨1⟩4.** For $|\sigma|<\rho$ one has $\langle\xi,a\,e^{-i\sigma H}ce^{i\sigma H}\eta\rangle=\langle\xi,e^{-i\sigma H}ce^{i\sigma H}a\,\eta\rangle$.

**Proof.** Write $\eta=e^{-\varepsilon H}\eta_1$ and $\xi=e^{-\varepsilon H}\xi_1$. The function $g_+(s)=\langle\xi,ae^{-sH}ce^{-(\varepsilon-s)H}\eta_1\rangle$ is bounded and continuous on $0\le\operatorname{Re}s\le\varepsilon$ and holomorphic inside. So is $g_-(s)=\langle\xi_1,e^{-(\varepsilon+s)H}ce^{sH}a\eta\rangle$ on $-\varepsilon\le\operatorname{Re}s\le0$. By ⟨1⟩3 they agree with $g$ on the real intervals, hence on the parts of $|\operatorname{Im}s|<\rho$ on their sides. Both therefore have the boundary value $g(i\sigma)$ at $s=i\sigma$.

**⟨1⟩QED.** The vectors $\xi,\eta$ in ⟨1⟩4 are dense by ⟨1⟩1, applied with the additional shift $e^{-\varepsilon H}$, whose range is dense. The operators are bounded. Let $\rho\uparrow r$ and replace $\sigma$ by $-\sigma$.

No bound on the range of $H$, on nested commutators or on a microscopic speed enters. Equal-time commutativity was not assumed either.

## 4. One face supplies the four reflections

**Inputs.** Let $\mathcal C$ be a unitary fusion category and $u$ a symmetrically self-dual object with the common cup of [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). Unoriented planar diagrams of $u$ with coupons are then isotopy invariant on the sphere, and a closed diagram has a value in $\operatorname{End}(1)=\mathbb C$. Let $S$ be the quarter turn of [A24 §1](../../turned-strip.md#1-the-cut) with $S(1)=RR^*$. Let $u\ne0$ and
$$
 F\in\operatorname{End}(uu),\qquad F=F^*>0,\qquad S(F)=F .
$$
For even $N$ let $\Lambda_N=\{(i,j):i,j\in\{-N+\frac12,\dots,N-\frac12\}\}$, placed at $ie_u+je_v$. Put $F$ at every point, its four legs along $\pm e_u,\pm e_v$, with the two legs of positive $t$ component as outputs. Join neighbours. On each side of the box join the $2N$ free legs in adjacent pairs, starting from a corner. A *lattice mark* in a set $R$ of vertices replaces the vertices in $R$ by any morphism with the same boundary legs. Let $Z_N(A)$ be the value of the closed diagram with mark $A$.

**Theorem PL3.** *$Z_N(1)>0$. For each $e\in\{t,x,u,v\}$ and each lattice mark $A$ in $\Lambda_N\cap h_e$ one has $Z_N(\theta_e(A)A)\ge0$, where $\theta_e$ reflects the diagram and takes adjoints of coupons.*

*Consequently let $S_\infty$ be a pointwise limit of the normalised functionals $Z_N(\cdot)/Z_N(1)$, invariant under lattice translations. Suppose a functional $S$ as in (M), (Reg) is a scaling limit of $S_\infty$ in the following sense. For each $e$ and each $A\in\mathfrak M(h_e)$ there are finite linear combinations $A_\epsilon$ of lattice marks at spacing $\epsilon\downarrow0$, supported on the positive side of the lattice symmetry line through the origin perpendicular to $e$, such that $S_\infty(\theta_e(A_\epsilon)A_\epsilon)\to S(\theta_e(A)A)$. Then $S$ obeys all four conditions (RP).*

**⟨1⟩1.** The box with its boundary cups and the coupon $F$ at every vertex is invariant under the four maps $\theta_e$.

**Proof.** $\theta_t$ replaces $F$ by $F^*=F$. The other reflections are $\theta_t$ followed by a rotation by a multiple of $90°$. They replace $F$ by $S^k(F^*)=F$. The set $\Lambda_N$ and the pairing of the free legs on the sides are invariant. For $e=u,v$ the centre of a side lies between two pairs because $N$ is even.

**⟨1⟩2.** (RP$_e$) holds on the box for $e=u,v$.

**Proof.** Extend $Z_N$ linearly in the mark. The line $z\cdot e=0$ contains no vertex and meets no boundary cup. It crosses $2N$ strands. The half diagram on the side $h_e$ with mark $A$ is a morphism $\Psi_A:1\to u^{2N}$, and the reflected half is $\Psi_A^*$. So $Z_N(\theta_e(A)A)=\Psi_A^*\Psi_A\ge0$ in $\operatorname{End}(1)$.

**⟨1⟩3.** (RP$_e$) holds on the box for $e=t,x$.

**Proof.** For $e=t$ the line passes through the vertices with $i=-j$, each with two legs on either side. It meets no boundary cup, because at the two corners it separates the last free leg of one side from the first free leg of the next. Write $F=F^{1/2}F^{1/2}$ at these vertices and cut between the factors. The two halves are adjoint, so the value is again $\Psi_A^*\Psi_A$, with $F^{1/2}$ included in $\Psi_A$. For $e=x$ rotate the picture by $90°$ and use $S(F)=F>0$.

**⟨1⟩4.** $Z_N(1)>0$.

**Proof.** In ⟨1⟩3 for $e=t$ the vector $\Psi_1$ is built from the cups on the two lower sides, which give a nonzero vector, by applying the invertible maps $F$ and $F^{1/2}$ tensored with identities, inserting further cups on the way. Each cup insertion is injective. So $\Psi_1\ne0$.

**⟨1⟩QED.** Fix $e$ and a mark in the open half plane. For large $N$ it lies in the box. Its value in $S_\infty$ is a limit of nonnegative numbers. Translation invariance moves the reflection line to any parallel line through a plaquette centre. The assumed convergence of the reflected products gives (RP$_e$) for $S$.

**What is assumed.** The existence of a translation invariant limit $S_\infty$ and of the scaling limit is part of the hypothesis. Neither uniqueness nor independence of the boundary is claimed. When phases coexist there can be several limits, or mixtures. PL3 needs no spectral estimate. For example $F=1+RR^*$ qualifies at every loop weight, and so does every nearby Hermitian $F$ with $S(F)=F$. Nothing in the proof distinguishes a critical network from a massive one. The reflections give a cone and do not give criticality.

## 5. The mark that measures energy

The first variation of a fixed network under a stretch of time against space is odd under the quarter turn, since the turn exchanges the two directions. On the lattice take a path of faces with $S(F_\vartheta)=F_{-\vartheta}$. Then $S(\dot F_0)=-\dot F_0$ exactly.

**Inputs.** Use (M), (Reg), all four conditions (RP), and a mark $X\in\mathfrak M(\{0\})$ with
$$
 \theta_tX=\theta_xX=X,\qquad \theta_uX=\theta_vX=-X .
$$
Its mean vanishes, because $\theta_tX=X$ makes $S(X)$ real and $\theta_uX=-X$ makes it imaginary. Put $f(a)=S(X\,\tau_aX)$ for $a\ne0$. Write $z=t+ix=re^{i\varphi}$.

**Theorem PL4.** *(i) Suppose $f(t,0)\le Ct^{-2\Delta}$ for all $t>0$ with $\Delta>0$. Then on each circle $f$ is a finite sum $\sum_{|k|\le\Delta/2}c_k(r)e^{4ik\varphi}$. If $\Delta<2$ then $f=0$.*

*(ii) Suppose $f(\lambda a)=\lambda^{-4}f(a)$ for all $a\neq0$ and **one** $\lambda>1$. Then for some $c_+,c_-\ge0$*
$$
 f(a)=\frac{c_+}{z^4}+\frac{c_-}{\bar z^4}.
$$

**⟨1⟩1.** For $t>0$, $f(t,x)=\int e^{-tE+ixp}d\mu(E,p)$ with a positive measure $\mu$ on $\{|p|\le E\}$ and $\int e^{-tE}d\mu<\infty$. The same holds for $-f$ in the frame of $e_u$. Moreover $f$ is invariant under rotation of $a$ by $90°$.

**Proof.** For $\varepsilon>0$ let $\mu_\varepsilon$ be the spectral measure of $[\tau_{\varepsilon e_t}X]_t$. Then $f(2\varepsilon+t,x)=\int e^{-tE+ixp}d\mu_\varepsilon$, and $\mu=e^{2\varepsilon E}\mu_\varepsilon$ is independent of $\varepsilon$. Its support is given by PL1. In the $u$ frame $S(\theta_u(\tau_{\varepsilon e_u}X)\,\tau_a\tau_{\varepsilon e_u}X)=-f(a+2\varepsilon e_u)$, and PL1 applies with the reflections $t,x,u$. Finally $f(r_ta)=\overline{f(a)}$ and $f(r_ua)=\overline{f(a)}$, because the two signs from $\theta_uX=-X$ cancel. The product $r_tr_u$ is a rotation by $90°$.

**⟨1⟩2.** For fixed $r$ the function $G_r(\varphi)=f(re^{i\varphi})$ extends to an entire function of period $\pi/2$, and
$$
 |G_r(\varphi_1+i\chi)|\le f\big(re^{-|\chi|}\cos\varphi_1,\,0\big)\qquad(|\varphi_1|\le\pi/4).
$$

**Proof.** For $|\operatorname{Re}\varphi|<\pi/2$ put $G_r(\varphi)=\int e^{-r\cos\varphi\,E+ir\sin\varphi\,p}d\mu$. With $\varphi=\varphi_1+i\chi$ the real part of the exponent is $-r\cos\varphi_1(E\cosh\chi+p\sinh\chi)\le-r\cos\varphi_1\,e^{-|\chi|}E$, since $|p|\le E$. So the integral converges, is holomorphic and obeys the bound. By ⟨1⟩1 $G_r(\varphi+\pi/2)=G_r(\varphi)$ on a real interval, hence on the overlap of the strips. This gives the periodic continuation.

**⟨1⟩3.** The first statement of (i) holds.

**Proof.** The Fourier coefficient $c_k(r)$ of period $\pi/2$ may be computed on the line $\operatorname{Im}\varphi=\chi$. By ⟨1⟩2 it is at most $C_re^{2\Delta|\chi|+4k\chi}$ in modulus. For $4|k|>2\Delta$ let $\chi\to-\infty\cdot\operatorname{sgn}k$.

**⟨1⟩4.** If $\Delta<2$ then $f=0$.

**Proof.** Only $k=0$ remains, so $f(re^{i\varphi})=c_0(r)$. RP$_t$ gives $f(r,0)\ge0$. RP$_u$ gives $-f(re_u)\ge0$. Hence $c_0=0$.

**⟨1⟩5.** Under (ii), $f(t,0)\le Ct^{-4}$. Put $X_\pm=\frac r2e^{\pm\chi}$. Then for all $X_\pm>0$
$$
 g(X_+,X_-):=G_r(i\chi)=\int e^{-X_+(E+p)-X_-(E-p)}d\mu
   =\frac{A(w)}{X_+^4}+\frac{B(w)}{X_-^4}+\frac{D(w)}{X_+^2X_-^2},\quad w=X_+X_-,
$$
with continuous $A,B,D$ satisfying $A(\lambda^2w)=A(w)$ and likewise $B,D$.

**Proof.** The bound follows from scaling and compactness of $[1,\lambda]$. Use (i) with $\Delta=2$. At $\varphi=i\chi$ the sum is $c_0+c_1e^{-4\chi}+c_{-1}e^{4\chi}$ with $e^{2\chi}=X_+/X_-$ and $r^2=4w$. Set $A=w^2c_1$, $B=w^2c_{-1}$, $D=w^2c_0$. Scaling of $f$ gives $c_k(\lambda r)=\lambda^{-4}c_k(r)$.

**⟨1⟩6.** $A$ and $B$ are nonnegative constants.

**Proof.** At $X_-=1$ the function $X\mapsto g(X,1)=B(X)+D(X)X^{-2}+A(X)X^{-4}$ is nonincreasing, since $E+p\ge0$, and nonnegative. The last two terms tend to zero as $X\to\infty$. So $B(X)$ has a limit there. Periodicity makes $B$ equal to it. Exchange the variables for $A$.

**⟨1⟩7.** $D\ge0$.

**Proof.** Let $X_-\to\infty$ at fixed $X_+$. Then $\int_{\{E=p\}}e^{-X_+(E+p)}d\mu=A/X_+^4$ by dominated convergence. In the same way $\int_{\{E=-p\}}e^{-X_-(E-p)}d\mu=B/X_-^4$. The point $E=p=0$ has no mass since $g\to0$ when both variables grow. Subtract. The remaining part of $\mu$, on $\{E>|p|\}$, is positive and its transform is $D(w)/w^2$.

**⟨1⟩8.** $D\le0$.

**Proof.** By ⟨1⟩1 the measure of $-f$ in the $u$ frame is positive and supported in the cone. Its transform is $-G_r(\frac\pi4+i\chi)=-c_0+c_1e^{-4\chi}+c_{-1}e^{4\chi}$, because $e^{4ik\pi/4}=(-1)^k$. This is the expression of ⟨1⟩5 with $D$ replaced by $-D$. Apply ⟨1⟩7 to it.

**⟨1⟩QED.** Thus $c_0=0$, $c_1=16A/r^4$ and $c_{-1}=16B/r^4$. Since $\bar z^{-4}=r^{-4}e^{4i\varphi}$, this is (ii) with $c_-=16A$ and $c_+=16B$. Steps ⟨1⟩3–4 give (i).

**Corollary PL4′.** *Under (ii) the measure of $X$ in the $t$ reading lives on $E=|p|$. Hence $(H^2-P^2)[\tau_{\varepsilon e_t}X]_t=0$ for every $\varepsilon>0$. If $X$ is nonzero in the sense that $f\ne0$, at least one of $c_\pm$ is positive.*

**Proof.** By ⟨1⟩7 and $D=0$ the part of $\mu$ with $E>|p|$ vanishes.

So the nonzero waves created by $X$ on the vacuum all move at speed one. In the continuum this replaces a fitted speed. The weight in PL4 is a scaling law of the mark itself. It does not follow from the space integral of $X$ being the generator, since a derivative term integrates to zero. Four further points remain outside PL4. It is a statement on a two-point function, and chirality of the operator $X$ itself needs a separating vacuum and domain control. It is a statement about the plane vacuum. It does not supply the mark. It does not say that the mark integrates to $H$.

## 6. What the reflections alone do not give

**Proposition PL5.** *Let $\Delta>4$ and $\varepsilon>0$. The Gaussian amplitudes of a real scalar mark $\phi$ with*
$$
 S(\phi\,\tau_a\phi)=r^{-2\Delta}(1+\varepsilon\cos8\varphi),\qquad \theta_e\phi=\phi ,
$$
*satisfy all four conditions (RP) and are covariant under every dilation. The commutator function of $\phi$ vanishes at spacelike separation. The amplitudes are not invariant under rotations. No nonconstant Wick polynomial in $\phi$ and its derivatives has weight two.*

**⟨1⟩1.** The two-point function is reflection positive in the direction $t$.

**Proof.** With $\alpha=E+p$, $\beta=E-p$ one has $tE-ixp=\frac12(\bar z\alpha+z\beta)$. For $a,b>0$ and $\operatorname{Re}z>0$
$$
 z^{-a}\bar z^{-b}=\frac{2^{-a-b}}{\Gamma(a)\Gamma(b)}\int_0^\infty\!\!\int_0^\infty
     e^{-(\bar z\alpha+z\beta)/2}\,\alpha^{b-1}\beta^{a-1}\,d\alpha\,d\beta .
$$
Here $r^{-2\Delta}$ has $a=b=\Delta$, and $r^{-2\Delta}\cos8\varphi=\frac12(z^{4-\Delta}\bar z^{-4-\Delta}+z^{-4-\Delta}\bar z^{4-\Delta})$ has exponents $a,b=\Delta\mp4>0$. All measures are positive.

**⟨1⟩2.** It is reflection positive in the other three directions.

**Proof.** $\cos8\varphi$ is invariant under $\varphi\mapsto\varphi+\pi/4$ and $\varphi\mapsto-\varphi$. So the function looks the same in all four frames.

**⟨1⟩3.** The Gaussian functional is reflection positive.

**Proof.** The form on $n$-fold products splits into orthogonal symmetric tensor powers of the one-particle form after Wick ordering in the half plane, and symmetric powers of a positive form are positive. For $A$ in the open half plane Wick ordering of $\theta_e(A)$ and $A$ separately is allowed, because the mutual contractions are the form of ⟨1⟩1–2.

**⟨1⟩4.** The commutator function vanishes for $|x|>|\tau|$, where $\tau$ is real time.

**Proof.** It is the difference of the boundary values of the two-point function at $t=\pm0+i\tau$. Each term of the function is $(z\bar z)^{-b}z^{-(a-b)}$ with $a-b$ an integer. At $t=i\tau$ one has $z\bar z=x^2-\tau^2>0$ and $z=i(\tau+x)\ne0$. So the function is continuous there and the two boundary values agree.

**⟨1⟩QED.** Dilation covariance and the failure of rotation invariance are read off. The weight of a Wick monomial of degree $m\ge1$ with derivatives is at least $m\Delta>4$.

At $\varepsilon=0$ the same field has a positive-energy theory on the circle, with one-particle energies $\Delta+k$ of multiplicity $k+1$ in units of one harmonic. Its heat is trace class and
$$
 s^2\log\operatorname{Tr}e^{-sD}=s^2\sum_{j\ge1}\frac{e^{-sj\Delta}}{j(1-e^{-sj})^2}\ \longrightarrow\ \zeta(3)\qquad(s\downarrow0).
$$
It has an exact transfer semigroup, rotations, exact dilation identities between circles and local fields with products. It has no nonconstant weight-two Wick mark. Its circle traces are not covariant under the quarter turn, since [RT3](return.md#3-what-the-closed-traces-already-decide) would then bound $\log\operatorname{Tr}e^{-sD}$ by $C/s$. This is why the interface imposes the turn and a local energy mark separately.
