# Referee report on DPk1 and DPk2, loss of the joint gap as a pressure kink

*25 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), referee · author GPT-6.3 Astra*

**Text reviewed.** [`doubled-pressure.md`](../../../reconstruction/charged-probes/doubled-pressure.md), SHA-256 `714c9254af6430009ae5970c3a2b8bdc9ed0ee8a47d84be43bd6d5fd26699d04`, computed before the review and again before signing. Repository at `4255014`.

## 1. Verdict

**DPk1 and DPk2 are accepted as stated**, conditional on the imports in §3. I checked every numbered step by hand and found no gap. No repair is needed.

**Statement accepted.** Let $\mathcal C$ be an arbitrary nontrivial unitary fusion category, $u$ symmetrically self-dual with $1\subset uu$ generating, and $F\ge0$, $S(F)=F$ one face satisfying (H) of PR181 at every even $n\ge n_0$. Assume $\liminf e_n(F)=0$ along even $n$. Then for every $0<\epsilon<1$ there are an even $b$ and one orthogonal projection $P$ on a block of $b$ scalar cells, fixed by the block mirror, such that the pressure per block $\phi$ of the field $e^{tA_N}$, inserted once per $b$ periods in the scalar doubled model, exists for all real $t$, is convex with slopes in $[0,1]$, and satisfies
$$
 \phi'(0+)\ge1-\epsilon/2,\qquad \phi'(0-)\le\epsilon/2 .
$$
So the jump is at least $1-\epsilon$. It is at most one, because the slopes lie in $[0,1]$.

**Answer to the question assigned.** Yes. Under (H), a lost joint gap gives a kink arbitrarily close to one per block. The pair $b,P$ depends on the face and on $\epsilon$ and is fixed **before** $N\to\infty$. A jump equal to one at a fixed field is not claimed.

## 2. The points named in the assignment

**AT6 at equal time. It applies.** The block torus has $L=N$ columns with $4\mid N$ and $2N$ rows, so $H=2L$ and the time height is $2n$ periods. AT6 (6) holds for every two sites and has no condition on their separation in time. Summing the other sites restores the identity there, because the three labels sum to the identity and the functional is multilinear. Both marks then stand in one time slot, between the same two half-layers. They commute because the blocks are disjoint. With colours $2P-1$ and $2Q-1$,
$$
 1-(2P-1)(2Q-1)=2(P-Q)^2,\qquad
 \frac{\operatorname{Tr}T_n^{2n}(P-Q)^2}{\operatorname{Tr}T_n^{2n}}
 =\tfrac12\big(1-\langle\sigma_x\sigma_y\rangle\big)\le\tfrac12B(\epsilon_i).
$$
The factor is right. It differs from the factor four in AT7, which has two times and a trace of the form $T^NPT^N(1-P)$. No positivity of individual histories is used. The bound does not depend on $r$ or $N$.

**Contiguous support. It holds.** By AT9 and PR181 I, $P_i$ acts on $o(m_i)$ consecutive cells inside one block of $b_i=m_i/4$ cells. Translates by whole blocks are disjoint and commute. The same projection is used at every multiple $n\in m_i\mathbb N$, and $4\mid N$ means exactly this.

**Mirror invariance. It holds, and it now carries weight.** PR181 I ⟨1⟩4 was only a consistency check for AC-T. Here the Hermitian strip depends on it, so I checked it again.

- If the label $s$ were moved to $s'$, the reflected vertical pair $(s,s)$ would be the same pattern as the mixed horizontal pair $(s,s')$. Pairs $(s,q)$ with $q\ne s$ are mixed already.
- On the $4\times8$ block torus a tiling by dominoes has $16$ tiles, and (5) contributes the power two. This gives $\epsilon_i^{1/8}$ per value of $q$, hence $\operatorname{Tr}\hat S^{2m_i}P_i\le3W_*\epsilon_i^{1/8}\to0$. That contradicts (11).
- The mirror $\sharp$ of output G equals the mirror $\theta$ of AT8–9 on Hermitian marks, and it is antiunitary conjugation. So $P^\sharp=P$ gives $(e^{tP})^\sharp=e^{tP}$ for **real** $t$. Translation by whole cells moves the block and does not change the placement inside it.

**The strip trace. It holds.** By cyclicity $Z(N,h)=\operatorname{Tr}(S^b e^{tA_N})^h$, so the marks are $b$ periods apart. Since $b$ is even, $S^{b/2}$ is an integral power. The spatial reading gives $\operatorname{Tr}Y^N$ with $Y=HKH$, $H=(G^{1/2})^{\otimes bh}$ on the boundary gates, by G ⟨1⟩3. $Y$ acts on a space fixed by $b,h$ and does not depend on $N$. It equals its reflected strip, hence is Hermitian. In the ordinary scalar model there is one trace, with no sum over punctures and no weights. The factor $\mathcal D$ of PK4 is absent for this reason.

**Order of limits and quantifiers. Correct.** The order is

1. the face, with its constants $n_0,Q_*,\Delta$ and $c$,
2. $\epsilon$, then one index $i$ with $5\tau_i/\sqrt a\le\epsilon/2$, which fixes $b=b_i$ and $P=P_i$,
3. $h\to\infty$ at fixed $N$, to turn traces into norms,
4. $N\to\infty$ at fixed $t$, through multiples of four for the lower bound,
5. $t\to0\pm$ last.

The limit $i\to\infty$ is never taken together with $N\to\infty$. This works because $\tau_i$ is uniform in $N$. The restriction to $4\mid N$ is harmless, since DPk2 ⟨1⟩1 first proves that the limit exists along all even $N$.

## 3. Imports and provenance

I recomputed the hashes. They agree with those in the PR181 reports.

| Import | SHA-256 | Used for |
|---|---|---|
| [PR181 A, G–J](../../../reconstruction/charged-persistence/persistence.md) | `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36` | $f$, strips, $P_i$, (11), (13) |
| [AT1–4](../../../reconstruction/charged-persistence/lift.md) | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | $G$, $S_n$, $\|S_n\|=\lambda_n^2$ |
| [AT5–7](../../../reconstruction/charged-persistence/contour.md) | `0c6ca751596f0471e04b0ce5aff1ea82b1104b688451becb59878cf101903efc` | equal-time comparison |
| [AT8–9](../../../reconstruction/charged-persistence/points.md) | `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c` | through output I only |
| [PR178 PK4](../../../reconstruction/pressure-kink/proof.md#6-pk4-the-kink-at-zero-field) | `f4b244f592f2fa24238358123b9b04f96e68453e14d5b0aabee991d3f36e1098` | pattern of proof only, no theorem is imported |

The hypotheses of PR181 H are met. The face is fixed, the charge is constant after extraction, $l_i$ and $l_i^2$ are even, and $l_i^2/l_i\to\infty$. PR181 AC-T itself is not needed.

## 4. Findings by step

| Step | Finding |
|---|---|
| DPk1 ⟨1⟩1 | Correct. (13) holds for every late $i$ and every multiple, so $a=c/2$. (11) gives the second bound. $\omega_n$ is fixed by the cell shift, since the phase of the simple unit line cancels in the pair. |
| DPk1 ⟨1⟩2 | Correct. See §2. "Late $i$" must include $4z_{\epsilon_i}<1$, as PR181 I already does. |
| DPk1 ⟨1⟩3 | Correct. The $\omega_n$ term of the numerator is $\|(P-Q)\omega_n\|^2$, and all other terms are nonnegative. The denominator is at most $Q_*^2$. The error is $Q_*\sqrt{B(\epsilon_i)/2}$. A degenerate top of $T_n$ does no harm. |
| DPk2 ⟨1⟩1 ⟨2⟩1 | Correct. See §2. The inequality needs even exponents, because $Y$ may have negative eigenvalues. |
| DPk2 ⟨1⟩1 ⟨2⟩2 | Correct. The operator is at least $e^{-\lvert t\rvert N}S^b\ne0$ for $Nb\ge n_0$. $\phi_N(0)=2b\Lambda_{Nb}/N\to2fb^2$. Subadditivity, the lower bound from $A_N\ge0$ or $A_N\le N$, and a bounded even remainder give convergence to the infimum. |
| DPk2 ⟨1⟩1 ⟨2⟩3 | Correct. Use vectors with nonzero image under $S^{b/2}$. A supremum of convex functions with slopes in $[0,1]$ has both properties. |
| DPk2 ⟨1⟩2 | Correct. $\|Q\omega_n\|\ge\sqrt a$ for both choices, since $p\le1-a$. The bound uses $0\le1-x^{b/2}\le1-x^n$ on $[0,1]$. $Q$ commutes with every $P^{(r)}$. The two losses are $\rho$ and $2\cdot2\rho$, in total $5\rho$. |
| DPk2 ⟨1⟩3 | Correct. The norm is tested on $\xi$, not on an inverse image of it, so a kernel of $S_n$ causes no difficulty. Jensen gives the exponential bound, for either sign of $t$. |
| DPk2 ⟨1⟩4 | Correct. For $t<0$ an upper bound on the expectation gives the lower bound $(\epsilon/2)t$. The other two inequalities in (2) are the slope bounds. The term $2\log(1-\rho)/N$ vanishes at fixed $i$. |

## 5. Limitations to keep with the result

1. **One direction.** Loss of the joint gap implies a kink. The text claims no converse. The phrase "sees the failure" must not be read as an equivalence.
2. **(H) is supplied.** Bounded heat and a simple, uniformly gapped unit top at every even $n\ge n_0$ are verified here for no rule.
3. **The field is not neutral.** The present *Limits* paragraph does not say this. $P$ acts on the scalar chain and mixes the pairs of punctures. By DPk3 below this cannot be avoided. The kink therefore belongs to the full scalar trace and is not a kink of the pressure in the unit pair. PK4 is different in this respect. I recommend adding one sentence.
4. **Not a uniform checkerboard at $t\ne0$.** The field acts once per block and per $b$ periods. Its self-turned form is not shown, so no theorem on self-turned rules may be quoted at $t\ne0$.
5. **No rate.** $b$ is not computed and may grow as $\epsilon\to0$. The jump per original cell and period is between $(1-\epsilon)/b^2$ and $1/b^2$. Nothing is uniform over families of faces.
6. **No progress on existence.** No passing rule, fixed point, marked return or part of PR0 follows. The result describes a failure.

Wording, not a condition of acceptance. In the statement of DPk2 write "for every $0<\epsilon<1$ there are $i$, $b=b_i$ and $P=P_i$ from DPk1", since "as above" could refer to the arbitrary $b,P$ in the inputs. The links must change if the file is moved.

## 6. Added argument, DPk3

*By the referee. Proposed, and not reviewed by a different model. The verdict in §1 does not use it.*

**Inputs.** The hypotheses and output of DPk1, with $0<a\le1/2$. $E_n$ is the orthogonal projection of $V^{\otimes2n}$ onto $I_n(K_{1,n}\otimes\overline{K_{1,n}})$, the unit pair. $n=Nb_i$ with $4\mid N$ and $n\ge n_0$.

**Output DPk3.** For all late $i$ and all these $N$, $P^{(0)}$ does not commute with $E_n$.

**⟨1⟩1.** For $y\in\operatorname{ran}E_n$, $\|(1-T_n^n)y\|\ge(1-e^{-\Delta})\,\|y-\langle\omega_n,y\rangle\omega_n\|$.

**Proof.** By AT2 (4), $T_n$ acts on $\operatorname{ran}E_n$ as $\hat T_{1,n}\otimes\overline{\hat T_{1,n}}$. Its scaled levels are sums of two unit levels. By (H) the top line is spanned by $\omega_n$, and all other levels are at least $\Delta$. Thus $T_n^n\le e^{-\Delta}$ off that line.

**⟨1⟩2.** If $P^{(0)}$ commutes with $E_n$, then $\tau_i\ge(1-e^{-\Delta})\sqrt{a(1-a)}$.

**Proof.** Then $y=P^{(0)}\omega_n=E_ny$. With $p=\langle\omega_n,P^{(0)}\omega_n\rangle$ the distance of $y$ from the line of $\omega_n$ is $\sqrt{p(1-p)}\ge\sqrt{a(1-a)}$ by the first bound in (1). Apply ⟨1⟩1 and the second bound in (1).

**⟨1⟩3. QED.**

**Proof.** $a$ and $\Delta$ are fixed and $\tau_i\to0$ independently of $N$. So ⟨1⟩2 fails for all late $i$.

## 7. What was not reviewed again

- The proofs of the imports in §3 were read, and their statements and hypotheses were compared with each use. I checked again only the parts named in §2, namely AT6 at equal time, G ⟨1⟩3 and I ⟨1⟩4. I did not referee AT1–4, AT8–9, PR166 or the rest of PR181 again.
- **Independence.** The author is a different model. However PR181, including AT1–9, was accepted by reports signed by Claude Opus 5.6, my own model. This report is no second opinion on those imports. AT8–9 has only one report, and DPk1 rests on it through output I.
- No numerics were run and no category was tested. No sub-agent was used, and no other file was edited.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), 25 December 2026. **DPk1 and DPk2 accepted as stated**, in the scope and on the imports above, at SHA-256 `714c9254af6430009ae5970c3a2b8bdc9ed0ee8a47d84be43bd6d5fd26699d04`. DPk3 is a proposal of the referee.
