# Can a trivalent string endpoint hide on the part untouched by the cups?

*18 December 2026. C3, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** How can we test a conserved string on a reducible site, where the bond has large multiplicity matrices? Can the test work without choosing any of the half-braiding matrices explicitly?

**Idea.** Use the two-site states annihilated by all three elementary cups. If the two placements of an endpoint agree after compression to these states, the endpoint has no matrix entries between occupied labels. This statement uses both the size of the site and the spectrum of a closed string.

## 1. Emitting to the left

**Inputs.** In a unitary fusion category $\mathcal C$ with its positive spherical trace take an object $X$ of dimension $x>0$ and a simple central object $z=(a,e)$ with unitary half-braiding $e_X:aX\to Xa$ in the convention of [A1 §1](annulus-lattice.md). For $t:X\to aX$ put
$$
      L(t)=t\otimes1_X,\qquad
      R(t)=(e_X^*\otimes1_X)(1_X\otimes t)
                            \quad\text{in }\operatorname{Hom}(X^2,aX^2).
$$
Use the unnormalised norm $\|t\|_2^2=\operatorname{Tr}(t^*t)$. On $V=\operatorname{Hom}(1,a)$ use the unit trace inner product and define
$$
     Bv=\operatorname{ptr}^R_X\big(e_X^*(1_X\otimes v)\big),\qquad
     b=\|B\|
$$
with $b=0$ for the zero space. Let $P$ be an orthogonal projection on $X^2$ with both partial traces at most $c1_X$. Write $K=1-P$.

**Output C3.1.** One has
$$
    \|(1_a\otimes K)(L(t)-R(t))K\|_2^2
                 \ \ge\ (x-b-8c)\|t\|_2^2.                            \tag{1}
$$
In particular if $x>b+8c$, agreement on this compression forces $t=0$.

**⟨1⟩1.** Define isometries $i,j:V\to\operatorname{Hom}(X,aX)$ by
$$
        i(v)=\frac{v\otimes1_X}{\sqrt x},\qquad
        j(v)=\frac{e_X^*(1_X\otimes v)}{\sqrt x}.
$$
Then $i^*j=B/x$ and
$$
    \langle L(t),R(t)\rangle=x\langle j^*t,i^*t\rangle .
$$

**Proof.** Taking the trace of the identity on the free $X$ gives $x$, and the crossing is unitary. The adjoint $i^*$ is right partial trace divided by $\sqrt x$. In $L(t)^* R(t)$ take the right partial trace first. This leaves $t^* e_X^*(1_X\otimes\operatorname{ptr}^R_X t)$ on $X$, giving both formulas.

**⟨1⟩2.** $\|L(t)-R(t)\|_2^2\ge(x-b)\|t\|_2^2$.

**Proof.** The row $(i,j)$ has squared norm at most $1+b/x$. Its Gram matrix has identity diagonal and off-diagonal blocks of norm at most $b/x$ by step 1. Apply the adjoint to $t$ to bound $\|i^*t\|^2+\|j^*t\|^2$. Twice the real part of the inner product in step 1 is at most $(x+b)\|t\|_2^2$. Both squared norms before subtraction equal $x\|t\|_2^2$.

**⟨1⟩3.** For $T=L(t)$ or $R(t)$ both $\|TP\|_2^2$ and $\|(1_a\otimes P)T\|_2^2$ are at most $c\|t\|_2^2$.

> **⟨2⟩1.** This holds for $L(t)$.
>
> **Proof.** In the first trace use cyclicity and $P^2=P$ to pair $P$ with $t^*t\otimes1_X$. In the second pair $1_a\otimes P$ with $tt^*\otimes1_X$. Trace out the last $X$ and use the assumed bound.
>
> **⟨2⟩QED.** For $R(t)$ the hexagon gives $e_{X^2}R(t)=1_X\otimes(e_X t)$. Naturality takes $1_a\otimes P$ to $P\otimes1_a$ through this unitary. Repeat substep 1 tracing out the first $X$.

**⟨1⟩QED.** Set $T=L(t)-R(t)$. The discarded maps $TP$ and $(1_a\otimes P)TK$ are orthogonal. Their squared norms are each at most $4c\|t\|_2^2$ by step 3 and the triangle inequality. Subtract these losses from step 2.

## 2. A second test when the endpoint removes a site label

**Inputs.** Use §1 with $X$ a sum of distinct simples, each of dimension at most $d$. For $v:X\to a$ define $L_v=v\otimes1_X$ and $R_v=e_X^*(1_X\otimes v)$, both from $X^2$ to $aX$.

**Output C3.2.** For all complex $s,t$,
$$
     \|(sL_v+tR_v)K\|_2^2
          \ \ge\ (x-d-2c)(|s|^2+|t|^2)\|v\|_2^2 .                    \tag{2}
$$

**⟨1⟩1.** $|\langle L_v,R_v\rangle|\le d\|v\|_2^2$.

**Proof.** Use the orthogonal simple summands $i,j$ of $X$ at the two inputs. In $R_v$ the second output object $X$ has label $i$ by naturality. In $L_v$ it has label $j$. Only $i=j$ contributes. Writing $v_i$ for the restriction of $v$, the absolute trace on $i^2$ is at most $d_i^2\|v_i\|^2$ by unitarity, with the operator norm on $v_i$. Sum using $\|v\|_2^2=\sum_i d_i\|v_i\|^2$.

**⟨1⟩2.** Before compression the lower bound holds with $x-d$.

**Proof.** Both squared norms are $x\|v\|_2^2$. Use step 1 and $2|st|\le |s|^2+|t|^2$.

**⟨1⟩QED.** Both $\|L_vP\|_2^2$ and $\|R_vP\|_2^2$ are bounded by $c\|v\|_2^2$ by tracing out the other input as in §1 step 3. Use Cauchy–Schwarz on the two coefficients and subtract the loss from step 2.

## 3. Constants for the full Haagerup site

**Inputs.** Take [A101 §§1–3](sum-vertex.md) with $Y=1\oplus X$ the sum of all six simples, vacancy inclusion $\eta$, $d=d_\rho=(3+\sqrt{13})/2$, $D=3(1+d)$, and multiplication $M:Y^2\to Y$. Take $m=M|_{X^2}$ and let $P$ project onto the range of $m^*$. Use [A102 §§1–2](vertex-entries.md) for the spherical partial traces of $M^*M$. Use the unit-seam multiplicities and representation of the fusion algebra in [A107 §1](height-twist.md), given by [L3 §2 item 5](tube-paths.md) and [L6 §2 items 2–5](tube-product.md).

**Output C3.3.** For every nonunit simple $z$ in the centre both (1) and (2) have strictly positive coefficients on the right, with
$$
       x=D-1,\qquad c=\frac{D}{D-2},\qquad b\le 2-3/d .
$$
Here $K$ on $X^2$ is the common kernel of the three fine cups on $Y^2$, viewed in the occupied summand.

**⟨1⟩1.** $mm^*=(D-2)1_Y+\eta\eta^*$.

**Proof.** Start from $MM^*=D1_Y$. The part coming from $1\otimes Y$ contributes $1_Y$ by the left unit. The part from $X\otimes1$ contributes $1_Y-\eta\eta^*$ by the right unit. The rest is $mm^*$.

**⟨1⟩2.** Both partial traces of $P$ are at most $c1_X$.

**Proof.** Step 1 gives $P=m^*(mm^*)^{-1}m\le m^*m/(D-2)$. In the partial trace of the compression of $M^*M$ to $X^2$, the removed summand on the traced leg gives a positive contribution to the full trace. The bound follows from A102 (1). The two internal cups are vacancy projections times $\sqrt D$ and the middle cup is $M^*M/\sqrt D$ by A101.3. This gives the kernel assertion.

**⟨1⟩3.** The bound on $b$ holds.

> **⟨2⟩1.** In the unit corner the operator $B$ of §1 is the action of $X=g+g^2+(1+g+g^2)\rho$ where $g=g_1$.
>
> **Proof.** Its partial trace is exactly the transform of the identity tube with side $X$ by L3 item 5 and L6 item 2. Use the fusion rules of [HJ10 §2](haagerup-overlap.md).
>
> **⟨2⟩2.** On the two scalar blocks the actions of $X$ are $2+3d$ and $2-3/d$. The first is on the unit. On the two-dimensional block the action is $-1$.
>
> **Proof.** On the unit block the crossing is trivial, giving the dimension. By A107.1 step 1, in both scalar blocks $g=1$ and $\rho^2=1+3\rho$. The two characters are distinct since the corner transform is onto, so the other value of $\rho$ is $-1/d$. On the two-dimensional block $1+g+g^2=0$.
>
> **⟨2⟩QED.** The remaining $V$ vanish by A107 §1. Since $d>3$, $2-3/d>1$. Apply substeps 1–2.

**⟨1⟩QED.** All labels of $X$ have dimension at most $d$. Since $D>12$, one has $x>11$, $c<6/5$, and since $3<d<7/2$ one has $b<8/7$. Thus $x>b+8c$ and $x>d+2c$. Apply §§1–2.

**Scope.** These are local estimates on maps into the tensor product with a central label. They assume no spectral equation, conservation law or scaling limit.
