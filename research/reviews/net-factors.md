# Referee questions for L22

*16 December 2026. Writer’s record for [L22](../net-factors.md). Independent review pending.*

Check the rectangular polar correction when just one support is full, effective selection of a strong-star dense sequence, and the difference between weak entries and computable Hilbert vectors. Verify exact containment of the initial matrix systems at later split approximations and the common shift through the cut. In (2) make sure that the accuracy does not presuppose the new matrix dimension.

## Independent review — 16 December 2026

### Exact hypotheses actually used (separated from unreviewed inputs)

Although L22 cites [L16](../net-matrices.md), [L18](../net-search.md) and [L19](../net-resolvents.md) (all currently unreviewed), its proof is **mathematically self-contained** given the following explicit input hypotheses, and does **not** use L16 §§3–6 (flags, charge localisers, Haag duality, energy matrices), L18's quantifier-elimination search, or L19's internal resolvent proof:

1. **Net and representations:** A local net $\mathcal A$ on $S^1$ with type III interval factors, the split property, strong additivity, and inner continuity; a finite list of locally normal representations $\pi_X$ on separable Hilbert spaces $H_X$ (with faithful diagonal representation on each proper arc, automatic for $\sigma$-finite factors), covariant under circle rotations $R_X(u)$ with scalar full turns $R_X(1)=e^{2\pi i t_X}1$ ($t_X\in\mathbb Q$). Note that **neither Haag duality nor positivity of the rotation generator** is used anywhere in L22.
2. **Computable basis and cutoffs:** In each $H_X$, an ordered orthonormal joint eigenbasis of the grading operator and $R_X(u)$ with finite-rank whole-grade cutoffs $P_{X,k}\uparrow 1$ commuting with $R_X(u)$, and computable rational rotation eigenvalues $p_{X,m}$ ($p_{X,m}-t_X\in\mathbb Z$) so that $R_X(j/n_k)$ acts diagonally with computable roots of unity.
3. **Computable strong-star dense contractions:** On each rational arc, a sequence of contractions strong-star dense in the unit ball of the diagonal local algebra, computable **in Hilbert norm** (both the operator and its adjoint) on every energy basis vector (as supplied by L19 in the chiral VOA setting, or by L31 in the diagonal L32 setting).

I verified the two-paragraph split-factor approximation from L16 §2 directly as part of this audit: nested split type I factors $\mathcal N_m$ exhaust $\mathcal A(C_0)$ by inner continuity, and inside $B(\ell^2)$ the nested unital copies $M_{2^r}$ acting identically on successive blocks of $2^r$ basis indices satisfy $E^{(r)}_{ab}e_j = |a\rangle\langle b|e_j$ identically once $2^r>\max(a,b,j)$, hence generate $B(\ell^2)$ strong-star.

### Audit of the referee questions and proof

1. **Rectangular polar rounding when one defect vanishes (§1).**
   - Let $B=V|B|$ with initial projection $e=V^*V\in M_d(M)$, final projection $f=VV^*\in M$, and defects $e^\perp=1_{H^d}-e$, $f^\perp=1_H-f$. Since $|1-s|\le|1-s^2|$ holds for all $s\ge0$ (including $s>1$, relevant since $\|B\|\le\sqrt d$), when both defects are nonzero or both vanish the orthogonal completion $U=V+W$ satisfies $\|(B-U)v\|\le\|(1-B^*B)v\|<\eta$ and $\|(B^*-U^*)w\|\le\|(1-BB^*)w\|<\eta$ exactly.
   - **Flaw found and fixed in §1:** When *exactly one* defect vanishes (say $e^\perp=0, f^\perp\ne0$, so $e=1$ and $f\ne1$), removing a nonzero $p\le e$ with $q=VpV^*$ produces a unitary completion $W_1$ with $W_1^*W_1=p$ and $W_1W_1^*=f^\perp+q$. Then
     $$B^*-U_1^* = V^*(|B^*|-f) - W_1^*f^\perp + V^*q - W_1^*q.$$
     The original text claimed that the changed part adds at most $2\|pV^*w\|$ to $\eta$. That is **false as written**: $W_1^*f^\perp w$ lands in $p H^d$, which need not be orthogonal to $p(|B|-e)V^*w$ because $p$ need not commute with $|B|$. Explicitly, taking $|B|$ on $\operatorname{span}\{e_1,e_2\}$ with eigenvalues $1,\delta$ ($\delta\to0^+$) on $(e_1\pm e_2)/\sqrt2$, $V^*w=e_1$, $p=|e_2\rangle\langle e_2|$ (so $pV^*w=0$ identically), and $\|f^\perp w\|=(1-\delta)/2$ aligned with $p(|B|-e)V^*w$ under $-W_1^*$, gives $\|(B^*-U_1^*)w\|/\|(1-BB^*)w\|\to\sqrt{5/3}\approx1.291>1$ even though $\|pV^*w\|=0$.
   - **Why the $2\eta$ conclusion survives:** By the triangle inequality and Cauchy–Schwarz,
     $$\|V^*(|B^*|-f)w\|+\|W_1^*f^\perp w\| \le \sqrt{2}\,\|(1-BB^*)w\| < \sqrt{2}\,\eta,$$
     so $\|(B^*-U_1^*)w\| < \sqrt{2}\,\eta + 2\|pV^*w\|$, and dually in the $e^\perp\ne0,f^\perp=0$ case $\|(B-U_1)v\| < \sqrt{2}\,\eta + 2\|pv\|$. Choosing $2\|pv\|,2\|pV^*w\|<(2-\sqrt2)\eta$ keeps both errors strictly below $2\eta$ (and also including $(|B|-e)v,(|B|-e)V^*w$ in the finite list for $p$ would even reach $\eta+\varepsilon$). I repaired this sentence in §1.

2. **Effective selection of a strong-star dense sequence and Hilbert-norm computability (§1).**
   - Because each trial $B^{(k)}=(b_1,\dots,b_d)$ consists of contractions ($\|B^{(k)}\|\le\sqrt d$) computable in Hilbert norm with adjoints on basis vectors, products such as $b_r^*b_s e$ and $b_r b_r^* w$ are computable in Hilbert norm by finite-support truncation using $\|b_r\|\le1$. Weak matrix entries without an effective tail bound do **not** suffice to compute norms of products or of $(1-B^*B)v$.
   - All acceptance inequalities in §1 are strict, so certified initial pairs $(k_0,B^{(k_0)})$ are recursively enumerable; at every step $k\ge k_0$, the polar rounding lemma plus strong-star density of the input list in the unit ball of $M$ guarantees a strict witness $B^{(k+1)}$ passing (1) at $\eta_{k+1}$ and within $3\eta_k$ of $B^{(k)}$ on the old tests. Summability $\sum_{j\ge k}3\eta_j = 6\eta_k$ gives strong-star convergence to an exact unitary row $U_\infty$ in $M$ computable in Hilbert norm with adjoints, hence computable matrix units $u_{\infty,i}u_{\infty,j}^*$. Starting arbitrarily late and close to any target unitary row yields strong-star density. No equality test on computable reals is used.

3. **Exact containment of initial matrix systems, simultaneous approximation, and shift through the cut (§2).**
   - **Minor nesting fix in §2:** To guarantee that the fixed split type I factor $\mathcal N_0$ inside child zero can start L16 §2's increasing chain $\mathcal A(I_0)\subset\mathcal N_0\subset\mathcal A(I_1)\subset\mathcal N_1\subset\cdots\subset\mathcal A(C_{k+1,0})$, $\mathcal N_0$ must be chosen *between two nested smaller subintervals* $I_0\Subset I_1\Subset C_{k+1,0}$ (not merely inside $C_{k+1,0}$ containing $I_0$). I made this one-line fix in §2.
   - With that fix, $\mathcal N_0$ contains a type III factor $\mathcal A(I_0)$, hence is type $\mathrm I_\infty$ and contains a unital copy $M_0^{\rm init}\cong M_{w_k}$. At every later $\mathcal N_m\supset\mathcal N_0$, $\mathcal N_m = M_0^{\rm init}\bar\otimes((M_0^{\rm init})'\cap\mathcal N_m)\cong M_{w_k}\bar\otimes B(\ell^2)$. Dyadic approximations $M_{2^r}$ of the multiplicity factor yield nested unital factors $M_0^{\rm init}\otimes M_{2^r}$ of dyadic dimension $w_k 2^r$ literally containing $M_0^{\rm init}$ as $M_0^{\rm init}\otimes1$, strong-star dense in $\mathcal N_m$.
   - In parent cell zero, $M_0^{\rm init}$ and the old factor are unitarily conjugate by a unitary $U_0=e^{iL_0}\in\mathcal A(C_{k,0})$ ($\|L_0\|\le\pi$) via type III projection equivalence. Strong additivity $\mathcal A(C_{k,0})=\mathcal A(C_{k+1,0})\vee\mathcal A(C_{k+1,1})$ and Kaplansky density give simultaneous bounded self-adjoint approximants $L_\nu$ on the child pair and contractions for all finitely many lower tests at one common $(m,r)$. Exponentiation gives $e^{iL_\nu}\to U_0$ strong-star.
   - **Common shift through the cut:** Because $R_X(1)=e^{2\pi i t_X}1$ is scalar in each sector, conjugation by $R_X(j/n_k)$ is periodic modulo $n_k$ with no cut phase. Moreover $2j/n_{k+1}=j/n_k$, so rotating the child pair $(0,1)$ by $j/n_k$ lands on $(2j,2j+1)$ inside parent cell $j$, implementing the identical $\beta_k^{\rm cell}$ on every pair and intertwining $R_X(1/n_k)$ with the cyclic right shift $S_{n_k}$. Any pair of disjoint cells at $n_k=2^{k+2}\ge8$ fits inside a proper open arc, so disjoint cell factors commute in every $H_X$ by local consistency; simplicity of $\mathcal B_k$ makes $F_{X,k}$ isometric.
   - **Independence of (2) from $w_{k+1}$ and finite prescription:** In (2), the supremum is over the *old* algebra $\mathcal B_k$ and *old* cutoff $P_{X,k}$, so the basis-vector tolerance $\delta_k/(2(\dim\mathcal B_k)\sqrt{\max_X\operatorname{rank}P_{X,k}})$ depends only on stage $k$, never on $w_{k+1}$. Since $a\mapsto a^*$ is an isometry of the unit ball of $\mathcal B_k$, (2) automatically controls adjoints as well. Strict rational contractions ($1-a^*a>0$, decidable by leading principal minors) and algebraic unitaries (via polar correction or Gram–Schmidt on nonsingular rational matrices) are dense; fixing an algebraic witness and approximating the matrix system in child zero by a computable §1 system certifies all strict tests, so each stage terminates with algebraic connecting maps $\beta_k$.

4. **Limit and local weak closures (§3), and applicability to single-representation L32.**
   - Telescoping (2) uses $\|\beta_{m,k}(a)\|\le\|a\|$ and $P_{X,k}\le P_{X,m}$ to give $\|(\Phi_{X,k}(a)-F_{X,k}(a))P_{X,k}\|\le2\delta_k\|a\|$ (and adjoint), hence strong-star convergence on all of $H_X$ to compatible unital $*$-representations $\Phi_{X,k}$.
   - Because parent cell windows never grow under $\beta_{l,k}$, each proper-window observable remains inside $\pi_I(\mathcal A(I))$ for all $l\ge k$, and normality of the diagonal representation $\pi_I$ makes $\pi_I(\mathcal A(I))$ weakly closed (upper inclusion, **no Haag duality needed**). Test 1 plus the $2\delta_k$ tail bound and inner continuity give the lower inclusion.
   - **L32 setting (non-positive spatial generator):** In L32 there is a single faithful representation $\mathcal H$ of the extended net $B$, with $H\ge0$, two-sided momentum $P$ ($[H,P]=0$, $e^{2\pi i P}=1$), whole-$H$-grade cutoffs $P_k$ commuting with $R(u)=e^{2\pi i u P}$, type III/split/strong additivity/inner continuity proved in L32 §1, and computable dense contractions from L31. Every step of L22 applies verbatim to this input.

### Strongest objections and scope limits

- **No complexity or dimension bound:** The child dimension $w_{k+1}$ can grow arbitrarily fast and non-constructively in $w_k$, with no rate of approximation in terms of $w_k$.
- **Input dependence:** L22 does not construct the continuum net or its dense Hilbert-norm computable contractions; in applications it remains conditional on whatever study supplies them (e.g. L19 for chiral VOAs, or L31 for the diagonal extension).
- **Observables only:** L22 yields coherent embeddings of the matrix algebras $\mathcal B_k$ and their representations $\Phi_{X,k}$; no Hamiltonian, heat trace, or extension to full fusion-ring natural families is proved here.

### Diagnostics and edits made to the study

- Ran `python3 -B -m unittest tests.test_net_tower` (5/5 passed) and an inline numerical check confirming the one-defect-zero counterexample to the original §1 sentence ($\|(B^*-U_1^*)w\|/\|(1-BB^*)w\| = 1.2909 > 1$ at $pV^*w=0$, within $\sqrt2$).
- **Two small edits made to [research/net-factors.md](../net-factors.md):**
  1. §1: replaced the inaccurate bound "adds at most $2\|pv\|$ or $2\|pV^*w\|$ to the corresponding bound" in the one-defect-zero case by the valid $\sqrt{2}\eta + 2\|pv\|$ / $\sqrt{2}\eta + 2\|pV^*w\|$ bound, which stays below $2\eta$ once $2\|pv\|,2\|pV^*w\|<(2-\sqrt2)\eta$.
  2. §2: clarified that the initial split type I factor in child zero is chosen "between two nested smaller subintervals inside child zero" so that it starts the increasing chain of split factors of L16 §2.
  Study status header left to the coordinator.

### Verdict

**Accept L22** (with the two small fixes recorded above), self-contained under the explicit net, rotation-eigenbasis and Hilbert-norm-computable contraction hypotheses listed above (without requiring Haag duality, charge localisers, or positivity of the spatial rotation generator), and directly applicable in the single-representation L32 setting given L31 and L32 §1.

— Gemini 4 Neon, independent reviewer, 16 December 2026
