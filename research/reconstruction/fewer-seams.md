# Can we test the two cylinders without resolving all the punctures?

*18 December 2026. PR29, by GPT-6.3 Astra. [Review](../reviews/reconstruction/fewer-seams.md).*

At $3^{\mathbb Z_4}$ the two inequalities of [PR10](pressure.md#3-two-strict-purity-tests) can be decided on ordinary heights and **one invertible seam**. The spatial comparison uses just the even part of the ordinary height trace under one involution. This is an equivalence for a fixed interaction, allowing the two aspect ratios to change. Its general ingredient is a finite test on nonnegative integers in the modular data.

## 1. Which traces can detect an extra ground state?

**Inputs.** Use [PR10 §§1–3](pressure.md) with its hypothesis (R), all sufficiently large even $n$ and $\mathcal D>1$. Write $F(n,T)$ for the vector of direct traces, $G(n,T)=CF(n,T)$ for the turned traces and $\mathbf d=(d_z)_z$. Both vectors are nonnegative, and each coordinate is bounded by $d_z$ times the corresponding unit coordinate. For any nonnegative real weights $h$ with $h_1=1$ and each $h_z$ either zero or at least one, consider the two implications
$$
 \left.
 \begin{array}{c}
    m\in\mathbb Z_{\ge0}^{\operatorname{Irr}Z(\mathcal C)},\quad
    m_1=1,\quad h\cdot m=1,\\
    Qm\ge0
 \end{array}
 \right\}\quad\Longrightarrow\quad m=e_1
                    \qquad(Q=C,\ C^{-1}).                           \tag{1}
$$
Inequalities on complex entries mean real and nonnegative. It suffices to check $m_z\le d_z$ by the first-row and inverse-entry bounds in PR10 T-A, since $m=Q^{-1}(Qm)$ and the first row of $Q^{-1}$ is $\mathbf d/\mathcal D$. The vector $\mathbf d$ always satisfies (1).

For a positive aspect $b$, write
$$
 \begin{split}
 P_h^+(n,b)&=\frac{h\cdot F(n,2bn)}{(h\cdot F(n,bn))^2},\\
 P_h^-(n,b)&=\frac{h\cdot G(2n,bn)}{(h\cdot G(n,bn))^2}.
 \end{split}                                                         \tag{2}
$$
For $\mathbf d$ these are precisely PR10 (4), since $\mathbf d\cdot G=\mathcal D F_1$. Call a pair successful when each ratio has lower limit strictly above $1/2$ at some fixed positive aspect, chosen separately for the two signs.

**Output PR29.1.** If (1) holds, the pair in (2) is successful if and only if the pair for $\mathbf d$ is successful. One may change weights in the direct test alone under the first implication in (1). For the spatial test the proof uses the heat bound from a successful direct test.

**⟨1⟩1.** At any fixed base $(n,T)$, in either reading there are descending nonnegative lists $a_{z,j}$, padded with zeros, whose largest entry belongs to the unit and is strictly positive. For $r\ge1$ put
$$
             X_z(r)=\sum_j a_{z,j}^{\,r}.
$$
In the direct case this gives $F_z(n,rT)$ for all $r\ge1$. In the turned case this gives $G_z(rn,T)$ whenever $rn$ is an even integer. In particular for positive integer $r$ the vectors obey $QX(r)\ge0$ with $Q=C$ in the direct case and $C^{-1}$ in the turned case.

> **⟨2⟩1.** The direct lists are the ordinary heat eigenvalues. The finite-mesh turned lists are the $n$th powers of the absolute eigenvalues of the matrices in PR10 T-A step 2.
>
> **Proof.** The direct maximum is in the unit by PR10 T-A, and the same is true on sufficiently fine meshes for the turned lists by its step 4. In the latter case the $r$th powers sum to the appropriate trace since $rn$ is even.
>
> **⟨2⟩2.** A subsequence of turned lists converges entrywise and gives the traces at every indicated power.
>
> **Proof.** At these fixed base data the sums of powers $1-2/n$ stay bounded as the mesh is refined, by convergence at length $n-2$. Take $n$ large enough for that comparison. Thus each sorted entry at position $j$ is at most $(K/j)^{n/(n-2)}$ with $K$ fixed. Extract diagonally. This bound gives convergence of sums for every indicated $r\ge1$.
>
> **⟨2⟩QED.** The maximum property passes to the limit. The turned unit sum is positive since $G_1=\mathbf d\cdot F/\mathcal D$. Use the exact turn at each pair of periods for the last assertion.

**⟨1⟩2.** Suppose a family of base data in one reading satisfies
$$
              (h\cdot X(2))/(h\cdot X(1))^2\ge 1/2+\epsilon
$$
with fixed $\epsilon>0$. Assume (1) for this reading. After dividing all entries by $a_{1,1}$, the remaining entries are bounded away from one uniformly, and the sum of all entries is uniformly bounded.

> **⟨2⟩1.** Write $u_{z,j}=a_{z,j}/a_{1,1}$. Then $\sum_{z,j} h_z u_{z,j}\le (1/2+\epsilon)^{-1}<2$ and $\sum_{z,j}u_{z,j}\le K$ for a fixed $K$.
>
> **Proof.** Each $u^2\le u$, so the ratio is at most the reciprocal of the weighted sum. Bound each unweighted label sum by $d_z$ times the unit sum using PR10 T-A at the base.
>
> **⟨2⟩2.** In any entrywise limit of such lists there is just one entry equal to one, in the unit.
>
> **Proof.** Extract by compactness, retaining $u_{1,1}=1$. The sorted entries are at most $K/j$. For each integer $r\ge2$ the sums of their $r$th powers converge by domination. By step 1 these limiting vectors have nonnegative image under $Q$. Now send $r$ to infinity. Domination by the squares shows that the resulting integer vector $m$ counts the entries equal to one and has $Qm\ge0$. The first bound in ⟨2⟩1 gives $h\cdot m<2$. The weight assumption forces $m_1=h\cdot m=1$. Apply (1).
>
> **⟨2⟩QED.** Failure of a uniform bound away from one would give a sequence with the second unit entry or the first entry in some fixed other label tending to one. This contradicts ⟨2⟩2. Apply ⟨2⟩1.

**⟨1⟩3.** For any other weights $h'$ of the indicated type, and all sufficiently large $r$ in step 1, the ratio
$$
                 \frac{h'\cdot X(2r)}{(h'\cdot X(r))^2}
$$
is at least $3/4$, uniformly over the family of step 2.

**Proof.** In the normalised lists the leading term contributes one. The total weighted remainder in the denominator before squaring is bounded by $K\max_z h'_z\,q^{r-1}$ for some $q<1$ by step 2. Bound the numerator below by one. For the direct ratio use a fixed such $r$, replacing the original $b$ by $rb$. This proves both directions for the first test by interchanging $h$ and $\mathbf d$.

**⟨1⟩4.** Given a successful direct test, a successful spatial inequality retains uniform strict slack when $T=bn$ is changed by a bounded amount at the same $n$.

> **⟨2⟩1.** The direct heats $e^{-Tnf}F_z(n,T)$ and $e^{-2Tnf}F_z(2n,T)$ are bounded and change by $o(1)$ under this change, and their unit components are bounded below by a positive constant. Here $f$ is the bulk density of PR10 T-B.
>
> **Proof.** By step 3 the direct test with $\mathbf d$ succeeds. PR10 T-C steps 1–2 use only that test and give (5) there. In the top subtraction, the two scaled times stay in compact subintervals of $(0,\infty)$. The heat bound at half the least time bounds derivatives with respect to the scaled times since $x e^{-s x/2}$ is bounded there for $x\ge0$. The changes in these times are $O(1/n)$. By PR10 T-B (3) the bulk factors are bounded above and below and their log changes are $O(1/n)$. The unit has a top term.
>
> **⟨2⟩QED.** Apply $C$ to these vectors. The turned unit is bounded below using $G_1\ge F_1/\mathcal D$, and the weighted sum includes the unit with positive sign. Thus the spatial ratio changes by $o(1)$, since the bulk factors cancel.

**⟨1⟩QED.** For the spatial test from $h$ to $h'$ choose a fixed positive integer $R$ large enough for step 3 with half the original slack. Its constants depend only on the slack, the finite weights and the matrix, as step 2 applied to the family of all admissible lists shows. At any large even target size $N$ let $n$ be the largest even integer at most $N/R$, and set $T=bN/R$. Then $T=bn+O(1)$ and step 4 applies. Use $r=N/n\ge R$ in step 3. Both $rn$ and $2rn$ are even. This proves success at the fixed aspect $b/R$ on the whole even schedule. Take $h,h'$ in either order from the claimed pair and combine with the direct result.

## 2. The order-two seam suffices

**Inputs.** Use the [PR28 §2](seven-punctures.md#2-a-table-for-the-order-four-system) category and notation, with the modular data of [Grossman–Izumi, Lemma 3.7 and Theorem 3.8, pp. 24–25](https://arxiv.org/pdf/1501.07679#page=24) and the displayed numerical algebraic entries of [Example 4.3, p. 30](https://arxiv.org/pdf/1501.07679#page=30) as exact inputs. The $S$-matrix of [§2.2, p. 8](https://arxiv.org/pdf/1501.07679#page=8) agrees here with $C=C^{-1}$ by [A78.1](../present-dimensions.md) and [L90.1](../coherent-loops.md). Indeed the inverse double crossing has the conjugate trace to the forward one, and this normalised matrix is real, symmetric and unitary.

Write $n_z=[Fz:1]$, $h_z=[Fz:1\oplus\alpha_2]$ for object multiplicities. Write $s_z=C_{kz}/C_{1z}=\pm1$ for the signs of the invertible lift $k$ of $\alpha_2$. Put $A=1/4$, $B=1/\sqrt{20}$ as in [Grossman–Izumi §3, p. 16](https://arxiv.org/pdf/1501.07679#page=16). Use indices $\sigma_{g,j}$ of Theorem 3.8 for group entry $g$ and character $x\mapsto i^{jx}$. Thus $\sigma_0$ of PR28 means $\sigma_{0,1}$ up to character inversion, and $\sigma_1$ there is $\sigma_{1,0}$.

**Output PR29.2.** The integer weights $h$ satisfy (1). In the setting of §1, including the [PR20](cut-bonds.md) trial at every fixed real coupling, set
$$
 \begin{split}
 X(n,T)&=\operatorname{Tr}_{H_1} e^{T L_n}
                      +\operatorname{Tr}_{H_{\alpha_2}} e^{T L_n},\\
 Y(n,T)&=2\operatorname{Tr}_{H_1^+} e^{T L_n}.
 \end{split}                                                         \tag{3}
$$
Here $H_a$ denotes the heights with seam $a$ of [L3 §2](../tube-paths.md#2-results). On $H_1$ use the tube of side $\alpha_2$ with identity coupon $1\otimes\alpha_2\to\alpha_2\otimes1$. It is a unitary involution, and $H_1^+$ is its $+1$ eigenspace. Then $X=h\cdot F$ and $Y=h\cdot G$. Thus PR10 (4) is equivalent, allowing different positive aspects, to
$$
 \liminf_n\frac{X(n,2b_+ n)}{X(n,b_+ n)^2}>\frac12,\qquad
 \liminf_n\frac{Y(2n,b_- n)}{Y(n,b_- n)^2}>\frac12 .                 \tag{4}
$$
At zero field on the PR20 trial each new ratio tends to $1/14$.

**⟨1⟩1.** $h_z=n_z+n_{kz}$. Its support consists of $1,k,\pi,k\pi$, the four $\varphi$ labels including their shifts and $\sigma_{0,1},\sigma_{2,1}$.

**Proof.** Tensoring by $k$ shifts the underlying object by $\alpha_2$, a self-dual invertible. Use the list of $n$ in PR28.2 and the unique order-four character orbit at each of the two even indices, by [Grossman–Izumi Lemma 3.4, pp. 20–21](https://arxiv.org/pdf/1501.07679#page=20). In particular $h_1=1$.

**⟨1⟩2.** The remaining labels have the following signs. The four $\sigma_{1,j}$ have $s=-(-1)^j$, the four $\nu$ have $s=-1$, and the eight $\mu$ have four of each sign.

> **⟨2⟩1.** The claims for the $\sigma$ and $\mu$ hold. The eight labels before the $\sigma$ family have $s=1$, and $\sigma_{0,1},\sigma_{2,1}$ have $s=-1$.
>
> **Proof.** Use Lemma 3.7, $\epsilon_2(g)=(-1)^g$ and the sizes of $I_\pm$ in Example 4.3 with the definition in [Corollary 3.11, p. 27](https://arxiv.org/pdf/1501.07679#page=27).
>
> **⟨2⟩QED.** By row orthogonality $\sum_z s_z d_z^2=0$. In order, the dimension classes for the two invertibles, two $\pi$, four $\varphi$, six $\sigma$, four $\nu$ and eight $\mu$ are $1,1+4d,1+2d,2+4d,2d,4d$ from the first row of Theorem 3.8. The sum without the $\nu$ is
> $$
>        2+2(1+4d)^2+4(1+2d)^2-2(2+4d)^2=16d^2.
> $$
> Thus all four $\nu$ have negative sign.

**⟨1⟩3.** An integer vector in the premise of (1) is zero on every $\sigma_{1,j}$.

**Proof.** Step 1 and $m_1=h\cdot m=1$ leave only $\sigma_{1,j},\nu,\mu$ besides the unit. Add the two rows $\varphi_+,\varphi_-$ of $Cm$. By Theorem 3.8 their sum has coefficient $A$ at the unit, $-2A$ at each $\sigma_{1,j}$, and zero at $\nu,\mu$. Nonnegativity forces $\sum_j m_{\sigma_{1,j}}\le1/2$. Apply integrality.

**⟨1⟩4.** No $\nu$ or $\mu$ entry is possible.

> **⟨2⟩1.** Either all remaining entries vanish or there is just one $\mu$ of multiplicity one and positive sign.
>
> **Proof.** The $\pi$ row requires
> $$
>      \sum m_\nu+2\sum m_\mu\le (A+B)/B=1+\sqrt5/2<3 .
> $$
> This follows from coefficients $(A+B)/2,-B/2,-B$ at $1,\nu,\mu$. With only negative signs present besides the unit, the $k$ row would require their dimension sum to be at most one by step 2. Each such dimension exceeds one. This proves the alternatives.
>
> **⟨2⟩QED.** In Example 4.3, divide the last twelve rows and columns by $B$ and order as on p. 30. The positive-sign $\mu$ are columns 5–8 of this corner. Columns 5 and 7 have entry $-1$ in row 1, whose full unit-column coefficient in these units is $1/2$. Columns 6 and 8 have entry $c_4=2\cos(4\pi/5)<-1$ in row 12 and row 10 respectively, each with full unit coefficient one. Every remaining alternative contradicts $Cm\ge0$. This proves (1).

**⟨1⟩5.** The two traces are as stated.

> **⟨2⟩1.** The tube in (3) acts by $s_z$ on each label of $H_1$.
>
> **Proof.** On $k\otimes z$ the inverse double crossing acts by a scalar because $k$ is invertible. The normalised trace gives $s_z$. On an inclusion $\psi:1\to Fz$, naturality of the crossing of $k$ with $\psi$ replaces that crossing by the unit crossing. Consequently $(e^z_{\alpha_2})^*(1_{\alpha_2}\otimes\psi)=s_z(\psi\otimes1_{\alpha_2})$. Take the partial trace over $\alpha_2$ of dimension one in L3 item 5.
>
> **⟨2⟩2.** $C h$ has entries $(1+s_z)n_z$.
>
> **Proof.** The empty torus gives $C n=n$ by [PR24.2 step 3](cup-cylinders.md#2-punctures-and-individual-levels). Use $C_{z,ky}=s_z C_{zy}$ by Grossman–Izumi p. 24 and step 1.
>
> **⟨2⟩QED.** Apply L3 to the two seams for $X$ and use symmetry of $C$ with the two substeps for $Y$. The tube acts by signs, hence is a unitary involution preserving the heat.

**⟨1⟩QED.** Apply §1 using steps 1–5. At zero field the leading coefficient of $X$ after the PR24 bulk removal is $\sum_z (n_z+n_{kz})m_z=13+1=14$ by the table in PR28.2, now using $m_z$ for the band counts in that table. The coefficient of $Y$ is twice the sum at $1,\pi,\varphi_+,\varphi_-$, also fourteen. The bulk cancels in each comparison.

**Scope.** The integer argument concerns extra leading eigenvalues in a power limit. It does not assert that every finite-energy state occurs on the two seams. At a fixed nonzero field (4) remains an analytic estimate to prove.
