# Does a limit operation commute with everything done outside its arc?

*PR175, commutation part (LM0–LM1) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Lifts and the net](lifts.md)*

**Question.** In a limit of a self-turned face with bounded heat, does a neutral mark of an arc commute at short real times with the weak limits of **all** coupons outside, however long the exterior arc is?

**Answer.** Yes, on every puncture space, in the window $\tau$ of [PR166 DP2 (3)](../diagonal-propagation/propagation.md#2-dp2-commutation-from-diagonal-readings). The arcs need not be shorter than the gaps, and (A0) is not used.

**Mechanism.** Put the test words into the same box as the exterior operation $a$, slightly later and on a slightly larger arc $K$. Up to a small time $t'$ this box has the same diagonal shadows as $a$. Only the shorter mark $c$ moves. The commutator then lies in the time-saturated algebra of $K$, on which the test functional vanishes. So the commutator is orthogonal to itself.

## 0. Setting

**Input.** (L) and (Sq) of [PR166 DP3](../diagonal-propagation/lattice.md#1-dp3-one-closed-number-controls-all-shapes) on one orbit $\mathcal N$, with the normalisation $f=0$ of its section 2, and a free ultrafilter $\mathcal U$ on $\mathcal N$. $T_n,U_n$ are the transfer and the translation by one cell on $n$ cells, $D_n=-n\log T_n$, equal to $+\infty$ on $\ker T_n$.

**The limit.** $e_i^{(n)}$, $E_i^{(n)}\to E_i$, $\mathcal H=\bigoplus_p\mathcal H_p$, $D$ and $V$ are those of [PR166 DP5 ⟨1⟩1–3](../diagonal-propagation/lattice.md#3-dp5-the-limit-on-the-circle). There $\pi(b)_{ij}=\lim_{\mathcal U}\langle e_i^{(n)},b_ne_j^{(n)}\rangle$ is defined for **every** sequence of coupons with $\sup\|b_n\|<\infty$, on any arc. By DP5 ⟨1⟩2, $\operatorname{Tr}e^{-sD}<\infty$ for $s>0$, and traces of words converge if a heat factor of positive macroscopic duration stands between neighbouring coupons.

**Arcs.** Cell $j$ of the ring of $n$ cells is at the point $j/n$ of $\mathbb R/\mathbb Z$. An arc is an interval of length in $(0,1)$, open or closed. $M_n(I)$ is the algebra of all coupons on the cells in the arc $I$. $\Pi(I)$ is the set of all $\pi(b)$ with $b_n\in M_n(I)$, $\sup\|b_n\|<\infty$. It contains $1$ and is closed under adjoints. It need not be closed under products. For disjoint closed arcs the *gaps* are the lengths of the two components of the complement of their union.

**Notation.** $\alpha_u(x)=e^{-iuD}xe^{iuD}$, $c_u=\alpha_u(c)$, $\tau(r_1,r_2)=\frac G\pi\operatorname{arsinh}\sin\frac{\pi r_1}G$ with $G=r_1+r_2$. Points of the torus are $(t,x)$, $\xi=t+x$, $\eta=t-x$. *Shadows*, *boxes*, *clusters* and *clear* patterns are those of PR166 DP2. Total time and circumference are one.

## 1. LM0. A box as wide as the exterior

PR166 states (DR) for marks of arcs shorter than $\frac12$. Only the moving mark needs this.

**Output LM0.** *Let $K_0,I$ be disjoint closed arcs with $|I|<\frac12$, and let $0<t_1<\dots<t_m<t'$, $m\ge1$, where $t'$ is smaller than both gaps. Let $a,b_1,\dots,b_m$ be limits of bounded coupon sequences on $K_0$ and $c$ of one on $I$. Put $a$ at time $0$, $b_i$ at time $t_i$, and displace $c$ from time $0$ by $(\alpha,\beta)$ in $(\xi,\eta)$. Let $g_\xi^\pm,g_\eta^\pm>0$ be the distances from the shadows of $c$ to those of the box $K_0\times[0,t_m]$ above and below, and $Q=(-g_\xi^-,g_\xi^+)\times(-g_\eta^-,g_\eta^+)$. Let $f(\alpha,\beta)$ be the trace over $\mathcal H$, or over one $\mathcal H_p$, of the marks in time order, later marks to the right, with $e^{-sD}$ across each interval $s$. It is defined where the time of $c$ is none of $0,t_1,\dots,t_m$.*

*For every closed rectangle $Q'\subset Q$ there are $C$ and a continuous $h$ on $Q'$ with $h=f$ where $f$ is defined, such that $h(\cdot,\beta)$ and $h(\alpha,\cdot)$ extend holomorphically with bound $C$ to the vertical strips over the sides of $Q'$.*

**⟨1⟩1.** At size $n$ place the coupons as in [PR166 DP5 ⟨1⟩5](../diagonal-propagation/lattice.md#3-dp5-the-limit-on-the-circle). The point $(t,x)$ goes to the lattice time $-nt$ and the position $nx$, up to rounding. So $a_n$ and $b_{i,n}$ are on the cells in $K_0$ at the lattice times $0$ and $-\lfloor nt_i\rfloor$. A lattice displacement of $c_n$ by $(2i,2j)$ with $i-j$ even represents
$$
 (\alpha,\beta)=\Big(-\frac{2j}n,-\frac{2i}n\Big).                                                                   \tag{0}
$$
Let $Q''\subset Q$ be a closed rectangle whose interior contains $Q'$. There is $\delta>0$ such that for large $n$ and all displacements with $(\alpha,\beta)\in Q''$ this is a clear pattern of two clusters in the sense of PR166 DP4, with separation at least $\delta n$.

**Proof.** With $t_{\rm lat}=-nt$, $x_{\rm lat}=nx$ the lattice coordinates $t_{\rm lat}\pm x_{\rm lat}$ are $-n\eta$ and $-n\xi$. So the map exchanges and reflects the two shadows and scales all distances by $n$. The shadows of the lattice clusters lie in the images of those of the boxes up to $O(1)$ units. For $(\alpha,\beta)$ in the compact set $Q''$ the shadows of $c$ keep a positive distance from those of the box, in both coordinates.

**⟨1⟩2.** The estimates of DP4 hold for this pattern, with a constant independent of $n$ and of the displacement.

> **⟨2⟩1.** [Lemma S](../diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size) applies to the cluster $\{a_n,b_{1,n},\dots,b_{m,n}\}$.
>
> **Proof.** Its box has time extent $s\le t'n+O(1)$ and width $\omega\le|K_0|n+O(1)$. Lemma S asks for an even $l$ with $s+\omega+2\mu\le l\le n$, $\mu\ge\delta_1n$. The shadow of the box and that of $c$ are disjoint on a circle of $n$ units with separation $\delta n$, so $s+\omega\le(1-2\delta)n+O(1)$, and $\mu=\frac{\delta n}4$ is possible for large $n$. In the proof of Lemma S the copies 1 and 4 have width $\omega\le l-2\mu$ on a ring of $2l$ cells, with centres at distance $l$ up to $2$. The copies 2 and 3 have time extent $\omega$ inside a strip of duration $\tau_W$ with free time at both ends. No step uses $\omega<\frac n2$. The number of marks in the box is arbitrary there, and $C(\delta)$ in (1) of Lemma S does not depend on it.
>
> **⟨2⟩2.** Lemma S applies to the single mark $c_n$.
>
> **Proof.** Here $s=0$, $\omega\le|I|n+O(1)$.
>
> **⟨2⟩QED.** The proof of DP4 uses the clusters only through their strips, by ⟨2⟩1 and ⟨2⟩2, and the free rows between the strips.

**⟨1⟩3.** Where the time of $c$ is none of $0,t_1,\dots,t_m$, the finite-size amplitudes converge along $\mathcal U$ to $f$.

**Proof.** By DP5 ⟨1⟩2 the words converge, for bounded coupons on any arcs. The space displacement of $c$ converges by DP5 ⟨1⟩3, since $|I|<\frac12$. No translation is applied to $a$ or to the $b_i$. For one puncture use DP5 ⟨1⟩6.

**⟨1⟩QED.** The points (0) form a grid whose mesh tends to zero. By ⟨1⟩2 the amplitudes on it have uniformly bounded holomorphic extensions in $i$ and in $j$ separately, hence by (0) in $\beta$ and in $\alpha$ separately. Now repeat DP5 ⟨1⟩5 with ⟨1⟩2 in place of DP4 and ⟨1⟩3 in place of its last two sentences.

## 2. LM1. Commutation with the whole exterior

**Fact T.** *For $r_1,r_2>0$, $\tau$ is homogeneous of degree one, concave, and nondecreasing in each variable. It satisfies $\tau(r_1,r_2)\ge\min(r_1,r_2)/v_*$ with $v_*=\frac\pi{2\operatorname{arsinh}1}<1.783$.*

**⟨1⟩1.** $\psi(s)=\operatorname{arsinh}\sin s$ is concave on $[0,\pi]$, and $\psi(\pi-s)=\psi(s)$.

**Proof.** $\psi'(s)=\cos s\,(1+\sin^2s)^{-1/2}$ has derivative $-\sin s\,(1+\sin^2s)^{-1/2}-\cos^2s\,\sin s\,(1+\sin^2s)^{-3/2}\le0$.

**⟨1⟩QED.** $\tau=\frac G\pi\psi(\frac{\pi r_1}G)$ is the perspective of a concave function, hence concave. With $s=\frac{\pi r_1}G$, $\pi\,\partial_{r_1}\tau=\psi(s)+(\pi-s)\psi'(s)\ge\psi(\pi)=0$ by concavity, and the symmetry gives $\partial_{r_2}\tau\ge0$. The last bound is stated in PR166 DP2.

**Output LM1.** *Let $A,I$ be disjoint closed arcs, of any lengths, with gaps $r_1,r_2>0$. Let $a\in\Pi(A)$ and $c\in\Pi(I)$. Then*
$$
 [a,\alpha_u(c)]=0\quad\text{on }\mathcal H,\text{ hence on each }\mathcal H_p,\qquad |u|<\tau(r_1,r_2).
$$

**⟨1⟩1.** It suffices to treat $|I|\le|A|$, and then $|I|<\frac12$.

**Proof.** $e^{iuD}[a,c_u]e^{-iuD}=[\alpha_{-u}(a),c]$, and the claim is symmetric in the gaps and in $u\mapsto-u$. So $a$ and $c$ can be exchanged. Since the gaps are positive, $|A|+|I|<1$.

**⟨1⟩2.** Fix $u$ with $|u|<\tau(r_1,r_2)$. There are an open arc $K\supset A$ with $|K|>|I|$ and closure disjoint from $I$, with gaps $r_1',r_2'$ between $\bar K$ and $I$, and $t'\in(0,\min(r_1',r_2'))$, such that with $G'=r_1'+r_2'-t'$
$$
 \sinh^2(\pi u/G')<\sin(\pi r_1'/G')\,\sin(\pi r_2'/G').                                                          \tag{1}
$$

**Proof.** Let $K\downarrow A$ and $t'\downarrow0$. Then $r_i'\to r_i$, $G'\to G$ and both sines tend to $\sin(\pi r_1/G)=\sin(\pi r_2/G)$. In the limit (1) reads $|u|<\tau(r_1,r_2)$. Both sides are continuous. Every open arc that contains $A$ is longer than $A$.

**⟨1⟩3.** Let $N(K)$ be the von Neumann algebra on $\mathcal H$ generated by all $e^{ivD}be^{-ivD}$ with $v\in\mathbb R$, $b\in\Pi(K_1)$, $K_1\subset K$ closed. Then $a\in N(K)$ and $c\in N(K)$. Hence $C=[a,c_u]\in N(K)$.

> **⟨2⟩1.** $B(y)=e^{-D/4}V(y)cV(y)^*e^{-D/4}$ is real analytic in $y\in\mathbb R$ in Hilbert–Schmidt norm.
>
> **Proof.** This is PR166 DP2(i) for the mark $c$ of an open arc of length below $\frac12$ that contains $I$. (N) and (DR) hold for such marks by PR166 DP5.
>
> **⟨2⟩2.** Let $z\in N(K)'$ and $\nu\in\mathbb R$ satisfy $e^{-sD}z=e^{-s\nu}ze^{-sD}$ for all $s\ge0$. Then $[z,c]=0$.
>
> **Proof.** $e^{-D/4}[z,V(y)cV(y)^*]e^{-D/4}=e^{-\nu/4}zB(y)-e^{\nu/4}B(y)z$ is real analytic in $y$ by ⟨2⟩1. Since $|I|<|K|$ there is an open interval of $y$ for which $I+y$ lies inside a closed $K_1\subset K$ with room on both sides. There $V(y)cV(y)^*\in\Pi(K_1)$ by DP5 ⟨1⟩3, so the function vanishes. Hence it vanishes for all $y$, in particular at $y=0$. The heat is injective with dense range.
>
> **⟨2⟩QED.** $N(K)$ is invariant under $e^{ivD}\cdot e^{-ivD}$. By PR166 DP2 ⟨1⟩2, $N(K)'$ is the ultraweakly closed span of operators $z$ as in ⟨2⟩2. So $c\in N(K)''=N(K)$. Clearly $a\in N(K)$, and $c_u\in N(K)$ by the invariance.

**⟨1⟩4.** For $m\ge1$, $0<t_1<\dots<t_m<t'$ and $b_1,\dots,b_m\in\Pi(K_1)$ with $K_1\subset K$ closed,
$$
 \operatorname{Tr}\big(C\,e^{-t_1D}b_1e^{-(t_2-t_1)D}b_2\cdots b_me^{-(1-t_m)D}\big)=0 .                              \tag{2}
$$

> **⟨2⟩1.** Let $K_0\subset K$ be a closed arc that contains $A$ and $K_1$. In the pattern of LM0 for $a,b_1,\dots,b_m$ on $K_0$ and $c$ on $I$ the distances satisfy
> $$
>  g_\xi^-\ge r_1'-t',\quad g_\xi^+\ge r_2',\qquad g_\eta^-\ge r_2'-t',\quad g_\eta^+\ge r_1' .
> $$
>
> **Proof.** Choose the origin so that $K=(0,k)$ and $I=[k+r_1',1-r_2']$. The $\xi$-shadow of the box $K_0\times[0,t_m]$ lies in $(0,k+t')$. Its image under $-\eta=x-t$ lies in $(-t',k)$. For $c$ at time $0$ both images are $I$. In the first image $c$ has room $r_1'-t'$ below and $r_2'$ above, in the second $r_1'$ below and $r_2'-t'$ above, modulo one. Raising $\eta$ lowers $-\eta$.
>
> **⟨2⟩2.** There is a function $H$, holomorphic in a neighbourhood of $i[-|u|,|u|]\subset\mathbb C$, with $H(\sigma)=f(\sigma,\sigma)$ for small real $\sigma\ne0$.
>
> **Proof.** Lower the four bounds of ⟨2⟩1 by a small $\varepsilon>0$. LM0 applies on the closed rectangle with these sides, and [DP1(i)](../diagonal-propagation/propagation.md#1-dp1-one-domain-from-two-strips) on its interior with $G_1=G_2=G'-2\varepsilon$. For $\varepsilon\to0$ its condition at $\alpha=\beta=iv$ becomes $\arctan A_1+\arctan A_2<\frac\pi2$ with $A_1=\frac{\sinh(\pi|v|/G')}{\sin(\pi(r_1'-t')/G')}$, $A_2=\frac{\sinh(\pi|v|/G')}{\sin(\pi(r_2'-t')/G')}$, that is $A_1A_2<1$. Since $r_1'-t'=G'-r_2'$ and $r_2'-t'=G'-r_1'$, this is (1) with $v$ in place of $u$. It holds for all $|v|\le|u|$ with a positive margin. So a small $\varepsilon$ is allowed. Put $H(\sigma)=h(\sigma,\sigma)$.
>
> **⟨2⟩3.** $H(iu)=\operatorname{Tr}(ac_u\,Y)=\operatorname{Tr}(c_ua\,Y)$ with $Y=e^{-t_1D}b_1\cdots b_me^{-(1-t_m)D}$.
>
> **Proof.** A displacement by $(\sigma,\sigma)$ moves $c$ in time by $\sigma$ and not in space. For $0<\sigma<t_1$ and for small $\sigma<0$ respectively, $f(\sigma,\sigma)$ is
> $$
> \begin{aligned}
>  \Phi_+(\sigma)&=\operatorname{Tr}\big(ae^{-\sigma D}ce^{-(t_1-\sigma)D}b_1\cdots b_me^{-(1-t_m)D}\big),\\
>  \Phi_-(\sigma)&=\operatorname{Tr}\big(ce^{\sigma D}ae^{-t_1D}b_1\cdots b_me^{-(1-t_m+\sigma)D}\big).
> \end{aligned}
> $$
> Each is holomorphic for small $\operatorname{Re}\sigma$ of its sign, for all $\operatorname{Im}\sigma$, and continuous up to $\operatorname{Re}\sigma=0$. For in each trace one heat factor stays trace class and depends continuously on $\sigma$ in trace norm, and $e^{-\zeta D}$ is strongly continuous on $\operatorname{Re}\zeta\ge0$. So $\Phi_\pm=H$ on the respective side near $i[-|u|,|u|]$, and $\Phi_+(iu)=H(iu)=\Phi_-(iu)$. Insert $\sigma=iu$ and use cyclicity in $\Phi_-$.
>
> **⟨2⟩QED.** Subtract the two expressions in ⟨2⟩3.

**⟨1⟩5.** $\operatorname{Tr}(Ce^{-D/2}We^{-D/2})=0$ for every $W\in N(K)$.

**Proof.** $C$ is a fixed bounded operator. The left side of (2) is holomorphic on the convex set $0<\operatorname{Re}t_1<\dots<\operatorname{Re}t_m<1$ and continuous at points where inner real parts coincide. It vanishes on an open set of real points, hence everywhere. At $t_i=\frac12-iv_i$ it is the claim for $W=\prod_{i=1}^me^{iv_iD}b_ie^{-iv_iD}$. The closed subarcs of $K$ are directed, and $\Pi(K_1)$ contains $1$ and adjoints. So the span of these $W$ is a unital star algebra. It is ultraweakly dense in $N(K)$, and the functional is normal.

**⟨1⟩QED.** By ⟨1⟩3, $W=C^*$ is allowed in ⟨1⟩5. This gives $\|e^{-D/4}Ce^{-D/4}\|_2^2=0$, so $C=0$. Everything commutes with the puncture projections.

**Order of the limits.** The arcs, the times $t_i$ and the test marks are fixed first. Then $n\to\infty$ along $\mathcal U$ gives $h$ on real points. Then $\sigma$ is continued to $iu$ at fixed $t_i$. Only then the $t_i$ are continued, with $C$ fixed. The constants may depend on the number $m$ of test marks and on their norms, because no limit in $m$ is taken. No real-time evolution at finite size occurs, and no commutator at finite size is estimated.

**What LM1 does not say.** It concerns the operators $\pi(b)$. It is a statement in a commutant. It does not place $\alpha_u(c)$ in an algebra of a larger arc. That is [LM2](lifts.md#2-lm2-the-lift), on the unit space only.
