# Independent review of AT5–AT7, the contour estimate from mixed dominoes

*23 December 2026. Referee: Claude Opus 5.6. Author of the reviewed text: GPT-6.3 Astra.*

**Reviewed file.** `astra-pr151-trap-peierls.md`, SHA-256 `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc`, 156 lines. No other private draft was read. The repository was read as a working tree while `main` moved from `8065c8e` to `62b451f`. The four source files used are fixed by hash in section 8. No numerics were run.

## 1. Verdict

| Output | Verdict | Condition |
|---|---|---|
| **AT5**, (3) | **Accepted** as an implication from its stated inputs | Replace the three imports for the two readings by R1 below, and the uncited trace Hölder inequality by H |
| **AT6**, (6) | **Accepted** as stated, for signed or complex $w(\omega)$ | AT5. No repair of its own |
| **AT7**, (9) | **Accepted** as stated | AT6 and the separate heat bound at size $N$ |

I tried to refute the theorem at each point named in the assignment and found no counterexample and no false step. All constants in (3), (6), (8) and (9) are correct.

Three findings go beyond wording.

1. **Imports (F1).** None of the three cited results has hypotheses that match this use. The needed statement is true and elementary. R1 proves it.
2. **Hypothesis (1) (F2).** The sentence that (1) holds "by the unmarked turn, the bulk bound and heat" has no proof in the file. The first half of (1) is automatic at every size, by R2. The second half is a genuine hypothesis.
3. **Labels moved by $\pi$ (F3).** Condition (2) is stronger than it looks. It forces every label with $\pi(s)\ne s$ to have weight at most $|\mathcal B|\epsilon^{1/8}$ at each site, by R3. The theorem stays true, but it cannot describe long-range order between two alternatives that a spatial reflection exchanges.

H, R1, R2 and R3 are new text by this referee. Under the repository rule they are proposals until a different model has reviewed them. The verdicts above rest on my own check of the original argument.

## 2. The points named in the assignment

**Size alignment. Correct.** Each tile has area $2b^2$ and $m=4b$.

| Tiling | Columns $l$ | Rows $h$ | At $m\times m$ | Powers of $YY^*$, $XX^*$ at $m\times m$ |
|---|---|---|---|---|
| Horizontal dominoes | $L/2$, even because $4\mid L$ | $H=2L$ | $2\times4$ | $1$, $2$ |
| Vertical dominoes | $L$ | $H/2=L$ | $4\times2$ | $2$, $1$ |

All four counts on the large torus are even, as alternating reflections need. The ratios $M/m=L/2$ and $N/m=L/4$ are integers at least one. The condition $4\mid L$ is needed twice, for the parity of $l$ with horizontal dominoes and for the integer ratio $N/m$. Both origin parities are allowed because $L$ and $H$ are even, and translation by one block or by $b$ periods preserves the checkerboard and the marks. AT5 itself needs only $4\mid L$ and $4\mid H$. The relation $H=2L$ enters in AT6 ⟨1⟩3 and AT7.

**Shift of the sandwich cut. Correct.** The marks sit between two factors $A^{1/2}$, which is where $S_N$ acts. The time cut lies $b/2$ periods away, an integer because $b$ is even, and is again between two factors $A^{1/2}$. So a tile row is $S_N^{b/2}\Pi S_N^{b/2}$ or $S_N^{b/2}\Pi' S_N^{b}\Pi S_N^{b/2}$, and its adjoint is its time reflection. The spatial cut is a different one. It halves the *across* gates in the turned reading, and no mark touches it. The operator $P$ of AT7 acts at the same cut as the marks, so no conjugation by $A^{1/2}$ is missing.

**Antilinear reflection. Correct.** The spatial reflection is conjugation by the antiunitary $\Theta$ that reverses the letters and applies the real structure. It is multiplicative, so it keeps the time order, and it sends projections to projections. It fixes $G$ by $S(G)=G=G^*$, and it fixes $G^{1/2}$ by uniqueness of the positive root. The last point is needed because marked inside gates are split. The file does not say it. See R1 ⟨1⟩1. The reflection commutes with the adjoint, so the space and time reflections commute on labels.

**Reflected adjacency under $\pi$. Correct, with a consequence.** On the $4\times4$ array of sites of $Z_m[D]$:

- A horizontal tile $(s,t)$ gives four equal rows $s,\ t,\ \pi(t),\ \pi(s)$.
- A vertical tile $(s;t)$ gives rows with labels $s,t,t,s$ in the first column, and columns that alternate between the label and its image under $\pi$.

AT5 and AT6 use only the labels of $\omega$ itself and the numbers $Z_m[D]$. They never claim that the reflected neighbours are equal or mixed, and never use that $A$ is $\pi$-invariant. So no step fails when $\pi\ne1$. The horizontal tile $(s,\pi(s))$ and the vertical tile $(s;s)$ give the *same* array, which is the source of F3.

**Nonnegative amplitudes. No hidden use.** Nonnegativity is used only for traces of powers of $YY^*$ and $XX^*$, where it is proved, and for the numerator in AT7. In AT6 the functional is used only through linearity, normalisation and the bound (3) on absolute values. The sum over untested sites is done before absolute values are taken, by $\sum_sP_s=1$. An event with no assignment has indicator zero, so its value is zero without any positivity.

**Passage from the large torus to $4b\times4b$. Correct, with no lost factor.** For $K\ge0$ and an integer $\alpha\ge1$, $\operatorname{Tr}K^{\alpha}\le(\operatorname{Tr}K)^{\alpha}$. Applied to $(XX^*)^{h_m/2}$ with $\alpha=M/m$, then to $(YY^*)^{l_m/2}$ with $\alpha=N/m$, it gives exactly the exponent $NM/m^2$. No dimension enters. After division by $Z(N,M)\ge e^{f'NM}$ the rate cancels exactly. The exponent per tile is
$$
 \frac{NM}{m^2}\cdot\frac1{lh}=\frac{NM}{16b^2}\cdot\frac{2b^2}{NM}=\frac18 .
$$
An empty tile must be, and is, compared with $Z(N,M)$ directly. Using $W$ for it would cost a bulk factor.

## 3. Step checks

### AT5

| Step | Result |
|---|---|
| ⟨1⟩1 / ⟨2⟩1 | Correct with R1(a), (b) and H at exponent $l$. The $Y_i$ are not Hermitian, so the Hermitian version in PR10 T-B ⟨1⟩2 would not suffice as an import. |
| ⟨1⟩1 / ⟨2⟩2 | Correct with R1(c) and H at exponent $h$. The first factor is already a nonnegative trace, so its $1/l$ power is legitimate. |
| ⟨1⟩2 | Correct. It holds for the empty tile too, but must not be used there. |
| ⟨1⟩3 | Correct. Four factors $S_m^b\Pi_j$ with $\lVert\Pi_j\rVert\le1$ and exponent $4$ already suffice. |
| ⟨1⟩4 | Correct. At most $k$ tiles are nonempty. $W\ge1$ and $\epsilon\le1$ are both used. |

### AT6

| Step | Result |
|---|---|
| ⟨1⟩1 | Correct. A component of an even graph is even, and all chosen edges at a vertex lie in one component. Components that wind are included. For $x=y$ take the trivial path. |
| ⟨1⟩2 / ⟨2⟩1 | Correct and generous. A connected even graph with $j$ edges has at most $j$ vertices, and a dual vertex tests the four sites around it. So $4j$ sites suffice in place of $16j$. |
| ⟨1⟩2 / ⟨2⟩2 | Correct. The four classes of bonds are the four tilings, distinct bonds in a class lie in distinct tiles, and different colours force different labels. The tiling can be chosen once for the whole family $\mathscr F$. |
| ⟨1⟩2 / ⟨2⟩3 | Correct. $k\le16j$ gives $W^{2j}$, $r\ge j/4$ gives $\epsilon^{j/32}$, and there are at most $|\mathcal B|^{16j}$ assignments. |
| ⟨1⟩3 / ⟨2⟩1–⟨2⟩2 | Correct. $LH=2L^2\le32j^2$ uses $H=2L$. |
| ⟨1⟩3 / ⟨2⟩3 | Correct. The lifted tour closes because $j$ is below both periods, and its box injects into the torus, so the lifted graph is even. The boundary of the dual square around a site $v$ meets $\Gamma$ in $\deg_\Gamma v$ edges modulo two. This is odd only at $x$ and $y$. |
| ⟨1⟩3 / ⟨2⟩4 | Correct. $2(2j+6)^2=8(j+3)^2\le32(j+1)^2$ and $32j^2\le128(j+1)^2$. |
| ⟨1⟩4 | Correct. The product over all $C$ dominates the sum over families, compatible or not. The series converges for $4z_\epsilon<1$. $B(\epsilon)$ depends only on $|\mathcal B|$, $W$ and $\epsilon$. |

### AT7

| Step | Result |
|---|---|
| ⟨1⟩1 | Correct. The sites $(i,j)$ and $(i,j+L)$ are $Lb=N$ periods apart, and $M=2N$ leaves $N$ periods on the other side. |
| ⟨1⟩2 | Correct. The terms with $i=\Omega$ and with $j=\Omega$ each give half of $\lVert(1-T^N)P\Omega\rVert^2$. The factor $1/4$ in (9) is right. No simplicity of the top is used. |

## 4. Findings

**F1. The imports do not match, though the fact is true.** [A52.1](../../../turned-ring.md) is stated for a unitary fusion category and gives traces on punctures. The ordinary case is its instance for the trivial category, which the file does not say. [PR10 T-A ⟨1⟩2](../../../reconstruction/pressure.md) concerns heat gates under condition (R), with no marks. [PR151 VR0(iv)](../../../reconstruction/vacuum-return/closed.md) assumes more than one simple object and has no marks. Only their geometry carries over. **Repair:** cite R1 and H.

**F2. Hypothesis (1) is partly automatic and partly external.** With $f'=\lim_n\Lambda'_n/n$ the bound $Z(N,M)\ge e^{f'NM}$ holds at every size, by R2. This matters because AT6 is claimed uniformly in $L$, so the first half of (1) is needed for all $L$ with one $f'$. The bound $e^{-f'm^2}Z(m,m)\le W$ is a heat bound at block scale and is not derived. **Repair:** cite R2 and keep the second half as a hypothesis.

**F3. Condition (2) suppresses labels moved by $\pi$.** See R3. In the regime $4z_\epsilon<1$ of AT6 at least one label is fixed by $\pi$, and the moved labels carry total weight at most $|\mathcal B|^2\epsilon^{1/8}$. If $A$ contains only moved labels, $P\Omega$ is itself small and (9) says nothing new. An application must therefore use alternatives that are each reflection symmetric. **Repair:** none needed for the truth of AT5–AT7. The scope paragraph should state it.

**F4. Wording.** $W$ denotes both the heat constant and the edge set $W(\omega)$. In AT6 take $\Gamma$ trivial when $x=y$. Neither affects a step.

## 5. External hypotheses

Everything here is supplied, and nothing in the file proves it.

1. $V$ is an ordinary finite-dimensional Hilbert space with a symmetric standard cup, $G\ge0$, $S(G)=G$, and $S_N\ne0$. Traces are ordinary, with no puncture or seam.
2. $b$ is even, $4\mid L$ and $H=2L$.
3. $\{P_s\}$ is a finite resolution of the identity by projections in one block, stable under the reflection $\Theta$, which defines $\pi$. The number of labels is fixed along any sequence.
4. $e^{-f'm^2}Z(m,m)\le W$ at the block scale $m=4b$, with $W$ fixed.
5. The bound (2) for all $|\mathcal B|(|\mathcal B|-1)$ ordered pairs of different labels, in both orientations. **This is the decisive analytic input.** The file gives no means of proving it for any $G$.
6. For AT7 only: $\operatorname{Tr}T^{2N}\le W_*$ at the *large* size $N$. This does not follow from item 4. The comparison (5) for the empty tile gives only $W^{L^2/8}$.

## 6. Repairs in full

### H. Trace Hölder inequality for arbitrary matrices

**Inputs.** Integers $l,n\ge1$ and $C_1,\dots,C_l\in M_n(\mathbb C)$. Let $s_1(C)\ge\dots\ge s_n(C)\ge0$ be the singular values and $\lVert C\rVert_l=(\sum_is_i(C)^l)^{1/l}$.

**Output H.** $|\operatorname{Tr}C_1\cdots C_l|\le\prod_{j=1}^l\lVert C_j\rVert_l$. For even $l$, $\lVert C\rVert_l^l=\operatorname{Tr}(CC^*)^{l/2}$.

**⟨1⟩1.** Suppose every $C_j$ is invertible. Put $a_i=\log s_i(C_1\cdots C_l)$ and $b_i=\sum_j\log s_i(C_j)$. Then $\sum_{i\le k}a_i\le\sum_{i\le k}b_i$ for $1\le k\le n$.

**Proof.** The norm of the $k$th exterior power of $C$ is $\prod_{i\le k}s_i(C)$, by a singular value decomposition. Exterior powers are multiplicative and the norm is submultiplicative.

**⟨1⟩2.** Under the same assumption $\sum_ie^{a_i}\le\sum_ie^{b_i}$.

**Proof.** Both lists are decreasing. For real $r$, $\sum_i(a_i-r)_+$ is the maximum over $0\le k\le n$ of $\sum_{i\le k}(a_i-r)$, and likewise for $b$. By ⟨1⟩1, $\sum_i(a_i-r)_+\le\sum_i(b_i-r)_+$. Integrate against $e^r\,dr$ over $\mathbb R$ and use $\int(a-r)_+e^r\,dr=e^a$.

**⟨1⟩3.** $\sum_i\prod_js_i(C_j)\le\prod_j\lVert C_j\rVert_l$.

**Proof.** If some $\lVert C_j\rVert_l=0$, both sides vanish. Otherwise scale so that every $\lVert C_j\rVert_l=1$. By the arithmetic–geometric mean inequality the left side is at most $\sum_il^{-1}\sum_js_i(C_j)^l=1$.

**⟨1⟩4. QED.**

**Proof.** A singular value decomposition gives $|\operatorname{Tr}C|\le\sum_is_i(C)$. With ⟨1⟩2 and ⟨1⟩3 this proves the bound for invertible matrices. These are dense and both sides are continuous, so it holds in general. The last formula holds because the eigenvalues of $CC^*$ are the $s_i(C)^2$.

### R1. The two readings of a marked checkerboard and their reflections

**Inputs.** $V$ is a Hilbert space of dimension $D$ with $1\le D<\infty$, and $J$ is an antiunitary on $V$ with $J^2=1$. Fix an orthonormal basis $(e_a)$ with $Je_a=e_a$. The cup is $\sum_ae_a\otimes e_a$, the form of a symmetric standard cup. $G\in\operatorname{End}(V\otimes V)$ is positive, with entries $G^{ab}_{cd}=\langle e_a\otimes e_b,\,G\,e_c\otimes e_d\rangle$, where $a,b$ are the upper left and right legs and $c,d$ the lower ones. The quarter-turn invariance is
$$
 G^{ab}_{cd}=G^{bd}_{ac}\qquad\text{for all }a,b,c,d.
 \tag{Q}
$$
For $n\ge1$ let $A_n$ be the product of $G$ on the pairs $(2i-1,2i)$ of $2n$ letters and $B_n$ the product on the pairs $(2i,2i+1)$, with last pair $(2n,1)$. Put $S_n=A_n^{1/2}B_nA_n^{1/2}$ and $Z(n,m)=\operatorname{Tr}S_n^m$.

For the marked statements let $b$ be positive and even, $L,H\ge1$, $N=Lb$, $M=Hb$. Let $X=(X_{ij})$, $i\in\mathbb Z/L$, $j\in\mathbb Z/H$, be **arbitrary** operators on the $2b$ letters of a block. With later times to the left put
$$
 Z[X]=\operatorname{Tr}\prod_{j}^{\leftarrow}\Big(\big(\textstyle\bigotimes_iX_{ij}\big)S_N^b\Big).
$$
On any even number of letters let $\Theta$ apply $J$ to every letter and reverse the order. Write $\theta(X)=\Theta X\Theta^{-1}$.

**Output R1.**

- **(a)** For $w\ge1$ with $w\mid L$ there is a map $Y$ from arrays on $w$ consecutive blocks and all $H$ rows to $\operatorname{End}(V^{\otimes2M})$, depending only on $G,b,w,H$, such that $Z[X]=\operatorname{Tr}\,Y(X^{(l)})\cdots Y(X^{(1)})$. Here $l=L/w$ and $X^{(1)},\dots,X^{(l)}$ are the successive column strips, starting at any block boundary.
- **(b)** $Y(X)^*=Y(X^\theta)$ with $(X^\theta)_{ij}=\theta(X_{w+1-i,\,j})$ for $1\le i\le w$.
- **(c)** For $r\ge1$ with $r\mid H$ and an array on $r$ consecutive rows let
 $$
 E(X)=S_N^{b/2}\big(\textstyle\bigotimes_iX_{ir}\big)S_N^b\cdots S_N^b\big(\textstyle\bigotimes_iX_{i1}\big)S_N^{b/2}.
 $$
 Then $Z[X]$ is the trace of the product of the $H/r$ operators $E$ of the successive row strips, and $E(X)^*=E(X^\tau)$ with $(X^\tau)_{ij}=X_{i,\,r+1-j}^*$. The operations $\theta$ and $\tau$ commute.
- **(d)** $Z(n,m)=Z(m,n)$ for all $n,m\ge1$.

**⟨1⟩1.** $\theta(G)=G$ and $\theta(G^{1/2})=G^{1/2}$ on two letters.

> **⟨2⟩1.** $G^{ab}_{cd}=\overline{G^{ba}_{dc}}$.
>
> **Proof.** By (Q) and $G=G^*$, $G^{ab}_{cd}=G^{bd}_{ac}=\overline{G^{ac}_{bd}}$. Condition (Q) with $(a,b,c,d)$ replaced by $(b,a,d,c)$ reads $G^{ba}_{dc}=G^{ac}_{bd}$.
>
> **⟨2⟩2. QED.**
>
> **Proof.** Since $Je_a=e_a$, the entry of $\theta(G)$ at $(ab;cd)$ is $\overline{G^{ba}_{dc}}$, so ⟨2⟩1 gives $\theta(G)=G$. The map $\theta$ is antilinear, multiplicative and commutes with the adjoint. So $\theta(G^{1/2})$ is a positive square root of $G$ and equals $G^{1/2}$.

**⟨1⟩2.** Regard $G$ on an across pair as a matrix $\hat G$ from its left legs (upper, lower) $=(a,c)$ to its right legs (upper, lower) $=(b,d)$. Then $\hat G=G$ as an operator on $V\otimes V$. In particular $\hat G\ge0$.

**Proof.** $\hat G_{(b,d),(a,c)}=G^{ab}_{cd}=G^{bd}_{ac}$ by (Q).

**⟨1⟩3.** (a) holds.

> **⟨2⟩1.** Number the periods by $t\in\mathbb Z/M$ so that the marks of row $j$ stand between the across layers $t$ and $t+1$ for $t=jb$. On the $2bw$ letters of a strip let $\mathcal A_t(X)$ be the operator between these two across layers. It is $G^{\otimes bw}$ on the inside pairs if $b\nmid t$, and $(G^{1/2})^{\otimes bw}\big(\bigotimes_iX_{ij}\big)(G^{1/2})^{\otimes bw}$ if $t=jb$. For labels $\lambda=(\lambda_t^+,\lambda_t^-)_t$ and $\rho=(\rho_t^+,\rho_t^-)_t$ of the basis put
> $$
>  K(X)_{\rho,\lambda}=\operatorname{Tr}\prod_t^{\leftarrow}\mathcal A_t(X)\Big(|e_{\lambda_t^+}\rangle\langle e_{\lambda_t^-}|\otimes G^{\otimes(bw-1)}\otimes|e_{\rho_t^+}\rangle\langle e_{\rho_t^-}|\Big).
> $$
> Then $Z[X]=\operatorname{Tr}\prod_{i}^{\leftarrow}\hat G^{\otimes M}K(X^{(i)})$.
>
> **Proof.** Expand each across gate at a strip boundary as $\sum G^{ab}_{cd}\,|e_a\rangle\langle e_c|\otimes|e_b\rangle\langle e_d|$. Its left factor acts on the last letter of one strip, with $(a,c)=(\rho_t^+,\rho_t^-)$. Its right factor acts on the first letter of the next strip, with $(b,d)=(\lambda_t^+,\lambda_t^-)$. The remaining operators are products over strips, so the trace over $V^{\otimes2N}$ factorises for fixed labels. The coefficient of the gate is $\hat G_{(b,d),(a,c)}$. Summing over labels is matrix multiplication from strip $i$ to strip $i+1$, cyclically.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By ⟨1⟩2 put $Y(X)=(\hat G^{1/2})^{\otimes M}K(X)(\hat G^{1/2})^{\otimes M}$. Cyclicity in ⟨2⟩1 gives (a). The strips may start at any block boundary because the layers are periodic.

**⟨1⟩4.** (b) holds.

> **⟨2⟩1.** $\overline{K(X)_{\rho,\lambda}}=K(X^\theta)_{\lambda,\rho}$.
>
> **Proof.** For the antiunitary $\Theta$ on the $2bw$ letters, $\overline{\operatorname{Tr}Q}=\operatorname{Tr}\Theta Q\Theta^{-1}$. Conjugation by $\Theta$ is multiplicative, so it keeps the order of the times. By ⟨1⟩1 it fixes the layers of $G$ and $G^{1/2}$ on inside pairs and the interior across pairs, since reversal maps each kind of pair to itself. It exchanges the matrix units on the first and last letters because the basis is real. It takes $\bigotimes_iX_{ij}$ to $\bigotimes_i\theta(X_{w+1-i,j})$. The result is the definition of $K(X^\theta)$ with $\lambda$ and $\rho$ exchanged.
>
> **⟨2⟩2. QED.**
>
> **Proof.** By ⟨2⟩1, $K(X)^*=K(X^\theta)$. The outer factors $(\hat G^{1/2})^{\otimes M}$ are Hermitian by ⟨1⟩2.

**⟨1⟩5.** (c) holds.

**Proof.** Write each $S_N^b$ that joins two row strips as $S_N^{b/2}S_N^{b/2}$, which is possible because $b$ is even. Use cyclicity. The adjoint formula follows from $S_N=S_N^*$ and reversal of the order. The operations commute because $\theta(X^*)=\theta(X)^*$ and one changes only $i$, the other only $j$.

**⟨1⟩6.** (d) holds.

> **⟨2⟩1.** For a strip of a single cell without marks, $K$ is the product over $t\in\mathbb Z/m$ of $G$ acting on the pairs $\big((t+1)^-,\,t^+\big)$ of the $2m$ boundary labels.
>
> **Proof.** The formula of ⟨1⟩3 / ⟨2⟩1 for one cell and $m$ periods, with $\mathcal A_t=G$, gives
> $$
>  K_{\rho,\lambda}=\prod_tG^{\lambda_{t+1}^-\,\rho_{t+1}^-}_{\lambda_t^+\,\rho_t^+}=\prod_tG^{\rho_{t+1}^-\,\rho_t^+}_{\lambda_{t+1}^-\,\lambda_t^+},
> $$
> where the second equality is (Q).
>
> **⟨2⟩2. QED.**
>
> **Proof.** Order the $2m$ labels as $m^+,m^-,(m-1)^+,\dots,1^+,1^-$. By ⟨1⟩2, $\hat G^{\otimes m}$ is $G$ on the pairs $(t^+,t^-)$, which is $A_m$. By ⟨2⟩1, $K$ is $G$ on the pairs $((t+1)^-,t^+)$, including $(1^-,m^+)$, which is $B_m$. The factorisation of ⟨1⟩3 / ⟨2⟩1 with $n$ strips of one cell and no marks gives $Z(n,m)=\operatorname{Tr}(A_mB_m)^n=\operatorname{Tr}S_m^n=Z(m,n)$.

**⟨1⟩7. QED.**

**Proof.** Steps ⟨1⟩3–⟨1⟩6 prove (a)–(d).

**Use in AT5.** For marks $P_s$ and $1$, the stated input on $\pi$ is $\theta(P_s)=P_{\pi(s)}$. Then R1(a)–(c) and H are exactly what ⟨1⟩1–⟨1⟩3 of AT5 use.

### R2. The lower half of hypothesis (1)

**Inputs.** $V$, $D$, $G$, $S_n$, $Z(n,m)$ as in R1, without marks. Assume $S_{n_0}\ne0$ for one $n_0\ge1$.

**Output R2.** $S_n\ne0$ for every $n\ge1$. With $\Lambda'_n=\log\lVert S_n\rVert$ the limit $f'=\lim_{n\to\infty}\Lambda'_n/n$ exists and is finite, and
$$
 Z(N,M)\ge e^{f'NM}\qquad\text{for all }N,M\ge1.
$$

**⟨1⟩1.** $S_n\ne0$ for every $n$.

**Proof.** If $S_n=0$ then $0=Z(n,n_0)=Z(n_0,n)=\operatorname{Tr}S_{n_0}^n$ by R1(d). Since $S_{n_0}\ge0$, this forces $S_{n_0}=0$, a contradiction.

**⟨1⟩2.** $\Lambda'_{kn}\le k\Lambda'_n$ for all $k,n\ge1$.

**Proof.** For $q\ge1$, R1(d) gives
$$
 e^{q\Lambda'_{kn}}\le Z(kn,q)=\operatorname{Tr}S_q^{kn}\le(\operatorname{Tr}S_q^n)^k=Z(n,q)^k\le\big(D^{2n}e^{q\Lambda'_n}\big)^k .
$$
Take logarithms, divide by $q$ and let $q\to\infty$.

**⟨1⟩3.** $\Lambda'_{kn}\ge k\Lambda'_n-2k\log D$ for all $k,n\ge1$.

**Proof.** By R1(d), $e^{kn\Lambda'_n}\le Z(n,kn)=Z(kn,n)\le D^{2kn}e^{n\Lambda'_{kn}}$. Take logarithms and divide by $n$.

**⟨1⟩4.** The limit $f'$ exists, is finite, and $\Lambda'_n\ge f'n$ for every $n$.

**Proof.** By ⟨1⟩2 and ⟨1⟩3, $\Lambda'_{kn}/(kn)$ lies in $[\Lambda'_n/n-2n^{-1}\log D,\ \Lambda'_n/n]$. Compare $n$ and $n'$ through $nn'$ to get $|\Lambda'_n/n-\Lambda'_{n'}/n'|\le2(1/n+1/n')\log D$. So the sequence is Cauchy. Let $k\to\infty$ in $\Lambda'_{kn}/(kn)\le\Lambda'_n/n$.

**⟨1⟩5. QED.**

**Proof.** $Z(N,M)\ge e^{M\Lambda'_N}\ge e^{f'NM}$, by $S_N\ge0$ and ⟨1⟩4.

### R3. Labels moved by the reflection have small weight

**Inputs.** All inputs of AT5, namely (1), (2), the marks and the involution $\pi$. For (iii) also the inputs of AT7.

**Output R3.** *(i)* If $\pi(s)\ne s$, then at every site $x$, $0\le\langle\mathbf 1[\omega_x=s]\rangle\le|\mathcal B|\,\epsilon^{1/8}$. *(ii)* If $\epsilon<|\mathcal B|^{-16}$, then $\pi$ has a fixed label. This holds whenever $4z_\epsilon<1$. *(iii)* If every label of $A$ is moved by $\pi$, then $\lVert P\Omega\rVert^2\le W_*|A|\,|\mathcal B|\,\epsilon^{1/8}$.

**⟨1⟩1.** Let $\pi(s)\ne s$. The vertical tile $(s;s)$ satisfies $0\le e^{-f'm^2}Z_m[(s;s)]\le\epsilon$.

**Proof.** Its reflected tiling on the $4\times4$ sites has label $s$ on alternate columns and $\pi(s)$ on the others, in every row. The horizontal tile $(s,\pi(s))$ has mirror image $(\pi(\pi(s)),\pi(s))=(s,\pi(s))$, so its reflected tiling is the same array. The two amplitudes are equal. The horizontal tile is mixed because $\pi(s)\ne s$, so (2) applies. Nonnegativity is AT5 ⟨1⟩3.

**⟨1⟩2.** Let $\pi(s)\ne s$, let $x=(i,j)$, $x'=(i,j+1)$ and $t\in\mathcal B$. Then $|\langle\mathbf 1[\omega_x=s,\ \omega_{x'}=t]\rangle|\le\epsilon^{1/8}$.

**Proof.** Choose the vertical tiling with $x,x'$ in one tile. All other tiles are empty and contribute the ratio one in AT5 (4). By AT5 (4), (5) and (1), the value is at most $(e^{-f'm^2}Z_m[(s;t)])^{1/8}$. For $t\ne s$ use (2). For $t=s$ use ⟨1⟩1.

**⟨1⟩3.** (i) holds.

**Proof.** Sum ⟨1⟩2 over $t$, using $\sum_tP_t=1$ at $x'$. The value is nonnegative because it equals $\operatorname{Tr}(S_N^MP_s)/Z(N,M)$ with $S_N\ge0$ and $P_s\ge0$.

**⟨1⟩4.** (ii) holds.

**Proof.** If no label is fixed, (i) gives $1=\sum_s\langle\mathbf 1[\omega_x=s]\rangle\le|\mathcal B|^2\epsilon^{1/8}$, so $\epsilon\ge|\mathcal B|^{-16}$. If $4z_\epsilon<1$, then $8|\mathcal B|^{16}W^2\epsilon^{1/32}<1$ with $W\ge1$, so $\epsilon<|\mathcal B|^{-512}\le|\mathcal B|^{-16}$.

**⟨1⟩5.** (iii) holds.

**Proof.** Here $M=2N$. Since $T\ge0$, $T\Omega=\Omega$ and $P\ge0$, the term of $\Omega$ in the trace gives $\lVert P\Omega\rVert^2=\langle\Omega,P\Omega\rangle\le\operatorname{Tr}T^{2N}P$. The right side is $\operatorname{Tr}T^{2N}\,\sum_{s\in A}\langle\mathbf 1[\omega_x=s]\rangle$. Use (i) and the heat bound.

**⟨1⟩6. QED.**

**Proof.** Steps ⟨1⟩3, ⟨1⟩4 and ⟨1⟩5.

## 7. Scope of the acceptance

**Accepted.** For an ordinary positive self-turned checkerboard with the inputs of section 5, small amplitudes of all mixed dominoes on the $4b\times4b$ torus force $\langle\sigma_x\sigma_y\rangle\to1$ uniformly in $L$, and force $P\Omega$ to be nearly invariant under $T^N$. The estimates are uniform in $\dim V$, $G$, $b$ and $f'$ at fixed $|\mathcal B|$, $W$ and $W_*$.

**Not shown by the file.**

- **Nothing about an arbitrary unitary fusion category is proved here.** $V$ is an ordinary Hilbert space and all traces are ordinary. Any use for PR151 needs a separate argument that supplies such a scalar checkerboard from arbitrary categorical data. I have not seen or checked one.
- No $G$ is shown to satisfy (2) or the block-scale heat bound.
- (9) does not give a second vacuum. It gives that $P\Omega$ is close to levels with $\mu^N$ near one. A second such level also needs $P\Omega$ to stay away from the line of $\Omega$, which is not addressed.
- No claim about marks at the PR151 level, charges, a fixed point or PR0 follows.

**Observation outside the verdict, not proved.** The Hölder steps appear to survive for every unitary fusion category with neutral marks if $Z$ is replaced by $J=\sum_pd_p\operatorname{Tr}_p$. The first row of A52.1 gives $J=\mathcal D\operatorname{Tr}_1$ in the turned reading, and $d_p,\mathcal D\ge1$ have the right sign in the power comparisons. A proof would have to treat the seams of A1 and the reflection $(P^*)^\vee$ of A52.2. It would remove the first limitation above, but not the need for (2).

## 8. What was read

| Repository file | SHA-256 |
|---|---|
| `research/turned-ring.md` | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| `research/reconstruction/pressure.md` | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| `research/reconstruction/vacuum-return/closed.md` | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| `research/cup-energy-inequality.md` | `4a275417d0a8edf10cb4c9d763d56187c73bbe88361ffc024736b3b362cafc9c` |

Also `AGENTS.md`, the opening of `PLAN.md`, the PR151 guide, `research/square-detector.md` §§1–2, the PR167 guide, and the Lamport section of `notes/formalisation.md`. The claim register was only searched for the relevant rows. No literature search was made, and I give no opinion on novelty.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), independent referee, 23 December 2026. The verdict covers AT5, AT6 and AT7 in the file with the SHA-256 above, and no other text.
