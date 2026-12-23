# When do two diagonal readings of a square torus force marks to commute?

*PR166, abstract part (DP1–DP2.2) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Lattice part](lattice.md) · [Extensions](extensions.md)*

**Question.** Marks and one heat semigroup live on a circle. What property of the torus amplitudes makes marks on disjoint arcs commute at shifted real times, without a bound of momentum by energy?

**Answer.** It suffices that the amplitude of one moving mark is analytic in each of the two light coordinates $t\pm x$ separately, as far as the other marks leave room, and that the arcs are shorter than both gaps between them. The window is explicit. It is a short window, below the cone of slope one. For longer arcs a further hypothesis (A0) is used, and without it not even commutation at equal time is shown.

**Mechanism.** A mark $c$ beside $a$ has free room in $t+x$ and in $t-x$, though it passes $a$ in time. A flat-tube lemma joins the two analytic functions into one that passes through equal time. A commutant argument replaces irreducibility.

This file uses no fusion category, vacuum, lattice or limit. The [lattice part](lattice.md) supplies its hypotheses, on the whole limit space and on each puncture space. The space $\mathcal H$ below may be either.

## 1. DP1. One domain from two strips

**Input.** Positive numbers $g_1^\pm,g_2^\pm$, $G_i=g_i^-+g_i^+$, $Q=(-g_1^-,g_1^+)\times(-g_2^-,g_2^+)$, and a continuous $h:Q\to\mathbb C$. For each real $\beta$ the function $h(\cdot,\beta)$ extends to a holomorphic function bounded by $C$ on the vertical strip over $(-g_1^-,g_1^+)$, and the same holds with the variables exchanged.

**Output DP1.** *(i) $h$ extends to a holomorphic function bounded by $C$ on the set of pairs $(\zeta_1,\zeta_2)$ in the product of the strips with*
$$
 \chi_1(\zeta_1)+\chi_2(\zeta_2)<\tfrac\pi2,\qquad
 \chi_i(\zeta)=\arctan\frac{\sinh(\pi|\operatorname{Im}\zeta|/G_i)}{\sin(\pi(\operatorname{Re}\zeta+g_i^-)/G_i)} .            \tag{1}
$$
*(ii) Let $g_1^-=g_2^+$, $g_1^+=g_2^-$ and $G=G_1$, and let $u_0>0$ satisfy $\sinh(\pi u_0/G)=\sin(\pi g_1^-/G)$. There is an $h$ as in the input that has no holomorphic extension to a neighbourhood of $(iu_0,iu_0)$. This point satisfies (1) with equality.*

**⟨1⟩1.** $a_i(\zeta)=\log\tan\frac{\pi(\zeta+g_i^-)}{2G_i}$ maps the $i$th strip biholomorphically onto $|\operatorname{Im}a|<\frac\pi2$ and the real interval onto $\mathbb R$, and $|\operatorname{Im}a_i|=\chi_i$.

**Proof.** $\tan$ maps $0<\operatorname{Re}w<\frac\pi2$ biholomorphically onto the right half-plane, and $\tan(p+iq)=\frac{\sin2p+i\sinh2q}{\cos2p+\cosh2q}$.

**⟨1⟩2.** (i) holds.

**Proof.** In the variables $a_1,a_2$ this is [PL1, Lemma T](../transfer-readout/plane.md#2-two-perpendicular-reflections-give-the-cone-between-them).

**⟨1⟩3.** (ii) holds.

**Proof.** Put $z=a_1+a_2$ and $h=(z-\frac{i\pi}2)^{1/2}(z+i\pi)^{-1}$. If one of $a_1,a_2$ is real, then $|\operatorname{Im}z|<\frac\pi2$, and there $h$ is holomorphic and bounded. At $\zeta_1=\zeta_2=iu$, $u>0$, the arguments of the two tangents are $w$ and $\frac\pi2-\bar w$. So $a_2=-\overline{a_1}$ and $z=2i\chi_1(iu)$. At $u=u_0$ this is $\frac{i\pi}2$, a branch point of $h$, and $\zeta_1\mapsto z$ has nonzero derivative there.

**⟨1⟩QED.** Steps 2 and 3.

## 2. DP2. Commutation from diagonal readings

**Coordinates.** $\mathbb T=\mathbb R^2/\mathbb Z^2$ has points $(t,x)$. Put $\xi=t+x$ and $\eta=t-x$, both defined modulo one. A displacement by $(\alpha,\beta)$ in $(\xi,\eta)$ moves $t$ by $\frac{\alpha+\beta}2$ and $x$ by $\frac{\alpha-\beta}2$. The *shadows* of a set are its images under $\xi$ and $\eta$.

**Input (N).** $\mathcal H$ is a separable Hilbert space. $D$ is self-adjoint and bounded below with $\operatorname{Tr}e^{-sD}<\infty$ for all $s>0$. $V(y)$, $y\in\mathbb R$, is a strongly continuous unitary group commuting with $D$. For each open arc $I$ with $|I|<\frac12$, $\mathfrak M(I)\subset B(\mathcal H)$ is a set of *marks*. It contains $1$, is closed under adjoints and isotone, and $V(y)\mathfrak M(I)V(y)^*=\mathfrak M(I+y)$.

Products of marks need not be marks. No commutation, irreducibility, vacuum or bound relating $V$ to $D$ is assumed.

**Notation.** $b(y)=V(y)bV(y)^*$, $b_{[v]}=e^{ivD}be^{-ivD}$, $c_u=e^{-iuD}ce^{iuD}$.

**Patterns.** A *cluster* is a finite list of marks at distinct times inside a box, which is a closed time interval times a closed arc. A *pattern* is a set of two or three clusters. It is *clear* if the $\xi$-shadows of the boxes are pairwise disjoint and so are the $\eta$-shadows. If all times differ, $\Phi$ is the trace over $\mathcal H$ of the marks in time order, later marks to the right, with $e^{-sD}$ across each interval $s$. The total time is one.

**Input (DR), diagonal readings.** *Take a clear pattern in which one cluster is a single mark $c$. Let $g_\xi^\pm,g_\eta^\pm>0$ be the distances from its shadows to the nearest other shadow above and below. Let $f(\alpha,\beta)$ be $\Phi$ with $c$ displaced by $(\alpha,\beta)$. It is defined at those points of $Q=(-g_\xi^-,g_\xi^+)\times(-g_\eta^-,g_\eta^+)$ where the displaced time is no time of another mark. For every closed rectangle $Q'\subset Q$ there are $C$ and a continuous $h$ on $Q'$ with $h=f$ where $f$ is defined, such that $h(\cdot,\beta)$ and $h(\alpha,\cdot)$ extend holomorphically with bound $C$ to the vertical strips over the sides of $Q'$.*

Only two kinds of patterns are used below: $\{b^*\},\{b\}$ and $\{a\},\{c\},X$ with one cluster $X$.

**Time-saturated algebras.** For $0<w<\frac12$ let $N^{(w)}$ be the von Neumann algebra generated by all $b_{[v]}$, $v\in\mathbb R$, $b\in\mathfrak M(I)$, $|I|<w$. For an arc $K$ with $|K|<\frac12$ let $N(K)$ be generated by those with $\bar I\subset K$. Put $N^{(0)}=\bigcap_{w>0}N^{(w)}$.

These contain all time translates, so they are not local algebras. They are auxiliary.

**Output DP2.** *Assume (N) and (DR).*

*(i) For every mark $b$ the map $y\mapsto e^{-D/4}b(y)e^{-D/4}$ is real analytic on $\mathbb R$ in Hilbert–Schmidt norm.*

*(ii) $N(K)=N^{(|K|)}$ for every arc $K$ with $|K|<\frac12$.*

*(iii) Let $a\in\mathfrak M(I)$, $c\in\mathfrak M(J)$ with $\bar I\cap\bar J=\varnothing$, let $r_1,r_2$ be the lengths of the two gaps, and let $0<w<\min(r_1,r_2)$ with $a,c\in N^{(w)}$. Put $G_w=r_1+r_2-w$. Then $[a,c_u]=0$ for all real $u$ with*
$$
 \sinh^2(\pi u/G_w)<\sin(\pi r_1/G_w)\,\sin(\pi r_2/G_w).                                                        \tag{2}
$$
*(iv) If $a,c\in N^{(0)}$, then $[a,c_u]=0$ for*
$$
 |u|<\tau(r_1,r_2):=\frac G\pi\operatorname{arsinh}\sin\frac{\pi r_1}G,\qquad G=r_1+r_2 .                          \tag{3}
$$
*With $r=\min(r_1,r_2)$ one has $\frac2\pi\operatorname{arsinh}(1)\,r\le\tau<r$ and $r-\tau\le\frac{\pi^2r^3}{3G^2}$. The window (2) lies in $|u|<\sqrt{r(r-w)}$.*

The hypothesis of (iv) for all marks is

- **(A0)** every mark lies in $N^{(0)}$. Equivalently, $N^{(w)}$ does not depend on $w$.

**When (iii) applies without (A0).** By definition $a,c\in N^{(w)}$ if $|I|,|J|<w$. So a suitable $w$ exists if
$$
 \max(|I|,|J|)<\min(r_1,r_2).
$$
Then the right side of (2) is positive and the window is nonempty. If this inequality fails and nothing more is known of $a$ and $c$, then (iii) says nothing, and $[a,c]=0$ is not asserted even for $u=0$.

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Let $b\in\mathfrak M(I)$, $w=|I|$, $k(y)=\operatorname{Tr}(b^*e^{-D/2}b(y)e^{-D/2})$. Then $k$ extends holomorphically to a neighbourhood of $0\in\mathbb C$.
>
> **Proof.** The pattern $b^*$ at time $0$, $b$ at time $\frac12$ is clear, and all four distances are $\frac12-w$. For small real $y$, $k(y)=h(y,-y)$. Use (DR) on a smaller closed square and DP1(i).
>
> **⟨2⟩2.** Put $B=e^{-D/4}be^{-D/4}$, and let $m$ be the spectral measure at $B$ of the unitary group $X\mapsto V(y)XV(y)^*$ on Hilbert–Schmidt operators. Then $\int e^{2\pi\rho|q|}dm(q)<\infty$ for some $\rho>0$.
>
> **Proof.** $V$ commutes with $D$, so $k(y)=\langle B,V(y)BV(y)^*\rangle=\int e^{2\pi iyq}dm(q)$. A characteristic function that is holomorphic near zero has finite exponential moments, by the argument of PL1 ⟨1⟩4 ⟨2⟩2.
>
> **⟨2⟩QED.** So $y\mapsto V(y)BV(y)^*=e^{-D/4}b(y)e^{-D/4}$ extends to a holomorphic Hilbert–Schmidt valued function on $|\operatorname{Im}y|<\rho/2$.

**⟨1⟩2.** Let $\mathcal M$ be a von Neumann algebra with $e^{ivD}\mathcal Me^{-ivD}=\mathcal M$ for all real $v$. Every $z\in\mathcal M'$ lies in the ultraweakly closed span of operators $z_\nu\in\mathcal M'$, $\nu\in\mathbb R$, with $e^{-sD}z_\nu=e^{-s\nu}z_\nu e^{-sD}$ for all $s\ge0$.

**Proof.** Let $z_\nu$ keep the entries of $z$ between eigenspaces of $D$ with $E_{\rm out}-E_{\rm in}=\nu$. It is the weak limit of the averages of $e^{-iv\nu}e^{ivD}ze^{-ivD}$ over $|v|\le T$, as in [PR154.6 ⟨1⟩2](../rectangular-traces/analyticity.md#g-pr1546-analytic-time-dependence-excludes-locality). So $z_\nu\in\mathcal M'$. Let $\varrho$ be trace class with $\operatorname{Tr}(\varrho z_\nu)=0$ for all $\nu$. The function $v\mapsto\operatorname{Tr}(\varrho e^{ivD}ze^{-ivD})$ is a uniform limit of trigonometric polynomials, because $\varrho$ is a trace-norm limit of finite matrices in an eigenbasis of $D$. Its Bohr coefficients are $\operatorname{Tr}(\varrho z_\nu)=0$. So it vanishes, and $\operatorname{Tr}(\varrho z)=0$. Use the bipolar theorem.

**⟨1⟩3.** (ii) holds.

**Proof.** Let $w=|K|$. $N(K)\subset N^{(w)}$ is clear, and $N(K)$ is invariant under $e^{ivD}\cdot e^{-ivD}$. Let $z\in N(K)'$ be one of the operators $z_\nu$ of ⟨1⟩2, let $b\in\mathfrak M(I)$ with $|I|<w$, and put $B(y)=e^{-D/4}b(y)e^{-D/4}$. Then
$$
 e^{-D/4}[z,b(y)]e^{-D/4}=e^{-\nu/4}zB(y)-e^{\nu/4}B(y)z .
$$
The right side is real analytic in $y\in\mathbb R$ by (i). There is an open interval of $y$ with $\overline{I+y}\subset K$, where the left side vanishes. So it vanishes for all $y$. The heat is injective with dense range, hence $[z,b(y)]=0$. Conjugation by $e^{ivD}$ multiplies $z$ by a phase, so $[z,b(y)_{[v]}]=0$ for all $v$. By covariance these operators generate $N^{(w)}$. With ⟨1⟩2, $N(K)'\subset N^{(w)\prime}$.

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** Let $\ell=|I|$ and choose the origin so that $I=(-\ell,0)$ and $J=(r_1,r_1+|J|)$. For small $\varepsilon>0$ put
> $$
> k=\tfrac{1-\ell}2,\qquad K=(k-\tfrac w2,k+\tfrac w2),\qquad t_*=\tfrac{1-\ell-w}2-2\varepsilon .
> $$
> Let $X$ consist of marks $b_1,\dots,b_m$ of arcs with closure in $K$ at times $t_1<\dots<t_m$ in $(t_*-\varepsilon,t_*+\varepsilon)$. The pattern $\{a\text{ at }0\},\{c\text{ at }0\},X$ is clear. The distances of $c$ are at least
> $$
> g_\xi^-=r_1,\quad g_\xi^+=r_2-w-3\varepsilon,\qquad g_\eta^-=r_2,\quad g_\eta^+=r_1-w-3\varepsilon .
> $$
>
> **Proof.** The $\xi$-shadow of $X$ lies in $(1-\ell-w-3\varepsilon,\,1-\ell-\varepsilon)$. Its image under $-\eta=x-t$ lies in $(\varepsilon,\,w+3\varepsilon)$. For $a$ and $c$, at time $0$, both images are $I\equiv(1-\ell,1)$ and $J$, and $r_1+|J|=1-\ell-r_2$. Raising $\eta$ lowers $-\eta$, so $g_\eta^+$ is the room of $c$ towards $X$ in the second image. Since $1-\ell\ge r_1+r_2>2w$, also $0<t_*-\varepsilon$ and $t_*+\varepsilon<1$.
>
> **⟨2⟩2.** Let $u$ satisfy (2) and let $\varepsilon$ be small. Then $C=ac_u-c_ua$ satisfies
> $$
> \operatorname{Tr}\big(C\,e^{-t_1D}b_1e^{-(t_2-t_1)D}b_2\cdots b_me^{-(1-t_m)D}\big)=0 .                       \tag{4}
> $$
>
> **Proof.** A displacement of $c$ in time by $\sigma$ is $(\alpha,\beta)=(\sigma,\sigma)$. Decrease each of the four numbers in ⟨2⟩1 by $\varepsilon$. The rectangle with the new sides has its closure in the $Q$ of (DR). Apply (DR) on this closure and DP1 on its interior. There $G_1=G_2=G':=G_w-5\varepsilon$. At $\alpha=\beta=iv$ condition (1) reads $\arctan A_1+\arctan A_2<\frac\pi2$ with $A_i=\frac{\sinh(\pi|v|/G')}{\sin(\pi(r_i-\varepsilon)/G')}$, that is $A_1A_2<1$. By (2) this holds for all $|v|\le|u|$ if $\varepsilon$ is small, depending on $r_1,r_2,w,u$ and not on $m$. So $h(\sigma,\sigma)$ is holomorphic on an open rectangle around $i[-|u|,|u|]$. For small real $\sigma>0$ it equals $\Phi_+(\sigma)=\operatorname{Tr}(ae^{-\sigma D}ce^{-(t_1-\sigma)D}b_1\cdots b_me^{-(1-t_m)D})$. For small $\sigma<0$ it equals $\Phi_-(\sigma)=\operatorname{Tr}(ce^{\sigma D}ae^{-t_1D}b_1\cdots b_me^{-(1-t_m+\sigma)D})$. Near $\operatorname{Re}\sigma=0$ each $\Phi_\pm$ is holomorphic on its side and continuous up to the line, since one heat factor stays trace class and $e^{-\zeta D}$ is strongly continuous for $\operatorname{Re}\zeta\ge0$. So $\Phi_+(iu)=h(iu,iu)=\Phi_-(iu)$. Inserting $\sigma=iu$ gives (4).
>
> **⟨2⟩3.** $\operatorname{Tr}(Ce^{-D/2}We^{-D/2})=0$ for every $W\in N(K)$.
>
> **Proof.** The left side of (4) is holomorphic in $(t_1,\dots,t_m)$ for $0<\operatorname{Re}t_1<\dots<\operatorname{Re}t_m<1$, and continuous up to points where inner real parts coincide. It vanishes on an open set of real points, hence everywhere there. At $t_i=\frac12-iv_i$ the product after $C$ is $e^{-D/2}(b_1)_{[v_1]}\cdots(b_m)_{[v_m]}e^{-D/2}$. Marks include $1$ and adjoints, so the span of the products $(b_1)_{[v_1]}\cdots(b_m)_{[v_m]}$ is a unital star algebra. It is ultraweakly dense in $N(K)$, and the functional is normal.
>
> **⟨2⟩QED.** $a,c\in N^{(w)}$, which is invariant under $e^{ivD}\cdot e^{-ivD}$, and $N^{(w)}=N(K)$ by (ii). So $C\in N(K)$ and $W=C^*$ is allowed. Then $\|e^{-D/4}Ce^{-D/4}\|_2^2=0$ and $C=0$.

**⟨1⟩5.** (iv) holds.

**Proof.** Let $w\downarrow0$ in (iii). In the limit the two sines in (2) agree. For the bounds put $\psi(s)=\operatorname{arsinh}\sin s$ on $[0,\frac\pi2]$. Then $\psi'(s)=\frac{\cos s}{\sqrt{1+\sin^2s}}$ is decreasing with $\psi'(0)=1$, so $\psi$ is concave and $\frac2\pi\psi(\frac\pi2)s\le\psi(s)\le s$. With $y=\sin^2s$, $\psi'(s)=\sqrt{\frac{1-y}{1+y}}\ge1-y\ge1-s^2$. Integrate, and put $s=\pi r/G$. Here $s>0$, so $\psi(s)<s$ and $\tau<r$. In (2) the sine of the larger gap equals $\sin\frac{\pi(r-w)}{G_w}$, since $r_1+r_2-w=G_w$. With $\sin z\le z$ and $\operatorname{arsinh}z\le z$ this gives the last claim.

**⟨1⟩QED.** Steps 1, 3, 4, 5. The equivalence in (A0): if every mark lies in every $N^{(w)}$, then $N^{(w')}\subset N^{(w)}$ for all $w,w'$, since $N^{(w)}$ is invariant under time translation. The converse is clear.

## 3. DP2.1. A sufficient condition for (A0) on one space

**Input.** (N) on a space $\mathcal H$ with $D\ge0$ and $\ker D=\mathbb C\Omega$. For every $w>0$ the vectors $e^{-s_0D}b_1e^{-s_1D}\cdots b_ke^{-s_kD}\Omega$, with marks $b_i$ of arcs shorter than $w$ at any place and $s_i\ge0$, span a dense subspace.

**Output DP2.1.** *$N^{(w)}=B(\mathcal H)$ for every $w$. In particular (A0) holds.*

**⟨1⟩1.** Let $z\in N^{(w)\prime}$ be one of the operators $z_\nu$ of DP2 ⟨1⟩2. If $\nu\ne0$ then $z=0$, and if $\nu=0$ then $z$ is a scalar.

**Proof.** If $\nu<0$ then $z\Omega=0$, since $D\ge0$. If $\nu=0$ then $z\Omega=\lambda\Omega$. Replace $z$ by $z-\lambda$. Now $z$ kills $\Omega$, commutes with the marks in question and passes through $e^{-sD}$ up to a factor. So it kills a dense set. If $\nu>0$ use $z^*$.

**⟨1⟩QED.** By DP2 ⟨1⟩2, $N^{(w)\prime}=\mathbb C$.

**Where this can be used.** The input is preparation from the vacuum by arbitrarily short arcs. In the limit $\bigoplus_p\mathcal H_p$ of the [lattice part](lattice.md#3-dp5-the-limit-on-the-circle) the marks and $D$ commute with the puncture projections, and at least two punctures survive. So the input fails there for the whole space, and so does the output. It has to be asked of one $\mathcal H_p$ with the restricted marks and with $D$ shifted by its least eigenvalue there. The shift changes neither $N^{(w)}$ nor any $c_u$. The application considered here is to the vacuum on the unit space $\mathcal H_1$. If the input holds there, (A0) and the window (3) hold **on $\mathcal H_1$**. This gives nothing on the other $\mathcal H_p$. Each of them would need its own simple ground and preparation, or (A0) as a separate hypothesis. The input is not derived for any limit of DP5.

## 4. DP2.2. Short marks in arcs of any length

**Input.** (N) and (DR). Arcs $I,J$ with disjoint closures and gaps $r_1,r_2$, and $0<w<\min(r_1,r_2,\frac12)$. For an arc $K$ let $R_w(K)$ be the von Neumann algebra generated by all $\mathfrak M(K')$ with $\bar K'\subset K$ and $|K'|<w$. The lengths of $I$ and $J$ are otherwise arbitrary.

**Output DP2.2.** *There is $\tau_w>0$, depending only on $r_1,r_2,w$, such that $R_w(I)$ commutes with $e^{-iuD}R_w(J)e^{iuD}$ for $|u|<\tau_w$.*

**⟨1⟩1.** For $x\ge r_1$, $y\ge r_2$, $x+y\le1$ put $G=x+y-w$ and $g(x,y)=\frac G\pi\operatorname{arsinh}\sqrt{\sin(\pi x/G)\sin(\pi y/G)}$. Then $g$ has a positive minimum $\tau_w$.

**Proof.** Since $x,y>w$, both $x$ and $y$ lie in $(0,G)$. So $g$ is continuous and positive on a compact set, which is not empty.

**⟨1⟩2.** Let $a\in\mathfrak M(I')$, $c\in\mathfrak M(J')$ with $\bar I'\subset I$, $\bar J'\subset J$ and $|I'|,|J'|<w$. Then $[a,c_u]=0$ for $|u|<\tau_w$.

**Proof.** The gaps $x,y$ between $I'$ and $J'$ satisfy the conditions of ⟨1⟩1. By DP2(iii) the commutator vanishes for $|u|<g(x,y)$.

**⟨1⟩QED.** The sets of generators are closed under adjoints, so ⟨1⟩2 passes to the von Neumann algebras.

A mark of $I$ itself is not shown to lie in $R_w(I)$. So DP2.2 does not extend (iii) to marks of long arcs.
