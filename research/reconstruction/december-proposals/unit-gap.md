# When does one positive self-turned rule keep a uniform gap inside the unit puncture?

*PR182, UG0–UG4 · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). Everything here is **proposed and unreviewed**. Labels UG0–UG4 are local to this file. All statements are for an arbitrary nontrivial unitary fusion category $\mathcal C$ with its associator and multiplicities. No fibre functor, input braiding, integrality or multiplicity-freeness is used.*

**Key insight.** A slow neutral level is a bit that both halves of a small ring can read and that time does not change. Put this bit on a ring $2N$ times longer. Bounded heat leaves room for few static patterns, and a pattern in which two opposite places disagree has $2N$ distinct translates. So each such pattern is costly, and **opposite places must agree up to an error of order $1/N$**. A larger disagreement, seen in one finite torus, therefore excludes the slow level.

| Output | Statement | Status |
|---|---|---|
| UG0(i) | For every $\mathcal C$ some strictly positive self-turned faces have bounded heat, never enter the contracting regime and have a neutral splitting that vanishes doubly exponentially in the number of doublings | proposed, unconditional |
| UG0(ii) | For every $\mathcal C$ some strictly positive self-turned face has bounded heat, a floor for $\kappa_n$ and a uniform neutral gap. **It is a decoupled spectator and no progress towards the joint vacuum** | proposed, unconditional |
| UG1 | A small second neutral level gives a *projection* on half a ring that hardly changes in time | proposed, rests on NC0, unreviewed |
| UG2 | On a ring $2N$ times longer, opposite places disagree about it with probability at most $(1+E)^2/4N$ plus a small error | proposed |
| UG3 | A finite check that forces a uniform neutral gap | proposed, hypothesis not verified for any category-coupled rule |
| UG4 | Neither UG3 nor the response bound of NC3 is necessary for the gap | proposed, unconditional |

**Frozen on 23 December 2026.** Written once and not re-read in full. No step has been checked by anyone but the author. **Unchecked:** NC0, on which UG1 and hence UG3 rest (UG2 does not use it), the strip lemma UG2 ⟨1⟩1 when $F$ has a kernel, and the sector counts in UG0. **Unproved:** Conjectures M and X, and the hypothesis (5) of UG3 for any rule coupled to $\mathcal C$.

**What this says about the target.** Read literally, the target is "a uniform neutral gap while the orbit avoids the contracting regime". By UG0(i) strict positivity, the turn and heat do not give it. By UG0(ii) it can be met for every $\mathcal C$ by a rule that does not couple the critical variables to $\mathcal C$ at all. So the neutral gap is a real condition, but it must be asked for **together** with the loss of the charges.

## 1. Inputs

**Data (L).** $u$ is symmetrically self-dual with standard cup $R$, and $Y=uu$ contains $1$ and generates $\mathcal C$. $F\in\operatorname{End}(uu)$, $F\ge0$, $S(F)=F$. $T_{p,n}=A^{1/2}BA^{1/2}$ on $\operatorname{Hom}(Fp,u^{2n})$ as in [PR151 VR0(iv)](../vacuum-return/closed.md). $\mathcal N=\{\nu2^k\}$ is one doubling orbit, $\nu\ge4$ even, with $T_n\ne0$ there. $\lambda_n=\|T_n\|=\|T_{1,n}\|$ and $\tau_n=(T_{1,n}/\lambda_n)^n$ on $K_{1,n}$. The *second neutral level* is $x_n=n\log(\lambda_n/\mu_n)$, with $\mu_n$ the second eigenvalue of $T_{1,n}$ counted with multiplicity.

**(Heat).** $\varepsilon_n\le E$ for all $n\in2\mathcal N$. Then for $n\in2\mathcal N$, $1\le\operatorname{Tr}\tau_n=\mathcal D^{-1}Q_n(n)\le\mathcal D^{-1}Q_n(n/2)=1+\varepsilon_n\le1+E$. For $n=2^jm$ in $\mathcal N$, VR3.1(7) and VR4(i) give
$$
 0\le n\log\lambda_m-m\log\lambda_n\le\tfrac{2^{j+1}}3\log(1+E). \tag{1}
$$

| Import | Used as |
|---|---|
| VR0(i)–(iv), VR2(ii), VR3, VR3.1, VR4, VR5 of PR151 | Closed traces, contraction, limits |
| [A52.1](../../turned-ring.md), and $(C^{-1})_{1w}=d_w/\mathcal D$ from [PR10 §1](../pressure.md) | A unit trace is $\sum_w\frac{d_w}{\mathcal D}$ times turned traces, with coupons. Reflection of a band is the adjoint. |
| [PR159.4](../moving-witness/simplicity.md) ⟨1⟩1 and Output | Half-ring form of $T_{1,n}$. Simple joint top at each size for $F>0$. |
| [A1](../../annulus-lattice.md) | The cyclic translation is unitary, moves coupons and commutes with $T_{1,n}$ |
| NC0, a working note, **unreviewed**. Its later edition is [PR172 NR0](../neutral-response/proof.md#2-nr0-two-components-on-a-half-ring) | Only in UG1 |

**Half ring.** For even $m$ let $b=m/2$ and $\mathfrak A_b=\operatorname{End}(Y^b)$. Then $K_{1,m}\cong L^2(\mathfrak A_b)$. A coupon $x=x^*$ on the left half acts as left multiplication $L_x$, and its mirror image $\theta x$ on the right half as right multiplication. Put $Q_x\Psi=x\Psi x$. For a projection $e$ write $e'=1-e$.

## 2. UG0. The neutral gap by itself

**Output UG0.** *Let $\mathcal C$ be nontrivial.*

*(i) There are data (L) with $F>0$ and (Heat) on an orbit such that $\varepsilon_n>\varepsilon_0(\mathcal C)$ at every $n\in2\mathcal N$, $T_n$ has a simple top at every size, and $0<x_{\nu2^k}\le C\,2^{-2^{k-k_0}}$ for all late $k$.*

*(ii) There are data (L) with $F>0$ and (Heat) such that $x_n\ge c>0$ at every size, $x_n\to\pi/2$ and $\kappa_n\to\pi/6$. For these $\varepsilon_n>\varepsilon_0(\mathcal C)$ at all late sizes, and for some $p\ne1$ the lowest level of $T_{p,n}$ tends to $0$.*

**⟨1⟩1.** (i) holds.

> **⟨2⟩1.** Let $\widetilde{\mathcal C}=\mathcal C\boxtimes\operatorname{Rep}\mathbb Z_2$, $u_0=1\oplus w$ as in VR2(ii) for $\mathcal C$, and $\tilde u=u_0\boxtimes(1\oplus\mathrm{sgn})$. On the second factor $\mathbb C^2$ take the basis $\pm$ exchanged by $\mathbb Z_2$, and let $\Pi_\pm$ be the projection of $\tilde u\tilde u$ onto $(1\otimes|\pm\rangle)^{\otimes2}$. Then $F_0=\Pi_++\Pi_-\in\operatorname{End}_{\widetilde{\mathcal C}}(\tilde u\tilde u)$, $F_0\ge0$ and $S(F_0)=F_0$.
>
> **Proof.** $\mathbb Z_2$ exchanges $\Pi_\pm$. Each is a projection onto $1\otimes1$ for a unit summand of $\tilde u$ after forgetting $\mathbb Z_2$, and is fixed by $S$ as in VR2 ⟨1⟩2. The cup of $\tilde u$ is $\mathbb Z_2$-invariant.
>
> **⟨2⟩2.** The transfers of $F_0$ in $\widetilde{\mathcal C}$ are projections. Their rank is $v^0_p$ at $(p;0,\chi)$ for both characters $\chi$, where $0$ denotes the untwisted seam, and zero at twisted seams. So $\tilde\varepsilon_n=0$ at every size.
>
> **Proof.** Both layers force one common sign on all strands and the unit summand of $u_0$ everywhere. A twisted seam exchanges the signs. The two sign vectors span one copy of each character. The unit entry of the record is $1$.
>
> **⟨2⟩3.** Put $F_\theta=F_0+\theta(1+\tilde R\tilde R^*)$. For small $\theta>0$: $F_\theta>0$, $S(F_\theta)=F_\theta$, $\tilde\varepsilon_{2\nu}(F_\theta)\le\varepsilon_0(\widetilde{\mathcal C})$, and the counts $v_{(1;0,1)}=v_{(1;0,\mathrm{sgn})}=1$ of VR3(iii) hold at all sizes $\nu2^k$, $k\ge1$.
>
> **Proof.** $S$ exchanges $1$ and $\tilde R\tilde R^*$. Use continuity on fixed spaces, VR3(ii) and VR3.1(iii) on $\{\theta\ge0\}$ near $0$. The limit vector is locally constant and the counts are constant in $\theta$ at each size, since no value $(\mu/\lambda)^{n/2}$ lies near $\frac12$.
>
> **⟨2⟩4. QED.** Forget $\operatorname{Rep}\mathbb Z_2$. This gives data (L) on $\mathcal C$ with site $u=u_0\otimes\mathbb C^2$ and $T_{p,n}=\bigoplus_\chi\widetilde T_{(p;0,\chi),n}$. By ⟨2⟩3 the unit puncture has two eigenvalues with $(\mu/\lambda_n)^{n/2}\ge1-2\widetilde{\mathcal D}\tilde\varepsilon_n$. So $x_n\le5\widetilde{\mathcal D}\tilde\varepsilon_n$, and $\tilde\varepsilon$ decays doubly exponentially by VR3(ii). The top is simple by PR159.4. By VR0(i) in $\widetilde{\mathcal C}$, $1+\varepsilon_n\le2(1+\tilde\varepsilon_n)$. If $\varepsilon_n\le\varepsilon_0(\mathcal C)$ at one size, VR3(iii) in $\mathcal C$ leaves one unit eigenvalue with $(\mu/\lambda)^{n'/2}>\frac12$ at all later sizes $n'$, against two of them.

**⟨1⟩2.** *A strictly positive critical face on $\mathbb C^2\otimes\mathbb C^2$.* With Pauli matrices $X,Z$ and $r=\sqrt2-1$ put $G=(1+rX\otimes X)(1+rZ\otimes Z)$. Then $G>0$ and $S(G)=G$ for the cup $\sum_a|aa\rangle$. The transfer $T^G_n$ on $2n$ spins has a simple top, bounded heat $\operatorname{Tr}(T^G_n/\|T^G_n\|)^{n/2}$, second level at least $c>0$ at every $n$ with limit $\pi/2$, and $\kappa_n\to\pi/6$.

> **⟨2⟩1.** $G>0$ and $S(G)=G$.
>
> **Proof.** The factors commute and have eigenvalues $1\pm r>0$. With $\tilde Y=XZ$, $S$ takes $1$, $X\otimes X$, $Z\otimes Z$ to $\frac12(1+XX+ZZ+\tilde Y\tilde Y)$, $\frac12(1+XX-ZZ-\tilde Y\tilde Y)$ and $\frac12(1-XX+ZZ-\tilde Y\tilde Y)$, and $\tilde Y\otimes\tilde Y$ to $\frac12(1-XX-ZZ+\tilde Y\tilde Y)$. As $G=1+rXX+rZZ+r^2\tilde Y\tilde Y$, $S(G)=G$ reduces to $1=2r+r^2$.
>
> **⟨2⟩2.** $T^G_n=V_1V_2$ with commuting factors $V_i=(1-r^2)^n\,e^{\frac K2\sum a_j}e^{K\sum b_j}e^{\frac K2\sum a_j}$, $\tanh K=r$, $\sinh2K=1$. Here $a_1,b_1,\dots,a_n,b_n$ are involutions in cyclic order. Neighbours anticommute and all others commute. For $V_1$, $(\prod a_j,\prod b_j)=(P_X,P_Z)$ with $P_X=\prod X$ and $P_Z=\prod Z$. For $V_2$ it is $(P_Z,P_X)$.
>
> **Proof.** Take $a_j=X_{2j-1}X_{2j}$, $b_j=Z_{2j}Z_{2j+1}$ for $V_1$ and exchange $X,Z$ for $V_2$. $1+ra=\sqrt{1-r^2}\,e^{Ka}$.
>
> **⟨2⟩3.** In the sector $(\prod a,\prod b)=(\epsilon,\epsilon')$ the eigenvalues of $V_i$ are $(1-r^2)^ne^{\frac12\sum_k\pm\gamma_k}$ with $\cosh\gamma_k=2-\cos k$, $\gamma_k\ge0$, where $e^{ikn}=-\epsilon\epsilon'$. The parity of the number of minus signs is fixed. It is even for $(+,+)$, where all signs plus occur.
>
> **Proof.** Write $a_j=i\psi_{2j-1}\psi_{2j}$, $b_j=i\psi_{2j}\psi_{2j+1}$, $\psi_{2n+1}=\sigma\psi_1$. Moving $\psi_1$ through $2n-1$ factors gives $\prod b=-\sigma\prod a$. Conjugation by $V_i$ acts on the $\psi$ by $2\times2$ symbols with half trace $\cosh^22K-\sinh^22K\cos k$. For the parity in the antiperiodic case use different couplings $K_a,K_b$. There $\gamma_k>0$ for all $K_a,K_b\ge0$ not both zero, so no crossing occurs on a path to $K_b=0$, where the top has all $a_j=1$ and $\epsilon=+$.
>
> **⟨2⟩4.** Let $\gamma(k)=\sum_rc_re^{irk}$. Then $c_r<0$ for $r\ne0$ and $r^2c_r\to-1/\pi$. So $\frac n2\big(\sum_{\text{antiper.}}\gamma-\sum_{\text{per.}}\gamma\big)=-n^2\sum_{l\text{ odd}}c_{nl}$ is positive for every $n$ and tends to $\pi/4$. Per factor $V_i$, $\kappa_n=\frac{n^2}2\sum_{l\ne0}(-1)^lc_{nl}\to\pi/12$.
>
> **Proof.** $\gamma(k)=\frac1{2\pi}\int\log(4-2\cos k-2\cos\omega)\,d\omega$. Expand $\log(1-\frac{\cos k+\cos\omega}2)=-\sum_{j\ge1}\frac1j\big(\frac{\cos k+\cos\omega}2\big)^j$. $\gamma$ is smooth except for a jump $2$ of its slope at $k=0$. Use Poisson summation, $\sum_{l\,\mathrm{odd}}l^{-2}=\pi^2/4$ and $\sum_{l\ne0}(-1)^ll^{-2}=-\pi^2/6$.
>
> **⟨2⟩5. QED.** $V_1$ and $V_2$ always have the same $\epsilon\epsilon'$. In $(+,+)$ the top is simple and further levels are at least $2n\gamma_{\pi/n}\to2\pi$. In $(-,-)$ both factors have a minus sign, so levels are at least $2n\gamma_{\pi/n}$. In the mixed sectors they are at least twice the number in ⟨2⟩4, with equality for one vector in each. All these are positive at every $n$ with positive limits. Since $\gamma_k\ge c_0|k|$ on $|k|\le\pi$, the normalised trace at time $n/2$ is at most a constant times $\prod_j(1+e^{-c_1j})^4$.

**⟨1⟩3.** (ii) holds.

**Proof.** Let $F'=\Pi+\theta(1+RR^*)$ on $u_0u_0$ be a strict face in the contracting regime of $\mathcal C$, as in [PR157 R1(ii)](../charged-fold/fold.md). Take $u=u_0\otimes\mathbb C^2$ and $F=F'\otimes G$, with the legs reordered. Then $F>0$, $S(F)=F$ and $T_{p,n}=T'_{p,n}\otimes T^G_n$. Levels add. By VR3(iii) the unit puncture of $T'$ has one level near $0$, and all others tend to infinity. At each finite size its top is simple. Some $p\ne1$ has $v_p\ge1$ and a level tending to $0$. $\kappa$ adds, and that of $T'$ tends to $0$. A size with $\varepsilon_n\le\varepsilon_0$ would force $\kappa_n\to0$.

**⟨1⟩4. QED.** Steps ⟨1⟩1 and ⟨1⟩3.

**Reading.**

- In (i) the neutral bit is a *charge of the larger category* $\mathcal C\boxtimes\operatorname{Rep}\mathbb Z_2$. Any universal argument for the neutral gap must fail on such rules, so it must use more than positivity, heat, the turn and $\varepsilon_n>\varepsilon_0$.
- (ii) uses a known free-fermion spectrum. **It is an obstruction to a target, not a construction.** All its critical variables are multiplicities on which $\mathcal C$ acts trivially. It meets hypotheses 1 and 2 of [PR157 E](../charged-fold/fold.md) and the floor of [PR156](../casimir-floor/README.md). By PR157 (10) its third hypothesis fails for every admissible choice of terms. It is also a witness for [PR162 HF9](../heat-windows/README.md) on the given $\mathcal C$, so witnesses of a floor with bounded heat alone select nothing coupled to $\mathcal C$.
- Both sites have multiplicity. For multiplicity-free sites neither part is claimed.

## 3. UG1. The slow bit as a projection

**Output UG1.** *For $E<\infty$ and $\rho\in(0,\frac12]$ there is $\epsilon_1(E,\rho)>0$ such that for data (L) and even $m$ with $\operatorname{Tr}\tau_m\le1+E$ and $x_m\le\epsilon_1$ there is a projection $e\in\mathfrak A_{m/2}$ with*
$$
 \|Q_e\tau_mQ_{e'}\|\le\rho,\qquad\operatorname{Tr}(\tau_mL_e)\ge1-\rho,\qquad\operatorname{Tr}(\tau_mL_{e'})\ge1-\rho. \tag{2}
$$
*The number $\epsilon_1$ comes from compactness and is not computed. It does not depend on $\mathcal C,u,F,m$.*

**⟨1⟩1.** If the claim fails, there are $\mathfrak A_i,\tau_i$ with second levels tending to $0$ and no such projection. In the ultraproduct of NC0 ⟨1⟩1–4 there are orthogonal unit vectors $\Omega_A,\Omega_B$ in the cone, fixed by the compact limit $\tau$, and the support projection $s$ of $\Omega_A$ with $Q_s\tau Q_{1-s}=0$, $s\Omega_A=\Omega_A$, $s\Omega_B=0$. There are also contractions $0\le a_\alpha\le1$ in the ultraproduct algebra that tend strongly to $s$.

**Proof.** NC0 ⟨1⟩1–5. Its input, a positive operator that preserves the cone, has bounded trace and two eigenvalues near one, is the half-ring form of $T_{1,m}$.

**⟨1⟩2.** Let $p_\alpha$ be the class of the spectral projections $1_{[1/2,1]}$ of the lifts of $a_\alpha$. Then $p_\alpha\to s$ strongly.

**Proof.** On $[0,1]$, $|1_{[1/2,1]}(y)-y|\le2y(1-y)$. So $\|(p_\alpha-a_\alpha)\xi\|\le2\|a_\alpha(1-a_\alpha)\xi\|\to2\|s(1-s)\xi\|=0$.

**⟨1⟩3. QED.** The same holds for right multiplications. As $\tau$ is compact, $\|Q_{p_\alpha}\tau Q_{1-p_\alpha}\|\to0$. Also $\langle\Omega_A,L_{p_\alpha}\Omega_A\rangle\to1$ and $\langle\Omega_B,L_{1-p_\alpha}\Omega_B\rangle\to1$. For a unit vector $\Omega$ fixed by $\tau$, $\operatorname{Tr}(\tau_iL_x)=\operatorname{Tr}(L_x^{1/2}\tau_iL_x^{1/2})$ has lower limit at least $\langle\Omega,L_x\Omega\rangle$ for $0\le x\le1$, because $\tau_i\ge\tau_i|\Omega_i\rangle\langle\Omega_i|\tau_i/\langle\Omega_i,\tau_i\Omega_i\rangle$. So (2) holds for some $\alpha$ and some $i$, a contradiction.

## 4. UG2. Opposite places on a longer ring

**Setting.** $m\in2\mathcal N$, $b=m/2$, $N\ge2$ a power of two, $n=2Nm$. Divide the ring of $n$ cells into $2N$ blocks of $m$ cells. For a projection $e\in\mathfrak A_b$ let $e_j$ be $e$ on the first $b$ cells of block $j$, for $j\in\mathbb Z/2N$. These are translates, with no reflection. $e_0$ and $e_N$ sit at opposite places.

**Output UG2.** *Assume (L) and (Heat) with constant $E$. Let $\rho=\|Q_e\tau_mQ_{e'}\|$. Then*
$$
 \frac{\operatorname{Tr}_{K_{1,n}}\big(T_{1,n}^{2n}\,e_0e_N'\big)}{\lambda_n^{2n}}\ \le\ \frac{(1+E)^2}{4N}+B_N\,\rho^{1/2},\qquad
 B_N=2^{8N^2}\mathcal D^{2N}(1+E)^{2N+6N^2}. \tag{3}
$$
*So the same bound holds for the probability $\langle e_0e'_N\rangle_{n,2n}$ in the unit trace on the torus $n\times2n$ and for $\langle\Omega_n,e_0e_N'\Omega_n\rangle$ in each unit top vector $\Omega_n$.*

**⟨1⟩1.** *Strips.* Let the ring be divided into consecutive arcs of $b$ cells, and let the height be $h=Mm$. For a word $x$ on an arc, that is $h$ transfers with coupons of $\mathfrak A_b$ at the times $0,m,\dots,(M-1)m$, there are operators $Y_w(x)$ on $K_{w,h}$ with
$$
 \operatorname{Tr}_{K_1}[x^1|\cdots|x^r]=\mathbf t\big(Y(x^1)\cdots Y(x^r)\big),\qquad\mathbf t=\sum_w\tfrac{d_w}{\mathcal D}\operatorname{Tr}_{K_{w,h}},\qquad Y(\theta x)=Y(x)^* .
$$

**Proof.** Cut the closed diagram along the lines between arcs. They run through cell boundaries, so they meet only vertices of $B$. In the turned reading such a vertex is $S(F)=F\ge0$, which is split as $F^{1/2}F^{1/2}$. The coupons lie strictly inside their arcs, between the two factors $A^{1/2}$ of successive transfers. Use A52.1 for the closed diagram. By A52.1 ⟨1⟩1 the mirror image is the adjoint.

**⟨1⟩2.** *One history per place.* For a pattern in space and time $c:\mathbb Z/4N\times\mathbb Z/2N\to\{e,e'\}$ let $O_{c(t)}=\prod_jc(t,j)_j$ and $w(c)=\operatorname{Tr}\prod_{t}(T_{1,n}^mO_{c(t)})$. Let $r(c)$ be the total number of cyclic changes of label in time. Then
$$
 |w(c)|\le\mathcal D^{2N}(1+E)^{2N+6N^2}\,\lambda_n^{2n}\,\rho^{\,r(c)/4}. \tag{4}
$$

> **⟨2⟩1.** Here $M=4N$, so $h=4Nm=2n$. The ring has $4N$ arcs, of which $2N$ carry histories $c_j$ and $2N$ carry the empty word. By Hölder for the positive trace $\mathbf t$, $|w(c)|\le\prod_{\text{arcs}}\big(\mathbf t|Y|^{4N}\big)^{1/4N}$.
>
> **⟨2⟩2.** $\mathbf t\big((YY^*)^{2N}\big)\le\mathcal D^{2N-1}\big(\mathbf t(YY^*)\big)^{2N}$.
>
> **Proof.** For $X_w\ge0$ and $d_w\ge1$, $\sum d_w\operatorname{Tr}X_w^{2N}\le(\sum d_w\operatorname{Tr}X_w)^{2N}$.
>
> **⟨2⟩3.** For a history $g$, $\mathbf t(Y(g)Y(g)^*)=\operatorname{Tr}_{K_{1,m}}\prod_t(T_{1,m}^mQ_{g(t)})\le(1+E)\lambda_m^{mM}\rho^{r(g)/2}$. For the empty word the bound is $(1+E)\lambda_m^{mM}$.
>
> **Proof.** By ⟨1⟩1 the left side is the trace on the ring $[g|\theta g]$ of $m$ cells, where the pair of coupons acts as $Q_{g(t)}$. Write it as a cyclic product of $Q_{g(t)}\tau_mQ_{g(t+1)}$, of norm at most $1$, or at most $\rho$ at a change. Put the trace norm, at most $\operatorname{Tr}\tau_m\le1+E$, on one factor. The number $r$ of changes is even. If $r\ge2$ at least $r-1\ge r/2$ changes remain.
>
> **⟨2⟩4. QED.** Multiply. The powers of $\mathcal D$ and $1+E$ from ⟨2⟩2–3 are at most $\mathcal D^{2N}(1+E)^{2N}$. The power of $\lambda_m$ is $\lambda_m^{2NmM}=\lambda_m^{nM}$. By (1) with $n=2^jm$, $2^j=2N$, $\lambda_m^{nM}\le\lambda_n^{mM}(1+E)^{\frac{4N}3\cdot4N}$, $mM=2n$ and $\frac{16}3\le6$.

**⟨1⟩3.** *Patterns that change.* The sum of $|w(c)|/\lambda_n^{2n}$ over all $c$ with $r(c)\ge1$ is at most $B_N\rho^{1/2}$.

**Proof.** There are at most $2^{8N^2}$ patterns, and $r(c)\ge2$. Use (4) and $\rho\le1$.

**⟨1⟩4.** *Static patterns.* For $s:\mathbb Z/2N\to\{e,e'\}$ let $t_s=\lambda_n^{-n}\operatorname{Tr}(O_sT_{1,n}^mO_s)^{2N}$. Then
$$
 \sum_{s:\,s(0)=e,\ s(N)=e'}\lambda_n^{-2n}\operatorname{Tr}(O_sT_{1,n}^mO_s)^{4N}\le\frac{(1+E)^2}{4N}.
$$

> **⟨2⟩1.** $\sum_st_s\le1+E$.
>
> **Proof.** The $O_s$ are orthogonal projections with sum $1$. For $X\ge0$, $\sum_s\operatorname{Tr}(O_sXO_s)^{2N}\le\operatorname{Tr}X^{2N}$. With $X=T_{1,n}^m$ the right side is $\lambda_n^n\operatorname{Tr}\tau_n$.
>
> **⟨2⟩2.** If $s(0)\ne s(N)$ then $t_s\le(1+E)/2N$.
>
> **Proof.** Translation by one block is a unitary that commutes with $T_{1,n}$ and shifts $s$. So $t$ is constant on orbits. $s$ is not fixed by the shift by $N$. Every nontrivial subgroup of $\mathbb Z/2N$ contains $N$, because $2N$ is a power of two. So $s$ has $2N$ distinct translates. Use ⟨2⟩1.
>
> **⟨2⟩3. QED.** The summand is at most $\|O_sT_{1,n}^mO_s\|^{2N}\lambda_n^{-n}\,t_s\le t_s^2\le\frac{1+E}{2N}t_s$. The shift by $N$ maps the patterns with $s(0)=e,s(N)=e'$ injectively to patterns with $s(0)=e',s(N)=e$. So their total $t_s$ is at most $\frac{1+E}2$.

**⟨1⟩5. QED.** Insert $1=e_j+e'_j$ at every place $j$ and every time $tm$, $0\le t<4N$. At time $0$ the coupon $e_0e'_N$ selects the patterns with $c(0,0)=e$, $c(0,N)=e'$. So the left side of (3) is the sum of $w(c)/\lambda_n^{2n}$ over these. **These numbers may have any phase. Only their moduli and the exact identity of the sum are used.** Steps ⟨1⟩3–4 give (3). Next, $\operatorname{Tr}T_{1,n}^{2n}\ge\lambda_n^{2n}$, and $T_{1,n}^{2n}\ge\lambda_n^{2n}|\Omega_n\rangle\langle\Omega_n|$ with $e_0e'_N\ge0$.

*(In ⟨1⟩2 the index set of $c$ is $\{0,\dots,4N-1\}$ in time and $\mathbb Z/2N$ in space.)*

**Why the time is $2n$.** At time $n$ the patterns with two domain walls are individually rare, but their sum is not. The second period supplies the factor $1/2N$.

## 5. UG3. A finite check

Call $e\in\mathfrak A_{m/2}$ *fair at size $m$* if $\operatorname{Tr}(\tau_mL_e)\ge\frac12$ and $\operatorname{Tr}(\tau_mL_{e'})\ge\frac12$.

**Output UG3.** *Assume (L) and (Heat) with constant $E$. Fix $N=2^i\ge2$ and $\delta\in(0,1)$. Put $\rho_*=\min(\frac12,(\delta/2B_N)^2)$ and $\epsilon_*=\epsilon_1(E,\rho_*)$, which depend on $\mathcal D,E,N,\delta$ only.*

*(i) Let $m\in2\mathcal N$ and $n=2Nm$. If every projection $e$ on $m/2$ cells that is fair at size $m$ and has $\|Q_e\tau_mQ_{e'}\|\le\rho_*$ satisfies*
$$
 \langle e_0e_N'\rangle_{n,2n}\ \ge\ \frac{(1+E)^2}{4N}+\delta, \tag{5}
$$
*then $x_m>\epsilon_*$. The same holds with $\langle\Omega_n,e_0e'_N\Omega_n\rangle$ in (5).*

*(ii) If this holds at all late $m$ of the orbit, then $\dim\ker D^{(a)}_1=1$ for every closed limit in $\Omega$ and every scale $a$.*

*(iii) For any family of such data with one $E$, one $N$ and one $\delta$ the gap is uniform over the family. No compactness of the family is used.*

**⟨1⟩1.** (i) holds.

**Proof.** If $x_m\le\epsilon_*$, UG1 gives a fair $e$ with $\|Q_e\tau_mQ_{e'}\|\le\rho_*$. UG2 bounds the left side of (5) by $\frac{(1+E)^2}{4N}+\frac\delta2$, a contradiction.

**⟨1⟩2. QED.** Levels converge along subsequences by VR4 ⟨1⟩2 ⟨2⟩2, which gives (ii). The constants in (i) do not depend on the member, which gives (iii).

**What is weaker, and what is not.** As a statement about a rule, the hypothesis of UG3 *implies* the neutral gap, and by UG4 the converse fails. What is weaker is the input. The direct test asks that the two halves of a ring of $m$ cells disagree about each fair bit within the time $m$, by a fixed amount. UG3 allows the disagreement to build up over $N$ blocks. It asks for an expectation of one neutral projection in one finite torus, above a threshold that falls like $1/N$. It mentions no eigenvalue, no second vacuum, no field and no infinite system. A fair bit that decorrelates over $N$ blocks and has plane probability $\pi$ would give about $\pi(1-\pi)$, which passes once $N$ is large.

**Against the results in the repository.**

- *PR151.* UG3 gives $N_1=1$ in every limit, which is the third row of its table. It gives nothing on charged ground states.
- *PR157.* It supplies hypothesis 2 of Output E. Hypothesis 3 is untouched, and by UG0(ii) it does not follow.
- *PR159.* PR159.6 needs a comparison between sizes. UG3 needs none, but its hypothesis runs over all late sizes. The doubled member of PR159.2 is excluded, its members with charged ground states are not.
- *PR162.* Heat is assumed on the orbit. UG2 uses it only at the sizes $m,2m,\dots,n$.
- *NC3.* The two methods share the strips. UG2 uses no field, no pressure and no lower bound on a restricted pressure. NC1 is not used.

## 6. UG4. Neither test is necessary

**Output UG4.** *For every nontrivial $\mathcal C$ there are data (L) with kernel, (Heat) and $x_n\to\pi/6$, for which at all late sizes some fair projection $e$ has $\|Q_e\tau_mQ_{e'}\|=0$ and $\langle e_0e'_N\rangle=0$ for all $N$. For $a=e$ the pressure of NC1 is $\phi(t)=\max(0,t)$. So the block response of NC3 is $\mathcal R_m(F;\delta)=1$ for all $\delta>0$ and all late $m$.*

**⟨1⟩1.** Let $\Pi$ be the projection of VR2(ii) on $u_0u_0$, $u_A=u_0\otimes\mathbb C^2$, $u_B=u_0$, $u=u_A\oplus u_B$ and $F=e^{-f_G}(\Pi\otimes G)\oplus\Pi$ on $u_Au_A\oplus u_Bu_B$, and zero on mixed pairs. Here $f_G$ is the bulk constant of $T^G$. Then $F\ge0$, $S(F)=F$ and $T_{p,n}=T^A_{p,n}\oplus T^B_{p,n}$ up to a kernel.

**Proof.** $S$ keeps the type of the legs. Both layers together force one type on the whole ring.

**⟨1⟩2. QED.** $T^B_{1,n}$ is a projection of rank one. $T^A_{1,n}$ is $e^{-f_Gn}T^G_n$ tensored with such a projection. So the unit top is $e^{\kappa_n/n}$ with $\kappa_n\to\pi/6$, and it is simple. The next neutral level is that of $T^B$, namely $\kappa_n$, since the levels of $T^G$ start near $\pi/2$. Heat is bounded. Let $e$ project onto words of type $B$. It commutes with $T$ and is constant round the ring. $\operatorname{Tr}(\tau_mL_e)=e^{-\kappa_m}\to e^{-\pi/6}>\frac12$, and $\operatorname{Tr}(\tau_mL_{e'})\ge1$. The two components have bulk pressure $0$, and the field multiplies only the second by $e^t$ per block.

**Reading.** Both tests exclude every neutral component, also one that sits at a *positive* level. That is more than the gap, and it is useful, because PR151 leaves such components open. So the companion's Conjecture A concerns a mechanism that a gapped rule may also show, and its converse is false. A stated converse of NC3 that keeps the kernel would be false as well. For $F>0$ necessity is open.

## 7. Supplied, derived, failed, open

**Supplied.** The face, the exact turn, heat on the orbit, and in UG3 the lower bound (5). **Derived.** The bit, the decomposition into histories, the count of static patterns, the gap.

**Uniformity.** $N$ is fixed before the size. $B_N$ is explicit and of order $e^{O(N^2)}$. It depends on $\mathcal D$ through $\mathcal D^{2N}$, so $\epsilon_*$ is not uniform over all categories. $\epsilon_1$ is not computed.

**Tried and dropped.**

- *Iterating the bit over all scales with the same label.* A label at one place keeps a fixed density of local errors. Its cost does not improve with the size, and the union over scales is not controlled. A majority label is needed, see Conjecture M.
- *A sum over contours in the plane.* The terms have phases, so interiors cannot be resummed. The bound by moduli loses $e^{c\,\mathrm{area}}$ and is useful only for $N^2\ll\log(1/\rho)$. UG2 stays inside this range.
- *A gap at infinitely many sizes implies a gap at all late sizes.* I found no proof. A component can be nearly degenerate at the size $m$ and leave at larger sizes if its bulk pressure is lower by about $m^{-2}$. For one fixed rule I cannot exclude infinitely many such episodes.
- *Selection for almost every parameter.* For a family with convex pressure and bounded $\kappa$, comparison of $f_n$ with $f$ bounds the averaged second derivative on windows of width $1/n$. This excludes neutral components with different microscopic densities. It does not see a bit that is hidden from every microscopic field. Not written out.

**Weak points for a referee.** (1) UG1 rests on NC0, including its description of the cone. (2) The splitting of the faces cut by the strips in ⟨1⟩1 of UG2 when $F$ has a kernel. (3) The exponent count in UG2 ⟨1⟩2 ⟨2⟩4. (4) UG0(i): the counts of VR3(iii) for each character separately. (5) UG0 ⟨1⟩2 ⟨2⟩3, the parity of the sectors.

**Diagnostic.** For $G$ I checked $S(G)=G$ numerically and compared the formulas of UG0 ⟨1⟩2 with the transfer on $4$, $8$, $12$ and $16$ spins. The top eigenvalue agrees to about $10^{-14}$ and the second level to about $10^{-8}$. At $16$ spins $\kappa=0.5285$ and $x=1.5813$, against $\pi/6=0.5236$ and $\pi/2=1.5708$. This tests the formulas and is no part of a proof. No novelty is claimed.

**First remaining obstacle.** A lower bound (5) for a rule whose critical variables carry the charges of $\mathcal C$. Nothing here produces one. The marks $e$ live on $m/2$ cells, and their number grows with $m$.

## 8. Conjectures

**Conjecture M (a slow neutral bit never melts). First milestone.** *For all $\mathcal D,E$ and $\eta>0$ there are $\rho_*,c>0$ as follows. Let (L) and (Heat) hold with constant $E$, and let a projection $e$ on $m/2$ cells have $\|Q_e\tau_mQ_{e'}\|\le\rho_*$. Then for every later size $n$ of the orbit there is a projection $a_n\in\operatorname{End}(Y^{n/2})$ with*
$$
 \|Q_{a_n}\tau_n(1-Q_{a_n})\|\le e^{-c\,n/m},\qquad
 \operatorname{Tr}\big(\tau_nQ_{a_n}e'_0\big)+\operatorname{Tr}\big(\tau_n(1-Q_{a_n})e_0\big)\le\eta .
$$

*Consequence.* A neutral splitting that is small at one size separates the unit puncture for ever. Then either both parts have the bulk pressure $f$, or the level of one of them grows like $n^2$. A gap that fails would be a true coexistence or a passing metastable phase, and nothing else.

*Essential difficulty.* The contraction must hold with moduli only, since the histories have phases. *Way to attack.* Take $a_n$ to be "all but a small fraction of well separated places read $e$". A block that is neither mostly $e$ nor mostly $e'$ forces, on a torus of $N\times N$ blocks, either order $N$ changes in time or order $N$ time slices with a wall. The first costs $\rho^{cN}$ by UG2 ⟨1⟩2. The second costs $(E'/N)^{cN}$ by the count of translates and the monotonicity of $\operatorname{Tr}(\tau^{1/2}O\tau^{1/2})^M$ in a projection $O$ on one slice. If both estimates combine to a power larger than one, the step repeats at the next scale. *Way to falsify it.* Find histories with bounded heat at every size in which walls become cheap at a later scale. Periodic static patterns are the first place to look, since the count of translates does not penalise them.

**Conjecture X (the coupled target).** *For every nontrivial $\mathcal C$ there are data (L) with (Heat), an $N$ and $\delta>0$ satisfying (5) at all late sizes, and admissible terms in PR157 (9) with $1-\eta_n$ and $\mathsf m_n$ bounded below.* This would give the simple joint vacuum of PR151. By UG0(ii) the two halves cannot be replaced by the first alone. It gives no marked return, no fixed member and no part of PR0.
