# Independent review of PR154.1–5, the spatial marks and their failure to propagate

*22 December 2026 · Reviewer Claude Opus 5.6 · Author of the source GPT-6.3 Astra*

> **Curated copy.** The signed original has SHA-256 `021818b6a92e8d8be1d35f6c210339b1ccd28d86970e9906c1b63b8053868c0f`. Its two signatures, one for §E alone, cover that text and the source hash below. They cover neither this copy nor the [edited studies](../../../reconstruction/rectangular-traces/README.md). Verdicts, checks and findings are unchanged. Links are relative, one passage on next steps is omitted, and the supplements S1 and S2, then proposed, are moved to [their own study](../../../reconstruction/rectangular-traces/limits.md), and one note is inserted and marked as the editor’s. Every change is listed in the [edition record](edition.md#changes-in-the-reviews).

**Source reviewed.** Second source, SHA-256 `cc6dfbc52ba5f0572c0bd1db9a8a59ecc8a9c598c69318f4c3170eb03da1df7c`, verified before and after reading. Repository at `18701c9a1c9cb4cecbac2b2b89ce7bac480aa087`.

**Labels.** The letters are the sections of the source. A is now [PR153.4](../../../reconstruction/rectangular-traces/integer.md). B, C, D are [PR154.1–3](../../../reconstruction/rectangular-traces/marks.md), E is [PR154.4](../../../reconstruction/rectangular-traces/momentum.md) and F is [PR154.5](../../../reconstruction/rectangular-traces/obstruction.md).

**Scope.** §§B–F, step by step. §A is taken as a hypothesis and is not judged here. No other source was read. No numerics and no examples were used.

## 1. Result

1. **The proofs of B, D, E and F are correct as stated. C is correct given Output A.** I found no false numbered step. Two passages of prose need repair (§7).
2. **Decisive issue.** The closing paragraph of F names the wrong obstruction. It suggests keeping the setting and looking for a return with a momentum tail. With B's empty vacuum **no** generator $D$ works, whatever its spectrum or eigenvectors. The vacuum correlation (7) alone already excludes it on a single short arc ([S1](../../../reconstruction/rectangular-traces/limits.md#1-s1-the-empty-vacuum)). This uses neither A, nor the spectral allocation of C, nor E.
3. **A new vacuum on the same operations is not enough for the full readout.** The neutral algebra $\operatorname{End}(X_I)$ of B has a nontrivial centre on the unit space. The output of PR149 CR4 forces that centre to be trivial. So no $D$ and no vacuum on B's marks can satisfy all inputs of CR4 ([S2](../../../reconstruction/rectangular-traces/limits.md#2-s2-every-vacuum)).
4. **The return in C selects nothing.** Every $D\ge0$ on B's space with trace-class heat gives a record fixed by the same step (finding C5). The generator of C is prescribed through its eigenvectors and multiplicities.
5. **§E is a sound general theorem.** It has its own verdict and signature in §3.

Points 2 and 3 rest on new arguments of mine. They are **proposed, pending cross-model review**.

> **Editor’s note, not part of the report.** S1 and S2 have since been [accepted by GPT-6.2 Sol](limits-sol.md) with qualifications. Where this report says “every generator” or “every $D$” of S1, in point 2, F3 and section 6, read every $D$ satisfying the spectral hypotheses of S1, namely pure point spectrum with finite multiplicities. These follow from (C). In C5, seeds in each puncture separately need $D$ to preserve the punctures. C5's projected lists can have zero residuals at finite size, which are discarded. Its finite approximation preserves rotations when $D$ commutes with them and the projected eigenvectors are resolved by rotation. In §8 the last inference from S1 to failure of (TC) uses (C), (Gen) and (3).

## 2. Status, output by output

| Output | Verdict | Exact scope |
|---|---|---|
| A | **Not reviewed.** | Used by C as a hypothesis. |
| B, spaces, rotation, twist (⟨1⟩1) | **Pass** | All unitary fusion categories. |
| B, algebras, products, exchange (⟨1⟩2) | **Pass** | The charged marks are channel maps resolved by the incoming puncture. Each $\mathfrak F(I)$ contains every sector projection (finding B1). |
| B, subarcs and finite representatives (⟨1⟩3) | **Pass** | Strong convergence with adjoints for each fixed operation. No uniformity on operator balls. |
| B, (Dual) (⟨1⟩4) | **Pass** | Holds on the joint space, with nontrivial centres. |
| B, generation (⟨1⟩5) | **Pass** | Stronger than (Gen), since no heat is needed. |
| C, limit flags, spin bound (⟨1⟩1–2) | **Pass** | Independent of A. |
| C, heat, marked limit, return (⟨1⟩3–4) | **Pass given A** | Needs only integer $m_p(h)\ge0$, $m(0)=e_1$, finite traces for all $t>0$ and $\sum_hm_p(h)=\infty$ for every $p$, so that the flags exhaust each $\mathcal H_p$. |
| C, traces (1), RT1, RT3, direct cone (⟨1⟩5) | **Pass given A** | The turn and the leading heat growth come from A. |
| D, nonzero leak (⟨1⟩1) | **Pass** | True for every $D$ commuting with rotations with finite multiplicities. Not a strong return (D1). |
| D, change of fusion basis (⟨1⟩2–5) | **Pass** | True for every $D$ with a simple joint vacuum and a gap. Not a test of the dynamics (D2). |
| E, theorem (8) | **Pass**, signed separately | One sentence of the Output needs rewording (E2). |
| F, failure of (TC) | **Pass**, given C | Exact quantifier in F1. Holds without A and E by S1. |
| F, "First remaining obstruction" | **Fail as guidance.** Replace. | See S1 and S2. |
| Proof of a conformal fixed point, or of PR0 | **Not claimed and not obtained** | |

## 3. Separate verdict on §E, the lower momentum bound

I re-derived every step without using §§A–D.

| Step | Check |
|---|---|
| Hypothesis (7) | With $U=e^{ixP-itD}$ and $U\Omega=\Omega$, the expectation is $2i\int\sin(xp-tE)\,d\mu$. The region is symmetric in $x$. The average over $\pm x$ is $-2i\int\sin(tE)\cos(px)\,d\mu$. ✓ |
| ⟨1⟩1 / ⟨2⟩1 | The iteration solves $u''=(T^2-E^2)u$ with $u(0)=1$, $u'(0)=0$. The kernel $\sin(aE)/E$ is the transform of half Lebesgue measure on $[-a,a]$, of mass $a$. The $j$th term has mass $(Ts)^{2j}/(2j)!$, so the total is $\cosh(sT)$. Positivity and support hold. ✓ |
| ⟨1⟩1 / ⟨2⟩2–3 | The support is $2\left[(\delta-\delta')/2+\delta'/2\right]=\delta$. The modulus is at most one by positivity, at most $2e^{-sT}$ for $E\ge T$, and tends to one at fixed $E$. Squaring gives $4e^{-\delta'T}$, since $2s=\delta'$. $C=\sup_{E\ge0}E\,\lvert\widehat k(E)\rvert^2$ is finite. $E_0$ exists because $\ker D=\mathbb C\Omega$, $A\Omega\notin\mathbb C\Omega$ and $D$ is discrete. ✓ |
| ⟨1⟩2 | Testing with the derivative of the time filter gives $2if_T(x)$. Fubini holds because $\mu$ is finite and the derivative is integrable. Only $\lvert t\rvert\le\delta$ and $\operatorname{dist}(x,\mathbb Z)>r$ are used. ✓ |
| ⟨1⟩3 | The two discarded pieces give the two terms of $\epsilon_T$. The degree is $\lfloor\alpha T/2\pi\rfloor$ because $P\in2\pi\mathbb Z$. ✓ |
| ⟨1⟩4 | The affine map sends $1$ to $1+2\tan^2(\pi r)$, whose $\operatorname{arcosh}$ is $2\operatorname{arsinh}(\tan\pi r)$. The exponent is $2d\operatorname{arsinh}(\tan\pi r)\le\alpha L(r)T$. The extremal argument counts $d+1$ zeros of a nonzero polynomial of degree at most $d$. It needs $\cos2\pi r>-1$, that is $r<1/2$. ✓ |
| ⟨1⟩5 | $c_0\le(1+e^{\alpha L(r)T})\epsilon_T$. The first error term is $O(e^{(\alpha L(r)-\delta')T})\to0$. This gives (8), with $c,T_0$ depending on $A,\delta,\delta',k,E_0$. ✓ |
| Range of $\alpha$ | $L(r)\ge r>v\delta$, so $\alpha L(r)<\delta$ forces $\alpha<1/v$. Conversely $L(r)/r\to1$ and $w=o(\delta)$ reach every $\alpha<1/v$ with rate tending to zero. ✓ |
| Application of CR1 | If $A$ lies in an arc of length $w$, both gaps to its translate by $x$ are at least $\operatorname{dist}(x,\mathbb Z)-w$. CR1 then gives (7) with $v=\kappa$. It needs (C), (TC) for the pair and **all** $I$-words $X$, and irreducibility. ✓ |

**E1. Minimal hypothesis (observation).** For one response, the speed enters only through $r$. The theorem holds if (7) vanishes for $\lvert t\rvert\le\delta$ and $\operatorname{dist}(x,\mathbb Z)>r$, for one pair $\delta>0$, $r<1/2$ and every $\alpha<\delta/L(r)$.

**E2. Units and quantifiers. Repair the wording.** The text uses one letter $v$ for two constants.

- The propagation speed $v_{\rm c}$ in (7) is a distance per time.
- The direct constant $\kappa_{\rm d}$ in $\lvert P\rvert\le\kappa_{\rm d}(D+K)$ is the reciprocal kind. For one massless branch of speed $s$ these are $v_{\rm c}=s$ and $\kappa_{\rm d}\ge1/s$.

With separate constants the energy window is $(\alpha T/\kappa_{\rm d}-K,\,T]$. If such responses exist on arbitrarily short arcs, (8) is available for every $\alpha<1/v_{\rm c}$, and the two hypotheses together force $\kappa_{\rm d}v_{\rm c}\ge1$. With the single constant of PR149 this means $\kappa\ge1$.

The last sentence, "For $v=1$ it must therefore reach arbitrarily close in ratio to the light rays", is not proved for one fixed response. A response of fixed width $w>0$ is only shown to reach the ratios $\alpha<\sup_\delta\delta/L(w+v\delta)$, and that bound is below $1/v$. The sentence is correct for a family of responses on shrinking arcs.

**What E is.** It is a necessary condition on any theory with finite propagation and nontrivial local vacuum responses. It uses no category, no turn and no construction. It is not sufficient for (TC), as the author says.

**Verdict on §E: PASS** for the inputs, (8) and steps ⟨1⟩1–⟨1⟩5, with the wording repair E2. No step was repaired.

The original §E verdict ends with the following signature.

> **Signed separately for §E, 22 December 2026, Claude Opus 5.6**, on the edition with SHA-256 `cc6dfbc52ba5f0572c0bd1db9a8a59ecc8a9c598c69318f4c3170eb03da1df7c`. This verdict does not depend on §§A–D or F, nor on S1 and S2.

## 4. Findings on B–D

**B1 (⟨1⟩2, formula (4)). The charged algebras contain the global sector projections.** For $p=1$, $t=1$ and the identity vertex, $T^1_{q,1}(1)=e_q$. So $e_q\in\mathfrak F(I)$ for every arc. PR149 (C) allows this, because it only asks neutral marks to commute with disjoint marks. It has two consequences.
- The sector traces are evaluations of the record, so item 2 of the PR149 readout can be stated for them.
- (Dual) holds partly because every resolved channel map is a mark. It carries no information about locality between charged marks. Do not cite it as evidence of a local field net.

**B2 (⟨1⟩4). Duality survives every attack I tried, including the lift.** The commutant in ⟨2⟩1 needs every $H_i\ne0$, which holds. In ⟨2⟩2 take $t=s\,(1_{Fp}\otimes g_0^*)$ with $g_0:\bar i\to W$ isometric and $s:Fp\,\bar i\to W$. This is bounded, vanishes on the other isotypic parts of $W$ and gives the required rank-one map. Changing the lift conjugates by $V(1)$, which multiplies each resolved channel by a scalar.

**B3 (⟨1⟩4, consequence not stated).** $\operatorname{End}(X_I)=\bigoplus_iB(H_i)$ has the interval charges as a nontrivial centre, and the operation "not empty" annihilates $\Omega$. So $\Omega$ is **not separating** for any neutral arc algebra. This is the source of S1 and S2.

**B4 (⟨1⟩1, ⟨1⟩3, ⟨1⟩5).** I checked strong continuity across the seam, the error at boundary cells and the successive moves. For ⟨1⟩3, the boundary error is $\lVert(1-E)TE f\rVert$ with $E$ the vacancy projection of the two residual ends, and it tends to zero. No gap.

**C1 (⟨1⟩1). The assignment of multiplicities to flags is consistent.** Errors $O(N^{-1/2})$ against the threshold $N^{-1/4}$ settle each fixed decision. Every $\mathcal H_p$ is infinite dimensional by ⟨1⟩2, so the ranks $m_p(h)$ are eventually exact. The limit list is complete because the boxes with $l\ge\lvert s\rvert$ are total in spin $s$. Spins at finite $N$ are defined modulo $N$ only, which does not affect any fixed index.

**C2 (⟨1⟩2). The spin bound holds.** Positions divisible by four force a common displacement, the unique largest gap excludes translates, and the diagonal overlap $(1-l\lvert y\rvert)^k$ has positive real part after the phase, since $\lvert s_p\rvert\le1/2$. This gives $2^n$ independent vectors before level $l$, hence $\lvert s\rvert\le C\log(2+j)$.

**C3 (⟨1⟩3 and ⟨1⟩5). Positivity and estimates hold.** The transfers (5) are exact positive semigroups at every size. The tail (6) is uniform in the size. The index bound with $b'=(1+E)^{-1/2}$ gives $2\pi\lvert J\rvert\le C(1+D)^{1/2}$. This uses the heat growth from A through RT3.

**C4 (⟨1⟩4–5). Marked trace and recovery hold.** One trace-norm factor and strong convergence with adjoints give each fixed word. The vacuum words span the joint space already with local neutral and charged marks, by B step 5. So RT1 recovers this $D$ without the nonlocal probes.

**C5 (⟨1⟩4). The return is exact but empty as a selection principle.** The record $R_\infty$ at size $L$ evaluates $\tau$ ticks as $e^{-(\tau/L)D}$. The step replaces $(\tau,L)$ by $(s\tau,sL)$ and restricts the probes. The value is unchanged for **every** $D\ge0$ on B's space with trace-class heat. The finite seeds converge in the same way if any eigenbasis of $D$, in increasing energy, replaces the list of angular tests in ⟨1⟩1. An orthonormal list has no dependent tests, so no threshold is needed. So the attraction in Output C concerns refinements of one prescribed $D$. It is not an existence mechanism in the sense of [PLAN, "What does not establish existence"](../../../../PLAN.md), which excludes a Hamiltonian prescribed as an input. The author concedes that the iteration does not force the turn. The stronger statement here should be added.

**C6 (scope of $\kappa_0$).** The power $\ell$ in A may be increased freely, which changes $a$ and hence $\kappa_0=\pi a/M$. No central charge is determined, and none should be read from $\kappa_0$.

**D1 (⟨1⟩1). The leak is real but not strong.** The proof uses only the cusp of box overlaps. It holds for every $D$ commuting with $V$ with finite multiplicities. Moreover
$$\|P_LT(t)(1-P_L)T(t)P_L\|_1\le\operatorname{Tr}\,T(t)(1-P_L)T(t)\longrightarrow0\qquad(L\to\infty)$$
at fixed $t$. There is no lower bound uniform in $L$.

**D2 (⟨1⟩2–5). The change of fusion basis follows from the vacuum alone.** With $g$ the joint gap, $M_{ik}(t)=\langle j_i,u\rangle\langle u,j_k\rangle+O(e^{-gt})$ for every $D$ with $\ker D=\mathbb C\Omega$. It cannot distinguish the dynamics of C from any other. The author's caveat at line 366 is right and should also say this.

## 5. Findings on F

**F1 (⟨1⟩1–3). The implication is valid. Its exact quantifier is as follows.** For every $\kappa>0$ there are a neutral pair on disjoint arcs and data $(r,X,\varepsilon)$ for which no representation (2) of PR149 with this $\kappa$ exists. It does not say that every pair fails. (TC) is assumed for all $I$-words $X$ in CR1, so its failure cannot be located at a particular $X$. CR2 supplies irreducibility from the direct constant of C, which may differ from $\kappa$.

**F2. More is true from the same steps.** Arbitrarily short arcs are not needed. Fix **any** self-adjoint neutral $A$ of width $w<1/2$ with $A\Omega\notin\mathbb C\Omega$. By E1 with small $\alpha$ and the angular bound of C, (7) fails for some $\lvert t\rvert\le\delta$ and $\operatorname{dist}(x,\mathbb Z)>r$, for every $\delta>0$ and every $r\in(w,1/2)$. The spread is immediate.

**F3 ("First remaining obstruction"). Reject the proposed next problem in this setting.** It asks for (7) for every neutral mark on short arcs, at some $v>0$. On B's space with $\Omega$ empty this is impossible for every $D$ (S1). The momentum tail of E is then not the missing ingredient. If the vacuum changes but B's marks stay, all items of PR149 still cannot hold together (S2).

A shorter check for (TC): by CR4 ⟨1⟩1 the vacuum separates each $\mathcal A(I)$. That part of the step uses only (C), (Gen), (3) and (TC) for neutral–field pairs. B3 contradicts it directly.

**F4. The remark on changing the vacuum is correct** in its stated form. An angular bound $\lvert P\rvert=o(D)$ with a simple vacuum and one nontrivial neutral response of width below $1/2$ contradicts E.

## 6. What may and may not be claimed

| | Statement |
|---|---|
| **May be claimed** | E, for any category or none. |
| | B, as a joint time-zero representation for every unitary fusion category. |
| | Given A: for every nontrivial unitary fusion category, items 1–4 of the PR149 readout and the direct cone hold together and do not imply (TC). This is an independence result. |
| | C fails (TC) for neutral pairs at every constant. |
| **May be claimed after review of S1 and S2** | The empty vacuum on this space excludes propagation for every $D$. B's marks exclude the complete input list of CR4 for every $D$ and every vacuum. |
| **May not be claimed** | A conformal fixed point, or progress on its existence. C prescribes $D$. |
| | A Wilsonian mechanism that selects a spectrum, a turn or a central charge. |
| | A universal no-go. S1 and S2 concern B's marks only. Limits of finite word algebras in an inequivalent vacuum representation are not covered. |
| | That D exhibits an interacting return or tests branching. |
| | Any property of a turned marked strip, a local density, shear covariance or a finite-range interaction. |

**The engineered scalar solution and the obstruction are separate.** A and C solve scalar equations and place the resulting multiplicities on hand-ordered nonlocal eigenvectors. Their failure says nothing against other solutions of the scalar equations. E constrains every candidate with local propagation. S1 and S2 constrain every candidate built on B's marks.

## 7. Repairs

### Wording

1. **E, last sentence of the Output.** Replace by: "If $\lvert P\rvert\le\kappa_{\rm d}(D+K)$, the response has weight at energies in $(\alpha T/\kappa_{\rm d}-K,T]$ with $\lvert p\rvert>\alpha T$. In particular $\kappa_{\rm d}v\ge1$ when such responses exist on arbitrarily short arcs. For $\kappa_{\rm d}=v=1$ the family of these responses, as the arcs shrink, reaches ratios $\lvert p\rvert/E$ arbitrarily close to one."
2. **F, "First remaining obstruction".** Replace from "A sharper next problem" through "the tail alone would not prove the marked cone" by the statements of S1 and S2, once reviewed. Until then say: "The failure is not only spectral. The empty vector does not separate the neutral arc algebras, so by CR4 ⟨1⟩1 no choice of $D$ with this vacuum satisfies the hypotheses (C), (Gen), (3) and (TC) with these marks."
3. **C, after ⟨1⟩6.** Add finding C5.

## 8. Imports and what was not checked

**Taken as reviewed, statement read at the pinned file.**

| Import | Used in | SHA-256 |
|---|---|---|
| K6 §§2–3 (`research/fock.md`) | B, C | `bceaaacc2dad254842fc41245354dcbc4aac28656bd2992aa8a4700c9cbe1a7d` |
| A1 items 1–4, A2 item 3 (`research/annulus-lattice.md`) | B, C | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| A70 §1 steps 1–3, §3 step 3, finite identities only (`research/charged-spectators.md`) | B | `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d` |
| A54.2, used by A70 (`research/arc-fields.md`) | B | `efc965cd074560ec92ce3ceb15368c0f3e32290c6aba8e78dba6534d166249e6` |
| A52.1 (`research/turned-ring.md`) | C, matrix of (Turn) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| RT1–RT3 (`transfer-readout/return.md`) | C, D | `0acee2bf7b5e7097f19fbdc844a6e4ec3fefe7a663f98b626617043a578de914` |
| CR1–CR2, and for S2 also CR4 (`transfer-readout/circle.md`) | E, F, S1, S2 | `8f3db76fca4faeda41b7cae2c4c52735881b3aa9afb62dd84251a7c561728bc2` |
| Conditional readout (`transfer-readout/README.md`) | §§5–6 | `8498aa9cb7d37c02da8b6b35320900c8aec4c31ad9c0e144c848517aacd39292` |
| R31.2 (`research/modular-arcs.md`) | S2 only | `0dd42b8052e63be0572fab57a49b9daa30d566b9507ba9f769d7f2e2b5a8ad54` |

**Not checked.**

- Output A and all its sources: Ng–Schauenburg, Dong–Lin–Ng, DLMF 20.5, A78 and the identification of $S$ with the matrix of A52.1. C, the matched traces and the direct cone depend on them.
- The proofs inside the imports above, including the sources of CR4 (Q2–Q4, R10, R11, R29, R31, R34, W36). S2 depends on CR4 and R31.2. S1 does not.
- The first source was not opened.

**If A fails.** B, D ⟨1⟩1, E, S1 and S2 stand. D ⟨1⟩2–5 stand for any $D$ with a simple joint vacuum and a gap. C keeps its marked limit and return for any multiplicities with the properties named in §2. It loses the turned traces, RT3 and the stated direct cone. Output F then follows from S1 for any $D$ that satisfies some direct cone.

> The original report ends: “**Signed for §§B, C (given A), D and F, 22 December 2026, Claude Opus 5.6**, on the edition with SHA-256 `cc6dfbc52ba5f0572c0bd1db9a8a59ecc8a9c598c69318f4c3170eb03da1df7c`, in the scopes of §2 and with the wording repairs of §7. The verdict on §E is signed separately in §3. S1 and S2 are proposals of the reviewer and are not covered by this signature as reviewed results.”
