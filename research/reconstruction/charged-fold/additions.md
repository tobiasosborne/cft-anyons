# What do the referee's additions say about the square test?

*23 December 2026. Additions P1, P1.1, P2 and P3 to PR158, by Claude Opus 5.6. [Guide and status](README.md) · [Square test](square.md)*

**Status.** These arguments were written by the referee of PR158 and [checked by GPT-6.3 Astra](../../reviews/reconstruction/charged-fold/square-additions-check.md), who accepts them in the scopes below. The verdict on the present edition is in the [review directory](../../reviews/reconstruction/charged-fold/). **Outputs S and T do not depend on anything here.**

**Content.** P1 bounds the square trace from below when the unit levels have a Virasoro limit with a stated time unit. P1.1 gives conditions that fix this time unit. P2 gives closed data on one doubling orbit for which the conclusion of S fails. P3 records what replaces the face $F^\sharp$ of Output T when the involution is absorbed into the literal condition $S(F)=F$. All statements are for every nontrivial unitary fusion category. The spectra in P2 are engineered and come from no local rule.

## P1. Conformal limits and the threshold

**Named inputs.** $\mathcal C$ is a unitary fusion category with $\mathcal D>1$. [PR151 data (F)](../vacuum-return/closed.md#1-families-of-transfers) are given on a set $\mathcal N$ of sizes, with $q_n$ as in VR0. There are $n_k\to\infty$ in $\mathcal N$ for which the levels $n_k\log(\lambda_{n_k}/\mu)$ of the positive eigenvalues $\mu$ of $T_{1,n_k}$, in increasing order with multiplicity, converge rank by rank in $[0,\infty]$. The list of finite limits contains, with multiplicity, the spectrum of $2\pi(L_0+\bar L_0)$ on $V_c\otimes\bar V_{\bar c}$. Here $V_c,\bar V_{\bar c}$ are the unitary irreducible Virasoro vacuum modules and $c,\bar c>0$.

**Output P1.** $\limsup_{n\in\mathcal N}q_n(n)\ge1+2e^{-4\pi}$. If $\mathcal D\ge\frac12e^{4\pi}$, then $\limsup_{n\in\mathcal N}q_n(n)<1+1/\mathcal D$ is false.

**⟨1⟩1.** The limit list contains the level $0$ at least once and the level $4\pi$ at least twice.

**Proof.** $\Omega$ has $L_0+\bar L_0=0$. The vectors $L_{-2}\Omega$ and $\bar L_{-2}\Omega$ have $L_0+\bar L_0=2$. Their squared norms are $c/2$ and $\bar c/2$, both positive. They are linearly independent since their $L_0$ eigenvalues are $2$ and $0$. Only these three states are used.

**⟨1⟩2.** $\liminf_kq_{n_k}(n_k)\ge1+2e^{-4\pi}$.

**Proof.** $q_{n_k}(n_k)$ is the sum of $e^{-e}$ over the levels $e$ at size $n_k$. All terms are nonnegative and converge rank by rank. Fatou's lemma for sums bounds the lower limit below by the sum over the limit list. Use ⟨1⟩1.

**⟨1⟩3. QED.**

**Proof.** ⟨1⟩2 gives the first claim, since $n_k\in\mathcal N$ and $n_k\to\infty$. If $\mathcal D\ge\frac12e^{4\pi}$ then $2e^{-4\pi}\ge1/\mathcal D$, which gives the second. Equality $\mathcal D=\frac12e^{4\pi}$ is included because the square inequality is strict.

**Remarks outside the proof.** With only one chiral copy the same argument gives $1+e^{-4\pi}$ and the range $\mathcal D\ge e^{4\pi}$. The range is not empty, since $\mathcal D(\mathcal C^{\boxtimes r})=\mathcal D(\mathcal C)^r$. This only shows that $\mathcal D$ is unbounded, and no rule on a product is studied. Below the range P1 decides nothing.

**Output P1.1 (the time unit).** *For each simple $p$ let $D_p=2\pi v(L_0+\bar L_0)$ on $\mathcal H_p$ be self-adjoint with $D_p\ge0$ and $\operatorname{Tr}e^{-bD_p}<\infty$ for all $b>0$, with one $v>0$. Let the joint kernel of $\bigoplus_pD_p$ be nonzero. Let $\kappa\in\mathbb R$ and suppose $Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$ satisfies $Z(b)=CZ(1/b)$ for $b\in2^{\mathbb Z}$. Suppose **also**, as a second and separate hypothesis, that $X_p(t)=\operatorname{Tr}e^{-2\pi t(L_0+\bar L_0-(c+\bar c)/24)}$ satisfies $X(t)=CX(1/t)$ for all $t>0$, with the same $C$ and $c+\bar c>0$. Then $v=1$. No verdict is given for generators with negative levels, and the first turn law alone is not enough for this argument.*

**⟨1⟩1.** With $\kappa'=\pi(c+\bar c)/12$ and $|N|=\sum_pd_p\dim\ker D_p$, for $b=2^{-j}\to0$ and some $a>0$,
$$
\log\operatorname{Tr}e^{-bD_1}=\frac{\kappa}{b}-\kappa b+\log\frac{|N|}{\mathcal D}+O(e^{-a/b})
=\frac{\kappa'}{vb}-\kappa'vb+\log\frac{|N|}{\mathcal D}+O(e^{-a/b}).
$$

**Proof.** The first row of $C$ is $d_p/\mathcal D$. Apply it to $Z(b)=CZ(1/b)$, and to $X(t)=CX(1/t)$ at $t=vb$. In each case the weighted sum on the right, without its scalar factor, tends to $|N|$ with an exponentially small error, by $D_p\ge0$, discreteness of the spectrum and trace-class heat. On the second side the large-time argument for $D_p$ is $1/(v^2b)$, which changes only the rate $a$.

**⟨1⟩2. QED.**

**Proof.** Multiply ⟨1⟩1 by $b$ and let $b\to0$, so $\kappa=\kappa'/v$. Subtract these terms, divide by $b$ and let $b\to0$, so $\kappa=\kappa'v$. As $\kappa'>0$, $v^2=1$.

## P2. The square test fails on one doubling orbit

**Named inputs.** $\mathcal C$ is a unitary fusion category with $\mathcal D>1$, and $\nu\ge1$ is an integer. $v^0_p=\dim\operatorname{Hom}(a_p,1)$, with $v^0=Cv^0$ and $v^0_1=1$ by [PR151 VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do).

**Output P2.** There are data (F) on $\mathcal N=\{n_k=\nu2^k:k\ge0\}$ with $f=0$, $n(\Lambda_n-fn)\to\infty$ and $q_n(n)\to1$. In particular the strict square inequality holds and (Heat) fails.

**Notation.** For a constant $\kappa_0>0$ put $\kappa_l=\kappa_0(1+l/100)$. Then $\kappa_l\le(1+(l-l')/100)\kappa_{l'}$ for $l\ge l'\ge0$. *Large $\kappa_0$* means larger than an absolute constant, independent of $k,i,j$.

**⟨1⟩1.** It suffices to find, for every $k\ge0$, a finite list $L_k$ of positive levels such that $\rho_k(b)=\sum_{E\in L_k}e^{-bE}$ satisfies $\rho_k(1)\le\min(\frac12,4e^{-\kappa_k/2})$ and
$$
\rho_k(2^{-j})=g_j:=e^{e_j}\big(1+\rho_{k-j}(2^j)\big)-1,\qquad e_j=2^j\kappa_{k-j}-2^{-j}\kappa_k\qquad(1\le j\le k).\tag{A}
$$

**Proof.** Let $S_k$ have the eigenvalue $\lambda_k=e^{\kappa_k/n_k}$ once and $\lambda_ke^{-E/n_k}$ for $E\in L_k$. Then $\operatorname{Tr}S_k^{n_l}=e^{\kappa_k2^{l-k}}(1+\rho_k(2^{l-k}))$. For $l=k-j$, (A) says $\operatorname{Tr}S_k^{n_l}=\operatorname{Tr}S_l^{n_k}$. Let $T_{p,n_k}=S_k\otimes1$, the second factor acting on $\mathbb C^{v^0_p}$. Then $Z(n_k,n_l)=v^0\operatorname{Tr}S_k^{n_l}$ is symmetric in $k,l$, so $Z(n_k,n_l)=CZ(n_l,n_k)$ by $v^0=Cv^0$. The transfers are positive and nonzero. Also $\Lambda_{n_k}/n_k=\kappa_k/n_k^2\to0$, so $f=0$ and the excess is $\kappa_k\to\infty$. Finally $q_{n_k}(n_k)=1+\rho_k(1)\to1$. By [VR3 (2)](../vacuum-return/doubling.md#1-the-inequality), $1+\varepsilon_{2n}\ge e^{\gamma_n}=e^{2\kappa_k-\kappa_{k+1}/2}\to\infty$ at $n=n_k$.

**⟨1⟩2.** Take $L_0=\varnothing$. Let $k\ge1$ and let $L_0,\dots,L_{k-1}$ satisfy ⟨1⟩1. For large $\kappa_0$, $\frac12e^{e_j}\le g_j\le2e^{e_j}$ for $1\le j\le k$.

**Proof.** $0\le\rho_{k-j}(2^j)\le\rho_{k-j}(1)\le\frac12$. Moreover $e_j\ge\kappa_{k-j}\big(2^j-2^{-j}(1+j/100)\big)\ge\kappa_0$.

**⟨1⟩3.** Put $m_i=g_ie^{2^i\kappa_{k-i}}$, $M_i=\lceil m_i\rceil$ and $\mathcal B=\prod_{i=1}^k[\frac12g_i,g_i]$. For $z\in\mathcal B$ and $i\ne j$ let $O_{ji}(z)=M_i(z_i/M_i)^{2^{i-j}}$. For large $\kappa_0$, $\sum_{i\ne j}O_{ji}(z)\le\frac12g_j$ for all $1\le j\le k$ and $z\in\mathcal B$.

> **⟨2⟩1.** For $i>j$, $O_{ji}\le4g_j\exp(-2^{i-2}\kappa_0)$.
>
> **Proof.** Let $x=2^{i-j}\ge2$, so $i\ge2$. As $z_i\le g_i$ and $M_i\ge m_i$, $O_{ji}\le g_i^xm_i^{1-x}=g_ie^{-(x-1)2^i\kappa_{k-i}}$. By ⟨1⟩2, $g_i/g_j\le4e^{e_i-e_j}$. Since $\kappa_{k-j}\ge\kappa_{k-i}$ and $j\ge1$, $e_i-e_j\le2^i(1-\frac1x)\kappa_{k-i}+\frac12\kappa_k$. The total exponent is at most $\kappa_{k-i}\big(-2^i\frac{(x-1)^2}x+\frac12(1+\frac i{100})\big)$. Use $\frac{(x-1)^2}x\ge\frac12$ and $\frac12(1+\frac i{100})\le2^{i-2}$ for $i\ge2$.
>
> **⟨2⟩2.** For $i<j$, $O_{ji}\le8g_j\exp(-2^j\kappa_0/5)$.
>
> **Proof.** Let $s=j-i\ge1$ and $y=2^s$. As $M_i\le2m_i$, $O_{ji}\le2g_i^{1/y}m_i^{1-1/y}=2g_ie^{(1-1/y)2^i\kappa_{k-i}}$. By ⟨1⟩2 the factor $g_i/g_j$ costs at most $4e^{e_i-e_j}$, and $e_i-e_j\le2^i\kappa_{k-i}-2^j\kappa_{k-j}$. The total exponent is at most $2^i\kappa_{k-j}\big((2-2^{-s})(1+\frac s{100})-2^s\big)$. The bracket is at most $-2^s/5$. It is $-0.485$ at $s=1$ and $-2.215$ at $s=2$. For $s\ge3$ use $2+\frac s{50}\le\tfrac45\,2^s$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** The sum is at most $g_j\big(4\sum_{i\ge2}e^{-2^{i-2}\kappa_0}+8\sup_{j\ge2}(j-1)e^{-2^j\kappa_0/5}\big)$. The bracket tends to $0$ as $\kappa_0\to\infty$, uniformly in $k$ and $j$.

**⟨1⟩4.** There is a list $L_k$ with (A).

**Proof.** The map $\Phi_j(z)=g_j-\sum_{i\ne j}O_{ji}(z)$ is continuous and sends the compact convex box $\mathcal B$ to itself by ⟨1⟩3. Let $z$ be a fixed point, by Brouwer's theorem ([Hatcher, *Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf), Corollary 2.15, p. 114, for a disk, to which the box is homeomorphic). Put $E_i=2^i\log(M_i/z_i)$. It is at least $4^i\kappa_{k-i}>0$ since $M_i/z_i\ge m_i/g_i$. Let $L_k$ contain $E_i$ with multiplicity $M_i$. Then $\rho_k(2^{-j})=\sum_iM_i(z_i/M_i)^{2^{i-j}}=z_j+\sum_{i\ne j}O_{ji}(z)=g_j$.

**⟨1⟩5.** $\rho_k(1)\le4e^{-\kappa_k/2}\le\frac12$ for large $\kappa_0$.

**Proof.** With $X=2^i$, the bound $z_i^XM_i^{1-X}\le g_ie^{-(X-1)X\kappa_{k-i}}$ and ⟨1⟩2 give
$$
\rho_k(1)\le2\sum_{i=1}^k\exp\big(-X(X-2)\kappa_{k-i}-\kappa_k/X\big).
$$
The term $i=1$ is $e^{-\kappa_k/2}$. For $i\ge2$, $X-2\ge1+\frac i{100}$ and $\kappa_{k-i}\ge\kappa_k/(1+\frac i{100})$, so $X(X-2)\kappa_{k-i}\ge X\kappa_k$ and the term is at most $e^{-2^i\kappa_k}$. For large $\kappa_0$ these terms add to at most $e^{-\kappa_k/2}$.

**⟨1⟩6. QED.**

**Proof.** Fix one large $\kappa_0$ for ⟨1⟩2–5. $L_0=\varnothing$ satisfies ⟨1⟩1 at $k=0$, where (A) is empty. Steps ⟨1⟩2–5 give $L_k$ from the earlier lists. Apply ⟨1⟩1.

**Scope of P2.** The ranks and the spectra are chosen by hand. The dimensions are finite at each index and need not be bounded in $k$. There is no local rule, and no turn at other sizes is asserted. P2 excludes a version of S for dyadic data (F) alone. It does not show that an arithmetic progression is the only set of sizes on which a square bound can hold.

## P3. The literal companion of T

**Named inputs.** $u,R,d$ and $v=u\oplus u$ with its cup $R_v=R_0+R_1$, as in [§2 of the square study](square.md#2-sharpness-when-a-fixed-involution-implements-the-turn). Identify $\operatorname{End}(v)\supset M_2(\mathbb C)\otimes1_u$. Let $P_\pm$ be the projections onto $(\iota_0\pm i\iota_1)/\sqrt2$, with isometries $\iota_\pm$. Put $R_{-+}=(\iota_-\otimes\iota_+)R$ and
$$
F'=P_+\otimes P_-+R_{-+}R_{-+}^* .
$$

**Output P3.** $F'\ge0$ and $S(F')=F'$. The transfers of [PR151 VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) for $F'$ have $Z_p(n,m)=2d^{nm}v^0_p$ on all even sizes at least four. So $\lambda_n=d^n$, $f=\log d$, the excess is zero, $q_n(n)=2$ and $\pi_n(K)=\frac1{2\mathcal D}$ for $K=2^J$, $J\ge1$. Also $\varepsilon_n=1$ whenever $n/2$ is an allowed size, that is, an even number at least four.

**⟨1⟩1.** $S(F')=F'$.

**Proof.** The vectors $(1,\pm i)/\sqrt2$ are orthonormal and complex conjugate to each other, so $R_v=(\iota_+\otimes\iota_-+\iota_-\otimes\iota_+)R$. Hence $(1\otimes P_+)R_v=R_{-+}$ and $R_v^*(P_-\otimes1)=R_{-+}^*$. The formula for $S$ in [A24 §1](../../turned-strip.md#1-the-cut) gives $S(P_+\otimes P_-)=R_{-+}R_{-+}^*$. In $S(R_{-+}R_{-+}^*)$ the two zigzags carry the types $+$ and $-$ and leave $P_+\otimes P_-$. Positivity is clear.

**⟨1⟩2.** Only the two alternating words survive. On each of them one layer is $1$ and the other is the product of $n$ disjoint gates $RR^*$.

**Proof.** $F'$ is diagonal in the types and vanishes on equal types. It is $1$ on $(+,-)$ and $RR^*$ on $(-,+)$. On $+-+-\cdots$ the cell pairs are $(+,-)$ and the pairs across cells are $(-,+)$. On the other word the roles are exchanged. The seam gate is covered by [A1 item 2](../../annulus-lattice.md#2-results), as in [PR140.2 ⟨1⟩4](../gap-heat/README.md#3-doubling-the-strand).

**⟨1⟩3. QED.**

**Proof.** On either word the transfer is $d^n$ times a projection onto a rotated copy of $\operatorname{Hom}(a_p,1)$, of rank $v^0_p$. This gives $Z_p$. The other values follow from $v^0_1=1$ and $\sum_pd_pv^0_p=\mathcal D$ by VR2(ii), with $\varepsilon_n$ as defined in [VR3 (1)](../vacuum-return/doubling.md#1-the-inequality) at sizes $n$ for which $n/2$ is allowed.

**Relation to T, outside the proof.** With $a\iota_0=\iota_+$ and $a\iota_1=\iota_-$ up to phases, $F'=(a\otimes\bar a)F^\sharp(a\otimes\bar a)^*$. The two faces agree up to this unitary, but the gauge does not cancel between the layers. It leaves $U^{\otimes2n}$ there, which replaces $F^\sharp$ by $S(F^\sharp)$ on every second layer. So this operation changes the transfer and its traces. It gives no literal counterexample of type T.
