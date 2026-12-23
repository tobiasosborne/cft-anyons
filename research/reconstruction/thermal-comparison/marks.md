# Which marks of a thermal half-ring act on the plane, and which products survive?

*23 December 2026. PR169, third part (TC8–TC10), by Claude Opus 5.6. [Guide and status](README.md) · [Entropy](entropy.md) · [Nearby sizes](nearby-sizes.md) · [Real time](real-time.md)*

**Question.** At each lattice spacing [TC1](entropy.md#3-the-bound-against-the-thermal-state) says that thermally rare events on half a ring are rare in the plane vacuum. Does this give a map from operators on the ring to operators on the plane in a scaling limit, taking each family of marks to the same family? Which products does it respect?

**Idea.** Products of families of marks at one time are taken spacing by spacing, so GNS representations of the algebra of all bounded families respect them exactly. The ring space obtained by keeping only levels that stay finite is smaller. Compression to it loses products, unless one of the factors keeps low energy low.

**Inputs.** The rule, notation and inputs of [entropy.md §1](entropy.md#1-inputs), with (Heat) on $\mathcal N=\{\nu2^i\}$. $\mathcal U$ is a nonprincipal ultrafilter on $\mathcal N$. All limits in $n$ are along $\mathcal U$ unless another one is shown.

## 1. The map on all families, at one time

**Setting.** For each $n\in\mathcal N$ fix a plane vacuum $\varphi_n$, so the limit $l\to\infty$ is taken first. The *half ring* consists of the cells $1..\frac n2$. $\mathfrak W$ is the $C^*$-algebra of bounded families $X=(X_n)$ with $X_n\in\operatorname{End}(u^{n})$, marks on the half ring. Marks on a smaller arc form a subalgebra. Put
$$\varphi(X)=\lim_{\mathcal U}\varphi_n(X_n),\qquad\psi(X)=\lim_{\mathcal U}\omega_{n,n}(X_n),\qquad c^2=\lim_{\mathcal U}\hat Z(n,n)\le(1+E)^{5/3}.$$
A family fixes one coupon at each lattice spacing. The bound on $c^2$ is TC1(iii). It is the only use of (Heat) in this section.

**Output TC8.** *Let $\mathfrak A\subset\mathfrak W$ be a unital $C^*$-subalgebra, $\pi_\psi$, $\pi_\varphi$ the GNS representations of $\psi|_{\mathfrak A}$, $\varphi|_{\mathfrak A}$, and $\Omega_\psi$, $\Omega_\varphi$ their vectors. There is exactly one normal unital star homomorphism $\iota:\pi_\psi(\mathfrak A)''\to\pi_\varphi(\mathfrak A)''$ with $\iota(\pi_\psi(X))=\pi_\varphi(X)$ for all $X\in\mathfrak A$. It is onto. For all $A\ge0$ in $\pi_\psi(\mathfrak A)''$*
$$\langle\Omega_\varphi,\iota(A)\Omega_\varphi\rangle^2\le c^2\,\langle\Omega_\psi,A^2\Omega_\psi\rangle .\tag{3}$$

⟨1⟩1. $|\varphi(X)|^2\le c\,\|\pi_\psi(X)\|\,\|\pi_\psi(X)\Omega_\psi\|$ for $X\in\mathfrak A$. **Proof.** $|\varphi(X)|^2\le\varphi(X^*X)$. TC1(i) for $A=X_n^*X_n$ gives in the limit $\varphi(X^*X)\le c\,\psi((X^*X)^2)^{1/2}=c\,\|\pi_\psi(X)^*\pi_\psi(X)\Omega_\psi\|$.

⟨1⟩2. There is a normal state $\tilde\varphi$ of $\pi_\psi(\mathfrak A)''$ with $\tilde\varphi\circ\pi_\psi=\varphi|_{\mathfrak A}$, and $\tilde\varphi(A)^2\le c^2\langle\Omega_\psi,A^2\Omega_\psi\rangle$ for $A\ge0$. **Proof.** By ⟨1⟩1 $\varphi$ factors through $\pi_\psi$, and applied to differences ⟨1⟩1 makes the factored functional uniformly continuous on the unit ball for the strong topology. By Kaplansky's theorem it extends to the unit ball of the weak closure, and by homogeneity to all of it. A functional that is strongly continuous on the unit ball is normal. Positivity and the last bound pass to bounded strong limits of positive elements.

⟨1⟩3. QED. **Proof.** Let $\iota$ be the GNS representation of $\tilde\varphi$. It is normal, so its range is a von Neumann algebra. Its vector is cyclic for the image of $\pi_\psi(\mathfrak A)$ by strong density. So $\iota\circ\pi_\psi$ is the GNS representation of $\varphi|_{\mathfrak A}$. Density and normality give uniqueness. ∎

**Meaning.** Each family of marks goes to the same family, and all products **at one time** are respected, for all bounded families. The kernel is not determined. The space of $\pi_\psi$ may contain vectors of unbounded energy, and no time evolution acts on these algebras by construction.

## 2. The ring at finite energy

**Energy.** $D_n=n(\Lambda_n-\log T_{1,n})\ge0$ on the unit puncture $K_{1,n}$, with value $+\infty$ on the kernel of $T_{1,n}$. Time is measured in units of the circumference. For dyadic $s>0$ and late $n$, $sn$ is an integer and $e^{-sD_n}=(T_{1,n}/\lambda_n)^{sn}$. For $s=0$ read $1$. The density of $\omega_{n,n}$ on $K_{1,n}$ is $e^{-D_n}/q_n(n)$.

**The ring limit.** By VR4(i) $Z(s):=\limsup_n\operatorname{Tr}e^{-sD_n}<\infty$ for every dyadic $s>0$. List the levels $\ell^{(n)}_1\le\ell^{(n)}_2\le\dots$ with orthonormal eigenvectors $e^{(n)}_i$ and put $\ell_i=\lim_{\mathcal U}\ell_i^{(n)}\in[0,\infty]$, with $\ell_i^{(n)}=\infty$ beyond the dimension. By the bound on the trace only finitely many $\ell_i$ lie below any number. $\mathfrak h$ has the orthonormal basis $e_i$, $\ell_i<\infty$, and $De_i=\ell_ie_i$. $V_n:\mathfrak h\to K_{1,n}$ sends $e_i$ to $e_i^{(n)}$, or to $0$ beyond the dimension. For $M\notin\{\ell_i\}$ put $P_M=1_{[0,M]}(D)$ and $\Pi_M^n=1_{[0,M]}(D_n)$. For $\mathcal U$-almost all $n$, $V_nP_MV_n^*=\Pi^n_M$. Splitting at a level $M$ and using $Z(\frac s2)$ for the tail gives, for dyadic $s>0$,
$$\|V_ne^{-sD}V_n^*-e^{-sD_n}\|_1\to0,\qquad\operatorname{Tr}e^{-sD}=\lim_{\mathcal U}\operatorname{Tr}e^{-sD_n}\le Z(s).$$

**Output TC9 (the defect of compression).** *For $X,Y\in\mathfrak W$ let $\hat X,\hat Y$ and $\widehat{XY}$ be the **weak** limits along $\mathcal U$ of $V_n^*X_nV_n$, $V_n^*Y_nV_n$ and $V_n^*X_nY_nV_n$. Then*
$$\widehat{XY}-\hat X\hat Y=\operatorname*{w-lim}_{M\to\infty}\ \operatorname*{w-lim}_{\mathcal U}\ V_n^*X_n(1-\Pi^n_M)Y_nV_n ,\tag{4}$$
*with the limit in $n$ first and the limit in $M\notin\{\ell_i\}$ second.*

⟨1⟩1. $\operatorname{w-lim}_{\mathcal U}V_n^*X_n\Pi^n_MY_nV_n=\hat XP_M\hat Y$ at fixed $M$. **Proof.** Let $r$ be the rank of $P_M$. For $\mathcal U$-almost all $n$, $\Pi^n_M=\sum_{i\le r}|V_ne_i\rangle\langle V_ne_i|$. A matrix element is a sum of $r$ products of two convergent factors.

⟨1⟩2. QED. **Proof.** Write $X_nY_n=X_n\Pi_M^nY_n+X_n(1-\Pi_M^n)Y_n$, take the limit along $\mathcal U$, and let $M\to\infty$ with $P_M\to1$ strongly. ∎

The exact finite identity $V_n^*X_nY_nV_n=(V_n^*X_nV_n)(V_n^*Y_nV_n)+V_n^*X_n(1-V_nV_n^*)Y_nV_n$ does not allow $1-V_nV_n^*$ in place of (4). A weak limit does not respect the product in its first term. If $\dim\mathfrak h=\infty$ the range of $V_n$ can contain vectors whose energy grows with $n$.

**Physical marks.** $\mathfrak P$ is the set of $X\in\mathfrak W$ with
$$\lim_{s\downarrow0}\lim_{\mathcal U}\|(1-e^{-sD_n})X_ne^{-D_n}\|_2=0\quad\text{($s$ dyadic)},\qquad\text{and the same for }X^*.$$
$\mathfrak P^{\rm r}$ is the corresponding set for marks on the other half ring, the cells $\frac n2+1..n$. Let $\mathsf J_n$ be the antiunitary of Lemma 2 at size $n$.

**Lemma 5.** *(i) $\mathfrak P$ is a unital $C^*$-algebra. For $X\in\mathfrak P$ and $v\in\mathfrak h$, $\lim_{\mathcal U}\|X_nV_nv-V_n\hat Xv\|=0$. The map $X\mapsto\hat X$ is a unital star homomorphism of $\mathfrak P$ into $B(\mathfrak h)$, and $\psi(X)=\operatorname{Tr}(e^{-D}\hat X)/\operatorname{Tr}e^{-D}$.*

*(ii) One can choose the $e_i^{(n)}$ fixed by $\mathsf J_n$. Then the antiunitary $\mathsf J$ of $\mathfrak h$ fixing all $e_i$ commutes with $D$. Moreover $X\in\mathfrak P$ if and only if $X^{\rm r}\in\mathfrak P^{\rm r}$, and $\widehat{X^{\rm r}}=\mathsf J\hat X\mathsf J$.*

*(iii) For $X_i\in\mathfrak P\cup\mathfrak P^{\rm r}$ and dyadic $s_i\ge0$ with $s_j>0$ the operators $R_n=e^{-s_0D_n}X_{1,n}e^{-s_1D_n}\cdots X_{j,n}e^{-s_jD_n}$ satisfy $\|R_n-V_nRV_n^*\|\to0$ with $R=e^{-s_0D}\hat X_1e^{-s_1D}\cdots\hat X_je^{-s_jD}$.*

⟨1⟩1. For $X\in\mathfrak P$, $\lim_{M\to\infty}\lim_{\mathcal U}\|(1-\Pi^n_M)X_ne^{-D_n}\|_2=0$. **Proof.** $1-\Pi^n_M\le(1-e^{-sM})^{-1}(1-e^{-sD_n})$. Let $M\to\infty$, then $s\downarrow0$.

⟨1⟩2. (i) holds.

> ⟨2⟩1. $\|X_nV_nv-V_n\hat Xv\|\to0$. **Proof.** It suffices to take $v=e_i$, and $V_ne_i=e^{\ell_i^{(n)}}e^{-D_n}e_i^{(n)}$ with $\ell_i^{(n)}$ bounded. By ⟨1⟩1 the part of $X_nV_ne_i$ above $M$ is small, uniformly in late $n$. The part below $M$ is $V_nP_MV_n^*X_nV_ne_i$, and $P_MV_n^*X_nV_ne_i\to P_M\hat Xe_i$ in a space of fixed finite dimension.
>
> ⟨2⟩2. $\mathfrak P$ is a unital $C^*$-algebra. **Proof.** Linear combinations, adjoints and norm limits are clear. For the unit use $(1-e^{-sx})e^{-x/2}\le s$ and $Z(1)<\infty$. For $X,Y\in\mathfrak P$ insert $\Pi^n_M+(1-\Pi^n_M)$ between $X_n$ and $Y_n$ in $(1-e^{-sD_n})X_nY_ne^{-D_n}$. The second part has norm at most $\|X\|\,\|(1-\Pi_M^n)Y_ne^{-D_n}\|_2$, small for large $M$ by ⟨1⟩1. The first has norm at most $e^M\|(1-e^{-sD_n})X_ne^{-D_n}\|_2\|Y\|$, which vanishes as $s\downarrow0$ at fixed $M$. Take adjoints for the second condition.
>
> ⟨2⟩3. QED. **Proof.** ⟨2⟩1 gives products, and adjoints are clear from weak limits. The formula for $\psi$ follows from the trace-norm convergence of $e^{-D_n}$.

⟨1⟩3. (ii) holds. **Proof.** By Lemma 2 $\mathsf J_n$ commutes with $D_n$ and is an antiunitary involution, so each eigenspace has a basis of fixed vectors. Then $\mathsf J_nV_n=V_n\mathsf J$. For marks on the cells $1..\frac n2$, $\mathsf J_nX_n\mathsf J_n=X_n^{\rm r}$ on the cells $\frac n2+1..n$. Conjugation by $\mathsf J_n$ preserves the Hilbert–Schmidt norms in the definition of $\mathfrak P$.

⟨1⟩4. (iii) holds. **Proof.** By ⟨1⟩2 ⟨2⟩1, its analogue for $\mathfrak P^{\rm r}$, and $e^{-sD_n}V_nv-V_ne^{-sD}v\to0$, one gets $R_nV_nv-V_nRv\to0$ for each $v\in\mathfrak h$, so uniformly on the unit ball of $P_M\mathfrak h$. On the complement $\|R_n(1-\Pi_M^n)\|\le\prod_i\|X_i\|\,e^{-s_jM}$, and the same for $R(1-P_M)$.

⟨1⟩5. QED. **Proof.** ⟨1⟩1–4. ∎

**When the defect vanishes.** By ⟨1⟩1 of Lemma 5 the right side of (4) is zero if $Y$ satisfies the first condition in the definition of $\mathfrak P$, with **no** condition on $X$. By adjoints it is also zero if $X^*$ satisfies it.

## 3. The map on physical marks

**Plane space.** At each $n$ let $\varphi_n$ be the limit of top vector states $\varphi_l$ along an ultrafilter on the sizes $l$, and take the ultraproduct of the spaces $K_{p_l,l}$ over $l$ and then over $n$. It carries the vector $\Omega=(\Omega_l)$, the families $X\in\mathfrak W$, and for dyadic $s\ge0$ the positive contractions $W(s)=\big((T_l/\lambda_l)^{sn}\big)$, a semigroup with $W(s)\Omega=\Omega$. Let $\mathcal K$ be the closed span of the vectors
$$\Psi=W(s_0)Z_1W(s_1)Z_2\cdots Z_jW(s_j)\Omega,\qquad Z_i\in\mathfrak P,\ s_i\ge0\text{ dyadic}.\tag{5}$$
The number $t=\sum s_i$ is the *total time* of $\Psi$. Since $W(s)\Omega=\Omega$ one may enlarge $s_j$.

**The estimate at positive times.** Let $t>0$ be dyadic and $n$ so late that $tn$ and all times between rows are integers. Let $\mathbf X$ be an array of height $tn$ on the half ring in which every $T$ is divided by the **joint** top $\lambda$ of the ring where it acts. For every size $l\ge n$, Lemma 3(i) and $h(2l-n)\le h(l)$ give
$$|\varphi_l(\mathbf X)|\le\|\mathbf X_l\|_p\le e^{t\kappa_n/2}\,\|\mathbf X^{(2)}_n\|_1^{1/2},\tag{6}$$
because the constant is $e^{\frac{tn}2(h(n)+h(2l-n)-2h(l))}$. So (6) holds for $\varphi_n$. The right side contains the **double** of the array, in which the rows of $\mathbf X$ and of its mirror image are interleaved in time. It is not a function of the operator $\mathbf X_n$. This is why (6) alone gives no homomorphism for products at different times.

**Output TC10.** *Put $M_{\rm ring}=\{\hat X:X\in\mathfrak P\}''$ on $\mathfrak h$ and $M_{\rm pl}=\{X|_{\mathcal K}:X\in\mathfrak P\}''$.*

*(i) $\mathcal K$ is invariant under $\mathfrak P$ and $W$, and $W(s)=e^{-sH}$ on $\mathcal K$ with a self-adjoint $H\ge0$, $H\Omega=0$.*

*(ii) There is exactly one normal unital star homomorphism $\iota:M_{\rm ring}\to M_{\rm pl}$ with $\iota(\hat X)=X|_{\mathcal K}$ for all $X\in\mathfrak P$. It is onto, and $\langle\Omega,\iota(A)\Omega\rangle^2\le c^2\operatorname{Tr}(e^{-D}A^2)/\operatorname{Tr}e^{-D}$ for $A\ge0$.*

⟨1⟩1. $W(s)\Psi\to\Psi$ as $s\downarrow0$ for every $\Psi$ in (5).

> ⟨2⟩1. It suffices to treat $\Psi=X\Psi_1$ with $X\in\mathfrak P$ and $\Psi_1$ of the form (5). **Proof.** $W(s)$ commutes with $W(s_0)$ and fixes $\Omega$.
>
> ⟨2⟩2. $\|(1-W(s))X\Psi_1\|^2=\sum_{a=0}^2c_a\,\varphi(\mathbf G_a)$ with $c=(1,-2,1)$. Here $\mathbf G_a$ has the rows $X^*$ and $X$ at distance $as$ in the middle, the rows of $\Psi_1$ and their adjoints outside, and empty rows at both ends. They bring all $\mathbf G_a$ to one height $2t'$ (in units of $n$), with height at least one at each end. **Proof.** Expand the square and use $W\Omega=\Omega$.
>
> ⟨2⟩3. The double of $\sum_ac_a\mathbf G_a$ on the $n$-ring tends to zero in norm as $n\to\mathcal U$ and then $s\downarrow0$. **Proof.** By Lemma 5(iii) the limit in $n$ is $\sum_{a,b}c_ac_bR_{ab}(s)$. In $R_{ab}(s)$ the rows on the half ring to the right of $X^*$ are displaced by $as$, and the mirror rows by $bs$. For small $s$ only rows whose depths agree at $s=0$ can change their order. Rows on one side keep their order among themselves, and rows on opposite sides commute at $s=0$, since the marks commute at each $n$. So $R_{ab}(s)=B_{ab}(s)e^{-D}$, where the uniformly bounded $B_{ab}(s)$ tend strongly to one operator $B$ for all $a,b$. As $e^{-D}$ is compact, $R_{ab}(s)\to Be^{-D}$ in norm. Finally $\sum_{a,b}c_ac_b=0$.
>
> ⟨2⟩4. QED. **Proof.** (6) for the array $\sum_ac_a\mathbf G_a$.

⟨1⟩2. (i) holds. **Proof.** The set (5) is invariant under $\mathfrak P$ and $W$. By ⟨1⟩1 the semigroup of positive contractions is strongly continuous at $0$ on $\mathcal K$, and it extends from dyadic to real $s$.

⟨1⟩3. Let $\Psi$ be as in (5) with $\|Z_i\|\le1$, $s_0=b>0$ and total time $t$, and let $0\le A\le1$ in $\mathfrak P$. Then $\langle\Psi,A\Psi\rangle\le e^{t\kappa}\big(\operatorname{Tr}e^{-2bD}\hat A\big)^{1/2}$ with $\kappa=\lim_{\mathcal U}\kappa_n$. **Proof.** Apply (6) to the array of height $2tn$. In its double the insertion $A_n\otimes A_n^{\rm r}$ stands in the middle, with an interval of length $b$ free of rows on each side. So the double is a product of contractions and the factor $e^{-bD_n}(A_n\otimes A_n^{\rm r})e^{-bD_n}$. The norm of this factor is at most $\operatorname{Tr}e^{-2bD_n}(A_n\otimes A_n^{\rm r})\le\operatorname{Tr}e^{-2bD_n}A_n$, because $A_n$ and $A_n^{\rm r}$ are commuting positive contractions. This tends to $\operatorname{Tr}e^{-2bD}\hat A$ by the trace-norm convergence of the heat at time $2b$ and the weak convergence to $\hat A$.

⟨1⟩4. $\hat X\mapsto X|_{\mathcal K}$ is a well-defined star homomorphism $\rho$, and it is strongly continuous on bounded sets.

> ⟨2⟩1. For a finite sum $\Psi=\sum_{i\le r}c_i\Psi_i$ of vectors as in ⟨1⟩3 there are $C,b>0$ with $\langle\Psi,A\Psi\rangle\le C(\operatorname{Tr}e^{-2bD}\hat A)^{1/2}$ for all $0\le A\le1$ in $\mathfrak P$. **Proof.** $\langle\Psi,A\Psi\rangle\le r\sum_i|c_i|^2\langle\Psi_i,A\Psi_i\rangle$. Take the least $b_i$.
>
> ⟨2⟩2. Such $\Psi$ are dense in $\mathcal K$. **Proof.** ⟨1⟩1 with $W(b)\Psi$, $b\downarrow0$.
>
> ⟨2⟩3. If $\hat X=0$ then $X|_{\mathcal K}=0$. **Proof.** Take $A=X^*X/\|X\|^2$ in ⟨2⟩1, and ⟨2⟩2.
>
> ⟨2⟩4. QED. **Proof.** Let $x_i=\hat X_i\to0$ strongly with $\|x_i\|\le1$. The positive contraction $x_i^*x_i$ of the quotient algebra $\hat{\mathfrak P}$ has a lift $0\le A_i\le1$ in $\mathfrak P$. Then $\|\rho(x_i)\Psi\|^2=\langle\Psi,A_i\Psi\rangle\le C(\operatorname{Tr}e^{-2bD}x_i^*x_i)^{1/2}\to0$ for the $\Psi$ of ⟨2⟩1, and $\|\rho(x_i)\|\le1$.

⟨1⟩5. QED. **Proof.** By ⟨1⟩4 and Kaplansky's theorem $\rho$ extends to a normal unital star homomorphism $\iota$ of $M_{\rm ring}$. Its image is a von Neumann algebra and equals $M_{\rm pl}$. Uniqueness is density. Since $e^{-D}$ is faithful, $\pi_\psi(\mathfrak P)''$ is $M_{\rm ring}$ by Lemma 5(i), and the bound is (3) for $\mathfrak A=\mathfrak P$, as $\varphi(X)=\langle\Omega,X\Omega\rangle$. ∎

## 4. Scope of the map

- **One time.** $\iota$ is a map of algebras at one time cut. On the ring and on the plane the marks also have positive-time semigroups $e^{-sD}$ and $e^{-sH}$, from the same rows of faces. TC10 does not say that $\iota$ intertwines anything that involves them. For products at different positive times only (6) is available.
- **Which marks.** TC10 concerns $\mathfrak P$ only. $\mathfrak P$ may consist of families with scalar limits. No rule is shown here to have more. TC8 concerns all families, on spaces that need not have finite energy.
- **Where.** Marks on half of the reference ring or on a smaller arc. No statement is made for larger arcs.
- **Neutral marks.** All marks here have trivial side object. No map of charged coupons is given.
- **Kernel.** Injectivity is not shown. See [TC12](real-time.md#3-the-kernel) for its form under a further hypothesis.
- **Choices.** The spaces and maps depend on $\mathcal U$, on the chosen plane vacua and on the ultrafilter in $l$.
