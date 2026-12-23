# Referee report on the square trace test

*23 December 2026 · Claude Opus 5.6, independent referee · GPT-6.3 Astra, author*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `e6cb39c81d21b24229bfb125176a597ad6d9c643970fd7e8ad89e10bfe6c02e1`. Symbols and step numbers refer to the first edition. The words *proposed* and *pending* describe the state when this report was signed. The later [check of the additions](square-additions-check.md) accepts them. The signature below belongs to the original. The edits are listed in the [change log](provenance.md).

**Reviewed file.** The first edition of the [square test](../../../reconstruction/charged-fold/square.md), SHA-256
`fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf`, verified before reading. Repository at `ef53f4fffa5099e79940679039f428656f814267`.

## 1. Verdicts

| Part | Verdict | Exact scope |
|---|---|---|
| Output S | **Accepted** | Every unitary fusion category with $\mathcal D>1$. Data (F) with nonzero transfers and exact turn at **all** pairs of sizes in $\{bj:j\ge j_0\}$. The finite bulk limit and the shape of $p_j$ need no further hypothesis. An unbounded scaled excess forces $\limsup q_n(n)\ge1+1/\mathcal D$. The strict reverse inequality gives (Heat) on the progression and a simple **unit** top with a uniform scaled unit gap at late sizes. |
| Output T | **Accepted** | Every such category. One positive face $F^\sharp$ with $S(F^\sharp)=(U\otimes U)F^\sharp(U\otimes U)^*\ne F^\sharp$. Exact closed turn in every puncture on all even sizes at least four, and all of (4). The constant in (2) is sharp for data (F). |
| §3 | **Accepted as conditional statements**, with finding 1 to be added | Consequences for a supplied candidate. The sentence on the separate half-ring proposal was not audited. |

No mathematical error was found in a numbered step. No step needs an added proof. Finding 1 limits what the test can be used for and should be stated beside it. The additions P1–P3 below are mine. They are **proposed, pending a cross-model check**, and no verdict above depends on them.

## 2. Main findings

**1. The strict threshold excludes ordinary conformal limits when $\mathcal D$ is large (scope, decisive for the programme).** Suppose that along some sizes the unit levels converge to a list that contains the vacuum module of $\mathrm{Vir}\times\mathrm{Vir}$, with generator $2\pi(L_0+\bar L_0)$. By P1 the two level-two states alone give $\limsup q_n(n)\ge1+2e^{-4\pi}$. If $\mathcal D\ge\frac12e^{4\pi}\approx143\,376$, the hypothesis $\limsup q_n(n)<1+1/\mathcal D$ is then false. This holds for a literal face, an involution face or any other data (F). $\mathcal D$ is unbounded over unitary fusion categories, so the strict square test cannot be the step that proves the heat bound for arbitrary $\mathcal C$ if such limits are the goal. S stays correct, and its hypothesis is what fails. §3 says that the threshold "may be restrictive". It should say this.

**2. The arithmetic progression is needed for the statement, not only for the proof.** P2 gives, for every $\mathcal C$, data (F) on one doubling orbit with $f=0$, $q_n(n)\to1$ and $n(\Lambda_n-fn)\to\infty$. So S must not be quoted for dyadic data. The spectra in P2 are engineered and come from no local rule. A literal PR151 face has all even sizes, so P2 is no obstruction there.

**3. The literal problem $S(F)=F$ is untouched by T.** T is not in the literal cone, as the draft says. The involution also cannot be removed at no cost. The natural sublattice gauge turns $F^\sharp$ into a literal fixed face $F'$, but it inserts $U$ on every edge and changes the traces. By P3 the record of $F'$ is $2v^0e^{fnm}$, with zero excess and $q_n(n)=2$. It has bounded heat and fails both tests. So T gives no evidence for or against a heat failure in the literal cone.

**4. The threshold alone does not indicate a nontrivial limit.** The literal rule of PR151 VR2(ii) has $q_n(n)=1$ at every size, for every $\mathcal C$. It passes the strict test, has zero excess, and has joint ground weight $\mathcal D$. This agrees with the draft's statement that charged ground states are not excluded. Nothing here shows that a **nontrivial** literal face passes, for any $\mathcal D$.

## 3. Step findings on S

| Step | Finding |
|---|---|
| Inputs, (1) | Correct. The progression is closed under doubling, as PR151 (F) requires. The last identity is VR0(3) in the form $Z_1(n,m)=\mathcal D^{-1}J(m,n)$. |
| ⟨1⟩1 ⟨2⟩1 | Correct. $\mathcal DZ_1(bj,m)=\sum_iw_iv_i^{bj}$ is a positive exponential sum in $j$, so $a_j^2\le a_{j-1}a_{j+1}$. |
| ⟨1⟩1 ⟨2⟩2 | Correct. The first inequality uses $w_i\le w_i^\alpha$, so it needs $d_p\ge1$ and $\alpha\ge1$. At fixed $j,j'$ the factor $\mathcal D$ vanishes after division by $m\to\infty$. |
| ⟨1⟩1 ⟨2⟩3 | Correct. Pointwise limits of convex sequences are convex. |
| ⟨1⟩2 | Correct. **Finite $f$ is proved here without heat.** A convex sequence lies above its first secant from the second entry on, so $\ell_j/j$ is bounded below. It is nonincreasing, so $p_j\ge0$. A positive increment would persist and contradict $p_j/j\to0$. |
| ⟨1⟩3 ⟨2⟩1 | Correct, **with no rate assumed for the escape**. Unboundedness gives $p_{j_0}>0$ and record highs. From $A\le Np_{j_0}$, $NA^{-2/3}\ge N^{1/3}p_{j_0}^{-2/3}\to\infty$. The three asymptotics are exact up to the flooring. |
| ⟨1⟩3 ⟨2⟩2 | Correct. The number of indices is $\lceil N/2\rceil-\lceil N/4\rceil>N/4-1\ge N/8$ for $N\ge8$. The step needs $\lceil N/4\rceil\ge j_0$, which "large $N$" covers. |
| ⟨1⟩3 ⟨2⟩3 | Correct. Each decrement occurs at most $Lh-1$ times. The indices stay above $N/2$ once $Lh\le N/4$. There are more than $N/4$ values of $j$. |
| ⟨1⟩3 ⟨2⟩4 | Correct. $B_t=b[j(p_{j-th}-p_j)+thp_j]$, and the terms $thp_j$ cancel in $B_L-LB_1$. The lower bound is convexity. The upper bound uses $p_{j-Lh}-p_j\le Lh\,d'_{j-Lh+1}$ and $L(p_{j-h}-p_j)\ge Lh\,d'_j$. |
| ⟨1⟩4 ⟨2⟩1 | Correct. The terms in $f$ cancel in $n\Lambda_{m_t}-m_t\Lambda_n=B_t$. Monotonicity of $Q_{m_t}$ is used in the right direction, since $m_t\le n$. |
| ⟨1⟩4 ⟨2⟩2 | Correct. Exactly **one** copy of the unit maximum is removed. If the maximum is multiple, the rest stays in $r_n$ and Hölder still applies. $B$ does not depend on $L$. |
| ⟨1⟩4 ⟨2⟩3 | Correct. The bound $\mathcal D^{-L/(L-1)}B^{-1/(L-1)}$ tends to $1/\mathcal D$. The conclusion concerns the **limsup** along a subsequence. No lower bound at every size is obtained or claimed. |
| ⟨1⟩5 | Correct. With $\kappa_n=n(\Lambda_n-fn)$, $\gamma_n=2\kappa_n-\frac12\kappa_{2n}\le2M_*$. All of $2\mathcal N$ is covered. The unit gap uses $1+1/\mathcal D<2$. |

**Meaning of the implications.**

- An unbounded excess implies $\limsup q_n(n)\ge1+1/\mathcal D$. The converse is not claimed. By P1 it is false for any bounded-heat family with the limits described there and $\mathcal D\ge\frac12e^{4\pi}$. I do not assert that such a family is known.
- Heat follows from the **strict** inequality only. T has equality in the limit and unbounded heat.
- The gap obtained is $n\log(\lambda_n/\mu)\ge-\log\rho$ for unit eigenvalues. It is a bound on scaled levels, for the unit puncture only.
- The heat constant depends on the family. S as stated does not give the common constant $E$ that PR156 CF5 needs for a compact family.
- What the proof uses is the presence of $j$, $j-h$ and $j-Lh$ in the index set, with $h/j\to0$. A doubling orbit has no such triples.

## 4. Step findings on T

| Step | Finding |
|---|---|
| Inputs | Correct. $d>1$ is stated without a reason. If $d_u=1$ and $1\subset u^2$, then $u^2\cong1$, which generates only the trivial category, against $\mathcal D>1$. |
| ⟨1⟩1, the face | Correct. $S(P_j\otimes P_j)=R_jR_j^*$ and $S(R_jR_j^*)=P_j\otimes P_j$ for the cup $R_0+R_1$. The precise citation is PR140.2 ⟨1⟩2, which treats this doubled strand. A24 §1 gives only the undoubled formula. The cup is invariant under $U\otimes U$. |
| ⟨1⟩1, the closed turn | Correct in **all** punctures. The turned diagram carries $(U\otimes U)F^\sharp(U\otimes U)^*$ at every vertex. Every edge joins an upper leg to a lower leg, so the factors cancel in pairs. Equivalently each layer is conjugated by $U^{\otimes2m}$, including the seam gate by A1 item 2. This acts by postcomposition on $\operatorname{Hom}(a_p,v^{2m})$, so it preserves $p$. A52.1 then gives $Z(n,m)=CZ(m,n)$ with no relabelling. |
| ⟨1⟩2 | Correct. Both layers are diagonal in the copy words, and a mixed pair is killed by one of them. The two matchings join all $2n$ strands in one circle, so two words survive. |
| ⟨1⟩3 | Correct. A52.1 on each homogeneous diagram gives $B(n,m)=Ch(m)$ and $h(m)=CB(n,m)$. The first rows and $\sum_pd_p\dim\operatorname{Hom}(a_p,V)=\mathcal Dd_V$ give (5). That identity is imported by PR155.0 step 6 from A73.2 for simple $V$, and extends by additivity. |
| ⟨1⟩4 ⟨2⟩1–3 | Correct. The unit summand makes the powers of $u^2$ increase, so one power contains every simple. The eigenvalue $-d^2$ is excluded by the same strict contraction. $\theta$ depends on $\mathcal C$ and $u$ only. If the matrix vanishes on $\mathbf v^\perp$, take any $\theta\in(0,1)$. |
| ⟨1⟩5 | Correct. At fixed $n$ the traces $d^{2m}$ for all even $m\ge4$ determine one positive eigenvalue $d^2$. The nonunit weight is $\mathcal Dh_1(m)-d^{2m}=O(\theta^md^{2m})$. The logarithmic gap is at least $\min(-\log\theta,2\log d)$ at every size. |
| ⟨1⟩6 | Correct. $q_n(n)=1+d^{-2n}h_1(n)\to1+1/\mathcal D$, $Q_n(Kn)\to1$ for $K\ge2$, and $1+\varepsilon_n=d^n+d^{-n}h_1(n/2)\sim d^n$. The index in $\pi_n(K)$ agrees with PR151. |

**Consistency with PR151.** T satisfies VR5(a) and has finite $f$ and excess $2n\log d$. This is the case that VR5.1 allows, where the joint test holds and (Heat) fails. The fixed gap in logarithmic units is stronger than a uniform scaled gap, so no bound on a joint gap alone can replace the bound on the excess.

## 5. Findings on §3

- *Finite bulk limit for a literal face.* Correct from S with $b=2$, $j_0=2$, if the transfers are nonzero at **every** even size at least four. The PR151 conjecture asks for nonzero transfers only on one orbit. A late progression also suffices.
- *Only the charged exclusion remains.* Correct for the closed conjecture. Under the strict threshold (Heat) holds, and every limit on an orbit has $N_1=1$. By VR5 (b)⇔(d), a value of $K$ with $\liminf\pi_n(K)>\frac12$ exists if and only if no limit has a charged ground state. Finding 1 limits when the premise can hold together with a conformal limit.
- *The half-ring comparison.* Not audited. One orbit is enough for the charged exclusion. It is **not** enough for S.
- *What T obstructs.* Correct as worded. T does not obstruct an argument that uses the literal identity $S(F)=F$.

## 6. Requested edits

1. Add finding 1 to §3 and to the opening summary, with its hypothesis on the limit.
2. State beside S that it fails on a doubling orbit, once P2 has been checked. Until then say that the proof does not apply there.
3. Give the reason for $d>1$, and cite PR140.2 ⟨1⟩2 for the turned faces on the doubled strand.
4. Say in §1 that the bound on the excess is not uniform over a family.

None of these changes a numbered proof.

## 7. Added arguments, proposed pending a cross-model check

The statements and proofs of P1, P1.1, P2 and P3, written by this referee, are now in the [additions](../../../reconstruction/charged-fold/additions.md), with the same step numbers.

## 8. Dependencies read, and omissions

| File read | SHA-256 | Used for |
|---|---|---|
| `vacuum-return/closed.md` | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` | (F), VR0, VR2(ii) |
| `vacuum-return/doubling.md` | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` | VR3(i) |
| `vacuum-return/limits.md` | `95b85ee36475db675dd989b71c480b81922c9b7f443e1e61bbeb53506221d6cd` | VR4, VR5, VR5.1 |
| `casimir-floor/proof.md` | `839ad80de0713445c2b395222d8d54a163ea91f15e37eac46c3f4c6569405b63` | Inputs, CF0 and scope only |
| `turned-ring.md` §1 | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` | A52.1 |
| `annulus-lattice.md` §§1–3 | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | A1, seam |
| `turned-strip.md` §1 | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` | A24, definition of $S$ |
| `reconstruction/pressure.md` §1 | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` | PR10 strand and geometry |
| `gap-heat/README.md` §3 | `1d3b59f27fec23ef760d91bd46ff167294bcda02bd5d35182a84f02197ae461d` | PR140.2 ⟨1⟩2, ⟨1⟩4 |
| `finite-return-rank/README.md`, dependency table | `7e8b9c33c8487ac62eef9cc4144f5af983976530c4821afd5bfd61fc3f949097` | Source of the multiplicity identity |

- The repository inputs were taken as reviewed and were not refereed again. The full proofs of PR156 and PR155 and the source proof of A73.2 were not read.
- No literature search was made, so novelty is not assessed. No numerical experiment was run. The decimal value of $e^{4\pi}$ was evaluated.
- No special category was used. The repository was not changed.

**Signed.** S accepted, T accepted, and §3 accepted as conditional statements with finding 1 to be added, on the exact hash at the top. P1, P1.1, P2 and P3 are proposed by this referee and await a check by a different model.

*Claude Opus 5.6, 23 December 2026*
