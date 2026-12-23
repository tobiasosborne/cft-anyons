# What does the heat at one size decide along a doubling orbit?

*23 December 2026. PR162, outputs HF0–HF6, HF9 and HF10, by Claude Opus 5.6. HF9, HF10 and the sharp forms in HF5(iii) and HF6 come from a second, independent Claude Opus 5.6 module, see [Provenance](README.md#provenance). [Guide, scope and limitations](README.md) · [Local rules HF7–HF8](local-rules.md)*

**Question.** [PR156](../casimir-floor/proof.md) controls the scaled finite-size number $\kappa_n$ of an exactly turned orbit when the heat is bounded at every size. What remains if no heat bound is assumed?

**Answer.** The heat and $\kappa$ at one size suffice for a one-sided decision. If the heat at one size is at most $\bar w$ and $\kappa$ there is below a threshold $\theta_1(\mathcal C,\bar w)$, then the heat stays bounded at all later sizes and $\kappa$ decays faster than every power. In a compact continuous family the selection of a non-summable member needs no heat bound. The selection of a member with a **constant floor** has a sufficient criterion that uses one common bound on the past heat of the witnesses, that is at the sizes up to that of each witness.

**Mechanism.** The turn alone bounds the growth of the heat by the values of $\kappa$. So a small $\kappa_n$ carries the heat bound from size $n$ to sizes of order $n/\kappa_n$, and these are the sizes that the compactness argument of PR156 uses.

## 1. Inputs and notation

**Category.** $\mathcal C$ is an arbitrary unitary fusion category with more than one simple object. The label $p$ runs over the simple objects of $Z(\mathcal C)$, with $d_p\ge1$, $d_1=1$ and $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2\ge2$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Data (F).** As in [PR156 §1](../casimir-floor/proof.md#1-inputs-and-notation), on one orbit $\mathcal N=\{\nu2^k:k\ge0\}$. For $n\in\mathcal N$ and each $p$, $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, possibly zero, and $T_n=\bigoplus_pT_{p,n}\ne0$. With $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ for real $m>0$ and $0^m=0$,
$$
 \textbf{(Turn)}\qquad Z(n,m)=C\,Z(m,n)\qquad(n,m\in\mathcal N).
$$
**(Heat)** means $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$ for the orbit at hand. It is **not** an input. Where it is used it has been proved first.

**Notation.** $\lambda_n=\lVert T_n\rVert=e^{\Lambda_n}$, $J=\sum_pd_pZ_p$, $q_n(m)=\lambda_n^{-m}Z_1(n,m)$, $Q_n(m)=\lambda_n^{-m}J(n,m)$, $\gamma_n=2n\Lambda_n-n\Lambda_{2n}$, and $1+\varepsilon_n=\lambda_n^{-n/2}Z_1(n/2,n)$ for $n\in2\mathcal N$. A positive eigenvalue $\mu$ of $T_{p,n}$ has the level $e=n(\Lambda_n-\log\mu)\ge0$ and the weight $w_e=d_p\ge1$. $L_n$ is the list of all levels and $L^1_n$ the list of unit levels, with multiplicity.

| Imported result | Statement used |
|---|---|
| [VR0(i)](../vacuum-return/closed.md#1-families-of-transfers) | $J(n,m)=\mathcal D\,Z_1(m,n)$ and $Z_p\le d_pZ_1$ |
| VR0(ii), (iii) | $\lambda_n$ is an eigenvalue of $T_{1,n}$, so $0\in L^1_n$ and $q_n\ge1$. Also $\Lambda_{2n}\le2\Lambda_n$ |
| [VR3(i)](../vacuum-return/doubling.md#1-the-inequality) (2) | $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)$ and $1+\varepsilon_n=Q_n(n/2)/\mathcal D$ |
| [VR4](../vacuum-return/limits.md#1-the-set-of-limits) | The coordinates $x_k$, the shift $S$ and the set $\Omega$ of closed limits, on orbits with (Heat) |
| [CF1](../casimir-floor/proof.md#3-cf1-rigidity-of-two-sided-exponential-sums) | Rigidity of two-sided exponential sums |
| [CF3](../casimir-floor/proof.md#5-cf3-the-floor), [CF4(ii)](../casimir-floor/proof.md#6-cf4-the-closed-limits-in-the-two-cases), [CF5(iv)](../casimir-floor/proof.md#7-cf5-compact-families) | The dichotomy, the limits under (Decay), and the trace ratios in a compact family, only after (Heat) has been proved |

CF0 and CF2 are not invoked as theorems. §4 follows the argument of CF2 step by step. The word *summable* refers only to the series $\sum_k\gamma_{\nu2^k}$.

**Convergence of lists.** In §4 and §9 lists are ordered increasingly and a missing rank is padded with the entry $+\infty$ and the weight $1$. A sequence of lists converges if every rank converges in the extended line and the weight is eventually constant at each rank with a finite limit. The limit list consists of the finite limits.

## 2. HF0. Convexity and the bulk limit

**Output HF0.** *For all data (F):*

*(i) for $s<t<r$ in $\mathcal N$, $(r-s)\Lambda_t\le(r-t)\Lambda_s+(t-s)\Lambda_r$;*

*(ii) $f=\lim_{n\in\mathcal N}\Lambda_n/n$ exists and is **finite**, $\Lambda_n/n$ is nonincreasing, and $f\ge(\Lambda_t-\Lambda_s)/(t-s)$ for all $s<t$ in $\mathcal N$;*

*(iii) $\kappa_n:=n(\Lambda_n-fn)$ satisfies $\kappa_n\ge0$, $\kappa_n/n$ is nonincreasing, $\kappa_{2n}\le2\kappa_n$, $\gamma_n=2\kappa_n-\frac12\kappa_{2n}$ and*
$$
\tfrac12\gamma_n\le\kappa_n\le\gamma_n,\qquad\kappa_{2n}\le2\gamma_n\le2\log(1+\varepsilon_{2n}).\tag{1}
$$

**⟨1⟩1.** For each $m\in\mathcal N$, $\frac1N\log Z_1(N,m)\to\Lambda_m$ as $N\to\infty$ in $\mathcal N$.

**Proof.** By VR0(i), $Z_1(N,m)=\mathcal D^{-1}J(m,N)=\mathcal D^{-1}\sum_pd_p\operatorname{Tr}T_{p,m}^N$. This is a finite sum with positive weights, and its largest eigenvalue is $\lambda_m>0$.

**⟨1⟩2.** (i) holds.

**Proof.** Fix $N$. Over the positive eigenvalues $\mu$ of $T_{1,N}$, which exist by VR0(ii), $m\mapsto\log\sum_\mu\mu^m$ is convex in real $m>0$ by Hölder. Write the inequality at $s<t<r$, divide by $N$ and use ⟨1⟩1.

**⟨1⟩3.** (ii) holds.

**Proof.** By VR0(iii) $\Lambda_n/n$ is nonincreasing on $\mathcal N$, so $f$ exists in $[-\infty,\infty)$. Fix $s$. By (i) the slope $(\Lambda_r-\Lambda_s)/(r-s)$ is nondecreasing in $r>s$. Its limit as $r\to\infty$ is $f$, because $\Lambda_s$ is finite. So $f$ is at least the slope at $r=t$, which is finite since $T_s,T_t\ne0$.

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** $\kappa_n\ge0$, $\kappa_n/n$ is nonincreasing, and $\gamma_n=2\kappa_n-\frac12\kappa_{2n}$.
>
> **Proof.** The first claim is $\Lambda_n/n\ge f$. As $\kappa_n/n=\Lambda_n-fn$, the second is (ii) for $s<t$. The third is algebra.
>
> **⟨2⟩2.** $\kappa_{2n}\le2\gamma_n$.
>
> **Proof.** By (ii) with $s=n$, $t=2n$, $fn\ge\Lambda_{2n}-\Lambda_n$. So $\kappa_{2n}=2n(\Lambda_{2n}-2fn)\le2n(2\Lambda_n-\Lambda_{2n})=2\gamma_n$.
>
> **⟨2⟩3. QED.** By ⟨2⟩1, $\gamma_n\le2\kappa_n$. By ⟨2⟩1–2, $\kappa_n=\frac12\gamma_n+\frac14\kappa_{2n}\le\gamma_n$. The last bound in (1) is VR3(2) with $q_n\ge1$.

**⟨1⟩5. QED.** Steps ⟨1⟩2–4.

**Relation to earlier results.** Convexity of the pressure in the length is known for the bonds of [PR49 §2](../variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences) by the same argument. By (1), $\kappa_n$ is known up to a factor two from the two norms $\lambda_n,\lambda_{2n}$, without the bulk limit.

## 3. HF1. The growth of the heat

For $n,m\in\mathcal N$ put $W(n,m)=e^{-fnm}Z_1(n,m)$ and $w_n=\log W(n,n)$. Since $\mu^me^{-fnm}=e^{\frac mn(\kappa_n-e)}$ for an eigenvalue $\mu$ at size $n$ with level $e$, VR0(i) gives
$$
W(n,m)=\sum_{e\in L^1_n}e^{\frac mn(\kappa_n-e)}=\mathcal D^{-1}\sum_{e\in L_m}w_e\,e^{\frac nm(\kappa_m-e)} .\tag{2}
$$

**Output HF1.** *For all data (F):*

*(i) if $n\le n'$ and $m\le m'$ in $\mathcal N$, then $W(n',m')\le W(n,m)\exp\big(\frac{n'-n}m\kappa_m+\frac{m'-m}{n'}\kappa_{n'}\big)$;*

*(ii) $w_n\ge\kappa_n\ge0$, and for all $i\ge0$*
$$
w_{2^in}\le w_n+2\sum_{0\le j<i}\kappa_{2^jn}\le w_n+2(2^i-1)\kappa_n ;\tag{3}
$$
*(iii) $\log(1+\varepsilon_{2n})\le w_n+\kappa_n$ and $w_{2n}\le3\log(1+\varepsilon_{2n})$. So (Heat) holds on the orbit if and only if $\sup_{n\in\mathcal N}w_n<\infty$.*

**⟨1⟩1.** (i) holds.

**Proof.** Raise $n$ to $n'$ at fixed $m$. In the second form of (2) each exponent changes by $\frac{n'-n}m(\kappa_m-e)\le\frac{n'-n}m\kappa_m$. Then raise $m$ to $m'$ at fixed $n'$ in the first form, where each exponent changes by at most $\frac{m'-m}{n'}\kappa_{n'}$.

**⟨1⟩2.** (ii) holds.

**Proof.** $0\in L_n^1$ gives $W(n,n)\ge e^{\kappa_n}$. By (i) and HF0(iii), $w_{2n}\le w_n+\kappa_n+\frac12\kappa_{2n}\le w_n+2\kappa_n$. Iterate, and use $\kappa_{2^jn}\le2^j\kappa_n$.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** $1+\varepsilon_{2n}=W(n,2n)\,e^{-\kappa_{2n}/2}$.
>
> **Proof.** By definition $1+\varepsilon_{2n}=e^{-n\Lambda_{2n}}Z_1(n,2n)$, and $n\Lambda_{2n}=2fn^2+\frac12\kappa_{2n}$.
>
> **⟨2⟩2.** The two inequalities hold.
>
> **Proof.** By (i), $W(n,2n)\le W(n,n)e^{\kappa_n}$, which gives the first. Also by (i), $W(2n,2n)\le W(n,2n)e^{\kappa_{2n}/2}=(1+\varepsilon_{2n})e^{\kappa_{2n}}$. Use $\kappa_{2n}\le2\log(1+\varepsilon_{2n})$ from (1).
>
> **⟨2⟩3. QED.** If $\sup w_n<\infty$ then $\kappa_n\le w_n$ is bounded and ⟨2⟩2 gives (Heat). Conversely ⟨2⟩2 bounds $w_n$ for $n\in2\mathcal N$, and $w_\nu$ is finite.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

**Consequence.** If $\kappa_n\le K$ for all $n\in\mathcal N$, then $W(2^i\nu,2^i\nu)\le e^{w_\nu}e^{2Ki}$, a power of the size. This is no bound on the heat. The bonds of [PR140](../gap-heat/README.md) are not exactly self-turned, so there is no conflict with the degeneracies there.

## 4. HF2. The return estimate with a finite window of heat

**Output HF2.** *Let $\mathcal C$, $\bar w\in[0,\infty)$ and a sequence $c=(c_a)_{a\ge1}$, $c_a\ge1$, be given. There are $\theta\in(0,1]$ and $M\in\mathbb N$, depending only on $\mathcal C,\bar w,c$, with the following property. For **all** data (F) and **all** $n$ with $2^{-M}n\in\mathcal N$: if $w_{2^{-a}n}\le\bar w$ for **every** $0\le a\le M$ and $\kappa_n\le\theta$, then*
$$
\kappa_n\le\max_{1\le a\le M}\frac{\kappa_{2^{-a}n}}{c_a} .\tag{4}
$$

The hypothesis concerns the size $n$ and its $M$ predecessors. Nothing is assumed about the heat at sizes above $n$ or below $2^{-M}n$. The argument is that of [CF2](../casimir-floor/proof.md#4-cf2-the-return-estimate), with (3) in place of (Heat).

**⟨1⟩1.** Suppose the claim is false for some $\mathcal C,\bar w,c$. Then for every $i\ge1$ there are data $(F_i)$ on an orbit $\mathcal N_i$ and a size $n_i$ with $2^{-i}n_i\in\mathcal N_i$, such that $w_{2^{-a}n_i}\le\bar w$ for $0\le a\le i$, $0<\theta_i:=\kappa_{n_i}\le1/i$, and $\kappa_{2^{-a}n_i}<c_a\theta_i$ for $1\le a\le i$.

**Proof.** The pair $\theta=1/i$, $M=i$ fails. Failure of (4) means $\kappa_{n_i}>\kappa_{2^{-a}n_i}/c_a\ge0$ for every $1\le a\le i$.

**⟨1⟩2.** Write $1/\theta_i=2^{J_i}s_i$ with $J_i\in\mathbb Z$ and $s_i\in[1,2)$. Then $J_i\to\infty$. For $\sigma=2^u$, $\rho=2^v$ with $u,v\in\mathbb Z$ put $m=2^un_i$ and $t=2^{J_i+v}n_i$. Both lie in $\mathcal N_i$ for $i\ge i_0(\sigma,\rho)$. With
$$
Y=\frac{s_i\theta_i}\rho(e-\kappa_t)\ \ (e\in L_t),\qquad X=\frac{e-\kappa_m}{\sigma s_i\theta_i}\ \ (e\in L^1_m)
$$
*one has*
$$
\Phi_i(\sigma,\rho):=\mathcal D\,W(m,t)=\sum_{e\in L_t}w_e\,e^{-\sigma Y}=\mathcal D\sum_{e\in L^1_m}e^{-\rho X}.\tag{5}
$$
*The list of $Y$ depends only on $\rho,i$, and that of $X$ only on $\sigma,i$.*

**Proof.** $m\in\mathcal N_i$ if $i\ge|u|$, and $t\in\mathcal N_i$ if $J_i+v\ge0$. Also $t/m=2^{J_i}\rho/\sigma=\rho/(\sigma s_i\theta_i)$. Insert this in (2) for $W(m,t)$.

**⟨1⟩3.** For each $\sigma$ there is $i_1(\sigma)$ with $w_m\le\bar w+1$ for $i\ge i_1(\sigma)$.

**Proof.** For $u\le0$ and $i\ge|u|$ this is ⟨1⟩1. For $u>0$, (3) from $n_i$ gives $w_m\le\bar w+2^{u+1}\theta_i$, and $\theta_i\to0$.

**⟨1⟩4.** The least $X$ is $-K_i(\sigma)$ with $K_i(\sigma)=\kappa_m/(\sigma s_i\theta_i)$. For $i\ge i_0(\sigma)$, $0\le K_i(\sigma)\le\bar K(\sigma)$, where $\bar K(2^{-a})=2^ac_a$ for $a\ge1$ and $\bar K(\sigma)=1$ for $\sigma\ge1$. Moreover $K_i(1)=1/s_i>\frac12$. For $i\ge i_0'(\rho)$ every $Y$ is at least $-\theta_i$.

**Proof.** $0\in L^1_m$. For $\sigma=2^{-a}$ use $\kappa_m<c_a\theta_i$ from ⟨1⟩1, and for $\sigma\ge1$ use $\kappa_m\le\sigma\theta_i$ from HF0(iii). If $t\ge n_i$, HF0(iii) gives $\kappa_t\le(t/n_i)\theta_i=\rho/s_i$, so $Y\ge-\frac{s_i\theta_i}\rho\kappa_t\ge-\theta_i$.

**⟨1⟩5.** After passing to one subsequence in $i$, for every $\sigma$ the list of $X$ converges. The limit list has $k(\sigma)$ entries $X_j(\sigma)\in\mathbb R$ with $1\le k(\sigma)\le e^{\bar w+1}$. For all $\sigma,\rho$, $\Phi_i(\sigma,\rho)\to\mathcal D\sum_{j\le k(\sigma)}e^{-\rho X_j(\sigma)}$.

> **⟨2⟩1.** For $i\ge i_2(\sigma,\rho)$, $\sum_{e\in L^1_m}e^{-\rho X}\le e^{\bar w+1}e^{\rho\bar K(\sigma)}$.
>
> **Proof.** The sum is $e^{\rho K_i(\sigma)}\sum_{L^1_m}e^{-\frac tme}$. For large $i$, $t\ge m$. So the last sum is at most $\sum_{L^1_m}e^{-e}=e^{w_m-\kappa_m}\le e^{\bar w+1}$ by (2) and ⟨1⟩3.
>
> **⟨2⟩2.** For all $\sigma$ and $x\in\mathbb R$, at most $\lfloor e^{\bar w+1}\rfloor$ entries satisfy $X\le x$ once $i\ge i_3(\sigma,x)$.
>
> **Proof.** By ⟨2⟩1 the number is at most $e^{\rho x}e^{\bar w+1}e^{\rho\bar K(\sigma)}$ for each dyadic $\rho$ and $i\ge i_2(\sigma,\rho)$. Fix one $\rho$ so small that this is less than $\lfloor e^{\bar w+1}\rfloor+1$.
>
> **⟨2⟩3.** The lists of $X$ converge on one subsequence, for all $\sigma$, with $1\le k(\sigma)\le\lfloor e^{\bar w+1}\rfloor$.
>
> **Proof.** For large $i$ all ranks lie in the compact interval $[-\bar K(\sigma),\infty]$. Extract limits of the first $\lfloor e^{\bar w+1}\rfloor$ ranks, diagonally over the countably many $\sigma$. Later ranks tend to $\infty$ by ⟨2⟩2. The first limit is finite, because the first rank is $-K_i(\sigma)\in[-\bar K(\sigma),0]$.
>
> **⟨2⟩4. QED.** Fix $(\sigma,\rho)$ and a cutoff $x>0$ that is not one of the finite limits. The entries below $x$ are finitely many ranks, which converge. By ⟨2⟩1 at $\rho/2$, the entries with $X>x$ contribute at most $e^{-\rho x/2}e^{\bar w+1}e^{\rho\bar K(\sigma)/2}$ to the sum for large $i$. Let $i\to\infty$ and then $x\to\infty$.

**⟨1⟩6.** After a further subsequence, for every $\rho$ the list of $Y$ converges. The limit is a locally finite list $Y_l(\rho)\ge0$ with weights $w_l(\rho)\in\{d_p\}\subset[1,\infty)$, and $\Phi_i(\sigma,\rho)\to\sum_lw_l(\rho)e^{-\sigma Y_l(\rho)}<\infty$ for all $\sigma$.

> **⟨2⟩1.** $\Phi_i(\sigma,\rho)$ is bounded in $i$ at each $(\sigma,\rho)$, and at most $e^y\Phi_i(1,\rho)$ entries satisfy $Y\le y$.
>
> **Proof.** The first claim is ⟨1⟩5. It uses the $X$ side only, so no heat bound at size $t$ is needed. The second follows from (5) at $\sigma=1$ and $w_e\ge1$.
>
> **⟨2⟩2.** The lists of $Y$ converge on one subsequence, for all $\rho$, to locally finite lists in $[0,\infty)$.
>
> **Proof.** By ⟨1⟩4 all ranks lie in $[-\theta_i,\infty]\subset[-1,\infty]$ for large $i$, and the weights lie in a finite set. Extract diagonally over ranks and $\rho$. Finite limits are nonnegative as $\theta_i\to0$. At most $\limsup_ie^{y+1}\Phi_i(1,\rho)$ of them are at most $y$, by ⟨2⟩1 at $y+1$.
>
> **⟨2⟩3. QED.** Fix $(\sigma,\rho)$ and a cutoff $y>0$ that is not a finite limit. By ⟨2⟩2 the entries below $y$ are boundedly many and converge with their weights. Those with $Y>y$ contribute at most $e^{-\sigma y/2}\Phi_i(\sigma/2,\rho)$, which is bounded by a constant times $e^{-\sigma y/2}$. Let $i\to\infty$ and then $y\to\infty$.

**⟨1⟩7. QED.** By ⟨1⟩5–6 the limits satisfy the inputs of CF1 with $\mathcal W=\{d_p\}$. So $X_j(1)\ge0$ for all $j$. But $\min_jX_j(1)=-\lim_iK_i(1)\le-\frac12$ by ⟨1⟩4. This is a contradiction.

## 5. HF3. One size decides

**Output HF3.** *For every $\mathcal C$ and $\bar w\in[0,\infty)$ there are $\theta_1=\theta_1(\mathcal C,\bar w)\in(0,1]$, $M\in\mathbb N$ and $A_r<\infty$ for $r\in\mathbb N$, depending only on $\mathcal C$ and $\bar w$ (and $r$), with the following property. Let data (F) satisfy, at **one** size $m\in\mathcal N$,*
$$
w_m\le\bar w\quad\text{and}\quad\kappa_m\le\theta_1 .\tag{6}
$$
*Then for all $i\ge0$ and $r\in\mathbb N$*
$$
w_{2^im}\le\bar w+1,\qquad\kappa_{2^im}\le\min\big(2^{2-\lceil i/M\rceil},\,A_r2^{-ri}\big).
$$
*Condition (6) follows from $\log q_m(m)+\gamma_m\le\bar w$ and $\gamma_m\le\theta_1$, which involve only the sizes $m$ and $2m$.*

**⟨1⟩1.** Let $\theta,M$ be the constants of HF2 for $\bar w+1$ and $c_a\equiv2$, with $M\ge1$. Put $\eta=\min\big(\frac\theta2,\frac1{4M+2}\big)$, $\theta_1=2^{-M}\eta$, $b(j)=\eta$ for $0\le j\le M$, and $b(j)=\eta2^{-\lceil(j-M)/M\rceil}$ for $j>M$. Then $b$ is nonincreasing, $b(j)=\frac12b(j-M)$ for $j>M$, and $\sum_{j\ge0}b(j)\le\frac12$.

**Proof.** For $M<j\le2M$, $b(j)=\frac\eta2$ and $b(j-M)=\eta$. For $j>2M$ the ceiling drops by one from $j$ to $j-M$. The sum is $(M+1)\eta+M\eta\sum_{l\ge1}2^{-l}=(2M+1)\eta\le\frac12$.

**⟨1⟩2.** Write $\kappa(j)=\kappa_{2^jm}$ and $w(j)=w_{2^jm}$. Under (6), $\kappa(j)\le b(j)$ and $w(j)\le\bar w+1$ for all $j\ge0$.

> **⟨2⟩1.** If $\kappa(l)\le b(l)$ for all $l<j$, then $w(j)\le\bar w+1$.
>
> **Proof.** By (3), $w(j)\le\bar w+2\sum_{l<j}b(l)\le\bar w+1$.
>
> **⟨2⟩2.** $\kappa(j)\le b(j)$ for $j\le M$.
>
> **Proof.** $\kappa(j)\le2^j\theta_1\le\eta$ by HF0(iii).
>
> **⟨2⟩3.** Let $j>M$ and suppose $\kappa(l)\le b(l)$ for all $l<j$. Then $\kappa(j)\le b(j)$.
>
> **Proof.** $\kappa(j)\le2\kappa(j-1)\le2\eta\le\theta$. By ⟨2⟩1, applied at $j$ and at each $l<j$, $w(j-a)\le\bar w+1$ for $0\le a\le M$. The size $2^{j-M}m$ lies in $\mathcal N$. So HF2 applies at $2^jm$ and gives $\kappa(j)\le\frac12\max_{1\le a\le M}b(j-a)=\frac12b(j-M)=b(j)$.
>
> **⟨2⟩4. QED.** Induction on $j$ by ⟨2⟩2–3 and then ⟨2⟩1.

**⟨1⟩3.** $\kappa(j)\le2^{2-\lceil j/M\rceil}$.

**Proof.** For $j>M$, $b(j)=\eta2^{1-\lceil j/M\rceil}$. For $j\le M$ the claimed bound is at least $2$. Use $\eta\le1$.

**⟨1⟩4.** $\kappa(j)\le A_r2^{-rj}$ with $A_r$ depending on $\mathcal C,\bar w,r$ only.

**Proof.** Let $\theta',M'$ be the constants of HF2 for $\bar w+1$ and $c_a=2^{ra}$. Let $j_r\ge M'$ be the least index with $b(j)\le\theta'$ for all $j\ge j_r$. By ⟨1⟩2, HF2 applies at $2^jm$ for $j\ge j_r$. So $u(j)=2^{rj}\kappa(j)$ satisfies $u(j)\le\max_{1\le a\le M'}u(j-a)$. Hence $u(j)\le\max_{l<j_r}u(l)$ for all $j\ge j_r$. As $\kappa(l)\le1$, all $u(j)$ are at most $2^{rj_r}=:A_r$.

**⟨1⟩5. QED.** Steps ⟨1⟩2–4. For the last sentence, $\kappa_m\le\gamma_m$ by (1) and $w_m=\log q_m(m)+\kappa_m$ by (2).

## 6. HF4. Summable and non-summable orbits

**Definition.** An orbit with data (F) is *summable* if $\sum_{k\ge0}\gamma_{\nu2^k}<\infty$, and *non-summable* otherwise. By (1) this is the same condition on $\kappa$. **Non-summable means nothing more.** We do not infer from it a positive lower bound on $\kappa_n$, bounded heat or criticality.

**Output HF4.** *For all data (F):*

*(i) These are equivalent. (a) (6) holds at some $m\in\mathcal N$ for some $\bar w<\infty$. (b) The orbit is summable. (c) $\sup_{n\in\mathcal N}w_n<\infty$ and $\kappa_n\to0$.*

*(ii) If the orbit is non-summable, then $\kappa_n>\theta_1(\mathcal C,w_n)$ for every $n\in\mathcal N$. If in addition $\sup_nw_n=\bar w<\infty$, then $\kappa_n>\theta_1(\mathcal C,\bar w)$ for every $n\in\mathcal N$.*

*(iii) If the orbit is summable, there is one vector $v\in\mathbb Z_{\ge0}^{\{p\}}$ with $v=Cv$ and $v_1\ge1$, such that $\lambda_n^{-bn}Z_p(n,bn)\to v_p$ for every $p$ and every $b\in2^{\mathbb Z}$ as $n\to\infty$ in $\mathcal N$. Moreover $v_1=\lim_nW(n,n)$, and for every $n\in\mathcal N$*
$$
\log v_1\le w_n+2\sum_{i\ge0}\kappa_{2^in}.\tag{7}
$$

**⟨1⟩1.** (i) holds.

**Proof.** (a)⇒(b): HF3 gives $\sum_i\kappa_{2^im}<\infty$, and $\gamma\le2\kappa$. (b)⇒(c): $\kappa\le\gamma$, so $\sum_k\kappa_{\nu2^k}<\infty$, and (3) from $\nu$ bounds $w$. (c)⇒(a): take $\bar w=\sup_nw_n$ and a size with $\kappa_m\le\theta_1(\mathcal C,\bar w)$.

**⟨1⟩2.** (ii) holds.

**Proof.** By (i), (6) fails at every $n$ and every $\bar w$. Take $\bar w=w_n$, and then $\bar w=\sup_nw_n$.

**⟨1⟩3.** Let the orbit be summable. Then $W(n,n)\to e^\ell$ for some $\ell\in[0,\infty)$, and (7) holds with $\ell$ in place of $\log v_1$.

**Proof.** By (3), $w_n+2\sum_{i\ge0}\kappa_{2^in}$ is nonincreasing in $n\in\mathcal N$. It is nonnegative, and the sums tend to $0$.

**⟨1⟩4.** Let the orbit be summable. Then (Heat) holds, $\Omega$ is defined, and every $\omega\in\Omega$ has $\gamma^{(a)}=0$ and $D^{(a)}_p=0$ on $\mathbb C^{v_p}$ for all $a\in\mathbb Z$, with a vector $v=v^\omega\in\mathbb Z_{\ge0}^{\{p\}}$ satisfying $v=Cv$ and $v_1=e^\ell$.

> **⟨2⟩1.** (Heat) holds, and the orbit has (Decay) in the sense of CF3 for its own bound $E$.
>
> **Proof.** (Heat) is (c) and HF1(iii). As $\kappa_n\to0$, (Floor) fails.
>
> **⟨2⟩2.** For $\omega\in\Omega$ there are finitely many distinct $\varphi_\alpha\ge0$ and $v^\alpha\in\mathbb Z_{\ge0}^{\{p\}}$, $v^\alpha=Cv^\alpha$, $v_1^\alpha\ge1$, with $W^{(a)}_p(b)=\sum_\alpha v^\alpha_pe^{-\varphi_\alpha4^ab}$ for all $a\in\mathbb Z$ and $b>0$.
>
> **Proof.** CF4(ii), (A)⇒(C).
>
> **⟨2⟩3.** $W^{(a)}_1(1)=e^\ell$ for every $a\in\mathbb Z$.
>
> **Proof.** It is a limit of values $q_n(n)=W(n,n)e^{-\kappa_n}$ with $n\to\infty$. Use ⟨1⟩3 and $\kappa_n\to0$.
>
> **⟨2⟩4. QED.** A term with $\varphi_\alpha>0$ would make $W_1^{(a)}(1)$ strictly decreasing in $a$, because $v^\alpha_1\ge1$. So $\varphi_\alpha=0$ is the only value. The numbers $\gamma^{(a)}$ are limits of $\gamma_n\to0$.

**⟨1⟩5.** (iii) holds.

> **⟨2⟩1.** $\Omega$ is a finite set of fixed points of the shift $S$.
>
> **Proof.** By ⟨1⟩4 $\omega$ is determined by $v^\omega$ and does not depend on $a$. By VR0(i) $v_p\le d_pv_1=d_pe^\ell$, so finitely many vectors occur.
>
> **⟨2⟩2.** $\Omega$ is one point.
>
> **Proof.** The $x_k$ of VR4 lie in a compact metrisable space on which $S$ is continuous, and $x_{k+1}=Sx_k$. Choose disjoint open $U_\omega\ni\omega$ with $S(U_\omega)\cap U_{\omega'}=\varnothing$ for $\omega\ne\omega'$. This is possible as $S\omega=\omega$. For large $k$, $x_k\in\bigcup_\omega U_\omega$. If $x_k\in U_\omega$ then $x_{k+1}=Sx_k\in U_\omega$. So all late $x_k$ lie in one $U_\omega$.
>
> **⟨2⟩3. QED.** So $x_k$ converges to the point with vector $v$. This is the claimed convergence of traces. Use ⟨1⟩3 for $v_1=e^\ell$ and (7). As $\ell\ge0$, $v_1\ge1$.

**⟨1⟩6. QED.** Steps ⟨1⟩1, ⟨1⟩2 and ⟨1⟩5.

**The three cases.** We have no positive lower bound for $\theta_1(\mathcal C,\bar w)$ as $\bar w\to\infty$.

| Orbit | What is proved |
|---|---|
| Summable | Bounded heat, $\kappa_n\to0$ faster than every power, one limit vector $v$ |
| Non-summable, bounded heat | $\kappa_n>\theta_1(\mathcal C,\sup w)>0$ at every size. This is (Floor) of CF3 |
| Non-summable, unbounded heat | The bound $\kappa_n>\theta_1(\mathcal C,w_n)$ at every size is all that is proved. We do not know whether such orbits exist, nor whether $\inf_n\kappa_n$ is positive for them. The behaviour $\kappa_n\to0$ with $\sum_k\kappa_{\nu2^k}=\infty$ is not excluded |

## 7. HF5. Compact families without a common heat bound

**Inputs.** $\mathcal X$ is a nonempty compact topological space and $\mathcal N=\{\nu2^k\}$ is one orbit. For each $x\in\mathcal X$ there are data (F) on $\mathcal N$, on spaces that do not depend on $x$, and $x\mapsto T_{p,n}(x)$ is continuous for each $p$ and $n$. For $K=2^J$, $J\ge1$, put $\alpha_n(K)=\log\dfrac{Z_1(n,Kn)}{Z_1(Kn,n)}$.

**The heat quantifiers.** Three statements have to be kept apart.

- **(H1)** For each fixed $n\in2\mathcal N$, $\sup_{x\in\mathcal X}\varepsilon_n(x)<\infty$. This is automatic, because $\lambda_n>0$ and $\varepsilon_n$ are continuous on a compact space.
- **(H2)** For each fixed $x$, $\sup_{n\in2\mathcal N}\varepsilon_n(x)<\infty$. This is (Heat) for that member. It is **not** assumed for any $x$.
- **(H3)** $\sup_{x\in\mathcal X}\sup_{n\in2\mathcal N}\varepsilon_n(x)<\infty$. This is the common bound assumed in CF5. It is **not** assumed here.

**Output HF5.** *(i) The functions $f$, $\kappa_n$, $w_n$ and $\varepsilon_n$ are continuous on $\mathcal X$, and the set $\mathcal X_0$ of summable members is open.*

*(ii) If $\mathcal X_0=\mathcal X$, then (H3) holds. Moreover, as $n\to\infty$ in $\mathcal N$, $\sup_{\mathcal X}\kappa_n=O(n^{-r})$ for every $r\in\mathbb N$, $\sup_{\mathcal X}|\alpha_n(K)|\to0$ for each fixed $K$, and $\sup_{x\in\mathcal X}v_1(x)<\infty$ for the vectors of HF4(iii).*

*(iii) These are equivalent. (a) Some $x\in\mathcal X$ is non-summable. (b) $\sum_{n\in\mathcal N}\sup_{\mathcal X}\kappa_n=\infty$. (c) There are an integer $r\ge0$, an infinite set $\mathcal N'\subset\mathcal N$ and, for each $n\in\mathcal N'$, a point $x_n\in\mathcal X$, which may vary with $n$, with $\kappa_n(x_n)\ge n^{-r}$. In (b) one may replace $\kappa_n$ by $\gamma_n$.*

*(iv) (c) holds if for an infinite $\mathcal N'\subset\mathcal N$ and points $x_n$, $n\in\mathcal N'$, one of the following holds for all $n\in\mathcal N'$ with constants that do not depend on $n$:*

- *(A) $\gamma_n(x_n)\ge c>0$;*
- *(B) $|\alpha_n(K;x_n)|\ge\alpha_0>0$ with one $K$;*
- *(C) $Q_n(Kn;x_n)\le\mathcal D-\delta$ with $0<\delta\le\mathcal D-1$ and one $K$.*

*For a member $x$ as in (iii)(a), $\kappa_n(x)>\theta_1(\mathcal C,w_n(x))$ for every $n\in\mathcal N$, and in general nothing stronger is proved.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** $\kappa_n$ is continuous.
>
> **Proof.** $\lambda_n(x)>0$ is continuous, so $\gamma_n$ is. Iterate $\kappa_n=\frac12\gamma_n+\frac14\kappa_{2n}$ from HF0(iii). As $4^{-i}\kappa_{2^in}\le2^{-i}\kappa_n\to0$, $\kappa_n=\sum_{i\ge0}\gamma_{2^in}/(2\cdot4^i)$. By (1) and HF0(iii), $\gamma_{2^in}\le2\kappa_{2^in}\le2^{i+1}\kappa_n\le2^{i+1}\gamma_n$. So the $i$th term is at most $2^{-i}\sup_{\mathcal X}\gamma_n<\infty$, and the series converges uniformly.
>
> **⟨2⟩2.** $f$, $w_n$ and $\varepsilon_n$ are continuous.
>
> **Proof.** $f=\Lambda_n/n-\kappa_n/n^2$ for any one $n$, $w_n=-fn^2+\log Z_1(n,n)$ and $1+\varepsilon_n=\lambda_n^{-n/2}Z_1(n/2,n)$. The traces are positive by VR0(ii).
>
> **⟨2⟩3. QED.** Let $x\in\mathcal X_0$. By HF4(i)(c) there are $\bar w>\sup_nw_n(x)$ and a size $m$ with $\kappa_m(x)<\theta_1(\mathcal C,\bar w)$. The set $\{w_m<\bar w,\ \kappa_m<\theta_1(\mathcal C,\bar w)\}$ is open by ⟨2⟩1–2, contains $x$, and consists of summable members by HF4(i)(a).

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** There are finitely many triples $(m_j,\bar w_j,U_j)$ with $\mathcal X=\bigcup_jU_j$ and $w_{m_j}<\bar w_j$, $\kappa_{m_j}<\theta_1(\mathcal C,\bar w_j)$ on $U_j$.
>
> **Proof.** ⟨1⟩1 ⟨2⟩3 and compactness.
>
> **⟨2⟩2.** $\sup_{\mathcal X}\sup_{n\in\mathcal N}w_n<\infty$ and $\sup_{\mathcal X}\kappa_n=O(n^{-r})$.
>
> **Proof.** For $n\ge\max_jm_j$ apply HF3 at $m_j$ on $U_j$. Its constants depend on $\mathcal C,\bar w_j,r$ only. The finitely many smaller $n$ are bounded by continuity and compactness.
>
> **⟨2⟩3. QED.** (H3) is ⟨2⟩2 and HF1(iii), with $\kappa_n\le w_n$. So CF5 applies on $\mathcal N$ with this common bound. No member has (Floor), since all $\kappa_n(x)\to0$. By CF5(iv), for each $K$ and $\alpha_0>0$ only finitely many $n$ admit a point with $|\alpha_n(K)|\ge\alpha_0$. The last claim is $v_1(x)=\lim_ne^{w_n(x)}$.

**⟨1⟩3.** (iii) holds.

**Proof.** (a)⇒(b): $\sum_n\sup_{\mathcal X}\kappa_n\ge\sum_n\kappa_n(x)=\infty$. (b)⇒(c): as $\sum_{n\in\mathcal N}n^{-1}<\infty$, $\sup_{\mathcal X}\kappa_n\ge n^{-1}$ for infinitely many $n$, and the supremum is attained. (c)⇒(a): if $\mathcal X_0=\mathcal X$, then $\sup_{\mathcal X}\kappa_n=O(n^{-r-1})$ by (ii), against (c). For $\gamma_n$ use (1).

**⟨1⟩4.** (iv) and the last sentence hold.

**Proof.** (A) gives $\kappa_n(x_n)\ge\frac c2$ by (1). (C) gives $\kappa_n(x_n)\ge K^{-1}\log\frac{\mathcal D}{\mathcal D-\delta}>0$ by HF6(i) below. Either gives (c) after deleting finitely many $n$, with $r=1$. Under (B), (ii) shows $\mathcal X_0\ne\mathcal X$, so (a) and hence (c) hold. The last sentence is HF4(ii).

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

**What (iii) does not say.** The member $x$ is not claimed to be a limit of the $x_n$, and none of (A)–(C) is claimed for $x$ at any size. (H2) may fail at $x$. If (H2) holds at $x$, HF4(ii) gives the floor $\theta_1(\mathcal C,\sup_nw_n(x))$. Otherwise no positive lower bound on $\kappa_n(x)$ is proved. [HF9](#9-hf9-past-heat-of-the-witnesses-and-first-passage) states an extra hypothesis under which a constant floor follows.

## 8. HF6. What a joint sum below its constant value gives without heat

**Output HF6.** *Let $K=2^J$, $J\ge1$, $n\in\mathcal N$ and $Q_n(Kn)\le\mathcal D-\delta$ with $0<\delta\le\mathcal D-1$. Then (i) $\kappa_n\ge K^{-1}\log\frac{\mathcal D}{\mathcal D-\delta}>0$, and (ii) $w_{Kn}\le2K\kappa_n$. These are statements at the single size $n$ and use no heat bound. For $0<\delta'\le1$ the inequality $Q_n(Kn)\le2-\delta'$ is the case $\delta=\mathcal D-2+\delta'$.*

**⟨1⟩1.** (i) holds.

**Proof.** By VR0(i), $J(n,Kn)=\mathcal DZ_1(Kn,n)=\mathcal D\lambda_{Kn}^nq_{Kn}(n)$. By the definition of $\kappa$, $Kn\Lambda_n-n\Lambda_{Kn}=K\kappa_n-K^{-1}\kappa_{Kn}$. So $Q_n(Kn)=\mathcal D\,q_{Kn}(n)\,e^{-K\kappa_n+\kappa_{Kn}/K}\ge\mathcal De^{-K\kappa_n}$.

**⟨1⟩2.** (ii) holds.

**Proof.** By VR0(i), $W(Kn,n)=\mathcal D^{-1}e^{-fKn^2}J(n,Kn)=\mathcal D^{-1}e^{K\kappa_n}Q_n(Kn)\le e^{K\kappa_n}$. By HF1(i), $W(Kn,Kn)\le W(Kn,n)e^{(1-1/K)\kappa_{Kn}}$, and $\kappa_{Kn}\le K\kappa_n$. The sum of the exponents is at most $(2K-1)\kappa_n$.

**⟨1⟩3. QED.** Steps ⟨1⟩1–2.

**Consequence.** If the hypothesis holds with one $K$ and one $\delta$ at all late sizes of an orbit, then $\kappa_n$ is bounded below at these sizes. By (ii) and $w_n\ge\kappa_n$ the heat is then bounded on the orbit if and only if $\kappa$ is. The condition [VR5(a)](../vacuum-return/limits.md#2-the-joint-test), $\limsup_nQ_n(Kn)<2$, is asymptotic and in general stronger than such a late-size slack below $\mathcal D$. It gives the hypothesis at all late sizes with $\delta=\mathcal D-2+\delta'$, and VR5.1 states the same equivalence there. By HF0(ii) the condition $f>-\infty$ in VR5.1 always holds. From a slack below $\mathcal D$ we prove the bounds of HF6 and this equivalence. HF6 alone establishes no joint-vacuum conclusion from it.

## 9. HF9. Past heat of the witnesses and first passage

**Inputs.** $\mathcal X$ and $\mathcal N=\{\nu2^k\}$ are as in HF5. For $E<\infty$ let $\theta_1^{\rm CF3}(\mathcal C,E)>0$ be the threshold of CF3. The number $\varepsilon_m$ is defined for $m\in2\mathcal N$, that is for $m\ge2\nu$. *Past heat at most $E$ at $n$* means $\varepsilon_m\le E$ for **every** $m\in2\mathcal N$ with $m\le n$. It says nothing about $w_\nu$ or about sizes above $n$.

**Output HF9.** *(i) (Witness principle.) Let $E<\infty$ and an integer $r\ge0$ be fixed, $\mathcal N'\subset\mathcal N$ infinite, and for each $n\in\mathcal N'$ let $x_n\in\mathcal X$ have past heat at most $E$ at $n$ and $\kappa_n(x_n)\ge n^{-r}$. Then $(x_n)_{n\in\mathcal N'}$ has a cluster point in $\mathcal X$, and **every** cluster point $x$ satisfies*
$$
\varepsilon_m(x)\le E\ \ \text{for every }m\in2\mathcal N,\qquad\kappa_m(x)>\theta_1^{\rm CF3}(\mathcal C,E)\ \ \text{for every }m\in\mathcal N .\tag{8}
$$
*(ii) (First passage.) Let $E\in[0,\infty)$, $k=\lfloor1+E\rfloor$ and $\delta>0$. There are $\vartheta\in(0,1]$ and $M\ge2$, depending only on $\mathcal C,E,\delta$, such that for all data (F) and all $n$ with $2^{-M}n\in\mathcal N$: if $\varepsilon_{2^{-a}n}\le E$ for $1\le a<M$ and $1+\varepsilon_n\ge k+\delta$, then $\kappa_{2^{-a}n}>\vartheta$ for some $1\le a\le M$.*

*(iii) (Exit sizes.) Let $1+E\notin\mathbb N$. Call $n\in2\mathcal N$ an exit size if some $x\in\mathcal X$ has $\varepsilon_m(x)\le E$ for every $m\in2\mathcal N$ with $m<n$, and $\varepsilon_n(x)>E$. If there are infinitely many exit sizes, some $x\in\mathcal X$ satisfies (8). If all exit sizes are at most $n_E\in2\mathcal N$, then every $x$ with past heat at most $E$ at $n_E$ has $\varepsilon_m(x)\le E$ for every $m\in2\mathcal N$.*

In (i) the constant $E$ is one number for all witnesses, while the sizes at which it is assumed grow with $n$. The lower bound on $\kappa_n(x_n)$ may tend to zero. The floor in (8) does not.

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** A cluster point $x$ exists, and $\varepsilon_m(x)\le E$ for every $m\in2\mathcal N$.
>
> **Proof.** $\mathcal X$ is compact and $\mathcal N'$ infinite, so some $x$ has the property that every neighbourhood contains $x_n$ for infinitely many $n\in\mathcal N'$. Fix $m\in2\mathcal N$. The set $\{\varepsilon_m\le E\}$ is closed by HF5(i) and contains $x_n$ for all $n\in\mathcal N'$ with $n\ge m$. So it contains every cluster point.
>
> **⟨2⟩2.** A cluster point $x$ is non-summable.
>
> **Proof.** Suppose $x$ is summable. By HF5 ⟨1⟩1 ⟨2⟩3 there are $\bar w$, a size $m$ and a neighbourhood $U$ of $x$ on which (6) holds at $m$. By HF3, $\kappa_n(y)\le A_{r+1}(n/m)^{-r-1}$ for all $y\in U$ and $n\ge m$ in $\mathcal N$. Infinitely many $x_n$ lie in $U$, so $n^{-r}\le A_{r+1}m^{r+1}n^{-r-1}$ for infinitely many $n$. This is false for large $n$.
>
> **⟨2⟩3. QED.** By ⟨2⟩1 the orbit at $x$ satisfies the (Heat) hypothesis of CF3 with the bound $E$, whose statement covers all $n\in\mathcal N$, the first size $\nu$ included. By ⟨2⟩2 and HF4(i), $\kappa_n(x)\not\to0$, so (Decay) fails. Hence (Floor) holds.

**⟨1⟩2.** Suppose (ii) is false for some $\mathcal C,E,\delta$. Then for $i\ge2$ there are data $(F_i)$ on $\mathcal N_i$ and $n_i$ with $2^{-i}n_i\in\mathcal N_i$, $\varepsilon_{2^{-a}n_i}\le E$ for $1\le a<i$, $1+\varepsilon_{n_i}\ge k+\delta$, and $\kappa_{2^{-a}n_i}\le1/i$ for $1\le a\le i$. For every fixed $u\in\mathbb Z$, $\kappa_{2^un_i}\to0$ and $w_{2^un_i}$ is bounded in $i$.

**Proof.** Negate at $\vartheta=1/i$, $M=i$. For $u\le-1$ and $i>|u|$ the first claim is the hypothesis, and $w_{2^un_i}\le3\log(1+E)$ by HF1(iii), as $2^un_i\in2\mathcal N_i$. For $u\ge0$ use $\kappa_{2^un_i}\le2^{u+1}\kappa_{n_i/2}$ and (3), both from the size $n_i/2$.

**⟨1⟩3.** For $\sigma=2^u$, $\rho=2^v$ put $m=2^un_i$, $t=2^vn_i$, $X=(e-\kappa_m)/\sigma$ for $e\in L_m^1$ and $Y=(e-\kappa_t)/\rho$ for $e\in L_t$. For large $i$
$$
\Psi_i(\sigma,\rho):=\mathcal D\,W(m,t)=\sum_{e\in L_t}w_ee^{-\sigma Y}=\mathcal D\sum_{e\in L^1_m}e^{-\rho X}.\tag{9}
$$
*It is bounded in $i$ for each $(\sigma,\rho)$. If $\rho\le\min(\sigma,\frac12)$, then $\limsup_iW(m,t)\le1+E$.*

**Proof.** (9) is (2). With $l=\min(m,t)$, HF1(i) bounds $W(m,t)$ by $e^{w_l}$ times exponentials of fixed multiples of $\kappa_l$, $\kappa_m$ and $\kappa_t$. Use ⟨1⟩2. If $\rho\le\sigma$, then $m\ge t$ and $W(m,t)=\mathcal D^{-1}e^{\frac mt\kappa_t}Q_t(m)\le\mathcal D^{-1}e^{\frac\sigma\rho\kappa_t}Q_t(t/2)=e^{\frac\sigma\rho\kappa_t}(1+\varepsilon_t)$ by VR3(2). If also $v\le-1$, then $\varepsilon_t\le E$ for large $i$.

**⟨1⟩4.** (ii) holds.

> **⟨2⟩1.** On one subsequence, for every $\sigma$ the list of $X$ converges to a list of $k(\sigma)$ numbers $X_j(\sigma)\ge0$ with $1\le k(\sigma)\le k$, and $\Psi_i(\sigma,\rho)\to\mathcal D\sum_je^{-\rho X_j(\sigma)}$. For every $\rho$ the list of $Y$ converges to a locally finite list $Y_l(\rho)\ge0$ with weights in $\{d_p\}$, and $\Psi_i(\sigma,\rho)\to\sum_lw_l(\rho)e^{-\sigma Y_l(\rho)}$.
>
> **Proof.** The least $X$ is $-\kappa_m/\sigma\to0$, and $Y\ge-\kappa_t/\rho\to0$. So all ranks lie in $[-1,\infty]$ for large $i$, finite limits are nonnegative, and the first $X$ has the limit $0$. *Count.* Fix $\sigma$ and $x>0$. At most $e^{\rho x}W(m,t)$ entries have $X\le x$. Choose a dyadic $\rho\le\min(\sigma,\frac12)$ with $e^{\rho x}(1+E)<k+1$, which is possible as $1+E<k+1$. By ⟨1⟩3 the number is less than $k+1$ for large $i$, hence at most $k$. *Extraction and tails.* As in HF2 ⟨1⟩5 ⟨2⟩3–4 and ⟨1⟩6 ⟨2⟩1–3, with $k$ in place of $\lfloor e^{\bar w+1}\rfloor$. The tails are bounded by $e^{-\rho x/2}\Psi_i(\sigma,\rho/2)$ and $e^{-\sigma y/2}\Psi_i(\sigma/2,\rho)$, and these $\Psi_i$ are bounded in $i$ by ⟨1⟩3.
>
> **⟨2⟩2.** There are $k'\le k$ and $\varphi_1,\dots,\varphi_{k'}\ge0$ with $\lim_i\Psi_i(\sigma,\rho)=\mathcal D\sum_{j\le k'}e^{-\varphi_j\sigma\rho}$ for all $\sigma,\rho$.
>
> **Proof.** CF1 with $\mathcal W=\{d_p\}$.
>
> **⟨2⟩3. QED.** By HF1 ⟨1⟩3 ⟨2⟩1, $1+\varepsilon_{n_i}=W(n_i/2,n_i)e^{-\kappa_{n_i}/2}\to\sum_{j\le k'}e^{-\varphi_j/2}\le k$. This contradicts $1+\varepsilon_{n_i}\ge k+\delta$.

**⟨1⟩5.** (iii) holds.

> **⟨2⟩1.** The first claim.
>
> **Proof.** Put $\delta=1+E-k>0$ and take $\vartheta,M$ from (ii). Let $n$ be an exit size with $2^{-M}n\in\mathcal N$, and $x$ its point. As $1+\varepsilon_n(x)>k+\delta$, (ii) gives $n'=2^{-a}n$, $1\le a\le M$, with $\kappa_{n'}(x)>\vartheta$. Since $n'<n$, $x$ has past heat at most $E$ at $n'$. Infinitely many $n$ give infinitely many $n'$. Choose one such $x$ for each $n'$ and call it $x_{n'}$. For $n'\ge\vartheta^{-1}$, $\kappa_{n'}(x_{n'})>\vartheta\ge1/n'$. Apply (i) with $r=1$.
>
> **⟨2⟩2. QED.** For the second claim, suppose $\varepsilon_m(x)>E$ for some $m\in2\mathcal N$. The least such $m$ is an exit size, so $m\le n_E$, and $x$ does not have past heat at most $E$ at $n_E$.

**⟨1⟩6. QED.** Steps ⟨1⟩1, ⟨1⟩4 and ⟨1⟩5.

**Limits of HF9.** The past heat bound is a hypothesis on the witnesses. (iii) replaces it by unbounded first passage through one level $E$ with $1+E\notin\mathbb N$, which is again a hypothesis. We show neither for any family. Under its own hypothesis on moving witnesses HF5 gives a non-summable member. HF5 alone proves no constant floor.

## 10. HF10. Three criteria for bounded heat

**Output HF10.** *Let data (F) be given on $\mathcal N=\{\nu2^k\}$.*

*(i) (Four squares.) For every $l\in\mathcal N$, $w_l\le\frac13\sup_{i\ge0}g_{2^il}$ with*
$$
g_l:=4w_l-w_{2l}=\log\frac{Z_1(l,l)^4}{Z_1(2l,2l)} .
$$
*So (Heat) holds if and only if $\sup_{l\in\mathcal N}g_l<\infty$.*

*(ii) (Counting at the bulk value.) For $\eta>0$ let $N_l(\eta)$ be the sum of $w_e$ over $e\in L_l$ with $e\le\kappa_l+\eta$, that is over the eigenvalues $\mu\ge e^{fl-\eta/l}$. Suppose $\kappa_l\le\bar\kappa$ and $N_l(\eta)\le N$ for all $l\in\mathcal N$. Let $H=2^s$, $s\ge1$, satisfy $(H-1)\eta\ge\bar\kappa+\log2$. Then for all $n\in\mathcal N$*
$$
\mathcal De^{w_n}\le\max\Big(\max_{l\in\mathcal N,\,l<H\nu}\mathcal De^{w_l},\ 2N\,e^{(H+1)\bar\kappa}\Big).
$$
*Conversely $w_l\le\bar w$ gives $\kappa_l\le\bar w$ and $N_l(\eta)\le\mathcal De^{\eta+\bar w}$.*

*(iii) (One elongated rectangle.) Let $K=2^J$, $J\ge1$, $l\in\mathcal N$ and $m=K^2l$. If $\kappa_l\le\bar\kappa$ and $q_l(Kl)\le R$, then $1+\varepsilon_m\le(\mathcal DR)^{K^2}e^{K^3\bar\kappa}$. Only the size $l$ enters the hypothesis.*

**⟨1⟩1.** (i) holds.

**Proof.** The two forms of $g_l$ agree, since the terms in $f$ are $-4fl^2+f(2l)^2=0$. From $w_l=\frac14g_l+\frac14w_{2l}$, $w_l=\sum_{i<h}4^{-i-1}g_{2^il}+4^{-h}w_{2^hl}$. By (3) the last term is at most $4^{-h}(w_l+2^{h+1}\kappa_l)\to0$. This is the bound. Conversely $g_l\le4w_l$. Use HF1(iii).

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** For $n=Hl$, $\mathcal De^{w_n}\le Ne^{(H+1)\bar\kappa}+\frac12\mathcal De^{w_l}$.
>
> **Proof.** By HF1(i), $W(n,n)\le W(n,l)e^{\kappa_n}\le W(n,l)e^{\bar\kappa}$. By (2), $\mathcal DW(n,l)=\sum_{e\in L_l}w_ee^{H(\kappa_l-e)}$. Levels with $e\le\kappa_l+\eta$ contribute at most $Ne^{H\bar\kappa}$. For the others $e^{H(\kappa_l-e)}\le e^{-(H-1)\eta}e^{\kappa_l-e}$, and $\sum_{e\in L_l}w_ee^{\kappa_l-e}=\mathcal De^{w_l}$ by (2). Use $e^{\bar\kappa-(H-1)\eta}\le\frac12$.
>
> **⟨2⟩2. QED.** If $b\le A+\frac12a$ then $b\le\max(a,2A)$. Iterate from $l<H\nu$. For the converse, $N_l(\eta)\le\sum_{e\in L_l}w_ee^{\kappa_l+\eta-e}=\mathcal De^{\eta+w_l}$, and $\kappa_l\le w_l$.

**⟨1⟩3.** (iii) holds.

**Proof.** Put $t=Kl$. For nonnegative numbers $\sum x_i^m\le(\sum x_i^l)^{m/l}$, so with VR0(i) twice and $J\le\mathcal D^2Z_1$
$$
\frac{J(m,t)}{\mathcal D}=Z_1(t,m)\le Z_1(t,l)^{K^2}=\Big(\frac{J(l,t)}{\mathcal D}\Big)^{K^2}\le\big(\mathcal D\,q_l(Kl)\,\lambda_l^{Kl}\big)^{K^2}.
$$
Divide by $\lambda_m^t$. As $K^3l\Lambda_l-Kl\Lambda_m=K^3\kappa_l-K^{-1}\kappa_m\le K^3\bar\kappa$, $Q_m(m/K)/\mathcal D\le(\mathcal DR)^{K^2}e^{K^3\bar\kappa}$. Finally $1+\varepsilon_m=Q_m(m/2)/\mathcal D\le Q_m(m/K)/\mathcal D$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

**Corollary HF10.1.** *Let $\mathcal X$ be as in HF5, $K=2^J\ge2$, $\bar\kappa,R<\infty$ and an integer $r\ge0$. For infinitely many $n\in\mathcal N$ let $x_n\in\mathcal X$ satisfy $\kappa_l(x_n)\le\bar\kappa$ and $q_l(Kl;x_n)\le R$ for every $l\in\mathcal N$ with $l\le n$, and $\kappa_n(x_n)\ge n^{-r}$. Then some $x\in\mathcal X$ satisfies (8) with a finite $E$.*

**⟨1⟩1.** There is one $E<\infty$ such that every $x_n$ has past heat at most $E$ at $n$.

**Proof.** If $m\in\mathcal N$, $K^2\nu\le m\le n$, apply HF10(iii) with $l=K^{-2}m\in\mathcal N$. The finitely many $m\in2\mathcal N$ with $m<K^2\nu$ are bounded by (H1).

**⟨1⟩2. QED.** HF9(i).
