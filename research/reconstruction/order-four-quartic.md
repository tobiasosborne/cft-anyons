# What do fourth moments force in the four-current candidate?

*18 December 2026. PR38, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-quartic.md) · [Exact calculation](../../scripts/order_four_quartic.py).*

**Inputs.** Use the unitary VOA and module assumptions of [PR37 §§1–2](order-four-currents.md) and its notation with $x=0$. Keep the positions, weights and theta polynomials of [PR35](order-four-characters.md). Write $H$ for the standard Hermitian Cartan of the simple ideal, and $J$ for the Hermitian abelian current normalised by $g(J)=10$. For $X=H,J$ put
$$
     F_i(X)=\operatorname{Tr}_{M_i[\lambda_i]}X_0^4 .
$$
Here $B_i(X)$ is the quadratic trace of PR37 and the vacuum test grade is one. The script [order_four_quartic](../../scripts/order_four_quartic.py) uses the exact data and equations of [order_four_moments](../../scripts/order_four_moments.py).

**Output PR38.** On the six-dimensional grade of the simple current at position 1 the $\mathfrak{sl}_2$ representation is $5\oplus1$ and the abelian charge is zero. At both positions 9 and 12 the eight states at weight $1/2$ are four doublets. The abelian charges at position 18 and weight $2/5$ are $0,\pm1,\pm2$. At position 25 and weight $7/20$ there are two doublets of charges $\pm1/2$.

**⟨1⟩1.** For a Hermitian current $X$, put $g=g(X)$. A weight-eight holomorphic column with the $S,\Theta$ action is
$$
    W_i=\eta^8\operatorname{Tr}_{M_i}
      \left(\left[X_0^4-\frac{g}{2}E_2 X_0^2+\frac{g^2}{48} E_2^2\right]
                           q^{L_0-1/3}\right).                       \tag{1}
$$

> **⟨2⟩1.** The bracket vector $X[-1]^4\mathbf1$ is $X_{-1}^4\mathbf1-(g/2)X_{-1}^2\mathbf1+(g^2/48)\mathbf1$.
>
> **Proof.** On the polynomial span of $X_{-1}$ acting on the vacuum, the constant term of $Y[X,z]$ acts by multiplication by $X_{-1}$ minus $g/12$ times differentiation in that variable. Indeed $X_0$ vanishes there, only $X_1$ can contribute a contraction, and its coefficient is the constant of $e^z/(e^z-1)^2$. Iterate four times.
>
> **⟨2⟩2.** In the trace of the ordinary normally ordered fourth power, the resulting polynomial in the zero mode is $X_0^4+6 A X_0^2+3 A^2$, where $A=2g\sum_{n\ge1}n q^n/(1-q^n)$.
>
> **Proof.** The field of $X_{-1}^r\mathbf1$ is the normally ordered $r$th power by the vertex algebra normal-product identity. In each normally ordered monomial of modes move a negative mode $X_{-n}$ around the trace and back to the left past the positive modes. Each occurrence of $X_n$ contributes a contraction $ngq^n/(1-q^n)$, by cyclicity and the current commutator as in PR37.1 step 2. A remaining unpaired nonzero mode has zero trace by the same calculation or the grade shift. This recursion counts each matching of the nonzero slots once. Each unordered pair has two assignments of opposite signs before normal ordering. Choosing one pair gives six choices, and two pairs have three pairings. At any fixed grade these trace computations are finite.
>
> **⟨2⟩QED.** The ordinary square gives $X_0^2+A$. Combining the substeps replaces $A$ by $A-g/12=-gE_2/12$ in the fourth-power formula. Apply Zhu's theorem as in PR37 to the bracket-weight-four vector. This gives (1).

**⟨1⟩2.** There are sixteen tests of weight six giving the following equations, where $m_i=\dim M_i[\lambda_i]$, $C=g^2/48$ and $u_i,u'_0$ are the initial and next vacuum coefficients of the dual tests in the convention of PR37 step 3:
$$
 \sum_i u_i\left(F_i(X)-\frac{g}{2}B_i(X)+C m_i-56 C\delta_{i0}\right)
                 +C(u'_0+24u_0)=0 .                                  \tag{2}
$$

> **⟨2⟩1.** Before the twist reversal $P$ of PR37 take $\nabla_4 D$ on its twelve test columns, three additional pure theta columns, and $I((\nabla_2 A)\otimes B)$ in the notation of PR35.
>
> **Proof.** For the pure columns use exactly the arrays in [degree_six](../../scripts/order_four_quartic.py). The first two are homogeneous of degree 12 in $u,v$, and the third of degree 30 in $a,b$ of PR35. Their coefficient transformations are checked by the binomial identity of PR35.2 step 2, this time with $-40$ on the substitution side since $(-i)^6=-1$. The last mixed column transforms by the two separate triple actions proved there. The twelve derivatives use the same Serre rule.
>
> **⟨2⟩2.** In the mixed column $\nabla_2 A$ has leading coefficients $(-10,40,1120)$ and $B$ has $(1,10,20)$ at the respective exponents of PR35. Its component at the vacuum index has next coefficient $-360$.
>
> **Proof.** In the first component $A_0=1-8q+\cdots$, $B_0=1+20q+\cdots$. Apply $\nabla_2$ and multiply. For the other leading coefficients use PR35.2 step 3. The last two tensor entries start a grade later because their exponents exceed one.
>
> **⟨2⟩QED.** Apply $P$ and pair with (1), dividing by $\Delta$ as in PR37 (3). The vacuum constant is $C$, and the scalar factor of the last term of (1) has correction $-56$ from $\eta^8$ and $E_2^2$. The quadratic and fourth zero modes annihilate the vacuum. This gives (2) by the same weight-two residue argument.

**⟨1⟩3.** For $X=H$ the simple-current grade cannot be trivial under the simple ideal.

> **⟨2⟩1.** In either case of PR37.2 put $g=8$, $t=8$, $a=b=0$ in its parameter list. For the trivial case $k'=0$, and for $5\oplus1$ one has $k'=40$. The corresponding $F_i(H)$ on positions $0,1,18,19,25$ are
> $$
>           (32,0,32,0,0)\quad\text{or}\quad (32,544,0,0,4)
> $$
> respectively. Positions $11,14,16,23$ give zero in both cases.
>
> **Proof.** Use the weights of the irreducible $\mathfrak{sl}_2$ modules. Position 18 has dimension five and quadratic index $B_{18}(H)/2$ either four or zero by PR37 (1). In dimension five the former requires one triplet and two singlets by the dimension-index formula of PR37.2 step 1. Position 19 is trivial for the simple ideal. At 25 dimension four and index zero or two give respectively singlets or two doublets. At 11 use the one-dimensional space, and the other three indicated grades are empty.
>
> **⟨2⟩QED.** Use (2) with the quadratic traces from [traces](../../scripts/order_four_moments.py). Deleting the nine known positions leaves a rational system with 16 rows and 17 columns. In the first case its rank is 15 and the augmented rank 16. In the second both ranks are 15. The exact eliminations and the input values are in [verify_fourth](../../scripts/order_four_quartic.py). Thus the first case is impossible.

**⟨1⟩4.** Both half-weight spaces in the output consist of four doublets.

**Proof.** In the consistent system step 3 gives with free coordinates $F_{12},F_{24}$ the rows
$$
            F_9=-28-F_{12}+F_{24}/8,\qquad
            F_{22}=368-F_{24}
$$
by the same elimination. Positions 9 and 12 have dimension eight and quadratic index four by PR37.1 and its trace system. Thus each is a triplet plus five singlets, or four doublets. Their respective fourth traces are 32 or 8. Since $F_{22}\ge0$, the sum $F_9+F_{12}\le18$, forcing both to be eight.

**⟨1⟩5.** The charges of $J$ at positions 1 and 25 have the asserted values.

**Proof.** At position 1 each simple summand occurs once, so $J_0$ acts by scalars separately. The summands are inequivalent and self-dual and the bilinear form is nondegenerate on each, forcing zero scalars by skew symmetry. Thus $k'(J)=0$. At position 25 the two doublets are a defining module times a multiplicity space of dimension two. The two eigenvalues on this multiplicity must be opposite by tracelessness. Since $10B_{25}(J)=10$ by PR37, the charges are $\pm1/2$.

**⟨1⟩QED.** For $J$ put $g=10,t=k'=a=b=0$. At $0,1,19,25$ the fourth traces are $0,0,2,1/4$ by step 5 and PR37.2. Positions $11,14,16,23$ are zero as before. In (2) the remaining system has rank 16 on 18 unknowns, with $F_{18}(J)=34$ independent of both free variables, as checked by the same script. Here $B_{18}(J)=10$ and the eigenvalues on this five-dimensional space come in opposite pairs by the invariant form. Writing them as $0,\pm u,\pm v$ gives $u^2+v^2=5$, $u^4+v^4=17$, hence squared charges 1 and 4. Steps 3–5 give the remaining claims.

**Scope.** These conditions apply to the chiral realisation problem under the assumptions of PR37. No existence of a VOA is asserted.
