# When is a cyclic path Hamiltonian scalar at one size?

*14 December 2026. [Independent review and scope](reviews/finite-density.md).*

**Question.** Fix a generating site $Y\ni1$ and a self-adjoint density $h\in\mathrm{End}(Y^{\otimes k})$. From which size $N$ does scalar $A_N=\sum_jh_j$ force $h$ to be a constant plus a lattice divergence?

**Answer in brief (K14).** From $N\ge2b+4k-3$, where $Y^{\otimes b}$ contains every simple. Two central markers make the cyclic trace exactly the spherical trace on a chain, so no variance and no Perron–Frobenius decay enter. This gives the scalar criterion of K13 at explicit sizes and for every length $k$. The count of couplings becomes $\dim\mathrm{End}(Y^{\otimes k})_{\rm sa}-\dim\mathrm{End}(Y^{\otimes k-1})_{\rm sa}$. For half-$E_8$ with $Y=1\oplus x$, $b=3$, $k=2$ this is $12$ from $N=11$. For $X=1\oplus x\oplus y\oplus t$, $b=1$, it is $325$ from $N=7$.

## 1. Inputs

Notation is that of [densities.md §1, §3](densities.md). For $T\in\mathrm{End}(Y^{\otimes m})$ and an arc $J$ of $m$ sites, $T_J$ is the block of [virasoro.md §5](virasoro.md). Let $E_L,E_R$ be the normalised partial traces over the first and last cell, equal to $\tau$ when $m=1$.

- **(F1)** $T\mapsto T_J$ is a unital $*$-homomorphism, and $S_{J'}=(1\otimes S\otimes1)_J$ for $J'\subset J$, since $\Phi$ iterates. Products on overlapping arcs are blocks on the union when the latter is a proper arc.
- **(F2)** For disjoint arcs in cyclic order with gaps $g_i$, $\mathrm{Tr}\prod T^{(i)}_{J_i}=\mathrm{tr}\big(M(T^{(1)})M^{g_1}\cdots M(T^{(r)})M^{g_r}\big)$ (proof of densities.md Lemma 3).
- **(F3)** $M(T)d=\mathrm{Tr}_{\mathcal C}(T)d$ and $d^{\mathsf T}M(T)=\mathrm{Tr}_{\mathcal C}(T)d^{\mathsf T}$ (densities.md Lemma 2).
- **(F4)** $\mathrm{Tr}_{\mathcal C}(S\otimes S')=\mathrm{Tr}_{\mathcal C}(S)\mathrm{Tr}_{\mathcal C}(S')$, $\tau$ is faithful, $E_R(S(x\otimes1))=E_R(S)x$, $E_R(1\otimes S)=1\otimes E_R(S)$ and $E_L(S\otimes1)=E_L(S)\otimes1$, $E_L(1\otimes S)=S$, with the mirror identities.

## 2. The marker

Let $m_z=[Y^{\otimes b}:z]\ge1$ and $D=\sum_z\frac{d_z}{m_z}p_z\ge0$, with $p_z$ the central projection onto the $z$-isotypic part. Repeated multiplicities enter only through $\mathrm{Tr}(D_z)=d_z$.

**Lemma 1.** $M(D)=dd^{\mathsf T}$ exactly.

*Proof.* $M(D)_{ac}=\sum_zd_zN_{az}^c=\sum_zd_z\dim\mathrm{Hom}(\bar a\otimes c,z)=d_ad_c$. Every $z$ occurs here because $b$ was chosen so. $\square$

**Lemma 2.** If $D$ sits on an arc of $b$ cells and $Z\in\mathrm{End}(Y^{\otimes N-b})$ on the complementary arc, then $\mathrm{Tr}_{\mathcal H_N}(DZ)=(d^{\mathsf T}d)\,\mathrm{Tr}_{\mathcal C}(Z)$.

*Proof.* By (F2), (F3) and Lemma 1 the trace is $d^{\mathsf T}M(Z)d$. $\square$

Place markers $D_1,D_2$ on disjoint arcs and put $\varphi(X)=\mathrm{Tr}(D_1D_2X)/\mathrm{Tr}(D_1D_2)$. If $X$ lives on the chain complementary to $D_2$, Lemma 2 applied to $D_2$ gives
$$\varphi(X)=\mathrm{Tr}_{\mathcal C}(D_1X)/\mathrm{Tr}_{\mathcal C}(D_1).\tag{1}$$
The same holds with $1\leftrightarrow2$. Both traces in (1) include identity padding on the whole complementary arc of $N-b$ cells. Thus on disjoint blocks away from both markers, (F4) gives $\varphi(\prod_iB_i)=\prod_i\tau(B_i)$. If a block overlaps $D_1$, merge it with that marker before factoring off the other blocks.

## 3. Statement

**K14.** Let $Y$ be generating with vacancy, $b\ge1$ with every simple in $Y^{\otimes b}$, $k\ge1$ and $N\ge2b+4k-3$. For self-adjoint $h\in\mathrm{End}(Y^{\otimes k})$ the Hamiltonian $A_N=\sum_{j\in\mathbb Z/N}h_j$ is scalar iff $h=c\mathbf1+a\otimes1-1\otimes a$ with $c\in\mathbb R$ and $a\in\mathrm{End}(Y^{\otimes k-1})_{\rm sa}$. The map $a\mapsto a\otimes1-1\otimes a$ has kernel the scalars. So the number of couplings is $\sum_z(n_z^{(k)})^2-\sum_z(n_z^{(k-1)})^2$ with $n^{(m)}_z=[Y^{\otimes m}:z]$.

## 4. Proof

**Sufficiency.** $\sum_j(a_j-a_{j+1})=0$ on the cycle.

**Injectivity.** Let $a\in\mathrm{End}(Y^{\otimes m})$ with $a\otimes1=1\otimes a$. Applying $E_L$ gives $a=E_L(a)\otimes1=:a'\otimes1$. Cancelling a trailing identity gives $a'\otimes1=1\otimes a'$ for $a'\in\mathrm{End}(Y^{\otimes m-1})$. Induction ends at $\mathrm{End}(1)=\mathbb C$, so $a$ is scalar. Moreover $\tau(a\otimes1-1\otimes a)=0$, so constants and divergences are independent.

**Shapes.** Put $C_m=\ker E_L\cap\ker E_R$, with $C_1=\ker\tau$. Since $\iota_RE_R$ and $\iota_LE_L$ are $\tau$-orthogonal projections onto $V_R=\mathrm{End}(Y^{\otimes m-1})\otimes1$ and $V_L=1\otimes\mathrm{End}(Y^{\otimes m-1})$, we have $C_m=(V_R+V_L)^\perp$. Hence any self-adjoint $h$ equals $g_m+u\otimes1+1\otimes v$ with $g_m\in C_m$ and $u,v$ self-adjoint, and $1\otimes v=v\otimes1-(v\otimes1-1\otimes v)$. Recursing on $u+v$, and embedding each divergence with identities on the right, gives
$$h=c\mathbf1+\sum_{s=1}^kg_s\otimes\mathbf1^{k-s}+a\otimes1-1\otimes a,\qquad g_s\in C_s\ \text{self-adjoint}.$$
Only existence is used. There can be several choices of $u,v$ in the intermediate steps. Divergences vanish in $A_N$, so $A_N=Nc+\sum_{s,j}(g_s)_j$.

**Necessity.** Let $A_N=\lambda$. Fix $s$. Lay out the cycle as $D_1$ ($b$ cells), buffer, $I$ ($s$ cells), buffer, $D_2$, buffer, each buffer of at least $k-1$ identity cells. This needs $2b+s+3(k-1)\le N$. Put $T=(g_s)_I$. A term $(g_{s'})_J$ with $|J|\le k$ meets at most one of $D_1,I,D_2$, since otherwise $J$ holds a whole buffer and a cell on each side, which is $k+1$ cells. Compare $\varphi(T\cdot\lambda)=\lambda\varphi(T)$ with the sum over $(s',J)$.

- *$J$ meets $I$ only.* Both markers are untouched. As $|I|+|J|\le2k<N$, $I\cup J$ is an arc and $T(g_{s'})_J=B_{I\cup J}$. By (1), $\varphi(T(g_{s'})_J)=\tau(B)$. If $J=I$ then $s'=s$ and $\varphi(T(g_s)_I)=\tau(g_s^2)$. Otherwise an end of $I\cup J$ is covered by one arc only, which contains at least two cells. Say the right end belongs to $J$, so $(g_{s'})_J$ has only identity padding on its left with $E_R(g_{s'})=0$. By (F4), $E_R(B)=0$, whence $\tau(B)=\tau(E_RB)=0$. The cases of a left end or an end in $I$ are identical.
- *$J$ meets no block or one marker.* Some marker, say $D_2$, is untouched. By (1) on the chain complementary to $D_2$, the blocks $T$ and $D_1(g_{s'})_J$ are disjoint, so (F4) gives a factor $\mathrm{Tr}_{\mathcal C}(T)=0$, because $\tau(g_s)=0$.

Also $\varphi(T)=0$. Hence $\tau(g_s^2)=0$, so $g_s=0$ for every $s$. $\square$

## 5. Examples

For half-$E_8$ with $Y=1\oplus x$ the powers $Y^{\otimes2}=2+3x+y$ and $Y^{\otimes3}=5+9x+6y+t$ give $b=3$, so $N\ge11$ and the count is $14-2=12$. Here $D$ is $1/5$ on the vacuum block of $Y^{\otimes3}$. For $X$ the count is $329-4=325$ from $N\ge7$ (H11).

## 6. Scope and diagnostics

- **Scope.** Exact linear statement on the full cyclic space $\mathcal H_N$ at the stated sizes. Nothing on spectra, states other than scalar tests, criticality or limits. Gauge and velocity are not quotiented. Positivity of $D$ is not used, though it makes $\varphi$ a positive functional.
- The sizes are sufficient. Smaller rings can have the same count. The proof uses all three buffers, since a term hitting both markers would leave no intact one to apply Lemma 2.
