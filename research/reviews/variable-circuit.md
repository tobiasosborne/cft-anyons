# Review of the proof idea in `research/variable-circuit.md`

*15 December 2026. The coordinating agent supplied the argument for W43 as a brief, from the Astra proposal for W42 to W44. Sonnet 5.5 tried to break each step, rederived it, supplied the estimates and wrote the [study](../variable-circuit.md). This is the writer's own record. It is not an independent review, and under the rule in AGENTS W43 stays **proposed** until a different model has read the study. Read were AGENTS, the README, the overview, the register, [W7](../lift.md) Lemma A, [W9](../rectangular.md), [W10](../anyon-bank.md) and [W11](../hopping.md) as cited, [W19](../fermi-bank.md) Lemma F, [W19′](../fermi-width.md) and [W32](../dimer-tower.md). W42 was not available as a file and nothing here relies on it. Nothing in `archive/` was used, nothing was delegated and nothing was staged. Only the study and this file were written.*

## Verdict

**The argument works as a stand-alone lemma.** Under (H1) and (H2) the index is a well-defined integer, a unit shift along the vacant stream corrects it without touching any other column, and index zero gives two layers of blocks with error $72\,\theta(\lfloor\ell/4\rfloor+1)$, uniformly in $M$ and in every twist. Index zero is also necessary. No step failed. Two steps of the brief were not quite right as worded and are repaired below. The constants are safe and conservative. Whether W42 supplies (H1) with one $(K,c,a)$ is not checked here.

## Repairs and precisions to the brief

1. *Rounding.* "Round $QPQ^*$ inside radius $\ell$ to a projection" is made exact. Compress to the window, $A=\Lambda F\Lambda$, and apply the spectral cut at $\frac12$. Then $\|A^2-A\|_1\le E^2$ with $E=2\theta(r+1)$, $\mathrm{rank}\,\Pi=r+J$ whenever $E+2E^2<\frac12$, and the conjugated projection differs from $P$ by at most $2E+2E^2$ in norm.
2. *"The other unitaries preserve $P$."* They preserve $P_c$ and not $\Delta_c$, so the cross-cut error is not zero. The cost is $4\|\Lambda'\Delta_c\|\le8\theta(s)$, where $\Lambda'$ projects onto the other windows. This enters $\varepsilon_1=14\theta(s)$.
3. *Integrality.* The brief gives "exponentially small corrections, hence integer by discreteness". Only convergence to zero is needed, since $\mathrm{rank}\,\Pi-r$ is an integer within $E+2E^2$ of $\mathrm{tr}\,\Delta$ for every $r$. The rate then gives $\mathrm{rank}\,\Pi=r+J$ at finite $r$.
4. *Near-block-diagonal.* "Adjacent estimates plus decay for distant blocks" needs the entries of $BQ$, and $B$ has no decay information. The study splits $Q=N+R$ at $|x-y|=\lfloor\ell/2\rfloor$. Then $BN$ is exactly banded with no entries two blocks apart, and $\|BR\|\le2\theta(s)$ by Schur. This is why windows have radius $\lfloor\ell/4\rfloor$ and not $\lfloor\ell/2\rfloor$.
5. *Polar step.* The error of the polar factor is $\|D-C\|\le\varepsilon_2$ by Weyl's inequality for singular values, which is sharper than $\|D^*D-1\|$ and gives the final factor $2\varepsilon_2$.
6. *Sign and size of $J$.* The right shift along $V$ has $J=+1$ with $J=\mathrm{tr}(QPQ^*-P)$, so the correction is $Q'=QS_V^{-J}$. The bound $|J|\le2\theta(1)$ is in terms of $K,c,a$ alone. Shifting costs the constant $e^{c(|J|g)^a}$ in $K$.
7. *Role of $a>\frac12$.* It enters only in converting $\exp(-c(\ell/4)^a)$ at $\ell=(\log N)^2$ into $N^{-A}$. For $a\le\frac12$ the same proof needs $\ell\gtrsim(\log N)^{1/a}$. Items 1 to 3 hold for $0<a\le1$.
8. *Not an approximation of $Q$.* The study says in the Answer and in §5 that $B^*C$ approximates $Q'$, and $Q$ only off the vacant columns. Item 5 proves that no two-layer unitary within $\frac14$ of $Q$ exists when $J\ne0$.
9. *Twist.* The brief's $\eta$ is $\bar\gamma$ in the W11 convention, and the lift is claimed for $\gamma=\pm1$ only. The fibre bound holds for every $|\gamma|=1$. The seam rule is $\Delta_\gamma^{-1}q\Delta_\gamma$, equal to $\Delta_\gamma q\Delta_\gamma$ at $\gamma=\pm1$.
10. *Minimum $M$.* $M\ge\ell$ suffices for the periodic partition, and then the single block may be the whole ring. $M\ge2\ell$ keeps arcs shorter than the ring for the lift.

## Checked by hand, with attempts to break it

- *Trace class.* The sum of absolute values bounds the trace norm of $[Q,P_c]$. A pair count gives $n-s+1\le n$ pairs at separation $n$ beyond the window. Self-adjointness of $\Delta$ passes the bound to $\Delta\Lambda^\perp$.
- *Cut independence and additivity.* Moving the cut by one site changes $\Delta$ by $Q\pi Q^*-\pi$, trace zero. Additivity is cyclicity of the trace for unitary conjugation of a trace-class operator, with no decay needed, so it applies to $S_V^k$ and to the block layers separately.
- *Shift index.* $S_VP_cS_V^*-P_c$ is the rank-one projection onto the first vacant site above the cut. This gives $+1$, confirmed numerically.
- *Decay after correction.* The permutation $\pi$ of $S_V^{-J}$ moves sites by at most $|J|g$, and subadditivity of $t^a$ ($a\le1$) turns this into a constant.
- *Disjointness.* Windows of $2r\le\ell/2$ sites around cuts at spacing at least $\ell$ are disjoint, and each lies on one side of every other cut. So $B'$ commutes with $P_c$.
- *Equivariance.* $b_{m+L}=T^Mb_mT^{-M}$ is consistent because the rounded projection is unique ($\frac12$ is not an eigenvalue of $A$) and the polar factor of an invertible operator is unique. So $B$ and $C$ commute with $T^M$ and have fibres at every twist.
- *Fibre norm.* $\|X_\gamma\|\le\|X\|$ for every $\gamma$ follows from Bloch–Floquet and norm continuity of $\gamma\mapsto X_\gamma$, which holds because the blocks are absolutely summable.
- *Necessity.* A two-layer unitary with finite blocks has $J=0$ by additivity with cuts at block and window boundaries. Weyl's inequality keeps the $r'$ largest eigenvalues of the compression above $\frac12$ when $\|Q-W\|<\frac14$, and Lemma R then forces $|J|\le E+2E^2\to0$.
- *Seam.* The wrapped entries pick up $\gamma^{\mp1}$, giving $\Delta_\gamma^{-1}q\Delta_\gamma$. The lift through W10 items 1, 2 and W11 item 2 repeats the paragraph of W32 item 1 without the deck copy. This is the step a second reader should check first.
- *Tail bound.* $\Gamma(z,x)\le2x^{z-1}e^{-x}$ for $x\ge2(z-1)$ and monotonicity of $te^{-ct^a}$ for $cs^a\ge4/a$ were rederived, and the closed form was compared with direct sums.
- *Possible circularity.* None. W42 supplies (H1) and (H2) and is not used in any proof. W32 is cited only for the pattern of the seam computation, which is redone.

## Independent numerical checks

An uncommitted scratch script built exact twisted fibres $e^{iA_\gamma}$ with $A$ of period $12$ and entries $\alpha e^{-|x-y|^{0.7}}$, a vacant set of four sites per $12$, line blocks by Fourier inversion, and the algorithm of item 3 on lines of $13$ and $27$ periods at $M=96$.

- For $e^{iA}S_V^k$ the cut sum was $0,1,3,-2$ for $k=0,1,3,-2$, the same at two cuts, and the index of $Te^{iA}$ was $1$, reduced to $10^{-14}$ by $S_V^{-1}$. The rounded compression had rank $r+1$ and $r$ respectively, for $r$ up to $40$. The winding of $\det Q_\gamma$ was $-J$ in this convention.
- The error $\|Q'-B^*C\|$ fell from $6\cdot10^{-2}$ at $\ell=8$ to $6\cdot10^{-4}$ at $\ell=48$, always within about ten per cent of the measured cross-cut commutator, and was the same at $\gamma=1,-1,i,e^{0.3i},e^{2i}$ to three digits. The replicated circuit was unitary to $5\cdot10^{-15}$.
- The seam rule held to $3\cdot10^{-16}$ on four random arcs and three twists.
- The sufficient condition $\theta\le\frac1{144}$ was not met in these runs, so the bound $72\theta$ itself was not tested. For $(K,c,a)=(1,1,0.7)$ it holds from $\ell\ge104$.

## Not checked

- Whether the W42 matrix satisfies (H1) with uniform $(K,c,a)$, and its index.
- The lift beyond the one-body identity, and the many-body error bound beyond $p\|\cdot\|$ by telescoping.
- The constants for $\ell$ below about a hundred, where the hypothesis $\theta\le\frac1{144}$ fails and the bound says nothing.
- Whether $\ell\gtrsim\log N$ is necessary. No lower bound is claimed.
- Any half-$E_8$ data. None is used.

## Recommendation

Register as W43 with status **proposed**, depending on W10 and W11 for item 6 only. Items 1 to 5 stand alone. A reader from another model should check Lemma R, the banded splitting of step 3 and the seam computation of item 6. W42 owes (H1) and (H2) with uniform constants, and the study should then be cited from it as an input and not the other way round.

## Independent review

*Referee Opus 5.5, 15 December 2026. A different model from the writer. Read were AGENTS, the README, the overview, the register, the study, [W11](../hopping.md) items 2 and 3, [W32](../dimer-tower.md) §1 and item 1, and, for applicability only, [W42](../variable-bank.md) and [W44](../variable-tower.md) as they stand on disk. W42 and W44 are under independent review elsewhere and were not edited. Nothing in `archive/` was used. Only the study and this file were edited.*

### Verdict

**Items 1 to 5 are correct as stated. Item 6 was right for $\gamma=\pm1$ but its statement on every block used the wrong fibre for a non-real seam factor, and this is repaired.** With that repair the study can be marked reviewed. Its use by W44 is sound provided W44 compares the circuit with the corrected operator $Q'=QS_V^{-J}$ and not with the W42 operator itself.

### Rederived

- *Trace class.* At separation $n$ there are $n-s+1$ separated pairs beyond $\Lambda^c_s$ on each side, so $\|\Lambda^c_s[Q,P_c]\|_1\le2\theta(s)$. Self-adjointness of $\Delta_c$ gives the right-hand version.
- *Integer and sign.* Lemma R was rederived line by line, including $A^2-A=-(\Lambda\Delta\Lambda^\perp)(\Lambda^\perp\Delta\Lambda)$, $|\lambda-\mathbf 1_{\lambda\ge1/2}|\le2|\lambda^2-\lambda|$, $\mathrm{tr}\,\Lambda P_c\Lambda=r$ and the decomposition of $F$. For the right shift along $V$ the range of $S_VP_c$ is $\{x\le c\}\cup\{v\}$, so $J(S_V)=+1$ and the correction is $S_V^{-J}$.
- *Correction.* $Q'$ agrees with $Q$ on every column off $V$, is periodic, has index zero, and keeps (H1) with $K'=Ke^{c(|J|g)^a}$ by subadditivity of $t^a$.
- *Localisation and constants.* Windows of $2r\le\ell/2$ sites around cuts at spacing at least $\ell$ are disjoint and each lies within $\Lambda^c_{r+1}$ of every other cut, since $\ell\ge2r$. The bound $\|B'\Delta B'^*-\Delta\|\le4\|\Lambda'\Delta\|$, the banding $\rho+2r-1\le\ell-1$ against a block gap of $\ell+1$, and the chain $3E+8\theta=14\theta$, $2\varepsilon_1+4\tau=36\theta$, $2\varepsilon_2=72\theta$ are right. The block lengths lie in $[\ell,2\ell-1]$ for every $M\ge\ell$.
- *Necessity.* A two-layer unitary of bounded blocks has index zero, and Weyl's inequality with Lemma R forces $J(Q)=0$ when $\|Q-W\|<\frac14$.
- *Tail bound.* $\Gamma(z,x)\le2x^{z-1}e^{-x}$ for $x\ge2(z-1)$ follows from $t^{z-1}\le x^{z-1}e^{(z-1)(t-x)/x}$. The change of variables and the width estimate at $a>\frac12$ are right.
- *Many particles.* On vectors built from $\mathrm{ran}\,\Pi_{V^c}$ the fibre $S^J_{V,\gamma}$ is the identity, and telescoping over tensor factors gives the factor $p$.

### Twist conventions

- *Fibre against W11.* The fibre of the unit shift at $\gamma$ sends $e_{M-1}$ to $\gamma^{-1}e_0$, while W11's $s_\gamma$ sends it to $\gamma e_0$. So $s_\gamma$ is the fibre at $\bar\gamma$, and $s_\gamma^k(q\oplus1)s_\gamma^{-k}=\Delta_\gamma q\Delta_\gamma^{-1}=X_{\bar\gamma}$. A random arc through the seam at $\gamma=e^{0.7i}$ confirmed this to $10^{-16}$, with $X_\gamma$ off by $0.7$. At $\gamma=\pm1$ the two coincide, which is all that W32, the dimer bands and the many-body bound use. Item 6 had claimed $\Lambda^p(L_\gamma)$ on every block $(p,\lambda)$, and a block with non-real $\lambda$ sees $L_{\bar\gamma}$. The statement and proof now say so.
- *W42's parameter.* W42's $\eta$ is the fibre parameter of this study, and its W11 seam factor is $\bar\eta$, as W42 §1 says. The old sentence "W42's $\eta$ is $\bar\gamma$" read $\gamma$ as the fibre parameter and was corrected.
- *Double cover.* The seam rule was checked directly from the fibre sum, with no deck copy. Rows after the seam and columns before it pick up $\gamma^{-1}$, the reverse pairs $\gamma$. This agrees with the deck computation of W32 item 1 at $\gamma=\pm1$.

### Applicability to W42 and W44

- *Hypotheses.* W42 item 3 gives (H1) with $a=1/s_0$ and constants uniform on the ratio range, so item 4 needs $s_0<2$, as W42 notes. The vacant detail slots of the W42 layout are $M$-periodic with gaps at most $7+4/\delta$, which gives (H2). $|J|\le2\theta(1)$ then keeps $K'$ uniform.
- *Corrected operator.* What W43 supplies is $\|Q'_\gamma-B^*_\gamma C_\gamma\|$ small. W44 input (C) writes $\sup_\gamma\|G^\gamma-Q^\gamma\|\le\varepsilon'_N$, and this holds only with $Q^\gamma$ read as the fibre of the corrected $\mathbf Q=Q'$. W44 item 3 applies the bound to $Fw_N(\xi)\otimes\chi$, which has no particle on the vacant stream, so its conclusion survives with $\Lambda(\mathbf Q^\gamma)$ in place of $\Lambda(Q^\gamma)$. Any use of (C) on all of $\Lambda\mathbb C^M$, such as the bank hypothesis H4 of W23 in W44 item 9, must take $Q'$ as the bank. Whether W23's other hypotheses then hold for $Q'$ is for the W44 review. They concern coarse and filled columns, where $Q'=Q$.
- *W44 gate formula.* W44 item 3 states the lift for every $|\gamma|=1$ with $s_\gamma$, and the same conjugation applies off $\gamma=\pm1$. Its norm bounds are unaffected, since they hold at every twist.
- *Sizes.* The lift needs $M\ge2\ell$, which is now in the statement of item 6. W44 uses $\ell=\lceil(\log N)^2\rceil$ and $M\ge N$, so this holds for large $N$.

### Changes

1. Item 6 now reads $\mathfrak L=\Lambda^p(L_{\bar\gamma})\otimes1$, equal to $\Lambda^p(L_\gamma)\otimes1$ for $\gamma=\pm1$, and assumes $M\ge2\ell$.
2. §1 states the two twist conventions and their relation, and W42's $\eta$ correctly.
3. §5 gains the downstream use with $Q'$ and the scope for non-real twists. §7 records the convention check.

### Gaps

- The letter $c$ is both the decay constant of (H1) and the cut. The text is unambiguous in context and was left alone.
- The index of the W42 operator is not computed, and the bound $72\theta$ is not tested numerically below $\ell\approx100$, as the writer says.
- Nothing here was checked on categorical data.

## Integration check, 15 December 2026

The fibre at $\bar\gamma$ puts $\gamma$ on a row after the seam and a column before it, as does conjugation by the physical shift. The lifted unitary in item 6 is an arc operator on the punctured spaces. A seam term need not be a morphism of the open chain. This clarification leaves the block action intact. The Gevrey estimate in the second theorem of W42 gives (H1) uniformly in the stated ratio range. The numerical index observed in the W42 reading now has a separate proof in W45.
