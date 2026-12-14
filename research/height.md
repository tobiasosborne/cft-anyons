# Heights on the disk states

*14 December 2026. [Independent review](reviews/height.md). Proof by GPT-6.3 Astra, refereed and written up by Sonnet 5.5. Conditional on H16.*

**Question.** The ground state of the negative uniform chain on even-based $E_8$ walks is a sum of disk vectors. What does it say about one height, or a product of two heights?

**Answer in brief.** The disk vectors have Gram matrix $Z\delta^{L}$, with $L$ the loop count of the Temperley–Lieb Gram form. On every vector of their span one height has the law $d_a^2/Z$. For an adjacency eigenfunction $f$, the ground-state product $f(a_i)f(a_j)$ is a constant times an average of $(\lambda/\delta)^l$, where $l$ counts the loops that separate the two gaps. A loop around an insertion thus weighs $\lambda$ in place of $\delta$. This is Pasquier's loop weight, here as a finite-size identity. It is not a field limit.

## 1. Setting

Let $\Gamma$ be the $E_8$ graph with adjacency $A$ and positive vector $d$ with $Ad=\delta d$, $\delta=2\cos(\pi/30)$. Put $2N$ points on a circle and let gap $j$ lie between points $j$ and $j+1$. The space $K_{\rm even}$ of [parity.md](parity.md) has the orthonormal height basis $e_a$ of closed walks $a=(a_0,\dots,a_{2N-1})$ with $a_0$ even, and $a_j$ sits on gap $j$. Write $P_{j,a}$ for the projector onto $a_j=a$. In the symmetric gauge $\langle a'|U_i|a\rangle=\sqrt{d_{a_i}d_{a'_i}}/d_c$ when $a_{i-1}=a_{i+1}=c$ and the paths agree off $i$, and $U_i$ cups the points $i,i+1$.

For a noncrossing perfect matching $P$ let $\deg R$ be the number of gaps in a disk region $R$. [H16](disk.md) supplies the vectors
$$\xi_P=\sum_a\prod_R d_{a_R}^{\,1-\deg R/2}\,e_a ,$$
summed over walks that are constant on each region $R$, with value $a_R$. The same proof gives the rule $U_i\xi_P=\delta\,\xi_P$ if $P$ joins $i,i+1$, and $U_i\xi_P=\xi_{P'}$ otherwise, with $P'$ the reconnection. Let $D$ be their span and $Q_D$ the orthogonal projection onto it. [H14](parity.md) establishes that $S=-\sum_iU_i$ has a simple lowest eigenvalue on $K_{\rm even}$ with a strictly positive eigenvector $\Omega_0$.

## 2. Result

**H17.** Let $L(P,Q)$ be the number of loops of $P\cup Q$ and $Z=\sum_{a\ \rm even}d_a^2$.

1. $\langle\xi_P,\xi_Q\rangle=Z\,\delta^{L(P,Q)}$, and $Z=\sum_{a\ \rm odd}d_a^2$.
2. $Q_DP_{j,a}Q_D=(d_a^2/Z)\,Q_D$ for every $j$ and every $a$ of the parity of $j$. The same holds on any subspace of $D$, in particular on $\mathrm{TL}\cdot\Omega$.
3. Let $r\ge0$ be a nonzero Perron–Frobenius eigenvector of the matrix of $\sum_iU_i$ on matchings. Then $\Omega=\sum_Pr_P\xi_P$ is a ground vector of $S$.
4. Let $Av=\lambda v$ with $v$ real and $f=v/d$. For gaps $i,j$ let $l(P,Q)$ be the number of loops of $P\cup Q$ that separate them and $c$ the set of vertices of the parity of $i$. Then
$$\frac{\langle\Omega,f(a_i)f(a_j)\Omega\rangle}{\langle\Omega,\Omega\rangle}=\frac{\sum_{a\in c}v_a^2}{Z}\cdot\frac{\sum_{P,Q}r_Pr_Q\,\delta^{L}(\lambda/\delta)^{l}}{\sum_{P,Q}r_Pr_Q\,\delta^{L}} ,$$
with $0^0=1$. If $\lambda\ne\pm\delta$ then $\langle\Omega,f(a_j)\Omega\rangle=0$, so the left side is the connected correlation.

## 3. Proof

**Step 1 (gluing).** Draw $P$ in the upper hemisphere and $Q$ in the lower one. Each point lies on one chord of each, so the chords form $L$ disjoint simple loops. Their complement has $L+1$ components $\rho$. Let $\tau$ have these as vertices and one edge for each loop, so $\tau$ is a tree. A component $\rho$ is a union of $k_\rho$ disk regions glued along $g_\rho$ open gaps.

A product $\xi_P(a)\xi_Q(a)$ is nonzero exactly when $a$ is constant on each region of $P$ and of $Q$, hence on each $\rho$, and consecutive heights are adjacent. Gaps $j-1$ and $j$ lie on opposite sides of the loop through point $j$. So the nonzero terms correspond to the maps $\varphi\colon\tau\to\Gamma$ that send edges to edges, with $\varphi(\rho_0)$ even for the component $\rho_0$ of gap $0$.

**Step 2 (the weight).** A gap lies in one region of $P$ and one of $Q$, so the regions in $\rho$ have total degree $2g_\rho$, and $\rho$ contributes $d_{\varphi(\rho)}^{\,k_\rho-g_\rho}$. Now $\rho$ is a sphere with $\deg_\tau\rho$ holes. Additivity of compactly supported Euler characteristic on $k_\rho$ open discs and $g_\rho$ open arcs gives $k_\rho-g_\rho$, which therefore equals $2-\deg_\tau\rho$. Hence
$$\xi_P(a)\xi_Q(a)=\prod_\rho d_{\varphi(\rho)}^{\,2-\deg\rho}.$$
Root $\tau$ at any $\rho_*$. Each non-root vertex has one more incident edge than it has children, so the product equals
$$d_{\varphi(\rho_*)}^2\prod_{p\to c}\frac{d_{\varphi(c)}}{d_{\varphi(p)}}=\delta^{L}\,d_{\varphi(\rho_*)}^2\prod_{p\to c}T_{\varphi(p)\varphi(c)},\qquad T_{ab}=\frac{A_{ab}d_b}{\delta d_a}.$$
The matrix $T$ is stochastic because $Ad=\delta d$. Summing out the leaves first, for $a$ of the parity of the gaps in $\rho_*$,
$$\sum_{\varphi\colon\varphi(\rho_*)=a}\ \prod_\rho d_{\varphi(\rho)}^{\,2-\deg\rho}=\delta^{L}d_a^2 .\tag{1}$$

**Step 3 (Gram and compression).** Take $\rho_*=\rho_0$ and sum equation (1) over even $a$. This gives $\langle\xi_P,\xi_Q\rangle=\delta^LZ$. Take instead $\rho_*$ to be the component of gap $j$. Then equation (1) gives $\langle\xi_P,P_{j,a}\xi_Q\rangle=\delta^Ld_a^2$, and summing over the parity of $j$ gives $\delta^L\sum_{a}d_a^2$ for that parity. The two sums agree, so even and odd $Z$ coincide. Thus $\langle\xi_P,P_{j,a}\xi_Q\rangle=(d_a^2/Z)\langle\xi_P,\xi_Q\rangle$. By sesquilinearity this holds on $D\times D$, which is $Q_DP_{j,a}Q_D=(d_a^2/Z)Q_D$. If $C\subseteq D$ then $Q_C=Q_CQ_D$, so the same scalar works on $C$. $\mathrm{TL}\cdot\Omega\subseteq D$ because $D$ is invariant under the $U_i$.

**Step 4 (the ground vector).** The assumed rule gives $\sum_iU_i\sum_Pr_P\xi_P=\varrho\sum_Pr_P\xi_P$, with $\varrho$ the Perron–Frobenius eigenvalue. Every $\xi_P$ is nonnegative and nonzero, since the walk alternating along one edge qualifies. So $\Omega$ is a nonzero nonnegative eigenvector of $S$. Then $\langle\Omega_0,\Omega\rangle>0$, so $\Omega$ and $\Omega_0$ share an eigenvalue, and simplicity gives $\Omega\propto\Omega_0$.

**Step 5 (two heights).** Take $\rho_*=\rho(i)$ and let $\rho(i)=\sigma_0,\dots,\sigma_l=\rho(j)$ be the path in $\tau$. Its length $l$ is the number of loops that separate the gaps. Summing out all branches off the path leaves a Markov chain on the path, so
$$\langle\xi_P,f(a_i)f(a_j)\xi_Q\rangle=\delta^L\sum_{a\in c}d_a^2f(a)\,(T^lf)(a).$$
Now $(Tf)_a=(Av)_a/(\delta d_a)=(\lambda/\delta)f_a$, and $d_a^2f_a^2=v_a^2$. The sum is therefore $\delta^L(\lambda/\delta)^l\sum_{a\in c}v_a^2$. Expand $\Omega=\sum r_P\xi_P$ and divide by $\langle\Omega,\Omega\rangle=Z\sum r_Pr_Q\delta^{L}$, which is item 4.

Now let $c$ denote the colour class at gap $j$. For one gap the same argument gives $\langle\xi_P,f(a_j)\xi_Q\rangle=\delta^L\sum_{a\in c}d_av_a$. Let $\varepsilon d$ be $d$ with the odd entries negated, an eigenvector for $-\delta$. If $\lambda\ne\pm\delta$ then $v\perp d$ and $v\perp\varepsilon d$, so both class sums vanish. $\square$

## 4. Comparison with the literature

**Source.** In [IMD] the local operators are $O^{(\nu)}_{N,j}|a\rangle=(S_{a_j\nu}/S_{a_j\mu})|a\rangle$ [IMD, (7.20), p. 52], which is $f(a_j)$ with $\mu$ the Perron–Frobenius index. They are connectivity operators of type $(0,x_\nu)$ with $x_\nu+x_\nu^{-1}=2\cos(\pi m_\nu/p')$ [IMD, (6.16)–(6.17), p. 37 and (7.1c), p. 49]. So a loop closing around an insertion weighs $\lambda_\nu$. The graph expansion behind it is Pasquier's, cited at [IMD, p. 3].

**Literature scope.** The loop weight $\lambda$ is classical. What I did not find in the pages read is the exact identity for the Hamiltonian ground state, the Gram matrix $Z\delta^L$ and the scalar compression. [IMD, p. 55] calls correlation functions a task for later. The mechanism in Steps 1 and 2 is the standard graph expansion, so I claim no new mechanism. Pasquier's papers were not opened.

**Consequence.** The weights $r$ and $\delta^L$ and the distance $l$ depend only on $\delta$ and $N$. So every Temperley–Lieb word has the same ground expectation on $E_8$ and on $A_{29}$. The adjacency eigenvalues are $2\cos(m\pi/30)$ with $m\in\{1,7,11,13,17,19,23,29\}$ for $E_8$ and with every $m\in\{1,\dots,29\}$ for $A_{29}$. Height eigenfunctions with $m=2$ exist only on $A_{29}$. So vertex tests in the ambient height space separate the graphs and the Temperley–Lieb vacuum does not.

## 5. Not claimed

- These are height-basis observables. A single cell-boundary height projector cannot be represented on one proper categorical arc by [H18](probe.md).
- No field limit, scaling exponent or identification with $\mathcal M(29,30)$ follows.
- For $\lambda=0$ an eigenvector may live on one class, and then $\sum_{a\in c}v_a^2$ depends on $c$. For $\lambda\ne0$ the two class sums are equal.

## Exact check

[The disk test](../tests/test_disk.py) glues every pair of six-point matchings for $E_8$ and $A_{29}$. It checks the unnormalised scalar $\delta^L d_a^2$ at three marked gaps, summing over closed walks and undoing the diagonal similarity of the vectors in H16. This covers both parities.

## References

- [IMD] Y. Ikhlef, A. Morin-Duchesne, *Temperley–Lieb modules and local operators for critical ADE models*, [arXiv:2602.15742v1](https://arxiv.org/pdf/2602.15742v1). Used by PDF page, which equals the printed page, at pages 3, 37, 49, 52 and 55. Pasquier's own papers are cited through it.
- [parity.md](parity.md) for H14 and the walk space. [ade.md](ade.md) for the comparator. [H16](disk.md) supplies the link vectors and the reconnection rule.
