# Can a charge be expensive at one scale and cheap at a later one?

*PR164 · 23 December 2026 · Claude Opus 5.6. [Guide, scope and limits](README.md) · [Half-gap theorem, PR165](gap.md)*

**Question.** For positive transfers with exact turn on all even sizes, let $\ell_p(n)$ be the scaled distance from the top level in puncture $p$ to the joint top. Can $\ell_p$ be large on a whole window of sizes and bounded again much later? If each scale has its own member of a compact family with light charges, is there one member that has them at all scales?

**Answer.** Under bounded heat, a charge that is expensive on one window $[n,2n]$ is confined with **linear** growth at all larger sizes. So lightness at a late size implies lightness in all earlier windows, and compactness gives one member from witnesses that vary with the size.

**Key insight.** Read the charge $p$ in the turned direction. At a fixed circumference $t$ its trace is a signed sum of few exponentials in the other length. Bounded heat limits their number, so Turán's inequality applies. If the sum is tiny on one window of lengths, it stays tiny on the next.

**Scope.** Every unitary fusion category with more than one simple object. No local rule with bounded heat is constructed, and no heat bound is proved. T1 is an explicit finite-size statement. T2–T5 use compactness and give no rates.

---

## 1. Inputs and notation

**Category.** $\mathcal C$ is a unitary fusion category with more than one simple object. $p$ runs over $\operatorname{Irr}Z(\mathcal C)$, $d_*=\max_pd_p$, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2\ge2$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), $\theta_p$ the twist, $\Theta=\operatorname{diag}(\theta_p)$. Write $e(x)=e^{2\pi ix}$.

**Data (F$_{\rm ev}$).** This is the input of [PR151, closed.md §1](../vacuum-return/closed.md#1-families-of-transfers) on **all** even sizes $\mathcal N=\{4,6,8,\dots\}$. For $n\in\mathcal N$ and each $p$, $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, possibly zero. $\lambda_n=\|\bigoplus_pT_{p,n}\|>0$, $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ with $0^m=0$, and
$$
 \textbf{(Turn)}\qquad Z(n,m)=C\,Z(m,n)\qquad\text{for all }n,m\in\mathcal N .
$$

**Local data.** The data of [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) for one $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$, with $T_n\ne0$ for all $n\in\mathcal N$. They are (F$_{\rm ev}$). Let $U$ be the rotation of [A1](../../annulus-lattice.md#2-results) by one cell, $U=L_{uu}^{-1}$. It commutes with $T_{p,n}$, and $U^n=\theta_p$ on puncture $p$ by A1 item 4.

**(Heat) with horizon $H\in\mathcal N\cup\{\infty\}$.** $\varepsilon_m\le E<\infty$ for all $m\in2\mathcal N$ with $m\le2H$, where $1+\varepsilon_m=Q_m(m/2)/\mathcal D$ as in [VR3(i)](../vacuum-return/doubling.md#1-the-inequality). Put
$$
 K=\tfrac23\log(1+E),\qquad K_*=\max(1,K),\qquad B_0=(1+E)e^{5K/2}.
$$

**Notation.** $\Lambda_n=\log\lambda_n$, $J=\sum_pd_pZ_p$, $Q_n(m)=\lambda_n^{-m}J(n,m)$, $q_n(m)=\lambda_n^{-m}Z_1(n,m)$. For $H=\infty$ put $f=\lim\Lambda_n/n$, and for finite $H$ put $f=\Lambda_H/H$. Then $\kappa_n=n(\Lambda_n-fn)$ and $\mathcal Z_p(n,m)=e^{-fnm}Z_p(n,m)$. A *level* of $T_{p,n}$ is $e=n(\Lambda_n-\log\mu)\ge0$ for an eigenvalue $\mu>0$, repeated with multiplicity. The *joint* levels are those of all punctures with their labels. Thus
$$
 \mathcal Z_p(n,m)=\sum_{e}e^{-\frac mn(e-\kappa_n)},\qquad
 \ell_p(n)=n\log\frac{\lambda_n}{\|T_{p,n}\|}\in[0,\infty].\tag{1}
$$

| Imported result | Statement used |
|---|---|
| [A1](../../annulus-lattice.md#2-results) item 4 | $U^n=\theta_p$ |
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) | the turn, $\lvert C_{pq}\rvert\le d_pd_q/\mathcal D$, $C_{1p}=d_p/\mathcal D$, $C$ is the normalised matrix of double crossings |
| [PR151 VR0(i),(ii)](../vacuum-return/closed.md#1-families-of-transfers) | $J(n,m)=\mathcal DZ_1(m,n)$, $Z_1\le J\le\mathcal D^2Z_1$, $\lambda_n$ is an eigenvalue of $T_{1,n}$ |
| [PR151 VR3(i)](../vacuum-return/doubling.md#1-the-inequality) | $1+\varepsilon_{2m}=e^{\gamma_m}q_m(2m)$, $\gamma_m=2m\Lambda_m-m\Lambda_{2m}\ge0$ |
| [PR151 VR5](../vacuum-return/limits.md#2-the-joint-test) | the joint test |
| [PR156 CF0(i)](../casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area), [CF1](../casimir-floor/proof.md#3-cf1-rigidity-of-two-sided-exponential-sums), [CF3](../casimir-floor/proof.md#5-cf3-the-floor), [Lemma R](../casimir-floor/proof.md#6-cf4-the-closed-limits-in-the-two-cases) | $\kappa$, rigidity of exponential sums, (Floor) or (Decay) with threshold $\theta_1(\mathcal C,E)$, extraction of limits |
| Ng and Schauenburg, [arXiv:0806.2493](https://arxiv.org/pdf/0806.2493#page=29), Theorem 6.7, p. 29, with $\operatorname{FSexp}=\operatorname{ord}\theta$, p. 24 | the canonical representation of $SL_2(\mathbb Z)$ attached to $Z(\mathcal C)$ is trivial on $\Gamma(N)$, $N=\operatorname{ord}\Theta$. Used in L3 and T3 only |

### L0. Bounds from the heat

**Output L0.** *Let (F$_{\rm ev}$) and (Heat) with horizon $H$ hold.*

*(i) $\Lambda_n/n$ is nonincreasing on $\mathcal N$. For $n\in\mathcal N$, $n\le H$, $0\le\kappa_n\le K$. On $\{n\in\mathcal N:n\le H\}$ the function $\chi(n)=\Lambda_n-fn=\kappa_n/n$ is convex, nonnegative and nonincreasing.*

*(ii) If $m,n\in\mathcal N$ and $2m\le n\le H$, then $Q_n(m)\le\mathcal D(1+E)e^{Kn/m}$.*

*(iii) If $t\in\mathcal N$ and $8\le t\le H$, then $Q_t(t)\le\mathcal DB_0$.*

**⟨1⟩1.** $\Lambda$ is convex on $\mathcal N$, and $\Lambda_{jm}\le j\Lambda_m$ for $m\in\mathcal N$, $j\in\mathbb N$.

**Proof.** For $k\in\mathcal N$, VR0(i) gives $J(n,k)=\mathcal D\sum_\mu\mu^n$ over the unit eigenvalues $\mu$ at size $k$. This is log-convex in $n$. Also $\sum_\mu\mu^{jm}\le(\sum_\mu\mu^m)^j$. Since $\lambda_n^k\le J(n,k)\le\lambda_n^{k-4}J(n,4)$, the $k$th root of $J(n,k)$ tends to $\lambda_n$ as $k\to\infty$. Take $k$th roots.

**⟨1⟩2.** $\Lambda_n/n$ is nonincreasing.

**Proof.** Let $m<n$ in $\mathcal N$ and choose $j$ with $jm>n$. By ⟨1⟩1
$$
 \Lambda_n\le\frac{(jm-n)\Lambda_m+(n-m)\Lambda_{jm}}{(j-1)m}\le\frac{(jm-n)+(n-m)j}{(j-1)m}\Lambda_m=\frac nm\Lambda_m .
$$

**⟨1⟩3.** $0\le\kappa_n\le K$ for $n\le H$.

**Proof.** For $H=\infty$ this is CF0(i) on the orbit of $n$. The number $f$ is the same for all orbits by ⟨1⟩2. Let $H<\infty$. Then $\kappa_n\ge0$ by ⟨1⟩2. Let $i$ be maximal with $2^in\le H$. Then $2^{i+1}n>H$, so $\Lambda_{2^{i+1}n}/(2^{i+1}n)\le f$ by ⟨1⟩2. By definition of $\gamma$, $\frac{\Lambda_s}s-\frac{\Lambda_{2s}}{2s}=\frac{\gamma_s}{2s^2}$. Hence
$$
 \frac{\Lambda_n}n-f\le\sum_{r=0}^i\frac{\gamma_{2^rn}}{2\cdot4^rn^2}\le\frac{K}{n^2}.
$$
The last bound uses $\gamma_s\le\log(1+\varepsilon_{2s})$ from VR3(i), with $2s\le2H$, and $\sum_r\frac1{2\cdot4^r}=\frac23$.

**⟨1⟩4.** (i) holds.

**Proof.** The first two claims are ⟨1⟩2 and ⟨1⟩3. $\chi$ is convex by ⟨1⟩1 and nonnegative by ⟨1⟩3. If $H<\infty$, $\chi(H)=0$. If $H=\infty$, $\chi(n)\le K/n\to0$. A convex nonnegative function with either property is nonincreasing.

**⟨1⟩5.** (ii) holds.

**Proof.** By VR0(i), $Q_n(m)=\mathcal D\,q_m(n)\lambda_m^n\lambda_n^{-m}=\mathcal D\,q_m(n)\,e^{\kappa_mn/m-\kappa_nm/n}$. Here $\kappa_m\le K$, $\kappa_n\ge0$, and $q_m(n)\le q_m(2m)\le1+\varepsilon_{2m}\le1+E$ because $n\ge2m$, $\gamma_m\ge0$ and $2m\le2H$.

**⟨1⟩6.** (iii) holds.

**Proof.** Let $m$ be the largest even integer at most $t/2$. For even $t\ge8$, $m\ge4$ and $t/m\le\frac52$, with equality at $t=10$. Since $Q_t$ is nonincreasing, $Q_t(t)\le Q_t(m)$. Use (ii).

**⟨1⟩7. QED.** Steps ⟨1⟩4–6.

### L1. Turán's first inequality

**Output L1.** *Let $z_1,\dots,z_N\in\mathbb C$ with $\lvert z_j\rvert\ge1$, not necessarily distinct, $b_j\in\mathbb C$ and $\mu\in\mathbb Z_{\ge0}$. Then*
$$
 \Big\lvert\sum_jb_j\Big\rvert\le2^N\binom{\mu+N}N\max_{\mu<\nu\le\mu+N}\Big\lvert\sum_jb_jz_j^\nu\Big\rvert .
$$
*If $\mu\le4N$ the constant is less than $28^N$.*

**⟨1⟩1.** There is a polynomial $R(z)=\sum_{\nu=\mu+1}^{\mu+N}a_\nu z^\nu$ with $R(z_j)=1$ for all $j$ and $\sum_\nu\lvert a_\nu\rvert\le2^N\binom{\mu+N}N$.

**Proof.** Put $P(z)=\prod_j(1-z/z_j)$ and $1/P(z)=\sum_{r\ge0}h_rz^r$ as formal power series. Since $\lvert z_j\rvert\ge1$, $\lvert h_r\rvert\le\binom{N-1+r}r$, and the coefficients of $P$ sum in modulus to at most $2^N$. Let $R=1-P\sum_{r\le\mu}h_rz^r$. Then $R(z_j)=1$ and $\deg R\le\mu+N$. Moreover $R=P\sum_{r>\mu}h_rz^r$, so $R$ vanishes to order $\mu+1$ at $0$. The coefficients of $R$ in degrees above $\mu$ are those of $-P\sum_{r\le\mu}h_rz^r$, and $\sum_{r\le\mu}\binom{N-1+r}r=\binom{\mu+N}N$.

**⟨1⟩2. QED.** $\sum_jb_j=\sum_jb_jR(z_j)=\sum_\nu a_\nu\sum_jb_jz_j^\nu$. For $\mu\le4N$, $2^N\binom{5N}N\le2^N\frac{(5N)^N}{N!}\le(10e)^N<28^N$.

---

## 2. T1. A charge is light in every window or confined

**Output T1.** *There are $L_0,c_1>0$ depending only on $\mathcal C,E$, and $n_0(q)$ depending only on $\mathcal C,E$ and the even integer $q\ge2$, with the following property. Let (F$_{\rm ev}$) and (Heat) hold with horizon $H$, and let $n\ge n_0(q)$ be real. If $\ell_p(s)\ge L_0$ for all $s\in[n,2n]\cap q\mathbb Z$, then*
$$
 \ell_p(s)\ge c_1\,\frac sn\qquad\text{for all }s\in q\mathbb Z,\ n\le s\le H/2 .\tag{2}
$$

**Constants.** $X_0=2\cdot10^6K_*^3$, $\eta=\dfrac1{40\sqrt{K_*X_0}}$, $N_*=2\mathcal D(1+E)e^{5\sqrt{K_*X_0}}$, $C_*=N_*\log28+4+\log(4d_*B_0)$, $z_*=48C_*$, $c_1=\frac12X_0z_*^2$,
$$
 L_0=8z_*\big(2X_0z_*+8Kz_*+K+\log(\mathcal D(1+E))\big),\qquad n_0(q)=\max\{16z_*(1+\sqrt{X_0}),\,qN_*\}.
$$
For real $\sigma>0$ and $t\in\mathcal N$ put $a(\sigma,t)=-\log\max\{\mathcal Z_p(s,t):s\in[\sigma,2\sigma]\cap q\mathbb Z\}\in(-\infty,\infty]$. If $\sigma\ge4$ and $\sigma\ge q$ the set of $s$ is not empty and lies in $\mathcal N$. If $n>H/2$ there is nothing to prove. So assume $n\le H/2$.

**⟨1⟩1. One step.** Let $t\in\mathcal N$, $8\le t\le\min(\sigma,H)$, $z=\sigma/t\ge1$ and $X>0$. Let $M\ge1$ be an integer at least the number of joint levels $\le X$ at size $t$, with $\sigma\ge qM$. If $a(\sigma,t)\ge Xz$, then
$$
 a(2\sigma,t)\ge Xz-4Kz-\Gamma,\qquad\Gamma=M\log28+X+\log(4d_*B_0).
$$

> **⟨2⟩1.** For $s\in\mathcal N$, $g(s):=e^{-\kappa_ts/t}\mathcal Z_p(s,t)=\sum_jc_je^{-se_j/t}$ over the joint levels $e_j$ at size $t$ with labels $q_j$, where $\lvert c_j\rvert\le d_pd_{q_j}/\mathcal D$.
>
> **Proof.** By (Turn), $\mathcal Z_p(s,t)=\sum_{q'}C_{pq'}\mathcal Z_{q'}(t,s)$. Insert (1) at size $t$ and time $s$.
>
> **⟨2⟩2.** The part $g_>$ of the sum with $e_j>X$ satisfies $\lvert g_>(s)\rvert\le\tau:=d_pB_0e^{-(z-1)X}$ for $s\ge\sigma$.
>
> **Proof.** For $e>X$ and $s\ge\sigma=zt$, $e^{-se/t}\le e^{-(z-1)e}e^{-e}\le e^{-(z-1)X}e^{-e}$. By L0(iii), $\sum_j\frac{d_pd_{q_j}}{\mathcal D}e^{-e_j}=\frac{d_p}{\mathcal D}Q_t(t)\le d_pB_0$.
>
> **⟨2⟩3.** For $s'\in[2\sigma,4\sigma]\cap q\mathbb Z$ the part $g_\le=g-g_>$ satisfies $\lvert g_\le(s')\rvert\le28^M(e^{-Xz}+\tau)$.
>
> **Proof.** Put $\delta=q\lfloor\sigma/(qM)\rfloor$. Since $\sigma\ge qM$, $\delta\in[\frac\sigma{2M},\frac\sigma M]$ and $\delta\in q\mathbb Z$. Let $\mu\ge0$ be the least integer with $s'-(\mu+1)\delta\le2\sigma$. The points $s'-\nu\delta$, $\mu<\nu\le\mu+M$, are multiples of $q$ and at most $2\sigma$. If $\mu\ge1$ then $s'-\mu\delta>2\sigma$, and if $\mu=0$ then $s'-\mu\delta\ge2\sigma$. So the last point is at least $2\sigma-M\delta\ge\sigma$. If $\mu\ge1$, $\mu\delta<s'-2\sigma\le2\sigma$, so $\mu\le4M$. Apply L1 with $N=M$, $z_j=e^{\delta e_j/t}\ge1$ and $b_j=c_je^{-s'e_j/t}$ over the levels $e_j\le X$, padded with zero coefficients. At a node $s$, $\lvert g_\le(s)\rvert\le\lvert g(s)\rvert+\tau\le e^{-Xz}+\tau$, since $0\le g(s)\le\mathcal Z_p(s,t)$ by $\kappa_t\ge0$.
>
> **⟨2⟩4. QED.** For $s'\in[2\sigma,4\sigma]\cap q\mathbb Z$, ⟨2⟩2, ⟨2⟩3 and $\kappa_t\le K$ give
> $$
>  \mathcal Z_p(s',t)=e^{\kappa_ts'/t}g(s')\le e^{4Kz}\cdot2\cdot28^M(e^{-Xz}+\tau),\qquad e^{-Xz}+\tau\le2d_*B_0e^X\,e^{-Xz}.
> $$
> Take logarithms.

**⟨1⟩2. Doubling the time.** $a(\sigma,2^kt)\ge2^ka(\sigma,t)$ for $k\ge0$.

**Proof.** $\mathcal Z_p(s,t)=\sum_ix_i$ and $\mathcal Z_p(s,2t)=\sum_ix_i^2$ with $x_i\ge0$. So $\mathcal Z_p(s,2t)\le\mathcal Z_p(s,t)^2$. Iterate.

**⟨1⟩3. Level count.** Let $t\in\mathcal N$, $t\le H$, $X\ge9K_*$, $b=\sqrt{K_*/X}$ and $bt\ge4$. At most $\mathcal D(1+E)e^{\frac52\sqrt{K_*X}}$ joint levels at size $t$ are $\le X$.

**Proof.** Let $m=2\lceil bt/2\rceil$. Then $m$ is even, $m\ge4$ and $bt\le m\le bt+2\le\frac32bt\le\frac t2$, because $b\le\frac13$. Weights are at least one, so the number is at most $e^{mX/t}Q_t(m)$. By L0(ii) this is at most $\mathcal D(1+E)e^{\frac32bX+K/b}$, and $\frac32bX=\frac32\sqrt{K_*X}$, $K/b\le\sqrt{K_*X}$.

**⟨1⟩4. Start.** Put $\sigma_0=n$, $t_0=4\lfloor n/(4z_*)\rfloor$, $z_0=n/t_0$. Then $z_0\in[z_*,2z_*]$, $t_0\in\mathcal N$, $t_0\ge8(1+\sqrt{X_0})$ and $a(\sigma_0,t_0)\ge X_0z_0$.

**Proof.** Since $n\ge16z_*(1+\sqrt{X_0})$, $\frac n{4z_*}\ge4$, so $t_0\ge\frac n{2z_*}\ge8(1+\sqrt{X_0})$ and $z_0\in[z_*,2z_*]$. Let $s\in[n,2n]\cap q\mathbb Z$. Then $\frac{t_0}s\in[\frac1{2z_0},\frac1{z_0}]$ and $s\le2n\le H$. All levels in puncture $p$ at size $s$ are at least $\ell_p(s)\ge L_0$. Use half of each exponent for this bound and the other half for the trace at time $t_0/2$, which is even and at least four:
$$
 \mathcal Z_p(s,t_0)\le e^{Kt_0/s}\,e^{-\frac{t_0}{2s}L_0}\,Q_s(t_0/2)\le e^K\,e^{-L_0/(4z_0)}\,\mathcal D(1+E)\,e^{2Ks/t_0}.
$$
The last step is L0(ii) with $2\cdot\frac{t_0}2\le s$. Since $\frac s{t_0}\le2z_0$, $2Ks/t_0\le4Kz_0\le8Kz_*$. By the choice of $L_0$ and $z_0\le2z_*$, $\frac{L_0}{4z_0}\ge\frac{L_0}{8z_*}\ge X_0z_0+8Kz_*+K+\log(\mathcal D(1+E))$.

**⟨1⟩5. Schedule.** For $j\ge0$ put $\sigma_j=2^jn$, $\vartheta_j=\lceil\frac j2+\log_2(1+\eta j)\rceil$, $t_j=2^{\vartheta_j}t_0$, $z_j=\sigma_j/t_j$. Let $m_0=X_0z_0/t_0$ and, recursively, $X_j=m_jt_j^2/\sigma_j$, $M_j$ the least integer that is at least the bound of ⟨1⟩3 at $X=X_j$, $\Gamma_j$ the number of ⟨1⟩1 for $M_j,X_j$, and $m_{j+1}=m_j\big(1-(4K+\Gamma_j/z_j)/X_j\big)$. For all $j\ge0$ with $\sigma_j\le H/2$, $a(\sigma_j,t_j)\ge m_jt_j$ and $m_j\in[\frac12m_0,m_0]$.

> **⟨2⟩1.** Suppose $m_i\in[\frac12m_0,m_0]$ for all $i\le j$. Then for $i\le j$
> $$
>  \tfrac12X_0(1+\eta i)^2\le X_i\le4X_0(1+\eta i)^2,\qquad M_i\le N_*e^{i/8},\qquad z_i\ge\frac{2^{i/2}z_0}{2(1+\eta i)}\ge\tfrac12z_0 .
> $$
>
> **Proof.** $X_i=\frac{m_i}{m_0}X_0\,2^{2\vartheta_i-i}$, because $m_0t_0^2/n=X_0$. Next $2\vartheta_i-i\in[2\log_2(1+\eta i),\,2\log_2(1+\eta i)+2)$. This gives the bounds on $X_i$. Then $\frac52\sqrt{K_*X_i}\le5\sqrt{K_*X_0}(1+\eta i)=5\sqrt{K_*X_0}+\frac i8$, and rounding up at most doubles the bound of ⟨1⟩3. Finally $z_i=2^{i-\vartheta_i}z_0$ and $\vartheta_i\le\frac i2+\log_2(1+\eta i)+1$. Since $\eta\le\frac1{40}$, $1+\eta i\le2^{i/2}$.
>
> **⟨2⟩2.** Under the same supposition the hypotheses of ⟨1⟩1 and ⟨1⟩3 hold at stage $i\le j$ for $\sigma=\sigma_i$, $t=t_i$, $X=X_i$, $M=M_i$, if $\sigma_i\le H/2$.
>
> **Proof.** $X_i\ge10^6K_*^3\ge9K_*$. With $b_i=\sqrt{K_*/X_i}$, $b_it_i\ge\sqrt{\frac{K_*}{4X_0}}\,\frac{2^{\vartheta_i}}{1+\eta i}t_0\ge\frac{t_0}{2\sqrt{X_0}}\ge4$, by ⟨1⟩4 and $2^{\vartheta_i}\ge1+\eta i$. Next $\sigma_i=2^in\ge2^iqN_*\ge qM_i$. By ⟨2⟩1, $z_i\ge\frac12z_*\ge1$, so $8\le t_i\le\sigma_i\le H/2$.
>
> **⟨2⟩3.** Under the same supposition $\sum_{i\le j}(4K+\Gamma_i/z_i)/X_i\le\frac12$.
>
> **Proof.** First, $\sum_i\frac{4K}{X_i}\le\frac{8K}{X_0}\sum_{i\ge0}(1+\eta i)^{-2}\le\frac{8K}{X_0}\big(1+\frac1\eta\big)\le\frac{8K}{X_0}\cdot41\sqrt{K_*X_0}\le328K_*^{3/2}X_0^{-1/2}\le\frac14$. Second, since $X_i\ge X_0/2\ge10^6$ and $M_i\le N_*e^{i/8}$, $\Gamma_i/X_i\le C_*e^{i/8}$. Hence $\sum_i\frac{\Gamma_i}{z_iX_i}\le\frac{C_*}{z_0}\sum_i2(1+\eta i)2^{-i/2}e^{i/8}\le\frac{12C_*}{z_0}\le\frac14$. The numerical sum is below $12$, since $2^{-1/2}e^{1/8}<0.802$ gives $\sum_i2(1+\frac i{40})(0.802)^i<11.2$.
>
> **⟨2⟩4. QED.** Induction on $j$. At $j=0$ the claim is ⟨1⟩4, since $m_0t_0=X_0z_0$. Suppose it holds up to $j$ and $\sigma_{j+1}\le H/2$. By ⟨2⟩3, $m_{j+1}\ge m_0\big(1-\sum_{i\le j}(4K+\Gamma_i/z_i)/X_i\big)\ge\frac12m_0$, and $m_{j+1}\le m_0$. As $m_jt_j=X_jz_j$, ⟨1⟩1 applies by ⟨2⟩2 and gives $a(\sigma_{j+1},t_j)\ge X_jz_j-4Kz_j-\Gamma_j=m_{j+1}t_j$. Here $m_{j+1}t_j=m_jt_j(1-\cdot)$ and $m_jt_j/X_j=z_j$. Apply ⟨1⟩2 with $k=\vartheta_{j+1}-\vartheta_j\ge0$.

**⟨1⟩6. QED.** Let $s\in q\mathbb Z$, $n\le s\le H/2$, and choose $j$ with $\sigma_j\le s\le2\sigma_j$. Then $\sigma_j\le H/2$, so ⟨1⟩5 applies. If $\ell_p(s)=\infty$ there is nothing to prove. Otherwise $\kappa_s\ge0$ and (1) give $\mathcal Z_p(s,t_j)\ge e^{-t_j\ell_p(s)/s}$. So $t_j\ell_p(s)/s\ge a(\sigma_j,t_j)\ge\frac12m_0t_j$, and $\ell_p(s)\ge\frac12m_0s=\frac12X_0z_0^2\,s/n\ge c_1s/n$.

### L2. Limits of sizes

**Output L2.** *For $i\in\mathbb N$ let data $(\mathrm F_{\rm ev})_i$ with the same $\mathcal C,E$ satisfy (Heat) with $H=\infty$. Let $n_i\to\infty$, let $\Sigma\subset(0,\infty)$ be countable and unbounded above, and let $n_i(\sigma)\in\mathcal N$ with $n_i(\sigma)/n_i\to\sigma$ for $\sigma\in\Sigma$. After passing to one subsequence, for all $\sigma,\rho\in\Sigma$:*

*(i) the joint levels at size $n_i(\sigma)$, ordered increasingly, converge entry by entry in $[0,\infty]$ with constant labels at finite limits, $\kappa_{n_i(\sigma)}\to\kappa^{(\sigma)}\in[0,K]$, and*
$$
 \mathcal Z_p(n_i(\sigma),n_i(\rho))\to\mathcal Z_p(\sigma,\rho)=e^{\frac\rho\sigma\kappa^{(\sigma)}}\sum_{e\in D_p^{(\sigma)}}e^{-\frac\rho\sigma e}<\infty,\qquad\mathcal Z(\sigma,\rho)=C\mathcal Z(\rho,\sigma),
$$
*with $D^{(\sigma)}_p$ the list of finite limits in puncture $p$.*

*(ii) For fixed $\rho\in\Sigma$, $\sigma\mapsto\mathcal Z_p(\sigma,\rho)$ is the restriction to $\Sigma$ of a real analytic function on $(0,\infty)$.*

*(iii) If $n'_i\in\mathcal N$ and $n_i'/n_i\to\sigma\in\Sigma$, then along the same subsequence $\kappa_{n_i'}\to\kappa^{(\sigma)}$, and **in each puncture $p$** the levels at size $n_i'$, ordered increasingly and padded with $+\infty$, converge entry by entry to the list $D^{(\sigma)}_p$. Nothing is claimed about the order of levels of different punctures that approach the same limit.*

**⟨1⟩1.** For each $b>0$, $b\le\frac14$, $Q_n(m)\le\mathcal D(1+E)e^{2K/b}$ for all the data, all $n\in\mathcal N$ with $n\ge16/b$ and all real $m\ge bn$.

**Proof.** Let $m'$ be an even integer in $[\frac b2n,bn]$. It exists and is at least four since $bn\ge16$. Then $2m'\le n$ and $Q_n(m)\le Q_n(m')\le\mathcal D(1+E)e^{2K/b}$ by L0(ii).

**⟨1⟩2.** (i) holds.

**Proof.** By ⟨1⟩1 the number of joint levels below any $X$ is bounded uniformly in $i$ at each $\sigma$. Extract by a diagonal argument over $\Sigma$. If $e>X$ and $m/n\ge2b$, then $e^{-\frac mne}\le e^{-bX}e^{-(\frac mn-b)e}$, and ⟨1⟩1 at aspect $b$ bounds the remaining sum. So levels above $X$ contribute $O_b(e^{-bX})$ uniformly in $i$, and the traces converge to the stated sums. Pass to the limit in (Turn).

**⟨1⟩3.** (ii) holds.

**Proof.** By (i), $\mathcal Z_p(\sigma,\rho)=\sum_qC_{pq}e^{\frac\sigma\rho\kappa^{(\rho)}}\sum_{e\in D_q^{(\rho)}}e^{-\frac\sigma\rho e}$. By ⟨1⟩1 and Fatou's lemma $\sum_{q,\,e\in D^{(\rho)}_q}e^{-be}<\infty$ for every $b>0$. So the sum converges locally uniformly for complex $\sigma$ with $\operatorname{Re}\sigma>0$.

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** Every subsequence has a further one along which $\kappa_{n_i'}\to\kappa'$, the levels at $n_i'$ converge in each puncture to lists $D'_p$, and $e^{\frac\rho\sigma\kappa'}\sum_{e\in D'_p}e^{-\frac\rho\sigma e}=\mathcal Z_p(\sigma,\rho)$ for all $p$ and all $\rho\in\Sigma$.
>
> **Proof.** The counts and tail bounds of ⟨1⟩1–2 hold at $n_i'$ and give the extraction. By (Turn) and the levels at $n_i(\rho)$, $\lim\mathcal Z_p(n_i',n_i(\rho))=\sum_qC_{pq}e^{\frac\sigma\rho\kappa^{(\rho)}}\sum_{D^{(\rho)}_q}e^{-\frac\sigma\rho e}=\mathcal Z_p(\sigma,\rho)$, since $n_i'/n_i(\rho)\to\sigma/\rho$.
>
> **⟨2⟩2.** For each $p$ the multisets $\{e-\kappa'\}_{D'_p}$ and $\{e-\kappa^{(\sigma)}\}_{D_p^{(\sigma)}}$ are equal.
>
> **Proof.** Both are locally finite with finite heat at every positive aspect and give the same function of $\rho\in\Sigma$. Let $\rho\to\infty$ in $\Sigma$. The least exponent and its multiplicity are determined, because the remaining terms are bounded by the heat at a smaller aspect. Subtract and repeat. An empty list has trace zero and matches only an empty list.
>
> **⟨2⟩3. QED.** By VR0(ii), $0$ is the least element of $D'_1$ and of $D_1^{(\sigma)}$. So $\kappa'=\kappa^{(\sigma)}$ and $D'_p=D^{(\sigma)}_p$. Every rank in a puncture has values in the compact set $[0,\infty]$, and the limit is the same on every further extraction. So the original subsequence converges.

**⟨1⟩5. QED.** Steps ⟨1⟩2–4.

### T1.1. The dichotomy at all sizes

**Output T1.1.** *Let (F$_{\rm ev}$) and (Heat) hold with $H=\infty$. For each $p$ exactly one holds.*

- ***(Light)*** *For every even $q\ge2$ and every real $n\ge n_0(q)$, $\min_{[n,2n]\cap q\mathbb Z}\ell_p<L_0$.*
- ***(Confined)*** *There is $c>0$ with $\ell_p(s)\ge cs$ for all sufficiently large even $s$.*

**⟨1⟩1.** If (Light) fails for one even $q$, then $\ell_p(s)\to\infty$ as $s\to\infty$ through all even $s$.

**Proof.** T1 gives $\ell_p(s)\to\infty$ along $q\mathbb Z$. Suppose $\ell_p(s_i)\le L$ for even $s_i\to\infty$. Apply L2 to the constant sequence of data with $n_i=s_i$, $\Sigma=\mathbb N$ and $n_i(\sigma)=\sigma s_i$. On a subsequence $\ell_p(s_i)$ converges to a finite level in $D^{(1)}_p$. Put $n_i'=q\lfloor s_i/q\rfloor$. By L2(iii) in the puncture $p$, $\ell_p(n'_i)$ has the same finite limit, a contradiction.

**⟨1⟩2. QED.** Suppose (Light) fails. By ⟨1⟩1 there is $n\ge n_0(2)$ with $\ell_p\ge L_0$ on all even sizes in $[n,2n]$. T1 with $q=2$ gives (Confined) with $c=c_1/n$. The two statements exclude each other, since (Light) with $q=2$ gives arbitrarily large even $s$ with $\ell_p(s)<L_0$.

**Remark on the scope of T1.** The minimum of $\ell_p$ over a window cannot grow at a rate between bounded and linear, such as $\log s$. For one doubling orbit alone nothing is claimed, because the nodes of L1 need an arithmetic progression of sizes.

---

## 3. T2. One member from witnesses that vary with the size

**Inputs.** $\mathcal X$ is a nonempty compact topological space. For $x\in\mathcal X$ there are data (F$_{\rm ev}$) on spaces that do not depend on $x$, with $x\mapsto T_{p,n}(x)$ continuous for all $p,n$ and $\lambda_n(x)>0$. $E<\infty$, $q\ge2$ even, $\varnothing\ne P\subset\operatorname{Irr}Z(\mathcal C)$, $0<\omega\le\frac14$ and $L\ge L_0$. **No heat bound is assumed on $\mathcal X$.** $L_0,c_1,n_0(q)$ are those of T1 for $\mathcal C,E$.

**Output T2.** *These are equivalent.*

- *(a) Some $x\in\mathcal X$ has $\varepsilon_m(x)\le E$ for all $m\in2\mathcal N$, and $\min_{[n,2n]\cap q\mathbb Z}\ell_p(\cdot\,;x)\le L_0$ for all $p\in P$ and all real $n\ge n_0(q)$.*
- *(b) For infinitely many $H\in\mathcal N$ there is **one** $x_H\in\mathcal X$ with $\varepsilon_m(x_H)\le E$ for all $m\in2\mathcal N$, $m\le2H$, and for **every** $p\in P$ there is $s_p\in q\mathbb Z\cap[\omega H,\frac12H]$ with $\ell_p(s_p;x_H)\le L$.*

*If they fail, there is $r<\infty$ such that for every $H\in\mathcal N$ every $x$ with $\varepsilon_m(x)\le E$ for $m\le2H$ has some $p\in P$ with $\|T_{p,s}(x)\|\le\lambda_s(x)e^{-c_1/r}$ for all $s\in q\mathbb Z\cap[r,\frac12H]$.*

**⟨1⟩1.** (a) implies (b).

**Proof.** For $H\ge4n_0(q)$ take $x_H=x$ and the window $[\frac H4,\frac H2]$, with $\omega\le\frac14$ and $L\ge L_0$.

**⟨1⟩2.** In (b) put $h=\lceil2L/c_1\rceil$. For real $n$ with $n_0(q)\le n\le\omega H/h$ and all $p\in P$, $\min_{[n,2n]\cap q\mathbb Z}\ell_p(\cdot\,;x_H)<L_0$.

**Proof.** Otherwise T1 applies to $x_H$ with horizon $H$. Since $n\le\omega H\le s_p\le\frac12H$, (2) gives $\ell_p(s_p)\ge c_1s_p/n\ge c_1h\ge2L>L$.

**⟨1⟩3.** For $r\ge n_0(q)$ let $G_r$ be the set of $x$ with $\varepsilon_m(x)\le E$ for $m\in2\mathcal N$, $m\le r$, and $\min_{[n,2n]\cap q\mathbb Z}\ell_p(\cdot\,;x)\le L_0$ for $p\in P$ and real $n\in[n_0(q),r]$. The sets $G_r$ are closed and decrease with $r$.

**Proof.** $\varepsilon_m$ is continuous on $\mathcal X$ and $\ell_p(s;\cdot)$ is continuous into $[0,\infty]$, because $\lambda_m,\lambda_s>0$ are continuous. A finite minimum of continuous functions is continuous.

**⟨1⟩4.** (b) implies (a).

**Proof.** By ⟨1⟩2 every $G_r$ is nonempty. By compactness $\bigcap_rG_r\ne\varnothing$. Any point of it satisfies (a).

**⟨1⟩5.** The last claim holds.

**Proof.** If (a) fails, compactness gives $r\ge n_0(q)$ with $G_r=\varnothing$. Let $x$ have $\varepsilon_m(x)\le E$ for $m\le2H$. If $\frac12H<r$ the claim is empty. Otherwise $x\notin G_r$, and the heat condition of $G_r$ holds. So there are $p\in P$ and $n\in[n_0(q),r]$ with $\ell_p>L_0$ on $[n,2n]\cap q\mathbb Z$. By (2), $\ell_p(s;x)\ge c_1s/n\ge c_1s/r$ for $s\in q\mathbb Z\cap[r,\frac12H]$.

**⟨1⟩6. QED.** Steps ⟨1⟩1, ⟨1⟩4 and ⟨1⟩5.

**Adding closed conditions.** A condition that is closed in $x$ and required at all sizes up to $H$, for instance $q_m(2m)\le2-\delta$, can be added to (b) and passes to (a) by the same compactness.

**Against CF5.** [CF5](../casimir-floor/proof.md#7-cf5-compact-families) needs one $E$ for the whole family and returns (Floor). T2 needs heat only along the witnesses, up to twice their own size, and returns light charges.

---

## 4. T3. A light charge with nontrivial twist forces the floor

### L3. Skew turns

**Convention.** For a local rule $\operatorname{Tr}T_{p,n}^mU^d$ is read on the torus with periods $e_1=(n,0)$ and $e_2=(\epsilon d,m)$ in units of cells and time steps, where $\epsilon=\pm1$ is one fixed sign that depends on the convention for $U$ only. A pair $(e_1,e_2)$ is a positively oriented marked basis. A matrix $B=\left(\begin{smallmatrix}x&x'\\y&y'\end{smallmatrix}\right)\in SL_2(\mathbb Z)$ changes it to $(xe_1+ye_2,\ x'e_1+y'e_2)$. $M_B$ denotes the matrix that takes the vector of traces in a basis to that in the basis changed by $B$, if it exists.

**Output L3.** *Let $N=\operatorname{ord}\Theta$. For each $B\in SL_2(\mathbb Z)$ the matrix $M_B$ exists, is unique and depends only on $B$ modulo $N$. For local data, $n,m\in\mathcal N$, $b\mid n$ with $n/b\in\mathcal N$, and integers with $ak-bl=1$,*
$$
 \operatorname{Tr}T_{p,n}^mU^{an/b}=\sum_q(M_\gamma)_{pq}\operatorname{Tr}T_{q,bm}^{n/b}U^{-km},\qquad
 \gamma=B_\epsilon^{-1},\quad B_\epsilon=\begin{pmatrix}-\epsilon a&l\\b&-\epsilon k\end{pmatrix}.\tag{3}
$$

**⟨1⟩1.** Let $D$ be a diagram as in A52.1 on the torus $\mathbb R^2/\langle e_1,e_2\rangle$ and $f^{(e_1,e_2)}(D)\in\mathbb C^{\operatorname{Irr}Z(\mathcal C)}$ its traces read with circumference $e_1$ and time $e_2$. The two opposite changes to $(e_2,-e_1)$ and $(-e_2,e_1)$ act by $C$ and $C^{-1}$, in one order. The change to $(e_1,e_2+e_1)$ acts by $\Theta$ or $\Theta^{-1}$. The signs of the exponents do not depend on $D$.

**Proof.** The first claim is A52.1. For the second use the same time slice with cut word $X$. The transversal curves that join its two copies in the two readings differ by one traverse of the circumference, just before the top slice is identified with the bottom slice. Divide that traverse at the strands of $X$. Moving the cut past a strand is a move $L$ of A1, and past a coupon it is A52.1 ⟨1⟩1. By A1 items 3 and 4 the whole traverse is $L_X$ or its inverse, which is $\theta_p^{\mp1}$ on puncture $p$. The direction is fixed by the change of basis.

**⟨1⟩2.** $M_B$ exists, is unique and depends only on $B$ modulo $N$. Up to the order of multiplication $B\mapsto M_B$ is a representation of $SL_2(\mathbb Z)$.

> **⟨2⟩1.** $M_B$ exists and is unique, and $M_{BB'}=M_{B'}M_B$.
>
> **Proof.** Existence follows from ⟨1⟩1, since the two changes there generate $SL_2(\mathbb Z)$. Two words with the same marked basis give the same traces by A52.1 ⟨1⟩1. The vectors $f(D)$ span $\mathbb C^{\operatorname{Irr}Z(\mathcal C)}$ by A78.1 ⟨1⟩1.
>
> **⟨2⟩2.** By A78.1, $C$ is $\mathsf S^{\pm1}$, with $\mathsf S$ the normalised matrix of double crossings of $Z(\mathcal C)$ in the canonical representation, where $\mathsf S^2=(\mathsf S\Theta)^3$. If the exponents of $\mathsf S$ and $\Theta$ in ⟨1⟩1 agree with those of the canonical representation, or both are opposite, the representation is the canonical one or its composition with $B\mapsto\operatorname{diag}(1,-1)B\operatorname{diag}(1,-1)$, in each case up to order.
>
> **⟨2⟩3.** If exactly one exponent is opposite, then $\mathsf S=\mathsf S^{-1}$, and the exponents can be taken to agree.
>
> **Proof.** Up to the conjugation in ⟨2⟩2 the generators act by $\mathsf S^{-1}$ and $\Theta$. The relation between the generators gives $\mathsf S^{-2}=(\mathsf S^{-1}\Theta)^3$. Let $\mathsf C=\mathsf S^2$ be the charge conjugation, a permutation matrix with $\mathsf C^2=1$ that commutes with $\mathsf S$ and $\Theta$. Then $\mathsf S^{-1}=\mathsf C\mathsf S$ and $(\mathsf S^{-1}\Theta)^3=\mathsf C^3(\mathsf S\Theta)^3=\mathsf C^4=1$, while $\mathsf S^{-2}=\mathsf C$. So $\mathsf C=1$.
>
> **⟨2⟩4. QED.** The canonical representation is trivial on $\Gamma(N)$ by Theorem 6.7 of Ng and Schauenburg. The group $\Gamma(N)$ is normal and stable under conjugation by $\operatorname{diag}(1,-1)$ and under inversion.

**⟨1⟩3.** Let $e_1=(n,0)$ and $e_2=(\epsilon\frac{an}b,m)$. The basis changed by $B_\epsilon$ is
$$
 -\epsilon ae_1+be_2=(0,bm),\qquad le_1-\epsilon ke_2=\Big(-\frac nb,\,-\epsilon km\Big),
$$
and the traces of the diagram of $\operatorname{Tr}T_n^mU^{an/b}$ in it are $\operatorname{Tr}T_{q,bm}^{n/b}U^{-km}$.

**Proof.** The first claim uses $ak-bl=1$, which is also $\det B_\epsilon=1$. In the coordinates $(y,-x)$, a rotation by a right angle, the two vectors are $(bm,0)$ and $(-\epsilon km,\frac nb)$. By the convention with the same sign $\epsilon$ this is circumference $bm\in\mathcal N$, time $n/b\in\mathcal N$ and rotation by $-km$ cells. All periods lie in the lattice of cells. $U$ commutes with the two layers $A,B$ of $T=A^{1/2}BA^{1/2}$, so by cyclicity $\operatorname{Tr}T^mU^d=\operatorname{Tr}(BA)^mU^d$. The diagram has one coupon $F$ at each vertex of a checkerboard, and the right angle takes it to a diagram of the same form by $S(F)=F$, as in VR0(iv).

**⟨1⟩4. QED.** By ⟨1⟩3 the vector on the right of (3) is $M_{B_\epsilon}$ applied to the vector on the left. Its inverse is $M_{B_\epsilon^{-1}}$ by ⟨1⟩2, which also gives the dependence modulo $N$.

### The output

**Output T3.** *Let local data satisfy (Heat) with $H=\infty$, and let $\theta_{p_0}\ne1$. If $p_0$ is not (Confined), then $\kappa_n>\theta_1$ for every $n\in\mathcal N$, with $\theta_1=\theta_1(\mathcal C,E)$ of CF3. For every $\mathcal C$ with $\mathcal D>1$ a charge $p_0$ with $\theta_{p_0}\ne1$ exists.*

**⟨1⟩1.** Such a $p_0$ exists.

**Proof.** $SL_2(\mathbb Z)$ is generated by the conjugates of $\mathfrak t$, since $\mathfrak s$ is a word in $\mathfrak t$ and $\mathfrak s\mathfrak t\mathfrak s^{-1}$. If $\Theta=1$, L3 ⟨1⟩2 gives $M_B=1$ for all $B$ and $C=1$. But $C_{1p}=d_p/\mathcal D>0$ for $p\ne1$, and $p\ne1$ exists as $\sum_pd_p^2=\mathcal D^2>1$.

**⟨1⟩2.** Suppose $\kappa_n\le\theta_1$ for some $n\in\mathcal N$. Then $\kappa_s\to0$ as $s\to\infty$ through all even $s$.

**Proof.** CF3 on the orbit of $n$ gives $\kappa_{2^in}\to0$. For $2^in\le s\le2^{i+1}n$, L0(i) gives $\kappa_s\le\frac s{2^in}\kappa_{2^in}\le2\kappa_{2^in}$.

The supposition of ⟨1⟩2 is kept until ⟨1⟩8, where it is refuted.

**⟨1⟩3.** Let $V=\lfloor\mathcal D(1+E)\rfloor$, $r_0=3+\lceil\log_2V+\log_2(2+2NV)\rceil$, $R=3^{V^2}r_0$ and $q_*=4N^{2R+1}$. There are $s_i\to\infty$ in $q_*\mathbb Z$ with $\ell_{p_0}(s_i)\le L_0$.

**Proof.** T1.1 with $q=q_*$, since $p_0$ is (Light).

**⟨1⟩4.** Apply L2 to the given data with $n_i=s_i$, $\Sigma=\mathbb Q_{>0}$, and $n_i(\sigma)=\sigma s_i$ if this is in $\mathcal N$ and an element of $\mathcal N$ within distance $4$ of it otherwise. There are finitely many distinct $\varphi_\alpha\ge0$ such that for every $\sigma\in\Sigma$ all finite joint levels at $\sigma$ are of the form $\sigma^2\varphi_\alpha$, and the number of joint levels, with multiplicity, is at most $V$.

> **⟨2⟩1.** $\kappa^{(\sigma)}=0$ for all $\sigma$, and $D_1^{(\sigma)}$ is finite.
>
> **Proof.** The first claim is ⟨1⟩2. The first row of $C$ gives
> $$
>  \sum_{q}d_q\sum_{e\in D_q^{(\rho)}}e^{-\frac\sigma\rho e}=\mathcal D\sum_{e\in D_1^{(\sigma)}}e^{-\frac\rho\sigma e}.\tag{4}
> $$
> For $\rho\le\sigma$ the left side is at most $\lim Q_{n_i(\rho)}(n_i(\rho))\le\mathcal DB_0$ by L0(iii). Let $\rho\to0$.
>
> **⟨2⟩2.** Fix $\sigma_0,\rho_0\in\mathbb Q_{>0}$. There is one finite list $(\varphi_j)$ in $[0,\infty)$ such that for all $\sigma'\in2^{\mathbb Z}\sigma_0$ the unit levels at $\sigma'$ are $\{\sigma'^2\varphi_j\}$, and for all $\rho'\in2^{\mathbb Z}\rho_0$ the joint levels at $\rho'$ with weights $d_q$ have the measure $\mathcal D\sum_j\delta_{\rho'^2\varphi_j}$.
>
> **Proof.** For $\sigma,\rho\in2^{\mathbb Z}$ put $\sigma'=\sigma\sigma_0$, $\rho'=\rho\rho_0$. Then (4) at $(\sigma',\rho')$ is input (2) of CF1 with $Y=\frac{\sigma_0}{\rho'}e$, $e$ a joint level at $\rho'$, and $X=\frac{\rho_0}{\sigma'}e$, $e$ a unit level at $\sigma'$. CF1 gives $\bar\varphi_j\ge0$ with $X=\sigma\bar\varphi_j$ and $Y=\rho\bar\varphi_j$. So the unit levels are $\frac{\sigma'^2}{\sigma_0\rho_0}\bar\varphi_j$ and the joint levels $\frac{\rho'^2}{\sigma_0\rho_0}\bar\varphi_j$. Put $\varphi_j=\bar\varphi_j/(\sigma_0\rho_0)$.
>
> **⟨2⟩3. QED.** The list in ⟨2⟩2 is determined by the unit levels at $\sigma_0$ alone and by the joint levels at $\rho_0$ alone. So it depends on neither. Its length is $\lim_{\sigma\to0}\sum_je^{-2\sigma^2\varphi_j}$, and $\sum_{D^{(\sigma)}_1}e^{-2e}=\lim q_{n_i(\sigma)}(2n_i(\sigma))\le1+E$. The total weight of the joint levels is at most $\mathcal D(1+E)$ and each weight is at least one.

**⟨1⟩5. Comparison of rotations.** For each $\alpha$ let $G^\alpha$ be the list of eigenvectors in puncture $p_0$ at size $s_i$ whose level tends to $\varphi_\alpha$, chosen as joint eigenvectors of $U$ with eigenvalues $e(k_\iota/s_i)$, $e(k_\iota)=\theta_{p_0}$. Put $K_\iota=Nk_\iota\in\mathbb Z$ and pass to a subsequence on which the residues of $K_\iota$ modulo $N^{2R+1}$ are constant. For each $1\le r\le R$, with $M=N^r$ and $b=M^2$, there are lists $G'^\alpha_q$ of residues modulo $N^{2R+1}$, at most $V$ in all for each $\alpha$, such that for **all** integers $a,k$ with $ak\equiv1$ modulo $b$
$$
 \sum_{\iota\in G^\alpha}e\Big(\frac{aK_\iota}{NM^2}\Big)=\sum_q(M_\gamma)_{p_0q}\sum_{K'\in G'^\alpha_q}e\Big(\frac{-kK'}{NM^2}\Big),\qquad l=\frac{ak-1}b,\ \gamma\text{ as in (3)}.\tag{5}
$$

> **⟨2⟩1.** $K_\iota$ is an integer, and $K_\iota\not\equiv0$ modulo $N$.
>
> **Proof.** $e(k_\iota)=\theta_{p_0}\ne1$ and $\theta_{p_0}^N=1$.
>
> **⟨2⟩2.** For each integer $c\ge1$ apply (3) with $n=s_i$, $m=cs_i$, multiply by $e^{-fnm}$ and let $i\to\infty$ on a subsequence. The left side tends to $\sum_\alpha e^{-c\varphi_\alpha}L_\alpha(a)$ with $L_\alpha(a)$ the left side of (5). The right side tends to $\sum_\alpha e^{-c\varphi_\alpha}R^{(c)}_\alpha(a,k)$, with $R^{(c)}_\alpha$ of the form of the right side of (5) for lists that depend on $c$ but not on $a,k$.
>
> **Proof.** $b\mid s_i$ and $s_i/b\in4\mathbb N\subset\mathcal N$, by the choice of $q_*$. On the left, $U^{as_i/b}$ has eigenvalue $e(ak_\iota/b)=e(aK_\iota/(NM^2))$. The level is $\varphi_\alpha$ and the aspect is $c$. On the right the circumference is $bcs_i$, which has scale $bc$, so the levels are $(bc)^2\varphi_\alpha$ by ⟨1⟩4. The time is $s_i/b$, so the aspect is $\frac1{b^2c}$ and the exponent is $c\varphi_\alpha$. With $U=e(k'/(bcs_i))$ and $K'=Nk'\in\mathbb Z$, $U^{-kcs_i}$ has eigenvalue $e(-kk'/b)=e(-kK'/(NM^2))$. Levels above $X$ contribute $O(e^{-\text{const}X})$ uniformly by L2 ⟨1⟩1, also with the unitary $U$ inserted. Extract the residues of $K'$ modulo $N^{2R+1}$ on a subsequence for each $c$, diagonally.
>
> **⟨2⟩3. QED.** For each $c$ there are finitely many possible lists of at most $V$ residues. Choose an infinite set $\mathcal K$ of integers $c$ on which the lists are the same for all $\alpha$ and $q$. This choice does not involve $a,k$. For $c\in\mathcal K$, $\sum_\alpha e^{-c\varphi_\alpha}(L_\alpha-R_\alpha)=0$ with coefficients independent of $c$. Let $c\to\infty$ in $\mathcal K$ and compare the distinct exponents $\varphi_\alpha$ in increasing order.

**⟨1⟩6.** Fix $\alpha$ with $G^\alpha\ne\varnothing$. It exists by ⟨1⟩3 and L2. Some $r\in\{3^hr_0:0\le h\le V^2\}$ has this property. If $\iota,\iota'\in G^\alpha$ and $K_\iota\equiv K_{\iota'}$ modulo $N^r$, then $K_\iota\equiv K_{\iota'}$ modulo $N^{2r+1}$.

**Proof.** For a pair $(\iota,\iota')$ let $\rho$ be the largest exponent $\le2R+1$ with $K_\iota\equiv K_{\iota'}$ modulo $N^\rho$. The pair violates the property for $r$ only if $r\le\rho<2r+1$. The intervals $[r,2r+1)$ for $r=3^hr_0$ are disjoint, since $3r\ge2r+1$. There are at most $V^2$ pairs and $V^2+1$ values of $h$. Also $2r+1\le2R+1$.

**⟨1⟩7.** With this $\alpha$ and $r$, $M=N^r$, let $\bar K$ be the residue modulo $M$ of some $K_\iota$, $\iota\in G^\alpha$. For every $a_0=1+Ng$, $0\le g\le V$, the residue $a_0^2\bar K$ modulo $M$ occurs among those of the $K'$ in $\bigcup_qG'^\alpha_q$.

> **⟨2⟩1.** Choose $k_0$ with $a_0k_0\equiv1$ modulo $M^2$. For $t'\in\mathbb Z$ put $t=Nt'$, $a=a_0(1+Mt)$, $k=k_0(1-Mt)$. Then $ak\equiv1$ modulo $M^2$, and $M_\gamma$ does not depend on $t'$.
>
> **Proof.** $a_0$ is prime to $N$. $ak=a_0k_0(1-M^2t^2)$. Modulo $N$ the numbers $a,b,k$ do not change, and $l=\frac{a_0k_0-1}{M^2}-a_0k_0N^2t'^2$ does not change. Use L3.
>
> **⟨2⟩2.** In (5) the dependence on $t'$ is through the characters $t'\mapsto e(a_0K_\iota t'/M)$ of $\mathbb Z/M$ on the left and $t'\mapsto e(k_0K't'/M)$ on the right.
>
> **Proof.** $\frac{a_0MNt'K_\iota}{NM^2}=\frac{a_0K_\iota t'}M$, and likewise on the right.
>
> **⟨2⟩3.** On the left the coefficient of the character of $a_0\bar K$ is not zero.
>
> **Proof.** It is the sum of $e(a_0K_\iota/(NM^2))$ over $\iota\in G^\alpha$ with $K_\iota\equiv\bar K$ modulo $M$, because $a_0$ is a unit modulo $M$. By ⟨1⟩6 these $K_\iota$ agree modulo $N^{2r+1}=NM^2$. So the coefficient is their number times one phase.
>
> **⟨2⟩4. QED.** Characters of $\mathbb Z/M$ are linearly independent. So some $K'$ has $k_0K'\equiv a_0\bar K$ modulo $M$. Multiply by $a_0$.

**⟨1⟩8. QED.** The lists $G'^\alpha_q$ are independent of $a_0$ and contain at most $V$ residues. By ⟨1⟩7 two values $a_0=1+Ng\ne a_0'=1+Ng'$ satisfy $(a_0-a_0')(a_0+a_0')\bar K\equiv0$ modulo $N^r$. By ⟨1⟩5 ⟨2⟩1 there are a prime $\ell$ and $v\ge1$ with $\ell^v$ exactly dividing $N$ and $\ell^v\nmid\bar K$. The $\ell$-adic valuation of the product is at most
$$
 (v+\log_2V)+\log_2(2+2NV)+(v-1)<r_0v\le rv .
$$
This contradicts divisibility by $\ell^{rv}$. So the supposition of ⟨1⟩2 is false and $\kappa_n>\theta_1$ for all $n\in\mathcal N$. The existence of $p_0$ is ⟨1⟩1.

**With T2.** One witness suffices, a single charge with $\theta_{p_0}\ne1$ and $\ell_{p_0}\le L$ at one size in $q\mathbb Z\cap[\omega H,\frac12H]$ for infinitely many $H$. The floor is then an output for the limiting member. T3 uses the local rotation. It is not claimed for closed data alone, which contain no rotation.

---

## 5. T4 and T5. What the twist sees

**Output T4.** *Let (F$_{\rm ev}$) and (Heat) hold with $H=\infty$. If every $p$ with $\theta_p\ne1$ is (Confined), then every limit in L2 with the constant sequence of data satisfies $\mathcal Z(\sigma,\rho)=C\mathcal Z(\sigma,\rho)=\mathcal Z(\rho,\sigma)$. At each $\sigma$ the multiplicity vector $v$ of every level satisfies $v=Cv=\Theta v$ and $\sum_pd_pv_p=\mathcal Dv_1$. For every $K=2^j$, $j\ge1$, $\alpha_n(K):=\log\frac{Z_1(n,Kn)}{Z_1(Kn,n)}\to0$, and the joint test of PR151 fails on every doubling orbit.*

**⟨1⟩1.** Let $\mathcal R$ be the span of the vectors $\mathcal Z(\sigma,\rho)$, $\sigma,\rho\in\Sigma$. Then $C\mathcal R\subset\mathcal R$, and $\Theta=1$ on $\mathcal R$.

**Proof.** The first claim is $\mathcal Z(\sigma,\rho)=C\mathcal Z(\rho,\sigma)$. If $\theta_p\ne1$ then $\ell_p(s)\to\infty$, so $D_p^{(\sigma)}=\varnothing$ and $\mathcal Z_p(\sigma,\rho)=0$.

**⟨1⟩2.** $C=1$ on $\mathcal R$.

**Proof.** By L3 ⟨1⟩1–2, $C$ and $\Theta$ generate the image of $SL_2(\mathbb Z)$ under a representation or an antirepresentation. This part of L3 uses A52.1, A1 and A78.1 only, and no property of the data. $\mathcal R$ is invariant under it, and the element $\mathfrak t$ acts trivially on $\mathcal R$. So all conjugates of $\mathfrak t$ act trivially, and they generate the group.

**⟨1⟩3.** The claims on levels hold.

**Proof.** At fixed $\sigma$ the vectors $\mathcal Z(\sigma,\rho)$, $\rho\in\Sigma$ unbounded, determine the multiplicity vector of each level by letting $\rho\to\infty$ successively. So these vectors lie in $\mathcal R$. The first row of $v=Cv$ is $\mathcal Dv_1=\sum_pd_pv_p$.

**⟨1⟩4. QED.** Every sequence of sizes has a subsequence as in L2 with $\Sigma\ni1,K$. There $\alpha_n(K)\to\log\frac{\mathcal Z_1(1,K)}{\mathcal Z_1(K,1)}=0$. The level $0$ has $v_1\ge1$ by VR0(ii), so its weight is at least $\mathcal D\ge2$ and $v\ne e_1$. This contradicts VR5(d).

**Output T4.1.** *In the setting of T2 suppose in addition (Heat) with **one** $E$ for all $x\in\mathcal X$ and $H=\infty$. Suppose $\lvert\alpha_n(K;x_n)\rvert\ge\alpha_0>0$ for one $K=2^j$, $j\ge1$, and infinitely many even $n$ with points $x_n\in\mathcal X$. Then one member of $\mathcal X$ has a charge with $\theta_p\ne1$ that is (Light). For local data this member has $\kappa_n>\theta_1$ for all $n\in\mathcal N$.*

**⟨1⟩1.** There are $L\ge L_0$, one $p$ with $\theta_p\ne1$ and infinitely many of the given $n$ such that $\ell_p(s;x_n)\le L$ for some even $s\in[\frac n2,n]$.

**Proof.** Otherwise, since there are finitely many $p$, $\min_{s\in[n/2,n]}\ell_p(s;x_n)\to\infty$ along the given $n$ for every $p$ with $\theta_p\ne1$. Apply L2 to the data at $x_{n}$ with $\Sigma=\mathbb Q_{>0}$ and even sizes $n_i(\sigma)\in[\frac n2,n]$ for $\sigma\in[\frac12,1]$. Then $\mathcal Z_p(\sigma,\rho)=0$ for these $p$, all $\rho\in\Sigma$ and $\sigma\in\Sigma\cap[\frac12,1]$. By L2(ii) it vanishes for all $\sigma\in\Sigma$. Now T4 ⟨1⟩1–2 apply to this limit, since they use only the vanishing of these $\mathcal Z_p$. So $\mathcal Z(1,K)=\mathcal Z(K,1)$ and $\alpha_n(K;x_n)\to0$ on a subsequence, a contradiction.

**⟨1⟩2. QED.** Apply T2 with $q=2$, $P=\{p\}$, $H=2n$, $\omega=\frac14$ and $x_H=x_n$. In the resulting member $\min_{[n,2n]}\ell_p\le L_0$ for all $n\ge n_0(2)$, so $p$ is not (Confined), hence (Light) by T1.1. Apply T3 for local data.

**Output T5.** *Let $\mathcal X$ be a connected topological space, with data (F$_{\rm ev}$) on spaces that do not depend on $x$ and are continuous in $x$, and (Heat) with one $E$, $H=\infty$. Let $\Delta>0$ be such that for all $x\in\mathcal X$ and $n\in\mathcal N$ the level $0$ is simple in the unit puncture and all other levels of the unit puncture are at least $\Delta$. Let $\mathcal X_0$ be the set of $x$ at which every $p$ with $\theta_p\ne1$ is (Confined).*

*Then $\mathcal X_0$ is open. For $x\in\mathcal X_0$ the numbers of levels below $\frac\Delta2$ in the punctures are constant for large $n$ and form a vector $N(x)=CN(x)=\Theta N(x)$ with $N(x)_1=1$, locally constant on $\mathcal X_0$. If $N$ takes two values on $\mathcal X_0$, then some $x\in\mathcal X$ has a (Light) charge with $\theta_p\ne1$. For local data it has $\kappa_n>\theta_1$ for all $n\in\mathcal N$.*

**⟨1⟩1.** Each $x\in\mathcal X_0$ has a neighbourhood $O\subset\mathcal X_0$ and an $n_1$ such that $\ell_p(s;x')\ge c_1s/n_1$ for all $x'\in O$, all $p$ with $\theta_p\ne1$ and all even $s\ge n_1$.

**Proof.** At $x$ there is $n_1\ge n_0(2)$ with $\ell_p>L_0+1$ on the even sizes in $[n_1,2n_1]$ for all these $p$. By continuity $\ell_p>L_0$ there on a neighbourhood. Apply T1 with $q=2$, $H=\infty$.

**⟨1⟩2.** There is $n_O$ such that for all $x'\in O$ and even $n\ge n_O$ no joint level lies in $(\frac\Delta4,\frac{3\Delta}4)$, and the vector $N(n;x')$ of numbers of levels below $\frac\Delta2$ satisfies $N=CN=\Theta N$, $N_1=1$ and $N(n;x')=N(n+2;x')$.

**Proof.** Otherwise some sequence $(x_i',n_i)$, $n_i\to\infty$, violates one of the claims. Apply L2 to it with $\Sigma=\mathbb N$ and $n_i(\sigma)=\sigma n_i$. By ⟨1⟩1 the charges with $\theta_p\ne1$ have no finite limit levels, so T4 ⟨1⟩1–3 apply to the limit. Every finite joint level at $\sigma=1$ has $v_1>0$, since $\mathcal Dv_1=\sum d_pv_p>0$. So it is the limit of unit levels and is $0$ or at least $\Delta$. The level $0$ has $v_1=1$ and $v=Cv=\Theta v$. So for large $i$ no level lies in $(\frac\Delta4,\frac{3\Delta}4)$ and $N(n_i;x'_i)=v$. By L2(iii) the levels at size $n_i+2$ have the same limits in each puncture. Each violation is contradicted.

**⟨1⟩3.** $N$ is locally constant on $\mathcal X_0$.

**Proof.** At fixed $n\ge n_O$ the levels, with values in $[0,\infty]$, are continuous on $O$ and avoid $(\frac\Delta4,\frac{3\Delta}4)$.

**⟨1⟩4. QED.** Openness is ⟨1⟩1. If $\mathcal X_0=\mathcal X$, connectedness and ⟨1⟩3 make $N$ constant. So if $N$ takes two values, some $x\in\mathcal X\setminus\mathcal X_0$ has a charge with $\theta_p\ne1$ that is not (Confined). Use T1.1 and T3.

**Scope of T5.** The common unit gap is a strong hypothesis. It excludes a second neutral ground by assumption. T5 also needs two different vectors $v=Cv=\Theta v$, $v_1=1$, realised in one family. This is not available for every category, so T5 is no universal route.

---

## 6. Points that are easy to misread

**Oscillation with the size.** (Light) says that *every* window $[n,2n]$, $n\ge n_0(q)$, contains a multiple of $q$ with $\ell_p<L_0$. Within a window $\ell_p$ may oscillate, and no upper bound is claimed at an individual size. T1 excludes one thing only, a whole window without a light size followed later by a light size.

**How a witness must cover the charges.** In T2(b) **one** point $x_H$ must serve all $p\in P$ at the same $H$. The sizes $s_p$ may differ from charge to charge and with $H$. If different charges are light at different points, T2 applies to each singleton $P=\{p\}$ and gives members that may be different. It does not combine them. For the floor, $P=\{p_0\}$ with $\theta_{p_0}\ne1$ is enough.

**Infinite charge energy.** $\ell_p(n)=\infty$ is allowed and means $T_{p,n}=0$. In T1 the hypothesis $\ell_p\ge L_0$ includes this value, and (2) may hold with $\ell_p=\infty$. A charge that is absent on one whole window of multiples of $q$ is therefore confined at all later multiples. In T2 the maps $\ell_p(s;\cdot)$ are continuous into $[0,\infty]$, and the sets $G_r$ require finite values at one size per window.

**What the twist needs.** T1, T2 and T4 use closed traces only. T3 needs a local rule $F\ge0$, $S(F)=F$ on whole cells, so that a rotation $U$ by one cell commutes with $T_{p,n}$ and a skew torus can be read along either axis. It needs a charge with $\theta_p\ne1$ that is light on sizes divisible by $q_*$, which T1.1 provides, and (Heat) at all even sizes. It needs no unit gap, no limit of the rotations and no bound on momenta. A direct sum of rules is allowed.

**Exact turn on all even sizes.** It is used throughout. VR0(iv) supplies it for the local rules above. Hamiltonian bonds under condition (R) of [PR10](../pressure.md#1-bonds-measurements-and-the-spatial-transfer) are not covered.

**Size of the constants.** $L_0$ and $n_0$ are explicit and very large. T1 bounds the minimum over a window by $L_0$. It does not supply hypothesis (H3) of [PR165](gap.md#1-inputs), which asks for a bound below half the neutral gap at the size in question.
