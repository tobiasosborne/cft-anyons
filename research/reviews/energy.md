# Review of `research/energy.md`

*14 December 2026. Referee Sonnet 5.5, a different model from the Astra prover and the Opus scribe. Every step was re-derived by hand. No numerics were run and none are used as evidence. E2 was supplied by the coordinator and refereed here once. The coordinator used Astra 6.3.*

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Lemma 1 (a), (c) | Accepted | (c) added, it is what uniform-in-$t$ needs |
| Lemma 1 (b) | Accepted with repairs | needed $\ker T_n=0$, since $f$ is only defined on $(0,1]$ |
| E1 (1), Step 1 | Accepted | |
| E1 (2) strips, $\ker X_p=0$, $A_0=H$ | Accepted | |
| E1 (2) unitary limit, uniform in $t$ | Accepted with repairs | the argument needed Lemma 1(c) and the unimodularity of $f_t$ |
| E1 (3) | Accepted | |
| E1 (4) | Accepted | |
| E1 (5), Step 6 | Accepted | self-contained, no citation needed |
| E2 (1) to (4) | Accepted | |
| E2 (5), compressed $C_0$ calculus | Accepted | added by the referee, one paragraph |
| Table of Section 5 | Accepted with wording repaired | |

I tried to break E1 at each of the points the coordinator listed. I found no counterexample and no gap that the repairs below did not close.

## Repairs made

1. **Notation.** The note printed $H$ for the inductive-limit space, for the spaces $H_n$ and for the Hamiltonian $H_n=A_{n,0}$. Spaces are now $\mathcal H,\mathcal H_n$ and the smooth domains $\mathcal E_n,\mathcal E$. The Hamiltonian keeps $H_n,H$. The hypothesis (E$_R$) clashed with $\mathcal E$ and with the labels E1, E2. It is renamed (C$_R$), for commutator bounds. No other file refers to it.
2. **Cutoff at $0$ in Lemma 1.** In (b) the function $f$ lives on $(0,1]$ and $f(T_n)$ is meaningless if $\ker T_n\ne0$. The statement now assumes $\ker T_n=0$ and $\ker X=0$. Both hold in every use, since $T_n=e^{-A_{n,p}}$ and Step 2 shows $\ker X_p=0$ before it is used. The function $f(1-\psi_\varepsilon)$ vanishes on $[0,\varepsilon]$, so it lies in $C[0,1]$ with value $0$ at $0$. The tail $(f\psi_\varepsilon)(T_n)$ is bounded by $\|f\|_\infty\|\psi_\varepsilon(T_n)y_n\|=\|f\|_\infty\|J_n\psi_\varepsilon(T_n)y_n\|$, and the limit follows by (a). The earlier correction item about $f(0)\ne0$ is now built into the proof of (a).
3. **Graph arguments.** Steps 2, 3 and 5 each extend an inequality from a core to a graph domain. They are now written out as the same pattern. Choose approximants in the graph norm of $P^{s+1}$, show that the image sequence is Cauchy, and conclude by closedness of $A_p$ and then of $P^s$. The core claim for $\operatorname{ran}e^{-\tau H}$ is proved through $\mathbf 1_{[0,L]}(H)\eta=e^{-\tau H}(e^{\tau H}\mathbf 1_{[0,L]}(H)\eta)$.
4. **Uniformity in time.** The original gave only a compactness sentence. The repaired Step 2 splits $f_t=f_t(1-\psi_\varepsilon)+f_t\psi_\varepsilon$. The first part ranges over a norm-compact subset of $C[0,1]$, because the map $t\mapsto f_t(1-\psi_\varepsilon)$ is $\log(1/\varepsilon)$-Lipschitz, and Lemma 1(c) applies. The second part has the same norm for every $t$, since $f_t(T_n)$ and $f_t(X_p)$ are unitary on the ranges concerned. Both are checked.
5. **Smooth algebraic products against products of closures.** For finite $R$ the continuum domain $\mathcal E$ is not shown invariant under $A_p$. Part 4 is a statement about compositions of the closed operators $A_p$, with the domain information supplied by Step 3, not about a product on $\mathcal E$ of restrictions. The text now says so. It also says that a word of length $\ell$ is defined on $\operatorname{Dom}P^\ell$ when $\ell\le R+1$, which explains the thresholds $R\ge3$ and $R\ge4$ in the table. The closures $\overline B\,\overline{B'}$ on their natural domains are listed as not claimed. The phrase "vectors of $\mathcal E$ approximated by heat lifts" at $R=2$ is corrected to $u,x\in\operatorname{ran}e^{-\tau H}$, since arbitrary vectors of $\mathcal E$ were never shown to have lifts.
6. **Spectral domain transfer.** The transfer $J_n f(T_n)J_n^*\to f(X)$ is the only place spectral information passes between meshes. Every application is now checked to have $f\in C[0,1]$ with a stated value at $0$, or $f$ bounded continuous on $(0,1]$ with trivial kernels. The applications are $x^h$, $(1-x^h)/h$, $g$, $g_L$ and $x^{-it}$. The function $(1-\log x)^sx^\tau$ gives no rate, which is recorded under not claimed.
7. **Step 6.** The proof is correct and self-contained. It is not an instance of Nelson's commutator theorem, since the hypothesis bounds the commutator by $C\|Px\|$ with no form bound $\|P^{1/2}x\|^2$. The memory-based citation of Reed–Simon X.37 is deleted and the proof now stands alone. I re-derived skew-symmetry of $K_1$, the identity $BQ_\delta-Q_\delta B=\delta Q_\delta KQ_\delta$ on $\mathcal E$, the pairing with $y\in\operatorname{Dom}B^*$ and the limit $\delta\to0$. The step $\delta\|PQ_\delta y\|=\|(\mathbf 1-Q_\delta)y\|$ is exact.
8. **Stripped.** The correction log (old Section 5), the random-matrix and grid numerics (old Section 7, unreproducible as written), the Osborne–Stottmeister pointer (unused in the proofs and not re-read) and the unchecked Reed–Simon reference. Essential limitations were folded into Section 6.
9. **Style.** British spelling, no prose colons or semicolons, TeX throughout.

## Attempts to break E1

* **Kernel of $X_0$.** Strips converging strongly with spectrum of $H_n$ escaping to infinity give $\ker X_0\ne0$. (N) excludes exactly this, and given (M) it is equivalent to $\ker X_0=0$.
* **Kernel of $X_p$ for $p\ne0$.** Not covered by (N). It is derived from (C$_0$) and heat lifts, and the derivation holds.
* **Products on lifts.** The induction in Step 4 needs $\|A_{n,p_1}^2y_n\|$ bounded, which is a word of length $k+1$ on $x_n$. Hence $k\le R$, and single generators need $R\ge1$. I looked for a hidden need of $R\ge k+1$ and found none.
* **Currents.** $i[P,A]$ with $R\ge2$ maps $\mathcal E$ into $\operatorname{Dom}P^{R-1}\subset\operatorname{Dom}P$ and is symmetric. Both checked. For E2(3) the lattice current expands into two words of length $2$.
* **Heat lifts for $\operatorname{ad}^r$.** The lifts $P_n^jx_n$ satisfy $\sup\|P_n^{j+2}x_n\|<\infty$ for every $j$, so Step 4 with $k=1$ applies even when $j>R$. Only the commutator bounds use $r\le R$.
* **Leibniz identity.** $P^sA=\sum\binom sr\operatorname{ad}^r_P(A)P^{s-r}$ checked at $s=1,2$ and in general by $L_P=R_P+\operatorname{ad}_P$ with commuting $L_P,R_P$.

## Referee of E2

The proposed argument is sound as stated. Details checked.

1. **Item 1.** Step 6 applies at every mesh with the same constants, using $A_{n,p}\mathcal E_n\subset\mathcal E_n$. This hypothesis is part of (C$_R$) and so nothing extra is assumed.
2. **Item 2.** $\mathbf 1_{[0,L]}(H)u\in\operatorname{ran}e^{-\tau H}$ and converges to $u$ in the $P$-graph norm. The bound $\|\overline Bw\|\le C\|Pw\|$ then gives convergence in the graph norm of $\overline B$. Since $\mathcal E$ is a core for $\overline B$, so is $\operatorname{ran}e^{-\tau H}$.
3. **Item 3.** Lattice and continuum currents expand into words of length $\le2$ with $H=A_0$. E1(4) applies with $k\le2\le R$.
4. **Item 4.** The identity $G_n\zeta_n=J_nx_n$ uses $J_n^*J_n=\mathbf 1$ and $x_n\in\operatorname{Dom}\overline{B_n}$. Density of $(\overline B-z)\operatorname{ran}e^{-\tau H}$ follows from the core property and surjectivity of $\overline B-z$. The error term is $\|\zeta-\zeta_n\|/|\operatorname{Im}z|$, which tends to $0$. This is strong resolvent convergence in the compressed sense, not norm convergence.
5. **Item 5, added.** $T\mapsto J_nTJ_n^*$ is multiplicative because $J_n^*J_n=\mathbf 1$. So compressed polynomials in resolvents are polynomials in compressed resolvents. Stone–Weierstrass gives density of the resolvent algebra in $C_0(\mathbb R)$. This extends E2(4) to $C_0$ and constants. The referee initially stopped at this class of functions. The coordinator added the compact-cutoff argument for unitary groups after review, using the same reasoning as Step 2. That extension was outside the initial verdict.

## Real doubts

* **(C$_R$) is strong.** The uniform commutator bounds, for all $n$, are plausible for energy-density integrals against smooth lapses in conformal models, where $\|L_mz\|\le c\|(1+L_0)z\|$ and $[L_0,L_m]=-mL_m$. Nothing here shows they hold for any categorical lattice model, and boundedness of $\operatorname{ad}^r$ as above is the likely obstruction at finite $R$.
* **(M) and (N) are presumed, not derived.** (N) is checkable on the lattice. (M) is a statement about refined strips and is open.
* **Index set.** Everything is for finitely many $p$ at a time. No uniformity across the whole family of strips is shown, so no statement about a strongly continuous family in $p$ follows.

## Status

E1 is accepted as stated in the repaired note. E2 is accepted with the one-paragraph addition of item 5 as a result of this review. The notation and wording repairs above are all in the working note. Nothing else was changed.
