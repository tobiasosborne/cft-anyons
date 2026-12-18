# How far is the ring ground energy from its bulk term?

*18 December 2026. A60, by GPT-6.3 Astra. [Review record](reviews/cup-pressure.md).*

**Question.** Does the inverse-length scale seen in the gap also occur in the ground energy itself? The common subtraction in [A48](charged-heat.md) had left the bulk comparison free.

**Idea.** A trace read in space counts each eigenvalue with integer multiplicity. When the ring is cold, the simple ground contributes a fraction $1/\mathcal D$ to this trace. Comparing one and two circumferences detects the fraction. At high temperature a long spatial strip retains just one direction.

## 1. The weight of the unit coordinate

**Inputs.** Use the two readings $f_z,g_w$ of [A52 §1](turned-ring.md) with $g=Cf$, for a unitary fusion category $\mathcal C$. Write $\mathcal D=\sum_{i\in\mathrm{Irr}\,\mathcal C}d_i^2$ and $\mathbf d=(d_z)_z$ on its simple central objects. Use the tube transform of [L6 §2 items 2–5](tube-product.md), where the square of the constant called $D$ there is $\mathcal D$ here.

**Output A60.1.** With $e_1$ the unit coordinate,
$$
          C e_1=\mathbf d/\mathcal D,\qquad
          g_1=\mathcal D^{-1}\sum_z d_z f_z,\qquad
          f_1=\mathcal D^{-1}\sum_w d_w g_w .                           \tag{1}
$$

**⟨1⟩1.** The column identity holds.

**Proof.** In [A52.1 ⟨1⟩4](turned-ring.md) use the weighted sum of single horizontal circles instead of vertical circles. Its original trace vector is $\mathcal D e_1$ and its turned vector is $\mathbf d$. Reversing the orientation of all circles permutes the sum by duality.

**⟨1⟩2.** On a closed tube with simple seam $i$, simple side $c$ and coupon $t:ic\to ci$,
$$
       \sum_z d_z f_z=
       \begin{cases}
           \mathcal D\,\mathrm{Tr}_i(t)&c=1,\\
           0&c\ne1 .
       \end{cases}
$$

**Proof.** The trace $f_z$ is the ordinary matrix trace of $\rho_z(t)$ by A52.1 step 2. Polarise the squared norm identity of L6 item 2 against the corner identity, which acts by the identity on the seam multiplicities. Only the side $1$ term survives on the tube side, with rescaling factor one and inner product against $1_i$ given by the categorical trace in L6 §1.

**⟨1⟩3.** For these tubes the turned unit trace equals the right side of step 2 divided by $\mathcal D$.

**Proof.** For $c\ne1$ the new unit space on the side cut is zero, whether $c$ or its dual is used. For $c=1$ the coupon is scalar on $i$. The remaining circle on the unit seam has value $d_i$ by the partial trace formula of L6, so one obtains $\mathrm{Tr}_i(t)$.

**⟨1⟩QED.** The simple tube closures span the evaluations by A52.1 step 3. Steps 2–3 give the first row formula. Exchange the two readings, using the inverse turn. The same computation is unchanged because dual labels have the same dimensions. This gives the last identity.

## 2. Comparing two circumferences

**Inputs.** Use [A48 §§2–3](charged-heat.md), [A52 §2](turned-ring.md), [A53 §2](arc-heat.md) and [A56 §1](arc-clustering.md) with their uniform cup and buffered crossing hypotheses. Assume $\mathcal D>1$. Write $\Lambda_l$ for the top of the positive cup sum $L_{1,l}$, so the ground of the negative sum is $-\Lambda_l$. For microscopic time $T>0$ put
$$
     F_z(l,T)=\operatorname{Tr}e^{T L_{z,l}}
             = e^{T\Lambda_l} Z_{z,l}(T/l),\qquad G(l,T)=C F(l,T).
$$

**Output A60.2.** There is $f=\lim_{l\to\infty}\Lambda_l/l$ and there are constants $0<c<C_*<\infty$ such that at all sufficiently large $l$
$$
                 \frac c l\le\Lambda_l-f l\le\frac{C_*}l .             \tag{2}
$$
From every sequence $n\to\infty$ one can extract a subsequence on which $n(\Lambda_{\lfloor xn\rfloor}-f\lfloor xn\rfloor)$ converges locally uniformly for $x>0$ to a continuous convex function $a(x)$ between $c/x$ and $C_*/x$.

**⟨1⟩1.** For fixed $T$, $G_1(l,T)$ is positive and log convex in the integer $l\ge3$. Also $G_1(2l,T)\le G_1(l,T)^2$.

**Proof.** Positivity follows from (1) and the unit ground. Use $G_1(l,T)=\lim_{M\to\infty}\operatorname{Tr}R_1^l$ by A52.2 and A53.2 step 1 with the same positive matrix at all lengths before taking the limit. Cauchy–Schwarz on the eigenvalues gives log convexity. The sum of the squares of their $l$th powers is at most the square of the sum.

**⟨1⟩2.** The sequence $\Lambda_l$ is convex and has the asserted bulk limit.

**Proof.** By (1) and A48.2,
$$
          G_1(l,T)e^{-T\Lambda_l}=\mathcal D^{-1}+O(e^{-c_0T/l})
                        \quad(T\ge l).                                 \tag{3}
$$
Pass to the limit of $T^{-1}\log G_1(l,T)$ at fixed lengths in the log convexity of step 1. The resulting consecutive slopes are nondecreasing. They are bounded above by $2d$ since $0\le\Lambda_l\le2dl$ for loop value $d$ by the cup norms. Their limit is also the limit of $\Lambda_l/l$ by averaging.

**⟨1⟩3.** $2\Lambda_l-\Lambda_{2l}\ge c_1/l$ with $c_1>0$.

**Proof.** Choose $\delta>0$ so that $(\mathcal D^{-1}-\delta)/(\mathcal D^{-1}+\delta)^2>1$. Use $T=K l$ with fixed $K$ so large that the errors in (3) at both lengths are at most $\delta$. By step 1,
$$
             e^{T(2\Lambda_l-\Lambda_{2l})}
              \ \ge\ \frac{\mathcal D^{-1}-\delta}
                                {(\mathcal D^{-1}+\delta)^2}.
$$
Take logarithms.

**⟨1⟩4.** $2\Lambda_l-\Lambda_{2l}\le C_1/l$ for large $l$.

> **⟨2⟩1.** Fix $T=\epsilon l$ with $\epsilon>0$ sufficiently small. Then $G_1(l,T)^2/G_1(2l,T)$ is bounded above uniformly at large $l$.
>
> **Proof.** At fixed $l,T$ before the mesh limit divide the trace of $R_1^l$ by $\lambda_M^l$ and the trace of $R_1^{2l}$ by $\lambda_M^{2l}$ with $\lambda_M=\|R_1\|$. Both ratios are at least one, and their upper limits are at most two by A56.1 once $1/\epsilon$ and $T$ are sufficiently large. The scale cancels. Use A53.2 step 1.
>
> **⟨2⟩2.** At both lengths $j=l,2l$ the ratios $G_1(j,T)e^{-T\Lambda_j}$ are bounded above and bounded away from zero with constants depending on $\epsilon$.
>
> **Proof.** In (1) the unit term alone contributes at least $1/\mathcal D$. Bound all the heat traces at $\epsilon,\epsilon/2$ by A48.2.
>
> **⟨2⟩QED.** The two substeps bound $e^{T(2\Lambda_l-\Lambda_{2l})}$ above by a constant. Take logarithms and divide by $\epsilon l$.

**⟨1⟩5.** Equation (2) holds.

**Proof.** Sum the bounds on $(2\Lambda_j-\Lambda_{2j})/(2j)$ at $j=2^m l$, $m\ge0$. The left side telescopes to $\Lambda_l/l-f$ by step 2. Both bounding series are positive constants times $l^{-2}$. Multiply by $l$.

**⟨1⟩QED.** Interpolate the scaled values linearly at $l/n$. The functions are convex by step 2 and bounded on compact subintervals of $(0,\infty)$ by step 5. On each smaller interval the secant bounds from its two outer margins give uniform Lipschitz bounds. Extract on a countable dense set and use those bounds for local uniform convergence. The change to the left endpoint of each mesh cell costs $o(1)$ there. Convexity and the two bounds pass to the limit.

**Scope.** The sign and order of the finite-size correction are fixed. The proof does not identify a coefficient, velocity or central charge and does not assume a modular law for the continuum theory.
