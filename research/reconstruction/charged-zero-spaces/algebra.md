# What does a second zero-energy vector of a positive transfer look like?

*23 December 2026. PR168, first part (PR168.0–PR168.5), by Claude Opus 5.6. [Guide and scope](README.md) · [Second part](circles.md)*

**Question.** Take a transfer on all punctures of an arbitrary unitary fusion category that is positive when the ring is cut into two halves. What can a charged vector near the top of its spectrum look like? No size, turn, heat bound, rotation or gap is assumed.

**Answer.** Cut the ring into halves $W,W'$. A vector in puncture $p$ is then a morphism $\xi:Fp\otimes W\to W$, and the transfer is a completely positive map on such morphisms with the charge as a spectator. If the unit top is simple, a charged vector close to the top agrees with the vacuum on every neutral word of the half (PR168.2). All vectors near the top together form a C\*-algebra object of $Z(\mathcal C)$, with one tolerance for all transfers (PR168.4, PR168.5). It need not be commutative.

## 1. The class (P)

**Category.** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_{i}d_i^2>1$, strict, with the conventions (S), (T) and (P) of [A1 §1](../../annulus-lattice.md#1-setting). (P) there is the pair of trace identities. It is quoted as **A1(P)** and is not the class below. $\mathcal Z=Z(\mathcal C)$ has the forgetful functor $F$ and unitary half-braidings $e^z_B:Fz\otimes B\to B\otimes Fz$. The label $p$ runs over the simple objects of $\mathcal Z$, with $d_p=d_{Fp}$. $\operatorname{Tr}_X$ is the categorical trace on $\operatorname{End}(X)$, $\|x\|_2^2=\operatorname{Tr}(x^*x)$ is the Hilbert norm on morphisms and $\|x\|$ the operator norm. No fibre functor, braiding on $\mathcal C$, integrality or freedom from multiplicity is used.

**Definition (P).** Let $W$ be an object of $\mathcal C$. A *transfer of class (P) on $W$* is a linear map $\Phi$ on each space $\operatorname{Hom}(Fz\otimes W,Fz'\otimes W)$, $z,z'\in\mathcal Z$, such that

- (P1) $\Phi$ maps positive elements of $\operatorname{End}(Fz\otimes W)$ to positive elements, for every $z$;
- (P2) $\Phi(1_{Fy}\otimes x)=1_{Fy}\otimes\Phi(x)$ for every $y\in\mathcal Z$;
- (P3) $\Phi\big((Fh\otimes1_W)\,x\,(Fk\otimes1_W)\big)=(Fh\otimes1_W)\,\Phi(x)\,(Fk\otimes1_W)$ for all arrows $h,k$ of $\mathcal Z$;
- (P4) the restriction $T_p$ of $\Phi$ to $H_p:=\operatorname{Hom}(Fp\otimes W,W)$ is a positive operator on this Hilbert space, for every simple $p$, and not all $T_p$ vanish.

Put $\lambda=\max_p\|T_p\|>0$. By (P3) with $z\otimes\mathbb C^k$, $\Phi$ is completely positive on $\operatorname{End}(Fz\otimes W)$ and commutes with the adjoint.

**(P5)** *Bending the target and resolving $\bar z'z$ is a unitary $\operatorname{Hom}(FzW,Fz'W)\cong\bigoplus_p\operatorname{Hom}_{\mathcal Z}(p,\bar z'z)\otimes H_p$ that takes $\Phi$ to $\bigoplus_p1\otimes T_p$. The first factor has the inner product $v^*v'=\langle v,v'\rangle1_p$. So $0\le\Phi\le\lambda$ as an operator on these Hilbert spaces.*

**Proof.** Send $x$ to $\tilde x=(\mathrm{ev}_{z'}\otimes1_W)(1_{F\bar z'}\otimes x)\in\operatorname{Hom}(F(\bar z'z)W,W)$. By A1(P) and cyclicity $\operatorname{Tr}(\tilde x^*\tilde y)=\operatorname{Tr}(x^*y)$, and the zigzag inverts the map. Precompose with isometries $v:p\to\bar z'z$ with $\sum vv^*=1$, an orthonormal basis of each first factor. This is a second unitary. Both operations commute with $\Phi$ by (P2) and (P3), as $\mathrm{ev}_{z'}$ and $v$ are arrows of $\mathcal Z$. $\square$

**Closure under elimination.** If $V:W_0\to W$ is an isometry, then $x\mapsto V^*\Phi(VxV^*)V$, with $1_{Fz}$ understood, satisfies (P1)–(P3) on $W_0$, and its restriction to $H_p(W_0)$ is the compression of $T_p$ by an isometry. So it is of class (P) **if it is not zero**. $W$ may carry any amount of memory, and no bound below depends on $W$.

## 2. Local rules are of class (P)

**One bend.** For $f\in\operatorname{Hom}(Fz,XV)$ let $g_f=(\mathrm{ev}_X\otimes1_V)(1_{\bar X}\otimes f)$. The bend of [A1](../../annulus-lattice.md#2-results) is
$$
 L_Xf=(g_fe^z_{\bar X}\otimes1_X)(1_{Fz}\otimes R_X)\in\operatorname{Hom}(Fz,VX).
$$
It is unitary, $L_{X'}L_X=L_{XX'}$, and $L_X$ on $\operatorname{Hom}(Fz,X)$ is right multiplication by $\theta_z^{-1}$ (A1 items 1, 3 and 4). A1 item 2 is stated for endomorphisms. The following form is used for rectangular maps, for single strands and on every ring.

**Output PR168.0.** *(i) $L_{X'}\big((B\otimes C)f\big)=(C\otimes B)L_Xf$ for $B:X\to X'$, $C:V\to V'$, $f\in\operatorname{Hom}(Fz,XV)$ and every $z\in\mathcal Z$.*

*(ii) Let $u$ be symmetrically self-dual, $N\ge2$ and $1\le k<N$. For $x\in\operatorname{End}(u^k)$ and $i\in\mathbb Z$ put $x_i=L_u^{1-i}(x\otimes1)L_u^{i-1}$ on $\operatorname{Hom}(Fz,u^N)$. Then $x_i$ depends on $i$ modulo $N$ only, $x_i$ is the action of $x$ on the strands $i,\dots,i+k-1$ if $1\le i\le N-k+1$, and $L_u^j\,x_{i+j}\,L_u^{-j}=x_i$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $g_{(B\otimes C)f}=C\,g_f\,(B^\vee\otimes1_{Fz})$.
>
> **Proof.** $\mathrm{ev}_{X'}(1\otimes B)=\mathrm{ev}_X(B^\vee\otimes1)$ is the first equation of (T) in A1. $C$ is pulled out by interchange.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Naturality of $e^z$ gives $(B^\vee\otimes1_{Fz})e^z_{\bar X'}=e^z_{\bar X}(1_{Fz}\otimes B^\vee)$. The second equation of (T) is $(B^\vee\otimes1_{X'})R_{X'}=(1_{\bar X}\otimes B)R_X$. So $B$ arrives on the last output.

**⟨1⟩2.** (ii) holds.

**Proof.** For $1\le i\le N-k+1$, $L_u^{i-1}=L_{u^{i-1}}$ by A1 item 3, and (i) with $X=X'=u^{i-1}$, $B=1$ and $C=x\otimes1$ gives $L_u^{i-1}(1_{u^{i-1}}\otimes x\otimes1)=(x\otimes1)L_u^{i-1}$. This is the second claim. $L_u^N$ is right multiplication by $\theta_z^{-1}$. It commutes with $x\otimes1$, and with $L_u$ by A1 item 2, which gives the period. The last claim is the definition.

**⟨1⟩3. QED.**

**Proof.** Steps ⟨1⟩1–2.

**Rule (R).** $u$ is symmetrically self-dual with cup $R:1\to uu$ used for both orientations, $R^*R=d_u$, and $uu$ contains $1$ and generates $\mathcal C$. $S$ is the quarter turn of [A24.1](../../turned-strip.md#1-the-cut) on $\operatorname{End}(uu)$, and
$$
 G\in\operatorname{End}(uu),\qquad G\ge0,\qquad S(G)=G .
$$
For even $n\ge2$ and $z\in\mathcal Z$, $T_{z,n}=\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$ acts on $K_{z,n}=\operatorname{Hom}(Fz,u^{2n})$. $\mathsf A$ is the product of the translates of $G$ on the pairs $(2j-1,2j)$ and $\mathsf B$ on the pairs $(2j,2j+1)$, with $(2n,1)$ across the seam, as in [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). So $\mathsf A=\prod G_i$ over odd $i$ and $\mathsf B=\prod G_i$ over even $i$ modulo $2n$, in the notation of PR168.0(ii). A *cell* is a pair $(2j-1,2j)$. The rotation by one cell is $U=L_{uu}=L_u^2$. By PR168.0(ii) it commutes with $\mathsf A$, $\mathsf B$ and $T_{z,n}$ for every even $n\ge2$ and every $z$. $T_n=\bigoplus_pT_{p,n}$ and $\lambda_n=\|T_n\|$.

All quarter turns of $G$ in either direction are $G$. The half turn is the transpose, $S^2(X)=X^\vee$ ([PR20.1 step 4](../cut-bonds.md)). It is a star-preserving anti-automorphism, so $G^\vee=G$ and $(G^{1/2})^\vee=G^{1/2}$.

**Halves.** $W=u^n$ is the word of the first $n$ strands and $W'=u^n$ that of the last $n$. $R_W:1\to WW$ is the nested cup. Put
$$
 K_{z,n}\ni f\longmapsto\hat f=(1_W\otimes R_W^*)(f\otimes1_W)\in\operatorname{Hom}(Fz\otimes W,W).
$$

**Output PR168.1.** *Let (R) hold, $n\ge2$ be even and $T_n\ne0$. There is a transfer of class (P) on $W=u^n$ with $\widehat{T_{p,n}f}=T_p\hat f$ for every $p$, so with $\lambda=\lambda_n$. The map $f\mapsto\hat f$ is unitary.*

**⟨1⟩1.** The hat is unitary. A morphism $g\in\operatorname{End}(W)$ on the first half acts by $x\mapsto gx$. A morphism $g$ on the second half acts by $x\mapsto x(1_{Fz}\otimes g^\vee)$.

**Proof.** Unitarity is the second identity of A1(P) and a zigzag. The last claim is $R_W^*(g\otimes1_W)=R_W^*(1_W\otimes g^\vee)$, which is (T).

**⟨1⟩2.** Let $a^2$ and $b$ in $\operatorname{End}(W)$ be the products of $G$ over the pairs of $\mathsf A$ and of $\mathsf B$ that lie inside $W$, with $a\ge0$. Then $\mathsf A^{1/2}$ acts by $x\mapsto a\,x\,(1\otimes a)$. The gates of $\mathsf B$ inside the halves act by $x\mapsto b\,x\,(1\otimes b)$.

**Proof.** The transpose on $W$ takes a gate on $(i,i+1)$ to the transposed gate on $(n-i,n-i+1)$. Since $n$ is even this preserves the parity of $i$, and $G^\vee=G$. So $a^\vee=a$ and $b^\vee=b$. Use ⟨1⟩1.

**⟨1⟩3.** Write $G=S(G)=\sum_kb_kb_k^*$ with $b_k:c_k\to uu$ and $c_k$ simple. The gate of $\mathsf B$ on $(n,n+1)$ acts by
$$
 x\longmapsto\sum_k(1\otimes w_k^*)(x\otimes1_{c_k})(1\otimes w_k),\qquad w_k=(1_u\otimes b_k^*)(R\otimes1_u):u\to uc_k,
$$
with $w_k$ on the last strand of $W$.

**Proof.** In the picture of $\hat f$ strand $n+1$ is bent to the last input strand of $x$. The gate joins the last output and the last input of $x$ on its one side to the new last output and new last input on its other side. Read from the first pair to the second it is a quarter turn of $G$, so it is $G=\sum b_kb_k^*$. The channel $c_k$ then runs to the right of $x$, and $w_k^*=(R^*\otimes1_u)(1_u\otimes b_k)$ and $w_k$ are its two end vertices.

**⟨1⟩4.** The gate of $\mathsf B$ on $(2n,1)$ acts by
$$
 x\longmapsto\sum_l(w_l'^*\otimes1)(1_{c_l}\otimes x)(e^z_{c_l}\otimes1_W)(1_{Fz}\otimes w'_l\otimes1),\qquad w'_l=(b_l^*\otimes1_u)(1_u\otimes R):u\to c_lu,
$$
with $w'_l$ on the first strand of $W$.

> **⟨2⟩1.** There are $\beta_l:u\to\bar c_lu$ and $\alpha_l:u\bar c_l\to u$ with $G=\sum_l(\alpha_l\otimes1_u)(1_u\otimes\beta_l)$ and
> $$
>  (\mathrm{ev}\otimes1_u)(1_{c_l}\otimes\beta_l)=w_l'^*,\qquad R^*(\alpha_l\otimes1_u)=R^*(1_u\otimes\mathrm{ev}_{c_l}\otimes1_u)(1_{u\bar c_l}\otimes w'_l),
> $$
> where the first $\mathrm{ev}$ is $c_l\bar c_l\to1$.
>
> **Proof.** The two equations define $\beta_l$ and $\alpha_l$ by zigzags. In $\sum_l(\alpha_l\otimes1)(1\otimes\beta_l)$ the line $\bar c_l$ straightens, and what remains is a quarter turn of $\sum_lb_lb_l^*=G$, which is $G$.
>
> **⟨2⟩2.** The seam gate sends $f\in\operatorname{Hom}(Fz,u^{2n})$ to $\sum_l(1\otimes\alpha_l)L_{\bar c_l}\big((\beta_l\otimes1)f\big)$, where $L$ is the bend of [A1](../../annulus-lattice.md#2-results) and $\alpha_l$ acts on strand $2n$ and the line $\bar c_l$.
>
> **Proof.** The gate is $L_u^{-1}(1\otimes G)L_u$, with $G$ on the last two strands $2n,1$. By A1 item 3 and PR168.0(i), $(1\otimes\beta_l)L_uf=L_{\bar c_lu}\big((\beta_l\otimes1)f\big)=L_uL_{\bar c_l}\big((\beta_l\otimes1)f\big)$. The map $\alpha_l$ acts to the left of the last $u$. By PR168.0(i) with $X=X'=u$, $L_u^{-1}(1\otimes\alpha_l\otimes1_u)L_u$ is $\alpha_l$ on strand $2n$ and the line $\bar c_l$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** By definition $L_{\bar c}h=\big((\mathrm{ev}\otimes1)(1_c\otimes h)e^z_c\otimes1_{\bar c}\big)(1_{Fz}\otimes R_{\bar c})$ with $R_{\bar c}:1\to c\bar c$. For $h=(\beta_l\otimes1)f$ the first equation of ⟨2⟩1 turns the bracket into $(w_l'^*\otimes1)(1_{c_l}\otimes f)e^z_{c_l}$. In the hat strand $2n$ is bent to the first input strand of $W$. The second equation of ⟨2⟩1 and the zigzag of $R_{\bar c}$ with $\mathrm{ev}_c$ place $w'_l$ on that strand, and its line $c_l$ passes $Fz$ by $e^z_{c_l}$.

**⟨1⟩5.** Let $V^z_{kl}:FzW\to c_l\,Fz\,W\,c_k$ apply $w_k$ to the last and $w'_l$ to the first strand of $W$, followed by $e^z_{c_l}$. Put $K^z_{kl}=(1_{c_l}\otimes ab\otimes1_{c_k})V^z_{kl}\,a$, with $ab$ and $a$ on $W$. The maps
$$
 \Phi(x)=\sum_{k,l}(K^{z'}_{kl})^*(1_{c_l}\otimes x\otimes1_{c_k})K^z_{kl}\qquad(x\in\operatorname{Hom}(FzW,Fz'W))
$$
satisfy (P1)–(P3).

**Proof.** (P1): for $z'=z$ and $x=y^*y$ each summand has the form $X^*X$. (P2): $e^{yz}_c=(e^y_c\otimes1)(1\otimes e^z_c)$, so in the summand of $1_{Fy}\otimes x$ the crossing $e^y_c$ and its adjoint cancel. (P3): $e^{z'}_c(Fh\otimes1_c)=(1_c\otimes Fh)e^z_c$ for $h:z\to z'$ in $\mathcal Z$, and $Fh$ commutes with maps on $W$.

**⟨1⟩6. QED.**

**Proof.** For $z'=1$ the crossing in $K^{1}_{kl}$ is trivial. $\mathsf B$ is the product of its commuting gates, so ⟨1⟩2–4 give $\widehat{T_{z,n}f}=\Phi(\hat f)$, first $a\cdot a$, then $b\cdot b$, then the two cut gates, then $a\cdot a$. For $z=p$ this is (P4), since $T_{p,n}\ge0$ and $T_n\ne0$.

[PR159.4 ⟨1⟩1](../moving-witness/simplicity.md#1-the-top-at-one-size) has the same form of the transfer, for $G>0$ and with the charge on the other side. The simple joint top at each size for $G>0$, and the failure of uniformity, are PR159.4 and PR159.5 and are not repeated here.

## 3. Theorem A: separation at one size

For $\xi\in H_p$ put $|\xi^*|=(\xi\xi^*)^{1/2}\in\operatorname{End}(W)=H_1$, a vector of the **unit** puncture with $\||\xi^*|\|_2=\|\xi\|_2$. On words $x\in\operatorname{End}(W)$ let $\omega_\xi(x)=\operatorname{Tr}(\xi^*x\,\xi)$.

**Output PR168.2.** *Let $\Phi$ be of class (P) on $W$, $\xi\in H_p$ a unit vector and $k\ge1$ an integer.*

*(i) $2\lambda^{-k}\langle\xi,T_p^k\xi\rangle\le1+\lambda^{-k}\langle|\xi^*|,T_1^k|\xi^*|\rangle$. So $\|T_1\|=\lambda$, and $T_1$ has a unit top vector $\rho\ge0$.*

*(ii) Let $\lambda$ be a simple eigenvalue of $T_1$, and $\lambda_2<\lambda$ the next one, or $0$ if there is none. With $s=\operatorname{Tr}_W(\rho|\xi^*|)\in[0,1]$*
$$
 1-s^2\ \le\ 2\,\frac{1-\lambda^{-1}\langle\xi,T_p\xi\rangle}{1-\lambda_2/\lambda} .                                        \tag{1}
$$
*(iii) In (ii), $|\omega_\xi(x)-\omega_\rho(x)|\le2\sqrt{1-s^2}\,\|x\|$ for $x\in\operatorname{End}(W)$. So if $\xi$ is a top vector of $T_p$ and some $x$ with $\|x\|\le1$ has $|\omega_\xi(x)-\omega_\rho(x)|\ge\delta$, then*
$$
 1-\|T_p\|/\lambda\ \ge\ \tfrac{\delta^2}8\,(1-\lambda_2/\lambda) .                                                         \tag{2}
$$
*For a rule (R) this holds with words $x$ on any half ring of $n/2$ consecutive cells.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Let $\xi=|\xi^*|v$ with the partial isometry $v:FpW\to W$, and $|\xi|=(\xi^*\xi)^{1/2}$. In $\operatorname{End}(F(1\oplus p)\otimes W)=\operatorname{End}(W\oplus FpW)$ the elements $M_\pm=\begin{pmatrix}|\xi^*|&\pm\xi\\ \pm\xi^*&|\xi|\end{pmatrix}$ are positive.
>
> **Proof.** $M_\pm=C_\pm^*C_\pm$ for the row $C_\pm=\big(|\xi^*|^{1/2},\ \pm|\xi^*|^{1/2}v\big)$, since $v^*|\xi^*|v=|\xi|$.
>
> **⟨2⟩2.** $\langle|\xi^*|,T_1^k|\xi^*|\rangle+\langle|\xi|,\Phi^k|\xi|\rangle-2\langle\xi,T_p^k\xi\rangle\ge0$.
>
> **Proof.** The left side is $\operatorname{Tr}\big(M_+\Phi^k(M_-)\big)$, as $\Phi$ preserves the corners by (P3). $\Phi^k(M_-)\ge0$ by (P1), and the trace of a product of two positive elements is nonnegative.
>
> **⟨2⟩3. QED.**
>
> **Proof.** $\langle|\xi|,\Phi^k|\xi|\rangle\le\lambda^k$ by (P5). This gives the inequality. For $k=1$ and a unit top vector $\xi$ of a puncture with $\|T_p\|=\lambda$ it gives $\langle|\xi^*|,T_1|\xi^*|\rangle\ge\lambda$, so $\rho=|\xi^*|$ is a top vector of $T_1$.

**⟨1⟩2.** (ii) holds.

**Proof.** The component of the unit vector $|\xi^*|$ along $\rho$ is $s$, and $s\in[0,1]$ since both are positive. So $\lambda^{-1}\langle|\xi^*|,T_1|\xi^*|\rangle\le s^2+(1-s^2)\lambda_2/\lambda$. Insert this in (i) with $k=1$ and subtract from $2$.

**⟨1⟩3.** (iii) holds.

**Proof.** $\omega_\xi(x)=\operatorname{Tr}_W(x|\xi^*|^2)$ and $\omega_\rho(x)=\operatorname{Tr}_W(x\rho^2)$. For self-adjoint $h,h'$, $h^2-h'^2=\frac12[(h-h')(h+h')+(h+h')(h-h')]$. So $\||\xi^*|^2-\rho^2\|_1\le\||\xi^*|-\rho\|_2\,\||\xi^*|+\rho\|_2=\sqrt{(2-2s)(2+2s)}$. For (2), $\delta^2/4\le1-s^2$ and (1). For another half ring of a rule apply this to the vectors rotated by some power of $U$. By PR168.0(ii) $U$ commutes with $T_{z,n}$ and carries the words on the given half ring to those on the first half, for every even $n\ge2$. It maps $\rho$ to a multiple of $\rho$ because the unit top is simple.

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩1–3.

**The pair number.** For a transfer of class (P) with a simple unit top and an integer $k\ge1$ put
$$
 \Pi_p(k)=\max\big\{\lambda^{-k}\langle\rho t,\,T_p^k(\rho t)\rangle:\ t\in\operatorname{Hom}(FpW,W),\ \|t\|\le1\big\}.
$$
For a rule it is the vacuum expectation on the unit ring of a coupon on the half ring $W'$ that creates the line $p$, $k$ steps of the transfer, and the reflected coupon that absorbs it.

**Output PR168.3 (the joint gap is the unit gap and a pair test).** *(i) If the unit top is simple and $r=(1-\|T_p\|/\lambda)/(1-\lambda_2/\lambda)$, then*
$$
 (1-2r)\big(\|T_p\|/\lambda\big)^k\le\Pi_p(k)\le\big(\|T_p\|/\lambda\big)^k .
$$
*(ii) Let $\Phi^{(n)}$ be transfers of class (P) for one $\mathcal C$, with $n$ in an unbounded set of positive integers. The following are equivalent.*

- *(a) There is $\Delta>0$ such that for all large $n$ the eigenvalue $\lambda_n$ of $\bigoplus_pT_p^{(n)}$ is simple and in the unit puncture, and every other eigenvalue $\mu$ has $n\log(\lambda_n/\mu)\ge\Delta$. Here and below $\log(\lambda/0)=+\infty$.*
- *(b) (a) holds for $T_1^{(n)}$ alone, and $\limsup_n\max_{p\ne1}\Pi_p^{(n)}(Kn)<1$ for some integer $K\ge1$.*

**⟨1⟩1.** (i) holds.

**Proof.** For $\|t\|\le1$, $\|\rho t\|_2^2=\operatorname{Tr}_W(\rho^2tt^*)\le1$. This gives the upper bound. Let $\xi$ be a unit top vector of $T_p$ and $\xi=|\xi^*|v$. Then $\langle\xi,\rho v\rangle=\operatorname{Tr}_W(\rho vv^*|\xi^*|)=s$, as $vv^*$ is the support of $|\xi^*|$. So $\langle\rho v,T_p^k\rho v\rangle\ge\|T_p\|^ks^2$, and $s^2\ge1-2r$ by (1). If $T_p=0$ both bounds are trivial, as $r\ge1$.

**⟨1⟩2.** (a) implies (b).

**Proof.** $\Pi_p(Kn)\le e^{-K\Delta}$ for $p\ne1$ by (i).

**⟨1⟩3.** (b) implies (a).

**Proof.** Let the unit gap hold with $\Delta$ and suppose (a) fails. There are finitely many $p$, so for one $p\ne1$ and a sequence $n\to\infty$, $x_n=n\log(\lambda_n/\|T_p\|)\to0$. Now $n(1-\|T_p\|/\lambda_n)\le x_n$ and $n(1-\lambda_2/\lambda_n)\ge n(1-e^{-\Delta/n})\ge1-e^{-\Delta}$. So $r\to0$, and (i) gives $\Pi_p(Kn)\ge(1-2r)e^{-Kx_n}\to1$ for every $K$, against (b).

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩1–3.

(ii) is a test. The unit gap is a hypothesis of (b) and is not derived. The marks occupy a half ring, while [PR47.3](../neutral-pair.md) and [PR58.1](../order-gap.md) use smaller windows and assume preparation, stress actions and heat.

## 4. Theorem B: the zero spaces form an algebra in the centre

**Inputs (Z).** Transfers $\Phi^{(i)}$, $i\in\mathbb N$, of class (P) for one $\mathcal C$ on objects $W_i$, with norms $\lambda_i$. Integers $k_i\ge1$ and $N_p\ge0$. For each $i,p$ a projection $\Pi_{p,i}$ on $H_p(W_i)$ of rank $N_p$ that commutes with $T_p^{(i)}$, with
$$
 \big\|(T_p^{(i)}/\lambda_i)^{k_i}-\Pi_{p,i}\big\|\to0\qquad\text{for every }p .                                           \tag{3}
$$
The objects, transfers and exponents may vary with $i$. For large $i$, $\Pi_{p,i}$ is the spectral projection of $T_p^{(i)}$ for $(\mu/\lambda_i)^{k_i}>\frac12$, so it commutes with everything that commutes with $T_p^{(i)}$. For one transfer (Z) holds with $N_p=\dim\ker(\lambda-T_p)$ and $k_i\to\infty$.

**Imports.**

| Import | Statement used |
|---|---|
| [Ando and Haagerup, arXiv:1212.5457](https://arxiv.org/pdf/1212.5457#page=16), Theorem 3.18, p. 16 | The ultraproduct of standard forms $(M_i,H_i,J_i,P_i)$ is a standard form, with cone the classes of sequences in $P_i$ and algebra generated by the bounded sequences |
| The same, Theorem 3.20, p. 16, with Step 1 of the proof of Lemma 3.19, p. 17 | If $\xi\in P$ is cyclic and separating, $J$ is its modular conjugation |
| The same, Lemma 3.26, p. 20 | For a projection $s\in M$ and $q=s\,JsJ$, $(qMq,qH,qJq,qP)$ is a standard form and $sMs\cong qMq$ |
| [Jones and Penneys, arXiv:1611.04620](https://arxiv.org/pdf/1611.04620#page=22), Theorem 3.8, p. 22, Theorem 3.20, p. 27, Definition 3.22, p. 28 | For a rigid C\*-tensor category $\mathcal Z$, a cyclic $\mathcal Z$-module C\*-category with base point $m$ is the category of free right modules $c\otimes A$ of a C\*-algebra object $A$ with $A(c)=\operatorname{Hom}(c\triangleright m,m)$ |
| [Carpi, Gaudio, Giorgetti and Hillier, arXiv:2211.12790](https://arxiv.org/pdf/2211.12790#page=11), Definition 2.14, p. 8, Theorem 3.2, p. 11 | In a C\*-tensor category with simple unit a haploid algebra is rigid if and only if it is equivalent to a Q-system, which can be taken standard |

A *C\*-algebra object* is meant in the sense of Jones and Penneys, that is, its category of free modules is a C\*-category. *Connected* means haploid, $\dim\operatorname{Hom}(1,A)=1$.

**The limit spaces.** Fix a free ultrafilter on $\mathbb N$. $\mathcal H^z$ is the ultraproduct of the Hilbert spaces $\operatorname{End}(Fz\otimes W_i)$ with $\|\cdot\|_2$, $J$ comes from the adjoint, $\mathcal P^z$ from the positive elements, and $\mathcal M^z$ is generated by the bounded sequences acting on the left. By the first import this is a standard form, and bounded sequences acting on the right lie in $(\mathcal M^z)'=J\mathcal M^zJ$. Write $j(x)=JxJ$. All objects $z,y$ are nonzero until ⟨1⟩6. A decomposition $z=z_1\oplus z_2$ gives constant sequences of projections in $\mathcal M^z$, and corners of $\mathcal H^z$ are the ultraproducts of $\operatorname{Hom}(Fz_1W_i,Fz_2W_i)$. In particular $\mathcal H_p$, the ultraproduct of $H_p(W_i)$, is a corner of $\mathcal H^{1\oplus p}$. For $y\in\mathcal Z$ let $\iota_y:\mathcal H^z\to\mathcal H^{yz}$, $\iota_yx=1_{Fy}\otimes x$. Its adjoint is the partial trace over $Fy$ by A1(P), and $\iota_y^*\iota_y=d_y$.

**Output PR168.4.** *Let (Z) hold.*

*(i) $N_1\ge1$, and there is a C\*-algebra object $A$ of $\mathcal Z$ with underlying object $\bigoplus_pN_p\,p$. Its neutral part $\operatorname{Hom}(1,A)$ is a C\*-algebra of dimension $N_1$.*

*(ii) If $N_1=1$, $A$ is connected and equivalent as an algebra to a standard Q-system. Its dimension is $d_A=\sum_pd_pN_p$.*

*(iii) Let $N_1=1$. Let $\mathcal E_z\subset\mathcal H_z$, the ultraproduct of $\operatorname{Hom}(FzW_i,W_i)$, be the range of the limit $\Pi$ of $(\Phi^{(i)}/\lambda_i)^{k_i}$, and $\rho\in\mathcal E_1$ the positive unit vector. For every $\xi\in\mathcal E_z$ there is a bounded element $x_\xi$ of $\mathcal M^{1\oplus z}$, in the corner $z\to1$, with*
$$
 \xi=x_\xi\,\iota_z(\rho),                                                                                                 \tag{4}
$$
*such that $L_\xi:\mathcal H_{y}\to\mathcal H_{zy}$, $L_\xi\eta=x_\xi\,\iota_z(\eta)$, satisfies $L_\xi\Pi=\Pi L_\xi$ for every $y\in\mathcal Z$. The product of $A$ is $\mu(\xi,\zeta)=L_\xi\zeta\in\mathcal E_{zy}$ for $\xi\in\mathcal E_z$, $\zeta\in\mathcal E_y$, under $A(z)=\mathcal E_z$, and $\rho$ is its unit.*

**⟨1⟩1.** On $\mathcal H^z$ the limit $\Pi$ is the projection onto a space $\mathcal E^z$ of dimension $\sum_pN_p\dim\operatorname{Hom}_{\mathcal Z}(p,\bar zz)$. It preserves $\mathcal P^z$, commutes with $J$ and with $\iota_y$, $\iota_y^*$, and satisfies (P3). $N_1\ge1$.

**Proof.** (P5) and (3) give norm convergence to projections of that constant finite rank. The other properties hold for each $\Phi^{(i)}$. By PR168.2(i) $\|T_1^{(i)}\|=\lambda_i$, so (3) forces $\Pi_{1,i}\ne0$ for large $i$.

**⟨1⟩2.** If $\zeta=J\zeta\in\mathcal E^z$ and $\zeta=\zeta_+-\zeta_-$ with $\zeta_\pm\in\mathcal P^z$, $\zeta_+\perp\zeta_-$, then $\zeta_\pm\in\mathcal E^z$. So $\mathcal E^z$ is spanned by $\mathcal E^z_+=\mathcal E^z\cap\mathcal P^z$.

**Proof.** The decomposition exists in a self-dual cone. $\langle\zeta_+,\Pi\zeta_-\rangle\ge0$ gives $\|\zeta\|^2=\langle\zeta,\Pi\zeta\rangle\le\langle\zeta_+,\Pi\zeta_+\rangle+\langle\zeta_-,\Pi\zeta_-\rangle\le\|\zeta_+\|^2+\|\zeta_-\|^2=\|\zeta\|^2$. Equality forces $\Pi\zeta_\pm=\zeta_\pm$. $\mathcal E^z$ is invariant under $J$.

**⟨1⟩3.** There is $\rho\in\mathcal E^1_+$, $\|\rho\|=1$, such that for every $z$ and $\zeta\in\mathcal E^z_+$ some $C$ has $C\rho^z-\zeta\in\mathcal P^z$. Here $\rho^z=\iota_z\rho\in\mathcal E^z_+$.

> **⟨2⟩1.** It holds for $z=1$ with $\rho$ a unit vector in the relative interior of the finite-dimensional cone $\mathcal E^1_+$.
>
> **Proof.** By ⟨1⟩2 the cone spans the $J$-fixed part of $\mathcal E^1$. For $\zeta$ in the cone, $\rho-\epsilon\zeta$ is in the cone for small $\epsilon>0$.
>
> **⟨2⟩2.** At finite size $\zeta\le d_z\,1_{Fz}\otimes\operatorname{ptr}_{Fz}(\zeta)$ for $0\le\zeta\in\operatorname{End}(FzW)$, with $\operatorname{ptr}_{Fz}$ the partial trace over $Fz$.
>
> **Proof.** Write $\zeta=y^*y$ and $y'=(1_{F\bar z}\otimes y)(R_{Fz}\otimes1_W)$, so $y'^*y'=\operatorname{ptr}_{Fz}(\zeta)$. The zigzag gives $y=(\bar R_{Fz}^*\otimes1)(1_{Fz}\otimes y')$. So $y^*y=(1\otimes y'^*)(\bar R\bar R^*\otimes1)(1\otimes y')$, and $\bar R\bar R^*\le\|\bar R\|^2=d_z$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** In the limit ⟨2⟩2 reads $d_z\iota_z\iota_z^*\zeta-\zeta\in\mathcal P^z$ for $\zeta\in\mathcal P^z$. If $\zeta\in\mathcal E^z_+$ then $\iota_z^*\zeta\in\mathcal E^1_+$ by ⟨1⟩1. By ⟨2⟩1 $C\rho-\iota_z^*\zeta\in\mathcal P^1$ for some $C$, and $\iota_z$ preserves the cones.

**⟨1⟩4.** Let $s=s^z\in\mathcal M^z$ be the support projection of $\rho^z$, $q=s\,j(s)$, and $\mathcal N^z=s\mathcal M^zs$ acting on $q\mathcal H^z$. Then $\rho^z\in q\mathcal P^z$ is cyclic and separating for $\mathcal N^z$. Let $\Delta$ be its modular operator. Then $\mathcal E^z\subset q\mathcal H^z$, and $a\mapsto\Delta^{1/4}a\rho^z$ is a bijection from $\{a\in\mathcal N^z:0\le a\le C\}$ onto $\{\zeta\in\mathcal P^z:C\rho^z-\zeta\in\mathcal P^z\}$ for every $C\ge0$.

> **⟨2⟩1.** $(\mathcal N^z,q\mathcal H^z,J,q\mathcal P^z)$ is a standard form, $\rho^z$ is cyclic and separating, $J$ is its modular conjugation, and $q\mathcal P^z\subset\mathcal P^z$.
>
> **Proof.** Lemma 3.26 of Ando and Haagerup. $s\rho^z=\rho^z$ and $J\rho^z=\rho^z$ give $q\rho^z=\rho^z$. $s$ is the projection onto the closure of $(\mathcal M^z)'\rho^z$, so $\rho^z$ is separating for $\mathcal N^z$, and by $J$ also cyclic. Then use Theorem 3.20. The inclusion is $x\,j(x)\mathcal P\subset\mathcal P$.
>
> **⟨2⟩2.** If $\zeta$ and $C\rho^z-\zeta$ lie in $\mathcal P^z$, then $\zeta=q\zeta$.
>
> **Proof.** Put $f=1-s$. Since $f\,j(f)$ preserves the cone and kills $\rho^z$, both $fj(f)\zeta$ and $-fj(f)\zeta$ lie in $\mathcal P^z$, so $fj(f)\zeta=0$. For real $t$ the element $x=s+tf$ gives $x\,j(x)\zeta=q\zeta+t\eta\in\mathcal P^z$ with $\eta=(f\,j(s)+s\,j(f))\zeta$. Its product with $\zeta\in\mathcal P^z$ is $\|q\zeta\|^2+t\|\eta\|^2\ge0$ for all real $t$. So $\eta=0$ and $\zeta=q\zeta$.
>
> **⟨2⟩3.** $\Delta^{1/4}a\rho^z\in\mathcal P^z$ for $0\le a\in\mathcal N^z$, and $\Delta^{1/4}\mathcal N^z\rho^z$ is dense in $q\mathcal H^z$.
>
> **Proof.** Let $\sigma$ be the modular group and $c=c^*\in\mathcal N^z$ analytic for it. With $b=\sigma_{-i/4}(c)$ one has $b^*=\sigma_{i/4}(c)$ and $j(b)\rho^z=Jb\rho^z=\Delta^{1/2}b^*\rho^z$. So $\Delta^{1/4}c^2\rho^z=\sigma_{-i/4}(c)\sigma_{-i/4}(c)\rho^z=b\,\sigma_{-i/2}(b^*)\rho^z=b\,j(b)\rho^z\in\mathcal P^z$. For general $a\ge0$ let $c_k$ be Gaussian averages of $\sigma_t(a^{1/2})$. They are self-adjoint, analytic, bounded and converge strongly to $a^{1/2}$. Since $\|\Delta^{1/4}y\rho^z\|^2=\langle y\rho^z,Jy^*\rho^z\rangle\le\|y\rho^z\|\,\|y^*\rho^z\|$, the vectors $\Delta^{1/4}c_k^2\rho^z$ converge to $\Delta^{1/4}a\rho^z$. For density, $\Delta^{1/4}$ maps the vectors $c\rho^z$ with $c$ analytic onto themselves.
>
> **⟨2⟩4.** The map of ⟨1⟩4 is injective, has image in the stated set, and is onto it.
>
> **Proof.** It is injective because $\Delta^{1/4}$ is injective and $\rho^z$ separating. By ⟨2⟩3 $a$ and $C-a$ go to $\mathcal P^z$, and $\Delta^{1/4}\rho^z=\rho^z$. Let $\zeta$ be in the set. By ⟨2⟩2 $\zeta\in q\mathcal H^z$. For $0\le b\in\mathcal N^z$ the number $\psi(b)=\langle\zeta,\Delta^{1/4}b\rho^z\rangle$ satisfies $0\le\psi(b)\le C\langle\rho^z,b\rho^z\rangle$, by ⟨2⟩3 and self-duality. So there is $a'\in(\mathcal N^z)'$, $0\le a'\le C$, with $\psi(b)=\langle a'\rho^z,b\rho^z\rangle$. Put $a=Ja'J\in\mathcal N^z$. Then $a'\rho^z=Ja\rho^z=\Delta^{1/2}a\rho^z$, and $\psi(b)=\langle\Delta^{1/4}a\rho^z,\Delta^{1/4}b\rho^z\rangle$. By density $\zeta=\Delta^{1/4}a\rho^z$.
>
> **⟨2⟩5. QED.**
>
> **Proof.** $\mathcal E^z\subset q\mathcal H^z$ by ⟨1⟩2, ⟨1⟩3 and ⟨2⟩2. The rest is ⟨2⟩1 and ⟨2⟩4.

**⟨1⟩5.** There is a unital completely positive map $\Psi^z$ on $\mathcal N^z$ with $\Delta^{1/4}\Psi^z(a)\rho^z=\Pi\Delta^{1/4}a\rho^z$. It preserves the faithful state $\varphi^z=\|\rho^z\|^{-2}\langle\rho^z,\cdot\,\rho^z\rangle$. Its range $\mathfrak F^z=\{a:\Delta^{1/4}a\rho^z\in\mathcal E^z\}$ is a unital star subalgebra of dimension $\dim\mathcal E^z$, and $\Psi^z(ab)=a\Psi^z(b)$, $\Psi^z(ba)=\Psi^z(b)a$ for $a\in\mathfrak F^z$.

**Proof.** $\Pi$ preserves $\mathcal P^z$ and fixes $\rho^z=\iota_z\rho$. So it maps the set in ⟨1⟩4 to itself for each $C$, which defines $\Psi^z$ on positive elements, additively and homogeneously, and then by linearity. The matrix amplifications are the cases $z\otimes\mathbb C^k$, where $\rho^{z\otimes\mathbb C^k}=\rho^z\otimes1$. There the Tomita operator sends $(a_{ij})\rho$ to $(a_{ji}^*)\rho$, so $\Delta$ acts on each matrix entry, and so does $\Pi$ by (P3). Invariance is $\langle\rho^z,\Psi(a)\rho^z\rangle=\langle\Pi\rho^z,\Delta^{1/4}a\rho^z\rangle=\langle\rho^z,a\rho^z\rangle$. $\Psi^z$ is idempotent. For $a=\Psi(a)$, Schwarz gives $\Psi(a^*a)\ge a^*a$, with equal values in the faithful state $\varphi^z$, so $\Psi(a^*a)=a^*a$. Hence $a$ lies in the multiplicative domain, which gives the last claim and the algebra property. The dimension follows from ⟨1⟩2–4, since each $\zeta\in\mathcal E^z_+$ is $\Delta^{1/4}a\rho^z$ with $a\in\mathcal N^z$.

**⟨1⟩6.** The objects of $\mathcal Z$ with $\mathfrak F(z,z')$, the corner $z\to z'$ of $\mathfrak F^{z\oplus z'}$, form a C\*-category $\mathcal X$ with finite-dimensional morphism spaces and direct sums. It is a cyclic $\mathcal Z$-module C\*-category with base point $m=1$, where $y\triangleright z=yz$, $y\triangleright a=\alpha_y(a)$ with $\Delta^{1/4}\alpha_y(a)\rho^{yz}=\iota_y\Delta^{1/4}a\rho^z$, and $h\triangleright z$ is the constant sequence $Fh\otimes1$ cut by the supports. The zero object is added with zero morphism spaces.

> **⟨2⟩1.** For $h\in\operatorname{Hom}_{\mathcal Z}(z,z')$ the constant sequence $\underline h=Fh\otimes1$ in $\mathcal M^{z\oplus z'}$ commutes with $s$, and $\underline hs$ lies in $\mathfrak F$ and is fixed by the modular group.
>
> **Proof.** $(Fh\otimes1)(1_{Fz}\otimes\rho_i)=(1_{Fz'}\otimes\rho_i)(Fh\otimes1)$, so $\underline h\rho=j(\underline h^*)\rho$ on $z\oplus z'$. Then $\underline h$ and $\underline h^*$ preserve the closure of $\mathcal M'\rho$, so they commute with $s$. Also $\Delta^{1/2}\underline h\rho=J\underline h^*\rho=j(\underline h^*)\rho=\underline h\rho$, so $\Delta^{it}$ fixes $\underline h\rho$. The vector $\underline h\rho=\underline h\,\iota\rho$ lies in $\mathcal E$ by (P3).
>
> **⟨2⟩2.** $\alpha_y:\mathcal N^z\to\mathcal N^{yz}$ exists, is a unital star homomorphism and maps $\mathfrak F^z$ to $\mathfrak F^{yz}$.
>
> **Proof.** $\iota_y$ preserves cones, takes $\rho^z$ to $\rho^{yz}$ and commutes with $\Pi$. With ⟨1⟩4 on all amplifications this gives a unital completely positive map with $\alpha_y(\mathfrak F^z)\subset\mathfrak F^{yz}$. In the same way $d_y^{-1}\iota_y^*$, which maps $\rho^{yz}$ to $\rho^z$, gives a unital completely positive $\beta_y:\mathcal N^{yz}\to\mathcal N^z$. $\beta_y\alpha_y=\operatorname{id}$, and $\varphi^z\beta_y=\varphi^{yz}$, so $\beta_y$ is faithful. By Schwarz twice $a^*a=\beta_y\alpha_y(a^*a)\ge\beta_y(\alpha_y(a)^*\alpha_y(a))\ge a^*a$. Faithfulness gives $\alpha_y(a^*a)=\alpha_y(a)^*\alpha_y(a)$.
>
> **⟨2⟩3.** $\alpha_{yy'}=\alpha_y\alpha_{y'}$, and $\underline h\,\alpha_y(a)=\alpha_{y'}(a)\,\underline h$ for $h:y\to y'$.
>
> **Proof.** The first holds for $\iota$. For the second pass to $y\oplus y'$, so that $h$ is an endomorphism of $y$. This uses the corners of ⟨2⟩4, whose proof needs only ⟨2⟩1. At finite size $(Fh\otimes1)(1_{Fy}\otimes\eta)=(1_{Fy}\otimes\eta)(Fh\otimes1)$, that is $\underline h\,\iota_y\eta=j(\underline h^*)\iota_y\eta$. Take $\eta=\Delta^{1/4}a\rho^z$. By ⟨2⟩1 the left side is $\Delta^{1/4}\underline h\alpha_y(a)\rho$, and the right side is $\Delta^{1/4}\alpha_y(a)j(\underline h^*)\rho=\Delta^{1/4}\alpha_y(a)\underline h\rho$.
>
> **⟨2⟩4.** Let $z_1$ be a nonzero summand of $z$, $e\in\mathcal M^z$ its constant projection and $E=e\,j(e)$. Then $E\mathcal H^z=\mathcal H^{z_1}$, and $x\mapsto x|_{E\mathcal H^z}$ is an isomorphism $e\mathcal M^ze\cong\mathcal M^{z_1}$. Under it $es^z=s^{z_1}$, the Tomita operator of $\rho^{z_1}$ is the restriction of that of $\rho^z$, and $e\mathfrak F^ze=\mathfrak F^{z_1}$. For a summand of a summand the identifications compose.
>
>> **⟨3⟩1.** The claims on $\mathcal H$ and $\mathcal M$ hold, and $E\rho^z=e\rho^z=\rho^{z_1}$.
>>
>> **Proof.** At each index the two-sided corner is $\operatorname{End}(Fz_1\otimes W_i)$ with the same trace. The bounded sequences in $e(\cdot)e$ are weakly dense in $e\mathcal M^ze$ and act on $E\mathcal H^z$ as the bounded sequences for $z_1$. By Lemma 3.26 of Ando and Haagerup $e\mathcal M^ze\to E\mathcal M^zE$ is an isomorphism, and it is normal. So the image is $\mathcal M^{z_1}$. By the proof of ⟨2⟩1 for $h=e$, $e\rho^z=j(e)\rho^z$.
>>
>> **⟨3⟩2.** $es^z=s^{z_1}$.
>>
>> **Proof.** $s^z$ is the least projection of $\mathcal M^z$ that fixes $\rho^z$, and it commutes with $e$ by ⟨2⟩1. $es^z$ fixes $e\rho^z$. If a projection $p\le e$ fixes $e\rho^z$, then $p+1-e$ fixes $\rho^z$. So $s^z\le p+1-e$ and $es^z\le p$.
>>
>> **⟨3⟩3.** The Tomita operator $S:a\rho^z\mapsto a^*\rho^z$, $a\in\mathcal N^z$, is reduced by $E$, and its restriction is the Tomita operator of $\rho^{z_1}$.
>>
>> **Proof.** $Ea\rho^z=eae\rho^z$ by ⟨3⟩1, and $eae\in\mathcal N^z$ by ⟨3⟩2. So $SEa\rho^z=ea^*e\rho^z=ESa\rho^z$ on the core $\mathcal N^z\rho^z$, and $E$ reduces the closure. The image of the core under $E$ is $e\mathcal N^ze\rho^z=\mathcal N^{z_1}\rho^{z_1}$.
>>
>> **⟨3⟩4. QED.**
>>
>> **Proof.** By ⟨3⟩3 the map $a\mapsto\Delta^{1/4}a\rho$ for $z_1$ is the restriction of the one for $z$ to $e\mathcal N^ze$. By (P3) $E$ commutes with $\Pi$, and the restriction is the projection for $z_1$. So $e\mathfrak F^ze=\mathfrak F^{z_1}$. Corners of corners are corners.
>
> **⟨2⟩5. QED.**
>
> **Proof.** By ⟨2⟩4 the corner $z\to z'$ of $\mathfrak F$ is the same space in every larger direct sum. So composition and adjoints are well defined, and $\operatorname{End}(z)=\mathfrak F^z$ is a finite-dimensional C\*-algebra. The supported constant inclusions of ⟨2⟩1 give direct sums. ⟨2⟩2–3 give the action. Every object is $z\triangleright m$.

**⟨1⟩7.** (i) holds, and the product of $A$ is $x\cdot x'=x\,\alpha_z(x')$ for $x\in\mathfrak F(z,1)$, $x'\in\mathfrak F(y,1)$.

**Proof.** Apply the import of Jones and Penneys to $\mathcal X$. $A(p)=\mathfrak F(p,1)$ has dimension $N_p$ by ⟨1⟩1 and ⟨1⟩5, so $A$ is the object $\bigoplus_pN_pp$ of $\mathcal Z$, and $A(1)=\mathfrak F^1$. The composition $(zy)\triangleright m\to z\triangleright m\to m$ of $z\triangleright x'$ and $x$ is the stated product.

**⟨1⟩8.** (ii) holds.

> **⟨2⟩1.** Let $N_1=1$, so $\mathfrak F^1=\mathbb C$ and $A$ is haploid. For every simple $p$ the pairing $A(\bar p)\times A(p)\to A(1)=\mathbb C$ given by the unit component of the product is perfect, and $N_p=N_{\bar p}$.
>
> **Proof.** For $0\ne x\in\mathfrak F(p,1)$ put $x^\sharp=R_p^*\,\alpha_{\bar p}(x^*)\in\mathfrak F(\bar p,1)$, with $R_p:1\to\bar pp$ in $\mathcal Z$. The unit component of $x^\sharp\cdot x$ is $R_p^*\,\alpha_{\bar p}(x^*x)\,R_p$. At finite size $\iota_p^*\eta=R_p^*(1_{F\bar p}\otimes\eta)R_p$. With ⟨1⟩6 ⟨2⟩1 this makes the unit component equal to $d_p\beta_p(x^*x)$, a positive scalar that is not zero because $\beta_p$ is faithful. So the pairing has no kernel in $A(p)$, for every $p$. Hence $N_p\le N_{\bar p}\le N_p$, and the pairing is perfect.
>
> **⟨2⟩2.** Let $\epsilon:A\to1$ be the projection onto the unit, normalised by $\epsilon\iota=1$ for the unit $\iota$ of $A$. Then $e_A=\epsilon\mu:AA\to1$ has a coevaluation $i_A:1\to AA$ that satisfies both conjugate equations.
>
> **Proof.** Let $e_0:\bar AA\to1$ and $i_0:1\to A\bar A$ be a standard solution. Then $e_A=e_0(f\otimes1_A)$ for one $f:A\to\bar A$. The block of $f$ from $\bar p$ to $\bar p$ is the matrix of the pairing of ⟨2⟩1, so $f$ is invertible. Put $i_A=(1_A\otimes f^{-1})i_0$. Then $(1_A\otimes e_A)(i_A\otimes1_A)=(1_A\otimes e_0)(i_0\otimes1_A)=1_A$, and $(e_A\otimes1_A)(1_A\otimes i_A)=f^{-1}\big[(e_0\otimes1_{\bar A})(1_{\bar A}\otimes i_0)\big]f=1_A$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** ⟨2⟩2 is rigidity in Definition 2.14 of Carpi, Gaudio, Giorgetti and Hillier. Their Theorem 3.2 gives a standard Q-system equivalent to $A$. The underlying object is unchanged up to isomorphism, so its dimension is $\sum_pd_pN_p$.

**⟨1⟩9.** Let $N_1=1$. Then $\mathfrak F^z$ lies in the centraliser of $\varphi^z$ on $\mathcal N^z$.

> **⟨2⟩1.** $\varphi^z$ restricts to a trace on $\mathfrak F^z$.
>
> **Proof.** For $y\in\mathfrak F^z=\operatorname{End}(z\triangleright m)$ let $\kappa(y)=R_z^*\alpha_{\bar z}(y)R_z\in\operatorname{End}(m)=\mathbb C$. As in ⟨1⟩8 ⟨2⟩1 $\kappa(y)=d_z\beta_z(y)$, so $\varphi^z(y)=\varphi^1(\beta_z(y))=\kappa(y)/d_z$. In the category of free right modules $y$ is an endomorphism $\tilde y$ of the object $z\otimes A$ of $\mathcal Z$, and its partial trace over $z$ is $\kappa(y)1_A$. So $\kappa(y)=d_A^{-1}\operatorname{Tr}_{z\otimes A}(\tilde y)$, which is a trace.
>
> **⟨2⟩2. QED.**
>
> **Proof.** For $a\in\mathfrak F^z$, $b\in\mathcal N^z$, ⟨1⟩5 and ⟨2⟩1 give $\varphi(ab)=\varphi(\Psi(ab))=\varphi(a\Psi(b))=\varphi(\Psi(b)a)=\varphi(\Psi(ba))=\varphi(ba)$.

**⟨1⟩10.** (iii) holds.

> **⟨2⟩1.** For $a\in\mathfrak F^z$, $\Delta^{1/4}a\rho^z=a\rho^z$. So every element of $\mathcal E^z$ is $a\rho^z$ with a unique $a\in\mathfrak F^z$.
>
> **Proof.** By ⟨1⟩9 the modular group fixes $a$, so $\Delta^{it}$ fixes $a\rho^z$. Use ⟨1⟩5.
>
> **⟨2⟩2.** For $x\in\mathfrak F^z$, left multiplication by $x$ commutes with $\Pi$ on all of $\mathcal H^z$.
>
> **Proof.** The range of $\Pi$ lies in $q\mathcal H^z$ by ⟨1⟩4, so $\Pi=\Pi q=q\Pi$, and $x=sxs$ commutes with $q$. So it is enough to test on $q\mathcal H^z$, where the vectors $\Delta^{1/4}a\rho^z$, $a\in\mathcal N^z$, are dense. $x$ commutes with $\Delta^{1/4}$ as in ⟨2⟩1. So $\Pi x\Delta^{1/4}a\rho^z=\Delta^{1/4}\Psi(xa)\rho^z=\Delta^{1/4}x\Psi(a)\rho^z=x\,\Pi\Delta^{1/4}a\rho^z$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The corner $z\to1$ of $\mathfrak F^{1\oplus z}$ in ⟨2⟩1 gives (4) with $x_\xi\in\mathfrak F(z,1)$. By ⟨1⟩6 ⟨2⟩4 it is the same operator in $\mathfrak F^{z''}$ for each larger sum $z''$. For $\eta\in\mathcal H_y$ the vector $\iota_z\eta$ lies in the corner $zy\to z$ of $\mathcal H^{z''}$ for $z''=1\oplus z\oplus zy$, and $L_\xi\eta$ is the product of $x_\xi\in\mathfrak F^{z''}$ with it. So $\Pi L_\xi\eta=x_\xi\Pi\iota_z\eta=L_\xi\Pi\eta$ by ⟨2⟩2 for $z''$ and ⟨1⟩1. No condition on the support of $\eta$ is needed. By ⟨2⟩1 the product of ⟨1⟩7 gives $x_\xi\alpha_z(x_\zeta)\rho^{zy}=x_\xi\iota_z(x_\zeta\rho^y)=L_\xi\zeta$.

**⟨1⟩11. QED.**

**Proof.** Steps ⟨1⟩7, ⟨1⟩8 and ⟨1⟩10.

**Scope.** For $\Phi=\operatorname{id}$ on a simple $W$ all of $H_p$ is a zero space. $A$ is then connected, and $\sum_pd_p\dim\operatorname{Hom}(FpW,W)$ is the dimension of the induced object $I(W\bar W)$, so $d_A=\mathcal Dd_W^2$ by [L48 (1)](../../universal-site.md#1-a-fixed-site). If $d_W>1$ this exceeds the bound $\mathcal D$ for connected étale algebras ([import in the second part](circles.md#2-commutativity-from-overlap-on-slightly-more-than-half-a-ring)), so $A$ is not commutative. Class (P) alone therefore cannot give commutativity. [PR71.1](../zero-algebra.md#1-the-algebra-on-an-ordered-extraction) obtains a commutative algebra from preparation, stress actions, heat and a unit gap.

## 5. One tolerance for all transfers

Call $N=(N_p)$ an *algebra vector* if $\bigoplus_pN_pp$ carries a C\*-algebra object. Let $a'_{\mathcal C}$ be the least dimension of a connected Q-system of $\mathcal Z$ that is not equivalent to $1$, or $\infty$ if there is none. If finite, the minimum is attained, since finitely many vectors $N$ have $\sum_pd_pN_p$ below a given bound. Such an algebra contains $1$ and another simple object, so $a'_{\mathcal C}\ge2$. For a transfer of class (P) and $k\ge1$ put
$$
 Q(k)=\sum_pd_p\operatorname{Tr}\big[(T_p/\lambda)^k\big],\qquad q(k)=\operatorname{Tr}\big[(T_1/\lambda)^k\big] .
$$

**Output PR168.5.** *For every unitary fusion category $\mathcal C$ and $M\ge1$ there are $\delta=\delta(\mathcal C,M)\in(0,\frac12)$ and $\eta=\eta(\mathcal C,M)\in(0,\frac1{16})$ with the following properties for **every** transfer of class (P) for $\mathcal C$, on any $W$, and every integer $k\ge1$.*

*(i) Let $\Pi=\bigoplus_p\Pi_p$ be a projection of rank at most $M$ that commutes with $T=\bigoplus_pT_p$ and has $\|(T/\lambda)^k-\Pi\|\le\delta$. Then $(\operatorname{rank}\Pi_p)_p$ is an algebra vector. If $\operatorname{rank}\Pi_1=1$ it is the vector of a connected Q-system.*

*(ii) If $Q(k)\le M$ and $Q(k)-Q(2k)\le\eta$, let $N_p$ count the eigenvalues $\mu$ of $T_p$ with $(\mu/\lambda)^k>\frac12$. Then $N$ is an algebra vector and*
$$
 \Big|Q(k)-\sum_pd_pN_p\Big|\le2\eta,\qquad|q(k)-N_1|\le2\eta .                                                                \tag{5}
$$
*(iii) If in addition $q(k)<\frac32$ and $Q(k)<a'_{\mathcal C}-2\eta$, the eigenvalue $\lambda$ of $T$ is simple and in the unit puncture, and every other eigenvalue $\mu$ has $k\log(\lambda/\mu)\ge\log\frac1{2\eta}$.*

*The constants come from a compactness argument and are not computed.*

**⟨1⟩1.** (i) holds.

**Proof.** If no $\delta$ works for $(\mathcal C,M)$, there are transfers, exponents and projections with errors at most $1/i$ whose rank vectors violate the claim. There are finitely many vectors with entries at most $M$, so on a subsequence the vector is a constant $N$. (Z) holds, and PR168.4(i), (ii) contradict the violation.

**⟨1⟩2.** Let $x_i=(\mu_i/\lambda)^k\in[0,1]$ over all eigenvalues of $T$, with weights $w_i=d_p\ge1$. If $Q(k)-Q(2k)\le\eta$ then $\sum_iw_i\,|x_i-1_{x_i>1/2}|\le2\eta$.

**Proof.** $\sum_iw_ix_i(1-x_i)=Q(k)-Q(2k)$. For $x\le\frac12$, $x\le2x(1-x)$. For $x>\frac12$, $1-x\le2x(1-x)$.

**⟨1⟩3.** (ii) holds with $\eta=\min(\frac12\delta(\mathcal C,2M),\frac1{17})$.

**Proof.** ⟨1⟩2 gives (5). The spectral projection for $x_i>\frac12$ has rank at most $2Q(k)\le2M$ and error at most $2\eta\le\delta(\mathcal C,2M)$. Use (i).

**⟨1⟩4.** (iii) holds.

**Proof.** $N_1\ge1$ by PR168.2(i), and $N_1<\frac32+2\eta<2$. So $N$ is the vector of a connected Q-system of dimension $\sum_pd_pN_p\le Q(k)+2\eta<a'_{\mathcal C}$. Hence $N=e_1$, and every other $x_i$ is at most $2\eta$.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩1, ⟨1⟩3 and ⟨1⟩4.

So the joint sum can be flat only near the dimension of an algebra in the centre, for all sizes, rules and amounts of memory at once. Without PR168.4 the elementary version of (iii) has $2$ in place of $a'_{\mathcal C}$.
