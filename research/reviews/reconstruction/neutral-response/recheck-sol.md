# Signed recheck of PR172

23 December 2026 · `gpt-6.2-sol` · reasoning effort `xhigh`

| File | Verified SHA-256 |
|---|---|
| [proof.md](../../../reconstruction/neutral-response/proof.md) | `991f147509def0edcf256c7f0c2262b544e14e405da5828ebab6162d628ea914` |
| [README.md](../../../reconstruction/neutral-response/README.md) | `1196512fd07d70f7bcfcff7df8675df9219c2dd4991c449211e3d07afcc4422b` |
| [provenance.md](provenance.md) | `f174cb904a2b2854690f4ba0d8ce1a58be32878c1a0dd5e7fe5b90fd507e16b3` |
| [author-check.md](author-check.md) | `45d0f51b9d2386e8c80a9a23f2a4d166aace00d191fc962921df647235318d5e` |

I recovered both original editions from the earlier review's captured reads and verified their hashes against the [signed report](review-sol.md). I compared each recovered file with the present edition. The unchanged numbered arguments agree with the original reviewed text. NR0 ⟨1⟩4 includes one new step and renumbers its successors, and NR3.1 adds three steps. The first review and the checks below cover all 49 numbered steps.

## Findings

**Minor 1. Scope the admissibility claim in NR3.1 to its constants.** The exact response identity is correct. The sentence “it meets the hypotheses of NR3(i)–(iii) exactly when” leaves $W$, $\bar\kappa$ and $E$ free. For example $W<1$ fails NR3(i) even if $\eta$ satisfies the response inequality. NR3(ii) itself is independent of $\eta$. The closing assertion about limits should specify the closed spectral record. In the first sentence of NR3.1, replace “For every $\mathcal C$” with “For every nontrivial unitary fusion category $\mathcal C$”. Replace the last three sentences of the statement with:

> The heat and finite-size hypotheses of NR3(i)–(iii) hold with $W=1$ and $\bar\kappa=E=0$. For $\delta>0$ and $\eta\in(0,1)$, the response inequalities of NR3(i) and (iii) hold exactly when $\eta\le1-\tanh(\delta/2)$. The closed record is constant, with zero generators and charged ground states.

In NR3.1 ⟨1⟩3, replace “The statement on $\eta$ follows with ⟨1⟩1, and that on the record is VR2(ii).” with:

> By ⟨1⟩1 the heat and finite-size bounds hold with $W=1$ and $\bar\kappa=E=0$. The exact response gives the stated range of $\eta$. The closed record is that of VR2(ii).

In the README's NR3.1 row, replace the statement and hypotheses cells with, respectively:

> The face of VR2(ii) has a constant closed record. It satisfies the heat and finite-size bounds with $W=1$ and $\bar\kappa=E=0$. Its response is $\tanh(\delta/2)$.

> An arbitrary nontrivial unitary fusion category. The record has zero generators, so it leaves existence with a nontrivial scaling limit open.

**Minor 2. Qualify the scope of the pressure and the reflection cuts.** README line 28 retains the blanket claim that this pressure is never the pressure under a fixed local perturbation. For $a=0$, the insertion is the identity for every $t$ and $m$. The result concerns a construction whose support and periods depend on $m$ in general. Also, proof line 108 describes the reflection cuts of the modified array but should allow the auxiliary arc cuts in NR1 ⟨1⟩1 and ⟨1⟩5. Replace the last sentence of proof line 108 with:

> For the alternating block array the spatial reflection cuts pass through block boundaries and the time cuts through insertion rows. The auxiliary strip estimates also use cuts at arc boundaries.

Replace the full first bullet of the README scope section with:

> **The original system and the modified one.** At $t=0$ the insertion is the identity. For general $t$ it acts once every $m$ periods on half of each block. The alternating block array is reflection positive at block boundaries and insertion rows. Its block periods and the support of the insertion depend on $m$. The array generally loses quarter-turn symmetry.

**Minor 3. Specify the normalized trace and both uses of orbit heat.** Both introductions say “unit trace” without its normalization. In both questions, replace “unit trace” with “normalized unit trace $\operatorname{Tr}(T_{1,m}/\lambda_m)^m$”. In proof line 7, replace the sentence about a bound on the rise with:

> Under the same trace and finite-size bounds, a uniform block response bound strictly below one excludes a sufficiently slow second level (NR3).

README line 40 mentions the existence of limits only. Orbit heat also supplies the two finite-size heat bounds uniformly at late sizes. Replace its “Where it is used” cell with:

> NR3(iii), to bound the two heat numbers uniformly at late orbit sizes and to obtain the closed spectral limits via VR4.

## Changed steps and statements

| Location | Verdict | Check |
|---|---|---|
| Proof Question and Answer | Correct after wording in finding 3 | The unit trace and $\kappa_{m/4}$ controls are now present. NR2 requires a sufficiently small second level relative to those controls and the requested window. NR3 uses a uniform strict response bound in its specified range of centers. |
| Inputs, VR4 and VR2(ii) with A1 (T) | Correct | VR4 ⟨1⟩2 identifies the extracted level lists. VR2(ii) supplies the local projection face and A1 (T) gives the arc mirror compression. |
| NR0 statement and ⟨1⟩1 | Correct | Fixing $W,\rho$ and selecting the counterexamples uses $\rho>0$. The final error margins use $\rho/2$ and no upper bound on $\rho$. The Hilbert representatives require bounded $L^2$ norms and the algebra representatives require bounded operator norms. |
| NR0 ⟨1⟩4 | Correct | The projection onto $\overline{\mathfrak M'\Omega_A}$ gives precisely the support and orthogonality properties used earlier. |
| NR0 ⟨1⟩4 ⟨2⟩1 | Correct | The closed orbit subspace reduces $\mathfrak M'$. Its projection belongs to $\mathfrak M$, fixes $\Omega_A$ and lies below every projection in $\mathfrak M$ fixing that vector. |
| NR0 ⟨1⟩4 ⟨2⟩2 | Correct | The separating projection from ⟨1⟩1(d) has $s\le e$. It kills $\eta$, so $s\eta=0$. |
| NR0 ⟨1⟩4 ⟨2⟩3 | Correct | The former ⟨2⟩2. The positive-contraction approximation of $s'$ and closedness of $P$ yield $Q_{s'}P\subset P$. |
| NR0 ⟨1⟩4 ⟨2⟩4 | Correct | The references now point to the renumbered orthogonality and cone steps. Moving $\tau$ across the pairing reduces it to zero since $s'\Omega_A=0$. The cone spans. |
| NR1 block scope | Correct after wording in finding 2 | $\mathbf E_0=1$, and $m,2m$ are periods in the two directions of the alternating array. The adjoint strip representation applies at spatial block cuts. In time the positive insertion splits into two positive square roots at its row. The time sandwich has a positive trace-power representation. The construction uses the turn of the bare faces. |
| NR1(ii) statement | Correct | The lower bound (2) uses $1-\rho>0$. The upper bound and the change-of-label estimate use $\rho>0$. The resulting $2\times2$ norm bound works for every nonnegative off-diagonal parameter $g$, even when the matrix is indefinite. These steps apply throughout $(0,1)$. NR2 still chooses $\rho\le\tfrac14$ and keeps its center bound. |
| NR1 ⟨1⟩3 ⟨2⟩1 | Correct | $\log0=-\infty$ makes the restricted-pattern limits valid even if the transfer compression vanishes. The field trace remains strictly positive. |
| NR1 ⟨1⟩4 ⟨2⟩1 | Correct | The positive original trace is bounded by the sum of turned trace norms. The absolute coefficients bound the real nonnegative turned power trace by $c_2\lambda_{m/4}^h$. The finite dimensions in $c_2$ are at the fixed size $m/4$. |
| NR1 ⟨1⟩5 ⟨2⟩3 | Correct | The estimate is immediate if $X=0$. Otherwise its positive norm allows the logarithm and the limit gives the previous $G$. |
| NR3 ⟨1⟩3 | Correct | Eventually $m$ is divisible by eight, $m\ge16$, and $m/2,m$ both lie in the doubled orbit. The same gap applies along every fixed shift. VR4 extracts the lists and its QED identifies them for the given limit and shift. The limit has exactly one level zero and its second level is at least $g$ if present. |
| NR3.1 ⟨1⟩1 | Correct | The rank-one unit projection and the ranks of the other projections are those of VR2(ii). The joint norm is one. The unit trace at the half-size is one, including throughout the stated heat-number domain. |
| NR3.1 ⟨1⟩2 | Correct | The transpose preserves the scalar compression onto the reflected all-unit word. The disjoint block expectations factor in the all-unit vector. Every positive power of $T_{1,Nm}$ is its rank-one projection, giving the stated pressure exactly. |
| NR3.1 ⟨1⟩3 | Correct after wording in finding 1 | The slope difference equals the displayed logistic difference and is at most $\tanh(\delta/2)$. The scalar contraction of NR3(iv) attains it at $t=0$ for every $r\ge0$. This gives the response condition with the heat constants specified in finding 1. |

## Guide and records

The README's opening describes the modified pressure, a half-block mark and the finite slope window. The NR0 and NR1 rows state the relevant bounds and the normalized transfer for (1). NR2.1 gives the exact compressed norms, including $e/N$. The NR3 row requires the response bound at every late orbit size for the limit conclusion. With finding 1, the NR3.1 row records the constant case and leaves nontrivial existence open.

The differentiability bullet now names the smooth intermediate bound $\log\|\mathbf M_t\|$. It leaves the kink and first-order questions open. The scope of the mark grows with $m$. The guide states a conditional unit-gap test and leaves fixed-arc separation and general phase classification open. The heat table distinguishes the unit trace, $\kappa$ bound, two heat numbers, and orbit heat. The final row assigns no heat estimate to the modified system.

The PR151 comparison correctly identifies the fourth row of the uniform tests as the neutral conclusion. The constant record has $\kappa=0$ and some charged grounds. Some puncture is absent, since $\sum_w d_w v_w^0=\mathcal D<\sum_w d_w$ for the nontrivial category. Thus the record also precludes an inference of survival in every charge. PR160 P.1 transports the heat from one orbit to late sizes. P.4 uses the joint test as well and gives the joint gap near the orbit. The J2, J3 and R2 comparison retains the supplied-face qualification. The open questions and dependency table reflect these scopes. [PR151 uniform tests](../../../reconstruction/vacuum-return/README.md#the-uniform-tests) · [PR160 P](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) · [PR160 J2, J3 and R2](../../../reconstruction/intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy)

The provenance matches the verified changes from the first edition, including the author's extension of the $\rho$ range. The author check accurately verifies the support projection and the constant-face calculation, and pins the correct first report hash. The private note, its external citations and tool history, and independent reproof of the imported results were outside this recheck. The audit concerns finite transfers and closed spectra. It leaves conformal existence and continuum reconstruction open.

## Verdicts at these hashes

| Output | Verdict |
|---|---|
| NR0 | Correct for $0<\rho<1$. |
| NR1(i) | Correct. |
| NR1(ii) | Correct for $0<\rho<1$, subject to (1). |
| NR2 | Correct. |
| NR2.1 | Correct. |
| NR3(i) | Correct. |
| NR3(ii) | Correct. |
| NR3(iii) | Correct. |
| NR3(iv) | Correct. |
| NR3.1 | Correct for the exact response and the stated heat and finite-size identities. Accept the admissibility and limit wording with the replacements in finding 1. |
| README | Accept with the quoted wording repairs in findings 1–3. |

Signed · `gpt-6.2-sol` (`xhigh`) · 23 December 2026
