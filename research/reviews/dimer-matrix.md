# Review of the proof idea in `research/dimer-matrix.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief in two parts. The referee tried to break each step, rederived it, repaired it and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W31](../dimer-spectrum.md) and [W38](../dimer-probe.md) with its review, and [W27](../dimer-local.md) item 1. Nothing in `archive/` was used. The Ward identity of the brief's third part is for W41 and was not attempted.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| Matrix elements between different $p$ vanish | **Correct.** $Z$ and the bare twist preserve $p$ and $\Theta$ has orthogonal blocks. |
| Same-band elements exponentially small, orbital factor bounded | **Correct.** At most $2n^{1/4}d^{2-n/16}$ on stable labels, for $n\ge64$. |
| Bare twist is the identity on the site basis | **Correct** once written as the partial isometry $\mathfrak G_n$ from $D_n^+$ onto $D_n^-$. |
| W38 items 1 to 3 extend to all even $p$ | **Correct.** Item 2 needs only $h\ge2$ and W27 item 1 with $u_p=\nu^{p/2}d^{1-p/2}$. Item 3 was already general. |
| Change-set formula for $|\langle R\vert S\rangle|/D_0$ | **Correct and exact.** Checked to $2\times10^{-14}$. |
| Last product is the modulus of a Cauchy determinant on $\Delta_\pm$ | **Correct.** |
| $W_x\asymp n^{-1/2+\sigma_x}$ on the right and $n^{1/2+\sigma_x}$ on the left up to $(2+K)^{\pm C}$ | **Correct and sharpened.** $W_x=(\frac n2)^{\sigma_x}r(a)e^{\Phi_x}/r(N+t)$ exactly, with $r(a)=\Gamma(a+\frac12)/\Gamma(a)$. The factor is $(1+|t|)^{1/2}$ within $[\frac1{10},10]$ for $|t|\le n/8$. |
| Harmonic-sum and omitted-factor estimates | **Correct but superseded.** The Gamma quotients are exact and log-convexity of $\Gamma$ gives the bounds. |
| Individual weights $n^{-(1+\delta)/2}$ right, $n^{-(1-\delta)/2}$ left | **Correct.** |
| Net power $-Q(Q+1)$, nonzero limits only for $Q=0,-1$ | **Correct.** Limits are explicit products $\ell$ and positive. |
| Leibniz bound $\exp(C\sqrt{1+E}\log(2+E))$ | **Correct.** Hadamard is used. Entries are at most $200(2+E)$ with no positive power of $n$. |
| Phase $(-1)^{\#(r<s)}e^{i\pi(\Sigma R-\Sigma S)/n}$ and eventual constancy of signs | **Correct.** Made precise by the parity of bulk counts, which does not depend on $L$. |
| $\rho\to e^{-i\pi\alpha}$, $\tau\to-2i\alpha$, $\tau_2\to0$ | **Correct.** |
| $C\to\mathrm{sgn}(\alpha)\frac i4$, $O((1+E)^2)$ otherwise | **Correct and improved** to $|C_n|\le1+(2+h)^2/4=O(1+E)$. |
| Cutoff at $C\log n$, either collar absorbs $n^{1/4}$ | **Correct with a hypothesis.** Needs $\Lambda_n/\log n\to\infty$, which W30 or W29 give and the bare (T) of W31 does not. Each collar absorbs one of the two off-cutoff terms. |
| Finite heat trace on the continuum | **Correct**, by the product over modes. |
| Trace norm under a uniform heat-trace bound | **Correct.** Only one term needs the bound. Stated as a hypothesis with no appeal to an unintegrated study. |
| Positive-separation products | **Correct** for words in $X_n,G_n,G_n^*$ between finitely supported labels (Corollary 3). |

## What was rederived

- *Reduction.* $Z\Theta(\Phi\otimes m)=\Theta(n_0n_1\Phi\otimes Z^{[1]}_{BB}m)$ and the band compression at general even $p$. The identity $\langle w_\lambda|n_0n_1|w_\mu\rangle=C_n\langle w_\lambda|w_\mu\rangle$ needs no division, since Cauchy matrices with disjoint nodes are invertible.
- *Change set.* Cauchy's modulus as $\prod_{x<y}|z_x-z_y|^{f_xf_y}$ and the expansion $f=\sigma+\delta$.
- *Weights.* Pairing $L-j$ with $L-j-\frac12$, splitting $\log|2\sin\frac{\pi u}n|$ into $\log\frac{2\pi|u|}n$ and $F(\frac un)$, and the three Gamma quotients, which collapse to $\pi^{\sigma}r(a(t))/r(N+t)$. The bound $|\Phi_x|\le\frac34$ uses concavity of $F$ and $|F'(\frac58)|<3$.
- *Powers.* The exponent count $-a_+-b_--\frac12(Q^2-a_+-a_-)-\frac12(Q^2-b_+-b_-)=-Q(Q+1)$.
- *Heat.* The cutoff, the identification $P_n=T_n\Pi_nT_n^*$ from W31 item 4, the domination by $e^{-0.78s(E(\lambda)+E(\mu))}B(E)$ and the trace of $e^{-sK}$.

## Changes to the brief

1. **Notation.** The brief's $p_0=n/2$ clashes with the threshold $p_0$ of W31 and is renamed $N$. The count of pairs $r<s$ is called $I$.
2. **Exact weights.** The harmonic-sum estimate is replaced by the closed form of item 3, which gives the limit $\omega(t)=2^{-\sigma}\sqrt\pi\,r(a(t))$ and the uniform bound at once.
3. **Two roles for one quantity.** The product form gives the fixed-label limit directly, with no determinant. The determinant is needed only for the uniform bound. A termwise bound on the product gives $\exp(CE\log E)$, too weak for the heat sum.
4. **Range.** The uniform bound holds for all labels with $E\le n/8$, not only $E\le C\log n$.
5. **Hypothesis.** Corollary 1 states $\Lambda_n/\log n\to\infty$ and records that W30 or W29 supply it.
6. **Bare twist.** Defined as an operator on $K_{1,n}$, so that Corollary 1 also holds for $G_n$, as W41 may want.

## Attempts to falsify

- The $C_n$ formula at unequal shifts and varying $p$ against four-determinant extraction of the $ab$ coefficient, with no interpolation, agreed to $7\times10^{-13}$.
- The change-set identity at 30 digits against full determinants for ten random pairs, $Q\in\{-1,0,1\}$, agreed to $2\times10^{-14}$.
- The closed limit $\ell$ against exact values up to $n=2048$ agreed with error $O(n^{-2})$, including the decaying case $Q=1$.
- Phases at odd and even $L$ showed a fixed sign times $e^{i\pi\alpha/2}$.
- The weight bound over $|t|\le n/8$ held with room up to $n=4096$.
- The label part of the heat difference fell as $O(1/n)$ for $E\le3$ at $b=c=\frac12$, the rate being set by the $O(1/n)$ phase.
- The growth bound was tested for $E\le7$ at $n=1024$. No pair exceeded the vacuum value $\sqrt{C_0}$, so the bound is generous and not sharp.

## Gaps and caveats

- Corollaries 1 to 3 are conditional on W31 and a rate stronger than its (T). Corollary 2 is conditional on a uniform heat trace on all of $K_{1,n}$, which nothing here proves.
- The sign $s(\lambda,\mu)$ is shown to stabilise but is not tabulated.
- No rate is claimed for items 4 and 5.
- The dyadic values of $\ell$ and the expected polynomial growth are observations only.
- No categorical instance was computed. The probe sits at the pair $(0,1)$ only.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W40 | Between a Ramond and a Neveu–Schwarz label of equal particle number, $(-1)^Ln^{1/4}\langle Z\rangle$ equals $C_n(1-u_p^2)^{-1/2}$ times the renormalised bare overlap $g_n$, exactly. The overlap modulus is the reference value times a change-set product with exact Gamma weights and power $n^{-Q(Q+1)}$, so fixed-label limits exist and are non-zero only for $Q=0,-1$, where $C_n\to\pm\frac i4$. A Cauchy determinant bounds $\lvert g_n\rvert$ by $C'e^{C'\sqrt{1+E}\log(2+E)}$ for $E\le n/8$. Heat-collared probe and bare twist converge in operator norm on the whole ring, in trace norm under a uniform heat-trace bound, and separated products converge on labels. | Trivial puncture, $n=4L\ge\max(n_1,64)$, probe at $(0,1)$. Items 1 to 6 need W11, W27 item 1, W31 §1 and Lemma 3, W38 items 1 to 3 and 5. Corollaries need (N), (A), (T) of W31 with $\Lambda_n/\log n\to\infty$. No convergence without heat, no field net, no Ward identity. | W11, W27, W31, W38 | proposed | [study](../dimer-matrix.md), this review |

---

# Second reading by Sonnet 5.5

*15 December 2026. Reader Sonnet 5.5, a different model from the proposer GPT-6.3 Astra and the author Opus 5.5. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), W40 as now on disk, the first part of this review, [W31](../dimer-spectrum.md) in full with its Corollary, [W38](../dimer-probe.md) with its second reading, [W37](../dimer-character.md) with its independent review, [W34](../dimer-stress.md) §1 and [W41](../dimer-ward.md) §§1 and 2. Nothing in `archive/` was used and nothing was delegated. Only this file was written. The study was not edited, so every fix below is proposed wording for the coordinator.*

## Verdict

**Correct, with seven repairs of scope and wording and one stale qualification removed.** No constant, phase, exponent or limit of items 1 to 6 changed. Corollaries 1 and 3 hold as written. Corollary 2 is correct and its one hypothesis is now supplied by W37, so it can be stated outright for the penalties of the W31 Corollary.

| Claim | Verdict |
|---|---|
| Item 1, reduction and exact $C_n$ | **Correct.** The constant $(1-u_p^2)^{-1/2}\le2$ and the same-band bound need $|u_p|\le\frac12$, which is repair R1. |
| Item 2, change set and Cauchy determinant on $\Delta_\pm$ | **Correct and exact.** |
| Item 3, Gamma weights | **Correct.** The range of $t$ is half a unit short of what item 6 uses, repair R2. |
| Item 4, power $-Q(Q+1)$, limit $\ell$, phase, eventual sign | **Correct for every $Q$, including $|Q|\ge2$ and unequal numbers of flips.** |
| Item 5, $\rho,\tau,\tau_2$ and $C_n$ | **Correct for every fixed pair.** The limit of $C_n$ has a closed form, repair R5. |
| Item 6, uniform bound | **Correct** on $E\le\frac n8$, once item 3 is read on $|t|\le\frac n8+\frac12$. |
| Corollary 1, two heat collars on the whole ring | **Correct.** |
| Corollary 2, trace norm | **Correct.** Its hypothesis holds by W37 item 3 for the single $q_3$ or $q_4$ and for the block list. |
| Corollary 3, separated products | **Correct.** |
| Diagnostic "Growth" | **Misstated**, repair R7. |

## Two short proofs that carry the weight

**The power of $n$.** By item 2 the modulus is $D_0$ times the weights $w_x$ and the chords. Up to constants a right level weighs $n^{-(1+\delta)/2}$, a left level $n^{-(1-\delta)/2}$, a chord on one edge is of order $1/n$ to the power $\delta\delta'$ and a chord across is of order $1$. With $a$ and $b$ the numbers of changed levels on the right and on the left, and $\sum_{\rm right}\delta=Q=-\sum_{\rm left}\delta$, the exponent of $n$ is
$$-\tfrac{a+Q}2-\tfrac{b+Q}2-\tfrac{Q^2-a}2-\tfrac{Q^2-b}2=-Q^2-Q,$$
using $\sum_{x<y}\delta_x\delta_y=\frac12\big((\sum\delta)^2-\#\big)$ on each edge. The counts $a$ and $b$ cancel, which is why only the net charge survives. $\square$

**The limit of $C_n$.** By item 5 $\rho\to\rho_\infty=e^{-i\pi\alpha}$ and $|\tau|^2\to4\alpha^2$. Since $2\alpha$ is an odd integer, $\rho_\infty^2=e^{-i\pi(2Q+1)}=-1$, so $(1-\rho_\infty)^2=-2\rho_\infty$ and
$$C_\infty=\tfrac14\big(-2\rho_\infty+4\alpha^2\rho_\infty\big)=\big(\alpha^2-\tfrac12\big)e^{-i\pi\alpha}=(-1)^{Q+1}\,i\,\big(\alpha^2-\tfrac12\big).$$
It equals $\frac i4$ at $Q=0$ and $-\frac i4$ at $Q=-1$, is $\frac{7i}4$ at $Q=1$ and never vanishes. $\square$

## What was rederived and attacked

- *Insertion ratio.* A brute-force sum over all $J\ni0,1$ of Slater minors at $n=8$ and $12$, for $p=2,4,6$ and 22 random $R\subset\mathbb Z$, $S\subset\mathbb Z+\frac12$ not tied to the references, agreed with $C(R,S)\det O$ to $3\times10^{-16}$. This is independent of the four-determinant extraction used before.
- *Change set.* Sixteen random label pairs at $n=32,64$, with $p$ from $14$ to $34$, $Q$ from $-3$ to $1$ and unequal numbers of flips, matched the product of item 2 against $|\det O|/D_0$ to $10^{-38}$ at 40 digits.
- *Limit $\ell$ and the power.* Fourteen random pairs with up to eight flips on each side and $Q\in\{-2,\dots,1\}$ gave $\log\big(n^{Q(Q+1)}|\langle R|S\rangle|/D_0\big)-\log\ell=3.6\times10^{-2},2.3\times10^{-3},1.4\times10^{-4},8.8\times10^{-6}$ at $n=64,256,1024,4096$ for the first pair, and the same factor $16$ per fourfold $n$ for every other. The shifted seas $R_{\pm3/2}$ and $R_{\pm5/2}$ gave $\ell=\frac{\pi^2}4$ and $135.1954$, as the product formula of W38 item 4 says.
- *Phase and sign.* For 60 random pairs with $p-N\in\{-2,0,2\}$, $L=8,\dots,21$ so both parities, the exact determinant gave $g_n/|g_n|\big/e^{i\pi\alpha/2}$ with a sign constant in $L$ and residual phase $O(1/n)$. Each of $\epsilon_n(\lambda)$ and $\epsilon_n(\mu)$ was constant in $L$ by itself.
- *Ratio.* $\rho,\tau,\tau_2,C_n$ at $Q=-4,\dots,3$ ($\alpha=-\frac72,\dots,\frac72$) and $n=256,\dots,16384$ approached the stated limits with error $O(1/n)$, so the formula holds for every $\alpha$ and not only $\pm\frac12$.
- *Weights.* The exact Gamma form with $\Phi_x$ was checked against the direct product for every $t\in\frac12\mathbb Z$ with $|t|\le\frac n8+1$ at $n=64,\dots,4096$. Always $|\Phi_x|\le0.364$ and $n^{1/2-\sigma_x}W_x(1+|t|)^{-1/2}\in[0.50,3.64]$, inside the proved $[\frac1{10},10]$ and $\frac34$.
- *Number of changed levels.* Maximising the number of flips of a Ramond and a Neveu–Schwarz label at total energy $E$ by greedy filling, for $\frac14\le E\le1000$, gave at most $0.65\times6(1+\sqrt E)$.
- *Heat on labels.* For the 64 pairs with $E(\lambda)+E(\mu)\le3$, $b=c=\frac12$ and $d$ large, the Hilbert–Schmidt norm of the label part of $\mathcal E_n$ was $0.059,0.029,0.015,0.0074,0.0037$ at $n=64,\dots,1024$. The limit used items 4 and 5 and the sign at $n=1024$, so a sign flip at smaller $n$ would have shown as an $O(1)$ error.
- *Interface.* $\ell$ for the shifted seas and the values quoted in W41 ($2.1188=\frac{\pi^2}4\sqrt{C_0}$ at $Q=1$) agree with W40.

## Repairs

**R1. The constant $2$ needs $d\ge\sqrt2$.** Item 1 uses $|u_p|=d^{1-p/2}\le\frac12$ for $(1-u_p^2)^{-1/2}\le2$ and for $|u_p|/(1-|u_p|)\le2|u_p|$. By W31 Lemma 3, $p\ge\frac n8-2\ge6$ at $n\ge64$, so $|u_p|\le d^{-2}\le\frac12$ exactly when $d\ge\sqrt2$. The single penalty of the W31 Corollary forces this by W28′ item 2. The abstract setting $(N),(A),(T)$ allows any $d>1$. For $d$ near $1$ the factor $(1-u_p^2)^{-1/2}$ exceeds $2$ at $p=6$, for instance $2.4$ at $d=1.05$. Proposed wording. *After "Let $n=4L\ge\max\{n_1,64\}$ with $n_1$ of W31" add "and $d\ge\sqrt2$. For general $d>1$ replace $64$ by $8(4+2\log2/\log d)$ and let $C'$ depend on $d$".* The same condition makes the absolute $C'$ of item 6 absolute, since $\sup_{n\ge64}2n^{1/4}d^{2-n/16}\le2.83$ at $d\ge\sqrt2$.

**R2. Range of item 3.** Item 6 reflects a left level $x=-L+j$ to $y=\frac12-x$ with offset $t_y=\frac12-j$, so $|t_y|\le E+\frac12$, which exceeds $\frac n8$ when $E$ is within $\frac12$ of $\frac n8$. The proof of item 3 covers this at no cost. The largest argument of $F$ is $(t+N-\frac12)/n\le\frac58$ for $t\le\frac n8+\frac12$, the smallest is above $-\frac18-\frac1{2n}$, and $|F'|$ increases with $|v|$. The bounds on $r(N+t)$ change to $\frac{3n}8-\frac12\le N+t\le\frac{5n}8+\frac12$, and the constants become $9.88$ and $0.121$ at $n=64$, still inside $10$ and $\frac1{10}$. Proposed wording. *Item 3, replace "$|t|\le n/8$" by "$|t|\le n/8+\frac12$". Item 6, "all offsets are at most $E+\frac12$ and $1+|t|\le2+E$".*

**R3. A norm stated as an equality.** The Setting says $\lVert X_n\rVert=n^{1/4}\lVert Z\rVert$. Only $\le$ is shown, and only $\le$ is used. Proposed wording. *"so $\lVert X_n\rVert\le n^{1/4}\lVert Z\rVert$ and $\lVert G_n\rVert=n^{1/4}$".*

**R4. Divergence claim.** §4 says that $X_nT_ne_\mu$ has diverging norm. The W38 leakage lemma proves $\lVert ZT_ne_\mu\rVert\ge\sqrt{\kappa_n}\lVert\ell\rVert$ with $\kappa_n=\frac14-\frac1{n^2\sin^2(\pi/n)}$ for the vacuum only. Proposed wording. *"For the Neveu–Schwarz vacuum $\lVert X_nT_ne_\mu\rVert\ge n^{1/4}\sqrt{\kappa_n}\lVert\ell\rVert\to\infty$ by the leakage lemma in the second reading of W38. For other labels the same holds if $\langle w_\mu|n_0n_1|w_\mu\rangle$ stays bounded below, which is not shown."*

**R5. Closed form of $C_n$.** In item 5 add after the limit of $C_n$ the line $C_n\to(-1)^{Q+1}i(\alpha^2-\frac12)$, valid for every $Q$, and say that the ratio $x/g$ equals this on all fixed labels. It is $\pm\frac i4$ only at $Q\in\{0,-1\}$. This causes no error because $g=0$ for the other $Q$, and "universal multiple" in item 5 already refers to the two surviving differences. The reader should not take $\frac i4\mathrm{sgn}(\alpha)$ as the limit of $C_n$ for $|\alpha|>\frac12$.

**R6. Increasing wedge and W41.** W41 §1 says that W40 states (E) and (S) for increasing-wedge words and that the two conventions differ by a sign constant in $n$. W40 states them for the words $w_\lambda=\epsilon_n(\lambda)|V(\lambda)\rangle$ of W31. The sign proof of item 4 counts positions window by window and bulk by bulk for each label separately, so $\epsilon_n(\lambda)$ is eventually constant by itself. This was checked at 60 pairs and $L=8,\dots,21$. Proposed wording. *After the sign paragraph of item 4 add "The same count shows that $\epsilon_n(\lambda)$ is eventually constant for each label. So (E) and (S) hold for the increasing-wedge forms with the same $|\ell|$, and with the limit multiplied by the constant $\epsilon_\infty(\lambda)\epsilon_\infty(\mu)$."* W41's phrase "in preparation" and its "not read" statements are stale, and are the coordinator's to correct there.

**R7. The "Growth" diagnostic.** It says that no pair exceeded $\sqrt{C_0}$ and that the maximum is attained at $E=\frac14$. For $n=1024$ and all 3844 pairs of equal $p$ with $Q\in\{0,-1\}$ and $E\le7$, the maximum of $n^{1/4}|\langle w_\lambda|w_\mu\rangle|$ is $\sqrt{C_0}\,(1+4.7\times10^{-6})$. It is attained, in the limit, by twelve excited pairs as well, for example at $E=\frac94,\frac{13}4,\frac{21}4$, where $\ell=1$ and the excess falls as $n^{-2}$ ($7.5\times10^{-5},1.9\times10^{-5},4.7\times10^{-6},1.2\times10^{-6}$ at $n=256,\dots,2048$). So the supremum of $\ell$ over this sample is $1$, attained more than once. Proposed wording. *"At $n=1024$ the largest $n^{1/4}|\langle w_\lambda|w_\mu\rangle|$ over the 3844 pairs with $Q\in\{0,-1\}$ and $E\le7$ exceeded $\sqrt{C_0}$ by $4.7\times10^{-6}$, an $O(n^{-2})$ excess, and no ratio to the vacuum value above $1+4.7\times10^{-6}$, with limit $1$ also at excited pairs. The bound $B(E)$ is therefore generous."* This is a diagnostic and not a result.

## Stale qualifications

- **Corollary 2 hypothesis.** W37 item 3 gives $\lVert e^{-tK_n}-T_ne^{-tK}T_n^*\rVert_1\to0$ for the single translated penalty of the W31 Corollary and for the block list, so $\mathrm{Tr}\,e^{-tK_n}\to\mathrm{Tr}\,e^{-tK}<\infty$. For the finitely many $n$ below the threshold of $t$ the trace is finite because $K_{1,n}$ has finite dimension. Hence $\sup_n\mathrm{Tr}\,e^{-sK_n}<\infty$ for every $s>0$, and the proof of Corollary 2 applies unchanged. Proposed wording. *"Corollary 2. For the penalties of the W31 Corollary, the single $q_3$ for $d>\sqrt2$ or $q_4$ for $d=\sqrt2$, and for the block list of W28, both convergences hold in trace norm. The uniform heat-trace bound is W37 item 3. For any other penalty it remains a hypothesis."* In §4 delete "which is not proved here", in §5 delete "and the hypothesis of Corollary 2" from "Not tested", and add W37 to §6 for Corollary 2. W37 uses neither W40 nor W41, so the dependencies stay acyclic.
- **Thresholds.** Items 1 to 6 use only (N), (A), Lemma 3 and W38. They need $n\ge\max\{64,8(p_0+2)\}$, not $n_T$ and not $w+1$, since no Hamiltonian enters. Corollaries 1 and 3 need $n_1$ because they use (T). This is a sharpening and not an error. For half-$E_8$, $r=3$, $b=7$, $p_0=42$ it gives $n\ge352$.
- **Header.** "No second model has read it" is out of date once this reading is recorded.

## The interface, item by item

- **W31.** (N) and (A) give items 1 to 6, and (T) with $\Lambda_n/\log n\to\infty$ gives Corollaries 1 and 3. For the single $q_r$ of the W31 Corollary, $\Lambda_n=\min\{\frac n7,\frac{ng_n}{4\pi}\}$ has $g_n$ constant by W30 and $g_n\asymp(1+\log n)^{-D}$ by W29, so the hypothesis holds. This matches the statement of Corollary 1. The bare $ng_n\to\infty$ is not enough, as W38 says.
- **W34.** Nothing of W34 is used in W40. Its $T_n$ and $K_n$ are those of W31, and its labels may differ from W31's operator words by a sign independent of $n$. W34 supplies the stress modes that W41 pairs with the forms of W40. The same hypotheses (H1) and (H2) hold for the same penalty, so W40 and W34 apply together to the single $q_3$ or $q_4$.
- **W37.** Supplies Corollary 2, see above. Corollaries 1 and 3 do not need it.
- **W38.** Items 1 to 3 and 5 were used as proved. Item 3 needs $R$ and $S$ distinct modulo $n$, which holds for levels in $(-\frac n2,\frac n2]$. W40 §6 should list the distinctness condition. The leakage constant of the second reading of W38 does not enter any estimate of W40.
- **W41.** Its inputs (E) and (S) are items 4 and 5 for the forms $g_n$ at $\phi_n=(-1)^Ln^{1/4}$. The statement $\tau\to-2i\alpha$, $\tau_2\to0$, $\rho\to e^{-i\pi\alpha}$ with errors $O(1/n)$ matches the checks above. The ratio $\pm\frac i4$ is correct at $Q\in\{0,-1\}$ and the general ratio is R5.

## Checks and limits

- *Checks.* All scripts were kept in session scratch and not committed. They cover the items above in floating point and at 30 to 40 digits, not by proof. They test the Fock-space algebra and the label bookkeeping and nothing categorical.
- *Not checked.* The categorical content of W38 item 2, the proofs of W31, W37 and W34 beyond the statements used, any categorical instance of Corollaries 1 to 3, and any value of $c_l$, $C_*$ or $C'$. The sign $s(\lambda,\mu)$ is shown to be constant and was not tabulated. No rate is proved, though the data show $O(n^{-2})$ for $|\langle R|S\rangle|$ and $O(n^{-1})$ for phases and $C_n$.
- *Open claims untouched.* The dyadic values of $\ell$ held in 194 further random pairs with $Q\in\{0,-1\}$ at 60 digits, so the observation stands without a proof. The suggested polynomial growth of $B(E)$ is supported by the sample, where no ratio exceeded $1+5\times10^{-6}$, and is not proved.
- *Test file.* No committed test covers W40.

## Proposed register status

Ready to be marked **reviewed** once R1 to R7 and the Corollary 2 wording are applied. Items 1 to 6 and Corollaries 1 and 3 have now been read by a model other than their writer. Suggested edits to the row. In the claim replace "in trace norm under a uniform heat-trace bound" by "in trace norm for the penalties of the W31 Corollary". In the scope add "$d\ge\sqrt2$". In the dependencies add W37. The register is the coordinator's and was not touched.

## Integration check, 15 December 2026

GPT-6.3 Astra incorporated the second reader's seven qualifications and the trace-norm input from W37. The categorical dimension bound is automatic from the nontrivial summand of $B^2$ besides the unit. The estimates on the reflected interval keep both arguments of $F$ inside $[-5/8,5/8]$. The factors are bounded by $2e^{3/4}\sqrt{2/(3/8-1/128)}<10$ and bounded below by $e^{-3/4}/(2\sqrt{6(5/8+1/128)})>1/10$.

One more count in item 6 needed care. The two bands together have two branches on a half-step grid, so at most $8r+2$ changes with $|j|\le r$. Ordering their absolute indices and summing the lower bounds from the third one on gives $(h-2)(h-1)\le16E$ for $h\ge2$. The claimed square-root growth and all later estimates follow. The fixed-size tests cover the changed-level determinant and the orbital part of the insertion. They do not test trace convergence. The second reader's verdict applies with the qualifications above.
