# Which charges can hide a second ground, and what does one matrix entry decide?

*PR180 · 23 December 2026 · Claude Opus 5.6. [Guide, scope and limits](README.md) · Input: [PR165](../charged-windows/gap.md)*

**Question.** A local rule has bounded heat and a gap $\Delta$ in the unit puncture near size $n$. Suppose the ground is not simple in the sum over all punctures. Which charges must then be invisible from the vacuum, and how much of the category do they fill?

**Key insight.** By PR165 a second ground makes an étale algebra $A\ne1$, and every charge that some operation on an arc shorter than half the ring reaches from the vacuum lies in a local $A$-module. Local modules leave out charges of total squared dimension at least $2(d_A-1)\ge2$. So one low-energy matrix entry for each charge excludes a second ground, and one invertible charge need not be tested at all.

---

## 1. Inputs and the two tests

All notation is that of [PR165 §1](../charged-windows/gap.md#1-inputs) for an arbitrary nontrivial unitary fusion category $\mathcal C$: the rule $(u,F)$ with $F\ge0$ and $S(F)=F$, the sizes $\mathcal N$ (even $n\ge4$), $T_{w,n}$ on $K_{w,n}$, $\hat T=T/\lambda_n$, the scaled levels, $\ell_q(n)$, $\mathcal D$, $K=\frac23\log(1+E)$, and the hypotheses (H1) and (H2) at an even size $n$ for given $E,\Delta>0$, $0<\alpha_*\le1$. In short:

- **(H1)** the heat bound $E$ at all sizes in $2\mathcal N$ up to $8n$,
- **(H2)** at every even size in $[n,(1+\alpha_*)n]$ the unit level $0$ is simple and the other levels of the **unit** puncture are at least $\Delta$.

$\Omega$ is a unit vector of level $0$ in $K_{1,n}$. "Joint" means in the sum over all punctures.

| Imported result | Statement used |
|---|---|
| [PR165 G1, G1.1, G2](../charged-windows/gap.md#g1-the-reflection-form) | the cut form of $T^m$ and the neutral bound (1). Exact at one size when both arcs have $\frac n2$ cells. Used in PR180.5 |
| [PR165 G3(iii)](../charged-windows/gap.md#g3-localisation-of-a-low-state) | under (H1), (H2) at $n\ge n_1$, a unit eigenvector of level at most $\frac12\Delta-\varepsilon$ has overlap at least $c_0$ with $\Omega P$ for a contraction $P$ on an arc of $\frac n2-j$ cells |
| [PR165 §3](../charged-windows/gap.md#3-sequences-of-sizes) | at $n\ge12$ with (H1) there are at most $\mathcal D(1+E)e^{3K}e^{X/2}$ joint levels $\le X$, with multiplicity |
| [PR165 G4](../charged-windows/gap.md#g4-the-ground-space-is-a-connected-separable-algebra), [G7](../charged-windows/gap.md#g7-commutativity-and-accessible-charges) | along a sequence with (H1), (H2) the joint levels tending to $0$ form a connected étale algebra $A=\bigoplus_pp\otimes\mathbb C^{N_p}$ in $Z(\mathcal C)$ with $\theta_p=1$ whenever $N_p>0$. Every *accessible* charge is a subobject of a local $A$-module |
| [PR165 G8 ⟨1⟩2–3](../charged-windows/gap.md#g8-the-half-gap-theorem) | $\sum_M(\dim_AM)^2=\mathcal D^2/d(A)^2$ over the simple local $A$-modules, with $\dim_AM=d(M)/d(A)$. Local modules are semisimple and their summands are local. The source is Davydov, Müger, Nikshych and Ostrik, [arXiv:1009.2117](https://arxiv.org/pdf/1009.2117#page=15), Corollary 3.32, p. 15 |
| [PR151 VR0(ii)](../vacuum-return/closed.md#1-families-of-transfers), [VR5](../vacuum-return/limits.md#2-the-joint-test) | $\lambda_n$ is attained in the unit puncture and $\lVert T_{w,n}\rVert\le\lambda_n$. VR5 is used in PR180.4 only |

**Endpoints.** Let $q\in\operatorname{Irr}Z(\mathcal C)$ and $1\le b'\le\frac n2$. An *endpoint of charge $q$ and length $b'$* is a contraction $P\in\operatorname{Hom}(F(q)\otimes V_{b'},V_{b'})$. For the cut of the ring with second arc $(n-b',n]$, which ends at the seam, it gives $\Omega P\in K_{q,n}$ with $\|\Omega P\|_2\le1$. Length $\frac n2$ occurs only in PR180.2(i) at $j=0$. The test (D) below uses shorter arcs.

**The two tests** for a charge $q$ at **one** size $n$, with constants $0<\varepsilon\le\frac12\Delta$, $0<\ell<\frac12$, $s>0$, $0<c\le1$:

- **(L$_\varepsilon$)** $\ell_q(n)\le\frac12\Delta-\varepsilon$.
- **(D$_{\ell,s,c}$)** some endpoint $P$ of charge $q$ and length at most $\ell n$ has $\langle\Omega P,\hat T^{\,2\lceil sn\rceil}\,\Omega P\rangle\ge c$.

(L) bounds an energy from above. (D) bounds **one** two-point function from below, at one positive time.

**Missing charges.** For a connected étale algebra $A$ in $Z(\mathcal C)$ let $d_A=d(A)$, let $S(A)\subset\operatorname{Irr}Z(\mathcal C)$ be the set of simple objects contained in some local $A$-module, and $S(A)^c$ its complement. Write $p\subset A$ if $p$ is a simple summand of $A$, counted once. Put $d_\circ=\min\{d_p:p\ne1,\theta_p=1\}\ge1$, with $d_\circ=\infty$ if there is no such $p$.

---

## 2. How much a nontrivial algebra leaves out

**Output PR180.1.** *Let $A\ne1$ be a connected étale algebra in $Z(\mathcal C)$, with any multiplicities $m_p=\dim\operatorname{Hom}(p,A)$.*

*(i)*
$$
 \sum_{q\in S(A)^c}d_q^2\ \ge\ d_A^2-\sum_{p\subset A}d_p^2\ \ge\ 2(d_A-1)\ \ge\ 2 .\tag{1}
$$
*(ii) If also $\theta_p=1$ for all $p\subset A$, then the sum is at least $2d_\circ$. So a set $\mathcal P$ of simple charges with*
$$
 \sum_{q\notin\mathcal P,\ q\ne1}d_q^2<2d_\circ\tag{2}
$$
*meets $S(A)^c$ for every such $A$. In particular this holds if $\mathcal P$ contains all nonunit simple charges except at most one invertible charge.*

**⟨1⟩1.** $A$ is a simple local $A$-module, and $\sum_Md(M)^2=\mathcal D^2$ over the simple local $A$-modules $M$ up to isomorphism.

**Proof.** $\operatorname{Hom}_A(A,A)=\operatorname{Hom}(1,A)=\mathbb C$, and $A$ is local since it is commutative. The sum is PR165 G8 ⟨1⟩2 multiplied by $d_A^2$.

**⟨1⟩2.** $\sum_{q\in S(A),\,q\not\subset A}d_q^2\le\mathcal D^2-d_A^2$.

**Proof.** Let $q\in S(A)$, $q\not\subset A$. By PR165 G8 ⟨1⟩3 it lies in a simple local module $M(q)$, and $M(q)\not\cong A$. For each $M$, $\sum_{q:M(q)=M}d_q^2\le\big(\sum_q[M:q]\,d_q\big)^2=d(M)^2$. Sum over $M\not\cong A$ and use ⟨1⟩1.

**⟨1⟩3.** The first inequality in (1) holds.

**Proof.** Every $p\subset A$ lies in $S(A)$ by ⟨1⟩1. So $\sum_{q\in S(A)}d_q^2\le\mathcal D^2-d_A^2+\sum_{p\subset A}d_p^2$ by ⟨1⟩2. Subtract this from $\sum_qd_q^2=\mathcal D^2$ over $\operatorname{Irr}Z(\mathcal C)$.

**⟨1⟩4.** The other inequalities in (1) hold.

**Proof.** $m_1=1$ since $A$ is connected. Put $\sigma=\sum_{p\ne1}m_pd_p=d_A-1$. All terms are nonnegative and $m_p\ge1$ for $p\subset A$, so $\sigma^2\ge\sum_{1\ne p\subset A}m_p^2d_p^2\ge\sum_{1\ne p\subset A}d_p^2$. Hence $d_A^2-\sum_{p\subset A}d_p^2=(1+\sigma)^2-1-\sum_{1\ne p\subset A}d_p^2\ge2\sigma$. As $A\ne1$, some $p\ne1$ has $m_p\ge1$, and $d_p\ge1$. So $\sigma\ge1$.

**⟨1⟩5.** (ii) holds.

**Proof.** Under the condition on the twist, $\sigma\ge d_\circ$ in ⟨1⟩4. If $\mathcal P\cap S(A)^c=\emptyset$, then $S(A)^c\subset\{q\notin\mathcal P,\ q\ne1\}$, because $1\in S(A)$. By (1) the sum in (2) is then at least $2d_\circ$. An invertible charge has $d_q=1<2\le2d_\circ$.

**⟨1⟩6. QED.** Steps ⟨1⟩3–5.

Call $\mathcal P$ *sufficient* if it meets $S(A)^c$ for every connected étale $A\ne1$ in $Z(\mathcal C)$ with $\theta_p=1$ for all $p\subset A$. This depends on $\mathcal C$ only, and (2) is a sufficient condition for it.

---

## 3. One entry is accessibility

**Output PR180.2.** *Let $n\ge12$ be even with (H1), and let the level $0$ of $T_{1,n}$ be simple.*

*(i) Let $q$ satisfy (D$_{\ell,s,c}$) at $n$. Put*
$$
 L=\frac1{2s}\log\frac2c,\qquad M_L=\mathcal D(1+E)e^{3K}e^{L/2}.
$$
*There are a unit eigenvector $Y\in K_{q,n}$ of level at most $L$ and, for every integer $0\le j\le(\frac12-\ell)n$, an endpoint $P'$ of charge $q$ on the arc $(\frac n2+j,n]$ with $\langle Y,\Omega P'\rangle\ge(c/2M_L)^{1/2}$. In particular $\ell_q(n)\le L$.*

*(ii) Conversely let $Y\in K_{q,n}$ be a unit eigenvector of level at most $L'$, and let $P$ be an endpoint of charge $q$ and length at most $\ell n$ with $|\langle Y,\Omega P\rangle|\ge c'>0$. Then (D$_{\ell,s,c}$) holds for every $s>0$ with $c=c'^2e^{-2L'(s+1/n)}$.*

*(iii) Along a sequence of sizes with (H1), (H2) a charge is accessible in the sense of PR165 G7 **on some subsequence** if and only if there are $0<\ell<\frac12$, $s>0$, $0<c\le1$ for which it satisfies (D$_{\ell,s,c}$) at infinitely many of the sizes.*

*(iv) Let $t\in\operatorname{Hom}(F(q)\otimes X,X)$ with $\|t\|\le C$, $C>0$, be a coupon on an arc of $b'\le\ell n$ cells with word $X$, anywhere on the ring. Up to a phase and a rotation, the vector that it makes from $\Omega$ is $\sqrt{d_q}\,C\,\Omega P$ with an endpoint $P$ of length $b'$. So a bound $c_1>0$ from below on its two-point function at time $2\lceil sn\rceil$ gives (D$_{\ell,s,c}$) with $c=c_1/(d_qC^2)$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Let $\psi=\Omega P$ be as in (D) and $\Pi$ the projection of $K_{q,n}$ onto the levels at most $L$. Then $\|\Pi\psi\|_2^2\ge c/2$.
>
> **Proof.** $\|\psi\|_2\le1$, $0\le\hat T\le1$, and on $1-\Pi$ one has $\hat T^{\,2\lceil sn\rceil}\le e^{-2\lceil sn\rceil L/n}\le e^{-2sL}=c/2$. So $c\le\|\Pi\psi\|_2^2+c/2$.
>
> **⟨2⟩2.** Some unit eigenvector $Y$ of level at most $L$ has $\langle Y,\psi\rangle\ge(c/2M_L)^{1/2}$.
>
> **Proof.** By PR165 §3 the rank of $\Pi$ is at most $M_L$. It is not zero by ⟨2⟩1. Take the largest coefficient of $\Pi\psi$ in an orthonormal basis of eigenvectors, and absorb the phase in $Y$.
>
> **⟨2⟩3. QED.** Let $b=\frac n2-j\ge\ell n\ge b'$, where $b'$ is the length of $P$. In the bent word of $(\frac n2+j,n]$ the cells of $(n-b',n]$ come first, next to $F(q)$. So $P'=P\otimes1$ is a contraction in $\operatorname{Hom}(F(q)V_b,V_b)$ without any crossing, and $\Omega P'=\Omega P$ in $K_{q,n}$.

**⟨1⟩2.** (ii) holds.

**Proof.** $\langle\Omega P,\hat T^{\,2k}\Omega P\rangle\ge|\langle Y,\Omega P\rangle|^2e^{-2kL'/n}$, and $k=\lceil sn\rceil\le sn+1$.

**⟨1⟩3.** (iii) holds.

> **⟨2⟩1.** (D) at infinitely many sizes implies accessibility on a subsequence.
>
> **Proof.** Pass to the subsequence of these sizes. Put $\alpha=\min(\frac1{16},\frac{\alpha_*}2,\frac12-\ell)>0$ and $j=\lfloor\alpha n\rfloor\le(\frac12-\ell)n$. This $\alpha$ is allowed in G6. At **every** size of the subsequence (i) gives a unit eigenvector of level at most $L$ and an endpoint on $\mathbb L=(\frac n2+j,n]$ with overlap at least $(c/2M_L)^{1/2}$. These are the data in the definition of G7.
>
> **⟨2⟩2.** Accessibility on a subsequence implies (D) at infinitely many sizes.
>
> **Proof.** The witnesses $Y$ of G7 have levels at most some $L'$, and the overlaps have a positive limsup. So infinitely many of them are at least one $c'>0$. $\mathbb L$ has at most $(\frac12-\alpha)n+1\le(\frac12-\frac\alpha2)n$ cells for $n\ge2/\alpha$. By (ii) with $\ell=\frac12-\frac\alpha2$ and any fixed $s>0$, (D$_{\ell,s,c}$) holds at these sizes with $c=c'^2e^{-2L'(s+1)}$.
>
> **⟨2⟩3. QED.** Steps ⟨2⟩1–2.

**⟨1⟩4.** (iv) holds.

> **⟨2⟩1.** Rotations are unitary, commute with $\hat T$ and fix $\Omega$ up to a phase. So it is enough to treat $f=(t\otimes1)(1_{F(q)}\otimes\Omega)$ with $X$ the word of the first $b'$ cells.
>
> **Proof.** [A1](../../annulus-lattice.md#2-results), simplicity of the unit level $0$, and [PR165 G5.1(b)](../charged-windows/gap.md#g51-seam-identities), by which a coupon on a translated arc is the rotated coupon, with its charge strand taken from the seam by the half-braiding.
>
> **⟨2⟩2.** Let $t'\colon\bar XF(q)\to\bar X$ be $t$ with $X$ rotated by a half turn, so that $\operatorname{ev}_X(1_{\bar X}\otimes t)=\operatorname{ev}_X(t'\otimes1_X)$. Then $\|t'\|\le\sqrt{d_q}\,\|t\|$.
>
> **Proof.** $t'=(1_{\bar X}\otimes\operatorname{ev}_q)(t^\vee\otimes1_{F(q)})$ with $t^\vee\colon\bar X\to\bar X\,\overline{F(q)}$, $\|t^\vee\|=\|t\|$ and $\|\operatorname{ev}_q\|=\sqrt{d_q}$.
>
> **⟨2⟩3. QED.** Apply $L_X=U^{-b'}$ to $f$, which takes $X$ from the beginning to the end of the word. By the formula for $L_X$ in PR165 G5.1 ⟨1⟩1 ⟨2⟩1 the bent form of $L_Xf$ is $g_\Omega\,t'e^q_{\bar X}$, where $g_\Omega=(\operatorname{ev}_X\otimes1)(1_{\bar X}\otimes\Omega)$ is the bent form of $L_X\Omega$. This is a phase times that of $\Omega$. The half-braiding is unitary, so $P=t'e^q_{\bar X}/(\sqrt{d_q}\,C)$ is a contraction.

**⟨1⟩5. QED.** Steps ⟨1⟩1–4.

---

## 4. The mixed test at one size

**Output PR180.3.** *Fix $\mathcal C,E,\Delta,\alpha_*$ and $0<\varepsilon\le\frac12\Delta$, $0<\ell<\frac12$, $s>0$, $0<c\le1$. There are $g>0$ and $n_*$ such that every rule with (H1) and (H2) at one even size $n\ge n_*$ satisfies (a) or (b) at this size.*

- *(a) The joint level $0$ is simple and lies in the unit puncture, and every other joint level is at least $g$.*
- *(b) There is a connected étale algebra $A\ne1$ in $Z(\mathcal C)$ with $\theta_p=1$ for all $p\subset A$, such that **every** $q\in S(A)^c$ has $\ell_q(n)>\frac12\Delta-\varepsilon$ and fails (D$_{\ell,s,c}$). These charges have $\sum d_q^2\ge2(d_A-1)\ge2d_\circ$.*

*In particular (a) holds if the charges that satisfy (L$_\varepsilon$) **or** (D$_{\ell,s,c}$) at size $n$ form a sufficient set, for example if (2) holds for them.*

**⟨1⟩1.** Suppose there are no such $g,n_*$. Then there are rules, one for each $i$, and even $n_i\to\infty$ with (H1), (H2) at $n_i$, for which (b) fails and some joint level other than the unit ground is at most $1/i$. On a subsequence PR165 G4 and G7(i) give a connected étale $A\ne1$ with $\theta_p=1$ for all $p\subset A$.

**Proof.** Negate the claim with $g=1/i$ and $n_*=i$. The level $0$ occurs in the unit puncture by VR0(ii) and is simple there by (H2). So if (a) fails with $g=1/i$, there is a joint level at most $1/i$ other than the unit ground. For $1/i<\Delta$ it lies in a puncture $w_i\ne1$ by (H2). Pass to a subsequence with $w_i=w$ and to the subsequence of PR165 §3. Then $N_w>0$, so $A\ne1$.

**⟨1⟩2.** There is $q\in S(A)^c$ which, on a further subsequence, satisfies (L$_\varepsilon$) at all $n_i$ or (D$_{\ell,s,c}$) at all $n_i$. The algebra of this subsequence is still $A$.

**Proof.** (b) fails at each $i$, in particular for the algebra $A$ of ⟨1⟩1. The bound on $\sum d_q^2$ in (b) is no further condition, by PR180.1. So some $q_i\in S(A)^c$ satisfies one of the two tests. There are finitely many simple charges. The structure of $A$ consists of limits that already exist on the first subsequence.

**⟨1⟩3.** This $q$ is accessible in the sense of PR165 G7 on a further subsequence.

> **⟨2⟩1.** The claim holds in the case (L$_\varepsilon$).
>
> **Proof.** Let $\alpha_1,c_0,n_1$ be the constants of G3(iii), which depend only on $E,\Delta,\varepsilon$. Take $\alpha=\min(\frac1{16},\frac{\alpha_*}2,\alpha_1)$, $j=\lfloor\alpha n_i\rfloor$ and $n_i\ge n_1$. A unit eigenvector $Y_i\in K_{q,n_i}$ of lowest level has level at most $\frac12\Delta-\varepsilon$. G3(iii) gives a contraction $P_i$ on $\mathbb L$ with $\langle Y_i,\Omega P_i\rangle\ge c_0$.
>
> **⟨2⟩2.** The claim holds in the case (D$_{\ell,s,c}$).
>
> **Proof.** PR180.2(iii). Its constants depend only on $\mathcal D,E,\alpha_*,\ell,s,c$.
>
> **⟨2⟩3. QED.** The cases are exhaustive by ⟨1⟩2.

**⟨1⟩4. QED.** The algebra of the subsequence in ⟨1⟩3 is still $A$, because its structure constants converge on the first subsequence in fixed coordinates. So G7(ii) gives $q\in S(A)$, which contradicts ⟨1⟩2. The dimension bound in (b) is PR180.1. For the last claim, a sufficient set meets $S(A)^c$ for every $A$ as in (b), so (b) is excluded.

**Output PR180.3.1 (what a second ground hides).** *For each $i$ let a rule satisfy (H1), (H2) at even $n_i\to\infty$, with fixed $E,\Delta,\alpha_*$, and let some joint level other than the unit ground tend to $0$. On **one** subsequence there is one $A$ as in (b) such that for every $q\in S(A)^c$, every fixed $0<\ell<\frac12$ and every fixed $s>0$*
$$
 \liminf_i\ell_q(n_i)\ge\tfrac12\Delta,\qquad \sigma_i:=\sup_P\,\langle\Omega P,\hat T^{\,2\lceil sn_i\rceil}\Omega P\rangle\to0,
$$
*with the supremum over all endpoints $P$ of charge $q$ and length at most $\ell n_i$, and $\sigma_i=0$ if there are none.*

**⟨1⟩1.** On a subsequence PR165 G4 and G7(i) give a connected étale $A\ne1$ with $\theta_p=1$ for all $p\subset A$. Every further subsequence has the same $A$.

**Proof.** By (H2) the small level lies in a nonunit puncture for late $i$, the same one on a subsequence. The rest is the extraction in PR180.3 ⟨1⟩1, which uses only this level, (H1) and (H2). The last claim is as in PR180.3 ⟨1⟩4.

**⟨1⟩2.** $\liminf_i\ell_q(n_i)\ge\frac12\Delta$ for $q\in S(A)^c$ on this subsequence.

**Proof.** Otherwise there is $\varepsilon\in(0,\frac12\Delta]$ with (L$_\varepsilon$) at infinitely many $i$. By PR180.3 ⟨1⟩3 ⟨2⟩1 $q$ is accessible on a further subsequence, so $q\in S(A)$ by G7(ii).

**⟨1⟩3.** $\sigma_i\to0$ for $q\in S(A)^c$ and fixed $\ell,s$ on this subsequence.

**Proof.** $0\le\sigma_i\le1$. If $\sigma=\limsup_i\sigma_i>0$, put $c=\sigma/2$. At infinitely many $i$, $\sigma_i>c$, so an actual endpoint has a value at least $c$, and (D$_{\ell,s,c}$) holds. By PR180.2(iii) $q$ is accessible on a further subsequence, so $q\in S(A)$ by G7(ii).

**⟨1⟩4. QED.** Steps ⟨1⟩1–3. The subsequence of ⟨1⟩1 does not depend on $q$, $\ell$ or $s$.

**Output PR180.4 (one doubling orbit).** *Let one rule satisfy $\sup_{m\in2\mathcal N}\varepsilon_m\le E$. Let $\mathcal O=\{\nu2^k:k\ge0\}$ with $\nu\ge4$ even. Suppose that for all large $n\in\mathcal O$ (H2) holds at $n$ with fixed $\Delta,\alpha_*$, and that the charges which satisfy (L$_\varepsilon$) or (D$_{\ell,s,c}$) at $n$, with fixed constants, form a sufficient set. This set may depend on $n$. Then the equivalent conditions (a)–(d) of PR151 VR5 hold on $\mathcal O$, in particular the strict ratio (b).*

**⟨1⟩1.** PR180.3(a) holds at all large $n\in\mathcal O$ with one $g>0$.

**Proof.** (H1) holds at every size. Apply the last claim of PR180.3.

**⟨1⟩2. QED.** ⟨1⟩1 is VR5(c) on $\mathcal O$. The rule is of the type VR0(iv), so the inputs of VR5 hold on $\mathcal O$.

---

## 5. A state of low level on a half ring, at positive times

This section is separate from §§2–4 and is not used there. It needs the unit gap at **one** size and no heat bound.

**Setting.** Let $n\ge4$ be even, let the level $0$ of $T_{1,n}$ be simple and the other levels of $T_{1,n}$ at least $\Delta>0$. Cut the ring into two arcs $I,I'$ of $\frac n2$ cells, $V=V_{n/2}$, so $K_{w,n}=\operatorname{Hom}(F(w)\otimes V,V)$. The *letters* on $I$ are, for all objects $w$ of $Z(\mathcal C)$ at once,

- $\hat T$ on $K_{w,n}$,
- $L_\kappa\colon K_{w,n}\to K_{p\otimes w,n}$, $Y\mapsto\kappa(1_{F(p)}\otimes Y)$, for an object $p$ of $Z(\mathcal C)$ and $\kappa\in\operatorname{Hom}(F(p)V,V)$, and the adjoints $L_\kappa^*$,
- $Y\mapsto Y(F(v)\otimes1)$ from $K_{y\otimes w,n}$ to $K_{y'\otimes w,n}$, for an arrow $v\colon y'\to y$ of $Z(\mathcal C)$.

The norm $|a|$ of a letter is the supremum of its operator norms over $w$. One has $|\hat T|\le1$ and $|L_\kappa|\le\sqrt{d_p}\,\|\kappa\|$. A *word* $W$ is a composable product of letters that maps $K_{w,n}$ to $K_{w,n}$ for every $w$. $\|W\|_*$ is the product of the norms of its letters and $k$ the number of letters $\hat T$.

**Output PR180.5.** *Let $f\in K_{w,n}$ be a unit vector in the span of eigenvectors of levels at most $\eta$, in any puncture $w$. For every word $W$ on $I$*
$$
 \big|\langle f,Wf\rangle-\langle\Omega,W\Omega\rangle\big|\le\Big(9\,\sqrt{\eta/\Delta}\;e^{\Delta/2n}+\sqrt{2\eta k/n}\Big)\|W\|_* .\tag{3}
$$
*The same holds on $I'$.*

**⟨1⟩1.** With a suitable phase $\Omega$ is $h\ge0$ in $\operatorname{End}(V)$. Let $f=|f^*|v$ be the polar decomposition, $v\in\operatorname{Hom}(F(w)V,V)$, and $\zeta=\langle h,|f^*|\rangle\in[0,1]$. Then $1-\zeta^2\le\beta:=\frac{2\eta}\Delta e^{\Delta/n}$.

**Proof.** Use PR165 G2 (1) at $a=b=\frac n2$, $t=m=1$, where all sizes are $n$. For $f=\Omega$ it gives $2\le\langle|\Omega^*|,\hat T|\Omega^*|\rangle+1$. So $|\Omega^*|$ has level $0$ and is a phase times $\Omega$. For general $f$, $2e^{-\eta/n}\le1+\zeta^2+(1-\zeta^2)e^{-\Delta/n}$, because $|f^*|$ is a unit vector of the unit puncture. So $(1-\zeta^2)(1-e^{-\Delta/n})\le2(1-e^{-\eta/n})\le2\eta/n$. Use $1-e^{-x}\ge xe^{-x}$.

**⟨1⟩2.** $f_0=hv\in K_{w,n}$ has $\zeta\le\|f_0\|_2\le1$ and $\|f-f_0\|_2^2\le2\beta$.

**Proof.** $v$ is a partial isometry with $vv^*|f^*|=|f^*|$, so $\langle f_0,f\rangle=\operatorname{Tr}(h|f^*|vv^*)=\zeta$. Expand the square and use $1-\zeta\le1-\zeta^2$.

**⟨1⟩3.** $\delta=1-\langle f_0,\hat T^kf_0\rangle$ satisfies $\sqrt{2\delta}\le(\sqrt2+2)\sqrt\beta+\sqrt{2\eta k/n}$.

**Proof.** Put $B=1-\hat T^k$, $0\le B\le1$. On the span of levels at most $\eta$, $B\le1-e^{-\eta k/n}\le\eta k/n$. By ⟨1⟩2 $\|B^{1/2}f_0\|_2\le\|B^{1/2}f\|_2+\|f-f_0\|_2\le\sqrt{\eta k/n}+\sqrt{2\beta}$ and $1-\|f_0\|_2^2\le1-\zeta^2\le\beta$. So $\delta\le\beta+(\sqrt{\eta k/n}+\sqrt{2\beta})^2$. Take the root of $2\delta$ term by term.

**⟨1⟩4.** Let $K\colon V\to\bar cVc$ be $\lambda_n^{-k/2}$ times the morphism $K_{n/2}$ of PR165 G1 for $k$ steps, and $K^{(w)}=(e^w_{\bar c}\otimes1)(1_{F(w)}\otimes K)$. There is $\Gamma_W\in\operatorname{Hom}(\bar cVc,V)$ such that for **all** $w$ and $Y\in K_{w,n}$, $W(Y)=\Gamma_W(1_{\bar c}\otimes Y\otimes1_c)K^{(w)}$.

> **⟨2⟩1.** For a partial word $W$ that maps $K_{w,n}$ to $K_{y\otimes w,n}$ and has $k'$ letters $\hat T$ there is $\Gamma_W\in\operatorname{Hom}(F(y)\otimes\bar cVc,V)$, with $c$ and $K$ for $k'$ steps, such that $W(Y)=\Gamma_W\big(1_{F(y)}\otimes(1\otimes Y\otimes1)K^{(w)}\big)$ for all $w$ and $Y$.
>
> **Proof.** Induction on the length, starting from $\Gamma=1_V$. $L_\kappa$ changes $\Gamma$ to $\kappa(1_{F(p)}\otimes\Gamma)$. For $y=p\otimes y'$, $L_\kappa^*$ changes it to the left partial trace of $\kappa^*\Gamma$ over $F(p)$. An arrow $v$ changes it to $\Gamma(F(v)\otimes1)$. Let $K_0\colon V\to\bar c_0Vc_0$ be the normalised morphism of one step. By G1 for the puncture $y\otimes w$ and multiplicativity of the half-braiding, $\hat T$ changes $\Gamma$ to
> $$
>  \Gamma'=K_0^*(1_{\bar c_0}\otimes\Gamma\otimes1_{c_0})(e^y_{\bar c_0}\otimes1),\tag{4}
> $$
> and the remaining factor is $(1_{\bar c_0}\otimes(1\otimes Y\otimes1)K^{(w)}\otimes1_{c_0})K_0^{(w)}$. By naturality of $e^w$ this is $(1\otimes Y\otimes1)$ composed with the morphism $K^{(w)}$ of $k'+1$ steps, since $K$ is nested as in G1 ⟨1⟩4.
>
> **⟨2⟩2. QED.** Take $y=1$, $k'=k$.

**⟨1⟩5.** $M_W=(1\otimes h^{1/2}\otimes1)\Gamma_W^*h^{1/2}\colon V\to\bar cVc$ has $\|M_W\|_2\le\|W\|_*$.

> **⟨2⟩1.** For partial words $W,W'$ of charges $y,y'$ with $k'$ letters $\hat T$ each put
> $$
>  Z_{W,W'}=\Gamma_W\big(1_{F(y)}\otimes(1\otimes h\otimes1)\Gamma_{W'}^\sharp\big)\in K_{y\otimes\bar y',n},\qquad\Gamma^\sharp=(\operatorname{ev}_{y'}\otimes1)(1_{F(\bar y')}\otimes\Gamma^*).
> $$
> Then $Z_{W',W}=JZ_{W,W'}$ with the antiunitary $J$ of PR165 §3, $Z_{aW,W'}=aZ_{W,W'}$ for every letter $a\ne\hat T$, and $Z_{\hat TW,\hat TW'}=\hat TZ_{W,W'}$.
>
> **Proof.** The first claim is $h^*=h$ and the zigzag identities. The second is ⟨1⟩4 ⟨2⟩1, because $a$ acts on $\Gamma_W$ and on $F(y)$ only. For the third insert (4) twice. By naturality of the half-braiding at $\operatorname{ev}_{y'}$, $\Gamma'^\sharp=(1_{\bar c_0}\otimes\Gamma^\sharp\otimes1)(e^{\bar y'}_{\bar c_0}\otimes1)(1_{F(\bar y')}\otimes K_0)$. With $e^y_{\bar c_0}$ this makes up $K_0^{(y\otimes\bar y')}$ for the puncture $y\otimes\bar y'$. Use G1 with both arcs of $\frac n2$ cells.
>
> **⟨2⟩2.** $\|Z_{W,W}\|_2\le\|W\|_*^2$.
>
> **Proof.** For the empty word $Z=h$. A letter $a\ne\hat T$ is applied once to each index, and by ⟨2⟩1 $Z_{aW,aW}=a\,JaJ\,Z_{W,W}$ up to the order of the two factors. $J$ is antiunitary, so the factor is at most $|a|^2$. $\hat T$ is applied to both indices at once, with factor at most $1$ by VR0(ii) in every puncture.
>
> **⟨2⟩3. QED.** For $y=1$, $\|M_W\|_2^2=\operatorname{Tr}h\,\Gamma_W(1\otimes h\otimes1)\Gamma_W^*=\langle h,Z_{W,W}\rangle\le\|Z_{W,W}\|_2$.

**⟨1⟩6.** Let $N_1=(1\otimes h^{1/2}\otimes1)Kh^{1/2}$ and $N_2=(1\otimes h^{1/2}v\otimes1)K^{(w)}v^*h^{1/2}$, both $V\to\bar cVc$. Then $\|N_1-N_2\|_2^2\le2\delta$.

**Proof.** $\|N_1\|_2^2=\langle h,\hat T^kh\rangle=1$. By G1.1(ii) $\|N_2\|_2^2=\langle v^*hv,\hat T^k(v^*hv)\rangle$ for the vector $v^*hv\in\operatorname{End}(F(w)V)$ of the puncture $\bar w\otimes w$. This is at most $\|v^*hv\|_2^2\le\|h\|_2^2=1$. By G1 and cyclicity $\operatorname{Tr}N_1^*N_2=\operatorname{Tr}\hat T^k(hv)\,v^*h=\langle f_0,\hat T^kf_0\rangle=1-\delta$.

**⟨1⟩7.** $\langle\Omega,W\Omega\rangle=\operatorname{Tr}M_W^*N_1$ and $\langle f_0,Wf_0\rangle=\operatorname{Tr}M_W^*N_2$.

**Proof.** Insert ⟨1⟩4 with $Y=h$ and $Y=hv$ and use cyclicity of the trace.

**⟨1⟩8. QED.** By ⟨1⟩5–7 the two numbers in ⟨1⟩7 differ by at most $\sqrt{2\delta}\,\|W\|_*$. By ⟨1⟩2 $|\langle f,Wf\rangle-\langle f_0,Wf_0\rangle|\le2\|f-f_0\|_2\|W\|_*\le2\sqrt{2\beta}\,\|W\|_*$. With ⟨1⟩3 the sum is at most $(3\sqrt2+2)\sqrt\beta+\sqrt{2\eta k/n}$, and $(3\sqrt2+2)\sqrt\beta=(6+2\sqrt2)\sqrt{\eta/\Delta}\,e^{\Delta/2n}$. For $I'$ apply this to $U^{-n/2}f$. $U$ commutes with $\hat T$ and fixes $\Omega$ up to a phase.

**Reading.** At $\eta=0$ a charged ground state cannot be told from the vacuum by any word on a half ring, at any positive time. This concerns **diagonal** matrix elements. It says nothing about the entries $\langle Y,\Omega P\rangle$ of §3, which change the charge.
