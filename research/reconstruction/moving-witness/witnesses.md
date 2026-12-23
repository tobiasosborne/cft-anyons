# Can the passing member of a compact family move away with the size?

*PR159, first part (PR159.0–PR159.3) · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md) · [Positive rules at one size](simplicity.md)*

**Question.** At each late size some member of a compact family passes the joint vacuum test of PR151 with one aspect and one margin. Does one fixed member pass at all late sizes?

**Answer.** Not for closed traces of trace class, for any nontrivial unitary fusion category (PR159.2(a)). For finite-dimensional data and for nonnegative local rules the implication is false or empty (PR159.2(d)). No unconditional counterexample in those two classes is given, because neither this study nor the cited ones supply a passing member for arbitrary input. The cause is the start of the passing window, which moves with the member. If the tested number at size $2n$ is comparable to that of another member at size $n$, with uniformly summable errors, then passing windows of unbounded length, all with one aspect and one margin, do give one fixed passing member (PR159.3).

## 1. Two classes of closed data

**Category.** $\mathcal C$, $p$, $d_p$, $\mathcal D\ge2$ and the turn matrix $C$ are those of [PR151, closed.md §1](../vacuum-return/closed.md#1-families-of-transfers). Used from its (1): $C_{1p}=d_p/\mathcal D$ and $|C_{pq}|\le d_pd_q/\mathcal D$. $\mathcal N=\{\nu2^k:k\ge0\}$ is one doubling orbit.

**Class (F).** The data (F) of [closed.md §1](../vacuum-return/closed.md#1-families-of-transfers) on $\mathcal N$. $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, $T_n=\bigoplus_pT_{p,n}\ne0$, and $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ satisfies
$$
 \textbf{(Turn)}\qquad Z(n,m)=C\,Z(m,n)\qquad(n,m\in\mathcal N).
$$

**Class (F$_{\rm tr}$).** The same, except that $T_{p,n}$ is a compact positive operator on a Hilbert space of any dimension with $\operatorname{Tr}T_{p,n}^m<\infty$ for every real $m>0$. (Turn) is then only an identity between numbers. No spatial meaning of a turned operator is asserted. PR151 and PR156 are proved in class (F) and are not used for (F$_{\rm tr}$).

**Notation.** $\lambda_n=\|T_n\|$, $\Lambda_n=\log\lambda_n$, $J=\sum_pd_pZ_p$, $Q_n(m)=\lambda_n^{-m}J(n,m)$ for real $m>0$, and
$$
 1+\varepsilon_n=\lambda_n^{-n/2}Z_1(\tfrac n2,n)\quad(n\in2\mathcal N),\qquad
 \pi_n(K)=\frac{Q_n(2Kn)}{Q_n(Kn)^2}\quad(n\in\mathcal N,\ K=2^J,\ J\ge1).
$$
**(Heat)** is $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$. A family has *one heat bound* if this supremum is bounded over its members. If $f=\lim_n\Lambda_n/n$ exists, $\kappa_n=n(\Lambda_n-fn)$. A datum *passes the joint test* if $\liminf_n\pi_n(K)>\frac12$ for some $K=2^J$, $J\ge1$. By (1) below this $\pi_n$ is the one of [VR5(b)](../vacuum-return/limits.md#2-the-joint-test).

**Output PR159.0.** *In both classes: (i) $\lambda_n$ is an eigenvalue of $T_{1,n}$, $1\le Q_n(2Kn)\le Q_n(Kn)<\infty$, and*
$$
 J(n,m)=\mathcal D\,Z_1(m,n)\quad(n,m\in\mathcal N),\qquad 1+\varepsilon_n=\mathcal D^{-1}Q_n(\tfrac n2).\tag{1}
$$
*(ii) If $Q_n(Kn)\le2-\delta$ with $0<\delta<1$, then $Q_n(lKn)\le1+(1-\delta)^l$ for every integer $l\ge1$. (iii) A datum passes the joint test if and only if $\limsup_nQ_n(Kn)<2$ for some $K=2^J$, $J\ge1$. (Heat) is not needed.*

**⟨1⟩1.** (i) holds.

**Proof.** The first row of (Turn) is $Z_1(m,n)=\mathcal D^{-1}\sum_qd_qZ_q(n,m)$, which is (1). By $|C_{pq}|\le d_pd_q/\mathcal D$ also $Z_p(n,m)\le d_pZ_1(n,m)$. Take $m$th roots and let $m\to\infty$ in $\mathcal N$. This gives $\|T_{p,n}\|\le\|T_{1,n}\|$. The top contributes one to $Q_n$, and every normalised eigenvalue is at most one.

**⟨1⟩2.** (ii) holds.

**Proof.** The top in the unit puncture contributes $1$. Any other eigenvalue $\mu$, in puncture $p$, has $x=(\mu/\lambda_n)^{Kn}\le d_px\le1-\delta$. So $x^l\le(1-\delta)^{l-1}x$. Sum with the weights $d_p$.

**⟨1⟩3. QED.**

**Proof.** If $\pi_n(K)\ge\frac12+\delta'$ then $Q_n(Kn)\le1/\pi_n(K)\le(\frac12+\delta')^{-1}<2$, since $Q_n(2Kn)\le Q_n(Kn)$. Conversely let $Q_n(Kn)\le2-\delta$ for late $n$ and let $l$ be a power of two with $(1-\delta)^l\le\frac14$. Then $\pi_n(lK)\ge Q_n(lKn)^{-2}\ge\frac{16}{25}$.

## 2. Seeds and a sum with two area factors

**Definition.** A *seed* in either class is a datum $T^\circ$ with $f=0$ for which there are $0<c_1\le c_2$ and $E_0<\infty$ with
$$
 c_1\le\kappa_n^\circ\le c_2\ (n\in\mathcal N),\qquad \varepsilon_n^\circ\le E_0\ (n\in2\mathcal N),\qquad
 \lim_{J\to\infty}\limsup_{n}Q^\circ_n(2^Jn)=1 .\tag{2}
$$

**Input.** $v^0_p=\dim\operatorname{Hom}(Fp,1)$ satisfies $v^0=Cv^0$, $v^0_1=1$ and $\sum_pd_pv^0_p=\mathcal D$, by [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do). For $0\le s\le t$ put
$$
 T_n(s,t)=e^{-sn}T^\circ_n\ \oplus\ e^{-tn}T^\circ_n\ \oplus\ 1\ \text{ on }\ \textstyle\bigoplus_p\mathbb C^{v^0_p}. \tag{3}
$$

**Output PR159.1.** *(i) Every nontrivial $\mathcal C$ has a seed in (F$_{\rm tr}$) with $(T^\circ_{p,2n})^2=T^\circ_{p,n}$ for all $p,n$. No seed in (F) has this property.*

*(ii) If a datum in (F) satisfies (Heat) and passes the joint test, then $f$ is finite and $e^{-fn}T_n$ is a seed in (F).*

*(iii) (3) is a datum of the class of the seed, with $f=0$, $1+\varepsilon_n\le3+2E_0$ at every $n\in2\mathcal N$ and $\kappa_n=\max(\kappa_n^\circ-sn^2,0)$. If $sn^2<\kappa_n^\circ$, then for $K>0$*
$$
 Q_n(Kn)=\big(1+e^{-(t-s)Kn^2}\big)\,Q^\circ_n(Kn)+\mathcal D\,e^{-K(\kappa_n^\circ-sn^2)} .\tag{4}
$$
*If $s=t$ or $sn^2\ge\kappa^\circ_n$, then $Q_n(m)\ge2$ for all $m>0$ and $\pi_n(K)\le\frac12$ for all $K$.*

*(iv) There are $K_0=2^J$, $J\ge1$, and $n_*\in\mathcal N$, depending only on the seed, such that*
$$
 n\ge n_*,\quad sn^2\le\tfrac12c_1,\quad(t-s)K_0n^2\ge\log16\quad\Longrightarrow\quad Q_n(K_0n)\le\tfrac54 .\tag{5}
$$

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** The seed exists.
>
> **Proof.** [PR153](../rectangular-traces/README.md#the-theorem-on-closed-traces) gives $D_p\ge0$ and $\kappa>0$ with $\mathcal Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}<\infty$ and $\mathcal Z(b)=S\mathcal Z(1/b)$ for all $b>0$, and a joint ground that is simple and in the unit puncture. $S$ and $C$ differ at most by charge conjugation, which is $S^2$ and fixes $\mathcal Z(b)=S^2\mathcal Z(b)$. Put $T^\circ_{p,n}=e^{(\kappa-D_p)/n}$. Then $Z_p(n,m)=\mathcal Z_p(m/n)$, and (Turn) holds. Here $\Lambda_n=\kappa/n$, $f=0$, $\kappa_n^\circ=\kappa$, $1+\varepsilon_n^\circ=e^{-\kappa/2}\mathcal Z_1(2)$ and $Q_n^\circ(2^Jn)=\sum_pd_p\operatorname{Tr}e^{-2^JD_p}\to1$ as $J\to\infty$. None of these depends on $n$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Suppose a seed in (F) has the property. Then $n\log\lambda_n$ is constant, so equal to $\kappa=\kappa_n^\circ\ge c_1>0$, and $D_p=\kappa-n\log T^\circ_{p,n}$ on the range does not depend on $n$. The traces are those of an exact return (E) on $2^{\mathbb Z}$ with this $\kappa$. By [VR1(ii)](../vacuum-return/closed.md#2-exact-returns) its unit space is infinite dimensional, a contradiction.

**⟨1⟩2.** (ii) holds.

**Proof.** By [CF0](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area) $f$ is finite and $0\le\kappa_n\le\frac23\log(1+E)$. By [VR5(e)](../vacuum-return/limits.md#2-the-joint-test) $\kappa_n$ does not tend to zero, so [CF3](../casimir-floor/proof.md#5-cf3-the-floor) gives $\kappa_n>\theta_1>0$ at every $n\in\mathcal N$. The third clause of (2) is VR5 ⟨1⟩2. The factor $e^{-fnm}$ in $Z(n,m)$ is symmetric, so (Turn) persists, and $\varepsilon_n,Q_n,\kappa_n$ do not change.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** (3) is a datum of the same class, and $f$, $\kappa_n$ are as stated.
>
> **Proof.** $Z(n,m)=(e^{-snm}+e^{-tnm})Z^\circ(n,m)+v^0$. The factors are symmetric in $(n,m)$ and $v^0=Cv^0$. Finite dimension and finite traces persist. $\Lambda_n=\max(\kappa_n^\circ/n-sn,0)$ and $\kappa_n^\circ\le c_2$.
>
> **⟨2⟩2.** The heat bound holds.
>
> **Proof.** $\lambda_n^{n/2}\ge e^{-sn^2/2}(\lambda_n^\circ)^{n/2}$ and $\lambda_n\ge1$. In $\lambda_n^{-n/2}Z_1(\frac n2,n)$ the first two terms are each at most $1+\varepsilon_n^\circ$, since $t\ge s$. The third is at most $v^0_1=1$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** If $sn^2<\kappa_n^\circ$, then $\lambda_n=e^{-sn}\lambda_n^\circ$ and $(\lambda_n^\circ)^{Kn}=e^{K\kappa_n^\circ}$. Divide the three parts of $J(n,Kn)$ by $\lambda_n^{Kn}$. This is (4). If moreover $s=t$, the top is at least double. If $sn^2\ge\kappa_n^\circ$, then $\lambda_n=1$ and the third part gives $Q_n(m)\ge\mathcal D\ge2$. In both cases $\pi_n(K)\le1/Q_n(Kn)\le\frac12$ by PR159.0(i).

**⟨1⟩4.** (iv) holds.

**Proof.** By (2) choose $K_0$ and $n_*$ with $\mathcal De^{-K_0c_1/2}\le\frac1{16}$ and $Q_n^\circ(K_0n)\le\frac{17}{16}$ for $n\ge n_*$. As $sn^2\le\frac12c_1<\kappa_n^\circ$, (4) applies and is at most $(\frac{17}{16})^2+\frac1{16}<\frac54$.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

## 3. Compactness alone does not select

**Local rules.** Let $u$ be symmetrically self-dual with $uu$ generating and containing $1$, and $\nu\ge4$ even. A *nonnegative rule* on $u$ is $F\in\operatorname{End}(uu)$ with $F\ge0$ and $S(F)=F$, with nonzero transfers $T_n(F)$ of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) on $\mathcal N$. It is a *positive definite rule* if $F$ is positive definite. These are two different classes, and the second is not closed.

**Output PR159.2.** *Let $T^\circ$ be a seed and $K_0$ as in (5).*

*(a) **Without comparison of sizes.** Let $X=[0,1]$ and $T_n(x)=T_n(x^2,x)$. This is real analytic in $x$ on spaces independent of $x$, with one heat bound. For every $L$ and $n_0$ there are $x\in X$ and $n\ge n_0$ with $Q_{2^in}(K_02^in;x)\le\frac54$ for $0\le i<L$. For every late $n$ the member $x_n=n^{-3/2}$ has $Q_n(K_0n;x_n)\le\frac54$. **No member passes the joint test.** More precisely $\limsup_n\pi_n(K;x)\le\frac12$ for every $x\in X$ and every $K$.*

*(b) **With comparison of sizes.** For all sufficiently small $\sigma\in(0,\frac12]$ let $X=[0,\infty]$, $T_n(x)=T_n(\sigma x,x)$ and $T_n(\infty)=0\oplus0\oplus1$. This family is continuous on the compact space $X$, with one heat bound. For **every** late $n$ the member $x_n=c_1/(2\sigma n^2)$ has $Q_n(K_0n)\le\frac54$. The number of $n\in\mathcal N$ with $Q_n(K_0n;x)\le\frac54$ is bounded uniformly in $x$. No member passes the joint test. With $\rho(x)=4x$ and a constant $c$ depending on $K_0,\mathcal D,E_0$ only, for $n\in2\mathcal N$,*
$$
 |Q_{2n}(2K_0n;x)-Q_n(K_0n;\rho x)|\le c\big(|Q^\circ_{2n}(2K_0n)-Q^\circ_n(K_0n)|+|\kappa_{2n}^\circ-\kappa_n^\circ|\big). \tag{6}
$$
*For the seed of PR159.1(i), $T_{2n}(x)^2=T_n(\rho x)$ for all $n$ and $x$, and the right side of (6) is zero.*

*(c) **Local rules.** Let the seed be the datum of a nonnegative rule $F^\circ$ on $u$. On $U=u\oplus u\oplus1$ there is a real analytic path of nonnegative rules whose transfers are those of (a) plus a zero operator on further spaces. All $Z_p(n,m)$, $\lambda_n$, $\varepsilon_n$ and $Q_n$ are those of (a). There is also a continuous path $F^+:[0,1]\to\operatorname{End}(UU)$ of nonnegative rules on $U$, with $F^+(x)$ **positive definite for every $x>0$** and $F^+(0)$ singular, with one heat bound, with the two properties of (a) for $\frac{21}{16}$ in place of $\frac54$, and with no member that passes the joint test.*

*(d) Let $\mathfrak F$ be the class (F) on $\mathcal N$, or the class of nonnegative rules. Let $P(\mathfrak F)$ be the statement: if a compact family in $\mathfrak F$, continuous on fixed spaces (for rules, on one $u$), has one heat bound, and if for one $K=2^J$, $J\ge1$, and one $\delta>0$ every late $n$ has a member with $Q_n(Kn)\le2-\delta$, then one member passes the joint test. If $P(\mathfrak F)$ is true, then no family in $\mathfrak F$ satisfies its hypothesis.*

**Scope.** By PR159.1(i), (a) and (b) hold for every nontrivial $\mathcal C$ in class (F$_{\rm tr}$). In (F) and for local rules (a)–(c) need a seed as **input**, equivalently by PR159.1(ii) a passing datum with (Heat). The studies cited here give none for general $\mathcal C$, so **no unconditional counterexample in (F) or for local rules is claimed**. (d) is unconditional and says no more than it states. It does not treat the class of positive definite rules, because the path in (c) leaves that class at $x=0$.

**⟨1⟩1.** (a) holds.

> **⟨2⟩1.** The windows and witnesses are as stated.
>
> **Proof.** For $x\le\frac12$, $x-x^2\ge\frac x2$. By (5) every $n\ge n_*$ with $\frac{2\log16}{K_0x}\le n^2\le\frac{c_1}{2x^2}$ has $Q_n(K_0n;x)\le\frac54$. As $x\downarrow0$ the lower end tends to infinity, and so does the ratio of the ends. For $x_n$ use $x_n^2n^2=n^{-1}$ and $(x_n-x_n^2)n^2\ge\frac12n^{1/2}$ for late $n$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** One heat bound is PR159.1(iii). At $x=0$ it gives $\pi_n\le\frac12$ with $s=t=0$. For $x>0$ it gives this for all $n$ with $x^2n^2\ge c_2$.

**⟨1⟩2.** (b) holds.

> **⟨2⟩1.** Continuity, heat and the last sentence hold.
>
> **Proof.** As $x\to\infty$ the first two summands tend to zero in norm, and the trace of each power $m>0$ tends to zero. So $T_n(x)$ and all $Q_n(m;x)$ are continuous on $X$. The heat bound is PR159.1(iii), and $\varepsilon_n(\infty)=0$. If $(T^\circ_{2n})^2=T_n^\circ$, then $(e^{-2sn}T_{2n}^\circ)^2=e^{-4sn}T_n^\circ$.
>
> **⟨2⟩2.** (6) holds.
>
> **Proof.** The members $x$ at $2n$ and $4x$ at $n$ have the same $y=4xn^2$. For $x<\infty$ put $q=Q_n^\circ(K_0n)$, $z=\kappa^\circ_n-\sigma y$ and $b=1+e^{-(1-\sigma)yK_0}\in[1,2]$. Then
> $$
>  Q_n(K_0n;4x)=\frac{b\,q\,e^{K_0z}+\mathcal D}{\max(e^{K_0z},1)} ,
> $$
> and the same formula with $q,\kappa^\circ$ taken at $2n$ gives $Q_{2n}(2K_0n;x)$. The right side is Lipschitz with constant $2$ in $q$ and $K_0\max(\mathcal D,2q)$ in $z$. By (1), $q\le Q_n^\circ(\frac n2)\le\mathcal D(1+E_0)$. At $x=\infty$ both numbers are $\mathcal D$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** For small $\sigma$, $(1-\sigma)x_nK_0n^2\ge\frac{c_1K_0}{4\sigma}\ge\log16$, and $\sigma x_nn^2=\frac12c_1$, so (5) gives the witnesses. Let $Q_n(K_0n;x)\le\frac54$. By PR159.1(iii) $x\ne0,\infty$ and $\sigma xn^2<\kappa_n^\circ\le c_2$. By (4) and $Q^\circ_n\ge1$, $e^{-(1-\sigma)xK_0n^2}\le\frac14$. So $n^2$ lies in an interval whose ends have the ratio $\frac{(1-\sigma)c_2K_0}{\sigma\log4}$. For $\sigma xn^2\ge c_2$, and for $x=0,\infty$, $\pi_n\le\frac12$.

**⟨1⟩3.** (c) holds.

> **⟨2⟩1.** Let $F(x)=e^{-x^2/2}F^\circ\oplus e^{-x/2}F^\circ\oplus1$ on the diagonal blocks $uu$, $uu$, $1\otimes1$ of $UU$, and zero on all other blocks. This is a nonnegative rule on $U$. The sum of the three summands of $\operatorname{Hom}(Fp,U^{2n})$ with constant pattern reduces $T_{p,n}(F(x))$, and
> $$
>  T_{p,n}(F(x))\cong T_{p,n}(x^2,x)\oplus0 ,
> $$
> with $0$ on the sum of all mixed patterns. These spaces do not depend on $x$.
>
> **Proof.** The cup of $U$ is the direct sum of the cups. The turn permutes the types of the four legs cyclically, so it maps a block with equal types to itself and acts there as the turn of that summand. The projections onto the summands of $U$ commute with every gate. By naturality of the crossing this includes the gate on the pair $(2n,1)$. So each pattern of types reduces $\mathsf A^{1/2}$ and $\mathsf B$. A mixed pattern has two unequal neighbours on the ring. The gate on this pair vanishes there, hence $\mathsf A$ or $\mathsf B$ and the transfer do. On a constant pattern a period has $n$ gates in $\mathsf A$ and $n$ in $\mathsf B$, which gives $e^{-x^2n}$, $e^{-xn}$ and $1$. The last space is $\operatorname{Hom}(Fp,1)$. $UU\supset uu$ generates.
>
> **⟨2⟩2.** For $\eta\ge0$ put $F_\eta(x)=F(x)+\eta(1+R_UR_U^*)$. This is a nonnegative rule, positive definite for $\eta>0$. For $j\ge0$ let $I_j=[2^{-j-1},2^{-j}]$. There are $n_j\in2\mathcal N$ with $n_j^2\ge4^{j+1}c_1$, and $\eta_j\in(0,2^{-j}]$ with $\eta_{j+1}\le\eta_j$, such that for all $x\in I_j$, $0\le\eta\le\eta_j$ and $n\in\mathcal N$, $n\le n_j$,
> $$
>  \varepsilon_{n_j}(F_\eta(x))\le\varepsilon_0,\qquad \varepsilon_n(F_\eta(x))\le3+2E_0\ (n\in2\mathcal N),\qquad
>  |Q_n(K_0n;F_\eta(x))-Q_n(K_0n;F(x))|\le\tfrac1{16},
> $$
> where $\varepsilon_0=\varepsilon_0(\mathcal C)$ is the threshold of [VR3](../vacuum-return/doubling.md#1-the-inequality).
>
> **Proof.** $S(1)=R_UR_U^*$ and $S(R_UR_U^*)=1$ by [A24.1](../../turned-strip.md#1-the-cut). If $x\in I_j$ and $x^2n^2\ge c_2$, then $\lambda_n=1$ and $\varepsilon_n(F(x))\le2e^{-x^2n^2/2}e^{c_2/2}(1+E_0)$. This tends to zero uniformly on $I_j$ as $n\to\infty$. Choose $n_j$ with $\varepsilon_{n_j}(F(x))\le\frac12\varepsilon_0$ on $I_j$. For $n\le n_j$ the finitely many functions $\varepsilon_n$, $Q_n(K_0n)$ of $(x,\eta)\in I_j\times[0,1]$ are continuous, since $T_n(F_\eta(x))$ is continuous on the fixed full spaces and nonzero. At $\eta=0$, $\varepsilon_n\le2+2E_0$. Use uniform continuity on the compact set.
>
> **⟨2⟩3.** Let $\eta(0)=0$, $\eta(2^{-j})=\eta_j$, with $\eta$ linear on each $I_j$, and $F^+(x)=F_{\eta(x)}(x)$. No member passes the joint test.
>
> **Proof.** On $I_j$, $0<\eta\le\eta_j$, so ⟨2⟩2 applies. By VR3(ii) $\varepsilon_{2^kn_j}\to0$, and by VR3(iii) $|Q_n(Kn)-\mathcal D|\le4K\mathcal D\varepsilon_n$ for $n=2^kn_j$ and each $K$. So $\pi_n(K)\to\mathcal D^{-1}\le\frac12$. At $x=0$ use (a).
>
> **⟨2⟩4. QED.**
>
> **Proof.** For $n\le n_j$ the heat bound is in ⟨2⟩2. For later $n$, $\varepsilon_n\le\varepsilon_0$ by VR3(ii). At $x=0$ use PR159.1(iii). $F^+$ is continuous at $0$ since $\eta_j\to0$. In (a) the windows and the witnesses with $x\in I_j$ satisfy $n^2\le c_1/(2x^2)\le2\cdot4^jc_1\le n_j^2$. Add $\frac1{16}$ to $\frac54$. $F^+(0)$ is singular because it vanishes on the block $u\otimes1$.

**⟨1⟩4.** (d) holds.

**Proof.** Suppose a member of $\mathfrak F$ satisfies (Heat) and passes the joint test. By PR159.1(ii) it gives a seed in (F). For a rule $F$ the seed is the datum of the rule $e^{-f/2}F$, since each period has $2n$ gates. By (a), and by ⟨2⟩1 of step ⟨1⟩3 for rules, there is a family in $\mathfrak F$ that satisfies the hypothesis of $P(\mathfrak F)$ with $\delta=\frac34$ and violates its conclusion. So if $P(\mathfrak F)$ is true, no member of $\mathfrak F$ with (Heat) passes. A family satisfying the hypothesis would by $P(\mathfrak F)$ have such a member.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

**What the witness does not see.** At $x_n$ in (a) the constant part has scaled level $\kappa_n^\circ-x_n^2n^2>0$ and the second copy has $(x_n-x_n^2)n^2>0$. PR151 allows such levels. For fixed $x>0$ the first becomes negative at a later size, and then charged ground states with $v_p^0>0$, $p\ne1$, take over. At $x=0$ the second copy is degenerate with the vacuum at every size.

## 4. Long windows and a comparison of sizes

**Inputs.** $X$ is a compact metric space. For each $x\in X$ there is a datum of one of the two classes on $\mathcal N$. Fix $K=2^J$, $J\ge1$, and let $x\mapsto Q_n(Kn;x)$ be continuous for each $n\in\mathcal N$. $\rho:X\to X$ is any map, and no continuity of $\rho$ is assumed. Put
$$
 \eta_n=\sup_{x\in X}\big|Q_{2n}(2Kn;x)-Q_n(Kn;\rho x)\big|,\qquad\tau_m=\sum_{i\ge0}\eta_{2^im}\quad(m\in\mathcal N). \tag{7}
$$

**Output PR159.3.** *Let $0<\delta<1$ and let $m_0\in\mathcal N$ satisfy $\tau_{m_0}\le\frac\delta4$. Suppose that for every $L\in\mathbb N$ there are $x_L\in X$ and $m_L\in\mathcal N$, $m_L\ge m_0$, with*
$$
 Q_n(Kn;x_L)\le2-\delta\qquad\text{for all }n=2^im_L,\ 0\le i\le L. \tag{8}
$$
*Then there is **one** $y\in X$ with $Q_n(Kn;y)\le2-\frac\delta2$ for **every** $n=2^im_0$, $i\ge0$. So $y$ passes the joint test. In particular, by contraposition, if $\tau_{m_0}\le\frac\delta4$ and no member passes, then there is $L_0$ such that no member has $Q_n(Kn)\le2-\delta$ at more than $L_0$ consecutive sizes $n\ge m_0$.*

**⟨1⟩1.** For $x\in X$, $k\ge0$ and $n=2^im_0$, $i\ge0$: $|Q_{2^kn}(K2^kn;x)-Q_n(Kn;\rho^kx)|\le\tau_{m_0}$.

**Proof.** Apply (7) at the sizes $2^{k-1}n,2^{k-2}n,\dots,n$ and the points $x,\rho x,\dots,\rho^{k-1}x$. The bounds $\eta_{2^{k-1}n},\dots,\eta_n$ are distinct terms of $\tau_{m_0}$.

**⟨1⟩2.** Write $m_L=2^{k_L}m_0$ and $y_L=\rho^{k_L}x_L$. Then $Q_n(Kn;y_L)\le2-\frac34\delta$ for $n=2^im_0$, $0\le i\le L$.

**Proof.** Use ⟨1⟩1 with $k=k_L$, $x=x_L$. The size $2^{k_L}n=2^im_L$ lies in the window (8).

**⟨1⟩3. QED.**

**Proof.** Let $y$ be the limit of a subsequence of $(y_L)$. Fix $i$. For $L\ge i$ in the subsequence ⟨1⟩2 holds at $n=2^im_0$, and $Q_n(Kn;\cdot)$ is continuous. So $Q_n(Kn;y)\le2-\frac34\delta$. Use PR159.0(iii). For the last sentence suppose the lengths of such runs are unbounded. Then (8) holds for every $L$, and some member passes.

**On the hypotheses.**

- *Quantifiers.* The start $m_L$ may tend to infinity with $L$. Without (7) this is not enough, by PR159.2(a). With (7), one passing size for each late $n$ is not enough either, even for $\eta_n=0$, by PR159.2(b). If all windows start at one fixed $m_0$, compactness alone gives $y$, and (7) is not needed.
- *Summability* is used twice, for the sum over the $k_L$ steps and for its uniformity in $k_L$. What the proof uses is one bound $\frac\delta4$ for the accumulated upper errors along all the backward paths $x,\rho x,\dots$ from the late windows. The supremum in (7) is a sufficient way to state it and is not claimed to be necessary. Errors that only tend to zero are not covered.
- *What is compared.* (7) compares one number of two data. It returns no operator, no variable and no marked word. The map $\rho$ is a name for the second datum. The conclusion concerns the data of $y$ at all sizes, and no rule is changed after the selection.
- *Where it holds without work.* In the set of closed limits of [VR4](../vacuum-return/limits.md#1-the-set-of-limits) the shift moves every coordinate by one doubling, so the analogous comparison is exact. That concerns the closed limits of one given input. It selects a limit record and no rule. For a family of rules the content of (7) is that $\rho x$ is again a rule of the same family.
