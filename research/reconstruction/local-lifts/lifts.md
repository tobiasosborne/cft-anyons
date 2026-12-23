# Can the evolved mark be performed inside a slightly larger arc?

*PR175, lifting part (LM2–LM4) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and status](README.md) · [Commutation](commutation.md) · [A rate towards equal time](rate.md) · [Towards slope one](intersection.md)*

**Question.** Commutation with the exterior is a weak statement about limits. Are there actual coupons of a larger arc that perform the evolved operation on all states of bounded energy, with adjoints and products?

**Answer.** Yes, on the **unit** puncture. There the coupons of an arc and those of its complement are exact commutants of each other at every finite size. [L78](../../local-reconstruction.md) turns commutation with all weak limits of the exterior into lifts. LM1 supplies this commutation.

**Notation.** The setting is that of [commutation.md §0](commutation.md#0-setting). From here on everything is on the unit puncture.

- $K_n=\operatorname{Hom}(1,u^{2n})$. $M_n(J)\subset B(K_n)$ is the represented algebra of the coupons on the cells in $J$. The map from coupons to $B(K_n)$ can have a kernel if $J$ or $J^c$ has few cells. Each element of the image is the image of a coupon of the same norm, the one that is zero on the blocks that do not occur. So bounded sequences in the image are bounded sequences of coupons, and $\pi$ and $\Pi(J)$ on $\mathcal H_1$ are the same for both. $J^c$ is the complement of $J$.
- Let $\mathbb I$ be the set of indices $i$ with $E_i<\infty$ whose vectors $e_i^{(n)}$ lie in $K_n$ for a set of $n$ in $\mathcal U$. Then $\mathcal H_1=\ell^2(\mathbb I)$. For $i\in\mathbb I$ put $V_ne_i=e_i^{(n)}$ if this vector exists, lies in $K_n$ and has $E_i^{(n)}<\infty$, and $V_ne_i=0$ otherwise.
- $\Pi(J)$ denotes from now on the restrictions to $\mathcal H_1$.

**V.** *$V_n:\mathcal H_1\to K_n$ is a partial isometry, $\lim_{\mathcal U}\|V_n^*V_n\xi-\xi\|=0$ for all $\xi$, and $\pi(b)=\lim_{\mathcal U}V_n^*b_nV_n$ weakly.* This is immediate from the definitions and $\|V_n\|\le1$.

## 1. Lossless lifts

**Definition.** Let $\mathcal R(J)$ be the set of all $x\in B(\mathcal H_1)$ for which there are $x_n\in M_n(J)$ with $\sup\|x_n\|<\infty$ and
$$
 \lim_{\mathcal U}\big(\|(x_nV_n-V_nx)\xi\|+\|(x_n^*V_n-V_nx^*)\xi\|\big)=0\qquad(\xi\in\mathcal H_1).                 \tag{1}
$$
Then $(x_n)$ is a *lossless lift* of $x$ in $J$. The norm is the norm of $K_n$. So no part of the output escapes to high energy.

**Lemma H (exact finite duality).** *For every arc $J$ and every $n$, the commutant of $M_n(J)$ in $B(K_n)$ is $M_n(J^c)$.*

**⟨1⟩1.** The cut of the ring may be placed at an end of $J$.

**Proof.** [A1 items 1–2](../../annulus-lattice.md#2-results) with the trivial central object. Moving a word past the cut is unitary and carries coupons to the same coupons in the new position.

**⟨1⟩QED.** Let $X,Y$ be the words of $J,J^c$. By semisimplicity $K_n=\operatorname{Hom}(1,X\otimes Y)=\bigoplus_{x\in\mathcal S}\operatorname{Hom}(x,X)\otimes\operatorname{Hom}(\bar x,Y)$, where $\mathcal S$ is the set of simple $x$ for which both factors are nonzero. $\operatorname{End}(X)$ acts as $\bigoplus_{\mathcal S}B(\operatorname{Hom}(x,X))\otimes1$ and $\operatorname{End}(Y)$ as $\bigoplus_{\mathcal S}1\otimes B(\operatorname{Hom}(\bar x,Y))$. These are commutants of each other. If one of the two arcs contains no cell the claim is trivial.

In another puncture $p$ the image of the coupons on $J^c$ can be a proper subalgebra of the commutant of $M_n(J)$. The commutant also contains operators on $J^c$ that absorb the line of the puncture. So Lemma H is not stated there. If the underlying object of $p$ is invertible the same block argument applies, by [check C of the review](../../reviews/reconstruction/local-lifts/review-sol.md#c-scope-of-the-complementary-algebra). This is not used.

**Lemma W (L78.3 along an ultrafilter).** *(i) $\mathcal R(J)=\Pi(J^c)'$. In particular $\mathcal R(J)$ is a von Neumann algebra.*

*(ii) If $(x_n),(y_n)$ are lossless lifts of $x,y$, then $(x_ny_n)$, $(x_n^*)$ and linear combinations are lossless lifts of $xy$, $x^*$ and the combinations.*

*(iii) A contraction in $\mathcal R(J)$ has a lossless lift by contractions in $M_n(J)$. (iv) $\mathcal R(J)\subset\Pi(J)$.*

**⟨1⟩1.** (ii) and (iv) hold, and $\mathcal R(J)\subset\Pi(J^c)'$.

**Proof.** $(x_ny_nV_n-V_nxy)\xi=x_n(y_nV_n-V_ny)\xi+(x_nV_n-V_nx)y\xi$ and boundedness give (ii). By (1) and V, $V_n^*x_nV_n\to x$ weakly, which is (iv). Let $b_n\in M_n(J^c)$ be bounded and $\xi,\eta\in\mathcal H_1$. By (1) $\langle\xi,V_n^*b_nV_nx\eta\rangle-\langle V_n\xi,b_nx_nV_n\eta\rangle\to0$ and $\langle x^*\xi,V_n^*b_nV_n\eta\rangle-\langle V_n\xi,x_nb_nV_n\eta\rangle\to0$. Since $[b_n,x_n]=0$, $[\pi(b),x]=0$.

**⟨1⟩2.** Every unitary $U\in\Pi(J^c)'$ lies in $\mathcal R(J)$.

> **⟨2⟩1.** Let $(e_j)$ be the basis of $\mathcal H_1$, $p_j>0$, $\sum_jp_j=1$. Put $d_n^2=\min_w\sum_jp_j\|wV_ne_j-V_nUe_j\|^2$ over the unitaries $w\in M_n(J)$. Let $\Delta_n$ be the norm distance, on the unit ball of $M_n(J)'\,\bar\otimes\,B(\overline{\mathcal H_1})$, of the vector functionals of $x_n=\sum_j\sqrt{p_j}\,V_nUe_j\otimes\bar e_j$ and $y_n=\sum_j\sqrt{p_j}\,V_ne_j\otimes\bar e_j$. Then $d_n^2\le\Delta_n$.
>
> **Proof.** This is the first inequality in [L78.2 (3)](../../local-reconstruction.md#2-a-test-on-the-other-side), at one fixed $n$. It uses that $K_n$ is finite dimensional, $M_n(J)$ a unital star algebra and $V_n$ bounded.
>
> **⟨2⟩2.** For fixed $j,k$ put $\eta_n^{jk}=\max_z|\langle e_j,(U^*V_n^*zV_nU-V_n^*zV_n)e_k\rangle|$ over the unit ball of $M_n(J^c)$. Then $\lim_{\mathcal U}\eta_n^{jk}=0$.
>
> **Proof.** The ball is compact. Let $z_n$ attain the maximum. By V the matrix entry tends along $\mathcal U$ to $\langle e_j,(U^*\pi(z)U-\pi(z))e_k\rangle$, and $\pi(z)\in\Pi(J^c)$ commutes with $U$.
>
> **⟨2⟩3.** $\lim_{\mathcal U}\Delta_n=0$.
>
> **Proof.** Replace both vectors by their parts with $j\le r$. Each functional changes in norm by at most $2(\sum_{j>r}p_j)^{1/2}$. A contraction in $M_n(J)'\otimes B(\mathbb C^r)$ has entries $z_{jk}$ in the unit ball of $M_n(J)'=M_n(J^c)$, by Lemma H. So the truncated functionals differ by at most $\sum_{j,k\le r}\sqrt{p_jp_k}\,\eta_n^{jk}$. Take the limit along $\mathcal U$ by ⟨2⟩2, then $r\to\infty$.
>
> **⟨2⟩QED.** Let $w_n$ attain the minimum. By ⟨2⟩1 and ⟨2⟩3, $\|(w_nV_n-V_nU)e_j\|\to0$ for each $j$, hence $(w_nV_n-V_nU)\xi\to0$ for each $\xi$. Since $w_n,U$ are unitary, $w_n^*V_n-V_nU^*=-w_n^*(w_nV_n-V_nU)U^*$.

**⟨1⟩3.** (i) holds.

**Proof.** $\Pi(J^c)$ is closed under adjoints, so $\Pi(J^c)'$ is a von Neumann algebra and is the linear span of its unitaries. Use ⟨1⟩2, (ii) and ⟨1⟩1.

**⟨1⟩4.** (iii) holds.

**Proof.** Let $(x_n)$ lift the contraction $x$, $\|x_n\|\le R$, $R\ge1$. Put $x_n'=x_nq(x_n^*x_n)$ with $q(t)=\min(1,t^{-1/2})$, continuous on $[0,R^2]$. Then $x_n'\in M_n(J)$ and $\|x_n'\|\le1$. Approximate $q$ uniformly on $[0,R^2]$ by polynomials. By (ii) $q(x_n^*x_n)$ is a lossless lift of $q(x^*x)$, which is $1$ since $0\le x^*x\le1$. So $(x_n')$ lifts $x$.

**⟨1⟩QED.** Steps 1–4.

## 2. LM2. The lift

**Output LM2.** *Let $J$ be an open arc, $I\subset J$ a closed arc, and $r_1,r_2>0$ the lengths of the two components of $J\setminus I$. Let $x\in\Pi(I)$ and $|u|<\tau(r_1,r_2)$. Then $\alpha_u(x)\in\mathcal R(J)$.*

*So $\alpha_u(x)$ has a lossless lift $(d_n)$ in $M_n(J)$, by contractions if $\|x\|\le1$. If $(\hat x_n)$ is any lossless lift of $x$, in any arc, then for all $\xi\in\mathcal H_1$*
$$
 \lim_{\mathcal U}\Big(\big\|\big(d_n-e^{-iuD_n}\hat x_ne^{iuD_n}\big)V_n\xi\big\|+\big\|\big(d_n^*-e^{-iuD_n}\hat x_n^*e^{iuD_n}\big)V_n\xi\big\|\Big)=0 .          \tag{2}
$$
*Here functions of $D_n$ are zero on $\ker T_n$. A finite product of operators $\alpha_{u_i}(x_i)$ of this kind, at several times, has the product of their lifts as a lossless lift in $M_n(J)$.*

**⟨1⟩1.** $\alpha_u(x)\in\Pi(J^c)'$.

**Proof.** $J^c$ is a closed arc disjoint from $I$ with gaps $r_1,r_2$. Restrict [LM1](commutation.md#2-lm1-commutation-with-the-whole-exterior) to $\mathcal H_1$.

**⟨1⟩2.** $\lim_{\mathcal U}\|(e^{\pm iuD_n}V_n-V_ne^{\pm iuD})\xi\|=0$ for all $\xi$.

**Proof.** On $e_i$ the difference is $(e^{\pm iuE_i^{(n)}}-e^{\pm iuE_i})e_i^{(n)}$ for a set of $n$ in $\mathcal U$, and $E_i^{(n)}\to E_i<\infty$. The operators have norm at most one.

**⟨1⟩QED.** Lemma W gives the first claim and the lifts, also for products. By ⟨1⟩2, the lift property of $\hat x_n$ and ⟨1⟩2 again, $e^{-iuD_n}\hat x_ne^{iuD_n}V_n\xi-V_n\alpha_u(x)\xi\to0$, and the same holds for adjoints. This is (2).

**What (2) says.** $e^{-iuD_n}\hat x_ne^{iuD_n}=T_n^{iun}\hat x_nT_n^{-iun}$ is the real-time evolution of the transfer. It is not shown to be local at finite size. On states of bounded energy it agrees in the limit, in full output norm, with a coupon of $J$. The raw coupons $c_n$ with $x=\pi(c)$ need not be a lossless lift of $x$. By the case $u=0$ a lossless lift exists in every open arc that contains $I$.

## 3. LM3. A finite-size form without an ultrafilter

$P_n(L)$ is the projection of $K_n$ onto the levels $D_n\le L$.

**Output LM3.** *Let $I\subset J$ and $r_1,r_2$ be as in LM2, $0\le u_0<\tau(r_1,r_2)$, $L\in\mathbb R$, $\varepsilon>0$. There are $\Lambda\ge L$ and $n_0$ such that the following holds for all $n\in\mathcal N$ with $n\ge n_0$, all real $u$ with $|u|\le u_0$ and all contractions $c\in M_n(I)$. There are $L'\in[L,\Lambda]$ and a contraction $d\in M_n(J)$ with*
$$
 \big\|(d-y)P_n(L)\big\|+\big\|(d^*-y^*)P_n(L)\big\|\le\varepsilon,\qquad y=e^{-iuD_n}P_n(L')\,c\,P_n(L')e^{iuD_n}.          \tag{3}
$$

**⟨1⟩1.** Suppose the claim fails for some $u_0,L,\varepsilon$. Then there are $n_1<n_2<\cdots$ in $\mathcal N$, $u_m\in[-u_0,u_0]$ and contractions $c_m\in M_{n_m}(I)$ for integers $m\ge L$ such that for $n=n_m$, $u=u_m$, $c=c_m$ no $L'\in[L,m]$ and no contraction $d\in M_n(J)$ satisfy (3).

**Proof.** Negate the claim with $\Lambda=m$ and $n_0=n_{m-1}+1$.

**⟨1⟩2.** Fix a free ultrafilter $\mathcal U$ on $\mathcal N$ with $\{n_m\}\in\mathcal U$. Put $c_n=c_m$, $u_n=u_m$ for $n=n_m$, and $c_n=0$, $u_n=0$ for other $n$. Let $\mathcal H_1$, $D$ and $V_n$ belong to $\mathcal U$, $x=\pi(c)$ and $u=\lim_{\mathcal U}u_n$. Then $\|x\|\le1$ and $|u|\le u_0$. Let $(d_n)$ be a lift of $\alpha_u(x)$ by contractions in $M_n(J)$.

**Proof.** An infinite subset of $\mathcal N$ belongs to a free ultrafilter. PR166 DP5 holds for every free ultrafilter, and LM2 applies.

**⟨1⟩3.** Let $P(E)$ be the projection of $\mathcal H_1$ onto $D\le E$. There is $L'\ge L$, not an eigenvalue of $D$ on $\mathcal H_1$, with
$$
 \|(1-P(L'))xP(L)\|+\|(1-P(L'))x^*P(L)\|\le\tfrac\varepsilon4 .
$$

**Proof.** $P(L)$ has finite rank, $P(E)\to1$ strongly as $E\to\infty$, and the spectrum of $D$ is discrete.

**⟨1⟩4.** For $n$ in a set of $\mathcal U$, $P_n(L')=V_nP(L')V_n^*$, and the range of $P_n(L)$ is spanned by vectors $V_ne_i$ with $i\in F$, where $F\subset\{i\in\mathbb I:E_i\le L\}$ is a fixed finite set.

**Proof.** By PR166 DP5 ⟨1⟩1 there is $N_0$ such that $E_i^{(n)}\le L'$ implies $i\le N_0$ for large $n$. For each $i\le N_0$ the following have constant truth values on a set of $\mathcal U$: whether $e_i^{(n)}$ lies in $K_n$, whether $E_i^{(n)}\le L$, whether $E_i^{(n)}\le L'$. If the second holds there, then $E_i\le L$. The third holds there exactly if $E_i\le L'$, since $E_i\ne L'$ for $i\in\mathbb I$. For $i\in\mathbb I$ with $i>N_0$ one has $E_i\ge L'$, hence $E_i>L'$. Intersect these finitely many sets.

**⟨1⟩5.** Let $y_n$ be $y$ in (3) with $c_n,u_n$ and this $L'$. Then
$$
 \lim_{\mathcal U}\Big(\|(d_n-y_n)P_n(L)\|+\|(d_n^*-y_n^*)P_n(L)\|\Big)\le\tfrac\varepsilon4 .
$$

**Proof.** By ⟨1⟩4, $y_n=e^{-iu_nD_n}V_nP(L')\big(V_n^*c_nV_n\big)P(L')V_n^*e^{iu_nD_n}$. This involves finitely many matrix entries, which converge, and phases that converge. So $\|y_nV_n\xi-V_n\alpha_u(P(L')xP(L'))\xi\|\to0$ for $\xi\in P(L')\mathcal H_1$, and $\|d_nV_n\xi-V_n\alpha_u(x)\xi\|\to0$. On the finite-dimensional space spanned by $e_i$, $i\in F$, both hold uniformly on the unit ball. So the limit of the first norm is at most $\|\alpha_u(x-P(L')xP(L'))P(L)\|=\|(1-P(L'))xP(L)\|$, because $\alpha_u$ commutes with the spectral projections of $D$ and $P(L')P(L)=P(L)$. The same holds for the adjoints. Use ⟨1⟩3.

**⟨1⟩QED.** By ⟨1⟩5, (3) holds with $d=d_n$ and this $L'$ for a set of $n$ in $\mathcal U$. This set contains $n_m$ for infinitely many $m$, and some of these $m$ are at least $L'$. This contradicts ⟨1⟩1.

**Quantifiers.** $\Lambda$ and $n_0$ depend on $F,\nu,I,J,u_0,L,\varepsilon$ and not on $n,u,c$. The proof is by compactness and gives no value for them and no rate. $L'$ may depend on $c$, $u$ and $n$. One $L'$ for all $c$ is not claimed, since a coupon may send low states to levels just above any given one.

**What is compared.** $y$ is the evolution of $P_n(L')cP_n(L')$, so of the coupon with its inputs **and** its outputs cut at $L'$. The phases act on levels at most $L'$ only, and never on $\ker T_n$. The raw evolved coupon is not compared. LM3 alone does not state that $d$ is a lossless lift of a limit operation. That is LM2.

## 4. LM4. The net on the unit space

**Definition.** For an open arc $J$ let $\mathcal A(J)$ be the von Neumann algebra on $\mathcal H_1$ generated by all $\Pi(I)$ with $I\subset J$ a closed arc. Since $|J|<1$, the interior $J'$ of $J^c$ is an open arc. Put $\mathcal A(J)_+=\bigcap_L\mathcal A(L)$ over the open arcs $L$ that contain the closure of $J$. So the circle without a point is not one of the arcs here.

**Output LM4.** *(i) $\mathcal A(J)\subset\mathcal R(J)$. So every element of $\mathcal A(J)$ has a lossless lift in $M_n(J)$. If $J_1\subset J_2$ then $\mathcal A(J_1)\subset\mathcal A(J_2)$. If $J_1\cap J_2=\varnothing$ then $\mathcal A(J_1)$ and $\mathcal A(J_2)$ commute. $\mathcal A(J)$ is generated by the $\mathcal A(L)$ with $\bar L\subset J$.*

*(ii) If $\bar I\subset J$ and $r_1,r_2$ are the lengths of the components of $J\setminus\bar I$, then $\alpha_u(\mathcal A(I))\subset\mathcal A(J)$ for $|u|<\tau(r_1,r_2)$. This holds in particular if $v_*|u|<\min(r_1,r_2)$, $v_*<1.783$.*

*(iii) $V(y)\mathcal A(J)V(y)^*=\mathcal A(J+y)$ for every open arc $J$ and $y\in\mathbb R$.*

*(iv) $\mathcal A(J')'=\mathcal A(J)_+$ for every open arc $J$. There is a countable set of lengths such that $\mathcal A(J)_+=\mathcal A(J)$ if $|J|$ is not in it.*

*(v) $\mathcal Z=\big(\bigcup_J\mathcal A(J)\big)'$ equals $\bigcap_J\mathcal A(J)$ and is abelian. The algebra $\mathcal Z_0$ of those elements of $\mathcal Z$ that commute with $D$ is generated by countably many minimal projections $q_j$ with sum one, and $V$ commutes with them. The $\mathcal A(J)$ and the bounded functions of $D$ together act irreducibly on each $q_j\mathcal H_1$, and inequivalently for different $j$.*

**⟨1⟩1.** (i) holds.

**Proof.** For a closed $I\subset J$, LM2 with $u=0$ gives $\Pi(I)\subset\mathcal R(J)$, which is a von Neumann algebra by Lemma W. Isotony and the last claim follow from the definition, since every closed $I\subset J$ lies in an open $L$ with $\bar L\subset J$. Closed arcs in disjoint open arcs are disjoint with positive gaps. So LM1 at $u=0$ gives commutation of the generators, which are closed under adjoints.

**⟨1⟩2.** (ii) holds.

**Proof.** Let $I_0\subset I$ be closed. Choose an open $L$ with $\bar I\subset L$, $\bar L\subset J$ whose margins around $\bar I$ are so close to $r_1,r_2$ that $\tau$ of them exceeds $|u|$. The margins around $I_0$ are not smaller, and $\tau$ is nondecreasing by Fact T. By LM2 and Lemma W(iv), $\alpha_u(\Pi(I_0))\subset\mathcal R(L)\subset\Pi(L)\subset\Pi(\bar L)\subset\mathcal A(J)$. Since $\alpha_u$ is a normal automorphism, the claim passes to $\mathcal A(I)$. The last statement is the bound in Fact T.

**⟨1⟩3.** The first claim of (iv) holds.

**Proof.** By Lemma W(i) $\mathcal A(J')'=\bigcap_E\Pi(E)'=\bigcap_E\mathcal R(E^c)$ over the closed arcs $E\subset J'$. Let $L$ be an open arc with $\bar J\subset L$. Choose $E\subset J'$ closed with $\overline{E^c}\subset L$. Then $\mathcal R(E^c)\subset\Pi(\overline{E^c})\subset\mathcal A(L)$. So $\mathcal A(J')'\subset\mathcal A(J)_+$. Conversely let $E\subset J'$ be closed. There is an open $L\supset\bar J$ whose closure is disjoint from $E$, and by LM1 $\mathcal A(L)$ commutes with $\Pi(E)$.

**⟨1⟩4.** (iii) holds.

> **⟨2⟩1.** It holds if $|J|\le\frac12$.
>
> **Proof.** A closed $I\subset J$ has $|I|<\frac12$. By PR166 DP5 ⟨1⟩3 $V(y)\Pi(I)V(y)^*\subset\Pi(I_1)$ for every closed $I_1\subset J+y$ that contains $I+y$ in its interior. So $V(y)\mathcal A(J)V(y)^*\subset\mathcal A(J+y)$. Apply this to $J+y$ and $-y$.
>
> **⟨2⟩QED.** Let $|J|>\frac12$. By (i) and ⟨1⟩3 $\mathcal A(J)$ is generated by the algebras $\mathcal A(L)_+=\mathcal A(L')'$ with $L$ open, $\bar L\subset J$, $|L|>\frac12$, because $\mathcal A(L)\subset\mathcal A(L)_+\subset\mathcal A(J)$. Here $|L'|<\frac12$, so by ⟨2⟩1 and ⟨1⟩3 $V(y)\mathcal A(L')'V(y)^*=\mathcal A(L'+y)'=\mathcal A(L+y)_+\subset\mathcal A(J+y)$. Hence $V(y)\mathcal A(J)V(y)^*\subset\mathcal A(J+y)$. Apply this to $J+y$ and $-y$.

**⟨1⟩5.** The second claim of (iv) holds.

**Proof.** The algebras $\mathcal A((-s,s))$, $0<s<\frac12$, increase with $s$. By [L83.4 ⟨1⟩2](../../local-time-limit.md#4-where-duality-follows) $\bigcap_{s'>s}\mathcal A((-s',s'))\ne\mathcal A((-s,s))$ for at most countably many $s$. This intersection is $\mathcal A((-s,s))_+$ by isotony. By (iii) the same holds for every arc of length $2s$.

**⟨1⟩6.** $\mathcal Z=\bigcap_J\mathcal A(J)$, and $\mathcal Z$ is abelian.

**Proof.** Let $z\in\mathcal Z$ and let $L$ be an open arc. Take an open $J$ with $\bar J\subset L$. By ⟨1⟩3 $z\in\mathcal A(J')'=\mathcal A(J)_+\subset\mathcal A(L)$. Conversely let $z\in\bigcap_J\mathcal A(J)$ and let $E$ be a closed arc. Choose $J$ open with $\bar J\cap E=\varnothing$. By (i) and LM1 $z$ commutes with $\Pi(E)$. If $z,z'\in\mathcal Z$, choose two disjoint arcs, one for each.

**⟨1⟩7.** (v) holds.

**Proof.** $\mathcal Z_0$ is reduced by the eigenspaces of $D$, which are finite dimensional and span $\mathcal H_1$. So it is a von Neumann algebra with a separating family of normal finite-dimensional representations. Hence it has no diffuse part, and it is generated by its minimal projections, which are countably many with sum one. $V$ commutes with $D$, and by (iii) and ⟨1⟩6 $V(y)\mathcal Z V(y)^*=\mathcal Z$. So $V(y)$ permutes the $q_j$. If $\xi\in q_j\mathcal H_1$ is a unit vector, then $V(y)\xi\to\xi$ as $y\to0$, while $V(y)\xi\perp\xi$ if $q_j$ is moved. So $q_j$ is fixed for small $y$, hence for all $y$. The commutant of the algebra generated by the $\mathcal A(J)$ and $D$ is $\mathcal Z_0$. It is abelian with minimal projections $q_j$. This gives the last claim.

**⟨1⟩QED.** Steps 1–7.

**What the speed means.** $v_*$ bounds how fast the support of an operation in $\mathcal A$ can grow. It is an upper bound supplied by this method. Slope one is not derived. Repeating (ii) in small steps gives no better bound, because $\tau$ is homogeneous and concave. See [intersection.md](intersection.md).

**What (v) does not say.** A projection $q_j\ne1$ would be a coexisting component that every arc can detect. (v) does not exclude it, also when $D$ has a simple lowest level on $\mathcal H_1$. That all of $\mathcal Z$ commutes with $D$ is not shown. No preparation of vectors from a vacuum by short arcs is derived.
