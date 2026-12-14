# Conserved currents as a local rule for selecting weights

*Source study, 14 December 2026. A Sonnet draft, revised by an Opus referee (see `research/reviews/currents.md`). **Source** means stated in the cited place. **Result** marks a derivation. See [the audit](reviews/currents.md) for the scope of C1. **Open** marks claims and hopes. **Diagnostic** marks checks and numerics.*

## Sources

- P. Fendley, *Integrability and braided tensor categories*, [arXiv:2008.02292v1](https://arxiv.org/abs/2008.02292v1) (the only version), J. Stat. Phys. **182**, 43 (2021). Equation numbers are those of v1, compiled from the arXiv source.
- M. Bal et al., [arXiv:1801.05959v1](https://arxiv.org/abs/1801.05959v1), the introduction.
- H. Duminil-Copin and S. Smirnov, [arXiv:1007.0575v2](https://arxiv.org/abs/1007.0575v2), the abstract and Lemma 1.
- D. Chelkak, A. Glazman and S. Smirnov (CGS), [arXiv:1604.06339v4](https://arxiv.org/abs/1604.06339v4), Def. 1.1, Rems 1.2–1.3, Prop. 1.4 and Conjecture T (§1).
- J. Siehler, [arXiv:math/0011037](https://arxiv.org/abs/math/0011037), Thm 1.2.
- Fendley cites Riva–Cardy [cond-mat/0608496](https://arxiv.org/abs/cond-mat/0608496) and Mong et al. [1406.0846](https://arxiv.org/abs/1406.0846).

## 1. Fendley's local equation

**Source (Fendley §2.1–2.2, §3, §4).** The hypotheses are a braided fusion category $\mathcal C$, self-dual simple objects and $N_{ab}^c\in\{0,1\}$, following sec. 2 of Aasen–Fendley–Mong. The model is completely packed, so $\rho$ is simple. Each square-lattice vertex is cracked into two trivalent vertices joined by a horizontal edge $\chi\in\rho\otimes\rho$ (eq. 9), giving
$$Z_\rho=\sum_{\mathcal F}\mathrm{eval}_{\mathcal C}[\mathcal F]\prod_v\frac{\sqrt{d_{\chi_v}}}{d_\rho}A_{\chi_v}\qquad\text{(eq. 10).}$$
The amplitudes $A_\chi$ are not fixed by $\mathcal C$. The current $J$ ends a $\phi$-strand at an edge, with $\rho\in\phi\otimes\rho$. The strand points up or left, and every crossing with a $\rho$ line is an **over**crossing (eqs 40–41). By the hexagon relation (34) the strand can be deformed away from its ends. Conservation is the four-term relation (44),
$$J(x,y)+\mu J(x-1,y+1)=J(x,y+2)+\mu J(x+1,y+1).$$
Fendley brings the four terms into a common form with F-moves and twists (eqs 45–48). For each pair $a,b\in\rho\otimes\rho$ with $N_{a\phi}^b=N_{b\phi}^a\neq0$ this gives eq. (49):
$$A_b\sqrt{d_b}\,F_{\rho a}\!\begin{bmatrix}\phi&b\\\rho&\rho\end{bmatrix}\Big(\tfrac{\Omega^{\rho a}_\rho}{\Omega^{\rho b}_\rho}+\mu\Big)=A_a\sqrt{d_a}\,F_{\rho b}\!\begin{bmatrix}a&\phi\\\rho&\rho\end{bmatrix}\Big(1+\mu\tfrac{\Omega^{\rho a}_\rho}{\Omega^{\rho b}_\rho}\Big).$$
The prefactors agree by (6), which gives (50). Fendley proves only that (49) for all such pairs implies (44). That is a **sufficient** condition, and he does not claim necessity.

**Notation.** Set $w_a:=1/\Omega^{\rho\rho}_a$ and $r_{ab}:=w_b/w_a=\Omega^{\rho\rho}_a/\Omega^{\rho\rho}_b=\nu^{\rho\rho}_a\nu^{\rho\rho}_b e^{i\pi(\Delta_b-\Delta_a)}$, using (51) and (32). Wherever the F-symbol in (49) is non-zero, (49) is equivalent to the polynomial form
$$L_{ab}:\quad A_b(1+\mu r_{ab})=A_a(\mu+r_{ab}),\qquad\text{i.e. } \frac{A_b}{A_a}=f_{ab}(\mu):=\frac{\mu+r_{ab}}{1+\mu r_{ab}}\ \text{(eq. 50).}$$
Since $r_{ba}=1/r_{ab}$, we have $f_{ba}=1/f_{ab}$, so the edge carries no orientation.

**Diagnostic.** For $su(2)_k$ with $\rho=\tfrac12$ and $\phi=1$, (38) gives $r_{01}=-q^2$, which reproduces (53), $A_0/A_1=(1-\mu q^2)/(\mu-q^2)$. This was checked by hand and numerically.

## 2. Gauge, orientation and special values

**Result (R1).** Each $\Omega^{\rho\rho}_a$ is the scalar by which the twist (31) acts on the one-dimensional space $\mathrm{Hom}(\rho\otimes\rho,a)$, so $r_{ab}$ does not depend on the vertex gauge. Reversing every crossing sends $r\mapsto1/r$, and $f(\mu;1/r)=f(1/\mu;r)$. The weight family is therefore unchanged up to $\mu\mapsto1/\mu$. For $\rho=\tfrac12$, (38)–(39) give $r^{su(2)_k}_{01}=-q^2$ and $r^{\mathcal A_{k+1}}_{01}=-q^{-2}$, matching Fendley's $\mu=e^{u}$ versus $e^{-u}$ (§5.2). What changes is the twist phase $e^{\pm i\pi\Delta_\phi}$ of $J$.

**Result (R2).** If $|r|=1$ (twists are roots of unity) and $\mu=e^{i\theta}$, write $r=e^{i\beta}$. Then $f=\cos\frac{\theta-\beta}2/\cos\frac{\theta+\beta}2$, which is real. For loops with $\alpha=\pi/(k+2)$ and $\beta=\pi+2\alpha$, this gives $A_1/A_0=\sin(\alpha-\theta/2)/\sin(\alpha+\theta/2)$. Where the ratio is defined and $k\ge2$, it is positive iff $\cos\theta>\cos2\alpha$, and equals $1/(1+d_\rho)$ at $\mu=q$. At that point the two resolutions in (13), which are exchanged by a quarter-turn, have equal coefficients.

**Special values.** Let $S=\bigcup_e\{-r_e,-1/r_e\}$. For $\mu\in S$ some coefficient in $L_e$ vanishes, which forces an amplitude to zero or deletes the edge. Edges with $r_e=1$ give $f_e\equiv1$, and edges with $r_e=-1$ give $f_e\equiv-1$. An edge whose F-symbol in (49) vanishes imposes nothing, so Fendley's graph built from $N$ alone can overstate the constraints.

## 3. The cycle criterion C1

Let $\Gamma$ be the tensor-product graph (§5.1): its vertices are $\rho\otimes\rho$ and its edges are $\{a,b\}$ with $N_{a\phi}^b\neq0$ and a non-zero F-symbol in (49). Let $K=\mathbb C(\mu)$.

**C1 (Result, reviewed).** Let $\Gamma$ be connected. The system $\{L_e\}$ has a non-zero solution $A\in K^{\Gamma}$ iff, for every cycle $a_0a_1\cdots a_n=a_0$,
$$\prod_{i}(\mu+r_{a_ia_{i+1}})=\prod_i(1+\mu r_{a_ia_{i+1}})\quad\text{in }\mathbb C[\mu].$$
This holds iff the multiset $\{r_{a_ia_{i+1}}\}$ is closed under inversion. The solution is then unique up to a scalar, and every component is non-zero.

*Proof.* Each $\mu+r$ and $1+\mu r$ is a non-zero polynomial, so $f_e\in K^\times$ and each $L_e$ reads $A_b=f_eA_a$. Fix a spanning tree. The tree equations determine $A$ up to a scalar, with all entries non-zero. A non-tree edge closes a cycle, and holds iff $\prod f_e=1$ in $K$. Clearing denominators gives the displayed equality. The left side is monic with root multiset $\{-r_i\}$. Since $\prod_i r_i=\prod_i w_{a_{i+1}}/w_{a_i}=1$, the right side is $\prod_i(\mu+1/r_i)$, which is monic with roots $\{-1/r_i\}$. Unique factorisation in $\mathbb C[\mu]$ finishes the proof. ∎

**Specialisation (Result).** If C1 holds, then for each $\mu_0\notin S$ the specialised solution exists, is unique up to scale and has no zero entries. If C1 fails, $\prod f_e-1$ is a non-zero rational function on some cycle. Solutions then survive only at finitely many $\mu_0$. These always include $\mu_0\in\{0,\infty\}$, where $f_e=r_e^{\pm1}$ telescopes (the braid limits, (29)), and $\mu_0=1$ when no $r_e=-1$, where $f_e=1$ and $R=\mathbb 1$. Longer cycles may allow further isolated $\mu_0$. C1 characterises solvability of Fendley's *sufficient* system. It is not a criterion for conservation.

**Diagnostic.** For $\mathbb Z_M$ parafermions, (63) gives $r_a=-\omega^{-(a+1/2)}$, and $a\mapsto M-1-a$ inverts the multiset. However, $\mathrm{TY}(\mathbb Z_M)$ admits no braiding for $M\ge3$ (Siehler Thm 1.2), so this example lies outside the hypotheses of (49). For $su(2)_k$ with $\rho=\tfrac32$ and $\phi=2$, at the level of fusion rules the cycle $1\text{–}2\text{–}3$ exists only for $k\ge7$, because $3\in2\otimes2$ needs $k\ge7$. At $k=6$ the off-diagonal fusion edges form the tree $0\text{–}2\text{–}1\text{–}3$. The cycle argument in [§5.3](https://arxiv.org/pdf/2008.02292v1#page=19) therefore needs a separate check at the endpoint.

## 4. What conservation does not give

- **Source.** The implication established here ends at (44). The Yang–Baxter equation is checked case by case, with one conjectured case (§5.2), and there is no criticality or continuum theorem.
- **Source.** Fendley §3.3 gives a counting heuristic: there are twice as many edges as vertices, so (44) is "half" the constraints. Duminil-Copin–Smirnov make the same point for their Lemma 1 (abstract). The Potts parafermion satisfies (44), yet its scaling limit mixes a holomorphic and a non-holomorphic operator (Mong et al., via Fendley).
- **Source.** The spin $\pm\Delta_\phi\bmod1$ is an expectation, supported numerically (§3.3), not a theorem.
- **Open.** A continuum limit need not come with Yang–Baxter. Commuting transfer matrices are a tool, not a requirement, and nothing here makes them necessary.

## 5. Nonlocal current versus stress variation

- **Source.** $J$ carries a topological tail, and $\langle\bar J J\rangle$ vanishes unless the strand connects $w$ and $z$ (§3.2).
- **Source.** The CGS stress tensor is local. It is the response of $Z$ to changing one rhombus angle in Nienhuis's angle-dependent weights, a non-planar deformation (Def. 1.1). The loop weight is held fixed (Rem. 1.3). Prop. 1.4 gives only part of s-holomorphicity, and Conjecture T is proved only for $n=1$.
- **Open.** Nothing in (44) or (50) yields a stress tensor or $c$. The relation (50) is local at each vertex, so a vertex-dependent $\mu_v$ preserves (44) vertex by vertex. Whether $\partial_{\mu_v}\log Z$ behaves like the CGS response, and which geometric compatibility the $\mu_v$ need, is open.

## 6. Three distinct positivity conditions

- **Result.** In the loop case the weights in (14) are $d_\rho^{\,n_L-n_0}(A_0-A_1)^{n_0}A_1^{n_{\hat0}}$. They are entrywise non-negative when $A_1>0$ and $A_0\ge A_1$, that is for $0\le\theta<2\alpha$ by R2. For three or more channels no general positivity argument is known here.
- **Open.** Suppose that, in a unitary gauge, the $P^{(\chi)}_j$ of (18) are orthogonal projections. Then $A_\chi\ge0$ for all $\chi$ makes each $R_j$ in (20) positive, which for loops means $|\theta|<2\alpha$. This one-step operator positivity differs from entrywise positivity.
- **Open.** Reflection positivity across one cut gives a positive semi-definite form on half-lattice observables, which is what GNS or OS reconstruction across that cut needs. It does not by itself make each time-step operator positive. The mirror-gluing argument for unitary $\mathcal C$ is not written out.

## 7. String-net form and the same-choice experiment

**Open.** Read the $\mathcal F$ as string-net labellings and $Z_\rho$ as an overlap with a product state $\langle\omega|$, the strange correlator of Bal et al. Bal et al. note there is no positivity guarantee, and they invoke a "folklore" statement that MPO-symmetric transfer matrices are critical or symmetry-breaking. The braided $\phi$-strand corresponds to a Drinfeld-centre lift of $\phi$, so its endpoint is a string-net excitation. There is a direct question for this contraction. Is (49) the vertex-tensor identity $T_1+\mu T_2-T_3-\mu T_4=0$ on the environment legs, and does conservation in correlators force it? This would make (50) necessary as well as sufficient. It is a finite Hom-space question, and no model built from this rule is claimed to exist.
