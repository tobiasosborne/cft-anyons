# Can one size show that a rule flows to a constant record?

*22 December 2026. PR151, doubling part (VR3), by Claude Opus 5.6. [Guide and status](README.md) · [Closed traces](closed.md) · [Limits](limits.md)*

**Question.** Compare the closed traces of one rule at size $n$ and at size $2n$. Is there an estimate for this doubling that uses only the turn and positivity, for an arbitrary category?

**Answer.** Yes. One number $\varepsilon_n\ge0$ satisfies $\varepsilon_{2n}\le84\,\mathcal D^3\varepsilon_n^2$ once it is below an explicit threshold $\varepsilon_0(\mathcal C)$. The traces then converge to a constant vector $v=Cv$ with $v_1=1$, doubly exponentially in the number of steps and uniformly on compact sets of aspect ratios. Along a doubling orbit every other rule keeps $\varepsilon_n>\varepsilon_0$ at **every** size. The theorem names no phase. It does not say what happens above the threshold. It compares closed traces only. No retained local variables are identified and no marked products are integrated.

The mechanism resembles the renormalisation inequalities for crossing probabilities, for example in Duminil-Copin, Sidoravicius and Tassion, [arXiv:1505.04159](https://arxiv.org/abs/1505.04159), and the stability of trivial tensor fixed points in Kennedy and Rychkov, [arXiv:2107.11464](https://arxiv.org/abs/2107.11464). These are analogies. Neither is used.

## 1. The inequality

**Inputs.** Data (F) and VR0 of the [closed part](closed.md#1-families-of-transfers). For $n\in\mathcal N$ and $m\in2\mathcal N$ put
$$
 \gamma_n=2n\Lambda_n-n\Lambda_{2n},\qquad 1+\varepsilon_m=\frac{Z_1(m/2,m)}{\lambda_m^{m/2}} .                                \tag{1}
$$
Let $\delta_{\mathcal C}=\min\{|\sum_pd_pk_p-\mathcal D|:k_p\in\mathbb Z_{\ge0},\ \sum_pd_pk_p\ne\mathcal D\}$. It is positive because only finitely many $k$ have $\sum d_pk_p\le2\mathcal D$. Put
$$
 \varepsilon_0=\frac{\min(1,\delta_{\mathcal C})}{300\,\mathcal D^3}.
$$

**Output VR3.** *(i) $\gamma_n\ge0$ and $\varepsilon_m\ge0$. Moreover*
$$
 1+\varepsilon_m=\frac{Q_m(m/2)}{\mathcal D}=e^{\gamma_{m/2}}\,q_{m/2}(m).                                                      \tag{2}
$$
*(ii) If $\varepsilon_n\le\varepsilon_0$ for some $n\in2\mathcal N$, then $\varepsilon_{2n}\le84\,\mathcal D^3\varepsilon_n^2\le0.28\,\varepsilon_n$. Hence $84\mathcal D^3\varepsilon_{2^kn}\le(84\mathcal D^3\varepsilon_n)^{2^k}$ for all $k\ge0$.*

*So for each $n\in2\mathcal N$ either $\varepsilon_{2^kn}>\varepsilon_0$ for all $k\ge0$, or $\varepsilon_{2^kn}\to0$ doubly exponentially.*

*(iii) Suppose $\varepsilon_n\le\varepsilon_0$, $n\in2\mathcal N$. Let $v_p$ be the number of eigenvalues $\mu$ of $T_{p,n}$ with $(\mu/\lambda_n)^{n/2}>\frac12$. Then $v_1=1$ and $\sum_pd_pv_p=\mathcal D$. The eigenvalues counted satisfy $(\mu/\lambda_n)^{n/2}\ge1-2\mathcal D\varepsilon_n$ and all others $(\mu/\lambda_n)^{n/2}\le2\mathcal D\varepsilon_n$. For every real $b\ge\frac12$*
$$
 \sum_pd_p\Big|\frac{Z_p(n,bn)}{\lambda_n^{bn}}-v_p\Big|\le4b\,\mathcal D\,\varepsilon_n .                                       \tag{3}
$$

**⟨1⟩1.** (i) holds.

**Proof.** $\gamma_n\ge0$ is VR0(iii). The first equality in (2) is VR0(3). For the second write $Z_1(m/2,m)=q_{m/2}(m)\lambda_{m/2}^m$ and $\gamma_{m/2}=m\Lambda_{m/2}-\frac m2\Lambda_m$. Both factors on the right are at least one.

**⟨1⟩2.** Let $\varepsilon=\varepsilon_n\le\varepsilon_0$. List the eigenvalues of $T_n$ as $\mu_i$ with weights $w_i\ge1$, put $x_i=(\mu_i/\lambda_n)^{n/2}\in[0,1]$ and $I=\{i:x_i>\frac12\}$. Then
$$
 \sum_{i\in I}w_i(1-x_i)+\sum_{i\notin I}w_ix_i\le2\mathcal D\varepsilon,\qquad\sum_{i\in I}w_i=\mathcal D .                   \tag{4}
$$

**Proof.** $\sum w_ix_i=Q_n(n/2)=\mathcal D(1+\varepsilon)$ and $\sum w_ix_i^2=Q_n(n)\ge\mathcal D$ by VR0(ii), so $\sum w_ix_i(1-x_i)\le\mathcal D\varepsilon$. On $I$ use $1-x\le2x(1-x)$ and off $I$ use $x\le2x(1-x)$. For the second claim $\sum_Iw_i-\sum w_ix_i=\sum_Iw_i(1-x_i)-\sum_{I^c}w_ix_i$ has modulus at most $2\mathcal D\varepsilon$. So $\sum_Iw_i$ differs from $\mathcal D$ by at most $3\mathcal D\varepsilon<\delta_{\mathcal C}$. It is a sum $\sum d_pk_p$ with integers $k_p\ge0$.

**⟨1⟩3.** $q_n(n)\le1+4\mathcal D\varepsilon^2$. The set $I$ contains exactly one eigenvalue of $T_{1,n}$, and $q_n(n/2)\le1+2\mathcal D\varepsilon$.

**Proof.** Weights are at least one, so $\sum_{I^c}w_ix_i^2\le(\sum_{I^c}w_ix_i)^2\le4\mathcal D^2\varepsilon^2$. Thus $\mathcal Dq_n(n)=Q_n(n)\le\mathcal D+4\mathcal D^2\varepsilon^2$. The top eigenvalue of $T_{1,n}$ has $x=1$. A second one in $I$ would give $q_n(n)>\frac54$, but $4\mathcal D\varepsilon^2<\frac14$. The unit eigenvalues off $I$ contribute at most $2\mathcal D\varepsilon$ to $q_n(n/2)$ by (4).

**⟨1⟩4.** (iii) holds.

**Proof.** The counts and the two bounds on single eigenvalues are ⟨1⟩2–3, since $w_i\ge1$. For $b\ge\frac12$ the exponent $2b$ is at least one, so $1-x^{2b}\le2b(1-x)$ and $x^{2b}\le x$. The left side of (3) is at most $2b\sum_Iw_i(1-x_i)+\sum_{I^c}w_ix_i\le2b\cdot2\mathcal D\varepsilon$ by (4).

**⟨1⟩5.** $e^{\gamma_n/2}\le e^{\gamma_{n/2}}\,\dfrac{1+2\mathcal D\varepsilon}{1-8\varepsilon}$.

> **⟨2⟩1.** $\lambda_{2n}^{n/2}\ge\dfrac{J(n,2n)}{J(n/2,2n)}$.
>
> **Proof.** $Z_1(2n,n)\le\lambda_{2n}^{n/2}Z_1(2n,n/2)$. By VR0(3), $\mathcal DZ_1(2n,m)=J(m,2n)$ for $m=n$ and $m=n/2$.
>
> **⟨2⟩2.** $J(n,2n)\ge\mathcal D(1-8\varepsilon)\lambda_n^{2n}$.
>
> **Proof.** $Q_n(2n)=\sum w_ix_i^4\ge\sum_Iw_i(1-4(1-x_i))\ge\mathcal D-8\mathcal D\varepsilon$ by (4).
>
> **⟨2⟩3.** $J(n/2,2n)\le\mathcal D(1+2\mathcal D\varepsilon)e^{-\gamma_{n/2}}\lambda_{n/2}^{2n}$.
>
> **Proof.** $Q_{n/2}(2n)\le Q_{n/2}(n)=\mathcal D\,Z_1(n,n/2)\lambda_{n/2}^{-n}=\mathcal D\,q_n(n/2)\,\lambda_n^{n/2}\lambda_{n/2}^{-n}$. The last factors equal $e^{-\gamma_{n/2}}$. Use ⟨1⟩3.
>
> **⟨2⟩QED.** From $\gamma_{n/2}=n\Lambda_{n/2}-\frac n2\Lambda_n$ one has $2n\Lambda_n-2n\Lambda_{n/2}=n\Lambda_n-2\gamma_{n/2}$. Steps ⟨2⟩1–3 give $\frac n2\Lambda_{2n}\ge n\Lambda_n-\gamma_{n/2}+\log\frac{1-8\varepsilon}{1+2\mathcal D\varepsilon}$. Insert this in $\frac12\gamma_n=n\Lambda_n-\frac n2\Lambda_{2n}$.

**⟨1⟩6.** $Q_{2n}(n/2)\le\mathcal D(1+\eta)$ with $0\le\eta\le8\mathcal D\varepsilon$.

**Proof.** By VR0(3), $Q_{2n}(n/2)=\mathcal D\,q_{n/2}(2n)\,\lambda_{n/2}^{2n}\lambda_{2n}^{-n/2}$. The exponent of the last two factors is $2n\Lambda_{n/2}-\frac n2\Lambda_{2n}=2\gamma_{n/2}+\frac12\gamma_n$. By (2) at $m=n$, $q_{n/2}(2n)e^{\gamma_{n/2}}\le q_{n/2}(n)e^{\gamma_{n/2}}=1+\varepsilon$ and $e^{\gamma_{n/2}}\le1+\varepsilon$. With ⟨1⟩5 one may take
$$
 1+\eta=(1+\varepsilon)^3\,\frac{1+2\mathcal D\varepsilon}{1-8\varepsilon}.
$$
Since $\mathcal D\ge2$ and $\varepsilon\le1/2400$, $\log(1+\eta)\le3\varepsilon+2\mathcal D\varepsilon+8.03\,\varepsilon\le7.6\,\mathcal D\varepsilon\le0.007$. So $\eta\le7.6\cdot1.01\,\mathcal D\varepsilon\le8\mathcal D\varepsilon$.

**⟨1⟩7.** $\varepsilon_{2n}\le84\,\mathcal D^3\varepsilon^2$.

> **⟨2⟩1.** List the eigenvalues of $T_{2n}$ as $\mu'_i$ with weights $w'_i$, put $y_i=(\mu'_i/\lambda_{2n})^{n/2}$ and $I'=\{y_i>\frac12\}$. Then $\sum_{I'}w'_i(1-y_i)+\sum_{I'^c}w'_iy_i\le\frac87\mathcal D\eta$.
>
> **Proof.** $\sum w'_iy_i=Q_{2n}(n/2)\le\mathcal D(1+\eta)$ and $\sum w'_iy_i^4=Q_{2n}(2n)\ge\mathcal D$, so $\sum w'_i(y_i-y_i^4)\le\mathcal D\eta$. For $y\le\frac12$, $y-y^4\ge\frac78y$. For $y\ge\frac12$, $y-y^4=(1-y)\,y(1+y+y^2)\ge\frac78(1-y)$.
>
> **⟨2⟩2.** $\sum_{I'}w'_i=\mathcal D$.
>
> **Proof.** $Q_{2n}(n/2)\ge Q_{2n}(2n)\ge\mathcal D$, so it lies in $[\mathcal D,\mathcal D(1+\eta)]$. As in ⟨1⟩2 the sum differs from $\mathcal D$ by at most $(\frac87+1)\mathcal D\eta\le\frac{120}7\mathcal D^2\varepsilon<\delta_{\mathcal C}$.
>
> **⟨2⟩QED.** $\mathcal D(1+\varepsilon_{2n})=Q_{2n}(n)=\sum w'_iy_i^2\le\mathcal D+(\sum_{I'^c}w'_iy_i)^2\le\mathcal D+\frac{64}{49}\mathcal D^2\eta^2$. So $\varepsilon_{2n}\le\frac{64}{49}\cdot64\,\mathcal D^3\varepsilon^2\le84\mathcal D^3\varepsilon^2$.

**⟨1⟩QED.** By ⟨1⟩7 and the choice of $\varepsilon_0$, $84\mathcal D^3\varepsilon_n\le0.28$, so $\varepsilon_{2n}\le\varepsilon_0$ and the step repeats. If $\varepsilon_{2^kn}\le\varepsilon_0$ for one $k$, start there. With ⟨1⟩1 and ⟨1⟩4 this proves (i)–(iii).

## 2. All aspect ratios, the limit vector and openness

**Output VR3.1.** *Let $\varepsilon_n\le\varepsilon_0$, $n_k=2^kn$, and let $v^{(k)}$ be the vector of VR3(iii) at $n_k$.*

*(i) For large $k$ the vector $v^{(k)}=v$ is constant and $v=Cv$, $v_1=1$. For all $0<b_0<b_1<\infty$*
$$
 \sup_{b_0\le b\le b_1}\Big|\frac{Z_p(n_k,bn_k)}{\lambda_{n_k}^{bn_k}}-v_p\Big|\longrightarrow0\qquad(k\to\infty).               \tag{5}
$$
*(ii) Put $\alpha_m(K)=\log\dfrac{Z_1(m,Km)}{Z_1(Km,m)}$ for $K=2^j$, $j\ge1$. If $8K\varepsilon_{n_k}\le1$ then $|\alpha_{n_k}(K)|\le(8K+2\mathcal D)\,\varepsilon_{n_k}$. So $\alpha_{n_k}(K)\to0$ as $k\to\infty$ at fixed $K$. At fixed $k$, with $N_p$ the multiplicity of $\lambda_{n_k}$ in $T_{p,n_k}$,*
$$
 \lim_{K\to\infty}\alpha_{n_k}(K)=\log\frac{\mathcal DN_1}{\sum_pd_pN_p} .                                                       \tag{6}
$$
*(iii) Let the $T_{p,n}$ depend continuously on a point $x$ of a topological space $X$, on spaces independent of $x$. The set $U_n=\{x:\varepsilon_n(x)<\varepsilon_0\}$ is open, the limit vector $v(x)$ is locally constant on it, and the convergence in (i) is uniform on it. If $X$ is connected and $x_0,x_1\in\bigcup_{k\ge0}U_{n_k}$ have $v(x_0)\ne v(x_1)$, then some $x\in X$ has $\varepsilon_{n_k}(x)\ge\varepsilon_0$ for all $k\ge0$.*

**⟨1⟩1.** For $m\in\mathcal N$ and $j\ge0$, $2^jm\Lambda_m-m\Lambda_{2^jm}=G_j(m)$ with
$$
 G_j(m)=\sum_{i=1}^j2^{\,j+1-2i}\,\gamma_{2^{i-1}m},\qquad 0\le G_j(m)\le\frac{2^{j+1}}3\max_{i<j}\gamma_{2^im}.                    \tag{7}
$$

**Proof.** Iterate $\Lambda_{2m}=2\Lambda_m-\gamma_m/m$. The geometric sum of $2^{j+1-2i}$ over $i\ge1$ is $2^{j+1}/3$.

**⟨1⟩2.** (5) holds with $v^{(k)}$ in place of $v$.

> **⟨2⟩1.** It holds for $b_0\ge\frac12$.
>
> **Proof.** This is (3).
>
> **⟨2⟩2.** For fixed $j\ge1$, $Q_{n_k}(2^{-j}n_k)\to\mathcal D$.
>
> **Proof.** With $m=n_{k-j}$, VR0(3) gives $Q_{n_k}(m)=\mathcal D\,q_m(2^jm)\,e^{G_j(m)}$. By (2), $q_m(2^jm)\le q_m(2m)\le1+\varepsilon_{2m}$ and $\gamma_{2^im}\le\log(1+\varepsilon_{2^{i+1}m})$. All these tend to their values at $\varepsilon=0$.
>
> **⟨2⟩QED.** Let $2^{-j}\le b_0$ and use the notation of VR3 ⟨1⟩2 at $n_k$. For $b\ge b_0$ the eigenvalues off $I$ contribute at most $Q_{n_k}(2^{-j}n_k)-\sum_Iw_ix_i^{2^{1-j}}$ to $Q_{n_k}(bn_k)$. As $x\le x^{2^{1-j}}\le1$ on $I$, this tends to $\mathcal D-\mathcal D=0$. On $I$ all $x_i\to1$ uniformly.

**⟨1⟩3.** (i) holds.

**Proof.** Divide (Turn) for $(n_k,n_{k+1})$ by $\lambda_{n_k}^{n_{k+1}}$. The right side has the factor $e^{-\gamma_{n_k}}\to1$. By ⟨1⟩2, $v^{(k)}-Cv^{(k+1)}\to0$. (Turn) at $(n_k,n_k)$ gives $v^{(k)}-Cv^{(k)}\to0$. The $v^{(k)}$ lie in the finite set of integer vectors with $\sum d_pv_p=\mathcal D$. So for large $k$ both differences vanish and $v^{(k)}=Cv^{(k+1)}=v^{(k+1)}$. The entry $v_1=1$ is VR3(iii).

**⟨1⟩4.** (ii) holds.

**Proof.** By VR0(3), $\alpha_m(K)=\log\big(\mathcal Dq_m(Km)/Q_m(Km)\big)$. At $m=n_k$, (3) gives $|Q_m(Km)-\mathcal D|\le4K\mathcal D\varepsilon_m$, and $1\le q_m(Km)\le1+2\mathcal D\varepsilon_m$ by VR3 ⟨1⟩3. Use $-\log(1-t)\le2t$ for $t\le\frac12$. For (6) let the time go to infinity at fixed circumference.

**⟨1⟩5.** (iii) holds.

> **⟨2⟩1.** $U_n$ is open, and the convergence is uniform on it.
>
> **Proof.** $\varepsilon_n$ is a continuous function of $T_{1,n/2}$ and $\lambda_n>0$. The bounds in ⟨1⟩2 and VR3(ii) depend on $x$ only through $\varepsilon_n(x)\le\varepsilon_0$, and so does the index after which ⟨1⟩3 applies.
>
> **⟨2⟩2.** $v$ is locally constant on $U_n$.
>
> **Proof.** Take one $k$ after that index. By VR3(iii) no value $(\mu/\lambda_{n_k})^{n_k/2}$ lies in $(2\mathcal D\varepsilon_0,1-2\mathcal D\varepsilon_0)\ni\frac12$. Eigenvalues depend continuously on $x$, so the counts $v^{(k)}$ are locally constant.
>
> **⟨2⟩QED.** The sets $\{x\in\bigcup_kU_{n_k}:v(x)=v'\}$ are open and disjoint, by ⟨2⟩2 and since $v$ does not depend on the starting index. At least two are nonempty. A connected $X$ is not their union.

**⟨1⟩QED.** Steps 1–5.

## 3. What the bound says and does not say

**All levels at one size.** Put $\Delta_i=-n\log(\mu_i/\lambda_n)$, the level in units of the inverse circumference. Under $\varepsilon_n\le\varepsilon_0$ the joint levels split into a group of total weight exactly $\mathcal D$ with $\Delta_i\le-2\log(1-2\mathcal D\varepsilon_n)\le5\mathcal D\varepsilon_n$, and the rest with $\Delta_i\ge2\log\frac1{2\mathcal D\varepsilon_n}$. Along $n_k$ the first group collapses doubly exponentially and the second leaves every bounded window at a rate at least proportional to $n_k$. So the bound controls every subleading level, and the number of low ones, not only the top.

**Order of limits.** Statement (5) holds on compact sets of aspect ratios. The bound (3) is useful up to $b\ll1/\varepsilon_{n_k}$. At fixed $n_k$ and $b\to\infty$ only the exact top eigenspace remains, and (6) can be as large as $\log\mathcal D$ even deep in the contracting regime. For a finite family $\alpha$ is therefore small only when the size grows at fixed aspect. It vanishes identically for the limit $v$, and for all sums in [VR4(iv)](limits.md#1-the-set-of-limits).

**Above the threshold.** $\varepsilon_n>\varepsilon_0$ for all $n$ does not make a rule critical. A constant record with $N_1=r\ge2$ has $\varepsilon=r-1$ at every size. VR3 says nothing about it.

**Every category has contracting local rules.** The rule of [VR2(ii)](closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) has $\varepsilon_n=0$. By VR3.1(iii) all $F'\ge0$ with $S(F')=F'$ near it are contracting as well. Positivity and the turn therefore never suffice, for any $\mathcal C$, and an existence proof must choose $F$ by a quantitative argument.
