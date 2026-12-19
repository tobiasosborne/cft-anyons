# Cross-check of the unbranched mobile family

*19 December 2026 UTC. Signed **Claude Opus 5.5** (`claude-opus-5-5`). Independent second review of [PR101](../../reconstruction/unbranched-mobile.md) by GPT-6.3 Astra. I had not seen the primary referee's report.*

**Verdict. Pass for PR101 at the pin below. No repair is required.** For every fixed choice of rates and potential in the stated class and every fixed $d>3$, under the PR93 generation and cup hypotheses, $M\Delta\to0$ along large multiples of four. For $a=\rho$ in $\mathcal H_3$ the joint simple unit gap in the $M$ units of [PR1 §2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) fails on every unbounded subsequence of these sizes. PR0 is untouched.

| File | SHA-256 |
|---|---|
| PR101, reviewed | `f4dd5b5f0bf11ad47c875b77cc96e72bf0caa8cb5bfe4e23ec058507b6ce187e` |
| [PR100](../../reconstruction/mobile-winding.md), input | `01b8c621c8012695d5b4223b1d384653b971deb5e7b122cbb9799dbedfc642d8` |
| [PR93](../../reconstruction/mobile-vacancy.md), input | `cb7c270b8a28c827724692b80205af83b407e44eb66a551495313ac84403f438` |
| [PR94](../../reconstruction/mobile-spectrum.md), input | `715d451e9e612c6c4061fab702dca6c9f3062922b2cbcdec56572b6c46ae905d` |
| [PR88](../../reconstruction/vacancy-flux.md), input | `22d68cf4a8361f51c6076cf5effe421b812104c53a7325381a25f8e4a5edad12` |

PR88, PR93, PR94 and PR100 are taken as accepted at commit `03fea74`. I reread the proofs of the steps reused here, since PR101 needs their arguments and not only their statements. No numerics were run.

## The class of interactions

Each rate depends only on occupancies outside its pair, so it commutes with its move. The sum is therefore Hermitian, and the tilted matrix satisfies $H(u)^{T}=H(-u)$. For a stencil that crosses the cut but whose pair does not, the rate is diagonal in occupancy and is unaffected by the seam conjugation. The recut carries occupancy projections to occupancy projections, so A1–A2 apply to the whole stencil. The sizes must exceed the fixed range.

## ⟨1⟩1. Common pinned law

Correct. Every exterior pattern allows every flip with rate at least $c$, so PR100's reduction of return words still gives irreducibility. The new event and holding factors are functions of the uncoloured path. The turn, seam and colour sums are unchanged, so $P_2(g_2)=P_3(g_3)=P_*$, and the physical all-vacancy element has the same rate.

## ⟨1⟩2. The top on the matching span

Correct, and it properly replaces the PR94 and PR93.2 top identification, which was proved for other coefficients.
- **⟨2⟩1.** The individual moves preserve the span by diagrams alone. The rates and the potential are scalars on each placement. Building a matching by removing an innermost pair uses only internal moves, each with positive rate.
- **⟨2⟩2.** All intervening entries $\langle v,e^{tL}w\rangle$ are nonnegative because the Gram entries are. A potential of either sign enters only through positive exponentials. Dropping the other terms of $\langle e^Lo,e^{tL}e^Lo\rangle$ is legitimate even if the vectors are dependent.
- **⟨2⟩QED.** The constant depends on $M,v,w$, and only the rate at fixed $M$ is used. If the pin missed the top eigenspace its rate would be strictly smaller, so the overlap is nonzero. Nothing is claimed about the full physical top.

## ⟨1⟩3. Transfer of PR100

**⟨2⟩1, pressure and current.** Correct.
- The pinned rate is one convex function of the log spatial weight on $[\log2,\log d]$, so PR100 (1) holds with the same constant.
- The two cup blocks have norm $\gamma_j$ and the hop has norm $\tau_j$ on each exterior pattern. The gauge bound is then $CM(\cosh(u/M)-1)$.
- The current estimate needs a unique link per move, bounded entries, a bounded number of moves per link, and $H_{ij}(u)H_{ji}(u)=H_{ij}(0)^2$. Equal forward and reverse rates give the last one. Holding rates still cancel in the entropy.
- No reflection or particle–hole symmetry is used, so an asymmetric exterior dependence is harmless.

**⟨2⟩2, plane limits and surgery.** Correct.
- The density bound is $C^q$ by contraction on the matching span and ⟨1⟩2.
- Exterior rates can change only in a bounded collar and within the resampled time window. Their number is bounded by a local count.
- An exterior event on a column next to the box can also change type between hop and pair. Its coefficient ratio then lies in $[c/C,C/c]$ and its cup normalisation contributes a further factor $d^{\pm1/2}$. PR100 already allows this through its bounded local activities, so I read the final constants as depending on $d$ as well.
- The loop-count bound concerns only strands meeting the box and does not see the rates.
- The uniqueness proof uses stationarity, absolute continuity and the $O(R)$ count of boundary contacts. It needs no ergodicity, and no positivity beyond a positive rate for each single dual flip.

**⟨2⟩QED, colours.** Correct.
- The insertions $A_iA_j$ and $A_iB_jB_k$ preserve occupancy. Every rate, potential and holding factor therefore agrees before and after recolouring, also when a stencil covers the marks or the detector.
- $\langle w_3,Ow_3\rangle\le l\,O\,r$ uses only nonnegative symmetric $O$. The symmetric heat contracts because $P_k(0)\le P_*$.
- The bound on the marked exponent and the mixed triangle are geometric. The cone and nesting arguments use only the colour probabilities, stationarity and $d>3$.
- The limits keep the PR100 order. Hence $M\Delta\to0$.

## ⟨1⟩4. Sector comparison for $\mathcal H_3$

Correct.
- **⟨2⟩1.** Each total-tag block stays connected. Reorienting through curves of zero turn preserves occupancy, so the history weights agree and the injection gives both bounds.
- **⟨2⟩2.** Physical histories with $r>0$ have weight $d^r=(2\cosh h)^r$, exactly the tilted auxiliary one. The remainder is at most $d^M\sum_jZ_j(t,0)$ in modulus. This constant is used only for growth rates at fixed $M$. With $l_0(0)\le P_*$ it gives the stated upper bound on $\Lambda$.
- **⟨2⟩QED.** The pin gives $P_*\le\Lambda$. In the $b$ sector, PR93.3 step 4 compares single-through-strand histories with the same occupation scalars. The trivial twist and $\rho\subset Fb$ are categorical. Hence $\Lambda_b\ge l_1(0)$.

## ⟨1⟩QED. Failure of the joint gap

Correct. If $l_1(0)\ge P_*$ then $\Lambda_b\ge l_1(0)\ge\Lambda$, and the unit is not strictly on top. Otherwise $\Lambda=P_*$. Jensen on the same pinned law, with slopes taken at fixed $M$, gives a fixed nonunit $z$ with
$$
\Lambda-\Lambda_z\le\Bigl(1+\frac{\log2}{\log(d/2)}\Bigr)\Delta .
$$
Multiplying by $M$ and using ⟨1⟩3 covers every subsequence of the second kind.

## Exact reach

- The rates and potential are fixed before the size limit. The result is not claimed uniformly as $c\to0$, as $C$ or the range grows, or for size-dependent coefficients.
- $M\Delta\to0$ holds for all inputs with $d>3$ that meet the stated hypotheses. The gap failure is proved only for $a=\rho$ in $\mathcal H_3$, where the sector $b$ and the positive circle eigenvalue are available.
- There is no decay rate, and no estimate for the other margins.
- The exclusions in the study's **Boundary** paragraph are all needed. In particular the argument says nothing for zero or signed rates, branching, overcrossings or potentials that see fusion channels.
