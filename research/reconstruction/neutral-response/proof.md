# What does a slow second level in the unit puncture do to the pressure under a block field?

*PR172, outputs NR0–NR3 · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md)*

**Question.** Let a local face be positive and equal to its own quarter turn. Suppose that on one ring of $m$ cells the normalized unit trace $\operatorname{Tr}(T_{1,m}/\lambda_m)^m$ and the finite-size number $\kappa_{m/4}$ are bounded, and that the unit puncture has a second level close to the top. What can be said about the infinite plane, and which hypothesis on the plane excludes such a level?

**Answer.** Under these bounds there is a contraction $a$ on $m/2$ cells with the following property. Modify the plane by one insertion of $a_B+e^ta_A$, $a_A=a$, $a_B=1-a$, in every block of $m$ by $m$ cells. The pressure per block of the **modified** system lies within a small number of $\max(\phi_A+t,\phi_B)$ for all real $t$ (NR1). So its slope rises from nearly $0$ to nearly $1$ in a short window (NR2). Under the same trace and finite-size bounds, a uniform block response bound strictly below one excludes a sufficiently slow second level (NR3). The mark depends on $m$ and its arc grows with $m$.

**Mechanism.** Two slow levels of a transfer that preserves a positive cone give two almost invariant positive vectors with almost disjoint supports. Expand the insertions in the labels $A,B$. In the turned direction every column of blocks is one operator, so the torus is bounded by a product of column norms. A change of label in time costs a small factor by reflection. A column then reduces to a $2\times2$ matrix.

## 1. Inputs

**Data (L).** $\mathcal C$ is a nontrivial unitary fusion category and $\mathcal D=\sum_id_i^2$. $u$ is symmetrically self-dual and $Y=uu$ generates and contains $1$. $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$ with $S$ the quarter turn. For even $n\ge4$ and simple $w\in Z(\mathcal C)$, $K_{w,n}=\operatorname{Hom}(Fw,u^{2n})$, where $F$ before $w$ forgets the crossing. $T_{w,n}=A^{1/2}BA^{1/2}\ge0$ on $K_{w,n}$ is the transfer of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), with $A$ the product of $F$ on the pairs inside the $n$ cells and $B$ that on the pairs across the cell boundaries. Assume $T_n=\bigoplus_wT_{w,n}\ne0$ for one even $n\ge4$. By [PR160 U0](../intermediate-sizes/progression.md#3-nonvanishing-at-every-size) this holds for every even $n\ge4$.

**Notation.** $\lambda_n=\|T_n\|=e^{\Lambda_n}$. By [PR160 B(ii)](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term), $f=\lim\Lambda_n/n$ over even $n$ is finite and $\kappa_n=n(\Lambda_n-fn)\ge0$. $Z_w(n,k)=\operatorname{Tr}T_{w,n}^k$. An eigenvalue $\mu>0$ of $T_{1,n}$ has the *level* $n\log(\lambda_n/\mu)\ge0$. By VR0(ii) one level is $0$. The *second level* is the next one in the list with multiplicity, and $\infty$ if there is none. $\operatorname{Tr}$ is the operator trace. All constants are for this normalisation.

**Block size.** $m\in8\mathbb N$, $m\ge16$ and $b=m/2$. Then $m/4\ge4$ is even. $2^{\mathbb N}=\{1,2,4,\dots\}$.

| Imported result | Statement used |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with ⟨1⟩1 | $g(D)=Cf(D)$ for torus diagrams $D$ with arbitrary coupons. Cuts may be moved. The operator of the reflected band is the adjoint. |
| [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) | $(C^{-1})_{1w}=d_w/\mathcal D$ |
| [VR0](../vacuum-return/closed.md#1-families-of-transfers) (ii), (iv) | $\lambda_n$ is an eigenvalue of $T_{1,n}$. The turned checkerboard has the coupon $S(F)=F$, so $Z(n,k)=C\,Z(k,n)$ for even $n,k\ge4$ (Turn). |
| [PR159.4](../moving-witness/simplicity.md#1-the-top-at-one-size) ⟨1⟩1 ⟨2⟩1–3 | The half-ring form of $T_{1,n}$. These substeps use $F\ge0$ and $S(F)=F$ only. |
| [VR3(i)](../vacuum-return/doubling.md#1-the-inequality), [HF0(iii)](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) | $1+\varepsilon_n=Q_n(n/2)/\mathcal D$ and $\kappa_n\le\gamma_n\le\log(1+\varepsilon_{2n})$. Used in NR3(ii). |
| [VR4](../vacuum-return/limits.md#1-the-set-of-limits) ⟨1⟩2 | Convergence of the levels with multiplicity along subsequences, and identification of the limit list. Used in NR3(iii). |
| [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do), [A1 §1 (T)](../../annulus-lattice.md#1-setting) | The local face with the constant record $v^0$, and transposition of coupons. Used in NR3.1 only. |

External inputs are the spectral theorem, Kaplansky's density theorem and Hölder's inequality for Schatten norms and quasinorms.

**Half-ring form.** Cut a ring of $m$ cells into halves $L,R$ of $b$ cells. Put $V=Y^b$ and $\mathfrak A=\operatorname{End}(V)$ with the categorical trace. This is a finite-dimensional $C^*$-algebra with a faithful positive trace. By PR159.4 ⟨1⟩1 ⟨2⟩1–3 at the unit puncture there is a unitary $K_{1,m}\cong L^2(\mathfrak A)$ with the following properties.

- $x\in\mathfrak A$ on $L$ acts as the left multiplication $L_x$. If $x=x^*$, its mirror image $\theta x=x^\vee$ on $R$ acts as the right multiplication by $x$.
- $T_{1,m}$ is a composition of maps $\Psi\mapsto G\Psi G^*$ and $\Psi\mapsto\sum_ks_k(1\otimes\Psi)s_k^*$, $\Psi\mapsto\sum_ks'_k(\Psi\otimes1)s'^*_k$. So $T_{1,m}\mathfrak A_+\subset\mathfrak A_+$.

## 2. NR0. Two components on a half ring

For $0\le x\in\mathfrak A$ put $Q_x\Psi=x\Psi x$ on $L^2(\mathfrak A)$. Then $Q_x\ge0$ and $Q_x^{1/2}=Q_{\sqrt x}$.

**Output NR0.** *For $W<\infty$ and $\rho\in(0,1)$ there is $\epsilon_1(W,\rho)>0$ as follows. Let $\mathfrak A$ be a finite-dimensional $C^*$-algebra with a faithful positive trace. Let $\tau$ be an operator on $L^2(\mathfrak A)$ with $0\le\tau\le1$, $\tau\mathfrak A_+\subset\mathfrak A_+$ and $\operatorname{Tr}\tau\le W$, and with two orthonormal eigenvectors whose eigenvalues are at least $1-\epsilon_1$. Then there are $a\in\mathfrak A$ with $0\le a\le1$ and unit vectors $\Omega_A,\Omega_B\in\mathfrak A_+$ with*
$$
 \|Q_a^{1/2}\,\tau\,Q_{1-a}^{1/2}\|\le\rho,\qquad
 \langle\Omega_A,\tau^{1/2}L_a\tau^{1/2}\Omega_A\rangle\ge1-\rho,\qquad
 \langle\Omega_B,\tau^{1/2}L_{1-a}\tau^{1/2}\Omega_B\rangle\ge1-\rho .\tag{1}
$$
*$\epsilon_1$ does not depend on $\mathfrak A$ or its trace. It comes from a compactness argument and is not computed.*

**⟨1⟩1.** *Assumption and ultraproduct.* Suppose the claim fails for some $W,\rho$. For each $i\in\mathbb N$ there is $(\mathfrak A_i,\tau_i)$ that satisfies the hypotheses with $1/i$ in place of $\epsilon_1$ and admits no $a,\Omega_A,\Omega_B$ with (1). Fix a free ultrafilter on $\mathbb N$. Let $\mathcal K$ be the Hilbert space ultraproduct of the $L^2(\mathfrak A_i)$, whose elements are classes of sequences bounded in the $L^2$ norms, $\mathfrak A_\omega$ the operators on $\mathcal K$ given by sequences $x_i\in\mathfrak A_i$ bounded in the operator norms and acting by left multiplication, $\mathfrak M=\mathfrak A_\omega''$, $J$ the class of $\Psi\mapsto\Psi^*$, $P$ the set of classes of $L^2$ bounded sequences in the $\mathfrak A_{i,+}$ and $\tau$ the class of $(\tau_i)$. Then

- (a) $\mathfrak A_\omega$ is a unital $C^*$-algebra, $J$ is an antiunitary involution and $J\mathfrak MJ\subset\mathfrak M'$;
- (b) $P$ is a closed convex cone, $\langle\xi,\eta\rangle\ge0$ for $\xi,\eta\in P$, and $xJxJP\subset P$ for $x\in\mathfrak A_\omega$;
- (c) each $\Theta=J\Theta$ is $\Theta_+-\Theta_-$ with $\Theta_\pm\in P$ and $\Theta_+\perp\Theta_-$, and $P$ spans $\mathcal K$;
- (d) if $\xi,\eta\in P$ and $\langle\xi,\eta\rangle=0$, there is a projection $e\in\mathfrak A_\omega$ with $e\xi=\xi$ and $e\eta=0$.

> **⟨2⟩1.** (a) holds.
>
> **Proof.** $\mathfrak A_\omega$ is the image of the $C^*$-algebra of bounded sequences under a star homomorphism, so it is norm closed. For $x\in\mathfrak A_\omega$, $JxJ$ is the class of the right multiplications by $x_i^*$. These commute with left multiplications. So $J\mathfrak A_\omega J\subset\mathfrak A_\omega'=\mathfrak M'$ and the same holds for the strong closure.
>
> **⟨2⟩2.** (b) and (c) hold.
>
> **Proof.** $\operatorname{tr}(\Psi\Phi)\ge0$ for $\Psi,\Phi\ge0$, and $xJxJ$ is the class of $\Psi\mapsto x_i\Psi x_i^*$. In $L^2(\mathfrak A_i)$ the map $\Theta\mapsto(\operatorname{Re}\Theta)_+$ is a contraction in norm distances, being the projection onto a closed convex cone after a contraction. So it defines a continuous map on $\mathcal K$, and $P$ is its set of fixed points. For (c) represent $\Theta$ by Hermitian $\Theta_i$ and let $\Theta_\pm$ be the classes of $(\Theta_i)_\pm$. Every element of $\mathcal K$ is $\Theta+i\Theta'$ with $J\Theta=\Theta$ and $J\Theta'=\Theta'$.
>
> **⟨2⟩3. QED.** (d) holds.
>
> **Proof.** Represent $\xi,\eta$ by $\xi_i,\eta_i\ge0$ and put $\Theta_i=\xi_i-\eta_i$, $e_i=1_{(0,\infty)}(\Theta_i)\in\mathfrak A_i$. With $\Theta_\pm$ as in (c), $\xi-\Theta_+=\eta-\Theta_-$. So by (b)
> $$
>  \|\xi-\Theta_+\|^2=\langle\xi-\Theta_+,\eta-\Theta_-\rangle=-\langle\xi,\Theta_-\rangle-\langle\Theta_+,\eta\rangle\le0 .
> $$
> Hence $\xi=\Theta_+$ and $\eta=\Theta_-$. The class $e$ of $(e_i)$ satisfies $e\Theta_+=\Theta_+$ and $e\Theta_-=0$.

**⟨1⟩2.** $\tau$ is compact, $0\le\tau\le1$, $\tau P\subset P$, $\tau J=J\tau$ and $\dim\ker(1-\tau)\ge2$.

**Proof.** For $\zeta>0$ at most $W/\zeta$ eigenvalues of $\tau_i$ exceed $\zeta$. So $\tau$ is within $\zeta$ of an operator of rank at most $W/\zeta$. $\tau_i$ maps differences of positive elements to such differences, so it commutes with $\Psi\mapsto\Psi^*$. The other claims pass to classes.

**⟨1⟩3.** There are orthogonal unit vectors $\Omega_A,\Omega_B\in P\cap\ker(1-\tau)$.

> **⟨2⟩1.** The real space $E=\{\Theta\in\ker(1-\tau):J\Theta=\Theta\}$ contains some $\Theta\notin P\cup(-P)$.
>
> **Proof.** By ⟨1⟩2 $\dim_{\mathbb R}E\ge2$, so $E\setminus\{0\}$ is connected. By (b) $P\cap(-P)=\{0\}$. If $E\subset P\cup(-P)$, then $E\setminus\{0\}$ is the union of its disjoint, nonempty, relatively closed parts in $P$ and $-P$, a contradiction.
>
> **⟨2⟩2. QED.** Take $\Theta$ from ⟨2⟩1 and $|\Theta|=\Theta_++\Theta_-$. As $\tau\Theta_-\in P$, $\langle|\Theta|,\tau|\Theta|\rangle-\langle\Theta,\tau\Theta\rangle=4\langle\Theta_+,\tau\Theta_-\rangle\ge0$. So $\langle|\Theta|,\tau|\Theta|\rangle\ge\|\Theta\|^2=\||\Theta|\|^2$, and $\tau|\Theta|=|\Theta|$ since $\tau\le1$. Hence $\tau\Theta_\pm=\Theta_\pm$. Both are nonzero. Normalise.

**⟨1⟩4.** Let $s$ be the projection onto the closure of $\mathfrak M'\Omega_A$. By ⟨2⟩1 it lies in $\mathfrak M$. Put $s'=1-s$ and $Q_s=sJsJ$, $Q_{s'}=s'Js'J$. These are commuting products of projections by (a). Then $s'\Omega_B=\Omega_B$ and $Q_s\tau Q_{s'}=0$.

> **⟨2⟩1.** $s\in\mathfrak M$, $s\Omega_A=\Omega_A$, and $s\le e$ for each projection $e\in\mathfrak M$ with $e\Omega_A=\Omega_A$.
>
> **Proof.** The closed subspace reduces $\mathfrak M'$ and contains $\Omega_A$, so $s\in\mathfrak M''=\mathfrak M$. Such an $e$ commutes with $\mathfrak M'$, so it fixes $\mathfrak M'\Omega_A$ and its closure.
>
> **⟨2⟩2.** If $\eta\in P$ and $\langle\Omega_A,\eta\rangle=0$, then $s\eta=0$.
>
> **Proof.** Take $e$ from (d) for $\xi=\Omega_A$. By ⟨2⟩1 $s\le e$, so $s\eta=se\eta=0$.
>
> **⟨2⟩3.** $Q_{s'}P\subset P$.
>
> **Proof.** By Kaplansky a net of positive contractions of $\mathfrak A_\omega$ tends strongly to $s'$. Products of bounded strongly convergent nets converge. Use (b).
>
> **⟨2⟩4. QED.** ⟨2⟩2 with $\eta=\Omega_B$ gives $s'\Omega_B=\Omega_B$. Let $\Psi\in P$ and $\eta=\tau Q_{s'}\Psi$. By ⟨2⟩3 and ⟨1⟩2 $\eta\in P$, and $\langle\Omega_A,\eta\rangle=\langle\tau\Omega_A,Q_{s'}\Psi\rangle=\langle s'\Omega_A,Js'J\Psi\rangle=0$. So $s\eta=0$ by ⟨2⟩2, and $Q_s\eta=0$. $P$ spans $\mathcal K$ by (c).

**⟨1⟩5. QED.** By Kaplansky there is a net of $a\in\mathfrak A_\omega$, $0\le a\le1$, that tends strongly to $s$. Then $\sqrt a\to s$ and $\sqrt{1-a}\to s'$ strongly, and the same holds after conjugation by $J$. So $Q_{\sqrt a}\to Q_s$ and $Q_{\sqrt{1-a}}\to Q_{s'}$ strongly. These operators are self-adjoint and bounded by $1$, and $\tau$ is compact. Hence $Q_{\sqrt a}\tau Q_{\sqrt{1-a}}\to Q_s\tau Q_{s'}=0$ in norm. As $\tau^{1/2}\Omega_A=\Omega_A$ and $\tau^{1/2}\Omega_B=\Omega_B$, the two expectations in (1) tend to $\langle\Omega_A,s\Omega_A\rangle=1$ and $\langle\Omega_B,s'\Omega_B\rangle=1$. Fix one $a$ with all three errors below $\rho/2$. Lift it to $a_i\in\mathfrak A_i$ with $0\le a_i\le1$ by functional calculus, and lift $\Omega_A,\Omega_B$ to unit vectors in $\mathfrak A_{i,+}$. Norms and expectations are limits along the ultrafilter, so (1) holds for some $i$. This contradicts ⟨1⟩1.

## 3. NR1. The labels and the pressure of the modified system

**Blocks.** A ring of $Nm$ cells, $N\in2^{\mathbb N}$, is divided into $N$ blocks of $m$ cells, numbered cyclically from $0$. The *arc* of a block is its middle $b$ cells. There are $b/2=m/4$ free cells on each side. Let $a\in\operatorname{End}(Y^b)$, $0\le a\le1$, $a_A=a$, $a_B=1-a$. Put an element $x=x^*$ on the arcs of the blocks with even number and its mirror image $\theta x$ on the others. Let $\mathbf Q_s$, $s\in\{A,B\}$, be the product over all blocks for $x=a_s$, and $\mathbf E_t$ that for $x=a_B+e^ta_A$, $t\in\mathbb R$. For $M\in2^{\mathbb N}$ and a cyclic history $s\in\{A,B\}^M$ let
$$
 Z_t(N,M)=\operatorname{Tr}_{K_{1,Nm}}\big(T_{1,Nm}^m\mathbf E_t\big)^M,\qquad
 Z_N(s)=\operatorname{Tr}_{K_{1,Nm}}\prod_{i=1}^M\big(T_{1,Nm}^m\mathbf Q_{s_i}\big).
$$
The height is $h=Mm$. *The modified system is the one with $\mathbf E_t$. At $t=0$ it is the original one. It has the period $m$ in time and $2m$ in space. In general it is not fixed by the quarter turn for $t\ne0$, and no such symmetry of it is used. For the alternating block array the spatial reflection cuts pass through block boundaries and the time cuts through insertion rows. The auxiliary strip estimates also use cuts at arc boundaries.*

**Output NR1.** *(i) For every $a$ the limit $\phi(t)=\phi_a(t)=\lim\frac1{NM}\log Z_t(N,M)$ exists as $N,M\to\infty$ in $2^{\mathbb N}$, in any manner. It is finite and convex in $t\in\mathbb R$, has slopes in $[0,1]$, and $\phi(0)=fm^2$.*

*(ii) Let $\rho\in(0,1)$ and let (1) hold for $a$, $\tau=\lambda_m^{-m}T_{1,m}^m$ and some $\Omega_A,\Omega_B$. There are real $\phi_A,\phi_B$ with*
$$
 fm^2-c\le\phi_A,\phi_B\le fm^2,\qquad c=8\kappa_{m/4}-2\kappa_m+2\log\tfrac1{1-\rho}, \tag{2}
$$
$$
 \max(\phi_A+t,\phi_B)\ \le\ \phi(t)\ \le\ \max(\phi_A+t,\phi_B)+\log(1+\gamma)\qquad(t\in\mathbb R), \tag{3}
$$
$$
 \gamma=e^{c+\kappa_m/2}\sqrt\rho\ \le\ \frac{e^{8\kappa_{m/4}}}{(1-\rho)^2}\sqrt\rho .
$$
*$\mathcal C$, $u$, $F$ and $m$ enter $c$ and $\gamma$ only through $\kappa_{m/4}$, $\kappa_m$ and $\rho$.*

**⟨1⟩1.** *Strips.* Let $h\ge4$ be even. A *word* $x$ of height $h$ over an arc of $k$ cells consists of $h$ transfers with contractions of the arc algebra between them. For each $w$ there is an operator $Y_w(x)$ on $K_{w,h}$ such that

- (a) $\operatorname{Tr}_{K_1}[x^1|\cdots|x^r]=\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}\big(Y_w(x^1)\cdots Y_w(x^r)\big)$ for words of height $h$ on consecutive arcs that fill a ring, and $Y_w(\theta x)=Y_w(x)^*$ if the contractions are self-adjoint;
- (b) for the empty word $Y_w=\widetilde T_{w,h}^{\,k}$, where $\widetilde T_{w,h}\ge0$ has the nonzero spectrum of $T_{w,h}$ with multiplicity;
- (c) $\|Y_w(x)\|\le\lambda_h^{\,b}$ if $k=b$.

*(a) and linearity also define $Y_w$ for insertions that are not contractions.*

> **⟨2⟩1.** (a) holds.
>
> **Proof.** Cut the closed diagram along the vertical lines through the cell boundaries between the arcs. Such a line meets no insertion and no factor $A^{1/2}$, but the $h$ coupons of $B$ on that boundary. In the turned reading each of these is $S(F)=F=F^{1/2}F^{1/2}$. Put the line between the two factors. It crosses $2h$ strands, so a strip gives an operator on $K_{w,h}$. By A52.1 the vector of traces in the original direction is $C^{-1}$ times that in the turned direction. Take the unit row. The adjoint of the operator of a strip belongs to the reflected strip with adjoint coupons, by A52.1 ⟨1⟩1. The reflection exchanges left and right and keeps the time order. For a coupon $x$ it gives $(x^*)^\vee$, which is $\theta x$ if $x=x^*$. $F$, $F^{1/2}$ and $A^{1/2}$ are self-adjoint and equal to their transposes, because $F^\vee=S^2(F)=F$.
>
> **⟨2⟩2.** (b) holds.
>
> **Proof.** Between successive transfers $A^{1/2}A^{1/2}=A$. In the turned reading the $h$ coupons on one cell boundary form a layer $P\ge0$ and those inside one cell a layer $G\ge0$ on the ring of $h$ cells. The strip is $P^{1/2}(GP)^{k-1}GP^{1/2}=(P^{1/2}GP^{1/2})^k$. $P,G$ are the two alternate layers of $F$, and $P^{1/2}GP^{1/2}$ and $G^{1/2}PG^{1/2}$ have the same nonzero spectrum with multiplicity. One of them is $T_{w,h}$.
>
> **⟨2⟩3. QED.** For (c) let $j\in2^{\mathbb N}$. Reflected words need the adjoint contractions, so by (a) $\frac{d_w}{\mathcal D}\operatorname{Tr}(Y_wY_w^*)^j$ is at most a trace on the ring of $2jb=jm$ cells of $h$ transfers with contractions between them. By Hölder this is at most $\operatorname{Tr}T_{1,jm}^h=Z_1(jm,h)=\sum_v\frac{d_v}{\mathcal D}\operatorname{Tr}T_{v,h}^{jm}\le c_h\lambda_h^{jm}$ with $c_h=\sum_v\frac{d_v}{\mathcal D}\dim K_{v,h}$. Take $2j$th roots and let $j\to\infty$.

**⟨1⟩2.** For a history $s$ of length $M$ let $Y_{s,w}$ be the strip over an arc with the insertions $a_{s_1},\dots,a_{s_M}$, one after every $m$ transfers, and $\widehat Y_{s,w}=\widetilde T_{w,h}^{\,b/2}\,Y_{s,w}\,\widetilde T_{w,h}^{\,b/2}$ that over a block. Put $y(s)=\max_w\|\widehat Y_{s,w}\|$. Then for $N\in2^{\mathbb N}$, $N\ge2$,
$$
 Z_N(s)=\sum_w\tfrac{d_w}{\mathcal D}\operatorname{Tr}(\widehat Y_{s,w}\widehat Y_{s,w}^*)^{N/2},\qquad \mathcal DZ_{2N}(s)\le(\mathcal DZ_N(s))^2,\qquad y(s)\le\lambda_h^{\,m}. \tag{4}
$$
*The first two relations hold also for $Z_t(N,M)$ with the block strip $\widehat Y_{t,w}$ for the insertions $a_B+e^ta_A$.*

**Proof.** ⟨1⟩1(a), (b) give the first formula, since the blocks alternate with their mirror images. For $X_w\ge0$, $\sum_wd_w\operatorname{Tr}X_w^2\le\sum_wd_w(\operatorname{Tr}X_w)^2\le(\sum_wd_w\operatorname{Tr}X_w)^2$, as $d_w\ge1$. The last bound is ⟨1⟩1(c) and $\|\widetilde T_{w,h}\|\le\lambda_h$.

**⟨1⟩3.** (i) holds. *Moreover $\phi_s=\lim\frac1{NM}\log Z_N(s^M)\in[-\infty,fm^2]$ exists in the same sense for the constant history $s^M$, $s=A,B$, and*
$$
 \tfrac1N\log\|\mathbf Q_s^{1/2}T_{1,Nm}^m\mathbf Q_s^{1/2}\|\to\phi_s\ (N\to\infty),\qquad \tfrac1M\log y(s^M)\to\phi_s\ (M\to\infty). \tag{5}
$$

> **⟨2⟩1.** The limits exist in $[-\infty,\infty)$, and (5) holds.
>
> **Proof.** Put $\log0=-\infty$ and $U(N,M)=\frac1{NM}\log(\mathcal DZ)$ for $Z=Z_t(N,M)$ or $Z=Z_N(s^M)$. By (4) it does not increase when $N\ge2$ is doubled. $Z=\operatorname{Tr}X^M$ with $X=T^{m/2}\mathbf E_tT^{m/2}\ge0$ or $X=T^{m/2}\mathbf Q_sT^{m/2}\ge0$. So $\mathcal D\operatorname{Tr}X^{2M}\le(\mathcal D\operatorname{Tr}X^M)^2$ as $\mathcal D\ge1$, and $U$ does not increase when $M$ is doubled. A function that is nonincreasing in both variables tends to its infimum, jointly and in both iterated orders. The factor $\mathcal D$ drops out. For fixed $N$ the limit in $M$ is $\frac1N\log\|X\|$, and $\|T^{m/2}\mathbf Q_sT^{m/2}\|=\|\mathbf Q_s^{1/2}T^m\mathbf Q_s^{1/2}\|$. For fixed $M$ the limit in $N$ is $\frac1M\log y(s^M)$ by (4).
>
> **⟨2⟩2.** $\phi(0)=fm^2$, $\phi_s\le fm^2$, and $\phi$ is finite and convex with slopes in $[0,1]$.
>
> **Proof.** $\mathbf E_0=1$, and by ⟨2⟩1 $\phi(0)=\lim\frac mN\Lambda_{Nm}=fm^2$. By (4) $\frac1M\log y(s^M)\le\frac mM\Lambda_{Mm}\to fm^2$. The arcs are disjoint, so $\mathbf E_t=\sum_{k=0}^Ne^{tk}E_k$ with $E_k\ge0$. $\mathbf E_t$ is positive definite, since $a_B+e^ta_A=1+(e^t-1)a\ge\min(1,e^t)$. For a fixed vector $\chi\ne0$, $\log\langle\chi,\mathbf E_t\chi\rangle$ is convex in $t$ with slopes in $[0,N]$. So is $\log\|T^{m/2}\mathbf E_tT^{m/2}\|$, the supremum of these functions over the nonzero $\chi=T^{m/2}\chi'$ with $\|\chi'\|=1$. Divide by $N$ and let $N\to\infty$. A function with these slopes and a finite value at $0$ is finite.
>
> **⟨2⟩3. QED.** Steps ⟨2⟩1 and ⟨2⟩2.

*From here on (1) is assumed as in (ii).*

**⟨1⟩4.** *Both restricted pressures are close to the bulk.* (2) holds.

> **⟨2⟩1.** There is $c_1$, independent of $M$, with $\ \big((1-\rho)\lambda_m^m\big)^M\le c_1\,y(s^M)^{1/2}\,\lambda_{m/4}^{\,h}\,\lambda_h^{\,b/2}$ for $s=A,B$.
>
> **Proof.** Consider one block on a ring of $m$ cells with $a_s$ on its arc after every $m$ transfers. The trace is $\operatorname{Tr}(T_{1,m}^{m/2}a_sT_{1,m}^{m/2})^M$. Its value does not depend on the position of the arc, because translations by cells are unitary and commute with $T_{1,m}$. So by (1) the largest eigenvalue of $T_{1,m}^{m/2}a_sT_{1,m}^{m/2}$ is at least $(1-\rho)\lambda_m^m$, and the trace is at least the left side. By ⟨1⟩1(a) with $r=1$ the trace equals $\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}\widehat Y_{s^M,w}\le\sum_w\frac{d_w}{\mathcal D}\|\widehat Y_{s^M,w}\|_1$. For any matrix $\|X\|_1\le\|X\|^{1/2}\|X\|_{1/2}^{1/2}$. By Hölder with $2=1+0+1$ and ⟨1⟩1(b), (c)
> $$
>  \|\widehat Y_{s^M,w}\|_{1/2}\le\|\widetilde T_{w,h}^{\,b/2}\|_1^2\,\|Y_{s^M,w}\|\le\big(\operatorname{Tr}T_{w,h}^{m/4}\big)^2\lambda_h^{\,b} .
> $$
> By (Turn) $\operatorname{Tr}T_{w,h}^{m/4}=Z_w(h,m/4)=\sum_vC_{wv}Z_v(m/4,h)\le c_2\lambda_{m/4}^{\,h}$ with $c_2=\max_w\sum_v|C_{wv}|\dim K_{v,m/4}$.
>
> **⟨2⟩2. QED.** Take logarithms in ⟨2⟩1, divide by $M$ and let $M\to\infty$. By (5) and $\Lambda_n=fn+\kappa_n/n$, with $\Lambda_h/h\to f$,
> $$
>  fm^2+\kappa_m+\log(1-\rho)\le\tfrac12\phi_s+\big(\tfrac14fm^2+4\kappa_{m/4}\big)+\tfrac14fm^2 .
> $$
> This is the lower bound in (2). The upper bound is ⟨1⟩3.

**⟨1⟩5.** *A change of label is expensive.* For $N\in2^{\mathbb N}$, $N\ge2$, and $X=\mathbf Q_A^{1/2}T_{1,Nm}^m\mathbf Q_B^{1/2}$
$$
 \|X\|=\|X^*\|\le G^N,\qquad G=e^{fm^2}\big(e^{\kappa_m}\rho\big)^{1/2}.
$$

> **⟨2⟩1.** Let $k\in2^{\mathbb N}$ and let $s=(A,B,A,B,\dots)$ have length $M=2k$, so $h=2km$. Then $\operatorname{Tr}(XX^*)^k=Z_N(s)$ and $\mathcal DZ_N(s)\le(\mathcal DZ_2(s))^{N/2}$.
>
> **Proof.** Cyclicity and (4).
>
> **⟨2⟩2.** $Z_2(s)\le\lambda_h^{\,m}\operatorname{Tr}_{K_{1,m}}\big(Q_{a}T_{1,m}^mQ_{1-a}T_{1,m}^m\big)^k$.
>
> **Proof.** $\operatorname{Tr}\widehat Y_{s,w}\widehat Y_{s,w}^*\le\|\widetilde T_{w,h}^{\,b}\|^2\operatorname{Tr}Y_{s,w}Y_{s,w}^*\le\lambda_h^{\,2b}\operatorname{Tr}Y_{s,w}Y_{s,w}^*$. By ⟨1⟩1(a) $\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}Y_{s,w}Y_{s,w}^*$ is the trace on the ring of $m=2b$ cells with $a_{s_i}$ on $L$ and $\theta a_{s_i}$ on $R$ at step $i$. In the half-ring form this pair acts as $Q_{a_{s_i}}$.
>
> **⟨2⟩3. QED.** By (1) $\|Q_a^{1/2}T_{1,m}^mQ_{1-a}^{1/2}\|\le\rho\lambda_m^m$, so the last trace is at most $\dim K_{1,m}\,(\rho\lambda_m^m)^{2k}$. Now $\|X\|^{2k}\le Z_N(s)$. Assume $X\ne0$, since otherwise the claim is trivial. Take $2k$th roots and let $k\to\infty$. As $\frac1{2k}m\Lambda_h\to fm^2$ and $m\Lambda_m=fm^2+\kappa_m$,
> $$
>  \log\|X\|\le\tfrac N2\big(fm^2+fm^2+\kappa_m+\log\rho\big)=N\log G .
> $$

**⟨1⟩6.** *One column.* Let the cyclic history $s$ of length $M$ have $n_{AA}(s)$ and $n_{BB}(s)$ cyclic neighbour pairs $AA$ and $BB$ and $r(s)$ unequal ones. Then $y(s)\le D_0\,e^{\phi_An_{AA}+\phi_Bn_{BB}}\,G^{r(s)}$ with $D_0=d_u^{2m}$, which does not depend on $M$ or $s$.

**Proof.** By (4) $y(s)^N\le\mathcal DZ_N(s)$. By cyclicity $Z_N(s)$ is the trace of $\prod_i\mathbf Q_{s_i}^{1/2}T_{1,Nm}^m\mathbf Q_{s_{i+1}}^{1/2}$. It is at most $\dim K_{1,Nm}\le d_u^{2Nm}$ times the product of the norms. Take $N$th roots and let $N\to\infty$ at fixed $M$. Use (5) for the equal pairs and ⟨1⟩5 for the others.

**⟨1⟩7.** (3) holds.

> **⟨2⟩1.** Lower bound.
>
> **Proof.** The factors at different blocks commute, and $a_B+e^ta_A$ is at least $e^ta_A$ and at least $a_B$. So $\mathbf E_t\ge e^{tN}\mathbf Q_A$ and $\mathbf E_t\ge\mathbf Q_B$. For $0\le X\le X'$, $\operatorname{Tr}X^M\le\operatorname{Tr}X'^M$. Apply this to $T^{m/2}(\cdot)T^{m/2}$.
>
> **⟨2⟩2.** With $n_A(s)$ the number of labels $A$ in $s$, $\ Z_t(N,M)\le c_M\Big(\sum_{s\in\{A,B\}^M}e^{tn_A(s)}\,y(s)\Big)^N$ for $N\ge2$, where $c_M=\sum_w\frac{d_w}{\mathcal D}\dim K_{w,Mm}$ does not depend on $N$.
>
> **Proof.** Expand the factor of every block in every $\mathbf E_t$. A term is a choice of one history for each block. By ⟨1⟩1(a) it is $e^{t\sum n_A}\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}$ of a product of $N$ block strips $\widehat Y_{s,w}$ or $\widehat Y_{s,w}^*$. Such a trace may have any phase. Its modulus is at most $\dim K_{w,Mm}$ times the product of the norms $y$. The sum of the terms is $Z_t(N,M)\ge0$, and is at most the sum of the moduli. The histories of different blocks are summed independently.
>
> **⟨2⟩3.** $\phi(t)\le\log\|\mathbf M_t\|$ with $\mathbf M_t=\begin{pmatrix}e^{t+\phi_A}&e^{t/2}G\\e^{t/2}G&e^{\phi_B}\end{pmatrix}$.
>
> **Proof.** If $s$ is not constant, it has $r(s)/2$ maximal cyclic runs of $A$, each with one label more than it has pairs $AA$. So $n_A=n_{AA}+\frac12r$, also for constant $s$. By ⟨1⟩6 the sum in ⟨2⟩2 is at most $D_0\operatorname{Tr}\mathbf M_t^M$. Divide the logarithm of ⟨2⟩2 by $NM$. Let first $N\to\infty$ at fixed $M$ and then $M\to\infty$. This is allowed by (i).
>
> **⟨2⟩4. QED.** $\mathbf M_t=\Delta\begin{pmatrix}1&g\\g&1\end{pmatrix}\Delta$ with $\Delta=\operatorname{diag}(e^{(t+\phi_A)/2},e^{\phi_B/2})$ and $g=G\,e^{-(\phi_A+\phi_B)/2}$. So $\|\mathbf M_t\|\le\max(e^{t+\phi_A},e^{\phi_B})(1+g)$. By (2) $g\le e^{c}(e^{\kappa_m}\rho)^{1/2}=\gamma$. Finally $c+\frac12\kappa_m=8\kappa_{m/4}-\frac32\kappa_m+2\log\frac1{1-\rho}$ and $\kappa_m\ge0$.

**⟨1⟩8. QED.** Steps ⟨1⟩3, ⟨1⟩4 and ⟨1⟩7.

## 4. NR2. The slope of the pressure

**Output NR2.** *For $W,\bar\kappa<\infty$, $\delta>0$ and $\vartheta\in(0,1)$ there is $\epsilon_2(W,\bar\kappa,\delta,\vartheta)>0$, independent of $\mathcal C,u,F,m$, as follows. Let data (L) and $m\in8\mathbb N$, $m\ge16$, satisfy $\lambda_m^{-m}\operatorname{Tr}T_{1,m}^m\le W$ and $\kappa_{m/4}\le\bar\kappa$. If the second level of $T_{1,m}$ is at most $\epsilon_2$, there are $a\in\operatorname{End}(Y^{m/2})$, $0\le a\le1$, and $t_*\in\mathbb R$ with $|t_*|\le8\bar\kappa+1$ such that*
$$
 \phi_a'(t_*-\delta)\le\vartheta,\qquad\phi_a'(t_*+\delta)\ge1-\vartheta \tag{6}
$$
*for both one-sided derivatives.*

**⟨1⟩1.** Choose $\rho\in(0,\frac14]$ with $e^{8\bar\kappa}(1-\rho)^{-2}\sqrt\rho\le\vartheta\delta$ and put $\epsilon_2=\epsilon_1(W,\rho)$. Then (1) holds for some $a$, and NR1(ii) applies with $\gamma\le\vartheta\delta$ and $c\le8\bar\kappa+1$.

**Proof.** $\tau=\lambda_m^{-m}T_{1,m}^m$ satisfies $0\le\tau\le1$ and preserves $\mathfrak A_+$. An eigenvalue $\mu$ of $T_{1,m}$ at level $\ell$ gives the eigenvalue $e^{-\ell}\ge1-\ell$ of $\tau$. The levels $0$ and the second one give two orthonormal eigenvectors. Apply NR0. Finally $2\log\frac43<1$ and $\kappa_m\ge0$.

**⟨1⟩2. QED.** Put $t_*=\phi_B-\phi_A$. By (2) $|t_*|\le c$. By (3) $\phi(t_*)\le\phi_B+\gamma$, $\phi(t_*+\delta)\ge\phi_B+\delta$ and $\phi(t_*-\delta)\ge\phi_B$. So the mean slope of $\phi$ over $[t_*,t_*+\delta]$ is at least $1-\gamma/\delta$ and that over $[t_*-\delta,t_*]$ at most $\gamma/\delta$. By convexity the one-sided derivatives at $t_*+\delta$ are at least the first and those at $t_*-\delta$ at most the second.

**Output NR2.1 (a closer location, with a further hypothesis).** *In NR1(ii) let $N\in2^{\mathbb N}$, $N\ge4$, $n=Nm$ and $e\ge0$, and assume $\|\mathbf Q_s^{1/2}T_{1,n}^m\mathbf Q_s^{1/2}\|\ge\lambda_n^me^{-e/N}$ for $s=A$ and $s=B$. Then $fm^2-(4\kappa_{n/2}+2e)/N^2\le\phi_A,\phi_B\le fm^2$, so $|\phi_B-\phi_A|\le(4\kappa_{n/2}+2e)/N^2$.*

**⟨1⟩1.** For $r\in2^{\mathbb N}$ let $\ell(r)=\lim_{M}\frac1M\log\sum_w\frac{d_w}{\mathcal D}\operatorname{Tr}(\widehat Y_{s^M,w}\widehat Y_{s^M,w}^*)^r$ along $M\in2^{\mathbb N}$. Then $\ell(r)=\log\|\mathbf Q_s^{1/2}T_{1,2rm}^m\mathbf Q_s^{1/2}\|$ and
$$
 \frac{\ell(2r)-\ell(r)}r\le2\phi_s .
$$

**Proof.** The first claim is (4) with $N=2r$ and ⟨1⟩3 ⟨2⟩1 of NR1. Before the limit the logarithm is convex in real $r\ge1$ by Hölder. So the slopes of $\ell$ between successive points of $2^{\mathbb N}$ do not decrease. By (5) $\ell(r)/r\to2\phi_s$, which is finite by (2). If one slope exceeded $2\phi_s$, all later ones would be at least as large, and the limit of $\ell(r)/r$ would exceed $2\phi_s$.

**⟨1⟩2. QED.** Take $r=N/4\in2^{\mathbb N}$. The hypothesis gives $\ell(N/2)\ge m\Lambda_n-e/N$, and $\mathbf Q_s\le1$ gives $\ell(N/4)\le m\Lambda_{n/2}$. With $m\Lambda_n=fNm^2+\kappa_n/N$ and $m\Lambda_{n/2}=\frac12fNm^2+2\kappa_{n/2}/N$
$$
 2\phi_s\ge\frac4N\Big(\tfrac12fNm^2+\frac{\kappa_n-e-2\kappa_{n/2}}N\Big).
$$
Use $\kappa_n\ge0$, and (2) for the upper bound.

## 5. NR3. A bounded block response excludes a slow second level

For $\delta>0$ and $r\ge0$ define the **block response** at size $m$
$$
 \mathcal R_m(F;\delta,r)=\sup_{a,\;|t|\le r}\big[\phi_a'(t+\delta)-\phi_a'(t-\delta)\big]\in[0,1]
$$
with right derivatives, over all $a\in\operatorname{End}(Y^{m/2})$ with $0\le a\le1$. It is defined by NR1(i). $\varepsilon_n$ is the heat number of [VR3](../vacuum-return/doubling.md#1-the-inequality), $1+\varepsilon_n=\lambda_n^{-n/2}\operatorname{Tr}T_{1,n/2}^n$.

**Output NR3.** *Let data (L) and $m\in8\mathbb N$, $m\ge16$, be given.*

*(i) For $W,\bar\kappa<\infty$, $\delta>0$ and $\eta\in(0,1)$ there is $g=g(W,\bar\kappa,\delta,\eta)>0$, independent of $\mathcal C,u,F,m$, as follows. If $\lambda_m^{-m}\operatorname{Tr}T_{1,m}^m\le W$, $\kappa_{m/4}\le\bar\kappa$ and $\mathcal R_m(F;\delta,8\bar\kappa+1)\le1-\eta$, then the second level of $T_{1,m}$ exceeds $g$.*

*(ii) If $\varepsilon_{m/2}\le E$ and $\varepsilon_m\le E$, the first two hypotheses of (i) hold with $W=1+E$ and $\bar\kappa=\log(1+E)$.*

*(iii) Let (Heat) of [VR4](../vacuum-return/limits.md#1-the-set-of-limits) hold on an orbit $\{\nu2^k:k\ge0\}$, $\nu\ge4$ even, with constant $E$. If for some $\delta,\eta$ the inequality $\mathcal R_m(F;\delta,8\log(1+E)+1)\le1-\eta$ holds at all late $m$ of the orbit, then $\dim\ker D^{(j)}_1=1$ for every closed spectral limit in $\Omega$ and every scale $j\in\mathbb Z$.*

*(iv) $\mathcal R_m(F;\delta,r)\ge\tanh(\delta/2)$ always. So the hypothesis of (i) requires $\eta\le1-\tanh(\delta/2)$.*

**⟨1⟩1.** (i) holds with $g=\epsilon_2(W,\bar\kappa,\delta,\eta/3)$.

**Proof.** If the second level is at most $g$, NR2 gives $a$ and $|t_*|\le8\bar\kappa+1$ with (6) for $\vartheta=\eta/3$. So $\mathcal R_m\ge1-\frac23\eta>1-\eta$.

**⟨1⟩2.** (ii) holds.

**Proof.** With $Q_n$ as in VR0, $\lambda_m^{-m}\operatorname{Tr}T_{1,m}^m=\mathcal D^{-1}Q_m(m)\le\mathcal D^{-1}Q_m(m/2)=1+\varepsilon_m$ by VR0(ii), monotonicity and VR3(i). By HF0(iii) on the orbit of $m/4$, $\kappa_{m/4}\le\gamma_{m/4}\le\log(1+\varepsilon_{m/2})$.

**⟨1⟩3.** (iii) holds.

**Proof.** For all sufficiently late $m$ of the orbit, $m\in8\mathbb N$, $m\ge16$ and $m/2,m\in2\{\nu2^k\}$. By (i) and (ii) the second level of $T_{1,m}$ exceeds one $g>0$ at these $m$. By VR4 ⟨1⟩2 ⟨2⟩2 the levels converge along subsequences with multiplicity, and by VR4 ⟨1⟩2 ⟨2⟩QED the limit list is the one of the given $\omega$ and $j$. It contains one level $0$ and no other level below $g$.

**⟨1⟩4.** (iv) holds.

**Proof.** For $a=\frac12$, $\mathbf E_t$ is the scalar $(\frac{1+e^t}2)^N$, so $\phi_a(t)=fm^2+\log\frac{1+e^t}2$. Take $t=0$. With $\sigma(\delta)=(1+e^{-\delta})^{-1}$, $\phi_a'(\delta)-\phi_a'(-\delta)=2\sigma(\delta)-1=\tanh(\delta/2)$.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

**Output NR3.1 (the hypotheses are consistent).** *For every nontrivial unitary fusion category $\mathcal C$ the face of VR2(ii) satisfies data (L), $\operatorname{Tr}(T_{1,n}/\lambda_n)^n=1$ and $\kappa_n=0$ for even $n\ge4$, $\varepsilon_n=0$ for $n\in4\mathbb N$, $n\ge8$, and $\mathcal R_m(F;\delta,r)=\tanh(\delta/2)$ for all $m\in8\mathbb N$, $m\ge16$, $\delta>0$, $r\ge0$. The heat and finite-size hypotheses of NR3(i)–(iii) hold with $W=1$ and $\bar\kappa=E=0$. For $\delta>0$ and $\eta\in(0,1)$, the response inequalities of NR3(i) and (iii) hold exactly when $\eta\le1-\tanh(\delta/2)$. The closed record is constant, with zero generators and charged ground states.*

*This output and its proof are an addition by the referee gpt-6.2-sol, edited by the author.*

**⟨1⟩1.** $T_{1,n}$ is the projection of $K_{1,n}$ onto the line of the all-unit word, on which every strand is in the summand $1$ of $u=1\oplus w$. Moreover $\lambda_n=1$, $f=\kappa_n=0$ and $\varepsilon_n=0$.

**Proof.** VR2(ii) and its proof give the projection and $\operatorname{Tr}T_{p,n}^k=v^0_p$, with $v^0_1=1$. So $\Lambda_n=0$, and $1+\varepsilon_n=\operatorname{Tr}T_{1,n/2}^n=1$.

**⟨1⟩2.** For $0\le a\le1$ there is $p\in[0,1]$ with $\phi_a(t)=\log(1-p+pe^t)$.

**Proof.** Let $\iota:1\to Y^b$ be the isometry onto the all-unit word of an arc, and $\iota^*a\iota=p$. By A1 (T) $\theta a$ has the same compression. The arcs are disjoint, so the expectation of $\mathbf E_t$ in the unit all-unit vector of the ring is $(1-p+pe^t)^N$. By ⟨1⟩1 $Z_t(N,M)=(1-p+pe^t)^{NM}$.

**⟨1⟩3. QED.** For $p\in\{0,1\}$ the slope is constant. For $0<p<1$ put $x=t+\log\frac p{1-p}$. Then $\phi_a'(t+\delta)-\phi_a'(t-\delta)=\frac{\sinh\delta}{\cosh x+\cosh\delta}\le\frac{\sinh\delta}{1+\cosh\delta}=\tanh(\delta/2)$. NR3(iv) gives the converse inequality. By ⟨1⟩1 the heat and finite-size bounds hold with $W=1$ and $\bar\kappa=E=0$. The exact response gives the stated range of $\eta$. The closed record is that of VR2(ii).
