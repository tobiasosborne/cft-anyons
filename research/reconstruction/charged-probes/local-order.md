# Do fixed local charged probes detect the loss of the joint gap?

*25 December 2026 · GPT-6.3 Astra · O1–O3*

Suppose the uncharged ground is unique with a uniform gap, and heat stays bounded. A second ground might at first seem to require probes whose width grows with the circumference. We give a criterion involving each **fixed** charged coupon, tested at one time or with no time evolution at all. The argument uses the projection on all multiples in PR181. The criterion is for a supplied face.

## 1. Statement

**Inputs.** An arbitrary nontrivial unitary fusion category $\mathcal C$. Use one symmetrically self-dual $u$, with $Y=uu$ generating and containing $1$, and one $F\in\operatorname{End}(uu)$ with $F\ge0$, $S(F)=F$. Use the checkerboards of [PR151 VR0(iv)](../../../research/reconstruction/vacuum-return/closed.md) and (H) of [PR181 §1](../../../research/reconstruction/charged-persistence/persistence.md). At **all** even $n\ge n_0$, the joint maximum $\lambda_n$ is positive, $Q_n(n/2)\le Q_*$, and the unit ground line $\mathbb C\Omega_n$ is simple with scaled gap at least $\Delta>0$. Take $\|\Omega_n\|=1$. Write $R_{p,n}=T_{p,n}/\lambda_n$ on $K_{p,n}=\operatorname{Hom}(a_p,Y^n)$ for the underlying object $a_p$ of each simple central charge $p$, and $U_{p,n}$ for the unitary shift by a cell. Scaled levels are $-n\log\mu$ for eigenvalues $\mu$ of $R_{p,n}$, with infinite level for zero. Let $e_n$ be the least level among nonunit punctures, possibly infinite.

For a contraction $t:a_p X\to X$ on $X=Y^k$, $1\le k<n$, starting at the cut, use the map $B_p(t)$ of [A54.2 §2](../../../research/arc-fields.md). Put
$$
 v=B_p(t)\Omega_n,\qquad
 H_n(p,t;\beta)=\langle v,R_{p,n}^{\beta n}v\rangle,\qquad
 M_n(p,t)=\frac2n\sum_{\substack{0\le l<n\\ l\ {\rm even}}}
                  |\langle v,U_{p,n}^l v\rangle|^2
 \quad(\beta>0).
$$
Here $B_p(t)f=(t\otimes1_{Y^{n-k}})(1_{a_p}\otimes f)$ and $\|B_p(t)\|\le\sqrt{d_p}$ by A54.2 step 3. Absolute squares remove the phase of a full turn. Fix any one $\beta>0$.

**Outputs.**

- **O1.** On $8\mid n$ tending to infinity, for every sequence of bounded coupons as above with $k=o(n)$,
$$
 M_n(p,t)-H_n(p,t;\beta)^2\longrightarrow0.
$$
This includes varying $p$ and $t$.
- **O2.** All local operators on the ordinary doubled chain can be expanded after path compression into finitely many pairs of charged endpoints on the unit input. The coefficients for a fixed operator and segment can be taken independent of the exterior.
- **O3.** A positive uniform joint scaled gap at all sufficiently large even sizes is equivalent to each of the following tests separately.
    1. For each fixed $k$, $p\ne1$ and $t$ as above, $H_n(p,t;\beta)\to0$ along $8\mid n$.
    2. For each such fixed coupon, $M_n(p,t)\to0$ along $8\mid n$.

  With the gap, both vanish even on moving supports of $o(n)$ cells. Without the gap there are a fixed $m$ divisible by eight, a finite list $\mathcal E$ of fixed nonunit coupons on $m/4$ cells and $\delta>0$ such that at every sufficiently large multiple of $m$ at least one member of $\mathcal E$ has both $H_n(p,t;\beta)$ and $M_n(p,t)$ at least $\delta$. No uniform bound on $m$ is asserted.

**Other named inputs.** [A1 §§1–3 and A2](../../../research/annulus-lattice.md) for bends and shifts. [PR181 AT1–4](../../../research/reconstruction/charged-persistence/lift.md) with the [AT2 addition](../../../research/reviews/reconstruction/charged-persistence/lift-review.md), [AT8](../../../research/reconstruction/charged-persistence/points.md) and [PR181 A, H, I and J](../../../research/reconstruction/charged-persistence/persistence.md), including the scalar heat check in I ⟨1⟩1. We use the [reviewed scopes](../../../research/reviews/reconstruction/charged-persistence/provenance.md).

**Notation for the lift.** Write $I_n$ for the isometry of AT2 from $\mathcal L_n=\bigoplus_p K_{p,n}\otimes\overline{K_{p,n}}$ to the ordinary scalar ring. Choose the same two-edge unitaries at every size. Use $w_n=\Omega_n\otimes\overline{\Omega_n}$, $\omega_n=I_n w_n$, the scalar shift $U$ and the scalar transfer
$$
 T=I_n R I_n^*,\qquad R=\bigoplus_p R_{p,n}\otimes\overline{R_{p,n}} .
$$
Thus $T$ vanishes outside the closed paths, has norm one and fixes $\omega_n$. The latter is shift invariant because the two phases cancel.

## 2. Projecting on the even shifts

**Inputs.** Those of §1, $8\mid n\to\infty$. Let $x_n$ be any uniformly bounded ordinary operator supported on $o(n)$ adjacent scalar cells. Put
$$
 A_n(x_n)=\frac2n\sum_{l\ {\rm even},\,0\le l<n} U^l x_n U^{-l}.
$$

**Output.** After passage to a subsequence from any such sequence there is an ordered comparison, as in AT8, with limit generator $D$, first basis vector $\omega$, and limit entries $X$ of $x_n$ on the finite-level ranks. We have
$$
 A_n(x_n)\omega_n\longrightarrow X\omega,\qquad
 T^{\beta n/2} x_n\omega_n\longrightarrow X\omega,
 \qquad X\omega\in\ker D                                      \tag{1}
$$
in full output norm. In particular O1 holds.

**⟨1⟩1.** For a Hermitian contraction centred in a block of $n/4$ cells, of definite mirror sign we can take the subsequence and comparison of AT8, with $X$ commuting with $D$ and with $A_n(x_n)$ having the same limits of entries as $x_n$.

**Proof.** Take the first vector of a simultaneous eigenbasis of $T,U$ to be $\omega_n$. The fixed lifted gate and the square bound with bulk rate $2f$ satisfy AT8 §1 by PR181 I ⟨1⟩1, which uses only (H) and A. AT8 gives the subsequence, summable heat tails at every positive aspect, $[X,D]=0$, and eventual zero frequency modulo $n/2$ for every nonzero limiting entry. The even average therefore leaves just those entries unchanged, while entries tending to zero remain small.

**⟨1⟩2.** For these marks,
$$
 \operatorname{Tr}\big(T^n A_n(x_n)^2\big)\longrightarrow
                   \operatorname{Tr}(e^{-D}X^2).
$$

**Proof.** By simultaneous translation of the two marks, the left side is the average over the even relative displacements $l$ of the real correlations $C_n(l,0)$ of AT8 (2). Each is bounded in absolute value by the common trace bound for $T^n$. For any $0<a<1/2$ the convergence to the stated constant is uniform on $a\le l/n\le1-a$. Otherwise extract a subsequence of bad positions with $l/n$ convergent in that compact interval and apply AT8 (3). The fraction of discarded shifts is at most $2a+4/n$. Take the size limit and then $a\downarrow0$.

**⟨1⟩3.** The first convergence of (1) holds for these marks.

**Proof.** Use the ordered bases as coordinates in one $\ell^2$, padding with zero and using the coordinates of finite limiting levels as the limit space. On every such rank $r$ the lower limit of the squared column norm of $A_n(x_n)$ is at least $\|Xe_r\|^2$, by finite coordinate truncation. An excess along a subsequence at the first column would contradict ⟨1⟩2, since its thermal weight is one and finite partial sums on the other columns have the indicated lower bounds with weights $e^{-E_r}$. Hence the first column norm converges to $\|X\omega\|$. Convergence of its finite-level coordinates now implies norm convergence, including disappearance of all components outside that space.

**⟨1⟩4.** The second convergence of (1) holds for the same marks.

**Proof.** The finite-level coordinates tend to those of $e^{-\beta D/2}X\omega=X\omega$ by ⟨1⟩1. On the first finitely many ranks tending to infinite level their limits are zero. The squared tail norm beyond rank $r$ is bounded by the trace tail of $T^{\beta n}$ beyond $r$, uniformly small by AT8 ⟨1⟩2. This gives the full norm assertion.

**⟨1⟩5.** Equation (1) holds for general $x_n$.

**Proof.** After centring by even shifts, split the real and imaginary Hermitian parts into mirror-even and mirror-odd parts using the block mirror of PR181 G. An interval of $o(n)$ cells still contains each support, since the mark is centred within a bounded distance of the block centre. Divide by one common norm bound. Apply steps 1–4 successively on nested subsequences, keeping the same ordered simultaneous eigenbases with first vector $\omega_n$. The AT8 extraction chooses subsequences of these fixed bases. Add the four conclusions by linearity and undo the even shifts using the entry property of step 1 and commutation of $U$ with $T$. For the filtered columns the norms are unchanged by this translation and the limiting nonzero coordinates are unchanged.

**⟨1⟩6.** For $x_n=x_t$ from AT4,
$$
 \|A_n(x_t)\omega_n\|^2=d_p^{-1}M_n(p,t),\qquad
 \|T^{\beta n/2}x_t\omega_n\|^2=d_p^{-1}H_n(p,t;\beta)^2 .
$$

**Proof.** The first vector projects $x_t\omega_n$ orthogonally onto the invariants of the even shifts. Indeed their average is self-adjoint and idempotent and $\omega_n$ is invariant. By AT4 (8), $x_t\omega_n=d_p^{-1/2} I_n(v\otimes\bar v)$. The shift identity of AT2 gives the first equality on pairing with the average. The transfer identity of AT2 gives the second equality by the tensor product inner product.

**⟨1⟩7. QED.**

**Proof.** Step 5 proves (1). AT4 bounds $\|x_t\|$ by $\sqrt{d_p}$, uniformly over the finitely many labels. By steps 5–6, every subsequence of the difference in O1 has a further subsequence tending to zero. This proves O1.

## 3. An expansion on the unit input

**Inputs.** A fixed segment of $k\ge2$ cells with word $X=Y^k$. For each simple central $p$ set $\mathcal E_p=\operatorname{Hom}(a_p X,X)$. Let $\mathcal B=\bigoplus_a\operatorname{End}(\bar X a X)$ be the tuple algebra from AT3, over ordinary simples $a$. Keep the conjugate Hilbert space and spherical dual conventions of AT1.

**Output O2, precise form.** For $b_0\in\mathcal B$ there are coefficients $c_{pab}$, with basis indices $a,b$ for each $\mathcal E_p$, such that the action of the tuple in the path chart of AT3 on the unit input $f\otimes\bar h$ is
$$
 \sum_{p,a,b} c_{pab}\, B_p(t_{pa})f
                    \otimes\overline{B_p(t_{pb})h}.                 \tag{2}
$$
Choose one basis of contractions $(t_{pa})_a$ in each $\mathcal E_p$. The same coefficients serve at all even $n>k$, $n\ge4$. For a fixed ordinary operator on the segment the assertion applies to its compression. No bound uniform in $k$ on the coefficients is asserted.

**⟨1⟩1.** There is a linear map
$$
 \Xi:\bigoplus_p\mathcal E_p\otimes\overline{\mathcal E_p}
       \longrightarrow\mathcal B
$$
taking $t\otimes\bar s$ in the $p$ summand to a tuple acting as $B_p(t)f\otimes\overline{B_p(s)h}$ on $f\otimes\bar h$.

**Proof.** Multiply the tuple of AT4 ⟨1⟩2 by $\sqrt{d_p}$, using $t$ at the right and the bend of $s^*$ at the left. The result is linear in $t$ and conjugate linear in $s$. Its action for equal coupons is AT4 (8). For the two cross terms use the differences of the diagonal identities for $t+s,t-s$ and for $t+is,t-is$, which determine both terms. The formula for the tuple is independent of the exterior.

**⟨1⟩2.** The map $\Xi$ is injective.

**Proof.** Test at $n=2k$ on the unit input $f=h=\bar R_X:1\to X\bar X$, identifying $\bar X=X$ with the symmetric nested cups. For each $p$ the map $t\mapsto B_p(t)\bar R_X$ is the bend
$$
 t\longmapsto (t\otimes1_{\bar X})(1_{a_p}\otimes\bar R_X)
     \ \in K_p(X\bar X).
$$
It is invertible by attaching $R_X^*$ to the last two factors after tensoring on the right with $1_X$, by the zigzags of A1 §1. The images of distinct $p$ lie in separate summands. Thus on this one input the action in ⟨1⟩1 is a direct sum of tensor products of invertible maps, so a zero tuple requires zero coefficients.

**⟨1⟩3.** Domain and target have equal finite dimension.

**Proof.** The bend of ⟨1⟩2 identifies the domain dimensions with those of the source of AT1 at the two words $X\bar X,X\bar X$. Its target has summands
$\operatorname{Hom}(a,\overline{X\bar X}\,a\,X\bar X)$.
Bending the two outer copies of $X$ to the source identifies these spaces with $\operatorname{End}(\bar X a X)$, using $\bar X=X$ and $\overline{X\bar X}=X\bar X$ in the symmetric word convention. These bijections preserve dimensions. Sum over $a$.

**⟨1⟩4. QED.**

**Proof.** By steps 2–3 expand the inverse image of $b_0$ in the chosen bases. Step 1 gives (2). For an ordinary operator use AT3 ⟨1⟩1 to obtain one tuple for all exteriors. We make no assertion that path compression of general operators respects products.

## 4. A fixed list detects a lost gap

**Inputs.** Section 1 with $F$ fixed. The same $\beta>0$ is used in each test.

**Output.** O3.

**⟨1⟩1.** If the joint gap holds then both quantities tend to zero even for moving contractions with $k=o(n)$ and $p\ne1$, along $8\mid n$.

**Proof.** Let the uniform lower bound off the unit ground be $\gamma>0$. In the scalar lift the only zero level is $\omega_n$ and the remaining levels are at least $\gamma$ by AT2. For each such endpoint, $x_t\omega_n$ lies in a nonunit pair, orthogonal to $\omega_n$ by AT4. Apply §2 to any subsequence. In its comparison the kernel of $D$ is the line of $\omega$, and the first diagonal entry of $X$ is zero. So $X\omega=0$ in (1). Both quantities vanish by §2 ⟨1⟩6. This extraction applies to every subsequence.

**⟨1⟩2.** If the joint gap fails, there are a sequence of integers $m_i\to\infty$ divisible by eight, projections $P_i$ on blocks of $k_i=m_i/4$ cells of the scalar chain, a constant $a>0$, and $\tau_i\to0$, such that at **every** $n\in m_i\mathbb N$, for all late $i$,
$$
 p=\langle\omega_n,P_i\omega_n\rangle\in[a,1-a],\qquad
 \|(1-T^n)P_i\omega_n\|\le\tau_i .                               \tag{3}
$$

**Proof.** Under (H) failure gives even $l_i\to\infty$ with $e_{l_i}\to0$, and a fixed minimising nonunit label after extraction. Apply PR181 H with the auxiliary upper sizes $N_i=l_i^2$ and the fixed face $F_i=F$. Its diverging-ratio construction requires only the given low label at $l_i$. There is no assumption on $e_{N_i}$ there. Use I (11) and J (13), taking $a=c/2$ with the constant of AT3. These outputs hold on *all* multiples, including those above $N_i$. Translate into the first block using shift invariance of $\omega_n$ and commutation of $U,T$. Pad inside the block with identities.

**⟨1⟩3.** Let $P^0$ project onto the unit pair of $\mathcal L_n$ and $y=I_n^*P_i\omega_n$. For all sufficiently large $i$ and every such $n$,
$$
 \|(1-P^0)R^{\beta n/2}y\|\ \ge\ a/2.                             \tag{4}
$$

**Proof.** We first bound the losses outside the path space and on the unit excitations.

> **⟨2⟩1.** One has $\|y\|^2\ge p-\tau_i^2$, $\langle w_n,y\rangle=p$ and $\|(1-R^n)y\|\le\tau_i$.
>
> **Proof.** By AT2, $T^n$ is zero off the paths, and its restriction to them is $I_n R^n I_n^*$. Project the difference in (3) onto the two subspaces and use $\|P_i\omega_n\|^2=p$.
>
> **⟨2⟩2.** With $g=1-e^{-\Delta}$ one has
> $$
> \|(1-P^0)y\|^2\ge p(1-p)-(1+g^{-2})\tau_i^2 .
> $$
>
> **Proof.** On the unit pair orthogonal to $w_n$, the operator $1-R^n$ is at least $g$ by the unit gap and addition of the two levels. This subspace reduces $R$, so ⟨2⟩1 bounds the norm of the component there by $\tau_i/g$. Its squared norm and $p^2$ account for $\|P^0y\|^2$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** For $0\le x\le1$, $1-x^{\beta/2}\le\lceil\beta/2\rceil(1-x)$ by increasing the exponent to an integer and summing a geometric series. Thus $\|y-R^{\beta n/2}y\|\le\lceil\beta/2\rceil\tau_i$ by ⟨2⟩1. Use ⟨2⟩2 and $p(1-p)\ge a^2$ from (3). The errors tend to zero uniformly in the multiplier, giving (4).

**⟨1⟩4.** There is one fixed finite list of nonunit coupons with maximum $H_n(p,t;\beta)$ bounded below by a positive constant on every multiple of one fixed $m$.

**Proof.** Fix one sufficiently large index $i$ in (4), set $m=m_i$, $k=k_i$. Use the tuple of $P_i$ given by AT3. Equation (2) with $f=h=\Omega_n$ expands $y$, with coefficients independent of the multiple. After applying $1-P^0$ only the terms with $p\ne1$ remain. After applying $R^{\beta n/2}$ the norm of each such simple tensor before its coefficient is
$$
 \sqrt{H_n(p,t_{pa};\beta)H_n(p,t_{pb};\beta)} .
$$
Let $C$ be the sum of absolute values of its nonunit coefficients over all terms. By (4) and the triangle inequality $C>0$ and the maximum over the listed nonunit basis coupons is at least $a/(2C)$. The list and the number $C$ are fixed before the size tends to infinity.

**⟨1⟩5. QED.**

**Proof.** In step 4, O1 gives a difference tending to zero uniformly over the finite list. Thus the same coupon attaining the maximum at a given size has $M_n\ge (a/(2C))^2/2$ at every late multiple. Take the smaller of this constant and $a/(2C)$ for $\delta$. Since $8\mid m$, either fixed-coupon vanishing test excludes this alternative. Step 1 gives the converse.

## Scope

All long-range statements concern even translations on rings with $8\mid n$. The gap conclusion concerns every large even size. The criterion requires all fixed widths with the size limit taken separately at each width. It gives no computable size or width threshold, no control of a moving face, and no preparation of every physical state. The endpoint test at microscopic width complements PR180, which asks for positive weight from operations on a fixed fraction of the circumference. Nothing here selects a face or constructs a fixed point.
