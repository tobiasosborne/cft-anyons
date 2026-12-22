# Does the scaled Casimir number of a turned family have a floor?

*22 December 2026. PR156, outputs CF0–CF5, by Claude Opus 5.6. [Guide, scope and limitations](README.md)*

**Question.** Let $\Lambda_n$ be the logarithm of the top eigenvalue of a positive transfer at size $n$, with bulk limit $f=\lim\Lambda_n/n$, and put $\kappa_n=n(\Lambda_n-fn)$. If $\kappa_n$ is small at one size, can it be bounded below again at much larger sizes?

**Answer.** Not when the closed traces are exchanged exactly by the categorical quarter turn and the heat is bounded along the doubling orbit. There is $\theta_1>0$, depending only on the category and the heat bound, such that either $\kappa_n>\theta_1$ at every size of the orbit, or $\kappa_n\to0$ faster than every power of $n$. In the second case every closed limit is a finite sum of constant vectors with exponential weights in the area.

**Mechanism.** If $\kappa$ is small and was not much larger at earlier sizes, stretch one side of the torus by $1/\kappa$. The unit trace becomes a function $\Phi(\sigma,\rho)$ of two scales, a finite exponential sum in $\rho$ and a sum with weights at least one in $\sigma$. CF1 shows that such a function is $\mathcal D\sum_je^{-\varphi_j\sigma\rho}$ with $\varphi_j\ge0$. This contradicts a positive limit of the stretched Casimir number.

## 1. Inputs and notation

**Category.** $\mathcal C$ is an arbitrary unitary fusion category with more than one simple object. The label $p$ runs over the simple objects of $Z(\mathcal C)$, with dimensions $d_p\ge1$, $d_1=1$, and $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), with $C_{1p}=d_p/\mathcal D$.

**Data (F).** This is the input of [PR151, closed.md §1](../vacuum-return/closed.md#1-families-of-transfers) on **one doubling orbit** $\mathcal N=\{\nu2^k:k\ge0\}$. For $n\in\mathcal N$ and each $p$, $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, possibly zero, and $T_n=\bigoplus_pT_{p,n}\ne0$. With $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$, where $0^m=0$,
$$
 \textbf{(Turn)}\qquad Z(n,m)=C\,Z(m,n)\qquad(n,m\in\mathcal N).
$$

**Notation.** As in PR151, $\lambda_n=\|T_n\|=e^{\Lambda_n}$, $J=\sum_pd_pZ_p$, $q_n(m)=\lambda_n^{-m}Z_1(n,m)$, $Q_n(m)=\lambda_n^{-m}J(n,m)$, $\gamma_n=2n\Lambda_n-n\Lambda_{2n}$ and $1+\varepsilon_n=\lambda_n^{-n/2}Z_1(n/2,n)$ for $n\in2\mathcal N$.

**(Heat)** $\varepsilon_n\le E<\infty$ for **every** $n\in2\mathcal N$. Put $g=\log(1+E)$.

| Imported result | Statement used |
|---|---|
| [VR0(i)](../vacuum-return/closed.md#1-families-of-transfers) | $J(n,m)=\mathcal D\,Z_1(m,n)$ and $Z_1\le J\le\mathcal D^2Z_1$ |
| VR0(ii), (iii) | $\lambda_n$ is an eigenvalue of $T_{1,n}$, and $\Lambda_{2n}\le2\Lambda_n$ |
| [VR3(i)](../vacuum-return/doubling.md#1-the-inequality) (2) | $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)$ and $1+\varepsilon_n=Q_n(n/2)/\mathcal D$ |
| [VR4(i)](../vacuum-return/limits.md#1-the-set-of-limits) | $Q_n(2^{-j}n)\le\mathcal D(1+E)^{1+2^{j+1}/3}$ if $j\ge1$ and $2^{-j}n\in\mathcal N$ |

**Levels.** A positive eigenvalue $\mu$ of $T_{p,n}$ has the *level* $e=n(\Lambda_n-\log\mu)\ge0$ and the *weight* $w=d_p\ge1$. Zero eigenvalues contribute to no trace and are omitted. $L_n$ is the list of all levels with their labels, and $L_n^1$ the list of unit levels. Eigenvalues are repeated with multiplicity. By VR0(ii), $0\in L_n^1$.

**Convergence of lists.** Lists are ordered increasingly and a missing rank counts as $+\infty$. *Entry by entry with constant labels or weights* means that each rank converges in $(-\infty,\infty]$ and that, at each rank with a finite limit, the label or weight is eventually constant.

## 2. CF0. The trace identity normalised by the area

**Output CF0.** *Under (F) and (Heat):*

*(i) $f=\lim\Lambda_n/n$ is finite, $\kappa_n:=n(\Lambda_n-fn)=\sum_{i\ge0}\gamma_{2^in}/(2\cdot4^i)$, and $0\le\kappa_n\le\frac23g$. If $\kappa_n=0$ at one size, then $\kappa_{2^in}=0$ for all $i\ge0$.*

*(ii) For all $m,t\in\mathcal N$*
$$
\sum_{e\in L_t}w_e\,e^{\frac mt(\kappa_t-e)}=\mathcal D\sum_{e\in L^1_m}e^{\frac tm(\kappa_m-e)} .\tag{1}
$$
*(iii) $\kappa_n/n$ is nonincreasing on $\mathcal N$. In particular $\kappa_{2n}\le2\kappa_n$.*

*(iv) If $m,t\in\mathcal N$ and $t\ge2m$, then $\sum_{e\in L^1_m}e^{-\frac tme}\le1+E$.*

**⟨1⟩1.** (i) holds.

**Proof.** By VR0(iii) and VR3(2), $1\le e^{\gamma_n}\le1+\varepsilon_{2n}$, so $0\le\gamma_n\le g$ for every $n\in\mathcal N$. By definition $\frac{\Lambda_n}n-\frac{\Lambda_{2n}}{2n}=\frac{\gamma_n}{2n^2}$. Sum over $n,2n,4n,\dots$ and use $\sum_i\frac1{2\cdot4^i}=\frac23$. All terms are nonnegative, so $\kappa_n=0$ forces $\gamma_{2^in}=0$ for all $i\ge0$.

**⟨1⟩2.** (ii) holds.

**Proof.** VR0(i) gives $J(t,m)=\mathcal DZ_1(m,t)$. Multiply by $e^{-fmt}$. For an eigenvalue $\mu$ at size $t$ with level $e$, $m\log\mu-fmt=m(\Lambda_t-ft)-\frac mte=\frac mt(\kappa_t-e)$. The right side is the same computation at size $m$ and time $t$.

**⟨1⟩3.** (iii) holds.

**Proof.** Let $\Phi(m,t)$ be the common value in (1) and let $m'\ge m$ in $\mathcal N$. On the left of (1) each exponent changes by $\frac{m'-m}t(\kappa_t-e)\le\frac{m'-m}t\kappa_t$. So $\Phi(m',t)\le e^{(m'-m)\kappa_t/t}\,\Phi(m,t)$. The right side of (1) is a finite sum whose largest exponent is $\frac tm\kappa_m$, so $\frac1t\log\Phi(m,t)\to\kappa_m/m$ as $t\to\infty$ in $\mathcal N$, and likewise at $m'$. Since $\kappa_t\le\frac23g$, the correction $(m'-m)\kappa_t/t^2$ tends to $0$.

**⟨1⟩4.** (iv) holds.

**Proof.** The sum is $q_m(t)\le q_m(2m)\le1+\varepsilon_{2m}$ by VR3(2) and $\gamma_m\ge0$.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

## 3. CF1. Rigidity of two-sided exponential sums

**Inputs.** A number $\mathcal D>0$ and a finite set $\mathcal W\subset[1,\infty)$. For each $\rho\in2^{\mathbb Z}$ a countable, locally finite list $(Y_l(\rho),w_l(\rho))_l$ with $Y_l(\rho)\ge0$ and $w_l(\rho)\in\mathcal W$. For each $\sigma\in2^{\mathbb Z}$ an integer $k(\sigma)\ge1$ and real numbers $X_1(\sigma),\dots,X_{k(\sigma)}(\sigma)$ of either sign. No relation between the lists at different $\rho$, or at different $\sigma$, is assumed except that for all $\sigma,\rho\in2^{\mathbb Z}$
$$
\Phi(\sigma,\rho):=\sum_lw_l(\rho)\,e^{-\sigma Y_l(\rho)}=\mathcal D\sum_{j=1}^{k(\sigma)}e^{-\rho X_j(\sigma)}<\infty .\tag{2}
$$

**Output CF1.** *$k(\sigma)=k$ is constant. There are $\varphi_1,\dots,\varphi_k\ge0$ such that for all $\sigma,\rho\in2^{\mathbb Z}$*
$$
\{X_j(\sigma)\}_j=\{\sigma\varphi_j\}_j\ \text{ as multisets},\qquad \sum_lw_l(\rho)\,\delta_{Y_l(\rho)}=\mathcal D\sum_{j=1}^k\delta_{\rho\varphi_j}\ \text{ as measures}.
$$

Write $p_r(\sigma)=\sum_jX_j(\sigma)^r$ and $K(\sigma)=-\min_jX_j(\sigma)$. All limits are along $2^{\mathbb Z}$. The symbol $O_\sigma$ refers to $\rho\to0$ at fixed $\sigma$, with a constant that may depend on $\sigma$.

**⟨1⟩1.** $k(\sigma)$ and $K(\sigma)$ are nonincreasing in $\sigma$.

**Proof.** $\Phi$ is nonincreasing in $\sigma$ because $Y_l\ge0$. On the right of (2), $\Phi(\sigma,\rho)\to\mathcal Dk(\sigma)$ as $\rho\to0$ and $\rho^{-1}\log\Phi(\sigma,\rho)\to K(\sigma)$ as $\rho\to\infty$.

**⟨1⟩2.** $k(\sigma)=k$ is constant. There is $\rho_0$ such that for $\rho\le\rho_0$ the set $I_\rho=\{l:Y_l(\rho)\le1\}$ has total weight $\mathcal Dk$. Moreover $\max_{I_\rho}Y_l(\rho)\to0$ as $\rho\to0$.

> **⟨2⟩1.** Every sequence $\rho_r\to0$ has a subsequence along which the lists, ordered by $Y$, converge entry by entry in $[0,\infty]$ with constant weights. The finite limits form a locally finite list $(Y^0_l,w_l)$ with $\sum_lw_le^{-\sigma Y^0_l}=\mathcal Dk(\sigma)$ for every $\sigma\in2^{\mathbb Z}$.
>
> **Proof.** For fixed $\sigma$, $\Phi(\sigma,\rho)$ is bounded for $\rho\le1$, by the right side of (2). Since $w_l\ge1$, at most $e^{y}\Phi(1,\rho)$ entries satisfy $Y_l\le y$. Extract diagonally, using that $\mathcal W$ is finite. Entries with $Y_l>y$ contribute at most $e^{-\sigma y/2}\Phi(\sigma/2,\rho)$ to $\Phi(\sigma,\rho)$, uniformly in $\rho\le1$. So no weight is lost, and the limit of (2) is as stated.
>
> **⟨2⟩2.** No $Y^0_l$ is positive.
>
> **Proof.** By ⟨1⟩1, $k$ is nonincreasing with values in the positive integers, so $k(\sigma)=k(2\sigma)$ for some $\sigma$. Then $\sum_lw_l(e^{-\sigma Y^0_l}-e^{-2\sigma Y^0_l})=0$, and every term is nonnegative.
>
> **⟨2⟩3. QED.** By ⟨2⟩1–2, $\mathcal Dk(\sigma)$ is the total weight of the zero entries, for every $\sigma$. So $k$ is constant. Along the subsequence finitely many entries, of total weight $\mathcal Dk$, tend to $0$, and the next entry, if there is one, tends to $\infty$. If the claims on $I_\rho$ failed along some sequence $\rho_r\to0$, this would be contradicted on a subsequence.

**⟨1⟩3.** For $\rho\le\rho_0$ put $S(\rho)=\sum_{I_\rho}w_lY_l(\rho)$ and $B(\sigma,\rho)=\sum_{l\notin I_\rho}w_le^{-\sigma Y_l(\rho)}$. Then $S(\rho)=O(\rho)$, and $B(\sigma,\rho)=O_\sigma(\rho^4)$ for every $\sigma$.

> **⟨2⟩1.** $B(2\sigma,\rho)\le B(\sigma,\rho)^2$, and $\sum_{I_\rho}w_lY_l^r\le S^r$ for integers $r\ge1$.
>
> **Proof.** All terms are nonnegative and $w_l\le w_l^r$ because $w_l\ge1$.
>
> **⟨2⟩2.** $B(\sigma,\rho)=\sigma S(\rho)-\mathcal D\rho\,p_1(\sigma)+O_\sigma(\rho^2+S(\rho)^2)$.
>
> **Proof.** Expand both sides of (2) to first order. The right side is $\mathcal Dk-\mathcal D\rho p_1(\sigma)+O_\sigma(\rho^2)$. The part of the left side on $I_\rho$ is $\mathcal Dk-\sigma S+R$ with $0\le R\le\frac12\sigma^2S^2$ by ⟨1⟩2 and ⟨2⟩1.
>
> **⟨2⟩3.** $S(\rho)=O(\rho)$.
>
> **Proof.** By ⟨1⟩2, $S(\rho)\to0$. If the claim fails, $S(\rho_r)/\rho_r\to\infty$ for some $\rho_r\to0$, with $S(\rho_r)>0$. By ⟨2⟩2 at $\sigma=1,2$, $B(1,\rho_r)=S(1+o(1))$ and $B(2,\rho_r)=2S(1+o(1))$. By ⟨2⟩1, $2S(1+o(1))\le S^2(1+o(1))$, so $S(\rho_r)\ge2-o(1)$, a contradiction.
>
> **⟨2⟩4. QED.** By ⟨2⟩2–3, $B(\sigma,\rho)=O_\sigma(\rho)$ for **every** $\sigma\in2^{\mathbb Z}$. Apply ⟨2⟩1 twice to get $B(\sigma,\rho)\le B(\sigma/4,\rho)^4=O_\sigma(\rho^4)$.

**⟨1⟩4.** $p_1(\sigma)=\sigma p_1(1)$, and there are real $a,b$ with $p_2(\sigma)=a\sigma^2+b\sigma$ for every $\sigma\in2^{\mathbb Z}$.

> **⟨2⟩1.** Put $a_1(\rho)=\rho^{-1}\sum_{I_\rho}w_lY_l$ and $a_2(\rho)=\rho^{-2}\sum_{I_\rho}w_lY_l^2$. Both are bounded as $\rho\to0$, and for every $\sigma$
> $$
> \sigma a_1(\rho)-\tfrac12\sigma^2\rho\,a_2(\rho)=\mathcal Dp_1(\sigma)-\tfrac12\mathcal D\rho\,p_2(\sigma)+O_\sigma(\rho^2).\tag{3}
> $$
> **Proof.** Boundedness is ⟨1⟩3. Expand (2) to second order. The cubic remainders are $O_\sigma(\rho^3)$ on both sides, on the left because $\sum_{I_\rho}w_lY_l^3\le S^3$. By ⟨1⟩3, $B=O_\sigma(\rho^4)$. The constants $\mathcal Dk$ cancel. Divide by $-\rho$.
>
> **⟨2⟩2.** $a_1(\rho)\to\mathcal Dp_1(1)$ and $p_1(\sigma)=\sigma p_1(1)$.
>
> **Proof.** Let $\rho\to0$ in (3), first at $\sigma=1$ and then at general $\sigma$.
>
> **⟨2⟩3. QED.** Put $c(\rho)=(a_1(\rho)-\mathcal Dp_1(1))/\rho$. By ⟨2⟩2, (3) reads $\sigma c(\rho)-\frac12\sigma^2a_2(\rho)=-\frac12\mathcal Dp_2(\sigma)+O_\sigma(\rho)$. The equations at $\sigma=1$ and $\sigma=2$ are linear in $(c,a_2)$ with determinant $1\cdot(-2)-(-\frac12)\cdot2=-1$. So $c(\rho)$ and $a_2(\rho)$ converge as $\rho\to0$. Insert the limits at general $\sigma$.

**⟨1⟩5.** $X_j(\sigma)\ge0$ for all $j,\sigma$.

**Proof.** Suppose $K(\sigma_1)>0$. By ⟨1⟩1, $K(\sigma)\ge K(\sigma_1)$ for all $\sigma\le\sigma_1$, so $p_2(\sigma)\ge K(\sigma)^2\ge K(\sigma_1)^2>0$ there. But $p_2(\sigma)\to0$ as $\sigma\to0$ by ⟨1⟩4.

**⟨1⟩6.** Put $P=p_1(1)$. Then $0\le X_j(\sigma)\le P\sigma$. For every $\rho$ the list $Y(\rho)$ is finite with total weight $\mathcal Dk$, and $0\le Y_l(\rho)\le\mathcal DP\rho$.

**Proof.** The first claim is ⟨1⟩4–5. Fix $\rho$ and let $\sigma\to0$ in (2). The right side tends to $\mathcal Dk$ by the first claim, and the left side increases to the total weight. Next, $\sum_lw_l(1-e^{-\sigma Y_l(\rho)})=\mathcal D\sum_j(1-e^{-\rho X_j(\sigma)})\le\mathcal D\rho P\sigma$, since $\sum_jX_j(\sigma)=P\sigma$. Divide by $\sigma$ and let $\sigma\to0$ to get $\sum_lw_lY_l(\rho)\le\mathcal DP\rho$. Use $w_l\ge1$.

**⟨1⟩7.** The measures $\mu_\sigma=\mathcal D\sum_j\delta_{X_j(\sigma)/\sigma}$ and $\nu_\rho=\sum_lw_l(\rho)\delta_{Y_l(\rho)/\rho}$, for all $\sigma,\rho\in2^{\mathbb Z}$, are one and the same measure.

> **⟨2⟩1.** Let $m_r(\sigma)$ and $n_r(\rho)$ be the $r$th moments of $\mu_\sigma$ and $\nu_\rho$. They lie in $[0,\mathcal Dk\,A^r]$ with $A=(1+\mathcal D)P$, and for all $\sigma,\rho$
> $$\sum_{r\ge0}\frac{(-\sigma\rho)^r}{r!}\big(m_r(\sigma)-n_r(\rho)\big)=0 .\tag{4}$$
> **Proof.** The bounds are ⟨1⟩6. Both sides of (2) are Laplace transforms at $\sigma\rho$, of $\nu_\rho$ and of $\mu_\sigma$. This is (4).
>
> **⟨2⟩2.** For every $r$ there is a number $m_r$ with $m_r(\sigma)=n_r(\rho)=m_r$ for all $\sigma,\rho$.
>
> **Proof.** Induction on $r$. For $r=0$ both are $\mathcal Dk$. Suppose the claim holds below $r$. The terms of (4) below $r$ vanish. Divide by $(\sigma\rho)^r$. By ⟨2⟩1, $|m_r(\sigma)-n_r(\rho)|\le c_r\sigma\rho$ for $\sigma\rho\le1$, with $c_r$ independent of $\sigma,\rho$. Fix $\sigma,\sigma'$ and let $\rho\to0$. Then $m_r(\sigma)-m_r(\sigma')\to0$, so $m_r(\sigma)=m_r(\sigma')=:m_r$. Fix $\rho$ and let $\sigma\to0$ to get $n_r(\rho)=m_r$.
>
> **⟨2⟩3. QED.** A measure with compact support is determined by its moments.

**⟨1⟩8. QED.** The common measure in ⟨1⟩7 is $\mathcal D\sum_{j=1}^k\delta_{\varphi_j}$ with $\varphi_j=X_j(1)\ge0$. Undo the scalings.

**Remark (diagnostic).** If arbitrary positive weights are allowed to accumulate at zero, rigidity can fail. The function $\cosh(\rho e^{-\sigma})=\sum_r\frac{\rho^{2r}}{(2r)!}e^{-2r\sigma}$ has positive terms in $\sigma$ and is a sum of two exponentials in $\rho$ with the common coefficient $\frac12$ and $X=\pm e^{-\sigma}$. The bound one itself is a normalisation. For a finite set of positive weights with minimum $h$, divide the weights and $\mathcal D$ by $h$ ([review, finding 2](../../reviews/reconstruction/casimir-floor/review-sol.md#findings)).

## 4. CF2. The return estimate

**Output CF2.** *Let $\mathcal C$, $E<\infty$ and a sequence $c=(c_a)_{a\ge1}$ with $c_a\ge1$ be given. There are $\theta\in(0,1]$ and $M\in\mathbb N$, depending only on $\mathcal C,E,c$, such that for all data (F) with (Heat) for this $E$, and all $n$ with $2^{-M}n\in\mathcal N$,*
$$
\kappa_n\le\theta\quad\Longrightarrow\quad\kappa_n\le\max_{1\le a\le M}\frac{\kappa_{2^{-a}n}}{c_a}.\tag{5}
$$

**⟨1⟩1.** Suppose the claim is false. Then for $i=1,2,\dots$ there are data $(F_i)$ on orbits $\mathcal N_i$ satisfying (Heat) with the same $E$, and sizes $n_i$ with $2^{-i}n_i\in\mathcal N_i$, such that $0<\theta_i:=\kappa_{n_i}\le1/i$ and $\kappa_{2^{-a}n_i}<c_a\theta_i$ for $1\le a\le i$.

**Proof.** Negate the claim at $\theta=1/i$ and $M=i$. Since all $\kappa\ge0$, the strict failure of (5) gives $\theta_i>0$.

**⟨1⟩2.** Write $1/\theta_i=2^{J_i}s_i$ with $J_i\in\mathbb Z$, $s_i\in[1,2)$. Then $J_i\to\infty$. For $\sigma=2^u$ and $\rho=2^v$ put $m=2^un_i$ and $t=2^{J_i+v}n_i$, which lie in $\mathcal N_i$ for $i\ge i_0(\sigma,\rho)$. The common value in (1) is
$$
\Phi_i(\sigma,\rho)=\sum_{e\in L_t}w_e\,e^{-\sigma Y}=\mathcal D\sum_{e\in L^1_m}e^{-\rho X},\qquad
Y=\frac{s_i\theta_i}{\rho}(e-\kappa_t),\quad X=\frac{e-\kappa_m}{\sigma s_i\theta_i}.\tag{6}
$$
The list of $Y$ depends on $\rho$ and $i$ only, and the list of $X$ on $\sigma$ and $i$ only.

**Proof.** $t/m=2^{J_i}\rho/\sigma=\rho/(\sigma s_i\theta_i)$. Insert this in (1).

**⟨1⟩3.** The smallest $X$ is $-K_i(\sigma)$ with $K_i(\sigma)=\kappa_m/(\sigma s_i\theta_i)$. For $i\ge i_0(\sigma)$, $0\le K_i(\sigma)\le\bar K(\sigma)$, where $\bar K(2^{-a})=2^ac_a$ for $a\ge1$ and $\bar K(\sigma)=1$ for $\sigma\ge1$. Moreover $K_i(1)=1/s_i>\frac12$. Every $Y$ is at least $-\frac{4g\theta_i}{3\rho}$, which tends to $0$ as $i\to\infty$.

**Proof.** The level $0$ is in $L^1_m$. For $\sigma=2^{-a}$ and $i\ge a$ use ⟨1⟩1. For $\sigma\ge1$, CF0(iii) gives $\kappa_m\le\sigma\kappa_{n_i}=\sigma\theta_i$. For $Y$ use $e\ge0$, $s_i<2$ and $\kappa_t\le\frac23g$.

**⟨1⟩4.** After passing to a subsequence in $i$, for every $\sigma$ the ordered unit list in (6) has $k(\sigma)$ entries with finite limits $X_j(\sigma)$, where $1\le k(\sigma)\le1+E$, and all other entries tend to $+\infty$. For all $\sigma,\rho$, $\Phi_i(\sigma,\rho)\to\mathcal D\sum_{j\le k(\sigma)}e^{-\rho X_j(\sigma)}$.

> **⟨2⟩1.** For $i\ge i_1(\sigma,\rho)$, $\sum_{e\in L^1_m}e^{-\rho X}\le(1+E)e^{\rho\bar K(\sigma)}$.
>
> **Proof.** The sum is $e^{\rho K_i(\sigma)}\sum_{L^1_m}e^{-\frac tme}$. Since $t/m\to\infty$, $t\ge2m$ for large $i$. Use CF0(iv) and ⟨1⟩3.
>
> **⟨2⟩2.** For every $\sigma$ and $x\in\mathbb R$, at most $\lfloor1+E\rfloor$ entries satisfy $X\le x$ once $i\ge i_2(\sigma,x)$.
>
> **Proof.** For each $\rho$ and $i\ge i_1(\sigma,\rho)$ the number is at most $e^{\rho x}(1+E)e^{\rho\bar K(\sigma)}$. Choose one dyadic $\rho$ so small that this is less than $\lfloor1+E\rfloor+1$.
>
> **⟨2⟩3. QED.** Extract limits in $(-\infty,\infty]$ of the first $\lfloor1+E\rfloor$ entries for the countably many $\sigma$. They are bounded below by $-\bar K(\sigma)$. The first limit is finite because it is $-\lim K_i(\sigma)\in[-\bar K(\sigma),0]$. By ⟨2⟩2 all later entries tend to $\infty$. By ⟨2⟩1 at $\rho/2$, entries with $X>x$ contribute at most $e^{-\rho x/2}(1+E)e^{\rho\bar K(\sigma)/2}$ for large $i$. This gives the convergence.

**⟨1⟩5.** After a further subsequence, for every $\rho$ the ordered lists of $Y$ in (6) converge entry by entry in $[0,\infty]$ with constant labels. The finite limits form a locally finite list $Y_l(\rho)\ge0$ with weights $w_l(\rho)\in\{d_p\}$, and $\Phi_i(\sigma,\rho)\to\sum_lw_l(\rho)e^{-\sigma Y_l(\rho)}$ for all $\sigma$.

**Proof.** By ⟨1⟩4, $\Phi_i(\sigma,\rho)$ is bounded in $i$ at each $(\sigma,\rho)$. At most $e^y\Phi_i(1,\rho)$ entries satisfy $Y\le y$, so diagonal extraction applies. The limits are nonnegative by ⟨1⟩3. Entries with $Y>y$, $y\ge0$, contribute at most $e^{-\sigma y/2}\Phi_i(\sigma/2,\rho)$, so no weight is lost.

**⟨1⟩6. QED.** By ⟨1⟩4–5 the limits satisfy the inputs of CF1 with $\mathcal W=\{d_p\}$. So $X_j(1)\ge0$ for every $j$. But $\min_jX_j(1)=-\lim_iK_i(1)\le-\frac12$ by ⟨1⟩3. This is a contradiction.

## 5. CF3. The floor

**Output CF3.** *Given $\mathcal C$ and $E$, there are $\theta\in(0,1]$, $M\in\mathbb N$ and, with $\theta_1=2^{-M}\theta$, constants $A_r<\infty$ for $r\in\mathbb N$, all depending only on $\mathcal C$ and $E$, with the following property. Every (F) with (Heat) satisfies exactly one of these statements.*

- ***(Floor)*** *$\kappa_n>\theta_1$ for every $n\in\mathcal N$.*
- ***(Decay)*** *$\kappa_n\le\theta_1$ for some $n\in\mathcal N$. For every such $n$, all $i\ge0$ and all $r\in\mathbb N$,*
$$
\kappa_{2^in}\le\min\big(2^i\theta_1,\ 2^{-\lfloor i/M\rfloor}\theta,\ A_r2^{-ri}\big).\tag{6a}
$$

The two statements are mutually exclusive and exhaustive by the value of $\kappa_n$. What has to be proved is (6a).

**⟨1⟩1.** Take $\theta,M$ from CF2 for $c_a\equiv2$. If $\kappa_n\le\theta_1$, then $\kappa_{2^in}\le\min(2^i\theta_1,\theta)$ for all $i\ge0$.

**Proof.** The bound $2^i\theta_1$ is CF0(iii), and it gives $\kappa_{2^in}\le\theta$ for $i\le M$. Let $i\ge M$ and suppose $\kappa_{2^jn}\le\theta$ for all $0\le j\le i$. Then (5) applies at $2^in$, since $2^{i-M}n\in\mathcal N$, and gives $\kappa_{2^in}\le\frac12\theta$. By CF0(iii), $\kappa_{2^{i+1}n}\le\theta$.

**⟨1⟩2.** $\kappa_{2^in}\le2^{-\lfloor i/M\rfloor}\theta$ for all $i\ge0$.

**Proof.** Induction on $i$. For $i<M$ this is ⟨1⟩1. For $i\ge M$ put $h=\lfloor i/M\rfloor$. The indices $i-1,\dots,i-M$ have integer part $h$ or $h-1$ after division by $M$, so by induction their values are at most $2^{-(h-1)}\theta$. By ⟨1⟩1, (5) applies and halves this bound.

**⟨1⟩3.** $\kappa_{2^in}\le A_r2^{-ri}$ for all $i\ge0$.

**Proof.** Take $\theta',M'$ from CF2 for $c_a=2^{ra}$, and $i_0$ with $2^{-\lfloor i/M\rfloor}\theta\le\theta'$ for $i\ge i_0$. They depend only on $\mathcal C,E,r$. For $i\ge i_0+M'$, ⟨1⟩2 and (5) give $\kappa_{2^in}\le2^{-ra}\kappa_{2^{i-a}n}$ for some $1\le a\le M'$. Here $i-a\ge i_0$. Iterate until the index $i'$ satisfies $i_0\le i'<i_0+M'$. Then $\kappa_{2^in}\le2^{-r(i-i')}\theta'\le2^{r(i_0+M')}2^{-ri}$. For $i<i_0+M'$ use $\kappa_{2^in}\le\theta\le1$. Put $A_r=2^{r(i_0+M')}$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3 give (6a).

**After a crossing.** (6a) does not say that $\kappa$ decreases at once. It allows $\kappa_{2^in}$ to exceed $\theta_1$ again for some $i<M^2$, but never to exceed $\theta$. From $i=M^2$ on it is at most $\theta_1$. So we do not claim that the sets $\{\kappa_n\le\theta_1\}$ are nested in $n$.

## 6. CF4. The closed limits in the two cases

**Limit records.** Take data $(F_i)$ on orbits $\mathcal N_i=\{\nu_i2^k\}$ with the same $\mathcal C$ and $E$, and $n_i\in\mathcal N_i$ with $n_i/\nu_i\to\infty$.

**Lemma R.** *After passing to a subsequence, the following holds for all $a\in\mathbb Z$. The ordered levels at size $2^an_i$ converge entry by entry in $[0,\infty]$ with constant labels. The finite limits form a locally finite list, the levels of an operator $D^{(a)}=\bigoplus_pD^{(a)}_p\ge0$, with $0$ a level of $D_1^{(a)}$. The normalised traces at every aspect $b>0$ converge to $W_p^{(a)}(b)=\operatorname{Tr}e^{-bD^{(a)}_p}<\infty$, and $\kappa_{2^an_i}\to\kappa^{(a)}\in[0,\frac23g]$. With $Q^{(a)}=\sum_pd_pW_p^{(a)}$, for all $a,a'\in\mathbb Z$, $\sigma=2^a$, $\rho=2^{a'}$,*
$$
e^{\frac\sigma\rho\kappa^{(a')}}W^{(a')}(\tfrac\sigma\rho)=C\,e^{\frac\rho\sigma\kappa^{(a)}}W^{(a)}(\tfrac\rho\sigma),\qquad
e^{\frac\sigma\rho\kappa^{(a')}}Q^{(a')}(\tfrac\sigma\rho)=\mathcal D\,e^{\frac\rho\sigma\kappa^{(a)}}W_1^{(a)}(\tfrac\rho\sigma).\tag{7}
$$
*Moreover $Q^{(a)}(1)\le\mathcal D(1+E)$ and $Q^{(a)}\le\mathcal D^2W^{(a)}_1$.*

*If all $(F_i)$ are **one fixed family** on one orbit, these records and the members of the set $\Omega$ of [VR4](../vacuum-return/limits.md#1-the-set-of-limits) for that family determine each other. The operators $D^{(a)}$ are the same, $\gamma^{(a)}=2\kappa^{(a)}-\frac12\kappa^{(a+1)}$ and $\kappa^{(a)}=\sum_{j\ge0}\gamma^{(a+j)}/(2\cdot4^j)$.*

**⟨1⟩1.** The limits exist.

**Proof.** Let $n=2^an_i$. For fixed $j$ and large $i$, VR4(i) bounds $Q_n(2^{-j}n)$ by a number depending on $\mathcal D,E,j$ only. So the number of levels in $[0,x]$ is at most $e^xQ_n(n)$, and levels above $x$ contribute at most $e^{-bx/2}Q_n(bn/2)$ at aspect $b$. Both are bounded uniformly in large $i$, by monotonicity in $b$. Extract diagonally over $a$. The level $0$ occurs in $L^1_n$. Use CF0(i) for $\kappa$.

**⟨1⟩2.** (7) and the last claims hold.

**Proof.** As in CF0 ⟨1⟩2, $e^{-fmt}Z_p(t,m)=e^{\frac mt\kappa_t}\sum_{e}e^{-\frac mte}$ over the levels of puncture $p$ at size $t$. Insert this in (Turn) and in (1) with $m=2^an_i$ and $t=2^{a'}n_i$, and use ⟨1⟩1. Finally $Q_n(n)\le Q_n(n/2)=\mathcal D(1+\varepsilon_n)$, and $J\le\mathcal D^2Z_1$ by VR0(i).

**⟨1⟩3.** The last statement, on one fixed family, holds.

> **⟨2⟩1.** A limit record gives a member of $\Omega$, with $\gamma^{(a)}=2\kappa^{(a)}-\frac12\kappa^{(a+1)}$.
>
> **Proof.** By CF0(i), $\kappa_n=\frac12\gamma_n+\frac14\kappa_{2n}$, so $\gamma_n=2\kappa_n-\frac12\kappa_{2n}$. The coordinates of VR4 are the $\gamma_n$ and the normalised traces at dyadic aspects. Both converge along the subsequence by ⟨1⟩1, and at each fixed coordinate the sizes involved are eventually on the orbit.
>
> **⟨2⟩2.** A member of $\Omega$ determines the limit record of every further extraction from its defining subsequence.
>
> **Proof.** Apply ⟨1⟩1 along that subsequence. The series in CF0(i) is dominated by the one with $\gamma$ replaced by $g$, which gives the formula for $\kappa^{(a)}$. The dyadic traces in each puncture determine the levels and multiplicities of $D_p^{(a)}$, by VR4 ⟨1⟩2⟨2⟩QED, and hence the traces at all $b>0$.
>
> **⟨2⟩3. QED.** The two assignments are inverse to each other.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3. Step ⟨1⟩3 is the referee's repair of the first edition, checked by the author.

**Output CF4.** *(i) Let a limit record have $\kappa^{(a)}=0$ for all $a\in\mathbb Z$. Then there are finitely many distinct $\varphi_\alpha\ge0$, the least being $0$, and vectors $v^\alpha\in\mathbb Z_{\ge0}^{\{p\}}$ with*
$$
v^\alpha=Cv^\alpha,\quad v^\alpha_1\ge1,\quad\sum_\alpha v^\alpha_1\le1+E,\qquad
W^{(a)}_p(b)=\sum_\alpha v^\alpha_p\,e^{-\varphi_\alpha4^ab}\quad(a\in\mathbb Z,\ b>0).\tag{8}
$$
*(ii) For one fixed family with (Heat) on its orbit these are equivalent. (A) (Decay). (B) For some $\omega\in\Omega$ and some $a$, $D_1^{(a)}$ acts on a finite-dimensional space. (C) Every $\omega\in\Omega$ has the form (8).*

*(iii) Under (Floor), every $\omega\in\Omega$ and $a\in\mathbb Z$ satisfy $\kappa^{(a)}\ge\theta_1$ and $\operatorname{Tr}e^{-bD^{(a)}_1}\ge\mathcal D^{-1}e^{\theta_1/b-\frac23gb}$ for $b\in2^{\mathbb Z}$.*

*(iv) For $K=2^J$, $J\ge1$, put $\alpha_n(K)=\log\dfrac{Z_1(n,Kn)}{Z_1(Kn,n)}$. Under (Decay), $\alpha_n(K)\to0$. So $\limsup_n|\alpha_n(K)|>0$ for one $K$ implies (Floor).*

**⟨1⟩1.** For a record as in (i) there are $\varphi_1,\dots,\varphi_k\ge0$ with $1\le k\le1+E$ such that for every $a$ the levels of $D_1^{(a)}$ are $4^a\varphi_1,\dots,4^a\varphi_k$, and the levels of $D^{(a)}$ with weights $d_p$ form the measure $\mathcal D\sum_j\delta_{4^a\varphi_j}$.

**Proof.** For $\sigma=2^a$ let $X$ run through $e/\sigma$, $e$ a level of $D^{(a)}_1$. For $\rho=2^{a'}$ let $Y$ run through $e/\rho$, $e$ a level of $D^{(a')}$. With $\kappa\equiv0$ the second identity in (7) is (2). For $\rho\le\sigma$ its left side is at most $Q^{(a')}(1)\le\mathcal D(1+E)$. Let $\rho\to0$ to see that $D_1^{(a)}$ has at most $1+E$ levels. It has at least the level $0$. So CF1 applies. It gives $e=\sigma X=\sigma^2\varphi_j$ and $e=\rho Y=\rho^2\varphi_j$ with the stated weights.

**⟨1⟩2.** (i) holds.

> **⟨2⟩1.** Let $\varphi_\alpha$ be the distinct values among the $\varphi_j$, and $v^\alpha_p(a)$ the multiplicity of $4^a\varphi_\alpha$ in $D^{(a)}_p$. Then $v_1^\alpha(a)\ge1$ does not depend on $a$, $\sum_\alpha v^\alpha_1\le1+E$, one $\varphi_\alpha$ is $0$, and $v(a)=(v^\alpha(a))_\alpha$ takes finitely many values as $a$ varies.
>
> **Proof.** By ⟨1⟩1 all levels of $D^{(a)}$ occur in $D^{(a)}_1$, whose multiplicities are those of the $\varphi_j$. Also $\sum_pd_pv_p^\alpha(a)=\mathcal Dv^\alpha_1$ is bounded, and the entries are nonnegative integers.
>
> **⟨2⟩2.** $\sum_\alpha\big(v^\alpha(a')-Cv^\alpha(a)\big)e^{-\varphi_\alpha2^{a+a'}}=0$ for all $a,a'\in\mathbb Z$.
>
> **Proof.** This is the first identity in (7) with $\kappa\equiv0$, since $4^{a'}\cdot\frac\sigma\rho=4^a\cdot\frac\rho\sigma=2^{a+a'}$.
>
> **⟨2⟩3.** There is $\hat v$ with $\hat v^\alpha=Cv^\alpha(a)$ for all $a$ and $\alpha$, and $\hat v=v(a)$ for infinitely many $a\to+\infty$.
>
> **Proof.** By ⟨2⟩1 some value $\hat v$ is taken for all $a'$ in an infinite set $H\subset\mathbb Z$ unbounded above. Fix $a$ and let $a'\to\infty$ in $H$. The exponents $\varphi_\alpha$ are distinct, so every coefficient in ⟨2⟩2 vanishes, by induction from the least exponent.
>
> **⟨2⟩4. QED.** Taking $a\in H$ in ⟨2⟩3 gives $\hat v^\alpha=C\hat v^\alpha$. Now fix any $a'$ and let $a\to\infty$ in $H$ in ⟨2⟩2. This gives $v^\alpha(a')=C\hat v^\alpha=\hat v^\alpha$. So $v^\alpha(a')=v^\alpha$ is constant and $v^\alpha=Cv^\alpha$.

**⟨1⟩3.** (ii) holds.

> **⟨2⟩1.** (A) implies (C).
>
> **Proof.** Each $\kappa^{(a)}$ of a member of $\Omega$ is a limit of values $\kappa_n$ with $n\to\infty$, so it is $0$ by (6a). Use (i).
>
> **⟨2⟩2.** (C) implies (B).
>
> **Proof.** $\Omega\ne\varnothing$ by VR4(ii), and the spaces in (8) are finite dimensional.
>
> **⟨2⟩3.** (B) implies (A).
>
> **Proof.** Let $D_1^{(a)}$ act on a space of dimension $k<\infty$ and let $j\ge0$. The second identity in (7), with $a$ in place of $a'$ and $a-j$ in place of $a$, reads $e^{2^{-j}\kappa^{(a)}}Q^{(a)}(2^{-j})=\mathcal De^{2^j\kappa^{(a-j)}}W_1^{(a-j)}(2^j)$. As $0$ is a level of $D_1^{(a-j)}$, the right side is at least $\mathcal De^{2^j\kappa^{(a-j)}}$. The left side is at most $e^{\frac23g}\mathcal D^2k$. So $\kappa^{(a-j)}\to0$ as $j\to\infty$. Some $\kappa^{(a-j)}$ is less than $\theta_1$, and it is a limit of values $\kappa_n$ on the orbit. So $\kappa_n<\theta_1$ for some $n\in\mathcal N$.
>
> **⟨2⟩4. QED.** Steps ⟨2⟩1–3.

**⟨1⟩4.** (iii) holds.

**Proof.** The first claim passes to the limit. For $b=2^{-j}$ with any $j\in\mathbb Z$, the identity displayed in ⟨1⟩3⟨2⟩3 gives $Q^{(a)}(b)\ge\mathcal De^{\kappa^{(a-j)}/b-b\kappa^{(a)}}\ge\mathcal De^{\theta_1/b-\frac23gb}$. Use $Q^{(a)}\le\mathcal D^2W_1^{(a)}$.

**⟨1⟩5.** (iv) holds.

**Proof.** By VR0(i), $\alpha_n(K)=\log\big(\mathcal DZ_1(n,Kn)/J(n,Kn)\big)$. Under (Decay) every limit point of $\alpha_n(K)$ is $\log\big(\mathcal DW_1^{(0)}(K)/Q^{(0)}(K)\big)$ for a member of $\Omega$, and $|\alpha_n(K)|\le\log\mathcal D$. By (8) and the first row $\sum_pd_pv^\alpha_p=\mathcal Dv^\alpha_1$ of $v^\alpha=Cv^\alpha$, this is $0$. The last claim follows from CF3.

**⟨1⟩6. QED.** Steps ⟨1⟩1–5.

## 7. CF5. Compact families

**Inputs.** $\mathcal X$ is a nonempty compact topological space and $\mathcal N$ one doubling orbit. For each $x\in\mathcal X$ there are data (F) on $\mathcal N$, on spaces that do not depend on $x$, with $x\mapsto T_{p,n}(x)$ continuous. (Heat) holds with **one** $E$ for all $x\in\mathcal X$ and all $n\in2\mathcal N$. $\theta_1,\theta,M$ are those of CF3 for $\mathcal C,E$.

**Output CF5.** *(i) Each $\kappa_n$ is continuous on $\mathcal X$. The set $U$ of points with (Decay) is open, and $\mathcal X\setminus U=\{x:\kappa_n(x)>\theta_1\ \forall n\in\mathcal N\}$.*

*(ii) If $U=\mathcal X$, then $\sup_{\mathcal X}\kappa_n\to0$ as $n\to\infty$.*

*(iii) These are equivalent. (a) Some $x\in\mathcal X$ satisfies (Floor). (b) $\limsup_n\sup_{x\in\mathcal X}\gamma_n(x)>0$, where $\gamma_n=n\log(\lambda_n^2/\lambda_{2n})$.*

*(iv) Suppose that for some $K=2^J$, $J\ge1$, and $\alpha_0>0$ there are infinitely many $n\in\mathcal N$, each with a point $x_n\in\mathcal X$ such that $|\alpha_n(K;x_n)|\ge\alpha_0$. Then (a) holds.*

**⟨1⟩1.** (i) holds.

**Proof.** $\lambda_n(x)>0$ is continuous, so $\gamma_n$ is continuous, with values in $[0,g]$. The series in CF0(i) converges uniformly on $\mathcal X$, so $\kappa_n$ is continuous. By CF3, $x\in U$ if and only if $\kappa_n(x)<\theta_1$ for some $n$, because $\kappa_n(x)\to0$ on $U$. So $U=\bigcup_n\{\kappa_n<\theta_1\}$ is open. The complement is described by (Floor).

**⟨1⟩2.** (ii) holds.

**Proof.** By ⟨1⟩1 and compactness, finitely many sets $\{\kappa_{n_j}<\theta_1\}$ cover $\mathcal X$. By (6a), on the $j$th set $\kappa_{2^in_j}\le2^{-\lfloor i/M\rfloor}\theta$ for all $i\ge0$. Every $n\in\mathcal N$ with $n\ge\max_jn_j$ is $2^{i}n_j$ with $i=\log_2(n/n_j)$, for each $j$. So $\sup_{\mathcal X}\kappa_n\le\max_j2^{-\lfloor\log_2(n/n_j)/M\rfloor}\theta$.

**⟨1⟩3.** (iii) holds.

**Proof.** By CF0(i), $\frac12\gamma_n\le\kappa_n\le\sum_i\frac1{2\cdot4^i}\gamma_{2^in}$. So $\sup_{\mathcal X}\kappa_n\to0$ if and only if $\sup_{\mathcal X}\gamma_n\to0$. If (a) holds, $\sup_{\mathcal X}\kappa_n>\theta_1$ for all $n$, which gives (b). If (a) fails, $U=\mathcal X$ by CF3, and (ii) excludes (b).

**⟨1⟩4.** (iv) holds.

**Proof.** Suppose (a) fails. By (ii), $\sup_{\mathcal X}\kappa_n\to0$. Let $n_i\to\infty$ run through the given sizes. Lemma R applies to the data at $x_{n_i}$ centred at $n_i$, and gives after a subsequence a limit record with $\kappa^{(a)}=0$ for all $a\in\mathbb Z$. By CF4(i) and the computation in CF4 ⟨1⟩5, $\alpha_{n_i}(K;x_{n_i})\to0$ along it. This contradicts $|\alpha_{n_i}(K;x_{n_i})|\ge\alpha_0$.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

## 8. What the floor cannot give

**Output CF6.** *Let $T$ satisfy (F), (Heat) and (Floor). Then $T\oplus T$, with the label of each summand kept, satisfies (F), (Heat) with $1+E$ replaced by $2(1+E)$, and (Floor), with the same numbers $\kappa_n$. It has $Q_n(m)\ge2$ for all $n\in\mathcal N$ and $m>0$. So (Floor) does not imply the joint test [VR5(a)](../vacuum-return/limits.md#2-the-joint-test), nor a simple joint ground of the closed limits.*

**⟨1⟩1.** (F) and (Heat) hold as stated, and $\Lambda_n$, $f$, $\kappa_n$ are unchanged.

**Proof.** All traces double, so (Turn) persists. The norm $\lambda_n$ is unchanged. $1+\varepsilon_n$ is a trace divided by $\lambda_n^{n/2}$ and doubles.

**⟨1⟩2.** (Floor) holds for $T\oplus T$, with the threshold of its own heat bound.

**Proof.** $\kappa_n$ is bounded below by a positive number, so it does not tend to $0$. By CF3 for the new heat bound, (Decay) fails.

**⟨1⟩3. QED.** $\lambda_n$ occurs twice in $T_{1,n}\oplus T_{1,n}$, so $Q_n(m)\ge2$ for all $m>0$, and VR5(a) fails for every $K$. VR5 (a)⇔(d) gives the last claim.
