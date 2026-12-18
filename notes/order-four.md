# A chiral candidate for the four-arm subfactor

*Research guide · 18 December 2026*

There is now a precise target for a unitary chiral theory with sectors given by the centre of $3^{ℤ_4}$. At $c=8$, the smallest positive chiral charge compatible with these modular data, **one character vector survives the current tests**. Its vacuum character begins
$$\chi_0(\tau)=q^{-1/3}(1+4q+65q^2+460q^3+\cdots),\qquad q=e^{2\pi i\tau}.$$
Three currents generate the affine $SU(2)$ algebra at level four. The fourth is an abelian current $J$. Their placement in an ambient lattice theory is fixed up to conjugation. We can write down some of the weight-two fields that must accompany them.

**Existence remains open.** The calculations constrain a simple, strongly rational, self-contragredient unitary vertex operator algebra $V$ of CFT type with unitarisable modules and strictly positive non-vacuum lowest weights. We use the specified modular action on labelled torus traces, including traces with current insertions. The extension and field calculations assume the full ribbon equivalence with the prescribed centre. Uniqueness of the possible character vector leaves open both construction and uniqueness of the algebra.

## How three candidates became one

We used the unitary Q-system branch of [Izumi, Theorem 9.2](https://arxiv.org/pdf/1609.07604#page=58) and the 26 labels of [Grossman–Izumi, Theorem 3.8](https://arxiv.org/pdf/1501.07679#page=24) with [Example 4.3](https://arxiv.org/pdf/1501.07679#page=30). This is the order-four system. The familiar Haagerup double in the [Evans–Gannon calculation](https://arxiv.org/pdf/1006.1326#page=21) has twelve labels.

**Ordinary characters.** The twists and a unique weight-zero vacuum allow four possible extra poles. Two three-dimensional pieces of the modular representation fix one coefficient and equate two others. Theta functions and their modular derivatives then give the entire vector with two parameters. Nonnegative integrality eliminates the weight-$3/20$ pole. The two remaining equal coefficients at weight $1/4$ have common value $x=0,1,2$. A third weight-$1/4$ term has coefficient one for all three choices. [PR35 and all 26 leading coefficients](../research/reconstruction/order-four-characters.md#3-the-three-series-at-a-glance)

The possible weight-one dimensions are $4+2x$. All three choices have nonnegative integral degeneracies at every grade, even after removing the Virasoro oscillator contributions and accounting for the vacuum null vector. The proof uses exact coefficients through grade 240, a modular norm for integrality and a contour estimate for the remaining signs. [PR36](../research/reconstruction/order-four-positivity.md)

**Current insertions.** For a Hermitian current $X$, the trace of $X_0^2$ on any finite grade is nonnegative. Modularity gives linear equations linking these traces across different sectors. The invariant bilinear forms make the current representations on each grade orthogonal. Some of the smallest grades have dimension only one or two, which sharply limits the possible actions. At $x=2$ these constraints give a negative trace for a square. At $x=1$ they require a nonintegral $SU(2)$ index. The surviving $x=0$ forces level four. [PR37](../research/reconstruction/order-four-currents.md)

**Fourth moments.** In the normalisation $J_1J=10|0\rangle$, the five states of weight $2/5$ at position 18 have charges $0,\pm1,\pm2$. The other two states at that weight have charges $\pm1$. The order-two invertible sector has six states at weight one. They form a quintet and a singlet under $SU(2)$. [PR38](../research/reconstruction/order-four-quartic.md)

## A specific lattice and specific fields

The canonical holomorphic extension would be the $E_8$ lattice VOA. Its order-four fixed algebra must be the lattice VOA $V_L$ with
$$L=\{m\inℤ^8:\ \sum_j m_j\in4ℤ\},\qquad V\subset V_L\subset V_{E_8}.$$
In the eight-dimensional defining space of the intermediate weight-one algebra, the simple Lie algebra acts on four doublets. Their $J$ charges are $-3/2,-1/2,1/2,3/2$. This gives explicit coordinates in which to seek $V$. [PR39](../research/reconstruction/order-four-lattice.md)

At weight two there are two quintets, fourteen triplets and thirteen singlets. The [full list with charges](../research/reconstruction/order-four-fields.md#1-the-weight-two-space) includes a single triplet at $J$-charge five. Only two momenta in the entire lattice give its highest weight. With the coordinate order of PR40 they are
$$\alpha=(0,-1,0,-1,0,0,1,1),\qquad \beta=(-1,-1,0,0,1,0,1,0).$$
Closure at weight one forces both terms to occur. After conjugating by a complex torus element that fixes the four currents, the candidate must contain
$$X=e^\alpha+e^\beta,\qquad Y=e^{-\alpha}+e^{-\beta}.$$
Their products force a rank-two lattice and two commuting Virasoro fields of charge $1/2$. Averaging one of these fields under $SU(2)$ rotations isolates another stress tensor. The four commuting contributions to the total stress have central charges $2,1,1,4$. The weight of the charge-five triplet under them is $(1/3,5/4,5/12,0)$. [PR40](../research/reconstruction/order-four-fields.md) · [PR41](../research/reconstruction/order-four-coset.md)

## A smaller lattice inside the extension

There is a second way to approach the same candidate. Extend $V$ by the invertible sector of order two to obtain $W$. Its ten currents would consist of $SU(3)$ at level one and two abelian currents. One of the latter changes sign under the involution of $W$ that fixes $V$. Its stress is exactly the additional charge-one stress found above.

The fields in $W$ that commute with the remaining charge-four Virasoro algebra are [exactly a rank-four lattice theory](../research/reconstruction/order-four-rank-four.md). Its lattice has determinant 25 and discriminant group $(ℤ/5)^2$ with quadratic value $(x^2-xy+y^2)/5$ modulo one. In $V$ we see the fixed part of this lattice theory under the involution. This gives another constraint on the products. The other charge-four theory and the extension joining the two have yet to be constructed.

## What would settle the candidate

The next construction problem is to find the remaining charged multiplets inside $V_L$ and check their products. At weight two the candidate must occupy exactly 65 dimensions inside the 1052-dimensional ambient grade. Products that force an extra weight-one current or any additional weight-two representation would disprove that choice. A successful construction would also need a proof of rationality and of the ribbon equivalence. Matching the two modular matrices alone leaves these questions open.

The [direct lattice trial](../PLAN.md#the-order-four-experiment) asks a different question. Its two-dimensional word net would have the centre as localised sectors. The present chiral analysis supplies no value for that chain's velocity or ray charge. The direct bound is $c_L=c_R\ge1$ if the chosen interaction succeeds.

[Claim register and signed reports](../research/README.md#the-chiral-order-four-candidate) · [Exact characters](../scripts/order_four_characters.py) · [Current moments](../scripts/order_four_moments.py) · [Fourth moments](../scripts/order_four_quartic.py) · [Weight-two calculation](../scripts/order_four_weight_two.py)
