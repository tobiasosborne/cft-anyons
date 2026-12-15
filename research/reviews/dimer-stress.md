# Review of `research/dimer-stress.md`

*Referee Fable 5.2, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee tried to break it, rederived each step, repaired the points listed below and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md) in part, the [register](../README.md), [A2](../annulus-lattice.md), [W11](../hopping.md), [W20](../dimer-bank.md) Lemma 1, [W22](../fermi-routing.md) §1, [W24](../dirac-net.md) §1 to §4, [W25](../fermi-limit.md) §1, [R10](../chiral-energy.md) and [R11](../integration.md). [W31](../dimer-spectrum.md) appeared on disk during the writing and was read for §1, Lemma 1 and item 1 only. W28 to W30, W32 and W33 were not read. Nothing in `archive/` was used. Since the referee also wrote the study, W34 stays proposed until a different model has read it.*

## Verdict

| Item | Verdict |
|---|---|
| W34.1 symbols | **Accepted.** Both signs of the brief are right. Checked by hand and numerically. |
| W34.2 labels and products | **Accepted with a correction.** The edge terms sit at the Fermi point $\mathrm{sgn}(-\varepsilon m)\frac\pi2$. For $m>0$ that is the opposite branch, with vanishing symbol. |
| W34.3 Virasoro | **Accepted.** $c=1$, $h=0$ and $h=\frac18$, with a truncation proof of the central term. |
| W34.4 energy bounds | **Accepted with a repair.** Cauchy–Schwarz gives only a form bound. The energy shift turns it into (B). The periodic zero mode needs separate counting. |
| W34.5 integration | **Accepted.** R10 and R11 apply as written. The cover statement is new relative to the brief. |
| W34.6 uniform bound | **Accepted with explicit constants** and with the alias rule $E_{k+n}=-E_k$, $P_{k+n}=P_k$. |
| W34.7 exponentials | **Accepted with a repair.** The brief's direct comparison does not close. Lemma T replaces it. |
| W34.8 locality and signs | **Accepted.** The commutation statement is conditional on the families $X_n$. |
| Hypothesis (H2) | **Not checked.** It is W31 item 1 with positivity of each penalty term, and W31 is proposed. |

## What was checked

- *Bonds.* $(\sum_yg(y)\beta_yu)(x)=-g(x-1)u(x-1)-g(x)u(x+1)$ on twisted functions, so the seam needs no separate case. $[\beta_y,\beta_{y+1}]=|y\rangle\langle y+2|-|y+2\rangle\langle y|$.
- *Symbols.* $-\frac n{2\pi}\cos(\kappa+\frac{k\theta}2)$ and $-\frac n{4\pi}\sin(2\kappa+k\theta)$. At $\kappa=\varepsilon'\frac\pi2+\theta j$ the chiral combination is $\frac n{4\pi}(\varepsilon'\sin\theta a+\frac\varepsilon2\sin2\theta a)$, which is $\varepsilon a+O(a^3n^{-2})$ on the branch $\varepsilon'=\varepsilon$ and $O(a^3n^{-2})$ on the other. With $k=-\varepsilon m$ and $r=\varepsilon j$ the limit is $e_r\mapsto(r-\frac m2)e_{r-m}$.
- *Reference values.* $\sum\cos\theta j=\csc\frac\pi n$ over the $2L$ half-integers, so $E_n$ is the antiperiodic sea energy. The periodic sea has energy $-2\cot\frac\pi n$ and offset $\frac n{2\pi}\tan\frac\pi{2n}$. $\langle P_{0,n}\rangle=0$ on both, the unpaired mode $\frac\pi2$ giving $\sin\pi$.
- *One-body bracket.* $[\ell_m,\ell_l]=(m-l)\ell_{m+l}$ by expanding the two products.
- *Central term.* Truncation to $|r|\le N$ makes every second quantisation a finite sum. The boundary terms of $[A,B]$ live among unflipped indices on one side of the sea and are killed after normal ordering. The trace reduces to filled–empty pairs. The three sums are $\frac1{12}(m^3-m)$, and twice $\frac1{12}(m^3+2m)$ for the two periodic branches, whose zero mode is filled on the right and empty on the left. Both periodic assignments give $h=\frac18$.
- *Weights.* $|r-\frac m2|^2\le(1+|m|)(1+|r|)(1+|r-m|)$ for all real $r,m$, from $M^2\le(1+M)(a+|m|)$ with $M$ and $a$ the larger and smaller modulus.
- *Shift.* $L_m$ maps the eigenspace $E$ of $K$ to $E-m$, and $(1+E-m)\le(1+|m|)(1+E)$.
- *Core.* Eigen-expansions converge in the graph norm of $1+K$ and R10 B3 bounds $T(f)$ by it.
- *Lemma T.* The derivative identity with $AR=1+iR$ and the two replacements of $R_nT_n$ by $T_nR$. No boundedness of $A_n$ uniform in $n$ is used.
- *Signs of space and time.* Transport gives $T(f)\mapsto T(f(\cdot-t))$. With $a=-x$ on the right branch the density at $x$ comes from $x-t$ after time $t$, a right-mover, in agreement with the slope $+2$ of $-2\cos\kappa$ at $+\frac\pi2$ and with W24 §1 and §4.

## Repairs to the brief

1. *Form bound versus (B).* "Cauchy with $\sum(1+|r|)\lVert a_r\xi\rVert^2$" bounds $\langle\eta,L_m\xi\rangle$ by $\lVert(1+K)^{1/2}\eta\rVert\lVert(1+K)^{1/2}\xi\rVert$ and nothing more. A direct operator bound by this route loses a factor $\sqrt N$ in the number of excitations. The study inserts $\eta=L_m\xi_E$ and the shift, which gives (B) with constant $4(1+|m|)^2$.
2. *Zero mode.* On a periodic branch one excitation costs no energy, so the number of excitations is bounded by $1+N_1$ and not by $2N_1$.
3. *Where the edge terms are.* The brief says that stable words give fixed edge contributions. True, but the edge is at the Fermi point in the direction of the shift, which for $m>0$ belongs to the other branch. Those terms survive at finite $n$ with coefficient $O(n^{-2})$. The count $|m|+2q+1$ is unaffected.
4. *Aliases.* The position-space smearing equals $\sum_{m\in\mathbb Z}\hat f_mL^{\varepsilon,n}_m$ with $E$ antiperiodic and $P$ periodic in $k$ modulo $n$. So the bound must hold for every integer $m$, and the scalar term reappears at multiples of $n$. The crude bound $n^2<256m^2$ covers $|m|>n/16$.
5. *Exponentials.* Duhamel between $e^{it\Theta_n}T_n$ and $T_ne^{itT}$ needs the generator comparison on $e^{isT}\xi$, which leaves the label span. Convergence on a core is enough only through resolvents. Lemma T does this with one derivative identity.
6. *Products.* Products converge because $L^{\varepsilon,n}_mT_n\xi$ is exactly $T_n$ of a finite combination of labels. This needs (H1) for single bonds, not only for $H_n$, and W11 Step 4 provides it.
7. *Cover.* The brief asks for the lift "as in R11". The study adds that $e^{2\pi iL^\varepsilon_0}$ is the branch parity on $\mathcal H_+$ and $e^{i\pi/4}$ on $\mathcal H_-$, so the turns that act trivially on $\mathcal H$ are those with $a+b\equiv0$ mod $8$.
8. *Naming.* The brief's finite smearing is called $\Theta^\varepsilon_n(f)$, to keep $T_n$ for the label maps.

## Attempts to break it

- *Deep modes.* A shift by $|k|\theta\le\frac\pi4$ cannot carry an unflipped filled mode to an unflipped empty one except across one end of the sea. So modes near $\kappa=0$ and $\kappa=\pi$, where the symbol is of order $n$, never contribute on a fixed word.
- *Mixing of bands.* The lattice mode is one operator on $K_{1,n}$. It preserves each band by (H1) and (H2), and the bands are orthogonal eigenspaces of the bend. No term connects them.
- *Threshold of $D^\sigma_n$.* Stable words have about $n/2$ particles and $d\Gamma$ keeps the particle number, so the threshold $p_0$ never enters.
- *Second periodic ground vector.* The flips $\{(+,0),(-,0)\}$ give a second vector of energy $\frac14$ and weights $(\frac18,\frac18)$. Item 3 holds on it, since the relations are proved on all of $\mathcal D_{\rm fin}$.
- *Ordering signs.* The same CAR word defines a label and its lattice image, so $\tau_n$ intertwines $c^\#$ exactly on stable words and no sign can differ between the two sides.
- *Odd intermediate words.* A single $c^*c$ keeps parity, so every intermediate vector lies in the even space where $D^\sigma_n$ is defined.
- *Mixed commutator at finite $n$.* The one-body operators $\lambda^{+,n}_m$ and $\lambda^{-,n}_l$ do not commute. The diagnostic expectation of their commutator in the sea vanishes to rounding, which is a symmetry of the sea and not commutation.
- *Limit locality.* Item 8 does not claim that $e^{it\overline{T(f)}}$ acts geometrically on anything but the stress tensors. A reader who needs more must supply the families $X_n$.

## Diagnostic

One-body matrices at $n=64$ and $n=256$ for both twists. The symbols agree to $10^{-14}$. The traces $\mathrm{Tr}\,\Pi_n[\lambda_m,\lambda_{-m}]$ approach $2mh+\frac1{12}(m^3-m)$ with errors $6\cdot10^{-5}$, $10^{-3}$ and $3\cdot10^{-3}$ at $n=256$ for $m=1,2,3$, the same for both chiralities. The script was scratch and is not committed. It tests no estimate.

## Open

- (H2) through W31 and W28, and (H1) through W20, by their own reviews.
- A second model on W34 itself, in particular items 4 and 7 and Lemma T.
- A uniform lattice bound of the modes by $1+K_n$ on the bands, which would give rates in item 7.
- Whether any statement survives off the two bands.

## Second review, Opus 5.5

*15 December 2026. Independent reading by a model other than the writer. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W31](../dimer-spectrum.md) in full, [W27](../dimer-local.md) item 1, [W20](../dimer-bank.md) Lemma 1, [W28′](../dimer-range.md) item 7, [A2](../annulus-lattice.md) item 1 and Step 5, [R10](../chiral-energy.md) §1 and §2, [R11](../integration.md) §1 and §2, and [W36](../dimer-conformal.md) §1, §5 and Remark 9. Nothing in `archive/` was used. No script was run.*

### Verdict

**Accepted as a conditional result** on (H1) and (H2), with one constant corrected. Items 1 to 8, Lemma T and the statement of item 5 on the cover were rederived. All claims concern vectors $T_n\xi$ and their limits on $\mathcal H$. Nothing is claimed on $K_{1,n}\ominus\mathrm{ran}\,T_n$.

### Inputs

- *(H2), seam included.* Each penalty term $U^y(\pi_s\otimes1)U^{-y}$ acts on $\iota_J\chi^\sigma_p$ as the cyclic window $q_s^{[\rho_J(y)]}$ of the word by W31 Lemma 1, and a window through the seam has rank above $p-k_s+1$. So (H2) is exactly input (A) of W31, which for the single $q_r$ is W28′ item 7 at every even $p\ge\max(4,r)$. Neither the block gap of W28 nor (T) is used. The old text derived (H2) from W31 item 1, which is correct but routed it through a theorem whose statement assumes (T). It now cites Lemma 1 and (A). Each $F_y$ lies in an arc algebra by A2 item 1, through the seam too.
- *(H1).* W27 item 1 gives $HD=D\,d\Gamma(h)$ for every hopping of W11.3, so for each single bond, seam bond included. The seam matrix element is $-\gamma_\sigma$ in both the twisted-function picture of W34 and in W11.2.
- *W36.* With $R$ for $\varepsilon=+$ and $L$ for $\varepsilon=-$, W34 supplies (V) of W36 with $H=K$ and $\ker K=\mathbb C\Omega_+$, the sign of V1, V2, and V3 in the lattice form that W36 §5 asks for. The step from lattice limits into $B(I)$ is N6 of W35 and is not supplied here. The added scope bullet records this. W34 cites nothing from W35 or W36, and W31 cites nothing from W34, so the dependencies are acyclic.

### Repair

*Item 2, constant.* For $m=0$ the single coefficient sums the errors of all $q$ flips and the reference error $\frac12\delta^-_n-\frac18\le\frac1{8n^2}$. The bound $\frac{5\pi^2}3(R+2|m|)^3n^{-2}$ is per term and is now multiplied by $q+1$. The rate $O(n^{-2})$ and all later items are unaffected. The phrase "three band hypotheses" in the answer is corrected to the two hypotheses (H1) and (H2).

### Checks

- *Symbols.* $\frac n{4\pi}\big(\varepsilon'\sin\theta a+\frac\varepsilon2\sin2\theta a\big)$ was rederived from the two one-body sums, with $|\lambda|\le|a|$ and error $\frac{5\pi^2}{3}|a|^3n^{-2}$ on branch $\varepsilon'=\varepsilon$ and against $0$ on the other.
- *Smearing.* $\Theta^\varepsilon_n(f)=\sum_m\hat f_mL^{\varepsilon,n}_m$ exactly, with $k=-\varepsilon m$. The aliases $E_{k+n}=-E_k$ and $P_{k+n}=P_k$ hold, and the scalar term returns at $k\equiv0$ mod $n$. The crude bound $n^2<256m^2$ for $|m|>n/16$ covers them.
- *Sector signs and weights.* The central sums are $\frac1{12}(m^3-m)$ on $\mathcal H_+$ and $\frac1{12}(m^3+2m)$ on each periodic branch, with the right zero mode filled and the left empty. So $h_-=\frac18$ per chirality, which matches the R offset $\frac14$ of W31.
- *Energy bound.* $\sum_r(1+|r|)\lVert a_r\xi\rVert^2\le3\langle\xi,(1+K)\xi\rangle$ including one zero mode per periodic branch. The form bound with constant $4(1+|m|)^{3/2}$ and the shift give (B) with $4(1+|m|)^2$.
- *Core.* R11 I3 gives essential self-adjointness on $\mathcal E$ of $T^+(f)+T^-(g)$. R11 I2 bounds it by $1+K$, so the closure from $\mathcal D_{\rm fin}$ contains the restriction to $\mathcal E$, and the two closures agree.
- *Lemma T.* The derivative identity and the two replacements of $R_nT_n$ by $T_nR$ were checked. Density of $R^2\mathcal H$ and uniform contractivity close it.
- *Central extension on NS⊕R.* The modes act diagonally on $\mathcal H_+\oplus\mathcal H_-$ with the same $c^\pm=1$ on both, so one Lie algebra representation with one cocycle is exponentiated by R11 on the whole of $\mathcal H$. The full turns act by $(-1)^{(a+b)N_+}$ on $\mathcal H_+$ and $e^{i\pi(a+b)/4}$ on $\mathcal H_-$, scalar on $\mathcal H$ exactly when $8\mid a+b$. With $a=b=1$ this is $e^{2\pi iK}$, equal to $1$ and $i$, as in W36 Remark 9.
- *Locality.* Each term lies in an arc algebra of width $\max(w,3)$, and arcs through the seam are covered by A2. The right branch samples the reflected arc, as W36 V3 requires.

### Limits of this reading

- (H1) and (H2) were matched against W27, W31 and W28′. Their own proofs were not redone here beyond W31 Lemma 1. Their review status is that in the register.
- No uniform lattice energy bound on the bands, no rate in item 7 and no statement off the bands. Item 8 gives commutation only for families $X_n$ supplied from elsewhere.
- No diagnostic was rerun. The earlier one-body numerics test signs and normalisation only.

## Third reading, Sonnet 5.5, of the $q+1$ constant and the W36 interface

*15 December 2026. Sonnet 5.5 did not write W34, which is by Fable 5.2 with a second reading by Opus 5.5. This reading covers only two additions of Opus, the factor $q+1$ in item 2 and the interface bullet "Use in W36". Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W31](../dimer-spectrum.md) §1 and item 2, [W35](../dimer-net.md) §1 and §2, [W36](../dimer-conformal.md) §1 and §5, and [R10](../chiral-energy.md) §1. Nothing in `archive/` was used and nothing was delegated. No script was run for this reading.*

### Verdict

| Part | Verdict |
|---|---|
| Factor $q+1$ for $m\ne0$ | **Correct** |
| Factor $q+1$ for $m=0$ | **Correct when $R\ge\frac12$ and incomplete at R labels with $R=0$**, repaired by $\max\{R+2|m|,1\}$ |
| Interface (A), (V), (H), (B), $\ker K=\mathbb C\Omega_+$ | **Correct** |
| Interface V1, V2, V3, V4 and the weights of Remark 9 | **Correct** |
| Reference to "N6 of W35" | **Stale**, repaired |

### The constant

For $m\ne0$ every output label arises from one ordered pair of modes, because the label determines the symmetric difference of the two flips and the direction is fixed by occupancy. So errors do not accumulate in one coefficient. The terms at the Fermi point of the opposite branch have symbol $O(n^{-2})$ against a limit $0$ and are among the $|m|+2q+1$ counted terms. For $m=0$ the coefficient on a label with $q$ flips is the reference value plus at most $q$ flip contributions. The reference value is $0$ on NS and $\frac12\delta^-_n$ on R, against $h_-=\frac18$. So the reference error lies in $(0,\frac1{8n^2}]$ by W31 item 2, and each flip contributes at most $\frac{5\pi^2}3|j|^3n^{-2}$ by item 1. The total is at most $[q\frac{5\pi^2}3R^3+\frac18]n^{-2}$. Since $\frac18<\frac{5\pi^2}3$ and $R\ge\frac12$ whenever some flip has $j\ne0$, this is at most $(q+1)\frac{5\pi^2}3R^3n^{-2}$. The R labels with $R=0$ are the empty label and the label whose only flips are the two zero modes. For them the stated bound reads $0$, a flip at $j=0$ has symbol exactly $0$ and the true error is the reference error $\frac12\delta^-_n-\frac18>0$. Nothing downstream depends on this, since the rate $O(n^{-2})$ and items 3 to 8 are unaffected. The study now writes $\max\{R+2|m|,1\}$ and says why.

### The interface

- *R10.* Items 3 and 4 give (A) and (V) on $\mathcal D_{\rm fin}$ and, with the continuous extension, on $\mathcal E=\bigcap_k\mathrm{Dom}(1+K)^k$. (H) is $K=L^+_0+L^-_0$. (B) holds with $4(1+|m|)^2$. On labels $K=\sum_S|r|+2h_\sigma$ vanishes only on the NS reference, since every NS flip costs at least $\frac12$ and the R offset is $\frac14$. So $\ker K=\mathbb C\Omega_+$.
- *V1.* On a label $L^+_0-L^-_0$ is the sum of $\varepsilon|r|$ over flips, because $h_\sigma$ is the same on both branches. With $|r|=|j|$ this is $P$ of W31 §1. So $L^L_0-L^R_0=-P$ and $e^{is(L^L_0-L^R_0)}=e^{-isP}=R_s$ of W31 item 7 and W35 (T3). The sites move by $+1$ under $U$, and W35 item 2 gives $R_xB(I)R_x^*=B(I+x)$.
- *V2.* On NS the flip count is even, but the numbers $N_R,N_L$ of flips on each branch may both be odd. Then each chiral sum of $|j|$ is half-integral and their difference is an integer. On R every $|j|$ is an integer. So $\operatorname{spec}P\subset\mathbb Z$ on both summands, odd–odd NS words included.
- *V3.* Item 8 puts $e^{i\Theta^\varepsilon_n(f)}$ in the arc algebra of sites within $\max(w,3)$ of $\{y\mid-\varepsilon\theta y\in J\}$, which is $-J$ for $\varepsilon=+$ and $J$ for $\varepsilon=-$, as V3 states. Item 7 gives strong convergence with adjoints along $T_n$, uniformly bounded. So the limit is a label limit of a family eventually supported in a compact subset of $I$, which is the definition of $\mathfrak L(C)$ in W35 §1.
- *Weights.* On NS, $L^\varepsilon_0\in\frac12N_\varepsilon+\mathbb Z\subset\frac12\mathbb Z$. On R, $L^\varepsilon_0\in\frac18+\mathbb Z$. A pair of turns $(a,b)$ acts by $(-1)^{(a+b)N_+}$ on NS and $e^{i\pi(a+b)/4}$ on R, which gives $e^{2\pi iK}=1\oplus i$ at $a=b=1$, as W36 Remark 9 uses.

### Changes made

The constant of item 2 and its explanation, and the sentence "only through N6 of W35", which cited a hypothesis W35 does not have. W36 §5 records that the definition of $\mathfrak L(C)$ makes N6 unnecessary. The header records this reading.

### Limits of this reading

- Items 1, 3 to 8 and Lemma T were not re-derived here beyond what the interface needs. (H1) and (H2) are as in the earlier readings.
- No uniform lattice bound on the modes and no statement off the two bands.
