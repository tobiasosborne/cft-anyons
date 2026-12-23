# Which closed traces bound a local stretch of the network?

*PR166, stretch part (DP9–DP10) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md)*

**Question.** Vary the face by a turn-odd deformation at some places only. Which closed traces bound the first variation at finite size, and in which norm must an identity for it hold in order to serve all other marks?

**Answer.** The uniform stretch dominates every nonuniform one exactly (DP9(i)). The gap between the two for one plane wave bounds the corresponding mode of the inserted operator (DP9(ii)). An identity is useful in the Hilbert–Schmidt norm of a reflected strip, not in a vacuum two-point function (DP10).

**This part is logically separate.** The propagation results DP1–DP8 do not use it. No limit of the inserted operator, no density, no conservation law and no relation to $D$ is claimed.

## 1. DP9. Gaussian domination at finite size

**Input.** $\mathcal C,u,S$ and the $A$ and $B$ faces are those of the [lattice part](lattice.md). $F_\theta\in\operatorname{End}(uu)$ is twice continuously differentiable near $\theta=0$, with $F_\theta>0$, $S(F_\theta)=F_{-\theta}$ and $F_0=F$. Let $n,m\ge4$ be even. On the torus of $n$ cells and time $m$ put $F_{g(z)}$ at the $A$ faces $z=(j,x)\in\mathbb Z/m\times\mathbb Z/n$ and $F$ at the $B$ faces, for real $g$ near $0$. No heat bound is assumed.

**Notation.** With $w_p=d_p/\mathcal D$ let $Z[g]=\sum_pw_p\operatorname{Tr}_p$ of this network in the $t$ reading. $Z^{\hom}(\theta)$ is its value for $g\equiv\theta$, which is positive. For $g$ near $0$ put
$$
 \mathcal V(z,z')=\partial_{g_z}\partial_{g_{z'}}\log Z\big|_{g=0},\qquad
 v(\omega,p)=\operatorname{Re}\sum_{z=(j,x)}\mathcal V(0,z)\,e^{i(\omega j+px)},\qquad \omega\in\tfrac{2\pi}m\mathbb Z,\ p\in\tfrac{2\pi}n\mathbb Z .
$$
$\mathsf K_x$ is $F^{-1/2}\dot F_0F^{-1/2}$ on cell $x$, inserted between the two factors $F^{1/2}$ of an $A$ row, and $\mathsf K_p=\sum_xe^{ipx}\mathsf K_x$. Put $\langle\cdot\rangle=Z[0]^{-1}\sum_pw_p\operatorname{Tr}_p(\cdot\,T_n^m)$, $\tilde{\mathsf K}_p=\mathsf K_p-\langle\mathsf K_p\rangle$ and $\|\cdot\|_{2,w}^2=\sum_pw_p\|\cdot\|_{2,p}^2$. By translation invariance $\langle\mathsf K_p\rangle=0$ if $p\notin2\pi\mathbb Z$.

**Output DP9.** *(i) $|Z[g]|\le\prod_{z}Z^{\hom}(g_z)^{1/nm}$, the product over the $A$ faces. Hence $v(\omega,p)\le v(0,0)$ for all $\omega,p$.*

*(ii) For $1\le j\le m-1$, every $p$ and every $\omega\notin2\pi\mathbb Z$, with $\Sigma_j(\omega)=\sum_{i=1}^j(1-\cos\omega i)$,*
$$
 \frac{\big\|T_n^{(m-j)/2}\,\tilde{\mathsf K}_p\,T_n^{j/2}\big\|_{2,w}^2}{n\,Z[0]}\ \le\
 \frac{v(0,0)-v(\omega,p)}{\min\big(\Sigma_j(\omega),\Sigma_{m-j}(\omega)\big)} .                                 \tag{1}
$$
*(iii) Let $m=n$, $\kappa\in\mathbb Z$, $0<|\kappa|\le\frac n2$, $p=\frac{2\pi\kappa}n$ and $\Delta_n(\kappa)=n^2\big(v(0,0)-v(p,p)\big)$. If $\frac14\le\frac jn\le\frac34$, then*
$$
 \big\|T_n^{(n-j)/2}\,(n\mathsf K_p)\,T_n^{j/2}\big\|_{2,w}^2\le12\,\Delta_n(\kappa)\,Z[0] .
$$

**⟨1⟩1.** The inequality in (i) holds.

**Proof.** In the $t$ reading the amplitude in puncture $p$ is, by cyclicity, $\operatorname{Tr}_pP_1\cdots P_m$ with $P_j=B^{1/2}A_jB^{1/2}\ge0$ and $A_j$ the row of the $F_{g(j,\cdot)}$. Hölder's inequality with $m$ factors, and then for the weights $w_p$, gives $|Z[g]|\le\prod_jZ[g^{(j)}]^{1/m}$ with $g^{(j)}(i,x)=g(j,x)$. By [A60.1 (1)](../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) $Z$ is the trace on the unit puncture of the $x$ reading. There the network of $g^{(j)}$ is a cyclic product of $n$ columns $B'^{1/2}A'_xB'^{1/2}$, where $A'_x$ has all faces equal to $F_{-g(j,x)}>0$ and $B'$ all faces equal to $F$. Hölder's inequality with $n$ factors bounds its trace by $\prod_x\big(Z^{\hom}(g(j,x))\big)^{1/n}$.

**⟨1⟩2.** $v(\omega,p)\le v(0,0)$.

**Proof.** For real $g$ and small $\vartheta$ compare $\log|Z[\vartheta g]|=\operatorname{Re}\log Z[\vartheta g]$ with $\frac1{nm}\sum_z\log Z^{\hom}(\vartheta g_z)$. They agree at $\vartheta=0$ and the first is never larger, so their second derivatives at $0$ are ordered. By translation invariance $(\log Z^{\hom})''(0)=nm\sum_z\mathcal V(0,z)$, which is real and so equals $nm\,v(0,0)$. Hence $\operatorname{Re}\sum_{z,z'}g_zg_{z'}\mathcal V(z,z')\le v(0,0)\sum_zg_z^2$. Add this for $g=\cos(\omega j+px)$ and $g=\sin(\omega j+px)$, and use $\mathcal V(z,z')=\mathcal V(z',z)$, which removes the odd part.

**⟨1⟩3.** For $1\le j\le m-1$ put $\hat c_p(j)=\sum_x\mathcal V\big(0,(j,x)\big)e^{ipx}$. Then
$$
 \hat c_p(j)=\frac1{nZ[0]}\sum_qw_q\operatorname{Tr}_q\big(\tilde{\mathsf K}_p^*\,T_n^{\,j}\,\tilde{\mathsf K}_p\,T_n^{\,m-j}\big)=\sum_{a,b}W_{ab}\lambda_a^{\,j}\lambda_b^{\,m-j},\qquad W_{ab}\ge0 ,
$$
with the eigenvalues $\lambda_a>0$ of $T_n$. So $\hat c_p(j)\ge0$ is the restriction to integers of a convex function on $[0,m]$, and $\hat c_p(m-j)$ is the left side of (1).

**Proof.** For faces in different rows the second derivative of $\log Z$ is the two-point function of $\mathsf K$ minus the product of the means. Average over the position of the first face in its row. $\mathsf K_x$ is Hermitian, so $\mathsf K_p^*=\sum_xe^{-ipx}\mathsf K_x$. Expand in eigenvectors of $T_n$, which is invertible since $F>0$. Each $\lambda_a^j\lambda_b^{m-j}$ is convex in $j$.

**⟨1⟩4.** $v(0,p)-v(\omega,p)=\sum_{j=1}^{m-1}\hat c_p(j)(1-\cos\omega j)$.

**Proof.** The row $j=0$ contributes the same to both terms on the left. For $j\ne0$, $\hat c_p(j)$ is real by ⟨1⟩3, so the real part of $\hat c_p(j)e^{i\omega j}$ is $\hat c_p(j)\cos\omega j$.

**⟨1⟩5.** (ii) holds.

**Proof.** The right side of (1) is symmetric in $j$ and $m-j$, so it suffices to bound $\hat c_p(j)$. A convex function $\hat c$ has $\hat c(i)\ge\hat c(j)$ either for all $i\le j$ or for all $i\ge j$. All terms in ⟨1⟩4 are nonnegative, so the sum is at least $\hat c_p(j)\min(\Sigma_j(\omega),\Sigma_{m-j}(\omega))$. By ⟨1⟩2 $v(0,p)\le v(0,0)$.

**⟨1⟩6.** (iii) holds.

**Proof.** Take $\omega=p$ in (1). For $i\ge\frac n4$, $\Sigma_i(p)=i+\frac12-\frac{\sin((i+\frac12)p)}{2\sin(p/2)}\ge\frac n4+\frac12-\frac1{2|\sin(\pi\kappa/n)|}$. If $2\le|\kappa|\le\frac n2$, then $|\sin(\pi\kappa/n)|\ge\frac4n$ and $\Sigma_i(p)\ge\frac n8$. If $|\kappa|=1$, then $\sin\frac\pi n\ge\frac3{n+3}$, because $n\sin\frac\pi n$ increases with $n$, exceeds $2$ at $n=4$ and equals $3$ at $n=6$. Then $\Sigma_i(p)\ge\frac n4+\frac12-\frac{n+3}6=\frac n{12}$. Use this for $i=j$ and $i=n-j$, and multiply (1) by $n^3Z[0]$.

**⟨1⟩QED.** Steps 1, 2, 5, 6.

**Reading.** The function $e^{ip(j+x)}$ depends on one light coordinate only. So $\Delta_n(\kappa)$ is a closed trace without marks, for a stretch that varies along one light coordinate. Contact terms of the order of the number of faces cancel in ⟨1⟩4.

## 2. DP10. The norm that serves all other marks

**Input.** (L), (Sq) and the normalisation of the [lattice part](lattice.md#2-dp4-diagonal-readings-at-finite-size), $n\in\mathcal N$. $Y_n$ is any finite linear combination of diagrams that agree with the network outside a strip of $l$ rows $\xi=$ const, $l\le n$. Read this strip on the ring of $2n$ strands as the operator $\Upsilon_n$, and put $\varsigma_n=\|\Upsilon_n\|_2$. So $\varsigma_n^2$ is the $\xi$ trace of the doubled strip, with $Y_n$ and its mirror image.

**Output DP10.** *Complete $Y_n$ to the $n\times n$ torus by one or two clusters of lattice marks $b_i$ whose $\xi$-shadows have distance at least $\delta n$ from the strip and from each other. For $n\ge n_0(\delta,\nu)$ the amplitude has modulus at most $C(\delta)\,\varsigma_n\prod_i\|b_i\|$, uniformly in $n$ and the marks.*

**⟨1⟩1.** The amplitude is $\sum_wM_w\operatorname{Tr}_w(B_wR^{m_1}\Upsilon_{n,w}R^{m_2})$ with fixed $M_w$ and with $\|B\|_2\|R\|^{m_1+m_2}\le C(\delta)\prod\|b_i\|$.

**Proof.** This is (2) of DP4 and its ⟨1⟩2. The marks in $B$ need only have free $\xi$-shadows.

**⟨1⟩QED.** Cauchy–Schwarz.

**Reading.** Suppose one wants an identity $Y_n\approx0$ that may be used beside arbitrary marks, for instance a Ward identity for the first variation of the network. By DP10 it suffices that $\varsigma_n\to0$, and this is a closed amplitude on the doubled strip. A bound of the vector $Y\Omega$ in a limit is weaker. If $\Omega$ separates the algebra in question it gives $Y=0$ in the limit, and no rate at finite size. If a mark lies inside the strip, it is part of $Y_n$ and contact terms enter $\varsigma_n$.

**Open.** Whether $\Delta_n(\kappa)$ is bounded in $n$ for a path with bounded square traces is not known. The bound asks for a lower bound on a trace of products of rows $R_\theta$ with $R_\theta^*=R_{-\theta}$, for which Hölder's inequality points the other way.
