# What can the charged vectors of vanishing level be?

*23 December 2026. PR167, zeros part (PR167.4–167.6), by Claude Opus 5.6. [Guide and status](README.md) · [Mirror comparison](mirror.md)*

**Question.** Keep one unit gap along a sequence of sizes and let the level of some charged vectors tend to zero. Which charges can do this together, and how does this lower the threshold of the joint test of PR151? What remains if the unit puncture itself has several ground vectors?

**Idea.** In the limit the comparison of the [mirror part](mirror.md) becomes an equality of states on half rings. Each charged zero is then made from the unit ground by a coupon on $L$, and also by one on $R$. The products of these coupons form an algebra.

## 1. The algebra of charged zeros

**Inputs.** Data (L) of [§1](mirror.md#1-setting) with one face on a sequence of even sizes $n\to\infty$ and **one** unit gap $g>0$ for all of them. No heat bound, no joint gap and no statement on charged levels is assumed. Fix a free ultrafilter $\mathcal U$ on the sequence.

$\mathcal K_q$ is the ultraproduct of the Hilbert spaces $K_{q,n}$. A bounded sequence of operators acts on it, with norm the limit of the norms along $\mathcal U$. A class of unit vectors is a unit vector. Let $\tau_q$ be the class of $(T_{q,n}/\lambda_n)^n$, so $0\le\tau_q\le1$, and
$$
 E_q=\ker(1-\tau_q),\qquad P_q\text{ its projection},\qquad N_p=\dim E_p .
$$
The lowest level of $T_{p,n}$ is $e_{p,n}\in[0,\infty]$. $\Omega$ is the class of the unit grounds, $\omega_\zeta=\langle\zeta,\cdot\,\zeta\rangle$ and $\omega=\omega_\Omega$. The unit gap gives
$$
 \tau_1\le P_1+e^{-g}(1-P_1),\qquad E_1=\mathbb C\Omega . \tag{1}
$$
In this section a *patch* of height $j\ge0$ on $L$ is a class of patches of heights $jn$, with values divided by $\lambda_n^{jn}$. The number of words, their coefficients and the numbers $\beta(w)$ of [PR167.1(iv)](mirror.md#2-the-unit-puncture-has-the-largest-spectral-radius) are bounded in $n$. Reversed, symmetric and mirrored patches are defined on these representatives. So all values, also those of $x\cdot\theta y$, are bounded operators. The linear combinations of values $[x]_q$ of all heights form a unital star algebra $\mathfrak B_L$ that acts on every $\mathcal K_q$ and contains $\tau$. $\mathfrak B_R$ is its image under the rotation by $n/2$ cells. In this section a *coupon* is a class of bounded charged coupons on $L$, for one simple $p$. For a coupon $V$ and $j\ge0$, $V^{(q)*}\tau_{pq}^jV^{(q)}$ is the value of a patch. For nonsimple $q$ take direct sums. Below $P$ is the projection of the puncture in question.

**Lemma Z.** *(i) $E_p\ne0$ if and only if $e_{p,n}\to0$ along $\mathcal U$. (ii) Let the ordered levels of $T_{p,n}$ converge entrywise in $[0,\infty]$ along a subsequence in $\mathcal U$, with $m<\infty$ entries tending to zero and the other limits bounded below by a positive number. Then $\dim E_p=m$.*

It restates addition R4 of the [first review](../../reviews/reconstruction/reflected-patches/review-sol.md#added-by-the-referee).

**⟨1⟩1.** Let $b>0$ and let $G_{n}$ be the projection on the levels of $T_{p,n}$ at most $b$. If $[\xi_n]\in E_p$ then $\|(1-G_n)\xi_n\|\to0$ along $\mathcal U$.

**Proof.** With $\tau_{p,n}=(T_{p,n}/\lambda_n)^n$, $1-\tau_{p,n}\ge(1-e^{-b})(1-G_n)$ and these commute. So $\|(1-G_n)\xi_n\|\le(1-e^{-b})^{-1}\|(1-\tau_{p,n})\xi_n\|\to0$.

**⟨1⟩2.** (i) holds.

**Proof.** If $E_p\ne0$, ⟨1⟩1 gives $G_n\ne0$ on a set in $\mathcal U$ for each $b>0$, so $e_{p,n}\to0$ along $\mathcal U$. Conversely unit eigenvectors at the levels $e_{p,n}\to0$ have a class in $E_p$.

**⟨1⟩3.** (ii) holds.

**Proof.** Take $b$ below the other limits. For late $n$ in the subsequence $G_n$ has rank $m$, and the levels on its range tend to zero. The classes of sequences in these ranges form a space of dimension $m$ inside $E_p$, by the classes of orthonormal bases. By ⟨1⟩1 it is all of $E_p$.

**⟨1⟩QED.** Steps 2 and 3.

**Output PR167.4.** *(i) For every $q$ and every unit $\zeta\in E_q$, $\omega_\zeta=\omega$ on $\mathfrak B_L$ and on $\mathfrak B_R$.*

*(ii) For simple $p$ and unit $\xi\in E_p$ there is a coupon $V$ on $L$, contractive on all $\mathcal K_q$, with $V\Omega=\xi$, and there is another on $R$.*

*(iii) $\mu(\xi,\zeta)=V^{(q)}\zeta$ defines maps $E_p\otimes E_q\to E_{pq}$ that depend only on $\xi$, $\zeta$ and $L$, are isometric for simple $p$, and extend to a natural, associative product with unit $\Omega$.*

*(iv) $N_p=N_{\bar p}\le d_p$. The product makes $A=\bigoplus_pN_p\,p$ a connected special dagger Frobenius algebra $(A,m_L)$ in $Z(\mathcal C)$ with $mm^*=d_A1$ when $\eta^*\eta=1$, and $d_A=\sum_pd_pN_p\le\mathcal D^2$.*

*(v) Let $h$ be the class of $U^{n/2}$ on the spaces $E_q$, with the phase for which $h\Omega=\Omega$. It is an isomorphism from $(A,m_L)$ to $(A,m_Lc_{A,A})$, and $h^2$ is the twist. If $h=1$ on every $E_p$, then $A$ is commutative with trivial twist.*

**Commutativity is not asserted without the condition $h=1$.**

**⟨1⟩1.** For a symmetric patch $x$ of height $j\ge1$ with value $X$ and unit $\zeta\in E_q$, $\omega_\zeta(X)+\omega_\zeta(\theta X)=2\omega(X)$, where $\theta X=[\theta x]$ for the chosen representative $x$.

> **⟨2⟩1.** For real $s$ the operators $R_q(s)=\tau_q^j+s(X+\theta X)+s^2[x\cdot\theta x]_q$ are self-adjoint and $\|R_q(s)\|\le\|R_1(s)\|$.
>
> **Proof.** $R_q(s)$ is the class of $[(1+sx)\cdot\theta(1+sx)]_q$, with $1+sx$ symmetric. Apply PR167.1(ii) and (iii) at each $n$.
>
> **⟨2⟩2.** $\|R_1(s)\|\le1+s\,\omega(X+\theta X)+O(s^2)$ as $s\to0$.
>
> **Proof.** Apply the following to $B=X+\theta X$, $C=[x\cdot\theta x]_1$, $E=E_1$ and $d=1-e^{-gj}$, by (1). Let a positive contraction be $1$ on a finite-dimensional reducing subspace $E$ and at most $1-d$ on its complement, and let $B$, $C$ be bounded and self-adjoint. After adding $sB+s^2C$ the blocks of $E$ and $E^\perp$ are at most $1+\max\operatorname{spec}(sP_EBP_E|_E)+s^2\|C\|$ and $1-d+|s|\|B\|+s^2\|C\|$. For small $|s|$ they differ by at least $\frac d2$, and the off-diagonal block is at most $|s|\|B\|+s^2\|C\|$. So the largest spectral value exceeds the first bound by at most $\frac2d(|s|\|B\|+s^2\|C\|)^2$. The spectrum is bounded below by $-|s|\|B\|-s^2\|C\|$, and its largest value is at least $1-|s|\|B\|-s^2\|C\|$. So for small $|s|$ the largest value is the norm.
>
> **⟨2⟩QED.** $\|R_q(s)\|\ge\langle\zeta,R_q(s)\zeta\rangle=1+s\,\omega_\zeta(X+\theta X)+O(s^2)$. Let $s\to0$ with both signs. By [PR167.2 ⟨1⟩1](mirror.md#3-a-different-mirror-average-costs-energy), $\omega(\theta X)=\overline{\omega(X)}=\omega(X)$.

**⟨1⟩2.** (i) holds.

> **⟨2⟩1.** Let $x$ be symmetric of height $j\ge0$ with value $X$, and $Z=X-\omega(X)\tau^j$. Then $\omega_\zeta(Z)=0$.
>
> **Proof.** For $i\ge1$, $Z\tau^iZ$ is the value of a symmetric patch of height at least one, and $\theta(Z\tau^iZ)=\theta(Z)\tau^i\theta(Z)\ge0$. As $\tau^i\ge|\zeta\rangle\langle\zeta|$, by ⟨1⟩1 and (1)
> $$
>  |\omega_\zeta(Z)|^2\le\omega_\zeta(Z\tau^iZ)\le2\,\omega(Z\tau^iZ)\le2e^{-gi}\|Z\|^2 .
> $$
> The last bound uses $P_1Z\Omega=\omega(Z)\Omega=0$. Let $i\to\infty$.
>
> **⟨2⟩QED.** $\omega_\zeta(\tau^j)=1$, so $\omega_\zeta(X)=\omega(X)$. A patch is $x_1+ix_2$ with $x_1,x_2$ symmetric, and values of several heights add. For $\mathfrak B_R$ rotate by $n/2$ cells, which preserves $E_q$ and $\mathbb C\Omega$.

**⟨1⟩3.** (ii) holds.

**Proof.** Let $\xi$ be the class of unit vectors $\xi_n\in K_{p,n}$. The distance $\delta_n$ of the vector states of $\xi_n$ and $\Omega_n$ on $\mathfrak A_n(R)$ tends to zero along $\mathcal U$. Otherwise self-adjoint contractions $a_n$ separate them by a fixed amount on a set in $\mathcal U$, and their class contradicts (i). The construction of [PR167.3 ⟨1⟩5](mirror.md#4-each-half-ring-separately) uses only this distance. It gives coupons $V_n$ on $L$, contractive in every puncture, with $\|V_n\Omega_n-\xi_n\|^2\le\delta_n$. Exchange $L$ and $R$ for the second claim.

**⟨1⟩4.** Let $V$ be a coupon adding $p$ and $\zeta\in E_q$. Then $\|V^{(q)}\zeta\|=\|V\Omega\|\,\|\zeta\|$ and $\|PV^{(q)}\zeta\|=\|PV\Omega\|\,\|\zeta\|$. If $V\Omega\in E_p$ then $V^{(q)}\zeta\in E_{pq}$.

**Proof.** By (i) the expectations of $V^*V$ and of $V^*\tau^jV$ in unit $\zeta$ and in $\Omega$ agree. In the second let $j\to\infty$, where $\tau^j\to P$ strongly. If $V\Omega\in E_p$ the two norms agree.

**⟨1⟩5.** (iii) holds.

**Proof.** If $V\Omega=V'\Omega$, apply ⟨1⟩4 to $V-V'$. This gives independence of the choice and linearity in $\xi$. For fixed $\xi$, ⟨1⟩4 and polarisation in $\zeta$ give $\mu(\xi,\cdot)^*\mu(\xi,\cdot)=\|\xi\|^21_{E_q}$. Polarisation in $\xi$ gives $\mu(\xi,\cdot)^*\mu(\xi',\cdot)=\langle\xi,\xi'\rangle1_{E_q}$, so $\mu$ is isometric on the Hilbert tensor product. For a central arrow $v:w\to q$, $K(1_p\otimes v)V^{(q)}=V^{(w)}K(v)$ by A70.1. For an arrow in the added charge precompose the coupon. This extends $\mu$ to all objects of the centre by simple resolutions. By the finite computation in [A70.3 ⟨1⟩2](../../charged-spectators.md#3-composition-neutral-action-and-exchange) the composite of coupons for $\xi\in E_p$ and $\zeta\in E_r$ is one coupon adding $pr$, resolved into coupons for its simple summands. It takes $\Omega$ to $\mu(\xi,\zeta)$. So it represents $\mu(\xi,\zeta)$, which is associativity. The identity represents $\Omega$.

**⟨1⟩6.** $J\xi=PV^\sharp\Omega$, for a coupon with $V\Omega=\xi$, defines an antilinear map $E_p\to E_{\bar p}$ with $J^2=1$. For simple $p,q,w$, an isometry $v:w\to pq$ and $L_{q,v}=K(v)\mu(\xi,\cdot):E_q\to E_w$, with $\widetilde v$ as in A70.1,
$$
 L_{q,v}^*=\sqrt{d_w/d_q}\;K(\widetilde v)\,\mu(J\xi,\cdot)\big|_{E_w} . \tag{2}
$$

> **⟨2⟩1.** For every coupon $V$ adding $p$ and $\zeta\in E_w$, $PV^{(w)}\zeta=\mu(PV\Omega,\zeta)$.
>
> **Proof.** By (ii) a multiple $V'$ of a contractive coupon has $V'\Omega=PV\Omega$. Then $P(V-V')\Omega=0$, and ⟨1⟩4 gives $P(V-V')^{(w)}\zeta=0$, while $V'^{(w)}\zeta\in E_{pw}$.
>
> **⟨2⟩2.** For every coupon $V$ adding $p$, the adjoint of $K(v)\mu(PV\Omega,\cdot):E_q\to E_w$ is $\sqrt{d_w/d_q}\,K(\widetilde v)\,\mu(PV^\sharp\Omega,\cdot)$.
>
> **Proof.** Compress the second line of A70.1 (1) by the projections $P$, which commute with $K(\cdot)$. Apply ⟨2⟩1 to $V$ and to $V^\sharp$.
>
> **⟨2⟩3.** With $R'_p=d_p^{-1/2}R_p:1\to\bar pp$, for every coupon $V$ adding $p$ and every $\chi\in E_p$
> $$
>  \sqrt{d_p}\,\langle\Omega,K(R'_p)\mu(PV^\sharp\Omega,\chi)\rangle=\langle PV\Omega,\chi\rangle . \tag{3}
> $$
>
> **Proof.** This is ⟨2⟩2 for $q=1$, $w=p$, $v=1$, where $\widetilde v=R'_p$, evaluated between $\Omega$ and $\chi$.
>
> **⟨2⟩4.** $PV\Omega=0$ implies $PV^\sharp\Omega=0$.
>
> **Proof.** Put $\kappa=PV^\sharp\Omega\in E_{\bar p}$ and let a coupon $W$ adding $\bar p$ have $W\Omega=\kappa$. By (3) for $V$, $\langle\Omega,K(R'_p)\mu(\kappa,\chi)\rangle=0$ for all $\chi\in E_p$. As $(W^\sharp)^\sharp=W$, with the double dual and interchanged cups of A54.2, (3) for $W^\sharp$ gives $\langle PW^\sharp\Omega,\chi\rangle=0$ for all $\chi$. So $PW^\sharp\Omega=0$, and (3) for $W$ gives $\langle\kappa,\chi'\rangle=0$ for all $\chi'\in E_{\bar p}$.
>
> **⟨2⟩QED.** By ⟨2⟩4 and antilinearity of $V\mapsto V^\sharp$, $J$ is well defined and antilinear. (2) is ⟨2⟩2. Let $V\Omega=\xi$ and $W\Omega=J\xi$. By (3) for $V$ and for $W^\sharp$, $\langle\xi,\chi\rangle=\langle PW^\sharp\Omega,\chi\rangle=\langle J^2\xi,\chi\rangle$ for all $\chi\in E_p$.

**⟨1⟩7.** $J$ is antiunitary and $N_p=N_{\bar p}\le d_p$.

> **⟨2⟩1.** For orthonormal $\chi_i\in E_{\bar p}$, $\sum_i\|J\chi_i\|^2\le d_p$.
>
> **Proof.** By (3) for a coupon representing $J\chi$, $\langle\Omega,K(R'_p)\mu(\chi,\xi)\rangle=d_p^{-1/2}\langle J\chi,\xi\rangle$ on $E_{\bar p}\otimes E_p$. As $R'_p$ is an isometry, $K(R'_p)$ is a contraction, and $\mu$ is isometric. So the left side is a bounded functional of norm at most one on the Hilbert tensor product. The sum of the squares of its values on an orthonormal product basis is at most one.
>
> **⟨2⟩2.** $N_p<\infty$ for every $p$.
>
> **Proof.** For unit $\xi$ and $V$ as in (ii), $\|t\|\le\sqrt{d_p}$, and $V^{\sharp*}V^\sharp$ is the action of $tt^*\le d_p$ by A70.1 (1). So $\|J\|\le\sqrt{d_p}$. With $J^2=1$ each term in ⟨2⟩1 is at least $1/d_p$, which gives $N_{\bar p}\le d_p^2$.
>
> **⟨2⟩3.** $\|J\xi\|=1$ for unit $\xi\in E_p$.
>
> **Proof.** For fixed $w$ the $\widetilde v$ resolve $\bar pw$. By (2) and isometry of $\mu$, $\sum_{q,v}\frac{d_q}{d_w}L_{q,v}L_{q,v}^*=\|J\xi\|^21_{E_w}$. For fixed $q$ the $v$ resolve $pq$, so $\sum_{w,v}L_{q,v}^*L_{q,v}=1_{E_q}$. Take traces, which are finite by ⟨2⟩2:
> $$
>  \|J\xi\|^2\sum_wd_wN_w=\sum_{q,w,v}d_q\operatorname{Tr}(L_{q,v}L_{q,v}^*)=\sum_qd_qN_q .
> $$
> The sum is nonzero as $N_1=1$.
>
> **⟨2⟩QED.** By ⟨2⟩3 and $J^2=1$, $J$ is antiunitary and $N_p=N_{\bar p}$. The terms in ⟨2⟩1 equal one, so $N_{\bar p}\le d_p=d_{\bar p}$.

**⟨1⟩8.** (iv) holds.

**Proof.** Apply steps ⟨1⟩3–⟨1⟩5 of [PR71.1](../zero-algebra.md#1-the-algebra-on-an-ordered-extraction) to $E_p$, $\mu$ and $J$. They use that the product is natural, associative, unital and isometric for simple charges, the adjoint formula (2), written there as $(K(v)U^\xi_q)^*=K(h_v)U^{J\xi}_w$ with $h_v=\sqrt{d_w/d_q}\,\widetilde v$, antiunitarity of $J$, and $E_1=\mathbb C\Omega$. PR71.1 ⟨1⟩3 uses its exchange formula (2) only for the assertion $mc_{A,A}=m$. That assertion is dropped here, and its steps ⟨1⟩4–⟨1⟩5 do not use it. Finally $\sum_pd_pN_p\le\sum_pd_p^2=\mathcal D^2$.

**⟨1⟩9.** (v) holds.

> **⟨2⟩1.** Let $\mu_R$ be the product from coupons on $R$. For $\xi\in E_p$, $\zeta\in E_r$, $\mu_R(\zeta,\xi)=K(c_{r,p})\,\mu(\xi,\zeta)$.
>
> **Proof.** Put the cut before $L$ and write $X=Y^{n/2}$. Let $\xi$ be represented by $t$ on $L$ and $\zeta$ by $u'$ on $R$. The second coupon in these coordinates is $(1_X\otimes u')(e^r_X\otimes1)$ by A54.2 ⟨1⟩4. The finite identity in [A70.3 ⟨1⟩3](../../charged-spectators.md#3-composition-neutral-action-and-exchange),
> $$
>  e_X^r(1_{\underline r}\otimes t)=(t\otimes1_{\underline r})(1_{\underline p}\otimes e_X^r)(e_{\underline p}^r\otimes1_X),
> $$
> gives $V_R^\zeta V_L^\xi\Omega=K(c_{r,p})V_L^\xi V_R^\zeta\Omega$. The left side is $\mu_R(\zeta,\xi)$ and the last vector is $\mu(\xi,\zeta)$.
>
> **⟨2⟩2.** $h\mu(\xi,\zeta)=\mu_R(h\xi,h\zeta)$.
>
> **Proof.** $U^nf=f\theta_q$ on $K_q$ by A1. So $U^{n/2}\Omega_n=\varphi_n\Omega_n$ with $\varphi_n^2=1$, and $h$ is the class of $\varphi_nU^{n/2}$. It commutes with $\tau$ and $K(\cdot)$. By A54.2 ⟨1⟩4 ⟨2⟩1 with incoming $q$, $V_R^{(q)}:=U^{n/2}V^{(q)}U^{-n/2}$ is the family of the same coupon on $R$. If $V\Omega=\xi$ then $V_R\Omega=h\xi$, and $hV^{(q)}\zeta=V_R^{(q)}h\zeta$.
>
> **⟨2⟩QED.** ⟨2⟩1 says $m_R=m_Lc_{A,A}$. By ⟨2⟩2 $h$ is an isomorphism from $m_L$ to $m_R$. $h^2$ is the class of $U^n$, the twist. If $h=1$ on every $E_p$, then $m_L=m_Lc_{A,A}$ and the twist of $A$ is trivial.

**⟨1⟩QED.** Steps 2, 3, 5, 8 and 9.

## 2. The threshold of the joint test

**Output PR167.5.** *Let $\mathfrak Q$ be the set of underlying objects $\bigoplus_pN_pp\ne1$ of connected special dagger Frobenius algebras in $Z(\mathcal C)$ with $N_p\le d_p$, $a_{\mathcal C}=\min\{\sum_pd_pN_p\}$ over $\mathfrak Q$, and $\mathcal P$ any set of nonunit simple labels that meets the support of every member of $\mathfrak Q$. Then $\mathfrak Q$ is finite and nonempty and $2\le a_{\mathcal C}\le\mathcal D$.*

*The set $\mathcal P$ is fixed before the sizes. (i) Let data (L) hold for one face on a sequence of even sizes $n\to\infty$ with one unit gap $g>0$. The lowest levels of all nonunit punctures are bounded below by one positive number at large $n$ if and only if $\liminf_ne_{p,n}>0$ for every $p\in\mathcal P$. It is sufficient that $\liminf_n\Delta(\xi_{p,n})>0$ for a lowest eigenvector $\xi_{p,n}$ in each $p\in\mathcal P$ with $K_{p,n}\ne0$.*

*(ii) Let the sizes be one doubling orbit $\{\nu2^k\}$, $\nu\ge4$ even, with $T_{1,n}\ne0$ and (Heat) of [VR4](../vacuum-return/limits.md#1-the-set-of-limits), and let every closed limit have a simple ground in the unit puncture. Then in every closed limit the joint ground weight $|N|=\sum_pd_pN_p$ is $1$ or $d_A$ with $A\in\mathfrak Q$. The equivalent conditions of [VR5](../vacuum-return/limits.md#2-the-joint-test) hold if and only if*
$$
 \liminf_n\frac{\operatorname{Tr}T_{1,2Kn}^{\,n}}{\mathcal D\,(\operatorname{Tr}T_{1,Kn}^{\,n})^2}>\frac1{a_{\mathcal C}}\qquad\text{for some }K=2^J,\ J\ge1. \tag{4}
$$

**⟨1⟩1.** The statements on $\mathfrak Q$ and $a_{\mathcal C}$ hold.

**Proof.** $N_p\le d_p$ leaves finitely many objects. By [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do) there is a face as in (L) for which every $T_{q,n}$ is a projection and $\dim T_{p,n}K_{p,n}=v^0_p=\dim\operatorname{Hom}(\underline p,1)$. It has $v^0_1=1$, so (L) holds with every unit gap $g$. PR167.4 and Lemma Z give an algebra with $N=v^0$ and $\sum_pd_pv^0_p=\mathcal D>1$. So $\bigoplus_pv^0_pp\in\mathfrak Q$. A member of $\mathfrak Q$ contains the unit once and some $p\ne1$ with $d_p\ge1$.

**⟨1⟩2.** (i) holds.

**Proof.** Suppose $e_{p,n}\to0$ along a subsequence for some $p\ne1$. Choose $\mathcal U$ on it. By Lemma Z $E_p\ne0$, so $A\ne1$ and $E_{p'}\ne0$ for some $p'\in\mathcal P$. Hence $\liminf_ne_{p',n}=0$. The converse is immediate. The last claim is [PR167.2](mirror.md#3-a-different-mirror-average-costs-energy) (7), after lowering $g$ to at most $n$. If all levels of $T_{p,n}$ are infinite nothing is to be shown at that $n$.

**⟨1⟩3.** The first claim of (ii) holds.

**Proof.** By VR4 ⟨1⟩2 ⟨2⟩2 the levels converge along subsequences with multiplicity. The top of the unit puncture is simple with a uniform gap at large $n$. Otherwise a second unit level tends to zero on a subsequence, and a closed limit has $N_1\ge2$. For $\mathcal U$ on a convergent subsequence $\dim E_p$ is the multiplicity of the level zero in the limit, by Lemma Z(ii). Apply PR167.4(iv). A closed limit at another shift is a limit along a shifted subsequence.

**⟨1⟩4.** The equivalence in (ii) holds.

**Proof.** In the notation $Q_n(m)=\lambda_n^{-m}\sum_pd_p\operatorname{Tr}T_{p,n}^m$ of VR0 the ratio in (4) is $Q_n(2Kn)/Q_n(Kn)^2$ by VR5 ⟨1⟩2, and it is at most $1/Q_n(Kn)$ because $Q_n$ is nonincreasing. Under (4), $|N|\le\limsup_nQ_n(Kn)<a_{\mathcal C}$ in every closed limit, so $|N|=1$ by ⟨1⟩3. This is VR5(d). Conversely VR5(b) gives (4), as $a_{\mathcal C}\ge2$.

**⟨1⟩QED.** Steps 1–4.

If $a_{\mathcal C}=2$, (4) is the condition VR5(b) and nothing is gained in the threshold.

## 3. Several ground vectors in the unit puncture

**Inputs.** As in §1, with the unit gap replaced by a cluster. For a fixed $r\ge1$ exactly $r$ eigenvectors of $T_{1,n}$ have levels at most $\delta_n\to0$, and all other levels of $T_{1,n}$ are at least $g>0$. So $E_1\cong\mathbb C^r$ and $\tau_1\le P_1+e^{-g}(1-P_1)$.

**Output PR167.6.** *For every object $q$ the rule $\Phi_q:P_1[x]_1P_1\mapsto P_q[x]_qP_q$, over patches $x$ on $L$, is a well-defined unital star homomorphism from the finite-dimensional algebra $P_1\mathfrak B_LP_1$ on $E_1$. So for every unit $\zeta\in E_q$ there are orthonormal $\zeta_i\in E_1$ and $c_i\ge0$, $\sum_ic_i=1$, with $\omega_\zeta=\sum_ic_i\,\omega_{\zeta_i}$ on $\mathfrak B_L$.*

**⟨1⟩1.** For a symmetric patch of height $j\ge1$ with value $X$ and unit $\zeta\in E_q$, $\omega_\zeta(X+\theta X)\le\max\operatorname{spec}P_1(X+\theta X)P_1|_{E_1}$.

**Proof.** As in PR167.4 ⟨1⟩1 with $s>0$. The perturbation argument of ⟨2⟩2 there applies to the $r$-dimensional space $E=E_1$. So $\|R_1(s)\|\le1+s\max\operatorname{spec}P_1(X+\theta X)P_1|_{E_1}+O(s^2)$.

**⟨1⟩2.** If $z$ is symmetric with value $Z$ and $P_1ZP_1=0$, then $P_qZP_q=0$.

**Proof.** The antiunitary $\Theta$ of PR167.2 ⟨1⟩1 ⟨2⟩1–2 commutes with $T_1$, whether or not the top is simple. So it preserves $E_1$ and $P_1\theta(Z)P_1=0$. As $\tau_1^i\le P_1+e^{-gi}$, $P_1Z\tau^iZP_1\le e^{-gi}\|Z\|^2$ for $i\ge1$, and the same holds for $\theta(Z)$. By ⟨1⟩1, $\|P_qZ\zeta\|^2\le\omega_\zeta(Z\tau^iZ)\le\omega_\zeta(Z\tau^iZ+\theta(Z\tau^iZ))\le2e^{-gi}\|Z\|^2$. Let $i\to\infty$.

**⟨1⟩3.** $\Phi_q$ is well defined, linear, unital and compatible with adjoints.

**Proof.** Replacing $x$ by $x\tau^i$ changes neither $P_1[x]P_1$ nor $P_q[x]P_q$. So finitely many patches may be given one height, and every element of $P_1\mathfrak B_LP_1$ is $P_1[x]P_1$ for one patch. For two patches with the same image apply ⟨1⟩2 to the symmetric parts of their difference.

**⟨1⟩4.** $P_1\mathfrak B_LP_1$ is an algebra and $\Phi_q$ is multiplicative.

**Proof.** $P_1[x]\tau^i[y]P_1\to P_1[x]P_1[y]P_1$ in norm. The space $P_1\mathfrak B_LP_1$ is finite dimensional, hence closed, and contains the limit. $\Phi_q$ is linear on a finite-dimensional space, hence continuous. It takes the left side to $P_q[x]\tau^i[y]P_q$, which tends strongly to $P_q[x]P_q[y]P_q$.

**⟨1⟩QED.** $\omega_\zeta([x])=\langle\zeta,\Phi_q(P_1[x]P_1)\zeta\rangle$ is a state of a unital star algebra on $E_1$. Extend it to a state of $B(E_1)$ and diagonalise its density.

**Scope.** For $r\ge2$ no algebra in $Z(\mathcal C)$ is asserted, and $r$ is not bounded. A charged zero never shows a half-ring state that is absent from the unit puncture.
