# Independent cross-check of the graded construction

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Red team on PR80 and PR81, both by GPT-6.3 Astra. I did not open the primary reports or the tests before signing.*

| Study | SHA-256 |
|---|---|
| [PR80](../../reconstruction/graded-transfer.md) | `39bcd6aa73aaec38e026c22d3288896cbe6200079797b65a1f72162a1c28fa47` |
| [PR81](../../reconstruction/graded-controls.md) | `dc7abc1f71d5527aa44f6a86d5c387af837a507e02ce1645085cdb2c70e9a54d` |

Both were untracked files over head `c1f3c4f`, and the hashes were unchanged at the end of the check. Another revision needs a new verdict.

## Verdict

**Pass both studies as written. No mathematical repair is required.** I found no failing step and no counterexample.

- **PR81.1–6** pass for a homogeneous bond $T$ satisfying (1), with $x$ simple or reducible and either global duality sign.
- **PR80.1–4** pass. The density (1) meets all four PR1 conditions in $\mathcal C$ at every sufficiently large $n\in8\mathbb N$, at speed $4\pi$. On a simultaneous extraction $c_\pm=1+c^0_\pm$.
- **PR80.5** passes with the inputs of R63. It covers every self-dual odd generator with $1<d<2$. The full $E_8$ category has charge $289/145$ on each ray. The rooted paths $A_h$, $h\ge3$, have $2-6/(h(h+1))$.

PR0 is settled here only for these inputs, conditional on the reviewed theorems cited. It stays open in general.

## PR81, step by step

### Two lifts and the one-strand phase (§§1–2)

- **§1 ⟨1⟩1.** A central simple is homogeneous, so its restriction to $\mathcal D$ lies in a single degree. The paired ring in $\mathcal C$ is then a finite sum of copies of the $\mathcal D$ rings, with the same sum.
- **§1 ⟨1⟩2.** Every contributing label adds at least one to the left side of PR60.2 (3). That side equals two. The unit and $\chi$ exhaust it, so no third lift of the paired vacuum exists. Every other label contains only nonunit $p$ and pays the source gap.
- **§2 ⟨1⟩1.** I traced the four legs of the central bond. The bond enters as $S(W)$ or as its inverse turn, and these agree because $W^\vee=W$. The lower bound by the partial trace needs only $S(W)\ge\delta1$.
- **§2 ⟨1⟩2–3.** This is where a reducible $x$ could fail, and it does not. Both one-sided traces of $T$ vanish. The support argument never uses $\operatorname{End}(x)=\mathbb C$. Its last step removes the final strand and lands in $\operatorname{End}(1)$.
- **§2 ⟨1⟩4.** For $N$ even, one cup tiling crosses neither cut and its translate crosses both in the stated form. Both overlaps are strictly positive, so $U=1$. The label $\chi$ then has $U=-1$.

### The two-cut bound (§3)

This was my first target. Formula (4) holds for odd $L$, for unequal strips and for any nonnegative weights.

- **⟨1⟩1.** Only the two cut gates must be positive after turning. Interior gates need only $T^\vee=T=T^*$. No alternation of bonds is used, so parity of $L$ plays no role. The symmetric duality makes the strand unoriented round an odd circle.
- The doubled rings keep each cut weight once and each interior weight twice. The weights therefore add to $2\sum_ic_i$.
- The effect stays at one time under reflection. The reflected copy commutes with it and is at most one, so it can be dropped on the unit trace.
- **⟨1⟩2.** The factor $d_z^2$ is right. At $\tau=0$ the bound says $\dim K_z(L)^2\le d_z^2\dim K_1(2k)\dim K_1(2L-2k)$. The odd Ising labels attain equality.

### Pressure, heat and modulated sums (§4)

- **⟨1⟩1.** Generation of $\mathcal C$ by paired cells is indeed false. PR10 needs generation only for faithful action on the unit ring, and the paired words generate $\mathcal D$. The stated replacement is enough.
- **⟨1⟩2.** Convexity and $\kappa_L=O(1/L)$ give the slope bound $O(1/L^2)$ at every integer length.
- **⟨1⟩3.** The order of use is consistent. Lengths $4m+2$ use scheduled rings. Odd lengths then use one ring of each kind.
- **⟨1⟩4.** The reflected average differs from the required one only at the two cut bonds, by at most $b_0/(2L)$ each. Two successive reflections enlarge the constants by a fixed amount.
- **(7).** The constant $f$ sits inside $t_i$, so the chemical term is bounded together with the bonds. It has no separate uncancelled Fourier mode.

### Comparison at nearby lengths and the negative sign (§§5–6)

- **§5 ⟨1⟩1.** The first strip has $k<M$ strands and contains the whole tested fraction. The bulk factors in (4) cancel exactly, also at odd $L$.
- **§5 ⟨1⟩2–3.** Only scheduled unit rings of $\mathcal D$ enter the operator comparison. The source arc algebra is a factor under the paired PR1 assumptions, so the normal map is injective. No generator at odd length is transported.
- **§5 ⟨1⟩QED.** The bounds in §4 give one lower bound on the heat for the whole band. All labels are covered.
- **§6.** The factors $i^{ab}$ satisfy the changed crossing equation. They alter each bend by a scalar, so translated words and spectra agree. The unit phase changes by $(-1)^N$, which is one on the schedule.

## PR80, step by step

### Spectrum (§1)

- **⟨1⟩1.** The strand sum over cells is $fL-B_L$ exactly. Equation (2) has the correct sign $\kappa_{L_0}-\kappa_L$. The last strand of a long cell looks three strands ahead, so the range is four cells.
- **⟨1⟩2.** For $p\ne p_0$ the fine correction is at most $C|p-p_0|/n$. The quadratic cost beats it for every $p$, including the empty and full cases. This also treats the paired vacua at other scheduled lengths.
- At $p_0$ the label $\chi$ has zero fine energy. It is separated only by its twist, at cost $2n\tan(\pi/2n)\to\pi$. Without PR81.2 the unit could not be told from $\chi$.
- **⟨1⟩3.** The orbital bounds are uniform in the twist. The exponent $\max(1,p_*)$ follows after the Gaussian sum over $p$.

### All words, charges and energy modes (§2)

- **⟨1⟩1.** Count-diagonal estimates suffice. The norm of the compressed effect is at most its trace on a band of bounded rank, and each basis vector has fixed $p$. The test includes $X^*X$ for every word $X$ that changes the number of strands.
- The exterior has at least $n-k$ strands. The tested fine fraction is at most $1-\tfrac23(1-\alpha)+o(1)$, uniformly in $l$. PR81.5 therefore applies at every feasible $l$, also for odd $L$.
- ⟨2⟩QED takes both conditional means with the tested weights. Choosing a block of minimal reference probability is legitimate.
- **⟨1⟩2.** PR59.3 applies to the joint sum on this schedule. No level is assumed in the odd labels.
- **⟨1⟩3 and QED.** In each position string the strand weights have increments at most $4\pi|m|/L$. Nonzero multiples of $n$ cost at most $O(n^2)\le O(m^2)$. One constant serves (II).

### High harmonics and the wave (§§3–4)

This was my second target.

- **§3.** The four frequency ranges cover every sequence. At bounded $l$ the mean position is used. For $|l|\to\infty$ with $|l|/n\to0$, the shift by $n/(2|l|)$ cells flips the sign. At comparable $l$ the logarithmic variance kills the characteristic function. The edge $l=L/2$ is included.
- **§4 ⟨1⟩1.** The weight $1+|l|$ in (3) matches the growth in PR81.4 (7). Distinct $l$ give distinct shift eigenvalues, so the number of surviving terms is bounded independently of the string. The mode $l=0$ is the random count term. It vanishes in the limit because $F_0\Psi$ is bounded.
- **§4 ⟨1⟩2.** The staggered coefficients are $O_m(1/L)$ per bond. Centring is allowed because all bond means agree. Only vanishing on a fixed band is claimed, and only that is needed.
- **§4 ⟨1⟩3.** The twist changes the sea energy by $O_m(n/L^2)$. Here $\mu=4\pi/v_0$, so both systems move at $4\pi$ with the same orientation.
- **§4 ⟨1⟩QED.** The first harmonics vanish. The two second-harmonic vectors are orthogonal. Formula (7) of PR1 gives one from the orbitals and $c^0_\pm$ from the strands.

### The examples (§5)

- **⟨1⟩1 and ⟨1⟩3.** $d<2$ forces $x$ simple and $x^2$ multiplicity-free. The turned bond is $1-RR^*/d$.
- **Speed.** The time unit of R63 gives $v_0=\pi^2\sin\gamma/\gamma$. At $h=3$ this returns $\lambda T=\tfrac34 s$ up to a scalar, the coefficient of PR77.
- **$E_8$.** The object $u$ generates by the connected graph, and $u^2=1\oplus x_{\rm even}$. With $h=29$ the charge is $2-1/145$. The H12 review left the duality sign of $u$ unchecked. §6 covers both signs, so the result does not depend on it.
- **Rooted paths.** The root being an end gives $x^2\ni1$, self-duality, the dimension and the faithful grading.

## Scope to record

1. **Supplied data.** The input is the whole graded category with $x$ and $T$. The theorem does not build the odd part or $T$ from $\mathcal D$.
2. **Source hypothesis.** All four PR1 conditions must hold for the paired chain at **all** large even $N$. The proof uses rings of many lengths, so passing only at $N=3n/4$ is not enough.
3. **Which bonds.** The same $T$ must sit at both positions and satisfy $T^\vee=T$. An alternating pair with unequal bonds is not covered.
4. **Constants.** $f$ and $v_0$ are fixed real numbers determined by the source chain. The interaction is tuned to them. No stability under a change of $\lambda$ or $f$ is proved.
5. **Schedule.** The four estimates hold at all large multiples of eight. The physical nets of PR1 are still obtained on subsequences. No convergence of the marked family is claimed.
6. **Heights.** Recovery of $\mathcal C$ uses the regular height net. The word net alone gives $Z(\mathcal C)$.
7. **Threshold.** §5 stops strictly below $d=2$. A49 and R63 make no statement there. The general theorem has no bound on $d$, but the study exhibits no passing source with $d\ge2$.
8. **External inputs.** PR80.5 inherits from R63 the crossing lemma of Evans, the six-vertex theorem of Duminil-Copin and coauthors, and the Virasoro character sources cited by Wassermann. The register row should name them.

## Diagnostics

Scratch scripts, not committed. They test formulas at small size and prove nothing.

- **Bound (4).** I used random nonnegative weights, some zero, and random effects on interior strands, for $7\le L\le11$. The ratio of the left side to the right was at most $0.989$ in 252 Ising cases and $0.995$ in 224 golden-chain cases. The second chain is interacting. Its first run reported ratios above one because I had swapped the two labels at odd $L$. Identifying them by dimension removed every violation.
- **Phase and convexity.** For the cups at $h=3,4,29$ and even $4\le L\le12$, the unit top has $U=1$. The second differences of the tops in steps of two are positive.
- **Equation (2).** I built the literal four-cell density and translated it with the physical cell shifts at $n=5$. The spectra in the unit and $\chi$ match (2) to $10^{-13}$ at $h=4,29$, with an arbitrary value of $f$. I used the symmetric sign.
- **Estimate (3).** Exact values for $m=2$ on a sample of frequencies up to $L/2$ are below.

| $n$ | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| largest $(1+\lvert l\rvert)\Vert\Delta_l\Vert_2$ | 0.980 | 0.607 | 0.321 | 0.248 | 0.154 |

## Imports read

I checked the steps cited from these files and rely on their recorded verdicts. I did not referee them again. I read the statement of [Evans, Lemma 8.1(2), p. 25](https://arxiv.org/pdf/2611.27892#page=25), and its rates, directions and range $d^2<4$ match A49. I did not check its proof or reopen the other external papers.

| Study | SHA-256 |
|---|---|
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR8](../../reconstruction/inclusion.md) | `4feff37034acaac3638a929a2968ab7450fcf0a7e53e0665ca98209f18577e9e` |
| [PR10](../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR11](../../reconstruction/windows.md) | `5c96d3f27bae0f52bda007e271e8408a5a4fe8b7fa78f28ac894fa06a14de9fa` |
| [PR59](../../reconstruction/order-quantization.md) | `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7` |
| [PR60](../../reconstruction/subcategory-transfer.md) | `70911e7b0be1fc1342be5921a4d3a7b26d725ed69587e39850ba5b848640d42e` |
| [PR67](../../reconstruction/thermal-preparation.md) | `7df2887962cce3c77d0b5c2ff59d9fc96ea5b202d08c173b670d3be931ada9a7` |
| [PR77](../../reconstruction/fluctuating-length.md) | `7b797bdd658695e2ec4925e836b1c8e981658edc0bc32635aa782befc2d17810` |
| [PR78](../../reconstruction/length-controls.md) | `286882d9ef2560bf295eff740f9395790a5d9a389a231c9e99fabda59f0c9240` |
| [A1–A2](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [A24](../../turned-strip.md) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [A48](../../charged-heat.md) | `1a5fc9e24ce841f277022c17252b72779f2459b590657eebc488868c32e904f5` |
| [A49](../../crossing-source.md) | `be488d669e3f8825fc5ba02ee9fda0761e8197509ab717ab4fec3b50cd1cf15e` |
| [A52](../../turned-ring.md) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [G5](../../alternating.md) | `af3140d4629316079dd1f2af69aa823f42e3f77f138ae2b9d22fde8d15e14788` |
| [H12](../../two-edges.md) | `1713844f66f05eba84e776c971f7abc2805f76e40aa9347e6fa5638758e6fc3b` |
| [R38](../../cup-energy-inequality.md) | `4a275417d0a8edf10cb4c9d763d56187c73bbe88361ffc024736b3b362cafc9c` |
| [R63](../../uniform-conformal.md) | `9cf56a39f527c6cff803e8b48921dcfb522616d19311595070ebdaaf020bfec9` |
| [R63 review](../uniform-conformal.md) | `f8dc0dcd5a1595eca75f22f23ddc05324a7cfbb23dfb8fa3ac3e2a7d107e173a` |
| [Rate transfer](../diagram-rate.md) | `7dae9c9f8785b0db886f25cbef1eb4ae61ef9355197e7e5b62ebd5dcb3922778` |

**Required findings.** None. I added no proof step and edited neither study.
