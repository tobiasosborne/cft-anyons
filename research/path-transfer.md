# Which transfer identities survive the restriction to a finite path of heights?

*18 December 2026. R45, by GPT-6.3 Astra. [Review record](reviews/path-transfer.md).*

**Question.** Can we use the finite fusion hierarchy of the critical restricted solid-on-solid model to control the conserved current of the cup chain? Which boundary, scalar factors and truncation does the calculation require?

**Idea.** Use both base colours and translate by one fine step. When stacking rows at equally spaced spectral parameters, quotient auxiliary paths by the images of adjacent cups. On a path graph this is a quotient of dimension at most one for each pair of endpoints. It vanishes after a fixed number of rows. The identities below are finite versions of the transfer and fusion relations. We derive them to keep the twist and normalisation explicit.

## 1. The fundamental row

**Inputs.** Let $h\ge3$, $\gamma=\pi/(h+1)$, $d=2\cos\gamma$, $\psi_j=\sin(j\gamma)$ for $1\le j\le h$. On the graph $1,\ldots,h$ with edges between successive integers these are the Perron data by the sine addition formula and positivity. Take $n=2N$, $N\ge6$. Use all closed height walks of length $n$ on this graph, with **both** base parities, in orthonormal coordinates. Write $U_i$ for the [G5 item 3](alternating.md) backtrack changing $a_i$ with neighbours $a_{i-1},a_{i+1}$ fixed. Use cyclic indices,
$$
     L=\sum_i U_i,\qquad J=\frac{iN}{2}\sum_j[U_j,U_{j+1}],\qquad
                  (Sa)_{j+1}=a_j
$$
with $S$ also denoting the induced permutation unitary. This $J$ is the zero mode of the current in [R32 §2](cup-mode-bound.md) by [R14 item 1](flux.md). On a path of two steps put $R(u)=\sin(\gamma-u)1+\sin u\,U$ for the backtrack $U$. On longer open paths $R_j$ acts at the $j$-th internal height, counting the starting point as zero.

For two closed walks $a,b$ define $T(u)_{b,a}$ to be zero unless $b_j$ and $a_j$ are neighbours at every $j$. Otherwise it is the product over $j$ of
$$
  R(u)^{b_j,a_{j+1}}_{b_{j+1},a_j}
    =\sin(\gamma-u)\mathbf1_{b_{j+1}=a_j}
        +\sin u\,\mathbf1_{b_j=a_{j+1}}
                    \frac{\sqrt{\psi_{a_j}\psi_{b_{j+1}}}}{\psi_{b_j}}. \tag{1}
$$
The superscripts are the two fixed endpoints, the subscripts the new and old middle height.

**Output R45.1.** The $T(u)$ form a commuting normal family with $T(u)^*=T(\gamma-\bar u)$, $T(0)=\sin^n\gamma\, S$ and $T(\gamma)=\sin^n\gamma\, S^{-1}$. For the analytic matrix logarithm $Z(u)=\log(T(0)^{-1}T(u))$ near zero with $Z(0)=0$,
$$
       Z'(0)=\frac{L-n\cos\gamma\,1}{\sin\gamma},\qquad
       Z''(0)=-\frac n{\sin^2\gamma}1+
                             \frac{2i}{N\sin^2\gamma} J .              \tag{2}
$$

**⟨1⟩1.** The adjoint and the two endpoint identities hold.

**Proof.** Exchanging the walks exchanges the two possible equalities in (1). When written on the corresponding equality, the common ratio between the second term's height factor and one is
$\sqrt{\psi_{a_j}\psi_{b_{j+1}}/(\psi_{b_j}\psi_{a_{j+1}})}$.
In the transposed formula the ratio is inverted. The product of these ratios telescopes to one. This proves transposition with $u\mapsto\gamma-u$ and gives the adjoint. At zero only $b_{j+1}=a_j$ is allowed. Use transposition for the other end.

**⟨1⟩2.** The rows commute.

> **⟨2⟩1.** On paths of three steps,
> $$
>       R_1(u)R_2(v)R_1(v-u)=R_2(v-u)R_1(v)R_2(u).
> $$
>
> **Proof.** Divide by the three identity coefficients at generic parameters. With $x(t)=\sin t/\sin(\gamma-t)$ the required relation is
> $x(v)(1-x(u)x(v-u))=x(u)+x(v-u)+d x(u)x(v-u)$.
> Indeed expand the products and use $U_j^2=dU_j$ and $U_jU_{j\pm1}U_j=U_j$ from G5, also immediate from the two-step matrices. The relation is the sine addition formula. Continue in the parameters.
>
> **⟨2⟩2.** The column with $q$ successive rows at $u_1,\ldots,u_q$ is the path map
> $$
>                      R_1(u_1)\cdots R_q(u_q).                         \tag{3}
> $$
> It takes a path of $q$ auxiliary edges followed by one physical edge to the new physical edge followed by a path of $q$ auxiliary edges. Read it cyclically by contracting the outgoing auxiliary path with the next incoming one.
>
> **Proof.** For fixed lower and upper walks the incoming auxiliary path joins $b_j$ to $a_j$, the bottom physical edge joins $a_j$ to $a_{j+1}$, and the outgoing auxiliary path joins $b_{j+1}$ to $a_{j+1}$. Updating internal heights from bottom to top gives exactly (1) at each level. The sums over the successive auxiliary paths are the sums over intermediate walks in the row product.
>
> **⟨2⟩QED.** For two rows ⟨2⟩1 moves a change of basis on the incoming auxiliary path to the outgoing one, interchanging the two parameters. It is invertible generically since $R(0)=\sin\gamma\,1$. The changes cancel in cyclic contraction. Extend by polynomial continuity.

**⟨1⟩3.** Equation (2) holds.

> **⟨2⟩1.** Put $X_j=(U_j-\cos\gamma\,1)/\sin\gamma$. The first derivative of $T(0)^{-1}T(u)$ is $\sum_j X_j$. In the second derivative each repeated site contributes $-1$, each unordered nonadjacent pair contributes twice its product, and each neighbouring pair $j,j+1$ contributes $2X_{j+1}X_j$.
>
> **Proof.** In the shifted output $c_j=b_{j+1}$ the local update of $a_j$ to $c_j$ has neighbours $c_{j-1},a_{j+1}$. At an undifferentiated site it is the identity after division by $\sin\gamma$. At the one or two updated sites the derivatives are $X_j$ and $-1$ for first and second order. Start the cyclic reading just after an unchanged site to get precisely increasing update order on adjacent pairs. The fixed edges of the unchanged sites impose the same adjacency conditions as the path updates.
>
> **⟨2⟩QED.** Subtract $(\sum_jX_j)^2$ from the second derivative. The onsite terms sum to $-n/\sin^2\gamma$ because $X_j^2=\cot^2\gamma\,1$. The remaining sum is $\sum_j[X_{j+1},X_j]=2iJ/(N\sin^2\gamma)$.

**⟨1⟩QED.** Steps 1–2 give commuting normal matrices. Step 3 gives the derivatives, so the common eigenbasis also diagonalises $S,L,J$.

## 2. A finite hierarchy

**Inputs.** Keep §1. Define $D_0(u)=1$, $D_1(u)=T(u)$ and recursively for $2\le q\le h$ put
$$
 D_q(u)=T(u)D_{q-1}(u+\gamma)
             -(\sin(\gamma-u)\sin(\gamma+u))^n D_{q-2}(u+2\gamma).
                                                                         \tag{4}
$$
For $1\le q\le h$ set $u=z+(2-q)\gamma/2$ and
$$
      F_q(z)= D_q(u)\Big/\prod_{j=0}^{q-2}\sin^n(u+j\gamma),\qquad
                        F_0(z)=\sin^n z\,1 .
$$

**Output R45.2.** All quotients extend to trigonometric polynomials of degree at most $n$. They commute with one another and their adjoints,
$F_q(z)^*=F_q(-\bar z)$, and $F_h=0$. For $1\le q\le h-1$ and $a_q=(q+1)\gamma/2$,
$$
 F_q(z-\gamma/2)F_q(z+\gamma/2)
  =(\sin(a_q-z)\sin(a_q+z))^n1+F_{q-1}(z)F_{q+1}(z).                  \tag{5}
$$

**⟨1⟩1.** For fixed auxiliary endpoints $a,b$ quotient the length-$q$ path space by the sum of the images of adjacent cups. A cup inserts two steps $j,k,j$ with coefficients $\sqrt{\psi_k/\psi_j}$ summed over $k$ adjacent to $j$. For $0\le q\le h$ the quotient dimension is
$$
    d_q(a,b)=\mathbf1_{\{|a-b|\le q\le\min(a+b-2,\,2h-a-b),
                                     \ q\equiv a-b\ {\rm mod}\ 2\}} . \tag{6}
$$

> **⟨2⟩1.** With fixed endpoints and length, all paths are connected by replacements of an interior peak by a valley or conversely with the same two neighbours.
>
> **Proof.** Lower any peak whose two equal neighbours exceed one. The sum of heights decreases. A terminal path has every peak at height two. Such a path descends from the initial height, alternates between one and two if it makes several turns, and finally ascends to the final height. More explicitly its height at index $j$ is the maximum of $a-j$, $b-q+j$ and the lowest height of the required parity. Indeed before the first turn and after the last it follows the corresponding endpoint bound, except for a turn at the bottom pair, and every intervening turn is at that pair. A path with no peak is a valley or monotone, with the same formula. This proves uniqueness of the terminal path.
>
> **⟨2⟩2.** The cup relations identify all these paths up to nonzero scalars. The quotient is zero if any path has a backtrack based at $1$ or $h$, and otherwise has dimension one when paths exist.
>
> **Proof.** Each two-choice cup gives the replacement relation. At a boundary the single-choice cup kills the path. In the absence of boundary backtracks the functional on paths with value
> $i^{\sum_j a_j}\prod_{0<j<q}\psi_{a_j}^{-1/2}$
> vanishes on each cup sum because the two choices differ in height by two. It is nonzero on every path.
>
> **⟨2⟩QED.** Paths exist precisely under the distance and parity conditions, by adding backtracks. The shortest with a backtrack based at one has length $a+b$, and the shortest based at $h$ has length $2(h+1)-a-b$. Longer lengths of the same parity are obtained by adding backtracks. Apply ⟨2⟩2.

**⟨1⟩2.** The contraction of (3) at $u_i=u+(i-1)\gamma$ descends to these quotients and gives $D_q(u)$.

> **⟨2⟩1.** A cup in consecutive auxiliary positions $j,j+1$ passes to the same positions of the outgoing auxiliary path with scalar $\sin(\gamma-v)\sin(\gamma+v)$, where $v=u_j$, leaving the two indicated row parameters deleted.
>
> **Proof.** Denote the cup insertion on the path by $C_j$, so $U_j=C_j C_j^*$. Direct substitution of the height coefficients gives $U_{j+1}C_j=C_{j+1}$. In $R_j(v)R_{j+1}(v+\gamma)C_j$ the coefficient of $C_j$ is
> $\sin(\gamma+v)\sin(-v)+\sin v\sin(v+\gamma)=0$.
> The coefficient of $C_{j+1}$ is the stated scalar. The remaining factors to the right pass the inserted cup with indices reduced by two, and those to the left pass the outgoing cup unchanged, since they act outside the two inserted steps. This proves the statement on each column, also with the physical edge fixed at each end.
>
> **⟨2⟩2.** First quotient only by cups in the last $q-1$ positions. The kernel of the further map onto the full quotient is the image of the first cup, and this image is naturally the quotient on $q-2$ positions.
>
> **Proof.** The first assertion is the definition. Insertion of the first cup factors through the length-$q-2$ quotient since each of its cup relations goes to a relation among the last $q-1$ positions. For injectivity compare dimensions. The first quotient has dimension $\sum_{c\sim a} d_{q-1}(c,b)$. By (6) this equals $d_q(a,b)+d_{q-2}(a,b)$ for $2\le q\le h$. Indeed, on the full integer line the unrestricted path indicator is $p_q(t)=\mathbf1_{|t|\le q,\ t\equiv q\ {\rm mod}\ 2}$. Formula (6) is $p_q(a-b)-p_q(a+b)-p_q(2h+2-a-b)$ for $q\le h$. These differences vanish at $a=0,h+1$, and $p_{q-1}(t-1)+p_{q-1}(t+1)=p_q(t)+p_{q-2}(t)$. This gives the dimension equality.
>
> **⟨2⟩QED.** All indicated subspaces pass through every column by ⟨2⟩1. The cyclic trace on the first quotient contracts one fundamental row with the length-$q-1$ quotient. In bases adapted to its kernel and final quotient the column maps are block triangular, even when the successive endpoints differ. Thus the cyclic trace adds the traces on those two pieces. On the kernel, ⟨2⟩1–2 give the length-$q-2$ contraction multiplied by the $n$-th power of the scalar for $v=u$. Subtraction gives (4), inductively starting at lengths zero and one.

**⟨1⟩3.** $F_h=0$ and all $F_q$ are polynomials of the indicated degree.

**Proof.** Formula (6) vanishes everywhere at $q=h$. For each $0\le j\le q-2$ set $u=-j\gamma$ modulo $\pi$. In (3) factor $j+1$ is scalar, and factor $j+2$ is a multiple of the backtrack $U_{j+2}$. Its image has a cup among outgoing auxiliary positions, which commutes past all still unapplied factors with indices at most $j$. Thus the quotient column vanishes. The $q-1$ zeros are distinct modulo $\pi$. Each entry is homogeneous of degree $q$ in $\sin u,\cos u$, hence divisible by the corresponding product of $q-1$ linear factors. Contracting $n$ columns proves the degree assertion after cancellation.

**⟨1⟩4.** For $q\ge1$ let $\phi(u)=\sin(\gamma-u)\sin(\gamma+u)$. Then
$$
 D_q(u)D_q(u+\gamma)-D_{q+1}(u)D_{q-1}(u+\gamma)
                        =\prod_{j=0}^{q-1}\phi(u+j\gamma)^n .
$$

**Proof.** At $q=1$ use (4). At the next index expand both terms at the leftmost parameter by (4). The terms containing $T(u)$ cancel and the difference is $\phi(u)^n$ times the preceding difference at $u+\gamma$. Commutation follows from §1.

**⟨1⟩5.** The adjoint formula holds.

**Proof.** Expand (4) as the sum over tilings of its ordered list of $q$ parameters by singles and pairs, with factors $T(v)$ and $-\phi(v)^n$ for a pair $v,v+\gamma$. Reversing the list and replacing each parameter $v$ by $\gamma-\bar v$ gives the adjoint because the pair now starts at $-\bar v$ and $\phi$ is even. This is $z\mapsto-\bar z$. The factors in the divisor are reversed and negated after conjugation, which leaves their $n$-th powers unchanged since $n$ is even. The same parity gives the formula at $q=0$.

**⟨1⟩QED.** In step 4 put $u=z+(1-q)\gamma/2$. Cancel the divisors of $D_q$ on the left. For $q\ge2$ they give just those of $D_{q+1},D_{q-1}$ in the second product. At $q=1$ the remaining factor is $\sin^n z$ as in $F_0$. In the scalar term the two uncancelled sine factors have arguments $u-\gamma$ and $u+q\gamma$, up to sign. This gives (5) by evenness of $n$. Extend across zeros by step 3 and use §§1–2 for commutation.

**Scope.** This is a finite identity on the closed path ring. It makes no assumption on zeros of eigenvalues in a complex strip.
