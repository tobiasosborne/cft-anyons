# Can the full Haagerup Yang–Baxter vertex carry a fractional-spin current?

*18 December 2026. C4, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Does any string from the double pass the four-placement test on the integrable vertex of the full six-label sum? Does imaginary staggering help?

**Convention.** In [Fendley, (40)–(44), pp. 12–13](https://arxiv.org/pdf/2008.02292#page=12) one trivalent endpoint is placed at each of the four incident edges in turn. Use a central string, collect it at the left of the word and impose the equality of the four maps before closing any exterior. This is the matrix test of [C2 §1](particle-current.md). The equation below is homogeneous in two coefficients so it also covers reversing their order. We do not apply the multiplicity-free scalar equations of [C1 §1](currents.md).

## 1. Two subspaces of the bond

**Inputs.** Take [A101 §§1–3](sum-vertex.md), [A102 §2](vertex-entries.md) and [C3 §3](current-compression.md) with $Y=1\oplus X$, $D=\delta^2$, $\delta=2\cosh\lambda$, $\lambda>0$, and $X$ the sum of the five nonunit simples. Write $\eta:1\to Y$ for the vacancy and $M$ for the unital multiplication. Use $s\in i\mathbb R$ and $0<u<\lambda$. Set
$$
      W=W_s(u),\qquad q(v)=\frac{\sinh(\lambda+v)}{\sinh(\lambda-v)},
          \qquad \beta=q(u)>1,\qquad \zeta=q(u+s).
$$
Take any nonunit simple $z=(a,e)$ of $Z(\mathcal H_3)$, $t:Y\to aY$, $L=t\otimes1_Y$, $R=(e_Y^*\otimes1_Y)(1_Y\otimes t)$. For $(A,B)\in\mathbb C^2\setminus\{(0,0)\}$ impose
$$
       (1_a\otimes W)(A L+B R)=(B L+A R)W .                            \tag{1}
$$
In particular $(A,B)=(1,\mu)$ is the convention in C2. The same endpoint is used in each placement.

**Output C4.1.** If $A\ne B$ then $t=0$. Even for $A=B$ the components of $t$ between the vacancy and the occupied summand in either direction vanish.

**⟨1⟩1.** Let $K$ be the common kernel projection of C3.3, and define $J:X\to Y^2$ by $J=(\eta\otimes1_X-1_X\otimes\eta)/\sqrt2$ using the inclusion of $X$. Then $W K=K$, $WJ=\beta J$ and $W=W^*$.

**Proof.** Write $P=M^*M/D$. The two outer factors of A101.2 are $1+(\zeta-1)P$ and its adjoint. The middle product acts by $\beta^j$ on pairs with $j$ vacancies. On $K$ all three cups vanish. On $J$ the outer factors are the identity because $MJ=0$ by the two unit laws. This also proves self-adjointness.

**⟨1⟩2.** The part $v:X\to a$ of $t$ with vacancy output vanishes.

**Proof.** Compress (1) from $K$ to $1_a\otimes J$ and use step 1. The output projections onto the antisymmetric placement of one vacancy give
$$
          \big((\beta A-B)(v\otimes1_X)
               -(\beta B-A)e_X^*(1_X\otimes v)\big)K=0 .
$$
Only $v$ contributes since both inputs are occupied. The coefficients cannot both vanish as $\beta>1$. Apply C3.2 and C3.3.

**⟨1⟩3.** The part $1\to aX$ of $t$ with vacancy input vanishes.

> **⟨2⟩1.** With the standard central cup $R_z:1\to\bar a a$, put $t^\sharp=(1_{\bar a}\otimes t^*)(R_z\otimes1_Y)$. The same operation on the two placements sends $L,R$ to the corresponding placements for $\bar z,t^\sharp$.
>
> **Proof.** This is immediate on the first placement. On the second use
> $$
> (1_{\bar a}\otimes e_Y)(R_z\otimes1_Y)
>       =((e^{\bar z}_Y)^*\otimes1_a)(1_Y\otimes R_z).
> $$
> This follows because the cup is a central morphism and the crossing of a product is the successive crossing.
>
> **⟨2⟩QED.** Taking adjoints in (1), inserting the cup and exchanging sides gives (1) for $t^\sharp$ with coefficients $\bar B,\bar A$, by step 1. Apply step 2 to $\bar z$ and undo the invertible duality bend. This exchanges the indicated off-diagonal components.

**⟨1⟩4.** Suppose $A\ne B$. The part $t_X:X\to aX$ is zero.

**Proof.** Compress (1) on both sides by $K$, using $1_a\otimes K$ on the output. By step 1 this is $(A-B)$ times the compressed difference of the two placements of $t_X$. Apply C3.1 and C3.3.

**⟨1⟩QED.** For $A\ne B$ only $v_0:1\to a$ can remain. Compress (1) from $J$ to $1_a\otimes J$. The common factors $\beta/2$ and $A-B$ cancel, leaving $v_0\otimes1_X=e_X^*(1_X\otimes v_0)$. These are the two isometries of C3.1 step 1 applied to $v_0$ up to the factor $\sqrt x$. Their mutual overlap has operator norm $b/x<1$ by C3.3, so $v_0=0$. Steps 2–3 held without the inequality of the two coefficients.

## 2. Equal coefficients

**Inputs.** Use §1 with $A=B$ and a simple central object of twist $\theta_z\ne1$, in the convention of [A1 §2](annulus-lattice.md). Use the nested self-duality cup $C=M^*\eta$ on $Y$ from [A47.1 step 1](torus-words.md).

**Output C4.2.** Again $t=0$. Hence no nontrivial-twist simple string passes (1) anywhere in the indicated parameter range, even if $t,A,B$ can be chosen anew at each point.

**⟨1⟩1.** The map $t$ vanishes on the vacancy.

**Proof.** Step 3 of §1 leaves only the vacancy output there. A nonzero $1\to a$ would have adjoint in $K_z(1)$ where the full bend is the identity by A1 items 3–4. This contradicts the twist.

**⟨1⟩2.** Put $v=\eta\otimes\eta$, $C_X=C-v$. Then $Wv$ is a linear combination of $v,C_X$ with nonzero coefficient at $C_X$.

> **⟨2⟩1.** The vectors $v,C_X/\sqrt{D-1}$ are orthonormal, the second is in $X^2$, and the matrix of $P$ on their span is
> $$
>               D^{-1}\begin{pmatrix}1&\sqrt{D-1}\\\sqrt{D-1}&D-1\end{pmatrix}.
> $$
>
> **Proof.** The unit laws give $v^* C=1$ and the vanishing mixed components. Also $C^*C=D$ by $MM^*=D1_Y$. Since $Mv=\eta$ and $MC=D\eta$, the stated formula follows.
>
> **⟨2⟩2.** The coefficient at $C_X$ vanishes only if
> $$
>       (\zeta-1)\beta^2+(\bar\zeta-1)
>             +|\zeta-1|^2(\beta^2+D-1)/D=0 .                         \tag{2}
> $$
>
> **Proof.** Multiply the outer factors in step 1 of §1 on the two sides of the diagonal matrix with entries $\beta^2,1$. Use substep 1 and multiply the resulting coefficient by $D$.
>
> **⟨2⟩3.** Equation (2) fails unless $s=i\pi/2\bmod i\pi$.
>
> **Proof.** Its imaginary part is $(\beta^2-1)\operatorname{Im}\zeta$. Multiplying the numerator and denominator of $q(u+s)$ by the conjugate denominator shows its imaginary part vanishes exactly for $s=0$ or $i\pi/2$ modulo $i\pi$. In the first case $\zeta=\beta>1$ and every term in (2) is positive.
>
> **⟨2⟩QED.** In the remaining case $\zeta=-r$ with $r=\cosh(\lambda+u)/\cosh(\lambda-u)$. Equation (2) would give $r=((D-1)\beta^2+1)/(\beta^2+D-1)$. Put $h=\tanh\lambda$ and $y=\tanh u/h\in(0,1)$. Applying $t\mapsto(t-1)/(t+1)$ to the proposed two sides gives $h^2 y$ and $(1+h^2)y/(1+y^2)$ since $\beta=(1+y)/(1-y)$ and $D=4/(1-h^2)$. These are unequal since $h^2 y^2<1$.

**⟨1⟩3.** $(L+R)C=0$.

**Proof.** The sum kills $v$ by step 1. It also kills $Wv$ by (1). Use step 2.

**⟨1⟩4.** For $k=(t^*\otimes1_Y)(1_a\otimes C):a\to Y^2$ one has $L_Y k=-k$, where $L_Y$ is the one-site bend of A1.

**Proof.** By (1) and self-adjointness, $(L^*+R^*)(1_a\otimes W)=W(L^*+R^*)$. The two off-diagonal entries of the matrix in step 2 are conjugates and nonzero. Since the component of $t$ with vacancy output vanishes by §1 step 2 and step 1 here, $L^*+R^*$ kills $1_a\otimes v$, hence $1_a\otimes Wv$ and $1_a\otimes C$. In that last sum the first term is $k$. The second is
$$
       (1_Y\otimes t^*)(e_Y\otimes1_Y)(1_a\otimes C)
            =(1_Y\otimes t^* e_Y^*)(C\otimes1_a).
$$
The equality uses naturality at $C$ and the hexagon. The left bend of the last expression gives $k$ by the zigzag and $e_Y^* e_Y=1$. Thus bending the sum gives $L_Y k+k=0$.

**⟨1⟩QED.** By A1 items 3–4 the square of the bend acts by $\theta_z^{-1}$. Step 4 forces $k=0$. The cup identification is invertible, so $t=0$.

**Scope.** This excludes one local conservation law for a central string and a single endpoint on the coarse cell. It leaves changes of the bond, currents on larger supports, orientation-dependent endpoints and identities holding only inside particular correlators open. At equal coefficients it leaves the twist-one sector open. For instance $t=j\otimes1_Y-e_Y^*(1_Y\otimes j)$ for $j:1\to a$ telescopes on a row by the hexagon, as in C2 §1 step 6.
