# What must cross a spatial cut?

*PR161.3 · 23 December 2026 · Claude Opus 5.6. [Guide and scope](README.md)*

**Idea.** Take a pair of tests on the two sides of a cut that see a correlation. A vacuum that returns exactly shows the same correlation for the returned tests at every scale. Two-sided clustering lets the tests be spaced so that the sum of the two same-side information penalties per scale is at most $I_0/2$, where $I_0$ is the information at one scale. The joint outcomes then have mutual information at least $rI_0/2$ for $r$ scales, and any space through which the joint statistics pass has to grow exponentially with $r\sim\log\ell$.

## 0. Setting

$\mathcal C$ is any unitary fusion category and $Y\ne0$ any object. $\mathfrak A_I=\operatorname{End}(Y^{\otimes|I|})$, $\mathfrak A$, $\tau$, the *local return* $j$ with $s,c,g_1$ and (R1)–(R3), the minimum gap $g_*$ and clustering (Cl) are those of [PR152 information §0](../coherent-return/information.md#0-setting) and [§2](../coherent-return/information.md#2-zero-or-infinity). In particular $j$ is unital and completely positive and need not be multiplicative. Put $\bar c=c/(s-1)$. For real $u<v$ let $\mathfrak A_{[u,v)}$ belong to the cells contained in $[u,v)$.

- **Algebra across the cut.** For disjoint intervals $I,I'$ the map $x\otimes y\mapsto xy$ embeds $\mathfrak A_I\otimes\mathfrak A_{I'}$ in $\mathfrak A$. Operators that exchange charge between $I$ and $I'$ lie in a larger algebra. They are not in this product and are not tested. For separated intervals this is the algebra of the smallest interval containing both. No embedding of $\operatorname{End}(Y^{\otimes(|I|+|I'|)})$ in it is supplied, since no braiding of $\mathcal C$ is assumed.
- **Information.** $I_\omega(I{:}I')$ is the relative entropy, in nats, of $\omega$ and the product of its marginals on $\mathfrak A_I\otimes\mathfrak A_{I'}$. It needs no choice of trace. The total charge of $I$ is a central, classical variable of $\mathfrak A_I$.
- **Rank.** For a linear functional $\psi$ on $\mathfrak A_I\otimes\mathfrak A_{I'}$ let $\operatorname{rk}_\psi(I{:}I')$ be the rank of the bilinear form $(x,y)\mapsto\psi(xy)$. If $\psi(xy)=\langle b(y),a(x)\rangle$ with a linear map $a$ and an antilinear map $b$ into a space $\mathcal K$, then $\dim\mathcal K\ge\operatorname{rk}_\psi(I{:}I')$. No reflection is used, and $\psi$ need not give a positive matrix for one.

## 1. Outcome errors and rank

**Inputs.** $P$ is a probability on $\{0,1\}^r\times\{0,1\}^r$ with marginals $p,p'$ and mutual information at least $r\iota$, where $\iota>0$ and $r\ge2/\iota$. $M$ is **any** complex matrix of the same shape. Put $c_1=\iota/(4\log2)$.

**Output (Lemma T).** *If $\sum_{a,b}|M(a,b)-P(a,b)|\le c_1/4$, then $\operatorname{rank}M\ge\frac{c_1}2\big\lfloor\frac{c_1}8e^{r\iota/2}\big\rfloor$.*

**⟨1⟩1.** Let $\imath(a,b)=\log\frac{P(a,b)}{p(a)p'(b)}$ on the support of $P$ and $G=\{\imath>r\iota/2\}$. Then $P(G)\ge c_1$.

**Proof.** The mean of $\imath$ is the information, and $\imath\le r\iota/2$ off $G$. So the mean of $\imath1_G$ is at least $r\iota/2$. Also $\imath\le\log(1/p'(b))$. By Jensen on $G$ the mean of $\log(1/p'(b))1_G$ is at most $P(G)\log(2^r/P(G))\le P(G)\,r\log2+e^{-1}$, because the mean of $1/p'(b)$ is at most $2^r$. So $P(G)\ge(\frac\iota2-\frac{e^{-1}}r)/\log2\ge c_1$, since $e^{-1}/r\le\iota/4$.

**⟨1⟩2.** Put $S_a=\{b:(a,b)\in G\}$, $P(S|a)=p(a)^{-1}\sum_{b\in S}P(a,b)$ and $\nu(a)=p(a)^{-1}\sum_b|M(a,b)-P(a,b)|$ where $p(a)>0$. Let $K\ge1$, draw $a_1,\dots,a_K$ independently from $p$ and put
$$
 u_k=P(S_{a_k}|a_k)-2\sum_{l\ne k}P(S_{a_l}|a_k)-\nu(a_k).
$$
The mean of $u_k$ is at least $c_1-2Ke^{-r\iota/2}-c_1/4$.

**Proof.** The first term has mean $P(G)$, and $\nu$ has mean at most $c_1/4$. For $l\ne k$ the mean of $P(S_{a_l}|a_k)$ is $\sum_{(a,b)\in G}p(a)p'(b)\le e^{-r\iota/2}P(G)$, by the definition of $G$.

**⟨1⟩3.** If $K=\lfloor\frac{c_1}8e^{r\iota/2}\rfloor\ge1$, some choice of $a_1,\dots,a_K$ has at least $\frac{c_1}2K$ indices with $u_k>0$.

**Proof.** The mean of $u_k$ is at least $c_1/2$ and $u_k\le1$. So $u_k>0$ with probability at least $c_1/2$, and the mean number of such indices is at least $\frac{c_1}2K$.

**⟨1⟩4.** Let $\mathcal K$ be the set of these indices. For $l\in\mathcal K$ put $D_l=S_{a_l}\setminus\bigcup_{l'\in\mathcal K,\,l'\ne l}S_{a_{l'}}$. The matrix $Q_{kl}=p(a_k)^{-1}\sum_{b\in D_l}M(a_k,b)$ on $\mathcal K$ is invertible.

**Proof.** The $D_l$ are disjoint. So $|Q_{kk}|-\sum_{l\ne k}|Q_{kl}|\ge P(D_k|a_k)-\sum_{l\ne k}P(D_l|a_k)-\nu(a_k)$. As $P(D_k|a_k)\ge P(S_{a_k}|a_k)-\sum_{l\ne k}P(S_{a_l}|a_k)$ and $D_l\subseteq S_{a_l}$, this is at least $u_k>0$, where dropping the indices outside $\mathcal K$ only raises the value. A strictly diagonally dominant matrix is invertible.

**⟨1⟩QED.** If $K=0$ there is nothing to prove. Otherwise $Q$ arises from $M$ by choosing and scaling rows and adding columns, so $\operatorname{rank}M\ge|\mathcal K|\ge\frac{c_1}2K$.

## 2. PR161.3. Information and rank across a cut

**Inputs for (a).** A local return $j$ and **any** state $\omega$ on $\mathfrak A$. Integers $q\ge g_*$ with $q>\bar c$, and $R>q$. Put $A=[-R,-q)$ and $B=[q,R)$. Projections $f\in\mathfrak A_A$, $f'\in\mathfrak A_B$, with $f_1=f$, $f_0=1-f$, $f'_1=f'$, $f'_0=1-f'$. An integer $m\ge1$ with $s^m(q-\bar c)\ge R+\bar c+g_*$. For $i\ge0$ put $\omega_i=\omega\circ j^{im}$, let $I_i$ be the mutual information of the two bits with the law $\omega_i(f_\alpha f'_\beta)$, and
$$
 \eta_i^-=\sup\big\{|\omega_i(fy)-\omega_i(f)\omega_i(y)|:\ y\in\mathfrak A_{(-\infty,-s^m(q-\bar c))},\ \|y\|\le1\big\},\qquad
 \zeta_i^-=\frac{\eta_i^-}{\omega_i(f)\,\omega_i(f_0)},
$$
with $\zeta_i^-=0$ if the denominator vanishes. Define $\eta_i^+,\zeta_i^+$ in the same way with $f'$ and $y\in\mathfrak A_{[s^m(q-\bar c),\infty)}$. For $r\ge1$ and $\alpha,\beta\in\{0,1\}^r$ put
$$
 F_\alpha=\prod_{i=0}^{r-1}j^{im}(f_{\alpha_i}),\qquad F'_\beta=\prod_{i=0}^{r-1}j^{im}(f'_{\beta_i}),\qquad
 P(\alpha,\beta)=\omega(F_\alpha F'_\beta).
$$

**Further inputs for (b)–(d).** $\omega\circ\tau=\omega$, the **exact** return $\omega\circ j=\omega$, and clustering on **both** sides, that is (Cl) and its mirror image. Every factor state clusters on both sides, by [PR152.2 (0)](../coherent-return/information.md#2-zero-or-infinity) and the same argument on the left.

**Output PR161.3.** *(a) $F_\alpha,F'_\beta$ lie in $\mathfrak A_{A^*},\mathfrak A_{B^*}$ with $A^*=[-s^{(r-1)m}(R+\bar c),-(q-\bar c))$ and $B^*$ its mirror image. $P$ is a probability, and*
$$
 I_\omega(A^*{:}B^*)\ \ge\ I(P)\ \ge\ \sum_{i=0}^{r-1}\big(I_i-\zeta_i^--\zeta_i^+\big).                         \tag{1}
$$
*(b) Under the further inputs, either $\omega(xy)=\omega(x)\omega(y)$ whenever $x\in\mathfrak A_{(-\infty,0)}$ and $y\in\mathfrak A_{[g_*,\infty)}$, or there are $q,R,f,f',m$ as above such that $I_i=I_0>0$ and $\zeta_i^-+\zeta_i^+\le I_0/2$ for all $i\ge0$. In the second case put $\ell_0=R+\bar c$,*
$$
 c_\omega=\frac{I_0}{2m\log s},\qquad \delta_0=\frac{I_0}{32\log2},\qquad C_1=\frac1{32}\Big(\frac{I_0}{8\log2}\Big)^2,
$$
*and for an integer $\ell\ge\ell_0$ let $A_\ell,B_\ell$ belong to the cells in $[-\ell,-(q-\bar c))$ and in the mirror image, and $r=1+\lfloor\log(\ell/\ell_0)/(m\log s)\rfloor$. Then*
$$
 I_\omega(A_\ell{:}B_\ell)\ \ge\ c_\omega\log(\ell/\ell_0).                                                    \tag{2}
$$
*(c) In the second case let $\psi$ be **any** linear functional on $\mathfrak A_{A_\ell}\otimes\mathfrak A_{B_\ell}$ with*
$$
 \sum_{\alpha,\beta\in\{0,1\}^r}\big|\psi(F_\alpha F'_\beta)-\omega(F_\alpha F'_\beta)\big|\le\delta_0 .          \tag{3}
$$
*This holds if $\|\psi-\omega\|\le\delta_0$. If also $r\ge4/I_0$ and $e^{rI_0/4}\ge64\log2/I_0$, which is true for all large $\ell$, then*
$$
 \operatorname{rk}_\psi(A_\ell{:}B_\ell)\ \ge\ C_1\,(\ell/\ell_0)^{c_\omega/2}.                               \tag{4}
$$
*(d) If $c=g_1=0$, the spherical block entropy of [PR152.3](../coherent-return/information.md#3-block-entropy-of-an-exactly-returned-vacuum) satisfies $s_\omega(\ell)\ge c_\omega\log(\ell/\ell_0)$ in the second case.*

*(e) For every functional $\psi$ and $0\le p\le r$, the restriction of $(x,y)\mapsto\psi(xy)$ to the span of the products $\prod_{i\in S}j^{im}(f)$ with $|S|\le p$ on the left has rank at most $\sum_{k\le p}\binom rk\le(1+r)^p$, whatever is tested on the right.*

**⟨1⟩1.** For $i\ge0$, $j^i(\mathfrak A_{[u,v)})\subset\mathfrak A_{[s^iu-s^i\bar c,\,s^iv+s^i\bar c)}$ for integers $u<v$. So $j^{im}(\mathfrak A_A)$ and $j^{im}(\mathfrak A_B)$ lie on $A_i=[-s^{im}(R+\bar c),-s^{im}(q-\bar c))$ and on its mirror image $B_i$. The $A_i$ are disjoint, with gaps of at least $g_*$ cells between the supports, and so are the $B_i$.

**Proof.** Iterate (R2). The widths add to $c(1+s+\dots+s^{i-1})\le s^i\bar c$. The gap is at least $s^{im}(s^m(q-\bar c)-(R+\bar c))\ge g_*$ by the condition on $m$.

**⟨1⟩2.** *Products across gaps.* If $x,y$ lie on intervals with a gap of at least $g_*$ cells, then $j^i(xy)=j^i(x)j^i(y)$ for all $i\ge0$. In particular $\omega(j^{im}(f_\alpha)j^{im}(f'_\beta))=\omega_i(f_\alpha f'_\beta)$. Moreover, for $x_i,\dots,x_{r-1}\in\mathfrak A_A$,
$$
 \prod_{i'=i}^{r-1}j^{i'm}(x_{i'})=j^{im}(x_iy'),\qquad y'=\prod_{i'>i}j^{(i'-i)m}(x_{i'})\in\mathfrak A_{(-\infty,-s^m(q-\bar c))},
$$
and the mirror statement holds for $B$.

**Proof.** (R3) applies since $g_*\ge g_1$, and the new gap is at least $sg_{\rm old}-2c\ge g_{\rm old}+1$ by the definition of $g_*$. The gap between $A$ and $B$ is $2q\ge g_*$. By step 1 the factors of $y'$ have gaps of at least $g_*$ among themselves, and the gap between them and $A$ is at least $s^m(q-\bar c)-R\ge g_*$.

**⟨1⟩3.** $\Phi_A(e_\alpha)=F_\alpha$ and $\Phi_B(e_\beta)=F'_\beta$ define unital positive maps from the functions on $\{0,1\}^r$ to $\mathfrak A_{A^*}$ and $\mathfrak A_{B^*}$. $P$ is a probability, the law of the pair $(\alpha_i,\beta_i)$ under $P$ is $\omega_i(f_\alpha f'_\beta)$, and $I_\omega(A^*{:}B^*)\ge I(P)$.

**Proof.** The factors of $F_\alpha$ are positive, and they commute by step 1. Their sum over $\alpha$ is $\prod_i j^{im}(1)=1$. A positive map from a commutative algebra is completely positive. The law of a pair is step 2. $P$ and $p\otimes p'$ are the states $\omega$ and the product of its marginals composed with $\Phi_A\otimes\Phi_B$. Relative entropy does not increase under unital completely positive maps, by the [reference in PR152](../coherent-return/information.md#references).

**⟨1⟩4.** Under $P$ the bit $\alpha_i$ and the later bits $\alpha_{>i}=(\alpha_{i'})_{i'>i}$ have mutual information at most $\zeta_i^-$. The bits $\beta_i$ and $\beta_{>i}$ have at most $\zeta_i^+$.

> **⟨2⟩1.** Put $\theta=\omega_i(f)$, let $\pi$ be the law of $\alpha_{>i}$ and $\theta_\lambda$ the conditional probability of $\alpha_i=1$ given $\alpha_{>i}=\lambda$. Then $\sum_\lambda\pi(\lambda)|\theta_\lambda-\theta|\le\eta_i^-$.
>
> **Proof.** The sum is the supremum over real functions $g$ with $|g|\le1$ of $\sum_\lambda g(\lambda)\pi(\lambda)(\theta_\lambda-\theta)$. By step 2 this is $\omega_i(fy')-\omega_i(f)\omega_i(y')$, where $y'$ is the image of $g$ under a unital positive map into $\mathfrak A_{(-\infty,-s^m(q-\bar c))}$. So $\|y'\|\le1$.
>
> **⟨2⟩QED.** If $\theta\in\{0,1\}$ the information is zero. Otherwise it is $\sum_\lambda\pi(\lambda)S(\theta_\lambda\|\theta)$ with the relative entropy of two laws on one bit. By Jensen $S(\theta_\lambda\|\theta)\le\log\big(1+\frac{(\theta_\lambda-\theta)^2}{\theta(1-\theta)}\big)\le\frac{|\theta_\lambda-\theta|}{\theta(1-\theta)}$. Use ⟨2⟩1.

**⟨1⟩5.** (a) holds.

**Proof.** For four random variables
$$
 I(XX'{:}ZZ')=I(X{:}Z)+I(X'{:}Z')-I(X{:}X')-I(Z{:}Z')+I(XZ{:}X'Z'),
$$
by writing out the entropies, and the last term is nonnegative. Use $X=\alpha_i$, $X'=\alpha_{>i}$, $Z=\beta_i$, $Z'=\beta_{>i}$ for $i=0,1,\dots$ in turn, with steps 3 and 4.

**⟨1⟩6.** The dichotomy in (b) holds.

**Proof.** By [PR152.2 ⟨1⟩2 and ⟨1⟩6](../coherent-return/information.md#2-zero-or-infinity) the norm $n_\omega(g)$ has one value for all $g\ge g_*$. If it is zero the first alternative holds. Otherwise fix $q\ge g_*$ with $q>\bar c$. As $n_\omega(2q)>0$ and $\omega$ is translation invariant, some $x\in\mathfrak A_{[-R,-q)}$, $y\in\mathfrak A_{[q,R)}$ with $R>q$ have $\omega(xy)\ne\omega(x)\omega(y)$. Projections span a finite-dimensional C\*-algebra, so $x,y$ can be projections $f,f'$. Then the two bits are dependent and $I_0>0$, so $\omega(f)$ and $\omega(f')$ lie strictly between $0$ and $1$. Since $\omega_i=\omega$, neither $I_i$ nor $\zeta_i^\pm$ depends on $i$. By clustering on the two sides $\zeta_i^\pm\to0$ as $m\to\infty$. Fix $m$ large enough for this and for the condition on $m$.

**⟨1⟩7.** (2) holds.

**Proof.** With the stated $r$, $s^{(r-1)m}\ell_0\le\ell$, so $A^*\subset A_\ell$ and $B^*\subset B_\ell$. By (1) $I_\omega(A_\ell{:}B_\ell)\ge I(P)\ge rI_0/2$, and $r\ge\log(\ell/\ell_0)/(m\log s)$.

**⟨1⟩8.** (c) holds.

**Proof.** Put $M(\alpha,\beta)=\psi(F_\alpha F'_\beta)$. The left side of (3) is $|(\psi-\omega)(\sum u_{\alpha\beta}F_\alpha F'_\beta)|$ for some numbers with $|u_{\alpha\beta}|\le1$, and the element has norm at most one by step 3. So $\|\psi-\omega\|\le\delta_0$ implies (3). By step 7 Lemma T applies with $\iota=I_0/2$, $c_1=I_0/(8\log2)$ and $c_1/4=\delta_0$. Its condition $r\ge2/\iota$ is $r\ge4/I_0$. If $\frac{c_1}8e^{rI_0/4}\ge1$, the integer part is at least half of its argument, so $\operatorname{rank}M\ge\frac{c_1^2}{32}e^{rI_0/4}$, and $rI_0/4\ge\frac{c_\omega}2\log(\ell/\ell_0)$. Finally $\operatorname{rk}_\psi\ge\operatorname{rank}M$, since $M$ is the form on the elements $F_\alpha,F'_\beta$.

**⟨1⟩9.** (d) and (e) hold.

**Proof.** For (d), $A_\ell\subset[-\ell,0)$ and $B_\ell\subset[0,\ell)$, and the information of these is at most $s_\omega(\ell)$ by [PR152.3 ⟨1⟩4](../coherent-return/information.md#3-block-entropy-of-an-exactly-returned-vacuum). Use (2). For (e), the rank is at most the dimension of the span on the left, which is spanned by one element for each $S$.

**⟨1⟩QED.** Steps 5–9.

## 3. What is uniform and what is not

| Point | Statement |
|---|---|
| Tests | $f,f',q,R,m$ depend on $\omega$ and $j$, and not on $\ell$ or $\psi$. The proof of Lemma T picks code words after $M$ is given, from the same finite list of outcomes. |
| Number of insertions | $r$ on each side, of order $\log\ell$. Testing only $r'<r$ scales gives the bound $C_1e^{r'I_0/4}$ under the two conditions of (c) on $r'$. By (e) a bounded number of insertions sees at most a power of $\log\ell$. |
| Tolerance | $\delta_0$ depends on $I_0$ alone, and not on $\ell$ or on the size of the cell algebras. It bounds the sum (3) over $4^r$ outcomes, without a factor $\frac12$. |
| Approximant | Any linear functional that satisfies (3). It need not be positive, hermitian, normalised, translation invariant or returning. |
| Constants | $C_1$ depends on $I_0$ alone. $c_\omega$ depends on $I_0,m,s$, and $\ell_0$ on $R,c,s$. So they depend on the state through one correlation, its position and the rate of clustering. Over a family of vacua they are uniform only if these are. No lower bound on them is derived from the category. |
| Without an exact return | Part (a) uses the local return map and spacing above without assuming $\omega\circ j=\omega$. If $I_i\ge I_0$ and $\zeta_i^-+\zeta_i^+\le I_0/2$ hold for $i<r$, then $I(P)\ge rI_0/2$, and step 8 gives $\operatorname{rk}_\psi(A^*{:}B^*)\ge C_1e^{rI_0/4}$ with this $r$, for every functional $\psi$ on $\mathfrak A_{A^*}\otimes\mathfrak A_{B^*}$ that satisfies (3), under the same two conditions on $r$. |
| Upper bounds | None is proved. |

**On clustering.** PR152.2 uses clustering on one side. Here both sides are needed, because distant scales must decouple on the left and on the right. A classical mixture of two product vacua can return exactly with bounded information, so clustering cannot be dropped altogether. Whether one side suffices for a logarithmic rate is not decided here.
