# Cross-check of the refinement energy test

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent review of [PR95](../../reconstruction/refinement-energy.md) by GPT-6.3 Astra.*

**Verdict. Pass for PR95.1–5 at the pin below. No required repair.** I tried to break each step and failed. I fixed this verdict without opening the primary review.

**Does building wavelets imply the physical spectrum? No. A bank with inequality (1) at every step, and a base margin that survives the losses, does give a lower bound on it.** With (1) at $p=1$ the scaled joint gap stays open and the heat is $e^{O(1/s)}$, with every discarded state counted. Criticality needs the further tests listed below. With them PR95 is a genuine sufficient condition for PR1. The Ising chain in §§4–5 confirms that the conditions can be met. It does not discover a spectrum, since its bank is built from the known plane waves.

| File | SHA-256 |
|---|---|
| PR95, reviewed | `d52f28d3555b0619a1cf8e575ddae9943e0a2895daa859e774ecc212cb7b2ce8` |
| [PR1](../../reconstruction/principle.md) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [PR2](../../reconstruction/vacuum.md) | `c897ff06962438448e37cd4b067fe5258ad41d6e5219e69f288db01d294e9783` |
| [PR3](../../reconstruction/overlap.md) | `dda2966795a1a91164e0b5aedf79dd75ab8f88588d78571b2a4a2c2296a656f1` |
| [PR10](../../reconstruction/pressure.md) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR11](../../reconstruction/windows.md) | `5c96d3f27bae0f52bda007e271e8408a5a4fe8b7fa78f28ac894fa06a14de9fa` |
| [PR48](../../reconstruction/neutral-tests.md) | `5ecf204edd06441e8f660caecf7918b94600730ca714b55cc4cd01630e34556b` |
| [PR59](../../reconstruction/order-quantization.md) | `f98d6df47a873065e61ee833f55fc3ca6e640dafd7d8e35d3e86a61ba1aaa5b7` |
| [W42](../../variable-bank.md) | `063b527d4ab848cbe4cbd07a9af284d3d7627e2af528bb16e2d05da26e3115c2` |
| [W43](../../variable-circuit.md) | `abb138acbff6efb2a6471c17722edc9637009f493dcc4efe0d92f9ec69f81294` |
| [W18](../../periodic-bank.md) | `5abab99b2fc6e8aee42601ec49ce6017b3a73d65aafade854476737ce9675b79` |
| [F3](../../ising-wavelet.md) | `956b776cf805dd74c5287f8f50d6778516d2d1c5aba7ac131656c118beed7a7b` |
| [F4](../../ising-ring.md) | `8b6f35dd0fb29891dc67fc19aa7662394511444a032afdaee990788e124c62e5` |
| [F6](../../ising-selection.md) | `862b29d01161bacc040b7ee8fcf44d3f630c5820cbec8a8878bf18b03f57aa59` |
| [F7](../../ising-punctures.md) | `412226699f524a36c5cc0a677377142752b96d063002abae895834b176807594` |

I took the reviewed statements of these dependencies as inputs and checked that PR95 meets their hypotheses. I did not re-review their proofs.

## What is still required

The word "finite" in (1) means a finite matrix at each size. The inequality must be proved at **every** size beyond the base, with summable loss. For a new category all of the following are open.

1. **A fixed interaction and a bank satisfying (1).** This is an inequality on the whole of $K_n$, including extensively excited states. A bound on $V_n^*D_nV_n$, or a small leakage of chosen trial states, does not replace it.
2. **The joint base margin (3), over all punctures.** The unit puncture alone cannot detect criticality. In $\mathrm{Vec}_{\mathbb Z/2}$ the product chain $S=-\sum Z$ satisfies (1) there with zero loss and $\gamma\le2$. It fails jointly because the puncture $(s,\chi)=(+,-)$ has a second zero.
3. **An upper bound on the punctures.** Equation (1) only bounds energies from below. Bounded bottoms come from PR59.3, which uses preparation (I) as well as the gap and heat.
4. **Preparation (I).** Test (10) gives (S) on the unit ring. Passing to (I) uses (R), the symmetric density and all large even sizes. Otherwise (I) needs its own proof.
5. **Propagation.** This needs (1) at $p=11$, both decay tests (6), the exact speed $v$ in (5), and either $b=2$ with $w'>v$ and the reflecting symmetry, or the stated exclusion window.

Three limits on item 5 follow from the proof.

- **The speed is an input.** At fixed $m$ the compressed second difference in (5) is generically of order $n^{-4}$. A wrong $v$ therefore fails (6) at $s=5$.
- **The choice of density matters, beyond its sum.** The double zero of $F$ at $-1$ suppresses the order operator linking the two branches. An unsymmetrised density with the same $S_n$ has a simple zero, and its second word decays only as $(m/n)^4$.
- **The spectral exclusion is sufficient, not necessary.** It also rejects a theory with weight-one currents in the unit puncture, whose first-harmonic states sit at energy $v$.

## The attacks

### §1, gap and heat at $p=1$

- **Signed energies, ⟨1⟩1.** Min–max applies to $U_n^*(1+B_n)^pU_n$, the compression of the power. The odd root is monotone on all of $\mathbb R$, so no sign is assumed for the nonunit punctures.
- **Induction, ⟨1⟩2.** One has $1+\lambda_2(D_n)\ge a_n\min(1+\lambda_2(D_m),1+\gamma n)$. Every partial product of the $a_n$ is at least $r$. Under (3) the second joint eigenvalue is positive. The unit zero is then the lowest joint eigenvalue, so $D_n\ge0$ is derived at each size. The detail levels of the next step cost at least $\gamma n$ only after this.
- **Unit rank.** The synthesis preserves punctures, so a unit input has no zero-detail component in another puncture. Its nonzero details may carry any label, and they all pay $\gamma n$. This gives (4).
- **Cost of the discarded states, ⟨1⟩3.** The detail trace is $(1+Ce^{-a_ns\gamma n})^{\lceil An\rceil}$. The scalar terms telescope to at most $s$. The remaining logarithms are bounded by disjoint intervals $[\beta n,n]$, giving $O(1/(rs\gamma))$. The constants do not depend on the chain.

### §2, propagation at $p=11$

- **Leakage, ⟨1⟩1.** The zero-detail part of $U_n\xi$ is $V_n^*\xi\otimes0_n$, so the moments descend with total factor $r^{-11}$. The discarded norm is $O((1+K)^{11/2}l^{-11/2})$.
- **Both words, ⟨1⟩2.** The factor $3$ in ⟨2⟩2 is right. The step errors sum to $((1+K)/n)^s$ because $s<11/2$. Among odd powers $p=11$ is the first with $p/2>5$.
- **Test (II), ⟨1⟩3.** The factor $n\cdot n\cdot((1+K)/n)^2$ is uniform in $m$. Nonzero aliases contain the unsubtracted $nS_n$, of norm $O(n^2)\le O(m^2)$.
- **Equation (9).** $[D_n,[D_n,E_{m,n}]]\Omega_n=D_n^2E_{m,n}\Omega_n$ holds exactly, and the second difference contributes $\omega_n^2E_{m,n}\Omega_n$. The total is $n^3\cdot n\cdot((1+K)/n)^5$.
- **First harmonic, ⟨1⟩4.** A level below $w'$ at one first-harmonic phase forces another at the conjugate phase. With the ground that makes three, against $b=2$. Both the symmetry and $n\ge3$ are used.

### §3, local recovery

- The telescoped distance from a bounded band to the image from size $m$ is $O_K(L_0^{-11/2})$. The order is $n\to\infty$ at fixed $L_0$, then $L_0\to\infty$, then $K\to\infty$. This matches (10) and (S), including growing supports of $o(n)$ cells.
- Translation to the initial chart uses invariance of the unit ground and heat. The refinement itself need not be translation covariant.
- PR48.2 step 2, substep 1 needs unit purity, (S) and (R) on all large even sizes. The first two are proved here and the third is assumed. PR59.3 then uses the joint gap, heat and (I), without circularity.

### §4, the Ising circuit

- **Sizes.** $m=2\lfloor n/4\rfloor$ is even, $n/m\in[2,3]$, and $n\ge2n_0$ gives $m\ge n_0$. Every large even size is reached. F3.4 applies on this compact ratio range, on both seams.
- **Stencils.** $g_2=\sin k+\sin^3k/6$, $g_2''=-\tfrac32\sin^3k$ and $\max g_2=7/6$. The energy offset (13) is correct, including $a_1+3a_3=1$ and $a_1+27a_3=0$. Range three cells is right.
- **Exact bank, ⟨1⟩3.** The unrouted fine modes have offset at least $m-m(n-m)/(4n)\ge5m/6$. Each costs at least $8m\sin(5\pi/24)>4.87m$, against a coarse cost of at most $14m/3$ and a detail cost $n\le3m$. Both sides are block diagonal in the routed occupations and the remaining number, so the eleventh power needs no operator monotonicity. Only the reference offset is lost.
- **Circuit error, ⟨1⟩4.** The pair bound $\sqrt{k+2}\,\|C\|_{\rm HS}$ is correct. The lowest energy band gives $n^{p/2}\sqrt n\,\eta_n$ and the higher bands give $n\eta_n$. The weighted exponential yields (12), so $p=1$ needs $n\eta_n$ and $p=11$ needs $n^6\eta_n$.
- **Margins.** The base gap tends to $\pi/4>1/2$. The unit puncture has levels $0$ and near $2\pi$, then at least about $4\pi$. At $r=0.95$ one gets $w'\approx8.9>2\pi$.

### §5, ascending words, time and widths

- **Frequency counting, ⟨1⟩3.** The formula for $F$, its double zero at $-1$, and (16) are correct. Near equal zeros the quadratic terms of (16) cancel. Near opposite zeros $F$ supplies the missing two powers. With $O(m)$ retained waves and bounded rank this gives rates $2$ and $5$ in both stencils and on both seams.
- **Shift between twists.** The reference means differ by $h_n/n^2=O(n^{-2})$, so one scalar serves all punctures for $h_j$. The second word is needed only on the unit.
- **Accumulated circuit error, ⟨1⟩4.** The telescope multiplies each $l\eta_l$ by the distance to scalars already reached, at most $C(l/n)^s$. The sum is $n^{-s}\sum l^{s+1}\eta_l$, controlled by (14) at $p=11$.
- **Arbitrary effects.** The mass of a retained vector on $k$ cells is $O(km/n)$. Averaging over the retained Majoranas gives $O(m\sqrt{km/n})$, which vanishes at fixed $L_0$.
- **Reflection, ⟨1⟩5.** $A=X\otimes X$ turns to $|v\rangle\langle v|$ with $v=|01\rangle+|10\rangle$, orthogonal to the cup. The two one-site terms of $B$ turn to mutual adjoints. The resulting $h_j$ is exactly (11) for the first stencil.
- **Second stencil.** The order bound $D^{(2)}\ge c_0D^{(1)}$ and the common ground transfer the bounded-band statement of PR2 V2. The second heat bound then gives (V) and (I). Nothing assumes (R) for this stencil.
- **Time, ⟨1⟩6.** Equation (15) is a norm statement on a bounded coarse band. The energy differences are $O_K(m^{-2r_0})$, and the example at offset $1/2$ attains this order. It does not bound the energy of $V_{n\leftarrow m}\xi$ for the actual circuit.
- **Widths.** The collar is $\sum_{l>m}(1+w_l)/l$, finite with vanishing tail for $w_l=O((\log l)^2)$. Vanishing of $w_l/l$ alone does not suffice, as the study says.

## Scope

- **Spectral input.** PR95.1–3 use no solved spectrum. PR95.4–5 use the exact dispersion, its zeros, its concavity and a bank adapted to them. They verify the criterion on the known chain.
- **Not a primary-field calculation.** Test (6) concerns two specified words modulo scalars. Its exponents bound their decay and identify no scaling operator.
- **Not a fixed renormalisation channel.** The circuits depend on the size, with growing width. No fixed point, scale-invariant tensor or spectrum of one channel is used or produced.
- **Sufficiency only.** Necessity of (1), (6) or (10) is neither claimed nor proved. No new category gains a passing interaction.

## Diagnostics

One small floating-point check composed the exact bank on both seams. It proves nothing.

- For both stencils at $n=64$ and $126$, down to $m=2$ and at three positions including the seam, the two compressed norms divided by $(m/n)^2$ and $(m/n)^5$ stayed bounded, at most $3.9$ and $406$.
- For the unsymmetrised density the second ratio grew like $n/m$, as the simple zero predicts.
- For every even $n$ from $4$ to $64$ the least unrouted fine cost was at least $1.16$ times the largest coarse cost and at least $2n$. The routed overlaps were one.
- Formula (13) matched the direct sums at $n=8,16,32,64$.

I did not build the local circuit numerically or diagonalise a many-body energy.
