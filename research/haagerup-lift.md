# What crossing does a pair of pure Haagerup sites actually use?

*16 December 2026. HJ20, by GPT-6.3 Astra. [Conditional review by GPT-6.2 Sol](reviews/haagerup-lift.md).*

**Question.** In [HJ8](haagerup-diagonal.md) and [HJ19](haagerup-effective.md) a retained pair has to pass an inserted site at the seam. What are its crossing matrices, including their phases?

**Result under the inputs below.** The six choices of [L26 §3](central-blocks.md) admit a single table. Choose a root of a degree-six polynomial. The vacancy crosses trivially, the three occupied channels remain together, and the formula works for each simple object one can pass. Pairing elementary sites is essential here. The prescription does not equip $\mathcal H_3$ itself with a braiding.

## 1. The table

Use the real transparent gauge of [HJ10 §2](haagerup-overlap.md), with $g_i=\alpha^i$, $r_i=\alpha^i\rho$ and indices modulo three. Write
$$
      Y=\rho^2=g_0\oplus R,\qquad R=r_0\oplus r_1\oplus r_2 .
$$
Choose $q=\exp(2\pi i a/13)$ with $a\in\{1,3,4,9,10,12\}$. Let $C(y;t;i,j)$ denote the entry of $Yy\to yY$ from summand $i$ to summand $j$ at simple total $t$. Use zero unless both channels exist. Apply the following rules in order.

- A vacancy on either side requires a vacancy on both, with coefficient one.
- For $y=g_b$ the unique allowed entry in each remaining block is one.
- For $y=r_b$ and invertible total it is $q^{-2}$.
- For $y=r_b$, $t=r_c$, $i=r_u$, $j=r_v$ use $M_{c-b,u+v+b}$.

To give $M$, put
$$
 s=\sqrt{13},\quad V=\sqrt{6+6s},\quad
 y_0=(5-s-V)/12,\quad z_0=(5-s+V)/12,\quad
 w=(1+s)/6,\quad A=1/2+(s-3)V/24 .
$$
Here a superscript $-$ on a formula means substituting $-V$ for $V$ **in that formula alone**, leaving the associators fixed. Complex conjugation sends $q$ to $q^{-1}$. Define
$$
\begin{aligned}
 f&=-A(q^2+q^9)+(w-A)(q^5+q^6),\\
 g&=-z_0q+(z_0+w-1+A)q^2+y_0(q^3-q^{10})+z_0 q^4,\\
 h&=y_0 q^5+z_0 q^6,\\[2pt]
 M&=\begin{pmatrix}
 1+q^{-2}+w(q^5+q^6)& f & f^-\\
 g&h&q^{-2}\overline{g^-}\\
 g^-&q^{-2}\bar g&h^-
 \end{pmatrix}.
\end{aligned}                                                        \tag{1}
$$
For example to pass $r_0$ at total $r_0$, the first occupied row is the first row of (1). The next row is its left cyclic shift. The vacancy adds a fourth row and column in this block, entirely decoupled. To pass another pair one may resolve it into its four summands or use two successive elementary crossings.

## 2. Finite proof

We give a reproducible exact verification. With $F^{ijk}_t(p,r)$ the real change of fusion tree $((ij)_p k)_t\to(i(jk)_r)_t$, the equation checked is
$$
 \sum_{r\subset xy} F^{ixy}_t(p,r)\, C(r;t;i,j)\,F^{xyj}_t(r,l)
 =
 \sum_{k\subset Y} C(x;p;i,k)\, F^{xky}_t(p,l)\, C(y;l;k,j).              \tag{2}
$$
Its two sides go from $((ix)_p y)_t$ to $(x(yj)_l)_t$. The last factor on the left uses the forward real change of tree and the first also goes forward. Together with the unit equation, (2) checks the half-braiding on simple objects and all binary inclusions. Naturality on direct sums follows by resolving into simple summands with identity on multiplicities. On longer products the hexagon follows by iteration and coherence. The inner products of columns in each square block test unitarity.

Reduce all entries in the same polynomial variable $X$ modulo
$$
 X^6+\tfrac{1-s}2 X^5+2X^4-\tfrac{1+s}2 X^3+2X^2+\tfrac{1-s}2 X+1 .
$$
The roots are exactly the six choices of $q$. Indeed the sum of the six residue powers of $\zeta=e^{2\pi i/13}$ is $(s-1)/2$. For the sign, the sum is $2(\cos(2\pi/13)+\cos(6\pi/13)+\cos(8\pi/13))>0$. Squaring gives three minus the original sum by counting residue pairs. The pair sums in the elementary symmetric polynomial of degree two give three zeros and each nonzero exponent once. The triples give two zeros, each residue twice and each nonresidue once. The total product is one and inversion permutes the roots. These counts give the displayed polynomial. Reduce real coefficients by the radical squares in HJ10, including $(\sqrt d)^2=d=(3+s)/2$. Equality of the reduced tuples is sufficient, without any requirement that the coefficient radicals be independent.

The [exact computation](../scripts/haagerup_lift.py) implements (1) and (2). Run `python3 -B -m scripts.haagerup_lift`. All 123 column inner products and all 4,275 entries of (2) have zero discrepancy in the six-coefficient representation. The [checks](../tests/test_haagerup_lift.py) include a wrong-phase control. Conjugating $q^{-2}$ only in the invertible totals preserves unitarity and fails the component with $x=y=i=j=p=l=r_0$ and $t=g_0$. In that component the sole left entry changes from $q^{-2}$ to $q^2$ while the right side still sums the squares of the first row of (1).

## 3. Which lift was chosen?

On $R$ any endomorphism downstairs is diagonal. Commutation with the crossings past $g_1$ forces the three scalars equal because $r_i g_1=g_1 r_{i+1}$. Thus the remaining central object is simple. Its twist on each $r_i$ follows by closing one leg of its self-crossing in the positive spherical structure. The two outer cups must have label $r_i$, since the spectator line pairs with the input under the cap. The result is
$$
 d\sum_{t\subset r_i^2}F^{r_i r_i r_i}_{r_i}(g_0,t)^2 C(r_i;t;r_i,r_i)
    =d^{-1}q^{-2}+\sum_{j=0}^2 M_{j,0}=q^2 .
$$
The standard spherical cup has squared norm $d$. The real associator entries are $1/d,1/\sqrt d$ for the invertible and other totals respectively. The final equality follows by the same polynomial reduction. The simple central object on $R$ has spherical dimension $3d$, since the forgetful functor preserves the positive spherical structure. The twists $e^{2\pi i,6j^2/13}$ identify the six summands in the order $a=1,3,4,9,10,12$ as $d_3,d_1,d_6,d_4,d_5,d_2$. Distinctness also follows directly from the invertible-total entry at the unit, which is invariant under a diagonal basis change of $R$. [Evans and Gannon, (2.5a), p. 20](https://arxiv.org/pdf/1006.1326#page=20), [Arhancet III, Table 1, p. 60](https://hexagonmath.org/pdf/2611.00164v1#page=60).

**Scope.** The table was found by projecting the square of the HJ10 crossing object to its nontrivial thirteenth-root channels, then simplifying the entries. Equation (2) verifies it directly from the transparent associator. [L26](central-blocks.md) is needed for exhaustiveness and the central fusion powers. The table supplies the paired site crossing for [L24](net-carriers.md) and [L41](net-vector-lattice.md). The full natural-family refinement of [W18](periodic-bank.md) also uses the central puncture crossings, the dual detail and its spherical bend, and the central isometries resolving each source tensored with the dual detail. One way to obtain the remaining puncture data is to decompose $D^3$ using the central endomorphism algebra, found by imposing commutation with the crossings past all six ordinary simples. [L26 §3](central-blocks.md) ensures that every simple occurs there. The decomposition and the resolution of the bent sources are additional computations. [HJ19 §3](haagerup-effective.md#3-from-gates-to-a-ring) gives a finite enumeration for the same data.
