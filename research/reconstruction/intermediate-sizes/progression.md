# What does one passing doubling orbit give at the sizes in between?

*23 December 2026. PR160, first part, by GPT-6.3 Astra with additions by Claude Opus 5.6. [Guide and scope](README.md) · [Light charges](light-charges.md) · [Sources and changes](../../reviews/reconstruction/intermediate-sizes/provenance.md)*

**Question.** [PR151](../vacuum-return/README.md) tests one doubling orbit of sizes. A local checkerboard turns exactly between any two even sizes. If the orbit passes, what follows at all the other sizes?

**Answer.** The heat bound, a lower bound on the scaled finite-size number, a bounded lowest level in every charge and heat of order $n/t$ hold at **every** late size. The joint gap is proved only at sizes whose ratio to an orbit size is close to one. Between these windows a charged or a multiple ground state is not excluded.

## 1. Inputs, and a convex bulk term

**Named inputs.** $\mathcal C$ is a unitary fusion category with $\mathcal D=\sum_id_i^2>1$. The label $p$ runs over the simple objects of $Z(\mathcal C)$, with dimension $d_p\ge1$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) with the entry bounds (1) of [PR151 §1](../vacuum-return/closed.md#1-families-of-transfers), so $C_{1p}=C_{p1}=d_p/\mathcal D$ and $|C_{pq}|\le d_pd_q/\mathcal D$. Fix integers $b,j_0\ge1$ and
$$
 \mathcal N=\{bj:j\ge j_0\},\qquad \nu\in\mathcal N,\qquad \mathcal O=\{\nu2^k:k\ge0\}\subset\mathcal N .
$$

**Data (F′).** For $n\in\mathcal N$ and each $p$, $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, possibly zero, and $T_n=\bigoplus_pT_{p,n}\ne0$. Put $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$. For **every** $n\in\mathcal N$ and $m\in\mathcal O$ assume the exact turn at both pairs,
$$
 Z(n,m)=C\,Z(m,n),\qquad Z(m,n)=C\,Z(n,m).
$$
PR151 data (F) on $\mathcal N$ satisfy this. By [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) every local face $F\ge0$ with $S(F)=F$ and nonzero transfers gives such data with $b=j_0=2$.

**Notation.** For real $t>0$, with $0^t=0$,
$$
 \lambda_n=\|T_n\|,\quad \Lambda_n=\log\lambda_n,\quad W_{p,n}(t)=\operatorname{Tr}(T_{p,n}/\lambda_n)^t,\quad q_n=W_{1,n},\quad Q_n=\sum_pd_pW_{p,n},\quad \ell_p(n)=n\log\frac{\lambda_n}{\|T_{p,n}\|},
$$
where $\ell_p(n)=\infty$ if $T_{p,n}=0$. $W_{p,n}$ is normalised by the **joint** top. $W_{p,n}$ and $Q_n$ are nonincreasing in $t$. For $n\in2\mathcal N$ write $1+\varepsilon_n=Q_n(n/2)/\mathcal D$, as in PR151. *(Heat) on $\mathcal N$* means $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$. Only the turn at integer times is used. Real times enter by monotonicity.

**Output B.** *(i) $\lambda_n=\|T_{1,n}\|$ for $n\in\mathcal N$. So $q_n\ge1$.*

*(ii) $f=\lim_{n\in\mathcal N}\Lambda_n/n$ exists and is finite. The numbers $a_n=\Lambda_n-fn$ are nonnegative, nonincreasing in $n$, and convex as a sequence in $j=n/b$.*

*(iii) Put $\kappa_n=na_n$. For $n\in\mathcal N$, $m\in\mathcal O$ and every $p$*
$$
 W_{p,n}(m)=e^{na_m-ma_n}\sum_qC_{pq}W_{q,m}(n),\qquad
 Q_n(m)=\mathcal D\,e^{na_m-ma_n}q_m(n),\qquad
 Q_m(n)=\mathcal D\,e^{ma_n-na_m}q_n(m).                                                                              \tag{1}
$$

**⟨1⟩1.** (i) holds.

**Proof.** For $m\in\mathcal O$ the entry bounds, $Z_q\ge0$ and the turn at $(n,m)$ give $Z_p(n,m)\le d_p\sum_q\mathcal D^{-1}d_qZ_q(m,n)=d_pZ_1(n,m)$. Take $m$th roots and let $m\to\infty$ in $\mathcal O$.

**⟨1⟩2.** The first row of the turn gives $\mathcal DZ_1(n,m)=\sum_pd_pZ_p(m,n)$ and $\mathcal DZ_1(m,n)=\sum_pd_pZ_p(n,m)$.

**Proof.** $C_{1p}=d_p/\mathcal D$ at the pairs $(n,m)$ and $(m,n)$.

**⟨1⟩3.** $\ell_j=\Lambda_{bj}$ is convex in $j\ge j_0$, and $\ell_j/j$ is nonincreasing.

> **⟨2⟩1.** For $m\in\mathcal O$ the function $j\mapsto\log Z_1(bj,m)$ is convex, and $\frac1{j'}\log(\mathcal DZ_1(bj',m))\le\frac1j\log(\mathcal DZ_1(bj,m))$ for $j'\ge j$.
>
> **Proof.** By ⟨1⟩2, $\mathcal DZ_1(bj,m)=\sum_iw_iv_i^{bj}$ over the positive eigenvalues $v_i$ of $T_m$, with weights $w_i=d_p\ge1$. A positive sum of exponentials is log-convex. With $\alpha=j'/j\ge1$, $\sum_iw_iv_i^{bj'}\le\sum_i(w_iv_i^{bj})^\alpha\le(\sum_iw_iv_i^{bj})^\alpha$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By ⟨1⟩1, $m^{-1}\log Z_1(bj,m)\to\ell_j$ as $m\to\infty$ in $\mathcal O$ at fixed $j$. Divide ⟨2⟩1 by $m$ and pass to the limit.

**⟨1⟩4.** (ii) holds.

**Proof.** By convexity $\ell_j$ lies above the line through its first two entries, so the nonincreasing sequence $\ell_j/(bj)$ has a finite limit $f$. Hence $a_n\ge0$ and $a_n/n\to0$. A positive increment of the convex sequence $a_{bj}$ would persist at all later $j$ and contradict $a_n/n\to0$.

**⟨1⟩5. QED.**

**Proof.** Divide the turn at $(n,m)$ by $\lambda_n^m$. The factor is $\lambda_m^n\lambda_n^{-m}=e^{na_m-ma_n}$, since the terms $fnm$ cancel. The same factor, and its inverse, appear in the two rows of ⟨1⟩2. With ⟨1⟩1 and ⟨1⟩4 this proves (i)–(iii).

Output B repeats, under the weaker turn, the first two steps of Output S of PR158. It is included so that this study does not depend on PR158.

## 2. From the orbit to every size

**Hypotheses on the orbit only.**
$$
 \textbf{(H)}\quad E=\sup_{m\in2\mathcal O}\varepsilon_m<\infty,\qquad\qquad
 \textbf{(V)}\quad Q_m(Km)\le2-\delta\quad(m\in\mathcal O,\ m\ge m_0),
$$
where $K=2^J$ with $J\ge1$, $0<\delta<1$ and $m_0\in\mathcal O$. For data on $\mathcal O$, (H) together with (V) for some $K,\delta,m_0$ is equivalent to the two estimates of the [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) with finite $f$ at some dyadic aspect. From the two estimates, the ratio bound in [VR5 ⟨1⟩3](../vacuum-return/limits.md#2-the-joint-test) gives (V) without heat. Then VR5.1 applies, and the bound on $\kappa_n$ gives (H). Conversely, (H) gives the finite bulk limit and the bound on $\kappa_n$ by [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area), and VR5 gives the strict ratio, possibly at a different dyadic aspect.

**Constants.** Put
$$
 g=\log(1+E),\quad h=\log(\mathcal D(1+E)),\quad c_*=\frac1K\log\frac{\mathcal D}{2-\delta},\quad t_0=\max(2\nu,m_0).
$$
Here $c_*>0$ because $\mathcal D\ge2$. Choose $0<\alpha\le\frac1{2K}$ with $\frac83g\alpha+\log\frac{\mathcal D}\delta\le\frac{c_*}{4\alpha}$. Put
$$
 C_1=2h+\tfrac{16}3Kg,\qquad \rho=\min\Big(\frac12,\ \frac1{C_1}\log\frac{2-\delta/2}{2-\delta}\Big),\qquad \Delta=\frac{1-\rho}K\log\frac1{1-\delta/2}.
$$
These numbers can be chosen from $(\mathcal D,E,K,\delta)$ alone. The sizes from which the statements hold depend also on $\nu$ and $m_0$, and the constant $C_0$ of part 1 for local data on $\nu$ and $d_u$.

**Output P.** *Assume (F′). Let $n\in\mathcal N$.*

1. *Under (H), $0\le\kappa_n\le\frac43g$ for $n\ge\nu$, and*
$$
 Q_n(t)\le\exp\Big(h+\frac{4g}3\,\frac nt\Big)\qquad(2\nu\le t\le n).                                                        \tag{2}
$$
*So $1+\varepsilon_n\le(1+E)^{11/3}$ for $n\in2\mathcal N$, $n\ge4\nu$, and (Heat) holds on $\mathcal N$. For the local data of VR0(iv) with strand $u$, $\log Q_n(t)\le C_0n/t$ for all $n\in\mathcal N$ and $0<t\le n$, with $C_0=\max\big(h+\frac43g,\ 2\nu(\log\mathcal D+2\log d_u)\big)$.*
2. *Under (V), $\kappa_n\ge\frac12c_*$ for $n\ge m_0$. For $m\in\mathcal O$, $m\ge m_0$, $n\ge Km$ and every $p$*
$$
 W_{p,n}(m)=\frac{d_p}{\mathcal D}\,e^{na_m-ma_n}(1+e_{p,n,m}),\qquad|e_{p,n,m}|\le(1-\delta)^{n/(Km)} .                          \tag{3}
$$
3. *Under (H) and (V), for every $p$*
$$
 \frac{c_*}4\,\frac nt\le\log W_{p,n}(t)\le\Big(h+\frac{4g}3\Big)\frac nt\qquad(t_0\le t\le\alpha n),                         \tag{4}
$$
$$
 \ell_p(n)\le\frac2\alpha\Big(h+\frac{8g}{3\alpha}\Big)\qquad(n\ge2t_0/\alpha).                                               \tag{5}
$$
4. *Assume (H) and (V). Let $m\in\mathcal O$, $m\ge\max(m_0,4\nu)$ and $|n/m-1|\le\rho$. Then the top eigenvalue of $T_n$ is simple and lies in $T_{1,n}$, and every other positive eigenvalue $\mu$ of $T_n$ has $n\log(\lambda_n/\mu)\ge\Delta$.*

**Which sizes.** The hypotheses concern $\mathcal O$. Parts 1–3 hold at **all** late $n\in\mathcal N$. Part 4 holds **only** in the ratio windows about $\mathcal O$. At other sizes (5) bounds $\ell_p(n)$ from above only. It allows $\ell_p(n)=0$ with $p\ne1$, or a multiple top in the unit puncture.

**⟨1⟩1.** Part 1 holds for $\kappa_n$, and $\kappa_m\le\frac23g$ for $m\in\mathcal O$.

**Proof.** On $\mathcal O$ the data satisfy (F) and (Heat) of [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area), which gives the bound on $\mathcal O$. Its limit is $f$ by B(ii). For $m\le n<2m$ with $m\in\mathcal O$, B(ii) gives $0\le\kappa_n\le na_m\le2\kappa_m$.

**⟨1⟩2.** The rest of part 1 holds.

> **⟨2⟩1.** (2) holds.
>
> **Proof.** Let $m\in\mathcal O$ be largest with $m\le t$. Then $m>t/2$, and $m\ge2\nu$ gives $m\in2\mathcal O$. By (1), $Q_n(t)\le Q_n(m)\le\mathcal De^{na_m}q_m(n)$. As $n\ge m$, $q_m(n)\le q_m(m)=Q_m(m)/\mathcal D\le Q_m(m/2)/\mathcal D\le1+E$. The equality is (1) at $(m,m)$. Finally $na_m=\frac nm\kappa_m\le\frac{4g}3\frac nt$ by ⟨1⟩1.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Put $t=n/2\ge2\nu$ in (2). Then $1+\varepsilon_n\le(1+E)e^{8g/3}$. The finitely many smaller sizes have finite $\varepsilon_n$. For $2\nu\le t\le n$ use $n/t\ge1$ in (2). For $t<2\nu$ the normalised eigenvalues are at most one, so $Q_n(t)\le\sum_pd_p\dim\operatorname{Hom}(Fp,u^{2n})=\mathcal Dd_u^{2n}$ by [PR155.0 ⟨1⟩6](../finite-return-rank/README.md#1-complete-two-way-presentations). Its logarithm is at most $n(\log\mathcal D+2\log d_u)\le\frac nt2\nu(\log\mathcal D+2\log d_u)$.

**⟨1⟩3.** The bound on $\kappa_n$ in part 2 holds. Moreover $\kappa_m\ge c_*$ for $m\in\mathcal O$, $m\ge m_0$.

**Proof.** By (V), (1), $a_{Km}\ge0$ and $q_{Km}\ge1$, $2-\delta\ge Q_m(Km)=\mathcal De^{ma_{Km}-Kma_m}q_{Km}(m)\ge\mathcal De^{-K\kappa_m}$. For $m\le n<2m$ with $m\in\mathcal O$, $m\ge m_0$, B(ii) gives $\kappa_n\ge na_{2m}=\frac n{2m}\kappa_{2m}\ge\frac12c_*$.

**⟨1⟩4.** (3) holds.

> **⟨2⟩1.** $Q_m(n)-1\le(1-\delta)^{n/(Km)}$ for $m\in\mathcal O$, $m\ge m_0$, $n\ge Km$.
>
> **Proof.** Remove one copy of the unit top from $Q_m(Km)$. By (V) the remaining sum $\sum_iw_iy_i$ is at most $1-\delta$, where $w_i\ge1$ and $0\le y_i\le1$. With $x=n/(Km)\ge1$, $\sum_iw_iy_i^x\le\sum_i(w_iy_i)^x\le(\sum_iw_iy_i)^x$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** In the first formula of (1) one unit top contributes $C_{p1}=d_p/\mathcal D$. By the entry bounds the rest has modulus at most $\frac{d_p}{\mathcal D}(Q_m(n)-1)$. Apply ⟨2⟩1.

**⟨1⟩5.** (4) holds.

**Proof.** Let $m\in\mathcal O$ be smallest with $m\ge t$. Since $t\ge2\nu$ and $t\ge m_0$, $m<2t$ and $m\ge m_0$. Since $\alpha\le\frac1{2K}$, $n\ge Km$. In (3), $1+e_{p,n,m}\ge\delta$ and $d_p\ge1$. With ⟨1⟩1 and ⟨1⟩3,
$$
 \log W_{p,n}(t)\ge\log W_{p,n}(m)\ge\frac nm\kappa_m-\frac mn\kappa_n-\log\frac{\mathcal D}\delta\ge\frac{c_*}2\frac nt-\frac{8g}3\frac tn-\log\frac{\mathcal D}\delta\ge\frac{c_*}4\frac nt .
$$
The last step uses $t\le\alpha n$ and the choice of $\alpha$. The upper bound is (2), with $W_{p,n}\le Q_n$ and $n/t\ge1$.

**⟨1⟩6.** (5) holds.

**Proof.** Let $t=\alpha n\ge2t_0$. By (4), $W_{p,n}(t)>1$, so $T_{p,n}\ne0$. A level $x=n\log(\lambda_n/\mu)\ge\ell_p(n)$ contributes $e^{-\alpha x}\le e^{-\alpha\ell_p(n)/2}e^{-\alpha x/2}$. So $1<W_{p,n}(t)\le e^{-\alpha\ell_p(n)/2}Q_n(\alpha n/2)$. Here $\alpha n/2\ge t_0\ge2\nu$, and (2) bounds the last factor by $\exp(h+\frac{8g}{3\alpha})$.

**⟨1⟩7.** Under (H), let $m\in\mathcal O$, $m\ge4\nu$ and $m/2\le n\le2m$. Then $Q_n(Km)\le Q_m(Km)\exp(C_1|n/m-1|)$.

> **⟨2⟩1.** With $t=Km\in\mathcal O$,
> $$
>  \frac{Q_n(t)}{Q_m(t)}=e^{(n-m)a_t+t(a_m-a_n)}\,\frac{q_t(n)}{q_t(m)} .
> $$
>
> **Proof.** The second formula of (1) at $(n,t)$ and at $(m,t)$.
>
> **⟨2⟩2.** The claim holds for $n\ge m$.
>
> **Proof.** The trace quotient is at most one. $a_t\le\frac{2g}{3Km}$ by ⟨1⟩1. By convexity at $m/2,m,n$, $a_m-a_n\le\frac{n-m}{m/2}(a_{m/2}-a_m)\le\frac{n-m}{m/2}\cdot\frac{4g}{3m}$. The exponent is at most $\big(\frac2{3K}+\frac83K\big)g\,(n/m-1)\le C_1(n/m-1)$.
>
> **⟨2⟩3.** The claim holds for $n\le m$.
>
> **Proof.** The exponent in ⟨2⟩1 is nonpositive by B(ii). $\log q_t$ is convex in its time argument, so with $s=2(1-n/m)\in[0,1]$, $\log\frac{q_t(n)}{q_t(m)}\le s\log\frac{q_t(m/2)}{q_t(m)}\le s\log Q_t(m/2)$, since $q_t(m)\ge1$. By (2) at size $Km$ and time $m/2\ge2\nu$, $\log Q_t(m/2)\le h+\frac{8Kg}3=\frac12C_1$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Steps ⟨2⟩2 and ⟨2⟩3 cover the two cases.

**⟨1⟩8.** Part 4 holds.

**Proof.** As $\rho\le\frac12$, ⟨1⟩7 applies. With (V) and the choice of $\rho$, $Q_n(Km)\le(2-\delta)e^{C_1\rho}\le2-\frac\delta2$. By B(i) one unit top contributes $1$. Every other eigenvalue $\mu$ has $(\mu/\lambda_n)^{Km}\le1-\frac\delta2$, because its weight is at least one. So $n\log(\lambda_n/\mu)\ge\frac n{Km}\log\frac1{1-\delta/2}\ge\Delta$.

**⟨1⟩9. QED.**

**Proof.** ⟨1⟩1–2 give part 1, ⟨1⟩3–4 part 2, ⟨1⟩5–6 part 3 and ⟨1⟩8 part 4.

## 3. Nonvanishing at every size

**Output U0.** *Let $T_{p,n}$ be the operators of VR0(iv) for some $F\ge0$ with $S(F)=F$. If $T_{n_0}\ne0$ for one even $n_0\ge4$, then $T_n\ne0$ for every even $n\ge4$.*

So Output P applies with $b=j_0=2$ to every face that passes the two PR151 estimates on an orbit of even sizes at least four.

**⟨1⟩1.** $Z_1(n_0,n)>0$ for every even $n\ge4$.

**Proof.** Some $T_{p,n_0}\ge0$ is nonzero, so $Z_p(n_0,n)>0$. The turn at all even sizes at least four is proved in VR0 ⟨1⟩4 without nonvanishing. The estimate of B ⟨1⟩1 gives $Z_p(n_0,n)\le d_pZ_1(n_0,n)$.

**⟨1⟩2. QED.**

**Proof.** The first row of the turn at $(n_0,n)$ is $\sum_pd_pZ_p(n,n_0)=\mathcal DZ_1(n_0,n)>0$. So $T_n\ne0$.

## 4. What controls the gap between the windows

**Output U3.** *Assume (F′), (H) and (V). Let $m\in\mathcal O$, $m\ge m_0$, and $n=(1+\theta)m\in\mathcal N$ with $0\le\theta\le1$. For $K'=2^i\ge2K$ put*
$$
 X_n=K'\Big[(1-\theta)\kappa_m+\frac\theta2\kappa_{2m}-\frac{\kappa_n}{1+\theta}\Big].
$$
*Then $X_n\ge0$ and $Q_n(K'm)\le e^{X_n}\big(1+(1-\delta)^{K'/(2K)}\big)$. Suppose that for one $K'$ and one $\delta'\in(0,1)$ the right side is at most $2-\delta'$ at all late $n\in\mathcal N$. Then at all late $n\in\mathcal N$ the joint top is simple and in the unit puncture, and every other positive eigenvalue $\mu$ has $n\log(\lambda_n/\mu)\ge\frac1{K'}\log\frac1{1-\delta'}$.*

**⟨1⟩1.** With $t=K'm$, $X_n=t[(1-\theta)a_m+\theta a_{2m}-a_n]\ge0$ and $Q_n(t)\le e^{X_n}Q_m(t)^{1-\theta}Q_{2m}(t)^\theta$.

**Proof.** The first claim is $\kappa_n=na_n$ and convexity in B(ii). By B ⟨1⟩2 $\lambda_n^tQ_n(t)=\mathcal DZ_1(t,n)$ is a positive sum of exponentials in $n$, so it is log-convex in $n$. Insert the values at $m$ and $2m$. The terms in $f$ cancel because $n=(1-\theta)m+\theta\cdot2m$.

**⟨1⟩2.** $Q_m(t)$ and $Q_{2m}(t)$ are at most $1+(1-\delta)^{K'/(2K)}$.

**Proof.** P ⟨1⟩4 ⟨2⟩1 at the orbit sizes $m$ and $2m$, since $t\ge K\cdot2m$.

**⟨1⟩3. QED.**

**Proof.** Steps 1 and 2 give the bound on $Q_n(K'm)$. Every late $n\in\mathcal N$ lies in some $[m,2m]$ with $m\in\mathcal O$. If $Q_n(t)\le2-\delta'$, remove one unit top as in P ⟨1⟩8. Every other normalised eigenvalue has $t$th power at most $1-\delta'$, and $n/t\ge1/K'$.

So if the gap fails on $\mathcal N$, then $\limsup_nX_n\ge\log2-\log\big(1+(1-\delta)^{K'/(2K)}\big)>0$ for every dyadic $K'\ge2K$. No bound on $X_n$ that would exclude this is proved here.

**Output U2.** *Let $A,B$ be two families of data (F′) for the same $\mathcal C$, $\mathcal N$, $\mathcal O$, with the same $f$. Let both satisfy (H), and let $A$ satisfy (V) with $K,\delta$. Suppose $\kappa^A_m-\kappa^B_m\ge\eta>0$ at all late $m\in\mathcal O$. Then $T=A\oplus B$ satisfies (F′), (H) and, at a possibly larger dyadic aspect, (V). At every $n\in\mathcal N$ the top of $T_n$ is multiple or the second level of $T_{1,n}$ is at most $|\kappa^A_n-\kappa^B_n|$. So if $\liminf_{n\in\mathcal N}|\kappa^A_n-\kappa^B_n|=0$, $T$ has no uniform joint gap at late sizes.*

**⟨1⟩1.** $T$ satisfies (F′) with limit $f$ and $\kappa^T_n=\max(\kappa^A_n,\kappa^B_n)$. For $X=A,B$, $n\log(\lambda^T_n/\lambda^X_n)=\kappa^T_n-\kappa^X_n$.

**Proof.** Traces add, the turn is linear, and $\lambda^T_n=\max(\lambda^A_n,\lambda^B_n)$.

**⟨1⟩2.** $T$ satisfies (H) with $E_T\le1+E_A+E_B$.

**Proof.** $Q^T_m(m/2)=\sum_Xe^{-(\kappa^T_m-\kappa^X_m)/2}Q^X_m(m/2)\le\mathcal D(2+E_A+E_B)$.

**⟨1⟩3.** $T$ satisfies (V) at some $K'=2^i\ge K$.

**Proof.** At late $m\in\mathcal O$, ⟨1⟩1 and P ⟨1⟩4 ⟨2⟩1 for $A$ give
$$
 Q^T_m(K'm)\le1+(1-\delta)^{K'/K}+e^{-K'\eta}Q^B_m(m/2)\le1+(1-\delta)^{K'/K}+e^{-K'\eta}\mathcal D(1+E_B).
$$
The right side tends to $1$ as $K'\to\infty$, uniformly in $m$.

**⟨1⟩4. QED.**

**Proof.** By B(i) $\lambda^A_n$ and $\lambda^B_n$ are eigenvalues of $T_{1,n}$ on orthogonal summands. One of them is the top and by ⟨1⟩1 their levels differ by $|\kappa^A_n-\kappa^B_n|$.

**U2 is conditional and gives no counterexample.** No pair $A,B$ with a vanishing lower limit is known here. If both numbers converge along $\mathcal N$, their limits differ by at least $\eta$ and this mechanism does not occur.
