# What does an exact return say about one vacuum?

*22 December 2026. PR152.1–152.3, by Claude Opus 5.6. The verdict on this edition is in the [guide](README.md). [Averages over scales](scale.md)*

**Question.** Block $s$ cells, integrate out what does not fit in one cell, and call the result a cell again. For which fusion categories does such a step exist on one fixed finite site? What does an exact return under it say about the equal-time correlations of a vacuum, and about an average over scales?

**Answer.** On a site containing every simple object, blockwise returns exist for every unitary fusion category and keep every puncture. If some dimension is irrational, none of them is multiplicative on two coarse cells. At fixed category, site and block size the failure is bounded below.

Separately, for any category, take a clustering translation-invariant vacuum that returns exactly under a local return. The vacuum information shared by two half-lines is the same at every gap $g\ge g_*$, and it is either zero or infinite. The same dichotomy holds for almost every clustering member of a scale-invariant law, and for every clustering member of a minimal invariant compact set. For blockwise returns, a vacuum of this kind with correlations across a gap of one cell has unbounded block entropy.

**Scope.** These are statements about equal-time vacuum expectations and exact returns. No dynamics enters.

## 0. Setting

$\mathcal C$ is a unitary fusion category with the spherical trace $\operatorname{Tr}$ of [A1 (S)](../../annulus-lattice.md#1-setting), and $0\ne Y\in\mathcal C$. For integers $a<b$ put $\mathfrak A_{[a,b)}=\operatorname{End}(Y^{\otimes(b-a)})$ on the cells $a,\dots,b-1$, with inclusions $x\mapsto1\otimes x\otimes1$. Let $\mathfrak A$ be the C\*-inductive limit over all intervals and $\tau$ the shift by one cell. Algebras of disjoint intervals commute. For infinite intervals take norm closures. All these algebras are approximately finite-dimensional, so their tensor products have one C\*-norm.

**Local return.** Fix an integer $s\ge2$. Widths, buffers and gaps are integer numbers of cells. A *local return* of width $c\ge0$ and buffer $g_1\ge0$ is a unital completely positive map $j:\mathfrak A\to\mathfrak A$ with

- (R1) $j\tau=\tau^sj$,
- (R2) $j(\mathfrak A_{[a,b)})\subset\mathfrak A_{[sa-c,\,sb+c)}$,
- (R3) $j(xy)=j(x)j(y)$ whenever $x\in\mathfrak A_{[a,b)}$, $y\in\mathfrak A_{[a',b')}$ and $a'-b\ge g_1$.

It takes an observable of the coarse variables to the fine observable with the same expectation. On states the step is $R\omega=\omega\circ j$. (R3) says that separate blocks are integrated out separately. It does not say that $j$ is multiplicative on one block. The width leaves room for supports that spread by at most $c$ cells across a cut.

Let $g_*$, the *minimum gap*, be the least integer with $g_*\ge\max(1,g_1)$ and $(s-1)g_*>2c$. For blockwise returns $c=g_1=0$ and $g_*=1$.

## 1. Admissible returns exist for every category

**Inputs.** $\mathcal C$, $Y$, $s$ as above. For $p\in\operatorname{Irr}Z(\mathcal C)$ use the ring spaces $K_p(n)=\operatorname{Hom}(Fp,Y^{\otimes n})$ and the bend $L$ of [A1](../../annulus-lattice.md#2-results). An *admissible family* is a finite list $w_i\in\operatorname{Hom}(Y^{\otimes s},Y)$ with $\sum_iw_i^*w_i=1$. Write $z^I_v$ for the central projection of $\mathfrak A_I$ onto total charge $v\in\operatorname{Irr}\mathcal C$. The category is *integral* if every $d_x\in\mathbb Z$.

**Output PR152.1.** *(i) An admissible family exists if and only if every simple summand of $Y^{\otimes s}$ is a summand of $Y$. In particular it exists for every $\mathcal C$ if $Y$ contains every simple object.*

*(ii) An admissible family defines a local return with $c=g_1=0$ by*
$$
 j(x)=\sum_{i_1,\dots,i_n}W_i^*\,x\,W_i,\qquad W_i=w_{i_1}\otimes\cdots\otimes w_{i_n},\quad x\in\operatorname{End}(Y^{\otimes n}),
$$
*placed on the blocks. It satisfies $j(x\otimes y)=j(x)\otimes j(y)$ and $j(z_v^{[a,b)})=z_v^{[sa,sb)}$. On rings $\rho\mapsto\sum_iW_i\rho W_i^*$ is a trace-preserving channel from operators on $K_p(sn)$ to operators on $K_p(n)$, for every $p$. It carries conjugation by $L^s$ to conjugation by $L$.*

*(iii) Let $Y=\bigoplus_{z\in\operatorname{Irr}\mathcal C}z$ and let $\mathfrak D_{[a,b)}\subset\mathfrak A_{[a,b)}$ be the operators commuting with the label of every cell. There is an admissible family for which $j$ restricts to an injective unital star homomorphism $j_s:\mathfrak D\to\mathfrak D$. The map $j_s$ does not depend on the choices made, and $j_sj_t=j_{st}$ for all $s,t\ge2$.*

*(iv) Let $Y$ contain every simple object and let $\mathcal C$ be nonintegral. There is $\varepsilon=\varepsilon(\mathcal C,Y,s)>0$ such that for every admissible family some unitary $u\in\operatorname{End}(Y\otimes Y)$ has $\|1-j(u)^*j(u)\|\ge\varepsilon$.*

**⟨1⟩1.** (i) holds.

**Proof.** If $\sum_iw_i^*w_i=1$ and $v$ is a simple summand with isometry $q:v\to Y^{\otimes s}$, then $\sum_i(w_iq)^*(w_iq)=1_v$, so some $w_iq:v\to Y$ is nonzero. Conversely decompose $1_{Y^{\otimes s}}=\sum_\alpha q_\alpha q_\alpha^*$ with isometries $q_\alpha:v_\alpha\to Y^{\otimes s}$ from simple objects, choose isometries $u_\alpha:v_\alpha\to Y$ and put $w_\alpha=u_\alpha q_\alpha^*$.

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** $j$ is well defined on $\mathfrak A$, unital and completely positive, multiplicative over tensor products, and satisfies (R1)–(R3) with $c=g_1=0$.
>
> **Proof.** The interchange law gives $\sum_iW_i^*W_i=1$ and $j(x\otimes y)=j(x)\otimes j(y)$. With $y=1$ this is compatibility with the inclusions, so the contractions $j$ extend to the limit. (R1), (R2) follow from the placement. For $x,y$ on disjoint intervals with $a'\ge b$, $xy=x\otimes1\otimes y$ gives (R3).
>
> **⟨2⟩2.** $j(z_v)=z_v$ on the corresponding block interval.
>
> **Proof.** $W_i$ is a morphism of $\mathcal C$, so $z_vW_i=W_iz_v$, where each side uses the projection of its own object. Sum $W_i^*z_vW_i=W_i^*W_iz_v$.
>
> **⟨2⟩3.** The statement on rings holds.
>
> **Proof.** Postcomposition with $W_i$ maps $K_p(sn)$ to $K_p(n)$, its adjoint is postcomposition with $W_i^*$ by the trace inner product and $\sum W_i^*W_i=1$. This gives a trace-preserving channel. For $f\in\operatorname{Hom}(a,Y^{\otimes s}\otimes V)$, $T:V\to V'$ and $w:Y^{\otimes s}\to Y$ one has $L_Y((w\otimes T)f)=(T\otimes w)L_{Y^{\otimes s}}f$. This is A1 item 2 for the endomorphisms of $Y^{\otimes s}\oplus Y$ and $V\oplus V'$ with these off-diagonal entries. A1 item 3 gives $L_{Y^{\otimes s}}=L_Y^s$. So $LW_i=W_{i'}L^s$, with $i'$ the cyclically moved list, and the sum is over all lists.
>
> **⟨2⟩QED.** These are the assertions of (ii).

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** For each $z$ choose $w_{z,\alpha}\in\operatorname{Hom}(Y^{\otimes s},z)$ with $w_{z,\alpha}w_{z,\beta}^*=\delta_{\alpha\beta}1_z$ and $\sum_{z,\alpha}w_{z,\alpha}^*w_{z,\alpha}=1$, each supported on a single word of cell labels. Composed with $z\subset Y$ they form an admissible family. Every $z$ occurs.
>
> **Proof.** Decompose each summand $x_1\otimes\cdots\otimes x_s$ of $Y^{\otimes s}$ separately. Since $1\subset Y$, the word $z,1,\dots,1$ contains $z$.
>
> **⟨2⟩2.** $j$ is a unital injective star homomorphism of $\mathfrak D$ into $\mathfrak D$.
>
> **Proof.** Let $x\in\mathfrak D$ on $n$ cells have the component $x_{\mathbf z}\in\operatorname{End}(z_1\otimes\cdots\otimes z_n)$ at the word $\mathbf z$. Then $j(x)=\sum_{\mathbf z,\boldsymbol\alpha}W_{\mathbf z\boldsymbol\alpha}^*x_{\mathbf z}W_{\mathbf z\boldsymbol\alpha}$ and $W_{\mathbf z\boldsymbol\alpha}W_{\mathbf z'\boldsymbol\alpha'}^*=\delta\,\delta\,1$. So $j(x)j(y)=j(xy)$, and $W_{\mathbf z\boldsymbol\alpha}j(x)W_{\mathbf z\boldsymbol\alpha}^*=x_{\mathbf z}$ gives injectivity. The same fine word stands on both sides of each term, so $j(x)\in\mathfrak D$.
>
> **⟨2⟩3.** $j$ is independent of the choices and $j_sj_t=j_{st}$.
>
> **Proof.** The maps $W_{\mathbf z\boldsymbol\alpha}$ identify $Y^{\otimes sn}$ with $\bigoplus_{\mathbf z}(z_1\otimes\cdots\otimes z_n)\otimes\bigotimes_k\operatorname{Hom}(z_k,Y^{\otimes s})$, and $j(x)$ is $x_{\mathbf z}\otimes1$. A change of basis of the multiplicity spaces commutes with it. Give $\operatorname{Hom}(z,V)$, for simple $z$, the inner product with $\langle q,q'\rangle1_z=q^*q'$. For these inner products composition of morphisms gives a unitary $\bigoplus_{\mathbf y}\operatorname{Hom}(z,y_1\otimes\cdots\otimes y_t)\otimes\bigotimes_k\operatorname{Hom}(y_k,Y^{\otimes s})\to\operatorname{Hom}(z,Y^{\otimes st})$, so both sides of the last equation are $x_{\mathbf z}\otimes1$.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–3.

**⟨1⟩4.** (iv) holds.

> **⟨2⟩1.** For no admissible family is $j$ multiplicative on $\operatorname{End}(Y\otimes Y)$.
>
> **Proof.** Suppose it is. Then it is multiplicative on $\operatorname{End}(Y)$, since $j(x\otimes1)=j(x)\otimes1$. By ⟨1⟩2 it satisfies (L) for one plus one cells and (Q) for one and two cells of [K1](../../kinematics.md#refinement-and-unital-embeddings), with $F=Y^{\otimes s}$. The necessity proof there uses only these, as stated in K1. It gives $[Y]^s=k[Y]$ with an integer $k\ge1$. By Proposition A′ there the one-type scheme $Y\mapsto Y^{\otimes s}$ has a refinement. This contradicts [K2, Theorem B (ii)](../../kinematics.md#typed-schemes-and-the-integrality-dichotomy), because some $d_x$ is irrational.
>
> **⟨2⟩2.** The maps $j$ on $\operatorname{End}(Y\otimes Y)$ from all admissible families form a continuous image of a compact set.
>
> **Proof.** Let $e_1,\dots,e_h$ be a basis of $\operatorname{Hom}(Y^{\otimes s},Y)$ orthonormal for $\operatorname{Tr}(e_a^*e_b)$. Write $w_i=\sum_aM_{ia}e_a$ and $G=M^*M\ge0$. Then $\sum_{ab}G_{ab}e_a^*e_b=1$ and
> $$j(x)=\sum G_{ab}G_{a'b'}(e_a\otimes e_{a'})^*x(e_b\otimes e_{b'}).$$
> So $j$ depends on $G$ alone. The trace of the constraint is $\operatorname{tr}G=\operatorname{Tr}(1_{Y^{\otimes s}})$. Hence the set of $G$ is closed and bounded.
>
> **⟨2⟩3.** $\delta(j)=\max_u\|1-j(u)^*j(u)\|$ over unitaries $u\in\operatorname{End}(Y\otimes Y)$ is continuous in $G$ and vanishes only if $j$ is multiplicative.
>
> **Proof.** The maximum of a jointly continuous function over a compact group is continuous. If $\delta(j)=0$, then $j(u^*u)=j(u)^*j(u)$ and, for $u^*$, $j(uu^*)=j(u)j(u)^*$. So every unitary lies in the [multiplicative domain](#references) of $j$, which is an algebra on which $j$ is multiplicative, and unitaries span.
>
> **⟨2⟩QED.** By ⟨2⟩1 and ⟨2⟩3 the continuous function $\delta$ is positive on the compact set of ⟨2⟩2. Let $\varepsilon$ be its minimum.

**⟨1⟩QED.** Steps 1–4.

**Reading.** For fixed $\mathcal C,Y,s$, with $Y$ of full support and $\mathcal C$ nonintegral, the largest defect $\|1-j(u)^*j(u)\|$ over unitaries on two coarse cells has one positive lower bound for all block Kraus families of PR152.1. The bound applies at every repetition with the same $Y$ and $s$, even if the family changes. It may depend on $s$. It is a statement about the map. It does not say that a given state shows the defect, and it does not cover general local returns, positive width or sites without full support.

The marked return (R) of [RT1](../transfer-readout/return.md#1-the-data-and-their-generator) asks for probe embeddings that are star homomorphisms. For nonintegral $\mathcal C$, charge-preserving blocks on a finite full-support site give no such embedding of all words. By (iii) the operators that commute with every cell label are a canonical smaller choice for every $\mathcal C$. They contain every projection onto the total charge of an interval. They act on the fusion multiplicities within a word of labels and do not change the labels.

By (ii) every return of this class preserves each interval charge projection exactly. So in an exactly returned vacuum the law of the total charge of $s^kn$ cells is the same for all $k$. [K5](../../intervals.md#k5-result-a-warning-sharp-interval-charge-obstructs-haag-dual-factors) is a comparison for coherent embeddings with sharp charge. Its hypotheses are not verified here.

## 2. Zero or infinity

**Inputs.** A local return $j$ as in §0 with its $g_*$. $S_\tau$ is the weak\*-compact metrizable space of $\tau$-invariant states of $\mathfrak A$. For $\omega\in S_\tau$ and $g\ge0$ let $\varphi_\omega,\psi_\omega$ be the states on $\mathfrak B_g=\mathfrak A_{(-\infty,0)}\otimes\mathfrak A_{[g,\infty)}$ with
$$
 \varphi_\omega(x\otimes y)=\omega(xy),\qquad \psi_\omega(x\otimes y)=\omega(x)\omega(y).
$$
Put $n_\omega(g)=\|\varphi_\omega-\psi_\omega\|$ and
$$
 i_\omega(g)=\sup_{a,b}S\big(\varphi_\omega\,\|\,\psi_\omega\big)\Big|_{\mathfrak A_{[-a,0)}\otimes\mathfrak A_{[g,g+b)}}\in[0,\infty],
$$
where $S(\varphi\|\psi)=\operatorname{tr}\rho_\varphi(\log\rho_\varphi-\log\rho_\psi)$ on a finite-dimensional algebra. Call $\omega$ *clustering* if for every interval $I$ and $x\in\mathfrak A_I$
$$
 \lim_{g\to\infty}\ \sup\{|\omega(xy)-\omega(x)\omega(y)|:\ y\in\mathfrak A_{[g,\infty)},\ \|y\|\le1\}=0 .        \tag{Cl}
$$

**Output PR152.2.** *(0) Every factor state, in particular every pure state, is clustering.*

*(i) Let $\omega\in S_\tau$ be clustering with $\omega\circ j=\omega$. Then $i_\omega(g)$ has one value for all $g\ge g_*$, and this value is $0$ or $\infty$. If it is $0$, then $\omega(xy)=\omega(x)\omega(y)$ for all $x\in\mathfrak A_{(-\infty,0)}$, $y\in\mathfrak A_{[g_*,\infty)}$.*

*(ii) Let $\mu$ be a Borel probability on $S_\tau$ with $R_*\mu=\mu$. For $\mu$-almost every $\omega$ the numbers $i_\omega(g)$ and $n_\omega(g)$ do not depend on $g\ge g_*$. For $\mu$-almost every clustering $\omega$ the conclusion of (i) holds, although $\omega$ itself need not return.*

*(iii) Every nonempty compact $\Omega\subset S_\tau$ with $R\Omega\subset\Omega$ contains a nonempty minimal one. The conclusion of (i) holds for every clustering member of a minimal one.*

**⟨1⟩1.** (0) holds.

**Proof.** Let $\pi$ be the GNS representation. An element of $\bigcap_g\pi(\mathfrak A_{[g,\infty)})''$ commutes with $\pi(\mathfrak A_{[a,b)})$ for all $a<b$ and lies in $\pi(\mathfrak A)''$, so it is a scalar for a factor state. For $x\in\mathfrak A_I$ the functional $T\mapsto\langle\pi(x^*)\Omega,T\Omega\rangle-\omega(x)\langle\Omega,T\Omega\rangle$ is $\sigma$-weakly continuous and vanishes on scalars. The unit balls of the decreasing algebras $\pi(\mathfrak A_{[g,\infty)})''$ are $\sigma$-weakly compact and intersect in the scalars of modulus at most one. So its supremum on them tends to zero.

**⟨1⟩2.** $n_\omega$ and $i_\omega$ do not increase with $g$. For $g\ge g_*$
$$
 n_{R\omega}(g)\le n_\omega(sg-2c)\le n_\omega(g),\qquad i_{R\omega}(g)\le i_\omega(sg-2c)\le i_\omega(g),\qquad sg-2c\ge g+1. \tag{1}
$$

> **⟨2⟩1.** Monotonicity in $g$ and the last inequality hold.
>
> **Proof.** Restrict to subalgebras. $(s-1)g>2c$ is an inequality of integers.
>
> **⟨2⟩2.** On $\mathfrak A_{[-a,0)}\otimes\mathfrak A_{[g,g+b)}$ one has $\varphi_{R\omega}=\varphi'\circ(j\otimes j)$ and $\psi_{R\omega}=\psi'\circ(j\otimes j)$, with $\varphi',\psi'$ the states $x\otimes y\mapsto\omega(xy),\ \omega(x)\omega(y)$ on $\mathfrak A_{[-sa-c,c)}\otimes\mathfrak A_{[sg-c,\,s(g+b)+c)}$.
>
> **Proof.** (R2) gives the ranges. As $g\ge g_1$, (R3) gives $\omega(j(xy))=\omega(j(x)j(y))$.
>
> **⟨2⟩QED.** $j\otimes j$ is unital and completely positive, so it does not increase the norm of a difference of functionals or the relative entropy ([monotonicity](#references)). By $\tau$-invariance of $\omega$ shift by $-c$. The shifted intervals are $[-sa-2c,0)$ and $[sg-2c,s(g+b))$. Take suprema.

**⟨1⟩3.** If $i_\omega(g)<\infty$, there is a normal functional on $M\bar\otimes N$ with values $\varphi_\omega(x\otimes y)$, where $M$ and $N$ are the von Neumann algebras generated by $\mathfrak A_{(-\infty,0)}$ and $\mathfrak A_{[g,\infty)}$ in the GNS representations of the restrictions of $\omega$.

> **⟨2⟩1.** For every $e\in\mathfrak B_g$ with $0\le e\le1$ and $0<\psi_\omega(e)<1$ one has $\varphi_\omega(e)\log(1/\psi_\omega(e))\le i_\omega(g)+\log2$. If $\psi_\omega(e)=0$ then $\varphi_\omega(e)=0$.
>
> **Proof.** First let $e$ lie in one of the finite algebras. The relative entropy decreases under the unital positive map $\mathbb C^2\to\mathfrak B_g$, $(\lambda,\lambda')\mapsto\lambda e+\lambda'(1-e)$. With $p=\varphi_\omega(e)$, $q=\psi_\omega(e)$ this gives $p\log\frac pq+(1-p)\log\frac{1-p}{1-q}\le i_\omega(g)$. Drop $(1-p)\log\frac1{1-q}\ge0$ and use $-p\log p-(1-p)\log(1-p)\le\log2$. The case $q=0$ follows from finiteness. In general approximate $e$ in norm by such elements. If $\psi_\omega(e)=0$, apply the inequality to approximants, whose $\psi_\omega$ tends to zero.
>
> **⟨2⟩2.** In the bidual $\mathfrak B_g^{**}$ the support of $\varphi_\omega$ lies under that of $\psi_\omega$.
>
> **Proof.** Let $q$ be one minus the support of $\psi_\omega$. By [Kaplansky's theorem](#references) for the self-adjoint unit ball there are self-adjoint contractions $h_\iota\in\mathfrak B_g$ converging strongly to $2q-1$. Put $e_\iota=(1+h_\iota)/2$. Then $0\le e_\iota\le1$ and $e_\iota\to q$ strongly. Then $\psi_\omega(e_\iota)\to0$, so $\varphi_\omega(e_\iota)\to0$ by ⟨2⟩1, and $\varphi_\omega(q)=0$.
>
> **⟨2⟩QED.** The support of $\psi_\omega$ lies under its central support $z$, and $\mathfrak B_g^{**}z$ is the von Neumann algebra generated in the GNS representation of $\psi_\omega$. So $\varphi_\omega$ is a normal functional of that algebra. The GNS representation of a product state is the tensor product of those of the factors ([reference](#references)), and it generates $M\bar\otimes N$.

**⟨1⟩4.** If $\omega\in S_\tau$ is clustering and $i_\omega(g_0)<\infty$ for some $g_0$, then $n_\omega(g)\to0$ as $g\to\infty$.

> **⟨2⟩1.** Use ⟨1⟩3 at $g_0$. Let $N_g\subset N$ be generated by $\mathfrak A_{[g,\infty)}$ in the same representation, $g\ge g_0$. Then $\bigcap_gN_g=\mathbb C$.
>
> **Proof.** Let $T$ be in the intersection and $x,z\in\mathfrak A_{[g_0,m)}$. For $g\ge m$ choose by [Kaplansky's theorem](#references) a net $y_\iota\in\mathfrak A_{[g,\infty)}$ with $\|y_\iota\|\le\|T\|$ and $y_\iota\to T$ weakly. Since $y_\iota$ commutes with $z$, $\langle x\Omega,y_\iota z\Omega\rangle=\omega(x^*zy_\iota)$. This differs from $\omega(x^*z)\omega(y_\iota)$ by at most $\|T\|$ times the supremum in (Cl) for $x^*z$. Take the limit in $\iota$, then $g\to\infty$. The result is $\langle x\Omega,Tz\Omega\rangle=\langle x\Omega,z\Omega\rangle\langle\Omega,T\Omega\rangle$ on a dense set.
>
> **⟨2⟩2.** $\bigcap_g(M\bar\otimes N_g)=M\otimes\mathbb C$.
>
> **Proof.** By the [commutation theorem for tensor products](#references) the commutant of $M\bar\otimes N_g$ is $M'\bar\otimes N_g'$. The commutant of the intersection is the von Neumann algebra generated by these. It contains $M'\otimes1$ and $1\otimes N_g'$ for all $g$, so it is $M'\bar\otimes\big(\bigvee_gN_g'\big)$, and $\bigvee_gN_g'=(\bigcap_gN_g)'=B(H_N)$ by ⟨2⟩1. Take commutants again.
>
> **⟨2⟩3.** Let $f$ be the normal functional on $M\bar\otimes N$ extending $\varphi_\omega-\psi_\omega$. The supremum of $|f|$ on the unit ball of $M\bar\otimes N_g$ tends to zero.
>
> **Proof.** These balls are $\sigma$-weakly compact, decrease with $g$ and intersect in the unit ball of $M\otimes\mathbb C$ by ⟨2⟩2. There $f(m\otimes1)=0$, since $\varphi_\omega$ and $\psi_\omega$ agree on $x\otimes1$ and $f$ is normal. If the suprema did not tend to zero, a limit point of near-maximisers would contradict this.
>
> **⟨2⟩QED.** The unit ball of $\mathfrak B_g$ maps into that of $M\bar\otimes N_g$, so $n_\omega(g)$ is bounded by the supremum in ⟨2⟩3.

**⟨1⟩5.** If $\omega\in S_\tau$ is clustering and both $n_\omega$ and $i_\omega$ are constant on $g\ge g_*$, then the conclusion of (i) holds.

**Proof.** Let the constant value of $i_\omega$ be finite. By ⟨1⟩4 the constant value of $n_\omega$ is zero. So $\varphi_\omega=\psi_\omega$ on $\mathfrak B_{g_*}$, which is the factorisation, and $i_\omega(g_*)=0$.

**⟨1⟩6.** (i) holds.

**Proof.** With $R\omega=\omega$ all terms in (1) are equal. Iterating $g\mapsto sg-2c\ge g+1$ from $g_*$ gives an unbounded sequence on which $n_\omega$ and $i_\omega$ are constant. They are monotone, so they are constant on $g\ge g_*$. Use ⟨1⟩5.

**⟨1⟩7.** (ii) holds.

**Proof.** $R$ is weak\*-continuous and maps $S_\tau$ to itself by (R1). $n_\omega(g)$ is a supremum of continuous functions of $\omega$. $i_\omega(g)$ is one of lower semicontinuous functions. Both are Borel. Fix $g\ge g_*$ and let $h(\omega)=\arctan i_\omega(g)$, or $n_\omega(g)$. By (1) $h\circ R\le h$, and $\int h\circ R\,d\mu=\int h\,d\mu<\infty$. So $h\circ R=h$ almost everywhere, and by (1) $i_\omega(sg-2c)=i_\omega(g)$ almost everywhere, and likewise for $n_\omega$. Do this for all integers $g\ge g_*$. As in ⟨1⟩6 both are constant. Use ⟨1⟩5.

**⟨1⟩8.** (iii) holds.

**Proof.** Zorn's lemma and compactness give a minimal nonempty compact $\Omega_0$ with $R\Omega_0\subset\Omega_0$. For $t\ge0$ and $g\ge g_*$ the set $\{\omega\in\Omega_0:i_\omega(g)\le t\}$ is closed by lower semicontinuity and mapped into itself by (1). So it is empty or $\Omega_0$, and $i_\omega(g)$ has the same value for all $\omega\in\Omega_0$. The same holds for $n_\omega(g)$. Then $i_{R\omega}(g)=i_\omega(g)$, and (1) gives constancy in $g$ as in ⟨1⟩6. Use ⟨1⟩5.

**⟨1⟩QED.** Steps 1 and 6–8.

**What (ii) and (iii) add to (i).** No member is assumed to return. A cycle or a slow drift through different vacua is allowed. For almost every clustering member of an $R$-invariant law, and for every clustering member of a minimal set, either the information is infinite at every gap $g\ge g_*$ or the two half-lines factorise at every such gap. In the factorising case, no factorisation at smaller gaps follows. Nothing is claimed for the exceptional null set, for members that are not clustering, or for the barycentre of the law.

**Comparison with other work.** Verstraete et al. study an exact blocking of translation-invariant matrix product states, up to unitaries on the blocks, and discuss a classification of the fixed points ([reference](#references), pp. 1–3). The setting differs. Here $j$ may be non-multiplicative, no bond dimension is assumed, and members of a law are treated. [PR126 P3–P4](../rg/physical.md) bounds comparisons with a fixed ancestor for a Hamiltonian with joint gap, heat growth and preparation, under product-pullback hypotheses on the maps and, in P4, an energy comparison at each step. Neither result is used here, and PR152.2 does not reproduce their bounds. We make no claim of priority.

## 3. Block entropy of an exactly returned vacuum

**Inputs.** A blockwise local return ($c=g_1=0$), for instance one of PR152.1, and $\omega\in S_\tau$. Let $\rho_n\in\operatorname{End}(Y^{\otimes n})$ be the density with $\omega(x)=\operatorname{Tr}(\rho_nx)$ for the spherical trace, and $s_\omega(n)=-\operatorname{Tr}\rho_n\log\rho_n$. On the block of charge $v$ this contains the term $\log d_v$.

**Output PR152.3.** *$s_\omega$ is nonnegative, nondecreasing and concave in $n$, and $i_\omega(0)\le\sup_ns_\omega(n)$. If $\omega$ is clustering, returns exactly and has some correlation across a gap of one cell, then $s_\omega(s^k)\to\infty$. Equivalently, the sum of the nonnegative increments $\sum_{k\ge0}\big(s_\omega(s^{k+1})-s_\omega(s^k)\big)$ diverges.*

**⟨1⟩1.** $s_\omega\ge0$.

**Proof.** A minimal projection in the block $v$ has spherical trace $d_v\ge1$, and $\operatorname{Tr}\rho_n=1$. So every eigenvalue of $\rho_n$ is at most one.

**⟨1⟩2.** For consecutive intervals $A,B,C$ the numbers $I(A{:}B)=s(A)+s(B)-s(AB)$ satisfy $I(A{:}BC)\ge I(A{:}B)\ge0$.

**Proof.** $I(A{:}BC)$ is the relative entropy of $\rho_{ABC}$ and $\rho_A\otimes\rho_{BC}$ in $\operatorname{End}(Y^{\otimes ABC})$, because $\log(\rho_A\otimes\rho_{BC})=\log\rho_A\otimes1+1\otimes\log\rho_{BC}$ on the support. Restriction to $\operatorname{End}(Y^{\otimes AB})\otimes1$ is the right partial spherical trace on densities. It gives $\rho_{AB}$ and $\rho_A\otimes\rho_B$. Relative entropy does not increase.

**⟨1⟩3.** $s_\omega$ is concave and nondecreasing.

**Proof.** Take $|A|=|C|=1$, $|B|=n\ge0$ in ⟨1⟩2, with $s(0)=0$. Then $2s(n+1)\ge s(n)+s(n+2)$. A concave sequence bounded below is nondecreasing.

**⟨1⟩4.** $i_\omega(0)\le\sup_ns_\omega(n)$.

**Proof.** For $A=[-a,0)$, $B=[0,b)$ the map $x\otimes y\mapsto xy$ embeds $\mathfrak A_A\otimes\mathfrak A_B$ in $\mathfrak A_{A\cup B}$, and the two states of §2 are the restrictions of those of $\rho_{AB}$ and $\rho_A\otimes\rho_B$. So their relative entropy is at most $I(A{:}B)=s(a)+s(b)-s(a+b)\le s(a)$ by ⟨1⟩3.

**⟨1⟩QED.** If $\sup s_\omega<\infty$, then $i_\omega(1)\le i_\omega(0)<\infty$, and PR152.2(i) with $g_*=1$ excludes a correlation across one cell. So $s_\omega$ is unbounded, and it is monotone by ⟨1⟩3. The sum telescopes.

**Reading.** Suppose a construction gives a clustering vacuum that returns exactly under a blockwise return, together with a bound on the displayed sum. Then its two half-lines factorise across every gap of at least one cell. Correlations between adjacent cells remain possible. The increments are differences of block entropies for the spherical trace. A return need not come with a discarded subsystem whose entropy is the increment, so we do not call the sum the entropy lost by the channel. Nothing follows for approximate returns, for contraction arguments with other errors, or for the dynamics. The defect in PR152.1(iv) is a different quantity.

## Diagnostics and limits

- **Infinity is not excluded.** The hypotheses give no contradiction in that case. We do not prove a continuum version. It would need a definition of the information for infinite-dimensional cell algebras and its own normality argument.
- **What is not shown.** That the infinite alternative occurs on a finite site with one of the returns of PR152.1 and with charged long-range correlations. That a vacuum without correlations beyond the gap has trivial dynamics.
- **Zero occurs, and clustering is needed, for every nontrivial $\mathcal C$.** Take the $j$ of PR152.1(iii) and $\mathcal D=\sum_zd_z^2$. The product state with every cell in the label $1$ returns. So does the product state with cell density $\sum_z(d_z/\mathcal D)1_z$, because $\sum_{x_1,\dots,x_s}\prod_id_{x_i}\dim\operatorname{Hom}(z,x_1\cdots x_s)=d_z\mathcal D^{s-1}$. Here $\operatorname{Tr}(d_z1_z)=d_z^2$. Both have $i_\omega=0$. Their equal mixture returns. It has $0<i_\omega\le\log2$ at every gap, since the product of the marginals dominates half of the joint state, and the projection onto the label $1$ in one cell on each side is correlated. The mixture carries a surviving classical variable and is not clustering.
- **Approximate returns** are not covered. The argument uses equality in (1).

## References

Each item states what is used and what was opened. Original papers that were not opened are named as such.

- **Multiplicative domain.** For a unital completely positive map $E$ the elements with $E(aa^*)=E(a)E(a)^*$ and $E(a^*a)=E(a)^*E(a)$ form a C\*-algebra, the multiplicative domain. A unitary $u$ belongs to it if and only if $E(u)$ is unitary. [arXiv:1701.06205](https://arxiv.org/pdf/1701.06205#page=4), Theorems 1.1 and 1.2(2), p. 4, opened. The source there is M.-D. Choi, Illinois J. Math. 18 (1974), 565–574, not opened.
- **Monotonicity of relative entropy** under unital Schwarz maps, in particular unital completely positive maps in the Heisenberg picture. [arXiv:2210.13093](https://arxiv.org/pdf/2210.13093#page=7), Theorem 4.1, p. 7, opened. Its definition agrees with $\operatorname{tr}\rho(\log\rho-\log\sigma)$ for strictly positive matrices, p. 6. The original papers are G. Lindblad, Commun. Math. Phys. 40 (1975), 147–151, and A. Uhlmann, Commun. Math. Phys. 54 (1977), 21–32, not opened.
- **Tensor products.** $(M\bar\otimes N)'=M'\bar\otimes N'$, and the cyclic representation of a product state is the tensor product of the cyclic representations. [arXiv:math-ph/0107009](https://arxiv.org/pdf/math-ph/0107009#page=16), p. 16, opened. It states the theorem without proof and attributes it to Takesaki. Also stated in [arXiv:2004.02383](https://arxiv.org/pdf/2004.02383#page=4), p. 4, opened. Takesaki's book was not opened.
- **Kaplansky density**, for the unit ball and for its self-adjoint part. V. F. R. Jones, [*Von Neumann algebras* (2009)](https://math.berkeley.edu/~vfr/VonNeumann2009.pdf#page=32), Theorem 5.2.1, p. 32, opened.
- F. Verstraete, J. I. Cirac, J. I. Latorre, E. Rico, M. M. Wolf, *Renormalization-group transformations on quantum states*, Phys. Rev. Lett. 94 (2005), 140601, [arXiv:quant-ph/0410227](https://arxiv.org/pdf/quant-ph/0410227), pp. 1–3, opened. Comparison only.
- Used in textbook form without a page: approximately finite-dimensional algebras have one C\*-tensor norm, relative entropy of finite-dimensional states is nonnegative and jointly lower semicontinuous, weak\*-compactness and metrisability of the state space of a separable unital C\*-algebra, and the identification of the central support of a state in the bidual with its GNS representation.
