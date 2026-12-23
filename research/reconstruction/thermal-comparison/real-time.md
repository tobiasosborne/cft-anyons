# Does the map of physical marks respect time if one arc commutes with its mirror image?

*23 December 2026. PR169, fourth part (TC11–TC13), by Claude Opus 5.6. TC11 and TC12 are conditional on (RC). [Guide and status](README.md) · [Entropy](entropy.md) · [Nearby sizes](nearby-sizes.md) · [Marks](marks.md)*

**Question.** [TC10](marks.md#3-the-map-on-physical-marks) maps physical marks at one time from the ring to the plane. What is enough for the map to extend to products of marks at different real times, and to respect the two time evolutions?

**Idea.** The estimate (6) contains the double of an array, with the rows of an arc and of its mirror arc interleaved in time. If the two arcs commute for short times, the double separates into a product after continuation to real time. For an arc shorter than both gaps to its mirror image this commutation follows from bounded heat, by the reviewed study [PR166](../diagonal-propagation/README.md).

**Inputs.** Everything in [marks.md](marks.md), with $\mathfrak P$, $\mathfrak h$, $D$, $\mathsf J$, $\mathcal K$, $H$, $\kappa=\lim_{\mathcal U}\kappa_n$ and $c^2$. For an open interval $I$ with closure in $(0,\frac12)$ let $\mathfrak P(I)\subset\mathfrak P$ be the families of marks on the cells inside $nI$, and $I^{\rm r}=1-I$ the mirror arc. $\alpha_t=\operatorname{Ad}e^{itD}$ on $B(\mathfrak h)$ and $\alpha_t^{\rm pl}=\operatorname{Ad}e^{itH}$ on $B(\mathcal K)$. For $0<\delta\le\Delta$
$$M_{\rm ring}(I;\delta)=\{\alpha_t(\hat X):X\in\mathfrak P(I),|t|<\delta\}'',\qquad M_{\rm pl}(I;\delta)=\{\alpha^{\rm pl}_t(X|_{\mathcal K}):X\in\mathfrak P(I),|t|<\delta\}''.$$

> **(RC)** with window $\Delta>0$ for $I$: on $\mathfrak h$, $[\alpha_s(\hat X),\hat Y]=0$ for all $X\in\mathfrak P(I)$, $Y\in\mathfrak P^{\rm r}(I^{\rm r})$ and $|s|<2\Delta$.

**(RC) is an independent hypothesis of TC11 and TC12. It is supplied.** It concerns one arc and one separated arc on the unit puncture of the ring. It is derived only for the short marks of [TC13](#4-short-arcs). It does not say that $\alpha_t(\hat X)$ is a limit of marks on a larger arc, and this is neither assumed nor concluded.

## 1. Comparison at real times

A *polynomial* is a finite formal sum $G=\sum_\mu c_\mu\prod_{i=1}^m\alpha_{t_{\mu i}}(X_{\mu i})$ with $X_{\mu i}\in\mathfrak P(I)$, $|t_{\mu i}|<\Delta$. The common length $m$ is reached by inserting $1$. $\hat G$ is its value on $\mathfrak h$ and $G_{\rm pl}$ its value on $\mathcal K$. Put $\hat G^{\rm r}=\mathsf J\hat G\mathsf J$. By Lemma 5(ii) $\hat G^{\rm r}=\sum_\mu\bar c_\mu\prod_i\alpha_{-t_{\mu i}}(\widehat{X^{\rm r}_{\mu i}})$, and $\|\hat G^{\rm r}\|=\|\hat G\|$. Under (RC) $\hat G$ commutes with every $\hat G'^{\rm r}$, since $|t_{\mu i}+t'_{\mu'j}|<2\Delta$.

**Lemma 6.** *Assume (RC). Let $\Phi=e^{-bH}\Psi_1$ with dyadic $b>0$, where $\Psi_1=\Omega$ or $\Psi_1$ is given by a fixed word (5) with last time $s_j>0$. Let $t_0$ be the total time of this presentation of $\Phi$. There is a bounded operator $N_1$ on $\mathfrak h$, depending on the word of $\Psi_1$ only, with $N_1=1$ for the empty word $\Omega$, such that for every polynomial $G$*
$$|\langle\Phi,G_{\rm pl}\Phi\rangle|\le e^{t_0\kappa}\,\big\|N_1^*e^{-bD}\,\hat G\hat G^{\rm r}\,e^{-bD}N_1\big\|^{1/2}.\tag{7}$$

⟨1⟩1. *Spread the factors.* Fix dyadic $a>0$ and $0<\varepsilon_0<\min(\frac a2,b)$, and let $\mathcal R=\{\tau\in\mathbb C:|\operatorname{Re}\tau|<\varepsilon_0,|\operatorname{Im}\tau|<\Delta\}$. For $\tau\in\mathcal R^m$ put
$$v_\mu(\tau)=e^{-(b+\tau_1)H}X_{\mu1}e^{-(a+\tau_2-\tau_1)H}X_{\mu2}\cdots X_{\mu m}e^{-(b-\tau_m)H}.$$
It is analytic in $\tau$ with norm at most $\prod_i\|X_{\mu i}\|$, and $v_\mu(-it_\mu)=e^{-bH}\alpha^{\rm pl}_{t_{\mu1}}(X_{\mu1})e^{-aH}\alpha_{t_{\mu2}}^{\rm pl}(X_{\mu2})\cdots e^{-aH}\alpha^{\rm pl}_{t_{\mu m}}(X_{\mu m})e^{-bH}$. **Proof.** All exponents have positive real part.

⟨1⟩2. *Dyadic real points suffice.* For $|t|<\Delta$ and $\varepsilon>0$ there are finitely many dyadic $\tau_j\in(-\varepsilon_0,\varepsilon_0)$ and $c_j\in\mathbb C$ with $|\sum_jc_jf(\tau_j)-f(-it)|\le\varepsilon\sup|f|$ and $|\sum_j\bar c_jf(\tau_j)-f(it)|\le\varepsilon\sup|f|$ for all bounded analytic $f$ on $\mathcal R$. **Proof.** The evaluations $z\mapsto\delta_z\in H^\infty(\mathcal R)^*$ depend analytically on $z$ in norm, by Cauchy's estimate. A continuous functional on their closed span that vanishes at all $\delta_\tau$, $\tau$ dyadic in the interval, gives an analytic function of $z$ with an accumulation point of zeros, so it is zero. By Hahn–Banach the dyadic evaluations span a norm-dense subspace. The second claim is the first for $\overline{f(\bar\tau)}$.

⟨1⟩3. *The double is analytic.* For $\mu,\mu'$ and $\tau,\tau'\in\mathcal R^m$ let $u_{\mu\mu'}(\tau,\tau')$ be the product on $\mathfrak h$, ordered by the real part of the depth, of $\hat X_{\mu i}$ at depth $b+(i-1)a+\tau_i$ and $\widehat{X^{\rm r}_{\mu'i}}$ at depth $b+(i-1)a+\tau_i'$, with $e^{-xD}$ between depths that differ by $x$ and total depth $2b+(m-1)a$. It is well defined, analytic in each of the $2m$ variables, and bounded by the product of the norms.

> ⟨2⟩1. Only the two factors with the same $i$ can change their order. **Proof.** $2\varepsilon_0<a$.
>
> ⟨2⟩2. At $\operatorname{Re}\tau_i=\operatorname{Re}\tau_i'$ the two orders agree. **Proof.** Put $\tau_i'=\tau_i+i\sigma$, $|\sigma|<2\Delta$. The two products differ by the order of $\hat X_{\mu i}$ and $\alpha_{-\sigma}(\widehat{X_{\mu'i}^{\rm r}})$, between the same outer factors. These commute by (RC).
>
> ⟨2⟩3. QED. **Proof.** On each side of the line $\operatorname{Re}\tau_i=\operatorname{Re}\tau'_i$ the function is analytic, and it is strongly continuous up to the line. Use Morera's theorem for its matrix elements. All exponents have real part at least zero.

⟨1⟩4. *Continue.*
$$\Big|\sum_\mu c_\mu\langle\Psi_1,v_\mu(-it_\mu)\Psi_1\rangle\Big|\le e^{(t_0+(m-1)a/2)\kappa}\,\Big\|N_1^*\Big(\sum_{\mu\mu'}c_\mu\bar c_{\mu'}u_{\mu\mu'}(-it_\mu,it_{\mu'})\Big)N_1\Big\|^{1/2}.$$

> ⟨2⟩1. The inequality holds if each evaluation at $-it_{\mu i}$ is replaced by a finite combination $\sum_jc_j\,\cdot\,(\tau_j)$ as in ⟨1⟩2 and each evaluation at $it_{\mu'i}$ by $\sum_j\bar c_j\,\cdot\,(\tau_j)$. **Proof.** The left side is then the plane value of one array on the half ring, of total time $2t_0+(m-1)a$. Its double consists of the double of $\Psi_1$, the combination of the $u_{\mu\mu'}$, and the adjoint of the first. By Lemma 5(iii) it converges in norm, where $N_1$ is the limit of the double of the array of $\Psi_1$. If $\Psi_1=\Omega$ the last factor is $e^{-(b-\tau_m)D}$ or its mirror analogue and Lemma 5(iii) applies with $N_1=1$. Use (6).
>
> ⟨2⟩2. QED. **Proof.** Write each combination as the evaluation plus an error functional of norm at most $\varepsilon$ on $H^\infty(\mathcal R)$. Apply the functionals one variable at a time to matrix elements. All partial evaluations of a bounded separately analytic function are bounded separately analytic functions. So the total error on each side is at most $((1+\varepsilon)^{2m}-1)$ times the bounds in ⟨1⟩1 and ⟨1⟩3, uniformly over unit vectors. The limit in $n$ was taken in ⟨2⟩1 for each fixed combination. Now let $\varepsilon\to0$.

⟨1⟩5. $u_{\mu\mu'}(-it_\mu,it_{\mu'})=e^{-bD}\alpha_{t_{\mu1}}(\hat X_{\mu1})\alpha_{-t_{\mu'1}}(\widehat{X^{\rm r}_{\mu'1}})e^{-aD}\cdots e^{-aD}\alpha_{t_{\mu m}}(\hat X_{\mu m})\alpha_{-t_{\mu'm}}(\widehat{X^{\rm r}_{\mu'm}})e^{-bD}$. **Proof.** A factor at depth $d+\tau$ enters as $e^{-(d+\tau)D}\hat Xe^{(d+\tau)D}$. Put $\tau_i=-it_{\mu i}$ and $\tau_i'=it_{\mu'i}$.

⟨1⟩6. QED. **Proof.** Let $a\downarrow0$ in ⟨1⟩4 at fixed $G$ and $b$. On $\mathcal K$ and on $\mathfrak h$ the products converge strongly, by TC10(i) and since $D$ is an operator on $\mathfrak h$. On $\mathfrak h$ the last factor $e^{-bD}$ is compact, so convergence is in norm. By (RC) all factors from $I$ commute with all mirror factors. So the limit is $e^{-bD}\hat G\hat G^{\rm r}e^{-bD}$, and the left side tends to $|\langle\Phi,G_{\rm pl}\Phi\rangle|$. ∎

## 2. The map respects time

**Output TC11 (conditional on (RC)).** *Assume (Heat) and (RC) with window $\Delta$ for $I$. There is exactly one normal unital star homomorphism $\iota:M_{\rm ring}(I;\Delta)\to M_{\rm pl}(I;\Delta)$ with*
$$\iota(\alpha_t(\hat X))=\alpha^{\rm pl}_t(X|_{\mathcal K})\qquad(X\in\mathfrak P(I),\ |t|<\Delta).$$
*It is onto and extends the map of TC10 on $\{\hat X:X\in\mathfrak P(I)\}''$. If $x\in M_{\rm ring}(I;\delta)$ and $|s|\le\Delta-\delta$, then $\iota(\alpha_s(x))=\alpha_s^{\rm pl}(\iota(x))$. For $0\le A\le1$ in $M_{\rm ring}(I;\Delta)$, $\langle\Omega,\iota(A)\Omega\rangle^2\le c^2\operatorname{Tr}(e^{-D}A)/\operatorname{Tr}e^{-D}$.*

⟨1⟩1. The vectors $\Phi$ of Lemma 6 span a dense subspace of $\mathcal K$. **Proof.** TC10 ⟨1⟩1, and the last time in (5) can be enlarged.

⟨1⟩2. $\hat G=0$ implies $G_{\rm pl}=0$, and $\|G_{\rm pl}\|\le\|\hat G\|$. **Proof.** $(G^*G)^N$ is a polynomial. If $\hat G=0$, (7) for $G^*G$ gives $G_{\rm pl}\Phi=0$ for all $\Phi$ of ⟨1⟩1. In general (7) gives $\langle\Phi,(G_{\rm pl}^*G_{\rm pl})^N\Phi\rangle\le C_\Phi\|\hat G\|^{2N}$ with $C_\Phi$ independent of $N$. So the spectral projection of $G_{\rm pl}^*G_{\rm pl}$ for $(\|\hat G\|^2,\infty)$ annihilates every $\Phi$.

⟨1⟩3. $\hat G\mapsto G_{\rm pl}$ extends to a normal star homomorphism of $M_{\rm ring}(I;\Delta)$. **Proof.** Let $\hat G_i\to0$ strongly with $\|\hat G_i\|\le1$ and $\hat K_i=\hat G_i^*\hat G_i$. Since $\hat K_i$ and $\hat K_i^{\rm r}$ commute, $\|e^{-bD}\hat K_i\hat K_i^{\rm r}e^{-bD}\|\le\|\hat K_ie^{-bD}\|\le\|\hat G_ie^{-bD}\|\to0$, because $e^{-bD}$ is compact. By (7) $G_{i,\rm pl}\Phi\to0$ for all $\Phi$ of ⟨1⟩1. So the map is strongly continuous on bounded sets. Extend as in TC10 ⟨1⟩5.

⟨1⟩4. The statements on the range, on TC10 and on $\alpha_s$. **Proof.** They hold on generators. Use normality and that the image of a normal homomorphism is weakly closed.

⟨1⟩5. QED. **Proof.** For the bound let $G$ be a polynomial with $0\le\hat G\le1$, and use (7) with $\Phi=\Omega=e^{-H/2}\Omega$, $b=t_0=\frac12$. The operators $\hat G$, $\hat G^{\rm r}$ are commuting positive contractions, so the norm in (7) is at most $\operatorname{Tr}e^{-D}\hat G\hat G^{\rm r}\le\operatorname{Tr}e^{-D}\hat G$. This gives $\langle\Omega,G_{\rm pl}\Omega\rangle^2\le e^\kappa\operatorname{Tr}e^{-D}\hat G$, and $e^\kappa\operatorname{Tr}e^{-D}=\lim_{\mathcal U}e^{\kappa_n}q_n(n)=c^2$, so $e^\kappa\operatorname{Tr}(e^{-D}\hat G)=c^2\operatorname{Tr}(e^{-D}\hat G)/\operatorname{Tr}e^{-D}$. Every $0\le A\le1$ in $M_{\rm ring}(I;\Delta)$ is a strong limit of such $\hat G$. By Kaplansky's theorem $A^{1/2}$ is a strong limit of contractions $\hat B_i$ with $\hat B_i^*\to A^{1/2}$ strongly, where the $B_i$ are polynomials, and $\hat B_i^*\hat B_i\to A$. ∎

The two evolutions are generated by different operators, $D$ on the ring and $H$ on the plane. They come from the same rows of faces, $e^{-sD}$ from $(T_{1,n}/\lambda_n)^{sn}$ and $e^{-sH}$ from $(T_l/\lambda_l)^{sn}$ with $l\to\infty$ first.

## 3. The kernel

**Output TC12 (conditional on (RC)).** *In the setting of TC11 let $e_\delta$, $0<\delta<\Delta$, be the largest projection in the kernel of $\iota$ on $M_{\rm ring}(I;\delta)$, and $P=\bigvee_{\delta<\Delta}e_\delta$. Then $P\in M_{\rm ring}(I;\Delta)$, $\iota(P)=0$, $P\ne1$ and $P$ commutes with $D$. If in addition $\ker D=\mathbb C\Omega_c$ and $\Omega_c$ is separating for $M_{\rm ring}(I;\Delta)$, then $P=0$ and $\iota$ is an isomorphism $M_{\rm ring}(I;\delta)\cong M_{\rm pl}(I;\delta)$ for every $\delta<\Delta$.*

⟨1⟩1. $\ker\iota\cap M_{\rm ring}(I;\delta)=e_\delta M_{\rm ring}(I;\delta)$, $e_\delta$ increases with $\delta$, $\iota(P)=0$ and $P\ne1$. **Proof.** The kernel is an ultraweakly closed ideal, and $\iota$ is normal and unital.

⟨1⟩2. $\alpha_t(e_\delta)\le P$ for $|t|\le\delta'-\delta$, $\delta<\delta'<\Delta$. **Proof.** $\alpha_t(e_\delta)\in M_{\rm ring}(I;\delta')$, and $\iota(\alpha_t(e_\delta))=\alpha_t^{\rm pl}(\iota(e_\delta))=0$ by TC11.

⟨1⟩3. $[P,D]=0$. **Proof.** Let $v\in e_\delta\mathfrak h$ and $w\perp P\mathfrak h$. By ⟨1⟩2 $\langle w,e^{itD}v\rangle=0$ for small $|t|$. This function is the boundary value of a bounded analytic function on $\operatorname{Im}t>0$, so it vanishes for all real $t$. Hence $e^{itD}P\mathfrak h\subset P\mathfrak h$ for all $t$.

⟨1⟩4. QED. **Proof.** If $\ker D=\mathbb C\Omega_c$, then $P\Omega_c\in\{0,\Omega_c\}$ by ⟨1⟩3. Since $\Omega_c$ is separating, $P\in\{0,1\}$, and $P\ne1$. ∎

The last two conditions are supplied. (U) of [TC4](nearby-sizes.md#1-two-rings-of-nearly-equal-size) gives the first one. The second is a property of Reeh–Schlieder type and is not derived here.

## 4. Short arcs

For some marks (RC) is a consequence of bounded heat. The source is the reviewed study PR166, on `main` since commit `eacb56c`. It is used in this section only.

| Input from PR166 | Statement used |
|---|---|
| [DP3(i), (Sq)](../diagonal-propagation/lattice.md#1-dp3-one-closed-number-controls-all-shapes) | For the rule of [entropy.md §1](entropy.md#1-inputs) the bound (Sq) on one orbit follows from (Heat) and a bound at the first size |
| [DP5](../diagonal-propagation/lattice.md#3-dp5-the-limit-on-the-circle) with ⟨1⟩2, ⟨1⟩3, ⟨1⟩6 | Along $\mathcal U$, the coupons have weak matrix-element limits $\pi$ on $\bigoplus_p\mathcal H_p$, the heat has the trace limits of DP5, and $V$ implements the limits of even-translation conjugations of marks. The restriction to $\mathcal H_1$ satisfies the hypotheses (N) and (DR) of DP2. The marks of an open arc $K$, $\lvert K\rvert<\frac12$, are the $\pi(X)$ for **all** bounded families $X$ supported in $nK_0$ for a compact $K_0\subset K$ |
| [DP2(iii)](../diagonal-propagation/propagation.md#2-dp2-commutation-from-diagonal-readings) | Let $r_1,r_2$ be the gaps between arcs $K,L$ with disjoint closures and $\max(\lvert K\rvert,\lvert L\rvert)<w<\min(r_1,r_2)$, $G=r_1+r_2-w$. Marks $x$ of $K$ and $y$ of $L$ satisfy $[x,e^{-iuD}ye^{iuD}]=0$ if $\sinh^2\frac{\pi u}G<\sin\frac{\pi r_1}G\sin\frac{\pi r_2}G$ |
| [DP2.2](../diagonal-propagation/propagation.md#4-dp22-short-marks-in-arcs-of-any-length) | For arcs $K,L$ of any length with disjoint closures and $0<w<\min(r_1,r_2,\frac12)$, all marks of arcs shorter than $w$ with closure in $K$ and in $L$ commute in this sense for $\lvert u\rvert<\tau_w$, with $\tau_w>0$ depending on $r_1,r_2,w$ only |

**Output TC13.** *Assume (Heat). Let $I=(a,b)$ with $0<a<b<\frac12$. The gaps between $I$ and $I^{\rm r}$ are $2a$ and $1-2b$. Put $r=\min(2a,1-2b)$.*

*(i) If $b-a<r$, then (RC) holds for $I$. A window $\Delta>0$ is admissible if for some $w$ with $b-a<w<r$ and $G=1-2(b-a)-w$ one has $\sinh^2\frac{2\pi\Delta}G\le\sin\frac{2\pi a}G\sin\frac{\pi(1-2b)}G$. So for these arcs TC11 and the first two sentences of TC12 hold under (Heat) alone.*

*(ii) For every $I$ and $0<w<r$ let $\mathfrak S\subset\mathfrak P(I)$ be the union of the $\mathfrak P(I')$ over open intervals $I'$ with closure in $I$ and $|I'|<w$. With $\Delta=\frac12\tau_w$ the statements of TC11 and the first two sentences of TC12 hold under (Heat) alone with generator set $\mathfrak S$ and reflected generator set $\mathfrak S^{\rm r}=\{X^{\rm r}:X\in\mathfrak S\}$. The spaces $\mathfrak h$ and $\mathcal K$ are the spaces of TC10.*

⟨1⟩1. PR166 applies along $\mathcal U$. **Proof.** The rule is its input (L). For (Sq) use DP3(i) on $2\mathcal N$. At the first size $\nu$ the number to be bounded is finite, since $f$ is finite.

⟨1⟩2. There is a unitary $W:\mathfrak h\to\mathcal H_1$ with $W\hat XW^*=\pi(X)|_{\mathcal H_1}$ for all bounded families $X$ of coupons, and $e^{-iuD'}=e^{iu\kappa}We^{-iuD}W^*$ for the generator $D'$ of DP5 on $\mathcal H_1$.

> ⟨2⟩1. At size $n$ the generators on the unit puncture differ by the number $\kappa_n$. **Proof.** PR166 divides $T_n$ by $e^{fn}$ and we divide by $\lambda_n$. So its generator is $D_n-n(\Lambda_n-fn)=D_n-\kappa_n$, with bounded $\kappa_n$.
>
> ⟨2⟩2. QED. **Proof.** DP5 uses orthonormal eigenvectors $\bar e_i^{(n)}$ of $T_{1,n}$, also in the order of the levels but perhaps different from $e_i^{(n)}$. The numbers $\langle\bar e_i^{(n)},e_j^{(n)}\rangle$ vanish unless the levels are equal. So for $M\notin\{\ell_i\}$ and $\mathcal U$-almost all $n$ they form a unitary matrix on the finitely many indices with $\ell_i<M$. The limits of the entries define a unitary $W$ that carries $D$ to $D'+\kappa$. On finitely many indices the matrices of $X_n$ in the two bases are related by these unitary matrices, and this passes to the limit.

⟨1⟩3. (i) holds. **Proof.** Let $|s|<2\Delta$. Choose an open interval $K\supset[a,b]$ with closure in $(0,\frac12)$, so close to $I$ that $|K|<w$, that $w$ is below both gaps between $K$ and $K^{\rm r}$, and that the inequality in DP2(iii) holds for $K,K^{\rm r},w$ at $u=s$. This is possible by continuity, because at $I$ it holds strictly for this $s$. For $X\in\mathfrak P(I)$ and $Y\in\mathfrak P^{\rm r}(I^{\rm r})$, $\pi(X)$ is a mark of $K$ and $\pi(Y)$ one of $K^{\rm r}$. DP2(iii) on $\mathcal H_1$ and ⟨1⟩2 give $[\hat X,e^{-isD}\hat Ye^{isD}]=0$, in which the phases cancel. This is $[\alpha_s(\hat X),\hat Y]=0$ after conjugation with $e^{isD}$.

⟨1⟩4. (ii) holds.

> ⟨2⟩1. $[\alpha_s(\hat X),\hat Y]=0$ for $X\in\mathfrak S$, $Y^{\rm r}\in\mathfrak S$ and $|s|<\tau_w=2\Delta$. **Proof.** $r<\frac12$. If $X\in\mathfrak P(I')$, then $\pi(X)$ is a mark of a slightly larger interval, still shorter than $w$ and with closure in $I$. The same holds for $Y$ and $I^{\rm r}$. Use DP2.2 on $\mathcal H_1$ and ⟨1⟩2 as in ⟨1⟩3.
>
> ⟨2⟩2. QED. **Proof.** $\mathfrak S$ consists of physical marks on the half ring, contains $1$ and is closed under adjoints. Lemma 6, TC11 and TC12 use no other property of $\mathfrak P(I)$ than these and (RC) for its elements. In particular they do not use that sums or products of its elements lie in it.

⟨1⟩5. QED. **Proof.** ⟨1⟩3–4. ∎

For an arc centred at $\frac14$ the condition in (i) is $|I|<\frac14$. PR166 supplies commutation and no inclusion of $\alpha_t(\hat X)$ in the algebra of a larger arc.

## 5. Scope

- For arcs that are not shorter than both gaps, and marks not generated by short ones, (RC) is a hypothesis on the ring limit. For injectivity in the smaller windows, TC12 requires the simple unit ground to be separating for the full-window algebra of the generator set under consideration. No rule is shown to have physical marks other than scalars, or bounded heat with a nontrivial dynamical limit.
- TC11 concerns one arc $I$ with closure inside the half ring and times $|t|<\Delta$. It gives no net of algebras, no light cone and no spacetime or conformal covariance.
- Commutation is used in the limit $\mathfrak h$ only. It is not asserted at finite size, nor on charged punctures.
