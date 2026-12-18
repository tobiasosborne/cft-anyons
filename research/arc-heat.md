# Can any measurement on a proper arc read the puncture at high temperature?

*18 December 2026. A53, by GPT-6.3 Astra. [Review record](reviews/arc-heat.md).*

**Question.** The ordinary heat ratios of [A48](charged-heat.md) compare state counts. Do the thermal states themselves become close on a whole interval, uniformly over even size-dependent measurements of norm one?

**Idea.** Use [A52](turned-ring.md) for a Cauchy–Schwarz inequality across space. The two reflected rings can have very different circumferences. A second use of [A43](heat-gluing.md), this time gluing in space, controls the normalisation.

## 1. Comparing the three circumferences

**Inputs.** Take [A47 §§1–3](torus-words.md), $1<d\le2$, and the two-direction buffered crossing input [A44 §1 (R)](critical-rectangles.md). For $1<d<2$ this input can be supplied by [A49.2](crossing-source.md) under its external hypothesis. For circumference $l\ge3$ cells and time $T>0$, denote by $Z(l,T)$ the blue torus activity integral $Z_\circ$ in [A48 §2](charged-heat.md), without a Poisson scalar. Write $Z_M(l,T)$ for the following finite sum. Use the $l$ by $M$ grid of A52.2, $M\ge3$, $h=T/M$. For horizontal edges the weights of absence and presence are $(1,hd)$ and for vertical edges $(h/d,1)$. Multiply by $Q^{\#\mathrm{components}}$, $Q=d^2$. Both directions are periodic. Use the same $M,T$ at every circumference under comparison.

**Output A53.1.** There are constants $T_0,L_0,C_0>0$ depending only on the categorical data and crossing input such that for integers $a,b\ge2$ and real $T\ge T_0$, $\min(2a,2b)\ge L_0T$,
$$
            \sqrt{Z(2a,T)Z(2b,T)}\ \le\ C_0 Z(a+b,T).                 \tag{1}
$$

**⟨1⟩1.** $Z_M(l,T)\to Z(l,T)$ at fixed $l,T$. Probabilities of connections in a specified interior band of columns with periodic time converge as well.

**Proof.** Use the event-order argument in [A40.2 ⟨1⟩1](open-gap.md) with the periodic identification in [A43.1](heat-gluing.md). Relative to the all-vertical configuration an absent vertical edge is a cut and a present horizontal edge a bridge. For fixed event numbers the sums with events in distinct rows are the ordered time integrals in the limit. The terms with coincident rows vanish at fixed counts. Connectivity in the band, including its time wrap, is unchanged by subdivision and depends only on the order there. With $k$ events there are at most $l+k$ components. The total weighted contribution is bounded by $Q^l[QlT(d+1/d)]^k/k!$ by the elementary symmetric sum bound. This also justifies normalisation by the positive limiting sum.

**⟨1⟩2.** Let $\lambda_M=\|R_1\|$ for the unit-puncture spatial transfer of A52.2. At every $l\ge3$,
$$
                   \lambda_M^l\le C Z_M(l,T).                          \tag{2}
$$

**Proof.** Positivity gives $\lambda_M^l\le g_1^l$. Use (1) of A52.1. The expansion of each $f_z^l$ is a sum of cup words, whose absolute contributions are at most a common constant times their blue activities by A47.3. Untwisted grid vertices with the two leaf ends of an absent edge give the same graph as the ordered word by A52.2 step 1. The vertical and horizontal coefficients are exactly those of $Z_M$.

**⟨1⟩3.** Split a horizontal interface at its midpoints. In the subdivided torus let $p_M(l,T)$ be the probability that upon ungluing those midpoints no blue path joins the two resulting ends. Then
$$
                  p_M(l,T) Z_M(l,T) \le \lambda_M^l .                   \tag{3}
$$

> **⟨2⟩1.** Each half edge can be given absence and presence weights $(s,r)$ with $r=\sqrt{hd}$ and $s=(\sqrt{hd+Q}-r)/Q$. Subdivision preserves the marginal after reducing the two halves in series.
>
> **Proof.** The two present halves give weight $r^2=hd$. Otherwise the total weight is $2rs+Qs^2=1$, since an isolated midpoint is one extra component. These are also the coefficients of $H^{1/2}=r1_Y+s\eta\eta^*$ by $\eta^*\eta=Q$, with $H$ as in A52.2.
>
> **⟨2⟩2.** The free strip sum and the sum of two independent copies joined at one interface, in the notation of A43.1, are
> $$
>             \langle v,R_1^l v\rangle,\qquad
>             \langle v,R_1^{2l}v\rangle,\qquad v=\eta^{\otimes M}.
> $$
>
> **Proof.** The two boundaries have $M$ terminals each, with just the half links incident there. Cap every terminal by a leaf. Reading in space at the unit puncture gives the displayed matrix element, since unit bends are ordinary spherical bends. The closed diagram lies on the sphere after filling the two end circles. Every connected graph component gives $Q$ by [A47.2 ⟨1⟩1–3](torus-words.md), removing innermost components first after choosing a point off the diagram as infinity. An isolated terminal contributes $\eta^*\eta=Q$ too. Joining two copies composes the operators by ⟨2⟩1. The two free boundary partition laws agree by reflection.
>
> **⟨2⟩QED.** Apply A43.1 to this finite strip, with space serving as its gluing direction. The ratio of the two matrix elements in the order long over short is at most $\lambda_M^l$ by the positive spectral calculus. All sums use the displayed edge weights, so no additional edge factor remains.

**⟨1⟩4.** For $T\ge T_0$ and $l\ge L_0T$ one has $\liminf_{M\to\infty}p_M(l,T)\ge p_0>0$ uniformly in those parameters.

**Proof.** Take $L_0$ large enough to put a band of width $\lceil T\rceil$ well inside the cut strip. A path between the two ends would have a subpath crossing the band in space. Under the marginal of step 3 the probability of no such crossing tends to the corresponding blue probability by step 1. In the continuous law a red circuit winding in time inside the band blocks that crossing. Its probability is bounded below by the ordered subband construction of [A48.2 ⟨1⟩4, ⟨2⟩1](charged-heat.md) for large $T$, taking $T_0$ large and $L_0$ large enough for the buffers. The missing-crossing event concerns the interior band only and is unaffected by ungluing the distant interface. The mesh threshold may depend on $l,T$.

**⟨1⟩QED.** Apply (3) at $2a,2b$, take the geometric mean and use (2) at $a+b$ with the same $\lambda_M$. Now take $M\to\infty$ at fixed $a,b,T$ using steps 1 and 4.

## 2. A bound on the entire local unit ball

**Inputs.** Use §1 with [A48.2](charged-heat.md). Put $L_{z,N}=\sum_j U_j$ for the positive cup sum and $D_{z,N}=N(\Lambda_N-L_{z,N})$ with the common reference of A48. For a word coupon $A$ write $\pi_{z,N}(A)$ for its [A2](annulus-lattice.md) action. Define
$$
 F_z^N(A,T)=\operatorname{Tr}\!\left(e^{T L_{z,N}}\pi_{z,N}(A)\right),
 \quad \omega_{z,N,\tau}(A)=F_z^N(A,N\tau)/F_z^N(1,N\tau).
$$
The second quantity is the state for $e^{-\tau D_{z,N}}$ whenever the sector is nonempty. Use operator norm on $\mathrm{End}(Y^m)$ and the dual norm on its functionals.

**Output A53.2.** For some constants $K,c>0$ and sufficiently large $T_0,L_0$, whenever $T=N\tau\ge T_0$ and $N-m\ge L_0 T$, $1\le m<N$,
$$
 \sup_{\|A\|\le1}\left|\frac{F_z^N(A,T)}{F_1^N(1,T)}
                          -d_z\,\omega_{1,N,\tau}(A)\right|
                  \ \le\ K e^{-c(N-m)/T},                             \tag{4}
$$
$$
        \|\omega_{z,N,\tau}-\omega_{1,N,\tau}\|_{\mathrm{End}(Y^m)^*}
                  \ \le\ K e^{-c(N-m)/T}.                             \tag{5}
$$
All punctures are nonempty here. The bounds hold on any contiguous $m$ cells, with the same constants for all $m,N,T,z$. In particular the error tends to zero as $\tau\downarrow0$ after large size on every fixed proper arc with positive-length complement.

**⟨1⟩1.** At any fixed circumference $l$ and $T$, the traces $f^l(A)$ of A52 tend to $F^l(A,T)$ as $M\to\infty$. The turned traces tend to $G^l(A,T)=C F^l(A,T)$, and (2) of A52 passes to these limits.

**Proof.** At fixed size the row product is $1+h L_{z,l}+O_l(h^2)$ in operator norm. A telescoping comparison with $e^{h L_{z,l}}$ costs $O_{l,T}(Mh^2)$ over $M$ rows. Apply A52.1–2 and continuity, keeping a single common $T$.

**⟨1⟩2.** For $l/T\ge L_0$ and $T\ge T_0$, after enlarging these thresholds,
$$
 \left|F_z^l(1,T)/Z(l,T)-d_z/\mathcal D\right|\le K' e^{-c'l/T},
 \quad 0\le G_w^l(1,T)\le K' e^{-c'l/T} Z(l,T)\quad(w\ne1).          \tag{6}
$$

**Proof.** The ratio in the first estimate is the expectation in [A48.2 ⟨1⟩1](charged-heat.md) before the common subtraction. Use A48.2 ⟨1⟩4. In that proof the subband estimate needs only $T$ sufficiently large and room for the buffered shapes. There are $\lfloor l/\lceil T\rceil\rfloor\ge l/(2T)-1$ bands. Thus the constants have the asserted uniformity even when both parameters vary. For the second estimate use positivity from step 1 and A52.2, and $C\mathbf d=\mathcal D e_1$ from A52.1. In particular we may ensure $F_z^l(1,T)\ge d_z Z(l,T)/(2\mathcal D)$ simultaneously.

**⟨1⟩3.** For $a=\max(m,\lceil N/2\rceil)$ and $b=N-a$, every contraction $A$ on the tested arc satisfies
$$
 |G_w^N(A,T)|\le C_1 e^{-c' b/T} Z(N,T)\qquad (w\ne1).                \tag{7}
$$

> **⟨2⟩1.** The reflected factor satisfies $0\le G_w^{2a}(A\otimes A^{\rm r},T)\le C_2 Z(2a,T)$, using identity padding to $a$ cells.
>
> **Proof.** Choose the cut and translate by A2. The insertion at $2a$ is a single contraction, since it is a tensor product and reflection preserves norm. The ordinary trace against positive heat has absolute value at most $F_z^{2a}(1,T)$ in sector $z$. Apply step 1 and (6), and use nonnegativity in A52.2 step 3. This estimate uses positivity only after returning to the original direction and taking the mesh limit.
>
> **⟨2⟩2.** The other factor satisfies $G_w^{2b}(1,T)\le K'e^{-2c'b/T} Z(2b,T)$.
>
> **Proof.** Use step 2. Both lengths $2a,2b$ are at least $N-m$ since $m\ge1$.
>
> **⟨2⟩QED.** Combine the two estimates by A52.2 (2) in the limit of step 1 and then apply (1) of §1. The thresholds ensure $a,b\ge2$.

**⟨1⟩4.** Inequalities (4) and (5) follow.

**Proof.** By (1) of A52.1 and step 1, $F_z^N-d_z F_1^N$ is a fixed linear combination of $G_w^N$ with $w\ne1$. Use step 3 and the lower bound in step 2 at $N$, with $b\ge(N-m)/2$. This gives (4). Subtract its identity case multiplied by $\omega_{1,N,\tau}(A)$ and divide by $F_z^N(1,T)/F_1^N(1,T)$, uniformly bounded below by step 2. Enlarge $K$.

**⟨1⟩QED.** All estimates use only the operator norm of the insertion. Step 2 ensures nonempty sectors. For a fixed arc with at least $\epsilon N$ cells omitted, take $0<\tau<\epsilon/L_0$ fixed and then $N$ large enough for $N\tau\ge T_0$. The right side in (5) is at most $K e^{-c\epsilon/\tau}$.

**Scope.** The word algebra is the full categorical endomorphism algebra of the arc. A noncontractible loop outside it can distinguish punctures. This argument gives no bound on arbitrary insertions wrapping the circle and takes no limit of local states at zero heat time.
