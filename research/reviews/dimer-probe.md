# Review of the proof idea in `research/dimer-probe.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step, tried to break it and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W31](../dimer-spectrum.md) and its review, and [W27](../dimer-local.md) §§1 to 3. Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| $\langle Z\rangle=1$ on $\eta$, $-1$ on $\zeta$, crossing $u$ real | **Correct** at the pair $(0,1)$. Signs swap on pairs whose left letter is even. |
| $u=\mathrm{FS}^hd^{1-h}$ | **Correct in modulus.** W27 gives $u=\nu_C\nu_z^{h-1}d^{1-h}$. Equality of the two signs with the indicator is expected and not proved. |
| Compression to $\chi^+$ gives $\frac u{1+u}$, to $\chi^-$ gives $(1-u^2)^{-1/2}$ | **Correct**, read as the diagonal entry on $\chi^+$ and the off-band entry $\langle\chi^-,Z\chi^+\rangle$. The diagonal on $\chi^-$ is $-\frac u{1-u}$. |
| Other states die under heat | **Correct with a stronger rate.** The leakage has norm $\to\sqrt{2/(d^2-1)}$, not small. Against the $n^{1/4}$ normalisation one needs $b\Lambda_n-\frac14\log n\to\infty$. W30 and W29 give it, the bare (T) of W31 does not. |
| $D(R)$ as a ratio of sine products | **Correct.** |
| $C=\frac14[(1-\rho)^2+\rho|u'|^2]$ by interpolation | **Correct and exact** at every $n$, for any integer $R$ and half-integer $S'$ of equal size. |
| $\rho=e^{-i\pi\alpha}$, $|u'|\to2|\alpha|$, $C\to\pm\frac i4$ at $\alpha=\pm\frac12$ | **Correct.** Exactly $C=\pm\frac i4(2-\sec^2\frac\pi{2n})$. The earlier form $-\rho/4$ agrees. |
| $\log D(R_{1/2})$ formula and $\sqrt nD^2\to C_0$ | **Correct.** Riemann-sum and Taylor errors are $O(1/n)$. Numerically the error is $O(n^{-2})$. |
| $D(R_{\alpha+1})/D(R_\alpha)=\prod_{v=-\alpha}^\alpha|\tan\frac{\pi v}n|$ | **Correct and exact**, by an involution on the remaining factors. |
| Phase $(-1)^Le^{\pm i\pi/4}$ of $\langle R_{\pm1/2}|S\rangle$ | **Correct.** $i^{-p}(-1)^{\binom p2}=1$ and the interlacing count gives $(-1)^L$. Extended to all shifts as $(-1)^{\binom{2L-m}2}e^{i\pi\alpha/2}$. |
| $n^{1/4}$ amplitudes $\to c_\pm=\frac{\sqrt{C_0}}4e^{\pm3\pi i/4}$ up to $(-1)^L$ | **Correct.** The ratio of the two amplitudes is exactly $i$. |
| Flip relation sign $(-1)^{p-1}=-1$ | **Correct only for one order.** It is $-1$ if the annihilator acts first and $+1$ otherwise. W31 fixes an order without naming it. |

## What was rederived

- *Two-site formula.* $Z$ kills every inclusion pattern except $i_B\otimes i_B$, and sites $0,1$ carry letters $1,2$ because no site lies to their left. Only the interchange law is used, so no $F$-move appears.
- *Compression.* One dimer vector pairs letters $i,i+1$ and the other meets them in two cups. A cap on two cups is one zigzag of modulus $d^{-1}$, so $\langle P\rangle\in\{1,d^{-2}\}$ and the cross term is $u$. The leakage was computed from $Z^2=P+(\frac{1+e}{1-e})^2(1-P)$.
- *Insertion.* The coefficient of $ab$ in $\det(O+V\mathrm{diag}(a,b)W)$ gives $C=\det G$ with no Wick theorem quoted, since $\Gamma(1+aE_x)=1+an_x$. Both interpolants were checked for poles at $0$ and at infinity.
- *Phases.* Every factor $z_a-z_b=2ie^{i\pi(a+b)/n}\sin\frac{\pi(a-b)}n$ was tracked. The exponential phases sum to $e^{i\pi p\alpha/n}$. The counting $N=\#\{r_i<s_j\}$ is $\binom{p-m}2$ or $p^2-\binom{p-m}2$.
- *Ratio.* The cross factor has weights $p-|k|$, shifting $\alpha$ moves them by one, and $\sin(x+\frac\pi2)=\cos x$ turns the quotient into $p$ tangents. The pairing $v\mapsto-v-p$ removes all but $|v|\le\alpha$.
- *Constant.* The Wallis split, the harmonic sum and the integral $\int_0^{1/2}(\frac12-x)F''=-\log\frac\pi2$ were redone.

## Changes to the brief

1. **Orientation.** The off-band entry is $(-1)^{i-1}(1-u^2)^{-1/2}$ for letters $i,i+1$. The pair $(0,1)$ has $i=1$. A translated probe sees the parity of particles to its left.
2. **Leakage is order one.** Its norm tends to $\sqrt{2/(d^2-1)}$. The corollary states the extra rate needed.
3. **$C$ is exact.** No asymptotics are needed for $C$, and the closed form holds for any levels.
4. **General shifted phases** are recorded, since W39 will need them.
5. **Flip sign** depends on the order of the two zero-mode operators in W31.
6. **Notation.** The brief's $u'$ is renamed $\tau$ to avoid a clash with the crossing $u$.

## Attempts to falsify

- Brute force over all slot sets at $L=2,3,4$ matched $\det O\cdot C$ to machine precision for $\alpha=\pm\frac12,\pm\frac32$.
- At 60 digits for $L=13,16,21$ the exact $C$ and the general phase matched for $\alpha=\pm\frac12,\frac32,-\frac52$ to $10^{-56}$. Odd and even $L$ both appear.
- The constant converges to $C_0=0.7373907117661888$ with error $\approx-0.1516\,n^{-2}$. Numerically $C_0=\sqrt\pi\,G(\frac12)^2G(\frac32)^2$ to 30 digits, a Fisher–Hartwig-type cross-check that is not proved.
- A vector-space model with $B=\mathbb C^N$ confirmed the compression table, the leakage norm and the sign flip at letters $2,3$.

## Gaps and caveats

- The corollary is conditional on W31 and on a rate stronger than its (T).
- The seam pair $(n-1,0)$ is not treated. It needs the bend and would change the orientation sign.
- The identity with Barnes' function is numerical only and is not used.
- The two-point amplitude, partitions and descendants are W39 and are not claimed here.
- No categorical instance was computed.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W38 | A fixed two-site dimer probe $Z$ maps the NS ground state of the penalised ring into the R band with coefficient $(1-u^2)^{-1/2}$, plus an $O(d^{1-L})$ NS part and an order-one leakage off the dimer subspace. The orbital amplitudes are exact Cauchy determinants and the $n_0n_1$ ratio is $\frac14[(1-\rho)^2+\rho|\tau|^2]$. The overlaps with the two lowest R words are $(-1)^Le^{\pm3\pi i/4}D(2-\sec^2\frac\pi{2n})/4\sqrt{1-u^2}$, with $\sqrt nD^2\to C_0=0.7374$, so $n^{1/4}(-1)^L$ times them tends to $\frac{\sqrt{C_0}}4e^{\pm3\pi i/4}$. | Trivial puncture, $n=4L\ge16$, probe at the ordered pair $(0,1)$. Exact items need W11 and W27 item 1. The heat corollary needs W31 and $b\Lambda_n-\frac14\log n\to\infty$. No field operator, CFT, descendants or $n$-point functions. | W11, W27, W31 | proposed | [study](../dimer-probe.md), this review |

---

## Second reading by Sonnet 5.5

*15 December 2026. Reader Sonnet 5.5, a different model from the author Opus 5.5. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), W38 as now on disk, the first part of this review, [W27](../dimer-local.md) §§1 to 3 with its signs, [W20](../dimer-bank.md) §1 and Lemma 1, [W31](../dimer-spectrum.md) in full, [W34](../dimer-stress.md) §1 and [W39](../dimer-annulus.md). Nothing in `archive/` was used. Only this file was written. The study was not edited, so every fix below is proposed wording for the coordinator.*

### Verdict

W38 is correct with three repairs. None changes an overlap, a phase or a constant in items 3 to 6.

| Part | Verdict |
|---|---|
| Items 1, 2, 4, 5, 6, 7 | **Correct** as written. |
| Item 3 | **Correct once the elements of $R$ are pairwise distinct modulo $n$, and likewise those of $S'$.** Otherwise two rows of $O$ agree, $\det O=0$ and $A$ is singular, so $C(R)$ has no meaning. For $R_\alpha\subset(-\frac n2,\frac n2]$ the condition holds automatically. |
| Leakage sentences | **Wrong for the physical vector.** The asymptote $\sqrt{2/(d^2-1)}$ belongs to the word vector $\ell$ of item 2 only. Repaired below. |
| Corollary | **True**, and the leakage term improves by a factor below $\frac12$. |
| Signs | **Simplified.** $\nu_C=\nu_z=\nu$ by W27 §3 and W20 Lemma 1(a). |

### Repair of the leakage, with a short proof

Item 1 gives $Z\Omega_n=\Theta\big(n_0n_1\Omega_n^+\otimes Z^{[1]}_{BB}\chi^+\big)$, and $\Theta$ is an isometry on each particle number. So the physical leakage is $\Theta(n_0n_1\Omega_n^+\otimes\ell)$ and its norm is $\lVert n_0n_1\Omega_n^+\rVert\,\lVert\ell\rVert$. The first factor was missing.

**Lemma.** $\kappa_n:=\lVert n_0n_1\Omega_n^+\rVert^2=\frac14-\dfrac1{n^2\sin^2(\pi/n)}$, which tends to $\frac14-\frac1{\pi^2}=0.14868\ldots$

*Proof.* $n_0n_1$ is a projection, so $\kappa_n=\langle S|n_0n_1|S\rangle$. Let $\Phi$ be the $n\times p$ matrix of the plane waves of $S$. As in item 3, $\langle S|\Gamma(1+aE_0+bE_1)|S\rangle=\det\big(1_p+\Phi^*\mathrm{diag}(a,b)\Phi\big)=\det\big(1_2+\mathrm{diag}(a,b)G\big)$, with $G$ the compression of $\Phi\Phi^*$ to $\mathrm{span}\{e_0,e_1\}$. The coefficient of $ab$ is $\det G$. Here $G_{00}=G_{11}=p/n=\frac12$ and $|G_{01}|=n^{-1}\big|\sum_{s\in S}z_s\big|=(n\sin\frac\pi n)^{-1}$. $\square$

**Consequences.**

- $\lVert Z\Omega_n\rVert^2=\kappa_n\,\dfrac{1+e+u-ue}{(1+u)(1-e)}$ and the leakage vector has norm $\sqrt{\kappa_n}\,\lVert\ell\rVert\to0.3856\sqrt{2/(d^2-1)}$.
- As a fraction of $\lVert Z\Omega_n\rVert$ the leakage is $\lVert\ell\rVert/\lVert Z_{BB}^{[1]}\chi^+\rVert\to\sqrt{2/(d^2+1)}$, the same at word and physical level, since $\kappa_n$ is common to the three components. For $d=2$ this is $0.632$.
- A trap to avoid. The closed form of item 3 returns $0$ at $R=S$, because $\rho=1$ and $\tau=0$. It does not apply there, since $R$ must be integer and $S$ half-integer. The value $\kappa_n$ needs the separate argument above.

**Proposed wording.**

- *Answer in brief.* Replace "an orthogonal leakage of norm about $\sqrt{2/(d^2-1)}$ leaves the dimer subspace" by "an orthogonal leakage leaves the dimer subspace. Its word vector has norm tending to $\sqrt{2/(d^2-1)}$ and the physical vector has norm tending to $\sqrt{\frac14-\frac1{\pi^2}}\sqrt{2/(d^2-1)}$".
- *Item 2.* Add that the displayed norm is that of the word vector, and that the physical leakage $\Theta(n_0n_1\Omega_n^+\otimes\ell)$ has norm $\sqrt{\kappa_n}\lVert\ell\rVert$ with $\kappa_n$ as in the Lemma.
- *Section 4, Leakage.* Say that a fraction $\sqrt{2/(d^2+1)}$ of $\lVert Z\Omega_n\rVert$ leaves the dimer subspace, and that its absolute norm is $\sqrt{\kappa_n}\lVert\ell\rVert$.
- *Corollary proof.* The leakage term is at most $e^{-b\Lambda_n}\sqrt{\kappa_n}\lVert\ell\rVert\le\frac12e^{-b\Lambda_n}\lVert\ell\rVert$. The hypothesis on $b$ is unchanged, since only the exponential matters.

[W39](../dimer-annulus.md) is unaffected. It bounds the complement by $\lVert Z\rVert$ and uses no asymptote.

### Item 3 hypothesis

State item 3 for $R\subset\mathbb Z$ and $S'\subset\mathbb Z+\frac12$ of equal size $q$, each listed in ascending order of its integer or half-integer representatives, with the elements of $R$ pairwise distinct modulo $n$ and likewise those of $S'$. The proof needs the $z_r$ distinct and the $z_s$ distinct for the Cauchy determinant, for $O^{-1}$ and for the simple poles of $H$. Distinctness of $z_r$ from $z_s$ is automatic, since $z_r^n=1$ and $z_s^n=-1$. The sentence "In particular $\det O\ne0$" then holds. Every set used in W38 and W39 lies in $(-\frac n2,\frac n2]$, so no result changes.

### Signs

By W27 §3 (Signs) and W20 §1, $C\beta=\nu\beta$ and both zigzags equal $\nu d^{-1}$ with one sign $\nu$. The argument is $L_Bf=d(\beta^*\otimes1\otimes1)(1\otimes f\otimes1)\beta$, which gives $L_B\beta=dx\beta$ with $x$ the left zigzag, and cancelling a pair either side in $(\beta^*\otimes\beta^*)(1\otimes\beta\otimes1)\beta$ shows that the right zigzag equals $x$. Both studies are reviewed in the register. Hence the proposed edits.

- Section 1 and the Answer in brief. $u=\langle\eta,\zeta\rangle=\nu^hd^{1-h}=\nu^Ld^{1-L}$.
- Item 2 proof. The zigzag is $\nu d^{-1}$ and $\zeta=\nu(1\otimes\beta^{h-1}\otimes1)\beta$.
- Section 4, Signs. $u$ is real with sign $\nu^L$.
- Section 6. Add W20 Lemma 1(a).

Only $|u|$ enters the heat bound, and the sign of $u$ enters $\frac u{1+u}$ at order $d^{1-L}$ only. In a vector-space model with $B=\mathbb C^N$ and $\beta$ symmetric ($\nu=+1$) or the $N=2$ singlet ($\nu=-1$), $u$ came out as $\nu^hd^{1-h}$ for $h=2,3$.

### Alignment with W39

| W38 | W39 |
|---|---|
| items 1, 2 and the first formula of item 6 | (P1) |
| item 3, with $R\subset(-\frac n2,\frac n2]$ so distinct modulo $n$ | (P2) |
| items 4 and 5 at $\alpha=\pm\frac12$ | (P3) |
| $\tau$, $C(R)$, $O$, $D(R_{1/2})$, leakage vector $\ell$ | $\upsilon$, $\mathcal C(R)$, $M$, $D_n$, remainder $\xi$ |
| item 4 ratio $D(R_{\alpha+1})/D(R_\alpha)$ | Lemma 1 shift formula, rederived there with the signed form $i\prod\tan$ |
| item 7, annihilator first gives $-\Psi_{-1/2}$ | Lemma 0, $\psi_-=-c^*_{-,0}c_{+,0}\psi_+$ |

The two agree on every statement in the table. I propose that W38 §4 ("Not here") point to W39 items 1 to 5, that W39 drop "in preparation", and that both adopt one name for the leakage remainder. The label $\ell$ is also used in W39 for a W31 label and for a row count.

### Early caveats rechecked

- *Orientation.* Correct. The letters of the pair $(y,y+1)$ are $i=1+\#\{j<y\}$ and the off-band sign is $(-1)^{i-1}$. Confirmed in the vector model for $i=1,\dots,4$ with both signs of $\nu$, where the off-band entry alternates as $(-1)^{i-1}(1-u^2)^{-1/2}$ and the same-band entries do not move. The seam pair stays untreated.
- *Flip sign.* Correct, and consistent with W39 Lemma 0. Removing $u_L$ from the increasing wedge costs $(-1)^{p-1}=-1$ and the creator at the bottom costs $+1$.
- *Common phase.* $(-1)^L$ does not converge and the relative phase $i$ is exact. Both confirmed.
- *Corollary rate.* $b\Lambda_n-\frac14\log n\to\infty$ is what the proof uses. W39 asks for the stronger $\Lambda_n/\log n\to\infty$ so that it holds for every $b>0$. No conflict.
- *Barnes identity.* Still numerical. It agrees with $C_0$ to 40 digits and is not used.
- *Hypotheses.* Items 1 to 6 use W11 and W27 only. The Corollary needs (N), (A), (T) of W31 and so inherits W27 to W30.

### Checks

Scratch scripts were kept in the session scratchpad and not committed. They test the algebra only.

- *Phases.* At 60 digits for $L\in\{4,5,6,7,9,12\}$ and every $\alpha=\pm(m+\frac12)$ with $0\le m<L$, $\langle R_\alpha|S\rangle=(-1)^{\binom{2L-m}2}e^{i\pi\alpha/2}D(R_\alpha)$ held to better than $10^{-40}$. W39's factorised formula for $\det M$ agreed to the same accuracy.
- *Constant.* $\Sigma=0.0441972498293\ldots$ and $C_0=0.73739071176618877781\ldots$ to 40 digits. $\sqrt nD^2$ at $n=16,64,256,1024$ was $0.7368013,0.7373537,0.7373884,0.7373906$ and $n^2(\sqrt nD^2-C_0)\to-0.15162$. The Barnes expression equals $C_0$ to 40 digits.
- *Item 5 proof.* The cross-factor weights, the Wallis split and the integral $\int_0^{1/2}(\frac12-x)F''=\log\frac2\pi$ were redone by hand.
- *Item 3.* The interpolation proof was redone line by line, including regularity of $Q_1$ at $0$ and the matrix $2G$. The repository test brute-forces $\langle R|n_0n_1|S\rangle$ over slot sets at $L=2,3$ and I reran it.
- *$\kappa_n$.* Brute force over all $J\ni0,1$ gave $0.146332192012$ at $n=12$ and $0.147366631371$ at $n=16$, equal to $\frac14-(n\sin\frac\pi n)^{-2}$ to $10^{-15}$.
- *Item 2.* In $B=\mathbb C^N$ with $N=2,3$, $\nu=\pm1$ and $n=12$, the four compression entries and $\lVert\ell\rVert^2$ matched. For $N=2$, $\nu=+1$ it gave $0.426667$ and for $\nu=-1$ it gave $0.711111$. At $n=8$ the leakage vanishes in this model, which the formula also gives.
- *Item 6.* $n^{1/4}(-1)^L\langle\Psi_{\pm1/2},Z\Omega_n\rangle$ was computed from the factorised determinant at $L=16,64,128$ and approaches $c_\pm$ with error times $n$ equal to $0.0086,0.0022,0.0011$. The ratio of the two is $i$.
- *Tests.* `tests/test_dimer_annulus.py` read only and run. 12 tests pass, and the 10 tests of `tests/test_dimer_fusion.py` also pass.

### Test file, read only

No assertion contradicts W38. Three remarks.

- The module docstring says W39 is read from scratch and that W38 items 1, 2, 7 and the corollary are not tested. Both are now stale or accurate only in part.
- Nothing tests $\kappa_n$, the physical leakage, or distinctness modulo $n$. A test of $\langle S|n_0n_1|S\rangle=\frac14-(n\sin\frac\pi n)^{-2}$ by brute force at $n=12,16$ would cover the repair.
- `test_shifted_seas_phase_and_exact_ratio_i` and `test_amplitude_near_limit` assert the relative phase $+i$ between the two amplitudes. They agree with W38 and contradict one sentence of W39, see its review.

### Limits of this reading

- The categorical content is the vector-space model of $B$. It sees no fusion rules, no half-$E_8$ and no spherical structure beyond $\nu$.
- W28 to W30 were read only through the statements W31 quotes. The Corollary inherits W31's inputs, all proposed.
- The error terms of item 5 were checked by analysis and numerics and not with explicit constants.
- The seam pair $(n-1,0)$ and other punctures are untreated, as the study says.
- A vector limit is not an operator limit. W38 claims none, and I make none.

### Status

After the three repairs I have no remaining objection to items 1 to 7. The Corollary stays conditional on W31. The register row proposed in the first part needs one change, the clause "an order-one leakage" should read "a leakage of relative size $\sqrt{2/(d^2+1)}$". Under AGENTS the study may be recorded as reviewed once the coordinator applies the repairs.

## Integration, 15 December 2026

The second reading’s corrections are incorporated in the study. The sign of the periodic zero-mode flip follows the fixed factor order in W31. The site covariance determinant distinguishes the physical norm from the word norm. The two increasing-wedge amplitudes have relative phase $i$.
