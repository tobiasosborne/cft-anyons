# How many nearest-neighbour Hamiltonians does a site carry?

*14 December 2026. [Independent review and scope](reviews/densities.md).*

**Question.** Fix a site object $Y$ and a self-adjoint two-cell density $h\in\mathrm{End}_{\mathcal C}(Y^{\otimes2})$. Which densities give the same cyclic Hamiltonian up to a constant, and how many independent couplings remain once only these coincidences are removed?

**Answer in brief.** Exactly the shifts $c\mathbf 1$ and the lattice divergences $a\otimes1-1\otimes a$ (K13). The infinite-temperature variance per site of $A_N=\sum_jh_j$ tends to $\|a+b\|_{2,\tau}^2+\|g\|_{2,\tau}^2$ in the decomposition below. Thus $Y$ carries $\dim_{\mathbb R}\mathrm{End}(Y^{\otimes2})_{\rm sa}-\dim_{\mathbb R}\mathrm{End}(Y)_{\rm sa}$ couplings. For half-$E_8$ with $Y=1\oplus x$ this is $14-2=12$, against $329-4=325$ for the full-support site (H11).

For an exact proof with an explicit size bound, see [the two-marker argument](finite-density.md). It works for every fixed interaction length.

## 1. Setting

Let $\mathcal C$ be a unitary fusion category with its spherical structure, simples $\mathrm{Irr}$, dimensions $d_x>0$ and column vector $d=(d_x)$. Let $Y\supset1$ be **vacancy-padded** and **tensor-generating**, with multiplicities $m_x=[Y:x]$ and $n_z=[Y^{\otimes2}:z]$. Put $M_{ac}=\dim\mathrm{Hom}(c,a\otimes Y)$. Since $1\subset Y$, the supports of $Y^{\otimes n}$ increase, so some $Y^{\otimes b}$ contains every simple. Then $\bar a\otimes c$ and $Y^{\otimes b}$ share a simple summand. Frobenius reciprocity gives $c\subset a\otimes Y^{\otimes b}$, so $M^b>0$ and $M$ is primitive.

$\mathcal H_N=\bigoplus_{a\in\mathrm{Irr}^{\mathbb Z/N}}\bigotimes_j\mathrm{Hom}(a_{j+1},a_j\otimes Y)$ is the cyclic path space of [virasoro.md §5](virasoro.md), with $X$ replaced by $Y$. Fixing $a_0$ and composing through $\Phi$ identifies it with $\bigoplus_a\mathrm{Hom}(a,a\otimes Y^{\otimes N})$. A block $T\in\mathrm{End}(Y^{\otimes k})$ acts on the arc $\{q,\dots,q+k-1\}$ as $T_q$ by $F\mapsto(1_{a_q}\otimes T)F$. Blocks on disjoint arcs commute, and $T\mapsto T_q$ is a unital $*$-homomorphism, as shown there. $\mathcal H_N$ is not a tensor product, and nothing below assumes one. Let $A_N=\sum_{j\in\mathbb Z/N}h_j$ and $\mathrm{tr}_N=\mathrm{Tr}_{\mathcal H_N}/\dim\mathcal H_N$, and write $\mathrm{Var}(A)=\mathrm{tr}_N(A^2)-\mathrm{tr}_N(A)^2$.

**Trace and partial traces.** $\mathrm{Tr}_{\mathcal C}T=\sum_xd_x\,\mathrm{Tr}(T_x)$, where $T_x$ is the action of $T$ on $\mathrm{Hom}(x,Y^{\otimes k})$. It is a faithful positive trace. Put $\tau=d_Y^{-k}\mathrm{Tr}_{\mathcal C}$ and $\|T\|_{2,\tau}^2=\tau(T^*T)$. The normalised partial traces $E_2,E_1\colon\mathrm{End}(Y^{\otimes2})\to\mathrm{End}(Y)$ over the second and first factor satisfy
$$E_2\big((S\otimes1)T(S'\otimes1)\big)=S\,E_2(T)\,S',\qquad E_2(S\otimes S')=\tau(S')S,\qquad \tau\circ E_2=\tau,$$
and symmetrically for $E_1$. The partial trace over the last factor of $Y^{\otimes3}$ sends $1\otimes g$ to $1\otimes E_2(g)$. See [EGNO, §4.7](https://doi.org/10.1090/surv/205).

## 2. Decomposition

**Lemma 1.** Every self-adjoint $h$ is uniquely $h=c\mathbf 1+a\otimes1+1\otimes b+g$ with $c\in\mathbb R$, $a,b$ self-adjoint, $\tau(a)=\tau(b)=0$ and $E_1(g)=E_2(g)=0$. The four summands are $\tau$-orthogonal.

*Proof.* By the bimodule property and $\tau\circ E_2=\tau$, one has $\tau(S^*E_2T)=\tau((S\otimes1)^*T)$. So $E_2$ is the $\tau$-orthogonal projection onto $\mathrm{End}(Y)\otimes1$, and likewise $E_1$ onto $1\otimes\mathrm{End}(Y)$. Their ranges meet in $\mathbb C\mathbf 1$, since $S\otimes1=1\otimes S'$ gives $S=E_2(1\otimes S')=\tau(S')\mathbf 1$. Moreover $\tau(a\otimes b)=\tau(a)\tau(b)=0$ for centred $a,b$. Hence $\mathrm{End}(Y^{\otimes2})=\mathbb C\mathbf 1\oplus V_L\oplus V_R\oplus(\ker E_1\cap\ker E_2)$ orthogonally, with $V_L,V_R$ the centred one-site parts. Explicitly $c=\tau(h)$, $a=E_2h-c$, $b=E_1h-c$ and $g=h-E_2(h)\otimes1-1\otimes E_1(h)+c\mathbf1$. All are self-adjoint because the $E_i$ preserve adjoints. $\square$

On the chain $(a\otimes1)_j=a_j$ and $(1\otimes b)_j=b_{j+1}$. Hence
$$A_N=Nc+\sum_ju_j+\sum_jg_j,\qquad u=a+b .$$

## 3. The cyclic trace of separated blocks

For $T\in\mathrm{End}(Y^{\otimes k})$ put $M(T)_{ac}=\mathrm{Tr}\big(1_a\otimes T\,\big|\,\mathrm{Hom}(c,a\otimes Y^{\otimes k})\big)$. From $\mathrm{Hom}(c,a\otimes Y^{\otimes k})\cong\bigoplus_x\mathrm{Hom}(c,a\otimes x)\otimes\mathrm{Hom}(x,Y^{\otimes k})$ we get $M(T)=\sum_x\mathrm{Tr}(T_x)N_x$, with $(N_x)_{ac}=N_{ax}^c$, and $M(\mathbf 1)=M^k$.

**Lemma 2.** $M(T)\,d=\mathrm{Tr}_{\mathcal C}(T)\,d$ and $d^{\mathsf T}M(T)=\mathrm{Tr}_{\mathcal C}(T)\,d^{\mathsf T}$.

*Proof.* $\sum_cN_{ax}^cd_c=d_ad_x$ is the dimension of $a\otimes x$. Frobenius reciprocity gives $N_{ax}^c=N_{c\bar x}^a$, so $\sum_ad_aN_{ax}^c=d_cd_{\bar x}=d_cd_x$. Sum over $x$ with weights $\mathrm{Tr}(T_x)$. $\square$

So $d>0$ is a left and right eigenvector of $M$ for $d_Y$, which is therefore its Perron root. Let $P=dd^{\mathsf T}/d^{\mathsf T}d$ and $R_m=(M/d_Y)^m-P$, with $R_0=\mathbf 1-P$. Then $PR_m=R_mP=0$, and primitivity gives $q<1$ and $C$ with $\|R_m\|\le Cq^m$ for all $m\ge0$. Here $q$ is any number above the subleading spectral radius, and normality of $M$ is not needed. With $\hat M(T)=d_Y^{-k}M(T)$, Lemma 2 reads $\hat M(T)P=P\hat M(T)=\tau(T)P$. Since $|M(T)_{ac}|\le\|T\|M^k_{ac}$, $\|\hat M(T)\|\le C'\|T\|$.

**Lemma 3.** Let $T^{(i)}\in\mathrm{End}(Y^{\otimes k_i})$, $i=1,\dots,r$, sit on pairwise disjoint arcs in cyclic order, with gaps $g_i\ge0$ and $K=\sum k_i<N$. Then
$$\Big|\mathrm{tr}_N\Big(\prod_iT^{(i)}_{q_i}\Big)-\prod_i\tau(T^{(i)})\Big|\le c_r\,q^{N-K}\prod_i\|T^{(i)}\|,$$
with $c_r$ depending only on $r$, $\mathcal C$ and $Y$, and not on the gaps.

*Proof.* Decompose $\mathcal H_N$ by the labels at the arc ends. For fixed end labels the product acts as $1\otimes T^{(i)}$ on each arc space $\mathrm{Hom}(a_{q_i+k_i},a_{q_i}\otimes Y^{\otimes k_i})$ and trivially on gap spaces of dimension $(M^{g_i})$. Summing over end labels,
$$\mathrm{Tr}\prod_iT^{(i)}_{q_i}=\mathrm{tr}\big(M(T^{(1)})M^{g_1}\cdots M(T^{(r)})M^{g_r}\big),\qquad\dim\mathcal H_N=\mathrm{tr}\,M^N.$$
Divide by $d_Y^N$ and expand each $(M/d_Y)^{g_i}=P+R_{g_i}$. The all-$P$ term is $\prod_i\tau(T^{(i)})\,\mathrm{tr}P=\prod_i\tau(T^{(i)})$. A mixed word contains cyclically some $P\hat M(T^{(i+1)})R_{g_{i+1}}=\tau(T^{(i+1)})PR_{g_{i+1}}=0$, so **every mixed term vanishes exactly**. The all-$R$ term is at most $n\,C'^rC^rq^{\sum g_i}\prod\|T^{(i)}\|$, where $n=|\mathrm{Irr}|$. The denominator is $1+\mathrm{tr}R_N=1+O(q^N)$, positive at each size and bounded away from zero. $\square$

## 4. Result

**K13.** In the setting of §1, with $h$ decomposed as in Lemma 1,
$$\mathrm{Var}(A_N)=N\big(\|a+b\|_{2,\tau}^2+\|g\|_{2,\tau}^2\big)+\varepsilon_N,\qquad|\varepsilon_N|\le\kappa N^2q^N\big(\|a+b\|_{2,\tau}^2+\|g\|_{2,\tau}^2\big),$$
for $N\ge5$, with $\kappa$ depending only on $\mathcal C$ and $Y$. Hence there is $N_0(\mathcal C,Y)$ such that, for each $N\ge N_0$, $A_N$ is a scalar iff $h=c\mathbf 1+a\otimes1-1\otimes a$. The same holds if $A_N$ is scalar along an unbounded sequence of sizes. Then $A_N=Nc$. The densities modulo these give
$$\#\text{couplings}=\sum_zn_z^2-\sum_xm_x^2 .$$

*Proof.* Constants drop out of the variance. Write $B=\sum_j(u_j+g_j)$ and expand $\mathrm{tr}_N(B^2)$ over pairs $(j,l)$. The one-site term $u$ and the two-site term $g$ each have zero trace by Lemma 1. Take $N\ge5$ so even two disjoint bonds leave a gap.

- *Diagonal.* $\mathrm{tr}_N(u_j^2)$ and $\mathrm{tr}_N(g_j^2)$ give $\tau(u^2)$ and $\tau(g^2)$ by Lemma 3 with $r=1$.
- *Overlaps $u$ with $g$.* For $j=l$ the block is $(u\otimes1)g$, and $\tau((u\otimes1)g)=\tau(uE_2g)=0$. For $j=l+1$ one has $\tau((1\otimes u)g)=\tau(uE_1g)=0$.
- *Overlapping $g$.* For $|j-l|=1$ the block is $(g\otimes1)(1\otimes g)$ or the reverse in $\mathrm{End}(Y^{\otimes3})$. Taking the partial trace over the third factor gives $g(1\otimes E_2g)=0$, so $\tau=0$. The reverse order follows by cyclicity of $\tau$.
- *Disjoint pairs.* Lemma 3 with $r=2$ and $K\le4$ gives $\tau(\cdot)\tau(\cdot)=0$ up to $O(q^{N-4})$, uniformly in the separation.

Each correction is bilinear in $(u,g)$. The norms $\|\cdot\|$ and $\|\cdot\|_{2,\tau}$ are equivalent on the finite-dimensional algebras $\mathrm{End}(Y^{\otimes k})$, $k\le2$. Summing the $N$ near-diagonal and $N^2$ disjoint pairs gives the stated $\varepsilon_N$. Also $\mathrm{tr}_N(B)^2=O(N^2q^{2N})$ times the same norm. If $A_N$ is scalar then $\mathrm{Var}(A_N)=0$, which forces $u=g=0$ once $\kappa Nq^N<1$, so $b=-a$. Conversely $\sum_j(a_j-a_{j+1})=0$ on the cycle. The map $a\mapsto a\otimes1-1\otimes a$ is injective on centred $a$ by Lemma 1. Thus the scalar-producing densities form a space of real dimension $1+(\sum m_x^2-1)$. $\square$

## 5. Half-$E_8$ (H11)

Take $Y=1\oplus x$ in half-$E_8$ (H1). Then
$$Y^{\otimes2}=2\cdot1+3x+y,\qquad Y^{\otimes3}=5\cdot1+9x+6y+t,$$
using $x^2=1+x+y$ and $xy=x+2y+t$. So $Y$ generates, $M^3>0$, and
$$\mathrm{End}(Y^{\otimes2})\cong M_2\oplus M_3\oplus\mathbb C,\qquad\dim_{\mathbb R}\mathrm{End}(Y^{\otimes2})_{\rm sa}=4+9+1=14 .$$
Writing $0$ for the vacancy, the blocks are spanned by
$$00,\ xx\to1;\qquad x0,\ 0x,\ xx\to x;\qquad xx\to y .$$
The off-diagonal entries are creation of a pair from vacancies, $00\leftrightarrow xx$ in the unit channel, propagation, $x0\leftrightarrow0x$, and fusion, $xx\leftrightarrow x0,0x$ in the $x$ channel. Since $\mathrm{End}(Y)=\mathbb C\oplus\mathbb C$, K13 leaves $14-2=12$ couplings. For the full-support $X=1\oplus x\oplus y\oplus t$, $X^{\otimes2}=4+9x+14y+6t$ ([half-e8.md](half-e8.md) H9, [virasoro.md §5](virasoro.md)) gives $16+81+196+36-4=325$.

## 6. Scope and open points

- This is a linear reduction. No coupling is guessed, and nothing here concerns criticality, gaps or a continuum limit.
- Site gauge, the conjugation by $U^{\otimes N}$ with $U$ unitary in $\mathrm{End}(Y)$, and the overall scale or velocity are **not** quotiented. For $Y=1\oplus x$ the gauge has one effective phase. Unitarily equivalent Hamiltonians are counted separately.
- **The choice of density matters for the stress tensor.** Replacing $h_j$ by $h_j+a_j-a_{j+1}$ fixes $A_N$ but adds $(1-\omega^{-m})\sum_j\omega^{mj}a_j$ to the Fourier sum $\sum_j\omega^{mj}h_j$, with $\omega=e^{2\pi i/N}$. After the Koo–Saleur factor $N/(2\pi)$ this is $\approx im\sum_j\omega^{mj}a_j$, which is not small. The count therefore applies only to Hamiltonians.
- The variance is taken in $\mathrm{tr}_N$, the infinite-temperature state of the full cyclic space. No other state or sector restriction is treated.

## References

- [EGNO] P. Etingof, S. Gelaki, D. Nikshych, V. Ostrik, *Tensor Categories*, AMS Surveys 205 (2015), <https://doi.org/10.1090/surv/205>, §4.7, pivotal and spherical traces. Not page-checked. The partial-trace identities are used in their standard form for the unitary spherical structure.
