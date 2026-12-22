# Can the turned reading replace a microscopic speed bound?

*22 December 2026. PR149, circle part (CR1–CR5), by Claude Opus 5.6. Repaired after review. [Guide and status](README.md) · [Plane part](plane.md) · [Exact return](return.md)*

**Question.** The [PR1](../principle.md#2-a-criterion-for-any-unitary-input) chain obtains local algebras and products from a finite-range interaction and its Lieb–Robinson bound. A fixed transfer has no such interaction, and its logarithm need not be local. What replaces the bound?

**Answer.** Suppose the marked torus can also be read with space as time. Two marks separated by a gap $r$ are then separated by the smoothing operator $e^{-r\hat D}$. If the turned momentum is controlled by the turned energy, $|\hat P|\le\kappa(\hat D+K)$, one mark may be moved in imaginary Euclidean time, that is in real time, by any amount below $r/\kappa$ without meeting the other. If the words of an arc act irreducibly, this gives commutation and exchange outside a cone of speed $\kappa$ (CR1). Irreducibility follows from the separate direct cone, a simple ground and generation by all rotated marks (CR2). With the heat bound $\log\operatorname{Tr}e^{-sD}\le Cs^{-q}$ for small $s$, products on separated arcs are normal (CR3). A local energy density needs more input, namely complete commutants, a supplied density with a quadratic bound, its own turned reading and a vacuum wave law. Then the reviewed argument Q2–Q4 gives Virasoro fields and a conformal vacuum net (CR4). The turned reading is a hypothesis on the marked transfer. It is not a consequence of an exact return.

| Output | Statement | Replaces |
|---|---|---|
| CR1 | exchange relations at shifted real times, for the listed exchange pairs | the real commutation interval in L83, V3, A70 |
| CR2 | heat words of every arc prepare a dense set, irreducibility | V4 cyclicity, for a supplied circle space |
| CR3 | normal multiplication on separated arcs | the multiplication part of P2, P3 |
| CR4 | energy modes, Virasoro fields, conformal vacuum net | the smearing step of Q1 |
| CR5 | when the commutant hypothesis of CR4 holds | |

## 1. The circle data

**Data (C).** Space is the circle of circumference one, and positions are in turns. An *arc* is a nonempty open interval of length less than one. $I^c$ is the interior of the complement.

- $\mathcal H=\bigoplus_p\mathcal H_p$ is a finite sum of separable Hilbert spaces with projections $e_p$. $D=\bigoplus D_p\ge0$ has $\operatorname{Tr}e^{-sD}<\infty$ for all $s>0$, and $\ker D=\mathbb C\Omega$ with $\Omega\in\mathcal H_1$ a unit vector.
- $V(y)=e^{2\pi iyJ}$, $y\in\mathbb R$, is a strongly continuous unitary group commuting with $D$ and all $e_p$, with $V(y)\Omega=\Omega$.
- A *field arc* is an interval $I\subset\mathbb R$ of length less than one, a lift of an arc. For each a unital star algebra $\mathfrak F(I)\subset B(\mathcal H)$ of *marks* at time zero, isotone, with $V(y)\mathfrak F(I)V(y)^*=\mathfrak F(I+y)$ for $y\in\mathbb R$. The algebras of $I$ and $I+1$ may differ. $\mathfrak A(I)\subset\mathfrak F(I)$ is a unital star subalgebra, the *neutral* marks, with the same covariance, commuting with all $e_p$, and $\mathfrak A(I+1)=\mathfrak A(I)$. So it depends on the arc only. If $I$ and $J$ are disjoint on the circle then $\mathfrak A(I)$ commutes with $\mathfrak F(J)$.

An arc that carries charged marks is given with one fixed lift, and $I^c$ is lifted to one interval. Another lift of $I^c$ replaces its marks by their conjugates under $V(1)$, which commutes with $D$ and all $e_p$ and maps each $\mathfrak A(I)$ onto itself. So (Dual) and CR5 below do not depend on the lift of $I^c$. A charged exchange pair and its test (1) refer to the chosen lifts, and only a common translation of both is harmless.

For an arc $I$ an *$I$-word* is an operator $e^{-s_0D}a_1e^{-s_1D}\cdots a_ke^{-s_kD}$ with $a_i\in\mathfrak F(I)$, $s_i\ge0$ and duration $\sum s_i>0$. An *exchange pair* for field arcs $I,J$ that are disjoint on the circle is a quadruple $(a,c\,|\,c',a')$ with $a,a'\in\mathfrak F(I)$, $c,c'\in\mathfrak F(J)$ and $ac=c'a'$. For $a\in\mathfrak A(I)$ and any $c\in\mathfrak F(J)$, $(a,c\,|\,c,a)$ is one. Charged marks that exchange up to a scalar give others, with the scalar absorbed in $c'$. The channel identities of [A70.3 (3)](../../charged-spectators.md) carry a braiding matrix on the combined output. They are not of this form without a separate matching.

**Marked torus.** Let $\bar I\cap\bar J=\varnothing$, $X$ an $I$-word, $\varepsilon>0$. For $0<|\sigma|<\varepsilon$ put
$$
 F(\sigma)=\begin{cases}
 \operatorname{Tr}\big(Xe^{-\varepsilon D}\,a\,e^{-\sigma D}\,c\,e^{-(\varepsilon-\sigma)D}\big),&\sigma>0,\\[2pt]
 \operatorname{Tr}\big(Xe^{-(\varepsilon-|\sigma|)D}\,c'\,e^{-|\sigma|D}\,a'\,e^{-\varepsilon D}\big),&\sigma<0.
 \end{cases}                                                      \tag{1}
$$
This is one torus with the $I$-marks fixed and the $J$-mark at time $\sigma$ relative to $a$.

**(TC), the turned cone with constant $\kappa>0$.** *Let both gaps between $I$ and $J$ be longer than $r$. For each exchange pair, $X$ and $\varepsilon$ there are a Hilbert space $\mathcal G$, commuting self-adjoint $\hat D,\hat P$ on it, $K\ge0$ with $\hat D\ge-K$ and*
$$
 |\hat P|\le\kappa(\hat D+K),
$$
*Hilbert–Schmidt operators $\alpha,\gamma$ on $\mathcal G$, and a bounded operator $\mathsf w$, the same for both signs of $\sigma$, such that for $0<|\sigma|<\varepsilon$*
$$
 F(\sigma)=\operatorname{Tr}_{\mathcal G}\big(\mathsf w\,\alpha\,e^{-r\hat D}e^{i\sigma\hat P}\,\gamma\,e^{-i\sigma\hat P}e^{-r\hat D}\big).      \tag{2}
$$
*The constant $\kappa$ is the same for all data. $\mathcal G,\alpha,\gamma,\mathsf w,K$ may depend on them.*

**What (TC) asks for.** Read the torus with space as time. One expects $\mathcal G$ to be a sum of turned puncture spaces over the time circle, $\mathsf w$ the weights of the torus matrix in the row of the chosen puncture, $\alpha,\gamma$ the strips over $I$ and $J$ with a little turned heat on each side, and $\hat P$ the motion along the time circle. The square of the Hilbert–Schmidt norm of a strip would be the closed amplitude of the strip with its mirror image. [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace) supplies only the scalar change of basis for finite labelled diagrams. It gives neither the form (2), nor a continuous motion $\hat P$, nor one pair of strips for both signs of $\sigma$. These are hypotheses on the marked record. The *direct cone* is the separate hypothesis
$$
 |2\pi J|\le\kappa(D+K')\qquad\text{on }\mathcal H .                  \tag{3}
$$
Neither of (TC) and (3) implies the other without a marked comparison of the two circles. On the plane, [PL1](plane.md#2-two-perpendicular-reflections-give-the-cone-between-them) proves the corresponding cone with $\kappa=1$ and no constant, from reflections. We do not derive (TC) or (3) from it.

## 2. Exchange outside the cone

**Output CR1.** *Assume (C) and (TC) for an exchange pair $(a,c\,|\,c',a')$ on $I,J$ and all $I$-words $X$. Suppose the $I$-words act irreducibly on $\mathcal H$. Put $c_u=e^{-iuD}ce^{iuD}$. Then*
$$
 a\,c_u=c'_u\,a'\qquad(|u|<r/\kappa).
$$

**⟨1⟩1.** $F$ extends to a holomorphic function $\Phi$ on $|\operatorname{Im}\sigma|<r/\kappa$.

**Proof.** On the joint spectrum $|e^{-r\hat d\pm i\sigma\hat p}|\le e^{-r\hat d+|\operatorname{Im}\sigma|\kappa(\hat d+K)}\le e^{rK}$ if $|\operatorname{Im}\sigma|\le r/\kappa$. So $\sigma\mapsto e^{-r\hat D}e^{\pm i\sigma\hat P}$ are bounded and holomorphic in norm inside the strip. In (2) they multiply Hilbert–Schmidt operators, so the trace is holomorphic. It gives one function for both signs of real $\sigma$.

**⟨1⟩2.** For $|u|<r/\kappa$,
$$
 \operatorname{Tr}\big(Xe^{-\varepsilon D}(a\,c_u-c'_u\,a')e^{-\varepsilon D}\big)=0 .
$$

**Proof.** Put $\Phi_+(\zeta)=\operatorname{Tr}(Xe^{-\varepsilon D}ae^{-\zeta D}ce^{-(\varepsilon-\zeta)D})$ on $0\le\operatorname{Re}\zeta\le\varepsilon/2$. The first factor $Xe^{-\varepsilon D}$ is trace class and the others are bounded and strongly continuous. So $\Phi_+$ is continuous, and holomorphic inside. It agrees with $F$ for $0<\zeta<\varepsilon/2$, hence with $\Phi$ where both are defined. By continuity $\Phi_+(iu)=\Phi(iu)$. In the same way $\Phi_-(\zeta)=\operatorname{Tr}(Xe^{-(\varepsilon+\zeta)D}c'e^{\zeta D}a'e^{-\varepsilon D})$ on $-\varepsilon/2\le\operatorname{Re}\zeta\le0$ gives $\Phi_-(iu)=\Phi(iu)$. Insert $\zeta=iu$.

**⟨1⟩QED.** Put $Y=e^{-\varepsilon D}(ac_u-c'_ua')e^{-\varepsilon D}$, a trace-class operator. Products and adjoints of $I$-words are $I$-words, so their span is a star algebra. Its strong closure contains $1=\lim_{s\downarrow0}e^{-sD}$. By irreducibility this closure is $B(\mathcal H)$. The functional $X\mapsto\operatorname{Tr}(XY)$ is ultraweakly continuous and vanishes on the span. Hence $Y=0$. Since $e^{-\varepsilon D}$ is injective with dense range, the bracket vanishes.

**Comments.** At $u=0$ the statement is the assumed equal-time relation. The new content is the whole real interval. No property of $\log$ of a transfer was used. The sharp product of a charged coupon and its conjugate follows wherever two intertwining relations hold. From $T_qR_1=cR_pT_1$ and $T_q^*cR_p=R_1T_1^*$ with a scalar $c$ one gets $T_q^*T_qR_1=R_1T_1^*T_1$.

## 3. Every arc prepares a dense set

**Inputs.** (C), the direct cone (3), and

**(Gen)** for every arc $I$, the vectors $w\Omega$ with $w$ a product of factors $e^{-sD}$, $s\ge0$, and marks from the rotates $\mathfrak F(I+y)$, $y\in\mathbb R$, span a dense subspace of $\mathcal H$. With $\mathfrak A$ in place of $\mathfrak F$ they span a dense subspace of $\mathcal H_1$.

**Output CR2.** *For every arc $I$ the linear span of the vectors $w\Omega$, $w$ an $I$-word, is dense in $\mathcal H$, and the $I$-words act irreducibly. With neutral marks the span is dense in $\mathcal H_1$.*

**⟨1⟩1.** Let $I_1$ be an arc with $\bar I_1\subset I$, $a_i\in\mathfrak F(I_1)$, $s_i>0$. For $\psi\in\mathcal H$ and $y\in\mathbb R^k$ put
$$
 f(y)=\langle\psi,\ e^{-s_0D}V(y_1)a_1V(y_1)^*e^{-s_1D}\cdots e^{-s_{k-1}D}V(y_k)a_kV(y_k)^*\Omega\rangle .
$$
Then $f$ extends holomorphically to $|\operatorname{Im}y_i|<\delta$ for some $\delta>0$.

**Proof.** The rotations combine to $e^{-s_0D}V(y_1)$, $e^{-s_iD}V(y_{i+1}-y_i)$ and $V(y_k)^*\Omega=\Omega$. By (3) $e^{-sD}V(y)$ is bounded and holomorphic for $\kappa|\operatorname{Im}y|<s$. Take $\delta=\min_is_i/(2\kappa)$.

**⟨1⟩2.** If $\psi$ is orthogonal to all $w\Omega$ with $I$-words $w$, then $\psi=0$.

**Proof.** For small real $y$ the marks in step 1 lie in $\mathfrak F(I)$, so $f=0$ near $0$. By step 1 $f=0$ on $\mathbb R^k$. Let $s_i\downarrow0$ one at a time to reach arbitrary $s_i\ge0$. Now (Gen) for $I_1$ gives $\psi=0$.

**⟨1⟩QED.** Let $N$ be the von Neumann algebra generated by the $I$-words. It contains $\lim_{s\to\infty}e^{-sD}=|\Omega\rangle\langle\Omega|$. An element $z\in N'$ satisfies $z\Omega=\lambda\Omega$, hence $zw\Omega=\lambda w\Omega$, and $z=\lambda$ by step 2. The neutral case on $\mathcal H_1$ is the same argument.

Preparation here uses heat between the marks. Section 5 removes the heat for real-time marks. The simple ground on **all** of $\mathcal H$ gives the rank-one projection in the QED. Steps 1–2 do not use it. In the hidden example of [coexistence](../coexistence.md) (Gen) fails.

## 4. Products on separated arcs

**Inputs.** (C), arcs with $\bar I\cap\bar J=\varnothing$, a number $\rho\in(0,1)$ with
$$
 [a,e^{itD}ce^{-itD}]=0\qquad(a\in\mathfrak A(I),\ c\in\mathfrak A(J),\ |t|<\rho),
$$
which CR1–CR2 supply with $\rho<r/\kappa$, and constants $C\ge0$, $q\ge1$ with
$$
 \log\operatorname{Tr}e^{-sD}\le Cs^{-q}\qquad(0<s\le1).             \tag{H}
$$
[RT3](return.md#3-what-the-closed-traces-already-decide) gives (H) with $q=1$. Write $M=\mathfrak A(I)''$, $N=\mathfrak A(J)''$.

**Output CR3.** *There is a unique normal unital star homomorphism $m:M\bar\otimes N\to M\vee N$ with $m(a\otimes c)=ac$. It is onto. If $M$ and $N$ are factors it is an isomorphism.*

**⟨1⟩1.** The commutation holds for $a\in M$, $c\in N$, and $m$ is a unital star homomorphism on the algebraic tensor product.

**Proof.** For fixed $t$ take weak closures in one factor at a time.

**⟨1⟩2.** Let $\xi,\eta$ be unit eigenvectors of $D$ with energies at most $E$. For $X=\sum_ia_i\otimes c_i$ of spatial norm at most one put
$$
 F_X(z)=\begin{cases}\sum_i\langle\xi,a_ie^{iz(D-e_\eta)}c_i\eta\rangle,&\operatorname{Im}z\ge0,\\
 \sum_i\langle\xi,c_ie^{-iz(D-e_\xi)}a_i\eta\rangle,&\operatorname{Im}z\le0.\end{cases}
$$
The two branches agree on $(-\rho,\rho)$, so $F_X$ is holomorphic on $|z|<\rho$. There $|F_X(z)|\le\exp(E+C|\operatorname{Im}z|^{-q})$ for $\operatorname{Im}z\ne0$.

**Proof.** On the real interval the branches are $\langle\xi,a_ie^{itD}c_ie^{-itD}\eta\rangle$ and $\langle\xi,e^{itD}c_ie^{-itD}a_i\eta\rangle$, equal by step 1. Morera's theorem gives holomorphy. For $\operatorname{Im}z=s>0$ insert an orthonormal eigenbasis $f_j$ of $D$. The coefficient of $e^{iz(E_j-e_\eta)}$ is $\langle\xi\otimes f_j,X(f_j\otimes\eta)\rangle$, of modulus at most one. Sum with (H). Below the axis use the flipped tensor, which has the same norm.

**⟨1⟩3.** There are $K_E$ and $s_0>0$ independent of $X$ with $|F_X(0)-F_X(is)|\le K_Es$ for $0<s<s_0$.

**Proof.** The disk argument of [L43 §2](../../net-predual.md), as used in [P1 ⟨1⟩3](../separation.md#1-removing-intermediate-heat-uniformly), gives a bound $e^{L}$ for $|F_X|$ on $|z|\le\rho/4$ that depends only on $E,C,q,\rho$. It needs the bound of step 2 off the axis and boundedness of the fixed function $F_X$ on a compact disk. Apply Cauchy's estimate.

**⟨1⟩4.** The functional $X\mapsto\langle\xi,m(X)\eta\rangle$ on the algebraic tensor product has a normal extension $\varphi_{\xi\eta}$ to $M\bar\otimes N$.

**Proof.** For fixed $s>0$, $X\mapsto F_X(is)=e^{se_\eta}\sum_je^{-sE_j}\langle\xi\otimes f_j,X(f_j\otimes\eta)\rangle$ is an absolutely convergent sum of normal functionals. By step 3 these are Cauchy in norm on the unit ball of the algebraic tensor product as $s\downarrow0$, hence on $M\bar\otimes N$ by Kaplansky's theorem. The predual is complete.

**⟨1⟩5.** $\|m(X)\|\le\|X\|$ on the algebraic tensor product.

**Proof.** Let $\eta$ be a finite combination of eigenvectors and $\varphi_{\eta\eta}$ the functional from step 4, by sesquilinearity. For algebraic $X$, $\varphi_{\eta\eta}(X^*X)=\|m(X)\eta\|^2\ge0$. For $X\in M\bar\otimes N$ take a bounded net of algebraic $X_\nu\to X$ strongly star. Then $X_\nu^*X_\nu\to X^*X$ ultraweakly, so $\varphi_{\eta\eta}\ge0$ and its norm is $\varphi_{\eta\eta}(1)=\|\eta\|^2$. Hence $\|m(X)\eta\|^2\le\|X\|^2\|\eta\|^2$ on a dense set of $\eta$.

**⟨1⟩QED.** By step 5 the functionals in step 4 extend by norm limits to all vectors $\xi,\eta$. So $m$ extends to a normal contraction. It is multiplicative by separate ultraweak continuity. Its range is a von Neumann algebra containing $M$ and $N$, inside $M\vee N$. The kernel is an ultraweakly closed ideal, and a tensor product of factors is a factor. Uniqueness is ultraweak density.

With factoriality and duality this is the split property. CR3 concerns the algebras of the record only, not cluster points of an approximating sequence. It uses no irreducibility theorem for conformal nets and no presentation cost. The published implication from trace class to split for conformal nets is therefore not needed here.

## 5. The energy density

**Units.** Put $H=D/2\pi$, so the $m$th harmonic at speed one has $H$-energy $|m|$. Let $\mathcal V$ be the algebraic span of eigenvectors of $H$ and $P(K)=1_{[0,K]}(H)$. For smooth $f=\sum\hat f_me^{2\pi imx}$ put $E(f)=\sum\hat f_mE_m$. Define the inner algebras
$$
 \mathcal A(I)=\Big(\bigcup_{\bar K\subset I}\mathfrak A(K)\Big)'',\qquad
 \mathcal F(I)=\Big(\bigcup_{\bar K\subset I}\mathfrak F(K)\Big)'' .
$$

**Inputs.** (C), (Gen), (3), and (TC) for all neutral–field pairs. In addition:

- **(Dual)** $\mathcal A(I)'=\big(\mathcal F(I^c)\cup\{e_p\}_p\big)''$ on $\mathcal H$ for every arc. [CR5](#6-when-the-commutant-hypothesis-holds) explains why the projections appear and gives a sufficient condition.
- **(E)** Sesquilinear forms $E_m$, $m\in\mathbb Z$, on $\mathcal V$, preserving each $e_p$, with $E_0=H$, $\langle\xi,E_m\eta\rangle=\overline{\langle\eta,E_{-m}\xi\rangle}$ and
$$
 \|P(K)E_mP(K)\|\le C_E(1+K+|m|)^2\qquad(K\ge1).                    \tag{4}
$$
- **(TC$_E$)** For smooth $f$ supported in an arc $I$ and $c\in\mathfrak F(J)$ with $\bar I\cap\bar J=\varnothing$, (TC) holds for (1) with $a=a'=E(f)$, $c'=c$ and the same $\kappa$. In (1) each factor $E(f)$ stands between two positive heats. The products are read as the bounded operators $e^{-sD}E(f)e^{-tD}$, $s,t>0$, which exist by (4).
- **(W)** For $m\ne0$ the functional $\xi\mapsto\langle\xi,E_m\Omega\rangle$ on $\mathcal V$ vanishes on the orthogonal complement of $\ker(H-|m|)$, and it vanishes for $m=\pm1$. So $E_m\Omega$ is a vector in that finite-dimensional eigenspace, and $E_{\pm1}\Omega=0$.

**Output CR4.** *(i) Each $E_m$ maps $\mathcal V$ to $\mathcal V$ and has only energy transfers $\pm m$. For $\operatorname{supp}f\subset I$ compact, $Y\in\mathcal A(I)'$ and $\xi,\eta\in\mathcal V$, $\langle E(\bar f)\eta,Y\xi\rangle=\langle\eta,YE(f)\xi\rangle$. This is the Output of [Q1](../wave.md#1-tests-on-the-finite-matrices).*

*(ii) If $\mathcal H_1\ne\mathbb C\Omega$, the Outputs of [Q2–Q4](../wave.md) hold. There are two commuting Virasoro families $L^\pm_m$ on $\mathcal V$ with scalar central charges $c_\pm\ge0$, not both zero, and $L^+_0+L^-_0=H$. Their local flows lie in the algebras $\mathcal A(I)$.*

*(iii) If $\mathcal H_1\ne\mathbb C\Omega$, the net $B(I)=\mathcal A(I)|_{\mathcal H_1}$ extends to a local conformal net on the cylinder with time generator $H$, single-interval Haag duality and the vacuum $\Omega$. By CR3, if (H) holds, multiplication on two arcs with disjoint closures is a normal homomorphism of the spatial tensor product.*

**⟨1⟩1.** For $c\in\mathfrak F(J)$, $J$ with closure in $I^c$, and $|u|$ below $1/\kappa$ times the clearance, $c_u\in\mathcal A(I)'$. For every arc $I$ the vacuum is cyclic for $\mathcal A(I)'$ and separating for $\mathcal A(I)$. It is cyclic on $\mathcal H_1$ for $B(I)$.

> **⟨2⟩1.** The first statement holds.
>
> **Proof.** Apply CR1 to $(a,c\,|\,c,a)$ with $a\in\mathfrak A(K)$, $\bar K\subset I$. Irreducibility is CR2.
>
> **⟨2⟩2.** For an arc $J$ and $\delta>0$ the span of vectors $c^1_{u_1}\cdots c^k_{u_k}\Omega$, $c^i\in\mathfrak F(J)$, $|u_i|<\delta$, is dense in $\mathcal H$. With neutral marks it is dense in $\mathcal H_1$.
>
> **Proof.** Let $\psi$ be orthogonal to the span. Since $D\Omega=0$ the vector equals $e^{-iu_1D}c^1e^{-i(u_2-u_1)D}c^2\cdots c^k\Omega$. The function $\langle\psi,\cdot\rangle$ of $\zeta_1=u_1,\zeta_i=u_i-u_{i-1}$ is continuous and bounded on $\operatorname{Im}\zeta_i\le0$ and holomorphic inside. It vanishes for small real $\zeta$. By the reflection principle in one variable after another it vanishes everywhere. At $\zeta_i=-is_i$ it is $\langle\psi,w\Omega\rangle$ for an arbitrary product $w$ of marks in $J$ and heat. Use CR2.
>
> **⟨2⟩QED.** Choose $\bar J\subset I^c$ in ⟨2⟩2 with $\delta$ from ⟨2⟩1. For the last statement take neutral $c\in\mathfrak A(J)$, $\bar J\subset I$. By CR1 $c_u$ commutes with $\mathfrak F(K)$ for $\bar K\subset I^c$ and small $u$. It also commutes with every $e_p$. So $c_u\in\mathcal A(I)''=\mathcal A(I)$ by (Dual).

**⟨1⟩2.** For $g\in C_c^\infty(\mathbb R)$ put $E_g(f)=\int g(u)e^{-iuD}E(f)e^{iuD}du$ as a form. It is an operator $\mathcal V\to\mathcal H$ whose adjoint extends $E_{\bar g}(\bar f)$. With $P_j=1_{[j,j+1)}(H)$, for every $n$,
$$
 \|P_jE_g(f)P_k\|\le C_n(1+|j-k|)^{-n}(1+j+k)^2 ,                 \tag{6}
$$
and $c_g=\int g(u)c_u\,du$ satisfies the same estimate without the last factor. Both extend to continuous maps of $\mathcal V^\infty=\bigcap_n\operatorname{Dom}(1+H)^n$, and the adjoint relation persists there.

**Proof.** The entry between energies $e',e$ is multiplied by $\hat g(e'-e)$, a Schwartz function. On the block $(j,k)$ multiply it by a fixed smooth cutoff in $e'-e$ equal to one on $|e'-e-(j-k)|\le1$. The resulting multiplier is an average of unitary conjugations with weight the inverse Fourier transform, whose $L^1$ norm is $O((1+|j-k|)^{-n})$. Use (4), summed against the rapidly decreasing $\hat f_m$. For the extension use $(1+j)^n\le(1+k)^n(1+|j-k|)^n$ and (6) with a large exponent. The sum over $j-k$ then converges in each graph norm at the cost of finitely many powers of $1+H$. Spectral truncations make $\mathcal V$ dense in $\mathcal V^\infty$ in these norms.

**⟨1⟩3.** Let $\operatorname{supp}f\subset I$ be compact. There is $\rho>0$ such that for $g$ supported in $(-\rho,\rho)$, $Y\in\mathcal A(I)'$ and $\xi,\eta\in\mathcal V$
$$
 \langle E_{\bar g}(\bar f)\eta,Y\xi\rangle=\langle\eta,YE_g(f)\xi\rangle .   \tag{5}
$$

> **⟨2⟩1.** Choose an arc $I_0\supset\operatorname{supp}f$ with $\bar I_0\subset I$ and let $2\rho\kappa$ be less than its clearance to $I^c$. For $h$ supported in $(-2\rho,2\rho)$ and $c\in\mathfrak F(J)$, $\bar J\subset I^c$, one has $E(f)c_h=c_hE(f)$ as forms on $\mathcal V$. Here $\langle\eta,E(f)c_h\xi\rangle=\sum_j\langle\eta,E(f)P_jc_h\xi\rangle$, and similarly in the other order.
>
>> **⟨3⟩1.** For an $I_0$-word $X$ the two branches of (1) are holomorphic for $0<|\operatorname{Re}\zeta|<\varepsilon$, and they continue to one function $\Phi$ on $|\operatorname{Im}\zeta|\le2\rho$.
>>
>> **Proof.** By (4), $\|P_lE(f)P_j\|\le C_f(1+j+l)^2$. With positive heat on both sides the block sum converges in norm, locally uniformly in complex times of positive real part. The remaining factor $X$ is trace class. The common continuation is ⟨1⟩1 of CR1 applied to (TC$_E$).
>>
>> **⟨3⟩2.** As $t\downarrow0$, $e^{-\varepsilon D}E(f)e^{-tD}c_he^{-(\varepsilon-t)D}$ converges in trace norm to $\sum_je^{-\varepsilon D}E(f)P_jc_he^{-\varepsilon D}$. The same holds for $e^{-(\varepsilon-t)D}c_he^{-tD}E(f)e^{-\varepsilon D}$ in the other order.
>>
>> **Proof.** Insert $\sum_jP_j$ next to $E(f)$. The factor $e^{-\varepsilon D}E(f)P_j$ is $O((1+j)^2)$ by (4). For $t\le\varepsilon/2$ the factor $P_jc_he^{-(\varepsilon-t)D/2}$ is $O((1+j)^{-n})$ for every $n$, uniformly in $t$, by step 2. The last factor $e^{-(\varepsilon-t)D/2}$ is bounded and convergent in trace norm. Dominate the sum over $j$. The other order is the adjoint case.
>>
>> **⟨3⟩QED.** Integrate the first branch at $\zeta=t+iu$ and the second at $\zeta=-t+iu$ against $h(u)$. By ⟨3⟩1 both integrals tend to $\int h(u)\Phi(iu)\,du$. By ⟨3⟩2 the two limiting trace-class operators have the same trace against every $I_0$-word $X$. The $I_0$-words act irreducibly by CR2, so the operators agree as in CR1 QED. Vectors in $\mathcal V$ lie in the range of $e^{-\varepsilon D}$.
>
> **⟨2⟩2.** For $g,h$ supported in $(-\rho,\rho)$, $E_g(f)c_h=c_hE_g(f)$ on $\mathcal V^\infty$.
>
> **Proof.** On $\mathcal V$ the product $E_g(f)c_h$ is $\int g(u)e^{-iuD}\big(E(f)c_{h(\cdot+u)}\big)e^{iuD}du$, and similarly in the other order. The shifted functions are supported in $(-2\rho,2\rho)$. Use ⟨2⟩1, then the continuity in step 2.
>
> **⟨2⟩3.** Let $\mathfrak B$ be the star algebra generated by the $e_p$ and the $c_h$ with $c\in\mathfrak F(J)$, $\bar J\subset I^c$ and $h$ supported in $(-\rho,\rho)$. Every $B\in\mathfrak B$ preserves $\mathcal V^\infty$ and commutes with $E_g(f)$ there. Moreover $\mathcal A(I)'\subset\mathfrak B''$.
>
> **Proof.** The $E_m$ and $D$ preserve each $e_p$, so $E_g(f)$ commutes with $e_p$. Use ⟨2⟩2 for the $c_h$ and compose on $\mathcal V^\infty$. As $h$ tends to a point mass at zero, $c_h\to c$ strongly. So $\mathfrak B''$ contains $(\mathcal F(I^c)\cup\{e_p\})''$, which is $\mathcal A(I)'$ by (Dual). Equality is not claimed, since the $c_h$ may reach into $I$ near its ends.
>
> **⟨2⟩QED.** For $Y\in\mathfrak B$ the left side of (5) is $\langle\eta,E_g(f)Y\xi\rangle=\langle\eta,YE_g(f)\xi\rangle$ by step 2 and ⟨2⟩3. Both sides of (5) are ultraweakly continuous in $Y$, since the four vectors are fixed. The unital star algebra $\mathfrak B$ is ultraweakly dense in $\mathfrak B''$.

**⟨1⟩4.** (i) holds.

> **⟨2⟩1.** Suppose $R:\mathcal V\to\mathcal H$ is a finite linear combination of operators $E_g(f)$, each satisfying (5) for one $I$, and $R\Omega=0$. Then $R=0$.
>
> **Proof.** The combination $R^\dagger$ of the adjoint partners with conjugate coefficients satisfies $\langle R^\dagger\eta,Y\Omega\rangle=\langle\eta,YR\Omega\rangle=0$. By step 1 $R^\dagger=0$ on $\mathcal V$. Then $\langle\eta,R\xi\rangle=\langle R^\dagger\eta,\xi\rangle=0$.
>
> **⟨2⟩2.** For $f$ supported in a short arc, $g$ supported near zero and small real $u$, with $f_u(x)=f(x-u)$,
> $$
> e^{iuD}E_g(f)e^{-iuD}+e^{-iuD}E_g(f)e^{iuD}=E_g(f_u)+E_g(f_{-u}).
> $$
>
> **Proof.** The left terms are $E_{g(\cdot\pm u)}(f)$. All four operators satisfy (5) on one arc. On $\Omega$ the mode $m$ has $D$-energy $2\pi|m|$ by (W), so the left side multiplies $\hat f_mE_m\Omega$ by $\hat g$-factors common to both sides times $2\cos(2\pi mu)$. The right side gives the same factor. The mode zero kills $\Omega$. Apply ⟨2⟩1 to the difference.
>
> **⟨2⟩3.** The entry of $E_m$ between energies $e',e$ of $H$ vanishes unless $e'-e=\pm m$.
>
> **Proof.** Put $\epsilon_m(x)=e^{2\pi imx}=\sum_i\chi_i\epsilon_m$ with a finite smooth partition of unity of short supports. Sum ⟨2⟩2 for $f=\chi_i\epsilon_m$ over $i$. The translates add up to $e^{\mp2\pi imu}\epsilon_m$. Choose $g\ge0$ of integral one with support so close to zero that its transform at $e'-e$ is nonzero. The entry times $\cos(2\pi(e'-e)u)-\cos(2\pi mu)$ then vanishes for $u$ near zero.
>
> **⟨2⟩QED.** By ⟨2⟩3 and (4), $\|E_m\xi\|\le C(2+K+|m|)^2\|\xi\|$ for $\xi\in P(K)\mathcal H$, and $E_m\mathcal V\subset\mathcal V$. In (5) let $g$ shrink to a point mass at zero. Each mode has two transfers and the multipliers are bounded by one, so dominated convergence gives (i). With a point mass at small $u$ the same identity holds for $e^{-iuD}E(f)e^{iuD}$, which is the time-translated form used in Q2 step 1.

**⟨1⟩5.** (ii) holds.

**Proof.** The standing properties in the Inputs of Q1 are a simple zero of $H$ on the joint space, discrete spectrum with finite multiplicities, a nonzero excitation in the unit space, and separation of every $\mathcal A(I)$ by $\Omega$. They are part of (C), the hypothesis in (ii) and step 1. Sections 2–4 of [wave.md](../wave.md) use only these properties, the Output Q1, the locality $[\mathcal A(I_1),\mathcal A(I_2)]=0$ of disjoint arcs, and general operator theory. In Q4 step 4 the order of the imports matters. First the band arguments in [E-C ⟨1⟩6](../energy.md), [R34.1 ⟨1⟩1–3](../../cup-conformal.md) and [R10 B2–B4](../../chiral-energy.md) give positivity of the two zero modes and linear graph bounds on finite bands. Then extend to the smooth domain and integrate by [R11 I1–I3](../../integration.md). The affiliated extension quoted there from R29.1 step 4 uses (5) in its limiting form and the algebra $\mathcal A(I)'$. The vanishing of the $-1$ modes quoted from (W+) in Q4 step 3 is (W). In Q3 one signed ray is used at a time.

**⟨1⟩6.** On $\mathcal H_1\ne\mathbb C\Omega$ the net $B$, the vacuum and the flows of (ii) satisfy the inputs of [R31.2](../../modular-arcs.md#2-the-action-on-arcs), and then N1–N5 and V1–V3 of [W36 §1](../../dimer-conformal.md).

> **⟨2⟩1.** $B$ is isotone, local and inner continuous, and $\Omega$ is cyclic and separating for each $B(I)$.
>
> **Proof.** Restriction to $\mathcal H_1$ is a normal representation of $\mathcal A(I)$, so its range is weakly closed and joins survive. The first three properties hold for $\mathcal A$ by definition and (C). Step 1 gives the last two.
>
> **⟨2⟩2.** The integrated flows of (ii) have an honest Möbius restriction fixing $\Omega$, with nonnegative ray generators and finite-dimensional energy eigenspaces. A flow supported compactly in $I$ on the plus ray, or in $-I$ on the minus ray, lies in $B(I)$.
>
> **Proof.** By Q4 step 3 all modes with index $m\ge-1$ annihilate $\Omega$. So the Möbius flows fix $\Omega$. Fixing the phase by $\Omega$ is multiplicative and continuous, as in W36 Theorem 7(4). Positivity and locality are Q4 step 4, and finite multiplicity is (C).
>
> **⟨2⟩QED.** ⟨2⟩1–2 are the inputs of R31.2. Its Output gives duality, generation by short arcs, geometric covariance and the trivial spatial turn. Take for $R(s)$ the rotation generated by $L^+_0-L^-_0$, with the plus ray as the left factor of W36. Then N1 and N4 are ⟨2⟩1, N2 and N3 are duality and generation, N5 and V1 are covariance, V2 is the trivial turn and V3 is ⟨2⟩2.

**⟨1⟩QED.** Apply [W36 Theorem 7 and Proposition 8](../../dimer-conformal.md). The time generator there is $L^+_0+L^-_0=H$ in angle units, that is $D$ in units of the circumference. This proves (iii). For the last sentence apply CR3 to neutral marks of slightly smaller arcs, with one clearance for all of them. If $\mathcal H_1=\mathbb C\Omega$ the net is scalar and nothing is claimed.

The rotations in step 6 come from the stresses. Their equality with the supplied $V(y)$ is neither used nor proved.

**Which hypotheses carry the weight.** (E) and (TC$_E$) say that a local energy density exists. This is a genuine restriction, as the example at the end of [PL5](plane.md#6-what-the-reflections-alone-do-not-give) shows for the Wick fields. In (W) the frequency law has a local reason on the plane, where a turn-odd density of weight two obeys it on the vacuum by [PL4](plane.md#5-the-mark-that-measures-energy). We have not proved the transfer of that law to the circle, nor $E_{\pm1}\Omega=0$. In the units above $c_\sigma=2\|E_{-2\sigma}\Omega\|^2$. The expected relation $\kappa_0=\pi(c_++c_-)/12$ to the heat coefficient of [RT3](return.md#3-what-the-closed-traces-already-decide) needs a comparison of the density with a variation of the closed trace. It is open.

## 6. When the commutant hypothesis holds

It is tempting to ask for $\mathcal A(I)'=\mathcal F(I^c)$. This is too strong in the usual situation. Part (i) is due to the [Sol review](../../reviews/reconstruction/transfer-readout/review-sol.md), here without a grading group.

**Inputs CR5.** (C) and one arc $I$ with a lift of $J=I^c$. Let $\Omega$ separate $\mathcal A(J)$.

**Output CR5.** *(i) Suppose every element of $\mathcal F(J)$ that commutes with all $e_q$ lies in $\mathcal A(J)$. If $\mathcal A(I)'=\mathcal F(J)$ then $\mathcal H=\mathcal H_1$.*

*(ii) Suppose the unit space has single-interval duality, $(\mathcal A(I)|_{\mathcal H_1})'=\mathcal A(J)|_{\mathcal H_1}$, and for each $p$ with $\mathcal H_p\ne0$ there are finitely many $t_{p,k}\in\mathcal F(J)$ with*
$$
 \sum_kt_{p,k}\,e_1\,t_{p,k}^*=e_p .                                \tag{7}
$$
*Then (Dual) holds for $I$.*

**⟨1⟩1.** (i) holds.

**Proof.** Each $e_p$ commutes with $\mathcal A(I)$ by (C), so $e_p\in\mathcal F(J)$. It commutes with all $e_q$, so $e_p\in\mathcal A(J)$. For $p\ne1$, $e_p\Omega=0$, and separation gives $e_p=0$.

**⟨1⟩2.** $(\mathcal F(J)\cup\{e_p\})''\subset\mathcal A(I)'$.

**Proof.** (C) and weak closure.

**⟨1⟩3.** For $T\in\mathcal A(I)'$ and all $p,q$, $e_pTe_q$ lies in the algebra generated by $\mathcal F(J)$ and the $e_r$.

**Proof.** By (7), $e_pTe_q=\sum_{k,l}t_{p,k}\,\big(e_1t_{p,k}^*Tt_{q,l}e_1\big)\,t_{q,l}^*$. The operator $t_{p,k}^*Tt_{q,l}$ commutes with $\mathcal A(I)$ by step 2, and so does $e_1$. The bracket, restricted to $\mathcal H_1$, lies in $(\mathcal A(I)|_{\mathcal H_1})'$. By duality it is $ae_1$ with $a\in\mathcal A(J)\subset\mathcal F(J)$.

**⟨1⟩QED.** Sum step 3 over the finitely many $p,q$ and use step 2.

So (Dual) follows from duality of the unit space together with a complete local preparation of each charge from the unit space. Both are checks at time zero.
