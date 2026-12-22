# What must a scale map that crosses cuts preserve?

*22 December 2026. PR139, by Opus 5.6. Scope corrections and the monotone-size hypothesis in §6 follow the [GPT-6.2 Sol review](../../reviews/reconstruction/crossing-maps/crossing.md). [Final review](../../reviews/reconstruction/crossing-maps/final.md). [Persistent-cut study PR126](../rg/physical.md) · [Open-energy blocks PR125](../rg/spatial.md) · [Register](../../README.md)*

**Question.** [PR126 §§3–5](../rg/physical.md#3-lifting-through-an-arbitrary-sequence-of-changing-block-partitions) excludes summable comparisons by maps that respect one persistent cut. [PR126 §12](../rg/physical.md#12-handoff-for-a-wilsonian-map) asks for a map that crosses cuts and satisfies a one-step inequality on the whole space. Which inequality is really needed, what does it give, and what does locality add?

**Answer.** Compare inverses. Write $G=(1+D)^{-1}$. The useful one-step inequality is
$$
   G_n\le(1+\epsilon_n)\,(V_nG_mV_n^*+\delta_n1).                       \tag{1}
$$

- Summable errors in (1) force the compressed resolvents to converge in norm on the entire chain. On geometrically growing chains with $\delta_n=O(n^{-1-\theta})$, uniformly bounded products of $1+\epsilon_n$ and a base test, they give the joint gap and heat growth of PR1. Neither reflection nor an extraction is used (§§1–3).
- For unrestricted puncture-preserving isometries, existence in (1) is equivalent to ordered eigenvalue comparison in each puncture. With uniform heat bounds and a locality test on bounded energy bands, the whole chain has one physical word net and one time. Conversely every family with such full-sequence limits, on nondecreasing sizes, has such maps (§§1, 5, 6). So the obstruction in PR126 concerns products across a cut and does not exclude maps that are local on bounded bands.
- If $1+\epsilon_n$ is bounded and the range of the map lies under a projection on $\ell$ cells that misses a fixed fraction of the states in every simple, then $\delta_n\ge c/(n\ell)$. In §4 the discarded-space contribution has this order. The full error for the original predecessor attains it if (7) holds with $\delta'=O((nq)^{-1})$ (§7).
- The inequality (53) of PR126 has no energy cutoff. For every choice of the unitary it imposes a thermodynamic condition at extensive energies which PR1 does not list. The ordered test for existence in (1) is automatic at fine scaled energies of order $n^2$ once $\delta_n\gg n^{-2}$ (§8).

No interaction satisfying (1) for a new category is constructed here.

## 1. The inequality and its spectral content

**Inputs.** Let $K',K$ be finite-dimensional Hilbert spaces, $D',D$ self-adjoint on them with $1+D',1+D>0$, and $G'=(1+D')^{-1}$, $G=(1+D)^{-1}$. Let $V:K'\to K$ be an isometry, $P=VV^*$, and $\epsilon,\delta\ge0$. For $\kappa>-1$ write $D'^{\wedge\kappa}=\min(D',\kappa)$ by spectral calculus. List eigenvalues $g_1\ge g_2\ge\cdots$ with multiplicity and put $g_k=0$ beyond the dimension.

**Output PR139.1.**

1. If $V(1+D'^{\wedge\kappa})V^*+(1+\kappa)(1-P)\le(1+\epsilon)(1+D)$, then $G\le(1+\epsilon)(VG'V^*+\delta)$ with $\delta=(1+\kappa)^{-1}$. In particular PR126 (10) at $p=1$ with constant $c$ gives this with $\delta=1/c$.
2. If $G\le(1+\epsilon)(VG'V^*+\delta)$ and $\delta>0$, then the inequality in item 1 holds with $1+\kappa=1/\delta$ and right side $2(1+\epsilon)(1+D)$.
3. Suppose $\dim K'\le\dim K$. An isometry $V$ with $G\le(1+\epsilon)(VG'V^*+\delta)$ exists if and only if $g_k(G)\le(1+\epsilon)(g_k(G')+\delta)$ for $1\le k\le\dim K$.
4. With $\epsilon=0$, the inequality holds exactly when $\delta\ge\|(G-VG'V^*)_+\|$.

On a direct sum of punctures with $V$ preserving each summand, apply item 3 separately in each.

**⟨1⟩1.** Item 1 holds.

**Proof.** Put $a=1+\kappa$ and $M=\min(1+D',a)$. The left side of the hypothesis is $VMV^*+a(1-P)$, whose inverse is $VM^{-1}V^*+a^{-1}(1-P)$. Inversion reverses order on positive invertible operators, so $G\le(1+\epsilon)(VM^{-1}V^*+a^{-1}(1-P))$. Use $M^{-1}=\max(G',a^{-1})\le G'+a^{-1}$. For PR126 (10), replace $1+D'$ on the left by its minimum with $c$.

**⟨1⟩2.** Item 2 holds.

**Proof.** Invert (1) to get $(1+\epsilon)(1+D)\ge V(G'+\delta)^{-1}V^*+\delta^{-1}(1-P)$. For $g>0$ we have $(g+\delta)^{-1}\ge\frac12\min(g^{-1},\delta^{-1})$. Use spectral calculus and $\delta^{-1}\ge\frac12\delta^{-1}$.

**⟨1⟩3.** Item 3 holds.

**Proof.** The operator $VG'V^*+\delta$ has eigenvalues $g_k(G')+\delta$ for all $k\le\dim K$, with the convention $g_k(G')=0$ for $k>\dim K'$. Eigenvalue monotonicity gives necessity. For sufficiency let $V$ send the $k$th eigenvector of $G'$ to the $k$th eigenvector of $G$. Both sides are then diagonal in one basis.

**⟨1⟩QED.** Item 4 is the statement that a self-adjoint $X$ satisfies $X\le\delta$ with $\delta\ge0$ exactly when $\|X_+\|\le\delta$. The other items are steps 1–3.

**Reading.** Item 3 is the complete content of (1) for unrestricted maps. The same argument for PR126 (53) shows that a unitary $U$ satisfying it exists exactly when $1+\lambda_k(D_m)\le(1+d)(1+\lambda_k(V^*D_nV))$ for every ordered eigenvalue in every puncture. Existence of $U$ alone is therefore a statement about spectra. Section 5 tests band locality of the composed synthesis maps.

## 2. Convergence of the entire chain

**Inputs.** Take finite-dimensional spaces $K_j$, $j\ge0$, self-adjoint $D_j$ with $1+D_j>0$, $G_j=(1+D_j)^{-1}$, isometries $V_j:K_{j-1}\to K_j$ and
$$
 G_j\le(1+\epsilon_j)(V_jG_{j-1}V_j^*+\delta_j),\qquad
 \epsilon_j,\delta_j\ge0,\quad \sum_j\epsilon_j<\infty,\quad\sum_j\delta_j<\infty .      \tag{2}
$$
Put $R_i=\prod_{j>i}(1+\epsilon_j)$, $S_i=\sum_{j>i}\delta_j$ and $V_{J:i}=V_J\cdots V_{i+1}$, with $V_{i:i}=1$. Let $\mathcal H$ be the Hilbert completion of the union of the $K_j$ under these isometries, $\iota_j:K_j\to\mathcal H$ the inclusions, so $\iota_JV_{J:i}=\iota_i$. Put $Q_i=\iota_i\iota_i^*$ and $A_j=\iota_jG_j\iota_j^*$.

**Output PR139.2.** For all $J\ge i$:

1. $A_J\le R_i(A_i+S_i)$, and $g_k(G_J)\le R_i(g_k(G_i)+S_i)$ for every $k$.
2. $\|(1-V_{J:i}V_{J:i}^*)1_{(-\infty,E]}(D_J)\|^2\le(1+E)R_iS_i$ for every $E>-1$. More generally a unit vector $\psi\in K_J$ satisfies $\|(1-V_{J:i}V_{J:i}^*)\psi\|^2\le R_iS_i\langle\psi,(1+D_J)\psi\rangle$.
3. $A_j$ converges in operator norm to a compact $A\ge0$ on $\mathcal H$. Every $g_k(G_j)$ converges.

Conversely, if for some chain of isometries the $A_j$ are norm Cauchy, then a subchain with its composed isometries satisfies (2) with all $\epsilon_j=0$.

**⟨1⟩1.** Item 1 holds.

**Proof.** By induction on $J$, $G_J\le\prod_{j=i+1}^J(1+\epsilon_j)\,(V_{J:i}G_iV_{J:i}^*+\sum_{j=i+1}^J\delta_j)$. The case $J=i$ is equality. In the step insert the bound at $J-1$ into (2), use $V_JV_J^*\le1$ and that the products are at least one. Conjugate by $\iota_J$, use $\iota_JV_{J:i}=\iota_i$ and $Q_J\le1$. The eigenvalue bound follows from the bound before conjugation as in PR139.1 step ⟨1⟩3.

**⟨1⟩2.** Item 2 holds.

**Proof.** Write $T=1-V_{J:i}V_{J:i}^*$. The bound in step 1 gives $TG_JT\le R_iS_iT$, so $\|G_J^{1/2}T\|^2\le R_iS_i$. For a unit vector $\psi$,
$$
 \|T\psi\|^2=\langle G_J^{1/2}T\psi,(1+D_J)^{1/2}\psi\rangle
     \le(R_iS_i)^{1/2}\|T\psi\|\langle\psi,(1+D_J)\psi\rangle^{1/2}.
$$
Divide by $\|T\psi\|$ if it is nonzero. On the spectral subspace the last expectation is at most $1+E$.

**⟨1⟩3.** The $A_j$ converge weakly to some bounded $A\ge0$.

**Proof.** Step 1 gives $\langle\xi,A_J\xi\rangle\le R_i(\langle\xi,A_i\xi\rangle+S_i\|\xi\|^2)$. Take the upper limit in $J$, then the lower limit in $i$, where $R_i\to1$ and $S_i\to0$. The quadratic forms converge. They are bounded by $R_0(\|G_0\|+S_0)$. Polarise.

**⟨1⟩4.** The convergence is in norm and $A$ is compact.

**Proof.** Let $c=R_0(\|G_0\|+S_0)$. By step 1, $\|(1-Q_i)A_J(1-Q_i)\|\le R_iS_i$ for $J\ge i$. For a positive operator $B$ with $\|B\|\le c$ we have $\|(1-Q_i)B\|\le\|(1-Q_i)B(1-Q_i)\|^{1/2}c^{1/2}$. Hence $\|A_J-Q_iA_JQ_i\|\le2(cR_iS_i)^{1/2}$, and the same holds for $A$ by weak limits. For fixed $i$, $Q_i$ has finite rank, so $Q_iA_JQ_i\to Q_iAQ_i$ in norm by step 3. Let $J\to\infty$ and then $i\to\infty$. A norm limit of finite-rank operators is compact.

**⟨1⟩5.** The converse holds.

**Proof.** Choose $j_0<j_1<\cdots$ with $\sum_k\|A_{j_k}-A_{j_{k-1}}\|<\infty$. Then $A_{j_k}\le A_{j_{k-1}}+\delta_k$ with $\delta_k$ this norm. Compress by $\iota_{j_k}$ and use $\iota_{j_k}^*\iota_{j_{k-1}}=V_{j_k:j_{k-1}}$.

**⟨1⟩QED.** Eigenvalue convergence follows from step 4, since $|g_k(B)-g_k(B')|\le\|B-B'\|$. The rest is steps 1–5.

**Reading.** Up to thinning, (2) is norm convergence of the inverses. A vector $\xi$ is in the kernel of $A$ exactly when $\|1_{(-\infty,E]}(D_i)\iota_i^*\xi\|\to0$ for every fixed $E>-1$. This follows from $(1+E)^{-1}1_{(-\infty,E]}(D_i)\le G_i\le c\,1_{(-\infty,E]}(D_i)+(1+E)^{-1}$ with $c=\sup_i\|G_i\|$. Divergence of the mean energy alone does not put $\xi$ in the kernel. The estimate in item 2 is uniform in all later sizes and says that an early ancestor already captures every later bounded-energy vector.

## 3. Gap and heat for the category rings

**Inputs.** Use the word rings, punctures and one unit ground subtraction of [PR1 §1](../principle.md#1-the-underlying-data), with $D_n=n(S_n-e_n)$ on $K_n=\bigoplus_zK_{z,n}$. Take a schedule $\mathcal N$ with a finite base set $\mathcal B\subset\mathcal N$. Each $n\in\mathcal N\setminus\mathcal B$ has a predecessor $m(n)\in\mathcal N$ with $n/\rho_2\le m(n)\le n/\rho_1$ for fixed $1<\rho_1\le\rho_2$, and a puncture-preserving isometry $V_n:K_{m(n)}\to K_n$. Assume $1+D_n>0$ on $K_n$ and, for fixed $C,\theta>0$,
$$
 G_n\le(1+\epsilon_n)(V_nG_{m(n)}V_n^*+\delta_n),\qquad
 \prod(1+\epsilon)\le R,\quad\delta_n\le Cn^{-1-\theta}.                 \tag{3}
$$
The product runs over the predecessor chain of any $n$, and $R<\infty$ is uniform in $n$. For example $\epsilon_n\le Cn^{-\tau}$ with $\tau>0$ suffices. Let $S$ bound the sums of $\delta$ over all such chains. It is finite since sizes grow at least by the factor $\rho_1$. On every base ring suppose zero is a simple eigenvalue in the unit, all other joint eigenvalues are at least $g_0>0$, and
$$
                 r:=R\left(\frac1{1+g_0}+S\right)<1 .                    \tag{4}
$$

**Output PR139.3.** For every $n\in\mathcal N$, $D_n\ge(r^{-1}-1)(1-|\Omega_n\rangle\langle\Omega_n|)$ on $K_n$ with a simple unit ground $\Omega_n$, except that $r^{-1}-1$ is replaced by the at least as large $g_0$ on the base. There is $C'$ independent of $n$ with
$$
       \log\operatorname{Tr}_{K_n}e^{-sD_n}\le C's^{-1/\theta}\qquad(0<s\le1). \tag{5}
$$

**⟨1⟩1.** The gap assertion holds.

**Proof.** Apply PR139.2 item 1 to the chain from the base to $n$, separately in every puncture. On a nonunit puncture $g_1(G_n)\le R((1+g_0)^{-1}+S)=r$. On the unit $g_2(G_n)\le r$ by the simple base ground, and $g_1(G_n)=1$ by the definition of $e_n$. Since $r<1$ this makes zero simple. Finally $R\ge1$ gives $r^{-1}-1\le g_0$.

**⟨1⟩2.** Let $n_0<n_1<\cdots<n_J=n$ be the chain and $N_i=\dim K_{n_i}$. There is $c>0$ such that, for $N_i<k\le N_{i+1}$, the $k$th increasing joint eigenvalue satisfies $1+\lambda_k(D_n)\ge cn_{i+1}^{1+\theta}$.

**Proof.** The inequalities (3) hold on the direct sum of the punctures. Use PR139.2 item 1 with $g_k(G_{n_i})=0$. Thus $g_k(G_n)\le R\sum_{j>i}\delta_{n_j}$. The sum is at most $C''n_{i+1}^{-1-\theta}$ by geometric growth.

**⟨1⟩QED.** The base has at most a fixed number $N_*$ of eigenvalues, all nonnegative by step 1. Also $\dim K_n\le C_0e^{(a-1)n}$ for some fixed $a>1$, since $\dim\operatorname{Hom}(x,Y^n)\le d_Y^n$. For $0<s\le1$ step 2 gives
$$
 \operatorname{Tr}e^{-sD_n}\le N_*+eC_0\sum_{l\ge1}e^{-l}\exp(al-csl^{1+\theta}).
$$
The last exponent is at most $C_1s^{-1/\theta}$ by maximisation over $l>0$. Sum the geometric series and use $s\le1$.

**Scope.** This gives the joint gap and heat clauses of PR1 input 1 on the schedule. With preparation (I), the puncture upper bounds follow by [PR59 §3](../order-quantization.md). A trivial centre still requires a bounded second unit energy. Preparation (I), energy regularity (II) and the one-speed test (III) are not consequences of (3). The assumption $1+D_n>0$ restricts only the nonunit punctures and is needed to define (1).

## 4. Adding a crossing unitary to open-energy blocks

**Inputs.** Use a disjoint synthesis $W:K_m\to K_n$ and the hypotheses of [PR126 §5](../rg/physical.md#5-the-open-energy-proposal-cannot-return-with-summable-errors), with blocks between $q$ and $2q$ and $D_n,D_m\ge0$. Thus PR126 (16) supplies constants $C,c,\gamma>0$ with
$$
 P(1+D_n)P+\gamma nqQ\le(1+\eta)(1+D_n),\quad
 P=WW^*,\ Q=1-P,\ \eta=C/q^2+Cn^2e^{-cq}.                                \tag{6}
$$
Let $U$ be a puncture-preserving unitary on $K_m$, $V=WU$, and suppose for some $d,\delta'\ge0$
$$
 (1+V^*D_nV)^{-1}\le(1+d)\big((1+D_m)^{-1}+\delta'\big).                  \tag{7}
$$

**Output PR139.4.** Equation (1) holds with $1+\epsilon_n=(1+\eta)(1+d)$ and $\delta_n=\max(\delta',(\gamma nq)^{-1})$. If on the schedule of §3 one has $q_n=\lceil n^\theta\rceil$ with $0<\theta<1$, $d_n\le Cn^{-\tau}$ for a fixed $\tau>0$ and $\delta_n'\le Cn^{-1-\theta}$, then (3) holds. The base test (4) then gives PR139.3.

**⟨1⟩1.** $G_n\le(1+\eta)\big(V(1+V^*D_nV)^{-1}V^*+(\gamma nq)^{-1}Q\big)$.

**Proof.** We have $VV^*=P$, so $P(1+D_n)P=V(1+V^*D_nV)V^*$. Invert (6), whose left side is block diagonal for $P$ and $Q$.

**⟨1⟩QED.** Insert (7) and bound the two scalar contributions on $P$ and $Q$ by $\delta_n$, using $1\le1+d$ on the second. With $q_n=\lceil n^\theta\rceil$ we have $\eta\le Cn^{-2\theta}$ up to a larger constant and $(\gamma nq)^{-1}\le Cn^{-1-\theta}$. The products of $(1+\eta)(1+d_n)$ on chains growing geometrically are uniformly bounded.

**Reading.** PR126 (53) is (7) with $\delta'=0$. With $\delta'$ chosen of order $n^{-1-\theta}$ and $d$ bounded, the ordered test is automatic for compressed fine eigenvalues above a constant times $n^{1+\theta}$. By PR139.1 item 3 a unitary with (7) exists if and only if the corresponding ordered eigenvalues compare. The assertion that would advance PR0 is (7) with a **local** $U$.

### A sufficient local remainder test

**Inputs.** Let $D_l=l(S_l-e_l)$ for $l=m,n$, with $D_n,D_m\ge0$, let $D_m\Omega_m=0$ for the unit vector $\Omega_m$, and let $V:K_m\to K_n$ be an isometry with $V^*S_nV=(m/n)(S_m+X)+c1$, where $X=X^*$, $c\in\mathbb R$ and $\langle\Omega_m,X\Omega_m\rangle=0$. Suppose $mX\ge-\eta_m(1+D_m)$ with $0\le\eta_m<1$.

**Output PR139.4a.** $1+D_m\le(1-\eta_m)^{-1}(1+V^*D_nV)$. Thus (7) holds with $\delta'=0$ and $1+d=(1-\eta_m)^{-1}$.

**⟨1⟩1.** $V^*D_nV=D_m+mX+c'$ with $c'\ge0$.

**Proof.** Multiply the hypothesis by $n$ and collect scalars into $c'$. Test on $\Omega_m$. The left side is nonnegative, and $D_m$ and $X$ have zero expectation.

**⟨1⟩QED.** Drop $c'$ and use the form bound on $mX$. Then invert.

Bounding the local terms of $X$ in norm and using the triangle inequality requires their sum, multiplied by $m$, to be small. The form bound is one-sided and allows a remainder controlled by the energy itself. I do not know a crossing circuit with this property for a new category.

## 5. Locality gives one net on the whole chain

**Inputs.** Take one fixed finite-range Hermitian interaction and sizes $n_j\to\infty$ from PR1 §1. Suppose $D_j:=D_{n_j}\ge0$, zero is an eigenvalue in the unit, and $\sup_j\operatorname{Tr}e^{-sD_j}<\infty$ for every $s>0$. Let $V_j:K_{n_{j-1}}\to K_{n_j}$ be puncture-preserving isometries for which $A_j$ of §2 converges in norm. Equation (2) suffices. For an open $O\subset\mathbb R/\mathbb Z$ let $M_j(O)$ be the algebra generated by the words on intervals of cells contained in $O$, acting jointly on the punctures, as in [A48.3 step ⟨1⟩4](../../charged-heat.md). Write $M_j(O)_1$ for its unit ball and $P_j(E)=1_{[0,E]}(D_j)$. The conclusions about time and locality below use $n_j\to\infty$ only. Require the **band locality test**: for all open $O\Subset U$ and $E<\infty$,
$$
 \lim_{i\to\infty}\ \sup_{J\ge i}\ \sup_{a\in M_J(O)_1}\
 \operatorname{dist}\!\Big(P_i(E)V_{J:i}^*aV_{J:i}P_i(E),\
                P_i(E)M_i(U)_1P_i(E)\Big)=0 .                            \tag{8}
$$
The distance is in operator norm. For example (8) holds if $V_{J:i}^*M_J(O)V_{J:i}\subset M_i(O^{+c_i})$ for all $J\ge i$, where $O^{+c}$ is the open $c$-neighbourhood and $c_i\to0$. This in turn follows from one-step inclusions with collars $c^{(j)}$ having $\sum_jc^{(j)}<\infty$, taking $c_i=\sum_{j>i}c^{(j)}$.

Let $H$ be the closure of the range of the limit $A$ and $D=(A|_H)^{-1}-1$. Use $\iota_j$ and the inclusion $H\subset\mathcal H$ as the comparison, so $T_j:=\iota_j^*|_H:H\to K_{n_j}$.

**Output PR139.5.**

1. $D\ge0$ has compact resolvent, $H\ne0$, and $\iota_je^{-sD_j}\iota_j^*\to e^{-sD}\oplus0$ in trace norm on the entire chain for every $s>0$.
2. The conclusions of [L83.3](../../local-time-limit.md) other than its selection of a subsequence hold on the entire chain. In particular the two algebras in L83.3 (5) agree. Call them $\mathcal A(U)$. They form an isotone, local, inner continuous net with the propagation L83.3 (6).
3. Every subsequence of the chain gives the same algebras $\mathcal A(U)$ on the same $H$ with the same $D$.
4. Any label-preserving comparison of a subsequence with trace-norm heat limits at every positive time, such as the ordered extraction of A48.3, is unitarily equivalent to this one after passing to a further subsequence. The unitary preserves punctures, energy and the net. After tensoring with the fixed seam spaces it commutes with the tubes.

**⟨1⟩1.** Item 1 holds.

> **⟨2⟩1.** $\iota_jf(D_j)\iota_j^*\to f(D)\oplus0$ in norm for each continuous $f$ on $[0,\infty)$ tending to zero at infinity.
>
> **Proof.** Put $\tilde f(g)=f(g^{-1}-1)$ for $0<g\le1$ and $\tilde f(0)=0$. This is continuous on $[0,1]$. Here $0\le A_j\le1$ and $\iota_jf(D_j)\iota_j^*=\tilde f(A_j)$. Approximate $\tilde f$ uniformly by polynomials vanishing at zero and use norm convergence. The limit has $0\le A\le1$, so $D\ge0$. It is compact by PR139.2 step ⟨1⟩4, whose last sentence uses only norm convergence. Since $\|A_j\|=1$, $A\ne0$.
>
> **⟨2⟩2.** For $f(x)=e^{-sx}$ the traces converge to $\operatorname{Tr}e^{-sD}<\infty$.
>
> **Proof.** The ordered eigenvalues converge by ⟨2⟩1. The $k$th eigenvalue of $e^{-sD_j}$ is at most $(k^{-1}\sup_j\operatorname{Tr}e^{-sD_j/2})^2$, which is summable in $k$.
>
> **⟨2⟩QED.** Let $X_j\to X$ be positive, norm convergent with convergent traces. For a finite-rank projection $F$,
> $$
> \|X_j-FX_jF\|_1\le2(\operatorname{Tr}X_j)^{1/2}(\operatorname{Tr}(1-F)X_j)^{1/2},
> $$
> and $\operatorname{Tr}(1-F)X_j\to\operatorname{Tr}(1-F)X$. Choose $F$ to make the latter small. On the finite-rank corner norm convergence is trace-norm convergence.

**⟨1⟩2.** For $\xi\in1_{[0,E]}(D)H$ and $E'>E$ we have $\|(1-P_j(E'))T_j\xi\|\to0$. Also $\|(1-Q_i)\xi\|\to0$ for every $\xi\in H$.

**Proof.** Take a continuous $f$ equal to one on $[0,E]$, between zero and one, and zero beyond $E'$. By ⟨1⟩1 ⟨2⟩1, $\iota_jf(D_j)T_j\xi\to\xi$, while $\|T_j\xi\|\le\|\xi\|$. Since $f(D_j)\le P_j(E')$, $\|P_j(E')T_j\xi\|\ge\|f(D_j)T_j\xi\|\to\|\xi\|$, which gives the first claim. The second holds since $Q_i$ increases strongly to one.

**⟨1⟩3.** Let $a$ be a weak limit of $T_J^*a_JT_J$ along some subsequence $s$, with $a_J\in M_J(O)_1$, and let $O\Subset U$. There are $b_i\in M_i(U)_1$ for every $i$ on the entire chain with $T_i^*b_iT_i\to a$ weakly.

> **⟨2⟩1.** Choose $E_i\to\infty$ so slowly that the supremum in (8) with $E=E_i$ tends to zero. For each $i$ choose $J(i)\in s$, $J(i)\ge i$, with $T_{J(i)}^*a_{J(i)}T_{J(i)}$ within $1/i$ of $a$ in a fixed metric for the weak topology on the unit ball of $B(H)$.
>
> **Proof.** The first choice is possible because (8) holds at every fixed $E$. The second uses weak convergence along $s$ and separability of $H$.
>
> **⟨2⟩2.** By (8) choose $b_i\in M_i(U)_1$ whose compression to $P_i(E_i)$ differs from that of $V_{J(i):i}^*a_{J(i)}V_{J(i):i}$ by a norm tending to zero.
>
> **Proof.** The distance is an infimum. Choose a member within $1/i$ of it.
>
> **⟨2⟩QED.** Let $\xi,\zeta$ be bounded-energy vectors in $H$. Since $\iota_i^*\iota_J=V_{J:i}^*$, we have $Q_i\iota_J=\iota_iV_{J:i}^*$. Hence, with $J=J(i)$,
> $$
> \langle Q_i\xi,\iota_Ja_J\iota_J^*Q_i\zeta\rangle
>       =\langle T_i\xi,V_{J:i}^*a_JV_{J:i}T_i\zeta\rangle .
> $$
> The left side differs from $\langle\xi,T_J^*a_JT_J\zeta\rangle$ by at most $\|(1-Q_i)\xi\|\|\zeta\|+\|\xi\|\|(1-Q_i)\zeta\|$. By step ⟨1⟩2 the right side changes by $o(1)$ on inserting $P_i(E_i)$ on both vectors. Use ⟨2⟩2 and remove the projections. Thus $\langle T_i\xi,b_iT_i\zeta\rangle\to\langle\xi,a\zeta\rangle$. Such vectors are dense and all operators are contractions.

**⟨1⟩4.** Items 2 and 3 hold.

> **⟨2⟩1.** On the entire chain $\mathcal W(M(B))\subset\mathcal R(M(C))$ for basis sets $B\Subset C$, in the notation of L83.3 with comparisons $T_j$.
>
> **Proof.** Insert $B\Subset U\Subset C$. By step ⟨1⟩3 every subsequential weak limit from $B$ is a full-chain weak limit of contractions from $U$. Step ⟨1⟩1 supplies the comparison hypotheses of [L78.4](../../local-reconstruction.md), and the support argument of A48.3 step ⟨1⟩4 applies with mesh $1/n_j$. Each term has support on at most $k$ adjacent cells, norm at most $n_j\|h\|$, bounded overlap degree and total norm over the terms $O(n_j^2)$. These satisfy L83.2 as $n_j\to\infty$. Thus L83.1 applies and gives a representative with adjoints in $C$. Since $\mathcal R(M(C))$ is a von Neumann algebra by L78.3, it contains the generated algebra.
>
> **⟨2⟩2.** Item 2 holds.
>
> **Proof.** The previous step is L83.3 step ⟨1⟩3 without a further selection. Steps ⟨1⟩4 and QED of L83.3 use only that conclusion, the heat comparison and L83.2.
>
> **⟨2⟩QED.** For a subsequence $s$ we have $\mathcal R(M(C))\subset\mathcal R_s(M(C))$ and $\mathcal W_s(M(B))\subset\mathcal W(M(B))$, with $\mathcal R_s(M(B))\subset\mathcal W_s(M(B))$. Join over basis sets compactly inside a given open set. All these algebras agree with $\mathcal A$ there.

**⟨1⟩5.** Item 4 holds.

> **⟨2⟩1.** Let $j'_j:K_{n_j}\to\mathcal G'$ and $H'\subset\mathcal G'$ be the other comparison, with energy $D'$ and $T'_j=j_j'^*|_{H'}$. On a further subsequence $X_j=T_j'^*T_j:H\to H'$ converges strongly, with adjoints, to a unitary $X$ satisfying $Xe^{-sD}=e^{-sD'}X$.
>
> **Proof.** Pass to a weak limit $X$. The heat limits give $\|e^{-sD_j}T_j-T_je^{-sD}\|\to0$, by $\iota_j^*(\iota_je^{-sD_j}\iota_j^*-e^{-sD}\oplus0)|_H$, and likewise for $T'_j$. Thus $\|X_je^{-sD}-e^{-sD'}X_j\|\to0$, which gives intertwining. As $e^{-sD'}$ is compact, $e^{-sD'}X_j$ converges strongly, so $X_j$ converges strongly on the dense range of $e^{-sD}$ and then on $H$. For $\eta=e^{-sD}\xi$, $j'_jT_j\eta$ is within $o(1)$ of $j'_je^{-sD_j}T_j\xi$, which is within $o(1)$ of a vector in $H'$ by the primed heat limit. Hence $\|X_j\eta\|-\|T_j\eta\|\to0$. By step ⟨1⟩2 $\|T_j\eta\|\to\|\eta\|$. So $X$ is isometric. Exchange the two comparisons for $X_j^*$.
>
> **⟨2⟩2.** $X\mathcal A(U)X^*=\mathcal A'(U)$ for the net of the other comparison on this subsequence.
>
> **Proof.** The argument in ⟨2⟩1 gives $\|(T'_jX-T_j)\eta\|\to0$ for $\eta\in H$, since the component of $j'_jT_j\eta$ orthogonal to $H'$ vanishes in the limit. If $a_j$ implements $a$ with adjoints for $T_j$, it implements $XaX^*$ for $T'_j$. So $X\mathcal R(M(C))X^*\subset\mathcal R'(M(C))$, and exchanging the comparisons gives equality. Take the join.
>
> **⟨2⟩QED.** All maps preserve the puncture label. Tubes act as the identity on $K_{z,n}$ tensored with fixed matrices on the seam space by A48.3 step ⟨1⟩1, so amplification gives the last assertion.

**⟨1⟩QED.** Steps 1, 4 and 5 prove the items.

**What this adds to PR1.** Suppose one subsequence of the chain satisfies the four tests of PR1 §2. Items 3 and 4 then identify the full-chain word net, surviving punctures, vacuum line and time with those of that subsequence. So (I), (II) and (III) need be verified on one subsequence of the chain for these limiting word data. The scalar tests themselves are not claimed at the other sizes, and no marked stresses, charged families or translations are compared. The [review R3](../../reviews/reconstruction/crossing-maps/crossing.md#r3-scope-of-the-pr1-and-pr17-comparison) gives the same conclusion for the inclusion in the height net if (8) is also imposed on the unit balls of the generated height algebras of the closed path ring, using the maps $V_j^{\rm cl}=\bigoplus_z V_{j,z}\otimes1_{M_z^1}$ of R3. This is another sufficient test for the unmarked comparison. The condition (C) of [PR17](../comparison.md) gives more, namely convergence of simultaneous marked tables.

### Distance from a product at a cut

**Inputs.** On sizes $n_j\to\infty$ assume the three inputs of [PR126 §1](../rg/physical.md#1-two-intervals-that-meet-at-a-point), namely the joint gap, heat growth and preparation (I) at one $b$. Let $V_j$ be puncture-preserving isometries satisfying (2). Take an adjacent pair of segments at any cut as in PR126 P3. For $J>i$ let $e_{J,i}$ be the infimum, over all product pullbacks to disjoint ancestor algebras as in PR126 P3a, of the operator norm on the full tensor algebra of their difference from $a\mapsto V_{J:i}^*aV_{J:i}$.

**Output PR139.5a.** For every fixed $i$ with $R_iS_i<1$,
$$
                  \liminf_{J\to\infty}e_{J,i}\ \ge\ 2-2\sqrt{R_iS_i}.     \tag{8a}
$$
When the comparison classes are nonempty, their distances are at most two. The lower limit in (8a) tends to two as $i\to\infty$ for the tested pairs.

**⟨1⟩1.** $\|V_{J:i}^*\Omega_J\|^2\ge1-R_iS_i$.

**Proof.** Use PR139.2 item 2 at $E=0$ on the unit ground.

**⟨1⟩QED.** Suppose $e_{J,i}\le e<2$ on infinitely many $J$, allowing an arbitrarily small enlargement of $e$ to choose the comparison. PR126 P3a bounds the upper limit of $\|V_{J:i}^*\Omega_J\|^2$ there by $1-(1-e/2)^2$. Step 1 gives $(1-e/2)^2\le R_iS_i$.

At $p=1$, PR126 (10) with $\sum_j1/c_j<\infty$ and $\sum_j\epsilon_j<\infty$ implies (2) by PR139.1. Under these assumptions (8a) gives the qualitative obstruction to a persistent product pullback or to a uniformly approximate one with error bounded away from two. For placements that are chosen afresh use the translation covariance in PR126 P4 step ⟨1⟩1 for (2) as well. It does not conflict with (8), because (8) allows an operator supported across the cut to be sent to any operator supported near it.

## 6. Convergent families always have such maps

**Inputs.** Use the fixed interaction and sizes of §5 with $D_j\ge0$, and suppose the sizes are nondecreasing, $n_{j-1}\le n_j$. Suppose there are puncture-preserving isometries $j_j:K_{n_j}\to\mathcal G$ and a subspace $H\subset\mathcal G$, graded by the punctures, with a positive $D$ and trace-norm heat limits $j_je^{-sD_j}j_j^*\to e^{-sD}\oplus0$ for every $s>0$. Put $T_j=j_j^*|_H$. Suppose whenever $O\Subset U$ that every subsequential weak limit of $T_J^*a_JT_J$ with $a_J\in M_J(O)_1$ is the full-sequence weak limit of $T_i^*b_iT_i$ for some $b_i\in M_i(U)_1$. By L83.3 steps ⟨1⟩1–2, applied with ordered eigenvectors in each puncture and a diagonal choice of times, every sequence of rings with one fixed interaction, joint nonnegative energies and uniform heat bounds at all positive times has an increasing subsequence with these properties.

**Output PR139.6.** There are puncture-preserving isometries $V_j:K_{n_{j-1}}\to K_{n_j}$ for which the $A_j$ of §2 converge in norm and (8) holds. After thinning they satisfy (2) with $\epsilon_j=0$, and (8) persists.

**⟨1⟩1.** In each puncture list the distinct eigenvalues of $D$ increasingly and choose an adapted orthonormal eigenbasis $(e_k)$ of the physical space. There are orthonormal bases $(e_k^j)_{k\le\dim}$ of the finite puncture space with $\|j_je_k^j-e_k\|\to0$ for every fixed $k$, such that for each $L$ and all large $j$ the vectors belonging to each of the first $L$ eigenvalues span a spectral subspace of $D_j$ with energies converging to it, and all later vectors span the spectral subspace above these.

**Proof.** Choose disjoint small intervals around the first $L$ eigenvalues. Norm convergence of the heat gives convergence of the corresponding spectral projections by continuous functional calculus, and eventual equality of their ranks. The projections of $e_k$ into the finite spectral subspaces, made orthonormal inside each group, give the required vectors. Let $L$ grow slowly with $j$ and complete by any orthonormal basis of the remaining spectral subspace. If the physical space in this puncture is finite-dimensional, the remaining energies tend to infinity and the same construction applies.

**⟨1⟩2.** Put $V_je_k^{j-1}=e_k^j$. These are puncture-preserving isometries and $A_j$ converges in norm.

**Proof.** The dimensions $\dim\operatorname{Hom}(Fz,Y^n)$ do not decrease with $n$, since $1\subset Y$ gives an isometry $Y^n\to Y^{n+1}$. By the size hypothesis they do not decrease with $j$. Compositions send $e_k^i$ to $e_k^J$, so $\iota_je_k^j=f_k$ is independent of $j$. By step 1, for each $L$ the operator $A_j$ converges in norm on the span of the first $L$ groups and preserves its complement. There its norm is at most $(1+E_{L+1}/2)^{-1}$ for all large $j$, where $E_{L+1}$ is the next eigenvalue, or tends to zero if there is none. The $E_L$ tend to infinity if there are infinitely many, since the heat is trace class. Let $j\to\infty$, then $L\to\infty$. There are finitely many punctures.

**⟨1⟩3.** Equation (8) holds.

**Proof.** Suppose it fails. There are $O\Subset U$, $E$, $\eta>0$, $i_r\to\infty$, $J_r\ge i_r$ and $a_r\in M_{J_r}(O)_1$ whose distances in (8) are at least $\eta$. Pass to a subsequence with $J_r$ strictly increasing and $T_{J_r}^*a_rT_{J_r}\to a$ weakly. Take the full sequence $b_i\in M_i(U)_1$ from the inputs. By step 1 there is a finite index set $F$ with $P_i(E)$ below the projection onto the span of $\{e_k^i:k\in F\}$ for all large $i$. For $k,l\in F$, $\langle e_k^{i_r},V_{J_r:i_r}^*a_rV_{J_r:i_r}e_l^{i_r}\rangle=\langle e_k^{J_r},a_re_l^{J_r}\rangle\to\langle e_k,ae_l\rangle$, using $\|T_Je_k-e_k^J\|\to0$. The entries of $b_{i_r}$ have the same limit. On this space of fixed dimension the difference tends to zero in norm. This contradicts $\eta>0$.

**⟨1⟩QED.** Steps 2 and 3 give the first assertion. PR139.2 gives the thinning. The tests in (8) for a subchain are among the original ones.

**Reading.** Take nondecreasing sizes tending to infinity, joint nonnegative energies with a unit zero, and uniform heat bounds at every positive time. By §5 steps ⟨1⟩1 and ⟨1⟩3 and by this section, the comparison in the inputs exists on the entire sequence if and only if there are puncture-preserving isometries with norm-convergent $A_j$ and band locality (8). The monotone sizes are needed. The [review R2](../../reviews/reconstruction/crossing-maps/crossing.md#r2-repair-of-pr1396-and-its-reading) gives a convergent family with swapped sizes for which no isometries exist. These maps are matched to eigenvectors. Nothing is claimed about implementing them by circuits, a rate at bounded size ratio, or locality without the energy projections.

## 7. The cost of omitting states on a short interval

**Inputs.** Let the density be a self-adjoint $h\in\operatorname{End}(Y^k)$ with $\|h\|\le J_0$, and suppose $D_n\ge0$ with unit ground $\Omega_n$. Let $V:K_m\to K_n$ be an isometry satisfying (1). Suppose there is a projection $e\in\operatorname{End}(Y^\ell)$ on an interval $J$ of $\ell\le n-k$ cells with $VV^*\le e$ in the ring action, and
$$
              \operatorname{tr}_x(1-e)\ge c_0>0
                 \quad\text{for every simple }x\subset Y^\ell,           \tag{9}
$$
where $\operatorname{tr}_x$ is the normalised matrix trace on $\operatorname{Hom}(x,Y^\ell)$.

**Output PR139.7.**
$$
      (1+\epsilon_n)\delta_n\ \ge\ \frac{c_0}{1+2J_0n(\ell+k-1)} .         \tag{10}
$$

**⟨1⟩1.** For a unitary $u\in\operatorname{End}(Y^\ell)$ on $J$, $\langle u\Omega_n,D_nu\Omega_n\rangle\le2J_0n(\ell+k-1)$.

**Proof.** We have $D_n\Omega_n=0$, so the left side is $n\sum_j\langle\Omega_n,(u^*h_ju-h_j)\Omega_n\rangle$. Only translates meeting $J$ contribute. There are at most $\ell+k-1$ of them.

**⟨1⟩2.** $\langle u\Omega_n,(1-e)u\Omega_n\rangle\le(1+\epsilon_n)\delta_n(1+2J_0n(\ell+k-1))$ for every such $u$.

**Proof.** Since $1-e\le1-VV^*$, apply the second statement of PR139.2 item 2 to the single step $V$, whose proof uses (1) alone, with $R_iS_i$ replaced by $(1+\epsilon_n)\delta_n$. Use step 1.

**⟨1⟩QED.** Average step 2 over the Haar probability measure of the unitary group of $\operatorname{End}(Y^\ell)$. The average of $u^*(1-e)u$ is $\sum_x\operatorname{tr}_x(1-e)p_x$ with $p_x$ the central projections. By (9) its expectation in $\Omega_n$ is at least $c_0$.

**Consequences.** Suppose $1+\epsilon_n\le M_0$ uniformly. Without a bound on the multiplicative loss there is no lower bound on $\delta_n$ alone, as the [review R4](../../reviews/reconstruction/crossing-maps/crossing.md#r4-scope-of-the-range-and-circuit-consequences) shows by example.

- For the maps of §4 the range of $V=WU$ is that of $W$, whatever the unitary $U$. If one block projection satisfies (9), then $\delta_n\ge c/(nq)$. The cost $(\gamma nq)^{-1}$ of the discarded states in (6) thus has the optimal order. The full error $\delta_n$ for the original predecessor has this order only if (7) also holds with $\delta'=O((nq)^{-1})$.
- Apply further word gates on the output. Let $I$ be an interval of $\ell\le n-k$ cells containing the block and all gates that meet its successive enlarged supports. If the rotated map satisfies (1) with the same uniform multiplicative bound, then $\delta_n\ge c'/(n\ell)$ with the same $c_0$. Indeed each multiplicity space of $Y^\ell$ decomposes over the simples $x$ of the block, and $1-e$ acts on the summand of $x$ by its original matrix tensored with the identity. So its normalised trace is a weighted mean of the $\operatorname{tr}_x(1-e)$. Conjugation by the retained gates is by a unitary in $\operatorname{End}(Y^\ell)$ and preserves $\operatorname{tr}_y$. The gates that do not meet the support commute with the projection and drop out. The gates must be contained in $I$. A small support of the conjugated projection alone does not suffice.
- For such maps the exponent in (3) requires $\ell_n\ge c''n^\theta$. This concerns the width of the omitted projection or of its light cone. The interaction range stays fixed. At bounded $\ell$ an error $\delta_n=O(1/n)$, if proved, would be summable on geometric chains, so §2 would apply. The heat bound must then use more structure than (3), such as the additive count of details in [PR95 §1](../refinement-energy.md).

## 8. A condition imposed by leaving energies untruncated

**Inputs.** Use the nearest-neighbour setting and disjoint synthesis $V$ of [PR126 §5](../rg/physical.md#5-the-open-energy-proposal-cannot-return-with-summable-errors), with $\|h\|\le J_0$ and retained projections containing all open energies at most $a_i+\delta q_i$. Let $n\to\infty$ on a sequence with $m/n\to\alpha\in(0,1)$, block lengths in $[q,2q]$ with $q\to\infty$, and suppose there are any puncture-preserving unitaries $U$ and $d_n\to0$ with PR126 (53),
$$
                      1+D_m\le(1+d_n)(1+U^*V^*D_nVU).                     \tag{11}
$$
Let $\operatorname{Tr}_c$ be the unnormalised categorical trace on word algebras, $A_q$ the open sum on $Y^q$ and $a_q$ its minimum.

**Output PR139.8.** The limit $p(\beta)=\lim_n n^{-1}\log\operatorname{Tr}_{K_n}e^{-\beta(S_n-e_n)}$ exists for $\beta>0$, is finite, convex, nonnegative and nonincreasing, and equals $\lim_qq^{-1}\log\operatorname{Tr}_ce^{-\beta(A_q-a_q)}$. There is $t_\delta<\infty$, depending only on $p$ and $\delta$, such that (11) implies
$$
     \beta p(\beta)\ \ge\ \frac\beta\alpha\,p\!\left(\frac\beta\alpha\right)
                      \qquad(\beta/\alpha>t_\delta).                      \tag{12}
$$

**⟨1⟩1.** The assertions on $p$ hold, and $e_n=\sum_ia_{q_i}+O(M)$ when $n=\sum_{i=1}^Mq_i$.

> **⟨2⟩1.** The open limit exists.
>
> **Proof.** We have $\|A_{q+r}-A_q\otimes1-1\otimes A_r\|\le J_0$. The categorical trace is multiplicative on tensor products, and $|\log\operatorname{Tr}_ce^X-\log\operatorname{Tr}_ce^Y|\le\|X-Y\|$ for self-adjoint $X,Y$ by eigenvalue monotonicity in every simple. The minimum in the abstract word algebra also satisfies $|a_{q+r}-a_q-a_r|\le J_0$. So the sequence is additive up to a bounded error. The value lies between $0$ up to a term $O(q^{-1})$ and $\log d_Y$.
>
> **⟨2⟩2.** The ring limit is the same.
>
> **Proof.** The ring sum differs from $A_n$ in a cut chart by one bond of norm at most $J_0$. For positive $X\in\operatorname{End}(Y^n)$ the traces $\operatorname{Tr}_{K_n}X=\sum_xc_xt_x(X)$ and $\operatorname{Tr}_cX=\sum_xd_xt_x(X)$ are comparable by fixed constants. Here $t_x$ is the ordinary trace on $\operatorname{Hom}(x,Y^n)$ and $c_x=\sum_z\dim\operatorname{Hom}(Fz,x)\ge1$, since $x\subset F(I(x))$ for the induction $I$ adjoint to $F$. PR126 §5 step ⟨1⟩1 and the bond bound give $|e_n-a_n|\le C$.
>
> **⟨2⟩QED.** Convexity and monotonicity hold before the limit for the nonnegative operators $A_q-a_q$. Iterate the bound on $a$ for the last assertion.

**⟨1⟩2.** Put $t_\delta=\inf\{t>0:-p'(t^-)<\delta\}$. It is finite. For $t>t_\delta$ and block projections $P_i$ as in the inputs, $q_i^{-1}\log\operatorname{Tr}_c(P_ie^{-t(A_{q_i}-a_{q_i})})\to p(t)$, locally uniformly in $t$.

**Proof.** A nonnegative convex nonincreasing function has slopes tending to zero, so $t_\delta<\infty$. For $0<r<t$ the discarded trace is at most
$$
 e^{-r\delta q_i}\operatorname{Tr}_ce^{-(t-r)(A_{q_i}-a_{q_i})}
      =\exp\{q_i(p(t-r)-r\delta+o(1))\}.
$$
For $t>t_\delta$ choose $r$ small with $p(t-r)-r\delta<p(t)$. The discarded part is exponentially smaller than the full trace. The normalised logarithms are convex in $t$, so pointwise convergence on an open interval is locally uniform.

**⟨1⟩3.** For $t_n\to t>t_\delta$, $\liminf_nn^{-1}\log\operatorname{Tr}_{K_m}\exp(-t_n(V^*S_nV-e_n))\ge p(t)$.

**Proof.** With $P=\prod_iP_i$ and $M\le n/q$ blocks, $PS_nP\le\sum_iP A_iP+J_0MP$. The trace on $K_m$ of a function of $V^*S_nV$ is the trace on $PK_n$ of the same function of $PS_nP$. Eigenvalue monotonicity gives the lower bound $e^{-t_nJ_0M}\operatorname{Tr}_{K_n}(P e^{-t_n(\sum_iA_i-e_n)})$, since the $P_i$ commute with the $A_i$. Compare with $\operatorname{Tr}_c$ up to a fixed constant and factor it over the blocks. Use step 1 for $e_n$, step 2 and $M=o(n)$.

**⟨1⟩QED.** Ordered eigenvalues in (11) give, for $r>0$,
$$
 \operatorname{Tr}_{K_m}e^{-rD_m}\ge e^{-rd_n}\operatorname{Tr}_{K_m}e^{-r(1+d_n)V^*D_nV}.
$$
Take $r=\beta/m$. The left side is $\exp\{m(p(\beta)+o(1))\}$ by step 1. On the right $r(1+d_n)D_n=t_n(S_n-e_n)$ with $t_n=\beta(1+d_n)n/m\to\beta/\alpha$. Step 3 gives $\alpha p(\beta)\ge p(\beta/\alpha)$. Multiply by $\beta/\alpha$.

**Reading.** Suppose (11) holds on a whole chain with ratios tending to $\alpha$. Then $F(\beta)=\beta p(\beta)$ does not increase along $\beta,\beta/\alpha,\beta/\alpha^2,\dots$ beyond $t_\delta$. If $F$ has a limit at low temperature, it is approached from above along this orbit. If there is an asymptotic expansion with a nonzero first decaying correction, its sign is restricted. None of the four PR1 tests states (12), and whether they imply it is open. If $\delta'\gg n^{-2}$ with $d$ bounded, the ordered comparison in (7) is automatic at energies of order $n^2$.

## Open

- **Main question.** For a fixed interaction with branching, find puncture-preserving maps on a geometric predecessor schedule with $1<\rho_1\le n/m\le\rho_2$ with one-step angular collars of summable total size, summable $\epsilon_n$ and $\delta_n\le Cn^{-1-\theta}$ in (1). §7 forces the support width of the omitted projection or its light cone to be at least of order $n^\theta$ when the omitted local fraction satisfies (9). Together with a base test (4) this would give gap, heat and one word net on the entire chain. Preparation, (II) and (III) would remain.
- I conjecture that every interaction passing PR1, on a geometric schedule, admits such maps with some $\theta>0$. After thinning, §6 gives maps with summable errors that are local on bounded bands. It gives no rate in $n$, circuit or bounded ratio.
- Whether some interaction passing PR1 violates (12) is open. A free-fermion band curving upwards from its low-energy line would be a natural candidate. I have not checked one.

**Checks not made.** No numerics were run. [PR126](../rg/physical.md) is itself proposed. Sections 4 and 8 use its §5, namely (16) and step ⟨1⟩1. PR139.5a uses P3a. The other outputs do not depend on it. The review's [heat-counting diagnostic](../../reviews/reconstruction/crossing-maps/crossing.md#heat-counting-diagnostic) shows by abstract matrices that the exponent in (5) is sharp for (3), and that $\theta=0$ does not give a heat bound.
