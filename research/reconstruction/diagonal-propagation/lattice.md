# Which uniform bound makes a local face readable along its diagonals?

*PR166, lattice part (DP3–DP5) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Abstract part](propagation.md) · [Extensions](extensions.md)*

**Question.** A positive face over a unitary fusion category is invariant under the quarter turn. Which bound, uniform in the size, gives a limit on the circle with the diagonal readings (DR) of the [abstract part](propagation.md)?

**Answer.** One closed number suffices, the normalised trace of the square torus along one doubling orbit. This is the heat bound of [PR151](../vacuum-return/limits.md#1-the-set-of-limits). All other uniform bounds follow by cutting and reflecting, for all coupons with bounded operator norm.

**Mechanism.** The Hilbert–Schmidt norm of a diagonal strip with a mark is a torus amplitude with a mirror image. Cutting once more in the other diagonal gives a small square torus with four copies, two horizontal and two vertical, at different times. The horizontal ones are bounded by reading along $t$, the vertical ones by reading along $x$.

## 1. DP3. One closed number controls all shapes

**Input (L).** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_id_i^2>1$, $p,w$ run over the simple objects of $Z(\mathcal C)$, and $u$ is symmetrically self-dual with $uu$ generating and containing $1$. Such $u$ exists for every $\mathcal C$ by [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). $F\in\operatorname{End}(uu)$ satisfies $F\ge0$ and $S(F)=F$ for the quarter turn $S$. For even $\ell\ge4$ let $T_\ell=\bigoplus_pT_{p,\ell}$, $T_{p,\ell}=A^{1/2}BA^{1/2}\ge0$ on $\operatorname{Hom}(Fp,u^{2\ell})$, be the transfer on $\ell$ cells of [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). Fix one orbit $\mathcal N=\{\nu2^k:k\ge0\}$, $\nu\ge4$ even, with $T_n\ne0$ for all $n\in\mathcal N$.

**Notation.** $Z_p(\ell,s)=\operatorname{Tr}T_{p,\ell}^s$ for real $s>0$, with $0^s=0$. $\Lambda_n=\log\|T_n\|$. As in PR151 and PR156, $1+\varepsilon_n=\|T_n\|^{-n/2}Z_1(n/2,n)$ for $n\in2\mathcal N$, $f=\lim_{\mathcal N}\Lambda_n/n$ and $\kappa_n=n(\Lambda_n-fn)$. If $f$ is finite put
$$
 a(\ell,s)=e^{-f\ell s}\sum_pZ_p(\ell,s),\qquad\text{so that}\qquad a(m,m)=e^{\kappa_m}\sum_p\operatorname{Tr}\big(T_{p,m}/\|T_m\|\big)^m .
$$

**(Sq)** *$f>-\infty$, and there is $Q\ge1$ with $a(m,m)\le Q$ for all $m\in\mathcal N$.*

**Imported.** The turn, $Z(\ell,m)=C\,Z(m,\ell)$ for even $\ell,m\ge4$, is VR0(iv) ⟨1⟩4, whose argument for the turn does not use that the transfers are nonzero. By [A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) $C_{1p}=d_p/\mathcal D$. By [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) $|C_{pq}|\le d_pd_q/\mathcal D$, since the partial trace of a unitary on $q$ has modulus at most $d_q$. The proof uses nothing else.

**Output DP3.** *(i) If $\varepsilon_n\le E$ for all $n\in2\mathcal N$, then $f$ is finite, $0\le\kappa_n\le\frac23\log(1+E)$ on $\mathcal N$, and $a(n,n)\le\mathcal D(1+E)^{5/3}$ on $2\mathcal N$.*

*(ii) If (Sq) holds, then $0\le\kappa_m\le\log Q$ and $1+\varepsilon_{2m}\le Q^2$ for $m\in\mathcal N$.*

*(iii) If (Sq) holds, then for every $h\in(0,1]$ there is $C(h)$, depending only on $\mathcal C,Q,h$, with $a(\ell,s)\le C(h)$ for all even $\ell\ge\nu$ and all real $s\ge\nu$ with $h\le\ell/s\le1/h$.*

So (Sq) is the hypothesis (Heat) of PR151 and PR156, up to constants and the first size.

**⟨1⟩1.** Put $J(\ell,m)=\sum_pd_pZ_p(\ell,m)$. For even $\ell,m\ge4$: $J(\ell,m)=\mathcal D\,Z_1(m,\ell)$, $Z_p(\ell,m)\le d_pZ_1(\ell,m)$ and $a(\ell,m)\le c_1\,a(m,\ell)$ with $c_1=c_1(\mathcal C)$. For $n\in\mathcal N$, $\|T_n\|=\|T_{1,n}\|$ and $\Lambda_{2n}\le2\Lambda_n$.

**Proof.** The first claim is the first row of the turn. The bound on $C$ gives $Z_p(\ell,m)\le\sum_q\frac{d_pd_q}{\mathcal D}Z_q(m,\ell)=d_pZ_1(\ell,m)$, and also the third claim. Taking $m$th roots as $m\to\infty$ gives $\|T_{p,n}\|\le\|T_{1,n}\|$. Finally $J(2n,m)=\mathcal DZ_1(m,2n)\le\mathcal DZ_1(m,n)^2=\mathcal D^{-1}J(n,m)^2$. Take $m$th roots.

**⟨1⟩2.** (i) holds.

**Proof.** By ⟨1⟩1, $1+\varepsilon_{2n}=\|T_{2n}\|^{-n}Z_1(n,2n)\ge\|T_{2n}\|^{-n}\|T_n\|^{2n}$. So $0\le2n\Lambda_n-n\Lambda_{2n}\le\log(1+E)$ for $n\in\mathcal N$, that is $0\le\frac{\Lambda_n}n-\frac{\Lambda_{2n}}{2n}\le\frac{\log(1+E)}{2n^2}$. Sum over $n,2n,4n,\dots$. For $n\in2\mathcal N$, $\sum_pZ_p(n,n)\le J(n,n)\le\|T_n\|^{n/2}J(n,\tfrac n2)=\|T_n\|^{n/2}\mathcal DZ_1(\tfrac n2,n)=\|T_n\|^n\mathcal D(1+\varepsilon_n)$, where $J(n,\frac n2)=\mathcal DZ_1(\frac n2,n)$ is ⟨1⟩1. Multiply by $e^{-fn^2}$, with $e^{-fn^2}\|T_n\|^n=e^{\kappa_n}$.

**⟨1⟩3.** (ii) holds.

**Proof.** $\Lambda_n/n$ decreases to $f$ along $\mathcal N$ by ⟨1⟩1, so $\kappa_n\ge0$. One eigenvalue gives $e^{\kappa_m}\le a(m,m)$. Next, $Z_1(m,2m)\le Z_1(m,m)^2\le Q^2e^{2fm^2}$, and $\|T_{2m}\|^m=e^{2fm^2+\kappa_{2m}/2}\ge e^{2fm^2}$.

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** The claim holds for $\ell=m\in\mathcal N$.
>
> **Proof.** For $s\ge m$, $\sum\lambda_i^{s/m}\le(\sum\lambda_i)^{s/m}$ for $\lambda_i\ge0$ gives $a(m,s)\le Q^{s/m}$. For $s\in\mathcal N$, $s\le m$, use $a(m,s)\le c_1a(s,m)$ and this bound. For other $s<m$ take $m'\in\mathcal N$ with $m'\le s\le2m'\le m$ and use that $s\mapsto\log a(m,s)$ is convex.
>
> **⟨2⟩QED.** For even $\ell\ge\nu$ and $m\in\mathcal N$, $a(\ell,m)\le c_1a(m,\ell)$ is bounded by ⟨2⟩1. For real $s\ge\nu$ use convexity of $\log a(\ell,\cdot)$ between two neighbours of $s$ in $\mathcal N$. The case $T_\ell=0$ is trivial.

**⟨1⟩QED.** Steps 2–4.

## 2. DP4. Diagonal readings at finite size

**Normalisation.** From here on assume (Sq) and replace $F$ by $e^{-f/2}F$. One period of $\ell$ cells has $2\ell$ faces, so $f$ becomes $0$, $a(\ell,s)=\operatorname{Tr}T_\ell^s$ over all punctures, and $\kappa_n=n\log\|T_n\|$. The hypotheses on $F$ are unchanged.

**Lattice.** Put $F$ at the points $(\xi,\eta)\in\mathbb Z^2$, with legs along $\pm\xi$ and $\pm\eta$. Put $t=\frac{\xi+\eta}2$ and $x=\frac{\xi-\eta}2$. The $A$ faces have $t,x\in\mathbb Z$, the $B$ faces $t,x\in\frac12+\mathbb Z$. $T_\ell$ is the transfer over one unit of $t$ on $\ell$ units of $x$, cut at integer times between the two factors $F^{1/2}$ of the $A$ faces. So one cell per period is unit speed. In this section lengths are lattice units.

$R_l$, $l\ge4$ even, is the operator of one row $\xi=$ const with $l$ faces on $\bigoplus_w\operatorname{Hom}(Fw,u^l)$. $U$ is the translation by one strand in $\eta$. It is unitary by [A1](../../annulus-lattice.md#2-results). It commutes with $R_l$. The row is the same after a shift by one strand, and moving the cut of the circle past one strand changes the coordinates of input and output by the same bend, by [A47.1 ⟨1⟩2 ⟨2⟩2–3](../../torus-words.md#1-cutting-the-torus). [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace) gives this for general labels. For even $k,l$ put $d(k,l)=\operatorname{Tr}R_l^{\,k}$.

A *lattice mark* is a coupon $b\in\operatorname{End}(u^{2k})$ on $k$ consecutive cells at an integer time, inserted at the cut between the factors $F^{1/2}$. $\|b\|$ is its operator norm. It acts by postcomposition inside each puncture, with at most this norm.

**Lemma R (readings).** *(a) For each positively oriented basis of the cycles of the torus, the vector of puncture traces of an oriented labelled torus diagram is an invertible matrix, depending on $\mathcal C$ and the basis only, times its vector in the $(x,t)$ reading.*

*(b) Reflect a drawing in a line $\xi=$ const and replace coupons by adjoints. A coupon that reads $g$ along $t$ becomes one that reads $g^*$ along $+x$. In particular $R_l^*=R_l$. The same holds for a line $\eta=$ const with $-x$ in place of $+x$.*

*(c) $d(k,l)\le C(h)$ for even $k,l\ge2\nu$ with $h\le k/l\le1/h$.*

**⟨1⟩1.** (a) holds.

> **⟨2⟩1.** If the time cycle is replaced by its sum with the space cycle, or by their difference, the trace on puncture $p$ is multiplied by $\theta_p$ or $\theta_p^{-1}$. The sign depends on the direction only.
>
> **Proof.** Use one space slice as the cut in both readings, and the same slicing of the band between its two copies. At each slice the two seams differ by a signed route along the circle. By the rectangular recut of A47.1 ⟨1⟩2 ⟨2⟩2–3, for general labels A52.1 ⟨1⟩1, each elementary row of the new reading is the old row with the output bend on its left and the inverse input bend on its right. The intermediate bends cancel. The routes at the two ends of the band differ by one full turn, which is the scalar $\theta_p^{\mp1}$ by A1 items 3–4. Zero spaces contribute zero.
>
> **⟨2⟩2.** A quarter turn of the basis multiplies the vector by the invertible matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).
>
> **Proof.** A52.1, for arbitrary morphism coupons and labels.
>
> **⟨2⟩QED.** These moves generate $SL_2(\mathbb Z)$. Fix one word in them for each basis. The product of its matrices depends on $\mathcal C$ and the basis only.

**⟨1⟩2.** (b) holds.

**Proof.** The reflection in $\xi=$ const maps $(t,x)$ to $(-x,-t)$ up to a translation. It is the reflection $(t,x)\mapsto(-t,x)$ followed by the rotation $(t,x)\mapsto(-x,t)$. With adjoint coupons the first turns a reading $g$ along $t$ into a reading $g^*$ along $t$. The rotation carries the direction $+t$ to $+x$. So a face becomes one that reads $F^*=F$ along $+x$. Since $S(F)=F$, it reads $F$ along $t$ as well, and the row is unchanged. The adjoint of the operator of a band is its reflection with adjoint coupons, by A52.1 ⟨1⟩1. For $\eta$ the rotation has the opposite sense.

**⟨1⟩3.** (c) holds.

**Proof.** The torus of $d(l,l)$ has periods $(l,0),(0,l)$ in $(\xi,\eta)$. Its $t$ reading has $l$ cells and time $l/2$, closed with a translation by $l/2$ cells, which is unitary and commutes with $T_l$. By (a) $d(l,l)\le C\,a(l,l/2)$, which is bounded by DP3(iii). For $k\ge l$, $R_l^2\ge0$ gives $d(k,l)\le d(l,l)^{k/l}$. For $k<l$ the quarter turn preserves the network, so $d(k,l)\le c_1d(l,k)$.

**⟨1⟩QED.** Steps 1–3.

**Lemma S (one cluster in a diagonal strip).** *Let lattice marks $b_1,\dots,b_m$ lie in a box of time extent $s$ and width $\omega$. Let $\gamma=\bigoplus_w\gamma_w$ be the operator, in the $\xi$ reading on a ring of $2n$ strands, of a strip of $l$ rows with the box in its middle, $l$ even, $s+\omega+2\mu\le l\le n$. If $\mu\ge\delta n$ and $n\ge n_0(\delta,\nu)$, then*
$$
 \|\gamma\|_2^2\le C(\delta)\prod_i\|b_i\|^2 ,                                                                   \tag{1}
$$
*with $C(\delta)$ depending on $\mathcal C,Q,\delta$ only. The same holds in the $\eta$ reading.*

*In the middle* means that the centre of the box has distance at most one from the middle of the strip in each coordinate used.

**⟨1⟩1.** $\|\gamma\|_2^2$ is the $\xi$ trace of the torus with periods $(2l,0),(0,2n)$ in $(\xi,\eta)$ carrying the marks and their mirror images in a line $\xi=$ const.

**Proof.** $\|\gamma\|_2^2=\operatorname{Tr}\gamma^*\gamma$, and $\gamma^*$ is the reflected strip by Lemma R(b).

**⟨1⟩2.** $\|\gamma\|_2^2\le C(\delta)\,\|\Gamma\|_2$, where $\Gamma$ is the operator, in the $\eta$ reading on a ring of $2l$ strands, of a strip of $l$ rows $\eta=$ const with both copies in its middle.

**Proof.** The reflection preserves $\eta$, so both copies have the same $\eta$-shadow. By Lemma R(a) the trace is $\sum_vM_v\operatorname{Tr}_v(\Gamma_vR_{2l}^{\,2n-l})$ with constants $M_v$ depending on $\mathcal C$ only. Here $R_{2l}$ is also the row $\eta=$ const, since $S(F)=F$. By Cauchy–Schwarz it is at most $C\|\Gamma\|_2\,d(4n-2l,2l)^{1/2}$. Use Lemma R(c) with $2\delta n\le l\le n$.

**⟨1⟩3.** $\|\Gamma\|_2^2$ is an amplitude on the torus with periods $(2l,0),(0,2l)$ with four copies of the marks. The rows of $\Gamma$ can be chosen such that, after a translation by integers in $t$ and $x$, both strips have the rows $1,\dots,l$ and the centre of the box is $(t,x)=(\frac{l+1}2+a,\,b)$ with $|a|+|b|\le1$. A point $(t,x)$ of the box then has the images
$$
 \begin{aligned}
 &1:\ (t,x), &&2:\ (l+\tfrac12-x,\ l+\tfrac12-t)\equiv(\tfrac12-x,\ \tfrac12-t),\\
 &3:\ (l+\tfrac12+x,\ t-l-\tfrac12)\equiv(\tfrac12+x,\ t-\tfrac12), &&4:\ (2l+1-t,\,-x)\equiv(l+1-t,\ l-x).
 \end{aligned}
$$
In the $t$ reading this torus has $2l$ cells and time $l$. Copies 1 and 4 are at times within $\frac s2$ of $\frac{l+1}2+a$ and $\frac{l+1}2-a$. Copies 2 and 3 are at times within $\frac\omega2$ of $\frac12-b$ and $\frac12+b$. On the time circle of length $l$ the times of copies 1 and 4 have distance at least $\mu-1$ from those of copies 2 and 3, on both sides.

> **⟨2⟩1.** The choice of rows is possible.
>
> **Proof.** Let the strip of $\gamma$ have the rows $\xi=p+1,\dots,p+l$. For $\Gamma$ take $\eta=q+1,\dots,q+l$ with $q\equiv p$ modulo $2$. The possible centres are spaced by two, so one of them is within distance one of the centre of the box. The $\eta$-shadow has length at most $s+\omega$, so it fits with margin $\mu-1$. Subtracting $(p,q)$ from $(\xi,\eta)$ is a translation by integers in $t$ and $x$. Let $e_\xi,e_\eta\in[-1,1]$ be the offsets of the centre of the box from $\frac{l+1}2$ in the two coordinates. Then $a=\frac{e_\xi+e_\eta}2$ and $b=\frac{e_\xi-e_\eta}2$, and $|a|+|b|=\max(|e_\xi|,|e_\eta|)$.
>
> **⟨2⟩QED.** The two reflections are $\xi\mapsto2l+1-\xi$ and $\eta\mapsto2l+1-\eta$, and copy 4 is their product. The periods are $(t,x)\mapsto(t+l,x+l)$ and $(t+l,x-l)$. They give the congruences, with $x$ modulo $2l$ at fixed $t$. The points $\frac{l+1}2$ and $\frac12$ have distance $\frac l2$ on both sides. Subtract $|a|+|b|\le1$ and the half-widths, and use $l\ge s+\omega+2\mu$.

**⟨1⟩4.** $\|\Gamma\|_2^2\le C(\delta)\prod_i\|b_i\|^4$.

> **⟨2⟩1.** $\|\Gamma\|_2^2\le C\|H\|_2\|W\|_2$, where $H$ and $W$ are the operators, in the $t$ reading on $2l$ cells, of two complementary time strips cut at integer times. $H$ contains copies 1 and 4, $W$ copies 2 and 3, each with at least $\frac\mu2-2$ units of free time at both ends. Their durations satisfy $\tau_H+\tau_W=l$.
>
> **Proof.** Lemma R(a), unitarity of the closing translation and Cauchy–Schwarz.
>
> **⟨2⟩2.** $\|H\|_2\le\prod_i\|b_i\|^2\,a(2l,2\tau_H)^{1/2}$.
>
> **Proof.** Copy 4 is copy 1 turned by a half-turn. Its coupons are images of the $b_i$ under star anti-isomorphisms, so they have the same norms, and the half-turn fixes $F$ and hence $F^{1/2}$. So $H$ is a product of powers of $T_{2l}$ with total exponent $\tau_H$ and of coupons. Copies 1 and 4 lie within $\frac\omega2+1$ of $x=0$ and of $x=l$, on disjoint cells. Use Hölder's inequality for Schatten norms and $\|T^k\|_{2\tau/k}=(\operatorname{Tr}T^{2\tau})^{k/2\tau}$ with $T=T_{2l}$, $\tau=\tau_H$.
>
> **⟨2⟩3.** $\|W\|_2^2\le C\prod_i\|b_i\|^4\,a(2\tau_W,2l)$.
>
> **Proof.** $\|W\|_2^2$ is the amplitude of the aligned torus of $2l$ cells and time $2\tau_W$ that carries copies 2 and 3 and their images under a reflection in an integer time.
>
> *The coupons.* Let $K$ be the product of the factors $F^{1/2}$ on the cells of a mark $b$. The composite $KbK$ is a coupon in the $t$ reading. By Lemma R(b) copy 2 carries $Kb^*K$ read along $+x$ and copy 3 carries it read along $-x$. Here the composite is transported with its frame as a whole, and no identity $S(F^{1/2})=F^{1/2}$ is used. A coupon that reads $g$ along $-x$ reads $g^\vee$ along $+x$, where $\vee$ is the half-turn. This is a star anti-isomorphism that preserves norms, and $F^\vee=S^2(F)=F$. By uniqueness of positive roots it takes $K$ to the corresponding product. So in the $x$ reading each copy is a coupon of norm at most $\|b\|$ between factors $F^{1/2}$. By ⟨1⟩3 copies 2 and 3 have $t,x\in\frac12+\mathbb Z$. So a mark replaces consecutive $B$ faces of one column $x=$ const.
>
> *Their time reflections.* The reflection $(t,x)\mapsto(-t,x)$ with adjoint coupons is the reflection in $x$ followed by a half-turn. So a coupon that reads $g$ along $x$ becomes one that reads $\Theta(g)=(g^*)^\vee$ along $x$. This is an antilinear multiplicative star map that preserves norms and positivity, and $\Theta(F)=F$, so $\Theta(F^{1/2})=F^{1/2}$. Hence the image of a mark between factors $F^{1/2}$ is again a coupon of the same norm between factors $F^{1/2}$. A reflection in an integer time maps half-integer times to half-integer times and keeps $x$. So it replaces consecutive $B$ faces of the same column.
>
> *The transfer.* Read the torus along $x$ by Lemma R(a). Every other face reads $F$ along $x$, since $S(F)=F$. Cut in the middle of the columns $x\in\frac12+\mathbb Z$. The transfer over one unit of $x$ is $B'^{1/2}A'B'^{1/2}\ge0$ on $2\tau_W$ cells of the time circle. By cyclicity and a translation by half a cell it has the same traces of powers as $T_{2\tau_W}$.
>
> *The estimate.* Copies 2 and 3 occupy columns within $\frac s2+1$ of $x=-\frac l2$ and of $x=\frac l2$, which are disjoint on the circle of length $2l$. Their time reflections occupy the same columns on disjoint strands. So the amplitude is a combination of $x$ traces of products of coupons with total norm at most $\prod_i\|b_i\|^4$ and powers of the transfer with total exponent $2l$. Use Hölder's inequality.
>
> **⟨2⟩QED.** $\tau_H,\tau_W\ge\mu-4$ and $\tau_H,\tau_W\le l\le n$. So the side ratios in ⟨2⟩2 and ⟨2⟩3 are bounded in terms of $\delta$, and all sides exceed $\nu$ for $n\ge n_0$. Use DP3(iii).

**⟨1⟩QED.** Steps 2 and 4. For the $\eta$ reading exchange the coordinates.

**Output DP4.** *Assume (L) and (Sq), and let $n\in\mathcal N$. On the torus of $n$ cells and time $n$ take a clear pattern of two or three clusters whose shadows are separated by at least $\delta n$. Let one of them be a single mark $c$. Displace it by $(2i,2j)$ in $(\xi,\eta)$, $i,j\in\mathbb Z$, inside a rectangle that keeps this separation. Let $f_n(i,j)$ be the amplitude, a fixed linear combination of puncture traces. If $n\ge n_0(\delta,\nu)$, then $f_n(\cdot,j)$ extends from the integers to a holomorphic function on the vertical strip over the allowed range of $i$, bounded by $C(\delta)$ times the product of the norms of the marks. The same holds for $f_n(i,\cdot)$. The constant does not depend on $n,i,j$ or the marks, and it is proportional to the largest coefficient of the combination.*

**⟨1⟩1.** In the $\xi$ reading, with $R=R_{2n}$,
$$
 f_n(i,j)=\sum_wM_w\operatorname{Tr}_w\big(B_w\,R^{\,m_1+2i}\,U^{2j}\gamma_wU^{-2j}\,R^{\,m_2-2i}\big),                          \tag{2}
$$
with constants $M_w$, the strip $\gamma$ of $c$, the strip $B$ of the other clusters together with the closing translation, and even $m_1,m_2$ such that $m_1+2i,m_2-2i>0$ on the allowed range.

**Proof.** The torus has periods $(n,-n)$ and $(n,n)$ in $(\xi,\eta)$. A curve $\xi=$ const closes after $2n$ strands. There are $n$ rows, closed with a translation by $n$ strands. The cycles $(0,-2n)$ and $(n,n)$ form a positively oriented basis, so Lemma R(a) applies. Give each strip a margin of $\delta n/4$ around its shadow and choose all cuts of one parity. Then all strips and gaps have even numbers of rows, and each box can be centred in its strip up to distance one, as Lemma S requires. Since $n$ is even, $m_1$ and $m_2$ are even. A displacement by $2j$ in $\eta$ conjugates $\gamma$ by $U^{\pm2j}$.

**⟨1⟩2.** $\|\gamma\|_2\le C(\delta)\|c\|$, and $\|B\|_2$ is at most $C(\delta)$ times the product of the norms of the other marks.

**Proof.** Use Lemma S for each cluster. The norm $\|\cdot\|_2$ of two strips in succession is at most the product of the two. Free rows number at most $n$, and $\|R\|^{k}\le\max(1,d(2n,2n))^{1/2}$ for $0\le k\le n$.

**⟨1⟩QED.** In (2) replace $R^{m_1+2i}$ by $(R^2)^{m_1/2+\zeta}$ and $R^{m_2-2i}$ by $(R^2)^{m_2/2-\zeta}$, both zero on $\ker R$. By Lemma R(b) $R^2\ge0$, so for $-\frac{m_1}2<\operatorname{Re}\zeta<\frac{m_2}2$ this is holomorphic, and the product of the two operator norms is at most $\|R\|^{m_1+m_2}$. It agrees with (2) at integers. For $j$ use the $\eta$ reading.

**Which uniformity is used across the diagonal.** Only (1), a bound on reflected strips, and the closed traces of Lemma R(c). No convergence of the diagonal transfers, no identification of their spaces and no bound on the diagonal momentum enters.

## 3. DP5. The limit on the circle

**Input.** (L), (Sq), the normalisation of section 2, and a free ultrafilter $\mathcal U$ on $\mathcal N$. $U_n$ is the translation by one cell on the ring of $n$ cells.

**Output DP5.** *Let $D_n=-n\log T_n$, equal to $+\infty$ on $\ker T_n$. The operators $e^{-sD_n}$, the bounded sequences of coupons and the conjugations of coupons by even translations $U_n^{2k}$ have a limit along $\mathcal U$, constructed in ⟨1⟩2–⟨1⟩3, that satisfies (N) and (DR) of the [abstract part](propagation.md#2-dp2-commutation-from-diagonal-readings) on a nonzero space $\mathcal H=\bigoplus_p\mathcal H_p$. The marks, $D$ and $V$ preserve each $\mathcal H_p$, and for each $\mathcal H_p\ne0$ their restrictions satisfy (N) and (DR) on $\mathcal H_p$. The space $\mathcal H_1$ and at least one other $\mathcal H_p$ are nonzero. The least eigenvalue of $D$ is $-\lim_{\mathcal U}\kappa_n$.*

*Hence DP2(i)–(iii) hold on $\mathcal H$ and on each $\mathcal H_p$. In particular $[a,c_u]=0$ on $\mathcal H$ in the window (2) for marks of arcs with $\max(|I|,|J|)<w<\min(r_1,r_2)$. DP2(iv) holds on those $\mathcal H_p$ on which (A0) is supplied.*

*The unitaries $U_n^{2k}$ themselves are not claimed to converge. $V$ implements the limits of their conjugations on marks, and it depends on one choice of phase origin in each class of ⟨1⟩3 ⟨2⟩2.*

**⟨1⟩1.** Let $E_1^{(n)}\le E_2^{(n)}\le\cdots\le\infty$ be the eigenvalues of $D_n$. Then $E_1^{(n)}=-\kappa_n\in[-\log Q,0]$. For each $b>0$ there is $C(b)$ with $e^{-bE_i^{(n)}}\le C(b)i^{-2}$ for all $i$ and all large $n$.

**Proof.** The first claim is DP3(ii) with $f=0$. Next, $i\,e^{-bE_i^{(n)}/2}\le\operatorname{Tr}e^{-bD_n/2}=a(n,nb/2)$. Use DP3(iii).

**⟨1⟩2.** Choose joint eigenvectors $e_i^{(n)}$ of $T_n$, $U_n$ and the puncture projections, in the order of ⟨1⟩1. Put $E_i=\lim_{\mathcal U}E_i^{(n)}$, $\mathcal H=\ell^2\{i:E_i<\infty\}$ and $De_i=E_ie_i$. For a sequence $b=(b_n)$ of coupons with $\sup\|b_n\|<\infty$ put $\pi(b)_{ij}=\lim_{\mathcal U}\langle e_i^{(n)},b_ne_j^{(n)}\rangle$. Then $\mathcal H\ne0$, $\operatorname{Tr}e^{-sD}<\infty$ for $s>0$, $\|\pi(b)\|\le\lim_{\mathcal U}\|b_n\|$, and $\pi(b^*)=\pi(b)^*$. The traces of words in coupons and in $T_n^{k_n}$ with $k_n/n\to s>0$ converge along $\mathcal U$ to the traces of the words in the $\pi(b)$ and $e^{-sD}$.

**Proof.** By ⟨1⟩1 the part of a heat factor beyond the first $M$ eigenvectors has trace norm at most $C\sum_{i>M}i^{-2}$, uniformly in $n$. Every word has a heat factor between neighbouring coupons, so up to a small error it is a finite sum of products of entries, which converge.

**⟨1⟩3.** For $|I|<\frac12$ let $\mathfrak M(I)$ be the set of all $\pi(b)$ with $b_n$ supported on cells in $nI_0$ for one compact $I_0\subset I$. There is a strongly continuous unitary group $V(y)$ commuting with $D$ such that $V(y)\pi(b)V(y)^*=\pi(b')$, $b'_n=U_n^{2k_n}b_nU_n^{-2k_n}$, whenever $\pi(b)\in\mathfrak M(I)$ and $2k_n/n\to y$.

> **⟨2⟩1.** Write $U_ne_i^{(n)}=e^{2\pi is_i/n}e_i^{(n)}$. For $i,j$ in one puncture $s_i-s_j\in\mathbb Z$ is defined modulo $n$. Let $\delta_{ij}^{(n)}\in(-\frac n4,\frac n4]$ represent it modulo $\frac n2$. If $E_i,E_j<\infty$ and $\lim_{\mathcal U}|\delta_{ij}^{(n)}|=\infty$, then $\pi(b)_{ij}=0$ for every $\pi(b)\in\mathfrak M(I)$, $|I|<\frac12$.
>
> **Proof.** Take $b_n^*$ at time $0$ and $b_n$ at time $\frac n2$. This pattern is clear, with separation at least $(\frac12-|I|)n$. Displace $b_n$ by $2k$ cells at fixed time, that is by $(2k,-2k)$ in $(\xi,\eta)$. The amplitude is
> $$
> \phi_n(k)=\sum_{ij}m_{ij}\exp\Big(\frac{4\pi ik}n\delta_{ij}\Big)^{\pm1},\qquad m_{ij}=e^{-(E_i^{(n)}+E_j^{(n)})/2}\,|(b_n)_{ij}|^2\ge0 .
> $$
> By DP4 and Cauchy's estimate in each variable, $|\phi_n(k)-\phi_n(0)|\le C\frac{2|k|}n$ for $\frac{2|k|}n\le\rho_0$, with $C,\rho_0$ independent of $n$. Average over $0\le k<K$ with $\frac{2K}n\to\rho\in(0,\rho_0]$. For $\delta_{ij}\ne0$ the average of the phase has modulus at most $\big(K|\sin(2\pi\delta_{ij}/n)|\big)^{-1}\le\frac n{4K|\delta_{ij}|}$, because $|2\pi\delta_{ij}/n|\le\frac\pi2$. For large $n$ this is at most $\frac23$ if $|\delta_{ij}|\ge\rho^{-1}$. Hence $\sum_{|\delta_{ij}|\ge1/\rho}m_{ij}\le3C\rho$ for large $n$. The heat weights of the fixed pair $i,j$ have positive limits, so $|\pi(b)_{ij}|^2\le C_{ij}\rho$ for every $\rho>0$.
>
> **⟨2⟩2.** Call $i\sim j$ if they lie in one puncture and $\lim_{\mathcal U}|\delta_{ij}^{(n)}|<\infty$. Choose one index $i_0$ in each class, and put $q_i=\lim_{\mathcal U}\delta_{ii_0}^{(n)}\in\mathbb Z$ and $V(y)e_i=e^{2\pi iyq_i}e_i$. This group has the stated property.
>
> **Proof.** The relation is an equivalence, and $q_i-q_j=\lim_{\mathcal U}\delta_{ij}^{(n)}$ for $i\sim j$. For such a pair $U_n^{2k_n}\cdot U_n^{-2k_n}$ multiplies the entry by $\exp(\frac{4\pi ik_n}n\delta_{ij})\to e^{2\pi iy(q_i-q_j)}$. If $i\not\sim j$ in one puncture, both sides have vanishing entries by ⟨2⟩1. Between different punctures coupons have no entries. Another choice of $i_0$ changes $V(y)$ by one phase in each class, which changes no conjugation of a mark.
>
> **⟨2⟩QED.** $V(y)$ and $D$ are diagonal in one basis, and $V$ is continuous on each $e_i$.

**⟨1⟩4.** (N) holds.

**Proof.** Steps 1–3. The identity is a coupon, and adjoints of coupons are coupons with the same support. If $b_n$ is supported in $nI_0$, its translate by $2k_n$ cells is supported in $n(I_0+y)$ up to $o(n)$ cells, hence in $nI_1$ for a compact $I_1\subset I+y$.

**⟨1⟩5.** (DR) holds.

**Proof.** Take a clear pattern on $\mathbb T$ and a closed $Q'\subset Q$. In the $t$ reading of the lattice, composition puts later coupons to the left. In (DR) later marks stand to the right. So place the point $(t,x)$ of $\mathbb T$ near the lattice time $-nt$ and the position $nx$. This is a choice of labels and reflects no diagram. It takes $(\xi,\eta)$ to $n(-\eta,-\xi)$, so it exchanges the two diagonals, on which DP4 is symmetric, and changes no distance between shadows. Approximate the times by integers divided by $n$. The shadows of the lattice pattern lie in those of the boxes up to $O(1)$ lattice units, so DP4 applies with one $\delta$ on a rectangle slightly larger than $Q'$. It gives $f_n$ on a grid of mesh $\frac2n$ with uniformly bounded holomorphic extensions in each variable. By Cauchy's estimate the $f_n$ are uniformly Lipschitz on $Q'$. So $h=\lim_{\mathcal U}f_n$, evaluated at grid points converging to $(\alpha,\beta)$, exists, is Lipschitz and does not depend on the choice of the grid points. For fixed $\beta$ the extensions in $\alpha$ are uniformly bounded and holomorphic. Their limit along $\mathcal U$ is holomorphic with the same bound and equals $h$ at real points. The same holds for $\beta$. A displacement by $(2i,2j)$ is $i+j$ units in time and $i-j$ cells in space. Use grid points with $i-j$ even. Where the displaced time differs from the other times, ⟨1⟩2 and ⟨1⟩3 give $h=f$.

**⟨1⟩6.** The restrictions to each $\mathcal H_p\ne0$ satisfy (N) and (DR).

**Proof.** The basis of ⟨1⟩2 is adapted to the punctures and coupons act inside each puncture. So ⟨1⟩1–⟨1⟩4 hold with the vectors of one puncture only. The trace over one puncture is one of the combinations allowed in DP4, and ⟨1⟩5 applies to it.

**⟨1⟩7.** $\mathcal H_1\ne0$ and $\mathcal H_p\ne0$ for some $p\ne1$.

**Proof.** Put $z_p=\operatorname{Tr}_{\mathcal H_p}e^{-D}\ge0$. By ⟨1⟩2 this is $\lim_{\mathcal U}Z_p(n,n)$, so the turn gives $z=Cz$. Its first row is $z_1=\mathcal D^{-1}\sum_qd_qz_q$, which is positive since $\mathcal H\ne0$. If $z_q=0$ for all $q\ne1$, then $z_1=\mathcal D^{-1}z_1$, against $\mathcal D>1$.

**⟨1⟩QED.** Steps 1–7, and DP2 on $\mathcal H$ and on each $\mathcal H_p$.
