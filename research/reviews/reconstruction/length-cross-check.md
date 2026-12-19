# Independent cross-check of the fluctuating-length construction

*19 December 2026. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Second report on PR77 and PR78, both by GPT-6.3 Astra. I checked the steps and ran the diagnostics below without opening the primary reports or the existing tests.*

| Study | SHA-256 |
|---|---|
| [PR77](../../reconstruction/fluctuating-length.md) | `7b797bdd658695e2ec4925e836b1c8e981658edc0bc32635aa782befc2d17810` |
| [PR78](../../reconstruction/length-controls.md) | `286882d9ef2560bf295eff740f9395790a5d9a389a231c9e99fabda59f0c9240` |

The studies were untracked files. The repository head when I signed was `d2d146c`.

## Verdict

**Pass both studies as written, with no mathematical repair.** I tried to break the join at each point below and found no failing step and no counterexample.

- **PR78.1–2.** Vanishing of an effect in the reference state passes to the other listed states. This holds on the full matrix algebra of an interval of fixed fraction below one, and on the even Majorana algebra for the second type of covariance. No norm limit is claimed and none is needed.
- **PR77.1–6.** For each unitary fusion category with Ising fusion rules, and either sign $\nu$, the one density (1) satisfies all four PR1 conditions on all sufficiently large $n\in8\mathbb N$. The range is three, the subtraction $e_n$ is the unit ground energy, and $v=4\pi$ in every puncture. The ray charges are $3/2$ each.
- **The join.** PR1 §2 then applies with $Y=\sigma\oplus\sigma^2\simeq1\oplus g\oplus\sigma$. This site contains the unit, generates and is multiplicity-free. The physical conclusions hold on common subsequences, as PR1 states them.

This proves the PR0 existence statement for the Ising fusion rules only, conditional on the reviewed PR1 theorem. PR0 for other inputs remains open.

## Attempts to break PR77

### The whole ring, all punctures (§§1–2)

- **⟨1⟩1–2 of §1.** A long last cell costs $T_L^2$ and a short one $T_L$. The common factor $u$ and the extra $u$ on a wrapped long cell give $U=u\,\bigwedge^pS_\gamma$ with $\gamma=(-1)^{p-1}u$. Then $U^n=u^{n+p}$, as A1 requires. The hop across the cut has net factor $T_L$ in the direction stated. The cut therefore adds no separate puncture-dependent term.
- **⟨1⟩2 of §2.** The seam sign commutes with $T_L$ because moving $s_0$ round the cyclic product crosses exactly two anticommuting neighbours.
- **⟨1⟩4 of §2.** The count $1+1+1=3$ bounds the unit summands. The antiperiodic vacuum makes the plus block invariant, and cancelling the spectator cups makes the unit summand central. No third label can carry that vacuum.
- **⟨1⟩5 of §2.** The overlap $\nu^l\sqrt2$ and positivity of the ground vector fix the sign $\nu^{L/2}$. At $n\in8\mathbb N$, $L_0/2$ is even, so $u=1$ for both signs. At $n\equiv4\pmod8$ and $\nu=-1$ the unit and its parity lift exchange roles and the proof fails. The period eight is therefore used.

### Subtraction and competing states (§3)

- **The unit ground.** At $p_0$ the parity lift has the same fine energy as the unit. It is separated only by the twist $u=-1$ in the hopping system, at scaled cost tending to $\pi$. The even periodic case costs $\pi/2$ in the limit. These are the closest competitors at $p_0$ and neither closes.
- **Other counts.** The cost $4(p-p_0)^2/\pi$ beats the fine correction $-C|p-p_0|/n-O(n^{-2})$ for every other $p$, including $p=0$ and $p=n$.
- **⟨1⟩5.** The unrestricted orbital minimum is at least $e_{\rm hop}$ on every grid, so the product bounds are uniform in $u$. Half the quadratic cost suffices for the sum over $p$.

### Local preparation on the full algebra (§4)

This was my main target. Count-diagonal estimates do suffice, for the following reason in ⟨1⟩1–2.

- For an effect $B$, $\|P B P\|\le\operatorname{Tr}PBP$, and the band has uniformly bounded rank. Only diagonal expectations in the product eigenbasis are needed.
- Each basis vector has a fixed total $p$. Equal exterior words then force equal interior counts, so (5) is exact. Entries changing the count do occur in $PBP$ between different $p$. Positivity controls them.
- The test covers every effect in $\operatorname{End}(Y^k)$, hence $X^*X$ for count-changing $X$. Products and adjoints then come from V1–V5 of PR2. They need no further estimate here.
- ⟨1⟩3 keeps the fine interval below a fixed fraction of $L_0$ because $L-(k+l)\ge n-k$. The bound is uniform in every feasible $l$.
- The final selection of a block of minimal reference probability is sound. Both conditional means are taken with the same tested weights $\rho_l(1)$. ⟨1⟩4 supplies their vanishing reference mean.
- Periodic even rings can mix the two parity blocks under $T_L$. Even tests do not see the cross term. The paired zero waves have the form (4) of PR78 exactly, so ⟨2⟩3 covers their off-diagonal covariance.

### Energy tests with random positions (§§5–6)

- **(6).** The constant $2/\pi$ enters $t_r$ per strand, so it also couples to the cell count. Its sum with the vacuum bond energy is $O(n^{-2})$ at each strand. No uncancelled density mode remains.
- **⟨1⟩2 of §5.** Enlarging the total band to the fine band times all orbital states makes the operator block diagonal in positions. This step legitimately handles the random strand labels.
- **Aliases.** At nonzero $m\in n\mathbb Z$ there is no subtraction in $E_{m,n}$. The resulting $O(n^2)$ scalar is within the stated bound because $|m|\ge n$.
- **(7).** The count in the first $j$ cells has mean $j/2$ and variance at most $j/4$. The phase error is $O(n^{-1/2})$ in norm on each fixed band, and (II) controls the tail under heat.
- **⟨1⟩4 of §6.** The fine pair changes the orbital twist to $-u'$. The first-order change vanishes because the old sea and the seam hop are real. The remaining expectation is $O(n/L_0^2)$.
- **Speed and charge.** The hopping velocity is $4\pi$. The fine velocity is $8\pi\lambda n/L_0=4\pi$. At the second harmonic the two weights are $1/2$ and $1/4$, so PR1 (7) gives $3/2$. The first harmonic vanishes exactly in both comparison vectors.

## Attempts to break PR78

- **⟨1⟩1–2 of §1.** The projection $\widehat C$ has the dimension of the original space as its rank, so the two doubled states have equal particle number. In the trace formula the order of the noncommuting factors is correct.
- **⟨1⟩3 and QED of §1.** $C'$ is a positive contraction because $P_\delta$ is spectral for $A$. Slicing and Cauchy–Schwarz treat arbitrary effects. The order is size first, then $\delta\downarrow0$.
- **⟨1⟩1 of §2.** The sine part of the kernel is independent of circumference and cancels. The remainders have radius of convergence one in $h/L$, which is where a fraction strictly below one is needed. Arbitrary real offsets and odd $L$ enter only through bounded $r,s$.
- **⟨1⟩2 of §2.** The strong limit is taken with the approximation vectors fixed. A vector at spectral value zero or one would be a one-sided Fourier series vanishing on an arc, which is impossible. Extension by zero adds kernel only outside the interval.
- **⟨1⟩QED of §2.** The sign $1-iG=1-C+C^{\mathsf T}$ is correct. An even effect stays an effect in the gauge-invariant representation.

## What is chosen and what is not claimed

None of these points is a gap. They should travel with the register entry.

1. **The two constants come from solving the two systems.** $2/\pi$ cancels the bulk energy per strand and puts the filling at one half. $\lambda=3/4$ equates the velocities at $L_0/n=3/2$. They are fixed finite numbers, and no target spectrum is imported. The construction gives a solved prescription for this fusion ring. It does not give a selection rule for general inputs, and no stability under changes of either constant is proved.
2. **There is an exact on-site conserved charge $p$.** The factorisation (2) relies on it. The hopping system supplies one unit of each ray charge. I found no clock, propagation record, size-dependent coupling or input braiding.
3. **The full input is used.** Odd $L$ carries the four punctures with underlying $\sigma$, and no puncture is dropped.
4. **The limit is along subsequences.** Neither study claims convergence of the marked family on the entire schedule.

## Diagnostics

Scratch scripts, not committed. They are sanity checks and prove nothing.

- **Exact rings from crossings.** I built $T_L$ from the braid representation for all nine punctures and both signs, independently of the Clifford argument. For $3\le L\le11$ the full spectra match (3), including parities. The unit and parity-lift shifts are $\pm\nu^{L/2}$ as stated.
- **The coupled ring.** I formed $\sum_jU^jhU^{-j}$ directly on cells. At $n=4,5,6$ all spectra match (2) for every puncture, count and sign.
- **Low levels at $n=8$.** In units of $4\pi$ above the unit ground the lowest values are below. The ground is simple for both signs.

| $\nu$ | unit | parity lift | $1+g$ | the two with $g$ | the four with $\sigma$ |
|---|---|---|---|---|---|
| $+1$ | 0 | 0.2533 | 0.1257 | 0.4961 | 0.3145, 0.3145, 0.5441, 0.5441 |
| $-1$ | 0 | 0.2533 | 0.1257 | 0.4961 | 0.3713, 0.3713, 0.3744, 0.3744 |

- **All labels together.** I read the limiting one-step phases from the exact small rings and formed the nine continuum partition sums. They transform with the $S$ and $T$ matrices of $Z(\mathcal C)$ to $10^{-15}$ for both signs. This tests the label assignment. PR77 does not claim it.
- **Vacuum response.** With the actual fluctuating positions, $2e^{2av|m|}\|e^{-aD_n}E_{m,n}\Omega_n\|^2/v^2$ at $av=1/2$ is as follows. The values agree for both signs.

| $m$ | $n=8$ | $n=16$ | limit in §6 |
|---|---|---|---|
| 1 | 0.0033 | 0.0008 | 0 |
| 2 | 1.6686 | 1.5329 | 3/2 |
| 3 | 13.5050 | 7.3004 | 6 |

- **PR78.** The trace norm of $C-A$ is stable for $96\le N\le768$ at fractions $0.5$ and $0.8$, with odd lengths, shifted grids and edge changes. Its part at the spectral ends decreases with $\delta$ at a rate that does not worsen with $N$. The decrease is slow at fraction $0.8$ with several edge changes. The determinant identity and the bound (3) held for 200 random noncommuting pairs on four modes.

## Imports read

I checked the steps cited from these files. I did not referee the files again, and I rely on the recorded verdicts of PR1 §2 and PR2 V1–V5.

| Study | SHA-256 |
|---|---|
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR65](../../reconstruction/free-preparation.md) | `24123b449e2fdf3c7f91b83cec9a48f320a18dce8cc56901ac39c16e50f6592e` |
| [A1–A2](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [W11](../../hopping.md) | `32727fd183d29861f12d05b24311143e69a85b65704ad72e456177cf76174f39` |
| [F4](../../ising-ring.md) | `8b6f35dd0fb29891dc67fc19aa7662394511444a032afdaee990788e124c62e5` |
| [F6](../../ising-selection.md) | `862b29d01161bacc040b7ee8fcf44d3f630c5820cbec8a8878bf18b03f57aa59` |
| [F7](../../ising-punctures.md) | `412226699f524a36c5cc0a677377142752b96d063002abae895834b176807594` |
| [L3](../../tube-paths.md) | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` |

**Required findings.** None. I added no proof step and made no edit to either study.
