# Can we run the order-four trial with positive path weights?

*18 December 2026. PR32, by GPT-6.3 Astra. [Review](../reviews/reconstruction/four-arms.md).*

We give the local update of [PR20](cut-bonds.md) on the four-arm graph and identify the odd test of [PR31](closed-test.md) with an ordinary permutation of the arms. There is a time-reversal symmetry. Nevertheless, for every nonzero real contrast in the first excess, phases on the individual paths cannot make the Hamiltonian real. The obstruction already occurs with every block endpoint next to the central vertex.

## 1. The local matrix

**Inputs.** Use the $3^{\mathbb Z_4}$ Q-system of [PR19 §2](testbed.md#2-finite-inputs) and [PR25 §1](strong-channel.md#1-the-two-compressed-bonds) with the endomorphism conventions of [Grossman–Izumi, (2.18)–(2.22), pp. 13–14](https://arxiv.org/pdf/1501.07679#page=13) and the matrices of [Izumi, Theorem 9.2, p. 58](https://arxiv.org/pdf/1609.07604#page=58). Use
$$
 d=2+\sqrt5,\qquad \delta=\sqrt{d+1},\qquad k=(d-1)^{-1},
 \qquad z=-(d-1)/2\ \pm i\sqrt{(d-1)/2}.
$$
Here $k$ is a scalar. Denote the order-two central lift in PR29 by $\kappa$ instead. Keep all arm indices modulo four. The tip $a_i=\alpha_i$ and the inner even vertex $b_i=r_i=\alpha_i\rho$ are joined via the odd vertex $l_i$. The other odd vertex $o$ is adjacent to all $b_i$. Weights at $a_i,l_i,b_i,o$ are respectively $1,\delta,d,\delta(d-1)$ by the Perron equation. Work in the positive backtrack basis of [G5 §2](../alternating.md#2-results) on ordinary closed paths, at all large even blocked lengths. Each $Y=1\oplus\rho$ takes two steps. The new operator in one four-step block $Y^2$ is
$$
          Z=p_{r_2}-f_4/3,\qquad f_4=p_{r_1}+p_{r_2}+p_{r_3}.
$$
Compute $f_4$ as the common kernel projection of the three internal cups, by PR19 §3. Label the two-step path vectors by their intermediate vertex, with endpoints fixed. Use
$$
      h_{ii}=\big(|o\rangle-\sqrt{d-1}|l_i\rangle\big)/\sqrt d,
             \qquad h_{ij}=|o\rangle\quad(i\ne j)
$$
from $b_i$ to $b_j$. For four steps from $b_i$ to $b_{i+c}$ write
$$
 H_j=h_{i,i+j}\otimes h_{i+j,i+c}\quad (0\le j<4)
$$
for concatenation at intermediate height $b_{i+j}$. When $c=0$ add $H_*=$ the unique path through $a_i$.

**Output PR32.1.** On each $b_i$ to $b_{i+c}$ block, $p_{r_2}$ is the orthogonal projection onto the unit vector with the following coefficients on $H_0,H_1,H_2,H_3$, plus $H_*/\sqrt d$ for $c=0$.
$$
\begin{array}{c|c}
 c & \text{coefficients divided by }k\\ \hline
 0&(-1,-1,d-2,-1)\\
 1&(-\bar z,\bar z,z/\sqrt d,-z/\sqrt d)\\
 2&(1,-\bar z^2/\sqrt d,1,-z^2/\sqrt d)\\
 3&(-z,-\bar z/\sqrt d,\bar z/\sqrt d,z)
\end{array}                                                           \tag{1}
$$
With a tip as one endpoint the projection is zero except on $a_i$ to $b_{i+2}$ or its reverse, where it is the identity on the unique path. The ordinary height involution $U$ of PR29 (3) adds two to every arm index and fixes $o$.

**⟨1⟩1.** The $H$ list is an orthonormal basis for the $\rho\rho$ part with both endpoints as stated.

**Proof.** The projection onto the unit in $Y$ is the internal fine cup divided by $\delta$. Its vector at $b_i$ on returning paths is $(|l_i\rangle+\sqrt{d-1}|o\rangle)/\sqrt d$ by G5. Its complement gives the specified $h_{ii}$. At distinct endpoints all steps are in $\rho$. The only other possible intermediate even vertex is $a_i$ for $c=0$, with both steps nonreturning. Different intermediate vertices give orthogonal subspaces.

**⟨1⟩2.** In an algebraic basis for the same space the right pair channel $r_g$ has coordinates on the four ordinary indices
$$
   W_{jg}^{c}=\epsilon_{-g}(j+2g)\epsilon_{-g}(j+2g+c)
                       A_g(j+g,c)                                  \tag{2}
$$
and for $c=0$ also the extra coordinate $1/\sqrt d$ at $*$. For $c=0$ the right pair channel $1$ has coordinates $1/\sqrt d$ on the ordinary indices and $1/d$ at $*$.

> **⟨2⟩1.** Apply $\alpha_{-i}$ to the block and work from $b_0=\rho$ to $r_c$ through $\rho^2$. The algebraic basis is $t_jt_{j+c}$ and, at $c=0$, $s$. It differs from step 1 only by phases.
>
> **Proof.** For the first $\rho$ the isometry into $\rho^2$ is $t_j$. For the next one use $\alpha_j(t_{c-j})=\epsilon_j(c-j)t_{c+j}$ into $\alpha_j\rho^2$. Dropping a sign gives the claimed basis. In the unit intermediate channel use $s$. Each path through a fixed intermediate vertex is a single line by step 1. All comparisons use isometries, with the same final simple object, so the common trace normalisation does not change the unitary change of basis.
>
> **⟨2⟩QED.** The right association has vector $\rho(t_g)\alpha_{-g}(t_{c+g})$. Apply $\alpha_{-g}$ to the product of (2.20) of Grossman–Izumi with $t_{c+g}$ on the right. The surviving sum is over $p$ with factor $A_g(p,c)t_{g+p}t_{g+p+c}$. Equation (2.18) sends its two indices to $j=p-g$ and $j+c$, with the displayed signs. The term in $s$ occurs just at $c=0$. For right channel $1$ expand $\rho(s)$ by (2.19).

**⟨1⟩3.** For $c\ne0$ multiply each ordinary row of (2) by $\overline{A_0(j,c)}/|A_0(j,c)|$ to pass to the path basis, up to a common phase.

**Proof.** By PR25.1 step 2 the compression of the middle cup $U_2$ to $\rho\rho$ is $(d/\delta)p_1+((d-1)/\delta)p_{r_0}$ there, with the first projection absent for $c\ne0$. All its entries in step 1 are strictly positive. Indeed only the path with both intermediate odd vertices $o$ contributes to each $H_j$ in this middle backtrack, and it has positive coefficient. The $l_i$ and $l_{i+c}$ choices cannot coincide. Thus the column $g=0$ must have one common phase. All entries $A_0(j,c)$ are nonzero. This fixes the row phases as claimed.

**⟨1⟩4.** For $c=0$ no relative row phases are needed.

**Proof.** In the algebraic basis, (2.22) gives $W_{jg}^0=\mathbf1_{j=-g}-k$. Use the two compressed projections of step 3. In $\delta U_2$ compressed to this basis the $*,0$ entry is $(d-1)/\sqrt d$, and the $0,j$ entries for $j\ne0$ equal $k$. All are positive. In the path basis the $*,0$ entry connects through the two $l_i$ vertices with positive product coefficient. The $0,j$ entries connect through two $o$ vertices with positive coefficient as well. Positivity on these edges fixes every relative phase.

**⟨1⟩5.** The column $g=2$ gives (1).

**Proof.** Its sign in (2) is $(-1)^c$. Before row adjustment, the $g=0,2$ columns for nonzero $c$, divided by $k$, are respectively
$$
\begin{array}{c|c|c}
 1 &(-1,-1,\bar z,-\bar z)&(\bar z,-\bar z,1,1)\\
 2 &(-1,z,-1,\bar z)&(-1,-\bar z,-1,-z)\\
 3 &(-1,-z,z,-1)&(z,1,1,-z).
\end{array}
$$
These are columns $c$ of $A_0,A_2$ with the row shift and sign in (2). Apply step 3 and $|z|^2=d$. At $c=0$ use step 4. The tip cases follow from $a_i r_2=b_{i+2}$ and $b_j r_2=a_{j-2}+\sum r_g$ with the graph distances from a tip.

**⟨1⟩6.** The ordinary order-two tube acts by the stated permutation.

> **⟨2⟩1.** The bases for the fine edges can be chosen equivariantly under left multiplication by $\alpha_2$.
>
> **Proof.** It exchanges the even labels by addition of two, fixes the unique four-valent odd vertex and permutes the degree-two odd vertices accordingly, by the edges of the graph. Use the order-two group law of the endomorphism realisation on the even part. Choose unitary identifications on exchanged odd objects in inverse pairs, after applying left multiplication. On the fixed simple odd object the square of a chosen identification is a scalar phase, removed by a square root. Thus translating twice is the identity with the chosen identifications. The fine edges occur in free pairs since each has an even end. Choose one basis isometry and translate to the other. The reversed bases in G5 transform with them by the partial trace formula and equality of the dimensions.
>
> **⟨2⟩QED.** In [L3 item 5](../tube-paths.md#2-results) the tube of side $\alpha_2$ with unit seam and identity coupon has just one isometry for each output height, with dimension ratio one. It acts by left multiplication on the path isometries. Adjacent identifications cancel in the composition along the path and the last one cancels the first at the cut. In the chosen bases the action is the stated permutation. Changing any fine edge phases multiplies a closed tree walk by one since each edge occurs equally often in both directions and the reverse phase is conjugated by G5.

**⟨1⟩QED.** Combine steps 1–6. The $\rho\rho$ subspace contains every $r_g$ with $g\ne0$ in the right pair $Y^2$ by [PR19 §3](testbed.md#3-first-whole-cell-interactions). The calculated rank-one matrices therefore act by zero on the omitted directions.

## 2. A phase obstruction at every nonzero field

**Inputs.** Keep §1. More generally on disjoint four-step blocks use the extra heat term $D=\sum_{g=1}^3 x_g p_{r_g}$ for any real coefficients with $x_1+x_2+x_3=0$. Denote the full heat generator by $L=\sum U_i+\sum D_j$, up to a scalar. The question concerns the path basis of G5 with an arbitrary diagonal unitary on the full ring. No change mixing different paths is tested.

**Output PR32.2.** If the coefficients are not all zero, no such diagonal unitary makes $L$ real. In particular it cannot give entrywise nonnegative heat at all sufficiently short positive times.

**⟨1⟩1.** Restrict attention to walks with every odd vertex equal to $o$ and every even vertex of type $b$. For a middle-height change $b_l\leftrightarrow b_m$ in one block, the entries for all choices of the two outer heights must lie on a common real line through the origin if $L$ can be made real by phases.

**Proof.** A change of an outer height alone has strictly positive entry $B=d/(\delta(d-1))$ by G5. It is the fine cup between blocks. Terms $D_j$ fix both block endpoints. Thus the phases of any two configurations differing by such a change must be equal modulo $\pi$. Change the two endpoints independently, keeping all other vertices fixed, on each of the two sides of the middle transition. These paths exist because every $b$ is adjacent to $o$. Hence the ratio of the two phases is fixed modulo sign independently of the endpoints. The only contributions changing the middle height alone are its cup with entry $B$ and the extra term on this block.

**⟨1⟩2.** With equal outer heights $b_i$ and $l,m\ne i$ distinct, the middle entry is
$$
             B+k x_g,\qquad
             \{g,i-l,i-m\}=\{1,2,3\}.
$$

**Proof.** Both central paths are $H_{l-i},H_{m-i}$. Insert the columns of §1 step 4. In the sum weighted by $x$ the constant terms cancel and the two linear terms give $-k(x_{i-l}+x_{i-m})=k x_g$.

**⟨1⟩3.** If the phases exist then $x_1=x_3$.

**Proof.** Take $(l,m)=(0,1)$ and outer indices $(0,1)$. For these endpoints, compression to central paths multiplies the $H_0,H_1$ entry by $1/d$. The row phases in §1 step 3 coincide for these two rows. In (2) the product of row zero with the conjugate of row one is real for $g=0,2$ by the two columns in §1 step 5. For $g=1$ the two entries are real signs times $k$ and $k\bar z$ by Izumi's $A_1$. Thus its product has nonzero imaginary part. By unitarity the imaginary contribution for $g=3$ is its negative. If $x_1\ne x_3$ this gives a nonreal entry. But the equal outer choices $i=2,3$ give $B+kx_3,B+kx_1$ in some order by step 2. At least one of these real entries is nonzero, contradicting step 1.

**⟨1⟩4.** When $x_1=x_3=x$ and $x_2=-2x$ with $x\ne0$, both middle changes $(0,1)$ and $(0,2)$ have a nonreal entry for some outer heights.

> **⟨2⟩1.** For unequal outer indices $(0,c)$ the extra matrix on the $H$ list is
> $$
>             x(1-P_0)-3x P_2 ,
> $$
> where $P_0,P_2$ are the right pair projections from §1 steps 3 and 5.
>
> **Proof.** The list resolves the four right channels for these endpoints. Add the coefficients, using $x_2=-2x$. The adjusted $P_0$ is real by step 3.
>
> **⟨2⟩QED.** For the change $(0,1)$ take $c=2$. In (1) the first coordinate times the conjugate of the second is $-k^2 z^2/\sqrt d$. For $(0,2)$ take $c=1$. The corresponding product is $-k^2\bar z^2/\sqrt d$. Both have nonzero imaginary part. Passing to central paths multiplies by positive factors since the $o$ coefficients of the $h$ vectors are positive. Use ⟨2⟩1 and the real cup.

**⟨1⟩QED.** With the same equal outer index $i=3$, the changes $(0,1)$ and $(0,2)$ have real entries $B+kx$ and $B-2kx$ respectively by step 2. They cannot both vanish. Apply steps 1, 3 and 4. Real heat for all sufficiently short times in a fixed basis would have real derivative at zero, completing the proof.

## 3. Time reversal

**Inputs.** Use the original PR20 trial $x_1=x_3=-\lambda/3$, $x_2=2\lambda/3$, at any fixed real field. Take the energy modes of [PR1 §§1, 3](principle.md#3-one-positive-time-comparison).

**Output PR32.3.** Complex conjugation of the path coefficients followed by reversing the arm indices $i\mapsto-i$ gives an antiunitary involution fixing each local energy density and commuting with $U$. On any reconstruction satisfying PR31 the two ray central charges are equal.

**⟨1⟩1.** The involution fixes the local densities.

**Proof.** The graph permutation preserves the positive Perron weights. All cups and $f_4$ are real and invariant under the permutation. In (1), replacing $(c,j)$ by $(-c,-j)$ conjugates the corresponding coefficient. The tip cases and $H_*$ are invariant. Thus the joint antiunitary fixes $Z$ as well. It commutes with addition by two on the arms.

**⟨1⟩QED.** Under [PR31](closed-test.md) the closed ground line is simple and the word heat and modes on this line's orbit agree with the unit-puncture actions by L3. The involution exchanges $E_{2,n},E_{-2,n}$ and commutes with heat. Thus the damped vacuum norms in [PR1 (7)](principle.md#3-one-positive-time-comparison) agree at each sufficiently large size. The common time scale gives equality on every extraction.

**Scope.** The phase obstruction rules out a diagonal choice of phases on the supplied path basis. It leaves the positive cuts of PR20 intact. Neither part gives a gap estimate at fixed nonzero field.
