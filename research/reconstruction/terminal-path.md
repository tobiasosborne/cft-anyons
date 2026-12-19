# How cheaply can a Haagerup line carrying $b$ enter the oriented chain?

*19 December 2026. PR84, by GPT-6.3 Astra. Proposed.*

**A bounded energy in scaled units.** The exchange in [PR76 §3](interaction-rigidity.md#3-equal-weights-and-the-path-on-the-whole-orientation) allows an explicit path for **two copies** of $b$. It works at equal and unequal weights. The auxiliary multiplicity belongs to a trial vector. The physical site, couplings and time scale are unchanged.

The end of the path has a trivial column on an ordinary unit, as required in [PR83 §2](auxiliary-twist.md#2-a-terminal-unit). We do not continue the crossing to a second object of the centre. This is important both for the construction and for the scope of the conclusion. There is no lower energy estimate here.

## 1. Reducing the two unitarities

**Inputs.** Use the actual $\mathcal H_3$ associator, transparent gauge, fusion rules and crossing of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table). Let $g_i=\alpha^i$, $r_i=g_i\rho$, $d=(3+\sqrt{13})/2$, and write $A$ for the HJ10 associator table and $C$ for its last three-by-three crossing table. Let
$$
      B=Fb=1\oplus r_0\oplus r_1\oplus r_2,\qquad X=B\oplus B .
$$
Here $b$ is the unique central simple of dimension $d^2$ of [L26 §3](../central-blocks.md#3-haagerup). Use the two unitarities of [PR73 (1)](noninvertible-twist.md#1-transport-and-the-norm-of-the-selected-component) for $X\rho\to\rho X$. Indices of the $r_i$ are taken modulo three. Label a matrix entry by its input summand first and its output summand second, including the copy indices.

Take a real-linear map $Q:\mathbb R^3\to M_2(\mathbb C)$ given by
$$
 Q(x)=\begin{pmatrix}x_1+i x_2&x_3\\-x_3&x_1-i x_2\end{pmatrix},
 \qquad Q(x)^*Q(x)=Q(x)Q(x)^*=|x|^2 I_2 .
$$
Use vectors $g,a_0,a_1,a_2,b_0,b_1,b_2\in\mathbb R^3$ and real directions $(p_l,q_l)$, $l=0,1,2$. Define three rows of vectors
$$
 (m_{l0},m_{l1},m_{l2})=
       \tfrac13\big((a_l,a_l,a_l)
                       +(2p_l,-p_l+3q_l,-p_l-3q_l)b_l\big).        \tag{1}
$$
In this formula a scalar triple multiplying a vector denotes the three separate scalar multiples. Define the real map on ten coordinates, acting componentwise, by
$$
 \widetilde g=d^{-1}g+\sum_k m_{k0},\qquad
 \widetilde m_{lj}=\mathbf1_{j=0}d^{-1}g+
                                \sum_k A_{j,k+l}m_{kj}.            \tag{2}
$$

**Output PR84.1.** Suppose $(g,m)$ is fixed by (2) and
$$
 |g|=|a_1|=|a_2|=1,\qquad (p_l^2+3q_l^2)|b_l|^2=1,\qquad |a_0|\le1. \tag{3}
$$
There is an admissible crossing on $\rho$. At total $g_i$ use $Q(g)$ on the single allowed pair of ordinary summands. At total $r_l$ use $Q(m_{l,i+j})$ from $r_i$ to $r_j$. Only $r_0$ has further rows and columns for the ordinary unit in $B$, called the vacancy. Between it and each $r_i$ in either order use $\sqrt{1-|a_0|^2}\,I_2/\sqrt3$. On the vacancy itself use $-Q(a_0)^*$.

**⟨1⟩1.** These blocks are unitary in the forward direction.

> **⟨2⟩1.** The three occupied labels at $r_l$ split into their constant direction and its orthogonal complement. On the constant direction the occupied block acts by $Q(a_l)$. On the complement it is unitary.
>
> **Proof.** By (1) the real matrix of the $b_l$ coefficients has entry indexed by $i+j$ from the triple $(2p_l,-p_l+3q_l,-p_l-3q_l)/3$. Its row sums vanish. The diagonal of its square is $2(p_l^2+3q_l^2)/3$ and the off-diagonal entries are $-(p_l^2+3q_l^2)/3$. Use (3) and the displayed identity for $Q$.
>
> **⟨2⟩QED.** The two remaining constant blocks at $l=1,2$ and the invertible totals are unitary by (3). At $l=0$ the vacancy and the constant direction give the matrix
> $$
>        \begin{pmatrix}-Q(a_0)^*&\sqrt{1-|a_0|^2}\,I_2\\
>                    \sqrt{1-|a_0|^2}\,I_2&Q(a_0)\end{pmatrix}.
> $$
> Its product with its adjoint is the identity.

**⟨1⟩2.** On bending $X$ the coefficients before the full matrix transpose are transformed by (2), with all entries involving the vacancy unchanged.

> **⟨2⟩1.** For ordinary summands $i,j$ of $B$ the contribution from total $t$ to total $v$ is
> $$
>                   \sqrt{d_t/d_v}\,F(i,\rho,j;\rho,t,v) .
> $$
> The new arrow runs from the dual of $j$ to the dual of $i$ and transposes the copy indices.
>
> **Proof.** This is the tree calculation of [PR75.1 step 1](biunitary-path.md#1-the-two-orientations-of-a-crossing), repeated here to specify the multiplicities. Use the same cup on both sides for each self-dual simple $i$, namely $\sqrt{d_i}$ times the unit-channel inclusion. Both conjugate equations hold by $F(i,i,i;i,1,1)=1/d_i$ in HJ10. Use the direct sum cups pairing matching copies. In the $i,i,\rho,j$ tree the first cup and recoupling give $\sqrt{d_i}F(i,i,v;v,1,\rho)$. Recouple the inner $i(\rho j)_v$ to $(i\rho)_t j$ by the real orthogonal associator and apply the entry of the crossing. Recouple to the last cap with factor $F(\rho,j,j;\rho,t,1)\sqrt{d_j}$. The first and last factors are $\sqrt{d/d_v}$ and $\sqrt{d_t/d}$ by HJ10. This gives the stated coefficient. The bend is complex linear.
>
> **⟨2⟩2.** With either ordinary summand the unit, both totals must be $r_0$ and the coefficient is one. On $r_i,r_j$, for both totals noninvertible, the coefficient from $r_k$ to $r_l$ is $A_{i+j,k+l}$.
>
> **Proof.** Use HJ10 and $A_{-i-j,k+l-i-j}=A_{i+j,k+l}$ by the three rows of that table. An invertible total can occur only for $i+j=0$. From one invertible total to itself the coefficient is $1/d$, from it to a noninvertible total $1/d$, and in the opposite direction one, by ⟨2⟩1.
>
> **⟨2⟩QED.** Collect the terms in each total and use real linearity of $Q$. The matching-copy cups account for the ordinary transpose on the entire block, including its two-dimensional entries.

**⟨1⟩QED.** By the fixed equations the bent blocks are transposes of unitary matrices from step 1. Thus both unitarities hold. In particular no condition of being real is imposed on the two-dimensional entries.

## 2. A path from two copies of $b$ to a preserved vacancy

**Inputs.** Keep §1. The certificate uses only polynomials over $\mathbb Q(s,v)$ with $s=\sqrt{13}$ and $v=\sqrt{6+6s}$ in their positive embeddings. The [exact calculation](../../scripts/auxiliary_twist_certificate.py) and [test](../../tests/test_auxiliary_twist.py) use standard Python and [HJ10 arithmetic](../../scripts/haagerup_overlap.py). Run `python3 -B -m scripts.auxiliary_twist_certificate` from the repository root.

For $l=0,1,2$ put
$$
 h_l=(3C_{l0}-\textstyle\sum_j C_{lj})/2,\qquad k_l=(C_{l1}-C_{l2})/2 .
$$
Use the following linear polynomials in $t\ge0$:
$$
\begin{array}{c|cc}
 l&p_l&q_l\\\hline
 0&h_0-2t k_0/3&(1+t)k_0\\
 1&(1+t)h_1&k_1+2t h_1/5\\
 2&(1+t)h_2&k_2-t h_2/4
\end{array}                                                       \tag{4}
$$

**Output PR84.2.** There is a Lipschitz path on $X\rho$ obeying both unitarities from the crossing of $b\oplus b$ to a crossing with trivial action on both copies of the vacancy. The first part uses (1)–(4) up to the unique positive zero $t_*$ of the polynomial $R$ below. A final short path acts on the vacancy block alone.

**⟨1⟩1.** The following finite systems give the certificate. Write $e=(g,a_1,a_2)^\mathsf{t}$ and use ordinary real linear combinations of its three vectors.

> **⟨2⟩1.** Take the coefficient matrix of $(\widetilde g-g,\widetilde m_{00}-m_{00},\widetilde m_{01}-m_{01},\widetilde m_{02}-m_{02})$ in the ordered variables $(g,a_1,a_2,a_0,b_0,b_1,b_2)$, using (1)–(2) and (4). Write it as $[J\mid H]$. Put
> $$
>   D=\det H,\qquad
>             \begin{pmatrix}A_0\\B_0\\B_1\\B_2\end{pmatrix}
>                     =-\operatorname{adj}(H)J .
> $$
> Here $A_0,B_l$ denote three-entry rows. For $D\ne0$ the assignments $a_0=A_0 e/D$, $b_l=B_l e/D$ solve **all ten** fixed equations.
>
> **Proof.** Cramer's rule solves the four displayed equations. For the other six the exact check in `path_data` takes the three columns of the seven-by-three polynomial matrix with top $D I_3$ and bottom $-\operatorname{adj}(H)J$, substitutes each in (1), and obtains zero coefficients in every difference in (2). Equivalently, (2) squares to identity and has trace two by substituting the HJ10 table, so its fixed equations have rank four. Invertibility of $H$ makes the chosen four independent.
>
> **⟨2⟩2.** Form the three-by-three matrix $F$ and column $w$ with row $l=0,1,2$ and column pairs $12,13,23$ in that order. Write $E_l=p_l^2+3q_l^2$ and use one-based coordinates on each row $B_l$:
> $$
> F_{l,ij}=2E_l B_{li} B_{lj},\quad
> w_l=D^2-E_l B_l B_l^\mathsf t,\quad
> W=\det F,\quad (x,y,z)^\mathsf t=\operatorname{adj}(F)w.
> $$
> For $DW\ne0$ the three shape norms in (3) hold if the three vectors in $e$ have Gram matrix $G/W$, where
> $$
>                 G=\begin{pmatrix}W&x&y\\x&W&z\\y&z&W\end{pmatrix}.
> $$
>
> **Proof.** Expanding $E_l|B_l e|^2=D^2$ for three unit vectors gives $F$ times the three off-diagonal inner products equal to $w$. Use Cramer's rule.
>
> **⟨2⟩QED.** Put $U=W^2-x^2$, $V=\det G$, $R=D^2W-A_0 G A_0^\mathsf t$. The first two test positive definiteness with $W>0$. The last is the numerator of $1-|a_0|^2$ with denominator $D^2W$. These are the only remaining inequalities of (3).

**⟨1⟩2.** In increasing degree the exact coefficient signs are as follows. A count in parentheses denotes repetition.

| Polynomial | Degree | Signs |
|---|---:|---|
| $D$ | 3 | $-(4)$ |
| $W$ | 18 | $+(19)$ |
| $U$ | 36 | $0,+(36)$ |
| $V$ | 54 | $0,0,+(53)$ |
| $R$ | 24 | $+(24),-$ |

**Proof.** The finite calculation in `path_data` and `certificate` uses step 1. For reproducibility, build each column of $[J\mid H]$ by evaluating the four differences on the corresponding coordinate vector. Replace a column of $H$ by the negative column of $J$ to obtain each numerator in ⟨2⟩1, and a column of $F$ by $w$ for ⟨2⟩2. Expand each determinant along the first row and multiply polynomials by convolution. For $V$ this gives $(W^2-x^2-y^2-z^2)W+2xyz$. Reduce coefficients by $v^2=6+6s$ then $s^2=13$. In `field_sign` the sign of $a+bv$ for $a,b\in\mathbb Q(s)$ is immediate for like signs or a zero term. Otherwise it is $\operatorname{sign}(a)\operatorname{sign}(a^2-(6+6s)b^2)$. The identical comparison with $13$ decides signs in $\mathbb Q(s)$. The table is the result of these operations with rational coefficients only.

**⟨1⟩3.** At $t=0$ choose $g=a_1=a_2=(1,0,0)$. This initial condition has the required Gram matrix and gives exactly the starting crossing.

**Proof.** The HJ10 rows $C_l$ sum respectively to $d^{-2},1,1$. Use $a_0=d^{-2}g$, $b_l=g$ in (1) at zero to recover those rows times $g$. They are fixed by (2), and $h_l^2+3k_l^2=1$ by substitution. These equalities also follow from `check_bend` and the initial coefficient checks in `path_data`, which give $x(0)=y(0)=z(0)=W(0)$ and the four row sums of $-\operatorname{adj}(H)J$ at zero equal to $D(0)$ times $(d^{-2},1,1,1)$. Uniqueness in step 1 holds by step 2. The vacancy entry is $-d^{-2}I_2$, and $(1-d^{-4})/3=(11s-39)/2$ gives the positive HJ10 mixed entry squared. Since $Q(g)=I_2$ all entries act identically on the two copies.

**⟨1⟩4.** For $0<t\le t_*$ choose
$$
   g=(1,0,0),\quad
   a_1=\left(\frac{x}{W},\frac{\sqrt U}{W},0\right),\quad
   a_2=\left(\frac yW,\frac{zW-xy}{W\sqrt U},
                          \sqrt{\frac V{WU}}\right).
$$
Together with step 1 these give (3), with $|a_0|=1$ at $t=t_*$.

**Proof.** By step 2, $R(t)/t^{24}$ is strictly decreasing with negative derivative for $t>0$, from $+\infty$ to a negative constant. Thus $t_*$ exists, is unique and is simple. On the specified interval $D<0$, $W,U,V>0$, $R\ge0$. The displayed vectors are the rows of the triangular factor of $G/W$, as checked by dot products. Apply step 1.

**⟨1⟩5.** The crossing of §1 is Lipschitz on the closed interval after the substitution $t=t_*\sin^2(\pi s'/2)$ for $0\le s'\le1$.

**Proof.** At zero $U$ has a simple zero, $V$ has a double zero and $zW-xy$ vanishes by step 3. Thus the nonscalar coordinates of the vectors in step 4 are $\sqrt t$ times functions analytic at zero, with the scalar coordinates tending to one. The denominators $D,W$ never vanish. At $t_*$ the only remaining square root with a zero is the vacancy mixing, a positive analytic factor times $\sqrt{t_*-t}$ by step 4. The substitution removes both endpoint singularities. The entries have bounded derivatives up to the endpoints on this compact interval, giving the operator norm bound in the fixed finite spaces.

**⟨1⟩QED.** At $t_*$ the mixing vanishes, and the vacancy block is a unitary $U_0=-Q(a_0)^*$. Choose a Hermitian logarithm $K_0$ with $U_0=e^{iK_0}$. Append $e^{i(1-s')K_0}$, $0\le s'\le1$, on that block alone, keeping every other block fixed. The bend on this isolated block is ordinary transpose by §1 step 2. Both unitarities persist. Rescale the two pieces linearly to a single closed unit interval. Steps 3–5 give the initial value and Lipschitz property, and the tail gives the required identity.

## 3. The actual charged energy

**Inputs.** Keep §§1–2. Take [PR76 §3](interaction-rigidity.md#3-equal-weights-and-the-path-on-the-whole-orientation) with the four marked summands $\alpha_+,\rho_+,\bar\alpha_-,\rho_-$ of $u$. Put $Y=u^2$. Use the symmetric cup from [PR61 §1](interaction-seed.md#1-choosing-the-two-orientations), the ordinary central seam of A1–A2, the same $M=2N$ strands and large even $N$ in every puncture. Take the unital star algebra in $\operatorname{End}(u^2)$ generated by the one-strand summand projections on both positions and all $c_{\sigma,i}c_{\tau,j}^*$ between the four matched, oriented cups of PR76 §3. Choose any fixed Hermitian heat bond $T$ in this algebra with $S(T)\ge0$. Use [PR83.2](auxiliary-twist.md#2-a-terminal-unit) and write $L_b$ for the sum in the genuine $b$ puncture and $\Lambda$ for its counterpart's maximum in the unit puncture.

**Output PR84.3.** For some finite $L$ depending only on the chosen finite path,
$$
        0\le \Lambda-\max\operatorname{spec} L_b
                       \le \frac{8d^2\|T\|L^2}{2N-1}.                \tag{5}
$$
In particular this holds on the whole PR76 (2) family $T(a,b')$ with $a\ge1/\sqrt d$, $b'>0$, including equal weights and the unequal weights in PR76 (3). It gives a bounded energy in the units $D_N=N(\Lambda-L_b)$.

**⟨1⟩1.** The crossing of §2 on $\rho_+$, together with the unchanged crossing of $b\oplus b$ on $\alpha_+$, extends to a path of compatible crossings on $u$.

**Proof.** On each negative summand take the adjoint mate on the dual strand as in PR76.3 step 4. This preserves both unitarities, starts at the central crossing by naturality at the cup and preserves the two oriented cups of that type exactly. Taking the direct sum on the strand gives both unitarities blockwise. Each individual oriented cup passes, as does each summand projection. Hence the symmetric cup passes, and so does $T$ by closure under products and adjoints in PR83.1 step 1. The mate is a fixed real-linear operation on finite spaces and preserves the Lipschitz property up to a constant. Take $L$ to be a Lipschitz constant of the whole path on $u$.

**⟨1⟩2.** At the terminal point, either vacancy copy gives (5) of PR83.

**Proof.** Section 2 gives the identity on both vacancies for $\rho_+$. HJ10 gives the identity on the same vacancies for $\alpha_+$. The mate on the strand dual keeps these auxiliary columns and acts trivially there by the zigzag. Thus a common isometry $1\to X$ works on all four summands.

**⟨1⟩QED.** Use PR83.2 with $x=b\oplus b$ and $d_X=2d^2$. The selected sum is two identical copies of the $b$ sum. The bonds PR76 (2) are in the indicated algebra and have positive turn by PR76.4 step 1. This proves (5) with no change of the physical site or subtraction.

**Scope.** The single-copy obstruction in PR75 concerns paths from specific vacancy-preserving *central* crossings on $B$. Here the starting object is doubled, and the terminal point need only preserve one ordinary unit. The nonzero class of [PR79.2](twist-determinant.md#2-computing-the-haagerup-class) concerns a prescribed central endpoint as well. There is no assertion that the remaining summand extends to a half-braiding, or that the two-copy path to a prescribed conjugate pair of central endpoints exists. Only the initial $b$ sector survives the selection in the argument. Its bottom may still be zero or approach zero in scaled units. The trivalent bond of PR61 §5 is outside the tested algebra, and this calculation supplies no conclusion about its spectrum.
