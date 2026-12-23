# What does a change of the unit trace under the turn say about twists?

*23 December 2026. PR171, first part (TW1.1–TW1.4), by Claude Opus 5.6. [Guide and status](README.md) · [Weak coupling](weak-coupling.md)*

**Question.** A positive transfer on every puncture has closed traces that the quarter turn exchanges exactly. Suppose its unit trace changes when the two lengths are exchanged. Which charges must be present at that finite size?

**Answer.** Charges with nontrivial twist. The change is at most three times the sum of their weights at the two orientations. If the traces are also controlled at one earlier time, a charge with nontrivial twist has an explicitly bounded energy above the actual top level.

## 1. Setting

$\mathcal C$ is a unitary fusion category with more than one simple object. $p$ runs over $\operatorname{Irr}Z(\mathcal C)$, $d_p=d_{Fp}\ge1$, $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2\ge2$, so $\sum_pd_p^2=\mathcal D^2$. $\theta_p$ is the scalar of the twist and $\Theta=\operatorname{diag}(\theta_p)$. Call $p$ *twisted* if $\theta_p\ne1$. $C$ is the matrix of [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace).

**Data.** Data (F) of [PR151 §1](../vacuum-return/closed.md#1-families-of-transfers) on a set of sizes $\mathcal N$. These are finite-dimensional $T_{p,n}\ge0$, not all zero at any $n\in\mathcal N$, with $Z_p(n,m)=\operatorname{Tr}T_{p,n}^m$ and the exact identity
$$
 \textbf{(Turn)}\qquad Z(n,m)=C\,Z(m,n)\qquad(n,m\in\mathcal N).
$$
A local rule $F\ge0$ with $S(F)=F$ and nonzero transfers gives such data on the even $n\ge4$, by [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers). Nothing else about a rule is used here.

**Two kinds of trace.** $Z_p$ is the **ordinary** trace on the multiplicity space $K_{p,n}$. It counts eigenvalues with their multiplicity and without the factor $d_p$. The joint sum $J=\sum_pd_pZ_p$ carries the **categorical** weight $d_p$. Put
$$
 \lambda_n=\max_p\lVert T_{p,n}\rVert,\qquad q_n(m)=\lambda_n^{-m}Z_1(n,m),\qquad Q_n(m)=\lambda_n^{-m}J(n,m),\qquad
 \ell_p(n)=n\log\frac{\lambda_n}{\lVert T_{p,n}\rVert}\in[0,\infty].
$$
$\ell_p(n)$ is the scaled energy of the lowest level in $p$ above the actual top. By VR0(ii) the top is attained in the unit puncture.

| Imported | Used for |
|---|---|
| [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), [A78.1](../../present-dimensions.md#1-the-change-of-trace-coordinates-and-double-crossings) | $C_{wy}=\mathcal D^{-1}d_w\chi_w(y)$ for the rightward turn, with $\chi_w(y)1_w=\operatorname{ptr}^L_y(c_{y,w}^*c_{w,y}^*)$ a character of the fusion ring in $y$ |
| [L90.1 ⟨1⟩1](../../coherent-loops.md#1-one-traversal) | $C$ is symmetric and unitary |
| Ng–Schauenburg, arXiv:0806.2493, [p. 5](https://arxiv.org/pdf/0806.2493#page=5), §1.1, and [p. 8](https://arxiv.org/pdf/0806.2493#page=8), the paragraph after (1.13) | The balancing identity $\theta_{XY}=(\theta_X\otimes\theta_Y)c_{Y,X}c_{X,Y}$ and $\theta_{\bar X}=\theta_X$ on simple objects, with the braiding and twist of A1 §1. The Gauss sum $\sum_p\theta_pd_p^2=\mathcal D$ of the centre |
| [PR151 VR0(i)–(iii)](../vacuum-return/closed.md#1-families-of-transfers), [VR3(i)](../vacuum-return/doubling.md#1-the-inequality) | $J(n,m)=\mathcal DZ_1(m,n)$, $Z_p\le d_pZ_1$, $\lambda_{2n}\le\lambda_n^2$, the number $\varepsilon_n$ |

## 2. The inequality

Write $Z^{\rm tw}$ for the vector with the entries $Z_p$ at twisted $p$ and $0$ elsewhere. $\lVert\cdot\rVert$ is the Euclidean norm on $\mathbb C^{\operatorname{Irr}Z(\mathcal C)}$, on ordinary traces.

**Output TW1.1.** *Let $n,m\in\mathcal N$. Then*
$$
 \lVert Z(n,m)-Z(m,n)\rVert\le\tfrac32\big(\lVert(\Theta-1)Z(n,m)\rVert+\lVert(\Theta-1)Z(m,n)\rVert\big)
 \le3\big(\lVert Z^{\rm tw}(n,m)\rVert+\lVert Z^{\rm tw}(m,n)\rVert\big).                                              \tag{1}
$$
*In particular $\lvert Z_1(n,m)-Z_1(m,n)\rvert$ has this bound. Only (Turn) at the pair $n,m$ is used. There is no heat bound, limit or locality.*

**⟨1⟩1.** $(\Theta C)^3=C^2$ for the matrix $C$ of the rightward turn of A78.1, and $(\Theta^{-1}C^{-1})^3=C^{-2}$ for the opposite quarter turn, whose matrix is $C^{-1}=\overline C$. So for the matrix $C$ used in (Turn) there is a sign $\varsigma\in\{1,-1\}$, fixed by the orientation, with $(\Theta^\varsigma C)^3=C^2$.

> Let $C$ be the matrix of the rightward turn. Put $H_{ij}=\mathcal D^{-1}\operatorname{Tr}(c_{j,i}c_{i,j})$ with the categorical trace, $N_{ij}^l=\dim\operatorname{Hom}(l,ij)$ in $Z(\mathcal C)$, and let $\Pi$ be the permutation $i\mapsto\bar\imath$ of the simple objects of the centre.
>
> **⟨2⟩1.** $C=\overline H=H^{-1}=\Pi H=H\Pi$ and $C^2=\Pi$.
>
> **Proof.** Taking the trace over $w$ in $\chi_w(y)$ gives $C_{wy}=\mathcal D^{-1}d_w\chi_w(y)$ as the normalised trace of the adjoint of a double crossing, so $C=\overline H$. $C$ is symmetric and unitary by L90.1 ⟨1⟩1, so $H=C^{-1}$. For fixed $j$, $\chi(i)=H_{ij}/H_{1j}=\overline{\chi_j(i)}$ is a character of the fusion ring by the symmetry of $C$ and A78.1 ⟨1⟩3. It obeys $\chi(\bar\imath)=\overline{\chi(i)}$, since the $\chi(i)$ are joint eigenvalues of the commuting fusion matrices, which satisfy $N_{\bar\imath}=N_i^*$. So $\Pi H=\overline H$, and $H\Pi=\overline H$ by symmetry. Then $H^{-1}=\Pi H$ gives $H\Pi H=1$, so $H^2=\Pi=C^2$.
>
> **⟨2⟩2.** $\sum_k\theta_kd_kH_{kj}=d_j/\theta_j$ for every $j$.
>
> **Proof.** The balancing identity of the twist gives $\mathcal D\,\theta_k\theta_jH_{kj}=\sum_lN_{kj}^l\theta_ld_l$. Multiply by $d_k$, sum over $k$ and use $\sum_kd_kN_{kj}^l=d_jd_l$. This gives $\mathcal D\theta_j\sum_k\theta_kd_kH_{kj}=d_j\sum_l\theta_ld_l^2$, and the Gauss sum is $\mathcal D$.
>
> **⟨2⟩3.** $H\Theta H=\Theta^{-1}C\,\Theta^{-1}$.
>
> **Proof.** Insert balancing in the first factor and use $N_{ik}^l=N_{\bar\imath l}^k$, the character property, ⟨2⟩2 and $H_{1j}=d_j/\mathcal D$:
> $$
> (H\Theta H)_{ij}=\frac1{\mathcal D\theta_i}\sum_l\theta_ld_l\sum_kN_{\bar\imath l}^kH_{kj}=\frac{H_{\bar\imath j}}{\mathcal D\theta_iH_{1j}}\sum_l\theta_ld_lH_{lj}=\frac{H_{\bar\imath j}}{\theta_i\theta_j}.
> $$
> By ⟨2⟩1 $H_{\bar\imath j}=C_{ij}$.
>
> **⟨2⟩4.** $(C\Theta)^3=C^2$.
>
> **Proof.** Multiply ⟨2⟩3 on the right by $\Theta H\Theta$. This gives $(H\Theta)^3=\Theta^{-1}CH\Theta=1$. $\Pi$ commutes with $\Theta$ since $\theta_{\bar\imath}=\theta_i$, and with $H$ by ⟨2⟩1. As $C\Theta=\Pi H\Theta$, its cube is $\Pi^3=\Pi=C^2$.
>
> **⟨2⟩5.** $(\overline C\,\Theta^{-1})^3=\overline C^{\,2}$, and the opposite quarter turn has the matrix $\overline C=C^{-1}$.
>
> **Proof.** Take complex conjugates in ⟨2⟩4. For the second claim, the two changes of cycles undo one another, and the readings of all torus diagrams span $\mathbb C^{\operatorname{Irr}Z(\mathcal C)}$ by A52.1 ⟨1⟩3.
>
> **⟨2⟩QED.** Conjugating $(C\Theta)^3=C^2$ by $C$ gives $(\Theta C)^3=C^{-1}(C\Theta)^3C=C^2$. In the same way ⟨2⟩5 gives the statement for $C^{-1}$.

**⟨1⟩2.** Put $Z=Z(n,m)$, $Z'=Z(m,n)$, $M=\Theta^\varsigma C$, $a=(\Theta^\varsigma-1)Z$ and $b=(\Theta^\varsigma-1)Z'$. Then
$$
 Z-Z'=b+Ma+M^2b .                                                                                                   \tag{2}
$$

**Proof.** (Turn) for the pairs $(m,n)$ and $(n,m)$ gives $CZ=Z'$ and $CZ'=Z$. So $MZ=\Theta^\varsigma Z'=Z'+b$ and $MZ'=\Theta^\varsigma Z=Z+a$. Then $M^2Z=Z+a+Mb$ and $M^3Z=Z'+b+Ma+M^2b$. By ⟨1⟩1 $M^3Z=C^2Z=CZ'=Z$.

**⟨1⟩3.** $\lVert Z-Z'\rVert\le\frac32(\lVert a\rVert+\lVert b\rVert)$.

**Proof.** $M$ is unitary by L90.1. So (2) gives $\lVert Z-Z'\rVert\le\lVert a\rVert+2\lVert b\rVert$. The hypotheses are symmetric in $n,m$, which gives $2\lVert a\rVert+\lVert b\rVert$. Average the two.

**⟨1⟩QED.** The entries of $Z$ and $Z'$ are real, so $\lVert(\Theta^{-1}-1)Z\rVert=\lVert(\Theta-1)Z\rVert$. This and ⟨1⟩3 give the first inequality of (1). For the second, $\lvert\theta_p-1\rvert\le2$, with $0$ unless $p$ is twisted.

**On the citation.** The relation $(\Theta C)^3=C^2$ with the unscaled twist is the usual one for the centre, where the Gauss sum is $\mathcal D$ and $C$ is normalised by $\mathcal D$. It is derived here from balancing, because in Ng–Schauenburg (1.6), p. 7, the formula and the picture differ by a dual on one loop, and this changes the relation. With $H$ in place of $C$ one gets $(\Theta H)^3=1$, which differs from $H^2=\Pi$ if some $\bar\imath\ne i$.

**What it does not say.** Isotropic traces, $Z(n,m)=Z(m,n)$, give no information. A constant record $v=Cv$ is isotropic.

## 3. An energy bound at two finite sizes

**Output TW1.2.** *Let $n,m,m_0,n_0\in\mathcal N$ with $m_0<m$ and $n_0<n$, let $0<\delta\le1$ and*
$$
 \lvert Z_1(n,m)-Z_1(m,n)\rvert\ge\delta\max\{Z_1(n,m),Z_1(m,n)\}.                                                     \tag{3}
$$
*Then there is a twisted $p$ with*
$$
 \ell_p(n)\le\frac n{m-m_0}\log\frac{6\mathcal D^2q_n(m_0)}\delta\qquad\text{or}\qquad
 \ell_p(m)\le\frac m{n-n_0}\log\frac{6\mathcal D^2q_m(n_0)}\delta .                                                    \tag{4}
$$

**⟨1⟩1.** $\lVert Z^{\rm tw}(n,m)\rVert\ge\frac\delta6\lambda_n^m$ or $\lVert Z^{\rm tw}(m,n)\rVert\ge\frac\delta6\lambda_m^n$.

**Proof.** By (1) and (3) one of the two norms is at least $\frac\delta6\max\{Z_1(n,m),Z_1(m,n)\}$. By VR0(ii) $Z_1(n,m)\ge\lambda_n^m$ and $Z_1(m,n)\ge\lambda_m^n$.

**⟨1⟩2.** With $t_n=\max\{\lVert T_{p,n}\rVert:\theta_p\ne1\}$, $\lVert Z^{\rm tw}(n,m)\rVert\le\mathcal D^2q_n(m_0)\,\lambda_n^{m_0}\,t_n^{m-m_0}$.

**Proof.** The Euclidean norm is at most the sum of the entries. $Z_p(n,m)\le\lVert T_{p,n}\rVert^{m-m_0}Z_p(n,m_0)$ since the eigenvalues are nonnegative. $Z_p(n,m_0)\le d_pZ_1(n,m_0)$ by VR0(i), which needs $m_0\in\mathcal N$. Finally $\sum_pd_p\le\sum_pd_p^2=\mathcal D^2$.

**⟨1⟩QED.** In the first case of ⟨1⟩1, ⟨1⟩2 gives $(\lambda_n/t_n)^{m-m_0}\le6\mathcal D^2q_n(m_0)/\delta$, in particular $t_n>0$. Take logarithms and a $p$ that attains $t_n$. In the second case exchange the roles of $(n,m,m_0)$ and $(m,n,n_0)$.

**Output TW1.3.** *If $n,m\in\mathcal N$ and $Q_n(m)\le\frac32$, then (3) holds with $\delta=\frac14$.*

**⟨1⟩1.** $Z_1(m,n)\le\frac34Z_1(n,m)$.

**Proof.** By VR0(i), (ii), $\mathcal DZ_1(m,n)=J(n,m)=Q_n(m)\lambda_n^m\le\frac32\lambda_n^m\le\frac32Z_1(n,m)$. Use $\mathcal D\ge2$.

**⟨1⟩QED.** Subtract ⟨1⟩1 from $Z_1(n,m)$, which is the larger of the two.

**Output TW1.4 (explicit constants along one orbit).** *Let $n/2\in\mathcal N$, $2\mathcal N\subset\mathcal N$, $K=2^J$ with $J\ge2$. Assume $Q_n(Kn)\le\frac32$ and $\varepsilon_{2^jn}\le E$ for $0\le j\le J$, where $1+\varepsilon_s=Z_1(s/2,s)\lambda_s^{-s/2}$ as in PR151. Then there is a twisted $p$ with*
$$
 \ell_p(n)\le\frac{\log\big(24\mathcal D^2(1+E)\big)}{K-2}\qquad\text{or}\qquad
 \ell_p(Kn)\le2K\log\big(24\mathcal D^3(1+E)^{1+4K/3}\big).                                                            \tag{5}
$$

**⟨1⟩1.** Let $t=n/2$, $s=2^it$ with $0\le i\le J$, and $\Lambda=\log\lambda$. Then $q_s(2s)\le1+E$ and $0\le2s\Lambda_s-s\Lambda_{2s}\le\log(1+E)$.

**Proof.** $1+\varepsilon_{2s}=q_s(2s)\exp(2s\Lambda_s-s\Lambda_{2s})$, and both factors are at least $1$ by VR0(ii), (iii). Here $2s=2^in$ is one of the sizes in the hypothesis.

**⟨1⟩2.** With $N=Kn$, $q_N(t)\le\mathcal D(1+E)^{1+4K/3}$.

> **⟨2⟩1.** $q_N(t)\le\mathcal D\,q_t(N)\exp(N\Lambda_t-t\Lambda_N)$ and $q_t(N)\le1+E$.
>
> **Proof.** $Z_1(N,t)\le J(N,t)=\mathcal DZ_1(t,N)$ by VR0(i). For the second, $q_t$ is nonincreasing and $N\ge2t$, so $q_t(N)\le q_t(2t)\le1+E$ by ⟨1⟩1.
>
> **⟨2⟩2.** $N\Lambda_t-t\Lambda_N\le\frac{4K}3\log(1+E)$.
>
> **Proof.** $N=2^{J+1}t$. By ⟨1⟩1
> $$
> \frac{\Lambda_t}t-\frac{\Lambda_N}N=\sum_{i=0}^J\frac{2s_i\Lambda_{s_i}-s_i\Lambda_{2s_i}}{2s_i^2}\le\log(1+E)\sum_{i\ge0}\frac1{2\cdot4^it^2}=\frac{2\log(1+E)}{3t^2},\qquad s_i=2^it .
> $$
> Multiply by $tN$ and use $N/t=2K$.
>
> **⟨2⟩QED.** Multiply the two bounds.

**⟨1⟩QED.** By TW1.3, (3) holds at $(n,Kn)$ with $\delta=\frac14$. Apply TW1.2 with $m=Kn$, $m_0=2n$ and $n_0=n/2$. Here $m_0<m$ as $K\ge4$. The first bound uses $q_n(2n)\le1+E$ and $\frac n{Kn-2n}=\frac1{K-2}$. The second uses ⟨1⟩2 and $\frac{Kn}{n-n/2}=2K$.

**Scope of TW1.4.** It is an implication. No rule is shown to satisfy $Q_n(Kn)\le\frac32$ at arbitrarily large sizes with one $E$, for any $\mathcal C$. The second constant grows like $K^2\log(1+E)$. For a whole orbit that passes the joint test with bounded heat, [VR5](../vacuum-return/limits.md) already gives every charge in every limit, without a rate. What TW1.4 adds is a nontrivial twist and explicit constants from finitely many sizes.
