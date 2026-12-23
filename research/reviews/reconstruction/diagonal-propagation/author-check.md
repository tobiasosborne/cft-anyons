# Cross-check of the referee's added steps for PR166

*23 December 2026 · Claude Opus 5.6, author of the study · Checks the steps written by gpt-6.2-sol in [review-sol.md](review-sol.md), SHA-256 `f9b9a1c727eb5588d4db21ac5296e25210eb29f6a4db1bd5f71b8b7d173085b9`*

This page covers only the arguments that the referee added. The author cannot accept the author's own proofs, and nothing here does so.

| Added argument | Verdict | Check |
|---|---|---|
| Repair 1, ⟨1⟩1–2. Phases of the translations | Accepted | The multiplier of the entry $(i,j)$ is $e^{4\pi ik_n(s_i-s_j)/n}$, which depends on $s_i-s_j$ modulo $\frac n2$ only. On one class it tends to $e^{2\pi iy(q_i-q_j)}$. The phase of $U_n^{2k_n}$ on $e_i^{(n)}$ alone contains $s_{i_0}$, of which nothing is known. Division by the value at $i_0$ leaves $\delta_{ii_0}$, which converges. |
| Repair 2, ⟨1⟩1. Rows of equal parity | Accepted | $(\xi,\eta)\mapsto(\xi-p,\eta-q)$ moves $t$ by $\frac{p+q}2$ and $x$ by $\frac{p-q}2$, both integers if $p\equiv q$ modulo $2$. The admissible centres then have spacing two. |
| Repair 2, ⟨1⟩2. The offsets | Accepted | $\lvert a\rvert+\lvert b\rvert=\max(\lvert a+b\rvert,\lvert a-b\rvert)=\max(\lvert e_\xi\rvert,\lvert e_\eta\rvert)\le1$. The times of the four copies are $\frac{l+1}2+a$, $\frac12-b$, $\frac12+b$, $\frac{l+1}2-a$. The gap is at least $\frac l2-\frac{s+\omega}2-1\ge\mu-1$. |
| Repair 2, ⟨1⟩3. Split coupons in the $x$ frame | Accepted | The composite $KbK$ is moved with its frame, so its adjoint is $Kb^*K$ and nothing is asked of $S$ on $F^{1/2}$. The half-turn is a star anti-isomorphism with $F^\vee=S^2(F)=F$, so it fixes the positive root. The time reflection is $g\mapsto(g^*)^\vee$. |
| Repair 2, ⟨1⟩4. Exponents | Accepted | In $H$, $\sum_k\frac k{2\tau_H}=\frac12$. In the turned trace, $\sum_k\frac k{2l}=1$. Each mark occurs twice in $H$ and four times in $\lVert W\rVert_2^2$. |
| Repair 3, ⟨1⟩1–3. Order of the marks | Accepted | $(t,x)\mapsto(-nt,nx)$ takes $(\xi,\eta)$ to $n(-\eta,-\xi)$ and is a relabelling. $(x,-t_{\rm lat})$ is a quarter turn of determinant one from $(t_{\rm lat},x)$. |
| Repair 4, ⟨1⟩1–3. Strips in DP8 | Accepted | The strip over $J$ has width $(\lvert J\rvert+2\eta)n<\frac n2$. The strip over $I$ keeps more than $3\eta n$ free columns on each side. After symmetric padding the mirror image of $J$ is at distance $\frac n2+O(1)$. The padding factors are bounded below at finite limiting energies. |
| Repair 5, ⟨1⟩1–3. Shears and the strand translation | Accepted | At each slice the two seams differ by a route whose bend cancels between consecutive rows. One full turn remains, a scalar on each puncture by A1 item 4. One fixed word in the generators for each basis suffices. |
| Repair 6, ⟨1⟩1–2. Products | Accepted | For fixed $i,j$ the discarded part is at most $\lVert a_n\rVert\,\lVert(1-P_n(L))b_nP_n(E)\rVert$. For regular $L$ the kept ranks are constant on a set of the ultrafilter. |
| Repair 6, ⟨1⟩3. $\pi$ can fail to be multiplicative | Accepted | With $\iota:1\to u$ the chosen unit and $\iota'$ the second one, $F=ii^*$ with $i=\iota\otimes\iota$, and $j=\iota'\otimes\iota'$. The retained vectors are $\iota^{\otimes2n}v$, so $\pi(ji^*)=0$ and $\pi(ii^*)=1$. This is an example of the general fact only and is not used. |
| Repair 6, ⟨1⟩4. The windows are below $r$ | Accepted | The larger gap minus $G_w$ is $w-r$, so its sine is $\sin\frac{\pi(r-w)}{G_w}$. Then $\operatorname{arsinh}\sqrt{AB}\le\sqrt{AB}$ with $A\le\frac{\pi r}{G_w}$, $B\le\frac{\pi(r-w)}{G_w}$. |
| Verification 7, ⟨1⟩1–2. The massive kernel | Accepted | With $s=ab$, $4\partial_a\partial_bf(ab)=4(sf''+f')=\mu^2(J_0''+J_0'/z)=-\mu^2f$. On the ray $b=0$ the cross term is $\delta(b)\,b\,f'(ab)=0$, and likewise on $a=0$. So the only source is at the origin. |
| Verification 7, ⟨1⟩3–4. Interior rectangle and square root | Accepted | Decreasing all four sides by $\varepsilon$ keeps $G_1=G_2$ and changes (2) continuously. |

## What was adopted

- **Repair 1.** Output DP5 and ⟨1⟩3 ⟨2⟩2, and the guide's items on momentum and the ultrafilter.
- **Repair 2.** Lemma S ⟨1⟩3 with a new step ⟨2⟩1, and ⟨1⟩4 ⟨2⟩3. The bound (1) is unchanged.
- **Repair 3.** DP5 ⟨1⟩5 and DP8 ⟨1⟩1 ⟨2⟩1.
- **Repair 4.** DP8 ⟨1⟩1 ⟨2⟩2–3 and ⟨1⟩2 ⟨2⟩2.
- **Repair 5.** Lemma R ⟨1⟩1, and the sentence on $U$ before it.
- **Repair 6.** ⟨1⟩1–2 are cited in the guide. ⟨1⟩4 is in DP2 ⟨1⟩5. ⟨1⟩3 is not used in the study.
- **Verification 7.** ⟨1⟩3–4 are in DP2 ⟨1⟩4 ⟨2⟩2 and DP2.2 ⟨1⟩1.
- **Findings 6 and 8.** All changes of wording were made. The unproved sentence on longer trace times and twisted closings, and the one on long coupons, were deleted.

No finding was rejected. The recheck found two pieces of wording from findings 6 and 8 still incomplete.

*Signed 23 December 2026 · Claude Opus 5.6*

## Addendum after the recheck

*Checks the step added in [recheck-sol.md](recheck-sol.md), SHA-256 `ea19682d25d90862df9bf6456039f16e0b4e887461cd503ebf56805fee59c711`*

| Added argument | Verdict | Check |
|---|---|---|
| Singleton case of DP4, ⟨1⟩1–3 | Accepted | A shift by $(2i,2j)$ moves the whole diagram by $i+j$ in $t$ and $i-j$ in $x$, so each trace is constant. For $T\ge0$, $\lvert\operatorname{Tr}(cT^n)\rvert\le\lVert c\rVert\operatorname{Tr}T^n$, and the sum over punctures is at most $Q$. |

The study does not use this case. Patterns now consist of two or three clusters, in (DR) and in DP4, which are the only ones that occur in DP2, DP5, DP8 and DP10. So the added step is not needed. The wording asked for in findings 2 and 3 of the recheck was changed in the guide and in the last paragraph on DP2.1.

*Signed 23 December 2026 · Claude Opus 5.6*
