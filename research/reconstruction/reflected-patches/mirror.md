# Can a charged vector of low level look different from the unit ground?

*23 December 2026. PR167, mirror part (PR167.1–167.3), by Claude Opus 5.6. [Guide and status](README.md) · [Charged zeros](zeros.md)*

**Question.** A positive self-turned face has a gap in the unit puncture. Let a vector in any puncture have a small scaled level. How far can its expectations on half a ring be from those of the unit ground? No heat bound is given.

**Idea.** Reflect the ring in two opposite cell boundaries. Any insertion on one half, together with its mirror image on the other, leaves the turned trace a sum of squares $\operatorname{Tr}Y^*Y$. So the largest spectral radius over all punctures is attained in the unit puncture, whatever the size and sign of the insertion. Compare the two sides at small strength.

## 1. Setting

**Data (L).** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2>1$, in the conventions of [A1 §1](../../annulus-lattice.md#1-setting). $p$ runs over the simple objects of $Z(\mathcal C)$, and $\underline q$ is the object of $\mathcal C$ under $q\in Z(\mathcal C)$, $d_q=d_{\underline q}$. Let $u$ be symmetrically self-dual with $Y=uu$ generating and containing $1$, as in [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer). Let $F\in\operatorname{End}(uu)$ satisfy $F\ge0$ and $S(F)=F$, with $S$ the quarter turn. Let $n\ge4$ be **even** and
$$
 K_q=\operatorname{Hom}(\underline q,Y^n),\qquad T_q=A^{1/2}BA^{1/2}\ge0,
$$
with $A$ the product of $F$ inside the $n$ cells $Y$ and $B$ the product of $F$ across the $n$ cell boundaries. This is the transfer of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), for every object $q$ of $Z(\mathcal C)$, with $K_{q\oplus q'}=K_q\oplus K_{q'}$. $U$ is the rotation of A1. It commutes with $T_q$. For a central arrow $v:w\to q$ put $K(v)f=f\,\underline v$, a map $K_q\to K_w$ that commutes with $T$ and $U$.

**Levels.** Put $\lambda=\|T_1\|$, the same number in every puncture, with $\lambda^0=1$. PR167.1 allows $\lambda=0$. Wherever levels occur assume $T_1\ne0$. The level operator is $-n\log(T_q/\lambda)$ on the range of $T_q$ and $+\infty$ on $\ker T_q$. Proofs use only integer powers and spectral projections of $T_q$. By PR167.1 $\|T_q\|\le\lambda$, so levels are nonnegative.

**Unit gap $g>0$.** $\lambda$ is a simple eigenvalue of $T_1$ with unit vector $\Omega$, and all other levels of $T_1$ are at least $g$. Nothing is assumed about $T_p$ for $p\ne1$ or about the number of levels. This hypothesis enters from §3 on.

**Turned traces.** Let $C$ be the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), so $g=Cf$ for the traces $f$ of a labelled torus diagram and $g$ of the same diagram read with space as time. By [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), from [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings),
$$
 (C^{-1})_{1w}=\frac{d_w}{\mathcal D},\qquad |(C^{-1})_{pw}|\le\frac{d_pd_w}{\mathcal D}. \tag{1}
$$

**Half rings and the mirror.** $L$ is the arc of cells $1,\dots,n/2$ and $R$ its complement. $\mathfrak A(L)\cong\operatorname{End}(Y^{n/2})$ acts on every $K_q$. As $Y$ is self-dual, $Y^{n/2}$ and its dual have the same simple summands, so $\mathfrak A(L)$ is faithful on $K_1$. For a morphism $c:X\to X'$ let $\theta c=(c^*)^\vee:\bar X\to\bar X'$. It is antilinear, multiplicative, commutes with adjoints and reverses tensor products. With $\bar u=u$ it gives an antilinear star isomorphism $\mathfrak A(L)\to\mathfrak A(R)$, the mirror image in the two boundaries between $L$ and $R$. It fixes the face, since $F^*=F$ and $F^\vee=S^2(F)=F$, and hence $F^{1/2}$ by functional calculus.

**Charged coupons.** For simple $p$ and $t:\underline p\,Y^{n/2}\to Y^{n/2}$ let $V^{(q)}:K_q\to K_{pq}$ be $V^{(q)}f=(t\otimes1)(1_{\underline p}\otimes f)$, the family of [A70.1](../../charged-spectators.md#1-the-finite-family) on the chart $L$ with the cut before cell $1$. $V^\sharp$ is the family of $t^\sharp$ and adds $\bar p$. By A70.1 (1), $V^{(q)*}V^{(q)}$ is the action of one element $t^\sharp t^{\sharp*}$ of $\mathfrak A(L)$ in every $q$, and $\|V^{(q)}\|\le\sqrt{d_p}\,\|t\|$.

**Words and patches.** A *word* $w$ of height $M\ge0$ on $L$ is a product of $M$ transfers $T$ in all with elements of $\mathfrak A(L)$ and *charged segments* $V^{(q)*}\,T_{pq}^{\,k}\,V'^{(q)}$, $k\ge0$, where $V,V'$ add the same simple $p$. Its value $[w]_q$ acts on $K_q$. A *patch* is a finite linear combination of words of one height, with values extended linearly. The *reversed* patch $x^*$ has the words reversed with adjoint factors, so $[x^*]_q=[x]_q^*$. A patch is *symmetric* if $x=x^*$. The patch $1$ of height $M$ has the value $T_q^M$. PR167.2 and PR167.3 use neutral words only.

## 2. The unit puncture has the largest spectral radius

**Output PR167.1.** *Data (L), no gap assumed.*

*(i) Every word $w$ on $L$ has a labelled planar diagram $D_w$ in the strip over the interior of $L$ whose evaluation in puncture $q$, with the unperturbed faces elsewhere, is $[w]_q$ for every $q$. In a slice of a charged segment the word has one extra letter $\underline{\bar p}$ between cells $1$ and $2$.*

*Define $\theta w$ by the mirror image of $D_w$ over $R$, and let $[w\cdot\theta w']_q$ be the evaluation with $D_w$ and the mirror image of $D_{w'}$ inserted at the same times, for words of equal height. Extend linearly in $w$ and antilinearly in $w'$.*

*(ii) $[x\cdot\theta y]_q^*=[x^*\cdot\theta(y^*)]_q$ for patches of equal height. So $[x\cdot\theta x]_q$ is self-adjoint if $x$ is symmetric.*

*(iii) Let $x$ be a patch of height $M\ge1$ and $R_q=[x\cdot\theta x]_q$. For every object $q$ of $Z(\mathcal C)$ and $N\ge1$*
$$
 |\operatorname{Tr}R_q^N|\le d_q\operatorname{Tr}R_1^N , \tag{2}
$$
*and the spectral radius of $R_q$ is at most that of $R_1$. So $\|R_q\|\le\|R_1\|$ if both are self-adjoint.*

*(iv) $\|[w\cdot\theta w']_q\|\le\lambda^M\beta(w)\beta(w')$ at every height $M\ge0$, where $\beta$ is the product of the norms of the neutral factors and of $\sqrt{d_p}\,\|t\|$ over the charged coupons.*

Steps ⟨1⟩2, ⟨1⟩4 and ⟨1⟩5 ⟨2⟩1–2 restate additions R1 and R2 of the [first review](../../reviews/reconstruction/reflected-patches/review-sol.md#added-by-the-referee).

**⟨1⟩1.** For a ring word $\Lambda W$, which may already contain extra letters, and $a\in Z(\mathcal C)$ simple define $\Psi_\Lambda:\operatorname{Hom}(\underline{\bar a}\,\underline q,\Lambda W)\to\operatorname{Hom}(\underline q,\Lambda\,\underline a\,W)$ by bending $\underline{\bar a}$ up on the left and moving $\underline a$ past $\Lambda$ with $e^a_\Lambda$. $\Psi_\Lambda$ is unitary. With the cap $\mathrm{ev}=R_a^*:\underline{\bar a}\,\underline a\to1$ of A1,
$$
 \Psi_\Lambda^{-1}k=(1_\Lambda\otimes\mathrm{ev}\otimes1_W)(e^{\bar a}_\Lambda\otimes1)(1_{\underline{\bar a}}\otimes k),\qquad\Psi_\Lambda=(e^a_\Lambda\otimes1_W)\Psi_\emptyset . \tag{3}
$$

**Proof.** The bend is isometric by [A1 §3 step 1](../../annulus-lattice.md#3-proofs), and $e^a_\Lambda$ is unitary. The formula for the inverse is the zigzag together with centrality of the evaluation, $(1_\Lambda\otimes\mathrm{ev})(e^{\bar a}_\Lambda\otimes1)(1\otimes e^a_\Lambda)=\mathrm{ev}\otimes1_\Lambda$.

**⟨1⟩2.** Let the letter $a$ be inserted by $\Psi_\Lambda$ at a cell boundary interior to $L$ or to $R$, between the fine strands $u_0$ and $u_1$, where $\Lambda$ is the **whole** word before it, including an earlier extra letter. Then the period of puncture $\bar aq$ becomes the period of puncture $q$ on the extended word. Every face, including the one across cells $n,1$, acts as before on its strands, except the face across $u_0u_1$. That one becomes
$$
 G^a=(e^a_{u_0}\otimes1)(1_a\otimes F)((e^a_{u_0})^*\otimes1)=(1\otimes(e^a_{u_1})^*)(F\otimes1_a)(1\otimes e^a_{u_1}). \tag{4}
$$

> **⟨2⟩1.** The two expressions in (4) agree, and the face across $u_0u_1$ becomes $G^a$.
>
> **Proof.** For $\Psi_\emptyset$ this face is $1_a\otimes F$ next to its prefix. By (3) and multiplicativity of $e^a$, moving $a$ to its slot conjugates it by $e^a_{u_0}$, which is the first form. Naturality gives $e^a_{u_0u_1}(1_a\otimes F)=(F\otimes1_a)e^a_{u_0u_1}$ with $e^a_{u_0u_1}=(1\otimes e^a_{u_1})(e^a_{u_0}\otimes1)$, which is the second.
>
> **⟨2⟩2.** Faces and half faces inside $\Lambda$ or inside $W$ are unchanged. This includes a conjugated face (4) at an earlier letter.
>
> **Proof.** Inside $W$ use interchange. Inside $\Lambda$ use naturality of $e^a$ in (3).
>
> **⟨2⟩3.** With $L_\Lambda$ the recut of A1 past $\Lambda$, $L^{\bar aq}_\Lambda\Psi_\Lambda^{-1}=\Psi_\emptyset^{-1}L^q_\Lambda$ on $\operatorname{Hom}(\underline q,\Lambda\,\underline a\,W)$.
>
> **Proof.** By [A54.2 ⟨1⟩4 ⟨2⟩1](../../arc-fields.md#2-a-local-coupon-and-its-conjugate) with incoming $q$, which is [A70.1 ⟨1⟩3](../../charged-spectators.md#1-the-finite-family), $L_\Lambda^{\bar aq}\big[(e^{\bar a}_\Lambda\otimes1)(1_{\underline{\bar a}}\otimes k)\big]=1_{\underline{\bar a}}\otimes L^q_\Lambda k$ for $k:\underline q\to\Lambda W'$. Take $W'=\underline aW$. The evaluation acts on the letters after $\Lambda$ and passes through $L_\Lambda$ by the rectangular identity in [A47.1 ⟨1⟩2 ⟨2⟩2](../../torus-words.md#1-cutting-the-torus).
>
> **⟨2⟩QED.** The face across cells $n,1$ acts, after the recut past $\Lambda$, on strands of $W\Lambda$ that do not include $a$. It is a postcomposition there, and $\Psi_\emptyset$ intertwines it by interchange. Recut back by ⟨2⟩3. With ⟨2⟩1–2 all faces are covered.

**⟨1⟩3.** (i) holds.

**Proof.** Take $a=\bar p$, $\Lambda=Y$ (cell $1$) and $\Psi=\Psi_Y$. As $n/2\ge2$, the exceptional face across cells $1,2$ lies strictly inside $L$. $\Psi V^{(q)}$ is postcomposition by $t$ with $\underline p$ bent up and crossed past cell $1$, a coupon $c:Y^{n/2}\to Y\,\underline{\bar p}\,Y^{n/2-1}$ that does not depend on $q$. As $\Psi$ is unitary, $V^{(q)*}\Psi^{-1}$ is postcomposition by $c^*$. So $V^{(q)*}T_{pq}^kV'^{(q)}=c^*(\Psi T_{pq}\Psi^{-1})^kc'$, and by ⟨1⟩2 this is planar over the interior of $L$ with the faces outside unchanged. Neutral factors are planar on $L$. Successive segments are treated one after another.

**⟨1⟩4.** A period with extra letters $a$ in $L$, $b$ in $R$, or one of them, as they occur in $[w\cdot\theta w']_q$, is unitarily equivalent to $T_r$ with $r=\bar a\,\bar b\,q$, or $\bar aq$ or $\bar bq$.

> **⟨2⟩1.** $\theta e^a_B=(e^{\bar a}_{\bar B})^{-1}$ for every $B$.
>
> **Proof.** It suffices that $(e^a_B)^\vee=e^{\bar a}_{\bar B}$. Centrality of $R_a^*$ gives $(1_{\bar B}\otimes R_a^*)(e^{\bar a}_{\bar B}\otimes1_a)=(R_a^*\otimes1_{\bar B})(1_{\bar a}\otimes(e^a_{\bar B})^{-1})$, and naturality of $e^a$ at $R_B^*$ gives $(1_a\otimes R_B^*)((e^a_{\bar B})^{-1}\otimes1_B)=(R_B^*\otimes1_a)(1_{\bar B}\otimes e^a_B)$. Together these are the relation (T) of A1 that characterises the transpose.
>
> **⟨2⟩2.** The mirror image of the face $G^a$ on $u_0\,a\,u_1$ is the face $G^{\bar a}$ on the reflected word $u_1\,\bar a\,u_0$.
>
> **Proof.** Apply $\theta$ to the first form in (4). By ⟨2⟩1 and $\theta F=F$ the result is the second form for $\bar a$.
>
> **⟨2⟩QED.** Insert $a$ by ⟨1⟩1–2 with incoming $\bar bq$. Then insert $b$ with incoming $q$ and the prefix that contains $a$. By ⟨1⟩2 this leaves the exceptional face at $a$ unchanged and produces $G^b$ at the slot in $R$. By ⟨2⟩2 this is the face prescribed by the mirror image.

**⟨1⟩5.** (ii) and (iii) hold.

> **⟨2⟩1.** Close the diagram of $R_q^N$ and read it with space as time, on the circumference of $NM$ periods. The two lines through the boundaries between $L$ and $R$ meet it only in faces of $B$, one per period on each line. Both cross the same word $u^{2NM}$ after each of these faces is replaced by $F^{1/2}F^{1/2}$ with the line between the factors.
>
> **Proof.** $n/2$ is an integer, so both lines are cell boundaries. The half layers $A^{1/2}$ on either side of an insertion time are drawn inside the cells and are not split. By (i) and ⟨1⟩4 all insertions, extra letters and exceptional faces lie strictly inside $L$ or $R$. The unmarked lattice is the checkerboard of [PR10 T-A ⟨1⟩2](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) and VR0(iv). In the turned reading a face on a line is $S(F)=F\ge0$, faces on one line act on disjoint pairs, and the replacement is a planar identity in a disk. The times of the faces on the two lines agree, and $\bar u=u$.
>
> **⟨2⟩2.** In every turned puncture $w$ the operator of the strip over $R$ is the adjoint of that of the strip over $L$, with the coefficients of each word conjugated.
>
> **Proof.** Put the seam of the turned circumference at the closing time of the original trace, between the last factor of one copy of $x$ and the first factor of the next. Every charged segment ends within its word, so only strands $u$ cross there. The seam is the same for both strips and is preserved by the reflection. By [A52.1 ⟨1⟩1](../../turned-ring.md#1-changing-the-direction-of-the-trace) the adjoint of a band with given end cuts is its reflection reversing the turned time, with adjoint coupons, and each seam passage $L^w_X$ is replaced by its inverse at the reflected time. In the original reading this is the reflection in the lines. A coupon $c$ becomes $(c^*)^\vee=\theta c$ there, by turning its adjoint back with the nested cups as in [A52.2 ⟨1⟩3](../../turned-ring.md#2-a-positive-transfer-in-the-other-direction), also for rectangular $c$. The faces and the half layers next to an insertion are fixed by $\theta$. The factors $F^{1/2}$ on the lines are self-adjoint in the turned reading. Over $R$ the insertions are by definition the mirror images of those over $L$ at the same times.
>
> **⟨2⟩3.** The turned traces of $R^N$ are $g_w=\operatorname{Tr}(Y_w^*Y_w)\ge0$, with $Y_w$ the operator of the strip over $L$ containing the $N$ copies of $x$.
>
> **Proof.** Expand each of the $N$ factors $x$ and $\theta x$ into words independently. By ⟨2⟩1 all terms have the same end words on the two lines. The coefficients on $L$ multiply those of $Y_w$ and the conjugate ones on $R$ those of $Y_w^*$, by ⟨2⟩2.
>
> **⟨2⟩4.** (2) holds.
>
> **Proof.** By A52.1, $\operatorname{Tr}R_p^N=\sum_w(C^{-1})_{pw}g_w$ for simple $p$. By (1) and ⟨2⟩3, $|\operatorname{Tr}R_p^N|\le d_p\sum_w\frac{d_w}{\mathcal D}g_w=d_p\operatorname{Tr}R_1^N$. Add over the simple summands of $q$.
>
> **⟨2⟩5.** The statement on spectral radii holds.
>
> **Proof.** For a matrix with nonzero eigenvalues $\mu_i$, counted with algebraic multiplicity, $\sum_{N\ge1}z^N\operatorname{Tr}R^N=\sum_i\frac{\mu_iz}{1-\mu_iz}$. Distinct $\mu_i$ have distinct poles $1/\mu_i$, and the multiplicities of equal ones add up, so no pole cancels. So the radius of convergence is the inverse of the spectral radius. Compare the two series by (2).
>
> **⟨2⟩6.** (ii) holds.
>
> **Proof.** By A52.1 ⟨1⟩1 in the original reading the adjoint of the band reverses the order of the periods and takes adjoints of all coupons. $T=A^{1/2}BA^{1/2}$ and its versions with extra letters are symmetric under this. The reversal of time commutes with the mirror reflection. The result is the evaluation of the reversed words with conjugate coefficients.
>
> **⟨2⟩QED.** Steps ⟨2⟩4–⟨2⟩6.

**⟨1⟩6.** (iv) holds.

> **⟨2⟩1.** The planar coupon $c$ of a charged coupon has $\|c\|\le\sqrt{d_p}\,\|t\|$, and its mirror image has the same norm.
>
> **Proof.** $c$ is $(1_{\underline{\bar p}}\otimes t)(R\otimes1)$ followed by a unitary crossing, with $R:1\to\underline{\bar p}\,\underline p$ of norm $\sqrt{d_p}$. The dual functor is unitary.
>
> **⟨2⟩2.** Every period has norm at most $\lambda$.
>
> **Proof.** By ⟨1⟩4 it is unitarily equivalent to some $T_r$. Apply (iii) to the patch $1$ of height one, which has no marks. ⟨1⟩5 does not use (iv).
>
> **⟨2⟩QED.** Multiply the bounds. Postcomposition by $c\otimes1$ has norm at most $\|c\|$.

**⟨1⟩QED.** Steps 3, 5 and 6. In particular $\|T_q\|\le\lambda$ for every $q$.

**What was not used.** The strength and sign of an insertion, and the multiplicity of a peripheral eigenvalue of $R_1$, play no role. In particular $x=1+sx'$ is allowed for all real $s$. If only the values $[x]_q$ are self-adjoint and $x$ is not symmetric, (ii) does not make $[x\cdot\theta x]_q$ self-adjoint. So symmetric patches are used where a norm is wanted.

**Static insertions.** Let $a=a^*\in\mathfrak A(L)$, $H=a+\theta a$ and $s\in\mathbb R$. The patch $x=e^{sa}T$ has $[x\cdot\theta x]_q=e^{sH}T_q$, since $a$ and $\theta a$ commute and $\theta$ fixes $s$. Its nonzero spectrum is that of $T_q^{1/2}e^{sH}T_q^{1/2}\ge0$. So
$$
 \|T_q^{1/2}e^{sH}T_q^{1/2}\|\le\|T_1^{1/2}e^{sH}T_1^{1/2}\|\qquad(s\in\mathbb R). \tag{5}
$$

## 3. A different mirror average costs energy

Put $\omega(a)=\langle\Omega,a\Omega\rangle$.

**Output PR167.2.** *Assume (L) with unit gap $0<g\le n$. Let $q$ be any object of $Z(\mathcal C)$ and $\xi\in K_q$ any unit vector in the spectral subspace of $T_q$ with levels at most $e$. For self-adjoint $a\in\mathfrak A(L)$ with $\|a\|\le1$ and $H=a+\theta a$,*
$$
 |\langle\xi,H\xi\rangle-\langle\Omega,H\Omega\rangle|\le20\sqrt{e/g}. \tag{6}
$$
*With $\Delta(\xi)=\sup_a\big|\tfrac12\langle\xi,(a+\theta a)\xi\rangle-\omega(a)\big|$ this says*
$$
 e\ \ge\ \frac g{100}\,\Delta(\xi)^2 . \tag{7}
$$
*The constants depend on neither $n$, $u$, $F$ nor $\mathcal C$. The vector $\xi$ need not be an eigenvector, and its levels may be degenerate and spread over several punctures.*

**⟨1⟩1.** $\omega(\theta a)=\omega(a)$ for $a=a^*$. More generally $\langle\Omega,[\theta x]_1\Omega\rangle=\overline{\langle\Omega,[x]_1\Omega\rangle}$ for every patch $x$ on $L$.

> **⟨2⟩1.** $\Theta f=(f^*)^\vee$ is antiunitary from $\operatorname{Hom}(1,XW)$ to $\operatorname{Hom}(1,\bar W\bar X)$, and $\Theta L_X^1=(L^1_{\bar X})^{-1}\Theta$.
>
> **Proof.** Antiunitarity is that of the unitary dual functor. With $k=(R_X^*\otimes1_W)(1_{\bar X}\otimes f)$ one has $L^1_Xf=(k\otimes1_X)R_X$, as the crossing with $1$ is trivial. Since $\theta R_X=R_X$, $\theta k=(1_{\bar W}\otimes R_X^*)(\Theta f\otimes1_X)$ and $\Theta L^1_Xf=(1_{\bar X}\otimes\theta k)R_X$. These are the two inverse bends of A1 §3 step 1 for $L^1_{\bar X}$. This is addition R3 of the [first review](../../reviews/reconstruction/reflected-patches/review-sol.md#added-by-the-referee).
>
> **⟨2⟩2.** $\Theta[x]_1\Theta^{-1}=[\theta x]_1$ on $K_1$, and $\Theta T_1\Theta^{-1}=T_1$.
>
> **Proof.** $\Theta$ conjugates postcomposition by a morphism into postcomposition by its image under $\theta$. For rows that pass the seam use ⟨2⟩1. The face is fixed by $\theta$.
>
> **⟨2⟩QED.** As $\lambda$ is simple, $\Theta\Omega\in\mathbb C\Omega$. Use antiunitarity, and for $a=a^*$ that $\omega(a)$ is real.

**⟨1⟩2.** Put $H_0=H-\langle\Omega,H\Omega\rangle$, $v=\langle\Omega,H_0^2\Omega\rangle$ and $r=e^{-g/n}$. For $|s|\le(1-r)/16$
$$
 \lambda^{-1}\|T_1^{1/2}e^{sH_0}T_1^{1/2}\|\le1+\frac{4.3\,s^2v}{1-r}. \tag{8}
$$

> **⟨2⟩1.** With $P=|\Omega\rangle\langle\Omega|$ and $\rho=P+r(1-P)$ the left side is at most $\|\rho^{1/2}e^{sH_0}\rho^{1/2}\|$.
>
> **Proof.** $T_1/\lambda\le\rho$, and $\|X^*X\|=\|XX^*\|$ lets one exchange the outer factors.
>
> **⟨2⟩2.** This norm is at most the top eigenvalue of $\begin{pmatrix}\alpha&\sqrt r\,\beta\\\sqrt r\,\beta&r\gamma\end{pmatrix}$ with $1\le\alpha\le1+0.72s^2v$, $\beta\le1.72|s|\sqrt v$ and $\gamma\le e^{4|s|}$.
>
> **Proof.** The entries are the norms of the blocks for $P$ and $1-P$. Here $\|H_0\|\le4$, $v\le4$ and $\|sH_0\|\le\frac14$. Use $\langle\Omega,H_0\Omega\rangle=0$, Jensen, and $e^x\le1+x+0.72x^2$ and $|e^x-1|\le1.72|x|$ on $|x|\le1$.
>
> **⟨2⟩QED.** As $4|s|\le(1-r)/4$ and $e^y\le1+1.14y$ on $0\le y\le\frac14$, $\alpha-r\gamma\ge1-r\gamma\ge0.7(1-r)$. The top eigenvalue is at most $\alpha+\frac{r\beta^2}{\alpha-r\gamma}\le1+s^2v\big(0.72+\frac{4.23\,r}{1-r}\big)$, and $0.72(1-r)+4.23r\le4.3$.

**⟨1⟩3.** $\lambda^{-1}\|T_q^{1/2}e^{sH_0}T_q^{1/2}\|\ge\exp\big(-\frac en+s\langle\xi,H_0\xi\rangle\big)$.

**Proof.** Let $G$ be the projection on levels at most $e$, so $T_q\ge\lambda e^{-e/n}G$ and $G\xi=\xi$. The left side is $\lambda^{-1}\|e^{sH_0/2}T_qe^{sH_0/2}\|\ge e^{-e/n}\|Ge^{sH_0}G\|\ge e^{-e/n}\langle\xi,e^{sH_0}\xi\rangle$. Use Jensen for the spectral measure of $H_0$ in $\xi$.

**⟨1⟩4.** For $0<y\le\frac1{16}$, $\delta=|\langle\xi,H_0\xi\rangle|$ satisfies $\delta\le1.59\,\dfrac e{gy}+17.2\,y$.

**Proof.** Insert ⟨1⟩2–3 in (5). The factor $e^{-s\langle\Omega,H\Omega\rangle}$ is the same on both sides. For $s=\pm(1-r)y$ this gives $\delta(1-r)y\le\frac en+4.3(1-r)y^2v$. Use $v\le4$ and $\frac{g/n}{1-e^{-g/n}}\le1.59$ for $g\le n$.

**⟨1⟩QED.** Put $y_0=\sqrt{1.59e/(17.2g)}$. If $0<y_0\le\frac1{16}$ take $y=y_0$, and for $e=0$ let $y\downarrow0$. Then $\delta\le10.5\sqrt{e/g}$. If $y_0>\frac1{16}$ then $e/g>0.042$ and $20\sqrt{e/g}>4\ge\delta$. This is (6). By ⟨1⟩1 it bounds $2\Delta(\xi)$, which gives (7).

## 4. Each half ring separately

**Output PR167.3.** *Assume (L) with unit gap $0<g\le n$, and let $\xi$ be as in PR167.2 with $0<\epsilon=e/g\le2^{-10}$. For self-adjoint $a$ in $\mathfrak A(L)$ or in $\mathfrak A(R)$ with $\|a\|\le1$,*
$$
 |\langle\xi,a\xi\rangle-\omega(a)|\le\delta(\epsilon):=3.1\,\epsilon^{1/4}\sqrt{\log(1/\epsilon)} . \tag{9}
$$
*If $q=p$ is simple there is a charged coupon $V$ on $L$ with $\|V^{(q')}\|\le1$ for every $q'$ and $\|V\Omega-\xi\|^2\le\delta(\epsilon)$, and there is another on $R$.*

**⟨1⟩1.** Let $a\in\mathfrak A(L)$, $b=a-\omega(a)$, $b'=\theta b$, $\sigma_q=(T_q/\lambda)^M$ with $M\ge1$, $\rho=e^{-gM/n}$ and
$$
 R_q(s)=\sigma_q+s(b\sigma_qb+b'\sigma_qb')+s^2bb'\sigma_qbb' .
$$
Then $R_q(s)\ge0$ and $\|R_q(s)\|\le\|R_1(s)\|$ for $s\ge0$.

**Proof.** $b,b'$ are self-adjoint and commute, so every term is positive. $\lambda^MR_q(s)=[x\cdot\theta x]_q$ for the patch $x=1+s\,bT^Mb$ of height $M$. Use PR167.1(iii).

**⟨1⟩2.** For $0<s\le\frac1{32}$, $\|R_1(s)\|\le1+22s^2+1.27\rho$.

> **⟨2⟩1.** $R_1(s)\le\sum_{k=1}^4|v_k\rangle\langle v_k|+1.27\rho$ with $(v_k)=(\Omega,\sqrt s\,b\Omega,\sqrt s\,b'\Omega,s\,bb'\Omega)$.
>
> **Proof.** $\sigma_1\le P+\rho$ and $\|b\|,\|b'\|\le2$. The part with $\rho$ is at most $\rho(1+4s)^2\le1.27\rho$.
>
> **⟨2⟩2.** The Gram matrix of $(v_k)$ has norm at most $1+22s^2$.
>
> **Proof.** $\langle\Omega,b\Omega\rangle=0$, and $\langle\Omega,b'\Omega\rangle=0$ by PR167.2 ⟨1⟩1. So $v_1$ has a nonzero product only with $v_4$, of modulus at most $4s$. The other three have a Gram matrix of trace at most $8s+16s^2<0.27$. The top eigenvalue is at most $1+\frac{16s^2}{1-0.27}$.
>
> **⟨2⟩QED.** The sum in ⟨2⟩1 has the norm of the Gram matrix.

**⟨1⟩3.** With $y=\langle\xi,b\xi\rangle$ and $\eta=\frac{eM}n\le\frac12$, $\ y^2\le\frac2s(\eta+22s^2+1.27\rho)$ for $0<s\le\frac1{32}$.

**Proof.** $\sigma_q\ge e^{-\eta}|\xi\rangle\langle\xi|$, because $\xi$ lies in a spectral subspace on which $\sigma_q\ge e^{-\eta}$. So $\langle\xi,R_q(s)\xi\rangle\ge e^{-\eta}(1+sy^2)$. Use ⟨1⟩1–2, $1-e^{-\eta}\le\eta$ and $e^{-\eta}\ge\frac12$.

**⟨1⟩4.** (9) holds.

**Proof.** Take $s=\sqrt\epsilon\le\frac1{32}$ and $M=\lceil\frac{2n}g\log\frac1s\rceil$. Then $\rho\le s^2$. As $n\ge g$ and $\log32>3.4$, $\frac Mn\le\frac{2.3}g\log\frac1s$, so $\eta\le1.15\,\epsilon\log\frac1\epsilon<\frac12$. Hence $y^2\le\sqrt\epsilon\,(2.3\log\frac1\epsilon+46.6)\le9.1\sqrt\epsilon\log\frac1\epsilon$ by $\log\frac1\epsilon>6.9$. For $R$ apply this to $U^{-n/2}\xi$, using that $U$ commutes with $T$ and fixes $\Omega$ up to a phase.

**⟨1⟩5.** The coupons exist.

> **⟨2⟩1.** Let $\varrho_\xi,\varrho_\Omega$ be the densities of the two vector states on $\mathfrak A(R)$, against the sum of its block traces. There is a contraction $V:K_1\to K_p$ that intertwines $\mathfrak A(R)$ with $\langle\xi,V\Omega\rangle=\|\sqrt{\varrho_\xi}\sqrt{\varrho_\Omega}\|_1$.
>
> **Proof.** This is the finite block calculation in [A54.1 ⟨1⟩3 ⟨2⟩1–2](../../arc-fields.md#1-a-finite-energy-matrix-element), for one vector on each side and with a phase absorbed in $V$. It uses no heat hypothesis of A54.
>
> **⟨2⟩2.** $\|V\Omega-\xi\|^2\le\|\varrho_\xi-\varrho_\Omega\|_1\le\delta(\epsilon)$.
>
> **Proof.** The matrix inequality in the proof of A54.1 ⟨1⟩2 gives $\operatorname{Tr}(\sqrt{\varrho_\xi}-\sqrt{\varrho_\Omega})^2\le\|\varrho_\xi-\varrho_\Omega\|_1$. So $\|\sqrt{\varrho_\xi}\sqrt{\varrho_\Omega}\|_1\ge\operatorname{Tr}\sqrt{\varrho_\xi}\sqrt{\varrho_\Omega}\ge1-\frac12\|\varrho_\xi-\varrho_\Omega\|_1$. Expand the square with $\|V\Omega\|\le1$. The trace norm is the supremum of the left side of (9) over self-adjoint contractions of $\mathfrak A(R)$.
>
> **⟨2⟩3.** $V$ comes from a charged coupon on $L$ with $\|t\|\le\sqrt{d_p}$ and is contractive in every puncture.
>
> **Proof.** A54.2 gives $t$. By A70.1 (1) $V^{(q')*}V^{(q')}$ is the action of one $c\in\mathfrak A(L)$. It satisfies $0\le c\le1$ on $K_1$, hence in $\mathfrak A(L)$ by faithfulness.
>
> **⟨2⟩QED.** Exchange $L$ and $R$ by $U^{n/2}$ for the second coupon.

**⟨1⟩QED.** Steps 4–5.

**Reading.** (7) bounds a charged level from below by two equal-time measurements on half a ring. The mark $a$ is neutral, so no charged response is put in by hand. PR167.2 and PR167.3 hold at each finite even $n\ge4$ with $0<g\le n$, the latter for $0<e/g\le2^{-10}$. Their constants are absolute, so a common $g$ on a sequence of sizes gives common bounds. A converse, that a small $\Delta$ forces a small level, is not shown.
