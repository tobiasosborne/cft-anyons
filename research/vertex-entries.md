# Can we write the vertex in the original six labels?

*18 December 2026. A102, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does the spectral solution of [A101](sum-vertex.md) require the associators of a larger category? Can we construct it directly in the fusion basis of a specified sum $Y$?

## 1. A finite test for a sum

**Inputs.** In a spherical unitary fusion category let $Y$ have dimension $D=\delta^2$, $\delta>2$. Take an isometry $\eta:1\to Y$ and an associative multiplication $M:Y^2\to Y$ with two-sided unit $\eta$. For $J=M^*M$ assume
$$
      MM^*=D1_Y,\qquad
      \operatorname{ptr}^{L}_Y(J)=\operatorname{ptr}^{R}_Y(J)=D1_Y.     \tag{1}
$$
Use the unnormalised spherical traces of [G5 §1 (D)](alternating.md). Use tensor-leg subscripts on an open chain of copies of $Y$. Set
$$
   U_{2j-1}=\delta(\eta\eta^*)_j,\qquad U_{2j}=J_{j,j+1}/\delta .
$$

**Output A102.1.** These operators obey the fine Temperley–Lieb relations with loop value $\delta$. Hence the formula of A101.2 gives a regular checked spectral Yang–Baxter solution in $\operatorname{End}(Y^2)$ with the inversion and adjoint of that result. The construction uses only $Y,\eta,M$ and the fusion category. Positivity as an operator holds for imaginary staggering at real $|t|<\lambda$ where $2\cosh\lambda=\delta$.

**⟨1⟩1.** The Frobenius identity $(M\otimes1)(1\otimes M^*)=J$ holds.

> **⟨2⟩1.** For $K=(M\otimes1)(1\otimes M^*)$, both $\operatorname{Tr}(K^*K)$ and $\operatorname{Tr}(J^2)$ are $D^3$.
>
> **Proof.** By cyclicity the former is $\operatorname{Tr}_{Y^3}((J\otimes1)(1\otimes J))$. Trace out the two outer legs by (1). For the latter use $J^2=DJ$ and $\operatorname{Tr}J=D^2$.
>
> **⟨2⟩QED.** The mixed trace is $\operatorname{Tr}_Y M(M\otimes1)(1\otimes M^*)M^*=D^3$ by associativity and (1). Thus $\operatorname{Tr}((K-J)^*(K-J))=0$, with the trace taken on the whole product. Use faithfulness.

**⟨1⟩2.** $J_{12}$ and $J_{23}$ commute.

**Proof.** By step 1 their product is $(M^*\otimes1)M^*M(1\otimes M)$. This equals the positive square of $M(1\otimes M)$ by associativity. Take adjoints.

**⟨1⟩3.** Each $U_i$ is self-adjoint with square $\delta U_i$. For adjacent operators $U,V$ one has $UVU=U$.

**Proof.** Use (1) and $\eta^*\eta=1$ for the squares. Let $i$ be either $\eta\otimes1$ or $1\otimes\eta$. Then $Mi=1$ by the unit laws, so $i^*Ji=1$ and $Jii^*J=J$. Reinstate the factors of $\delta$.

**⟨1⟩QED.** Disjoint supports commute. Step 2 covers the only overlapping case with nonadjacent fine indices. Apply the algebraic proof of A101.2 steps 1–5 using step 3. No path basis is assumed here.

## 2. Three numbers for Haagerup

**Inputs.** Take the multiplicity-free real fusion gauge in [HJ10 §2](haagerup-overlap.md) for $\mathcal H_3$. Use $Y=\bigoplus_i(g_i\oplus r_i)$, $d=d_\rho=(3+\sqrt{13})/2$, $D=3(1+d)$, and the inclusion of $g_0=1$ for $\eta$. Write $w=(d-1)/3$. For output $c$ use all ordered pairs $(a,b)$ with $c\subset ab$, with the coisometric fusion vertices of that gauge. Define a column $m^c$ by
$$
 m^c_{ab}=
 \begin{cases}
 1 & a\text{ or }b\text{ invertible},\\
 \sqrt d & a,b\text{ noninvertible},\ c\text{ invertible},\\
 \sqrt w & a,b,c\text{ noninvertible}.
 \end{cases}                                                         \tag{2}
$$

**Output A102.2.** Taking the entries of $M$ to be (2) meets §1. In each output $c$ a single four-valent face has the following explicit blocks, written with $\lambda,\delta$ from §1 and $f$ of A101.2,
$$
\begin{aligned}
 P^c&=m^c(m^c)^t/D,\qquad X^c(v)=1+\delta f(v)P^c,\\
 W_s^c(t)&=X^c(t+s)\,
          \operatorname{diag}_{ab}
          (1+\delta f(t))^{\mathbf1_{a=1}+\mathbf1_{b=1}}\,X^c(t-s).
\end{aligned}                                                         \tag{3}
$$
The three invertible outputs have size six and the other three size fifteen. All entries in each block are strictly positive at $s=0$, $0<t<\lambda$. For the particular half cell of A101.1 its multiplication in A101.3 agrees with (2) after choices of summand phases.

**⟨1⟩1.** Formula (2) is unital and associative.

> **⟨2⟩1.** With an invertible among the three inputs, there is a single channel in either association for any allowed output and both products agree. With all inputs noninvertible and output invertible both sides have one coefficient $\sqrt{wd}$.
>
> **Proof.** Fusion with an invertible permutes each class of labels. The unique nontrivial factor with two noninvertible inputs, when present in the first case, is the same on both sides. In the second case the intermediate must be noninvertible and its subscript is forced. All these recouplings are one by HJ10. The unit follows directly.
>
> **⟨2⟩2.** For three inputs $r_i,r_j,r_k$ and output $r_l$ with $l\ne i-j+k$ the coefficient vector on either side is constant $w$ and the recoupling fixes it.
>
> **Proof.** Only the three noninvertible intermediate labels occur. Every row and column of the recoupling is a permutation of $y,z,w$ from HJ10, and $y+z+w=1$.
>
> **⟨2⟩QED.** When $l=i-j+k$, the vector on each side has one entry $\sqrt d$ and three entries $w$. The invertible row sends it to $(1+3w)/\sqrt d=\sqrt d$. Each remaining row gives $1+w(x+y+z)=1-w/d=w$, using $x+y+z=-1/d$ and $d^2=3d+1$. The same formulas hold for columns.

**⟨1⟩2.** The normalisations (1) hold.

**Proof.** In an invertible output there are three invertible pairs and three noninvertible pairs, with squared norm sum $3+3d$. In a noninvertible output there are six mixed pairs and nine noninvertible pairs, with squared norm sum $6+9w=D$. The partial trace on summand $a$ is $\sum_{b}\sum_{c\subset ab}d_c(m^c_{ab})^2/d_a$ where the sum runs over $b$ and allowed $c$. The trace is diagonal by multiplicity one of the summands in $Y$. For an invertible $a$ the sum is $D$. For a noninvertible $a$ the numerator is $3d+3(d+3dw)=dD$. The other partial trace has the same counts.

**⟨1⟩3.** The blocks satisfy (3), with the indicated sizes and signs.

**Proof.** Steps 1 and 2 allow §1. The odd fine cups detect the unit labels of the two sites. The even cup is $J/\delta=\delta P^c$ by (2). Apply the four factors of A101.2. All entries of $P^c$ are strictly positive and the middle diagonal is positive for the stated parameters.

**⟨1⟩4.** For the multiplication of A101.3 one can choose phases so every coefficient with an invertible input is one.

> **⟨2⟩1.** Choose the phase of $g_1$ so its third power is the unit, use its square for $g_2$, and define $r_i$ by left multiplication of $r_0$ by $g_i$.
>
> **Proof.** A101.3 step 2 gives unit modulus. All recouplings here are one by HJ10. Associativity gives all products with an invertible on the left in the claimed form.
>
> **⟨2⟩2.** Right multiplication by $g_1$ on $r_i$ has a constant phase $\chi$ with $\chi^3=1$.
>
> **Proof.** Commute with the left action using associativity. Apply the right action three times.
>
> **⟨2⟩QED.** Rephase the inclusions of $g_i$ and $r_i$ by $\zeta^i$ with $\zeta^3=1$. The left coefficients stay fixed. The right phase becomes $\zeta^2\chi$, so it can be set to one.

**⟨1⟩QED.** The translations of indices in A101.3 steps 3–4 now preserve the coefficients themselves. Write $a$ for the common coefficient with three noninvertible legs and $b$ for that of $r_i r_j\to g_{i-j}$. A common rephasing of all $r_i$ makes $a=\sqrt w$ by the modulus in A101.3. The invertible row of the last case in step 1 gives $b=b/d+3w/\sqrt d$, hence $b=\sqrt d$. This identifies the multiplications. Step 3 gives the desired vertex.

**Scope.** Entrywise positivity in the displayed basis applies to one two-site vertex. Changing the association of three or more sites involves signs. For nonnegative weights of the whole network one can use the fine paths of A101.4. The finite test (1) is sufficient and does not assert that every sum admits such a multiplication. The [matrix implementation](../scripts/sum_vertex.py) and [checks](../tests/test_sum_vertex.py) are diagnostics.
