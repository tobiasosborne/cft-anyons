# Cross-check of the mobile winding obstruction

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent review of [PR100](../../reconstruction/mobile-winding.md) by GPT-6.3 Astra. I had not seen the other referee's report.*

**Verdict. Pass for PR100.1–5 at the pin below, with no required repair.** For the exact PR93 bond at every fixed $d>3$, $M\Delta_M\to0$ along the sufficiently large multiples of four. I tried to break each load-bearing step and found no unproved implication inside this claim.

**Consequence.** With the reviewed [PR93.4](../../reconstruction/mobile-vacancy.md#4-the-haagerup-test), the fixed mobile bond with $a=\rho$ in $\mathcal H_3$ fails the uniform joint scaled gap of [PR1](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input). This holds on every infinite subsequence of the scheduled sizes and whatever the sign of $B$. It rules out this interaction at these coefficients. It does not touch PR0.

| File | SHA-256 |
|---|---|
| PR100, reviewed | `01b8c621c8012695d5b4223b1d384653b971deb5e7b122cbb9799dbedfc642d8` |
| [PR93](../../reconstruction/mobile-vacancy.md) | `cb7c270b8a28c827724692b80205af83b407e44eb66a551495313ac84403f438` |
| [PR94](../../reconstruction/mobile-spectrum.md) | `715d451e9e612c6c4061fab702dca6c9f3062922b2cbcdec56572b6c46ae905d` |
| [PR88](../../reconstruction/vacancy-flux.md) | `22d68cf4a8361f51c6076cf5effe421b812104c53a7325381a25f8e4a5edad12` |

I took the reviewed statements of PR88, PR93 and PR94 as inputs. I reread PR88.4 and PR93.4 for the last implication.

## §1. The two decorations

**Same uncoloured law (⟨1⟩2).** Correct. A contractible curve has weight $\zeta_k+\zeta_k^{-1}+k-2=d$. A spatial one has $2\cosh u+k-2$, which is $d$ at $u=g_k$. With the vacancy pin every curve closes and every choice of tags is a history of return words, so there is no hidden constraint between loops.

**Equation (1) (⟨1⟩3).** Correct. The pinned rate is convex in the log of the spatial loop weight. Comparing weights $2<3<d$ gives the stated constant with the right direction. This is the first use of $d>3$. The distributed seam exponent on every link, including the wrap, is $u/M$ times the change of the second tag, so $P_k'(g_k)=O(1/M)$.

**Time symmetry (⟨1⟩4, QED).** Correct. Two words joined by a move determine the link, so $A_{ij}$ is well defined. The entropy production is exactly $2g_kP_k'(g_k)$, with no factor of $M$ lost. On a fixed microscopic window the relative entropy is $O(T/M)$. The geometric mean of the forward and reversed path densities is (2), including holding rates and endpoints. The bound $\|p-\sqrt{pq}\|_1\le\sqrt{\mathrm{KL}}$ is valid. Since $P_*-H_k(0)\ge0$ and $\|w_k\|=1$, $\|e^{T(H_k(0)-P_*)}w_k-w_k\|\to0$ at each fixed $T$.

**Normalisation.** The weight (2) has mass at most one and is never renormalised. Later steps use only this and its total-variation distance from a probability law.

## §2. The current inequality

**The potential $F$ (⟨1⟩1).** Correct. The sum over edges is finite because $\phi(0)=0$ and $\phi(1)=1$. Left multiplication by $b$ adds the $x$-exponent of $b$. At the seam this exponent is $A_{ij}$. After undoing the multiplier, one height moves along one edge, so just that $x$-edge changes its window fraction, by $1/L$. The widened interval covers both the old and new fraction. This gives $|a_{ij}|\le((s_0-r_0)M)^{-1}$ and the squared bound.

**Absorption (⟨1⟩2).** Correct. The step uses $(\sqrt q-\sqrt{q'})^2\le|q-q'|$ and $P_3'\le g_3D$, then $g_3\max|a_{ij}|\le1/2$. The size threshold and the constant do not depend on $L$. The result holds for every choice $0<r_0<s_0<1$, so §5 may fix the thresholds afterwards.

## §3. Plane limits and surgery

**Event densities (⟨1⟩1).** Correct. The bound $3^q$ uses the physical unit reading, where the sum is Hermitian and $P_*$ is the top on $W_{\rm phys}$ by PR94. It does not need $P_*$ to be the full physical top, so no sign of $B$ enters.

**Colour rules (⟨1⟩2).** Correct. The probability $1/d$ of colour $a$ at an occupied point holds for spatial curves as well. It passes to the limit jointly with the colours of other certified closed curves. No stability of infinite geometry is assumed. Exhaustion gives the statement conditional on the full geometry.

**Surgery (⟨1⟩3).** Correct. Every dual flip is an allowed move of positive weight. Changing the inside of a box changes the loop count by at most a constant times one plus the box width and the event counts. That bound counts only strands meeting the box, so it is uniform in size and time. Spatial and contractible loops have the same weight $d$ here, so a change of homotopy class costs nothing extra. The two-sided density bounds pass to the limit on events of bounded neighbouring count and extend by monotone classes.

**Uniqueness (⟨1⟩4).** Correct.
- ⟨2⟩1 needs no ergodicity. A translated cylinder approximant is unchanged by the surgery, and the modified law is absolutely continuous.
- On the positive subevent in ⟨2⟩2 the new interior ignores the old one, so the law stays dominated. The fill never removes the chosen sign. It merges regions and adds no infinite one.
- The count in ⟨2⟩3 has $O(R^2)$ separated boxes against $O(R)$ expected boundary contacts. The side contacts use the event density.
- Two infinite curves give three distinct unbounded regions with alternating signs, hence two of one sign. **A single infinite curve separates one region of each sign and is correctly left open here.**

## §4. Excluding the single interface

**Which positivity is used.** The functional $\omega_k$ is a limit of vector states of $w_k=\sqrt{\pi_k}$, so it is positive on the full letter algebra. Nothing treats the tilted functional $l\,\cdot\,r$ as a state, and no physical positivity is claimed.

**Detector (⟨1⟩1).** Correct. The ergodic average is in mean square and $\theta$ may be random. Finite loops contribute zero conditional mean and vanishing variance. On the infinite curve $D_\infty$ is nonzero only for colour $a$.

**Marked weight (⟨1⟩2 / ⟨2⟩1).** Correct. The two reversals force $i,j$ onto one loop and give $2\cosh(g_kb)$ against $d$, with $b$ purely geometric. The bound on $b$ was the step I most expected to fail, since an arc can wind many times round the cylinder. The map to the punctured plane absorbs this winding. A spiral must then cross the row segment between $i$ and $j$, which happens at most $|i-j|-1$ times. The opposite relative sign of seam and turn is covered by the reflection $t\mapsto-t$.

**Two-colour moment (⟨2⟩2).** Correct. The marked sum in (2) is a subset of nonnegative terms in a matrix element of contractions, so it is at most one. For a loop closed in the box it equals $f_2$ times the unmarked weight with both boundary words fixed. It passes to the limit because $f_2$ is bounded at fixed separation, then to all finite loops by monotone convergence.

**Three-colour conditioning (⟨2⟩3, QED).** Correct.
- $\langle w_3,Ow_3\rangle\le l\,O\,r$ holds for the symmetric nonnegative $O=D_RA_iA_j$.
- In the marked sum the loop carries only $\pm$. Passing to the unmarked law conditions on an event of probability $(d-1)/d$. This keeps the detector evaluated under the right colouring.
- The order is $M\to\infty$, then $R\to\infty$, then $Q$ to the plane. The exit event is local at each stage. The limit vanishes because $D_\infty=0$ when the infinite curve has tag $\pm$.
- The Hölder step compares moments under the same uncoloured law, which §1 gives exactly at each $M$. The exponent is positive since $0<g_3<g_2$. The exit term has vanished before the separation grows, so its separation-dependent constant does no harm.

**Mixed triangle (⟨1⟩3).** Correct. The recoloured arcs have reciprocal activities, so the two choices sum to at least two. The marked history determines the original one. The detector lies outside the box. All discarded terms are nonnegative, and the boundary words and return constraint are unchanged.

**Contradiction (⟨1⟩4).** Correct. The detector commutes with $A_L$ and $B_L$ for $R>2L$. Cauchy–Schwarz makes the triple correlation vanish, while (5) bounds it below by $\tfrac23(1-1/d)d^{-1}\mathbb E\theta^4$. The factor one third counts the unique middle point. Hence $\theta=0$ almost surely. Stationarity then excludes a sparse infinite curve as well.

## §5. The cone estimate

**Passage probability (⟨1⟩1).** Correct. $R$ is the smaller root of $R=1+2R^2/d^2$. The condition $(p_++p_-)R<1$ is equivalent to $d-2<\sqrt{d^2-8}$, that is $d>3$ exactly. The opposite orientation convention only swaps $p_\pm$, and §2 allows either choice of thresholds.

**Finite nesting (⟨1⟩3).** Correct. Given the geometry, each height is the walk at a deterministic depth, so the hitting bounds apply at each gap. Distant gaps share no enclosing loop with probability tending to one. Finitely many edges suffice after the depth cutoff.

**Infinite nesting (⟨1⟩4).** Correct. I read ⟨2⟩1 as the joint bound
$$
c\,\Pr(\text{balanced})\le\Pr(\text{the sampled geodesic meets the chosen height}).
$$
The colours of the $k$ inner circles are then never conditioned on balance, which would have biased them. Their increments are independent given the geometry, the samples and the other colours. The endpoint bound $\rho^k$ is a correct spectral estimate on the tree, against at most $2k+1$ vertices.

**Order of limits (QED).** Correct. At fixed $L$ the single-window fraction is a function of finitely many row labels, so $M\to\infty$ is taken first. The constant of §2 is uniform in $L$, so $L\to\infty$ follows. Every subsequence has a further one with limit zero.

## The implication for PR93

If $B\le0$ at some size, PR93.4 puts the joint maximum in the $b$ sector and the simple unit ground with a positive joint gap fails there. If $B>0$, then $\Lambda=P_*$. The positive circle eigenvalue $1$ of PR88.4 then gives one fixed nonunit $z$ with
$$
0\le M(\Lambda-\Lambda_z)\le\Bigl(1+\frac{\log2}{\log(d/2)}\Bigr)M\Delta_M\longrightarrow0 .
$$
So the first margin in PR93 (8) fails.

**Not established here.**
- There is no rate for $M\Delta_M\to0$. Compactness gives none, and an exponential bound is not claimed.
- Nothing is shown about $MB$, $MG$ or the gap $g_W$ of PR94.
- The argument says nothing for $2<d\le3$, for other coefficients or for other bonds.
- For other inputs with $d>3$ the limit $M\Delta_M\to0$ holds. PR100 states the gap obstruction only for Haagerup.

## Editorial notes

Neither note affects the verdict.
- The display for $D_\infty$ in §4 ⟨1⟩1 has a stray comma between $\theta$ and the indicator.
- In §5 ⟨1⟩4 the joint reading above would be worth one sentence.

## Diagnostics

These are small scratch checks, not evidence for the limit, and are not in the repository.
- Exact matrices at $M=4,6$ with $d=(3+\sqrt{13})/2$. $P_2(g_2)=P_3(g_3)$ and the uncoloured laws agree to rounding. At $M=6$, $\Delta=0.0600$ against $0.0705$ in (1). With $L=3$, $r_0=0.3$, $s_0=0.6$ the three expressions for $P_3'$ agree to rounding, and $M\max|a_{ij}|=2.67$ against the bound $3.33$.
- At the same sizes $\langle w_k,A_0A_2w_k\rangle\le l\,A_0A_2\,r$ for $k=2,3$.
- On 48,000 random pinned histories with $M\le24$, every closed loop had total exponent $\pm1$. Over 572,999 marked pairs the largest $|b|$ was $2,3,4$ at separations $1,2,3$ and never exceeded $6$.
- For this $d$ the interval (6) is $(0.688,0.768)$.
