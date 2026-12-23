# Can every charged zero be made in a short arc?

*PR174, part 1 (PR174.1–PR174.7) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and limits](README.md) · [Local modules, part 2](local-modules.md) · [Joint gap, part 3](joint-gap.md)*

**Question.** A local self-turned rule has bounded heat and a gap in the unit puncture. Along some sizes a charged level tends to zero. Is the charged vector the image of the unit vacuum under an operation in an arc that is a small fraction of the ring?

**Answer.** Yes, after a bounded change of the size, if heat and unit gap hold at **all** large even sizes. At the new sizes every arc of a fixed small fraction of the ring makes every charged zero, with coupons of norm bounded by the category.

**Key insight.** Suppose a measurement in an arc has unit vacuum expectation close to **one** on a ring. Cut the torus in the other direction and reflect. The measurement then holds in every charged ground on every ring of nearly the same size. The error decays like $e^{-cK\Delta}$ in the aspect $K$ of the torus. A change of size by the factor $1+\epsilon$ costs $e^{4M\epsilon K}$. For $\epsilon\le\epsilon_0$ the decay wins. So an endpoint that makes a charged zero can be kept while the ring grows.

---

## 1. Data and conventions

**Category.** $\mathcal C$ is a unitary fusion category with more than one simple object, $\mathcal Z=Z(\mathcal C)$, and $F$ also denotes the forgetful functor. $p,q,w,y,z$ are simple objects of $\mathcal Z$ unless said otherwise, $d_p$ is the dimension, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$ and $\sum_pd_p^2=\mathcal D^2$. Cups, traces, transposes $f^\vee$, half-braidings $e^y_X\colon F(y)X\to XF(y)$, bends $L_X$ and the rotation $U$ by one cell are those of [A1 §1](../../annulus-lattice.md#1-setting). $c_{z,w}=e^z_{Fw}$ is the braiding, and $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Transfers (T).** $u$ is symmetrically self-dual and $uu$ generates and contains $1$. The face $F\in\operatorname{End}(uu)$ satisfies $F\ge0$ and $S(F)=F$ for the quarter turn $S$. On $K_{q,n}=\operatorname{Hom}(Fq,u^{2n})$ let $T_{q,n}=A^{1/2}BA^{1/2}$ as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), and let $T_n=\bigoplus_qT_{q,n}\ne0$ for every even $n\ge4$. For reducible $q$ use the same formula, which is a direct sum over channels. $n$ is the number of cells, each with two letters $u$. Put $\lambda_n=\|T_n\|$, $\hat T_n=T_n/\lambda_n$ and $D_n=-n\log\hat T_n\in[0,\infty]$. An eigenvalue of $D_n$ is a *level*. By VR0(ii) $\|\hat T_{q,n}\|\le1$ for every $q$.

**Hypotheses.** There are $n_0\ge4$, $Q_*<\infty$ and $\Delta>0$ such that for **every even** $n\ge n_0$

- **(H)** $Q_n(n/2)=\sum_qd_q\operatorname{Tr}\hat T_{q,n}^{\,n/2}\le Q_*$. This is (Heat) of [VR4](../vacuum-return/limits.md#1-the-set-of-limits) at all large even sizes.
- **(G₁)** $\lambda_n$ is a simple eigenvalue of $T_{1,n}$, with unit vector $\Omega_n$, and all other levels in $K_{1,n}$ are at least $\Delta$.

Put $M=\max(1,\log Q_*)$ and
$$
 \epsilon_0=\min\Big(\tfrac14,\tfrac{\Delta}{16M}\Big),\qquad\delta=\frac{\epsilon_0}{32}.                                    \tag{1}
$$

**Endpoints.** For an arc with word $X$ and a coupon $t\colon F(y)X\to X$, $T_q(t)\colon K_q\to K_{yq}$ is the family of [A70.1](../../charged-spectators.md#1-the-finite-family), $t^\sharp$ is the conjugate coupon of [A54.2](../../arc-fields.md#2-a-local-coupon-and-its-conjugate), and $K(g)f=f\,F(g)$ for arrows $g$ of $\mathcal Z$, so that $K(g)K(g')=K(g'g)$. By the first line of (1) of A70.1
$$
 T_q(t)^*T_q(t)=\pi_q(t^\sharp t^{\sharp*}),\qquad\|T_q(t)\|\le\|t^\sharp\|\le\sqrt{d_y}\,\|t\|                                   \tag{2}
$$
on every ring and for every $q$, where $\pi_q$ is the action of words. All arcs consist of whole cells.

**Slabs.** Fix an arc $I$. A *slab* $S$ on $I$ is a finite product of factors $\hat T$, of word operators $x$ on $I$ and of brackets $T(t)^*\hat T^{\,j}T(t')$, where $t,t'$ are coupons of one simple charge on $I$. The same formula defines $S_w$ on every $K_{w,n}$, also for reducible $w$, and on every ring that contains $I$. Its *length* is the number of factors $\hat T$, those in brackets included. $|S|$ is the product of the numbers $\|x\|$ and $\|t^\sharp\|\,\|t'^\sharp\|$. So $\|S_w\|\le|S|$. Put $\omega_n(S)=\langle\Omega_n,S_1\Omega_n\rangle$.

**Torus and strips.** $f_w(G)$ is the trace in sector $w$ of a labelled torus diagram $G$ as in A52.1. $\mathcal G(n,m)$ is the checkerboard of VR0(iv), with vertices $F$ at $(i,j)$, $i+j$ even, $i$ mod $2n$, $j$ mod $2m$, joined to $(i\pm1,j\pm1)$. All $m$ are even. The rows with $j$ even are the $A$-rows, and their vertices are the cells. Time cuts run through the middle of $A$-rows. A word operator $x$ on $I$ at a time cut replaces the vertices of that row on $I$ by the coupon $F_I^{1/2}xF_I^{1/2}$, where $F_I$ is the product of the $F$ on the cells of $I$. A *column cut* is the vertical line through the vertices $(i,j)$, $j$ even, for one even $i$. No edge crosses it. An *$h$-strip* lies between two column cuts $2h$ units apart. It has $h-1$ whole cells in its interior. For $n=r+h$ two column cuts divide the torus into an $h$-strip and an $r$-strip.

## 2. Reflection in the turned direction

**Output PR174.1.** *(i) Let $S$ be a slab of length $k\le m$ on $I$, and cut the ring at a cell boundary $O$ that is not in the interior of $I$. For every $w$, $\lambda_n^m\operatorname{Tr}_{K_{w,n}}(\hat T_{w,n}^{m-k}S_w)=f_w(G)$, where the labelled diagram $G$ agrees with $\mathcal G(n,m)$ outside $I$. The central strands of its brackets are vertical at the left end of $I$ and in front of all other strands. Let $t_1,t_2$ be coupons of one charge $p$ on arcs $I_1,I_2$ of the cut line that are disjoint from $I$. For $T_w(t_2)^*S_{pw}T_w(t_1)$ the diagram has in addition one $p$-strand in front. It leaves the coupon $t_1$, runs to $O$, is vertical at $O$ during $S$, and then runs from $O$ to the right to $t_2$. It does not meet the strands of $S$. No central strand passes through a vertex. A vertical strand stays at a cell boundary and meets no column cut. The last run of the $p$-strand meets a column cut between two of its vertices.*

*(ii) Let $G$ at $(n,m)$ consist of an $h$-strip with content $Y$ and an $r$-strip with content $X$, $r,h\ge2$. Every cell on a column cut carries the unmarked vertices $F$. Central strands may cross the cuts between two vertices, and no coupon lies on a cut. Then for every simple $w$*
$$
 |f_w(G)|\le d_w\,f_1(X\,\theta X)^{1/2}\,f_1(Y\,\theta Y)^{1/2}.                                                             \tag{3}
$$
*$Y\,\theta Y$ is the diagram at $(2h,m)$ obtained by gluing the $h$-strip along the cuts to its mirror image in a column cut. $X\,\theta X$ is the analogous one at $(2r,m)$. Both numbers are nonnegative. $Y$ may be a linear combination of contents with the same strands at the cuts, and $f_1(Y\theta Y)$ is extended sesquilinearly.*

*(iii) $f_1(\theta G)=\overline{f_1(G)}$. The mirror image $\theta$ preserves the order in time and the operator norm of coupons. For a slab $S$ of length $k$ in the interior of the $h$-strip, the operator on $K_{1,2h}$ of $S\,\theta S$, with $\hat T_{2h}$ in every step, has norm at most $|S|^2$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Let $y\in\mathcal Z$, $a=F(y)$, and $\beta f=(1_{\bar a}\otimes f)(R_a\otimes1)$ for $f\in\operatorname{Hom}(a\,Fq,W)$. Then $\beta$ is an isometry onto $\operatorname{Hom}(Fq,\bar aW)$ and commutes with word maps on $W$. For $W=XV$
> $$
>  \beta L_X^{yq}f=L_X^q\big((e^{\bar y}_X\otimes1_V)\,\beta f\big).
> $$
>
> **Proof.** The first two claims are (P) of A1 and interchange. For the last, $e^{yq}_{\bar X}=(e^y_{\bar X}\otimes1)(1_a\otimes e^q_{\bar X})$. Naturality of $e^{\bar y}$ at $\operatorname{ev}_X$ gives $(\operatorname{ev}_X\otimes1_{\bar a})(1_{\bar X}\otimes e^{\bar y}_X)=(1_{\bar a}\otimes\operatorname{ev}_X)((e^{\bar y}_{\bar X})^{-1}\otimes1_X)$. Centrality of the cup gives $((e^{\bar y}_{\bar X})^{-1}\otimes1_a)(1_{\bar X}\otimes R_a)=(1_{\bar a}\otimes e^y_{\bar X})(R_a\otimes1_{\bar X})$. Insert both in the definition of $L_X^q$.
>
> **⟨2⟩2.** For $W=LXV$ and $t\colon aX\to X$, $\;(e^{\bar y}_L\otimes1)\,\beta\,T_q(t)h=(1_L\otimes\check t\otimes1_V)h$ with $\check t=(1_{\bar a}\otimes t)(R_a\otimes1_X)\colon X\to\bar aX$. Moreover $\|\check t\|=\|t^\sharp\|$.
>
> **Proof.** In these coordinates $T_q(t)h=(1_L\otimes t\otimes1_V)(e^y_L\otimes1)(1_a\otimes h)$, by A54.2 ⟨1⟩4. Centrality of the cup at $L$ gives $(1_{\bar a}\otimes e^y_L)(R_a\otimes1_L)=((e^{\bar y}_L)^{-1}\otimes1_a)(1_L\otimes R_a)$. The norm is $\check t^*\check t=\operatorname{ptr}^L_a(t^*t)=t^\sharp t^{\sharp*}$, as in A54.2 ⟨1⟩3.
>
> **⟨2⟩3.** In the coordinates $(e^{\bar y}_L\otimes1)\beta$ a bracket $T_q(t)^*\hat T^jT_q(t')$ on $I$ is the composition of $\check t'$, of $j$ steps of the checkerboard in sector $q$ with one vertical strand $\bar a$ at the left end of $I$ in front, and of $\check t^*$.
>
> **Proof.** ⟨2⟩2 gives the coupons. By ⟨2⟩1 a face of $T_{yq}$ across the cut becomes the same face in sector $q$ with the strand $\bar a$ carried past its legs by $e^{\bar y}$. The other faces commute with $\beta$. Conjugation by the unitary $e^{\bar y}_L$ moves the strand to the left end of $I$, and by naturality every face on $L$ is unchanged. At a cell boundary the strand stands between the two legs of one face of each $B$-row. With $e=e^{\bar y}$ the two ways to pass it agree,
> $$
>  (e_u\otimes1)(1_{\bar a}\otimes F)(e_u^*\otimes1)=(1\otimes e_u^*)(F\otimes1_{\bar a})(1\otimes e_u),
> $$
> by naturality of $e_{uu}=(1\otimes e_u)(e_u\otimes1)$ at $F$. The same holds for $F^{1/2}$.
>
> **⟨2⟩4.** The same holds with a further $p$-strand at $O$.
>
> **Proof.** Apply ⟨2⟩3 to the brackets of $S$ in the reducible sector $pw$. All maps are now word maps, coupons between words and bends in sector $pw$. Apply ⟨2⟩1 with $y=p$, $q=w$. The word $W$ is the current one and contains the letters of the brackets. This puts a strand $\overline{F(p)}$ in front of the other strands, those of $S$ included, at the first position of the word, that is at $O$, to the left of $I$. By ⟨2⟩2, $T_w(t_1)$ becomes $\check t_1$ followed by the crossing $(e^{\bar p}_{L_1})^{-1}$ to $O$. $T_w(t_2)^*$ becomes the crossing $e^{\bar p}_{L_2}$ from $O$ to the left end of $I_2$, followed by $\check t_2^{\,*}$.
>
> **⟨2⟩5.** The last run of the $p$-strand can be placed strictly between the $A$-row of its time cut and the next $B$-row, up to the cell boundary at the left end of $I_2$. There it descends to the coupon. So all halves $F^{1/2}$ on the cells that it crosses multiply to full faces.
>
> **Proof.** At the time cut each cell carries a half $F^{1/2}$ before and a half after the operators that act there. The run comes after the last coupon of $S$ and before $\check t_2^{\,*}$, so on the cells between $O$ and $I_2$ it crosses the outgoing words of the operators at this cut, below the later halves. By naturality $e^{\bar p}_{uu}(1\otimes F^{1/2})=(F^{1/2}\otimes1)e^{\bar p}_{uu}$, and likewise with $F_I^{1/2}$ on $I$. Move the run past these halves. This crosses no coupon, since the coupons of $S$ lie below the halves. The coupon at $I_2$ starts at a cell boundary, and the region between the two rows next to it contains no vertex.
>
> **⟨2⟩QED.** The coupons at a time cut absorb the halves $F_I^{1/2}$ of the $A$-row, since the faces on other cells commute with them. A vertical strand at a cell boundary, which is an odd $i$, passes the vertices of the $B$-rows on one side, by ⟨2⟩1. The column cuts are at even $i$. All pieces are morphisms of $\mathcal C$, so this is a labelled diagram to which A52.1 ⟨1⟩1 applies. Take the trace.

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** Read in the turned direction, a column cut splits each $F$ on it into $F^{1/2}F^{1/2}$. The strips have operators $\hat Y_q\colon K_q(W_1)\to K_q(W_2)$ and $\hat X_q\colon K_q(W_2)\to K_q(W_1)$. Here $W_1,W_2$ are words of $2m$ letters $u$ and one letter for each central strand that crosses. Moreover
> $$
>  f_w(G)=\sum_q\hat C_{wq}\operatorname{Tr}(\hat X_q\hat Y_q),\qquad\hat C=C^{-1},\quad|\hat C_{wq}|\le\frac{d_wd_q}{\mathcal D},\quad\hat C_{1q}=\frac{d_q}{\mathcal D}.
> $$
>
> **Proof.** The turn replaces $F$ by $S(F)=F\ge0$, as in VR0 ⟨1⟩4, and the square root in the turned direction is a coupon. A52.1 (1) relates the two readings by $C$. The bounds are among the inputs of [PR10 T-A](../pressure.md#1-bonds-measurements-and-the-spatial-transfer).
>
> **⟨2⟩2.** For every $q$ the adjoint $\hat Y_q^*$ is the operator of the mirror image $\theta Y$, with the same seam in the turned direction. Similarly for $X$.
>
> **Proof.** The seam of the turned reading is a line of constant original time. Choose this time so that the line misses all vertices, coupons and crossings of the finitely many contents in question, and use it for $X$, $Y$ and their mirror images. The reflection $\theta$ in a column preserves the original time. So it preserves the seam and exchanges the two cuts, with the same words $W_1,W_2$. By A52.1 ⟨1⟩1 the adjoint of the operator of a strip is that of the reflected strip with adjoint coupons, and a passage through the seam goes to its inverse, in the same sector $q$. In the original reading a coupon $x$ goes to $(x^*)^\vee$. For a face this is $S^2(F)=F$. For a crossing, (T) of A1 with nested duals and centrality of the evaluation give $(e^y_X)^\vee=e^{\bar y}_{\bar X}$, so
> $$
>  \big((e^y_X)^*\big)^\vee=(e^{\bar y}_{\bar X})^{-1},
> $$
> which is the mirrored crossing of the dual strand, again in front.
>
> **⟨2⟩3.** $\mathcal D^{-1}\sum_qd_q\operatorname{Tr}(\hat Y_q^*\hat Y_q)=f_1(Y\theta Y)$, and similarly for $X$.
>
> **Proof.** The reflection in a column cut preserves the vertex set, and the two halves on a cut multiply to $F$. Apply ⟨2⟩1 with $w=1$ to the glued diagram, with ⟨2⟩2.
>
> **⟨2⟩QED.** $|f_w(G)|\le d_w\sum_q\mathcal D^{-1}d_q\|\hat X_q\|_2\|\hat Y_q\|_2$. Use Cauchy–Schwarz in $q$ and ⟨2⟩3. Contents with the same words at the cuts have operators between the same spaces, so all steps extend to linear combinations. Neither $F$ nor a transfer is inverted, so $F$ may have a kernel.

**⟨1⟩3.** (iii) holds.

**Proof.** The first claim is $\operatorname{Tr}\hat Y^*=\overline{\operatorname{Tr}\hat Y}$ in ⟨2⟩1 with $w=1$, where the coefficients are real. In the original reading $\theta$ takes a coupon $x$ to $(x^*)^\vee$, on the mirrored word. This preserves products, adjoints and norms, because the dual functor is unitary (A52.2 ⟨1⟩3). By ⟨1⟩2 ⟨2⟩2 mirrored central strands are again in front. In the coordinates of ⟨1⟩1 each step of $S\,\theta S$ is a coupon on $I$, its mirror image on the disjoint arc $\theta I$, or a step of the checkerboard with some strands in front. The coupons have norms $\|x\|$ or $\|t^\sharp\|$ by ⟨1⟩1 ⟨2⟩2. By ⟨1⟩1 ⟨2⟩1, applied to one strand after the other with the current word, a normalised step with strands is unitarily equivalent to $\hat T_{2h}$ in a reducible sector, so its norm is at most one. Multiply.

**⟨1⟩QED.** Steps 1–3.

**Output PR174.2.** *Assume (T) and (H). Let $n=r+h$ be even with $|r-h|=\epsilon n$, $0\le\epsilon\le\frac14$, $n\ge3n_0+8$. For every $m>0$*
$$
 \Big(\frac{\sqrt{\lambda_{2r}\lambda_{2h}}}{\lambda_n}\Big)^m\le e^{4M\epsilon m/n}.                                          \tag{4}
$$

**⟨1⟩1.** There is $f\in\mathbb R$ such that $a_n:=\log\lambda_n-fn$ is convex, nonincreasing and in $[0,M/n]$ on the even $n\ge n_0$.

**Proof.** For even $m\ge4$ the turn gives $Z_1(n,m)=\mathcal D^{-1}\sum_qd_q\operatorname{Tr}T_{q,m}^{\,n}$, which is log-convex in $n$ by Hölder. By VR0(ii) $\Lambda_n=\log\lambda_n=\lim_mm^{-1}\log Z_1(n,m)$, so $\Lambda$ is convex on the even integers. For $n\ge n_0$ even, [VR3 (2)](../vacuum-return/doubling.md#1-the-inequality) gives $\gamma_n\le\log(Q_{2n}(n)/\mathcal D)\le\log Q_*$. By [VR5.1](../vacuum-return/limits.md#2-the-joint-test) ⟨1⟩1–2 on the orbit $2^in$, whose proofs use no more than this bound, $0\le n(\Lambda_n-f_{\rm orb}n)\le\frac23\log Q_*\le M$ with $f_{\rm orb}=\lim_i\Lambda_{2^in}/(2^in)$ finite. By convexity $\Lambda_n/n$ has a limit along all even $n$, so $f_{\rm orb}=f$ is common. A nonnegative convex sequence that tends to $0$ is nonincreasing.

**⟨1⟩QED.** Let $d=\epsilon n$, so $\{2r,2h\}=\{n-d,n+d\}$ and the terms $fn$ cancel. By step 1 $\frac12(a_{n-d}+a_{n+d})-a_n\le\frac12(a_{n-d}-a_n)$. Let $s$ be an even integer with $|s-\frac{n-d}2|\le1$. As $n-d\ge\frac34n$, $s\ge n_0$ and $s(n-d-s)\ge\frac9{64}n^2-1\ge\frac18n^2$. By convexity $a_{n-d}-a_n\le d\,a_s/(n-d-s)\le dM/(s(n-d-s))\le8Md/n^2$. So the exponent in (4) is at most $4Mdm/n^2$.

## 3. Certainty passes to all sectors and to nearby rings

**Sequence convention.** From here on statements concern sequences of even sizes tending to infinity. The face may vary along the sequence if (T), (H), (G₁) hold with fixed $\mathcal C,u,n_0,Q_*,\Delta$. By (H) at most $e^{x/2}Q_*$ levels lie in $[0,x]$, over all simple sectors. So after passing to a subsequence, for every simple sector the ordered levels converge in $[0,\infty]$, and the finite limits are locally finite. Call such a sequence *convergent*. Then $E_w=E_w(n)\subset K_{w,n}$ is the span of the eigenvectors whose levels tend to $0$, $N_w=\dim E_w(n)$ for large $n$, $P_0$ is the projection onto $E_w$ in every sector, and $\delta_1>0$ is the least positive limiting level, or $1$ if there is none. For reducible $w$ use direct sums over channels. By (G₁) $E_1=\mathbb C\Omega$. By VR0(i) at size $n$ and time $Kn$, with $n\to\infty$ and then $K\to\infty$, $N_w\le d_wN_1=d_w$. $o(1)$ denotes quantities that tend to $0$ along the sequence.

**Output PR174.3 (certainty).** *Fix $\tau,c<\infty$. Let $n$ run through even sizes and $h=h_n$ through integers with $|n-2h|\le\epsilon_0n$, and put $r=n-h$. On the ring cut at a cell boundary $O$ choose arcs $I_1,I_2$ and an $h$-strip. The cells of the strip, those on its two cuts included, are disjoint from $I_1,I_2$, and $O$ is not in the interior of the arc that they form. The order from $O$ to the right is one of two:*

- *(A) $I_1$ and $I_2$ both before the strip,*
- *(B) $I_1$ before the strip and $I_2$ after it.*

*Let $S$ be a slab on an arc in the interior of the strip, of length $k\le\tau n$, with $|S|\le1$ and*
$$
 \omega_{2h}(S)\to1 .
$$
*Let $t_1,t_2$ be coupons of one simple charge $p$ on $I_1,I_2$ with $\|t_i^\sharp\|\le c$. For every $w$ put $W_w=T_w(t_2)^*S_{pw}T_w(t_1)$ and $W^\circ_w=T_w(t_2)^*\hat T^kT_w(t_1)$.*

*(i) If the sizes $n$ are convergent, then $\operatorname{Tr}_{E_w(n)}(W_w-W^\circ_w)\to0$ for every $w$.*

*(ii) If the sizes $n$ are convergent, then $\|S_w\zeta-\zeta\|\to0$ uniformly over unit $\zeta\in E_w(n)$, for every $w$.*

*(iii) Without convergence, $\omega_n(S)\to1$.*

**⟨1⟩1.** Let $m$ be even with $m/n\to K$, and let $G,G^\circ$ be the diagrams at $(n,m)$ of $W$ and $W^\circ$. For $K\ge K_0(\tau)$ and large $n$ the content $X$ of the $r$-strip, which is the same in $G$ and $G^\circ$, has $f_1(X\theta X)\le C'\lambda_{2r}^m$ with $C'=d_pc^4Q_*$.

> **⟨2⟩1.** Up to the cyclic order, the operator of $X\,\theta X$ on $K_{1,2r}$, with $\hat T_{2r}$ in every step, is $\hat T_{2r}^{m-k}R$. Here $R$ contains the coupons and the $k$ marked steps between them, none if $k=0$, and $\|R\|\le d_pc^4$.
>
> **Proof.** During the marked steps there are two vertical strands in front, one for $X$ and its mirror image, which carries the dual charge. By PR174.1 ⟨1⟩1 ⟨2⟩1, applied twice, the second time to the word that contains the first letter, each marked step has norm at most one. In order (A) the $p$-strand stays in the $r$-strip by PR174.1(i). Its last run meets no column cut. So $R$ consists of $\check t_1,\check t_2^{\,*}$, their mirror images, unitary crossings and marked steps, and the bound is $c^4$. In order (B) the $p$-strand is vertical at $O$ during $S$. Then it runs to the right through the first column cut, crosses the $h$-strip and enters the $r$-strip at the other column cut, so each cut has one extra letter. In the glued diagram the piece from $O$ to the first cut is joined there to its mirror image, and the piece from the second cut to $I_2$ is joined there to its mirror image. The column cuts no longer split a face, and the move of PR174.1 ⟨1⟩1 ⟨2⟩5 can be undone, also for the joined strands, by centrality of cups and caps. So at one time cut the two vertical strands end in a cap between the two letters of the cell at the first cut, and a cup between the two letters of the cell at the second cut leads to $\check t_2^{\,*}$ and its mirror image. Cap and cup have norm $\sqrt{d_p}$ each, and the crossings are unitary.
>
> **⟨2⟩QED.** $|\operatorname{Tr}(\hat T_{2r}^{m-k}R)|\le d_pc^4\,Q_{2r}(m-k)$, and $Q_{2r}(m-k)\le Q_{2r}(r)\le Q_*$ once $m-k\ge r$ and $2r\ge n_0$.

**⟨1⟩2.** The contents $Y,Y^\circ$ of the $h$-strip satisfy, for $K\ge K_0(\tau)$ and large $n$,
$$
 f_1\big((Y-Y^\circ)\theta(Y-Y^\circ)\big)\le d_p\lambda_{2h}^m\big(o(1)+4Q_*e^{-(\frac45K-2\tau-\frac12)\Delta}\big).
$$

> **⟨2⟩1.** In order (B) the one run of the $p$-strand through the $h$-strip and its mirror image close to one loop around the ring of $2h$ cells, in front, at a time when no other central strand is present. In the unit sector it contributes the factor $d_p$. In order (A) there is no $p$-strand.
>
> **Proof.** The strands of $S$ and $\theta S$ end with these slabs, and the $p$-strand crosses later. By naturality of $e^p$ at $f\colon1\to u^{4h}$, a $p$-loop in front of $f$ is $d_pf$.
>
> **⟨2⟩2.** Let $R$ be $S\,\theta S$, $S$, $\theta S$ or $\hat T^k$ on the ring of $2h$ cells. Then $\big|\operatorname{Tr}_{K_1}(\hat T^{m-k}R)-\langle\Omega,R\Omega\rangle\big|\le Q_*e^{-(\frac45K-2\tau-\frac12)\Delta}+o(1)$.
>
> **Proof.** $\|R\|\le1$ by PR174.1(iii). By (G₁) and (H) at size $2h$ the levels other than $\Omega$ contribute at most $Q_*e^{-((m-k)/2h-\frac12)\Delta}$. Here $\frac34n\le2h\le\frac54n$, so $m/2h\ge\frac45K-o(1)$ and $k/2h\le2\tau$.
>
> **⟨2⟩QED.** Expand the square into the four terms of ⟨2⟩2. By PR174.1(iii) $|\langle\Omega,S\,\theta S\,\Omega\rangle|\le1$ and $\omega_{2h}(\theta S)=\overline{\omega_{2h}(S)}$. The main terms sum to at most $2-2\operatorname{Re}\omega_{2h}(S)=o(1)$.

**⟨1⟩3.** $\lim_{K\to\infty}\limsup_n\big|\operatorname{Tr}_{K_w}\big(\hat T^{m-k}(W_w-W_w^\circ)\big)\big|=0$.

**Proof.** The trace is $\lambda_n^{-m}(f_w(G)-f_w(G^\circ))$. Apply (3) to the contents $X$ and $Y-Y^\circ$, then steps 1 and 2 and (4). Since $4M\epsilon_0\le\frac14\Delta$, the upper limit in $n$ is at most $C''e^{\frac14K\Delta}e^{-\frac25K\Delta}$ with $C''$ independent of $K$.

**⟨1⟩4.** On convergent sizes $\limsup_n\|\hat T_w^{m-k}-P_0\|_1\le Q_*e^{-(K-\tau-\frac12)\delta_1}$. For $w=1$ and without convergence, $\|\hat T_1^{m-k}-|\Omega\rangle\langle\Omega|\,\|_1\le Q_*e^{-((m-k)/n-\frac12)\Delta}$.

**Proof.** The finitely many levels in $E_w$ tend to $0$. All others have lower limit at least $\delta_1$, and the sum at $n/2$ is at most $Q_*$. For $w=1$ use (G₁).

**⟨1⟩QED.** (i) follows from steps 3 and 4, since $\|W_w\|,\|W^\circ_w\|\le c^2$. For (ii) and (iii) take $p=1$ and $t_1=t_2=1$. Since $\hat T^k\to1$ on $E_w$, $\operatorname{Tr}_{E_w}(1-S_w)\to0$. In an orthonormal basis $\zeta_i$ of $E_w$ the numbers $1-\operatorname{Re}\langle\zeta_i,S_w\zeta_i\rangle$ are nonnegative with sum tending to $0$. The basis was arbitrary, and $\|S\zeta-\zeta\|^2\le2-2\operatorname{Re}\langle\zeta,S\zeta\rangle$. For $w=1$ use the second bound of step 4.

**Output PR174.4 (equal averages on half rings).** *Let the sizes $n$ be convergent and $\tau$ fixed. Let $S$ be slabs of length $k\le\tau n$ with $|S|\le1$ on arcs of at most $\frac n2+1$ cells. Then $\operatorname{Tr}_{E_w(n)}(S_w)-N_w\,\omega_n(S)\to0$ for every $w$.*

**⟨1⟩1.** Put $h=\frac n2+2$, $r=\frac n2-2$ and $c=\omega_{n+4}(S)$. Then $\operatorname{Tr}_{E_w(n)}(S_w)-cN_w\to0$.

> **⟨2⟩1.** Fix $\sigma>0$ and $J\in\mathbb N$. In the $h$-strip at $(n,m)$, $m/n\to K$, let $Y$ be the average over $i=1,\dots,J$ of the contents with one copy of $S$ inserted at time $\lceil i(\sigma+\tau)n\rceil$, and let $1$ be the content without insertion. For $K\ge2J(\sigma+\tau)+2$ and large $n$
> $$
>  f_1\big((Y-c)\theta(Y-c)\big)\le C\lambda_{n+4}^m\big(J^{-1}+e^{-\sigma\Delta/2}+Q_*e^{-(K/4-1)\Delta}\big)
> $$
> with $C$ independent of $J,\sigma,K,n$.
>
> **Proof.** The strip has $\frac n2+1$ whole cells in its interior, so $S$ fits. Expand. Replace traces by vacuum expectations as in PR174.3 ⟨1⟩2 ⟨2⟩2, at the cost of the last term. For $i\ne j$ the copies $\theta S$ at time $i$ and $S$ at time $j$ are at least $\sigma n-1$ steps apart, and by (G₁) their expectation is $\bar cc+O(e^{-\sigma\Delta/2})$. The terms with one copy give $-\bar cc$ each. The $J$ diagonal terms are bounded and have weight $J^{-2}$.
>
> **⟨2⟩QED.** Here $|r-h|=4$, so the left side of (4) tends to at most $1$ for fixed $K$. The $r$-strip is empty, with $f_1(1\,\theta1)=Z_1(n-4,m)\le Q_*\lambda_{n-4}^m$. By (3), $\limsup_n\lambda_n^{-m}|f_w(Y)-cf_w(1)|$ is at most a constant times the square root of the bracket. By cyclicity $\lambda_n^{-m}f_w(Y)=\operatorname{Tr}(\hat T_w^{m-k}S_w)$. By PR174.3 ⟨1⟩4 this and $\lambda_n^{-m}f_w(1)$ differ from $\operatorname{Tr}_{E_w}(S_w)$ and $N_w$ by a quantity whose upper limit in $n$ tends to $0$ as $K\to\infty$. Let $n\to\infty$, then $K\to\infty$, then $J,\sigma\to\infty$.

**⟨1⟩QED.** Step 1 with $w=1$ gives $\omega_n(S)-c\to0$. Subtract.

## 4. Every charged zero has a local endpoint

A coupon $v$ of charge $z$ on an arc is *contractive* if $\|v^\sharp\|\le1$. Then $\|T_q(v)\|\le1$ for all $q$ and all rings, and $\|v\|=\|(v^\sharp)^\sharp\|\le\sqrt{d_z}$. It *makes* the unit vectors $\xi_n\in E_z(n)$ if $\|T_1(v)\Omega_n-\xi_n\|\to0$.

**Output PR174.5.** *Let the sizes $n$ be convergent and $\xi_n\in E_z(n)$ unit vectors. On every arc $J$ of $\frac n2-1$ cells there are contractive coupons that make $\xi_n$.*

**⟨1⟩1.** Let $J'$ be the complementary arc, with $\frac n2+1$ cells. Then $\sup|\langle\xi_n,x\xi_n\rangle-\langle\Omega_n,x\Omega_n\rangle|\to0$ over contractions $x$ in the word algebra $\mathcal B$ of $J'$.

> **⟨2⟩1.** Fix $j_0\in\mathbb N$. Choose contractions $x=x_n$, put $c=\omega_n(x)$ and
> $$
>  V_n=\frac1{j_0}\sum_{i=1}^{j_0}\hat T^{(j_0-i)n}(x-c)\,\hat T^{in},\qquad S=V_n^*V_n .
> $$
> Then $\omega_n(S)\le C_\Delta/j_0^2$ with $C_\Delta=(1-e^{-\Delta})^{-2}$.
>
> **Proof.** $\hat T\Omega=\Omega$, and $(x-c)\Omega$ is orthogonal to $\Omega$ in $K_1$ with norm at most $1$. By (G₁) $\|V_n\Omega\|\le j_0^{-1}\sum_{j\ge0}e^{-j\Delta}$.
>
> **⟨2⟩2.** $\limsup_n\langle\xi_n,S\xi_n\rangle\le N_zC_\Delta/j_0^2$.
>
> **Proof.** $S$ is a linear combination of a fixed number of slabs on $J'$ of length at most $2j_0n$, with bounded coefficients. By PR174.4 $\operatorname{Tr}_{E_z}(S)-N_z\omega_n(S)\to0$. Since $S\ge0$ the trace bounds $\langle\xi_n,S\xi_n\rangle$.
>
> **⟨2⟩QED.** Since the levels in $E_z$ tend to $0$, $\hat T^{jn}\xi_n=\xi_n+o(1)$ for fixed $j$, and $\langle\xi_n,V_n\xi_n\rangle=\langle\xi_n,x\xi_n\rangle-c+o(1)$. The square of its modulus is at most $\langle\xi_n,S\xi_n\rangle$. Let $n\to\infty$ and then $j_0\to\infty$. The $x_n$ were arbitrary, so the supremum tends to $0$.

**⟨1⟩2.** There is a contraction $V\colon K_1\to K_z$ that intertwines the actions of $\mathcal B$ with $\langle\xi_n,V\Omega_n\rangle\to1$.

**Proof.** Let $\sigma,\sigma'$ be the densities on $\mathcal B$ of the states of $\Omega_n$ and $\xi_n$. By [A54.1](../../arc-fields.md#1-a-finite-energy-matrix-element) ⟨1⟩3 ⟨2⟩1–2 for single vectors, the maximum of $|\langle\xi_n,V\Omega_n\rangle|$ over these $V$ is $\|\sqrt\sigma\sqrt{\sigma'}\|_1$. The inequality in A54.1 ⟨1⟩2 bounds this below by $1-\frac12\|\sigma-\sigma'\|_1$, which tends to $1$ by step 1. Adjust the phase.

**⟨1⟩QED.** By A54.2 $V=T_1(v)$ for a coupon $v$ on $J$. Then $\|T_1(v)\Omega-\xi\|^2\le2-2\operatorname{Re}\langle\xi,V\Omega\rangle\to0$. By (2) $\pi_1(b)\le1$ with $b=v^\sharp v^{\sharp*}$ on $J$. The action $\pi_1$ on $\operatorname{Hom}(1,u^{n-2}u^{n+2})$ is faithful on $\operatorname{End}(u^{n-2})$: $u$ is self-dual and $1\subset uu$, so every simple summand of $u^{n-2}$ has its dual in $u^{n+2}$. So $b\le1$ and $v$ is contractive.

**Output PR174.6 (one step up).** *Let the sizes $n$ and $n'$ be convergent with $n\le n'\le n/(1-\epsilon_0)$, and let $J$ be arcs of at most $\frac n2-1$ cells.*

*(i) If a contractive coupon $v$ on $J$ makes unit vectors of $E_z(n)$ at size $n$, the same coupon makes unit vectors of $E_z(n')$ at size $n'$.*

*(ii) Let $D$ be coupons of charge $z$ on $J$ with $\|D^\sharp\|\le C$ and $T_1(D)\Omega_n\to0$. Then $T_1(D)\Omega_{n'}\to0$, and $T_q(D)\zeta\to0$ uniformly over unit $\zeta\in E_q(n)$ for every $q$.*

*(iii) $N_z(n)\le N_z(n')$ for every $z$. If equality holds and every sequence of unit vectors of $E_z(n)$ is made by contractive coupons on $J$, then every sequence of unit vectors of $E_z(n')$ is made by contractive coupons on $J$.*

**⟨1⟩1.** (i) holds.

**Proof.** For fixed $\tau>0$ and $k=\lceil\tau n\rceil$ let $S=T(v)^*\hat T^kT(v)$. It is a slab with $|S|\le1$ on $J$, which fits in the interior of an $\frac n2$-strip. Since $T_1(v)\Omega_n$ is close to a unit vector of $E_z(n)$, $\omega_n(S)\to1$. Apply PR174.3(iii) at size $n'$ with $h=\frac n2$. Its condition $|n'-2h|\le\epsilon_0n'$ holds. So $\psi=T_1(v)\Omega_{n'}$ satisfies $\|\psi\|\le1$ and $\langle\psi,\hat T_{n'}^k\psi\rangle\to1$. As $k/n'\ge\frac34\tau$, this number is at most $\|P_0\psi\|^2+e^{-\tau\delta_1/2}\|(1-P_0)\psi\|^2+o(1)$. So $\|P_0\psi\|\to1$.

**⟨1⟩2.** (ii) holds.

**Proof.** Take $C\ge1$. By (2) $S=1-C^{-2}T(D)^*T(D)$ is the word operator $1-C^{-2}D^\sharp D^{\sharp*}$, a slab of length $0$ with $0\le S\le1$, and $\omega_n(S)\to1$. Apply PR174.3(iii) at size $n'$ with $h=\frac n2$, and PR174.3(ii) at size $n$ with $h=\frac n2$.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** Let $\xi_1,\dots,\xi_N$ be an orthonormal basis of $E_z(n)$ and let contractive $v_i$ on an arc $J_1\supset J$ of $\frac n2-1$ cells make them. Then the vectors $T_1(v_i)\Omega_{n'}$ are asymptotically orthonormal and asymptotically in $E_z(n')$.
>
> **Proof.** The $v_i$ exist by PR174.5. For a fixed unit vector $c\in\mathbb C^N$ let $v^{(c)}$ be contractive on $J_1$ and make $\sum_ic_i\xi_i$. By (ii) for $D=v^{(c)}-\sum_ic_iv_i$ and by (i), $\sum_ic_iT_1(v_i)\Omega_{n'}$ approaches a unit vector of $E_z(n')$. Polarise with finitely many $c$.
>
> **⟨2⟩2.** Under the hypotheses of the second claim every sequence of unit vectors $\eta\in E_z(n')$ is made by contractive coupons on $J$.
>
> **Proof.** Now the $v_i$ and all $v^{(c)}$ can be taken on $J$. By equality and ⟨2⟩1, $\eta=\sum_ic_iT_1(v_i)\Omega_{n'}+o(1)$ with $|c|\to1$, where $c$ depends on $n'$. Normalise $c$, let $v$ on $J$ be contractive and make $\sum_ic_i\xi_i$ at size $n$, and apply (ii) to $v-\sum_ic_iv_i$. So $T_1(v)\Omega_{n'}-\eta\to0$.
>
> **⟨2⟩QED.** ⟨2⟩1 gives $N_z(n)\le N_z(n')$.

**⟨1⟩QED.** Steps 1–3.

**Output PR174.7 (small arcs).** *Let $n_k\to\infty$ be even sizes such that some nonunit sector has a level tending to $0$. After passing to a subsequence there are convergent even sizes $n'_k\in[n_k,Rn_k]$, with $R$ depending only on $\mathcal C,\Delta,Q_*$, such that $N_z(n')\ne0$ for some $z\ne1$ and the following holds. For every $z$, every sequence of unit vectors of $E_z(n')$ and **every** choice of arcs of $\lceil\delta n'\rceil$ cells, contractive coupons on these arcs make the vectors.*

**⟨1⟩1.** Let $b$ be the least integer with $(1-\epsilon_0)^b\le\delta$. Put $n_{k,0}=n_k$ and let $n_{k,j+1}$ be the largest even integer at most $n_{k,j}/(1-\epsilon_0)$. After passing to a subsequence $(n_{k,j})_k$ is convergent for every $j\le b(1+\sum_zd_z)$. There is $j_0\le b\sum_zd_z$ with $N_z(n_{k,j_0})=N_z(n_{k,j_0+b})$ for all $z$, and these numbers are constant in between.

**Proof.** By PR174.6(iii) each $N_z$ is nondecreasing in $j$, and $N_z\le d_z$. In the blocks of $b$ steps that start at $j=0,b,2b,\dots$ the integer $\sum_zN_z$ can increase at most $\sum_zd_z-1$ times. Take the first block without an increase.

**⟨1⟩2.** Put $n'_k=n_{k,j_0+b}$. On every arc $J$ of $\frac12n_{k,j_0}-1$ cells contractive coupons make every sequence of unit vectors of $E_z(n'_k)$.

**Proof.** At size $n_{k,j_0}$ this is PR174.5. The arc $J$ has at most $\frac12n_{k,j}-1$ cells for $j\ge j_0$. Apply the second claim of PR174.6(iii) $b$ times.

**⟨1⟩3.** For large $k$, $J$ has at most $\delta n'_k$ cells.

**Proof.** $n_{k,j_0}/n'_k\to(1-\epsilon_0)^b\le\delta$, and $J$ has less than half as many cells as $n_{k,j_0}$.

**⟨1⟩QED.** By PR174.6(iii) $N_z(n')\ge N_z(n_k)\ge1$ for some $z\ne1$. Rotation by $U$ commutes with $\hat T$, preserves $E_z$ and fixes $\Omega$ up to a phase, and $U^sT_1(v)U^{-s}$ is the endpoint of the translated coupon. So the arcs can be placed anywhere. Extending a coupon to a larger arc by A54.2 ⟨1⟩4 does not change the family, so (2) keeps it contractive. One may take $R=(1-\epsilon_0)^{-b(1+\sum_zd_z)}$.
