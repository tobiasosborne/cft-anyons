# What would the chiral $3^{\mathbb Z_4}$ characters have to be at $c=8$?

*18 December 2026. PR35, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-characters.md) · [Modular data](../../scripts/order_four_modular.py) · [Exact series](../../scripts/order_four_characters.py).*

**The question here is chiral.** Prescribe the Grossman–Izumi rank-26 modular data and ask for a positive character vector of the smallest nonzero allowed chiral central charge. This is the character problem of [Evans–Gannon, §§1.4 and 2.4, especially pp. 21–23](https://arxiv.org/pdf/1006.1326#page=21) with a different centre. A character vector alone supplies neither fields nor an associator. The physical $1+1$ dimensional limit in [PR31](closed-test.md) has a different specification of its sectors. We do not set its ray charge to eight.

## 1. Constraints on the poles

**Inputs.** Use the Q-system branch of [PR19 §2](testbed.md#2-finite-inputs). Take its real symmetric unitary $S$ and diagonal twist $\Theta$ from Grossman–Izumi [Theorem 3.8 pp. 24–25](https://arxiv.org/pdf/1501.07679#page=24) and [Example 4.3 p. 30](https://arxiv.org/pdf/1501.07679#page=30), in the gauge of [PR28.2](seven-punctures.md#2-a-table-for-the-order-four-system) and [PR29.2](fewer-seams.md#2-the-order-two-seam-suffices). Use zero-based indices throughout, in this order:
$$
\begin{gathered}
  1,\ k,\ \pi,\ k\pi,\ \varphi_+,\ \varphi_-,\ k\varphi_+,\ k\varphi_-,
     \ \sigma_{0,1},\ \sigma_{2,1},\ \sigma_{1,0},\ \sigma_{1,1},
                    \ \sigma_{1,2},\ \sigma_{1,3},\\
   \nu_+^0,\ \nu_+^1,\ \nu_-^0,\ \nu_-^1,\
   \mu_{+,1,+},\ \mu_{+,1,-},\ \mu_{+,2,+},\ \mu_{+,2,-},\
   \mu_{-,1,+},\ \mu_{-,1,-},\ \mu_{-,2,+},\ \mu_{-,2,-}.
\end{gathered}
$$
The last twelve positions follow the **displayed matrix** on p. 30. The $\sigma_{g,j}$ use the character $s\mapsto i^{js}$. Set $\Theta_{ii}=\exp(2\pi i t_i/20)$, with
$$
      t=(0,0,0,0,0,0,0,0,0,10,0,5,10,15,5,15,5,15,8,8,12,12,13,3,17,7).
$$
Use the canonical linear representation of the centre, $(S\Theta)^3=S^2=1$, in [Ng–Schauenburg, §6, pp. 25–29](https://arxiv.org/pdf/0806.2493#page=25). In particular $S_{i0}=d_i/\mathcal D$ for the dimensions of PR29.

Seek holomorphic columns $\chi$ on the upper half-plane with
$$
 \chi(-1/\tau)=S\chi(\tau),\qquad
 \chi(\tau+1)=e^{-2\pi i c/24}\Theta\chi(\tau),\qquad
 \chi_i=q^{t_i/20-c/24}\sum_{n\ge0}a_i(n)q^n,\qquad q=e^{2\pi i\tau}.  \tag{1}
$$
Assume the series converge, all $a_i(n)$ are nonnegative integers, $a_0(0)=1$, and $a_i(0)=0$ for all other $t_i=0$. Thus the vacuum is unique at conformal weight zero. These assumptions allow a sector to start above the least representative of its twist. Use the standard eta transformation [DLMF 23.18.5–6](https://dlmf.nist.gov/23.18#E5), $\eta=q^{1/24}\prod_{n\ge1}(1-q^n)$, $\Delta=\eta^{24}$. Write $E_2=24q\partial_q\log\eta$, and use the normalised holomorphic Eisenstein series $E_4,E_6$ of constant one, with positive-degree coefficients $240\sigma_3(n),-504\sigma_5(n)$ respectively, as in [Evans–Gannon §1.4](https://arxiv.org/pdf/1006.1326#page=15).

**Output PR35.1.** Positive $c$ is a multiple of eight. At $c=8$ the entire vector is determined by the two nonnegative integers
$$
                    x=a_{14}(0)=a_{16}(0),\qquad y=a_{23}(0).
$$
The one other possible non-vacuum polar term satisfies $a_{11}(0)=1$.

**⟨1⟩1.** The central-charge constraint holds, and at eight $F=\eta^8\chi$ is a weight-four column for $(S,\Theta)$ holomorphic at the cusp.

**Proof.** The relation $(ST)^3=S^2$ for the transformations in (1) on the nonzero vector requires $e^{-2\pi i c/8}=1$. At eight the eta multipliers cancel the anomaly on translation and contribute $\tau^4$ on inversion. In each component $F$ starts at exponent at least $t_i/20$. Negative exponents of $\chi$ can only occur at $n=0$, $t_i=0,3,5$.

**⟨1⟩2.** Form either of the following triples from $F$, writing its components as $F_i$:
$$
 \begin{split}
 &(F_0+F_1+F_2+F_3-F_4-F_5-F_6-F_7,\ F_{11},\ F_{13}),\\
 &(2(F_4-F_5-F_6+F_7),\ F_{14}-F_{16},\ F_{15}-F_{17}).
 \end{split}
$$
Each column transforms at weight four under
$$
        S_*=\begin{pmatrix}0&2&2\\1/4&-1/2&1/2\\1/4&1/2&-1/2\end{pmatrix},
      \qquad T_*=\operatorname{diag}(1,i,-i).
$$

**Proof.** Insert the indicated $S$ rows. Row 11 has the first eight entries $(1,1,1,1,-1,-1,-1,-1)/4$ and entries $-1/2,1/2$ at 11 and 13. Row 13 interchanges the last two signs. Subtraction of rows 14 and 16 cancels all $\mu$ entries and gives coefficients $(1,-1,-1,1)/2$ on positions 4–7, and $-1/2,1/2$ on the two differences. Rows 15 and 17 interchange those signs. The first rows follow by $S^2=1$ applied to the sum of each pair. The twists give $T_*$.

**⟨1⟩3.** A triple with these transformations is determined by its first component's constant.

> **⟨2⟩1.** If the constant is zero and the triple is nonzero, its components are linearly independent.
>
> **Proof.** Their value vectors span a nonzero invariant space. The three distinct $T_*$ eigenvalues make this space a sum of coordinate lines. The nonzero entries of $S_*$ link all three lines, so the space is full.
>
> **⟨2⟩2.** Their Wronskian is a nonzero weight-18 scalar form with a unitary character and order at least two at infinity.
>
> **Proof.** Use the determinant of the column and its first two $q\partial_q$ derivatives. Independence makes it nonzero, for example by eliminating Taylor coefficients at one regular point to obtain distinct vanishing orders. The chain rule adds only previous columns to the derivative transformations after their factors of weights six and eight. The determinant character has modulus one on both generators. The three row orders are at least $1,1/4,3/4$.
>
> **⟨2⟩QED.** The Wronskian squared divided by $\Delta^3$ has weight zero, invariant modulus, no interior pole and vanishes at infinity. Its modulus would attain a positive maximum at an upper half-plane point by reduction to the closed fundamental region. The maximum principle precludes this. Apply the result to differences.

**⟨1⟩4.** The first triple has middle entry starting with $q^{1/4}$ of coefficient one. The second triple vanishes.

**Proof.** The constants are one and zero. The explicit column in §2 below satisfies the transformations and these same constants for every formal pair of parameters. In it the middle entry of the first triple is $(u^7v+7u^3v^5)/2$ in the notation there. Its coefficient is one. Use step 3. The construction in §2 uses only the input data and step 1.

**⟨1⟩QED.** The remaining possible poles are at 14 and 16 with a common coefficient, and at 23. A difference with no poles decays at infinity because no $t_i/20$ equals $1/3$. Its squared Euclidean norm is invariant, subharmonic and bounded, with maximum attained in the upper half-plane if nonzero. The maximum principle gives zero. This proves uniqueness.

## 2. Exact construction by two theta systems

**Inputs.** Keep (1) at eight, first dropping the coefficient sign and integrality requirements. For the theta notation put
$$
 \theta_{j,L}=\sum_{m\in\mathbb Z} q^{(2Lm+j)^2/(4L)},\quad
      (u,v)=(\theta_{0,1},\theta_{1,1}),\qquad
      (a,b)=(\theta_{1,10}-\theta_{9,10},\theta_{3,10}-\theta_{7,10})\,\eta^{-3/5}.
$$
Only total degrees 10 and 20 in $a,b$ occur, so the power of eta in each polynomial is integral. Use the branch from the product at infinity. Write $r_j=u^{8-j}v^j$, $s_j=a^{20-j}b^j$. Define $P,Q$ as follows, with all unspecified entries zero:
$$
 \begin{array}{c|l}
 i & 4P_i\\ \hline
 0,2&2r_0+5r_4+r_8\\
 1,3&9r_4-r_8\\
 4,5,6,7&7r_4+r_8\\
 8,10&16r_4\\
 9,12&8(r_2+r_6)\\
 11&2r_1+14r_5\\
 13&14r_3+2r_7
 \end{array}
 \qquad
 \begin{array}{c|l}
 i &4Q_i\\ \hline
 0,1&s_0-136s_5-136s_{15}-s_{20}\\
 2,3&-4Q_0\\
 18,19&14s_2+544s_7-442s_{12}+52s_{17}\\
 20,21&52s_3+442s_8+544s_{13}-14s_{18}
 \end{array}
$$
For the mixed part put
$$
 \begin{split}
 A&=(u^4-v^4,\ 4u^3v,\ 4uv^3),\\
 B&=(a^{10}+14a^5b^5-b^{10},\ 10a^8b^2+20a^3b^7,\ 20a^7b^3-10a^2b^8).
 \end{split}
$$
Inject a three-by-three matrix $M$ with rows $(e,f,g),(h,i,j),(k',l,m)$ by
$$
 I(M)=(e,-e,-e,e,0^{\times10},h,k',h,k',-f,f,-g,g,i,l,j,m)^{\mathsf t}.
$$
Use $\nabla_w=60q\partial_q-5wE_2$ on weight $w$ and increase $w$ by two after each application. Define
$$
 \begin{split}
  \mathcal P(L,R)&=\Delta^{-1}\sum_{i,j=0}^2
       L_i R_j\,D_{i+j}\,(\nabla^i A)\otimes(\nabla^j B),\\
  (D_0,D_1,D_2,D_3,D_4)&=(E_4^3,E_4E_6,E_4^2,E_6,E_4),\\
  L&=(50,-15,-1),\qquad R=(-140,6,1),\qquad R'=(-200,0,1).
 \end{split}
$$
Here $A,B$ start at weight two, and tensor means the matrix of all pairwise products. The scalar $k'$ above is unrelated to the central label $k$.

**Output PR35.2.** For any complex parameters $x,y$ the column
$$
 \begin{split}
  M(x,y)&=\frac{1+x}{12}A\otimes B
         +\frac{x-2}{186624000}\mathcal P(L,R)
         +\frac{y}{62208000}\mathcal P(L,R'),\\
  F&=P+Q+I(M(x,y)),\qquad \chi=F/\eta^8                                \tag{2}
 \end{split}
$$
has exactly the required modular transformations and the vacuum constant of §1, with the two indicated polar parameters. With nonnegative integral character coefficients the only possibilities are
$$
                     y=0,\qquad x=0,1,2 .                            \tag{3}
$$

**⟨1⟩1.** Inversion on the two pairs after extracting $(-i\tau)^{1/2}$ and $(-i\tau)^{1/5}$ respectively has matrices
$$
     \frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
     \frac1{\sqrt{10+2\sqrt5}}
         \begin{pmatrix}1+\sqrt5&2\\2&-1-\sqrt5\end{pmatrix}.
$$
The respective translation exponents are $(0,1/4)$ and $(0,1/5)$ modulo one.

**Proof.** Poisson summation of the Gaussian on each residue class gives the theta inversion matrix $(e^{-\pi i jt/L}/\sqrt{2L})_{j,t\bmod 2L}$, with common factor $(-i\tau)^{1/2}$. The sign of the Fourier exponent is immaterial here since opposite residues give the same theta series. Subtract the rows $1,9$ and $3,7$ at $L=10$. Even columns cancel, column five vanishes, and pairing opposite indices leaves the cosine values $2\cos(\pi/10)/\sqrt5$ and $2\cos(3\pi/10)/\sqrt5$, with the second diagonal negative. These give the displayed entries. Divide by the eta power. Translation follows from the defining exponents.

**⟨1⟩2.** Each summand of $F$ transforms at weight four for $S,\Theta$.

> **⟨2⟩1.** $P,Q,I(A\otimes B)$ have these transformations.
>
> **Proof.** The following finite polynomial identities specify the coefficient check. For each of $4P,4Q,I(A\otimes B)$ let $C_{i,j,k}$ be its coefficient at second-variable exponents $(j,k)$, with respective bidegrees $(8,0),(0,20),(4,10)$. Each nonzero term has $5j+4k\equiv t_i\bmod20$. For degree $d$ and substitution matrix $(p,q';q',-p)/\sqrt D$ in step 1, use the numerator
> $$
>     H_{j,r}=\sum_{v=\max(0,r-d+j)}^{\min(j,r)}
>       (-1)^v {d-j\choose r-v}{j\choose v}p^{d-j-r+2v}(q')^{j+r-2v}.
> $$
> For each triple $(i,r,s)$ the sum $40\sum_{j,k} C_{i,j,k}H^{(4)}_{j,r}H^{(5)}_{k,s}$ equals $D_4^{d_4/2}D_5^{d_5/2}\sum_u(40S_{iu})C_{u,r,s}$, with $D_4=2,D_5=10+2\sqrt5$ here denoting the two squared denominators. These equalities follow by substitution and are checked coefficient by coefficient in $\mathbb Z[\sqrt5]$ by [verify_transformations](../../scripts/order_four_characters.py). The total scalar weight is four, with $(-i)^4=1$.
>
> **⟨2⟩2.** The same tensor identity applies with the two indicated derivatives of either triple.
>
> **Proof.** The three components of each triple are linearly independent polynomials by the different second-variable residues. The tensor identity in ⟨2⟩1 and injectivity of $I$ show their two spans are individually invariant under the substitutions, by taking the span of the slices in either polynomial variable pair. Each triple therefore transforms at weight two with a constant matrix for each generator. The two signs $(-i)^2$ in their ordinary weight-two inversion laws cancel in the tensor. Differentiating the eta law gives the Serre derivative rule for $\nabla_w$, preserving the matrix and increasing the weight by two. Thus every product in $\mathcal P$ has the required matrix, with total weight $16-12=4$.
>
> **⟨2⟩QED.** Apply these substeps and modularity of the scalar factors. The linear map $I$ has a constant inverse on its image because all nine entries appear separately.

**⟨1⟩3.** The two divided expressions have no negative powers at infinity. They have no interior pole.

**Proof.** The initial exponents of $A$ are $0,1/4,3/4$ and those of $B$ are $0,2/5,3/5$. Subsequent powers in each component have integer increments. For an exponent $w$ the three initial multipliers of the derivatives are $1,60w-10,(60w-10)(60w-20)$. Their pairing with $L$ vanishes for $w=0,1/4$, and both $R,R'$ kill $w=0$. Thus the leading coefficient vanishes whenever the two exponents sum to less than one, because every $D_j$ has constant one. The denominator has a simple zero at infinity and no zero inside.

**⟨1⟩4.** Formula (2) has the claimed polar part, and its coefficient signs force (3).

**Proof.** Insert the first two grades of the theta polynomials in (2), keeping one additional grade before division by $\Delta$. The constants of $F$ on the ten twist-one coordinates are $1$ at index zero and zero elsewhere. The coefficients at indices $(11,14,16,23)$ in grade zero of (1) are $(1,x,x,y)$. At index 1 in grade one the coefficient is $6-2x-10y$. At index 18 in grade zero it is $5-2x-2y$. Thus $y=0$ and $0\le x\le2$ by nonnegative integrality. The coefficient arithmetic uses $q\partial_q(q^{t/20+n})=(t/20+n)q^{t/20+n}$ and is reproducible with [coefficients](../../scripts/order_four_characters.py) at $(x,y)=(0,0),(1,0),(0,1)$, since the formulas are affine.

**⟨1⟩QED.** Steps 1–4 give existence as modular functions for all parameters and the constraints for (1). Section 1 gives completeness. The separate [all-orders check](order-four-positivity.md) tests the three remaining vectors.

## 3. The three series at a glance

The vacuum is
$$
      \chi_0=q^{-1/3}
         (1+(4+2x)q+(65+6x)q^2+(460+14x)q^3+\cdots).
$$
The table gives the first two coefficients **after extracting $q^{t_i/20-1/3}$**, so a zero leading term raises the lowest conformal weight by one if the next term is positive. Grouped positions have identical characters by (2).

| Positions | $t_i/20$ | $a_i(0)$ | $a_i(1)$ |
|---|---:|---:|---:|
| 0 | 0 | 1 | $4+2x$ |
| 1 | 0 | 0 | $6-2x$ |
| 2 | 0 | 0 | $60-2x$ |
| 3 | 0 | 0 | $66+2x$ |
| 4–7 | 0 | 0 | 28 |
| 8, 10 | 0 | 0 | 64 |
| 9, 12 | $1/2$ | 8 | 288 |
| 11 | $1/4$ | 1 | 134 |
| 13 | $3/4$ | 28 | 568 |
| 14, 16 | $1/4$ | $x$ | $64+2x$ |
| 15, 17 | $3/4$ | $12-2x$ | $248-4x$ |
| 18 | $2/5$ | $5-2x$ | $196-6x$ |
| 19 | $2/5$ | $2+2x$ | $202+6x$ |
| 20 | $3/5$ | $12-2x$ | $335-8x$ |
| 21 | $3/5$ | $14+2x$ | $328+8x$ |
| 22 | $13/20$ | $16+2x$ | $384+8x$ |
| 23 | $3/20$ | 0 | $92-6x$ |
| 24 | $17/20$ | $32+4x$ | $640+10x$ |
| 25 | $7/20$ | $4-2x$ | $168-4x$ |

**Reproduce.** From the repository root with the tested Python dependencies, use `python3 -B -m scripts.order_four_characters --polar 1 --count 6`. The option `--extra 1` displays the excluded weight-$3/20$ pole. The test `--verify` performs the exact polynomial and coefficient checks. Distinct simple labels can have equal unflavoured characters.
