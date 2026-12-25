# Referee report on O1–O3, fixed local charged probes and the joint gap

*25 December 2026 · Claude Opus 5.6 (`claude-opus-5-6`), referee · author GPT-6.3 Astra*

**Text reviewed.** [`local-order.md`](../../../reconstruction/charged-probes/local-order.md), SHA-256 `8bf165bdfbfab3f8e7ed8318c1faebc91b29b4e59c8512c9c0e3e5b1415b4a98`, computed before the review and again before signing. Repository at `425501469e956399b18e0edeac2d0fb0dcae7b89`, no tracked file modified.

## 1. Verdict

| Output | Verdict | Scope |
|---|---|---|
| **O1**, equality of the two tests in the limit | **Accepted as stated** | (H), one fixed $F$, $8\mid n\to\infty$, coupons on $o(n)$ cells, any fixed $\beta>0$. Labels and coupons may vary. No rate. |
| **O2**, expansion on the unit input | **Accepted as stated**, in the precise form of §3 | Every unitary fusion category, fixed segment of $k\ge2$ cells, even $n>k$. Path compressions only, unit-pair input only. |
| **O3**, equivalence of the joint gap with each test, and the finite list | **Accepted as stated** | (H) at **all** even $n\ge n_0$ for one fixed $F$. Tests along $8\mid n$. The gap follows at every late even size. |

The verdict is conditional on the imports in §4. I found no gap in any numbered step, and no output needs weakening or a repair. The remarks in §5 concern wording only. I add no argument that the verdict uses.

**Statement accepted (O3).** Fix an arbitrary nontrivial unitary fusion category, $u$, and one $F$ with (H), with $n_0\ge4$ even, $Q_*<\infty$ and $\Delta>0$. Fix $\beta>0$. The following are equivalent.

1. There are $\gamma>0$ and $n_1$ with $e_n\ge\gamma$ for all even $n\ge n_1$. With the unit gap this is the uniform joint gap.
2. $H_n(p,t;\beta)\to0$ along $8\mid n$ for every fixed $k$, simple $p\ne1$ and contraction $t:a_pY^k\to Y^k$.
3. $M_n(p,t)\to0$ along $8\mid n$ for the same coupons.

If they fail, there are a fixed $m\in8\mathbb N$, a finite list of nonunit coupons on $m/4$ cells and $\delta>0$ such that at every late multiple of $m$ some member of the list has both quantities at least $\delta$. That member may depend on the size.

## 2. The points named in the assignment

**AT8 for complex marks (§2 ⟨1⟩1, ⟨1⟩5). It holds.**

- The hypotheses of AT8 are met with the constant sequence $G_i=G$. PR181 I ⟨1⟩1 supplies the bound at all even sizes and uses only A and AT1–2. It does not use the low charge in the inputs of I. The condition $8\mid n$ is the requirement $m_i=4b_i$ with $b_i$ even.
- The eigenvalue one of $T$ may be degenerate. This is harmless. $\omega_n$ is a common eigenvector of $T,U$ with eigenvalue one for both, so it can be put first in the basis.
- AT8 passes to subsequences of a **given** simultaneous eigenbasis. The four parts (real or imaginary, mirror even or odd) can therefore share one basis and nested subsequences, and their limits add. Both parts under the mirror stay on $o(n)$ cells.
- Centring uses even shifts $U^{c_n}$ with $c_n$ unbounded. $A_n$ does not change, since it averages over all even shifts and $U^n=1$. For the filtered vector the coordinate $s$ acquires the phase $e^{2\pi ic_nk_{n,s}/n}$. If $X_{s1}\ne0$, the congruence modulo $n/2$ against $k_{n,1}=0$ makes it one eventually. If $X_{s1}=0$, the coordinate tends to zero. So the limit is $X\omega$ for the uncentred mark as well.

**Column leakage (§2 ⟨1⟩2–4). It is excluded.**

- $\operatorname{Tr}(T^nA_n^2)=\sum_re^{-E_{n,r}}\lVert A_ne_r\rVert^2$ counts all output coordinates, including those of infinite level. Each column has lower limit at least $\lVert Xe_r\rVert^2$ and the total tends to $\sum_re^{-E_r}\lVert Xe_r\rVert^2$. All terms are nonnegative, so no column with finite level can have an excess. The first weight is one.
- The passage from AT8 (3) at separated points to the average is sound. The trace is real, so real parts suffice, and it depends only on the relative even displacement since $T$ commutes with $U$. The discarded fraction $2a+4/n$ is right, and the terms there are bounded by $\operatorname{Tr}T^n\le Q_*^2$. The size limit is taken before $a\downarrow0$.
- In ⟨1⟩4 the tail beyond rank $r$ is at most $\sum_{s>r}e^{-\beta E_{n,s}}$, since entries of a contraction are at most one. Any $\beta>0$ is allowed.

**Signs in time and space (§2 ⟨1⟩6). They are right.** The average over even shifts is the projection onto the vectors fixed by $U^2$. Replacing $l$ by $-l$ permutes the terms, so the direction of the shift does not matter. The modulus removes the phase of a full turn in $U_{p,n}$. AT2 gives $\langle x_t\omega_n,U^lx_t\omega_n\rangle=d_p^{-1}|\langle v,U_{p,n}^lv\rangle|^2$ and $\lVert T^{\beta n/2}x_t\omega_n\rVert^2=d_p^{-1}H_n^2$. The square on $H_n$ and its absence on $M_n$ are both correct, and both quantities tend to $d_p\lVert X\omega\rVert^2$.

**All path tuples (§3). They are exhausted.**

- *Polarisation.* The tuple of AT4 is linear in the right coupon. It is conjugate linear in the left one, since $s$ comes from $(t^*)^\vee$. The defect in ⟨1⟩1 is then a sesquilinear map that vanishes on the diagonal, by AT4 (8) for all coupons, so it is zero. AT4 is stated for every $t$, so $t\pm s$ and $t\pm is$ need not be contractions.
- *Injectivity.* On $\bar R_X\otimes\overline{\bar R_X}$ at $n=2k$ the $p$ summand of the action is a bijection of $\operatorname{Hom}(a_pX,X)$ with $K_p(X\bar X)$, tensored with its conjugate. Different $p$ go to orthogonal summands. A zero tuple acts as zero, so the coefficients vanish.
- *Dimension.* The source has dimension $\sum_p(\dim\operatorname{Hom}(a_p,X\bar X))^2$. AT1 at the words $(X\bar X,X\bar X)$ equates this with $\sum_a\dim\operatorname{Hom}(a,X\bar X\,a\,X\bar X)$. Bending the outermost $X$ on the left and the outermost $\bar X$ on the right gives $\operatorname{End}(\bar XaX)$. So $\Xi$ is a linear bijection onto $\mathcal B$.
- *Exterior.* The tuple, and hence $\Xi^{-1}$ of it, does not see the ring. Injectivity is needed at the one size $n=2k$ only.

**Use of PR181 H–J (§4 ⟨1⟩2). The quantifiers are right.**

- Failure of the uniform gap means $\liminf e_n=0$ over even $n$, since the unit gap is assumed. This gives $l_i\to\infty$ and, after extraction, one nonunit label with levels tending to zero.
- The inputs of PR181 H are (H), even $N_i\ge n_i\to\infty$, and the low level at $n_i$. It assumes nothing on $e_{N_i}$. The contrary assumption at $N_i$ occurs only in PR181 §10 ⟨1⟩2, which is not used here. $N_i=l_i^2$ is legitimate and only makes the ratio diverge.
- I (11) and J (13) hold for every $j\in m_i\mathbb N$ with $\tau_i$ independent of $j$, including $j>N_i$. The block contents, and by AT3 the tuple, are the same at every multiple.
- In ⟨1⟩4 the index $i$ is fixed first. Then the segment, the tuple, the list and $C$ are fixed, and only then does $n\to\infty$ in $m\mathbb N$. This order is what makes the coupons fixed.

## 3. Findings by step

| Step | Finding |
|---|---|
| §1 | $\lVert B_p(t)\rVert\le\sqrt{d_p}$ is in A54.2 ⟨1⟩3 and needs no heat hypothesis. Correct. |
| §2 ⟨1⟩1–6 | Correct. See §2 above. |
| §2 ⟨1⟩7 | Correct. $\lVert x_t\rVert\le\sqrt{d_p}$ for contractions. Finitely many labels allow one to fix $p$ on a subsequence. $p=1$ is included. |
| §3 ⟨1⟩1–4 | Correct. See §2 above. If $\operatorname{Hom}(a_pX,X)=0$ the summand is absent on both sides. |
| §4 ⟨1⟩1 | Correct. With the gap, $\omega_n$ is the only scalar level below $\gamma$, so $\ker D=\mathbb C\omega$. $X_{11}=0$ because $x_t\omega_n$ lies in a nonunit pair. The gap alone gives only $H_n\le d_pe^{-\beta\gamma}$. The decay to zero comes from (1), that is from the locality of the mark. |
| §4 ⟨1⟩2 | Correct, with $a=c/2\le1/2$. Translation to the first block preserves (3). |
| §4 ⟨1⟩3 ⟨2⟩1 | Correct. $T^n$ vanishes off the range of $I_n$, so the lost part of $P_i\omega_n$ is at most $\tau_i$, and the rest is orthogonal to it. |
| §4 ⟨1⟩3 ⟨2⟩2 | Correct. $P^0y=pw_n+z$ with $\lVert z\rVert\le\tau_i/g$, so $\lVert(1-P^0)y\rVert^2\ge p-\tau_i^2-p^2-\tau_i^2/g^2$. |
| §4 ⟨1⟩3 ⟨2⟩3 | Correct. $a\le1/2$ gives $p(1-p)\ge a(1-a)\ge a^2$. $R$ commutes with $P^0$. The error is uniform in the multiple. |
| §4 ⟨1⟩4 | Correct. $R^{\beta n/2}$ on a simple tensor of the $p$ summand has the stated norm, and $\sqrt{H_aH_b}$ is at most the larger of the two. (4) forces $C>0$, so the list is not empty. |
| §4 ⟨1⟩5 | Correct. O1 on a finite list of fixed coupons is uniform. Since $8\mid m$, both tests see the alternative. |

**Attempts to break it.** I looked for a second ground invisible to every fixed width, a loss of norm to infinite levels, an alternating order under one-cell shifts, an exchange of the size limit with the width $m_i$, and a hidden joint gap in AT8. The first is excluded by (3) at one fixed $i$ for all multiples, the second by the thermal trace. The third is not claimed to be absent, and $M_n$ averages over even shifts for that reason. The fourth does not occur. AT8 assumes no simple top.

## 4. Imports

| Import | SHA-256 of the file | Use and check |
|---|---|---|
| [AT1–AT4](../../../reconstruction/charged-persistence/lift.md) | `e0c283244edce8c884b33b550819b4b4b3da5518c0459068442f4542295b916e` | §§2–4, at their stated ranges. AT2 with [R1](../../../reviews/reconstruction/charged-persistence/lift-review.md), which the author of AT2 has checked. R2 and R3 there are not used. |
| [AT8](../../../reconstruction/charged-persistence/points.md) | `6d0816b5f8a1e048e19d1a566314221e5893d2c2d66f6b179d1787cd7d78f99c` | §2. It rests on the proof of PR166 DP4 in the scalar case, accepted in [its report](../../../reviews/reconstruction/charged-persistence/points-review.md). TP1–TP3 there are unreviewed and not used. |
| [PR181 A, H, I, J](../../../reconstruction/charged-persistence/persistence.md) | `bc48a937908560ea0f716ccfdda59e7132f0b5acd6110c0e4da9bf891f65fe36` | §§2, 4. Accepted at this hash. H–J bring in AT5–7 and AT9 indirectly. |
| [A54.2](../../../arc-fields.md) | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` | The endpoint and its norm. |
| [A1, A2](../../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` | Bends and shifts. |
| [PR151 VR0](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` | Definition of the transfers. |

I read the statements and the proofs of the AT and PR181 parts at the points where they are used, and did not referee them again. No unfinished assembly or unreviewed supplement enters.

## 5. Remarks, not conditions

- **R1.** State $n_0\ge4$ even and $1\le Q_*<\infty$ in §1. They are part of (H) in PR181, which the text cites.
- **R2.** In §2 ⟨1⟩5 the phase argument in §2 of this report would make the last sentence easier to follow. "The entry property" is used there for unbounded shifts.
- **R3.** O2 in §1 says *all local operators*. The precise form in §3 governs: compressions to closed paths, applied to the unit input. Pad a one-cell operator to two cells.
- **R4.** In §3 the letter $a$ denotes both a height and a basis index, and in §4 a lower bound. Rename two of them on integration.
- **R5.** The comparison with PR180 in the scope should say that the two tests point in opposite directions. In PR180 a positive weight on less than half the ring, for enough charges, **gives** the joint gap. Here a positive weight at one fixed width and one nonunit charge **excludes** it. There is no conflict, since the charges of a second ground are reachable and some others fail the PR180 bounds.

## 6. Limitations

- **(H) is a hypothesis** and is verified for no rule. The unit gap and the heat bound at all late even sizes are essential. The criterion says nothing with these only along one orbit or in windows.
- The tests are infinitely many conditions, one for each fixed coupon and width. The width $m/4$ of the detecting list has no bound in terms of $\mathcal C,\Delta,Q_*$, and no finite set of tests is shown to suffice in advance.
- There is no rate, no threshold, and no uniformity over faces or along a path of faces.
- $\delta$ and the list depend on $F$ and $\beta$. A nonzero limit along all multiples for one single member of the list is not asserted.
- O2 gives no bound on the coefficients, no expansion on charged input and no statement on products.
- The result is a reformulation of the open point as absence of local charged order. It proves no such absence, selects no rule, and is no step of the existence problem. PR0 and the fixed point stay open.

## 7. Disclosure

The check was made by hand. No numerics, example, agent or external service was used. The reports on AT1–9 and on PR181 were also written by Claude Opus 5.6, so this verdict is independent of the author of O1–O3 but not of those reports. No other prover's draft of this round was used. I also opened the first part of the report on 06A, which is filed in the repository as the PR181 report.

**Signed.** Claude Opus 5.6 (`claude-opus-5-6`), 25 December 2026, on the file with SHA-256
`8bf165bdfbfab3f8e7ed8318c1faebc91b29b4e59c8512c9c0e3e5b1415b4a98`.
O1, O2 and O3 accepted as stated, in the scopes of §1 and conditional on the imports of §4.
