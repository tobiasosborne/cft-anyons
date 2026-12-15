# Review of the proof idea in `research/dimer-annulus.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief, including an elementary route by Vandermonde ratios and a ladder recursion. The referee rederived each step, replaced the external symmetric-function identities by proofs and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W31](../dimer-spectrum.md) in full, [W34](../dimer-stress.md) in full, [A5](../annulus-fields.md) in full, W27 item 1, the statements of [W29](../hopping-comparison.md) and [W30](../hopping-gap.md), and W32 items 3 and 4. W38 does not yet exist, so its statements enter as inputs (P1) to (P3). Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| Low Ramond levels at $p=2L$ are $R_\alpha$ plus two partitions, uniquely, on energies $O(\log n)$ | **Correct.** The untouched middle run separates the partitions. Uses (T$^+$) to put every such eigenvector in $\mathrm{ran}\,T_n$. |
| $E=\alpha^2+\lvert\lambda\rvert+\lvert\mu\rvert$ and momentum $\lvert\lambda\rvert-\lvert\mu\rvert$ for $4\mid r$ | **Correct.** Each unit move adds exactly $1$ to the energy whether it fills a vacancy or closes a hole. The term $p\alpha$ in the total momentum is invisible at $4\mid r$. |
| Sine Vandermonde ratio for a top shift, with the unmoved tail telescoping | **Correct and exact**, with $\sin\delta(p-i+a)=\cos\delta(a-i)$. |
| Cauchy denominator gives $\prod\sin\delta(\alpha+c)/\sin\delta(p+\alpha+c)$ | **Correct and exact.** This is $\prod\tan\delta(\alpha+c)$ since $p\delta=\pi/2$, with signs. |
| Phase $e^{i\delta(\lvert\lambda\rvert-\lvert\mu\rvert)}$ | **Correct.** The general formula has phase $e^{i\delta(\sum R-\sum S)}$. |
| Mixed top and bottom corrections are $1+O(\mathrm{polylog}/n^2)$ | **Correct.** Written exactly as a product of cosine ratios $X_\delta$, with logarithm about $-\delta^2\lvert\lambda\rvert\lvert\mu\rvert$. |
| $D(R_{\alpha+1})/D(R_\alpha)=\prod_{v=-\alpha}^\alpha\lvert\tan\delta v\rvert$ | **Correct** for $\alpha\ge\frac12$. The signed ratio is $i\prod\tan\delta v$. Negative $\alpha$ follows by reflection, not by the same product. |
| Amplitude suppression for $\lvert\alpha\rvert\ge\frac32$ | **Correct and sharpened.** The amplitude is exactly of order $n^{-\alpha^2}$, with limit $\lvert\alpha^2-\frac12\rvert\sqrt{C_0}\,\Pi(\alpha)\lvert W\rvert$. |
| $\lvert\mathcal C\rvert\le C_1(1+\alpha^2)$ on the window | **Correct**, with $C_1=3$, from (P2). |
| $\mathcal C(R_{\pm1/2})\to\pm\frac i4$, $c_\pm=\frac14\sqrt{C_0}e^{\pm3\pi i/4}$, common phase $(-1)^L$ | **Correct** given (P2) and (P3). The phase of (P3) was rederived from the factorised determinant. |
| Recursion $m\,d_\lambda=\sum d_{\lambda-e_i}$ by residues | **Correct.** |
| Hop weights of $L^\pm_{-1}$ give $\alpha+$content, no sign for a nearest hop | **Correct** in the increasing chart. |
| $\sum_{\lvert\lambda\rvert=m}(d_\lambda\prod(\alpha+c))^2=(\alpha^2)_m/m!$ by an $\mathfrak{sl}_2$ norm | **Correct**, for every real $\alpha$. The bracket $[F^+,E^+]$ was computed directly on the chart, so W34 item 3 is not used. |
| Heat and angular law $\frac{C_0}8e^{-b/4}\lvert1-e^{-b+i\phi}\rvert^{-1/2}$ | **Correct**, uniformly in $r\in4\mathbb Z$ and for $b$ in compacts. |
| Spin-zero average and match with A5, $h=\bar h=\frac18$ | **Correct.** Obtained as a Riemann sum of the uniform angular law. |
| Norm convergence of $n^{1/4}(-1)^Le^{-bK_n}Z\Omega_n$ to $T_ne^{-bK}e^{L^+_{-1}+L^-_{-1}}(c_+\psi_++c_-\psi_-)$ | **Correct** under (T$^+$). The heat and angular law are corollaries. |
| Direct-limit convergence through W32 | **Correct as a remark**, conditional on W32 item 4. Along its doublings $L$ is even, so $(-1)^L=1$. |
| Operator limits, $n$-point functions, category-determined exponents | **Not claimed.** |

## What was rederived

- *Factorised determinant.* From Cauchy's formula and $z_a-z_b=2ie^{i\delta(a+b)}\sin\delta(a-b)$, $\det M(R)=(in)^{-p}e^{i\delta(\sum R-\sum S)}V(R)V'(S)/Q(R)$ with real sine products. At $R_{\pm1/2}$ the signs of $V'(S)$ and $Q$ are both $(-1)^L$, and $(in)^{-p}$ carries $(-1)^L$, which gives (P3)'s phase $(-1)^Le^{\pm i\pi/4}$.
- *Vandermonde and Cauchy ratios.* Rederived for top, bottom and mixed moves, with the cross correction written exactly. The unit-step telescoping $\prod_s\sin\delta(y-s)/\sin\delta(y+1-s)=\sin\delta(y-s_p)/\sin\delta(y+1-s_1)$ holds for signed sines.
- *Shift.* The full column $\lambda=(1^p)$ gives $i\prod_{v=\alpha+1-p}^{\alpha}\tan\delta v$, and the involution $v\mapsto-p-v$ with $\tan\delta v\tan\delta(-p-v)=\tan x\cot x=1$ reduces it to $[-\alpha,\alpha]$.
- *Uniform error.* At most $5E^2$ correction factors, each with logarithm at most $9\delta^2E^2$, give $\lvert\log Q\rvert\le450E^4/n^2$. The quotient is positive, so no branch issue arises.
- *$\mathcal C$.* From (P2), $\mathcal C(R_\alpha)\to e^{-i\pi\alpha}(\alpha^2-\frac12)$, which never vanishes at half-integers, and $\lvert\mathcal C(R)-\mathcal C(R_\alpha)\rvert\le12(1+\alpha^2)\delta E$.
- *Ladder.* $d_\lambda$ is independent of the number of rows, positive, and satisfies the recursion by the residue theorem applied to $zQ(z-1)/Q(z)$. The diagonal of $[F^+,E^+]$ telescopes over runs of the occupied set to $\alpha^2+2\lvert\lambda\rvert$, and the off-diagonal terms cancel because both orders of two different moves are defined under the same condition.
- *(P1).* As a check only, the referee recomputed $\langle\eta,Z_{12}\eta\rangle=1$, $\langle\zeta,Z_{12}\zeta\rangle=-1$ from the snake identity of W27, and the two compressions $u/(1+u)$ and $(1-u^2)^{-1/2}$. These are W38's to state.
- *Signs in the chart.* $a^\#(u_v)$ on an increasing wedge carries $(-1)^{\#\{x<v\}}$, which is independent of $n$ near both Fermi points because $p$ is even. So each $\psi_{\alpha,\lambda,\mu}$ is a fixed signed label. $a^*(u_{-L})a(u_L)\Omega^-_n=-\lvert R_{-1/2}\rangle$, while the opposite order gives $+$, so the sign of $\psi_-$ depends on the word order and the increasing chart fixes it.

## Changes to the brief

1. **(T) strengthened to (T$^+$).** The complement must be killed against $n^{1/4}$ for the vector and $\sqrt n$ for the two-point amplitude. This needs $\Lambda_n/\log n\to\infty$. W30 and W29 give it. The window constant is $B=1/b$, which gives $bB=1>\frac12$.
2. **Vector first.** The brief proves the heat law and then states the vector. The study proves norm convergence of the collared vector by dominated convergence over triples, and derives the angular law, its uniformity in $r$ and the spin-zero average from it. This removes a separate alias argument.
3. **No continuation in $\alpha$.** The brief proposes the Cauchy identity proved at integer $\alpha$ and continued. The ladder proof works for every real $\alpha$ directly, and no Schur-function, hook-content or Cauchy identity is cited.
4. **Two rates.** The determinant ratio converges at $O(\log^4n/n^2)$ on the window, but the coefficients converge only at $O((1+\alpha^2)\log n/n)$, because $\rho$ and $\upsilon$ move by $O(E/n)$. The numerics show this $n^{-1}$ rate. Only convergence is claimed.
5. **Domination made explicit.** The window bound $4\lvert\alpha\rvert/n\le\kappa$ turns $q_n(\alpha)$ into $\kappa^{2\alpha^2-1/2}$, and Lemma 2 item 4 sums the partitions to $(1-y)^{-2\alpha^2}$. Choosing $\kappa=(1-y)/2$ gives the summable majorant $2^{-2\alpha^2}$.
6. **Sharper amplitude law.** For every half-integer $\alpha$, $n^{\alpha^2}\lvert a_n\rvert$ converges to a non-zero limit, so each Ramond tower appears with the power of its scaling dimension. Only $\alpha=\pm\frac12$ survive the normalisation $n^{1/4}$.
7. **Wording.** "Highest vector" is used only in the $\mathfrak{sl}_2$ sense $F^\pm\psi_\alpha=0$. Virasoro primarity of $\psi_\pm$ is true by contiguity but not needed and not stated.

## Scripts and checks

No file in the repository was added or changed except the study and this review. Scratch scripts were not committed.

- Exact Lemma 1 against numerical determinants, seven cases with $L\le16$, relative error below $10^{-12}$, signs and phases included.
- (P2) against inclusion–exclusion over $n_0n_1$ for random $R$ at $n=16,24$. At $n=32$ random sets lost precision, a floating-point effect of tiny determinants.
- (P3) phase for $L=4,\dots,8,20,21$, and $\sqrt nD_n^2$ up to $n=4096$ against $C_0=0.7373907$.
- Lemma 2 in exact rationals for $\lvert\lambda\rvert\le10$ and five values of $\alpha$.
- Coefficients of $\psi_\pm$ and of two descendants at $n$ up to $2048$, and $n^{9/4}\lvert a_n(R_{3/2})\rvert=3.71$ against $3.708$.
- The two-point sum over the whole periodic band by determinants, at $b=\frac12$ for $n\le256$ and at $b=1$ for $n=128$, at $\phi=0,\frac\pi2,\pi$. Larger $n$ overflowed or lost precision and was discarded.

## Limits of this reading

- W38 was not available. (P1) to (P3) are taken as stated in the brief and checked numerically and, for the phase and $z_\pm$, by hand. If W38 states $\mathcal C$ in another form, only the two bounds on $\mathcal C$ in item 2 need redoing.
- W28, W29 and W30 were not read beyond the form of their conclusions. All of W39 is conditional on W31's inputs.
- The bracket was rederived independently, but W34's definitions of $L^\pm_{\pm1}$ were adopted as given. The identification with A5's insertion uses only equal weights, so the chirality convention does not matter.
- The result is a free-fermion overlap. Its interest for the programme is that a fixed two-site categorical observable on the exact ground state yields a definite Ramond field tower with a proof. It says nothing about fields of the cubic half-$E_8$ chain.

## Sizes

Study about 29 kB and 146 lines. Review about 10 kB.

---

## Second reading by Sonnet 5.5

*15 December 2026. Reader Sonnet 5.5, a different model from the author Opus 5.5. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), W39 as now on disk, the first part of this review, [W38](../dimer-probe.md) as now on disk with its review, [W31](../dimer-spectrum.md) in full, [W34](../dimer-stress.md) §§1 to 3, [W32](../dimer-tower.md) §§1 to 3, [A5](../annulus-fields.md) in full and [W27](../dimer-local.md) and [W20](../dimer-bank.md) for the signs. Nothing in `archive/` was used. Only this file was written. The study was not edited, so every fix below is proposed wording for the coordinator.*

### Verdict

W39 is correct with one false sentence, one stale input status and several repairs of wording and cross references. No proof step failed. Everything stays conditional on (N), (A) and (T$^+$) of W31, that is on W27 to W30.

| Point checked | Verdict |
|---|---|
| Signed Cauchy phases | **Correct.** Factorised formula $(*)$ and the phase $(-1)^Le^{\pm i\pi/4}$ of (P3) agree with W38 item 4 for every shift. |
| Zero-mode ordering | **Correct.** $\psi_-=-c^*_{-,0}c_{+,0}\psi_+$ is the annihilator-first case of W38 item 7 in the increasing chart. |
| Tilted energy | **Correct.** Read as $E_n(R)$ measured from the Neveu–Schwarz ground energy, so that it carries the Ramond offset $\delta_n^-\in(\frac14,\frac14+\frac1{4n^2}]$. The values $E=\alpha^2+|\lambda|+|\mu|$ and $P=|\lambda|-|\mu|$ are right, and the bounds taken from W31 item 2 hold. |
| Determinant normalisation | **Correct.** $M$ is W38's $O$, $|\det M(R_{1/2})|=D(R_{1/2})=D_n$ and $\sqrt nD_n^2\to C_0$. |
| Excited overlaps | **Correct.** Lemma 1 holds exactly, with $Q>0$. |
| Partition cutoff | **Correct.** The count of at most $5E^2$ correction factors and the bound $450E^4/n^2$ stand. |
| Ladder estimates | **Correct.** Lemma 2 was rebuilt from the mode operators alone. |
| Uniform convergence on compacts | **Correct**, with one clarification of the window constant. |
| Relation to A5 | **Correct**, with a normalisation note. |
| Inputs from W38, W31, W34, W32 | **Match**, with stale wording on W38. |
| Section 4, relative phase | **False as written.** $c_-/c_+=+i$, not $-i$. |

### The false sentence

Section 4 (Phases) says that the relative phase is $c_-/c_+=-i$. By the definition in the study, $c_\pm=\frac14\sqrt{C_0}e^{\pm3\pi i/4}$, so $c_-/c_+=e^{-3\pi i/2}=+i$. This is W38 item 6, which gives $\langle\Psi_{-1/2},Z\Omega_n\rangle=i\langle\Psi_{1/2},Z\Omega_n\rangle$, and the repository tests assert it. Numerically $n^{1/4}(-1)^La_n$ was $-0.151799+0.151799i$ for $\psi_+$ and $-0.151799-0.151799i$ for $\psi_-$ at $n=512$, whose ratio is $i$. Nothing in the theorem depends on the sentence, since $c_\pm$ are stated correctly.

### Inputs checked

- *W38.* (P1) is W38 items 1, 2 and the first formula of item 6. (P2) is item 3, and the sets $R(\alpha,\lambda,\mu)\subset(-\frac n2,\frac n2]$ are distinct modulo $n$, which item 3 needs after the repair in the W38 review. (P3) is items 4 and 5 at $\alpha=\pm\frac12$. The shift ratio of W39 Lemma 1 is W38's item 4 ratio, and W39 adds the signed form $i\prod\tan\delta v$. The signs agree for every $m$, since the $m+1$ negative tangents give $(-1)^{m+1}$ and the phase counts give the same factor. W38 is now on disk, so "in preparation" and "which is not written" are stale.
- *W31.* Items 1, 2 and 4 are used as stated, with $\Lambda_n=\min\{n/7,ng_n/4\pi\}$. (T$^+$) follows from the constant gap of W30 and from the polylogarithmic loss of the W29 Corollary in W31, both giving $\Lambda_n/\log n\to\infty$.
- *W34.* The displayed $E^\pm,F^\pm$ equal $L^\varepsilon_{\mp1}$ and $L^\varepsilon_{\pm1}$ of W34 §1, branch by branch, including the direction of the shift on the left branch and the weights. One sentence needs rewording. W39 writes "$T_nc^\#=c^\#T_n$ on stable modes". W34 states this for the Fock map $\tau^\sigma_n$ and for $c^\#_\mu$ acting on words, and the operators $c^\#$ do not act on $K_{1,n}$. Since $c^*c$ keeps the particle number and $D^\sigma_n$ depends on it alone, the correct sentence is $T_n(c^*_{\mu'}c_\mu\xi)=\Theta\big(a^*(u_{\kappa'})a(u_\kappa)w_\xi\otimes\chi^-_p\big)$.
- *W32.* Item 4 gives $J_n\tilde T_n\to W$ strongly with $\tilde T_n=\lambda_nT_n$ and $L$ even along $n_j=2^jn_0$ with $8\mid n_0$. The Remark is then correct. One sentence is worth adding. The signs of Lemma 0 are fixed, so $J_n\tilde T_n\psi\to W\psi$ for each triple, and the common phase $\lambda_n$ multiplies the Neveu–Schwarz and the Ramond labels alike. This agrees with $c_-/c_+\to1$ in W32 item 2 when $L$ is even.
- *Signs.* (P1) says $|u|=d^{1-L}$. By W27 §3 and W20 Lemma 1(a), $u=\nu^Ld^{1-L}$ with one sign $\nu$. Only $|u|\le\frac12$ enters, through $|z_+|\le2d^{1-L}$ and $|z_-|^2\le2$, so no estimate changes.

### Primary vectors

Without W34 the study claims "highest" only in the $\mathfrak{sl}_2$ sense $F^\pm\psi=0$. With W34 §1 one gets more, directly from the mode formula for $L^\varepsilon_m$. On each branch the occupied set of $\psi_{\alpha,\emptyset,\emptyset}$ is an initial segment $\{r\le r_\varepsilon\}$ in the index $r=\varepsilon j$, with $r_+=\alpha-\frac12$ and $r_-=-\alpha-\frac12$. For $m>0$ the normally ordered sum defining $L^\varepsilon_m$ needs an occupied $r$ with $r-m$ empty, and there is none. So $L^\varepsilon_m\psi_{\alpha,\emptyset,\emptyset}=0$ for every $m>0$ and both $\varepsilon$, and $L^\varepsilon_0=\frac{\alpha^2}2$ since $K=\alpha^2$ and $P=0$. In particular $\psi_\pm$ are Virasoro highest-weight vectors of weights $(\frac18,\frac18)$, which agrees with the lowest space of W34 item 3 on $\mathcal H_-$. By W34 item 3 also $[F^+,E^+]=2L^+_0$, and $2L^+_0=K+P=\alpha^2+2|\lambda|$ on $\psi_{\alpha,\lambda,\mu}$, which is the diagonal value that Lemma 2 item 4 computes by hand. I recommend keeping the self-contained derivation and adding this one sentence, labelled as using W34 items 1 to 3, so that the tower in item 3 is the Virasoro-primary tower and not only an $\mathfrak{sl}_2$ one. The $\mathfrak{sl}_2$ argument itself needs nothing beyond W34 §1.

### Uniform convergence on compacts

Item 4 is uniform in $r\in4\mathbb Z$ because the estimate $\lVert x_n-T_ny\rVert(\lVert x_n\rVert+\lVert y\rVert)$ holds for every unitary $U^r$ at once. Item 3 is uniform in $b\in[b_0,b_1]$ provided the energy window is fixed once with $B=1/b_0$. The text takes $B=1/b$, which depends on $b$, and the domination step then needs $\mathcal W_n$ to be the same set for all $b$. I propose the wording "take $B=1/b_0$ for all $b\ge b_0$". The tail term is then at most $n^{1/4-b/b_0}\le n^{-3/4}$. Nothing else changes, since $g$ is already taken at $b_0$.

### Exact relation to the A5 spin test

Put $V_n=n^{1/4}\Pi_nZ\Omega_n$ and $M_n(t)=\langle V_n,e^{-tK_n}V_n\rangle$. Item 5 gives $M_n(t)\to\frac{C_0}8F(t)$ for every $t>0$, where $F(t)=\sum_m\big(\frac{(1/4)_m}{m!}\big)^2e^{-t(\frac14+2m)}$ is A5's target for $h=\bar h=\frac18$, $\Delta=\frac14$, $s=0$, because A5 has $c_m=a_m(\frac18)^2$ and $a_m(\frac18)=(\frac14)_m/m!$. This is A5's hypothesis for every $b$ and $t_0$, so A5.1 to A5.3 hold with $A=\frac{C_0}8$. The filter is exact, since $U^n=1$ makes $\Pi_n=\frac4n\sum_{k<n/4}U^{4k}$ the projection onto $U^4=1$, which is A5's $\Pi_{0,N}$ with $N=n/4$ cells and $U_N=U^4$. Two remarks.

- A5 normalises with $N^\Delta$, where $N$ counts cells. With $N=n/4$ and $v_N=N^{1/4}Z\Omega_n$ the same limit reads $A=\frac{C_0}{16}$. Any $A>0$ is allowed by A5, so this is a convention to state and not an error.
- A5 aliases spin $0$ with spin $kN$. Here the Riemann sum of the uniform law of item 4 handles all aliases at once, so no further hypothesis is needed. The lattice $U^4$ turns by $e^{-i\frac{2\pi}NP}$ and A5's $U(\theta)=e^{i\theta J}$ has $J=-P$. This changes nothing for $s=0$ and $h=\bar h$.

The two vectors at energy $\frac14$ in A5.3 are the two Ramond ground vectors, as item 3 shows. A5 alone does not identify them.

### Vectors, not operators

The vector statements are right. The wording of the Answer in brief should be tightened so that the answer to "is it the translation tower of a field" is not read as an operator limit.

- Replace "Yes, as a vector and not only in two-point amplitudes" by "As a vector, and not only in two-point amplitudes". Replace "the translation tower of a field of weights $(\frac18,\frac18)$" by "the collared translation tower of two Virasoro highest-weight vectors of weights $(\frac18,\frac18)$ in the Ramond band $\mathcal H_-$".
- Replace "The theory is the free Dirac fermion in its periodic sector" by "The limit vector lies in the Ramond band of the free Dirac fermion".
- Add that $Z\Omega_n$ is produced from the Neveu–Schwarz vacuum and lands in the Ramond band, so a limiting field would have to map $\mathcal H_+$ to $\mathcal H_-$. No such field is constructed, and no operator limit of $Z$ exists in this study. The Remark on the direct limit is also a vector statement.

### Early caveats rechecked

- *Conditional.* Stands. Reduced to W31 and so to W27 to W30. W27 and W20 are reviewed. W28 to W32 and W34 are proposed.
- *Free fermion.* Stands. Only $d>1$ enters, through $z_+\to0$ and $z_-\to1$.
- *Collar.* Stands. At $b=0$ the norm of $n^{1/4}Z\Omega_n$ is about $0.386\,n^{1/4}\sqrt{(d^2+1)/(d^2-1)}$, using the repaired $\kappa_n$ of the W38 review.
- *Phases.* Stand except the $-i$ above. The sign of $\psi_-$ is tied to the increasing chart, as the study says.
- *Rotations.* Only $4\mid r$. Stands.
- *Not covered.* Stands, with the same list.

### Checks

Scratch scripts were kept in the session scratchpad and not committed. They test algebra and numerics, not the categorical input.

- *Phases and $(*)$.* At 60 digits for $L\in\{4,5,6,7,9,12\}$ and all $|\alpha|<L$, $\det M(R_\alpha)$ equalled both W38's closed phase times $D$ and the factorised formula $(*)$ to better than $10^{-40}$.
- *Lemma 1.* At 80 digits, for seven triples at each of $L=8,12,16$ (including $\alpha=-\frac52$, mixed $\lambda,\mu$ and $(1^3),(2^3)$), the exact product with $V_\delta$, $X_\delta$, the tangents and the phase matched $\det M(R)/\det M(R_\alpha)$ with relative error at most $2\times10^{-77}$. $Q$ was real and positive in every case, between $0.904$ and $1.074$. Where $3\delta E\le1$ the largest $|\log Q|$ was $5.0\times10^{-3}$ against bounds of at least $0.26$.
- *Bounds on $\mathcal C$.* For random triples with $3\delta E\le1$ at $L=16,24,40$ the largest value of $|\mathcal C|/(3(1+\alpha^2))$ was $0.27$ and of $|\mathcal C-\mathcal C(R_\alpha)|/(12(1+\alpha^2)\delta E)$ was $0.085$.
- *Energies.* For 200 random triples at each of $n=64,128$, with $E$ up to $16$, $-\frac1{4n^2}\le E-E_n\le\frac{2\pi^2}{3n^2}E^3$ and $E_n\ge0.78(E-\frac14)$ held with no violation. The identity $\sum R=L+(|\lambda|-|\mu|)+p(\alpha-\frac12)$ held exactly, which gives the rotation phase $e^{-\frac{2\pi ir}nP}$ at $4\mid r$.
- *Lemma 2.* In exact rationals, built from the mode operators on occupied sets and not from item 2, for $\alpha\in\{\frac12,\frac32,-\frac52,\frac72\}$ and $m\le7$. $\lVert E^m\psi/m!\rVert^2=(\alpha^2)_m/m!$, $[F,E]=\alpha^2+2m$ on level $m$, $F\,E^m\psi/m!=(\alpha^2+m-1)E^{m-1}\psi/(m-1)!$, and every coefficient of $E^m\psi/m!$ equals $d_\lambda\prod(\alpha+c)$ for $\alpha\in\{\frac12,\frac32,-\frac52\}$. No mismatch.
- *Item 2.* $n^{1/4}(-1)^La_n/z_-$ was computed from $(*)$ and $\mathcal C$ at $L=16,64,128$. For $\psi_\pm$ the error times $n$ was $0.0086,0.0022,0.0011$, so the rate is $n^{-2}$ there. For $(\frac12,(2,1),(1))$ the error times $n$ was $0.24,0.32,0.33$, so the rate is $n^{-1}$ as the study says, and the target is $c_+W$ with $W=\frac1{16}$.
- *Item 4.* The full band sum $\sqrt n\,\langle\varphi,e^{-bK}U^r\varphi\rangle$ at $z_-=1$ was computed as 16 inclusion–exclusion determinants, a route independent of the partition sum. At $b=\frac12$, $r=0$ it gave $0.2059,0.1676,0.1400,0.1319$ at $n=16,32,64,128$ against $0.12968$. At $b=\frac12$, $\phi=\frac\pi2$ it gave $0.0635,0.0722,0.0744,0.0750$ against $0.07522$. At $b=1$ and $n=64$ it gave $0.09166$ at $\phi=0$ against $0.09029$, and $0.06111$ at $\phi=\pi$ against $0.06138$. These reproduce W39 §5 where the sizes overlap. Larger $n$ at $b=1$ overflowed in double precision and was not used.
- *Tests.* `tests/test_dimer_annulus.py` was read only and run. 12 tests pass, and so do the 10 of `tests/test_dimer_fusion.py`.

### Test file, read only

No assertion contradicts W39 except through the sentence repaired above.

- The docstring says W39 is read from the coordinator's scratch. W39 is now on disk, and the docstring can say that the leading-order ratio is Lemma 1 with $V_\delta=X_\delta=Q=1$.
- `test_relative_product_with_partitions` uses a $2\times10^{-2}$ tolerance at $n=64$. The exact ratio differs from the leading term by $Q$, which was $0.976$ for $\lambda=(1^3)$, $\mu=(2^3)$ at $L=16$. That case is not in the test, and the cases that are there have $|Q-1|<0.003$, so the tolerance is sound but is not a margin for larger partitions.
- Nothing tests $Q>0$, the exact factors $V_\delta,X_\delta$, the bound $450E^4/n^2$ or the Riemann-sum step of item 5. A test of the exact factorisation at moderate $n$ would cover the first three.
- The tests assert $c_-/c_+=+i$ through the amplitudes, so they conflict with W39 §4 as it stands.

### Limits of this reading

- W28 to W30 were read only through the statements W31 quotes. (T$^+$) is taken as an input.
- The constants $150$ and $450$ were re-derived by counting and checked numerically on samples. I did not prove them beyond the argument in the study.
- The categorical content is nil in my checks. They see a free-fermion overlap only.
- A vector limit is not an operator limit. W39 claims none after the rewording, and I make none.
- The Remark on the direct limit rests on W32 item 4 and was read, not rerun.

### Status

After the repairs I have no remaining objection to Lemma 0, Lemma 1, Lemma 2 or items 1 to 5. The study stays conditional on W31. Under AGENTS it may be recorded as reviewed once the coordinator has applied the repairs and the W38 repairs.

## Integration, 15 December 2026

The second reading’s corrections are incorporated in the study. The sign of the periodic zero-mode flip follows the fixed factor order in W31. The site covariance determinant distinguishes the physical norm from the word norm. The two increasing-wedge amplitudes have relative phase $i$.
