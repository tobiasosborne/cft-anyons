# Independent referee report on PR140

22 December 2026

Signed GPT-6.2 Sol

Repository revision **9d4ed2da81f338a269f189a9705071a78edee1b8**

Reviewed [research/reconstruction/gap-heat/README.md](../../../reconstruction/gap-heat/README.md) by Claude Opus 5.6

SHA-256 **1b4084cb1d3592c3d4a1d121864066fb74c608bd11058d88dd13945cc38253df**, matched before review and before signing.

## Verdicts

| Output | Verdict | Scope |
|---|---|---|
| PR140.1 | ACCEPTED | The two open-run bounds under (R). |
| PR140.2 | ACCEPTED | The doubled datum, all joint spectral blocks and the density restriction. |
| PR140.3 | ACCEPTED | Items 1–5 and the category dichotomy. Item 4 transfers (III) when it holds on the input. |
| PR140.4 | ACCEPTED | Each fixed bias passes (H). Gap and stated finite data are uniform in the bias, and heat is unbounded across the family. |
| PR140.5 | ACCEPTED WITH STATED REPAIR | The equivalence and joint count pass as written. The second-unit-level corollary needs the cutoff repair in finding 1. |
| Fibonacci instances | ACCEPTED | Explicit examples on the reviewed PR14 F-A analytic inputs. The wave assertion uses equal rates. |
| Prose | ACCEPTED WITH STATED REPAIR | Qualify the introductory claims, the example heading, the cutoff and pressure interpretations, and §7 as in findings 2–7. |

## Numbered arguments

**PR140.1.** At ⟨1⟩1 / ⟨2⟩1, a fixed even power $Y^q$ contains the dual of any simple of the nonzero object $\operatorname{im}(E)^{\otimes r}$. This gives a unit vector attaining the block top on all $r$ blocks simultaneously. At ⟨2⟩2 and ⟨2⟩QED the omitted bond count is $2(rc+q)-r(2c-1)=r+2q$, with the seam counted once. Each omitted bond has norm at most $J$, including after the unitary seam bend. Take the large even $r$ limit with $c,q$ fixed. The terms $qf/r$, $K/((rc+q)r)$ and $2qJ/r$ vanish for either sign of $f$. At ⟨1⟩2–4 a proper run with $c\ge1$ has $c$ internal $A$ bonds and $c-1+r'$ internal $B$ bonds, where the $r'$ unpaired end strands give the extra $B$ bonds. This includes length $2n-1$, with $c=n-1$ and $r'=1$. At $c=0$ the possibilities are a singleton or two strands joined by one $B$ bond. The energy over $mf/2$ is at most $(1+r')J-r'f/2\le3J+|f|$ in the first case, and the two short cases obey the same bound. The $B$ count differs from $m/2$ by $r'/2-1$, $-1/2$ or $0$, respectively. Both inequalities give ⟨1⟩QED.

**PR140.2.** At ⟨1⟩1 the cross terms of each zigzag vanish by the orthogonal inclusions, and the two diagonal zigzags sum to $1_{u^\sharp}$. Both rotated cups are the same direct-sum cup. The left and right cup traces evaluate the sum of the standard traces of the two diagonal blocks, so the cup is standard, with squared norm $2d$. The first copy of $uu$ retains the unit and generates. At ⟨1⟩2 the middle two projections of the A24 turn select $R_a$ at the input and $R_b^*$ at the output, giving $(1\otimes R_b^*)(R_a\otimes1)=R_aR_b^*$ in that order. With the embedded $X$ the middle-leg restrictions are $(1\otimes\iota_1^*)R^\sharp=(\iota_1\otimes1)R$ and $R^{\sharp*}(\iota_1\otimes1)=R^*(1\otimes\iota_1^*)$. The two remaining inclusions on each side give $S(X)_{(1)}$. At ⟨1⟩3 the turn of $\Sigma$ is $vv^*$ for $v=R_1-R_2$, with $v^*R^\sharp=d-d=0$. Thus $S^\sharp(A^\sharp)$ is positive and annihilates the total cup. The turned $B^\sharp$ is a real linear combination of Hermitian operators. The opposite turn agrees on the generators by the A24 inverse formula and Hermiticity before and after the turn.

At ⟨1⟩4 / ⟨2⟩1 the bend transports the inclusions on the moved word by A1 (T) and half-braiding naturality, so the seam bond has the same type restrictions as an interior bond. The cyclic counts at ⟨2⟩QED give $\mu(2n-2k)-2\mu n=-2\mu k$. At ⟨1⟩5 / ⟨2⟩1 the constant strings give exactly $L_{z,n}$ and $nx$. At ⟨2⟩2 and ⟨2⟩QED each unequal cyclic pair ends one run. A cut at such a break exposes every run as an ordinary word with its inherited $A/B$ labels. A1 permits a cut at a strand boundary, so this also covers a run through the original seam. The word order bounds pass by the recut representation. Summing them uses $\sum m_i=2n$, $|x|\le|f|+1$ and the penalty $2\mu=3J+|f|+2$ per run, giving $nf-k$ with $k\ge2$.

At ⟨1⟩6 and ⟨1⟩QED the all-one block attains the old joint maximum. All-two is at most $nf$ and mixed is strictly below it. The centred all-two level is $a_n+n^2(f-x)$ in every puncture and the mixed levels are at least $a_n+nk$. On all-one the boundary density contributes a scalar $+\mu$ and the average of the two internal terms a scalar $-\mu$. These cancel bond by bond. The new density is one fixed Hermitian two-cell word translated by cells. The subtraction is the old unit top and the time scale remains $n$ in every puncture.

**PR140.3.** At ⟨1⟩1, $d=1$ would make $u$ invertible and $Y=1$. The fusion matrix for the generating, self-dual $Y$ is symmetric by reciprocity and primitive by generation and the unit summand. Its Perron projection has unit-to-unit entry $1/\mathcal D$, giving the stated exponential multiplicity including its prefactor. At ⟨1⟩2 / ⟨2⟩1 hold $T=bn$ fixed as the auxiliary even $l$ tends to infinity. The root comparison with $F_1(l,T)\ge e^{T\Lambda_l}$ gives $W(n,T)\ge\mathcal D e^{nfT}$. At ⟨2⟩2 and ⟨2⟩QED, writing $Z_W(n,b)=e^{-bn\Lambda_n}W(n,bn)$, the unique weight-one vacuum and the joint gap give $Z_W(n,b)\le 1+e^{-(b-1)g}\sup_nZ_W(n,1)$. Choose one large $b$ with this at most $\sqrt{\mathcal D}$. Comparison with $\mathcal D e^{-ba_n}$ gives $a_n\ge \log\mathcal D/(2b)$. Together with $0\le a_n\le K$, this verifies at ⟨1⟩3 both the eventual joint gap and simple *unit* zero, and the exponential unit heat lower bound.

At ⟨1⟩4 / ⟨2⟩1 use the original heat bound at $b$ and $b/2$ for the all-one blocks. At ⟨2⟩2 and ⟨2⟩QED the initial type and the set of change edges determine a string, so $2\binom{2l}k$ is an upper bound. The mixed correction divided by $e^{lfT}N_l$ is at most $2[(1+e^{-bn})^{2l}-1]$, tending to zero at both lengths. The all-one correction is $O(1/N_l)$ in the same units. At ⟨1⟩5 the microscopic time is $bn$ at both lengths and the bulk exponent cancels. The remaining ratio has limit $(1/\mathcal D)/(\mathcal D/\mathcal D^2)=1$.

At ⟨1⟩6 every $Fz$ has a simple summand in $Y^n$ eventually, so each puncture gets the all-two level at most $K$. T-B applies afresh to the doubled datum for (II). On the unchanged unit ground each density and the common subtraction intertwine under the all-one inclusion. This gives exact agreement of both vacuum outputs in (III), with the original parameters. At ⟨1⟩7 the restricted heat density commutes with the type projection $e$ because the full heat state is invariant under conjugation by the represented local unitary $2e-1$. The ground density is supported on $e$. For fixed $0<\epsilon<1$ Hölder bounds the mixed trace by $(\operatorname{Tr}eR_n)^{1-\epsilon}$. With $M_n=\sum_z\dim K_{z,n}$, the probability of $e$ is at most
$$
 \frac{O(1)}{e^{-bK}N_n}+2[(1+e^{-bn})^{2n}-1].
$$
Indeed, the centred mixed contribution is at most $2e^{-ba_n}M_n[(1+e^{-bn})^{2n}-1]$, and the all-two contribution is $e^{-ba_n}M_n$. The size limit is zero before the $\epsilon$ limit. At ⟨1⟩QED, given any (R), (G) datum, it either already violates (H) or is an input to the doubling. The dichotomy does not assert existence of (G) in each category.

**PR140.4.** At ⟨1⟩1 all added levels are at least $a_n$ uniformly in the bias, so the same gap and threshold work. At ⟨1⟩2 the first block is bounded at any fixed $b>0$. For fixed $x<f$ the contribution $N_ne^{-ba_n-bn^2(f-x)}$ vanishes. The bound $N_n\le d_Y^n$ follows from the dimension decomposition of $Y^n$. The mixed bound is uniform in $x$ and vanishes at fixed $b>\log d_Y$, by $(1+y)^{2n}-1\le 2ny e^{2ny}$ with $y=e^{-bn}$. At ⟨1⟩3, given any target heat and size threshold, first choose one sufficiently large even $n$ for which $N_ne^{-bK}$ exceeds the target. Then take $x$ sufficiently close to $f$ for that fixed $n$. This proves the asserted limit of the supremum. At ⟨1⟩QED the bounds on the two generators and on the density follow from (2) and the bounded interval for $x$. A single heat constant for the family does not enter the proof.

**PR140.5.** At ⟨1⟩1 the slopes of $\phi_T$ on the even lattice are increasing. A slope exceeding the linear upper growth bound would force every later slope to exceed it. The finite slope limit equals $\lim\phi_T(n)/n$ by averaging the differences. Summing slopes gives the first inequality of (3). The root monotonicity of the unit spatial trace gives $u(T)\le(\phi_T(l)-\log\mathcal D)/l$ and hence the second. The geometric size threshold from T-A is independent of the fixed $T$, and the common top bound gives nonnegativity. At ⟨1⟩2 the two-sided comparison uses $F_1\le W\le\mathcal D^2F_1$. The sign of $\beta a_n$ in (4) follows from subtracting the bulk line instead of the vacuum top. At ⟨1⟩3 choose an even $m$ in $[T/(2b_*),T/b_*]$ for every sufficiently large $T$. Then $u(T)\le \log(\mathcal D^2 C_*e^{2b_*K})/m=O(T^{-1})$. At ⟨1⟩4 the ordinary joint count through $E$ is bounded by $e^{b_* E}C_*\sum_zd_z$, so every admissible sequence has the required unit count.

At ⟨1⟩5 / ⟨2⟩1 fix $b$ and then choose the single $\lambda$ large enough to give the contraction. At common $T=bn$, the growth in $\phi_T$ is at most $(n-m)C_0/T\le C_0/b$. The lower size has aspect $\beta\in[b\lambda,b\rho\lambda]$. Its counted levels contribute at most $Me^{b\rho\lambda K}$ and its tail is bounded by $e^{-\epsilon b(\lambda-1)}Q_m$. This gives (5) with the stated constants. At ⟨2⟩2 the largest mesh point $m\le n/\lambda$ satisfies $m>n/(\rho\lambda)$ from its successor, and $m\le n/2$. Choose the starting index beyond the T-A and T-B thresholds and large enough that $bn\ge T_0$ throughout the induction. Every recursive reference at $n=m_j$ is to an earlier mesh point. This bounds all $Q_{m_j}$ from finitely many initial values. At ⟨2⟩QED use the same choice at arbitrary late even $n$, with $e^{-ba_n}\le1$. The count of unit levels suffices because the unit trace controls $W$ by T-A. The proof uses a fixed-microscopic-time thermodynamic pressure bound and one sparse count, with no heat estimate assumed in this direction. The main equivalence at ⟨1⟩QED follows. The last sentence needs finding 1.

## Findings and repairs

1. **Gap, PR140.5 ⟨1⟩QED, second-unit-level corollary.** The count in (N) includes equality. An arbitrary multiplicity can sit at the stated threshold $a_m+\epsilon$. Replace the last sentence of the proof with the argument below. The corollary itself stands.
2. **Wording, introduction and PR140.3 ⟨1⟩2–3, ⟨1⟩6–7.** Call $a_n/n$ a finite-size energy gain. The construction uses only the bounded finite-size gain and its positive lower limit. Replace “other tests intact” with the actual retained statements, making (III) conditional on the seed and identifying the puncture conclusion as bounded bottom energies. State failure of (I) for the iterated limit and use “at most” for the mixed heat estimate in ⟨1⟩7.
3. **Wording, §4 instances and PR140.3 ⟨1⟩QED.** The Fibonacci examples are explicit applications on the PR14 analytic inputs. Use that description in the heading. The spectral claim uses the reviewed single-layer A48.2, A53.2 and A56.1 comparisons. The wave claim uses R63.1 as reviewed, including its scope correction and rate transfer. No extra (G) or (H) assumption on the Fibonacci family is needed once those inputs are taken. In the PR15 comparison specify one extra vector **in the unit puncture**. Its all-unit string has multiplicity $\dim\operatorname{Hom}(Fz,1)$ at puncture $z$.
4. **Wording, §6 comparison after PR140.5 ⟨1⟩QED.** G1 is the full even-schedule ordinary joint count and needs no pressure hypothesis. Its $L_n^\circ\to2a$ assertion presupposes $a_n\to a$. The new test works on any mesh with bounded successive ratios. The example rules out a general count-only implication at cutoffs bounded by $a_n-\eta$ for a fixed $\eta>0$. It fails (P) as well, so it leaves open a sub-bulk cutoff used together with (P).
5. **Wording, §6 pressure definition and interpretation after PR140.5 ⟨1⟩QED.** The excess thermodynamic free energy density is $-u(T)/T$. The flat block proves residual entropy at the bulk energy in the precise sense $u^\sharp(T)\ge\log d_Y$ for every $T>0$, from $W^\sharp(n,T)\ge N_ne^{nfT}$. If (G) and (P) hold and (H) fails, the number of unit levels in $[g,a_m+\epsilon]$ is unbounded along every bounded-ratio even sequence for every $\epsilon>0$.
6. **Wording, §7 vacuum access and PR140.3 ⟨1⟩6.** The spectral bound on the mixed strings and exact orthogonality of the flat block to proper-arc outputs are distinct facts. The latter follows from the complementary-strand projection argument below. The term “hidden” here describes that finite-volume obstruction. PR137 assumes joint heat growth and cannot supply its reachable-space theorem for this doubled chain.
7. **Wording, §7 selection and failed approach, PR140.5 ⟨1⟩QED.** Present (P) and (N) as one way of establishing (H). G1 or a direct heat bound are available. The study leaves the possible redundancy of (P) open. The comparison with PR140.3 establishes that convexity and the gap do not force a bounded count at the flat level. The simple-strand and redundancy questions are open in the study.

### Repair for finding 1

**Inputs.** The full even schedule, (R), (P), $\epsilon>0$, and the even bounded-ratio sequence in the corollary. Its second unit eigenvalue, with multiplicity, is at least $a_m+\epsilon$ at each sampled size (pad a missing second eigenvalue by $+\infty$). **Output.** (H) on all late even rings.

**⟨1⟩1.** (N) holds with margin $\epsilon/2$ and $M=1$.

**Proof.** Each sampled cutoff $a_m+\epsilon/2$ is strictly less than the second unit eigenvalue.

**⟨1⟩2. QED.** (H) holds.

**Proof.** Apply PR140.5 ⟨1⟩5 to ⟨1⟩1 and (P).

### Proper-arc justification for finding 6

**Inputs.** The all-one ground of PR140.3, a fixed proper arc $J$, and a local operator $O$ supported there. **Output.** The all-two component of $O\Omega_n$ vanishes at all sufficiently large $n$.

**⟨1⟩1.** Choose a strand in a cell contained in the interior of the complementary arc. Its type-one projection $p$ satisfies $pO\Omega_n=O\Omega_n$.

**Proof.** The positive-length complement contains such a cell for large $n$. A2 locality gives $pO=Op$, and the all-one ground has $p\Omega_n=\Omega_n$. The same conclusion holds for an arc-supported insertion that intertwines the exterior projection.

**⟨1⟩2. QED.** The all-two projection kills $O\Omega_n$.

**Proof.** The all-two projection is orthogonal to $p$, so apply ⟨1⟩1.

## Sources and scope checked

- PR10 T-A and T-B use only the reflected datum on the full late even schedule. T-C uses both strict tests, with the first alone giving gap and heat via its ⟨1⟩1–2. The second compares equal microscopic times. The cited PR49 steps derive convexity, root monotonicity and $a_n\ge0$ directly from T-A and T-B. The mesh purity hypothesis of PR49's later steps is unused. [PR10](../../../reconstruction/pressure.md) · [PR49 §2](../../../reconstruction/variational-selection.md#2-testing-the-cylinders-on-a-mesh-of-circumferences)
- PR129 S1 as a whole assumes (G), but its ⟨1⟩3 / ⟨2⟩1 uses only (H), T-A and T-B and the power comparison of T-C ⟨1⟩2. T-A bounds the weighted heat at the seed aspect by $\mathcal D^2$ times the unit heat. The power comparison extends it to each smaller fixed aspect and positivity handles larger aspects. There is no invocation of the two strict tests for this extension. PR130 G1 gives the comparison in finding 4 independently of (P) or PR140. [PR129 §1](../../../reconstruction/rg/scale.md#1-a-lower-heat-bound-and-a-nontriviality-test) · [PR130 G1](../../../reconstruction/rg/scale-check.md#g-testing-only-finitely-many-ordered-levels-at-each-size)
- A24 fixes the direction and normalization of the turn. A1–A2 give the natural recut and disjoint word actions. A60 §1 ⟨1⟩2 applied to the identity with trivial side gives $\sum_z d_z\dim K_{z,n}=\mathcal D d_Y^n$ by additivity over simple seam summands. The other dimension identity follows by combining the unit row of A60 with $C\mathbf d=\mathcal D e_1$ of A52.1. [A24 §1](../../../turned-strip.md#1-the-cut) · [A1–A2](../../../annulus-lattice.md) · [A60 §1](../../../cup-pressure.md#1-the-weight-of-the-unit-coordinate) · [A52 §1](../../../turned-ring.md#1-changing-the-direction-of-the-trace)
- PR1 §2 uses the ordinary joint Gibbs restriction in (I), the compressed estimate in (II), and just the unit ground in (III). Bounded puncture bottoms and a simple joint gap supply only part of condition 1. PR15 X1 keeps heat through both strict tests and provides the proper-arc comparison. In PR14 F-A the finite signs factor, the two ratios multiply with fixed rescaled aspects and their strict margins apply on the full even schedule. T-C then gives (G), (H) for these seeds. At common rate $v_i=v_{\rm rate}$ the speed in (III) is $v_{\rm rate}/\lambda_0$. These imports use no step of PR140. [PR1 §2](../../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) · [PR15](../../../reconstruction/coexistence.md) · [PR14 F-A](../../../reconstruction/families.md#1-a-family-on-both-sides-of-loop-value-two) · [R63 scope](../../uniform-conformal.md) · [Rate transfer](../../diagram-rate.md)
- PR137 distinguishes bounded puncture bottoms, local charge preparation and the part reached from the vacuum. Its trace-growth assumption is joint and stronger in its formulation than a bound at a single aspect. On the reflected schedule PR129's heat extension supplies the requisite polynomial small-time logarithmic bound from (H), but the doubled example has divergent joint heat already at each fixed aspect. [PR137](../../../reconstruction/charged-recovery/README.md)

## Omissions

I used the cited reviewed results within their scopes. I did not re-prove the external crossing, pressure or Virasoro character inputs, re-review the transfer-row variant of G1, verify literature priority or the status of the open problems outside this repository, or test a simple-strand construction. No numerical diagnostics were run. The report concerns the submitted hash and the explicit repairs above.
