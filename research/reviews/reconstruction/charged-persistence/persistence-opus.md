# Referee report on 06A, the proposed proof of AC-T

*25 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), referee · author GPT-6.3 Astra*

**Text reviewed.** [`06a.md`](../../../reconstruction/charged-persistence/persistence.md), SHA-256 `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36`, computed before the review and again before signing. Repository at `9a40c10742696d894b4286c9c213841f64e683ba`.

## 1. Verdict

**Accepted as stated**, conditional only on the imported results at the hashes in §3. Every numbered step was checked, and no gap was found. No repair is needed, and I add no argument.

**Statement accepted (AC-T).** Fix an arbitrary nontrivial unitary fusion category $\mathcal C$, a symmetrically self-dual $u$ with $1\subset uu$ generating, an even $n_0\ge4$, $\Delta>0$ and $1\le Q_*<\infty$. For every $\eta_1>0$ there are $0<\eta_0\le\eta_1$ and $n_1\ge n_0$, depending only on these data, such that for every $F\in\operatorname{End}(uu)$ satisfying (H) and all even $N\ge n\ge n_1$
$$
 e_n(F)\le\eta_0\quad\Longrightarrow\quad e_N(F)\le\eta_1 .
$$

**Assumptions (H).** $F\ge0$ and $S(F)=F$, with the PR151 VR0(iv) transfers. At **every** even $n\ge n_0$ the transfer is nonzero, $Q_n(n/2)\le Q_*$, the unit top is simple, and every other unit level is at least $\Delta$. The same $F$ is used at both sizes. Since $Q_n\ge1$, the condition $Q_*\ge1$ is no restriction. This is the class in the [PR181 guide](../../../reconstruction/charged-persistence/README.md).

| Output | Verdict |
|---|---|
| A, scalar bounds | Accepted |
| B, fixed endpoint, padding and recuts | Accepted |
| C, D, change of circumference | Accepted |
| E, F, half estimate and product version | Accepted, entangled vectors included |
| G, G′, strip indices and trace inequality | Accepted. The index correction in the author's check is right |
| H, small scalar mark | Accepted |
| I, stationarity on all multiples | Accepted |
| J, both probabilities stay positive | Accepted |
| §10, AC-T and the consequence for one rule | Accepted |

**What it does not give.** (H) is a hypothesis and is verified for no rule. There is no passing rule, no rate or modulus, and no exclusion of a permanent charged vacuum. It is no step towards existence of a fixed point.

## 2. The points named in the assignment

**Padding and recuts (§3). They hold.** With $\overline{ZD}=\bar D\bar Z$ the nested evaluation gives $\Phi^p_{ZD}(k)=(1\otimes\bar R_Z^*)(\Phi^p_D(k)\otimes1_{\bar Z})$. Padding therefore multiplies $P$ on the side of $\bar Z$, away from $a_p$. No crossing appears, and $B_j$ itself does not change. At a departure size $2h'$ the segment $D$ fits the last half because $d\le\min(s,t)/2$. The recut to the chart $DW$ is a shift by whole cells. It commutes with the sandwich and only changes the phase of the unit vector.

**Mixed folded traces (§4). They are exactly equal.** The involution $J:X\mapsto X^*$ on $\operatorname{End}(V_h)$ is antiunitary, commutes with $T_{1,s}^l$, and exchanges $\mathcal E_{K,L}$ with $\mathcal E_{L,K}$. So the two traces are complex conjugate. The first is $\operatorname{Tr}(T^l B^*T_p^kB)\ge0$, hence both are real and equal. The vacuum entries agree because $J$ preserves the simple unit line.

**Exterior intertwiner (§3, §7). It is contracting.** $\lVert XP\rVert_2\le\lVert X\rVert_2$ in the spherical norm, without a dimension factor. A54.2 ⟨1⟩1–2 use only finite categorical inputs, not the heat hypotheses of A54.1. They give $\lVert t\rVert\le\sqrt{d_p}$ at the size where the coupon is used. AT4 then gives $\lVert x\rVert\le\sqrt{d_p}\,\lVert t\rVert^2\le d_p^{3/2}$, as claimed.

**Entangled product inputs (§5). They are covered.** $K_{w_p,j}=K_{p,j}\otimes\overline{K_{p,j}}$ is the full Hom space in $\mathcal C\boxtimes\overline{\mathcal C}$. The polar decomposition is taken there, for the whole vector. PR165 G2 is stated for any unitary fusion category and any central object. It needs only the joint maximum $\lambda_j^2$, which VR0(ii) supplies in the product. A sum over $p$ is handled by orthogonality and Cauchy–Schwarz. PR167.3 and PR168.2, which the old assembly wanted, are not needed.

**Strip indices (§6). Correct.** I expanded $S(X)=(R^*\otimes1)(1\otimes X\otimes1)(1\otimes R)$ in a real cup basis. Input $(c,a)$ and the appended pair $(b,b)$ give output $(d,b)$ with coefficient $X^{cd}_{ab}$. So $S(X)^{db}_{ca}=X^{cd}_{ab}$ and $S(X^\sharp)=S(X)^*$. This confirms the correction in the [author's check](../../../reviews/reconstruction/charged-persistence/author-check.md), which was open point 1 of the provenance.

**Hypotheses of AT8–9. Met.** $V$ and the cup depend on $\mathcal C,u$ only. $\log\lVert S_j\rVert=2\Lambda_j\ge2f_ij$. The area-normalised square trace is $e^{2ja_j}\operatorname{Tr}\hat S_j^j\le e^{2M}Q_*^2$ at every even $j\ge n_0$. The vector $\omega_j$ is shift invariant because the phase of the unit line cancels in $v_j$. The mark is Hermitian, contractive, on $o(m_i)$ cells and satisfies AT9 (6). AT9 is used at size $m_i$ only.

**Hypotheses of AT5–7. Met.** $b_i=m_i/4$ is even, and $j=Lb_i$ with $4\mid L$ is exactly $j\in m_i\mathbb N$. The height is $2j$. The two bounds of AT5 (1) hold with one rate at each index. $\operatorname{Tr}\hat S_j^{2j}\le Q_*^2$ holds at the large size, as AT7 needs. AT7 allows any unit top vector, so a possible degeneracy of $\hat S_j$ does no harm.

**The same word at the first failing multiple (§9). The step holds.** By AT3 the tuple $b(P_i)$ and its image $Eb$ do not depend on $j$. The equality in (14) is therefore the identity $\langle v_j,D_iv_j\rangle=p_j$ for one word at every multiple. At the first failing multiplier $a_i\ge2$, inequality (12) forces $p\to0$ at a rate free of $a_i$. The ratio $a_i/(a_i-1)$ is at most $2$, and $b_i\le(a_i-1)m_i/2$. So D applies to this one word, through intermediate even sizes where (H) holds, and gives $p_{(a_i-1)m_i}\to0$. That contradicts minimality. The argument uses one descent per index and never iterates it. It does not use that the compression is multiplicative.

## 3. Imports and provenance

I recomputed the hashes below. Each equals the one in the accepting report.

| Import | SHA-256 | Accepted by |
|---|---|---|
| [AT1–4](../../../reconstruction/charged-persistence/lift.md) with R1 on $F^\vee=F$ | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | Opus 5.6, two reports. R1 accepted by Astra |
| [AT5–7](../../../reconstruction/charged-persistence/contour.md) | `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc` | Opus 5.6, two reports |
| [AT8–9](../../../reconstruction/charged-persistence/points.md) | `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c` | Opus 5.6, one report |
| [PR165 G1, G1.1, G2](../../../reconstruction/charged-windows/gap.md) | `69e4e06a7dae2055471d2abb2ae9b6495a1ca957886419dab87799d024b432e3` | GPT-6.2 Sol |
| [PR151 VR0](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` | GPT-6.2 Sol |
| [A54.2](../../../arc-fields.md) | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` | GPT-6.2 Sol |

- A1, A2 and PR155 §1 are used for conventions and finite identities. They are reviewed in the register. I did not compare their hashes with a report.
- The scopes are respected. In particular G1–G2 are exact finite statements and do not need the heat window (H1)–(H2) of PR165 G3. The text says this and derives its own half estimate.
- The assembly AT10–AT12 is not used as a theorem, and no unreviewed supplement is an input. AT8 rests on the **proof** of PR166 DP4 in the scalar case, not on its register statement. This was accepted in the report on AT8–9 and is inherited here.

## 4. Findings by step

### §2, output A

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. The first row of the turn is an identity of diagrams and does not presuppose $T_j\ne0$. |
| ⟨1⟩2 | Correct. $Z_1(l,s)$ is log-convex in $s$, and $l^{-1}\log J(s,l)\to\Lambda_s$. |
| ⟨1⟩3 | Correct. $\lambda_s^{2s}\le\lambda_{2s}^sQ_{2s}(s)$, and the doubling sum gives $a_s\le2\log Q_*/(3s)$. |
| ⟨1⟩4 | Correct. $j-l\ge\frac38t-2\ge\frac14t$ for $t\ge16$. The linear parts cancel since $s+2r=2t$. The proof gives $4M\epsilon/t$, so (2) has a spare factor two. |

### §3, output B

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. The inverse is the bend $\gamma$ of A1 §3. |
| ⟨1⟩2 | Correct. The neutral case is (T) at $\bar R_D$. |
| ⟨1⟩3, ⟨1⟩4 | Correct. $L_W$ exchanges $S\otimes T$ with $T\otimes S$, so the exterior becomes the terminal word that A54.2 requires. |

### §4, outputs C and D

| Step | Finding |
|---|---|
| C ⟨1⟩1 | Correct. The basis $a_\alpha b_\beta^*/\sqrt{d_z}$ is orthonormal and the weight $d_z^{-1}$ is right. Composition nests the side objects as $cc'$. |
| C ⟨1⟩2 | Correct. The legs $K_r,K_h$ at one power share the same $c$, which (4) needs. $\mathcal E_{L,L}$ is a compression of $T^k_{\bar p\otimes p,s}$. At $k=0$ it is $X\mapsto PP^*XPP^*$. |
| C ⟨1⟩3 | Correct. The two diagonal products sit at sizes $2r$ and $2h$. |
| C ⟨1⟩4 | Correct. The vacuum terms add to at most $1-2(1-\delta_s)+1$. The $\mathcal E_{L,L}$ entry is real by $J$. Each of the four tails is at most $R_s(l)$. |
| C ⟨1⟩5 | Correct. $l\ge\max(s,t,2r)/2$ is what the three tails need. |
| D ⟨1⟩1 | Correct. The coefficient of $K$ is at most $\frac\Delta8-\frac{4\Delta}9<0$. The index limit is taken before $K\to\infty$. |
| D ⟨1⟩2 | Correct. The number of steps depends on $A_0,\epsilon$ only, and $k$ is the same throughout. Both directions are covered. |
| D ⟨1⟩3 | Correct. With $k=0$ and $P=((1-Y_D)^{1/2})^\vee$, $\delta_j$ is the expectation of $Y_D$ exactly. |

### §5, outputs E and F

| Step | Finding |
|---|---|
| E ⟨1⟩1, ⟨1⟩2 | Correct. $1-\zeta^2\le2\rho/g$, so $\lVert A-H\rVert_2^2\le4\rho/g$. Existence of a positive $H$ is derived before it is used. |
| E ⟨1⟩3, ⟨1⟩4 | Correct. The first-half word acts on the target, so $\operatorname{tr}(D_0XX^*)$ appears. The average over labels is Cauchy–Schwarz with weights $\lVert X_p\rVert^2$. |
| F ⟨1⟩1 | Correct. The conjugated crossing is a unitary half-braiding on the conjugate copy, and it matches the second factor in AT1 item 2. |
| F ⟨1⟩2 | Correct. Unit levels add, so the gap stays $\Delta$. The unit heat is at most $Q_*^2$, and $M'=2M$ since $a_s$ doubles. |
| F ⟨1⟩3, ⟨1⟩4 | Correct. The word need not split into product words. |

### §6, outputs G and G′

| Step | Finding |
|---|---|
| G ⟨1⟩1, ⟨1⟩2 | Correct. See §2. $S$ is injective, so $G^\sharp=G$, and the root is fixed by uniqueness. |
| G ⟨1⟩3 | Correct. The across gate from (upper, lower) left to (upper, lower) right is $G$ itself. $\Theta$ keeps the time order and exchanges the two lists of real matrix units. |
| G ⟨1⟩4 | Correct. $b$ even puts the row cuts at integral powers. On Hermitian marks $\sharp$ equals the reversed cup transpose, which is the mirror $\theta$ of AT8–9. |
| G′ ⟨1⟩1–3 | Correct, including zero singular values. Interleaved contractions cost nothing on exterior powers. |

### §7, output H

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $\rho=1-e^{-e_i}$ at power $n_i$. |
| ⟨1⟩2 | Correct. $1-x^t\le\lceil t/k\rceil(1-x^k)$ on $[0,1]$, and the missing mass is counted in both deficits. |
| ⟨1⟩3 | Correct. $8\mid t_i(a)$ makes $b_i$ even. Each $a$ is held fixed until its deficit is below $1/a$, so C is never iterated without bound. |
| ⟨1⟩4 | Correct. $\omega\perp x\omega$ since $p\ne1$. The factor $d_p^{-1/2}$ is that of AT4 (8). |
| ⟨1⟩5 | Correct. The limit $1/(2d_p^2)$ leaves room for $\beta=1/(4d_p^2)$. |

### §8, output I

| Step | Finding |
|---|---|
| ⟨1⟩1–3 | Correct. The mixed amplitudes in AT9 are those of AT5 (2), in the same normalisation. $\tau_i$ depends on $W,W_*,\epsilon_i$ only and not on $L$. |
| ⟨1⟩4 | Correct. The exponent is $\frac{NM}{m^2lh}=\frac18$ at $L=4$. This step is a consistency check. Neither (11) nor §9 needs it. |

### §9, output J

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. Positivity and $\lVert Eb\rVert\le1$ hold on the full product, as F requires. |
| ⟨1⟩2 | Correct. The part of $P\omega$ outside the range of $I_j$ is fixed by $1-\hat S_j^j$, so it is at most $\tau_i$. This is the correct replacement for treating the compression of $P$ as a projection. The same bounds hold for $1-P$. |
| ⟨1⟩3 | Correct. The deficit of $y/\sqrt q$ is at most $\tau_i/\sqrt q$, and the error after multiplying by $q$ is $4q^{3/4}\sqrt{\tau_i/g}$. |
| ⟨1⟩4 | Correct. See §2. The base case uses the positive limits of both probabilities. |

### §10

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $p(1-p)\ge c^2/4$ from (13). Off the line of $\omega_j$ the scalar levels are at least $\min(\Delta,2\eta)$ by AT2. |
| ⟨1⟩2 | Correct. The last multiple satisfies $N_i/j_i\le2$. The label may change there, and H allows that. |
| ⟨1⟩3 | Correct. The negation gives sequences in the class with $e_{n_i}\le1/i$ and $n_i\ge2i$. |
| Consequence | Correct. The joint gap is at least $\min(\Delta,\eta_0)$ at every even $n\ge n_1$. |

## 5. Wording, not conditions of acceptance

1. Credit two arguments. §8 ⟨1⟩4 is R3, and G′ is H with contractions inserted, both from the [second contour report](../../../reviews/reconstruction/charged-persistence/contour-review-2.md). That report did more than ask for the inequality. It supplied it.
2. $P$ denotes an exterior contraction in §§3–5 and a projection in §§8–9. Rename one.
3. Write *Output P, part 4* for *PR160 P.4*.
4. State that §8 ⟨1⟩4 is not used later.

## 6. Added argument and what remains unreviewed

**Added by me: none.** The parenthetical calculations above only confirm steps already in the text.

**Not re-reviewed here.**

- The proofs behind the imports in §3, including PR166 DP1 and DP4. I read AT1–9, G1–G2, VR0, and A54.2 and checked that their statements apply. I did not referee them again.
- The referees' supplements in the PR181 reports, except where 06a proves the content itself.
- The remarks on PR159, PR160 and PR177 under *Scope and diagnostics*. I read the cited outputs for PR160 P and J and PR177 PW3 only in part. No step depends on them.

**Independence.** AT1–9 were written by Astra and accepted by Claude Opus 5.6, my own model. PR151, PR165 and PR166 were written by Claude Opus 5.6 and accepted by GPT-6.2 Sol. So the complete chain has a different-model check at each link, but the present report is not a second opinion on AT1–9. AT8–9 has only one report. Since AC-T rests on it, a second report by another model would be the most useful further check.

**Method.** Checked by hand. One short script confirmed (8) on a random matrix and found no violation of G′ in 2000 random trials. It is a diagnostic only. No category was tested, and no other draft in this folder was read. No sub-agent was used, and no other file in the repository was edited.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), 25 December 2026. **AC-T and outputs A–J with G′ accepted**, in the scope and on the imports above, at SHA-256 `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36`.
