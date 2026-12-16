# Which affine modules have zero discarded energy?

*T17, by GPT-6.3 Astra, reviewed by Opus 5.5 on 16 December 2026. [Independent review](reviews/exceptional-kernel.md).*

**Question.** Can a constraint in the Neveu–Schwarz (NS) sea distinguish two chiral theories with the same central charge $14/5$? In particular, can it *keep* the field extending $SU(2)_{28}$ while leaving just the affine vacuum of $(G_2)_1$?

**Result.** Take 42 real fermions on each branch, with independent choices of current algebra. Let $D$ denote the free stress, $T$ the chosen Sugawara stress and $S=D-T$, with vacuum energy zero. On each branch
$$
K=\bigcap_{n\ge0}\ker S_n=\ker S_0.
$$
The spaces as unitary affine modules, completed in the free norm, are
$$
\begin{array}{c|c|c}
\text{action on the real fermions}&K&\text{lowest grades of the summands}\\ \hline
14\text{ spin-one triplets}&L_{28}(0)\oplus L_{28}(28)&0,7\\
\mathbf 7\oplus35\cdot\mathbf 1\text{ of }G_2&L_{G_2,1}(0)&0 .
\end{array}
$$
The $SU(2)$ label is **twice** the spin. Both kernels are even. The nonnegative modes of the number current on Majoranas 9 and 10 kill the whole second kernel. This extra test in [T15](wick-penalty.md) costs nothing in NS. [T18](exceptional-net.md) concerns the local operators on these spaces.

More generally $p\ge2$ even triplets give $L_{2p}(0)\oplus L_{2p}(2p)$ with lowest grades $0,p/2$. Either action allows any finite number of trivial real spectators, including none, counted afresh from the active $3p$ or seven directions. Each spectator adds $1/2$ only to the free and discarded charges. Every spectator pair admits the same redundant NS number test.

## 1. Normalisation and an explicit density

Use $b^i(z)=\sum_{r\in\mathbb Z+1/2}b^i_r z^{-r-1/2}$, $\{b^i_r,b^j_s\}=\delta_{ij}\delta_{r+s,0}$, $b^{i*}_r=b^i_{-r}$, and $b^i_r\Omega=0$ for $r>0$. Work on finite sums of free grades. The grade is the sum of absolute creation frequencies. Each grade is finite dimensional. We use the free fermion vertex operator superalgebra of [Carpi, Gaudio and Hillier, Examples 7.1–7.2, pp. 66–67](https://arxiv.org/pdf/2304.14263v3#page=66), with the usual vacuum normal order.

Use Hermitian generators $u_a$ orthonormal in the basic form $(\, ,\, )$ with long roots of squared length two. Their matrices $A^a$ are imaginary skew-symmetric. For $G_2$ one can take $i$ times the infinitesimal real stabiliser of
$$e^{127}+e^{347}+e^{567}+e^{135}-e^{236}-e^{146}-e^{245}$$
on the first seven coordinates ([Conti and Fernández, (1), p. 3](https://arxiv.org/pdf/1008.0797#page=3)). For a generator $u$ with matrix $A$, use
$$J^u_n=\frac12\sum_{r+s=n} A_{ij}:b^i_r b^j_s:.$$
Repeated matrix indices are summed. The commutator with $b^l_s$ is $A_{il}b^i_{n+s}$. Thus the current commutator differs from $J^{[u,v]}_{m+n}$ only by a scalar. Vacuum contraction at $m=-n>0$ has $m$ pairs of positive half-frequencies, giving the scalar $m\,\mathrm{tr}(AB)/2$ for the matrices $A,B$. This fixes the level $k$ by $\mathrm{tr}(AB)/2=k(u,v)$.

Write $C(\lambda)=(\lambda,\lambda+2\rho)$ for the quadratic Casimir, with $\rho$ the half sum of positive roots, and $2h^\vee=C(\theta)$ for highest root $\theta$. A summand $V_\lambda$ contributes $\dim V_\lambda\, C(\lambda)/(2\dim\mathfrak g)$ to $k$ by tracing the Casimir.

- For spin $s$, $C=2s(s+1)$. Each triplet contributes two and $h^\vee=2$. Allow any even number $p\ge2$ of triplets in this calculation, so $k=2p$.
- For $G_2$, simple roots $\alpha,\beta$ have squares $2/3,2$ and inner product $-1$. The fundamental weights are $w=2\alpha+\beta$ and $\theta=3\alpha+2\beta$. The Weyl dimension product for $aw+b\theta$ is $(a+1)(b+1)(a+b+2)(a+2b+3)(a+3b+4)(2a+3b+5)/120$. Thus the nontrivial seven-dimensional action has highest weight $w$. We get $C(w)=4$, $C(\theta)=8$, $k=1$.

Here are the mode formulas used for the penalty. In this note subscripts on $D,T$ are continuum mode indices. The chiral cylinder coordinate of T15 uses $z=e^{ia}$ and multiplies the fields by $z$ to the power of their weight. Define
$$t=\frac{\sum_a J^a_{-1}J^a_{-1}\Omega}{2(k+h^\vee)},\qquad Y(t,z)=\sum_n T_n z^{-n-2},\qquad Q=\sum_a (A^a)^2.$$
With $J^a=J^{u_a}$,
$$
\begin{aligned}
2(k+h^\vee)T_n={}&
\sum_{r+s=n}Q_{ij}\frac{s-r}{2}:b^i_r b^j_s:\\
&+\frac14\sum_a\sum_{r+s+r'+s'=n}A^a_{ij}A^a_{lm}:b^i_r b^j_s b^l_{r'} b^m_{s'}: .
\end{aligned}
$$
$D_n$ is the bilinear sum alone with $Q$ replaced by $\tfrac12\mathbf 1$, without the denominator. Indeed, commuting the outer $J^a_{-1}$ through the two creators at $-1/2$ gives the bilinear state with indices $-3/2,-1/2$ and matrix $(A^a)^2$. The remaining four creators give the second term. The first state uses $\partial b^i$ with coefficient $-r-1/2$, equivalent to $(s-r)/2$ by symmetry of $Q$. These state-to-field rules follow by iterating the normal product identity ([Carpi, Gaudio and Hillier, (17), p. 14](https://arxiv.org/pdf/2304.14263v3#page=14)). Thus $S$ has a real Wick density of degree at most four, with at most one derivative in the quadratic part. Each mode has adjoint mode $-n$ on the algebraic domain.

## 2. Why equality of energies is sufficient

For clarity, the current-square formula for $T$ is the field of $t$ by the same normal product identity. On $t$, $J^u_0$ vanishes by invariance, $J^u_1t=J^u_{-1}\Omega$, and higher positive currents vanish. Indeed the numerator at mode one gives $2k u+\sum_a[[u,u_a],u_a]=2(k+h^\vee)u$, while at mode two the possible scalar is proportional to $\sum_a([u,u_a],u_a)=0$. The [commutator formula (16), p. 14](https://arxiv.org/pdf/2304.14263v3#page=14) gives
$$[J^u_m,T_n]=mJ^u_{m+n}=[J^u_m,D_n].$$
The free identity follows from $[D_n,b_r]=(-n/2-r)b_{n+r}$ and skewness of $A$. Hence $S$ commutes with the currents and with $T$. Also $D_1t=0$, $D_2t=(c/2)\Omega$ with $c=k\dim\mathfrak g/(k+h^\vee)$ and $D_jt=0$ for $j>2$. The same commutator formula using $D_0t=2t$ and free translation gives
$$[T_m,T_n]=[D_m,T_n]=(m-n)T_{m+n}+\tfrac c{12}(m^3-m)\delta_{m+n,0}.$$
Consequently $S$ is Virasoro of charge $c_{\rm free}-c$. For the two actions on 42 fermions, $c_{\rm free}=21$ and $c=14/5$.

Decompose into affine highest-weight modules grade by grade. After removing the modules already generated, the orthogonal remainder is invariant under every current by adjoints. At its first grade all positive modes kill it. Split that grade into irreducible horizontal modules and generate from each by negative modes. The generated modules are orthogonal by reordering and adjoints. Each is graded irreducible since a proper invariant graded summand must miss its generating grade and hence be orthogonal to its descendants. This procedure exhausts every finite grade. For a highest vector $\xi$ of weight $\lambda$ and free grade $E$,
$$
0\le \|J^{e_\theta}_{-1}\xi\|^2=(k-\langle\lambda,\theta^\vee\rangle)\|\xi\|^2,\qquad
S_0\xi=\left(E-\frac{C(\lambda)}{2(k+h^\vee)}\right)\xi.
$$
Here $e_\theta^*=f_\theta$ and $[e_\theta,f_\theta]=\theta^\vee$. The first inequality is the affine level bound. Unitarity gives integrability directly. For each simple root $\mathfrak{sl}_2$, including the affine one, the lowering string from its highest vector terminates by the usual norm recursion. Local nilpotence propagates to descendants since each simple raising or lowering operator acts locally nilpotently by brackets on individual current modes, by the finite root strings and central term. The second formula follows from the zero-mode Casimir in the normally ordered current square. Its eigenvalue persists on all descendants.

For $SU(2)$ we have $0\le s\le p$. A word of grade $E$ contains at most $2E$ fermions, each of magnetic weight at most one. Thus
$$E\ge s/2\ge s(s+1)/(2p+2).$$
Equality throughout forces $s=0,E=0$ or $s=p,E=p/2$. The latter highest line is the exterior product
$$v_p=b^{+,1}_{-1/2}\cdots b^{+,p}_{-1/2}\Omega$$
of the magnetic $+1$ directions. It is nonzero and unique by antisymmetry. Positive currents transform one creator into an annihilator of the same triplet, with no second creator of that triplet to contract. Thus this really is an affine highest vector.

For $G_2$ the bound is $a+2b\le1$. The only nonzero candidate $w$ has Sugawara grade $2/5$, below every positive NS grade. Only the vacuum attains equality. For either algebra the highest vectors attaining equality and all their current descendants have the spectator vacuum as a factor. Equivalently, on adding spectators $S_0$ becomes the sum of the active discarded energy and the nonnegative spectator energy, whose zero eigenspace is its vacuum line. This proves the number-current assertion.

It follows that $S_0\ge0$. Every $S_n$ with $n>0$ lowers $S_0$ by $n$ and kills its kernel. Even $S_{-1}$ kills it, by $[S_1,S_{-1}]=2S_0$ and positivity of the norm. These claims pass to the closed modes by free-grade truncation, since each mode has a fixed grade shift. All generators of the two kernels have even parity for the stated $p$. Thus the joint kernel on two branches with **even total** parity is exactly $K_-\otimes K_+$, by imposing the separate zero modes on each finite bigrade and taking closure. This proves T17.

**Diagnostic.** Integral Sugawara weights alone would leave the unwanted labels $10,18$ at level 28. Spins five and nine cost at least $5/2,9/2$ in the free sea, exceeding their Sugawara grades one and three. The triplet bound is what excludes the larger extension. No periodic-sector or lattice estimate is used here.

## 3. A smaller realisation

**Proposed corollary.** At level 28 the same two modules occur with just **22 real fermions** carrying two spin-two quintets and four spin-one triplets. Thus one may take eleven complex flavours, using $\mathbf 7\oplus15\cdot\mathbf1$ on the $G_2$ branch. The current on Majoranas 9 and 10 remains available there.

Here is the bound for any orthogonal sum of integral spins $\ell$ with multiplicities $n_\ell$. Put
$$
p=\sum_\ell n_\ell\sum_{m=1}^\ell m^2,\qquad k=2p,
$$
where the level follows from §1. Assume $p\ge2$ even. Again $S_0\ge0$. Otherwise a negative eigenvalue occurs at a first free grade. Every $S_n$ with $n>0$ kills its eigenvector $\xi$ by grade and the Virasoro bracket, contradicting $\|S_{-1}\xi\|^2=2\langle \xi,S_0\xi\rangle<0$. Equality on an affine top requires $E=s(s+1)/(2p+2)$. This half-integral grade is integral because $p+1$ is odd and $s(s+1)$ even. Hence the kernel is even.

A creator of magnetic weight $m$ at frequency $r>0$ adds $m-r$ to magnetic weight minus free grade. The **unique** maximal line fills precisely the strictly positive contributions. For each positive $m$ fill $r=1/2,\dots,m-1/2$, of total cost $m^2/2$ and total weight $m^2$. The maximiser therefore has weight $p$ and grade $p/2$. Horizontal raising kills it. Each positive current mode of index $j$ increases the quantity being maximised by at least $j-1$. Even in the equality case it must kill the vector since the grade changes. Thus this line gives an affine top in $K$, and the simple current occurs exactly once.

For two quintets and four triplets, $p=2\cdot5+4=14$. Among $0\le s\le14$ the only integral Sugawara grades occur at $s=0,5,9,14$. Weight five cannot occur at grade one, since two creators give weight at most four. At grade three, at most four creators occur if any has frequency at least $3/2$. Otherwise six can occur, but only two have weight two. Either way the maximum weight is at most eight. This rules out spin nine. Thus §2's list holds, with the new extremal vector in place of $v_{14}$.

**Failed simplification.** One spin-three septet also gives $p=14$. But its weight-three and weight-two creators at $-1/2$ give a spin-five highest vector of grade one by antisymmetry. Positive currents kill it since the only available lower integral grade is zero and its magnetic weight can drop by at most one. This additional top survives, so the two-module assertion fails.
