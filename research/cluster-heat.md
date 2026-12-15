# Heat-collared convergence of the cluster probe

*15 December 2026. W60. Opus 5.5, reviewed by GPT-6.3 Astra. The added doubling and puncture estimates by Astra were checked separately by Opus. [Reviews](reviews/cluster-heat.md).*

**Question.** [W56](cluster-probe.md) gives fixed-label form limits of the renormalised cluster probe $n^{1/q^2}Z_n$. Can these be upgraded, as [W40](dimer-matrix.md) did for the paired chain, to convergence in operator norm between two positive heat collars on the whole finite ring, and to trace norm through a heat-trace bound in the style of [W37](dimer-character.md)? In particular, does this hold for $q=4$ on half-$E_8$?

**Answer in brief.** Yes, for every even $q\ge4$ under the inputs of W51 or W51′, W52 and W56. The proof has three parts.

1. *Heat trace (Theorem A).* The discarded heat on $\mathcal K_n=\mathrm{Hom}(1,Y^{\otimes n})$ is $O_t(n^{-2})$ in trace norm. The W37 entropy argument transfers once one knows that the open-string cluster kernel has categorical dimension bounded independently of its length. Lemma 1 proves this from the block structure of W51 §3 without the wrap.
2. *Uniform matrix bound (Theorem B).* For stable labels of total energy $E\le n/8$, $n^{1/q^2}|\langle T_n\lambda,Z_nT_n\mu\rangle|\le C\exp(C\sqrt{1+E}\log(2+E))$. The bound factors into two parts.
   - *Bare overlap.* The change-set determinant of W40 with Hadamard's inequality controls it. The reference must be a bra Fermi sea shifted so that the twist offset $\delta'$ satisfies $|\delta'|\le\tfrac12$. With the band references of W52 the cross-edge entries can grow like $n^{2|\delta|-1}$.
   - *Insertion ratio.* The entries for the insertion are polynomials in the power sums $p_{\pm k}$ with $k<q$ and the phase $H(0)^{-1}$, divided by $d_0=1-e^{2\pi i(u-v)}$, with $|d_0|\ge2\sin(\pi/q)$. No small overlap is ever divided by.
3. *Corollaries.* Cutting off at $A\log n$ and applying dominated convergence give operator-norm and then trace-norm convergence of $e^{-bK_n}n^{1/q^2}Z_ne^{-cK_n}$ to $T_ne^{-bK}\mathsf Ze^{-cK}T_n^*$. Separated products converge too. For half-$E_8$, both W51 with $L=122$ and W51′ with seven sites qualify.

## 1. Setting

Use the notation of W52 §§1–2 and W56 §1. Fix even $q\ge4$, a unit cluster $\beta\colon1\to B^q$ satisfying (1) of [W51](cluster-gap.md), the window projector $Q_L$ of W51 or of [W51′](cluster-range.md), a coupling $\mu>0$ and $n\in4q\mathbb N$ large. Let $K_n=\frac n{4\pi}(H_n-E_n)$ and let $T_n,\mathcal H,K,E(r,S)$ be the objects of W52. Write $Z_n$ for the gated probe of W56 §1 and $\widetilde Z_n=n^{1/q^2}Z_n$. W56 gives the form limit $\mathsf Z(\eta,\xi)=\lim\langle T_n\eta,\widetilde Z_nT_n\xi\rangle$ on finite labels.

A label in band $r$ has twist $u=u_r$. Its flips are modes $(\varepsilon,j)$ with signs $\delta_{\varepsilon,j}$, and its energy is $E=u^2+\sum_S|j+u|$. At most $8m+8$ modes have $|j+u|\le m$, so a label of energy $E$ has $h\le C\sqrt{1+E}$ flips, each with $|j|\le E+1$.

## 2. Heat trace

**Lemma 1 (open kernel).** Let $l\ge p_0$ be sufficiently large and let $X_l\ge0$ in $\mathrm{End}(B^{\otimes l})$ be the sum of the W51 pair penalties $1-\Pi^{(i)}$ over the consecutive block pairs $i=1,\dots,m-2$ of a split of $l$ into $m$ blocks of lengths $b,b+1$. Then $X_l\le\Phi_l$, the sum of the translates of $Q_L$ lying inside the string. Also $\mathrm{tr}\ker X_l\le q\,d^{2q+b-1}$ uniformly in $l$, and the least positive eigenvalue $c_l$ of $X_l$ is positive. For W51′ one may instead take $X_l=\Phi_l$ for the short window. Then $\ker\Phi_l$ is the open pattern space of W51′ and $\mathrm{tr}\ker\Phi_l\le q\,d^{2q-2}$.

*Proof.* The window penalty starting at block $i\le m-2$ lies inside the string and dominates the pair penalty there, as in the last paragraph of W51 §4. This gives $X_l\le\Phi_l$. For the kernel, run W51 §3 on the open chain of blocks $1,\dots,m-1$ with no wrap constraint. The $G_i$ commute and $\operatorname{ran}\Pi^{(i)}=S\operatorname{ran}G_i$ with one invertible $S$, so $\ker X_l=S\big(\bigcap_i\operatorname{ran}G_i\big)\otimes B^{\ell_m}$. The intersection is the orthogonal sum over $s_1$ of the ranges of the isometries in (4) there, whose domains are $B^{s_1}\otimes B^{t_{m-1}}$ with $s_1,t_{m-1}<q$. Applying an invertible endomorphism to a subobject preserves its categorical dimension, and the dimension of a join is subadditive. Hence the bound. For W51′ the open pattern space is the join of the $q$ isometries $v_s^l$, each of dimension $d^{s+t}$ with $s+t\le2q-2$. Choose $l$ sufficiently large that $d^l>C_K$. Then $X_l$ has at least one positive eigenvalue and $c_l>0$ by finite dimensionality. $\square$

**Theorem A (heat trace).** Let $\kappa_1,\kappa_2,\kappa_3$ be the constants of W37 item 1 with $C_*$ and $c$ of [W30](hopping-gap.md) for the list $\{Q_L\}$, and let $C_K$ be the bound of Lemma 1. Fix $t>0$ and choose $l\ge p_0$ sufficiently large with $\log(1+C_K)\le\frac12\kappa_2tl$. For large $n$,
$$\big\|e^{-tK_n}-T_ne^{-tK}T_n^*\big\|_1\le\frac{\Gamma_t}{n^2}+(n+1)\,\Xi_t\,d^{\,l}e^{-\kappa_2tn/2}+q\,\Xi'_te^{-tn/20},$$
with $\Xi_t,\Xi'_t$ as in W37 and $\Gamma_t=t\sum_\lambda\big(1+\frac{2\pi^2}3\sum_S|j+u|^3\big)e^{-\frac2\pi t(E(\lambda)-1/4)}<\infty$. In particular $\sup_n\mathrm{Tr}\,e^{-sK_n}<\infty$ for every $s>0$.

*Proof.* We follow W37 §3 line by line and note only the changes.

- *Domination.* W30 items 3 and 4 hold for $\{Q_L\}$ because (G) is the gap input of W52. With $A_1=\bigoplus_p1\otimes T_p$, $A_2=1-P$ and $A_3=H^{\rm hop}-E_n$, they give $K_n\ge n(\kappa_1A_1+\kappa_2A_2+\kappa_3A_3)$ exactly as in W37 item 1. The three operators commute because $T_p$ and $P_p$ commute with $C_p$.
- *Words.* Lemma A of W37 is independent of the twist. Lemma B holds with $\Phi_l$ replaced by $X_l$ of Lemma 1, since the block copies of $X_l$ are distinct positive terms dominated by $T_p$. The factorised categorical trace is then at most $\big(C_K+d^le^{-c_l\vartheta}\big)^{\lfloor p/l\rfloor}d^{\,l-1}$. This gives the second term.
- *Unstable band words.* On $\mathcal B_n$ the W52 energy formula holds on the full grid. A word with some $|j|\ge n/8$ costs at least $\frac n{2\pi}\sin(\frac\pi4-\frac\pi n)\ge\frac n{10}$. Halving the remaining flips as in W37 Lemma C gives at most $e^{-tn/20}\Xi'_t$ per band.
- *Stable labels.* The operator is diagonal there. Write $a=|j+u|\le n/8$. Then $|\frac n{2\pi}\sin(2\pi a/n)-a|\le\frac{2\pi^2}3a^3n^{-2}$, $|d_n(u)-u^2|\le n^{-2}$ for large $n$, and the scaled lattice eigenvalue is at least $\frac2\pi(E-u^2)$.

These give the three terms. The label sum is finite, since $\sum_\lambda e^{-sE(\lambda)}$ is at most $q$ fermionic products over the modes $|j+u|$. $\square$

## 3. The uniform matrix bound

Fix bands $r'\ne r$ with twists $v=u_{r'}$ and $u=u_r$, and stable labels $\lambda,\mu$ with equal particle number $p$. Write $R,S$ for their occupied levels, in the grids $\mathbb Z+\frac12+v$ and $\mathbb Z+\frac12+u$, and $z_t=e^{2\pi it/n}$. The grids are disjoint, and distinct levels are at least $1/q$ apart, since $v-u\in\frac1q\mathbb Z\setminus\mathbb Z$. W56 §1 gives exactly
$$\langle T_n\lambda,Z_nT_n\mu\rangle=c_{\rm word}\cdot\langle R|\textstyle\prod_{x<q}n_x|S\rangle,\qquad|c_{\rm word}|\le\|\beta\beta^*-c\|\le1.$$

**Lemma 2 (insertion polynomial).** Put $d_0=1-e^{2\pi i(u-v)}$ and let $H,p_k,N$ be as in W56 §3. Then $\langle R|\prod_{x<q}n_x|S\rangle=\langle R|S\rangle\det(N_{xy})_{x,y<q}$, and each $d_0N_{xy}$ is a universal polynomial in $p_1,\dots,p_{q-1}$, $p_{-1},\dots,p_{-(q-1)}$ and $H(0)^{-1}$, with $|H(0)|=1$. If $|p_{\pm k}|\le P$ for $k<q$, then
$$|N_{xy}|\le\frac{1+q(P+q)^{2q}}{2\sin(\pi/q)},\qquad\big|\det N|_{q\times q}\big|\le q!\Big(\frac{1+q(P+q)^{2q}}{2\sin(\pi/q)}\Big)^q .$$
For stable labels, $P\le\frac\pi2+h+2$.

*Proof.* The first identity is W56 §3 and holds whenever $\langle R|S\rangle\ne0$, which Cauchy's formula guarantees. Equivalently, without division, the insertion equals $(-1)^q\det\begin{pmatrix}R^*S&R_A^*\\S_A&0\end{pmatrix}$ by Schur complements, where $A=\{0,\dots,q-1\}$.

W56 gives $d_0N_{xy}=[w^{y-x}]\big(1-H(w)g_y(w)\big)$, where the expansion is at infinity and $g_y$ is the Taylor polynomial of $1/H$ at zero of degree $y$. Write $H=\sum_me_mw^{-m}$ with $e_m$ the coefficients of $\exp(-\sum_kp_kw^{-k}/k)$, and $1/H=H(0)^{-1}\sum_jg_jw^j$ with $g_j$ the coefficients of $\exp(\sum_kp_{-k}w^k/k)$. Then $d_0N_{xy}=\delta_{xy}-H(0)^{-1}\sum_{0\le j\le y,\ j-y+x\ge0}e_{j-y+x}g_j$. This involves only $m,j<q$. Coefficientwise, $\exp(\pm\sum_kp_kw^{\mp k}/k)$ is majorised by $(1-x)^{-P}$, so $|e_m|,|g_m|\le\binom{P+m-1}m\le(P+m)^m$. Also $|d_0|=2|\sin\pi(u-v)|\ge2\sin(\pi/q)$. The determinant expansion gives the displayed factorial bound.

For the power sums, take the reference runs $R_0',S_0$ of Lemma 3. Then $p_k(R_0',S_0)=(e^{2\pi ik\delta'/n}-1)\sum_{S_0}z^k$. The geometric sum has modulus at most $n/(2|k|)$, so $|p_k(R_0',S_0)|\le\pi|\delta'|\le\pi/2$. Each of the at most $h+2$ changed levels moves $p_k$ by at most one. $\square$

**Lemma 3 (shifted change set).** Choose $v'\in\{v-1,v,v+1\}$ with $\delta'=v'-u\in[-\frac12,\frac12]$. Then $|\delta'|\ge1/q$. Let $R_0'$ be the $n/2$ consecutive bra levels starting at $-\frac n4+\frac12+v'$, which is $R_0$ with at most one level moved across, and let $S_0$ be the ket reference. Write $\sigma=1_{R_0'}-1_{S_0}$, $f=1_R-1_S$, $\delta_x=f_x-\sigma_x$, $\Delta_\pm=\{\delta_x=\pm1\}$, $\Delta=\Delta_+\cup\Delta_-$. On $\Delta$ let $t_x=1$ on $R\cup S$ and $-1$ otherwise, as in W40 §1. Put $W_x=\prod_{y\ne x}|z_x-z_y|^{\sigma_y}$ and $w_x=(|d_0|/n)^{t_x/2}W_x^{\delta_x}$.

1. *Change set.* $|\langle R|S\rangle|=D_0'\,|\det M|$ with $M_{ab}=w_aw_b/(z_a-z_b)$ for $a\in\Delta_+$, $b\in\Delta_-$, where $D_0'=|\langle R_0'|S_0\rangle|$.
2. *Weights.* For a level $x=\pm\frac n4+t$ of either grid with $|t|\le\frac n8+2$,
$$\big|\log W_x-(\sigma_x\mp\delta')\log n\big|\le C_q\big(1+\log(2+|t|)\big).$$
3. *Exponents.* Write $w_x=n^{e_x}\times e^{O_q(\log(2+|t|))}$. On the right edge $e_x=-\frac12-\delta'$ on $\Delta_+$ and $-\frac12+\delta'$ on $\Delta_-$. On the left edge the signs of $\delta'$ are reversed.

*Proof.* (1) is the proof of W40 item 2 verbatim. It needs only Cauchy's formula $|\langle R|S\rangle|=(|d_0|/n)^p\prod_{x<y}|z_x-z_y|^{f_xf_y}$ for disjoint level sets of equal size. The normalisation $O_{\ell s}=d_0z_\ell/(n(z_\ell-z_s))$ is the one in W56 §2.

(2) At the right edge the signed differences from the reference levels, read from the right, are $a+j,b+j$ for $0\le j<N=n/2$, with $a=t+1/2-v'$ and $b=t+1/2-u$. Thus $a-b=-\delta'$. At the left edge take the opposite signs and read from the left, so $a=1/2+v'-t$ and $b=1/2+u-t$ and $a-b=\delta'$. In either case exactly one progression is integral. Every nonzero difference has modulus at least $1/q$. Split
$$\log|2\sin(\pi s/n)|=\log(2\pi/n)+\log|s|+F(s/n),\qquad F(w)=\log\frac{\sin\pi w}{\pi w}.$$
The omitted zero leaves $-\sigma_x\log(2\pi/n)$. Since $F(0)=0$ and $F'$ is bounded on $[-1/4,2/3]$, the $F$ terms contribute $O(1)$ in total, by pairing the two sums. These bounds hold throughout the stated offset range for large $n$.

For the remaining sum use $\log_*|0|=0$ and the ordinary logarithm elsewhere. Take $J=\lceil 2+2\max(|a|,|b|)\rceil$. For $0\le j<J$ the absolute difference of the two logarithms is at most $C_q/(1+|a+j|)$, by the mean value theorem away from zero and the grid spacing at zero. Their sum is $O_q(1+\log(2+|t|))$. For $J\le j<N$ the difference is
$$(a-b)/j+O((1+|t|)/j^2).$$
The errors sum to $O(1)$ and the harmonic sum gives $(a-b)\log n+O(1+\log(2+|t|))$. This proves (2) without a special-function estimate.

(3) Substitute (2) into $w_x$ in the four cases of adding or removing a level on either grid. The identity $\delta_x\sigma_x-t_x/2=-1/2$ holds in every case. This repeats the exponent count of W40 item 4 with $\frac12$ replaced by $\delta'$. $\square$

**Theorem B (uniform bound).** There are $C,n_0$ depending only on $q$, $\beta$ and $Q_L$ such that for $n\ge n_0$ and stable labels $\lambda,\mu$ of total energy $E\le n/8$
$$\big|\langle T_n\lambda,\widetilde Z_nT_n\mu\rangle\big|\le B(E)=C\exp\big(C\sqrt{1+E}\log(2+E)\big)$$
across distinct bands. Within one band the left side is at most $Cn^{1/q^2}e^{-c_0n/4}$. Unequal particle numbers give zero.

*Proof.* Within one band the word coefficient is $O(e^{-c_0p})$ by W56 §1, the orbital factor has modulus at most $1$, and $p\ge n/2-h$. Across bands, combine Lemmas 2 and 3. On one edge, $e_a+e_b+1=0$ and $1/|z_a-z_b|\le nq/4$, since $|a-b|\ge1/q$. Across the edges, $e_a+e_b=-1\mp2\delta'\le0$ because $|\delta'|\le\frac12$, and $|z_a-z_b|\ge1$ at large $n$. So every $|M_{ab}|\le C(2+E)^C$, and Hadamard's inequality over at most $C\sqrt{1+E}$ columns gives $|\det M|\le\exp(C\sqrt{1+E}\log(2+E))$. Finally $n^{1/q^2}D_0'\le n^{1/q^2-\delta'^2}\sup_n n^{\delta'^2}D_0'$. This is bounded because $|\delta'|\ge1/q$, and W56 §2 gives $n^{\delta'^2}D_0'\to C(\delta')$ for each of the finitely many $\delta'$. The polynomial of Lemma 2 is absorbed into $B$. $\square$

## 4. Corollaries

Let $\mathsf Z$ also denote the matrix $\mathsf Z(\lambda,\mu)$ of W56 on labels. By Theorem B, $e^{-bK}\mathsf Ze^{-cK}$ is Hilbert–Schmidt for $b,c>0$.

**Corollary 1 (two heat collars).** For $b,c>0$,
$$\big\|e^{-bK_n}\widetilde Z_ne^{-cK_n}-T_ne^{-bK}\mathsf Ze^{-cK}T_n^*\big\|\to0\quad\text{on all of }\mathcal K_n .$$

*Proof.* Take $A>1/(q^2\min\{b,c\})$ and let $P_n$ be the spectral projection of $K_n$ on $[0,A\log n]$. Since $\|\widetilde Z_n\|\le n^{1/q^2}$, cutting with $P_n$ costs $n^{1/q^2}(n^{-bA}+n^{-cA})\to0$. The complement of $\mathcal B_n$ has $K_n\ge\frac n{4\pi}g\min(1,\mu)$ by W52 §1, and unstable band words have $K_n\ge n/10$. So $\operatorname{ran}P_n\subset\operatorname{ran}T_n$ for large $n$, on labels of individual energy at most $\frac\pi2A\log n+1$ and pairwise total energy at most $\pi A\log n+2\le n/8$. The remaining error matrix converges entrywise to zero, by W56 and W52. It is dominated by $Ce^{-\frac2\pi s(E(\lambda)+E(\mu))}B(E(\lambda)+E(\mu))$ with $s=\min\{b,c\}$, which is square summable. Dominated convergence in Hilbert–Schmidt norm finishes the proof, as in W40 Corollary 1. $\square$

**Corollary 2 (trace norm).** The convergence of Corollary 1 also holds in trace norm. The proof is W40 Corollary 2 with Theorem A supplying $\sup_n\mathrm{Tr}\,e^{-sK_n}<\infty$.

**Corollary 3 (separated products).** Products $\widetilde Z_ne^{-b_1K_n}\widetilde Z_n\cdots e^{-b_{m-1}K_n}\widetilde Z_n$ have limiting matrix elements on finite labels, exactly as in W40 Corollary 3.

For half-$E_8$ with the quartet line of W51 §5 and $q=4$, all hypotheses hold, with W51 at $L=122$ or W51′ at seven sites. The limit $\mathsf Z$ is nonzero between the vacuum and the two weight-$(1/32,1/32)$ states by W56.

### Corollary 4. Doubling with positive heat on either ring

Let $V_n$ be the [W55](cluster-bank.md) isometry and $B_n(b,c)=e^{-bK_n}Z_n e^{-cK_n}$. For fixed $b,c>0$ put $\Delta=1/q^2$. Both
$$
n^\Delta V_n^* B_{2n}(b,c)V_n,\qquad
n^\Delta e^{-bK_n}V_n^*Z_{2n}V_ne^{-cK_n}
$$
differ in trace norm by $o(1)$ from $2^{-\Delta}T_n e^{-bK}\mathsf Ze^{-cK}T_n^*$.

*Proof.* Write $P_n=T_n^*T_n$. The one-step comparison of W55 implies $V_n^*T_{2n}P_n=\bar c_nT_n+O_A(n^{-A})$, with $|c_n|=1$. Since $P_n\to1$ strongly, one may replace $V_n^*T_{2n}$ by $\bar c_nT_n$ on each fixed vector, then on the two sides of any fixed trace-class operator by finite-rank approximation. Corollary 2 gives the first assertion. For the second, replace each coarse heat by Theorem A. This costs $O(n^{\Delta-2})$ in trace norm. Apply W55 to $V_nT_n$ on both sides, using the trace norm of one limit heat to absorb $O_A(n^{\Delta-A})$. The new middle matrix has entries of $T_{2n}^*\widetilde Z_{2n}T_{2n}$ compressed by $P_n$. After putting back the label heat on both sides, these converge in trace norm to the desired matrix. Indeed below $A\log n$ use Theorem B with half of each heat time and dominated convergence as in Corollary 1, then multiply by the remaining trace-class heat. The complementary part is $O(n^\Delta e^{-A\min(b,c)\log n/2})$ with a bounded trace factor, so take $A$ large. The factor $2^{-\Delta}$ comes from using the coarse normalisation. $\square$

### Corollary 5. Central punctures with the same interaction

For the long or short window above, take a simple central puncture $z$, $a=Fz$, and $h=\dim E_z$ as in [L5](cluster-punctures.md). With $4q\mid n$ the conclusions of Theorem A and Corollary 2 hold on the punctured ring with the continuum operators tensored by $1_{E_z}$ and the comparison map $T_n^{(z)}$. For $h=0$ both limits vanish and the heat trace is exponentially small.

*Proof.* L5 Step 5 transfers W30 item 4 as well as the gap. If $a=\bigoplus_c m_c c$, then for a positive morphism $X$ on $B^p$,
$$
\operatorname{Tr}_{\operatorname{Hom}(a,B^p)} X
=\sum_c m_c\operatorname{Tr}_{\operatorname{Hom}(c,B^p)}X\le d_a\,\operatorname{tr}X ,
$$
since $m_c\le d_a$ and $d_c\ge1$. Apply this only after dropping seam terms and restricting the word comparison to disjoint open blocks, using eigenvalue order as in W37. The discarded trace bound gains at most the constant $d_a$. The stable and unstable band traces are exactly multiplied by $h$ by L5.4. This proves the heat assertion. In particular for $h=0$ only the exponentially small term remains.

Cut the two heats at $A\log n$ as in Corollary 1. Within that window L5.4 identifies the spectral projections and L5.5 bounds the change in the rescaled probe by $O(n^\Delta e^{-cn})$ in operator norm. This gives Corollary 1 with $E_z$ multiplicity. Splitting the heat times and using the trace bounds upgrades it to trace norm. $\square$

## 5. Scope, failures and what is not claimed

- *Hypotheses.* W51 or W51′, W52 §§1–2, W56 §§1–3, W30 items 3–4 and W37 §3. Lemma 1 for the long window of W51 reruns W51 §3 on an open chain. This is the least-checked step. For W51′ the open kernel is stated there directly.
- *Not claimed.* No convergence without collars. The unheated vector $\widetilde Z_n\Omega_n$ was not examined. No point field, no locality of the limit and no real-time statement. No rate. $c_l$ and $C_*$ are not explicit, and the estimates degenerate as $t\to0$. The probe sits at sites $0,\dots,q-1$ at angle zero. The seam and translated probes are not treated.
- *Failed or avoided routes.*
  - Bounding the change-set product by its chords gives about $h^2\log E\sim E\log E$ in the exponent, which is not summable against a heat collar. Hadamard on the Cauchy matrix is needed.
  - With the W52 band references, $|\delta|=|u_{r'}-u_r|$ can exceed $\frac12$. For $q=4$ it reaches $\frac34$, between the twists $\frac12$ and $-\frac14$. Then cross-edge entries of $M$ carry $n^{2|\delta|-1}$ and Hadamard gives a power of $n$ per column. The shifted reference fixes this.
  - Bounding $\det N$ through $\|O^{-1}\|$ as in W56 §3 works only at ground runs with $|\alpha|<\frac12$. The power-sum polynomial avoids this.
- *Bound.* $B(E)$ is far from sharp. The true size is presumably $n^{1/q^2-\alpha^2}$ times a constant.

## Diagnostics

Not evidence for the proofs. [Tests](../tests/test_cluster_heat.py) check two things for random twisted labels at $q=4$ and $n=32,64$: the bordered-determinant form of the insertion against $\langle R|S\rangle\det N$, and the power-sum polynomial against the matrix $SO^{-1}R^*$. A scratch run with $n$ up to $256$ found no mismatch above $10^{-6}$. Over 240 random distinct-band label pairs with up to six flips per edge, $\max n^{1/16}|\langle R|S\rangle|$ was $0.39$. Not tested: Lemma 1, Theorem A, and any categorical instance.

## References

[W37](dimer-character.md) §3, [W40](dimer-matrix.md) items 2, 3, 6 and Corollaries 1–3, [W51](cluster-gap.md) §§3–4, [W51′](cluster-range.md) (open kernel), [W52](cluster-spectrum.md) §§1–2, [W56](cluster-probe.md) §§1–3, [W30](hopping-gap.md) items 3–4. The proof uses the Cauchy determinant, Hadamard’s inequality and the binomial series.
