# Review of `research/fermi-bank.md`

*Referee Opus 5.5, 14 December 2026. Fable 5.2 wrote the proof from a plan of GPT-6.3 Astra and supplied §§1–3 and §5 of its write-up as a brief. The referee rederived every step, checked the numerics independently and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [W11](../hopping.md), [W12](../filled-details.md), [W16](../pair-wavelet.md), [W17](../faithful.md), [W18](../periodic-bank.md) and [A1, A2](../annulus-lattice.md). Nothing in `archive/` was used. The referee is a different model from the author. Passages marked (referee) in the study are the referee's own. *(stale) They had no second reader when this was written. The [second review](#second-review-sonnet-55-15-december-2026) below supplies one.*

## Verdict

| Item | Verdict |
|---|---|
| W19 items 1, 2 | **Accepted.** Exact bank, per-pair matching and periodic Hermitian logarithm, for every $L\ge1$. |
| W19 items 3, 4 | **Accepted with a repair** to the distance step of Lemma F, which now gives $w(\lfloor\ell/2\rfloor+1)$ and needs $\ell\ge2$. |
| W19 item 5 (a) | **Accepted.** The bend $\lambda=1$ was checked in the strict skeletal model. The reason given for $n\equiv2\pmod4$ was corrected. |
| W19 item 5 (b)–(d) | **Referee addition.** The brief's insertion of filled pairs is not covered by W18. The study adjoins empty details and creates each pair with the W16 gate, so W18 items 4 and 7 apply. *(stale note "needs a second reader" removed, see the second review)* |
| Corollary | *(superseded)* First verdict was accepted with a phase fixing added by the referee. That fixing was inverted and is repaired in the second review. |

## Scope accepted

Free label-blind hopping on the antiperiodic ring with $4\mid N$ and the map $N\to2N$. Pointed $\mathrm{Vec}_{\mathbb Z_2}$ with trivial associator, puncture $z=1$, lifts $1\oplus(g,\chi)$. Ground vectors only. Circuit statements for $L\ge2\ell\ge4$, the exact global statement for every $L\ge1$. The rate holds for every admissible weight $w$ with $K_w<\infty$, and smoothness of the symbol gives every power weight.

## What was checked

- **Spectrum.** For $4\mid n$ no $\kappa\in\frac{2\pi}n(\mathbb Z+\frac12)$ equals $\pm\pi/2$, exactly $n/2$ energies are negative and $n/2$ is even. The occupied labels are $a\in\{0,-1\}$ and $b\in\{-2,-1,0,1\}$ for $\theta\in(0,2\pi)$.
- **Matching.** Factor by factor on $(\frac12e^{ik_ar},0)$ and on $(0,d_{2a+1})$, including the phases $e^{4i\kappa_{2a}}=e^{i\theta/2}=-e^{4i\kappa_{2a+1}}$. The identity holds for every $\theta$ and both inputs share the phase from $Z'_r$.
- **Periodicity.** $\Delta(2\pi+\varepsilon)=\Delta(\varepsilon)\sigma_z$, $Z'_r(2\pi+\varepsilon)=Z'_r(\varepsilon)Z_r^2$, $Z_r\sigma_x=\sigma_xZ_r^{-1}$, $\sigma_zH\sigma_x=H$.
- **Logarithm.** $\hat Q_r=e^{i\alpha}w_rH$ with $\alpha$ periodic. The argument that $w_r\ne-1$ uses $\cos(\pi r/8)>0$ and $\cos((\theta-\pi)r/8)>0$ for $r\le3$ and $\theta\in[0,2\pi]$. The function $\arccos c/\sqrt{1-c^2}$ is analytic on $(-1,\infty)$, including $c=1$. The other sign of $m$ gives $\det\hat Q_r$ winding one, so no periodic logarithm, as the brief says.
- **Ring kernel.** Poisson summation gives $\sum_j(-1)^ja(X-Y+jL)$, and $\|\Theta\|_w\le K_w$ uniformly in $L$.
- **Lemma F.** Submultiplicativity of $\|\cdot\|_w$, the Schur test, $\|e^{i\tau\Theta_A}\|_w\le e^{|\tau|\|\Theta\|_w}$, the interaction-picture equation, Duhamel, exact block structure and Hermitian window generator.
- **Light cone.** One-body images of a cell lie in $I_c\cup I_{c+1}$, at most $4\ell-2$ cells. For observables W18 item 7 adds $7+2(16\ell-9)$ fine sites per side, fewer than $4\ell$ cells. Only $O(\ell)$ is used downstream.
- **Seas.** The Hilbert–Schmidt bound, Löwdin and the inequalities of W12 item 4, whose proof is free of the open chain.
- **Seam.** One-body unitaries on seam arcs are $s_{-1}^k(q\oplus1)s_{-1}^{-k}$, and $\Gamma(s_{-1})=U$ on all of $K_{1,n}$ because every nonzero block is even. $s_{-1}^8P=Ps_{-1}^4$ and $\omega_F$ is shift invariant.
- **Signs.** Sorted insertion of an adjacent pair equals $\wedge\,e_{8X+4}\wedge e_{8X+5}$ with no sign. A pair straddling a c-slot would not be linear.

## Corrections to the brief

1. *Distance in Lemma F.* The case analysis for sites in different blocks and windows was informal, and $\ell=1$ was allowed although its halves can be empty. The study uses the alternation of block and window cuts, which gives $d\ge\lfloor\ell/2\rfloor+1$ for $\ell\ge2$.
2. *Observable embedding.* The brief inserted filled pairs directly and left $\iota(T)J=JT$ unverified. W18 item 4 covers empty details only. The repair inserts vacancies and then applies the W16 gate $R$ at $\theta=\pi/2$ to each adjacent detail pair. The gate is an arc unitary, so W18 item 7 gives the intertwiner exactly.
3. *Sizes $n\equiv2\pmod4$.* The brief blamed the odd filling. The cause is the two zero modes at $\kappa=\pm\pi/2$, which make fillings $n/2\pm1$, both even, degenerate.
4. *Tower.* Cauchy convergence of the composites needs the phases fixed one step at a time. This is now written out.
5. *Bend.* The brief took $\lambda=1$ from a scope remark. It follows from the strict skeletal model with $R_g=\bar R_g=1$.
6. *Small rings.* For $L<2\ell$ only the global exact form holds, and at $L=1$ a cell is the whole ring, so the cell layer is not an arc layer. The study says so.

## Attempts to break it

- *Odd $L$ and $L=2\ell$.* Numerics at $L=3,5,7,9,33$ and with two blocks agree with the theorem.
- *Blocks through the seam.* Blocks shifted across the seam give the same errors. Exactness of the block structure held to $10^{-15}$.
- *$\theta=0$.* It never occurs for antiperiodic rings, which is why the exchange of a line between seas costs nothing.
- *Half-$E_8$.* The seam step fails there because the twist depends on the block. This is stated as out of scope, not as a counterexample.

## Not checked

The semion associator, other punctures of the toric-code centre, any nonabelian category, spread lower bounds, Gevrey symbols and dynamics. The constant $K_w$ is not estimated.

## Diagnostics

These are separate from the proofs and prove nothing. An uncommitted floating-point script with $\theta_0=0.6$ checked unitarity, exact projection identity, Hermiticity and $e^{i\Theta}H_{\rm cell}=Q$ for $L=1,\dots,8,16$ to $10^{-13}$, the germ identity to $10^{-15}$, the decay of $\|t(z)\|$, the Lemma F error for $(L,\ell)=(8,2),(9,2),(10,3),(16,4),(32,4),(32,8),(32,16),(33,8),(64,8),(64,16)$, independent of $L$ at fixed $\ell$, and the many-body overlap at $L=1,2$ to $10^{-14}$. The many-body test uses sorted wedges and no categorical data. `python3 -B -m unittest discover -s tests` passed before and after the two files were added.

## Second review (Sonnet 5.5, 15 December 2026)

*Referee Sonnet 5.5, a different model from Fable 5.2, who wrote the proof, and from Opus 5.5, who wrote the (referee) passages and the first review. Read were [AGENTS.md](../../AGENTS.md), the README, the overview, the register, the study, the first review, and the parts of [W11](../hopping.md), [W16](../pair-wavelet.md), [W18](../periodic-bank.md), [A1 and A2](../annulus-lattice.md) and [W12](../filled-details.md) that the study cites. W12 item 4 was reproved directly. Nothing in `archive/` was used and no scratch file of an earlier pass was used. The numerical checks come from new scripts written from the definitions in the study. They are kept outside the repository and are not part of the evidence for any proof.*

### Verdict

**W19 is accepted with the two repairs below.** Items 1 to 5 are correct as stated once the hull is read in sites. The tower corollary was wrong as first written and is correct as repaired.

| Item | Verdict |
|---|---|
| Items 1, 2 | **Accepted.** Rederived by hand and reproduced numerically. |
| Lemma F, items 3, 4 | **Accepted.** The distance $h+1$ is attained, so the weight $w(h+1)$ cannot be improved by this argument. |
| Item 5 (a) | **Accepted.** |
| Item 5 (b)–(d) | **Accepted with a clarification.** An arc unitary through the seam is defined in every puncture by $U^k(T_q\otimes1)U^{-k}$. Only its component on $K_{1,M}$ equals $\Gamma(u)$ and only that component enters. The hull is $32\ell-11$ sites, which is fewer than $4\ell$ fine cells. The first text left the unit of the hull implicit. |
| Corollary | **Repaired.** The first text fixed the tower phases by $\lambda_j^{-1}$ with $\lambda_j=\prod_{i<j}c_i$. The correct phase is $\lambda_j$. The estimate and the summability test are unchanged. |

### What was checked

- *Fibres.* The normalisations $\sqrt L/2$ and $\sqrt L/\sqrt8$ of the Bloch transforms, the sea labels $a\in\{0,-1\}$ and $b\in\{-2,-1,0,1\}$ on $(0,2\pi)$, the orthonormality of $d_{\pm1},d_{\pm3}$, and the matching $\hat Q[\hat\varphi_a,d_{2a+1}]=[\hat\psi_{2a},\hat\psi_{2a+1}]m$ factor by factor, including $e^{4i\kappa_{2a}}=e^{i\theta/2}=-e^{4i\kappa_{2a+1}}$. The same identity held numerically for every $a$ at $41$ values of $\theta$.
- *Periodicity and logarithm.* The germ identity at $2\pi$ uses $\sigma_zH\sigma_x=H$. The condition $w_r\ne-1$ follows from $\cos\frac{\pi r}8>0$, $\cos\frac{(\theta-\pi)r}8>0$ and the signs of $\cos\gamma,\cos s$. Numerically $c_r\ge0.38$ on $2001$ points and for every $\theta_0\le2$. The opposite sign of $m$ gives winding $1$ of $\det\hat Q_r$ and so no periodic logarithm.
- *Ring kernel.* The Poisson form $\sum_j(-1)^ja(X-Y+jL)$ is the antiperiodic convolution, and $d(X,Y)\le|X-Y+jL|$ gives $\|\Theta\|_w\le K_w$ at every $L$.
- *Lemma F.* Submultiplicativity of $\|\cdot\|_w$, the Schur test, the equation $\dot W=i\Theta_B(\tau)W$, Duhamel, exact block structure of $\Theta_B(\tau)$ and Hermiticity of the window generator. The distance step uses the alternation of block and window cuts and the length of the half between two consecutive cuts. It was tested on nine pairs $(L,\ell)$ with the blocks shifted across the seam. The least distance between cells in different blocks and different windows was $h+1$ in eight cases and $4$ in the other, where $h+1=3$.
- *Exact sizes.* For $2\le\ell\le L/2$ the round-robin partition has blocks of $\ell$ to $2\ell-1$ cells. Halves have at least $h=\lfloor\ell/2\rfloor$ cells, windows have at most $2\ell-1$ cells, and the image of one cell lies in at most $4\ell-2$ cells. The three layers have arcs of at most $8$, $8(2\ell-1)$ and $8(2\ell-1)$ sites, so W18 item 7 gives $7+2(16\ell-9)=32\ell-11$ sites per side.
- *Seas.* The identity for $P_{\mathcal R}-P_{S_M}$, the Hilbert–Schmidt bound $2\sqrt N\varepsilon$, Löwdin, and the chain $1-\prod\cos\theta_k\le1-\prod\cos^2\theta_k\le\sum\sin^2\theta_k$, hence $\min_c\|\omega_{\mathcal R}-c\,\omega_{S_M}\|\le2\sqrt N\varepsilon$.
- *Item 5.* The spectrum and degeneracy for $n\equiv0,2\pmod4$. The bend $\lambda=1$ in the strict skeletal model, where the zigzag forces $\bar R_g^*R_g=1$ whatever the sign of $R_g=\bar R_g$. The seam step, the shift covariance $V_0U_N^4=U_M^8V_0$ and the invariance of $\omega_F$. In a Jordan–Wigner Fock space at $L=1,2$ the sorted gate $|00\rangle\mapsto|11\rangle$ on $(8X+4,8X+5)$ gave $P\xi\wedge\omega_F$ with no sign, and $|\langle\Omega_M,V_0\Omega_N\rangle|=1$ to $10^{-15}$.

### Attempts to break it

- *Fermi phase.* The tower corollary failed, as recorded. With $V_j\Omega_j\approx c_j\Omega_{j+1}$ the vectors $\lambda_j^{-1}\Omega_j$ obey $V_j\tilde\Omega_j\approx c_j^2\tilde\Omega_{j+1}$, so the telescoping step does not hold. For random unit $c_j$ the repaired phase gave residual $0$ and the first one gave $1.85$. The sign of the inserted pair is $+1$ because the pair is adjacent and even. A pair straddling a c-slot would not be linear, as the study says.
- *Distance.* No pair of cells in different blocks and different windows is closer than $h+1$, so the repair of the first review is sharp. The Löwdin step is a distance between determinant lines and not between operators.
- *Arc sizes.* Odd $L$, $L=2\ell$ with two blocks, blocks through the seam, and $\ell=2$. All agree. The case $\ell=1$ is correctly excluded because a half may be empty.
- *Leakage.* The exact bank has none by item 1. The circuit leaks only through $\|G-Q_0\|$, which item 4 turns into a determinant bound. The pair gates are even, so parity is kept.
- *Two holes.* W19 claims nothing about excitations, and none should be read into it. The same $Q$ dilates the two lowest orbitals $k=\pm\pi/n$ about $0$ for ever, so the exact intertwining of the sea does not give an intertwining of low excitations. That is the content of [W21](../fermi-dynamics.md) item 6, which is consistent with W19.
- *Units.* A cell is eight fine sites in W19 and one site in W18. Nowhere else is the unit mixed. The bound on $\ell$ is in fine cells and the spread in sites is $8\ell$ up to a constant, as [W19′](../fermi-width.md) already says.
- *Cauchy.* After the repair $\|\Omega_{J\leftarrow j}-\tilde\Omega_J\|\le\sum_{i\ge j}\varepsilon_i$ uniformly in $J$. For $\ell_j=\lceil N_j^\beta\rceil$ the terms behave like $2^{j(1/2-k\beta)}$, so $k>1/(2\beta)$ is exact for this estimate.
- *Full-Hilbert comparison.* Item 4 compares the two determinant vectors in the full Fock space of $M$ modes and loses a factor $\sqrt N$ from the rank of $\Pi$. It does not compare the Hilbert spaces of different sizes. Nothing in W19 uses E1.

### Limits of this review

- The bound $K_we^{2K_w}/w(h+1)$ is asymptotic. With $w=(1+d)^2$ and $\theta_0=0.6$ the weighted norm was about $10$, so the bound is vacuous at every size tested. Observed errors were far smaller, $1.3\cdot10^{-4}$ at $\ell=16$. The study now says so. No estimate of $K_w$ was attempted.
- The proofs of W18 items 4 and 7 and of W11 were taken from the register and applied to $\mathrm{Vec}_{\mathbb Z_2}$ by reading. Item 5(c) and the arc-algebra statements were not tested numerically.
- The semion associator, other punctures, nonabelian categories, spread lower bounds and dynamics are out of scope, as stated.
- The first referee's scripts were not committed and were not available. The first review's figure of $c_r\approx0$ was not reproduced and the study now records $0.38$.

### Consequences for other studies

- Numbering and definitions are unchanged, so W19′ and W22 to W24 need no edit. [fermi-net.md](../fermi-net.md) chooses phases $c_t$ with $\|V_{n_t}c_t\Omega_{n_t}-c_{t+1}\Omega_{n_{t+1}}\|\le\dots$ as in the corollary. That is the repaired form, with its $c_t$ equal to $\lambda_t$ here. The two agree and only the letter differs from the corollary's. The rest of that study is not reviewed here.
- The register row of W19 says that the review of the added circuit and sector arguments remains incomplete. That sentence is stale. It is for the coordinator to change it and the status.
