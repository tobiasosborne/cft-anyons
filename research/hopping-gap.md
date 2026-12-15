# A uniform gap for hopping with local word costs

*15 December 2026. W30. Proof by GPT-6.3 Astra, written by Sonnet 5.5. Opus 5.5 checked items 1 to 3 and added items 4 and 5, which Sonnet 5.5 checked independently. See the [review](reviews/hopping-gap.md).*

**Question.** [W11](hopping.md) makes oriented hopping on the punctured ring free sector by sector. Add a fixed finite list of local projections on the fusion channel of the word, charged wherever their letters sit on adjacent occupied sites. This penalty couples neighbouring particles. Does hopping plus cost stay a fixed distance above the free bound $E$ off the words that cost nothing, with a constant independent of the ring size and the particle number?

**Answer in brief.** Yes, given a uniform spectral gap for the cyclic sum of the projections on words, hypothesis (G) below. The same bound controls that cyclic sum itself and not only the projection off its kernel. [W28](dimer-gap.md) with [W28′](dimer-range.md) supplies (G) for one penalty of width $3$ when $d>\sqrt2$ and width $4$ when $d=\sqrt2$. The free lower bound is $E=-2\csc(\pi/n)$. The mechanism is that a state of low hopping energy has the deep part of the Fermi sea filled, so no particle can be created in a smooth packet of momenta in $|k|<\pi/4$. A test sequence $v$ with such momenta and almost no weight on the left of its origin then lets one impose occupation of the neighbouring sites one at a time, at small cost. So the weight of a violating window is controlled by its contiguous part, and that part is paid for by $F$. No Fermi points, velocity or scaling enter.

## 1. Setting

Take $\mathcal C$, $Y=1\oplus B$ and the ordinary ring $z=1$ of W11, with $M_p=\mathrm{Hom}(1,B^{\otimes p})$, $K_n=\bigoplus_{p\le n}\Lambda^p\mathbb C^n\otimes M_p$ and the rotation $U$. Label sites $0,\dots,n-1$. W11 item 1 says $U$ shifts positions by $+1$, and a particle leaving site $n-1$ re-enters at site $0$ as the first letter, with the word replaced by $Cm$. Here $C=C_{1,p}$ is unitary on $M_p$ with $C^p=1$. Write $\pi_\lambda$ for the spectral projections of $C$ and $M_{p,\lambda}=\pi_\lambda M_p$.

*Hopping.* $H$ is W11 item 3 with $t_j=-1$ and $v_j=0$. On the block $(p,\lambda)$ it is $d\Gamma_p(h_\gamma)\otimes1$ with $h_\gamma=-(s_\gamma+s_\gamma^*)$ and $\gamma=(-1)^{p-1}\lambda$. For $k\in\frac{2\pi}n(\alpha+\mathbb Z)$ with $e^{ikn}=\gamma$ put $u_k(x)=n^{-1/2}e^{-ikx}$. These are $n$ orthonormal eigenvectors with $h_\gamma u_k=\varepsilon_ku_k$ and $\varepsilon_k=-2\cos k$.

*Cost.* Let $(q_s)_{s\in\mathcal S}$ be a finite list of orthogonal projections, $q_s\in\mathrm{End}(B^{\otimes k_s})$, and $\ell=\max_sk_s$. Put $q_{s,r}=C^{r-1}(q_s\otimes1)C^{1-r}$ for $1\le r\le p$, again projections. Let $f_s$ act as $q_s\otimes1$ on the first $k_s$ letters of the word on every configuration containing sites $0,\dots,k_s-1$, and as $0$ on the others. Put $F_s=\sum_{y=0}^{n-1}U^yf_sU^{-y}$ and $F=\sum_sF_s$. Since $U^n=1$ and $f_s\ge0$, each $F_s\ge0$.

*The cost as a gate.* With $i_0,i_B$ and $\iota_J$ of W11 §1, $f_s=(i_B^{\otimes k_s}q_s\,i_B^{*\otimes k_s})\otimes1_{Y^{\otimes(n-k_s)}}$, a postcomposition on the first $k_s$ sites. Indeed $\iota_J=i_B^{\otimes k_s}\otimes\iota_{J'}$ when $J$ contains the sites $0,\dots,k_s-1$, and the interchange law gives $\iota_J(q_s\otimes1)m$, while $i_B^*i_0=0$ kills every other $J$. So $F_s$ is the sum of the rotates of one gate of width $k_s$. Away from the seam these are plain postcompositions, and across it they are transported gates as in W11 item 3. The hopping $H$ is free. The cost $F$ is an interaction, since it acts on the fusion channel of the letters of neighbouring occupied sites. Both preserve the particle number, and $F$ is diagonal in the positions.

**(G)** (hypothesis, supplied by item 5 under W28 and W28′). There are $p_0\ge\ell$ and $a>0$ such that for every $p\ge p_0$ the operator $T_p=\sum_{s,r}q_{s,r}$ on $M_p$ satisfies $T_p\ge a(1-P_p)$, where $P_p$ is the projection onto $\bigcap\ker q_{s,r}$. Put $P=\bigoplus_{p\ge p_0}1\otimes P_p$ and $P=0$ on $p<p_0$.

## 2. Result

**Theorem W30.** Assume (G). There are $D$, $C_*$ and $n_0$ depending only on $a$, $p_0$ and the multiset of lengths $(k_s)$, and not on $B$, $\mathcal C$, $n$ or $p$, such that for all $n$ divisible by $4$ with $n\ge n_0$:

1. $H\ge E$ on $K_n$ for $E=-2\csc(\pi/n)$.
2. $P$ commutes with $H$, $U$ and every $F_s$, and $F_sP=0$.
3. $H+F-E\ \ge\ c\,(1-P)$ with $c=\min(1,a/C_*^2)$.
4. *Control of the word cost.* $H+F-E\ \ge\ C_*^{-2}\sum_{p_0\le p\le n}1\otimes T_p$ on $K_n$. In particular $H+F-E\ge C_*^{-2}\sum_{p\ge p_0}\sum_s\sum_{r\le p-k_s+1}1\otimes q_{s,r}$, the sum of the translates that do not pass the end of the word.
5. *One short penalty.* Let $\mathcal C$ be a unitary fusion category with the standard solutions, $B$ simple and self-dual with $d>1$, and take the one-element list $\{q_r\}$ of W28′ with $r=3$ if $d>\sqrt2$ and $r=4$ if $d=\sqrt2$. Assume W28. Then (G) holds with $\ell=r$, so items 1 to 4 hold for the cost of $q_r$ on every $r$ consecutive occupied sites. Here $P_p$ is the projection onto $\mathrm{span}\{\eta_p,\zeta_p\}$ of W28 for even $p$ and $P_p=0$ for odd $p$. For half-$E_8$ this is $r=3$ with $B=x$.

Item 4 contains item 3 for $p\ge p_0$ by (G). Only evenness of $n$ is used for item 1. The divisibility by $4$ is kept because it makes $E$ the exact filled-sea minimum at $\gamma=-1$.

## 3. Lemmas

**Lemma 1 (free bound).** For $n$ even and every $\gamma$, any sum of distinct eigenvalues $\varepsilon_k$ is at least $E$. Hence $H\ge E$.

*Proof.* The sum is at least the sum of the negative $\varepsilon_k$, which is $-2\sum_{\cos k>0}\cos k$. The $k$ mod $2\pi$ with $\cos k>0$ are the points of a lattice of spacing $\theta=2\pi/n$ in an open arc of length $\pi=\frac n2\theta$. This is a run of $L=n/2$ consecutive points, or of $L-1$ points, in which case adding one endpoint, where $\cos=0$, gives a run of $L$. For a run of $L$ points
$$\sum_{m=0}^{L-1}\cos(\phi_0+m\theta)=\frac{\sin(L\theta/2)}{\sin(\theta/2)}\cos\Big(\phi_0+\tfrac{(L-1)\theta}2\Big)\le\frac1{\sin(\pi/n)}.\ \square$$

**Lemma 2 (the cost on a window).** Let $y+k_s\le n$, let $J$ contain $y,\dots,y+k_s-1$ and let $x_r=y$ be the $r$th particle of $J$. Then $U^yf_sU^{-y}(|J\rangle\otimes m)=|J\rangle\otimes q_{s,r}m$. For other $J$ it gives $0$. So for $D>\ell$ and $I_D=\{D,\dots,n-D-1\}$
$$\langle\psi,F_s\psi\rangle\ \ge\ A_{s,k_s-1}(\psi)^2,\qquad A_{s,j}(\psi)^2=\sum_{r=1}^p\sum_{y\in I_D}\Big\|q_{s,r}P_{r,y}\prod_{l=1}^jn_{y+l}\,\psi\Big\|^2 ,$$
with $P_{r,y}=n_y\mathbf 1[N_{<y}=r-1]$ the projection onto $x_r=y$ and $N_{<y}=\sum_{x<y}n_x$.

*Proof.* Under $U^{-y}$ the $r-1$ particles at sites below $y$ each wrap once. By W11 item 1 the word becomes $C^{1-r}m$ and the window sits on sites $0,\dots,k_s-1$ as the first $k_s$ letters. Then $f_s$ applies $q_s\otimes1$, and $U^y$ wraps the same particles back, giving $C^{r-1}(q_s\otimes1)C^{1-r}m$. Nothing outside the window changes the configuration, so the operator is diagonal in $J$. The terms with $y\in I_D$ never cross the seam, and the remaining terms of $F_s$ are $\ge0$. $\square$

*Seam windows.* The same count holds for $y+k_s>n$. Then $U^{-y}$ wraps the $r-1$ particles at sites below $y$, among them the window's particles at sites $0,\dots,y+k_s-n-1$, and the window again becomes the first $k_s$ letters. So every rotate of $f_s$ acts as $q_{s,r}$ with $r$ the rank of its first site, a translate through the end of the word when the window passes the seam. This is not used in the proof.

**Lemma 3 (test sequences).** Let $j\ge1$ and $\varepsilon>0$. There is $\varphi\in C_c^\infty(-\pi/4,\pi/4)$ whose coefficients $v(l)=\frac1{2\pi}\int\varphi(t)e^{-ilt}dt$ satisfy $v(0)=\dots=v(j-1)=0$, $v(j)=1$ and $\sum_{l<0}|v(l)|<\varepsilon$. Then $v$ is Schwartz and $\hat v(k)=\sum_lv(l)e^{ikl}$ equals $\varphi(k)$ on $(-\pi,\pi]$, with period $2\pi$.

*Proof.* *Density.* Let $R\subset\ell^1(\{l\le j\})$ be the set of restrictions to $l\le j$ of such $v$, over all complex $\varphi$. By Hahn–Banach $R$ is dense if every $b\in\ell^\infty(\{l\le j\})$ with $\sum_{l\le j}b_lv(l)=0$ for all $\varphi$ is zero. Let $T=\sum_{m\ge0}b_{j-m}e^{imt}$, a distribution on the circle since $b$ is bounded, with pairing $\langle T,g\rangle=\frac1{2\pi}\int Tg$. The hypothesis says $\langle T,e^{-ijt}\varphi\rangle=0$ for all $\varphi\in C_c^\infty(I)$, $I=(-\pi/4,\pi/4)$, so $T$ vanishes on $I$. Put $g_z(t)=(1-ze^{-it})^{-1}$ and $F(z)=\langle T,g_z\rangle$ for $|z|\ne1$. Expanding $g_z$, $F(z)=f(z):=\sum_{m\ge0}b_{j-m}z^m$ for $|z|<1$, and $F(z)=0$ for $|z|>1$ because $g_z=-\sum_{m\ge1}z^{-m}e^{imt}$ is orthogonal to every $e^{im't}$ with $m'\ge0$. Take $\zeta=e^{it_0}$ with $t_0\in I$, a small disc $N\ni\zeta$ and $\chi\in C_c^\infty(I)$ equal to $1$ on the arc under $N$. For $z\in N\setminus S^1$ the function $\chi g_z$ is a test function on $I$, so $F(z)=\langle T,(1-\chi)g_z\rangle$. The right side is holomorphic on all of $N$, since $(1-\chi)g_z$ has no pole there. It vanishes on the part of $N$ outside the disc, so on all of $N$. Thus $f=0$ on $N\cap\{|z|<1\}$, hence $f\equiv0$ and $b=0$.

*Exact conditions.* The evaluations $\varphi\mapsto v(0),\dots,v(j)$ are linearly independent on $C_c^\infty(I)$, since a trigonometric polynomial vanishing on $I$ is zero. So there are $\varphi_0,\dots,\varphi_j$ with $v_{\varphi_i}(l)=\delta_{il}$ for $0\le l\le j$. Put $M=\max_i\|v_{\varphi_i}\|_{\ell^1}$. By density take $\varphi$ with $\|v_\varphi|_{l\le j}-\delta_j\|_{\ell^1}\le\eta$. Subtracting $\sum_ie_i\varphi_i$, with $e_i=v_\varphi(i)-\delta_{ij}$, fixes $v(0..j)$ exactly and raises $\sum_{l<0}|v|$ by at most $(j+1)\eta M$. Take $\eta(1+(j+1)M)<\varepsilon$. The Fourier identity is inversion for $\varphi$. $\square$

**Lemma 4 (periodised packets).** Let $\gamma\in U(1)$ and $v=v_j$ as in Lemma 3. Put $v_y^\gamma(x)=\sum_{m\in\mathbb Z}\gamma^mv(x-y+mn)$ for $0\le x<n$, and $a^*(w)=\sum_xw(x)a_x^*$. Then on any vector of $\Lambda(\mathbb C^n)\otimes M_p$
$$\sum_{y=0}^{n-1}\|a^*(v_y^\gamma)\psi\|^2=\sum_k|\varphi(k)|^2\langle\psi,(1-n_k)\psi\rangle,\qquad n_k=a^*(u_k)a(u_k),$$
with $k$ over the $n$ modes of $\gamma$. For $v_y(x)=v(x-y)$, $0\le x<n$, and $d_y=\min(y+1,n-y)$,
$$\|v_y-v_y^\gamma\|_2\le\tau(d_y),\qquad\tau(m)=\sum_{|l|\ge m}|v(l)|.$$

*Proof.* Since $e^{ikn}=\gamma$, $\gamma^me^{ikx}=e^{ik(x+mn)}$, so $\langle u_k,v_y^\gamma\rangle=n^{-1/2}\sum_{x'\in\mathbb Z}e^{ikx'}v(x'-y)=n^{-1/2}e^{iky}\varphi(k)$. Expand $a(v_y^\gamma)a^*(v_y^\gamma)$ in the modes and sum over $y$. For distinct modes $\sum_{y=0}^{n-1}e^{i(k'-k)y}=0$, because $k'-k\in\frac{2\pi}n\mathbb Z\setminus 2\pi\mathbb Z$. This leaves $\sum_k|\varphi(k)|^2a(u_k)a^*(u_k)=\sum_k|\varphi(k)|^2(1-n_k)$. For the second claim $v_y-v_y^\gamma=-\sum_{m\ne0}\gamma^mv(\cdot-y+mn)$ on $[0,n)$. Its $\ell^2$ norm is at most its $\ell^1$ norm. Each integer $l=x-y+mn$ occurs once, and $m\ne0$ means $l<-y$ or $l\ge n-y$, so $|l|\ge d_y$. $\square$

## 4. Proof of the theorem

**Step 0 (reductions).** $C^p=1$ gives $Cq_{s,r}C^{-1}=q_{s,r+1}$ with $r$ mod $p$, so $T_p$ commutes with $C$. Hence $P_p$ reduces $C$. On a block $(p,\lambda)$, $H$ acts as the identity on $M_{p,\lambda}$ and $U=\Lambda^p(s_\gamma)\otimes1$, so both commute with every operator on $M_p$ that commutes with $C$, in particular with $1\otimes P_p$ and $1\otimes T_p$. Next $f_s(1\otimes P_p)=0$ because $q_{s,1}P_p=0$, and $1\otimes P_p$ commutes with $U$, so $F_s(1\otimes P_p)=0$ and, by self-adjointness, $(1\otimes P_p)F_s=0$. This gives item 2, and also that $Q_s^2:=\sum_r\|q_{s,r}\psi\|^2=\langle\psi,\sum_rq_{s,r}\psi\rangle$ is invariant under $U$. Since $H+F-E\ge0$ and $P$ reduces it, item 3 needs only the two cases below.

*Case $p<p_0$.* $\|h_\gamma\|\le2$ gives $H\ge-2p_0$, and $E\le-2n/\pi$. So $H-E\ge1$ for $n\ge\pi(p_0+\tfrac12)$, and $F\ge0$.

*Case $p\ge p_0$.* Let $\psi\in\Lambda^p\mathbb C^n\otimes M_p$ with $(1\otimes P_p)\psi=0$. Put $Q^2=\sum_sQ_s^2=\langle\psi,(1\otimes T_p)\psi\rangle\ge a\|\psi\|^2$. We show $Q\le C_*\sqrt{\langle H+F-E\rangle}$, which gives $a\|\psi\|^2\le C_*^2\langle H+F-E\rangle$.

**Step 1 (choice of packets).** Choose $v_1,\dots,v_{\ell-1}$ one after another by Lemma 3. Put $\pi_j=\prod_{i<j}\|v_i\|_2$ ($\pi_1=1$) and, once $\pi_j$ is known, choose $v_j$ with $\varepsilon_j=\sum_{l<0}|v_j(l)|\le2^{-j}/(4\sqrt2\,\pi_j)$, so that $\eta=\sum_{j<\ell}\pi_j\varepsilon_j\le1/(4\sqrt2)$. Let $c_j=\|\varphi_j\|_\infty$, $\rho_j(D)^2=2\sum_{m>D}\tau_j(m)^2$ and $R_D=\sum_{j<\ell}\pi_j\rho_j(D)$. Since $v_j$ is Schwartz, $R_D\to0$. Fix $D>\ell$ with $\sqrt2\,|\mathcal S|R_D/\sqrt a\le1/4$. The $v_j$, $D$ and the constants below depend on $a$, $\ell$ and $|\mathcal S|$ only. Take $n\ge4D$.

**Step 2 (operator facts).** Let $\mathfrak F=\Lambda(\mathbb C^n)\otimes M_p$ with the canonical anticommutation relations on the first factor, so $q_{s,r}$ commutes with every $a_x,a_x^*$. The vectors $a^*(w)\psi$ lie in $\Lambda^{p+1}\mathbb C^n\otimes M_p$, outside $K_n$. This auxiliary space is harmless since only norms are used and the $M_p$ factor is never touched. For $j\ge1$ and $l<0$ one has
$$P_{r,y}\,a_{y+l}^*a_{y+j}=a_{y+l}^*a_{y+j}\,P_{r-1,y},\tag{R}$$
because $N_{<y}a^*_{y+l}=a^*_{y+l}(N_{<y}+1)$, and $P_{0,y}=0$. For $l\ge j$ the operator $a^*_{y+l}a_{y+j}$ commutes with $P_{r,y}$ and with $n_{y+1},\dots,n_{y+j-1}$. Also $a_x=a_xn_x$ and $\|a^*(w)\|=\|w\|_2$.

**Step 3 (two cuts).** Fix $s$, $k=k_s$. $U^{n/2}(|J\rangle\otimes m)=|J+\tfrac n2\rangle\otimes C^um$, with $u$ the number of particles at sites $\ge n/2$. The rank $r$ of a particle becomes $r+u$ mod $p$, and $q_{s,r+u}C^u=C^uq_{s,r}$ since $C^p=1$. So the norms $\|q_{s,r}m_J\|$ are carried to those of $\psi'=U^{n/2}\psi$ at the shifted rank. A particle at a site outside $I_D$ lands in $\{n/2-D,\dots,n/2+D-1\}\subset I_D$ because $n\ge4D$. Splitting $\sum_r\|q_{s,r}\psi\|^2$ by whether $x_r\in I_D$,
$$Q_s^2\le A_{s,0}(\psi)^2+A_{s,0}(\psi')^2 .$$
Also $\|\psi'\|=\|\psi\|$, $Q_s(\psi')=Q_s(\psi)$, and $\langle H\rangle$, $\langle F_s\rangle$ are the same for $\psi'$ because $U$ commutes with $H$ and $F_s$. So it suffices to bound $A_{s,0}(\psi)$ by a quantity that is the same for both.

**Step 4 (one step of the chain).** Let $1\le j\le k-1$, $v=v_j$, $v_y(x)=v(x-y)$ for $0\le x<n$, so $\{a_{y+j},a^*(v_y)\}=v_y(y+j)=1$. Write $\Pi_{j-1}=\prod_{l=1}^{j-1}n_{y+l}$ and $X^{j-1}_{r,y}=q_{s,r}P_{r,y}\Pi_{j-1}\psi$, so $A_{s,j-1}=\|X^{j-1}\|_{\ell^2(r,y)}$. Insert $1=a_{y+j}a^*(v_y)+a^*(v_y)a_{y+j}$ and expand $a^*(v_y)=\sum_lv(l)a^*_{y+l}$. The terms $0\le l\le j-1$ vanish. Three groups remain.

- (i) $a_{y+j}\,q_{s,r}P_{r,y}\Pi_{j-1}a^*(v_y)\psi$. The operator $a_{y+j}$ commutes with $q_{s,r},P_{r,y},\Pi_{j-1}$ and is a contraction. For fixed $y$ the $P_{r,y}$ are orthogonal in $r$ and commute with $q_{s,r}$ and $\Pi_{j-1}$, so this group has $\ell^2(r,y)$ norm at most $T_j:=\big(\sum_{y\in I_D}\|a^*(v_y)\psi\|^2\big)^{1/2}$.
- (ii) $l<0$. By (R) the term is $v(l)\,a^*_{y+l}a_{y+j}\,q_{s,r}P_{r-1,y}\Pi_{j-1}\psi$, since $l\notin\{1,\dots,j-1\}$. For fixed $r$ the projections $P_{r-1,y}\Pi_{j-1}$ are orthogonal in $y$ and commute with $q_{s,r}$, so $\sum_y\|q_{s,r}P_{r-1,y}\Pi_{j-1}\psi\|^2\le\|q_{s,r}\psi\|^2$. Summing over $r$ gives $Q_s^2$. Minkowski over $l$ gives norm at most $\varepsilon_jQ_s$, with no factor $p$.
- (iii) $l\ge j$. By Step 2 the operator moves to the left of $q,P,\Pi$, giving $a^*(w_y)a_{y+j}\,q_{s,r}P_{r,y}\Pi_{j-1}\psi$ with $w_y=v_y\mathbf 1_{x-y\ge j}$. As $a_{y+j}=a_{y+j}n_{y+j}$ and $n_{y+j}$ commutes with $q,P,\Pi$, the norm is at most $\|v\|_2\|X^j_{r,y}\|$, so the group has norm at most $\|v_j\|_2A_{s,j}$.

Hence $A_{s,j-1}\le\|v_j\|_2A_{s,j}+\varepsilon_jQ_s+T_j$.

**Step 5 (deep holes).** Decompose $\psi=\sum_\lambda\psi_\lambda$ with $\psi_\lambda=(1\otimes\pi_\lambda)\psi$, and write $\gamma_\lambda=(-1)^{p-1}\lambda$. Put $w_y^\lambda=v_y-v_y^{\gamma_\lambda}$. Since $a^*(\cdot)$ acts on the first factor, the vectors $a^*(w)\psi_\lambda$ lie in $\Lambda^{p+1}\otimes M_{p,\lambda}$, orthogonal for different $\lambda$. So
$$T_j\le\Big(\sum_{y}\sum_\lambda\|a^*(v_y^{\gamma_\lambda})\psi_\lambda\|^2\Big)^{1/2}+\Big(\sum_{y\in I_D}\sum_\lambda\|a^*(w^\lambda_y)\psi_\lambda\|^2\Big)^{1/2}.$$
By Lemma 4 the first sum is $\sum_\lambda\sum_k|\varphi_j(k)|^2\langle1-n_k\rangle_\lambda$. Only $k\bmod2\pi\in(-\pi/4,\pi/4)$ occurs, where $\varepsilon_k<-\sqrt2$. On block $\lambda$, $H=\sum_k\varepsilon_kn_k\ge E_\gamma+\sqrt2\sum_{|k|<\pi/4}(1-n_k)$, where $E_\gamma=\sum_{\varepsilon_k<0}\varepsilon_k\ge E$ by Lemma 1. So the first term is at most $c_j\sqrt{\langle H-E\rangle}$. The second is at most $\big(\sum_{y\in I_D}\tau_j(d_y)^2\big)^{1/2}\|\psi\|\le\rho_j(D)\|\psi\|$, as $y\mapsto d_y$ is at most two to one and $d_y\ge D+1$. Thus
$$T_j\le c_j\sqrt{\langle H-E\rangle}+\rho_j(D)\|\psi\|.$$

**Step 6 (assembly).** Iterating Step 4 and using Lemma 2 for $A_{s,k-1}$,
$$A_{s,0}\le\pi_k\sqrt{\langle F_s\rangle}+\sum_{j<k}\pi_j\big(\varepsilon_jQ_s+c_j\sqrt{\langle H-E\rangle}+\rho_j(D)\|\psi\|\big).$$
The same bound holds for $\psi'$, so by Step 3
$$Q_s\le\sqrt2\Big[\pi_k\sqrt{\langle F_s\rangle}+\eta Q_s+c'\sqrt{\langle H-E\rangle}+R_D\|\psi\|\Big],\qquad c'=\sum_{j<\ell}\pi_jc_j .$$
Sum over $s$, put $\Sigma=\sum_sQ_s\ge Q$, and use $\|\psi\|\le Q/\sqrt a\le\Sigma/\sqrt a$ with Step 1. Then $\sqrt2\eta\le\tfrac14$ and $\sqrt2|\mathcal S|R_D/\sqrt a\le\tfrac14$ give $\Sigma\le\sqrt2\big[(\sum_s\pi_{k_s}^2)^{1/2}\sqrt{\langle F\rangle}+|\mathcal S|c'\sqrt{\langle H-E\rangle}\big]+\Sigma/2$ by Cauchy–Schwarz. With $C_*=4\max\{(\sum_s\pi_{k_s}^2)^{1/2},|\mathcal S|c'\}$ this is $Q\le C_*\sqrt{\langle H+F-E\rangle}$, since $\sqrt x+\sqrt y\le\sqrt{2(x+y)}$. Take $n_0=\max(4D,\lceil\pi(p_0+\tfrac12)\rceil)$ rounded up to a multiple of $4$. $\square$

**Step 7 (item 4).** Fix $p\ge p_0$ and any $\psi\in\Lambda^p\mathbb C^n\otimes M_p$, and put $\psi_1=(1-P)\psi$. Steps 1 to 6 applied to $\psi_1$ give $\langle\psi_1,(1\otimes T_p)\psi_1\rangle=Q^2\le C_*^2\langle\psi_1,(H+F-E)\psi_1\rangle$. Now $T_pP_p=P_pT_p=0$, and $P$ commutes with $H+F$ by item 2, so both quadratic forms split over $\psi=P\psi+\psi_1$. As $H+F-E\ge0$ on $\operatorname{ran}P$,
$$\langle\psi,(1\otimes T_p)\psi\rangle=\langle\psi_1,(1\otimes T_p)\psi_1\rangle\le C_*^2\langle\psi_1,(H+F-E)\psi_1\rangle\le C_*^2\langle\psi,(H+F-E)\psi\rangle .$$
The sectors of different $p$ are orthogonal and $H$, $F$ and $1\otimes T_p$ preserve them, which gives the first claim. The second follows as each $q_{s,r}\ge0$. $\square$

**Step 8 (item 5).** W28′ item 7 and the passage after it give (G) for $\{q_r\}$ with $p_0=b^2-b\ge\ell$ and gap $c(1-2\varepsilon_{28})/2$, for a block length $b$ fixed by $d$. The definitions agree. The $q_{s,r}$ here are the $C^{r-1}(q_r\otimes1)C^{1-r}$ there, with the same right bend $C=L_B^{-1}$ of W11 at the trivial puncture, and the kernel there is spanned by $\eta_p$ and $\zeta_p$. The cost is $f=(i_B^{\otimes r}q_ri_B^{*\otimes r})\otimes1$ by §1. $\square$

## 5. Scope

- *Hypothesis (G) is assumed.* The dimer projections of item 5 meet it. Arbitrary choices need a separate check. A toy shows it is restrictive. For $B=\mathbb C^2$, words in $(\mathbb C^2)^{\otimes p}$, $C$ the cyclic shift and $q_2$ the singlet projection, the first nonzero eigenvalue of $T_p$ is the ferromagnetic magnon gap and tends to $0$ with $p$.
- *Free hopping with a channel cost.* $H$ is free. $F$ couples neighbouring occupied sites through the fusion channel of their letters but moves no particle. Nothing changes the occupation and nothing is scaled. The statement is unscaled, with a gap of order one against a free bound that diverges like $n$. It says nothing about low-lying spectrum at rescaled energy and nothing about a CFT.
- *$E$ is a bound, not a ground energy.* The sum of $H+F$ in sectors with $P\ne0$ may sit above $E$ in a way this does not see. On $\operatorname{ran}P$ only $H+F-E\ge0$ is claimed.
- *The identification of $F_s$* uses W11 item 1 for $z=1$ and its sign convention for $C$. The proof never uses the values of $\gamma$, only that each block is a second quantisation of a translation-invariant $h_\gamma$.
- *Item 4.* It bounds $H+F-E$ below by the word cost $T_p$, which charges every window of letters wherever the particles sit, and not by $F$. It is the comparison a heat-trace bound would use. No heat trace is computed here. Its constant $C_*^{-2}$ depends on $a$ through Step 1.
- *Item 5.* It inherits the status of W28 and of the passage in W28′. The gap of (G) there depends on $b$ and $\mathcal C$ through $c$, which is not computed.
- *Constants.* $c$ depends on $a$, $p_0$ and the lengths. The packets of Lemma 3 are not explicit, and their $\ell^2$ norms must grow, so $c$ is not estimated.

## Diagnostics

A scratch script (not committed) took $M_p=(\mathbb C^2)^{\otimes p}$ with $C$ the cyclic shift, random projections $q$ and a random vector in $\Lambda^p\mathbb C^n\otimes M_p$, and checked the following to machine precision or as inequalities.

- Identity (R), $U^n=1$, and $U^5=(U)^5$ from the permutation rule.
- Step 3 at $(n,p,k,D)=(12,4,2,3)$, $(14,4,2,3)$ and $(16,4,3,4)$. It is an equality at $n=4D$, where the shift maps $I_D$ onto its complement, and strict at $n=14$ ($2.009\le2.298$). $Q_s$ is invariant under $U^{n/2}$.
- $A_{s,k-1}^2\le\langle F_s\rangle$ with $\langle F_s\rangle$ computed from $\sum_jU^jf_sU^{-j}$.
- The chain inequality of Step 4 for random $v$ with $v(0..j-1)=0$, $v(j)=1$, at $k=2$ and $k=3$.
- The periodised identity of Lemma 4 to $10^{-14}$ with $\gamma=e^{2\pi i\cdot0.37}$.

Exact diagonalisation of $H+F-E$ on $\operatorname{ran}(1-P)$ in the same toy, sector by sector, gave the following. With $q_2=|00\rangle\langle00|$, where $a=1$ for every $p$, the lowest value is $0.221$ at $(n,p)=(8,4)$ and $0.221$ at $(10,5)$, and larger away from half filling. With the singlet $q_2$ it is $0.32$ at $(8,4)$ and $0.21$ at $(10,5)$ with $a=1.00$ and $0.69$, so the ratio to $a$ is about $0.3$. These are two tiny sizes and no asymptotic statement.

A relaxed linear programme for Lemma 3 (penalising $|\varphi|$ on $|t|\ge\pi/4$) gave objective values falling by about a factor $3$ for each increase of $4$ in the coefficient window, while $\|v\|_2$ grew from $14$ to $2\times10^5$. This agrees with the two-constants obstruction, which forces $\|v_j\|_2\to\infty$ as $\varepsilon_j\to0$, and is the reason the $\varepsilon_j$ are chosen sequentially. It proves nothing.

## Open

- Whether the same argument works with a Hamiltonian with local pair creation and annihilation.
- Explicit packets in Lemma 3 and hence an explicit $c$.
- The behaviour of $H+F$ above $E+c$, in particular any low-lying states at finite density.

## References

- [W11](hopping.md) §1 and items 1 to 3 for $\iota_J$, $U$, $C$ with $C^p=\omega_z$ and $H=d\Gamma_p(h_\gamma)\otimes1$, with [A1](annulus-lattice.md) behind it.
- [W28](dimer-gap.md) and [W28′](dimer-range.md) item 7 with its passage, for item 5 only.
- Hahn–Banach, boundary values of analytic functions as distributions and the two-constants theorem are standard. No source was consulted.
