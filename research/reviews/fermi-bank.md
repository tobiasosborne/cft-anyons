# Review of `research/fermi-bank.md`

*Referee Opus 5.5, 14 December 2026. Fable 5.2 wrote the proof from a plan of GPT-6.3 Astra and supplied §§1–3 and §5 of its write-up as a brief. The referee rederived every step, checked the numerics independently and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [W11](../hopping.md), [W12](../filled-details.md), [W16](../pair-wavelet.md), [W17](../faithful.md), [W18](../periodic-bank.md) and [A1, A2](../annulus-lattice.md). Nothing in `archive/` was used. The referee is a different model from the author. Passages marked (referee) in the study are the referee's own and have had no second reader.*

## Verdict

| Item | Verdict |
|---|---|
| W19 items 1, 2 | **Accepted.** Exact bank, per-pair matching and periodic Hermitian logarithm, for every $L\ge1$. |
| W19 items 3, 4 | **Accepted with a repair** to the distance step of Lemma F, which now gives $w(\lfloor\ell/2\rfloor+1)$ and needs $\ell\ge2$. |
| W19 item 5 (a) | **Accepted.** The bend $\lambda=1$ was checked in the strict skeletal model. The reason given for $n\equiv2\pmod4$ was corrected. |
| W19 item 5 (b)–(d) | **Referee addition**, needs a second reader. The brief's insertion of filled pairs is not covered by W18. The study adjoins empty details and creates each pair with the W16 gate, so W18 items 4 and 7 apply. |
| Corollary | **Accepted**, with the phase fixing for the tower added by the referee. |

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
