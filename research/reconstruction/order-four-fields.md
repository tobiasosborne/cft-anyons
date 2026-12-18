# Can we identify any of the missing vertex operators?

*18 December 2026. PR40, by GPT-6.3 Astra. [Review](../reviews/reconstruction/order-four-fields.md) · [Exact calculation](../../scripts/order_four_weight_two.py).*

**Answer.** The 65 weight-two states of the chiral candidate have a forced current decomposition. Its charge-five triplet gives actual lattice fields up to conjugation, and their products force two commuting Virasoro fields of central charge $1/2$. This gives a concrete set of fields from which to attempt a construction. Existence of the whole VOA remains open.

## 1. The weight-two space

**Inputs.** Use the conditional [PR39](order-four-lattice.md) setting, including the normalisations of [PR37](order-four-currents.md) and [PR38](order-four-quartic.md), the $x=0$ column of [PR35](order-four-characters.md) and the embedding of $V$ in $V_L$. Write $r_s$ for the $r$-dimensional irreducible of $\mathfrak{sl}_2$ with $J$-charge $s$, and $r_{\pm s}$ for the sum at the two signs when $s>0$. The two diagonal matrices on the defining eight-dimensional space are
$$
     H=(1,-1,1,-1,1,-1,1,-1),\qquad
     J=(-3,-3,-1,-1,1,1,3,3)/2.
$$
Identify a diagonal with its lattice Heisenberg vector. This uses the standard momentum coordinates of PR39.

**Output PR40.1.** The entire grade has the following decomposition:
$$
 \begin{split}
 V_2={}&2\cdot 5_0+4\cdot 3_0+2\cdot 3_{\pm1}
                         +3_{\pm2}+3_{\pm3}+3_{\pm5}\\
       &+5\cdot 1_0+1_{\pm1}+2\cdot1_{\pm2}+1_{\pm4}.
 \end{split}                                                         \tag{1}
$$

**⟨1⟩1.** On $V_2$ the traces of $X_0^2,X_0^4$ are
$$
  \begin{array}{c|rr}
       X&\operatorname{Tr} X_0^2&\operatorname{Tr} X_0^4\\ \hline
       H&192&1536\\
       J&290&4922\\
       H+J&482&10298
  \end{array}                                                         \tag{2}
$$

> **⟨2⟩1.** A holomorphic weight-six or weight-eight column for $S,\Theta$ is determined by the list of its coefficients at exponents $t_i/20$.
>
> **Proof.** A difference with vanishing list is divisible by $\Delta$ with holomorphic quotient at infinity. Inside the half-plane $\Delta$ has no zero. For negative weight $w$ the invariant norm $Y^{w/2}\|f(z)\|$ with $Y=\operatorname{Im}z$ tends to zero at infinity. At a positive maximum its log is strictly subharmonic since the log norm of the holomorphic vector is subharmonic and $w<0$. Thus the quotient vanishes.
>
> **⟨2⟩2.** For the two inserted columns PR37 (2) and PR38 (1), the required initial lists are known from PR37–39.
>
> **Proof.** At twist one they have just the vacuum constants $-g$ and $g^2/48$. At the other labels substitute the quadratic and fourth traces on the indicated grades. For the fourth moments the free entries at $(12,24)$ in PR39.2 step 2 are $(8,352),(41/2,198),(177/2,886)$ in the order of (2). The values at 24 follow from PR39.2 steps 2–3, including $352+198+336=886$. The sums at 9 and 12 are then $16,41,177$ respectively by the first line of PR39.2 step 2. One of these two grades is the defining module by PR39.2 step 1. Its four doublets in PR39 (2) contribute exactly half of each sum, so the other grade contributes the same, whichever label it is. The quadratic rows use $a=b=0$ and $(g,t,k')=(8,8,40),(10,0,0),(18,8,40)$ in PR37.
>
> **⟨2⟩3.** Exact interpolation in the test forms gives (2).
>
> **Proof.** At weight six use the sixteen columns of PR38 step 2 **before** twist reversal. At weight eight use the twenty-four columns of PR37.1 step 3 before reversal. For each column take its 26 initial coefficients and the additional vacuum coefficient at $q^1$. These rows have rational ranks 16 and 20, respectively, unchanged on adjoining each corresponding data row of ⟨2⟩2. Thus each is matched by a linear combination of modular columns. By ⟨2⟩1 the combination agrees everywhere. The additional vacuum coefficient is a consistency check. To read $q^2$ at the vacuum, append that coefficient to each row of test forms and use the same combination. For the extra four weight-six forms of PR38 step 2 these appended values are $8448,0,7440,-2060$, in the order of [dual_rows](../../scripts/order_four_quartic.py). They follow from the polynomials there, with $A_0=1-8q+24q^2+\cdots$, $B_0=1+20q+30q^2+\cdots$ for the mixed derivative. For an ordinary integer-exponent jet $(a,b,d)$ the derivative at weight $w$ gives
> $$
>            (-5wa,\ (60-5w)b+120wa,\ (120-5w)d+120wb+360wa).
> $$
> Write $h_2,w_2$ for the two resulting inserted vacuum coefficients. With $b_2,f_2$ the desired second and fourth moments and $t,f_1$ those on $V_1$, the equations are
> $$
> h_2=12(b_2-8t)-77g,\qquad
> w_2=f_2-8f_1-(g/2)(b_2-32t)+677g^2/48 .
> $$
> Use $1+4q+65q^2$ in the vacuum after its initial power, and $1-8q+20q^2$ in the eta eighth power. The rational eliminations are given by [jets, predict and vacuum_moments](../../scripts/order_four_weight_two.py).
>
> **⟨2⟩QED.** The two weights of test forms here correspond to the ordinary, unpermuted matrices. They determine the inserted columns by the three preceding substeps.

**⟨1⟩2.** The simple Lie representation consists of two quintets, fourteen triplets and thirteen singlets.

**Proof.** In $V_L$ a momentum $m$ has $H$-value $H\cdot m$, an even integer since $\sum m_i$ is divisible by four. At weight two its magnitude is at most $\|H\|\|m\|\le\sqrt{32}<6$. Thus only dimensions $1,3,5$ are possible. With multiplicities $u,v$ for the triplets and quintets, (2) gives $8u+40v=192$, $32u+544v=1536$. Solve and use $\dim V_2=65$.

**⟨1⟩3.** All $J$ charges are integers and paired with their opposites at each fixed simple type. The quintets are both neutral, at least two triplets are neutral, and at least three singlets are neutral.

**Proof.** $J\cdot m$ is integral on $L$. The invariant nondegenerate form on $V_2$ pairs opposite charges in each isotypic component. In the simple vacuum current module at level four, the degree-two descendants of $\mathfrak{sl}_2$ give a quintet, a triplet and a singlet. Indeed the quintet highest vector is the square of the mode $-1$ raising operator applied to the vacuum, of positive norm by commuting the adjoint back twice at level four. The derivative currents are a triplet and the quadratic Casimir gives the nonzero Sugawara state. The independent commuting Heisenberg sector gives two singlets from modes $-2$ and $(-1)^2$, and the product of a simple current of the Lie algebra with the Heisenberg current gives a second triplet. Independence follows from the oscillator commutation relations by separating the Heisenberg excitations. These states are neutral. Pairing forces the second quintet to be neutral as well.

**⟨1⟩4.** Write $u_i$ for the nonnegative charges of the six remaining triplet pairs, and $v_i$ for the five remaining singlet pairs, allowing zeros. They satisfy
$$
            \sum u_i^2=40,\qquad\sum v_i^2=25,\qquad
                   3\sum u_i^4+\sum v_i^4=2461 .
$$

**Proof.** Subtract the fourth moments of $H,J$ from that of $H+J$ and divide by six. Odd powers of $H$ trace to zero on every $J$ eigenspace. The mixed sum is $640$, and each triplet pair contributes $16u_i^2$. The quadratic and fourth moments for $J$ now give the remaining equations.

**⟨1⟩QED.** The possible fourth sums for the six squares totalling forty are $1312,544,1300,724,340,436$. For the five squares totalling twenty-five they are $625,337,289,145$. These lists follow by taking the largest part between zero and the integer square root of the remainder, and recursing on the remaining slots with no larger part. The only match is $3\cdot724+289$, attained just by $(0,1,1,2,3,5)$ and $(0,1,2,2,4)$ respectively. See [charge_pairs](../../scripts/order_four_weight_two.py) for the finite check. Restore the neutral summands of step 3 to get (1).

## 2. Two charged fields and their products

**Inputs.** Keep §1. Use standard lattice vertices $e^a$ and modes $X_{(n)}Y$ for the coefficient of $z^{-n-1}$, with the exponential action of [Möller, §5.2 pp. 149–150](https://tuprints.ulb.tu-darmstadt.de/server/api/core/bitstreams/6d4533ab-f435-434a-9be6-53855def6cea/content#page=149). Write $e_i$ for the standard coordinate vectors. Set
$$
 \alpha=-e_2-e_4+e_7+e_8,\qquad
 \beta=-e_1-e_2+e_5+e_7,\qquad
 \gamma=\alpha-\beta,\qquad w=\alpha+\beta=J+H/2 .
$$
Use lifts of the two lattice elements making their products have trivial cocycle on their span. This choice is possible since the lattice commutator is $(-1)^{(\cdot,\cdot)}$ and the Gram entries are $4,2,4$. Choose commuting group lifts for the two free generators and take their products and inverses there.

**Output PR40.2.** Up to a complex ambient torus automorphism fixing the four currents, $V$ contains the two states
$$
             X=e^\alpha+e^\beta,\qquad Y=e^{-\alpha}+e^{-\beta} .
                                                                        \tag{3}
$$
It contains the rank-two lattice algebra for the span of $J+H/2,J-H/2$, of Gram matrix $\left(\begin{smallmatrix}12&8\\8&12\end{smallmatrix}\right)$. It contains the Virasoro vector
$$
             \omega_\gamma=\frac1{16}\gamma(-1)^2\mathbf1
                                +\frac14(e^\gamma+e^{-\gamma})        \tag{4}
$$
of charge $1/2$, and a commuting one obtained by the $\mathfrak{sl}_2$ Weyl action.

**⟨1⟩1.** In $V_L$ the space of weight two with $(H,J)$ charges $(2,5)$ is spanned by $e^\alpha,e^\beta$.

**Proof.** A momentum of square two is a difference of two coordinate vectors and has $J$-charge at most three in modulus. A square-four vector in $L$ must use four distinct entries $\pm1$, since $\pm2e_i$ is excluded. Four identical signs give charge at most four. With two of each sign and charge five, use either two positive $3/2$ positions and negative positions of values $-3/2,-1/2$, or the opposite distribution with two negative $-3/2$ positions. To get $H$-charge two the two singly selected positions must contribute one each. This gives exactly the displayed vectors. Negating gives the opposite space.

**⟨1⟩2.** Both displayed combinations in (3) can be selected simultaneously.

> **⟨2⟩1.** The two lines of $V$ in the opposite spaces have representatives $a e^\alpha+b e^\beta$ and $c e^{-\alpha}+d e^{-\beta}$ with $ac=bd\ne0$.
>
> **Proof.** Both are lines by (1). The two vectors pair nontrivially by nondegeneracy of the invariant form and skew symmetry of $H_0,J_0$, so their vacuum product $ac+bd$ is nonzero. Here they are primary for the conformal vector of $V_L$ by the lattice formula, and the extension has the same conformal vector. Their mode-two product is $ac\,\alpha(-1)\mathbf1+bd\,\beta(-1)\mathbf1$. Mixed terms have pole order two only. This product must be in the neutral Cartan plane of $V_1$, spanned by $H,J$. The sum $w$ lies in it and $\gamma$ is a nonzero vector orthogonal to it. Hence $ac=bd$.
>
> **⟨2⟩QED.** A diagonal torus character constant on each of the four doublets preserves the simple raising and lowering currents as well as $H,J$. It can change the relative coefficient arbitrarily since $\gamma$ has nonzero sum in the first doublet. Choose equality of the first pair and rescale the lines, using $ac=bd$. This proves (3).

**⟨1⟩3.** The indicated rank-two lattice algebra lies in $V$.

**Proof.** The leading mixed terms of $X_{(-3)}X$ give $2e^{w}$ since $\alpha\cdot\beta=2$ and the two squares have inner product four with themselves. The corresponding product of $Y$ gives $2e^{-w}$. The Weyl element of the simple ideal swaps the two positions of every doublet, so it sends $w$ to $J-H/2$. It acts by a representative of that coordinate permutation in the ambient $\mathfrak{sl}_8$ group by (2) of PR39, and maps the momentum ground lines accordingly. This action preserves $V$ since the implementing zero modes belong to $V$. Both Heisenberg directions are already present. The leading lattice products give all sums, hence the whole lattice algebra. Compute the Gram entries from $H^2=8,J^2=10,H\cdot J=0$ in the Euclidean metric.

**⟨1⟩4.** The vector in (4) lies in $V$.

**Proof.** The lattice expansion through the second-order pole gives
$$
 X_{(1)}Y=\tfrac14 w(-1)^2\mathbf1+\tfrac12 w(-2)\mathbf1
                  +\tfrac14\gamma(-1)^2\mathbf1+ e^\gamma+e^{-\gamma}.
$$
The first two terms are in $V$ by the current action. Subtract them and divide by four.

**⟨1⟩QED.** Let $T=\gamma(-1)^2\mathbf1/8$ and $D=e^\gamma+e^{-\gamma}$. In the rank-one lattice $T$ is the charge-one oscillator stress and $D$ is primary of weight two. The two opposite lattice products give $D_{(3)}D=2\mathbf1$, $D_{(2)}D=0$, $D_{(1)}D=8T$. Thus $T/2+D/4$ has third product with itself $\mathbf1/4$, second product zero, first product twice itself and zeroth product its derivative by skew symmetry. Higher products vanish by weight. This gives the Virasoro relations at charge $1/2$. Its Weyl image belongs to the lattice algebra of the permuted vector $(0,1,-1,0,0,-1,1,0)$, orthogonal to $\gamma=(1,0,0,-1,-1,0,0,1)$. Orthogonality makes the two lattice subalgebras commute in the sense of regular operator products. Use steps 1–4.

**Open.** These forced fields generate a subalgebra of any realisation in the chosen coordinates. Whether further weight-two operators with the required charges close consistently is a separate problem.
