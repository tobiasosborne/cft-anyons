# Review of the proof idea in `research/dimer-spectrum.md`

*Referee Sonnet 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W11](../hopping.md), [W19](../fermi-bank.md), [W22](../fermi-routing.md), [W26](../hopping-spin.md) item 5 and [W27](../dimer-local.md) item 1. W28 does not yet exist. [W29](../hopping-comparison.md) and [W30](../hopping-gap.md) appeared while this was written and were read for the form of their conclusions only. Every use of W28 to W30 is a stated hypothesis. Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| Each physical penalty term acts on one slot set $J$ at a time as a sub-sum of the word operator, so it annihilates the two dimer bands for every positive coupling | **Correct** (Lemma 1), with the seam windows defined by conjugation with the bend. |
| On the dimer subspace $H_n$ is free hopping, with the NS and R orbital lattices | **Correct.** |
| Exact orbital energies, rotation phases and the Ramond offset $\frac n{2\pi}\tan\frac\pi{2n}\to\frac14$ | **Correct.** |
| The exact ground state is unique and is the NS vacuum | **Correct** under (A), (T). Also under W28's exact kernel alone (Remark 1). |
| Complement of $\mathrm{ran}\,T_n$ has scaled gap $\ge\min\{n/7,ng_n/4\pi\}$ | **Correct**, given (T). |
| $T_n$ sends every stable label to $p\ge p_0$ for large $n$ | **Correct** for $n\ge8(p_0+2)$. |
| Compressed norm convergence of the positive-time heat | **Correct**, with the explicit rate of item 6. |
| Strong convergence on labels of real time and of rotations by multiples of four sites | **Correct.** |
| Each fixed low multiplicity converges | **Correct.** The spectral projection equals $T_n\mathbf 1_{\{e\}}(K)T_n^*$ exactly for large $n$. |
| Norm convergence uniform at $t=0$, or in real time | **False as stated** and not claimed. |
| W28, W29, W30 | **Not available.** The theorem is conditional on (A) and (T). |

## What was rederived

- *Slot calculus.* Iterating W11.1 gives $U^y\iota_Jm=\iota_{J+y}C^{s}m$ with $s=\#\{j\in J\colon j\ge n-y\}$. Then $U^y\pi_kU^{-y}\iota_Jm=\iota_Jq_k^{[1+\#\{j<y\}]}m$ when $y,\dots,y+k-1\in J$ and $0$ otherwise. The word window of index $i$ is $C^{i-1}(q_k\otimes1)C^{1-i}$, which equals the plain postcomposition for $i\le p-k+1$ and is the seam window otherwise. Distinct $y\in J$ give distinct ranks, so $G_J\le G_p$ term by term. This is the precise form of the brief's phrase that the constraint acts only on fully occupied blocks, including the seam.
- *Why a single projection kills it.* $\langle\chi,G_J\chi\rangle\le\langle\chi,G_p\chi\rangle=0$ and $G_J\ge0$. Positive couplings matter only through positivity.
- *Free ground energy.* The bound $H^{\rm hop}_n\ge E_n$ was rederived for every twist $\gamma\in U(1)$, by summing positive cosines on a grid of $n$ equally spaced angles. The sum over $\frac n2$ consecutive points is $\csc\frac\pi n\cos\varphi$. Equality forces the half-integer grid and filling $p=\frac n2$. So W26 item 5(a) and (c) are reproved for the trivial puncture and W26 is not a dependency.
- *Ground state.* From $H_n\ge H^{\rm hop}_n\ge E_n$ and (T), a ground vector is a free ground vector in $D_n$. In $p=\frac n2$ the intersection of $D_n$ with $M_{n/2,1}$ is the line $\chi^+$, since $\chi^-$ has bend $-1$.
- *Ramond offset.* $E(\Omega_n^-)=-2\sum_{|j|<L}\cos\frac{2\pi j}n=-2\cot\frac\pi n$, the two zero modes at $\pm\frac\pi2$ contributing nothing. The difference from $E_n$ is $2\tan\frac\pi{2n}$, so $K_n$ offset $\frac n{2\pi}\tan\frac\pi{2n}$. It exceeds $\frac14$ and is within $\frac1{4n^2}$ of it for $n\ge16$.
- *Rotation phases.* $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$ with $e^{i\kappa n}=\gamma^{-1}$, checked for $\gamma=\pm1$. For $4\mid r$ the Fermi-point factor $e^{-i\varepsilon r\pi/2}$ is $1$ and the references have phase $1$ because $\sum\kappa=0$ for $\Omega_n^+$ and $\frac\pi2$ for $\Omega_n^-$. A hole carries the inverse phase. So $P=\sum\varepsilon|j|$, and $K\ge|P|$ term by term.
- *Stable window.* The reference occupies at most $\frac{3n}{16}+1$ modes per Fermi point within $|j|<\frac{3n}{16}$, so a stable label has $p\in[\frac n8-2,\frac{7n}8+2]$. The threshold $n\ge8(p_0+2)$ is therefore sufficient.
- *Costs.* Flipping $(\varepsilon,j)$ costs $|-2\cos\kappa|=2|\sin\frac{2\pi j}n|$ for every mode and for the two zero modes it is $0$. An unstable word costs at least $\frac n{2\pi}\sin\frac{3\pi}8>\frac n7$.
- *Heat constant.* $\sup_ss^3e^{-0.78s}=(3/0.78)^3e^{-3}=2.833$ and $\frac{2\pi^2}3\cdot2.833=18.64$. The offset error contributes $\frac t{4n^2}$. The two defects $\delta^-_n-\frac14>0$ and $\sum|j|(1-\mathrm{sinc})\ge0$ enter $E-E_n$ with opposite signs, so only their maximum matters.
- *Multiplicities.* At $E_0=1$ the NS label has two of four modes at $|j|=\frac12$, giving $\binom42=6$. The R label has one of the four modes at $|j|=1$ and exactly one of the two zero modes, since the cardinality must be even, giving $4\times2=8$. The R reference level has the two labels $\emptyset$ and both zero modes flipped. A brute-force enumeration at $n=16,32,64$ agreed.

## Changes to the brief

1. **$T_n$ is a partial isometry.** The brief and the notation make $T_n$ zero on unstable labels. So $T_n^*T_n$ is the projection onto the stable labels, tending to $1$ strongly, and $T_nT_n^*\not\to1$ in norm.
2. **Weaker hypothesis on W28.** The brief asks for the kernel statement and the empty odd kernel. The dimer reduction and every spectral item need only $\eta_p,\zeta_p\in\ker G_p$. The exact kernel and the gap enter only through (T). The exact kernel gives a second proof of ground-state uniqueness without (T) (Remark 1), by a Vandermonde argument that every slot set has non-zero amplitude and by placing windows across the seam for ranks above $p-k+1$.
3. **Small $p$.** Blocks with $p<p_0$ are automatically gapped for large $n$, since $H_n\ge-2p_0$ while $E_n\to-\infty$. So (T) is a hypothesis only for $p\ge p_0$.
4. **Sectors are not symmetry eigenspaces.** $F_n$ does not commute with the $C$-blocks, because the window operators transform by conjugation with $C$. The NS and R subspaces are invariant subspaces of $H_n$ and $U$, and no global operator separates them.
5. **Rotations by $r\not\equiv0\pmod4$** are not part of the statement. The generator $U$ has phases $-i$ and $+i$ on the two lowest R states, which differ.
6. **Split normalisation versus full space.** The theorem is stated with one $E_n$ for both sectors. The relative offset $\to\frac14$ and the gap on the complement are statements about the whole of $K_{1,n}$. A sector-by-sector statement with $E_n^\sigma$ subtracted would lose both.
7. **Heat is not uniform in $t$.** At $t=0$ the distance is $1$ because $\mathrm{ran}\,T_n^\perp\ne0$. The bound of item 6 degenerates like $t^{-2}$.

## Scripts and checks

No file in the repository was added or changed except the study and this review. Scratch scripts were not committed.

- *Levels.* Enumeration of even flips at $n=16,32,64$. Lowest levels at $n=64$ were $0$ (1), $0.25005$ (2), $0.99960$ (6), $1.24844$ (8). They match $0$, $\delta^-_{64}$, $\frac{64}\pi\sin\frac\pi{64}$ and $\delta^-_{64}+\frac{64}{2\pi}\sin\frac{2\pi}{64}$.
- *Window lemma.* A tensor-product model of $Y=\mathbb C\oplus\mathbb C^2$ on six sites, with plain translation as $U$, a random rank-one $q$ on two letters, and $p=3,4,5$. The matrix of $F_n$ on each slot set agreed with $\iota_J\sum_yq^{[\rho_J(y)]}$ to machine precision for random words. The common kernel of all cyclic windows was killed by $F_n$ for $p=4,5$. This confirms the rank $\rho_J(y)=1+\#\{j<y\}$ and the direction of the bend. It tests combinatorics only and nothing categorical.
- *Conventions and constants.* As listed in §5 of the study.

## Limits of this reading

- W29 and W30 conclude $H+F-E\ge g(1-P)$ with $P$ the projection onto the common kernel of the windows and $P=0$ below $p_0$, which is the form of (T) once W28 identifies that kernel with the dimer lines. Their hypotheses (G) rest on W28 and their proofs were not read. They state unit couplings. The study records how (T) passes to couplings $\mu_k>0$, since $H_n\ge E_n$ gives $H_n+\mu F-E_n\ge\mu(H_n+F-E_n)$ for $\mu\le1$.
- Everything is conditional on (A) and (T). The strongest concern is that W28 and W29 or W30 may deliver the penalty in a different form, for instance with penalties not given by projections on fully occupied slots, with windows absent through the seam, or with a transfer bound valid only on a subspace. Then Lemma 1 and item 4 must be revisited.
- (N) is taken from W27 item 1, itself proposed, and was not rederived here.
- The conclusion for the complement is only as good as (T). Nothing here says how large $g_n$ is.
- No lattice object other than the trivial puncture and one simple $B$ was considered.
- The identification of the lowest levels with the even Fock levels of two chiral Dirac fermions is a counting statement. No identification of $K,P$ with Virasoro generators is made, and no heat trace, net or compactification is claimed.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W31 | A fixed-range sum of positive penalties on fully occupied blocks acts slot by slot as a sub-sum of the word operator, so it kills the two dimer bands for every positive coupling. Given the kernel input of W28 and a gap off the dimer subspace from W29 or W30, the physical ring has a unique NS ground state and exact orbital energies on every stable label. The Ramond level sits at $\frac n{2\pi}\tan\frac\pi{2n}\to\frac14$ with a twofold zero-mode degeneracy. The complement has scaled gap $\ge\min\{n/7,ng_n/4\pi\}$. The compressed heat converges in norm for $t>0$, real time and rotations by multiples of four sites converge strongly on labels, and each fixed low multiplicity is attained exactly. | Trivial puncture, $n=4L\ge\max\{16,8(p_0+2),n_T\}$. Conditional on the kernel inclusion of W28, the transfer bound (T) and facts (N) of W27 item 1. Not uniform as $t\to0$, no norm convergence of real time, no comparison between different $n$, no heat trace, net or compactification. | W11, W27, W28, W29 or W30 | proposed | [study](../dimer-spectrum.md), this review |

## Second review, Opus 5.5

*15 December 2026. Independent reading by a model other than the writer. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W27](../dimer-local.md) item 1 and Lemma 1, [W28](../dimer-gap.md) §1 and items 2 to 7, [W28′](../dimer-range.md) in full, [W30](../hopping-gap.md) in full and [W29](../hopping-comparison.md) §1 to §3. Nothing in `archive/` was used. No script was run. Review status of the inputs is taken from the register and not assumed.*

### Verdict

**Accepted as a conditional result.** Lemmas 1 to 3, items 1 to 7, the table and Remarks 1 and 2 are correct under (N), (A) and (T). For one translated penalty the inputs are now discharged explicitly by the new Corollary. (N) and (A) follow from W27 and W28′ alone. (T) follows from the block gap H28 of W28 through W30, with constant gap, or through W29, with a polylogarithmic loss. Items 1 to 3 need no gap input at all.

### Single translated penalty

Sound. For $d>\sqrt2$, half-$E_8$ included, take $r=3$, and for $d=\sqrt2$ take $r=4$. These are the only cases with $d>1$ by W28′ item 2. With the list $\{q_r\}$ and coupling $\mu$ the word operator of W31 is $\mu T^{(r)}_p$ of W28′ item 7, because both sum $C^{i-1}(q_r\otimes1)C^{1-i}$ over $i\in\mathbb Z_p$ with the right bend of W11. The physical cost is the cost $F$ of W30 and contains the $V_{\rm lin}$ of W29. The projection $P$ of both W29 and W30 is $P_{\rm dim}$ with $p_0=b^2-b$, since $\mathrm{span}\{\eta_p,\zeta_p\}=\mathrm{span}\{\chi^+_p,\chi^-_p\}$, odd $p$ have zero kernel and $P=0$ below $p_0$. For W29 the commutation of $P$ with $H_n$ and $F_n$ was checked from $[\Pi_p,C]=0$ and Lemma 1. For half-$E_8$ this gives $r=3$, $b=7$, $p_0=42$.

### Repairs made in the study

1. *Form of (A).* The old text said W28 asserts $\ker G_p=\mathrm{span}\{\eta_p,\zeta_p\}$ for the W31 operator $G_p$. W28 states it for its block-split operator, not for the sum of all cyclic translates of three widths. (A) is now stated as the inclusion for every cyclic window, sourced to W28′ item 7 for $q_r$ and to W28 item 6 for the block penalties.
2. *Penalty list.* The three widths $2b,2b+1,2b+2$ are replaced by any finite list of projections of width at most $w$, with $n_1$ raised to include $w+1$. Lemma 1 is unchanged in substance. Its conjugation now names the exponent $\rho_J(y)-1$ directly.
3. *Coupling rule.* The inequality $H_n+\mu F_1-E_n\ge\mu(H_n+F_1-E_n)$ had $H_n$ where the hopping $H^{\rm hop}_n$ is meant. With $H_n$ it would count $F$ twice.
4. *Stale caveats.* Statements that W28 was in preparation, that W29 and W30 were read for form only and that Lemma 1 might need redoing are removed. The penalties of W28′, W29 and W30 are projections on fully occupied windows, the seam windows included, exactly as Lemma 1 assumes.
5. *Dependencies.* §6 now lists the inputs used. None of W11, W27, W28, W28′, W29 and W30 cites W31 or a later study, so the graph is acyclic.

### Checks

- *Sectors and twists.* $\gamma=(-1)^{p-1}\lambda=-\sigma$ for even $p$. So $\chi^+$ rides the antiperiodic grid $\mathbb Z+\frac12$ and $\chi^-$ the periodic grid. $s_\gamma u_\kappa=e^{-i\kappa}u_\kappa$ needs $e^{i\kappa n}=\gamma^{-1}$, true for both signs.
- *Mode labels.* $(+,j)$ and $(-,j')$ name the same angle only if $j'-j\equiv\frac n2$ mod $n$. Stable modes have $|j|<\frac{3n}{16}$, so labels of stable modes are unique and the reference occupations match the sign of $\cos\kappa$.
- *Small $p$.* Remark 2 is right, and for the single penalty W29 and W30 already set $P=0$ below $p_0$, so no separate step is needed.
- *Periodic zero modes.* $\Omega^-_n$ fills $j=-L+1,\dots,L$, so $\kappa=\frac\pi2$ is filled and $-\frac\pi2$ empty. Both cost $0$. A single zero-mode flip is odd and lies outside the dimer bands, which is why the R ground level is twofold and not fourfold.
- *Energies and factors.* The cost of a flip is $2|\sin\frac{2\pi j}n|$, scaled by $\frac n{4\pi}$ to $\frac n{2\pi}|\sin\frac{2\pi j}n|\to|j|$. The R offset is $\frac n{2\pi}\tan\frac\pi{2n}$, within $\frac1{4n^2}$ of $\frac14$ for $n\ge16$.
- *Spectral values.* NS values lie in $\mathbb Z$, since an even number of half-integers sums to an integer, and R values in $\frac14+\mathbb Z$. So item 5 may use $\delta\le\frac18$. The six and eight states of the table were recounted.
- *Rotation by multiples of four.* For $4\mid r$ the factor $e^{-ir\varepsilon\pi/2}$ is $1$, and $\sum\kappa=\frac\pi2$ for $\Omega^-_n$ gives phase $1$. $|2\pi r_n(x)/n-x|\le8\pi/n$ was checked for both signs of $x$.
- *Heat.* $|E-E_n|\le\max\{\frac1{4n^2},\frac{2\pi^2}{3n^2}E_0^3\}$ because the two defects have opposite signs, and $\min(E,E_n)\ge0.78E_0$.
- *Remark 1.* $F_n$ is diagonal in $J$, so $F_n\xi=0$ with all amplitudes non-zero gives $G_Jm=0$ for every $J$. At $p=\frac n2$ every rank, through the seam included, is realised by some $J$.

### Limits of this reading

- The Corollary rests on W27 item 1, W28′ items 2, 3, 5(c) and 7, W28 items 2 and 4, and W30 items 3 and 5 or the W29 Corollary. Their statements and the matching of hypotheses were checked. Their proofs were not re-proved here, apart from the kernel inclusion, which is elementary. Their review status is the one recorded in the register.
- The constants $c$ of W28′, $C_*$ of W30 and $C_1$ of W29 are not computed, so no explicit $g_n$ or $n_T$ is given.
- Nothing is claimed on $K_{1,n}\ominus\mathrm{ran}\,T_n$ beyond the lower bound of item 4, and nothing for other punctures, for $n$ not divisible by $4$ or uniformly as $t\to0$.

### Proposed revision of the register row

The status column is a recommendation. The coordinating agent sets the status.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W31 | Positive penalties on fully occupied windows, seam included, act slot by slot as sub-sums of the cyclic word operator, so they kill both dimer bands. Then the NS ground state is unique, the stable labels carry exact orbital energies and rotation phases, the Ramond level is $\frac n{2\pi}\tan\frac\pi{2n}\to\frac14$ with twofold degeneracy, the complement has scaled gap $\ge\min\{n/7,ng_n/4\pi\}$, the compressed heat converges in norm for $t>0$, and real time and rotations by multiples of four sites converge strongly on labels. For one translated penalty $q_r$, $r=3$ if $d>\sqrt2$ and $r=4$ if $d=\sqrt2$, the kernel inputs follow from W27 and W28′ and the gap follows from the block gap of W28 through W30 or W29. | Trivial puncture, $4\mid n\ge n_1$. Items 1 to 3 need only W27 and W28′ for $q_r$. Items 4 to 7 need the gap (T). Not uniform as $t\to0$, no norm convergence of real time, no comparison between different $n$. | W11, W27, W28′, W28, W29 or W30 | accepted, conditional on the inputs | [study](../dimer-spectrum.md), this review |

## Third reading, Sonnet 5.5, of the Corollary only

*15 December 2026. Sonnet 5.5 wrote the first draft of W31 and refereed it. The Corollary for one translated penalty was written by Opus 5.5, so this reading of the Corollary is by a model other than its writer. Nothing else in W31 is re-reviewed here. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the Corollary and its proof, [W27](../dimer-local.md) §2 and its Signs paragraph, [W28′](../dimer-range.md) in full, [W28](../dimer-gap.md) §§1 and 2, [W30](../hopping-gap.md) §§1 to 2 and the statements of its items 3 and 5, and [W29](../hopping-comparison.md) §§1 to 3 with its Corollary. The header of W29 changed on disk during the reading and its statements did not. The register has no row for W28 to W36. Nothing in `archive/` was used and nothing was delegated.*

### Verdict

| Part | Verdict |
|---|---|
| Item 1, (N), (A), the kernel at every even $p\ge\max(4,r)$, items 1 to 3 of W31 without a gap | **Correct** |
| Item 2, (T) for $\{q_r\}$ through W30 items 3 and 5 | **Correct**, conditional on the block gap H28 of W28 |
| Item 2, (T) through the Corollary of W29 | **Correct**, conditional on H28, with a polylogarithmic loss |
| Positive coefficient $\mu$ | **Correct** for every fixed $\mu>0$, with $g_n$ proportional to $\min\{1,\mu\}$ |
| Numbers $r=3,b=7,p_0=42$ for half-$E_8$ and $r=4,b=19,p_0=342$ for $d=\sqrt2$ | **Correct** |

The Corollary is accepted as a conditional result. It inherits the status of W28, W28′, W29 and W30.

### What was rederived

- *Word operator.* W31 puts $G_p=\mu\sum_{i\in\mathbb Z_p}C^{i-1}(q_r\otimes1)C^{1-i}$ and W28′ item 7 puts $T^{(r)}_p$ equal to the same sum with $\mu=1$, with $C$ the right bend of W11 in both. So $G_p=\mu T^{(r)}_p$. The physical cost of W31 is the cost $F$ of W30 and contains the $V_{\rm lin}$ of W29, with the seam windows included.
- *Kernel at every $p\ge r$.* The operator $F^{(r)}_p$ of W28′ is $Q^{(r)}_p$ acting on $M_p$ by postcomposition, so its kernel is $\mathrm{Hom}(1,\ker Q^{(r)}_p)=\mathrm{Hom}(1,S_p)$ by W28′ item 3. That item holds for every $l\ge r$, uses $d>\sqrt2$ only at $l=4$ for $r=3$, and does not use H28. The seam terms are $C$-conjugates of translates of $q_r$. Since $C\eta_p=\zeta_p$ and $C\zeta_p=\eta_p$, $C$ preserves $K_p$, and the seam terms kill it. So $\ker G_p=K_p$, which is $\mathrm{span}\{\eta_p,\zeta_p\}$ for even $p\ge4$ and $0$ for odd $p$. This is exactly (A) and the kernel needed by Remark 1. W28′ item 7 cites item 5(a), stated for $p\ge2b$. The one line above removes that dependence, and the study now says it.
- *Remark 1 at $p=n/2$.* For $n\ge16$ the length $p=n/2\ge8$ is at least $\max(4,r)$. Every rank $i\in\mathbb Z_p$ is realised by some slot set. For $i\le p-r+1$ take $y=i-1$ and $J=[0,y)\cup\{y,\dots,y+r-1\}$ completed by any $p-r-y$ sites above the window. For $i>p-r+1$ take $y=n-p+i-1$ and $J=[y,n-1]\cup B$ with $B\subset[0,y)$ of size $i-1$ containing $[0,y+r-n-1]$. Then $|J|=p$, the window at $y$ runs through the seam, and exactly $i-1$ elements of $J$ lie below $y$. The containment needs $y+r-n\le i-1$, which is $r\le p$. So all windows, seam included, kill the ground vector.
- *Route through W30.* W30 takes the same hopping ($t_j=-1$, $v_j=0$), the same $E_n$, the same gate $f_s=i_B^{\otimes k}q\,i_B^{*\otimes k}\otimes1$ and the same rotates, for $4\mid n\ge n_0$. Its (G) asks $T_p\ge a'(1-P_p)$ for all $p\ge p_0\ge\ell$, with $P_p$ the projection on the common kernel. W28′ item 7 gives this with $a'=ca/2$ and $p_0=\max(b^2-b,2b)=b^2-b$ for $b\ge3$, since $T^{(r)}_p\ge F^{(r)}_p$ by inclusion of terms and item 5(c) applies. Odd $p$ have $P_p=0$ and the same bound. So $P=P_{\rm dim}$.
- *Route through W29.* The ordered gap of W29 is $F^{(r)}_p\ge a'(1-\Pi_p)$ for $p\ge p_0$, with $P_p=0$ below. This is item 5(c). The operator $P_{\rm dim}$ commutes with $H^{\rm hop}_n$, because $\Pi_p$ commutes with $C$ and so with the seam unitary, and $H^{\rm hop}_n$ acts on each block $(p,\lambda)$ as the identity on the word. It commutes with $F_n$ because $F_nP_{\rm dim}=0$ by Lemma 1 and (A). On $\mathrm{ran}\,P_{\rm dim}$ one has $H_n\ge E_n$ by Lemma 2 and $F_n\ge0$. With $k_*=r$ and $m=1$ the exponent is $D=r^2+11r+1$, and $ng_n\to\infty$.
- *Coupling.* For $\mu\le1$, $H^{\rm hop}_n+\mu F_1-E_n=(1-\mu)(H^{\rm hop}_n-E_n)+\mu(H^{\rm hop}_n+F_1-E_n)\ge\mu(H^{\rm hop}_n+F_1-E_n)$ by Lemma 2. For $\mu>1$ use $F_\mu\ge F_1$.
- *Numbers.* $[3]^3=25.8>21.98$ gives $b=7$ at $k=\lfloor(b-1)/2\rfloor=3$. For $d=\sqrt2$, $k=9$ and $\sqrt2^{\,9}=22.6>21.98$ give $b=19$. Both $b^2-b$ are even.

### Changes made

One sentence in the proof of the Corollary now states the kernel directly from W28′ item 3, as above, and the header records this reading. No statement changed.

### Limits of this reading

- The gap inputs are H28 of W28 and the proofs of W29 and W30. Their proofs were read for their statements and hypotheses and not re-proved. I did read Step 9 of W28′ and re-derived the kernel and the $C$-invariance it needs. I wrote W28′ items 1 to 6 myself, and Opus wrote item 7 and the passage. So the passage to W30 has now been read by a model other than its writer, and W28′ items 1 to 6 have not been re-read in this reading.
- The constants $c$, $C_*$ and $C_1$ are not computed. No explicit $g_n$ or $n_T$ follows.
- Only $r=3$ with $d>\sqrt2$ and $r=4$ are covered. A negative or $n$-dependent coefficient is not covered. As $\mu\to0$ the gap constant tends to $0$ linearly.
- Nothing is said for other punctures or for $4\nmid n$.

## Order convention at integration

The common convention is increasing branch and then increasing deviation for the factors of a word, read left to right. At the two periodic zero modes the annihilator acts first. It removes the last occupied momentum from the reference wedge, of even length, and the creator inserts at the beginning. Hence the flipped basis word is minus the ascending wedge for the other periodic ground state. Spectra, subspaces and operator estimates do not depend on this choice.
