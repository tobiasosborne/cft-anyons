# Why do different chiral extensions appear on the two rays of half-$E_8$?

*18 December 2026. R70, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** On the unit puncture of the ordinary uniform chain, which fields can move independently on one ray? Does the coupling of the remaining fields follow from the heat coefficient alone, once locality and the stress representations are known?

**Idea.** Integer spin leaves four possible labels in a chiral vacuum. The dimension of a coupled fusion subcategory forces the whole first Kac factor to occur. Its complement then leaves only one possible pair of indices. We do not assume the torus character list of the height model.

## 1. Possible indices

**Inputs.** Take the half-$E_8$ case of [R63.3](uniform-conformal.md), $h=29$, $c_h=144/145$, with [A88.2](all-cup-sectors.md), [R66](commuting-sectors.md), [R67](chiral-parts.md) and [R68](virasoro-branches.md) on any common extraction. In R68.1 the first label $r$ runs over $1,3,\ldots,27$ and $s$ over $1,\ldots,29$. Write $s$ alone for $(1,s)$ and put $J=29$. Use the connected Q-system of each chiral inclusion, with underlying object the restricted vacuum $Q$, from the local extension correspondence of [Bischoff, Kawahigashi and Longo, §§6.1–6.2, pp. 33–34](https://arxiv.org/pdf/1410.8848#page=33) as in R67.1. Use unital Frobenius normalisation. Set
$$
 \gamma=\pi/30,\quad [s]=\frac{\sin(s\gamma)}{\sin\gamma},\quad
 x=[3],\quad \phi=\frac{1+\sqrt5}{2},\quad y=[5]=\phi x,\quad
 q_E=2(1+x^2).
$$
Use [H3](half-e8-lifts.md) for $[11]=x^2=1+x+y$, $[15]=2y$ and the rational independence of $1,\phi,x,y$. Let $\mathcal D$ be the global dimension of the four-object category.

**Output R70.1.** Each $Q$ is supported on $1,11,19,29$. It contains the unit once and $J$ at most once. Its dimension $q$ is in
$$
      \{1,2\}\ \cup\ [1+x^2,\sqrt{D_S}],
      \qquad D_S=\frac{15}{\sin^2\gamma}
                 =(1+\phi^2)q_E^2=2q_E\mathcal D.                    \tag{1}
$$
In particular R68.2 applies to both rays.

**⟨1⟩1.** The dimension identities of (1) hold.

**Proof.** By H3, $\mathcal D=1+x^2+y^2+\phi^2=(1+\phi^2)(1+x^2)$. Also $q_E\sin\gamma=2(\sin\gamma+\sin11\gamma)=2\sqrt3\sin(\pi/5)$. Use $(1+\phi^2)\sin^2(\pi/5)=5/4$ and R68.1.

**⟨1⟩2.** A summand $(r,s)$ of $Q$ must have $r=1$ and $s=1,11,19,29$.

**Proof.** By R67.1 it pairs with the opposite vacuum in the unit puncture. Its weight is integral by [R36.2](stress-rotation.md). Reducing $(30r-29s)^2-1$ modulo 29 gives $r^2=1$ modulo 29. Only 1 is odd among the two possibilities in range. Now $120 h_{1,s}=30(s-1)^2-(s^2-1)$. Even $s$ give an odd numerator. For odd $s$, test $s^2=1$ modulo 120, giving exactly the list.

**⟨1⟩3.** In any connected Q-system an invertible object $J$ occurs at most once.

> **⟨2⟩1.** For multiplication $m$ and unit $e$, endomorphisms of the right module $Q$ are scalar. The same holds for $JQ$ with action $1_J\otimes m$.
>
> **Proof.** An endomorphism $T$ of the first module is $m(Te\otimes1)$ by right linearity. Connectedness gives $Te$ a scalar multiple of $e$. Tensoring on the left by $J$ is an equivalence with inverse tensoring by its dual.
>
> **⟨2⟩2.** Each $f:J\to Q$ gives a right module map $T=m(f\otimes1):JQ\to Q$ with adjoint also right linear.
>
> **Proof.** Use associativity for $T$. For $T^*=(f^*\otimes1)m^*$ use $m^*m=(1\otimes m)(m^*\otimes1)$.
>
> **⟨2⟩QED.** The assignment is injective by composing with $1_J\otimes e$. A nonzero $T$ has $TT^*$ and $T^*T$ positive nonzero scalars by substeps 1–2 and is invertible. Every other such map is a scalar multiple by substep 1.

**⟨1⟩QED.** The unit occurs once by connectedness. R68.1 gives $J^2=1$, and both other possible summands have dimension $x^2$. Apply steps 2–3 and R68.2, which gives $D_S/q^2\ge1$.

## 2. Two residual categories

**Inputs.** Take a ray as in §1 and write $\mathcal S_B$ for the centraliser of the lifted first factor in R68.2. Denote the chiral vacuum representation of the subnet by $\pi$.

**Output R70.2.** For $q=2$ the residual category has nine simples. Their restrictions, with one copy per entry, are
$$
       D_j=\{j+1,29-j\}\quad(j=0,2,4,6,8,10,12),\qquad
       D_{14^+}=D_{14^-}=\{15\}.                                      \tag{2}
$$
The dimensions are $[j+1]$ for the seven pairs and $[15]/2=y$ for the other two. For $q=q_E$ there are just two simples, of dimensions $1,\phi$. The vacuum restriction is $E_1=\{1,11,19,29\}$. Every restriction in this case has equal multiplicities at $s,30-s$.

**⟨1⟩1.** The current $J$ can be lifted by R66.1, and its lift is in $\mathcal S_B$.

**Proof.** It sends $s$ to $30-s$. For odd $s$ the difference $h_{1,30-s}-h_{1,s}$ is integral by the formula in §1 step 2. Since $h_{1,29}$ is integral too, balancing gives centralisation of all odd $s$. Apply R70.1 and R66.1. The lift centralises the lifted $\mathcal R$ by braidedness and R68.1.

**⟨1⟩2.** Suppose $q=2$. Then $Q=1+J$ and each odd $s$ lifts to $\mathcal S_B$ with restriction $s+(30-s)$.

**Proof.** Use §1. Apply the same balancing argument to $s$ against $J$. By R66.1 its lift on the subnet is $\pi s$ with decomposition $Qs$. It lies in the centraliser by the argument of step 1.

**⟨1⟩3.** The seven lifts of odd $s<15$ and the summands of the lift of 15 give exactly (2).

> **⟨2⟩1.** The seven are simple and mutually distinct. The lift of 15 shares none of them and has endomorphism space of dimension at most two.
>
> **Proof.** Apply R66.1 (1) to $Q=1+J$.
>
> **⟨2⟩2.** The sum of squared dimensions available after the seven lifts is $[15]^2/2$.
>
> **Proof.** The sum of $\sin^2(s\gamma)$ over the fifteen odd $s$ equals $15/2$ by summing the geometric series of $e^{2is\gamma}$. The seven lifts use half the resulting dimension sum after removing $[15]^2$. Subtract this from $D_S/4$ in R68.2.
>
> **⟨2⟩QED.** A simple lift of 15 would need $[15]^2$, so it splits. By substep 1 the two summands are distinct and occur once. Step 2 then forces each restriction to be one copy of 15. Their dimensions are $[15]/2$ by R68.2, exhausting substep 2.

**⟨1⟩4.** If $q=q_E$ the only dimensions in $\mathcal S_B$ are $1,\phi$, each once, and the lift of $J$ is the identity sector.

**Proof.** R68.2 gives global dimension $1+\phi^2$, strictly between three and four. An all-invertible category has integral dimension. A noninvertible simple contributes at least two by tensoring with its dual and retaining the unit and at least one further summand. Thus there are exactly two simples, with the stated dimensions. Step 1 and dimension preservation give the last assertion.

**⟨1⟩QED.** For $q=q_E$ choose a unitary local arrow implementing $\widehat J\simeq1$. For any residual endomorphism $\beta$ its image under $\beta$ gives $\beta\pi J\simeq\beta\widehat J\pi\simeq\beta\pi$. This proves the claimed symmetry using R68.2. For the vacuum, connectedness and §1 now give exactly one of each of the four labels by $q_E=2(1+x^2)$. Step 3 covers $q=2$.

## 3. The common first factor

**Inputs.** Keep §1 on both rays. Use the equivalence of $\mathcal F_+$ and $\mathcal F_-$ in R67.2. For the elementary field argument use [Gauss's theorem, Theorem 2.1, p. 2](https://math.stanford.edu/~conrad/121Page/handouts/cyclotomic.pdf#page=2) as in [A49.1](crossing-source.md).

**Output R70.3.** The two indices are $2,q_E$ in some order. Both $\mathcal F_\pm$ equal the lifted first factor $\mathcal R$, and the equivalence fixes its labels.

**⟨1⟩1.** Each $\mathcal F_\pm$ contains a simple with first label $r\ne1$.

**Proof.** All residual dimensions belong to $K=\mathbb Q(e^{2\pi i/60})$ by R68.2 and §1. By R67.2 and (1) each coupled subcategory has dimension
$$
                    D_R\,\frac{2q_E}{q_+q_-},\qquad
                    D_R=\frac{29}{4\sin^2(\pi/29)} .                   \tag{3}
$$
This number is outside $K$. Indeed in the cyclotomic field of order $60\cdot29$ choose the automorphism acting trivially on the roots of order 60 and squaring those of order 29, by coprimality and Gauss's theorem. It moves $D_R$ since $\sin^2(2\pi/29)\ne\sin^2(\pi/29)$. A list of residuals alone could not give (3).

**⟨1⟩2.** The subcategories have the form $\mathcal R\boxtimes\mathcal T_\pm$ with $\mathcal T_\pm\subseteq\mathcal S_{B_\pm}$ of common dimension $t=2q_E/(q_+q_-)$.

**Proof.** Tensor a simple from step 1 with its dual. Its square with the dual contains $(3,1)$ by the list rule of R68.1 since $3\le r\le27$. Label 3 generates every odd first label by the same rule. Thus the whole first factor occurs. Tensor any $(r,b)$ present with $(r^*,1)$ to obtain $(1,b)$ as a summand. Conversely the two factors present generate all such pairs. Divide (3) by $D_R$.

**⟨1⟩3.** At least one index is 1 or 2.

**Proof.** If both are at least $1+x^2$ then $t\le4/(1+x^2)<1$ since $x=1+2\cos(2\gamma)>2$. Use (1) and the unit of $\mathcal T_\pm$.

**⟨1⟩4.** Neither index is one.

> **⟨2⟩1.** An index-one ray has residual category $\mathcal S$. Its only possible subcategory dimensions are $1,2,D_S/2,D_S$.
>
> **Proof.** Index one gives the identical net. The only invertibles are $1,J$. The square of any other label contains 3 and thus generates every odd label. An even label then gives every even label by fusion with 3. Sum the squared dimensions as in §2 step 3.
>
> **⟨2⟩2.** If one index is one, $t$ must be two.
>
> **Proof.** $t\le 2q_E<D_S/2$ by (1). If $t=1$ the other index would be $2q_E>\sqrt{D_S}$ since $1+\phi^2<4$. Use §1 and substep 1.
>
> **⟨2⟩QED.** The other index must be $q_E$ by step 2. Its residual category has no nonunit invertible by §2 step 4, contrary to a subcategory of dimension two.

**⟨1⟩5.** With one index two, the other is $q_E$.

**Proof.** On the index-two side the smallest nonunit dimension in (2) is $x$, attained only at $j=2$ by strict increase of sine up to $\pi/2$ and $y>x$. If the other index is at least $1+x^2$, then $t\le2$, so the residual subcategory must be trivial and $t=1$. If both indices are two then $t=1+x^2$. This could only use the unit and $j=2$. But the latter is the lift of 3, whose tensor square contains the lift of 5 by R66.1 and the fusion rule. This is a third simple by §2 step 3. Step 4 and (1) exhaust the cases.

**⟨1⟩QED.** Steps 3–5 imply $t=1$. Apply step 2. The odd first labels have mutually distinct dimensions since $29-r$ has the opposite parity. An equivalence preserves them.

**Scope.** The proof fixes the indices, vacuum restrictions and matching. It uses no classification of chiral extensions beyond the stated chiral sector and Q-system inputs. Which ray carries the larger extension depends on the twist convention.
