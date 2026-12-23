# Can finitely many eigenvalue lists at one scale force the finite-size energy to decay?

*23 December 2026. PR173, outputs FR1 and FR2, by GPT-6.3 Astra. Edited by Claude Opus 5.6. [Guide and scope](README.md) · [Two squares, FR3–FR4](squares.md) · [Families, FR5](families.md) · [Changes from the reviewed text](../../reviews/reconstruction/finite-collapse/provenance.md)*

**Question.** [PR162](../heat-windows/README.md) treats one doubling orbit. In its summable case the scaled finite-size energy decays faster than every power, with thresholds from a compactness argument. Are there explicit finite tests and an explicit rate when the transfer turns at **all pairs of sizes of an arithmetic progression**?

**Answer.** Yes. At one scale $m$ take a finite set of multiples and ask that a specified elementary symmetric function of the eigenvalues in each puncture be small. Newton's identity and the turn put the same symmetric functions at all further multiples within a linear recurrence of bounded order, up to a small error. The roots of the recurrence are bounded by one even when they collide, so the functions grow at most polynomially in the multiple. This controls the error at the next scale. Doubling squares each list up to a bounded factor, so the error contracts quadratically.

**Scope.** The test is finite. The hypothesis is not, since the exact turn is used at all pairs of sizes of the progression. A turn that holds up to an error, or only up to a finite size, is not treated. A passing test implies collapse to a constant record in the sense of [FR4](squares.md#3-equivalence-and-the-separation-of-levels). It constructs no rule.

## 1. Data and constants

**Category.** $\mathcal C$ is any unitary fusion category with more than one simple object. Let $\mathcal P=\operatorname{Irr}Z(\mathcal C)$, let $d_p\ge1$ be the dimension of $p$ and $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2>1$, so $\sum_pd_p^2=\mathcal D^2$. $C$ is the quarter-turn matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Data (F) on a full progression.** Fix positive integers $b,j_0$ and $\mathcal N=\{bj:j\ge j_0\}$. For every $n\in\mathcal N$ and $p\in\mathcal P$, $T_{p,n}\ge0$ acts on a finite-dimensional Hilbert space, possibly zero, and $T_n=\bigoplus_pT_{p,n}\ne0$. With $Z_p(n,t)=\operatorname{Tr}T_{p,n}^t$ for real $t>0$ and $0^t=0$,
$$
 \textbf{(Turn)}\qquad Z(n,n')=C\,Z(n',n)\qquad\text{for all }n,n'\in\mathcal N .
$$
This is [PR151 data (F)](../vacuum-return/closed.md#1-families-of-transfers) for this $\mathcal N$. No turn at nonintegral times is assumed.

**Notation.**
$$
\begin{gathered}
 \lambda_n=\|T_n\|,\quad\Lambda_n=\log\lambda_n,\quad
 W_{p,n}(t)=\lambda_n^{-t}Z_p(n,t),\quad
 q_n(t)=W_{1,n}(t),\quad Q_n(t)=\sum_pd_pW_{p,n}(t),\\
 f=\lim_{n\in\mathcal N}\Lambda_n/n,\qquad a_n=\Lambda_n-fn,\qquad
 \kappa_n=n\,a_n,\qquad\gamma_n=n(2\Lambda_n-\Lambda_{2n}).
\end{gathered}
$$

**Imported results.**

| Result | Statement used |
|---|---|
| [PR151 VR0(i)–(iii)](../vacuum-return/closed.md#1-families-of-transfers) | $Q_n(n')=\mathcal D\,e^{n\Lambda_{n'}-n'\Lambda_n}q_{n'}(n)$ for $n,n'\in\mathcal N$. $\lambda_n=\lVert T_{1,n}\rVert$, so $q_n(t)\ge1$. $\Lambda_{2n}\le2\Lambda_n$ |
| [PR158 S ⟨1⟩1–2](../charged-fold/square.md#1-square-test) | On the full progression $f$ exists and is finite, $\Lambda_n/n$ is nonincreasing, and $a_n$ is nonnegative and nonincreasing |

No heat bound enters either result. Since $\gamma_n=n(2a_n-a_{2n})$ and $0\le a_{2n}\le a_n$,
$$
 \tfrac12\gamma_n\le\kappa_n\le\gamma_n ,
 \tag{0}
$$
as in [PR162 HF0](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit).

**The finite list.** Fix integers $R_p\ge0$ with $R_1\ge1$. They are the *rank bounds* and are chosen by the user of the test. Let $h_p=R_p+1$ and $h=\max_ph_p$. For $m\in\mathcal N$ and an integer $i\ge1$ let $x_{p,i}=x_{p,i}(m)$ be the list, with multiplicity, of the eigenvalues of
$$
 \lambda_m^{-im}\,T_{p,im}^{\,m}.
$$
Here $im\in\mathcal N$. Each entry lies in $[0,1]$, because $\Lambda_n/n$ is nonincreasing. For a finite list $x$ let $e_k(x)$ be the sum of the products over all $k$ distinct positions, each subset once, with $e_0=1$ and $e_k=0$ if the list has fewer than $k$ entries. Put $s_j(x)=\sum_\ell x_\ell^j$ for $j\ge1$.

**Constants.** All depend only on $\mathcal C$, through $C$ and $(d_p)$, and on $(R_p)$. They are deliberately coarse, so that no separation of roots is assumed.
$$
\begin{gathered}
 c_C=\max\Big(1,\max_p\sum_y|C_{py}|\Big),\quad L=(hc_C)^h,\quad
 G=(2h|\mathcal P|)^h,\quad M=h+G-1,\\
 B=L+G\,2^G(1+L)(1+G)^G,\qquad
 \omega=\mathcal D\Big/\sum_pd_p,\quad\zeta=\omega/(2h),\quad t_*=(\omega/2)^h/(2h!),\\
 A=\zeta^{-2Mh}\big[B(2M)^G\big]^2,\qquad
 \epsilon_*=\min\{t_*/(B2^G),\,1/(2A)\},\qquad
 C_*=4(B/t_*)^{1/G}\log(1/\zeta).
\end{gathered}
$$
$G$ bounds the order of a recurrence. One has $0<\omega\le1$, because $(\sum_pd_p)^2\ge\sum_pd_p^2=\mathcal D^2$. Hence $t_*<1\le B$ and $\epsilon_*<1$.

**The test number.**
$$
 \epsilon_R(m)=\max_{p\in\mathcal P,\ 1\le i\le M}e_{h_p}\big(x_{p,i}(m)\big).
 \tag{1}
$$
It uses the sizes $m,2m,\dots,Mm$ and the one time $m$. It is not the number $\varepsilon_n$ of PR151. When $R$ is fixed we write $\epsilon(m)$.

## 2. Propagation to further multiples

**Output FR1.** *Let data (F) be given on $\mathcal N$, and let $m\in\mathcal N$ satisfy $\epsilon=\epsilon_R(m)\le1$. Then*
$$
 e_{h_p}(x_{p,i}(m))\le B\,i^G\epsilon
 \qquad(p\in\mathcal P,\ \text{every integer }i\ge1).
 \tag{2}
$$

**⟨1⟩1.** Let $x$ be a finite list in $[0,1]$ and $1\le k\le h$. If $e_k(x)\le1$ then $\sum_\ell x_\ell\le k$. In decreasing order $\sum_{\ell\ge k}x_\ell^k\le e_k(x)$.

**Proof.** Let $X=\sum_\ell x_\ell$ and suppose $X>k$. When ordered tuples of distinct positions are formed, the entries still eligible at step $j+1$ have sum at least $X-j$, for $0\le j<k$. Hence $k!\,e_k(x)\ge\prod_{j=0}^{k-1}(X-j)>k!$, a contradiction. For the tail, let there be at least $k$ entries. For $\ell\ge k$, $x_\ell^k\le x_1\cdots x_{k-1}x_\ell$. These products belong to distinct subsets and all occur in $e_k(x)$. For $k=1$ the empty product is one.

**⟨1⟩2.** For $k\ge1$ there is a polynomial $\mathsf E_k(s_1,\dots,s_k)$ of degree at most $k$, with sum of absolute coefficients at most one, such that $e_k(x)=\mathsf E_k(s_1(x),\dots,s_k(x))$ for every finite list $x$.

**Proof.** Take the coefficient of $t^k$ in the formal series
$$
 \prod_\ell(1+tx_\ell)=\exp\Big(\sum_{j\ge1}(-1)^{j-1}s_j(x)\,t^j/j\Big).
$$
Replacing all signs by plus and the variables by one bounds the sum of absolute coefficients by the coefficient of $t^k$ in $\exp(\sum_{j\ge1}t^j/j)=(1-t)^{-1}$. Each monomial has weighted degree $k$ when $s_j$ has weight $j$, hence ordinary degree at most $k$.

**⟨1⟩3.** For each $p$ there is an exponential sum $P_p(i)$ in $i$ with at most $G$ terms, whose bases lie in $[0,1]$ and whose bases and coefficients do not depend on $i$, such that
$$
 \big|e_{h_p}(x_{p,i})-P_p(i)\big|\le L\epsilon\qquad(i\ge h).
 \tag{3}
$$

> **⟨2⟩1.** For all $i,j\ge1$, $s_j(x_{p,i})=\sum_{y\in\mathcal P}C_{py}\,s_i(x_{y,j})$.
>
> **Proof.** Use (Turn) at $(im,jm)$ and multiply both sides by $\lambda_m^{-ijm}$. The factor is the same in both readings, since both lists are normalised by $\lambda_m$.
>
> **⟨2⟩2.** For $1\le j\le h$ replace every list $x_{y,j}$ on the right by its first $R_y$ entries in decreasing order, or by the whole list if it is shorter. For $i\ge h$ this changes each power sum $s_j(x_{p,i})$ by at most $c_C\epsilon$ in modulus. The exact and the truncated expressions have modulus at most $hc_C$.
>
> **Proof.** The lists $x_{y,j}$ with $j\le h\le M$ occur in (1). By ⟨1⟩1 and $\epsilon\le1$ their sums are at most $h_y\le h$. By ⟨1⟩1 the discarded part of the $i$th power sum is at most $e_{h_y}(x_{y,j})\le\epsilon$, because $i\ge h\ge h_y$ and the entries are at most one. Sum with the absolute values of the coefficients of $C$.
>
> **⟨2⟩3.** Let $P_p(i)$ be $\mathsf E_{h_p}$ evaluated on the truncated expressions. Then (3) holds.
>
> **Proof.** In a product of at most $h$ factors change one factor at a time. The error is at most $h(hc_C)^{h-1}c_C\epsilon=L\epsilon$. Apply ⟨1⟩2.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Each truncated expression is a sum of at most $h|\mathcal P|$ exponentials in $i$, with bases among the retained entries of the lists with $j\le h$. Products multiply the bases. The monomials of $\mathsf E_k$ are indexed by partitions of $k$, hence by a subset of the $2^{k-1}$ ordered compositions. So the expansion has at most $2^{h-1}(h|\mathcal P|)^h\le G$ terms. No sign or reality condition on the coefficients is needed. Combine with ⟨2⟩3.

**⟨1⟩4.** For $i\ge h$, $|P_p(i)|\le G\,2^G(1+L)(i+G)^G\,\epsilon$.

> **⟨2⟩1.** Let $\alpha_1,\dots,\alpha_G$ be the bases of $P_p$, after adding zero terms if needed, and $H(t)=\prod_{\ell=1}^G(1-\alpha_\ell t)$. Then $H(t)\sum_{j\ge0}P_p(h+j)t^j$ is a polynomial of degree at most $G-1$, and every coefficient has modulus at most $2^G(1+L)\epsilon$.
>
> **Proof.** The denominator of each geometric series cancels a factor of $H$. A zero base contributes zero, since $h>0$. The coefficient of degree $k<G$ uses only $P_p(h),\dots,P_p(h+k)$. Each has modulus at most $(1+L)\epsilon$ by (1) and (3), since $h+k\le M$. The sum of the absolute coefficients of $H$ is at most $2^G$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** The coefficients of $H^{-1}$ are nonnegative and at most those of $(1-t)^{-G}$, because $0\le\alpha_\ell\le1$. This also holds for repeated bases. For $j=i-h\ge0$ the coefficients through degree $j$ are at most $\binom{j+G-1}{G-1}\le(i+G)^G$. Convolve with the polynomial of ⟨2⟩1, which has at most $G$ coefficients.

**⟨1⟩5. QED.**

**Proof.** For $i\ge h$ combine ⟨1⟩3–4 and $i+G\le(1+G)i$. For $1\le i<h$ use (1) directly, since $B\ge1$. This proves (2).

## 3. The next scale and all later sizes

**Output FR2.** *Let data (F) be given on $\mathcal N$, and let $m\in\mathcal N$ satisfy $\epsilon_R(m)\le\epsilon_*$. Then*
$$
 0\le\kappa_m\le\gamma_m\le C_*\,\epsilon_R(m)^{1/G},\qquad
 \gamma_m\le\log(1/\zeta),\qquad
 \epsilon_R(2m)\le A\,\epsilon_R(m)^2 .
 \tag{4}
$$
*With $m_j=2^jm$ and $\rho=A\,\epsilon_R(m)\le\frac12$, for every $j\ge0$*
$$
 \epsilon_R(m_j)\le A^{-1}\rho^{2^j},\qquad
 \gamma_{m_j}\le C_*A^{-1/G}\rho^{2^j/G},\qquad
 Q_{m_j}(m_j)\le h\sum_pd_p .
 \tag{5}
$$
*For **all** $n\ge m$ in $\mathcal N$, whether or not $n$ is a multiple of $m$,*
$$
 \kappa_n\le2C_*A^{-1/G}\rho^{\,n/(2Gm)},\qquad
 Q_n(t)\le\mathcal Dh\exp\big(2\log(1/\zeta)\,n/t\big)\quad(m\le t\le n,\ t\text{ real}).
 \tag{6}
$$
*In particular $Q_n(n/2)\le\mathcal Dh\,\zeta^{-4}$ for $n\ge2m$ in $\mathcal N$.*

No heat bound is a separate hypothesis. The test contains one at its own scale, since $\epsilon_R(m)\le1$ gives $Q_m(m)\le h\sum_pd_p$ by FR1 ⟨1⟩1 at $i=1$.

**⟨1⟩1.** If $e_{h_p}(x_{p,i})\le t_*$ for all $p$ at an index $i\ge1$, then some entry of the lists $x_{p,i}$, $p\in\mathcal P$, is at least $\zeta$.

> **⟨2⟩1.** For every $i\ge1$, $\sum_pd_p\,s_1(x_{p,i})=\mathcal D\,s_i(x_{1,1})\ge\mathcal D$.
>
> **Proof.** This is VR0(i) for $(im,m)$ with the common factor $\lambda_m^{-im}$. By VR0(ii) the list $x_{1,1}$ has an entry one.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By ⟨2⟩1 some $p$ has $s_1(x_{p,i})\ge\omega$. Suppose every entry were below $\zeta$. After removal of at most $h_p-1$ entries a sum of at least $\omega-(h_p-1)\zeta\ge\omega/2$ would remain. Form ordered tuples as in FR1 ⟨1⟩1. Since $\omega/2<1$, $e_{h_p}(x_{p,i})\ge(\omega/2)^{h_p}/h_p!\ge2t_*$, a contradiction.

**⟨1⟩2.** The estimates of (4) for $\kappa_m$ and $\gamma_m$ hold.

> **⟨2⟩1.** For $i\ge2$ the largest entry of the lists $x_{p,i}$, $p\in\mathcal P$, is $\exp(m\Lambda_{im}-im\Lambda_m)\le e^{-i\gamma_m/2}$.
>
> **Proof.** As $\Lambda_n/n$ is nonincreasing on $\mathcal N$, $\Lambda_{im}\le i\Lambda_{2m}/2$. Insert the definition of $\gamma_m$.
>
> **⟨2⟩2.** If $\epsilon(m)>0$, let $J=\big\lfloor(t_*/(B\epsilon(m)))^{1/G}\big\rfloor$. Then $J\ge2$ and $\gamma_m\le2\log(1/\zeta)/J$.
>
> **Proof.** $J\ge2$ by the first term in $\epsilon_*$. By FR1 (2) at $i=J$, $e_{h_p}(x_{p,J})\le BJ^G\epsilon(m)\le t_*$. Use ⟨1⟩1 and ⟨2⟩1.
>
> **⟨2⟩3. QED.**
>
> **Proof.** For $\epsilon(m)>0$ use $\lfloor y\rfloor\ge y/2$ for $y\ge2$ in ⟨2⟩2, and $J\ge2$ for the second bound. If $\epsilon(m)=0$, then FR1, ⟨1⟩1 and ⟨2⟩1 give $\zeta\le e^{-i\gamma_m/2}$ for every $i\ge2$, so $\gamma_m=0$. Finally $0\le\kappa_m\le\gamma_m$ by (0).

**⟨1⟩3.** $\epsilon(2m)\le A\,\epsilon(m)^2$.

**Proof.** Entry by entry, $x_{p,i}(2m)=e^{2i\gamma_m}\,x_{p,2i}(m)^2$, because $2im\,(2\Lambda_m-\Lambda_{2m})=2i\gamma_m$. For nonnegative entries $e_k(x^2)\le e_k(x)^2$. For $1\le i\le M$, FR1 at the index $2i\le2M$ and ⟨1⟩2 give
$$
 e_{h_p}(x_{p,i}(2m))\le\zeta^{-2Mh}\big(B(2M)^G\epsilon(m)\big)^2=A\,\epsilon(m)^2 .
$$

**⟨1⟩4.** (5) and (6) hold.

> **⟨2⟩1.** (5) holds.
>
> **Proof.** By ⟨1⟩3 and $A\epsilon(m)\le\frac12$, $\epsilon(2m)\le\frac12\epsilon(m)\le\epsilon_*$ and $A\epsilon(2m)\le(A\epsilon(m))^2$. The constants do not change under doubling, so the step repeats. At each $m_j$ use ⟨1⟩2 for $\gamma_{m_j}$ and FR1 ⟨1⟩1 at $i=1$ for $Q_{m_j}(m_j)$.
>
> **⟨2⟩2.** The bound on $\kappa_n$ in (6) holds.
>
> **Proof.** Take $j$ with $m_j\le n<2m_j$. Since $a_n$ is nonincreasing on $\mathcal N$, $\kappa_n\le2\kappa_{m_j}\le2\gamma_{m_j}$. Now $2^j>n/(2m)$ and $\rho\le\frac12$. Apply (5), with $0^t=0$ for $t>0$ if $\rho=0$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Let $m\le t\le n$ and take $j$ with $m_j\le t<2m_j$. As $Q_n$ is nonincreasing, VR0(i) for the integral pair $(n,m_j)$ and FR1 ⟨1⟩1 give
> $$
> Q_n(t)\le Q_n(m_j)=\mathcal D\,e^{na_{m_j}-m_ja_n}\,q_{m_j}(n)
> \le\mathcal Dh\exp\big(2\log(1/\zeta)\,n/t\big).
> $$
> Here $q_{m_j}(n)\le q_{m_j}(m_j)\le h_1\le h$. The exponent is at most $(n/m_j)\kappa_{m_j}$, with $m_j>t/2$ and $\kappa_{m_j}\le\gamma_{m_j}\le\log(1/\zeta)$. The last claim is $t=n/2$.

**⟨1⟩5. QED.**

**Proof.** Steps ⟨1⟩2–4 prove (4)–(6).

## 4. Remarks

**Where the full progression is used.** The recurrence needs the consecutive multiples $h,\dots,h+G-1$ of $m$ in the test and the turn at $(im,jm)$ for every $i\ge h$. The bound on $\kappa_n$ between dyadic sizes needs $a_n$ nonincreasing on all of $\mathcal N$. The heat bound uses the turn at $(n,m_j)$ for arbitrary $n\in\mathcal N$. PR162 HF0 gives the monotonicity only along one orbit. So FR1 and FR2 must not be quoted for data on one doubling orbit. There [PR162 HF3](../heat-windows/proof.md#5-hf3-one-size-decides) is the available statement.

**The hypotheses can be met.** For the constant record of [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) and $R=v^0$ each list has exactly $v^0_p$ entries, all equal to one. Then $\epsilon_R(m)=0$ at every $m$. This record is the trivial limit and no candidate for a nontrivial fixed point.

**Size of the constants.** They are explicit and useless for a computation. Always $h\ge2$, $|\mathcal P|\ge2$ and $\zeta\le\frac14$, so $G\ge64$, $M\ge65$ and $A\ge\zeta^{-2Mh}\ge2^{520}$. Thus $\epsilon_*\le2^{-521}$, and the exponent in (6) carries the factor $1/(2G)$.
