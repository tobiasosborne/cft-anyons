# Referee report on CA1–CA3, one accessible direction in every charge

*25 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), referee · author GPT-6.3 Astra*

**Text reviewed.** [`charged-access.md`](../../../reconstruction/charged-probes/charged-access.md), SHA-256 `0a8644019f7a4a3c5eb347d276de6a94ccde0067439dd7fc307a7b783352c582`, computed before the review and again before signing. Repository at `425501469e956399b18e0edeac2d0fb0dcae7b89`, no tracked file modified.

## 1. Verdict

| Output | Verdict | Conditional on |
|---|---|---|
| **CA1**, a bounded ordinary tensor for $\lvert f_p(s)\rvert^2$ | **Accepted as stated** | Reviewed results only. Uses neither RH2 nor O3, no heat and no gap. |
| **CA2**, charged order vanishes on small windows | **Accepted, given RH2** | RH2 as a hypothesis, in the form (R) below, and O3 |
| **CA3**, one bounded-energy direction per charge and arc | **Accepted, given RH2** | The same |

I found no error and no step that needs repair. If RH2 fails, CA2 and CA3 have no proof, while CA1 stands. I did not referee RH1–RH2, and this report must not be read as support for them.

**The hypothesis (R).** This is what CA2 and CA3 take from [`remove-heat.md`](../../../reconstruction/charged-probes/remove-heat.md), read at SHA-256 `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553`. Let $T$ be the normalised scalar double and $\omega_n$ its top vector. For each fixed $0<d<1/4$ there are $C_1,s_0>0$ such that for every fixed real $0<s<s_0$ and **every** choice, at each $n$ with $8\mid n$, of two disjoint whole-cell segments with both gaps at least $dn$ and of a tensor $\sum_jA_j\otimes B_j$ of norm at most one on them,
$$
 \limsup_n\Big|\sum_j\langle\omega_n,A_jB_j\omega_n\rangle-\sum_j\langle\omega_n,A_jT^{sn}B_j\omega_n\rangle\Big|\le C_1s .
 \tag{R}
$$
Four features are essential, and a revised RH2 must keep them.

- $C_1$ and $s_0$ do not depend on the tensor, its number of terms or the windows.
- Macroscopic windows are allowed. CA3 ⟨1⟩2 uses a first window of about half the ring or more.
- The tensor may change with $n$ without any convergence.
- At $s=0$ the kernel of $T$ is included.

**Statement accepted (CA3).** Fix an arbitrary nontrivial unitary fusion category, $u$, and one $F\ge0$ with $S(F)=F$. Assume (H) of PR181, a uniform joint gap $\gamma>0$ at all late even sizes, and (R). For every simple $p\in Z(\mathcal C)$ and every open arc $I$ of positive length there are $\Lambda,C<\infty$, $c>0$ and $n_*$ such that at every $n\ge n_*$ with $8\mid n$ some coupon $u_n:a_pX\to X$ on whole cells inside $I$ has $\|u_n\|\le C$ and $\|1_{[0,\Lambda]}(-n\log R_p)B_p(u_n)\Omega_n\|\ge c$. The coupon may depend on $n$. The constants are not effective.

## 2. The points named in the assignment

### The uniform estimate in CA1

It holds, with a constant depending only on $\mathcal C$. The danger is that a sum over $i,j$ is bounded term by term, or that conjugating one factor produces a partial transpose on a growing space. Neither happens. I recomputed the matrices as follows.

**Inputs.** One group of indices from G1, with $t_i^*=M_i\otimes s$, $u_i=N_i\otimes r$ and $\sum_iM_i\otimes N_i=C$, $\|C\|\le C_0$. A second group with $t_j^*=M_j\otimes s'$, $u_j=N_j\otimes r'$ and sum $C'$.

**Output.** The two groups contribute to $Z$ the matrix $C\otimes\overline{C'}$, tensored with fixed matrices, after one reorder of ordinary tensor factors.

**⟨1⟩1.** On a segment with word $X=\bigoplus_xH_x\otimes x$, the path space with fixed end heights $a,b$ is $\bigoplus_{x,y}\overline{H_y}\otimes H_x\otimes\operatorname{Hom}(b,\bar y\,a\,x)$.

**Proof.** The left word is $\bar X$, whose multiplicity spaces are the conjugates of those of $X$. Paths are orthonormal bases of these Hom spaces by AT1 ⟨1⟩1 and AT3 ⟨1⟩1.

**⟨1⟩2.** $X(u_i,u_j)$ acts on the multiplicities by $\overline{N_j}\otimes N_i$.

**Proof.** The right slot is $u_i$. The left slot is $((u_j^*)^\vee\otimes1)(1\otimes R_{a_p})$ by AT4 ⟨1⟩1. The matrix of $u_j^*$ is $N_j^*$, and the dual functor transposes it, which gives $\overline{N_j}$.

**⟨1⟩3.** $X(t_i,t_j)^*$ acts by $\overline{M_j}\otimes M_i$.

**Proof.** The matrix of $t_i$ is $M_i^*$. By the argument of ⟨1⟩2, $X(t_i,t_j)$ has $\overline{M_j^*}\otimes M_i^*$. Take the adjoint.

**⟨1⟩4. QED.**

**Proof.** The sum over $i,j$ factors. The unbarred slots give $\sum_iM_i\otimes N_i=C$ and the barred ones $\overline{\sum_jM_j\otimes N_j}=\overline{C'}$. The tensor $Z$ uses adjoints on the first segment only, and this makes both factors the G1 coefficient itself, with no transpose of one leg. The remaining maps act on $\operatorname{Hom}(b,\bar y\,a\,x)$ with simple $a,b,x,y$, of which there are finitely many.

The number of groups is bounded by the category. Different end heights are orthogonal blocks. Extension by zero and conjugation by the segment unitaries of AT2 keep the norm. I also rechecked G1 ⟨1⟩1–5 at the current file, since its coefficient bound carries the estimate. In fixed bases each $C$ is a finite combination, with coefficients depending only on $\mathcal C$, of corners of a contraction.

### Dimensions

Each application of $X(t,s)$ to a unit pair costs $d_p^{-1/2}$ by AT4 (8). There is one on each side of the pairing, so the factor in (1) is $d_p^{-1}$. In CA2 (3) the factor $d_p$ returns, with the norm bound of CA1 and $C_1$. The maximum over the finitely many $p$ is taken. In PR137, $\mathcal D=\sum_id_i^2$ and $\sum_pd_p^2=\mathcal D^2$, so $c_p=d_p^2(1-x_p)/\mathcal D^2$ is quoted in the right normalisation, with $x_p<1$ because $p\ne1$.

### Conjugations

$X(t,s)$ is linear in $t$ and conjugate linear in $s$, as $\overline{B_p(s)l}$ requires. The formula in ⟨1⟩1 follows directly from AT4 ⟨1⟩1–2 with different coupons in the two slots, and polarisation gives the same. The $(i,j)$ term is $d_p^{-1}\alpha_i\overline{\alpha_j}$ with $\alpha_i=\langle B_p(t_i)\Omega,R_p^{sn}B_p(u_i)\Omega\rangle$, since the scalar product of two conjugate vectors is the conjugate one. The sum is $d_p^{-1}\lvert f_p(s)\rvert^2$. This holds for all real $s\ge0$. At $s=0$ all vectors already lie in the closed paths, so the identity on the full space does no harm.

### Seams

- The cut is just before $I_1$. The mark on $I_2$ is $U^lX(u_i,u_j)U^{-l}$ with the mark in the first position. By AT2 this acts on the pair by the shift of $B_p(u_i)$ tensored with the conjugate shift of $B_p(u_j)$. By A54.2 ⟨1⟩4 ⟨2⟩1 the shifted map is $B_p$ of the chart extension $(1_L\otimes u)(e^p_L\otimes1)$, exactly and with no scalar.
- Both copies use the same path of recuts. A full turn would give $\theta_p^{-1}\overline{\theta_p^{-1}}=1$.
- The slices in CA2 are recut to start at the second window. The unit line is invariant under whole-cell shifts and $R_p$ commutes with them. So the shift changes overlaps by a phase and keeps levels.
- In CA3 the pair $J$ is used as windows, with another starting cut. The recut changes $\Omega$ by a phase only, and $f'(J)$ is the number $f$ of that partition, as in PR51.5 ⟨1⟩QED.

### Multiplicity factors

The coupon norms are not summed anywhere. The slice $\sum_i\langle B_p(t_i)\Omega,\zeta\rangle B_p(u_i)$ is a slice of $X_p^+$, of norm at most $C_{\mathcal C}$. It intertwines the exterior exactly, so A54.2 gives **one** coupon of norm at most $\sqrt{d_p}\,C_{\mathcal C}$. The number of low levels is at most $e^{s\Lambda}\sup_nQ_n(sn)$, which includes degeneracy.

### PR51 and PR137 from small windows to all charges

Every input used is a finite statement about one state.

| Input | Use | Dynamics needed |
|---|---|---|
| PR51.4 | $E(x)=x_{(1)}$, so $\omega(x)-\omega(E(x))=\sum_{p\ne1}f_p(0)$ | none |
| PR51.2 | norm distance $\delta$ gives $f\le(\log\mathcal D+\frac12)\delta$ | none |
| PR51.1 (1) | $f(I)=2\log\mathcal D-f(J)$ | none, but a **vector** state and (F) on all four words |
| PR137.3 (5) | $f(I)\ge2\log\mathcal D-\frac12x_p$ gives $\|\omega\circ P_p\|\ge c_p$ for each $p\ne1$ | none |
| PR137.4 ⟨1⟩1 | geometry of the four arcs only | none |

PR51.5, PR137.1, PR137.2, P1–P2 and any finite-speed bound are **not** used. (R) replaces P1–P2 and O3 replaces PR137.1. The argument treats each $p$ separately and needs no fusion of accessible charges, so all charges are covered.

## 3. Findings by step

| Step | Finding |
|---|---|
| CA1 ⟨1⟩1–2 | Correct. See §2. |
| CA1 ⟨1⟩3 ⟨2⟩1–3, ⟨1⟩4 | Correct. See the recomputation in §2. |
| CA2, inputs | Correct. $\operatorname{Tr}T^{sn}=\sum_p(\operatorname{Tr}R_p^{sn})^2\le Q_n(sn)^2$ since $d_p\ge1$. PR160 P part 1 gives $\log Q_n(t)\le C_0n/t$ for all $0<t\le n$. (H) at all even $n\ge n_0$ supplies its orbit hypothesis. The levels of the double off the top line are at least the joint gap. |
| CA2 ⟨1⟩1 | Correct, given (R). Reducing $d$ only weakens the condition on the gaps. Uniformity follows by choosing near-maximisers at each $n$, since (R) allows any sequence. |
| CA2 ⟨1⟩2 ⟨2⟩1 | Correct. See §2. |
| CA2 ⟨1⟩2 ⟨2⟩2 | Correct. For a unit eigenvector $\zeta$ of level at most $\Lambda$, $\langle v,R_p^nv\rangle\ge e^{-\Lambda}\lvert\langle\zeta,v\rangle\rvert^2$. O3 covers coupons and labels that vary with $n$ on $o(n)$ cells (O3 proof ⟨1⟩1), with $\beta=1$. |
| CA2 ⟨1⟩2 ⟨2⟩3 | Correct. The kernel has weight zero for $s>0$. The tail is at most $C'e^{-s\Lambda/2}\operatorname{Tr}R_p^{sn/2}$. |
| CA2 ⟨1⟩3 | Correct. The order is $n\to\infty$ at fixed $s$, then $s\downarrow0$. The contraction may be chosen after $n$. |
| CA3 ⟨1⟩1 ⟨2⟩1 | Correct. If no $\epsilon$ worked, violations with $\epsilon=1/k$ at sizes $n_k\uparrow\infty$ would have windows of $o(n_k)$ cells. |
| CA3 ⟨1⟩1 ⟨2⟩2 | Correct. The arcs $J$ have length at most $\epsilon n$ after rounding. Their gaps are $I_2$ and $I_1$, of fractions about $l$ and at least $1/2$, hence at least $l/2$. The functional attains its norm because the algebra is finite. |
| CA3 ⟨1⟩2 | Correct, given (R). The gap fraction is now about $\min(\epsilon/2,1/8)$, so the constant depends on $\epsilon$, hence on $p$ and $I$. $Cs<c_p^2/2$ leaves $\lvert f_p(s)\rvert^2\ge c_p^2/4$ at late sizes. |
| CA3 ⟨1⟩3 | Correct. At least $c_p/4$ remains on at most $M$ terms, which gives $c=c_p/(4M)$. |

**Attempts to break it.**

- *A charge seen only through the kernel or at escaping levels.* Excluded in this order. (R) moves the full amount $c_p$ from $s=0$ to a fixed $s>0$, and there the kernel has no weight and heat bounds the tail.
- *A circular use of CA2 on macroscopic windows.* CA2 is applied to the small pair $J$ and CA3 ⟨1⟩2 to the large pair $I$. For the large pair no smallness of $f_p$ is claimed.
- *A conflict with the sum rule.* If one window is $o(n)$, the order vanishes and the complementary order tends to $2\log\mathcal D$. This is consistent.
- *Loss of the gap fraction before the choice of $s$.* The order is $p$ and $I$, then $\epsilon$, then the gap fraction and $C,s_0$, then $s$, then $\Lambda$, then $n_*$. No constant depends on a later one.
- *A hidden bound on charged levels.* None is assumed. It is a consequence of CA3.

## 4. Imports

| Import | SHA-256 of the file | Status used |
|---|---|---|
| [AT1–AT4](../../../reconstruction/charged-persistence/lift.md) | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | reviewed, AT2 with R1 |
| [PR181 A, I ⟨1⟩1](../../../reconstruction/charged-persistence/persistence.md) | `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36` | reviewed |
| [G1](../../../reconstruction/puncture.md) | `bce2cefaad95e5b3d4d4bf58f9dc6bdb24282b740855720d6caa737517abf816` | reviewed at an earlier hash. I rechecked G1 ⟨1⟩1–5 here. |
| [PR51.1, 51.2, 51.4](../../../reconstruction/charged-order.md) | `b86e2e83b2ad8244225c0522eefbd809b7b3f42049a33411341cf39fc0a43cec` | reviewed at this hash |
| [PR137.3](../../../reconstruction/charged-recovery/survival.md) | `573a07112d8b63ef1b4e2bd82523cc981991e80ab29b73e65fcfac0e04bf8194` | reviewed at this hash |
| [PR160 B, P part 1](../../../reconstruction/intermediate-sizes/progression.md) | `6b6e3d8b619a02c452a851039361a5d9eaa35550755f33fa606c489022063314` | reviewed |
| [A54.2](../../../arc-fields.md) | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` | reviewed |
| [A1, A2](../../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | reviewed |
| [O3](../../../reconstruction/charged-probes/local-order.md) | `8bf165bdfbfab3f8e7ed8318c1faebc91b29b4e59c8512c9c0e3e5b1415b4a98` | accepted in [its report](order-opus.md) |
| [RH2](../../../reconstruction/charged-probes/remove-heat.md) | `b22a68a8b7b8826b19f304f1768cd089d97a664f0a2fbecaf4bf5d81ebbb6553` | **hypothesis** (R) |

The header of the PR51 study still says that it awaits a recheck. The recheck exists at the listed hash and the register says reviewed.

## 5. Remarks, not conditions

- **R1.** State in CA2 and CA3 that they are conditional on RH2 until its report is in. The words "Use RH1–RH2" suggest a settled result. RH1 enters only through RH2.
- **R2.** Say in CA1 that the four segments consist of whole cells. The proof uses this for the unitaries of AT2 and the marks of AT3.
- **R3.** Rename some letters on integration. In CA1, $s$ is a coupon, a simple-leg map and the time. In CA3, $C$ is both the constant of (3) and the coupon bound.
- **R4.** In CA2 ⟨1⟩2 write that all vectors $\zeta$ belong to one eigenbasis at each $n$, and that the slice coupon is taken after recutting to the second window.
- **R5.** By PR181 it is enough to assume the uniform joint gap at arbitrarily large even sizes. (H) then gives it at every late even size.
- **R6, an addition of mine, proposed until a different model checks it.** Given (R), CA2 holds if only **one** window has $o(n)$ cells.

  **Inputs.** Those of CA2, with the second window on $o(n)$ cells and the first arbitrary, both gaps at least $dn$, and (F).

  **Output.** $f_{\Omega_n}(I)\to0$ along $8\mid n$.

  **⟨1⟩1.** CA2 ⟨1⟩1 holds. **Proof.** It assumes nothing on the window sizes.

  **⟨1⟩2.** CA2 ⟨1⟩2 holds. **Proof.** Its slices are coupons on the second window, and O3 is applied to these only.

  **⟨1⟩3. QED.** **Proof.** CA2 ⟨1⟩3 uses these two steps, PR51.4 and PR51.2 only. If the first window is the small one, recut the ring and exchange the names.

## 6. Limitations

- (H) and the joint gap are hypotheses. No rule is known to satisfy them. CA3 selects no rule and is not a step of the existence problem.
- The result gives **one** direction per charge, arc and size. It gives no density of prepared states, no convergence of the coupons, no nonzero limit field, no speed and no turned cone.
- Sizes are multiples of eight, from O3. A bound on the charged levels at the other even sizes is not claimed here.
- Constants depend on the face and are not effective. There is no uniformity as the arc shrinks, since $\epsilon$, $s$ and $M$ change with it.
- CA1 bounds a tensor of ordinary operators whose vacuum expectations are **squares** of charged amplitudes. It does not realise the charged amplitude itself in the scalar chain.

## 7. Disclosure

The check was made by hand. No numerics, example, restricted class, agent or external service was used. I read `remove-heat.md` to extract the hypothesis (R) and did not verify its proof. The report on O1–O3 and those on AT1–9 and PR181 were also written by Claude Opus 5.6, as was PR137, whose reviewer was a different model. So this verdict is independent of the author of CA1–CA3, but not of those reports. Only this file was written.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), 25 December 2026, on the file with SHA-256
`0a8644019f7a4a3c5eb347d276de6a94ccde0067439dd7fc307a7b783352c582`.

- **CA1**, at this hash: accepted as stated.
- **CA2**, at this hash: accepted, conditional on RH2 in the form (R).
- **CA3**, at this hash: accepted, conditional on RH2 in the form (R).
