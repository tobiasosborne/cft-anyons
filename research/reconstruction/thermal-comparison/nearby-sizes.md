# Which charged vectors can be made on slightly less than half a ring?

*23 December 2026. PR169, second part (TC3–TC7), by Claude Opus 5.6. [Guide and status](README.md) · [Entropy](entropy.md) · [Marks](marks.md) · [Real time](real-time.md)*

**Question.** [TC1](entropy.md#3-the-bound-against-the-thermal-state) compares the vacuum of a large ring with a thermal state of a smaller one, and its constant is not small. What changes when the two rings have nearly the same size?

**Idea.** The constant becomes one trace of the unit puncture times the exponential of a second difference of $h$. Bounded heat makes the second difference small. With a gap in the **unit** puncture the constant tends to one at large time. The unit vacuum and a charged vector of vanishing energy are then both close to one thermal state on slightly **more** than half of the ring. By finite duality one is made from the other on slightly **less** than half.

**Inputs.** The rule, the notation and the inputs of [entropy.md §1](entropy.md#1-inputs), including $f$, $h$, $\kappa_n=nh(n)$, $q_l(m)$, (Heat) with $g=\log(1+E)$ on the orbit $\mathcal N=\{\nu2^i\}$. Further hypotheses are stated where they are used. The *level* of an eigenvalue $\mu>0$ of $T_{p,l}$ is $l\log(\lambda_l/\mu)\ge0$.

## 1. Two rings of nearly equal size

**Output TC3 (one pair of sizes).** *Let $l$, $n=l+s$ and $2l-n=l-s$ be sizes, $s$ of either sign, $2k\le n$, $k\le l$, and $m\ge1$ an integer. Let $\varphi$ be the state on $\operatorname{End}(u^{2k})$ of a unit vector $\xi\in K_{p,l}$ in the span of eigenvectors of level at most $e$, for any $p$. Put*
$$\log\Gamma=\log q_n(m)+m\big[h(l+s)+h(l-s)-2h(l)\big]+\frac{2me}l.\tag{2}$$
*Then $\varphi(A)^2\le\Gamma\,\omega_{n,m}(A\otimes A^{\rm r})$ for $A\ge0$, $\tilde D_2(\varphi\|\omega_{n,m})\le\log\Gamma$, and the densities satisfy $\|\sqrt\rho\sqrt h\|_1^2\ge\Gamma^{-1}$. No heat bound is assumed. If $s>0$ and $k=\frac n2$, the patch has $\frac{l+s}2$ cells.*

⟨1⟩1. The first bound. **Proof.** Write $\xi=T_l^{m/2}\xi'$ with $\|\xi'\|^2\le\lambda_l^{-m}e^{me/l}$. So $\varphi(A)\le\lambda_l^{-m}e^{me/l}\|T_l^{m/2}AT_l^{m/2}\|_p$. Square and use Lemma 3(ii) and TC1 ⟨1⟩1 ⟨2⟩2. With $\Lambda_x=fx+h(x)$ the terms linear in $f$ give $e^{-fnm}$, and $e^{-fnm}Z_1(n,m)=e^{mh(n)}q_n(m)$.

⟨1⟩2. The bound on $\tilde D_2$. **Proof.** TC1 ⟨1⟩2 ⟨2⟩2–4 and ⟨1⟩3 with $\Gamma$ in place of $\hat Z$. They use the first bound and properties of $\omega_{n,m}$ only.

⟨1⟩3. QED. **Proof.** $\tilde D_{1/2}\le\tilde D_2$ by Theorem 7 of arXiv:1306.3142. ∎

**Output TC4 (the constant tends to one).** *Assume (Heat). Let $s\ge0$ be even, $n=l+s$, $t=s/l$, and let $\varphi$ be as in TC3, on any $\frac n2=\frac{l+s}2$ consecutive cells of the $l$-ring.*

*(i) Let $l\in\mathcal N$, $l\ge2\nu$, $t\le\frac12$, $K\ge2$ an integer, $m=Kl$. Then $\log\Gamma\le\log q_l(Kl)+gt+\frac83gKt+2Ke$.*

*(ii) Let $n\in\mathcal N$, $n\ge2\nu$, $s\le\frac n4$, $K\ge1$ an integer, $m=Kn$. Then $\log\Gamma\le\log q_n(Kn)+\frac{16}3gKt+\frac83Ke$.*

*(iii) Assume also*

> **(U)** *there are real $K_0\ge1$ and $0\le\theta<1$ with $q_x(K_0x)\le1+\theta$ at all late $x\in\mathcal N$.*

*For $\eta\in(0,1)$ choose an integer $K\ge\max(2,K_0)$ with $\theta^{K/K_0}\le\frac\eta4$, and put $\delta=\min\big(\frac14,\frac\eta{22gK}\big)$, $e_0=\frac\eta{16K}$, with $\delta=\frac14$ if $g=0$. In (i) and in (ii), at late sizes of the orbit, $t\le\delta$ and $e\le e_0$ imply $\Gamma\le1+\eta$. The numbers $K,\delta,e_0$ depend on $g,\theta,K_0,\eta$ only.*

⟨1⟩1. (i) holds.

> ⟨2⟩1. $\log q_n(m)\le\log q_l(m)+gt+m\big[(1-t)h(l)+t\,h(2l)-h(n)\big]$.
>
> > ⟨3⟩1. $x\mapsto\log\big(e^{mh(x)}q_x(m)\big)=\log\big(e^{-fxm}Z_1(x,m)\big)$ is convex on the sizes. **Proof.** $m\ge4$ is even, so $\mathcal DZ_1(x,m)=\sum_wd_w\operatorname{Tr}T_{w,m}^x$ by (Turn). A positive sum of exponentials is log-convex.
> >
> > ⟨3⟩2. QED. **Proof.** $l\le n\le2l$ and $n=(1-t)l+t\,2l$. Use ⟨3⟩1, $\log q_l(m)\ge0$, and $q_{2l}(m)\le q_{2l}(2l)\le1+E$, since $m\ge2l$ and $2l\in2\mathcal N$ (TC1 ⟨1⟩4).
>
> ⟨2⟩2. $h(l-s)-h(l)\le\frac{8gs}{3l^2}$. **Proof.** $\frac l2\in\mathcal N$ and $\frac l2\le l-s$. By convexity the left side is at most $\frac{s}{l/2}\big(h(\frac l2)-h(l)\big)\le\frac{2s}l\cdot\frac2l\kappa_{l/2}$, and $\kappa_{l/2}\le\frac23g$.
>
> ⟨2⟩3. QED. **Proof.** Insert ⟨2⟩1 into (2). The terms $\pm mh(n)$ cancel. What remains besides $\log q_l(m)+gt+2Ke$ is $m[h(l-s)-h(l)]-mt[h(l)-h(2l)]\le Kl\cdot\frac{8gs}{3l^2}$. The sizes $l-s\ge\frac l2$ and $n$ are admissible in TC3, with $k=\frac n2\le l$.

⟨1⟩2. (ii) holds. **Proof.** Here $l=n-s$ and $l-s=n-2s\ge\frac n2\in\mathcal N$. Since $h$ is nonincreasing, the second difference in (2) is at most $h(n-2s)-h(n-s)$. By convexity this is at most $s$ times the mean decrease on $[\frac n2,n-s]$, so at most $\frac{s\,h(n/2)}{n/2-s}\le\frac{4s}n\cdot\frac{4g}{3n}$. Multiply by $m=Kn$ and use $\frac sn\le t$. The last term is $2K\frac nle\le\frac83Ke$.

⟨1⟩3. Under (U), $q_x(Kx)\le1+\theta^{K/K_0}$ for $K\ge K_0$ at late $x\in\mathcal N$. **Proof.** One eigenvalue of $T_{1,x}/\lambda_x$ is $1$. The others satisfy $\sum_i\mu_i^{K_0x}\le\theta<1$, so $\sum_i\mu_i^{Kx}\le\big(\sum_i\mu_i^{K_0x}\big)^{K/K_0}$.

⟨1⟩4. (iii) holds. **Proof.** In both cases the first term is at most $\frac\eta4$ by ⟨1⟩3. For $K\ge2$ the terms in $t$ are at most $\frac{16}3gKt\le\frac\eta4$, since $1+\frac83K\le\frac{16}3K$. The term in $e$ is at most $\frac83Ke_0=\frac\eta6$. In (ii), $t\le\frac14$ gives $s\le\frac n4$. The sum is at most $\frac23\eta<\eta\log2\le\log(1+\eta)$.

⟨1⟩5. QED. **Proof.** ⟨1⟩1–4. A patch in another position is covered because a whole-cell rotation maps $\xi$ to a vector with the same levels and fixes $\omega_{n,m}$. ∎

**Order of choices.** First the accuracy $\eta$, then the time parameter $K$, then the width $\delta$ and the energy $e_0$, then the size. The time is $Kl$ in (i) and $K(l+s)$ in (ii). If $g>0$, the bounds diverge as $K\to\infty$ at fixed $t>0$. At fixed $K$ and $t\to0$ the bound in (i) tends to $q_l(Kl)e^{2Ke}$, which need not be one. (U) is the bound on the unit trace that also enters [VR6(ii)](../vacuum-return/limits.md#3-what-relabelling-symmetries-can-add), up to rounding $K_0$. The label symmetry of VR6 is not used. (U) gives a simple top with a uniform scaled gap in the unit puncture and says nothing on the other punctures.

## 2. One arc and the charged coupons of its complement

**Charged coupons.** Write $u^{2l}=XW$ with $W=u^{2k}$ the word of an arc $I$ of $k\le l$ cells and $X$ the word of its complement $I^c$. Let $p$ be simple in $Z(\mathcal C)$ and $a=\mathsf Fp$. In the conventions of [A70.1](../../charged-spectators.md#1-the-finite-family) a *charged coupon on $I^c$ with label $p$* is the map $K_{1,l}\to K_{p,l}$, $v\mapsto(t\otimes1_W)(1_a\otimes v)$, for $t\in\operatorname{Hom}(aX,X)$. For arcs in other positions conjugate by whole-cell rotations. Norms are operator norms of these maps.

**Output TC5 (finite duality at one time).** *(i) A linear map $B:K_{1,l}\to K_{p,l}$ commutes with $\operatorname{End}(W)$ if and only if it is a charged coupon on $I^c$ with label $p$.*

*(ii) Let $v\in K_{1,l}$, $w\in K_{p,l}$ be unit vectors whose states on $\operatorname{End}(W)$ have densities $\rho_v,\rho_w$. There is such a $B$ with $\|B\|\le1$ and $\langle w,Bv\rangle=\|\sqrt{\rho_v}\sqrt{\rho_w}\|_1$.*

⟨1⟩1. $W=\bigoplus_bb\otimes N_b$ over simple $b$, $\operatorname{End}(W)=\bigoplus_bB(N_b)$, and $K_{q,l}=\bigoplus_bM_{q,b}\otimes N_b$ with $M_{q,b}=\operatorname{Hom}(\mathsf Fq,Xb)$, $q=1,p$. A map $B$ commutes with $\operatorname{End}(W)$ if and only if $B=\bigoplus_bB_b\otimes1$ with $B_b:M_{1,b}\to M_{p,b}$. **Proof.** Semisimplicity, and the $N_b$ are inequivalent irreducible modules.

⟨1⟩2. (i) holds.

> ⟨2⟩1. A charged coupon commutes with $\operatorname{End}(W)$. **Proof.** The interchange law.
>
> ⟨2⟩2. The maps $\gamma\mapsto(\gamma\otimes1_b)R_b$ and $\chi\mapsto(\chi\otimes1_b)(1_a\otimes R_b)$ are bijections $\operatorname{Hom}(\bar b,X)\to M_{1,b}$ and $\operatorname{Hom}(a\bar b,X)\to M_{p,b}$. In these coordinates $t$ acts by $\gamma\mapsto t(1_a\otimes\gamma)$. **Proof.** Conjugate equations and interchange.
>
> ⟨2⟩3. QED. **Proof.** For each $b\subset W$ choose a basis $\gamma_{b,i}$ of $\operatorname{Hom}(\bar b,X)$ with $\gamma_{b,i}^*\gamma_{b',j}=\delta_{bb'}\delta_{ij}1$. Let $\chi_{b,i}$ be the image of $\gamma_{b,i}$ under $B_b$. Then $t=\sum_{b,i}\chi_{b,i}(1_a\otimes\gamma_{b,i}^*)$ satisfies $t(1_a\otimes\gamma_{b,j})=\chi_{b,j}$.

⟨1⟩3. (ii) holds. **Proof.** Read $v,w$ as operators $v_b:\overline{N_b}\to M_{1,b}$, $w_b:\overline{N_b}\to M_{p,b}$. The densities are the transposes of $v_b^*v_b$ and $w_b^*w_b$, so $\|\sqrt{\rho_v}\sqrt{\rho_w}\|_1=\sum_b\|w_bv_b^*\|_1$. And $\langle w,Bv\rangle=\sum_b\operatorname{Tr}(B_bv_bw_b^*)$. By duality of the trace norm contractions $B_b$ attain the sum.

⟨1⟩4. QED. **Proof.** ⟨1⟩1–3. ∎

This is a statement about one time and one finite ring. It is no duality for algebras in a scaling limit.

## 3. A charge of vanishing energy

**Output TC6.** *Assume (Heat) and (U). Let $\eta\in(0,1)$, with $\delta,e_0$ from TC4(iii). Let $l\in\mathcal N$ be late and $s$ even with $0\le s\le\delta l$. Let $\Omega_1\in K_{1,l}$ be the unit top vector, and let $\Omega_p\in K_{p,l}$ be a unit vector in the span of levels at most $e_0$, for any simple $p$.*

*(i) For each arc $I_*$ of $\frac{l-s}2$ cells there is a charged coupon $c$ on $I_*$ with label $p$, $\|c\|\le1$ and $\langle\Omega_p,c\,\Omega_1\rangle$ real and at least $\frac{1-\eta}{1+\eta}$. Every such $c$ satisfies $\|\Omega_p-c\,\Omega_1\|\le2\sqrt\eta$.*

*(ii) Let $c',c''$ be coupons as in (i), with the bound on the matrix element, for two disjoint arcs of $\frac{l-s}2$ cells. The two gaps together have $s$ cells. Then $\operatorname{Re}\langle c''\Omega_1,c'\Omega_1\rangle\ge1-8\eta$.*

⟨1⟩1. On the $\frac{l+s}2$ cells of $I=I_*^c$ the densities $\rho_1,\rho_p$ of the two states satisfy $\mathsf f:=\|\sqrt{\rho_1}\sqrt{\rho_p}\|_1\ge\frac{1-\eta}{1+\eta}$.

> ⟨2⟩1. With $h$ the density of the common reference state $\omega_{l+s,Kl}$ and $\cos\vartheta=(1+\eta)^{-1/2}$, $\|\sqrt{\rho_i}\sqrt h\|_1\ge\cos\vartheta$ for $i=1,p$. **Proof.** TC4(iii) and TC3, with $e=0$ for $\Omega_1$.
>
> ⟨2⟩2. QED. **Proof.** Take unitaries $U_i$ with $\operatorname{Tr}(h^{1/2}\rho_i^{1/2}U_i)=\|h^{1/2}\rho_i^{1/2}\|_1$. The Hilbert–Schmidt unit vectors $\rho_i^{1/2}U_i$ have angle at most $\vartheta$ to $h^{1/2}$. The angle is a metric, so $\cos2\vartheta\le\operatorname{Re}\operatorname{Tr}(U_1^*\rho_1^{1/2}\rho_p^{1/2}U_p)\le\mathsf f$, and $\cos2\vartheta=\frac2{1+\eta}-1$.

⟨1⟩2. (i) holds. **Proof.** TC5(ii) for the arc $I$ gives $c$ on $I_*$ with $\|c\|\le1$ and $\langle\Omega_p,c\,\Omega_1\rangle=\mathsf f$. For every $c$ as in (i), $\|\Omega_p-c\,\Omega_1\|^2\le2-2\frac{1-\eta}{1+\eta}=\frac{4\eta}{1+\eta}$.

⟨1⟩3. QED. **Proof.** For (ii) put $\mathsf f'=\langle\Omega_p,c'\Omega_1\rangle$, $\mathsf f''=\langle\Omega_p,c''\Omega_1\rangle$, $x'=c'\Omega_1-\Omega_p$ and $x''=c''\Omega_1-\Omega_p$. The two numbers may differ. Then $\operatorname{Re}\langle c''\Omega_1,c'\Omega_1\rangle\ge1+(\mathsf f'-1)+(\mathsf f''-1)-\|x'\|\|x''\|\ge1-\frac{4\eta}{1+\eta}-\frac{4\eta}{1+\eta}$. ∎

**The arc is close to half.** Its relative length is $\frac{1-t}2$ with $t\le\delta(\eta)$. If $g>0$ then $\delta(\eta)\to0$ as $\eta\to0$, and nothing is claimed for an arc of a fixed fraction below one half at arbitrary accuracy. Nothing is claimed for charges whose energy stays bounded away from zero.

**Output TC7 (a test on two-point functions).** *For $l\in\mathcal N$ and even $0\le s\le\frac l4$ let $I',I''$ be two arcs of $\frac{l-s}2$ cells with two gaps of $\frac s2$ cells, and let $\mathsf c_l(s)$ be the maximum over $p\ne1$ of the supremum of $|\langle c''\Omega_1,c'\Omega_1\rangle|$ over charged coupons $c',c''$ with label $p$ on $I',I''$ of norm at most one. Assume (Heat), (U), and for one $\varepsilon\in(0,1)$, with $\delta,e_0$ of TC4(iii) at $\eta=\varepsilon/9$, that $\mathsf c_l(2\lfloor\delta l/2\rfloor)\le1-\varepsilon$ at all late $l\in\mathcal N$. Then at late sizes of the orbit every level of every nonunit puncture exceeds $e_0$, and [VR5](../vacuum-return/limits.md#2-the-joint-test) (a)–(g) hold. It suffices that $\limsup_l\mathsf c_l(s_l)<1$ for one sequence of even $s_l\ge0$ with $s_l/l\to0$.*

⟨1⟩1. No nonunit level is at most $e_0$ at late sizes. **Proof.** Otherwise TC6(i) for the two arcs and TC6(ii) give $\mathsf c_l\ge1-\frac89\varepsilon$.

⟨1⟩2. $\mathsf c_l(s)$ is nonincreasing in $s$. **Proof.** Up to rotation the arcs for the larger $s$ lie in those for the smaller one. A charged coupon on an arc is one on every larger arc, with the same norm.

⟨1⟩3. QED. **Proof.** With the gap of the unit puncture from (U), ⟨1⟩1 is VR5(c), and VR5 gives the rest under (Heat). For the last claim choose $\varepsilon$ with $\mathsf c_l(s_l)\le1-\varepsilon$ at late $l$ and use ⟨1⟩2, since $s_l\le2\lfloor\delta l/2\rfloor$ at late $l$. ∎

## 4. What this gives and does not give

- **Supplied, not derived.** (Heat), (U) and the bound on $\mathsf c_l$. No rule is shown to have them together, for any category.
- **No exclusion of a charged ground state.** By [PR160 J3(i)](../intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy), which applies J2 to a supplied face, the following holds. If some face passes PR151 for a category on one doubling orbit, then a semidefinite face for the same category has (Heat), (U) and a charged vector of level zero at late sizes of that orbit. So for semidefinite faces (Heat) and (U) alone cannot exclude such a vector, unless no face passes.
- **Access.** [PR160 J4](../intermediate-sizes/light-charges.md#3-which-operations-miss-the-light-charges) exhibits, for a face constructed in the same way, a nonunit puncture whose lowest level stays bounded, such that the listed proper-arc operations give no output at finite levels there. The level zero above may lie in another puncture. By TC6 a vector of vanishing energy can, under (Heat) and (U), be approximated to any given accuracy by coupons on arcs close to half. This is no exact preparation and no statement for every arc. The question PR160 leaves open, whether access to every charge excludes a charged ground state, stays open.
- **No converse.** It is not shown that a simple gapped joint vacuum keeps $\mathsf c_l(s)$ away from one.
- **No products.** TC6 concerns one or two coupons on the vacuum vector at one time. It gives no operator identity between $c'$ and $c''$ and no statement at other times.
