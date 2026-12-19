# Independent referee report on PR49

19 December 2026. Signed Claude Opus 5.5 (`claude-opus-5-5`). Reviewed [PR49 §§1–2](../../reconstruction/variational-selection.md), by Sol according to the review brief (the draft names no author), at SHA-256 `e1fc29f30a8326be595ef3829727a884df44ef731f20efc35507cd2184a3c113`, against repository base `b1870497c1098b05669262fca4c9a9c964a63a2a`. Analytic review only, with no numerical check.

**Verdict.** Pass as written. Output A holds for the explicit family (1) under the recorded inputs of PR14 and PR15. Output B holds for one fixed PR10 interaction. No proof step was added or repaired. Three wording repairs are listed at the end. None affects a proof.

**Inputs used.** The named results were read at the base. Their SHA-256 prefixes are [PR1](../../reconstruction/principle.md) `bc563a85`, [PR3](../../reconstruction/overlap.md) `dda29667`, [PR10](../../reconstruction/pressure.md) `9da4ce95`, [PR11](../../reconstruction/windows.md) `5c96d3f2`, [PR14](../../reconstruction/families.md) `85d6f01f` and [PR15](../../reconstruction/coexistence.md) `eaf88a70`. Also used are [A48.2](../../charged-heat.md#2-two-temperatures-on-the-torus), [R53.1](../../cup-casimir.md) and [R63.1](../../uniform-conformal.md). They were taken as established and not refereed again. §2 uses PR10 only.

## §1, Output A

- **⟨1⟩1.** In the first layer $S(A')=P_{\tau\tau}+JR_\tau R_\tau^*+(1+dJ)R_1R_1^*$ has eigenvalue $1+dJ$ on both $R_\tau$ and $R_1$. Subtracting the multiple of $S(1)$ in PR15 (1) therefore leaves a positive operator that kills $R_\tau+R_1$. In the product, $S(A(\lambda))=S(A^X)\otimes dP_\tau+(1+\lambda)(R_XR_X^*)\otimes(1-P_\tau)$. Both terms are positive and kill $R_X\otimes R_\tau$. The new term turns to $-\lambda R_1R_1^*\otimes dP_\tau$, which is Hermitian. (R) asks no more of $B$, so the sign of $\lambda P_{11}$ is harmless. $A$ is the internal and $B$ the boundary bond, as in PR10. The site contains all four simples.
- **⟨1⟩2 / ⟨2⟩1.** $P_{11}$ is a scalar on each strand pattern, so every pattern block stays reducing. There are $n$ boundary pairs and $D_n=n(\Lambda_n-L_n)$. The all-unit energy is therefore $\kappa_n+\lambda n^2$ exactly. The constant $f$ in $B^X$ cancels the bulk term, leaving $\kappa_n=n(\Lambda_n^\tau-fn)\to\kappa>0$. For $\lambda\ge0$ the added term only lowers $L_n$, so the top stays in the all-$\tau$ block.
- **⟨1⟩2 / ⟨2⟩2.** PR15 (2) gives the mixed energies at least $n((2-d)J-C)+\kappa_n$. The trace estimate is not circular. PR15 first passes both ratios at its own aspects and fixed $J$. T-C (5) then bounds its heat at every positive time. That bound gives $C_s$ at the new aspects chosen here, without increasing $J$.
- **⟨1⟩3 / ⟨2⟩1.** The common scalar cancels in the first ratio. Since $e^{-2bE}\ge0$ and the ground contributes one, the ratio is at least the inverse square of the weighted trace. The second layer runs at aspect $(1+\lambda)b_+\ge b_+$, so its trace only decreases.
- **⟨1⟩3 / ⟨2⟩2.** In the unit puncture the all-unit space is one vector. The displayed factor bounds the enlargement of $F_1(n,T)$, and it enters squared in the denominator. At $2n$ only the pure block is kept. The $\mathcal D$ used for each layer is $\mathcal D_{\rm Fib}$, with product $\mathcal D$. The order is $n\to\infty$ at fixed $b_-$, which removes the mixed term, and then $b_-\downarrow0$. The estimate is uniform in $\lambda$.
- **⟨1⟩3 / ⟨2⟩3.** The logarithm displayed is exact, with $F_1(2n,un)$ read at scaled time $u/2$. The derivative of the first term is $n(\Lambda_{2n}-2\Lambda_n)=O(1)$ by T-B (3). The aspect $b_-$ is fixed before $\lambda_*$, and $b_-(1+\lambda)$ stays in $[b_-,2b_-]$.
- **⟨1⟩3 / ⟨2⟩QED.** The pure gap, $\kappa_n$ and $\eta n$ bound the first-layer gap below. Every joint puncture is a pair, and the two pure Fibonacci bottoms bound its energy. The norm of $A(\lambda)$ is bounded on the interval, so T-B gives one constant in (II).
- **⟨1⟩4 / ⟨2⟩1–2.** The heat is diagonal in the strand patterns, so off-diagonal parts of an effect do not contribute. The compression to the all-$\tau$ strands is an effect in the pure algebra of the same segment. The complement has probability at most its unnormalised weight, since the partition sum is at least one. The trace-norm derivative is at most $2\operatorname{Tr}(De^{-bD})$ for $s\ge b$, uniformly in size. The finite net then precedes the limit $\rho\downarrow0$.
- **⟨1⟩4 / ⟨2⟩3–QED.** At $\lambda=0$ the test $P_{11}\otimes1$ on an internal pair has vacuum probability zero. Its unit thermal probability is at least $e^{-b\kappa_n}/Z^X_{1,n}(b)$. The joint trace bound gives the same conclusion for (I), through PR3 M2. This holds at every $b>0$. In (3), $\lambda_n l^2\ge c^2n$ on the whole window of lengths.
- **⟨1⟩5 / ⟨2⟩1–2.** On the all-$\tau$ vacuum the added term vanishes at every density, so the hidden component has no effect on (P). The generator and mode of the second layer both scale by $1+\lambda$. The two second-harmonic masses are positive and their limiting energies are $2v_0$ and $2(1+\lambda)v_0$ in the units of $D_n$. No common $v$ can annul both defects, for any positive $a,t$.
- **⟨1⟩5 / ⟨2⟩3–QED.** For $m=\pm1$ the profile $G_{r,t,v}$ has coefficient $re^{tv}$, which is the one to use. The derivative in $\lambda$ of the heat multiplier is at most $C_m(1+x)e^{-ax}$. With (II) the change in norm is at most $C'_m\lambda$, independently of size. The Poisson tail is uniform in $\lambda$. One can therefore fix the harmonic cutoff, send the size to infinity and $\lambda$ to zero, and remove the cutoff last. The same argument covers $\lambda_l\to0$.
- **⟨1⟩QED.** Each value in (2) is strictly positive, at $\lambda=0$ from the window test and at $\lambda>0$ from PR1 §3. The infimum is zero through fixed positive $\lambda\downarrow0$. The size limit is taken at each fixed $\lambda$ in (2), and $\lambda_n$ moves with the size in (3). The draft does not exchange the two.

## §2, Output B

- **⟨1⟩1.** At fixed mesh and fixed microscopic $T$ the matrices $R_{w,M}(T)$ do not depend on $n$. Even $n$ lets their eigenvalues be replaced by absolute values. The formulas $W/\mathcal D=G_1$ and $\mathcal D F_1=\sum_w d_wG_w$ give the positive weights. Monotonicity of the $n$th root is claimed only for $G_1$, whose eigenvalues have unit weights. This is the correct restriction. Taking the mesh limit at three or two fixed lengths suffices.
- **⟨1⟩2.** The limit $T\to\infty$ is taken at each fixed length. Convexity, $w_n\ge0$ and $w_n\to0$ give monotonicity. The secant from $k$ near $n/2$ gives the $O(n^{-2})$ difference. The cylinder tests are not used here.
- **⟨1⟩3.** The largest mesh point below $T/b_+$ satisfies $m\le n$, $T/m\in[b_+,Mb_+]$ and $n/m\le Mb_+/s$. The factor $e^{Tw_m}$ is bounded and $e^{-Tw_n}\le1$. A base below one only improves the power bound. Bounded $T$ is covered by the dimension bound, since then $n=T/s$. This uses the first mesh test and $M<\infty$. It does not use the second test or T-C, so there is no circularity.
- **⟨1⟩4–5.** Both centred logarithms lie between zero and a constant on compact aspects. Their time derivative is $w_n-n^{-1}\langle E\rangle=O(1/n)$. For the length change, convexity bounds each slope on $[m,2m]$ by the secants on about $[m/2,m]$ and on $[2m,4m]$. All these lengths keep $T/l$ in one compact interval.
- **⟨1⟩QED.** The bulk terms cancel exactly in $U(n,2un)-2U(n,un)$ and in $V(2n,un)-2V(n,un)-\log\mathcal D$. The first spatial entry compares $2m$ with $2n\le4m$ at aspect near $u/2$, which step 5 covers. This proves (4).

**Bounded and vanishing mesh.** With only $\sup_jm_{j+1}/m_j<\infty$, the proved conclusions are the heat bound on all large even rings and (4). Strict inequalities and a gap at skipped lengths do not follow from that hypothesis alone. The transfer of lower and upper limits uses $m_{j+1}/m_j\to1$. The draft keeps the two cases apart.

## Scope

**Passed.**

- The compact interval exists, with $J$, $b_\pm$, the gap and the heat constants common to the whole interval.
- Both strict cylinder inequalities, (R) and PR1 (II) hold throughout it, and the costs in (2) and (3) vanish in the stated orders.
- No member of this family passes PR1. The failure is (I) at zero and (III) at each positive parameter.
- For one fixed interaction, the two cylinder inequalities may be checked on an even mesh with $m_{j+1}/m_j\to1$.

**Not established, and not claimed by the draft.**

- This does not obstruct PR0 for $\mathrm{Fib}\boxtimes\mathrm{Fib}$. Two pure layers at equal rates pass by PR14 F-A under the same inputs. The obstruction is to reading a small asymptotic cost, or small defects along moving parameters, as a passing interaction in the compact family.
- The family is a control. The endpoint $\lambda=0$ uses PR15's bond with the bulk constant $f$ as a coefficient, and $v_0$ is the known Fibonacci speed. It is not itself a selection rule free of analytic input.
- §2 says nothing about (S), the half-turn test or (P) at skipped lengths. Its proof does not cover interactions that vary with $j$, because $R_{w,M}(T)$ must be fixed.

**Failed.** Nothing.

## Suggested wording repairs

1. In the last paragraph of §2, $2j^2$ is not a square. Replace “even squares $m_j=2j^2$” by “the even sequence $m_j=2j^2$”.
2. In the inputs of §2 add $\mathcal D>1$ for the final application of T-C, whose own inputs require it. It is also useful to say that $\mathscr Q(m_j,\cdot)$ requires the trace at $2m_j$, so the spatial test samples those doubled lengths too.
3. In §1 ⟨1⟩4 / ⟨2⟩2, set “(b/2)” as $b/2$ in mathematics.

All ten local links in the draft, including heading anchors, resolve at the reviewed checkout.

*Signed Claude Opus 5.5, 19 December 2026.*
