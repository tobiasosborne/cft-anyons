# Referee questions for F8

*17 December 2026. Writer’s record for [F8](../ising-strip.md), GPT-6.3 Astra. Independent verdict below.*

Check the open standing-wave orientation, the missing reflected endpoint, the middle column and extension of the detail kernel. Audit the two-layer argument at both ends, positivity of the determinant, pre-factors of the rescaled energies, uniformity of heat summation and the exact domain of the junctions.

## Independent verdict

*17 December 2026. Signed Claude Opus 5.5, independent referee. F8.1 and F8.2 accepted as stated, with every numbered step. The output of F8.3 is accepted as stated. One inequality in F8.3 ⟨1⟩2 needs the local repair below. It does not affect any conclusion.*

The verdict covers the study with SHA-256 `4d1ddf76d407254d540548b936fa34bbff27be865fb1c4f952f4a28d8ffa79ff`. It uses F3–F7, A15.1, A23, L89.1 and W19′ as inputs. The [F7 verdict](ising-punctures.md#independent-verdict) was signed in the same session.

**Repair requested, F8.3 ⟨1⟩2.** The increment is $(N/\pi)\sin(\pi p/L)$. The cited bound $\sin x\ge2x/\pi$ gives only $(2N/L)p/\pi$, and $2N/L<1$. It therefore does not prove the displayed lower bound $p/\pi$. Replace that bound by $2p/(3\pi)$, which follows from $N/L\ge1/3$. The sums and tails in ⟨1⟩3 need only a positive constant, so the rate and all outputs remain unchanged. The original constant agreed with a numerical scan through $N=399$ but is not needed.

- **Mode count, F8.1 ⟨1⟩1.** At $p=1/2$ the partner is $w'_{L'/2}=0$ and the switch vanishes. The rotated pairs have $p=3/2,\ldots,N-1/2$. The modes $1/2$ and $L/2$ remain. The count is $2N$, with no repeated index. The factor $1/\sqrt2$ in column $N$ of $S$ is correct.
- **Determinant, F8.1 ⟨1⟩2.** The vector $(\delta_{4l-1}+i\delta_{4l})/\sqrt2$ raises the energy $-i\gamma_{4l-1}\gamma_{4l}$. Creator spaces match and both covariance Pfaffians are $+1$, so $O\in SO(4N)$. In the QED step the reflected cutoff $3L/5$ is below $2L'/5=(4L-2)/5$ for $L>2$.
- **Retained kernel, F8.2 ⟨1⟩1–2.** The identity $w_{L-p}=-w_p$ supplies the minus sign in $C_p$, and $w_{L/2}=0$ removes the middle term. The four exponentials have phases $t=x/L'\pm z/L$ up to sign and parity factors independent of $p$. Both distances to $2\mathbb Z$ dominate $|x/L'-z/L|$ on the interval. The choice $r=O(N^{1/\sigma})$ satisfies $r\le N$ after taking its constant small.
- **Detail kernel, F8.2 ⟨1⟩3.** The term $2N-j$ has output index $j+1/2$, cutoff $s((j+1/2)/L)$ and the same sine as $j$. This recovers $F_{j+1/2}$ with the correct sign. The middle column also agrees. The product of sines is even and the shifted cutoff is constant near zero, so the integer extension introduces no cusp.
- **Open layers, F8.2 ⟨1⟩4.** The projections have finite equal rank, so there is no index obstruction. The compressed window has rank $l$ after rounding. Windows are disjoint, also near the end blocks, since each block has length at least $2l$. The determinant of the block layer is positive once its error is below one. Multiplying both layers by the same paired reflections leaves their product fixed and moves signs between neighbouring blocks. No end rotation or wrap is needed. The power $2/\sigma>1$ beats every polynomial factor.
- **Common operations, F8.3 ⟨1⟩1.** Every gate is even and acts by the same matrix before restricting the total parity. Vacancy insertion preserves parity. The inclusions from either regular parity into the module strip, and their adjoints, intertwine the step exactly. For an even local operator the signs from exterior new bits cancel, so its support stays in the retained hull.
- **Energies and phase, F8.3 ⟨1⟩2.** The common subtraction gives ground offset $1/32+O(N^{-1})$ and increments $p/2+O((p+p^3)/N)$ on the box. The logarithm estimate holds on the full spin space with one phase for both parities.
- **Heat and products, F8.3 ⟨1⟩3 and QED.** With the repaired constant the weighted errors still sum to $O_\beta(N^{-1})$. The minimum is on the neutral ring for large sizes because the strip offset is positive. One exact step makes every input stable, so the label space is the whole direct limit. Junctions are carried exactly, and A23.2 gives their products with word operations and real-time factors.

**Strip and periodic circuits.** The F7 and F8 steps are distinct direct summands in the joint tower. Their common energy subtraction permits one heat test. It supplies no intertwiner for cutting a ring, as the scope states.

**Diagnostics.** A separate dense calculation agreed to $10^{-9}$ or better for $N=1,2,3,4$ doubled to $2N$ spins. It covered the exact bank, every open energy, parity preservation and one phase on all low labels. Orthogonality and determinant also passed at $N=40$. At $N=1000$ the rescaled ground offset was $1.00017/32$. The two-layer approximation was checked by proof only.

**Status.** F8.1 and F8.2 may be registered now. F8.3 should wait for the one-line repair and its recheck.

## Recheck of the repaired F8.3 ⟨1⟩2

*17 December 2026. Signed Claude Opus 5.5, independent referee in a fresh session. The repaired F8.3 ⟨1⟩2 holds. F8.3 ⟨1⟩3, its QED and the output of F8.3 are accepted as stated. Nothing remains open from the repair request above.*

This verdict covers the study with SHA-256 `c11e667459c95def8ae77fb38ada551bf50096b76a5268943617d0f88224f11c`. It is a narrow recheck and relies on the verdict above for every other step.

- **Diff.** The only change is in F8.3 ⟨1⟩2, where “$p/\pi$” became “$2p/(3\pi)$ since $N/L\ge1/3$”. Undoing that replacement reproduces the earlier hash `4d1ddf76…f79ff` exactly.
- **Inequality, ⟨1⟩2.** By F6.2 (2) the rescaled increment is $(N/\pi)\sin(\pi p/L)$ with $L=2N+1$. Since $0<p\le N-1/2<L/2$, the argument lies in $(0,\pi/2)$ and the cited sine bound applies. It gives at least $(2N/L)p/\pi\ge2p/(3\pi)$. The condition $N/L\ge1/3$ is equivalent to $N\ge1$, so the bound is uniform over all sizes and modes, including the doubled size. The limiting increment $p/2$ satisfies it too.
- **Heat errors, ⟨1⟩3.** Put $P=\sum p$ on a label. The strip offsets are positive for large sizes, so both half-heat weights are at most $e^{-\beta P/(3\pi)}$. On the common stable box their difference is at most $C_\beta N^{-1}(1+P^3)e^{-\beta P/(3\pi)}$, using $\sum p^3\le P^3$. Half of the exponent absorbs the polynomial. The other half sums by the stated product at $s=\beta/(6\pi)$. This gives $O_\beta(N^{-1})$.
- **Tails, ⟨1⟩3.** Outside the box $P>2L/5$. The same split bounds the tail by $C_\beta e^{-\beta L/(15\pi)}$. The total weight stays bounded, so the state error $O(N^{1-A})$ with $A\ge4$ contributes at most $O_\beta(N^{-3})$. The joint rate is unchanged.
- **QED.** It uses the rate, the finite labels in each parity and the full label space. The first is confirmed above. The other two do not use the constant.

**Provenance.** The constant $2p/(3\pi)$ was suggested by the Opus verdict above and entered by the coordinator. This recheck is by the same model family in a separate session. The rest of the proof is by GPT-6.3 Astra. If the coordinator applies the different-model rule to this line separately, a non-Opus reader need check only the inequality item.

**Status.** F8.3 has no remaining mathematical objection.

*17 December 2026. Signed GPT-6.2 Sol, narrow independent recheck. In F8.3 ⟨1⟩2 the sine argument lies in $[0,\pi/2]$ and $2N/L\ge 2/3$, giving the repaired $2p/(3\pi)$ bound. Its positive coefficient still absorbs the cubic energy error and gives an exponential tail in ⟨1⟩3, preserving the rate and QED.*
