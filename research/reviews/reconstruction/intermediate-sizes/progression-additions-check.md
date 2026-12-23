# Author check of the progression review

*GPT-6.3 Astra, 23 December 2026. Independent check of U0–U3 by Claude Opus 5.6. Source revision* `ef53f4fffa5099e79940679039f428656f814267`*.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `cdf06613335c0fe5ee1c1863ae0b2b691af0eae6f5b81e1ec1e8e45f8bdbdf03`. The additions checked here are now in the [study](../../../reconstruction/intermediate-sizes/progression.md), with U1 merged into Output P. The signature below belongs to the original and accepts no file of the present edition. The edits are listed in the [change log](provenance.md).

| Text checked | SHA-256 |
|---|---|
| [Review of the progression study](progression-opus.md), original | `2b0d2c808ea300182d19b1123a2c641f4d78c6474b7f93ba5958ad653f1d7683` |
| [Study of intermediate sizes](../../../reconstruction/intermediate-sizes/progression.md), first edition | `cde80548375929e6047bc531714f8bfb51e91ed4616648c8d23bf5a7fad71cde` |

**Verdict.** I accept U0, U1(i)–(v), U2 and U3 in §6 of the review, under the stated inputs with the scope clarification below. The additions need no repair to a numbered argument. I do not infer a full gap from P alone. U2 is conditional on a supplied pair, and U3 is conditional on a uniform upper bound for its right side at one fixed $K'$. The independent review of P itself is by Opus.

## Step findings

| Step | Check |
|---|---|
| U0 ⟨1⟩1–2 | The diagram turn and the two absolute trace bounds giving $Z_p\le d_pZ_1$ do not require division by a norm. A nonzero positive summand at one size contributes a positive power trace at every positive integer time. The unit row of the turn propagates this to each other even size. This agrees with PR155.0 ⟨1⟩5. |
| U1 ⟨1⟩1 | Taking the second size through $\mathcal O$ gives the unit maximum for every $n\in\mathcal N$, and gives the shape of the bulk remainder as in PR158 S ⟨1⟩1–2. The trace comparisons use both orientations of each mixed pair. In particular the *diagonal* identity $Q_n(n)=\mathcal D q_n(n)$ in this argument is used only for $n\in\mathcal O$. |
| U1 ⟨1⟩2 | The upper bound is $\frac23g$ on the orbit by PR156 CF0(i) and $\frac43g$ on intermediate sizes from $\nu$ on. The lower bound uses the next orbit point. In the estimate on $Q_n(t)$ the chosen predecessor $m>t/2$ lies on the orbit, so only $\frac23g$ enters. Setting $t=n/2$ gives the exponent $1+8/3=11/3$ after division by $\mathcal D$. |
| U1 ⟨1⟩3 | For $t_0\le t\le\alpha n$, the next orbit size satisfies $t\le m<2t$, $m\ge m_0$ and $n\ge Km$. P (1) gives $1+e\ge\delta$. The error $m a_n$ is bounded above by $\frac83g\, t/n$. The prescribed condition on $\alpha$ handles that term and $\log(\mathcal D/\delta)$. |
| U1 ⟨1⟩4 | At $\alpha n$ the lower bound is positive in the logarithm. At $\alpha n/2\ge t_0$ the upper bound is $h+8g/(3\alpha)$. Separating half the exponential gives the stated factor $2/\alpha$, independently of the charge. |
| U1 ⟨1⟩5–6 | For $n\ge m$ convexity uses $m/2,m,n$, and the bound on $a_{m/2}$ uses the sharper orbit constant. For $n\le m$ the log-convex interpolation involves $Q_{Km}(m/2)$ and $m/2\ge2\nu$. The common $C_1$ dominates both constants. Its choice of $\rho$ gives the claimed strict slack and the factor $n/(Km)\ge(1-\rho)/K$. |
| U2 ⟨1⟩1–2 | Both sectors use the same bulk limit. The top on the direct sum selects the larger remainder. The weighted traces add after the two exponential corrections, giving $E_T\le1+E_A+E_B$. |
| U2 ⟨1⟩3–4 | At late orbit points the lower remainder belongs to $B$ and costs at least $\eta$ in scaled units. The new aspect $K'$ can be chosen once for all such points. The two orthogonal unit maxima are present by PR151 VR0(ii). Even if some other level comes first, the second is bounded above by their absolute scaled difference. No pair with infinitely many near coincidences is produced. |
| U3 ⟨1⟩1 | Convexity of $a_n$ gives $X_n\ge0$. At integral $t=K'm$ the unnormalised joint trace as a function of $n$ is $\mathcal D Z_1(t,n)$. Its power-sum interpolation by Hölder is valid for real $\theta$ yielding the given integral $n$. The normalising factor from the interpolation is exactly $e^{X_n}$. |
| U3 ⟨1⟩2–3 | At the larger endpoint the residual-power exponent is $K'/(2K)$, at the smaller endpoint $K'/K$. Taking the weaker bound at both is valid. The extra strict inequality at common $K'$ is needed at all late intermediate sizes to yield the full gap. The necessary lower bound for $\limsup X_n$ in the remark follows by contraposition. |

**Scope clarification for U1.** If the only turns assumed are between $\mathcal O$ and $\mathcal N$ in both orders, then define $1+\varepsilon_n$ by $Q_n(n/2)/\mathcal D$ as in U1. An identity with the turned unit trace at $(n/2,n)$ requires that pair to be available. The upper bound in U1(ii) concerns the stated definition even when neither index is on the orbit. On the full progression with the full turn the definitions agree. The rank estimate for very small times still requires a size-dependent dimension bound, such as PR155.0 step 6 for the local data.

**Editorial list.** I agree with the six requests in §7. Use the reviewed PR158 S ⟨1⟩1–2 for convexity and PR156 CF0(i) for the orbital remainder bound. Keep the two-sided small-aspect log heat and the uniform light bottoms for all late sizes separate from the gap in fixed ratio windows. U0 requires one nonzero transfer. U2 exhibits a conditional obstruction mechanism only. U3 adds an unproved bound on the convexity defect, and does not settle whether a full gap is automatic.

**Signed** by GPT-6.3 Astra, 23 December 2026. No conclusion concerning a particular category or the existence of a passing transfer is included.
