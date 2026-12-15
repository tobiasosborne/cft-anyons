# Review of `research/dimer-ward.md`

*Referee Sonnet 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee tried to break it, rederived each step, repaired the points listed below and wrote the study. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), and [W31](../dimer-spectrum.md), [W34](../dimer-stress.md) and [W38](../dimer-probe.md) in full. W11 and W27 were used only as W34 and W38 cite them. W40 was in preparation and was not read, so its two inputs are taken as stated in the brief. Nothing in `archive/` was used. Since the referee also wrote the study, W41 stays proposed until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| The commutator difference $(L_m^R-L_0^R)G-G(L_m^{NS}-L_0^{NS})$ collapses to seam hops of length one and two | **Correct and exact.** $G$ is the identity in the site basis, so only $d\Gamma$ of the one-body difference survives. Scalars cancel because one $E_n$ serves both bands. The seam matrices are rederived below. |
| $E_k-E_0$ difference $-\frac n{2\pi}(e^{-ik\pi/n}-1)(|0\rangle\langle n-1|+\text{h.c.})$ | **Correct only if "h.c." is read as transpose.** The entries $\langle0|\cdot|n-1\rangle$ and $\langle n-1|\cdot|0\rangle$ are equal, so the matrix is complex symmetric. A Hermitian reading puts $\bar a_E$ on one entry and changes the limit. |
| $P_k-P_0$ difference only at $y=n-2$, $\frac{in}{4\pi}(e^{-2\pi ik/n}-1)$ | **Correct.** The $y=n-1$ term has weight $1$ for every $k$ and cancels. |
| Both differences converge, with errors $O(n^{-2})$ | **Repaired.** The seam coefficients differ from their limits by $O(1/n)$. The $O(n^{-2})$ is the coefficient error of W34 item 2. The vanishing after $n^{1/4}$ follows from convergence of the rescaled overlaps and not from a rate. |
| Interpolants $\frac{1-\rho H}z$, $1-H$, $z-(z-\tau)H$ and the four entries | **Correct,** for any equal $p$ and not only $p=\frac n2$. Entries reproduced to $10^{-15}$. |
| $\tau\to-2i\alpha$, $\tau_2\to0$, $\rho\to e^{-i\pi\alpha}$ on fixed words | **Correct.** Derived from the reference sums, with $\tau^{(0)}=-i+\tan\frac\pi{2n}$ and $\tau_2^{(0)}=0$ exactly. |
| Length-one terms $\to0$ | **Correct but for a different reason.** $N_{n-1,0}\to-i\alpha$ and $N_{0,n-1}\to i\alpha$ are each of order one. They cancel because the hop is symmetric. |
| Seam trace $\to\frac m2\alpha^2$ at both chiralities | **Correct.** The sign comes out as for a positive weight. An exact closed form at every $n$ was added. |
| Ward for $Z$ by charge preservation | **Correct,** once $\mathsf Z=c(\alpha)\mathsf G$ is shown as an identity of forms at every $n$ up to $C_n$. $c(\pm\frac12)=\pm\frac i4$ was derived and not assumed. |
| $\mathrm W_m\mathsf Z=\frac m8\mathsf Z$ | **Correct** for $Q=0,-1$. For other $Q$ the weight is $\frac12\alpha^2$ and both sides vanish by (S). |
| Optional current Ward identity $[J_m^\varepsilon,\mathsf G]=\varepsilon\alpha\mathsf G$ | **Correct.** No $m-0$ subtraction is needed. A current is $O(1)$ per bond and not $O(n)$, so its seam term is finite for every $m$ and equals $\varepsilon\alpha$ in the limit. |
| Cyclicity by partition counting, coherent vertex form | **Correct.** Linear independence comes from the Gram matrix and the count from Maya diagrams. |
| Polynomial block bound $\exp(\sum\alpha^2/m)$ | **Correct** as $e^{\alpha^2H_M}$ for two chiralities. It holds within one sector pair, with that pair's lowest overlap as the constant. |

## What was rederived

- *Site-basis modes.* The bond $\beta_y$ with twist $\gamma$ has seam entries $-\gamma$. Then $\mathsf e_k$ has seam entries $-\frac n{4\pi}\gamma e^{-ik\theta/2}$ because the weight at $y=n-1$ is $e^{ik\theta(n-\frac12)}$. For $\mathsf p_k$ the commutators at $y=n-2$ and $y=n-1$ carry $\gamma$ and the weights $e^{-ik\theta}$ and $1$.
- *Trace identity.* $\langle R|d\Gamma(X)|S\rangle=\langle R|S\rangle\sum X_{ab}N_{ba}$ from the rank-one determinant lemma, so the brief's $P_{xy}$ is $N_{xy}=\langle a_y^*a_x\rangle$ and the pairing is transposed.
- *Interpolation.* For $x=n-1,n-2$ the NS factor $z_s^x=-z_s^{x-n}$ turns the coefficient extraction into $Q(0)$ and $Q'(0)$. For $y=n-1,n-2$ the R factor $z_r^n=1$ turns the targets into $1$ and $z_r$. The expansions $\rho H=1+\bar\tau z+\frac12(\bar\tau^2+\bar\tau_2)z^2+\cdots$ and $H=1+\tau z^{-1}+\frac{\tau^2+\tau_2}2z^{-2}+\cdots$ give the four entries.
- *Exact seam trace.* $\mathrm{tr}(\delta N)=\frac12\{-a_E\,\mathrm{Re}\,\tau+\frac\varepsilon2a_P(\mathrm{Re}\,\tau^2-i\,\mathrm{Im}\,\tau_2)\}$.
- *Fixed-label limits.* Geometric sums give $\sum_{S_0}z=\csc\frac\pi n$, $\sum_{R_0}z=e^{i\pi/n}\csc\frac\pi n$ and $\sum z^2=0$ for both references. Each flip on branch $\varepsilon$ moves $z$ to $\varepsilon i$ and $z^2$ to $-1$.
- *Probe factorisation.* $\mathsf Z_n=(1-u_p^2)^{-1/2}C_n\mathsf G_n$ exactly, from W38 items 1 to 3, and $C_n\to c(\alpha)$.
- *Currents.* The current symbol $\frac12(1+\varepsilon\sin(\kappa+\frac{k\theta}2))$ is chiral to $O(n^{-2})$. Its seam difference is $\frac{\varepsilon e^{-ik\theta/2}}{2i}(|n-1\rangle\langle0|-|0\rangle\langle n-1|)$, which has expectation $-\frac\varepsilon2e^{-ik\theta/2}\mathrm{Im}\,\tau\to\varepsilon\alpha$. The Schwinger term of shifts is $m$ in all three reference seas.
- *Bound.* $e^{ca^*}e^{-ca}=e^{c^2/2}e^{c(a^*-a)}$ with $c_m^2=\alpha^2/m$, and only modes up to $M$ act on the two blocks.

## Changes to the brief

1. **Transpose.** The "+h.c." of the $\mathsf e$ seam difference must be read as the transpose. Read as a Hermitian conjugate it would flip the sign of one entry in the limit and bring the antisymmetric combination $N_{0,n-1}-N_{n-1,0}\to-2i\alpha$ into the energy term, which is the current term and not the energy term.
2. **Error rates.** The seam coefficients are $O(1/n)$ off. The step "multiply by $n^{1/4}$ and the errors vanish" is a statement about bounded sequences and so depends on (E). It is not a rate.
3. **Length-one terms** cancel by symmetry, not by smallness.
4. **The $L_0$ constant.** The $m-0$ combination uses the Ramond $L_0$ with its $\frac18$. A lattice identity with the scalar $c_n$ cancels exactly, and the reference value $\frac12\delta_n^-\to\frac18$ of W34 item 2 is what supplies the constant on the limit side. Dropping it breaks the numerics.
5. **Weight for all $Q$.** The same identity gives $\frac12\alpha^2$ for every charge pair, consistent with $|\langle R|S\rangle|\sim n^{-\alpha^2}$ and with $9/8$ at $Q=1$. Only (S) turns it into $\frac18$.
6. **Direction.** The opposite order follows by adjoints, and the sign of $m$ does not flip once all $m\in\mathbb Z$ are included. The brief's "with $-m$" is the intermediate step.
7. **Forms, not commutators.** The lattice commutator $[L^{\varepsilon,n}_m-L^{\varepsilon,n}_0,Z]$ is not needed. Its matrix elements between fixed labels equal the form expression by W34 item 2 and adjointness, which is item 4 of the theorem.
8. **Orbital forms of W34 item 2.** W34 states item 2 for $T_n$. The orbital version used here follows from the injectivity of $D^\sigma_n$ on $p\ge p_0$.
9. **Current branch.** For the bonus the brief's "subtract respective filled means" is unnecessary at $m\ne0$. It is only the consistency check at $m=0$, where the same trace gives $\varepsilon\alpha$ and reproduces the half charge shift of the Ramond reference.

## Attempts to falsify

- The site-basis modes for both twists reproduced the W34 symbols at $n=32$ to $10^{-14}$. The R-minus-NS differences matched the two seam formulas to $10^{-15}$ for $k=1,3,-2$.
- The four interpolation entries and the closed form of the trace matched numerical inversion to $10^{-15}$ for pairs with $Q=0,-1,1$ and mixed flips, at $n=64$.
- With the limit actions of $L^\varepsilon_m$ on determinants, the ratio $\mathrm W\mathsf G/(m\mathsf G)$ at both chiralities and $m=\pm1,\pm2$ approached $\frac18$ at $Q=0,-1$ and $\frac98$ at $Q=1$, with imaginary parts halving per doubling of $n$ from $n=64$ to $256$.
- For the probe, the ratio was $0.1571,0.1412,0.1331$ at $n=96,192,384$.
- The current ratio matched $\varepsilon\alpha$ at $n=96$ for all pairs tried.
- $n^{\alpha^2}|\langle R|S\rangle|$ converged to $\sqrt{C_0}$ for $Q=0,-1$ and to $2.1188$ for $Q=1$.
- A direct attempt to prove (E) for all labels from the lowest overlaps failed. The lattice label matrices contain $O(n^{-2})$ entries on labels that vanish in the limit, and nothing bounds $\mathsf G_n$ there.

## Gaps and caveats

- (E) and (S) are W40's and were not checked beyond the scaling diagnostic at five labels.
- The core theorem is formal in the sense of forms on finite labels. No operator, domain, field or distribution is claimed.
- Part B is per sector pair. The constant $\mathsf G_0$ and its growth with the charges are not controlled by this argument.
- The Weyl identity and the partition count are cited as standard. Their one-line proofs were not written out.
- No categorical instance, no seam pair $(n-1,0)$ for the probe and nothing at $x\ne0$.
- The study stays proposed. It has had one reader.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W41 | Assume the fixed-label convergence (E) and selection (S) of W40 for the bare identity between the NS and R orbital Focks. Then the limit forms $\mathsf G$ and the probe form $\mathsf Z=c(\alpha)\mathsf G$ obey $[L^\varepsilon_m,\mathsf F]-[L^\varepsilon_0,\mathsf F]=\frac m8\mathsf F$ for both chiral stress modes of W34 and all $m\in\mathbb Z$ at $Q=0,-1$. The seam trace is exact, $\mathrm{tr}(\delta N)\to\frac m2\alpha^2$. Part B derives $[J^\varepsilon_m,\mathsf G]=\varepsilon\alpha\mathsf G$, a coherent-vertex form per sector pair and the bound $e^{\alpha^2}(1+M)^{\alpha^2}$. | Trivial puncture, $n=4L$, sesquilinear forms on finite labels. No operator, field, sector theory or CFT claim. Part B is per sector pair with an uncontrolled lowest overlap. | W31, W34, W38, W40 | proposed | [study](../dimer-ward.md), this review |

## Independent review

*Referee Opus 5.5, 15 December 2026. A different model from the writer. Read were AGENTS, the README, the overview, the register, the study, [W34](../dimer-stress.md) §1 and items 1 to 3, [W38](../dimer-probe.md) items 1 to 5 and [W40](../dimer-matrix.md) as it now stands on disk, with its first review. W40 is itself under independent review elsewhere and was not re-reviewed here. Nothing in `archive/` was used. Only the study and this file were edited.*

### Verdict

**The core theorem is correct as stated, conditional on W40 items 1 and 4.** No error was found in Lemma 1, Lemma 2, items 1 to 4 or Part B. Four precisions were made and one result was added. The study can be marked reviewed for items 1 to 4 and Theorem B items 1 and 2, conditional on W38 and W40, which are proposed. Theorem B item 3 was written by this referee and needs a further reader.

### Rederived

- *Seam coefficients.* From W34 §1 the twisted bond is $\beta_{n-1}=-\gamma(|0\rangle\langle n-1|+|n-1\rangle\langle0|)$. The weight $e^{ik\theta(n-\frac12)}=e^{-ik\theta/2}$ gives the symmetric entry $\frac12a_E(k)$ with $a_E=-\frac n{2\pi}(e^{-ik\pi/n}-1)\to\frac{ik}2$. For $\mathsf p_k$ the commutators at $y=n-2$ and $y=n-1$ are $\gamma(|n-2\rangle\langle0|-|0\rangle\langle n-2|)$ and $\gamma(|n-1\rangle\langle1|-|1\rangle\langle n-1|)$ with weights $e^{-ik\theta}$ and $1$. The second cancels after subtracting $k=0$, and the first gives $\frac\varepsilon2a_P$ with $a_P\to\frac k2$. Both $\lambda^\varepsilon_m[\gamma]^*=\lambda^\varepsilon_{-m}[\gamma]$ and the reality of $c_n$ were checked, since both are needed to move the Ramond mode across and cancel the scalars.
- *Leading sign.* With R in the bra, $\mathsf G_n(\Lambda^-_{-m}\eta,\xi)-\mathsf G_n(\eta,\Lambda^+_m\xi)=\langle v,d\Gamma(\delta^\varepsilon_m)w\rangle$ with $\delta$ R minus NS. The limit $s^\varepsilon_n(m)\to\frac12\cdot\frac\varepsilon2\cdot\frac k2\cdot(-4\alpha^2)=\frac m2\alpha^2$ uses $\varepsilon k=-m$. This is the sign of a positive weight in the convention $[L_0,L_m]=-mL_m$ of W34.
- *Interpolation.* The four entries of $N$ were rederived from $Q_{n-1}=1-H$, $Q_{n-2}=z-(z-\tau)H$ and $Q_0=(1-\rho H)/z$, including $(\log H)''(0)=\bar\tau_2$. The trace pairing $\sum X_{ab}N_{ba}$ and the combinations $-\mathrm{Re}\,\tau$ and $\frac12(\mathrm{Re}\,\tau^2-i\,\mathrm{Im}\,\tau_2)$ are right.
- *Fixed labels.* $\tau^{(0)}=-i+\tan\frac\pi{2n}$, $\tau_2^{(0)}=0$ and $\rho^{(0)}=-i$, and each flip moves $z$ to $\varepsilon i$ and $z^2$ to $-1$. So $\tau\to-2i\alpha$, $\tau_2\to0$ and $\rho\to e^{-i\pi\alpha}$. These agree with W40 item 5.
- *Excited labels.* Item 1 at excited labels rests on the exact orbital form of W34 item 2 and on (E) at the finitely many labels of the lattice matrices, including those whose limit coefficient is zero. The argument is complete.
- *Probe.* $\mathsf Z_n=(1-u_p^2)^{-1/2}C_n\mathsf G_n$ is W40 item 1, and $c(\pm\frac12)=\pm\frac i4$ is W40 item 5. Remark (iii) agrees with W38 item 6 and with $\ell=1$ in W40 item 4.
- *Part B.* The current symbol, its seam difference $\frac{\varepsilon e^{-ik\theta/2}}{2i}(|n-1\rangle\langle0|-|0\rangle\langle n-1|)$, the limit $\varepsilon\alpha$, the two commutation identities of the vertex form, the induction and the Weyl bound $e^{\alpha^2H_M}$ were rederived.

### Inputs checked against W40

- (E) is W40 item 4 at equal $p$ and item 1 at unequal $p$. W40's $g_n$ uses the W31 word, the factor $(-1)^Ln^{1/4}$ and the charge $Q=q_+(\lambda)-q_+(\mu)$ with $\lambda$ Ramond, exactly as here. The sign caveat about increasing wedges is therefore void and was replaced.
- (S) is the case distinction of W40 item 4. Item 1 of this study holds for every $Q$, and (S) enters only in turning $\alpha^2$ into $\frac14$, as the study says.
- W38 item 2 is used at general even $p$ through W40 item 1, whose first review checked that extension.

### Changes

1. *Inputs.* The question, §1, §5 and §7 now cite W40 items 1 and 4 instead of a planned study.
2. *$m=0$.* Both sides of the Ward identity vanish at $m=0$ by definition. The proof of item 1 now says so, since Lemma 1 assumes $m\ne0$.
3. *Unequal $p$.* A sector pair with unequal $p$ carries $\mathsf G=\mathsf Z=0$ and $\alpha$ is undefined there. §1 now says that every identity holds there trivially.
4. *Lemma 1(b).* The derivative of the rank-one determinant is $\langle a_x^*a_y\rangle=N_{yx}$. The displayed formula for $N_{xy}$ was right, but the text silently exchanged $x$ and $y$. The exchange is now stated.
5. *Theorem B item 3, added.* On a sector pair with $\alpha=\pm\frac12$ the two ground labels fill consecutive blocks $S$ and $R=S+\alpha$ of $p=\frac n2+O(1)$ levels. The W38 modulus depends only on differences, so a common integer translation changes nothing and the overlap is a function $e^{f(p)}$ of $p$ alone, for both signs of $\alpha$. An exact sine product gives $f(\frac n2+1)-f(\frac n2)=-\log\cos\frac\pi{2n}$, and $f(p+1)-f(p)\to0$ at fixed $p-\frac n2$. So $|\mathsf G_0|=\sqrt{C_0}$ at every charge. With (S) each sector meets at most two others, and Cauchy–Schwarz gives the single bound $2\sqrt{C_0}e^{1/4}(1+M)^{1/4}$ for all vectors of energy at most $M$. This answers the unbounded sum on charges for the limit forms. It gives nothing uniform in $n$ and does not replace W40 item 6.

### Gaps

- Conditional on W40, W38 and W34 (H1) and (H2). W40 and W38 are proposed.
- No rate is claimed in item 1. The seam coefficients are $O(1/n)$ off their limits and the lattice coefficients $O(n^{-2})$, and nothing controls the rate of (E).
- Theorem B item 3 has one reader, this referee. Its numerics are in §6 of the study.
- No operator, field, sector or categorical instance, as the study says.

## Independent check of the amended Theorem B

*Referee Sol, 15 December 2026.* **The amended proof establishes items 1–3** for the limit forms on finite labels, assuming (E) and, for the uniform bound, (S). I checked the argument against W34's reference fillings and $L_0$ convention and W38's overlap formula and base constant.

- The difference of the two forms satisfies the same Ward relation, with the scalar still multiplying that difference. At positive mode number, a creation on the bra is removed while the annihilation on the ket commutes through its word and either contracts a creator or kills the ground. At negative mode number with ground bra, the only surviving term is the shorter ket with coefficient $-\varepsilon\alpha$. Both steps strictly decrease total oscillator word length. The two vertex commutations give the same Ward sign, since $[A^*,J^\varepsilon_{-m}]=\varepsilon\alpha$ and this scalar is real.
- The energy cutoffs truncate both lowering exponentials in the matrix element at $M$. Each one-mode Weyl factor has norm $e^{\alpha^2/(2m)}$, so the two branches give $e^{\alpha^2 H_M}$. W34's Ramond constants contribute to total energy and cancel when measuring the excitation from a sector ground.
- Filling consecutively from each edge minimizes energy at fixed charges. The occupied Ramond right zero mode and empty left zero mode give momentum endpoints $L+q^++Q$ and $-L+1-q^-+Q$, with $q^\pm$ the NS charges. Both endpoints differ from their NS counterparts by $Q+\tfrac12$. For the two surviving shifts, W38 gives the same modulus by reflection. Counting cross differences in the consecutive blocks gives the displayed $f(p+1)-f(p)$. At $p=n/2$ the squared ratio of the two sine products is $n$, leaving $-\log\cos(\pi/(2n))$. Each fixed step away from $n/2$ changes that recurrence by a finite sum of logs of cosines tending to zero. Telescoping therefore gives the same $\sqrt{C_0}$ on every fixed surviving pair. Equality of particle numbers and (S) give degree at most two on each side of the sector pairing, yielding the stated factor of two by Cauchy–Schwarz.

This check used the cited dependencies as inputs and added no numerical tests. The uniformity concerns the limiting form between energy cutoffs. The proof takes the size limit at fixed charges, so it supplies no lattice bound uniform in charges or size.

## Integration check, 15 December 2026

GPT-6.3 Astra verified the new uniform bound using the sector ground blocks and the half-integer sine product. At $p=n/2$ the ratio of the two squared sine products is $n$, cancelling the factor $1/n$ in the next determinant. For fixed changes in $p$ all additional factors tend to one. The sector incidence graph has at most two edges at each endpoint, giving the factor two on summing the bounds.

Two details of the proof needed correction. The difference of the two proposed vertex forms satisfies the same current Ward relation, so the scalar multiple of the difference stays in the induction. It vanishes at the previous induction step. The right branch of the periodic reference includes $r=0$, so at charge $q$ its filling stops at $r=q$ inclusive. Both are now explicit, and the independent Sol reading above covers these amendments. The estimates concern the limiting forms on the finite-energy span. W38 and W40 have independent reviews on the statements used here.
