# Can a nonintegral category leave only the vacuum label on the vacuum component?

*18 December 2026. A73, after an argument of Gemini 4 Neon, developed by GPT-6.3 Astra. [Review record](reviews/turned-components.md).*

**Question.** Even before deciding whether the vacuum generates the full neutral heat space, can we force other charges to be present on its component?

**Idea.** Repeat a measurement of a central projection at several positions on a ring. In the original direction the repetitions give just one measurement. In the spatial direction they give matrix power sums. These force integer multiplicities in the turned trace. The integer vectors span a rational space containing the dimension vector, giving a lower bound on the number of present labels.

## 1. Integer multiplicities for one component

**Inputs.** Use the uniform cup and buffered crossing hypotheses of [A48 §§2–3](charged-heat.md), $\mathcal D>1$, a joint local extraction at sizes $n$, and [A67.1](neutral-centre.md) and [A68 §§1–2](charge-support.md). Take a nonzero projection $E$ in the unit global commutant. It is stationary and globally central. Use the positive contractive joint representatives $A_n$ of $\widehat E$ of A68.2 step 3 in a centred arc of length strictly less than $b$, where $0<b<a<1/2$. Pad to $k=\lfloor an\rfloor$ cells. Write $f$ for the bulk constant of [A60.2](cup-pressure.md) and $C$ for the change of reading of [A52.1](turned-ring.md).

For $T=ny$ with $y>0$ rational, use the limits
$$
      h_{z,y}(u)=\lim_n e^{-fTl}\operatorname{Tr}
                (e^{TL_{z,l}} A_n),\qquad l=\lfloor un\rfloor,\quad u>a .
$$
Take one further subsequence for [A61.1](varying-ring.md) and [A65.1](arc-faithfulness.md) for all these $y$, with the common correction $a_{\rm bulk}(u)$ of A60.2. Write $h_y=(h_{z,y})_z$. All limits allow any sequence $l/n\to u$ by local uniform convergence.

**Output A73.1.** For each $y$ and turned label $w$,
$$
        (C h_y(u))_w=\sum_\gamma m_{w,y}(\gamma)e^{u\gamma},
                \qquad m_{w,y}(\gamma)\in\mathbb Z_{\ge0}.             \tag{1}
$$
The real exponents have only finitely many terms above each real threshold. The series converges absolutely for $u>a$. The coefficients at a given exponent are bounded by the multiplicities of the empty spatial transfer on the same extraction.

**⟨1⟩1.** Fix $m\ge1$ and positive gaps $x_1,\ldots,x_m$. Put $j_i=\lfloor nx_i\rfloor$ and $l=mk+\sum_i j_i$, with $l/n\to u=ma+\sum_i x_i$. Place $m$ copies of the same padded word at equal time, separated in cyclic order by the $j_i$ empty cells. Their bulk-normalised trace tends to $h_{z,y}(u)$ in every original puncture.

> **⟨2⟩1.** On a further joint extraction of these target lengths all the copies implement one and the same projection on the target unit space.
>
> **Proof.** Start on any subsequence. Use A48.3 and [A62 §§1–2](local-resizing.md) with a centred source chart strictly between $a$ and $\min(1/2,u)$. The centred word implements the image of $E$. Local time comparison and iteration make this projection stationary. Thus [A66.2](arc-cyclicity.md) fixes it under spatial translations. Use the target spatial subsequence of [A64.3](local-angles.md), taking further comparison subsequences as needed. The offsets of all the copies have limiting fractions, and A64.3 permits exactly these roundings. All copies implement that projection.
>
> **⟨2⟩2.** The same conclusion holds jointly in all punctures.
>
> **Proof.** Each shifted copy has support with clearance inside some fixed proper arc of the target. Every further subsequential weak compression limit on the direct sum lies in that arc by [L83.3 (5)](local-time-limit.md). Its unit restriction is the projection in ⟨2⟩1. By A68.1 and A66.2 its joint value is the unique common lift of that global central projection. This identifies every weak cluster point. Positive contractions converging weakly on physical compressions to a projection implement it in full output norm. Indeed for the comparison maps $V_l$, operators $B_l$ and limit $Q$, expand $\|B_lV_l\xi-V_lQ\xi\|^2$, bound $B_l^2\le B_l$ and use weak compression convergence and convergence of the Gram matrices. The upper limit is at most $\langle\xi,Q\xi\rangle-\|Q\xi\|^2=0$. Adjoints are unchanged.
>
> **⟨2⟩QED.** The product implements the same projection by [L78.3 step 1](local-reconstruction.md). Its trace differs from that with one centred copy by a quantity tending to zero by the ordered heat tails of A48.3 and bounded bulk factor of A60.2. This holds on a further extraction of every starting subsequence. The single-copy limit is the indicated function, which proves the assertion.

**⟨1⟩2.** On a further extraction for fixed $y,w$ there are real exponents $\gamma_i$ and a matrix $V=(v_{ij})$ such that
$$
 (C h_y(ma+\textstyle\sum_r x_r))_w
   = \sum_{i_1,\ldots,i_m}
       \prod_{r=1}^m e^{x_r\gamma_{i_r}}v_{i_r i_{r+1}},
        \qquad i_{m+1}=i_1 .                                          \tag{2}
$$
The same data work for every $m$ and all positive gaps.

> **⟨2⟩1.** At each size use a common mesh so that the turned traces in step 1 are approximated to $1/n$ for every list of positive integer gaps with total circumference at most $n^2$. Use the same mesh for the empty powers and the squared strip norms as in A61.1 steps 2–3.
>
> **Proof.** The list is finite at fixed $n$. By strip composition in A52.2 and mesh convergence in [A53.2 step 1](arc-heat.md), the approximating trace is
> $\operatorname{Tr}\prod_{r=1}^m S_n^{j_r}V_n$,
> with $S_n=e^{-fT}R_w\ge0$ and $V_n$ the inserted strip normalised by $e^{-fTk}$. The strip is the same at each occurrence, with a single coupon at the same row. The empty powers and reflected pair estimate of A61.1 step 2 apply with the second coupon equal to the identity.
>
> **⟨2⟩2.** In an ordered eigenbasis of $S_n$, take subsequential limits of all exponents $\gamma_{i,n}=n\log\lambda_i(S_n)$ and all entries of $V_n$, padding zero eigenvalues by exponent $-\infty$ and missing entries by zero. Keep the indices with finite limiting exponent.
>
> **Proof.** For each $\delta>0$, $\sum_i e^{\delta\gamma_{i,n}}$ is bounded eventually by A61.1 step 4, using the adjacent empty integer powers. In particular $\gamma_{i,n}\le C_0-\log i$ at large sizes. The strip Hilbert–Schmidt norms are uniformly bounded by ⟨2⟩1 and A61.1 step 2. Thus all entries are bounded by one common constant $B$. Countable diagonal extraction suffices.
>
> **⟨2⟩QED.** In the matrix expansion the absolute value of a summand is bounded by $B^m\prod_r e^{(j_r/n)\gamma_{i_r,n}}$. For each positive gap, take $0<2\delta<\min_r x_r$. The one-index tail is bounded at large indices by $\sup_{i>L}e^{\delta\gamma_{i,n}}\sum_i e^{\delta\gamma_{i,n}}$, tending uniformly to zero as $L\to\infty$. Sum over the finitely many possible tail positions. At fixed indices an exponent tending to $-\infty$ gives zero. This proves absolute convergence and (2) by step 1 without interchanging an uncontrolled mesh and size limit.

**⟨1⟩3.** For each distinct finite exponent $\gamma$ let $V_\gamma$ be the finite diagonal block of $V$ there. For every $m\ge1$,
$$
            \operatorname{Tr} V_\gamma^m
                     = e^{(m-1)a\gamma}\operatorname{Tr}V_\gamma .
$$

**Proof.** Apply (2) also for a single gap of size $(m-1)a+\sum_r x_r$. Compare the two expansions as functions of the independent positive $x_r$. Their coefficients grouped by exponent tuples are unique. In one variable divide by the largest exponential and send the variable to infinity, then remove that exponent and repeat. Absolute convergence at one smaller positive value dominates every tail. Apply this one variable at a time with the others fixed. The coefficient of $(\gamma,\ldots,\gamma)$ gives the formula.

**⟨1⟩4.** For $D_\gamma=e^{-a\gamma} V_\gamma$ the trace is an integer between zero and the size of the block.

**Proof.** By step 3 all positive power traces equal $\operatorname{Tr}D_\gamma$. For small complex $s$ sum the power series to get the rational identity
$$
     \sum_{\lambda\ne0} n_\lambda\,\frac{\lambda}{1-s\lambda}
                       =\frac{\operatorname{Tr}D_\gamma}{1-s}
$$
over distinct nonzero eigenvalues with algebraic multiplicities $n_\lambda$. This uses the trace of powers in triangular coordinates. The poles on the left cannot cancel. The only possible nonzero eigenvalue is one, proving the assertion even for a nondiagonalisable matrix.

**⟨1⟩QED.** Apply (2) with one gap $u-a$ and put $m_{w,y}(\gamma)=\operatorname{Tr}D_\gamma$. The block size is the corresponding coefficient for the empty transfer by the same trace-tail calculation. Take the common finite list of $w$ and countable list of rational $y$ by diagonal extraction.

## 2. How many different labels see the vacuum?

**Inputs.** In §1 take $E=P$, the projection onto the neutral vacuum orbit of A66.3. Write $S=\{z:\pi_z(P)\ne0\}$. In the fusion category $\mathcal C=\langle Y\rangle$ put $K=\mathbb Q(d_i:i\in\mathrm{Irr}\,\mathcal C)$, using $Y=u\bar u$ from A48. The word *nonintegral* means that some $d_i$ is not an integer.

**Output A73.2.** The number of present simple central labels satisfies
$$
                |S|\ \ge\ [K:\mathbb Q]=[\mathbb Q(d_Y):\mathbb Q].    \tag{3}
$$
In particular on a nonintegral input there is a nonunit charge reachable from the vacuum in every open arc on each joint extraction.

**⟨1⟩1.** Let $V$ be the complex span of the integer vectors $(m_{w,y}(\gamma))_w$ from (1), using zero for missing exponents and all positive rational $y$. Then $V\subseteq C\mathbb C^S$.

**Proof.** If $\pi_z(P)=0$, then $h_{z,y}(1)=0$ by joint implementation and A48.3. A65.1 gives $h_{z,y}(u)=0$ throughout the common domain, since the source projection is stationary with support strictly inside the chosen bound. Thus $C h_y(u)\in C\mathbb C^S$. Apply any linear functional vanishing on this subspace and use one-variable uniqueness from §1 step 3. Every coefficient vector is in the subspace.

**⟨1⟩2.** $V$ contains the dimension vector $\mathbf d=(d_w)_w$ of the centre.

**Proof.** At $u=1$, $e^{-y a_{\rm bulk}(1)}h_{z,y}(1)=\operatorname{Tr}(e^{-y D_z}\pi_z(P))$ by the original joint implementation. Send positive integers $y$ to infinity. The simple ground in the unit copy is fixed by $P$ and all other punctures have a strictly positive gap by A48.2–3. The vector tends to $e_1$. Apply $C$ and use $C e_1=\mathbf d/\mathcal D$ from A60.1. The finite-dimensional space $V$ is closed, containing the series in (1) at $u=1$ and its scalar multiples.

**⟨1⟩3.** The rational linear span of the $d_w$ is $K$.

> **⟨2⟩1.** The rational span of the $d_i$ is $K$.
>
> **Proof.** It contains one and is closed under multiplication by the fusion rules. Multiplication by a nonzero element is injective, hence surjective on this finite-dimensional rational space. Therefore it is a field.
>
> **⟨2⟩2.** For each simple $i$ in $\mathcal C$ one has
> $$
>        \sum_w d_w\dim\mathrm{Hom}(Fw,i)=\mathcal D d_i .
> $$
>
> **Proof.** In [L6 §2 item 1](tube-product.md) take $X=i$, sum the space dimensions over simple seams $s$ with weights $d_s$. On the puncture side $\sum_s d_s\dim M_w^s=d_w$. On the seam side each $a$ contributes $\sum_s d_s\dim\mathrm{Hom}(s a,a i)=d_a^2 d_i$ by bending to $\mathrm{Hom}(s,a i\bar a)$. Sum over $a$.
>
> **⟨2⟩QED.** Each $d_w$ belongs to $K$ by decomposition of $Fw$. By ⟨2⟩1–2 the span contains $\mathcal D K=K$ since $\mathcal D$ is a nonzero element of the field.

**⟨1⟩QED.** Choose a basis of $V$ from its integer spanning vectors. By step 2 each coordinate $d_w$ is an integer combination of the complex coefficients of $\mathbf d$ in that basis. Hence the rational span of these coordinates has dimension at most $\dim_{\mathbb C}V\le |S|$ by step 1 and invertibility of $C$. Apply step 3 and [A51.1](face-dimensions.md). Nonintegrality forces degree at least two by that result. The unit is present, and A68.3 gives the asserted vacuum transition for any other present label.

**Scope.** The integer power argument uses no reflection invariance of $E$ and does not identify a turned projection. The lower bound counts different simple labels in the original category. It need not exhaust them and does not assert conformal covariance.
