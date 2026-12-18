# Must a nonintegral charge be present on the vacuum component?

*18 December 2026. A78, by GPT-6.3 Astra. [Review record](reviews/present-dimensions.md).*

**Question.** Could the count in [A73](turned-components.md) be satisfied entirely by ordinary integer-dimensional charges when the input is nonintegral?

**Idea.** A charge that goes all the way around every present charge without leaving an effect gives a multiple of the turned unit trace. Its dimension must therefore be an integer. The dimension of this centralising category controls how much of the original dimension field can be lost.

## 1. The change of trace coordinates and double crossings

**Inputs.** In [A52 §1](turned-ring.md) take rightward spatial time for the turned trace. Use [A1](annulus-lattice.md) with its unitary spherical conventions and the averaging identity (E) of [L6 §1](tube-product.md) from [L3 §3](tube-paths.md). Let $\mathcal Z=Z(\mathcal C)$, $\mathcal D=\sum_{i\in\mathrm{Irr}\,\mathcal C}d_i^2$, and write $c_{y,w}$ for the braiding in $\mathcal Z$. Identify the underlying morphisms with their images under the forgetful functor in computations. For $w$ simple in $\mathcal Z$ and $y$ any object of $\mathcal Z$ define
$$
     \chi_w(y)1_w=\mathrm{ptr}^L_y(c_{y,w}^*c_{w,y}^*).
$$
The partial trace is a central endomorphism by the central cups. For a full fusion subcategory $\mathcal E$ of $\mathcal Z$, let $\mathcal E'$ consist of objects $w$ with $c_{w,y}c_{y,w}=1_{yw}$ for every $y\in\mathcal E$. Put $\dim\mathcal E=\sum_{y\in\mathrm{Irr}\,\mathcal E}d_y^2$, and likewise for $\mathcal E'$.

**Output A78.1.** With the rightward turn and disk convention below,
$$
            C_{wy}=\mathcal D^{-1}d_w\chi_w(y),\qquad
            (\dim\mathcal E)(\dim\mathcal E')=\mathcal D^2 .          \tag{1}
$$
In particular for $w\in\mathcal E'$ and $y\in\mathcal E$ simple, $C_{wy}=d_w C_{1y}$.

**⟨1⟩1.** Fix $y$ simple and put $X=Fy$. The formal sum of closed tubes with seam $X$, simple side $a$ and coupon $t_a=e^y_a:Xa\to aX$ weighted by $d_a/\mathcal D$ has original trace vector the unit coordinate at $y$.

**Proof.** By A52.1 step 2 the trace is computed on $\mathrm{Hom}(X,Fz)$ by the action of L6. The sum sends $\psi$ to
$$
 \mathcal D^{-1}\sum_a d_a\,\mathrm{ptr}_a
       ((e_a^z)^*(1_a\otimes\psi)e_a^y)
             =\delta_{zy}\,\mathrm{Tr}(\psi)1_X/d_y
$$
by (E), where the trace on the right is used only for $z=y$. That rank-one map for $z=y$ has ordinary trace $\mathrm{Tr}(1_X)/d_y=1$.

**⟨1⟩2.** Its turned trace is $d_w\chi_w(y)/\mathcal D$ at $w$.

> **⟨2⟩1.** With the side entering the disk from the right and leaving at the left, rightward time gives new seam $\bar a$, side $X$ and coupon
> $$
>       t'_a=(R_a^*\otimes1_{X\bar a})(1_{\bar a}\otimes e^y_a
>                    \otimes1_{\bar a})(1_{\bar a X}\otimes\bar R_a)
>            =(e^y_{\bar a})^*:\bar a X\longrightarrow X\bar a .
> $$
>
> **Proof.** The original side runs against the new time, so reversing its two legs uses the cup on the right and cap on the left displayed above. The old upward seam now enters on the new right. This is the side-bending convention of A52.1 step 2 in the new coordinates. For the equality, naturality at $\bar R_a$ and multiplicativity give $(e^y_a\otimes1_{\bar a})(1_X\otimes\bar R_a)=(1_a\otimes(e^y_{\bar a})^*)(\bar R_a\otimes1_X)$. Contract with $R_a^*$ and use the zigzag.
>
> **⟨2⟩2.** The action on $k:Fw\to\bar a$ is $\chi_w(y) k$.
>
> **Proof.** A52.1 step 2 gives the action $\mathrm{ptr}^L_X(t'_a(k\otimes1_X)(e_X^w)^*)$. Move $k$ out by naturality of the inverse crossing. The two remaining inverse crossings give the defining trace.
>
> **⟨2⟩QED.** The weighted sum of the ordinary dimensions of these spaces is $\mathcal D^{-1}\sum_a d_a\dim\mathrm{Hom}(Fw,\bar a)=d_w/\mathcal D$. Apply ⟨2⟩2. Step 1 now gives the first identity in (1).

**⟨1⟩3.** $\chi_w$ is a unital fusion ring character and $|\chi_w(y)|\le d_y$, with $\chi_w(y)=d_y$ exactly for trivial double crossing.

**Proof.** Partial trace is additive over direct sums and the tensor unit gives one. For a product $yb$ the inverse double crossing expands as
$$
 (1_y\otimes c_{b,w}^*)\big((c_{y,w}^*c_{w,y}^*)\otimes1_b\big)
                         (1_y\otimes c_{w,b}^*).
$$
Trace first over $y$ and then $b$ to obtain multiplicativity. The full trace is bounded in absolute value by $d_y d_w$ by unitarity. Equality to the positive value $d_y d_w$ makes the squared trace norm of the difference from the identity zero, using $\mathrm{Tr}((1-U)^*(1-U))=2\mathrm{Tr}(1)-2\operatorname{Re}\mathrm{Tr}U$ for this unitary $U$. Use faithfulness.

**⟨1⟩4.** For $r=\sum_{y\in\mathrm{Irr}\,\mathcal E}d_y[y]$ one has $\chi_w(r)=\dim\mathcal E$ on $\mathcal E'$ and zero on the other simples.

**Proof.** In the real fusion algebra, $[b]r=d_b r$ for simple $b\in\mathcal E$ by rigidity, since the coefficient of $[y]$ is $\sum_t d_t\dim\mathrm{Hom}(\bar b y,t)=d_b d_y$. Thus $r^2=(\dim\mathcal E)r$. By step 3 the character has just the two possible values. The upper value requires $\operatorname{Re}\chi_w(y)=d_y$ for every summand, equivalent to centralising them all. The centralising property passes to sums and summands by naturality, to products by the hexagons and to duals by bending the inverse crossing with the cups, as in step 2. Thus testing these simples suffices.

**⟨1⟩QED.** Cyclicity of the full trace in step 2 makes $C$ symmetric. By [A52.1 (1)](turned-ring.md), $C\mathbf d=\mathcal D e_1$, with $\mathbf d=(d_w)_w$. Treat $r$ as a coefficient vector. Compute $\mathbf d^{\mathsf T}Cr=\mathcal D$ by symmetry and $r_1=1$. By steps 2 and 4 this is also $(\dim\mathcal E)(\dim\mathcal E')/\mathcal D$. The row relation follows from step 3.

## 2. The field seen by the vacuum

**Inputs.** Use [A71.1](charged-fusion.md) and A73 on the same extraction with their uniform cup and buffered crossing hypotheses, $\mathcal D>1$ and the resolution $Y=u\bar u$ of [G5](alternating.md), $1<d=d_u\le2$. Let $\mathcal E$ be the full fusion subcategory of present labels. Put $K=\mathbb Q(d_i:i\in\mathrm{Irr}\,\mathcal C)$ and $K_{\rm vac}=\mathbb Q(d_y:y\in\mathrm{Irr}\,\mathcal E)$.

**Output A78.2.** Every simple of $\mathcal E'$ has integer dimension and
$$
           K_{\rm vac}=K=\mathbb Q(\mathcal D^2)=\mathbb Q(d_Y).         \tag{2}
$$
In particular a nonintegral input admits a nonintegral simple charge created from the vacuum in every open arc. If the only integral fusion subcategory of $\mathcal Z$ is the trivial one, every simple charge is present.

**⟨1⟩1.** For $w$ simple in $\mathcal E'$, $d_w$ is an integer.

**Proof.** Use A73.1 with the vacuum projection and any fixed positive rational $y$ there. The vector $h_y(u)$ is supported on the present list by A73.2 step 1. Section 1 gives $(Ch_y)_w=d_w(Ch_y)_1$. The turned unit coordinate is positive at $u=1$ by [A60.1](cup-pressure.md) and the original vacuum. Compare the leading exponent and coefficient on the two sides by the uniqueness of A73.1 step 3. Both coefficients are positive integers by A73.1, so $d_w$ is rational and hence integral by the fusion matrix argument of [A51.1 step 2](face-dimensions.md) applied in $\mathcal Z$.

**⟨1⟩2.** $\mathbb Q(\mathcal D^2)\subseteq K_{\rm vac}\subseteq K$.

**Proof.** By step 1, $\dim\mathcal E'$ is an integer. Apply (1). For the second inclusion decompose each underlying $Fy$ into simples of $\mathcal C$.

**⟨1⟩3.** Every embedding $\sigma:K\to\mathbb C$ fixing $\mathcal D^2$ fixes $d_Y$.

> **⟨2⟩1.** $\sigma(\mathcal D)=\mathcal D$ and $\sum_b d_b^2=\mathcal D$ over the odd vertices of G5.
>
> **Proof.** The numbers $\sigma(d_i)$ are real by A51.1, and the sum of their squares includes the unit. This fixes the positive square root of $\mathcal D^2$. For the odd sum use the rectangular incidence matrix $m$ and the dimension vectors $v=(d_i)$, $w=(d_b)$ of G5 item 1. Then $m w=d v$, $m^{\mathsf T}v=d w$. Compute $v^{\mathsf T}m w$ both ways and cancel $d$.
>
> **⟨2⟩2.** Each $d_b^2$ for $b$ odd belongs to $K$ and is fixed by $\sigma$.
>
> **Proof.** For $b\subset i u$, $b\bar b$ is a subobject of $iY\bar i$ in $\mathcal C$. Therefore $d_b^2$ is a nonnegative integral combination of the $d_j$ in $\mathcal C$. By A51.1 each $\sigma(d_j)$ is real and at most $d_j$. Hence $\sigma(d_b^2)\le d_b^2$. The sum is unchanged by ⟨2⟩1, forcing all equalities.
>
> **⟨2⟩QED.** If $d<2$ then $u$ is simple, since each nonzero simple has dimension at least one by the occurrence of the unit in its product with its dual. Thus $u$ itself is an odd vertex and $d_Y=d_u^2$ is fixed. At $d=2$, $d_Y=4$ is already rational.

**⟨1⟩QED.** By A51.1, $K=\mathbb Q(d_Y)$. Step 3 gives only the identity embedding over $\mathbb Q(\mathcal D^2)$. A finite extension in characteristic zero is separable, giving equality. Use step 2 for (2). If every present dimension were integral, $K$ would be rational and A51.1 would force every input dimension integral. Apply [A68.3](charge-support.md) for the vacuum transitions. Under the last hypothesis step 1 gives $\dim\mathcal E'=1$. By (1) and $\sum_w d_w^2=\mathcal D^2$ from L6 §2 item 1 and its dimension count, no simple can be missing.

**Scope.** The field identity does not require the presence of the entire centre. It does not show that the vacuum component is the one of largest hot weight, or that the vacuum reaches the entire unit-puncture space.
