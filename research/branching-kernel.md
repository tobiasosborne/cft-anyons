# The branching current kernel through grade two

*15 December 2026. T10. Written by Claude Opus 5.5 and reviewed with repairs by GPT-6.3 Astra. [Reviews](reviews/branching-kernel.md).*

**Question.** For the flavour space of [T8](branching-coset.md), which chiral states survive all nonnegative modes of the imposed currents through grade two, and when does the periodic seam sector escape the zero-mode test of [T4 §5](tricritical-fib.md#5-exclusion-of-the-even-periodic-band)?

**Answer in brief.** Take $m\ge2$ rows and $s\ge1$ column blocks of sizes $r_i\ge1$, with $R=\sum_ir_i$. Through grade two the joint kernel is $\mathbb C\Omega$ at grade zero, nothing at grades $\tfrac12,1,\tfrac32$, and at grade two the span of the $s(s-1)/2$ **pairwise coset stresses** $T_{ij}$, $i<j$. The proof uses finite-dimensional invariant theory and the Sugawara form of the free stress. It does not use a coset identification. Half-$E_8$ gives three states at $(3;1,3,3)$. Fibonacci gives only the stress at $(2;1,2)$. The diagonal zero modes in the even periodic sector exclude it exactly when $m$ or $R$ is odd. When both are even the T4 mechanism fails. For $(2;1,1)$ a periodic state survives every imposed mode.

## 1. Setting

Fix one chirality and the antiperiodic (NS) Fock space $\mathcal F$ of $f=mR$ complex fermions, with flavour space
$$
V=\mathbb C^m\otimes\textstyle\bigoplus_{i=1}^s\mathbb C^{r_i},
$$
the conventions, normal ordering and normalisation $\operatorname{Tr}(T^aT^b)=\delta_{ab}$ of [T1 §1](tricritical-currents.md#1-currents-of-the-six-flavour-car). The **imposed algebra** $\mathfrak g_{\rm imp}$ is spanned by

- the diagonal row currents $T^a\otimes1_R$, $T^a\in\mathfrak{su}(m)$;
- for each block the column currents $1_m\otimes T^b_i$, $T^b_i\in\mathfrak{su}(r_i)$, and the block number $N_i=1_m\otimes P_i$.

These are the currents of T8 §2(3). Define the **chiral kernel** $\mathcal K=\{\xi\in\mathcal D_{\rm fin}:J^A_n\xi=0,\ A\in\mathfrak g_{\rm imp},\ n\ge0\}$ and write $\mathcal K_N$ for its free grade $N$. Both chiralities carry the same constraints, and since even bilinears of opposite branches act on separate tensor factors, the two-branch kernel is $\mathcal K\otimes\mathcal K$ grade by grade.

For block $i$ write $J^a_{i,n}$ for the row current restricted to block $i$, of level $r_i$, so the imposed row current is $J^a_n=\sum_iJ^a_{i,n}$ of level $R$. Put
$$
v_{ij}=\sum_aJ^a_{i,-1}J^a_{j,-1}\Omega\quad(i\le j).
$$

## 2. Result

**Theorem T10.1.** Take $m\ge2$, $s\ge1$, $r_i\ge1$.

1. $\mathcal K_0=\mathbb C\Omega$ and $\mathcal K_{1/2}=\mathcal K_1=\mathcal K_{3/2}=0$.
2. $\dim\mathcal K_2=s(s-1)/2$, with basis the pairwise coset stress vectors
$$
T_{ij}\Omega=\frac{v_{ii}}{2(m+r_i)}+\frac{v_{jj}}{2(m+r_j)}-\frac{v_{ii}+v_{jj}+2v_{ij}}{2(m+r_i+r_j)},\qquad i<j .
$$
3. The total coset stress vector $L^{\rm cos}_{-2}\Omega$ lies in this span. For $s=1$ the stress and $\mathcal K_2$ both vanish. For $s=2$ one has $\mathcal K_2=\mathbb CL^{\rm cos}_{-2}\Omega\ne0$, and $\mathcal K_2$ is strictly larger when $s\ge3$.

Here $T_{ij}$ is the stress of the diagonal coset of blocks $i,j$ alone, obtained by adding the Sugawara stresses of $J_i$ and $J_j$ and subtracting the one for $J_i+J_j$, each at its own level.

**Proof.** *Step 1. The free stress splits.* For traceless Hermitian generators normalised by $\operatorname{Tr}(T^aT^b)=\delta_{ab}$ in size $m$, completion by $1/\sqrt m$ times the identity gives $\sum_a T^a X T^a=\operatorname{Tr}(X)1-X/m$ by the matrix-unit completeness relation. Thus $\sum_a[T^a,[T^a,X]]=2mX$ for traceless $X$. Repeating [T1 §2](tricritical-currents.md#2-sugawara-subtraction) uses precisely this contraction in the current reordering, with $2m$ in place of four. The Sugawara denominator becomes $2(k+m)$ and the charge is $k(m^2-1)/(k+m)$ by summing the central contraction over the $m^2-1$ generators. The same applies to the column directions, omitted for $r_i=1$. In one block, the stresses of $\mathfrak{su}(m)_{r_i}$, $\mathfrak{su}(r_i)_m$ and $\mathfrak u(1)$ have total charge
$$
\frac{r_i(m^2-1)}{m+r_i}+\frac{m(r_i^2-1)}{m+r_i}+1=mr_i .
$$
Their sum is subtracted from the free stress of the block. The difference is a unitary positive-energy Virasoro action of charge zero commuting with all three, and it vanishes by the free-grade induction of [T1 §3, last paragraph](tricritical-currents.md#3-the-joint-current-highest-space). Hence on block $i$, $L_0=L_0^{{\rm row},i}+L_0^{{\rm col},i}+L_0^{N_i}$.

*Step 2. One block.* Let $\mathcal K^{(i)}$ be the kernel in the block Fock space $\mathcal F_i$ of the nonnegative modes of $\mathfrak{su}(r_i)$ and $N_i$, and let $\mathcal W^{(i)}$ be the cyclic span of $\Omega$ under the row modes $J^a_{i,n}$. The zero-mode formula of [T1 §2](tricritical-currents.md#2-sugawara-subtraction) shows that $L_0^{{\rm col},i}$ and $L_0^{N_i}$ vanish on $\mathcal K^{(i)}$, so $L_0=L_0^{{\rm row},i}$ there. Row modes commute with column modes, so $\mathcal K^{(i)}$ and $\mathcal K^{(i)}\cap(\mathcal W^{(i)})^\perp$ are invariant under all row modes, the latter by adjointness. Suppose this complement is nonzero at some grade at most two. At its least such grade $N$, pick an irreducible $\mathfrak{su}(m)$-component of type $\lambda$ and its highest-weight vector. It is killed by all positive row modes, so $L_0^{{\rm row},i}$ acts on it by $C(\lambda)/(2(m+r_i))$, where $C$ is the quadratic Casimir with $C(\theta)=2m$. Hence $C(\lambda)=2N(m+r_i)$.

Number-neutral states have integer grade, since each flip contributes a half-integer and neutrality forces an even number of flips. So $N\in\{1,2\}$. The $\mathfrak{gl}(r_i)$-invariant part of each neutral grade, which contains the vector, is obtained as follows for $W=\mathbb C^m\otimes\mathbb C^{r_i}$.

- Grade 1 is $W\otimes W^*$. Its $\mathfrak{gl}(r_i)$-invariants are $\mathfrak{gl}(m)=\mathbf 1\oplus\theta$, with $C=0,2m$. Neither equals $2(m+r_i)$.
- Grade 2 has two copies of $W\otimes W^*$ and one of $\Lambda^2W\otimes\Lambda^2W^*$. Since $\Lambda^2W=S^2\mathbb C^m\otimes\Lambda^2\mathbb C^{r_i}\oplus\Lambda^2\mathbb C^m\otimes S^2\mathbb C^{r_i}$, the invariants are $\mathfrak{su}(m)$-types inside $\mathbf1\oplus\theta$, $S^2\otimes S^{2*}$ when $r_i\ge2$, and $\Lambda^2\otimes\Lambda^{2*}$. For $m\ge4$ the new irreducible types are $2\theta$, with $C=4m+4$, only when $r_i\ge2$, and $\omega_2+\omega_{m-2}$, with $C=4m-4$. For $m=2,3$ the exterior square gives only a line or the dual fundamental, so that last new type is absent. The symmetric-square type $2\theta$ still applies. These decompositions also follow by splitting into the scalar, the single contraction and the fully traceless part of the tensor with two upper and two lower indices. The target is $C=4(m+r_i)$. The first would need $r_i=1$, which is excluded for this type. The second never matches. The Casimirs $0,2m$ are also too small.

So the complement is zero through grade two and $\mathcal K^{(i)}_N=\mathcal W^{(i)}_N$ for $N\le2$.

*Step 3. Tensor product.* The block constraints act on separate even tensor factors, so through grade two the column-and-number kernel of $\mathcal F$ is $\bigotimes_i\mathcal W^{(i)}$. The grade-one part is $\bigoplus_i\theta$, with no $\mathfrak{su}(m)$-invariant. At grade two the components are $\mathcal W^{(i)}_2$, a quotient of $\theta\otimes\theta\oplus\theta$, and $\mathcal W^{(i)}_1\otimes\mathcal W^{(j)}_1\cong\theta\otimes\theta$ for $i<j$. Each has at most one invariant, since $\operatorname{End}_{\mathfrak{su}(m)}(\theta)=\mathbb C$ and $\theta$ is not trivial. These invariants are the $v_{ij}$, $i\le j$. Each is nonzero. The vector $v_{ii}$ is $2(m+r_i)$ times the block Sugawara vector, of squared norm $c_i/2>0$, and $v_{ij}$ for $i<j$ is a nonzero vector in a tensor product. Hence the invariants of grade two have dimension $s(s+1)/2$.

*Step 4. The remaining modes.* Mode $J^b_n$ with $n\ge3$ vanishes on grade two. For $n=2$, $J^b_2v_{ij}=\sum_a J^{[b,a]}_{i,1}J^a_{j,-1}\Omega=\delta_{ij}\big(r_i\operatorname{Tr}([T^b,T^a]T^a)\big)\Omega=0$. Using $\sum_a[T^a,[T^a,T^b]]=2mT^b$,
$$
J^b_1v_{ii}=2(m+r_i)\,J^b_{i,-1}\Omega,\qquad J^b_1v_{ij}=r_j\,J^b_{i,-1}\Omega+r_i\,J^b_{j,-1}\Omega\quad(i<j).
$$
This is the matrix in [T8 §4](branching-coset.md#4-examples-and-diagnostics). Its columns $v_{ii}$ already have rank $s$, so the kernel has dimension $s(s+1)/2-s=s(s-1)/2$. Each $T_{ij}$ is built from row currents, so $T_{ij}\Omega$ lies in the column-and-number kernel. It commutes with $J_i+J_j$ and with every other block, hence with the diagonal current, so the diagonal nonnegative modes kill $T_{ij}\Omega$. So $T_{ij}\Omega\in\mathcal K_2$. Its $v_{ij}$-coefficient is $-1/(m+r_i+r_j)\ne0$, and $v_{ij}$ occurs in no other $T_{kl}$. So the $T_{ij}\Omega$ are independent and span $\mathcal K_2$. For (3), $L^{\rm cos}_{-2}\Omega$ belongs to the kernel by the current commutators. Its squared norm is half the coset central charge, which vanishes for $s=1$ and is positive for $s\ge2$ by strict subadditivity of $k/(m+k)$ for positive levels. $\square$

**Examples.**

- Fibonacci, $(2;1,2)$: $\mathcal K_2=\mathbb C\,T_{12}\Omega=\mathbb CL^{\rm cos}_{-2}\Omega$, one state, as in T1 and T4.
- Half-$E_8$, $(3;1,3,3)$: $\dim\mathcal K_2=3$, spanned by $T_{12}\Omega,T_{13}\Omega,T_{23}\Omega$. The nested pair $T_{12}$ and $T_{(12)3}=L^{\rm cos}-T_{12}$ commute and have charges
$$
c_{12}=2+4-\tfrac{32}{7}=\tfrac{10}{7},\qquad c_{(12)3}=\tfrac{32}7+4-\tfrac{28}5=\tfrac{104}{35},\qquad c_{12}+c_{(12)3}=\tfrac{22}5 .
$$
No third independent stress can commute with both. It would commute with their sum, including the total grading, while its vacuum vector has grade two. So any lattice target for half-$E_8$ in T8 must carry at least two commuting Virasoro stresses and one further weight-two field. Stress alone cannot generate it.

## 3. The periodic zero modes

**Seam convention.** As in [T4 §§2–3](tricritical-fib.md#3-locking-the-fusion-words) assume the dimer kernel of $B_n$ is spanned by two neutral pairings $\eta_p,C_p\eta_p$ with $C_p^2\eta_p=\eta_p$, which holds for either Frobenius–Schur sign by [W28](dimer-gap.md) item 2. Then the surviving words have even $p$, the seam twist is $\gamma=(-1)^{p-1}\lambda=-\lambda$, and $\chi^-_p$ carries the periodic (R) orbital twist **at even total occupation**. T2's odd-count test is therefore unavailable, as in T4.

**Diagonal values.** By [T4 (7)](tricritical-fib.md#5-exclusion-of-the-even-periodic-band), whose exactness argument uses only the filter and not the flavour count, a diagonal imposed zero mode $J^A_{\varepsilon,0}$ on a stable R word takes the value $\sum_{x}A_{xx}q_x+O(n^{-511})$, where $q_x\in\mathbb Z+\tfrac12$ is the branch charge of flavour $x=(\alpha,i,\beta)$ measured from the R reference plus $\varepsilon/2$. The diagonal part of $\mathfrak g_{\rm imp}$ consists of the traceless row Cartan, the $\mathfrak{su}(r_i)$ Cartans and the $N_i$. These all vanish exactly when the $m\times R$ matrix $(q_{\alpha,(i\beta)})$ has **all row sums and all column sums zero**.

**Proposition T10.2.** Consider the even periodic summand.

1. *Parity.* For $4\mid n$ the total occupation is $p=fn/2+\sum_{\varepsilon,x}q^\varepsilon_x$. Any word passing the diagonal test therefore has $p$ even automatically. The actual seam parity adds no obstruction and removes none.
2. *Obstruction.* A half-odd matrix with zero column sums needs $m$ even. One with zero row sums needs $R$ even. If **$m$ or $R$ is odd**, every stable R word in each branch has an imposed diagonal zero mode of modulus at least $c_{m,\mathbf r}>0$. The constant comes from the fixed linear map from the imposed Cartan values to the row and column sums. The T4 argument then excludes the periodic summand at bounded $K_n$ energy verbatim, at $O(n^{-1/2})$.
3. *Sharpness of the mechanism.* If $m$ and $R$ are both even, $q_{\alpha c}=\tfrac12(-1)^{\alpha+c}$ passes every diagonal test in both branches. No argument using diagonal zero modes alone can exclude the periodic summand.
4. *A genuine survivor.* For $(2;1,1)$ the R ground space contains a state killed by every continuum nonnegative imposed mode, given by the singlet in the product of the two block doublets, each with one of its two zero modes filled. Positive modes vanish on the R ground level. Its chiral weight above the NS reference is $mR/8=\tfrac12$. For this fixed vector the filtered lattice penalty tends to zero by the T2 stable-word estimate, with the symmetric zero-mode convention.

*Proof.* (1) The R reference fills $n/2$ momenta per flavour, and the branch offsets $\pm\varepsilon/2$ cancel in the sum over branches. (2) This is the arithmetic of half-integers. (3) Rows have $R$ entries and columns $m$ entries, alternating $\pm\tfrac12$. (4) Zero modes act on the $2^4$-dimensional zero-mode space as $\mathfrak{gl}(4)$ with the symmetric shift. $N_i=0$ selects one filled zero mode per block, giving $\mathbb C^2\otimes\mathbb C^2$ under the diagonal $\mathfrak{su}(2)$. Its singlet is annihilated, and grade lowering is impossible at the R ground level. $\square$

**Input-side criterion.** Under the T8 hypotheses, $m=\dim\operatorname{End}(b^{2})=\sum_c(N_{bb}^c)^2$ and $R=\dim\operatorname{Hom}(a,b^{4})$, since the last step is multiplicity-free. The criterion for this diagonal test is therefore
$$
\textbf{(P)}\qquad \sum_c(N_{bb}^c)^2\ \text{odd}\quad\text{or}\quad \dim\operatorname{Hom}(a,b^{4})\ \text{odd}.
$$
It is sufficient for the periodic exclusion, and by (3) it is exactly the scope of the diagonal mechanism. Fibonacci has $m=2$, $R=3$. Half-$E_8$ has $m=3$, $R=7$. Both pass, half-$E_8$ in both entries. For half-$E_8$ the 21-slot parity check asked for in T8 §5 is thereby settled at the level of the diagonal zero-mode test. The stable-word estimates of T4 §5 must still be rechecked with 21 flavours. Their constants are flavour-independent except for $c_{m,\mathbf r}$.

**Beyond (P).** When $m,R$ are both even, a state passing the Cartan test may still fail the off-diagonal zero modes or the positive modes. We leave the general periodic branching question open.

## 4. Higher grades and scope

If the one-block column-and-number kernel agrees with the row-current vacuum module at every grade, the remaining nonnegative diagonal row constraints select the vacuum branching space of the product of those row modules. The grade-two argument alone gives no such identification. The separate questions of the lattice heat limit and local generation of the coset net require further estimates.

## 5. Diagnostics

The [finite checks](../tests/test_branching_kernel.py) compute the common nullity by sparse rational elimination. The NS grade-two calculation uses only levels $\pm1/2,\pm3/2$ since total charge is zero and a flip above this range already costs more than two. The Cartan conditions let us pair the particle and hole configurations by their multisets of rows and columns. For $(3;1,3,3)$ there are $378$ remaining columns and the rank of the stacked current map is $375$. At grade one all $21$ columns are removed. These checks cover all $21$ flavours at the specified grades, independently of the stress-vector count. They test no large-ring estimate.
