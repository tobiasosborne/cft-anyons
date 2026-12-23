# When do a unit gap and accessible charges give a joint gap?

*PR174, part 3 (PR174.12–PR174.18) · 23 December 2026 · Claude Opus 5.6. [Guide, scope and limits](README.md) · [Small arcs, part 1](small-arcs.md) · [Local modules, part 2](local-modules.md)*

**Question.** A local self-turned rule has bounded heat and a gap in the unit puncture. When is the ground simple in the sum over **all** punctures, with a uniform gap?

**Answer.** Three tests suffice, each with the unit gap at **all** large even sizes.

- For every charge one low-energy matrix entry between the unit vacuum and a short endpoint stays away from zero.
- For every charge the ratio of closed traces $Z_p(Kn,n)/Z_1(Kn,n)$ stays away from zero, with $n\to\infty$ first and then $K\to\infty$. This is also necessary.
- The rule passes the test of PR151 on **one** doubling orbit.

**Key insight.** If the joint gap fails, the charged zeros form an étale algebra $A\ne1$ at sizes in a bounded ratio to the bad ones. Some charge lies in no local $A$-module. Short endpoints do not see it, and its closed traces vanish relative to those of the unit puncture.

---

Data (T), hypotheses (H) and (G₁), the constants $\epsilon_0,\delta$ and convergent sequences are those of [part 1](small-arcs.md#1-data-and-conventions). $S(A)$ is the set of simple charges that occur in a local $A$-module, as in [part 2 §4](local-modules.md#4-some-charge-is-in-no-local-module). For even $n$ let $e_n\in[0,\infty]$ be the lowest level in $\bigoplus_{z\ne1}K_{z,n}$. The *joint gap is uniform at late even sizes* if there are $\Delta'>0$ and $n_1$ such that for every even $n\ge n_1$ the top of $T_n$ is simple, lies in $K_{1,n}$, and all other levels are at least $\Delta'$. Under (G₁) this says $\liminf_ne_n>0$.

## 1. Heat on one orbit is enough

**Output PR174.12.** *Assume (T). Let $\mathcal O=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even and $E=\sup_{m\in2\mathcal O}\varepsilon_m<\infty$, where $1+\varepsilon_m=Q_m(m/2)/\mathcal D$. Then (H) holds at every even $n\ge4\nu$ with $Q_*=\mathcal D(1+E)^{11/3}$.*

**⟨1⟩1.** The data satisfy (F′) of [PR160 §1](../intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) with $b=j_0=2$, and hypothesis (H) of [PR160 §2](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) on $\mathcal O$.

**Proof.** VR0(iv) gives the turn at all pairs of even sizes at least four.

**⟨1⟩QED.** Put $t=n/2\ge2\nu$ in (2) of [PR160 P.1](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size). It holds for real $t$, so $n/2$ may be odd. It gives $Q_n(n/2)\le\mathcal D(1+E)e^{\frac83\log(1+E)}$.

So in every output below (H) may be replaced by bounded heat on one doubling orbit, after an increase of $n_0$. For (G₁) no such reduction is proved. It is assumed at all large even sizes.

## 2. What a failed joint gap implies

**Output PR174.13.** *Assume (T), (H), (G₁). Suppose $e_{n_k}\to0$ along even $n_k\to\infty$. After passing to a subsequence there are even sizes $n_k'\in[n_k,Rn_k]$, with $R$ depending only on $\mathcal C,\Delta,Q_*$, and a connected étale algebra $A\ne1$ in $\mathcal Z$ with the following properties.*

*(i) For every $z$ the number of levels of $K_{z,n_k'}$ that tend to $0$ is the multiplicity of $z$ in $A$.*

*(ii) Let $p\notin S(A)$. For all $C,L<\infty$ the supremum of $\|1_{[0,L]}(D)\,T_1(t)\Omega\|$ at size $n'_k$, over all coupons $t$ of charge $p$ with $\|t\|\le C$ on all arcs of at most $\delta n'_k$ cells, tends to $0$ as $k\to\infty$.*

*(iii) $\sum_{p\notin S(A)}d_p^2\ge d_A-1>0$.*

*(iv) For every $p$, with $K$ running through the positive integers,*
$$
 \lim_{K\to\infty}\lim_{k\to\infty}\frac{Z_p(Kn'_k,n'_k)}{Z_1(Kn'_k,n'_k)}=\kappa_p=\sum_Mn_{pM}d_M ,
$$
*where $M$ runs over the simple local $A$-modules, $n_{pM}$ is the multiplicity of $p$ in $M$ and $d_M=\dim M/d_A$. The limit is $0$ exactly for $p\notin S(A)$.*

**⟨1⟩1.** (i) and (iii) hold.

**Proof.** By (G₁) a level other than that of $\Omega$ that tends to $0$ lies in a nonunit sector. [PR174.7](small-arcs.md#4-every-charged-zero-has-a-local-endpoint) gives the sizes $n'_k$, with property (S) of part 2. [PR174.8](local-modules.md#2-the-charged-zeros-form-an-étale-algebra) gives $A=\bigoplus_zN_zz$, and $N_z\ne0$ for some $z\ne1$. (iii) is [PR174.11(iii)](local-modules.md#4-some-charge-is-in-no-local-module).

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** The numbers $N_z$ are fixed by the convergent sizes $n'_k$. They determine $S(A)$. So $S(A)$ is the same for the algebras built from further subsequences.
>
> **Proof.** PR174.11(iv).
>
> **⟨2⟩2.** If (ii) fails for a charge $p$, then $p\in S(A)$.
>
> **Proof.** Along a subsequence there are coupons $t$ of charge $p$ with $\|t\|\le C$ on arcs of at most $\delta n'_k$ cells and $\|1_{[0,L]}(D)T_1(t)\Omega\|\ge\beta'>0$. $U$ commutes with $D$ and fixes $\Omega$ up to a phase, so the arcs may be rotated until they start at the cut $O$. Finitely many limiting levels lie in $[0,L+1]$, so for one of them, with projection $P_*$, the upper limit of $\|P_*T_1(t)\Omega\|$ is positive. Apply [PR174.10](local-modules.md#3-an-accessible-charge-has-no-double-crossing-with-the-algebra) on a further subsequence.
>
> **⟨2⟩QED.** Steps ⟨2⟩1–2.

**⟨1⟩3.** (iv) holds.

**Proof.** By the turn $\lambda_n^{-Kn}Z_p(Kn,n)=\sum_qC_{pq}\operatorname{Tr}\hat T_{q,n}^{Kn}$. For $n=n'_k$, $k\to\infty$ and then $K\to\infty$ this tends to $\sum_qC_{pq}N_q=\mathcal D^{-1}d_A\kappa_p$, by PR174.11(iv). Here the tails are controlled by (H). For $p=1$ it is $\mathcal D^{-1}d_A>0$. Divide. The last claim is PR174.11(ii).

**⟨1⟩QED.** Steps 1–3.

## 3. Access to the charges

**(Acc$_p$)** There are $C,L<\infty$ and $\beta>0$ such that for all large even $n$ some coupon $t_n$ of charge $p$ on some arc of at most $\delta n$ cells has $\|t_n\|\le C$ and
$$
 \|1_{[0,L]}(D_{p,n})\,T_1(t_n)\Omega_n\|\ge\beta .
$$

The constants may depend on $p$. The arc and its place may depend on $n$ in any way, and its length may be any number of cells up to $\delta n$. Let $a^{\rm et}_{\mathcal C}>1$ be the least dimension of a connected étale algebra $A\ne1$ in $\mathcal Z$. Such algebras exist, because the right adjoint of $F\colon\mathcal Z\to\mathcal C$ takes $1$ to a connected étale algebra of dimension $\mathcal D>1$ ([DMNO](https://arxiv.org/pdf/1009.2117v2#page=17), Proposition 4.8 with its proof and Remark 4.9(ii), p. 17). The minimum exists, because $\mathcal D^2/d_A^2=\operatorname{FPdim}(\mathcal Z_A^0)\ge1$ gives $d_A\le\mathcal D$, which leaves finitely many underlying objects.

**Output PR174.14.** *Assume (T), (H), (G₁) and (Acc$_p$) for every $p$ in a set $P$ of simple charges.*

*(i) If $P\not\subset S(A)$ for every connected étale $A\ne1$ in $\mathcal Z$, then the joint gap is uniform at late even sizes.*

*(ii) The condition in (i) holds for $P=\operatorname{Irr}\mathcal Z$, and for every $P$ with $\sum_{p\notin P}d_p^2<a^{\rm et}_{\mathcal C}-1$.*

**⟨1⟩1.** (i) holds.

**Proof.** Otherwise $e_{n_k}\to0$ along some even $n_k\to\infty$. Take $n'_k$ and $A$ from PR174.13 and $p\in P\setminus S(A)$. (Acc$_p$) holds at the sizes $n'_k$ and contradicts PR174.13(ii).

**⟨1⟩2.** (ii) holds.

**Proof.** By PR174.11(iii) $\sum_{p\notin S(A)}d_p^2\ge d_A-1\ge a^{\rm et}_{\mathcal C}-1>0$. So $S(A)$ is not everything, and in the second case the complement of $S(A)$ is not contained in the complement of $P$.

**⟨1⟩QED.** Steps 1–2.

**What the hypothesis says.** (Acc$_p$) asks for **one** vector with some weight in some bounded band. It says nothing on the rest of $K_{p,n}$. Condition (I) of [PR1](../principle.md#2-a-criterion-for-any-unitary-input) is another kind of statement. It compares a thermal state with the unit ground on every proper arc, and with the joint heat bound it lets endpoints prepare a dense set of states in every sector. (I) is neither assumed nor concluded here. It is more than lightness. By [PR160 J4](../intermediate-sizes/light-charges.md#3-which-operations-miss-the-light-charges) a charge can have bounded levels that no such coupon reaches from the unit vacuum.

**The converse is not claimed.** We do not show that a uniform joint gap gives (Acc$_p$) for these transfers.

## 4. A closed criterion

**Output PR174.15.** *Assume (T), (H), (G₁). The joint gap is uniform at late even sizes if and only if for every simple $p$*
$$
 \liminf_{K\to\infty}\ \liminf_{n\to\infty}\ \frac{Z_p(Kn,n)}{Z_1(Kn,n)}>0 ,                                                 \tag{7}
$$
*where $K$ runs through the positive integers and $n$ through the even integers. If the gap is uniform, the iterated lower and upper limits are both $d_p$. Convergence in $n$ at fixed $K$ is not claimed.*

**⟨1⟩1.** If the joint gap is at least $\Delta'$ for even $n\ge n_1$, then for these $n$ and every $K\ge1$
$$
 \Big|\lambda_n^{-Kn}Z_p(Kn,n)-\frac{d_p}{\mathcal D}\Big|\le\frac{d_p}{\mathcal D}Q_*e^{-(K-\frac12)\Delta'} .
$$

**Proof.** By the turn the left side is $\big|\sum_qC_{pq}(\operatorname{Tr}\hat T_{q,n}^{Kn}-\delta_{q1})\big|$ with $C_{p1}=d_p/\mathcal D$ and $|C_{pq}|\le d_pd_q/\mathcal D$. All levels other than that of $\Omega$ are at least $\Delta'$, and their weighted sum at time $n/2$ is at most $Q_*$.

**⟨1⟩2.** If the joint gap is not uniform, (7) fails for some $p$.

**Proof.** There are even $n_k\to\infty$ with $e_{n_k}\to0$. Take $n'_k$ and $A$ from PR174.13 and one $p\notin S(A)$, which exists by (iii) and does not depend on $K$. For each $K$ the lower limit over all even $n$ in (7) is at most the limit along $n'_k$. By PR174.13(iv) the latter tends to $\kappa_p=0$ as $K\to\infty$. All ratios are nonnegative, so the left side of (7) is $0$.

**⟨1⟩3.** If the joint gap is at least $\Delta'$ at late even sizes, then for every $K\ge1$
$$
 \limsup_{n\to\infty}\Big|\frac{Z_p(Kn,n)}{Z_1(Kn,n)}-d_p\Big|\le2d_pQ_*e^{-(K-\frac12)\Delta'} .
$$

**Proof.** $\lambda_n^{-Kn}Z_1(Kn,n)=\mathcal D^{-1}\sum_qd_q\operatorname{Tr}\hat T_{q,n}^{Kn}\ge\mathcal D^{-1}$, by the term of $\Omega_n$. Subtract $d_p$ times the denominator from the numerator and use step 1 for $p$ and for $1$.

**⟨1⟩QED.** Let $K\to\infty$ in step 3. Both iterated limits are $d_p>0$, which gives one direction. Step 2 is the other.

The order of the limits matters. For fixed $n$ and $K\to\infty$ the ratio is governed by the top of the spectrum at one size. For fixed $K$ a small positive ratio decides nothing. The numbers in (7) are closed traces. The proof uses a local face and its endpoints, and (7) is not shown to be a criterion for abstract turned records.

## 5. Sizes in a bounded ratio

**Output PR174.16.** *Fix $\mathcal C,u,n_0,\Delta,Q_*$. For every $R<\infty$ and $\eta>0$ there are $\eta'>0$ and $n_1$ such that for **every** face $F$ that satisfies (T), (H), (G₁) with these constants, and all even $n\ge n_1$:*
$$
 e_n\le\eta'\quad\Longrightarrow\quad e_{n''}\le\eta\ \text{ for all even }n''\in[n,Rn].
$$

**⟨1⟩1.** Suppose this fails for some $R,\eta$. Then there are faces $F_k$ with the fixed constants, even $n_k\to\infty$ and even $n''_k\in[n_k,Rn_k]$ with $e_{n_k}(F_k)\to0$ and $e_{n''_k}(F_k)>\eta$. After passing to a subsequence $n_k$ and $n''_k$ are joined by a fixed number of even sizes with successive ratios at most $1/(1-\epsilon_0)$, each forming a convergent sequence for the faces $F_k$, and one $z\ne1$ has $N_z\ne0$ at the first size.

**Proof.** Take $\eta'=1/k$, $n_1=k$ in the negation. A bounded number of steps is enough, since $R$ is fixed and $n_k\to\infty$. The sequence convention of part 1 allows the face to vary.

**⟨1⟩QED.** By [PR174.6(iii)](small-arcs.md#4-every-charged-zero-has-a-local-endpoint) $N_z\ne0$ at the last size. So $e_{n''_k}(F_k)\to0$, a contradiction.

The number $\eta'$ comes from compactness and depends on $R$. No uniformity in $R$ is claimed.

## 6. One passing orbit

**Output PR174.17.** *Let $F$ satisfy (T), and let $\mathcal O=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even. Suppose*

- *(orbit) $E=\sup_{m\in2\mathcal O}\varepsilon_m<\infty$, and $Q_m(Km)\le2-\delta'$ for all $m\in\mathcal O$ with $m\ge m_0$, for some $K=2^J$ with $J\ge1$ and some $0<\delta'<1$,*
- *(all even sizes) (G₁) holds at every even $n\ge n_0$, with a constant $\Delta>0$.*

*Then the joint gap is uniform at late even sizes. Its size and the size from which it holds can be chosen to depend only on $\mathcal C,u,\nu,m_0,n_0,E,K,\delta',\Delta$.*

**⟨1⟩1.** $e_m\ge\Delta_0:=\frac1K\log\frac1{1-\delta'}$ for $m\in\mathcal O$, $m\ge m_0$.

**Proof.** The unit top contributes $1$ to $Q_m(Km)$. Every other eigenvalue $\mu$ has weight at least $1$, so $(\mu/\lambda_m)^{Km}\le1-\delta'$.

**⟨1⟩2.** (H) holds at every even $n\ge4\nu$ with $Q_*=\mathcal D(1+E)^{11/3}$.

**Proof.** PR174.12.

**⟨1⟩QED.** Apply PR174.16 with $n_0$ replaced by $\max(n_0,4\nu)$, $R=2$ and $\eta=\frac12\Delta_0$. Let $n\ge\max(n_1,m_0)$ be even. The least $m\in\mathcal O$ with $m\ge n$ satisfies $m\in[n,2n]$. If $e_n\le\eta'$, then $e_m\le\frac12\Delta_0$, against step 1. So $e_n>\eta'$, and with (G₁) all levels other than that of $\Omega_n$ are at least $\min(\eta',\Delta)$.

By [PR160 §2](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) the condition (orbit) is equivalent to the two estimates of the [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) at some dyadic aspect. [PR160 P.4](../intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) gives the joint gap only in ratio windows about the orbit, without (G₁) elsewhere. PR174.17 adds the sizes in between if the **unit** puncture has a simple top and a uniform gap there. So for a rule that passes on one orbit, the joint gap is uniform at late even sizes if and only if the unit gap is. Whether passing on one orbit gives the unit gap at the other sizes is the open question of PR160, and it stays open. In the setting of [PR160 J3(ii)](../intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy) the first alternative, that the original face is itself the example, does not occur.

## 7. The class with a light cone

This section is separate. It inherits the hypotheses of PR47 and PR71 and does not use parts 1 and 2 except for the module argument and the count.

**Inputs.** For (i) an ordered extraction as in [PR47.1](../neutral-pair.md#1-comparing-the-unit-vacuum-with-a-charged-zero) that also satisfies all inputs of PR71.1, that is simultaneous implementation, small time translates and exchange, and the conjugate of [PR58.2](../order-gap.md#2-the-weighted-count-of-zero-vectors), with spaces $H_q$, energies $D_q$, and the algebra $A$ of [PR71.1](../zero-algebra.md#1-the-algebra-on-an-ordered-extraction) formed by $E_z=\ker D_z$, with $U^\xi_q$ and $\mu(\xi,\zeta)=U^\xi_w\zeta$ as there. For (ii) the finite setup and all hypotheses of [PR47.3](../neutral-pair.md#3-fixed-positive-time-tests) stated before its condition (6), with $R_{p,n}(\tau)$ of its (5), and the inputs of PR71.1 on the extractions that it uses. These studies treat a supplied interaction.

**Output PR174.18.** *(i) If an endpoint family $V^p$ of simple charge $p$, supported compactly in an arc of a chart with positive clearance on both sides, has $V^p_1\Omega\ne0$, then $p\in S(A)$.*

*(ii) Let $P$ be a set of simple charges with $P\not\subset S(A')$ for every connected étale $A'\ne1$. If for one $\tau>0$ $\liminf_nR_{p,n}(\tau)>0$ for every $p\in P$, then the joint gap above the unit ground is uniform. The thresholds $\beta_{pz}$ and $\frac12$ in (6) and (7) of PR47.3 are not needed for this conclusion.*

**⟨1⟩1.** $V^p_{zw}\mu(\xi,\zeta)=K(M_{p,z}\otimes1_w)V^p_{zw}\mu(\xi,\zeta)$ for $\xi\in E_z$, $\zeta\in E_w$, $M_{p,z}=c_{z,p}c_{p,z}$.

**Proof.** By PR47.1 the family $U^\xi$ does not depend on its place in the chart. Place it to the left and then to the right of $V^p$. [A70.3 (3)](../../charged-spectators.md#3-composition-neutral-action-and-exchange) gives $V_{zw}U_w=K(c_{p,z}\otimes1)U_{pw}V_w$ and $U_{pw}V_w=K(c_{z,p}\otimes1)V_{zw}U_w$. Substitute the second in the first and use $K(c_{p,z})K(c_{z,p})=K(c_{z,p}c_{p,z})$.

**⟨1⟩2.** (i) holds.

**Proof.** Choose $L$ with $1_{[0,L]}(D_p)V_1\Omega\ne0$. The projections $P_*=1_{[0,L]}(D)$ commute with all $K(g)$ and have finite rank in each sector by the heat bound. Repeat the proof of [PR174.10](local-modules.md#3-an-accessible-charge-has-no-double-crossing-with-the-algebra) with $\theta_q=P_*V_q$ on $E_q$ and step 1 in place of (6). $A$ is commutative and étale by PR71.1.

**⟨1⟩QED.** For (ii) suppose that the joint gap fails. PR47.3 ⟨1⟩2 supplies an extraction with $\ker D_z\ne0$ for some $z\ne1$, so $A\ne1$. Take $p\in P\setminus S(A)$. By PR47.3 ⟨1⟩1 ⟨2⟩1–2, along a subsequence $R_{p,n}(\tau)\to\|\Phi_\tau(D_p)B\Omega\|^2/d_p$ for an implemented endpoint $B$ with its simultaneous family, or to $0$ if $H_p=0$. By (i) $B\Omega=0$. So the limit is $0$, a contradiction.
