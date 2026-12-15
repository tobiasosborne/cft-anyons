# Short penalties on the dimer chain

*15 December 2026. W28′. Argument by GPT-6.3 Astra, written by Sonnet 5.5. Opus 5.5 checked items 1 to 6 and added the cyclic argument. Sonnet 5.5 checked item 7 and its application. See the [review](reviews/dimer-range.md).*

**Question.** The block penalties $q_{m_i+m_{i+1}}$ of W28 act on widths $2b$ to $2b+2$ with $b$ large. If their sum has a uniform gap above the two dimerisations, does the sum of every translate of one fixed projector of width $3$ or $4$ have the same kernel and a gap of the same order?

**Answer in brief.** Yes (W28′), with width $4$ for every $d>1$ and width $3$ exactly when $d>\sqrt2$. Write $S_l\subset B^{\otimes l}$ for the subobject spanned by the two dimer patterns of [W27](dimer-local.md). For $l\ge5$ one has $S_l=(S_{l-1}\otimes B)\cap(B\otimes S_{l-1})$. The two patterns of $S_{l-2}$ in the middle are independent, since their overlap is at most $1/d$. In the resulting coordinates the left and right constraints pin different legs, so they become independent conditions and their intersection is $S_l$. One step lower, $S_4=(S_3\otimes B)\cap(B\otimes S_3)$ is the identity $(U_1+U_2)\cap(U_2+U_3)=U_2+(U_1\cap U_3)$ for cup ranges. It follows once $U_2$ meets $U_1+U_3$ trivially, and a Gram operator $(1-2/d^2)+d^{-2}\beta\beta^*$ gives this for $d>\sqrt2$. So all translates of $q_r$ inside $B^{\otimes l}$ have common kernel $S_l$ for every $l\ge r$. A finite block then compares the short sum with each block-pair penalty at the cost of a factor $2$ for double counting. The bend $C$ carries an ordered translate one letter to the right, and the two dimerisations are exchanged by $C$, so the translates through the end of the word add positive terms with the same kernel. This gives the cyclic hypothesis (G) of [W30](hopping-gap.md) for the single penalty $q_r$.

## 1. Setting

Let $\mathcal C$ be a unitary fusion category, $B$ a simple self-dual object with $d=d_B>1$ and $\beta\in\mathrm{Hom}(1,B^{\otimes2})$ a unit vector, so $\beta^*\beta=1$. Put $\beta^k=\beta^{\otimes k}$ and write $B^l$ for $B^{\otimes l}$. By the Signs paragraph of [W27](dimer-local.md) §3, $(\beta^*\otimes1_B)(1_B\otimes\beta)=\omega1_B$ with $\omega=\nu_zd^{-1}$ real and $\nu_z=\pm1$. Its adjoint is the other zigzag. Only $|\omega|=d^{-1}$ is used below.

*Subobjects.* A subobject of $Z$ is an orthogonal projection $P\in\mathrm{End}(Z)$. Put $\mathrm{Hom}(X,P)=\{f\in\mathrm{Hom}(X,Z)\mid Pf=f\}$. For simple $X$ these are subspaces of the Hilbert spaces $\mathrm{Hom}(X,Z)$ with $\langle f,g\rangle=f^*g$, on which $\mathrm{End}(Z)$ acts faithfully. So the meet $P\wedge Q$ and the join $P\vee Q=\mathrm{supp}(P+Q)$ satisfy
$$\mathrm{Hom}(X,P\wedge Q)=\mathrm{Hom}(X,P)\cap\mathrm{Hom}(X,Q),\qquad\mathrm{Hom}(X,P\vee Q)=\mathrm{Hom}(X,P)+\mathrm{Hom}(X,Q)$$
for every $X$. For an isometry $w\colon Z'\to Z$ write $\mathrm{ran}\,w$ for $ww^*$, so $\mathrm{Hom}(X,\mathrm{ran}\,w)=w\,\mathrm{Hom}(X,Z')$. The maps $T\mapsto1_{B^i}\otimes T\otimes1_{B^j}$ are unital $*$-homomorphisms of finite-dimensional C$^*$-algebras. They are injective, since $dT=(1\otimes R^*)(T\otimes1_{B\bar B})(1\otimes R)$ for the standard cup $R$ of $B$, hence isometric. They preserve meets because $P\wedge Q=\lim_n(PQ)^n$, and joins because $P\vee Q=1-(1-P)\wedge(1-Q)$. In particular $\mathrm{ran}(w)\otimes B=\mathrm{ran}(w\otimes1_B)$. Writing $S\otimes B$ means applying $T\mapsto T\otimes1_B$ to the projection of $S$. The interchange law gives that $P\otimes1$ and $1\otimes P'$ commute. No tensor product of vector spaces is formed anywhere.

*Patterns.* For $l\ge2$ and $q=l\bmod2$ the isometries of W27 are
$$v_0^{(l)}=\beta^{\lfloor l/2\rfloor}\otimes1_{B^q}\colon B^q\to B^l,\qquad v_1^{(l)}=1_B\otimes\beta^{\lfloor(l-1)/2\rfloor}\otimes1_{B^{1-q}}\colon B^{2-q}\to B^l .$$
Put $S_l=\mathrm{ran}\,v_0^{(l)}\vee\mathrm{ran}\,v_1^{(l)}$ and $q_l=1-S_l$. Then $v_1^{(2)}=1_{B^2}$, so $S_2=B^2$ and $q_2=0$. Also $S_3=\mathrm{ran}(\beta\otimes1_B)\vee\mathrm{ran}(1_B\otimes\beta)$. For $l\ge r$ let
$$Q^{(r)}_l=\sum_{i=0}^{l-r}1_{B^i}\otimes q_r\otimes1_{B^{l-r-i}}\ \in\ \mathrm{End}(B^l).$$

*The chain.* Let $M_p=\mathrm{Hom}(1,B^p)$ with $\langle f,g\rangle=f^*g$, on which $\mathrm{End}(B^p)$ acts by postcomposition. For $T\in\mathrm{End}(B^l)$ or a subobject $T$ of $B^l$ let $T^{[j]}$ be $T$ on slots $j,\dots,j+l-1$ with the identity elsewhere. Put $F^{(r)}_p=\sum_{j=1}^{p-r+1}q_r^{[j]}$. Following W28, fix $b\ge r-1$ and split $p$ into $s\ge2$ ordered blocks of lengths $m_i\in\{b,b+1\}$. The windows are $w_i$ of length $l_i=m_i+m_{i+1}\in\{2b,2b+1,2b+2\}$ beginning at slot $1+m_1+\dots+m_{i-1}$, for $1\le i<s$. Put $G_p=\sum_{i<s}q_{l_i}^{[w_i]}$ and $K_p=\mathrm{Hom}(1,S_p)$. Let $\Pi_p$ be the orthogonal projection of $M_p$ onto $K_p$.

*W28 input* (H28). $G_p\ge a(1-\Pi_p)$ on $M_p$ for all $p\ge p_0$, with $a>0$ independent of $p$. This input is established for the same patterns by [W28](dimer-gap.md) with the block lengths specified below.

## 2. Results

**W28′.** Under §1, let $r=4$, or $r=3$ with $d>\sqrt2$.

1. *Nesting.* For $l\ge5$ and every $d>1$, $S_l=(S_{l-1}\otimes B)\wedge(B\otimes S_{l-1})$. For $l=4$ the same holds if and only if $d>\sqrt2$.
2. *Dimension.* $S_3\cong B\oplus B$, so $\dim q_3=d(d^2-2)$. Hence $d\ge\sqrt2$, and $q_3=0$ exactly when $d=\sqrt2$. Always $q_2=0$.
3. *Kernel.* For every $l\ge r$ the kernel of $Q^{(r)}_l$ is $S_l$. For $r=3$ and $d=\sqrt2$ it fails, since $Q^{(3)}_l=0$ and $S_l\ne B^l$ for $l\ge4$.
4. *Local comparison.* For $l\ge r$ let $\gamma^{(r)}_l>0$ be the least nonzero eigenvalue of $Q^{(r)}_l$. Then $\gamma^{(r)}_lq_l\le Q^{(r)}_l\le(l-r+1)q_l$.
5. *Chain.* Let $c=\min_{l\in\{2b,2b+1,2b+2\}}\gamma^{(r)}_l$, which depends on $b$, $r$ and $\mathcal C$ only. For every $p\ge2b$ and every admissible split
   - (a) $\ker F^{(r)}_p=\ker G_p=K_p$. It is spanned by $\eta_p$ and $\zeta_p$ of W27 with dimension $2$ for even $p$, and it is $0$ for odd $p$. Every translate $q_r^{[j]}$ annihilates $K_p$, so $\Pi_p$ commutes with each of them.
   - (b) $\tfrac c2\,G_p\le F^{(r)}_p\le(2b+3-r)\,G_p$.
   - (c) If H28 holds then $F^{(r)}_p\ge\tfrac{ca}2(1-\Pi_p)$ for $p\ge p_0$, with $c$ and $a$ independent of $p$. Conversely a gap $a'$ of $F^{(r)}_p$ gives $G_p\ge\frac{a'}{2b+3-r}(1-\Pi_p)$.
6. *Half-$E_8$.* For its simple $x$ one has $d_x=[3]=1+2\cos(\pi/15)>\sqrt2$ by H1 of [half-e8.md](half-e8.md), so $r=3$ applies.

7. *Cyclic translates.* Let $C$ be the right bend $L_B^{-1}$ of [W11](hopping.md) on $M_p$ at the trivial puncture, so $C^p=1$. For $p\ge r$ put
   $$T^{(r)}_p=\sum_{j=1}^{p}C^{j-1}(q_r\otimes1_{B^{p-r}})C^{1-j}.$$
   The terms with $j\le p-r+1$ are $q_r^{[j]}$, so $T^{(r)}_p$ is $F^{(r)}_p$ plus $r-1$ positive seam terms. Its kernel is $K_p$, and $\Pi_p$ commutes with $C$ and with every term. If H28 holds then $T^{(r)}_p\ge\frac{ca}2(1-\Pi_p)$ for $p\ge\max(p_0,2b)$.

**Passage to W30.** W28 uses the same $\beta$ up to a phase, the same $v^l_\sigma$, $q_l$ and $M_p$, and blocks of lengths $b$ and $b+1$ paired as here. So W28 items 2 and 4 give H28 with $a=1-2\varepsilon_{28}$ and $p_0=b^2-b$, for every $b\ge3$ with $d^{\lfloor(b-1)/2\rfloor}>21.98$, where $\varepsilon_{28}$ is the $\varepsilon$ of W28. Take $r=3$ if $d>\sqrt2$ and $r=4$ if $d=\sqrt2$. By item 2 no other $d>1$ occurs, and $b\ge3\ge r-1$. Item 7 then gives hypothesis (G) of W30 for the one-element list $\{q_r\}$ with $\ell=r$, $p_0=b^2-b$ and gap $c(1-2\varepsilon_{28})/2$, and its $P_p$ is $\Pi_p$. The width $r$ is fixed. The block length $b$ and the constant $c$ depend on $d$ and $\mathcal C$ and enter only the gap. At $d=\sqrt2$ one may take $b=19$, and for half-$E_8$ one may take $b=7$. Width $4$ is also allowed when $d>\sqrt2$. The block estimate used here is [W28](dimer-gap.md) item 4.

## 3. Proofs

**Step 1 (overlap).** Let $L=l-2\ge3$ and $u_\sigma=v_\sigma^{(L)}$. The snake lemma of W27 gives, for $L=2h+1$,
$$u_0^*u_1=(\beta^{h*}\otimes1_B)v_1^{(L)}=\omega^h1_B,$$
and for $L=2h$, where the snake leaves $v_1^{(2)}=1_{B^2}$,
$$u_0^*u_1=\beta^*(\beta^{(h-1)*}\otimes1_{B^2})v_1^{(L)}=\omega^{h-1}\beta^* .$$
So $\lVert u_0^*u_1\rVert=d^{-\lfloor(L-1)/2\rfloor}\le d^{-1}$. At $L=2$ the norm is $1$, since $\beta\in\mathrm{ran}\,v_1^{(2)}$. Put $s_0=q$, $s_1=2-q$ and $T_\sigma=1_B\otimes u_\sigma\otimes1_B\colon B^{s_\sigma+2}\to B^l$. These are isometries with $\lVert T_0^*T_1\rVert\le d^{-1}$. For $\Theta=[T_0\ T_1]$ one has
$$\Theta^*\Theta=\begin{pmatrix}1&T_0^*T_1\\T_1^*T_0&1\end{pmatrix}\ge(1-d^{-1})\,1 ,$$
so $\Theta$ is a monomorphism. Every $f\in\mathrm{Hom}(X,\mathrm{ran}\,T_0\vee\mathrm{ran}\,T_1)$ is $T_0g_0+T_1g_1$ with unique $g_\sigma$. The change of coordinates $f\mapsto(g_0,g_1)$ is invertible and not unitary.

**Box rule.** For subobjects $A_\sigma\subseteq B^{s_\sigma+2}$ let $\langle A_0,A_1\rangle$ have $\mathrm{Hom}(X,\cdot)=T_0\mathrm{Hom}(X,A_0)+T_1\mathrm{Hom}(X,A_1)$. By uniqueness of coordinates,
$$\langle A_0,A_1\rangle\wedge\langle A_0',A_1'\rangle=\langle A_0\wedge A_0',\,A_1\wedge A_1'\rangle .$$

**Step 2 (nesting for $l\ge5$).** Write $\lambda_n=\mathrm{ran}(\beta\otimes1_{B^n})$ and $\rho_n=\mathrm{ran}(1_{B^n}\otimes\beta)$ in $B^{n+2}$, and $1$ for the whole object. Reading cups off the definitions, the interchange law gives the following identities.

- *$l=2m$ even, so $n=2$.* $v_0^{(l-1)}\otimes1_B=T_1(\beta\otimes1_{B^2})$, $v_1^{(l-1)}\otimes1_B=T_0$, $1_B\otimes v_0^{(l-1)}=T_0$, $1_B\otimes v_1^{(l-1)}=T_1(1_{B^2}\otimes\beta)$, $v_0^{(l)}=T_1(\beta\otimes\beta)$, $v_1^{(l)}=T_0$.
- *$l=2m+1$ odd, so $n=1$.* $v_0^{(l-1)}\otimes1_B=T_1(\beta\otimes1_B)$, $v_1^{(l-1)}\otimes1_B=T_0$, $1_B\otimes v_0^{(l-1)}=T_0(1_B\otimes\beta)$, $1_B\otimes v_1^{(l-1)}=T_1$, $v_0^{(l)}=T_1(\beta\otimes1_B)$, $v_1^{(l)}=T_0(1_B\otimes\beta)$.

Hence in the coordinates of Step 1
$$\text{even}\quad\begin{cases}S_{l-1}\otimes B=\langle1,\lambda_2\rangle\\B\otimes S_{l-1}=\langle1,\rho_2\rangle\\S_l=\langle1,\lambda_2\wedge\rho_2\rangle\end{cases}\qquad\text{odd}\quad\begin{cases}S_{l-1}\otimes B=\langle1,\lambda_1\rangle\\B\otimes S_{l-1}=\langle\rho_1,1\rangle\\S_l=\langle\rho_1,\lambda_1\rangle .\end{cases}$$
For the even $S_l$ one uses $\lambda_2\wedge\rho_2=\mathrm{ran}(\beta\otimes\beta)$. Indeed $\lambda_2$ and $\rho_2$ have projections $\beta\beta^*\otimes1_{B^2}$ and $1_{B^2}\otimes\beta\beta^*$, which commute by the interchange law, so their meet is their product $(\beta\otimes\beta)(\beta\otimes\beta)^*$. The box rule gives $(S_{l-1}\otimes B)\wedge(B\otimes S_{l-1})=S_l$ in both parities. The smallest cases are $l=5$ with $L=3$ and $l=6$ with $L=4$. Only $d>1$ was used. $\square$

**Step 3 ($l=4$).** Let $P_1=\beta\beta^*\otimes1_{B^2}$, $P_2=1_B\otimes\beta\beta^*\otimes1_B$, $P_3=1_{B^2}\otimes\beta\beta^*$ with ranges $U_i$. Then $S_3\otimes B=U_1\vee U_2$, $B\otimes S_3=U_2\vee U_3$ and $S_4=U_2\vee(U_1\wedge U_3)$, since $P_1P_3=P_3P_1$ projects onto $U_1\wedge U_3=\mathrm{ran}(\beta\otimes\beta)$. Suppose $U_2\wedge(U_1\vee U_3)=0$. Take $a_1+a_2=b_2+b_3$ with $a_i,b_i\in\mathrm{Hom}(X,U_i)$. Then $a_1-b_3=b_2-a_2$ lies in $\mathrm{Hom}(X,U_2)\cap\mathrm{Hom}(X,U_1\vee U_3)=0$, so $b_2=a_2$ and $a_1=b_3\in\mathrm{Hom}(X,U_1\wedge U_3)$. This is $(U_1+U_2)\cap(U_2+U_3)=U_2+(U_1\cap U_3)$, that is $S_4=(S_3\otimes B)\wedge(B\otimes S_3)$.

It remains to show $U_2\wedge(U_1\vee U_3)=0$ for $d>\sqrt2$. Let $V=1_B\otimes\beta\otimes1_B\colon B^2\to B^4$, an isometry onto $U_2$, and $\Pi=(1-P_1)(1-P_3)$, the projection onto $(U_1\vee U_3)^\perp$. By the zigzag, $(\beta^*\otimes1_{B^2})V=\omega1_{B^2}$ and $(1_{B^2}\otimes\beta^*)V=\bar\omega1_{B^2}$. Hence $(\beta^*\otimes\beta^*)V=\bar\omega\beta^*$, and with $|\omega|^2=d^{-2}$
$$V^*\Pi V=1-V^*P_1V-V^*P_3V+V^*P_1P_3V=\Big(1-\frac2{d^2}\Big)1_{B^2}+\frac1{d^2}\beta\beta^* .$$
For $d^2>2$ this is at least $(1-2/d^2)1$. If $f=Vg$ lies in $\mathrm{Hom}(X,U_1\vee U_3)$ then $\Pi Vg=0$, so $g^*V^*\Pi Vg=0$ and $g=0$. This proves the "if". For $d^2=2$ see Step 4. $\square$

**Step 4 (dimension, item 2).** For $\Theta=[\beta\otimes1_B\ \ 1_B\otimes\beta]$ one has $\Theta^*\Theta=\begin{pmatrix}1&\omega\\\bar\omega&1\end{pmatrix}$, which is invertible since $|\omega|<1$. So $\Theta$ is a monomorphism and $S_3\cong B\oplus B$ of dimension $2d$. Then $\dim q_3=d^3-2d\ge0$, with equality exactly when $q_3=0$, since the dimension is faithful on projections. At $d^2=2$ one has $S_3=B^3$, so $(S_3\otimes B)\wedge(B\otimes S_3)=B^4$. But $\dim S_4\le\dim U_2+\dim(U_1\wedge U_3)=d^2+1=3<d^4$, so $S_4\ne B^4$ and the "only if" in item 1 follows. In the same way $\dim S_l\le1+d^2<d^l$ for $l\ge4$ and $d^2\ge2$. The identity $q_2=0$ was noted in §1. $\square$

**Step 5 (kernel, item 3).** Let $N_l=\bigwedge_{j=1}^{l-r+1}S_r^{[j]}\subseteq B^l$, the common range of $1-q_r$ at all positions. It is the kernel of $Q^{(r)}_l$, because a sum of positive operators has the meet of the kernels as its kernel. Then $N_r=S_r$. The translates in $B^{l+1}$ at slots $1,\dots,l-r+1$ have meet $N_l\otimes B$ and those at slots $2,\dots,l-r+2$ have meet $B\otimes N_l$, since $\otimes$ preserves meets. So $N_{l+1}=(N_l\otimes B)\wedge(B\otimes N_l)$. If $N_l=S_l$ this is $S_{l+1}$ by Step 2 when $l+1\ge5$, and by Step 3 for $l+1=4$, $r=3$. For $r=4$ every step has $l+1\ge5$. For $r=3$ and $d=\sqrt2$ one has $q_3=0$, so the kernel is $B^l$, which differs from $S_l$ by Step 4. $\square$

**Step 6 (comparison, item 4).** $Q=Q^{(r)}_l\ge0$ has kernel $S_l$ by Step 5, so its support is $q_l$. In the finite-dimensional algebra $\mathrm{End}(B^l)$ this gives $Q\ge\gamma q_l$ with $\gamma$ the least nonzero eigenvalue. Also $S_l\subseteq\mathrm{ran}(1-q_r)^{[i]}$ gives $q_r^{[i]}\le q_l$ for each of the $l-r+1$ terms, so $Q\le(l-r+1)q_l$. $\square$

**Step 7 (chain, item 5).** Since $r\le b+1$, a translate of width $r$ meets at most two consecutive blocks, so it lies in some window. It lies in two windows only when it lies inside one block, and never in three, since $w_{i-1}\cap w_{i+1}$ is empty as a slot set. Let $Q_i$ be the sum of the translates inside $w_i$. Then $Q_i$ is $Q^{(r)}_{l_i}$ placed at $w_i$, and
$$\sum_iQ_i\le2F^{(r)}_p,\qquad F^{(r)}_p\le\sum_iQ_i .$$
Apply $T\mapsto1\otimes T\otimes1$, which preserves order, to Step 6. Then $Q_i\ge c\,q_{l_i}^{[w_i]}$ and $Q_i\le(2b+3-r)q_{l_i}^{[w_i]}$. With the displayed bounds this gives (b). For (a) let $f\in M_p$. If $G_pf=0$ then $f$ lies in each $S_{l_i}^{[w_i]}$, which by Step 5 is the meet of the translates of $S_r$ inside $w_i$. So $f$ lies in every translate, as each lies in some window, and $F^{(r)}_pf=0$. Conversely $F^{(r)}_pf=0$ puts $f$ in $\mathrm{Hom}(1,S_p)=K_p$ by Step 5 with $l=p$. Also $K_p\subseteq\ker G_p$, since $S_p$ is the meet of all translates of $S_r$, which lies below the meet of those inside $w_i$, namely $S_{l_i}^{[w_i]}$. Thus $\ker F^{(r)}_p=\ker G_p=K_p$. Now $K_p=v_0^{(p)}\mathrm{Hom}(1,B^q)+v_1^{(p)}\mathrm{Hom}(1,B^{2-q})$. For odd $p$ both spaces are $\mathrm{Hom}(1,B)=0$, since $B$ is simple and $\ne1$. For even $p=2h$ they give $\mathbb C\eta_p+\mathbb C\,v_1^{(p)}\beta$, and $v_1^{(p)}\beta=\nu_C\zeta_p$ by W27 item 1, whose overlap with $\eta_p$ has modulus $d^{1-h}<1$, so $\dim K_p=2$. Each $q_r^{[j]}$ is self-adjoint and kills $K_p$, so $q_r^{[j]}\Pi_p=\Pi_pq_r^{[j]}=0$. For (c), $F\ge\frac c2G\ge\frac{ca}2(1-\Pi_p)$ by (b) and H28, and conversely $G\ge F/(2b+3-r)$. $\square$

**Step 8 (item 6).** The generating simple of half-$E_8$ has $d=[3]=1+2\cos(\pi/15)\approx2.96$ by H1 of [half-e8.md](half-e8.md), so $d>\sqrt2$. $\square$

**Step 9 (item 7 and the passage).** W11 Step 1 gives $C((X\otimes1_B)g)=(1_B\otimes X)Cg$ for $X\in\mathrm{End}(B^{p-1})$ and $g\in M_p$, so $C(X\otimes1_B)C^{-1}=1_B\otimes X$ on $M_p$. Hence $Cq_r^{[i]}C^{-1}=q_r^{[i+1]}$ whenever $i\le p-r$, and induction from $i=1$ gives $C^{j-1}q_r^{[1]}C^{1-j}=q_r^{[j]}$ for $j\le p-r+1$. For even $p$, $C\eta_p=\zeta_p$ and $C\zeta_p=\eta_p$ by W27 item 1, and $K_p=0$ for odd $p$. So $CK_p=K_p$, and $\Pi_p$ commutes with the unitary $C$. Each term $C^{j-1}q_r^{[1]}C^{1-j}$ kills $K_p$, because $C^{1-j}K_p=K_p$ and $q_r^{[1]}$ kills $K_p$ by item 5(a). Thus $K_p\subseteq\ker T^{(r)}_p\subseteq\ker F^{(r)}_p=K_p$, the middle inclusion because all terms are positive and $F^{(r)}_p$ is a subsum. The bound is $T^{(r)}_p\ge F^{(r)}_p$ with item 5(c).

For the passage, W28 item 2 gives $\ker G_p=\mathrm{span}\{\eta_p,\zeta_p\}=K_p$ and W28 item 4 gives $\mathrm{spec}\,G_p\subset\{0\}\cup[1-2\varepsilon_{28},\infty)$ for $p\ge b^2-b$ when $s<1/7$. By W28 item 5 the displayed condition $d^{\lfloor(b-1)/2\rfloor}>21.98$ suffices. That is H28. Since $b^2-b\ge2b\ge r$, item 7 applies for $p\ge b^2-b$. The kernel $P_p$ of (G) is $\bigcap_j\ker C^{j-1}q_r^{[1]}C^{1-j}=K_p$. For $d=\sqrt2$, $\sqrt2^{\,9}\approx22.6$ gives $b=19$, and for $d=[3]$, $[3]^3\approx25.8$ gives $b=7$. $\square$

## 4. Scope and what is not claimed

- *Hypotheses.* A unitary fusion category, a simple self-dual $B$ with $d>1$ and the standard solutions. The proof uses $|\omega|=d^{-1}$ and the interchange law. It uses no braiding, no lift to the centre, no faithful functor to vector spaces and no tensor product of multiplicity spaces.
- *Widths.* For the penalties $q_r=1-S_r$ width $2$ is zero for every $d$, width $3$ works exactly when $d>\sqrt2$ and width $4$ works for every $d>1$. Nothing is claimed about other projectors of small width. In particular for $d=\sqrt2$ nothing is claimed about a width-$3$ replacement.
- *Constants.* $c$ depends on $b$ and $\mathcal C$ and is not computed. No bound uniform in $b$ is claimed, and $b$ is fixed. W28 supplies $a$ for the chosen $b$.
- *Word, not ring.* Items 1 to 6 concern the open word. Item 7 adds the translates through the end of the word, defined as $C$-conjugates. That a window of the physical ring at any position acts on the word as one of these conjugates is [W30](hopping-gap.md) Lemma 2.
- *Not physical.* No statement about the hopping plus penalty Hamiltonian is made here. That is W30, which consumes the passage above. No conformal consequence and no claim about any dynamics.
- *Kernel only as stated.* $\ker F^{(r)}_p=K_p$ holds for every $p\ge2b$ and does not use H28.

## 5. Dependencies

- [W27](dimer-local.md) for the patterns, the zigzag sign, the snake lemma and item 1 on $\eta_p$, $\zeta_p$ and $C$.
- [W11](hopping.md) Step 1 and item 1 for the naturality of $C$ and $C^p=1$, used in item 7.
- [W28](dimer-gap.md) items 2, 4 and 5 for H28, used in item 5(c), item 7 and the passage, and nowhere else.
- [half-e8.md](half-e8.md) H1 for $d_x$ in item 6.

## 6. Diagnostics

Not evidence for the proofs. Scratch scripts, not committed, were run in two settings.

*Path representations.* $B$ was the generator of Temperley–Lieb categories with $d=\sqrt2$, $2\cos(\pi/5)$, $2\cos(\pi/7)$, and of the infinite chains with $d=2$ and $d=2.5$. Operators act on $\bigoplus_c\mathrm{Hom}(c,B^l)$ as paths from the vacuum, which is faithful on $\mathrm{End}(B^l)$ and forms no tensor product of vector spaces. For $L\le8$ it gave $\lVert P_0P_1\rVert=d^{-\lfloor(L-1)/2\rfloor}$ with value $1$ at $L=2$. Step 2 holds for $5\le l\le8$ at every $d$ including $\sqrt2$, and up to $l=9$ at $d=2\cos(\pi/5)$. At $l=4$ it holds for $d>\sqrt2$ and fails at $d=\sqrt2$. The nonzero spectrum of $P_2\Pi P_2$ is $\{1-d^{-2},1-2d^{-2}\}$. The kernel of $Q^{(4)}_l$ is $S_l$ for $4\le l\le8$ at every $d$, and that of $Q^{(3)}_l$ is $S_l$ for $d>\sqrt2$ and all of $B^l$ at $d=\sqrt2$. On closed paths, for $b=3$ and $p\in\{10,12,14\}$, with every split into blocks of $3$ and $4$ (at most three splits per $p$), for $d=2\cos(\pi/5)$ and $d=2$ with both widths and for $d=\sqrt2$ with width $4$, the kernels of $F$ and $G$ agree and have dimension $2$. The matrix $F-\frac c2G$ had least eigenvalue above $-1.5\times10^{-15}$ in each case.

*Vector spaces.* With $B=\mathbb C^n$ in the representation categories of $O(n)$ and $\mathrm{Sp}(n)$, so $\beta$ symmetric or symplectic and $\nu_z=\pm1$, and Brauer rather than Temperley–Lieb commutants, the meets in Step 2 and the translate kernels were computed as ordinary subspaces for $(n,l)$ up to $(2,8)$, $(3,6)$ and $(4,5)$. All agree with $S_l$ for $l\ge4$.

*Cyclic sums.* With $B$ the spin-$\frac12$ representation of $SU(2)$, a rigid C$^*$-tensor category rather than a fusion category, $d=2$, and conjugation by $C$ equal to conjugation by the cyclic shift, $q_3$ is the projection onto spin $\frac32$ and $T^{(3)}_p$ on $M_p$ is the Majumdar–Ghosh chain on singlets. Its kernel had dimension $2$ for $p=8,10,12$, and so did that of $T^{(4)}_p$. The least nonzero eigenvalues were $1.06$, $0.82$, $0.62$ for $r=3$ and $2.55$, $1.75$, $1.38$ for $r=4$.

*Finite-size gap.* For $d=2$ and $r=4$ the least nonzero eigenvalue of $F^{(4)}_p$ on $\mathrm{Hom}(1,B^p)$ was $0.792$, $0.649$, $0.567$, $0.517$, $0.483$ for $p=10,12,\dots,18$. It decreases and is not extrapolated. That says nothing about H28, which concerns large $b$.

## 7. Open

- A lower bound on $c$ uniform in $b$, or an explicit $c$.
- Whether for $d=\sqrt2$ some other fixed projector of width $3$ has kernel $S_l$.

## References

- [W27](dimer-local.md) for the sign, snake and pattern lemmas. Von Neumann's alternating projections $(PQ)^n\to P\wedge Q$ and the dimension function of a unitary fusion category are standard. No source was consulted.
