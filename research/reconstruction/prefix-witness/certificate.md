# What does one inequality at one size say about every charge?

*23 December 2026. PR177, outputs PW1–PW3, by Claude Opus 5.6. [Guide, scope and limits](README.md) · [Coexistence, PW4–PW6](coexistence.md)*

**Question.** A positive transfer with exact turn satisfies the strict joint inequality $Q_n(Kn)\le2-\delta$ at a single size $n$. Nothing is known at larger sizes. What follows for the charges, and what follows for a compact family in which the member with this property varies with $n$?

**Answer.** At the size $Kn$ every charge has an explicitly bounded lowest level (PW1). If the heat is bounded at the sizes up to $n$, it is bounded explicitly at the sizes up to $4Kn$ (PW2). These two facts and the dichotomy of PR164 give one member of the family with bounded heat, a floor for $\kappa$ and every charge light somewhere in every late window of sizes (PW3).

**Mechanism.** The turn writes the trace in puncture $p$ at circumference $Kn$ as a signed sum of traces at circumference $n$. If the unit top at size $n$ outweighs all the rest, this sum is positive for every $p$. A trace bounded below forces a level that is not too high.

**Both hypotheses are supplied.** No family is shown to contain a member with the inequality at a late size and bounded heat up to that size, for any category.

## 1. Inputs and notation

**Category.** $\mathcal C$ is a unitary fusion category with more than one simple object, $p$ runs over $\operatorname{Irr}Z(\mathcal C)$, $d_p\ge1$, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2\ge2$, and $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Data (F).** As in [PR151](../vacuum-return/closed.md#1-families-of-transfers) and [PR162 §1](../heat-windows/proof.md#1-inputs-and-notation). For $n$ in a set $\mathcal N$ of sizes, $T_{p,n}\ge0$ is finite dimensional, $T_n=\bigoplus_pT_{p,n}\ne0$, $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$, and $Z(n,m)=C\,Z(m,n)$ for $n,m\in\mathcal N$. *On one orbit* means $\mathcal N=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even. *On all even sizes* means $\mathcal N=\{4,6,8,\dots\}$.

**Notation.** $\lambda_n=\lVert T_n\rVert=e^{\Lambda_n}$, $J=\sum_pd_pZ_p$, $q_n(m)=\lambda_n^{-m}Z_1(n,m)$, $Q_n(m)=\lambda_n^{-m}J(n,m)$, $\gamma_n=2n\Lambda_n-n\Lambda_{2n}$ and $1+\varepsilon_{2n}=\lambda_{2n}^{-n}Z_1(n,2n)$. With $f=\lim\Lambda_n/n$ put $\kappa_n=n(\Lambda_n-fn)$ and $w_n=\log\big(e^{-fn^2}Z_1(n,n)\big)$. The lowest level in puncture $p$ is
$$
 \ell_p(n)=n\log\frac{\lambda_n}{\lVert T_{p,n}\rVert}\in[0,\infty],
$$
with the value $\infty$ if $T_{p,n}=0$. It is measured from the **joint** top. Always $K=2^J$ with $J\ge1$, unless PW2 says otherwise.

| Input | Statement used |
|---|---|
| [VR0(i),(ii)](../vacuum-return/closed.md#1-families-of-transfers), and (1) there | $J(n,m)=\mathcal DZ_1(m,n)$, $Z_p\le d_pZ_1$, $J\le\mathcal D^2Z_1$. $\lambda_n$ is an eigenvalue of $T_{1,n}$, so $q_n\ge1$. $C_{1p}=C_{p1}=d_p/\mathcal D$ and $\lvert C_{pp'}\rvert\le d_pd_{p'}/\mathcal D$ |
| [VR3(i)](../vacuum-return/doubling.md#1-the-inequality) | $1+\varepsilon_{2n}=e^{\gamma_n}q_n(2n)$, $\gamma_n\ge0$ |
| [HF0](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) | $f$ is finite. $0\le\kappa_n\le\gamma_n$, $\kappa_{2n}\le2\kappa_n$, $\kappa_{2n}\le2\log(1+\varepsilon_{2n})$ |
| [HF1(iii)](../heat-windows/proof.md#3-hf1-the-growth-of-the-heat) and (2) there | $\log(1+\varepsilon_{2n})\le w_n+\kappa_n$, $w_{2n}\le3\log(1+\varepsilon_{2n})$. The two spectral forms of $e^{-fnm}Z_1(n,m)$ |
| [HF5(i)](../heat-windows/proof.md#7-hf5-compact-families-without-a-common-heat-bound), [HF6(i)](../heat-windows/proof.md#8-hf6-what-a-joint-sum-below-its-constant-value-gives-without-heat), [HF9(i)](../heat-windows/proof.md#9-hf9-past-heat-of-the-witnesses-and-first-passage) | Continuity of $\varepsilon_n$, the lower bound on $\kappa_n$ from $Q_n(Kn)$, the witness principle with the threshold $\theta_1^{\rm CF3}(\mathcal C,E)$ of [CF3](../casimir-floor/proof.md#5-cf3-the-floor) |
| [PR160 B(ii)](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) with $b=j_0=2$ | For data on all even sizes $f$ is one number for all orbits, and $\kappa_n/n$ is nonincreasing over all even $n$ |
| [PR164 T1](../charged-windows/light.md#2-t1-a-charge-is-light-in-every-window-or-confined) and [T1.1](../charged-windows/light.md#t11-the-dichotomy-at-all-sizes) | Used **only** in PW3. Its heat hypothesis with horizon $H$ is $\varepsilon_m\le E$ for $m\in4\mathbb N$, $8\le m\le2H$ |

## 2. PW1. One size bounds every charge

**Output PW1.** *Let data (F) hold on one orbit $\mathcal N$. Let $n\in2\mathcal N$, $K=2^J$, $J\ge1$, $0<\delta\le1$ and $g=\log(1+\varepsilon_n)$. Assume at this one size*
$$
 Q_n(Kn)\le2-\delta .\tag{1}
$$
*(i) For **every** $p\in\operatorname{Irr}Z(\mathcal C)$, $T_{p,Kn}\ne0$ and*
$$
 \ell_p(Kn)\le2K\Big[\log\frac{\mathcal D^2}\delta+(2K+1)\,g\Big].\tag{2}
$$
*(ii) (1) holds if some unit vector $\psi$ in the unit puncture at size $n$ satisfies*
$$
 \mathcal D\operatorname{Tr}T_{1,Kn}^{\,n}\le(2-\delta)\,\langle\psi,T_{1,n}\psi\rangle^{Kn}.\tag{3}
$$

The companion bound $\kappa_n\ge K^{-1}\log\frac{\mathcal D}{2-\delta}$ is HF6(i) and is not new. Write $M=Kn$ and $\mu=\lVert T_{p,M}\rVert$. All of $\frac n2,n,M$ lie in $\mathcal N$.

**⟨1⟩1.** $Z_p(M,n)\ge\frac{d_p}{\mathcal D}\,\delta\,\lambda_n^M$ for every $p$. In particular $\mu>0$.

**Proof.** The left side is real and all $Z_{p'}(n,M)\ge0$. Take real parts in (Turn), and use $C_{p1}=d_p/\mathcal D$ and $\operatorname{Re}C_{pp'}\ge-d_pd_{p'}/\mathcal D$ for $p'\ne1$. This gives
$$
 Z_p(M,n)=\sum_{p'}\operatorname{Re}(C_{pp'})\,Z_{p'}(n,M)\ge\frac{d_p}{\mathcal D}\Big(Z_1-\sum_{p'\ne1}d_{p'}Z_{p'}\Big)(n,M)=\frac{d_p}{\mathcal D}\lambda_n^M\big(2q_n(M)-Q_n(M)\big).
$$
Use $q_n\ge1$ and (1).

**⟨1⟩2.** $Z_p(M,n)\le\mu^{n/2}\,\frac{d_p}{\mathcal D}\,\lambda_{n/2}^M\,\mathcal D^2(1+\varepsilon_n)$.

> **⟨2⟩1.** $Z_p(M,n)\le\mu^{n/2}\frac{d_p}{\mathcal D}J(\frac n2,M)$.
>
> **Proof.** $Z_p(M,n)\le\mu^{n/2}Z_p(M,\frac n2)\le\mu^{n/2}d_pZ_1(M,\frac n2)$, and $\mathcal DZ_1(M,\frac n2)=J(\frac n2,M)$ by VR0(i).
>
> **⟨2⟩2. QED.** $J(\frac n2,M)=\lambda_{n/2}^MQ_{n/2}(M)\le\lambda_{n/2}^MQ_{n/2}(n)\le\lambda_{n/2}^M\mathcal D^2q_{n/2}(n)$, since $M\ge n$. By VR3(i), $q_{n/2}(n)=e^{-\gamma_{n/2}}(1+\varepsilon_n)\le1+\varepsilon_n$.

**⟨1⟩3.** $M(\Lambda_n-\Lambda_{n/2})-\frac n2\Lambda_M=K\kappa_n-2K\kappa_{n/2}-\frac{\kappa_M}{2K}\ge-2Kg$.

> **⟨2⟩1.** The equality.
>
> **Proof.** Insert $\Lambda_l=fl+\kappa_l/l$. The coefficient of $f$ is $M(n-\frac n2)-\frac n2M=0$. The other terms are $\frac{Kn}n\kappa_n$, $-\frac{Kn}{n/2}\kappa_{n/2}$ and $-\frac{n/2}{Kn}\kappa_M$.
>
> **⟨2⟩2. QED.** By HF0, $\kappa_M\le K\kappa_n$, so the sum is at least $(K-\frac12)\kappa_n-2K\kappa_{n/2}\ge-2K\kappa_{n/2}$. By HF0 and VR3(i), $\kappa_{n/2}\le\gamma_{n/2}\le\log(1+\varepsilon_n)=g$.

**⟨1⟩4.** (i) holds.

**Proof.** ⟨1⟩1 and ⟨1⟩2 give $\mu^{n/2}\ge\frac{\delta}{\mathcal D^2}e^{-g}(\lambda_n/\lambda_{n/2})^M$. Divide by $\lambda_M^{n/2}$ and take logarithms. The left side becomes $\frac n2\log\frac\mu{\lambda_M}=-\frac n{2M}\ell_p(M)=-\frac{\ell_p(M)}{2K}$. By ⟨1⟩3 the right side is at least $-\log\frac{\mathcal D^2}\delta-g-2Kg$.

**⟨1⟩5.** (ii) holds.

**Proof.** By VR0(i), $Q_n(Kn)=\lambda_n^{-Kn}\mathcal DZ_1(Kn,n)$. Moreover $\lambda_n\ge\langle\psi,T_{1,n}\psi\rangle$, and the left side of (3) is positive, so this number is positive.

**⟨1⟩6. QED.** Steps ⟨1⟩4–5.

**What (1) and (2) mean.** Let $0<\delta<1$. By [VR5 ⟨1⟩1](../vacuum-return/limits.md#2-the-joint-test), (1) makes the joint top at size $n$ simple, with every other level at least $K^{-1}\log\frac1{1-\delta}$. This lower bound holds at the size $n$ **only**. For $\delta=1$ no data (F) satisfy (1), by Argument B of the [review](../../reviews/reconstruction/prefix-witness/review-sol.md). Only one eigenvalue could then be positive, which contradicts $Q_n(n)\ge\mathcal D$. (2) is an **upper** bound at the size $Kn$. It allows $\ell_p(Kn)=0$ for some $p\ne1$. The left side of (3) is a neutral trace, so no charged spectrum enters the test.

## 3. PW2. The heat just after a size up to which it is bounded

**Output PW2.** *Let data (F) hold on all even sizes. Let $K\ge1$ be real, $E<\infty$ and $n\in4\mathbb N$, $n\ge16$. If $\varepsilon_m\le E$ for all $m\in4\mathbb N$ with $8\le m\le n$, then*
$$
 1+\varepsilon_m\le(1+E)^{3+12K}\qquad\text{for all }m\in4\mathbb N,\ 8\le m\le4Kn .\tag{4}
$$

This uses neither (1) nor any information at sizes above $n$. Put $g=\log(1+E)$.

**⟨1⟩1.** If $l'\in4\mathbb N$, $8\le l'\le n$, and $l\ge l'$ is even, then $w_l+\kappa_l\le3g+6g\,l/l'$.

> **⟨2⟩1.** $w_{l'}\le3g$ and $\kappa_{l'}\le2g$.
>
> **Proof.** HF1(iii) and HF0 on the orbit of $l'/2$, which is even and at least four.
>
> **⟨2⟩2.** $\kappa_l\le\frac l{l'}\kappa_{l'}\le2g\frac l{l'}$.
>
> **Proof.** PR160 B(ii) and ⟨2⟩1.
>
> **⟨2⟩3.** $w_l\le w_{l'}+\frac{l-l'}{l'}\kappa_{l'}+\frac{l-l'}l\kappa_l$.
>
> **Proof.** The sizes $l,l'$ may lie on different orbits, so HF1(i) is not quoted. By PR160 B(ii) $f$ is the same on all orbits. Put $W(a,b)=e^{-fab}Z_1(a,b)$ for even $a,b\ge4$. By VR0(i), as in HF1(2),
> $$
>  W(a,b)=\sum_{e}e^{\frac ba(\kappa_a-e)}=\mathcal D^{-1}\sum_{e'}d_{p(e')}\,e^{\frac ab(\kappa_b-e')},
> $$
> with $e\ge0$ over the unit levels at size $a$ and $e'\ge0$ over the joint levels at size $b$, $p(e')$ being the puncture of $e'$. From $W(l',l')$ to $W(l,l')$ use the second form at $b=l'$. Each exponent grows by at most $\frac{l-l'}{l'}\kappa_{l'}$. From $W(l,l')$ to $W(l,l)$ use the first form at $a=l$. Each exponent grows by at most $\frac{l-l'}l\kappa_l$.
>
> **⟨2⟩4. QED.** The three steps give $w_l\le3g+2g(\frac l{l'}-1)+2g(\frac l{l'}-1)\le3g+4g\frac l{l'}$. Add ⟨2⟩2.

**⟨1⟩2. QED.** Let $m\in4\mathbb N$ with $n<m\le4Kn$ and put $l=m/2$, an even number with $8<l\le2Kn$. Let $l'$ be the largest multiple of four with $l'\le\min(l,n)$. Then $l'\ge8$. If $l\ge n$, then $l'=n$ and $l/l'\le2K$. If $l<n$, then $l\ge10$ and $l'\ge l-2$, so $l/l'\le\frac54<2K$. By HF1(iii) and ⟨1⟩1, $\log(1+\varepsilon_m)\le w_l+\kappa_l\le(3+12K)g$. For $m\le n$ (4) is the hypothesis.

## 4. PW3. One member from witnesses that vary with the size

**Inputs.** Fixed in advance are the following.

- $\mathcal X$ is a nonempty compact topological space. For $x\in\mathcal X$ there are data (F) on all even sizes, on spaces that do not depend on $x$, with $x\mapsto T_{p,n}(x)$ continuous.
- $\mathcal N=\{\nu2^k:k\ge0\}$ with $\nu\in4\mathbb N$. $E<\infty$, $K=2^J$ with $J\ge1$, and $0<\delta\le1$ are single numbers.
- $L_0(\mathcal C,\cdot)$, $c_1(\mathcal C,\cdot)$ and $n_0(q;\mathcal C,\cdot)$ are the constants of T1 for the heat bound in the last slot.

**Output PW3.** *Suppose that for infinitely many $n\in\mathcal N$ there is **one** $x_n\in\mathcal X$ with both*

- *(a) $\varepsilon_m(x_n)\le E$ for every $m\in4\mathbb N$ with $8\le m\le n$, and*
- *(b) $Q_n(Kn;x_n)\le2-\delta$ at the same $n$.*

*Then the $x_n$ have a cluster point, that is, a point $x$ such that every neighbourhood of $x$ contains $x_n$ for infinitely many $n$. **Every** cluster point $x$ has the following properties.*

*(i) $\varepsilon_m(x)\le E$ for every $m\in4\mathbb N$, $m\ge8$, and $\kappa_m(x)>\theta_1^{\rm CF3}(\mathcal C,E)$ for every $m\in\mathcal N$.*

*(ii) For every $p\in\operatorname{Irr}Z(\mathcal C)$, every even $q\ge2$ and every real $r\ge n_0(q;\mathcal C,E)$*
$$
 \min\{\ell_p(s;x):s\in q\mathbb Z,\ r\le s\le2r\}<L_0(\mathcal C,E).\tag{5}
$$

The size $s$ in (5) may depend on $p$, $q$ and $r$. Nothing is assumed about $x_n$ at sizes above $n$, except that (b) contains the time $Kn$ at circumference $n$, or by (3) the time $n$ at circumference $Kn$.

**⟨1⟩1.** (i) holds, and a cluster point exists.

**Proof.** $\mathcal X$ is compact and infinitely many $n$ occur. For fixed $m\in4\mathbb N$, $m\ge8$, the function $\varepsilon_m$ is continuous by HF5(i) on the orbit of $m/2$. The closed condition $\varepsilon_m\le E$ holds at $x_n$ for all $n\ge m$ in the given set, so it holds at $x$. By HF6(i) and (b), $\kappa_n(x_n)\ge K^{-1}\log\frac{\mathcal D}{2-\delta}$. This is at least $n^{-1}$ for large $n$. As $2\mathcal N\subset4\mathbb N$, (a) contains the past heat hypothesis of HF9(i) on $\mathcal N$, which gives the floor.

**⟨1⟩2.** For each $p$ and each $r\ge1$ there is an even $s\ge r$ with $\ell_p(s;x)\le L_0(\mathcal C,E')$, where $E'=(1+E)^{3+12K}-1$.

> **⟨2⟩1.** Suppose not. Then there are $p$, a real $r\ge\max(4,n_0(2;\mathcal C,E'))$ and a neighbourhood $O$ of $x$ with $\ell_p(s;y)>L_0(\mathcal C,E')$ for all $y\in O$ and all even $s\in[r,2r]$.
>
> **Proof.** The negation gives $p$ and $r_1\ge1$ with $\ell_p(s;x)>L_0(\mathcal C,E')$ for **all** even $s\ge r_1$. Put $r=\max(r_1,4,n_0(2;\mathcal C,E'))$. So the condition holds at $y=x$. Each $\ell_p(s;\cdot)$ is continuous into $[0,\infty]$, because $\lambda_s>0$ and $\lVert T_{p,s}\rVert\ge0$ are continuous. Only finitely many $s$ occur.
>
> **⟨2⟩2.** For $x_n\in O$ with $n\ge\max(16,r)$, $\ell_p(Kn;x_n)\ge c_1(\mathcal C,E')\,Kn/r$.
>
> **Proof.** By (a) and PW2, $\varepsilon_m(x_n)\le E'$ for $m\in4\mathbb N$, $8\le m\le4Kn$. This is the heat hypothesis of T1 with horizon $H=2Kn$. By ⟨2⟩1 its hypothesis on the window $[r,2r]$ holds with $q=2$. Its conclusion covers the even $s$ with $r\le s\le H/2=Kn$. Take $s=Kn$.
>
> **⟨2⟩3. QED.** By (a), $\varepsilon_n(x_n)\le E$. For $n\in2\mathcal N$, PW1 gives $\ell_p(Kn;x_n)\le2K[\log\frac{\mathcal D^2}\delta+(2K+1)\log(1+E)]$. The right side does not depend on $n$. Infinitely many $x_n$ lie in $O$, so ⟨2⟩2 is false for large $n$.

**⟨1⟩3. QED.** By (i) the data at $x$ satisfy the heat hypothesis of T1.1 with the bound $E$ and $H=\infty$. So each $p$ is (Light) or (Confined) there. (Confined) means $\ell_p(s;x)\ge cs$ for some $c>0$ and all late even $s$, against ⟨1⟩2. So $p$ is (Light), which is (5).

**Constants.** $E'$ enters only the proof. The final constants depend on $\mathcal C$ and $E$, and not on $K$, $\delta$, $\mathcal X$ or the witnesses. $L_0$ and $n_0$ are explicit in PR164 and very large. $\theta_1^{\rm CF3}$ comes from compactness.

**Remark (longer times, for the floor alone).** *Data on one orbit suffice. Let (a) hold for $m\in2\mathcal N$ and replace (b) by $Q_n(K_nn;x_n)\le\mathcal D-\delta'$ with fixed $0<\delta'\le\mathcal D-1$ and dyadic $2\le K_n\le n^r$. Then every cluster point has heat at most $E$ on $2\mathcal N$ and the floor.* **Proof.** HF6(i) gives $\kappa_n(x_n)\ge n^{-r}\log\frac{\mathcal D}{\mathcal D-\delta'}\ge n^{-r'}$ for an integer $r'>r$ and large $n$. Apply HF9(i). This is a corollary of PR162 and says nothing about charges. For PW3(ii) the proof needs one $K$, since (2) and $E'$ depend on it.

**No converse.** We do not claim that a member with (i) and (ii) satisfies (1) at any size.
