# Can pure microscopic sites supply all the central details?

*16 December 2026. L26, proposed by GPT-6.3 Astra. [Writer's record](reviews/central-blocks.md).*

**Question.** Can we group a fixed number of identical slots into one [W18](periodic-bank.md) cell with a central vacancy and room in its powers for arbitrary objects of the centre?

**Proposed answer.** Two pure $x$ slots suffice in half-$E_8$, and two pure $\rho$ slots suffice in $\mathcal H_3$. In the latter case adding a microscopic vacancy makes the test fail at **every** block length. There is a finite decision procedure for any unitary fusion category given the forgetful multiplicities. Even a commutative fusion ring can fail its integral test.

## 1. What is required

Write $F\colon Z(\mathcal C)\to\mathcal C$ for forgetting a unitary half-braiding. Dimensions are Frobenius–Perron dimensions. For a slot $u$ ask for some $m\ge1$ and $D\in Z(\mathcal C)$ with
$$
 FD\simeq u^m,\qquad \mathbf1\subset D,\qquad
 \min_{z\in\operatorname{Irr} Z(\mathcal C)}[D^k:z]\longrightarrow\infty .
 \tag{1}
$$
Brackets denote multiplicities. The first is a unitary identification of the **whole** block. Given the second, it can send a chosen central unit line to any specified vacancy line in $u^m$ by rotating the unit multiplicity space. A unit inside $FD$ alone need not be central. For using ordinary centre tables in the unitary setting see [Galindo, Remark 3.1, p. 3](https://arxiv.org/pdf/1209.2022v3#page=3). The unitary centre is equivalent to the centre, and the underlying identification must be chosen unitary.

If $D^h$ contains all central simples and $D^\ell$ contains two unit copies, $D^{h+\ell j}$ contains at least $2^j$ copies of each. The vacancy gives the same bound at every larger exponent. This permits any polynomial number of copies of fixed central letters in $O(\log N)$ cells, with one prescribed all-vacancy word reserved. Forgetting gives ordinary multiplicity spaces as well, since $F$ is dominant by [Etingof, Nikshych and Ostrik, Proposition 5.4, p. 21](https://arxiv.org/pdf/math/0203060#page=21).

## 2. Half-$E_8$

Use [H1](half-e8.md), the [H3 branching table](half-e8-lifts.md) and [Edie-Michell, Lemma 3.3, p. 12](https://arxiv.org/pdf/1709.04721v2#page=12). The centre has fusion factors $\mathrm{Ad}(D_{16})$ and Fibonacci. Take
$$
 D=\mathbf1\oplus(4,t),\qquad FD=1+x+y=x^2 .
$$
The vacancy can be the normalised cup. In the first factor, multiplication by label $4$ has matrix $M^2-M-I$ for $M$ the [label-$2$ graph, p. 9](https://arxiv.org/pdf/1709.04721v2#page=9). Starting at the unit, the supports of the second, third and fourth powers of label $4$ are respectively
$$
 \{0,2,4,6,8\},\qquad \{0,2,\ldots,12\},\qquad
 \{0,2,\ldots,12,14^+,14^-\}.
$$
Indeed, up to $12$ the graph is a chain with loops except at $0$, and $12$ meets both split vertices, which meet each other. In the second factor $t^2=1+t$. Thus $D^4$ contains all eighteen simples, $D^3$ misses both split labels, and $D^2$ has two unit copies. A single $x$ has no unit.

**Changing the crossing after grouping matters.** The unique lift $(2,1)$ of $x$ and the lift $\mathbf1\oplus(2,1)$ of $Y=1+x$ stay in the first factor under all powers. Even the two-summand lift $\mathbf1\oplus(12,1)$ of $X=1+x+y+t$ has this restriction. For $Y^2=x^2+1+2x$ take the new lift $D\oplus\mathbf1\oplus2(2,1)$, matching the original empty pair. For $X$ one can take $D\oplus(0,t)$. Both choices contain $D$.

With no grouping, the smallest site for (1) is $1+x+t$ lifted by $\mathbf1\oplus(2,1)\oplus(0,t)$. These labels generate both factors. Each factor must occur nontrivially somewhere, and their least nonunit dimensions are $d_x,d_t$. A single summand using both would cost at least $d_xd_t>d_x+d_t$ by the dimensions in [H3](half-e8-lifts.md). This explains why the extra requirement changes the [H10](generator.md) minimum.

If the entire centre must already occur in **one** lifted block, the first possible pure length is five. In the order $(1,x,y,t)$ the sum of all eighteen columns is $(4,11,18,6)$. The first four powers of $x$ have at most three unit copies and $x^5=(7,20,30,10)$. Every individual downstairs simple lifts, so the surplus can be filled exactly.

## 3. Haagerup

Use the actual $\mathcal H_3$ associator. Its ring agrees with that of $\mathcal H_2$ by [Grossman and Snyder, Theorem 1.4, p. 4](https://arxiv.org/pdf/1102.2631#page=4) and [Table 1, p. 15](https://arxiv.org/pdf/1102.2631#page=15). Write
$$
 \alpha^3=1,\quad \rho\alpha=\alpha^{-1}\rho,\quad
 R=\rho+\alpha\rho+\alpha^2\rho,\quad
 \rho^2=1+R,\qquad d=d_\rho=(3+\sqrt{13})/2 .
$$

**Source inputs and labels.** The centres are braided equivalent. For their dimensions and the distinction between the two forgetful functors see [Arhancet, §§2.1–2.2, pp. 9–10](https://arxiv.org/pdf/2611.03560v2#page=9). The forgetful list on p. 10 is for $\mathcal H_2$. For the restrictions we need only the dimension classes, also displayed directly for $\mathcal H_3$ in [Mäurer, Thiel and Vercleyen, (3.2), p. 14](https://arxiv.org/pdf/2601.20012#page=14). Besides the unit there is a unique $b$ of dimension $1+3d$, four simples of dimension $2+3d$ and six $d_i$ of dimension $3d$.

For $F$ into $\mathcal H_3$, conjugation by $\alpha$ cycles the three summands of $R$, forcing their multiplicities in $Fz$ equal. Commutation with $\rho$ then forces the multiplicities of $\alpha,\alpha^2$ equal. Irrationality of $d$ gives
$$
 Fb=1+R,\qquad Fd_i=R .
$$
This avoids any assignment of the equal-dimension, equal-twist labels $a,c_0$ across the two categories.

**Central products.** Write $\Sigma$ for the sum of all central simples, each once, and $A$ for any of the four of dimension $2+3d$. We need only the following entries of the column characters $\chi_z(L)=S_{Lz}/S_{\mathbf1 z}$ from [(3.2), p. 14](https://arxiv.org/pdf/2601.20012#page=14). Stars are unused.
$$
\begin{array}{c|cccc}
 &\mathbf1& b & A' & d_j\\ \hline
 b & d^2 & d^{-2} & 1 & -1\\
 A & 1+d^2 & 1+d^{-2} & * & 0\\
 d_i & 3d & -3/d & 0 & *
\end{array}
$$
Put $r=d+1/d=\sqrt{13}$. Divide the source matrix by $3dr$ for unitary normalisation. Since $S_{bz}^2-S_{\mathbf1 z}^2$ vanishes except at $\mathbf1,b$, where it is $1/(3r),-1/(3r)$, Verlinde gives
$$
 [b^2:L]=\delta_{\mathbf1,L}
              +(\chi_{\mathbf1}(L)-\chi_b(L))/(3r)=1 .
$$
This calculation also appears in [Arhancet, p. 30](https://arxiv.org/pdf/2611.03560v2#page=30). Comparing the four types of characters in the table gives
$$
 A d_i=(\mathbf1+b)d_i=b^2-\mathbf1=\Sigma-\mathbf1 .
 \tag{2}
$$
The six $d_i$ are self-dual, for instance by their pairwise distinct twists in [(3.4), p. 14](https://arxiv.org/pdf/2601.20012#page=14) and preservation of dimension and twist by duality.

**Two slots.** The simple lift $b$ of $\rho^2$ has no central unit. All lifts with a central vacancy are
$$
 D_i=\mathbf1\oplus d_i,\qquad 1\le i\le6 .
$$
Indeed the remaining dimension is $3d$, the smallest nonunit dimension, and the remainder downstairs has no unit. Each $D_i^2$ contains two units and misses $b$ since $b d_i$ misses $d_i$. But $A d_i$ contains $d_i$, so $d_i^2$ contains $A$ by reciprocity. Thus $d_i^3$ contains $A d_i=\Sigma-\mathbf1$ and **every $D_i^3$ has full central support**. The choice of $i$ is extra crossing data. Among all lifts with central vacancy generating the centre, each $D_i$ has the least possible dimension.

**Four slots.** For full central support in one block take $b^2=\Sigma$ over $\rho^4$. Its dimension excludes any shorter block. This lift differs from $D_i^2$. Comparing $F\Sigma=4\cdot1+3\alpha+3\alpha^2+11R$ with the known columns shows that of the four remaining labels one forgets to $2\cdot1+R$ and three to $\alpha+\alpha^2+R$.

**Extension.** For unitary untwisted Haagerup–Izumi categories on cyclic groups of odd order $N\ge3$, [Gannon, Schopieray and Yadav, §5.1, p. 15](https://arxiv.org/pdf/2609.25185v1#page=15) gives the same table and restrictions with $3$ replaced by $N$, $R$ the full orbit sum and $d^2=1+Nd$. There are $(N^2-1)/2$ middle labels and $(N^2+3)/2$ last labels. Thus (2), the two-slot construction and $b^2=\Sigma$ still follow. Even without self-duality, $A\bar d_i$ contains $d_i$, so $D_i^3$ has full support and $D_i^4$ contains at least two units.

**Failed choice.** No positive power of $1+\rho$ lifts at all. In $\rho^{2j}=(1+R)^j$ all nonconstant terms are multiples of the orbit sums $R$ and $1+\alpha+\alpha^2$, since $R^2=3(1+\alpha+\alpha^2)+9R$. In $\rho^{2j+1}$ these terms still have equal multiplicities on the $\rho$-orbit, while the constant term gives one extra $\rho$. Thus in $(1+\rho)^n$ the excess of $\rho$ over $\alpha\rho$ is $2^{n-1}$. This contradicts conjugation invariance. The same computation excludes odd pure powers. Every even pure power of length at least two works for (1) by taking powers of $D_i$.

## 4. A finite test for arbitrary slots

Put $K=K_0(\mathcal C)$, $r=\operatorname{rank}K$, $s=[u]$, $C=Z(K)$ the **ring** centre and $B_{az}=[Fz:a]$. The lattice $\Lambda=B\mathbb Z^{\operatorname{Irr} Z(\mathcal C)}$ is a subring of $C$. Its index is finite by [Etingof, Nikshych and Ostrik, Lemma 8.49, p. 41](https://arxiv.org/pdf/math/0203060#page=41). Explicitly, induction gives $BB^t x=\sum_a a x a^*$. On $C$ this is multiplication by $\sum_a aa^*$, a positive definite operator because the unit contributes the identity and left multiplication by $a^*$ is adjoint to that by $a$.

**Proposed criterion.** Condition (1) holds if and only if

1. $d_u>1$ and some power of $u$ contains every simple of $\mathcal C$.
2. Some positive power of $s$ belongs to the **integer span** $\Lambda$.

The second test initially allows negative multiplicities. Both tests terminate. In particular for a primitive slot of dimension above one, even one lift of a power, without a vacancy or any assumption on its central support, suffices after possibly regrouping and choosing a new lift.

**Proof of positivity.** Necessity follows by dominance, dimension and the first equality of (1). For sufficiency, put $d=(d_a)_a$, $f=(d_z)_z$ and $\Delta=\sum_a d_a^2$. We have $B^td=f$ by dimension and $B f=\Delta d$ by induction. Left multiplication by $s$ is primitive. Indeed if a power contains every simple then multiplying it on the right by any simple $a$ produces every $b$, by choosing a constituent of $b\bar a$. Both left and right Perron vectors are $d$ by rigidity. Hence
$$
 d_u^{-n}s^n\longrightarrow d/\Delta .
$$
Along all exponents with $s^n\in\Lambda$, take a real preimage under $B$ of the form
$$
 v_n=d_u^n f/\Delta^2+o(d_u^n).
$$
Apply a fixed linear right inverse on the real image to the residual $s^n-d_u^n d/\Delta$. There is an integral preimage as well. Its difference from $v_n$ lies in $\ker_{\mathbb R} B$, where the integer kernel is a full lattice by rational elimination. Rounding in that lattice gives an integral preimage within a bounded distance of $v_n$. Thus for all sufficiently large such $n$ every entry is positive and grows proportionally to $d_u^n$. The allowed exponents include all multiples of the one in test 2. Take the direct sum specified by one such integral vector. This gives an actual central object with every simple and at least two units, proving (1).

**Decision procedure.** Iterate downstairs supports until full support or repetition. To check for a central power take
$$
 e=\operatorname{lcm}(1,2,\ldots,2r^4).
$$
If any $s^m$ is central then $s^e$ is central. Indeed with $A$ left multiplication by $s$, $A^m$ is normal since a central element commutes with its adjoint. Every nonzero eigenvalue of $A$ is therefore semisimple, as powering preserves a nontrivial Jordan block away from zero. The zero blocks are killed by both powers. If $\lambda^m=\mu^m\ne0$, the root of unity $\lambda/\mu$ has degree at most $r^2$, since each number is an eigenvalue of an integral $r$ by $r$ matrix. Its order $k$ satisfies $\varphi(k)^2\ge k/2$ by the prime factor formula, so $k\mid e$. Interpolating on the spectrum of $A^m$ now writes $A^e$ as a polynomial in $A^m$. The regular action is faithful. For a self-dual slot $e=2$ suffices by the same argument with real eigenvalues.

If $y=s^e$ is central, choose $q\ge1$ with $qC\subseteq\Lambda$ by integer row reduction. Iterate $y,y^2,\ldots$ in $C/qC$ until a residue lies in $\Lambda/qC$ or repeats. A hit is equivalent to test 2 since $s^m\in\Lambda$ implies $y^m\in\Lambda$. The quotient is taken by the ideal $qC$, since $\Lambda$ itself need not be an ideal. On success one can find the least block length by trying successive lengths, enumerating the finitely many nonnegative solutions $Bv=s^m$ and checking the central unit and generation by support iteration in the centre. With a vacancy, generation and dimension above one give unbounded copies by the same Perron argument.

**How many identical copies?** Assume test 1. If $s^e$ is noncentral, no positive multiplicity $h$ makes $h\,u$ work. Otherwise run the residue test separately modulo each exact prime power $p^a$ dividing $q$, checking membership in the image of $\Lambda$ there. The least $h$ is the product of the primes where the test fails. Indeed multiplying by $h^{en}$ in the $n$th step is reversible modulo $p^a$ for $p\nmid h$, and kills the residue eventually for $p\mid h$. A hit persists at all multiples of its exponent since the image is a subring. Take a common multiple and use the Chinese remainder theorem on the coefficients in $\Lambda$.

One can also minimise $d_u$ allowing arbitrary block lengths. Test the finitely many slots up to the dimension of $F(\mathbf1\oplus\Sigma)$, where $\Sigma$ sums all central simples. This upper bound works even for $\mathrm{Vec}$. In §§2–3 the pure slots already attain the minimum. The smaller labels generate at most the Fibonacci subcategory in half-$E_8$ and the pointed subcategory in $\mathcal H_3$.

## 5. The integral test can fail even in a commutative ring

Let $G=A_5$ act on the ten two-element subsets $\Omega$ of five points. Take finite-dimensional $G$-equivariant Hilbert bundles $V_{xy}$ on $\Omega^2$, with convolution
$$
 (VW)_{xy}=\bigoplus_{r\in\Omega} V_{xr}\otimes W_{ry}.
$$
This is a unitary fusion category. The diagonal unit is simple by transitivity, duality is conjugate transpose with the ordinary fibre cups summed over the intermediate point, and simples are orbits with an irreducible stabiliser representation on one fibre. There are three orbits. Equal, one-point-intersecting and disjoint pairs have stabilisers $S_3,1,C_2$ respectively, by even permutations preserving both sets. Their orbit sizes are $10,60,30$. The six simple objects are all self-dual since each orbit is reversible and these stabiliser representations are self-dual, with trivial automorphism group for $C_2$. Thus the ring is commutative.

Let $u$ be the line bundle on one-point-intersecting pairs. The fibre of $u^2$ counts paths of length two between the two sets. The three orbit counts are $6,3,4$. Every path has trivial stabiliser already on its first edge, so every endpoint stabiliser acts freely and each fibre contains its regular representation. Thus $u^2$ has full support.

**A restriction from any half-braiding.** For $V=FD$ the matrix $(\dim V_{xy})$ must be a nonnegative integral combination of conjugacy class sums of permutation matrices on $\Omega$. To prove it, cross $D$ with a diagonal bundle carrying the same $G$-representation $U$ at each point. Naturality in $U$ writes the crossing on the $xy$ fibre as
$$
 v\otimes w\longmapsto\sum_{g\in G} g w\otimes P_g^{xy}v .
$$
Indeed evaluate first on the identity basis vector of the left regular representation, then map that vector to $w$. The unit and tensor identities give $\sum_gP_g=1$ and $P_hP_g=\delta_{h,g}P_g$ by testing two regular representations. Naturality at the diagonal inclusion sending $1$ at $y$ to $\delta_y\in\mathbb C^\Omega$ gives $\sum_g\delta_{gy}\otimes P_g^{xy}v=\delta_x\otimes v$. Applying $P_g^{xy}$ on the second factor forces $P_g^{xy}=0$ unless $gy=x$.

Let $J$ have a trivial line at every pair. Its crossing gives an isomorphism $\bigoplus_r V_{xr}\to\bigoplus_r V_{ry}$. It intertwines the direct sums of the $P_g$ for each fixed $g$. Indeed the diagonal $U$ commutes with $J$ by the identity on the fibre $U$. Expand naturality for this swap by the tensor identity on both sides and compare the coefficients of $g$ on the regular representation. Thus $\operatorname{rank} P_g^{x,g^{-1}x}=\operatorname{rank} P_g^{gy,y}$ for all $x,y$. The common rank depends only on the conjugacy class by equivariance. Summing ranks proves the restriction, also with signed coefficients on $\Lambda$.

**Congruence.** A class sum for a class of size $l$ with $f$ fixed points per element on the original five points acts by $l$ on constants and by $l(f-1)/4$ on the span of the functions $1_{i\in x}-1_{j\in x}$. Indeed the action on the five points is doubly transitive, so the class matrix there has constant diagonal and constant off-diagonal, and the incidence map to $\Omega$ is equivariant. For identity, double transpositions, three-cycles and the two five-cycle classes the pairs $(l,f)$ are $(1,5),(15,1),(20,2),(12,0),(12,0)$. The two eigenvalues agree modulo three in every case.

The dimension matrix of $u$ has eigenvalues $6$ and $1$ on those spaces. Among the neighbours of $x$, three contain a given point of $x$ and two contain a given exterior point. Convolution multiplies dimension matrices. Thus the eigenvalues $6^n,1$ disagree modulo three at every positive power. No power even belongs to $\Lambda$. The same obstruction applies to the site $1+2u$ with a vacancy, with eigenvalues $13,3$.

**Three copies suffice.** The congruence requires $3\mid h$ for $h\,u$. For the converse use the bundle $Z$ with basis the three-cycles $g$ such that $gy=x$ on fibre $xy$, with conjugation action. It lifts by $g\otimes w\mapsto g w\otimes g$ on a composable pair, natural and multiplicative by the group action. On a diagonal fibre there are two inverse cycles interchanged by odd permutations of the complementary triple. Off the diagonal each cycle moves a pair only to a neighbour. Thus $Z=3u+T$ where $T$ is diagonal with trivial plus sign representation of $S_3$. Here $Tu=2u$ and $T^2=2T$. Also $2T\in\Lambda$. It is the diagonal restriction of the virtual $G$-representation $3\mathbb C^5-\mathbb C^\Omega-\mathbb C$ by the fixed-point counts on $S_3$. Global representations on the diagonal lift by swapping vector factors. Hence
$$
 (3u)^2=Z^2-4Z+2T\in\Lambda .
$$
Section 4 now applies. The signed expression alone makes no claim of a positive lift at length two.

## 6. Scope for the annulus

For the proposed [L17](net-annulus.md) and [Haagerup](haagerup-annulus.md) constructions one can use $Y=FD$ as both cell and probe. This keeps the original pure-slot Hilbert spaces, with two slots per cell in §§2–3. The later clock still uses growing blocks. A rotation of one such block is the corresponding power of the pure-slot rotation by [A1](annulus-lattice.md). For outgoing $X$ keep the source $X^\vee$ and positive rotation inverse to the left bend. [W18](periodic-bank.md) gathers details to the right, with effective source $z\otimes\bar E$ for $E=D^{\otimes k}$. In (1) all channel multiplicities $\dim\operatorname{Hom}(w\otimes E,z)$ grow without bound by reciprocity. The vacancy selects one diagonal channel. A central vector in a longer group of details can likewise be used as the vacancy of that group. The bound of §1 supplies the central isometries required by [L24 §2](net-carriers.md).

The matrices $B$ decide existence given actual central simples. Implementing a crossing requires their half-braidings. All lattice morphisms still live in $\mathcal C$. The obstruction concerns a lift of the whole fixed block, as used in W18. The selector in [L7](annular-selector.md) uses the puncture and trial crossings independently of a site lift. No general obstruction to local embeddings, estimate of transport through the physical projection, or scaling limit follows here.

**Diagnostics.** The [integer tests](../tests/test_central_blocks.py) check supports and multiplicities from the stated fusion data and enumerate the permutation example. They do not verify associators or crossing matrices.
