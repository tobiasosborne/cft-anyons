# How fast do the two orders of two marks approach each other at equal time?

*PR175, rate part (LM5) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Commutation](commutation.md) · [Lifts and the net](lifts.md)*

**Question.** LM1 and LM3 use an ultrafilter or compactness. Is there an estimate for coupons at finite size, uniform over the exterior, with a rate?

**Answer.** Yes, for the comparison of the two orders of $a$ and $c$ at a small Euclidean time distance $k$, with $c$ after $a$ or before it. The mark $c$ must have an arc shorter than twice the smaller gap, and there is heat on both outer sides. At $k=0$ the two expressions agree exactly, because coupons on disjoint cells commute. The rate concerns the approach to this point. In the limit it gives the commutator of the weak marks at equal time.

**Mechanism.** Read the torus along $x$. The strip that contains $c$ does not contain $a$. So it does not see at which time $a$ acts, and nothing happens when $c$ passes $a$.

This part is logically separate. Nothing else in the study uses it. It gives a second proof of LM1 at $u=0$ for such arcs.

## 1. Lemma P. Diagonal readings for more clusters and all even sizes

[PR166 DP4](../diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size) is stated for two or three clusters and sizes in $\mathcal N$. LM5 needs four clusters and the size $2\ell_n$, which need not lie in $\mathcal N$. This is a separate statement with its own proof.

**Input.** (L), (Sq) and the normalisation $f=0$ of PR166 section 2. An integer $r\ge2$, $\delta>0$ and an even $N$, not necessarily in $\mathcal N$. On the torus of $N$ cells and time $N$, a pattern of $r$ clusters of lattice marks whose $\xi$-shadows are pairwise separated by at least $\delta N$, and likewise the $\eta$-shadows. One cluster is a single mark $c$. It is displaced by $(2i,2j)$ in $(\xi,\eta)$ inside a rectangle that keeps this separation. $f_N(i,j)$ is a fixed linear combination of the puncture traces.

**Lemma P.** *There are $C(\delta,r)$ and $N_0(\delta,r,\nu)$, depending otherwise on $\mathcal C$ and $Q$ only, such that for $N\ge N_0$ the function $f_N(\cdot,j)$ extends from the integers to a holomorphic function on the vertical strip over the allowed range of $i$, bounded by $C(\delta,r)$ times the largest coefficient and the product of the norms of the marks. The same holds for $f_N(i,\cdot)$.*

**⟨1⟩1.** Lemma R(c) and Lemma S of PR166 hold on the ring of $2N$ strands for every even $N\ge N_0$.

**Proof.** Lemma R(c) is stated for all even $k,l\ge2\nu$. Its proof uses DP3(iii), which holds for all even circumferences $\ell\ge\nu$ and all real times $s\ge\nu$. The proof of Lemma S uses the size only through $d(4N-2l,2l)$ with $2\delta'N\le l\le N$, where $\delta'N$ is its margin $\mu$, and then through $a(2l,2\tau_H)$ and $a(2\tau_W,2l)$. For large $N$ the circumferences are even, all sides exceed $2\nu$, and their ratios are bounded in terms of $\delta'$.

**⟨1⟩2.** In the $\xi$ reading, with $R=R_{2N}$,
$$
 f_N(i,j)=\sum_wM_w\operatorname{Tr}_w\big(B_w\,R^{\,m_1+2i}\,U^{2j}\gamma_wU^{-2j}\,R^{\,m_2-2i}\big).
$$
Here $\gamma$ is the strip of $c$. $B$ is the product of the strips of the other $r-1$ clusters, the free rows between them and the closing translation. The integers $m_1,m_2$ are even, and $m_1+2i,m_2-2i>0$ on the allowed range.

**Proof.** This is DP4 ⟨1⟩1. The basis $(0,-2N),(N,N)$ of the cycles and Lemma R(a) are available for every even $N$. Give each strip a margin of $\delta N/4$ around its shadow and choose all cuts of one parity. Then all strips and gaps have even numbers of rows. The shadows of the $r$ clusters are disjoint, so the strips are disjoint. Their number does not enter.

**⟨1⟩3.** $\|\gamma\|_2\le C(\delta)\|c\|$, and $\|B\|_2$ is at most $C(\delta,r)$ times the product of the norms of the other marks.

**Proof.** Use Lemma S for each strip and $\|XY\|_2\le\|X\|_2\|Y\|_2$ for the $r-1$ strips in $B$. The translation is unitary. The free rows number at most $N$. For $0\le k\le N$, $\|R\|^k\le\max(1,d(2N,2N))^{1/2}$ because $\|R\|^{2N}\le\operatorname{Tr}R^{2N}$. This is bounded by Lemma R(c).

**⟨1⟩QED.** Replace $R^{m_1+2i}$ by $(R^2)^{m_1/2+\zeta}$ and $R^{m_2-2i}$ by $(R^2)^{m_2/2-\zeta}$, both zero on $\ker R$. Since $R^2\ge0$ and both exponents have positive real part on the strip, this is holomorphic there, agrees with ⟨1⟩2 at integers $\zeta=i$, and the product of the two operator norms is at most $\|R\|^{m_1+m_2}$. Use ⟨1⟩3. For $j$ use the $\eta$ reading, by the symmetry of the lattice under exchange of the diagonals.

## 2. LM5

**Input.** (L), (Sq) and the normalisation $f=0$ of [PR166 DP3–DP4](../diagonal-propagation/lattice.md#1-dp3-one-closed-number-controls-all-shapes), all punctures together. $A,I$ are disjoint closed arcs with gaps $r_1,r_2>0$ and $|I|<2\min(r_1,r_2)$. Fix $\ell_0$ with $2|I|<\ell_0<|I|+2\min(r_1,r_2)$ and $\ell_n\in8\mathbb N$ with $\ell_n/n\to\ell_0$. Put $p=\frac34\ell_n$, $p'=\frac14\ell_n$. In this section $T_n^0=1$, also on $\ker T_n$.

**Output LM5.** *There are $C$, $\delta>0$ and $n_0$, depending on $\mathcal C,Q,\nu,A,I,\ell_0$ and the sequence $\ell_n$ only, such that for all $n\in\mathcal N$ with $n\ge n_0$, all $a\in M_n(A)$, $c\in M_n(I)$ and all even $k$ with $0\le k\le\delta n$*
$$
 \big\|T_n^{p}\,a\,T_n^{k}\,c\,T_n^{p'-k}-T_n^{p-k}\,c\,T_n^{k}\,a\,T_n^{p'}\big\|_2\le C\Big(\frac kn\Big)^{1/4}\|a\|\,\|c\| .          \tag{1}
$$

**⟨1⟩1.** For even $k\in[-\delta n,\delta n]$ let $X(k)$ be the first operator in (1) at $k$ if $k\ge0$, and the second at $|k|$ if $k<0$. Then $\mathcal K(k,k')=\operatorname{Tr}X(k')^*X(k)$ is the amplitude, summed over the punctures, of the torus of $n$ cells and time $2\ell_n$ with $a$ at time $0$, $a^*$ at $\frac{\ell_n}2$, $c$ at $k$ and $c^*$ at $\frac{\ell_n}2-k'$. Here times increase to the right in the products, and as in PR166 DP5 ⟨1⟩5 a mark at time $s$ is placed at the lattice time $-s$. The formula is the same for all signs.

**Proof.** In $X(k)$ the total exponent to the left of $a$ is $p$ and to the right $p'$, for both signs, and $c$ stands at distance $k$ to the right of $a$. In $X(k')^*$ the order is reversed. So $a^*$ is at $2p'=\frac{\ell_n}2$, $c^*$ at $2p'-k'$, and the time closes after $2p+2p'=2\ell_n$. At $k=0$, with $T_n^0=1$, the two coupons act on disjoint cells at one cut.

**⟨1⟩2.** For small $\delta$ and large $n$
$$
 \mathcal K(k,k')=\sum_wM_w\operatorname{Tr}_w\big(\mathsf a_w\,\gamma_w(k,k')\big),
$$
with constants $M_w$ depending on $\mathcal C$ only. Here $\gamma(k,k')$ is the operator in the $x$ reading of the strip of $\ell_n$ columns centred at $I$ up to $O(1)$ columns. It contains $c$ and $c^*$ and no other mark. The operator $\mathsf a$ of the other $n-\ell_n$ columns contains $a,a^*$ and does not depend on $k,k'$. Moreover $\|\mathsf a\|_2\le C\|a\|^2$.

> **⟨2⟩1.** The formula holds.
>
> **Proof.** [Lemma R(a)](../diagonal-propagation/lattice.md#2-dp4-diagonal-readings-at-finite-size), with cuts at integer $x$. The strip exceeds $I$ on each side by $\frac{\ell_0-|I|}2n+o(n)$ columns, which is less than $r_in$ by a positive fraction of $n$. So its ends lie in the gaps, and $\ell_0<|I|+r_1+r_2=1-|A|<1$.
>
> **⟨2⟩QED.** $\|\mathsf a\|_2^2$ is the trace of the strip glued to its reflection in a line $x=$ const, by [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace). It is a combination of $t$ traces on a ring of $2(n-\ell_n)$ cells over time $2\ell_n$, with $a,a^*$ and their images, which have the same norms and lie on disjoint cells. By Hölder's inequality it is at most $C\|a\|^4\,a(2(n-\ell_n),2\ell_n)$ with the number $a(\cdot,\cdot)$ of DP3. Use DP3(iii). This is the argument of [DP8 ⟨1⟩1 ⟨2⟩3](../diagonal-propagation/extensions.md#4-dp8-what-of-tc-follows).

**⟨1⟩3.** If $\delta$ is small, then $\|\gamma(k,k')-\gamma(l,k')\|_2^2\le C\,\frac{|k-l|}n\,\|c\|^4$ for even $k,l,k'\in[-\delta n,\delta n]$ and $n\ge n_0$.

> **⟨2⟩1.** $g(k_1,k_2)=\langle\gamma(k_1,k'),\gamma(k_2,k')\rangle_2$ is a fixed combination of puncture traces of the torus of $2\ell_n$ cells and time $2\ell_n$ with four marks. These are $c$ at time $k_2$ and place $x_0$, an image of $c$ at time $k_1$, and $c^*$ and an image of it at time $\frac{\ell_n}2-k'$. The images are at the place $x_0+\ell_n+O(1)$. All four are lattice marks at integer times and have norm $\|c\|$.
>
> **Proof.** Glue the strip to its reflection in a line $x=$ const at integer $x$ and use Lemma R(a), as in ⟨1⟩2. This reflection keeps the lattice time and the cut parity. It is the reflection in time followed by a half-turn. So it takes the composite $KbK$ of a coupon with its factors $F^{1/2}$ to $\Theta(KbK)$, $\Theta(g)=(g^*)^\vee$, as in Lemma S ⟨1⟩4 ⟨2⟩3. $\Theta$ is multiplicative, preserves norms and fixes $F^{1/2}$. Hence the image is a coupon of the same norm between the same factors, on consecutive cells.
>
> **⟨2⟩2.** Put $\theta=\frac12(\frac{\ell_0}2-|I|)>0$. If $\delta$ is small and $n$ is large, then for all $k_1,k_2,k'\in[-\delta n,\delta n]$ the four marks form a clear pattern of four clusters with separation at least $\theta n$. This stays true if one of the marks is displaced further by at most $\delta n$ in each of the lattice coordinates $\xi,\eta$.
>
> **Proof.** Modulo $2\ell_n$, at $k_1=k_2=k'=0$, the centres of the shadows in the lattice coordinates are $x_0,\ x_0+\ell_n,\ x_0\pm\frac{\ell_n}2$ for $\xi$ and $-x_0,\ -x_0+\ell_n,\ -x_0\pm\frac{\ell_n}2$ for $\eta$, up to $O(1)$. Neighbours are at distance $\frac{\ell_n}2+O(1)$, and each shadow has length $|I|n+O(1)$. So the separation is at least $2\theta n-o(n)$. The displacements reduce it by at most $4\delta n$.
>
> **⟨2⟩3.** $|g(k_1,k_2)-g(k_1,k_2')|\le C\frac{|k_2-k_2'|}n\|c\|^4$ for even $k_2,k_2'\in[-\delta n,\delta n]$, and the same in $k_1$.
>
> **Proof.** Raising $k_2$ by $2$ lowers the lattice time of $c$ by $2$ at fixed place. This is one lattice step $(-2,0)$ and one step $(0,-2)$ in $(\xi,\eta)$, with an intermediate place shifted by one cell. By ⟨2⟩2 all positions on the way lie in rectangles on which Lemma P applies with $N=2\ell_n$, $r=4$ and separation $\theta n$, and which extend by $\delta n$ beyond them in each coordinate. So Cauchy's estimate on disks with a radius proportional to $n$ bounds the change in each step by $\frac Cn\|c\|^4$. Add the steps from $k_2'$ to $k_2$. For $k_1$ use $g(k_1,k_2)=\overline{g(k_2,k_1)}$.
>
> **⟨2⟩QED.** $\|\gamma(k,k')-\gamma(l,k')\|_2^2=[g(k,k)-g(k,l)]-[g(l,k)-g(l,l)]$.

**⟨1⟩QED.** By ⟨1⟩2, ⟨1⟩3 and the Cauchy–Schwarz inequality $|\mathcal K(k,k')-\mathcal K(l,k')|\le C\big(\frac{|k-l|}n\big)^{1/2}\|a\|^2\|c\|^2$. Both signs of $k$ and $l$ are allowed, since $a$ is not in the strip of $\gamma$. Finally
$$
 \|X(k)-X(-k)\|_2^2=[\mathcal K(k,k)-\mathcal K(-k,k)]-[\mathcal K(k,-k)-\mathcal K(-k,-k)].
$$

**Consequence.** Take $k_n/n\to s>0$ along $\mathcal U$ and then $s\downarrow0$. By PR166 DP5 ⟨1⟩2 the left side of (1) tends to $\|e^{-\frac34\ell_0D}[\pi(a),\pi(c)]e^{-\frac14\ell_0D}\|_2$, which is therefore zero.

**What the bound does not say.** It has heat on both outer sides. It gives no bound for $\|(ac'-c'a)T_n^s\|$ with $c'=T_n^kcT_n^{-k}$ or for any product with heat on one side only. So it gives no lift at finite size with a rate.
