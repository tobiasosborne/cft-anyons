# Can two unit squares detect summability when several vacua are allowed?

*23 December 2026. PR173, outputs FR3, FR3a and FR4, by GPT-6.3 Astra, with repair R1 by Claude Opus 5.6 in FR4 ⟨1⟩5. Edited by Claude Opus 5.6. [Guide and scope](README.md) · [FR1–FR2](seed.md) · [Families, FR5](families.md) · [Changes from the reviewed text](../../reviews/reconstruction/finite-collapse/provenance.md)*

**Question.** [FR2](seed.md#3-the-next-scale-and-all-later-sizes) needs many eigenvalue lists. Do a few ordinary unit traces at one scale suffice, and does every summable rule pass?

**Answer.** On a full arithmetic progression, the unit squares at $m$ and $2m$ and the unit top at $m$ suffice. The threshold is explicit and extremely small. A version uses four unit traces and no eigenvalue. A test passes for some parameters at some size exactly when one, hence every, doubling orbit is summable. At all sufficiently large sizes a summable rule has a low cluster with exponentially small splittings and a positive **unscaled** gap above it. The cluster may contain several vacua. The test diagnoses collapse. Its failure at some sizes, or for one $H$, does not prove criticality.

## 1. Inputs

Keep the category, data (F) on the **full progression** $\mathcal N=\{bj:j\ge j_0\}$, the notation and the constants of [§1 of the first part](seed.md#1-data-and-constants). In particular $W_{p,n}(t)=\operatorname{Tr}(T_{p,n}/\lambda_n)^t$, $q_n=W_{1,n}$, $Q_n=\sum_pd_pW_{p,n}$ and $\frac12\gamma_n\le\kappa_n\le\gamma_n$. The unit trace is the ordinary one.

| Imported result | Used in |
|---|---|
| [FR1, FR2](seed.md) | FR3, last step. FR4 ⟨1⟩3–5 |
| [PR151 VR0(i)–(iii)](../vacuum-return/closed.md#1-families-of-transfers), as $Q_n(n')=\mathcal D\,e^{n\Lambda_{n'}-n'\Lambda_n}q_{n'}(n)$ and $\lambda_n=\lVert T_{1,n}\rVert$ | FR3, FR3a, FR4 |
| [PR158 S ⟨1⟩1–2](../charged-fold/square.md#1-square-test), $f$ finite and $\Lambda_n/n$, $a_n$ nonincreasing with $a_n\ge0$ on $\mathcal N$ | FR3, FR4 |
| [PR162 HF4(i), (iii)](../heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits) on one doubling orbit | FR4 ⟨1⟩1 |

**Definition.** A doubling orbit $\mathcal O=\{\nu2^j:j\ge0\}$ with $\nu\in\mathcal N$ lies in $\mathcal N$. It is **summable** if $\sum_{n\in\mathcal O}\gamma_n<\infty$. This is the word of PR162 §6 and means nothing more.

## 2. A test at $m$ and $2m$

**Definitions.** Let $H\ge1$ be real, chosen by the user of the test. Take the same rank bound for all labels,
$$
 R_p=R=\lceil8\mathcal DH\rceil,
$$
and let $M$ and $\epsilon_*$ be the resulting numbers of the first part. Put
$$
 K_H=1+4(M-2)\mathcal D+2(M-2)H,\qquad
 \delta_H=\min\left(\frac1{2K_H},\
 \frac{\epsilon_*\,R!}{8\mathcal DK_H(4\mathcal DH)^R}\right).
$$
For $m\in\mathcal N$ let $\Delta(m)$ be the difference
$$
 \Delta(m)=q_m(m)-\frac{Z_1(2m,2m)}{\lambda_m^{4m}}
     =q_m(m)-e^{-2\gamma_m}q_{2m}(2m).
 \tag{1}
$$
The two forms agree since $2m\Lambda_{2m}-4m\Lambda_m=-2\gamma_m$.

**Output FR3.** *Let data (F) be given on $\mathcal N$. Then $\Delta(m)\ge0$ for every $m\in\mathcal N$. If at **one** size $m\in\mathcal N$*
$$
 q_m(m)\le H\qquad\text{and}\qquad\Delta(m)\le\delta_H,
 \tag{2}
$$
*then $\epsilon_R(m)\le\epsilon_*$ for these ranks. So (4)–(6) of FR2 hold. In particular there are $c,C'>0$ depending only on $\mathcal C$ and $H$ with $\kappa_n\le C'e^{-cn/m}$ for $n\ge m$ in $\mathcal N$, and $Q_n(n/2)$ is bounded for $n\ge2m$ in $\mathcal N$ by a number depending only on $\mathcal C$ and $H$.*

**What is assumed about heat.** The first half of (2) bounds the unit heat at aspect one at the **one** size $m$. No bound at any other size is assumed.

**⟨1⟩1.** Put $\tau=q_m(m)$ and $\gamma=\gamma_m$. Then
$$
 q_{2m}(2m)\le e^\gamma q_m(2m)\le e^\gamma\tau,\qquad
 \Delta(m)\ge\tau(1-e^{-\gamma})\ge0 .
$$

**Proof.** By VR0(i), $\mathcal Dq_{2m}(2m)=Q_{2m}(2m)\le Q_{2m}(m)=\mathcal De^\gamma q_m(2m)$. Use that $q_m$ is nonincreasing, and (1).

**⟨1⟩2.** Under (2),
$$
 \tau-e^{-M\gamma}q_{2m}(Mm)\le K_H\,\Delta(m).
 \tag{3}
$$

> **⟨2⟩1.** One has $e^\gamma\le2$ and
> $$
> 0\le q_{2m}(m)-q_{2m}(2m)\le Q_{2m}(m)-Q_{2m}(2m)\le4\mathcal D\,\Delta(m).
> $$
>
> **Proof.** By ⟨1⟩1, $\tau\ge1$ and $\Delta(m)\le\frac12$, $1-e^{-\gamma}\le\frac12$. The unit difference is one of the nonnegative terms of the joint one, with weight one. For the last bound, VR0(i) and $q_m(2m)\le\tau$ give
> $$
> Q_{2m}(m)-Q_{2m}(2m)=\mathcal D\big(e^\gamma q_m(2m)-q_{2m}(2m)\big)\le\mathcal D\,e^{2\gamma}\Delta(m),
> $$
> since $e^{2\gamma}\Delta(m)=e^{2\gamma}\tau-q_{2m}(2m)$ and $e^\gamma\le e^{2\gamma}$.
>
> **⟨2⟩2.** The left side of (3) equals
> $$
> \Delta(m)+e^{-2\gamma}\Big(q_{2m}(2m)-q_{2m}(Mm)+\big(1-e^{-(M-2)\gamma}\big)q_{2m}(Mm)\Big).
> $$
>
> **Proof.** Expand (1).
>
> **⟨2⟩3. QED.**
>
> **Proof.** For $0\le x\le1$, $x^2-x^M\le(M-2)(x-x^2)$. Sum over $x=(\mu/\lambda_{2m})^m$ for the eigenvalues $\mu$ of $T_{1,2m}$ and use ⟨2⟩1. This bounds the first difference in ⟨2⟩2 by $4(M-2)\mathcal D\Delta(m)$. Since $q_{2m}(Mm)\le q_{2m}(2m)\le e^\gamma\tau$, the last term in the bracket is at most $(M-2)(1-e^{-\gamma})e^\gamma\tau\le2(M-2)\Delta(m)\le2(M-2)H\Delta(m)$ by ⟨1⟩1.

**⟨1⟩3.** Let $1\le i\le M$ and $\sigma_i=m\Lambda_{im}-im\Lambda_m$. Then $\sigma_i\le0$ and
$$
 Q_{im}(m)=\mathcal D\,e^{-\sigma_i}q_m(im),\qquad
 Q_{im}(2m)=\mathcal D\,e^{-2\sigma_i-i\gamma}q_{2m}(im).
 \tag{4}
$$
Under (2), $Q_{im}(m)\le4\mathcal DH$ and $0\le Q_{im}(m)-Q_{im}(2m)\le4\mathcal DK_H\Delta(m)$.

> **⟨2⟩1.** $\sigma_i\le0$ and (4) hold, and $e^{-\sigma_i}\le4$ under (2).
>
> **Proof.** Use VR0(i) for the pairs $(im,m)$ and $(im,2m)$, and $im\Lambda_{2m}-2m\Lambda_{im}=-2\sigma_i-i\gamma$. The sign of $\sigma_i$ holds because $\Lambda_n/n$ is nonincreasing. The terms in $f$ cancel, so $-\sigma_i=i\kappa_m-\kappa_{im}/i\le i\gamma$. By (3) and $q_{2m}(Mm)\le e^\gamma\tau$,
> $$
> \tau\big(1-e^{-(M-1)\gamma}\big)\le K_H\Delta(m)\le K_H\delta_H\le\tfrac12 .
> $$
> As $\tau\ge1$, $e^{(M-1)\gamma}\le2$ and so $e^{M\gamma}\le4$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The first bound is (4) with $q_m(im)\le\tau\le H$. For the second, factor $\mathcal De^{-\sigma_i}$ from the difference. The remaining bracket is $q_m(im)-e^{-\sigma_i-i\gamma}q_{2m}(im)$. Since $-\sigma_i\ge0$ and $i\le M$, it is at most $\tau-e^{-M\gamma}q_{2m}(Mm)$. Apply (3) and ⟨2⟩1. The difference is nonnegative because $Q_{im}$ is nonincreasing.

**⟨1⟩4.** Assume (2). For every $p$ and $1\le i\le M$ write $y=(\mu/\lambda_{im})^m$ over the eigenvalues $\mu$ of $T_{p,im}$. Then
$$
 \sum y\le4\mathcal DH,\qquad
 \sum_{y\le1/2}y\le8\mathcal DK_H\Delta(m),\qquad
 \#\{y>\tfrac12\}\le R .
$$

**Proof.** The difference in ⟨1⟩3 is the sum of $y(1-y)$ over the joint list with weights at least one. On $y\le\frac12$ use $y\le2y(1-y)$. The first and third claims follow from the first bound of ⟨1⟩3 and the definition of $R$.

**⟨1⟩5. QED.**

**Proof.** The first claim is ⟨1⟩1. Assume (2). The entries of $x_{p,i}(m)$ are $e^{\sigma_i}y\le y$. Among any $R+1$ positions at least one has $y\le\frac12$ by ⟨1⟩4. Sum over that position first, which only overcounts. With $\sum y\le4\mathcal DH$,
$$
 e_{R+1}(x_{p,i}(m))
 \le\Big(\sum_{y\le1/2}y\Big)\frac{(\sum y)^R}{R!}
 \le\frac{8\mathcal DK_H(4\mathcal DH)^R}{R!}\,\Delta(m)
 \le\epsilon_* .
$$
As $h_p=R+1$ for all $p$, $\epsilon_R(m)\le\epsilon_*$. Apply FR2.

### A form with four ordinary traces and no eigenvalue

**Inputs.** Keep the inputs of FR3. For $m\in\mathcal N$ use only
$$
 \mathsf z_1=Z_1(m,m),\quad\mathsf z_2=Z_1(m,2m),\quad\mathsf z_3=Z_1(m,3m),\quad\mathsf z_4=Z_1(2m,2m).
$$
Put $P=\mathsf z_2/\mathsf z_1^2$, $V=\mathsf z_3/\mathsf z_1^3-P^2$ and $U=\mathsf z_4/\mathsf z_1^4$. Write $x_+=\max(x,0)$.

**Output FR3a.** *$V\ge0$. For $H\ge1$ and $m\in\mathcal N$,*
$$
 P\ge1/H,\qquad H^4\big((P^3-U)_++3\sqrt{HV}\big)\le\delta_H
 \tag{5}
$$
*implies (2) for the same $H$ and $m$.*

At given $(H,m)$, (5) is sufficient for (2) and no converse is claimed.

**⟨1⟩1.** For the eigenvalues $\mu_\ell$ of $T_{1,m}$ put $y_\ell=\mu_\ell^m/\mathsf z_1$ and $x=\max_\ell y_\ell$. Then $P=\sum_\ell y_\ell^2\le x$, $V=\sum_\ell y_\ell(y_\ell-P)^2\ge0$ and $x=1/q_m(m)$.

**Proof.** By definition $\sum_\ell y_\ell=1$ and $\mathsf z_3/\mathsf z_1^3=\sum_\ell y_\ell^3$. The last claim uses that $\lambda_m$ is an eigenvalue of $T_{1,m}$, VR0(ii).

**⟨1⟩2. QED.**

**Proof.** Let (5) hold. Then $x\ge P\ge1/H$, so $q_m(m)\le H$. The maximising term gives $V\ge x(x-P)^2$, so $x-P\le\sqrt{V/x}\le\sqrt{HV}$. By (1), and $x^3-P^3\le3(x-P)$ for $0\le P\le x\le1$,
$$
 \Delta(m)=x^{-4}(x^3-U)\le H^4\big((P^3-U)_++3\sqrt{HV}\big)\le\delta_H .
$$

## 3. Equivalence and the separation of levels

**Levels.** Lists include all multiplicities. A positive eigenvalue $\mu$ of $T_{p,n}$ has the level $E=n\log(\lambda_n/\mu)$, and a zero eigenvalue has the level $+\infty$.

**Output FR4.** *Let data (F) be given on $\mathcal N$. The following are equivalent.*

1. *Some doubling orbit in $\mathcal N$ is summable.*
2. *Every doubling orbit in $\mathcal N$ is summable.*
3. *For some rank bounds $(R_p)$ and some $m\in\mathcal N$, $\epsilon_R(m)\le\epsilon_*$.*
4. *For some $H\ge1$ and some $m\in\mathcal N$, (2) holds.*
5. *For some $H\ge1$ and some $m\in\mathcal N$, (5) holds.*

*Under these conditions there is one vector $v=Cv$ of nonnegative integers with $v_1\ge1$, and there are $c,C'>0$ and $n_*\in\mathcal N$, depending on the family, such that at every $n\ge n_*$ in $\mathcal N$ and in every puncture $p$:*

- *exactly $v_p$ eigenvalues of $T_{p,n}$ satisfy $0\le E\le C'e^{-cn}$;*
- *all others, including a possible kernel, satisfy $E\ge cn$. So their **unscaled** deficits $\log(\lambda_n/\mu)$ are at least $c$.*

*Also $\kappa_n\le C'e^{-cn}$ for $n\ge n_*$. For all $0<s_0<s_1<\infty$ there are $c',C''>0$, which may depend on $s_0,s_1$ while $n_*$ does not, with*
$$
 \max_p\sup_{s_0\le s\le s_1}|W_{p,n}(sn)-v_p|\le C''e^{-c'n}
 \quad(n\in\mathcal N,\ n\ge n_*).
 \tag{6}
$$
*For suitable fixed rank bounds, and for every fixed $H>v_1$, the tests in 3–5 hold with **strict** inequality at every sufficiently large size. This concerns one family at a time.*

The numbers $n_*$, $c$ and $C'$ are not computed.

**⟨1⟩1.** Let one orbit $\mathcal O$ be summable. Then $\kappa_n\to0$ on $\mathcal N$, and there is one vector $v=Cv$ of nonnegative integers with $v_1\ge1$ such that $W_{p,n}(sn)\to v_p$ as $n\to\infty$ in $\mathcal N$, uniformly for $s$ in each compact subinterval of $(0,\infty)$.

> **⟨2⟩1.** The claims hold for $n\in\mathcal O$.
>
> **Proof.** HF4(i) gives $\kappa_n\to0$. HF4(iii) gives the vector $v$ and the limits at all dyadic aspects. Bracket a compact interval by two dyadic aspects and use that $t\mapsto W_{p,n}(t)$ is nonincreasing.
>
> **⟨2⟩2.** $\kappa_n\to0$ on $\mathcal N$.
>
> **Proof.** Take $r\in\mathcal O$ with $r\le n<2r$. Then $\kappa_n=na_n\le2ra_r=2\kappa_r$, since $a_n$ is nonincreasing on $\mathcal N$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** For $s\in[s_0,s_1]$ and large $n\in\mathcal N$ choose $r\in\mathcal O$ with $r\le sn<2r$. For $l=r$ and $l=2r$ (Turn) gives
> $$
> W_{p,n}(l)=e^{na_l-la_n}\sum_yC_{py}W_{y,l}(n).
> \tag{7}
> $$
> The ratios $n/l$ and $l/n$ stay in a fixed compact subset of $(0,\infty)$. So $na_l-la_n=(n/l)\kappa_l-(l/n)\kappa_n\to0$ uniformly by ⟨2⟩1–2, and the sum tends uniformly to $(Cv)_p=v_p$ by ⟨2⟩1. Bracket $W_{p,n}(sn)$ by the values at $l=r,2r$.

**⟨1⟩2.** Under the hypothesis of ⟨1⟩1, for each fixed $i\ge1$ and $p$ the list $x_{p,i}(m)$ has, at every late $m\in\mathcal N$, exactly $v_p$ entries above $\frac12$. These entries tend to one and the sum of all others tends to zero.

**Proof.** For $k=1,2$ the $k$th power sum of $x_{p,i}(m)$ equals
$$
 \exp\big(k(\kappa_{im}/i-i\kappa_m)\big)\,W_{p,im}(km).
$$
Both tend to $v_p$ by ⟨1⟩1. Their difference is $\sum x(1-x)$. For $x>\frac12$ use $1-x\le2x(1-x)$ and for $x\le\frac12$ use $x\le2x(1-x)$. So the number of entries above $\frac12$ tends to $v_p$. It is an integer and hence eventually equal to $v_p$.

**⟨1⟩3.** The five conditions are equivalent, with the stated strict inequalities at late sizes.

> **⟨2⟩1.** Condition 1 gives strict tests 3, 4 and 5 at every late size.
>
> **Proof.** *Test 3.* Choose $R_p=v_p$, which is allowed since $v_1\ge1$. For the finitely many $i\le M$, ⟨1⟩2 applies. Any $v_p+1$ positions contain one with entry at most $\frac12$, so $e_{v_p+1}(x_{p,i})\le\big(\sum_{x\le1/2}x\big)(\sum x)^{v_p}/v_p!\to0$, also for $v_p=0$. Hence $\epsilon_R(m)\to0$. *Test 4.* Fix $H>v_1$. By ⟨1⟩1 and $0\le\gamma_m\le2\kappa_m$, $q_m(m)\to v_1$ and $\Delta(m)\to0$. *Test 5.* By ⟨1⟩1 at the aspects $1,2,3$ and $e^{-2\gamma_m}\to1$, $P,V,U$ tend to $1/v_1,\,0,\,1/v_1^3$. This gives the strict inequalities for the same $H$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** 5 implies 4 by FR3a, and 4 implies 3 by FR3. Under 3, the first bound of FR2 (6) holds at all $n\ge m$ in $\mathcal N$, and $\gamma_n\le2\kappa_n$. So every orbit is summable, which is 2. Finally 2 implies 1, since $\mathcal N$ contains an orbit.

**⟨1⟩4.** Under any of the conditions, $\kappa_n\le C'e^{-cn}$ on $\mathcal N$ for suitable constants. Moreover, for a possibly smaller $c>0$,
$$
 q_n(n)\ge v_1-O(e^{-cn})\qquad(n\in\mathcal N).
 \tag{8}
$$

**Proof.** The first claim is FR2 (6) with ⟨1⟩3, after enlarging $C'$ for finitely many $n$. For $r\in\mathcal N$, VR0(i) gives
$$
 q_{2r}(2r)\le Q_{2r}(r)/\mathcal D=e^{\gamma_r}q_r(2r)\le e^{2\kappa_r}q_r(r).
$$
Iterate along the orbit from $r=n$ and take the limit by ⟨1⟩1. So $q_n(n)\ge v_1\exp\big(-2\sum_{j\ge0}\kappa_{2^jn}\big)$. The sum is $O(e^{-cn})$, using $2^j\ge j+1$.

**⟨1⟩5.** Under any of the conditions, (6) holds, first on one orbit and then on $\mathcal N$. Here $n_*\in\mathcal N$ may be any size chosen independently of $s_0,s_1$.

> **⟨2⟩1.** Let $m$ be a late size at which test 3 holds with $R_p=v_p$, and $m_j=2^jm$. The sum of the entries at most $\frac12$ in $x_{p,1}(m_j)$ is exponentially small in $m_j$.
>
> **Proof.** By ⟨1⟩2 exactly $v_p$ entries exceed $\frac12$ if $m$ is late enough. Each entry at most $\frac12$, times the product of these $v_p$ entries, is a term of $e_{v_p+1}$. The product is at least $2^{-v_p}$, and the empty product is one. So the sum is at most $2^{v_p}\epsilon_R(m_j)$. Apply FR2 (5).
>
> **⟨2⟩2.** The sum of $1-x$ over the entries $x>\frac12$ of $x_{p,1}(m_j)$ is also exponentially small in $m_j$.
>
> **Proof.** Sum over $p$ with the weights $d_p$. The weighted number of entries above $\frac12$ is $\sum_pd_pv_p=\mathcal Dv_1$, by the first row of $v=Cv$. The weighted sum of **all** entries is $Q_{m_j}(m_j)=\mathcal Dq_{m_j}(m_j)\ge\mathcal Dv_1-O(e^{-cm_j})$ by (8). Subtract the sums of ⟨2⟩1. All deficits are nonnegative and all weights at least one.
>
> **⟨2⟩3.** For each compact $[s_0,s_1]\subset(0,\infty)$, $W_{p,n}(sn)-v_p$ is exponentially small in $n=m_j$, uniformly for $s\in[s_0,s_1]$.
>
> **Proof.** On $[\frac12,1]$ the functions $x\mapsto x^s$ have derivatives bounded uniformly in these $s$. Use ⟨2⟩2 for the entries above $\frac12$. For the others
> $$
> \sum_{x\le1/2}x^s\le\Big(\max_{x\le1/2}x\Big)^{s_0/2}\sum_xx^{s_0/2},
> $$
> and an empty sum is zero. The first factor is exponentially small by ⟨2⟩1. The second is $W_{p,n}(s_0n/2)$, which is bounded by ⟨1⟩1.
>
> **⟨2⟩4.** There is $n_1=n_1(s_0,s_1)\ge n_*$ such that (6) holds for all $n\ge n_1$ in $\mathcal N$.
>
> **Proof.** Repeat ⟨1⟩1 ⟨2⟩3 with $\mathcal O=\{m_j\}$ for all $n$ with $s_0n\ge m$. The sizes $l=r,2r$ lie in $[s_0n/2,2s_1n]$. In (7) the exponential differs from one by an exponentially small term by ⟨1⟩4, and the sum differs from $v_p$ by an exponentially small term by ⟨2⟩3.
>
> **⟨2⟩5.** (R1) For $n\in\mathcal N$ with $n_*\le n<n_1$ and $s\in[s_0,s_1]$, $0\le W_{p,n}(sn)\le W_{p,n}(s_0n)<\infty$.
>
> **Proof.** The trace is nonincreasing in the time and the spaces are finite dimensional.
>
> **⟨2⟩6. QED.** (R1)
>
> **Proof.** There are finitely many such $n$ and $p$. If there are any, replace $C''$ in ⟨2⟩4 by its maximum with $e^{c'n_1}\max_{p,\,n_*\le n<n_1}\big(W_{p,n}(s_0n)+v_p\big)$. This absorbs them, since $e^{c'n}\le e^{c'n_1}$ for $n<n_1$.

**⟨1⟩6.** The statements on the levels hold.

**Proof.** Apply ⟨1⟩5 with $[s_0,s_1]=[1,2]$ and subtract the traces at $s=1$ and $s=2$. As in ⟨1⟩2, the sum of the entries at most $\frac12$ and the sum of $1-x$ over the entries above $\frac12$ in $x_{p,1}(n)$ are exponentially small. At late sizes exactly $v_p$ entries exceed $\frac12$. With $x=(\mu/\lambda_n)^n$ one has $E=-\log x$. For $x\ge\frac12$ use $-\log x\le2(1-x)$. An entry at most $\frac12$ is at most a constant times $e^{-c''n}$ for some $c''>0$, so $E\ge cn$ after decreasing $c$ and taking $n$ large. A zero eigenvalue has $E=\infty$. This fixes $n_*$. The $v_p$ large entries may be tied.

**⟨1⟩7. QED.**

**Proof.** The equivalence and the strict tests are ⟨1⟩3. The vector is that of ⟨1⟩1. The bound on $\kappa_n$ is ⟨1⟩4, the levels are ⟨1⟩6, and (6) is ⟨1⟩5 with the $n_*$ fixed in ⟨1⟩6.

**What the cluster statement does not say.** It allows any $v_1\ge1$ and ties, and gives no information on how the levels split inside the cluster. The first late size is not effective, because HF4 is not. No spatial or local statement about the $\sum_pv_p$ low vectors is made.
