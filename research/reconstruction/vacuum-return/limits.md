# Which finite inequality gives every scaling limit a simple joint vacuum?

*22 December 2026. PR151, limits part (VR4–VR6), by Claude Opus 5.6. [Guide and status](README.md) · [Closed traces](closed.md) · [Doubling](doubling.md)*

**Question.** Follow one positive rule with exact turn through repeated doubling. Which uniform statement about its closed traces makes every limit have a simple joint ground in the unit puncture? What do such limits then contain, if the sequence itself does not converge?

**Answer.** Bounded $\varepsilon_n$ makes the set $\Omega$ of limits nonempty, compact and invariant under doubling. Then all members have a simple joint ground at all scales **if and only if** $\limsup_nQ_n(Kn)<2$ at one aspect $K=2^J$, $J\ge1$. In that case every member has every charge, infinite-dimensional sectors and two-sided $1/b$ heat growth. This includes members that are not fixed. The argument allows $\Omega$ to contain a scale cycle. Whether data (F) can have one is open. No rule satisfying the test is produced.

## 1. The set of limits

**Inputs.** Data (F) with the notation of [VR0](closed.md#1-families-of-transfers) and [VR3](doubling.md#1-the-inequality), restricted to one orbit $\mathcal N=\{\nu2^k:k\ge0\}$. Assume

- **(Heat)** $E=\sup_{n\in2\mathcal N}\varepsilon_n<\infty$. Put $g=\log(1+E)$.

For $k\ge0$ and $a\in\mathbb Z$ with $k+a\ge0$ put $n=\nu2^{k+a}$ and
$$
 x_k^{(a)}=\big(\gamma_n;\ \lambda_n^{-bn}Z_p(n,bn)\big)_{p,\;b\in2^{\mathbb Z},\;bn\in\mathcal N},
$$
with entry $0$ where $n\notin\mathcal N$ or $bn\notin\mathcal N$. Let $S$ be the shift $(Sx)^{(a)}=x^{(a+1)}$, so that $x_{k+1}=Sx_k$. Let $\Omega$ be the set of limit points of $(x_k)$ in the product topology. So $S$ compares the closed spectral data at sizes $n$ and $2n$ in the same coordinates, the aspect $b$ and the label $p$. It does not identify retained local variables or integrate marked words. A Wilsonian return in the sense of the [programme](../../../PLAN.md#fixed-point-first) needs these as well.

**Output VR4.** *(i) $0\le\gamma_n\le g$, and for $j\ge1$ and $2^{-j}n\in\mathcal N$*
$$
 Q_n(2^{-j}n)\le\mathcal D\,(1+E)^{1+2^{j+1}/3}.                                                                               \tag{1}
$$
*(ii) $\Omega$ is nonempty and compact and $S\Omega=\Omega$. Each $\omega\in\Omega$ consists of numbers $\gamma^{(a)}\in[0,g]$ and self-adjoint $D_p^{(a)}\ge0$ with $\operatorname{Tr}e^{-bD^{(a)}_p}<\infty$ for all $b>0$, whose least joint eigenvalue is $0$ and occurs in $D^{(a)}_1$. With $W^{(a)}_p(b)=\operatorname{Tr}e^{-bD_p^{(a)}}$ and $j\ge0$*
$$
 W^{(a+j)}(2^{-j})=e^{G_j^{(a)}}\,C\,W^{(a)}(2^j),\qquad G^{(a)}_j=\sum_{i=1}^j2^{\,j+1-2i}\gamma^{(a+i-1)} .                 \tag{2}
$$
*(iii) If $S\omega=\omega$ then $D^{(a)}=D$ does not depend on $a$, and it is a record (E) on $2^{\mathbb Z}$ with $\kappa=\frac23\gamma$ and $q(1)\le1+E$. So $\kappa=0$ and $D=0$, or $\kappa\ge c(\mathcal C,1+E)$ as in [VR2(i)](closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do).*

*(iv) Put $\alpha^{(a)}(K)=\log\big(\mathcal DW_1^{(a)}(K)/\sum_pd_pW_p^{(a)}(K)\big)$, $K=2^j$. If $\liminf_k|\alpha_{\nu2^k}(K)|\ge\alpha_0$ at one $K$, then $|\alpha^{(a)}(K)|\ge\alpha_0$ for every $\omega\in\Omega$ and every $a$. If $\alpha_0>0$, no $\omega\in\Omega$ has for any $a$ the form $W^{(a)}_p(K)=\sum_rX_rv^{(r)}_p$ with a finite sum, $X_r\ge0$ and $v^{(r)}=Cv^{(r)}\ge0$.*

**⟨1⟩1.** (i) holds.

**Proof.** By VR3(2), $\gamma_n\le\log(1+\varepsilon_{2n})$. With $m=2^{-j}n$, VR0(3) and VR3.1(7) give $Q_n(m)=\mathcal Dq_m(2^jm)e^{G_j(m)}$, where $q_m(2^jm)\le q_m(2m)\le1+E$ and $G_j(m)\le\frac{2^{j+1}}3g$.

**⟨1⟩2.** (ii) holds.

> **⟨2⟩1.** $\Omega$ is nonempty and compact and $S\Omega=\Omega$.
>
> **Proof.** By (i) and $Q_n(bn)\le Q_n(n)$ for $b\ge1$, all $x_k$ lie in one product of countably many compact intervals. This product, taken invariant in $a$, is compact and metrisable, and $S$ is a homeomorphism of it. The limit points of a forward orbit of a homeomorphism of a compact metric space have the stated properties.
>
> **⟨2⟩2.** Let $x_{k_i}\to\omega$. After passing to a subsequence, for every $a$ and $p$ the ordered list of levels $-n\log(\mu/\lambda_n)$ of $T_{p,n}$, $n=\nu2^{k_i+a}$, converges entrywise in $[0,\infty]$, the finite limits form a locally finite list $D_p^{(a)}$, and the traces at every real $b>0$ converge to $W_p^{(a)}(b)$.
>
> **Proof.** At most $e^{bX}Q_n(bn)$ levels lie in $[0,X]$, and the levels above $X$ contribute at most $e^{-bX/2}Q_n(bn/2)$ at $b$. By monotonicity and (1) these are bounded uniformly in large $i$ for each $b$. Extract by a diagonal argument. The level $0$ occurs in $T_{1,n}$ for every $n$ by VR0(ii).
>
> **⟨2⟩3.** (2) holds.
>
> **Proof.** Let $m=\nu2^{k_i+a}$ and $n=2^jm$. (Turn) at $(n,m)$, divided by $\lambda_n^m$, has on the right $C$ applied to the normalised traces at $(m,n)$ and the factor $\lambda_m^n\lambda_n^{-m}=e^{G_j(m)}$ of VR3.1(7). Pass to the limit.
>
> **⟨2⟩QED.** The values of $W_p^{(a)}$ at $b=2^j$, $j\to\infty$, determine its levels and multiplicities successively. So $D^{(a)}_p$ depends only on $\omega$.

**⟨1⟩3.** (iii) holds.

**Proof.** For constant $\gamma^{(a)}=\gamma$ the sum in (2) is $\frac23\gamma(2^j-2^{-j})$. So $Z_p(b)=e^{\kappa b}\operatorname{Tr}e^{-bD_p}$ satisfies the turn for $b=2^{-j}$, $j\ge0$. The turn for $b=2^j$ follows because $C^2Z(n,m)=Z(n,m)$ in (F), which passes to $W$. Finally $q_n(n)=Q_n(n)/\mathcal D\le Q_n(n/2)/\mathcal D\le1+E$. Apply VR1(ii) and VR2(i).

**⟨1⟩4.** (iv) holds.

**Proof.** By VR0(3), $\alpha_n(K)=\log(\mathcal Dq_n(Kn)/Q_n(Kn))$, a continuous function of $x_k^{(a)}$ since $1\le q_n\le Q_n$. For the last claim, the first row of $v=Cv$ reads $\sum_pd_pv_p=\mathcal Dv_1$. So $\sum_pd_pW_p^{(a)}(K)=\mathcal DW_1^{(a)}(K)$ and $\alpha^{(a)}(K)=0$.

**⟨1⟩QED.** Steps 1–4.

**Cycles.** $S\Omega=\Omega$ gives no fixed point. As far as this argument goes, $\Omega$ could be a periodic orbit of $S$ or a larger set without a fixed point. An $S$-invariant probability measure on $\Omega$ exists, but its barycentre averages records and need not have integer multiplicities. If $x_k$ converges, $\Omega$ is one fixed record. Convergence is not proved. We have neither an example of a cycle in data (F) nor an argument against one.

## 2. The joint test

**Output VR5.** *Keep the inputs of VR4, including (Heat). The following are equivalent.*

- *(a) For some $K=2^J$, $J\ge1$, $\limsup_{n\in\mathcal N}Q_n(Kn)<2$.*
- *(b) For some $K=2^J$, $J\ge1$,*
$$
 \liminf_{n\in\mathcal N}\frac{\mathcal D\,Z_1(2Kn,n)}{\big(\mathcal D\,Z_1(Kn,n)\big)^2}>\frac12 .                                \tag{3}
$$
- *(c) There are $\Delta>0$ and $n_*$ such that for $n\ge n_*$ the top eigenvalue of $T_n$ is simple, lies in $T_{1,n}$, and every other eigenvalue $\mu$ of $T_n$ satisfies $n\log(\lambda_n/\mu)\ge\Delta$.*
- *(d) $\ker\bigoplus_pD_p^{(a)}$ is one-dimensional for every $\omega\in\Omega$ and every $a$.*

*Suppose they hold with $\limsup Q_n(Kn)<2-\delta$ in (a), $0<\delta<1$. Put $c_0=\log\frac{\mathcal D}{2-\delta}>0$ and*
$$
 u_j=\mathcal D(1+E)\,e^{-(2^j-\frac12)\Delta},\qquad\kappa^{(a)}=\sum_{i\ge0}\frac{\gamma^{(a+i)}}{2\cdot4^i}.
$$
*Then for every $\omega\in\Omega$, $a\in\mathbb Z$ and $p$:*

*(e) $c_0/K\le\kappa^{(a)}\le\frac23g$.*

*(f) For all $j$ with $u_j<1$ there is $\vartheta$ with $|\vartheta|\le u_j$ and*
$$
 \log\operatorname{Tr}e^{-2^{-j}D_p^{(a)}}=2^j\kappa^{(a-j)}-2^{-j}\kappa^{(a)}+\log\frac{d_p}{\mathcal D}+\log(1+\vartheta).      \tag{4}
$$
*In particular every $D^{(a)}_p$ acts on an infinite-dimensional space and $\log\operatorname{Tr}e^{-bD_p^{(a)}}$ lies between positive multiples of $1/b$ for small $b$, with constants independent of $\omega,a,p$.*

*(g) For a member with $S\omega=\omega$, $\kappa^{(a)}=\kappa$ and (4) is the heat law of [RT3](../transfer-readout/return.md#3-what-the-closed-traces-already-decide) restricted to dyadic aspects $b=2^{-j}$. For a member with $S^r\omega=\omega$, $\kappa^{(a)}$ is $r$-periodic in $a$.*

**⟨1⟩1.** (a) implies (c).

**Proof.** Let $Q_n(Kn)\le2-\delta$ for $n\ge n_*$. By VR0(ii) one eigenvalue $\lambda_n$ of $T_{1,n}$ contributes $1$ to $Q_n(Kn)$. For each further eigenvalue $\mu$, in puncture $p$, all contributions being nonnegative,
$$
 0\le\Big(\frac\mu{\lambda_n}\Big)^{Kn}\le d_p\Big(\frac\mu{\lambda_n}\Big)^{Kn}\le Q_n(Kn)-1\le1-\delta .
$$
So $\mu<\lambda_n$ and $n\log(\lambda_n/\mu)\ge\Delta:=K^{-1}\log\frac1{1-\delta}$, with the value $\infty$ for $\mu=0$.

**⟨1⟩2.** Under (c), $Q_n(2^jn)\le1+u_j$ for $j\ge0$ and $n\ge n_*$ in $2\mathcal N$. So (c) implies (a) and (b).

**Proof.** The excited eigenvalues contribute at most $e^{-(2^j-\frac12)\Delta}Q_n(n/2)$, and $Q_n(n/2)\le\mathcal D(1+E)$. As $u_j\to0$ this gives (a). By VR0(3) the ratio in (3) is $J(n,2Kn)/J(n,Kn)^2=Q_n(2Kn)/Q_n(Kn)^2\ge(1+u_J)^{-2}$, which exceeds $\frac12$ uniformly for large $J$.

**⟨1⟩3.** (b) implies (a).

**Proof.** $Q_n(2Kn)\le Q_n(Kn)$, so the ratio in (3) is at most $1/Q_n(Kn)$.

**⟨1⟩4.** (c) and (d) are equivalent.

> **⟨2⟩1.** (c) implies (d).
>
> **Proof.** Levels converge by VR4 ⟨2⟩2. One level is $0$ and the others are at least $\Delta$.
>
> **⟨2⟩2.** (d) implies (a).
>
> **Proof.** On the compact set $\Omega$ the functions $\omega\mapsto Q^{(0)}(2^j)=\sum_pd_pW^{(0)}_p(2^j)$ are continuous and decrease in $j$. By (d) their limit is the continuous function $1$. By Dini's theorem the convergence is uniform, so $\sup_\Omega Q^{(0)}(2^J)<\frac32$ for some $J\ge1$. Every limit point of $Q_{\nu2^k}(2^J\nu2^k)$ is a value of $Q^{(0)}(2^J)$ on $\Omega$, so $\limsup_nQ_n(2^Jn)\le\frac32$.
>
> **⟨2⟩QED.** (a) implies (c) by ⟨1⟩1.

**⟨1⟩5.** $G_j^{(a)}=2^j\kappa^{(a)}-2^{-j}\kappa^{(a+j)}$, and (e) holds.

**Proof.** The first claim is a rearrangement of the geometric weights. The upper bound uses $\gamma^{(a)}\le g$. For the lower bound take the limit of $Q_n(Kn)=\mathcal D\,q_{Kn}(n)e^{-G_J(n)}\ge\mathcal De^{-G_J(n)}$, which is VR0(3) with VR3.1(7). So $G_J^{(a)}\ge c_0$, and $K\kappa^{(a)}\ge G_J^{(a)}$.

**⟨1⟩6.** (f) holds.

**Proof.** Use (2) at $a-j$ in place of $a$. By (1) of the closed part
$$
 \Big|\sum_qC_{pq}W^{(a-j)}_q(2^j)-\frac{d_p}{\mathcal D}\Big|\le\frac{d_p}{\mathcal D}\Big(\sum_qd_qW^{(a-j)}_q(2^j)-1\Big)\le\frac{d_p}{\mathcal D}u_j,
$$
since $W_1\ge1$ and by the limit of ⟨1⟩2. Insert $G^{(a-j)}_j$ from ⟨1⟩5. By (e) the right side of (4) tends to infinity at least like $2^jc_0/K$ and at most like $\frac23g2^j$. Between dyadic $b$ use that the trace is monotone in $b$.

**⟨1⟩QED.** Steps 1–6 give (a)–(f). For $S\omega=\omega$, $\kappa^{(a)}=\gamma/2\cdot\frac43=\frac23\gamma$ as in VR4(iii). The last claim is immediate. RT3 assumes the turn at all aspects. Here only dyadic aspects are turned, and monotonicity between them gives two-sided bounds of order $1/b$ without the prefactor.

**Output VR5.1.** *Assume (a) of VR5 for the orbit $\mathcal N$, but not (Heat). Put $f=\lim_{n\in\mathcal N}\Lambda_n/n\in[-\infty,\infty)$. Then (Heat) holds if and only if $f>-\infty$ and $\sup_{n\in\mathcal N}n(\Lambda_n-fn)<\infty$.*

**⟨1⟩1.** The limit exists and $\kappa_n:=n(\Lambda_n-fn)\ge0$. If $f>-\infty$ then $\kappa_n=\sum_{i\ge0}\gamma_{2^in}/(2\cdot4^i)$.

**Proof.** $\Lambda_{2n}\le2\Lambda_n$ makes $\Lambda_n/n$ nonincreasing. Sum $\frac{\Lambda_n}n-\frac{\Lambda_{2n}}{2n}=\frac{\gamma_n}{2n^2}$.

**⟨1⟩2.** (Heat) implies the bound.

**Proof.** $\gamma_n\le g$ makes the series $\sum\gamma_{2^in}/(2\cdot4^in^2)$ converge, so $f>-\infty$ and $\kappa_n\le\frac23g$.

**⟨1⟩3.** The bound implies (Heat).

**Proof.** Let $K$ be as in (a). For large $m\in\mathcal N$ put $l=m/K^2$ and $T=m/K=Kl$. By VR0(3) and $\sum_ix_i^m\le(\sum_ix_i^l)^{m/l}$ for $x_i\ge0$,
$$
 \frac{J(m,T)}{\mathcal D}=Z_1(T,m)\le Z_1(T,l)^{K^2}=\Big(\frac{J(l,Kl)}{\mathcal D}\Big)^{K^2}\le\Big(\frac2{\mathcal D}\Big)^{K^2}\lambda_l^{K^3l}\le\lambda_l^{K^3l}.
$$
Divide by $\lambda_m^T$. The terms in $f$ cancel, because $K^3l^2=m^2/K$. So $Q_m(m/K)\le\mathcal De^{K^3\kappa_l}$. As $K\ge2$, $1+\varepsilon_m=Q_m(m/2)/\mathcal D\le Q_m(m/K)/\mathcal D$ is bounded for large $m$. The finitely many remaining values are finite.

**⟨1⟩QED.** Steps 1–3.

**Relation to earlier results.** Condition (3) is the second strict ratio of [PR10 T-C](../pressure.md). PR10 proves gap, heat and charges from two such ratios for Hamiltonian bonds satisfying its condition (R), with a local bound that supplies the Casimir estimate of VR5.1. The compact invariant limit set is the closed-trace case of [RT4(ii)](../transfer-readout/return.md#4-a-return-that-holds-only-asymptotically). The power comparison in VR5.1 ⟨1⟩3 is that of T-C ⟨1⟩2. New here are the exactly turned transfer with no generator, for which one ratio replaces two, the equivalence with (d) on the whole limit set, the law (4) with a scale-dependent $\kappa^{(a)}$ for members that are not fixed, and the converse in VR5.1. PR10 T-B gives no Casimir bound for a general positive gate.

**What (a) leaves open.** The joint test does not exclude a further component that starts at positive level. If $D$ is a record (E) with $N=e_1$ and $\kappa>0$, then $Z(b)+v^0$ satisfies the same turn. It is a record (E) with the same $\kappa$, the same simple joint ground, and $v^0_p$ extra levels at $\kappa$ in puncture $p$. The extra levels are visible in the traces. Whether they can be prepared from the vacuum is not decided by closed traces and needs marks. [PR15](../coexistence.md) is the precedent, with a microscopic rule. Here the statement is conditional on the given record, and no local rule with this property is constructed for general $\mathcal C$.

## 3. What relabelling symmetries can add

**Output VR6.** *Let $\Gamma$ be a group of permutations of the labels $p$ that fix $1$ and commute with $C$, and let a family (F) satisfy $Z_{\gamma p}=Z_p$ for $\gamma\in\Gamma$. Put*
$$
 \mathfrak N_\Gamma=\{N\in\mathbb Z_{\ge0}^{\{p\}}:\ N_1=1,\ (CN)_p\ge0\text{ for all }p,\ N_{\gamma p}=N_p\},\qquad
 \mathfrak V_\Gamma=\{N\in\mathfrak N_\Gamma:CN=N\}.
$$
*Both sets are finite.*

*(i) If $\mathfrak V_\Gamma=\varnothing$ then $\varepsilon_n>\varepsilon_0(\mathcal C)$ for every $n\in2\mathcal N$.*

*(ii) Let $\mathfrak N_\Gamma=\{e_1\}$, and let $\mathcal N=\{\nu2^k\}$ be one orbit with (Heat), as in VR4. If $\limsup_nq_n(Kn)<2$ for one $K=2^J$, $J\ge1$, then VR5 (a)–(f) hold.*

*(iii) For the trivial group $\mathfrak N_\Gamma\ne\{e_1\}$ and $\mathfrak V_\Gamma\ne\varnothing$, for every $\mathcal C$. For every $\mathcal C$ and every finite $\Gamma$ there is a $\Gamma$-invariant exact return with $\kappa=0$ and $N_1=|\Gamma|$.*

**⟨1⟩1.** The sets are finite.

**Proof.** With $M=CN\ge0$ and $C^{-1}$ in place of $C$, whose entries obey the same bounds by the inputs of PR10 T-A, the argument of VR0 ⟨1⟩1 gives $N_p\le d_pN_1=d_p$.

**⟨1⟩2.** (i) holds.

**Proof.** If $\varepsilon_n\le\varepsilon_0$, VR3.1(i) gives $v=Cv$ with $v_1=1$ and nonnegative integer entries. The counts $v^{(k)}$ are $\Gamma$-invariant, because equal traces of the powers $m\in\mathcal N$ give $T_{p,n_k}$ and $T_{\gamma p,n_k}$ the same **positive** eigenvalues with the same multiplicities, successively from the top. The kernels may differ and are not counted. So $v\in\mathfrak V_\Gamma$.

**⟨1⟩3.** (ii) holds.

**Proof.** Let $\omega\in\Omega$, $a\in\mathbb Z$ and $N_p=\dim\ker D_p^{(a)}$. The hypothesis passes to $W_1^{(a)}(K)<2$, so $N_1=1$. In (2) divide by $e^{G_j^{(a)}}$ and let $j\to\infty$. The left side is nonnegative and $W^{(a)}(2^j)\to N$, so $CN\ge0$. Invariance holds as in ⟨1⟩2. Thus $N=e_1$, which is VR5(d).

**⟨1⟩4.** (iii) holds.

**Proof.** $v^0$ of VR2(ii) lies in $\mathfrak V_\Gamma$ for trivial $\Gamma$, and $v^0\ne e_1$ because $|v^0|=\mathcal D>1$. The second claim is VR2(iii).

**⟨1⟩QED.** Steps 1–4.

**Reading.** An invertible $\mathcal C$-bimodule category gives a braided autoequivalence of $Z(\mathcal C)$ (Etingof, Nikshych and Ostrik, [arXiv:0909.3140](https://arxiv.org/abs/0909.3140), Theorem 1.1), and its permutation of labels is an example of $\gamma$. A symmetry of this kind can exclude a single constant record at every scale, and it can turn a simple unit ground into a simple joint ground. It cannot exclude $N_1\ge2$ for any $\mathcal C$, at the level of these abstract records. Covariance of a proposed local rule is a separate hypothesis, and neither test in (i) or (ii) is verified here for any rule. The condition $\mathfrak N_\Gamma=\{e_1\}$ is a finite check on the matrix $C$. It fails whenever $\Gamma$ acts trivially, so it is no mechanism for all categories.
