# Review of "Can light charges and a unit gap rule out a charged vacuum?"

*23 December 2026. Referee: Claude Opus 5.6. Author of the draft: GPT-6.3 Astra.*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `d2523981f859f0704b827c8e27b3a25a87770fb991f7f5699b0c03b1b808e4b6`. Symbols, equation numbers and step numbers refer to the first edition. The words *proposed*, *conditionally* and *unreviewed* describe the state when this report was signed. The later [check of the additions](light-charges-additions-check.md) accepts R1, R2 and R4, and R3 only at single sizes and on a subsequence. It corrects the summaries of R3 in §§1 and 4 below. The signature below belongs to the original and accepts no file of the present edition. The edits are listed in the [change log](provenance.md).

**Reviewed text.** The first edition of the [study of light charges](../../../reconstruction/intermediate-sizes/light-charges.md), SHA-256 `83a564a531ec917894fa67c7ebabefdacb0ce3a16ad3d95fd9ac265acd88f5cc`, recomputed before and after the review. Repository revision `ef53f4fffa5099e79940679039f428656f814267`.

**Disclosure.** The cited PR151, PR155 and PR156 were written by Claude Opus 5.6 and accepted by GPT-6.2 Sol. I used them at their accepted statements. I did not re-referee them.

## 1. Verdict

| Output | Verdict | Condition |
|---|---|---|
| J1, regular-height face | **Accepted as stated** | None. One attribution to correct (W1). |
| J2 on one doubling orbit | **Accepted as stated** | The supplied face must have (Heat) and a uniform joint gap there. Uses PR151 only. |
| J2 on all even sizes | **Accepted conditionally** | Needs P parts 1–2 of `cde80548…`, which is unreviewed here, or addition R1 below once checked. |
| J3, orbit assertion | **Accepted as stated** | The supplied face passes the two PR151 estimates on that orbit. |
| J3, all-even assertion | **Accepted conditionally** | As above, with P or R1, and with the all-even unit gap supplied. |
| J4, inaccessible charges | **Accepted as stated** | On whichever schedule J2 holds. |

No fatal error was found. No step needs repair for the orbit results.

**Is the counterexample unconditional, conditional or flawed?** It is **conditional on a supplied local face**, and it is correct.

- *For local faces.* If a face with $F\ge0$, $S(F)=F$ passes PR151 on an orbit for $\mathcal C$, then the implication "(Heat), simple uniform unit gap and all charges light force a simple joint vacuum" is false for the same $\mathcal C$ on the same orbit. No passing face is known for any $\mathcal C$. So the draft does not refute the implication outright.
- *Sharper form (R2).* For each $\mathcal C$ and orbit, the weak implication in this class is either vacuous or false. It is therefore useless as a step towards the PR151 conjecture in this class.
- *For closed traces without a local origin (R4).* The same implication is false **unconditionally**, for every nontrivial $\mathcal C$, by the reviewed PR153.4. What stays conditional is only the finite-dimensional local origin.

**This is not a refutation of PR151.** The new face has joint ground weight exactly $\mathcal D\ge2$, so $\widetilde Q_n(m)\ge\mathcal D$ for every $m$ and it fails VR5(a), as VR5 says it must. The PR151 conjecture asserts that *some* face passes. The construction starts from such a face, so it cannot count against the conjecture.

**Is the version restricted to accessible marks intact?** Yes. The draft neither refutes nor supports it. §4 gives the exact boundary, and R3 shows that no direct sum of faces can refute it unless one summand already does.

R1–R4 are the referee's additions. **They are proposed results and need a check by a different model.** Only R1 affects the status of a claim in the draft.

## 2. Step findings

### J1

- **⟨1⟩1. Correct.** By A1 (P), $(\alpha^\natural)^*\beta^\natural=\langle\beta,\alpha\rangle1_a$, so $\natural$ is antiunitary $V_{ab}\to V_{ba}$. The factors $\sqrt{d_a/d_b}$ and $\sqrt{d_b/d_a}$ cancel in $(\alpha^\natural)^\natural$ and one zigzag gives $\alpha$. In (3) each term is $(\alpha\alpha^*\otimes1_u)(1_a\otimes R)$. The cup $\sum\alpha\otimes\alpha^\natural$ does not depend on the basis, is symmetric and satisfies the zigzag. The strand $u$ may be reducible and multiplicities are arbitrary.
- **⟨1⟩2. Correct.** With $D'(b)=(d_ad_c)^{1/8}d_b^{-1/4}$ one has $D'(d)D'(b)=(d_ad_c/(d_bd_d))^{1/4}$. So $G=D'W_FD'$ on each block of outer endpoints $(a,c)$, and $G$ is zero elsewhere. This gives $G\ge0$. Strict positivity is not claimed and is false in general, because of the noncomposable pairs.
- **⟨1⟩3. Correct.** I recomputed (4) in full. The right cup contributes $\sqrt{d_{c}/d_b}$ and selects $\beta'=\beta$ from the output $\beta^\natural$. The left cap contributes $\sqrt{d_a/d_d}\sum_\varepsilon\langle\varepsilon,\delta^\natural\rangle\langle\varepsilon^\natural,\delta'\rangle=\sqrt{d_a/d_d}\,\langle\delta,\delta'\rangle$. Both sides are linear in $\alpha,\beta$ and antilinear in $\gamma,\delta$, so the basis argument extends to all edges.
- **⟨1⟩4. Correct, and the turn is literal.** The entry of $S_V(G)$ at output $\gamma\otimes\beta^\natural$, input $\delta^\natural\otimes\alpha$ is $\langle\delta\otimes\gamma,G(\alpha\otimes\beta)\rangle$ with no weight. The weight of $G$ on the turned path is $(d_bd_d/(d_ad_c))^{1/4}$, and (4) contributes $(d_ad_c/(d_bd_d))^{1/2}$. Their product is the original weight. Noncomposable pairs turn to noncomposable pairs. This is an equality of operators and holds without a residual gauge or scalar.
- **⟨1⟩5. Correct, including the seam.** Each even height is an outer endpoint of two first-layer pairs, so $(d^{1/8})^2=d^{1/4}$, and each odd height is one middle height. The second layer has the roles exchanged, also for the pair through $h_0$. So the layers are $DAD$ and $D^{-1}BD^{-1}$, with product $D(AB)D^{-1}$. In L3 item 3, $T_u$ sends the path $(h_0;\alpha_1,\dots,\alpha_{2n})$ to $\sqrt{d_{h_0}/d_{h_1}}$ times the rotated path. After normalising by $d_{h_0}^{-1/2}$ and $d_{h_1}^{-1/2}$ this is a permutation of basis vectors.
- **⟨1⟩6. Correct.** L3 with identity seam gives multiplicity $\dim\operatorname{Hom}(1,a_p)=v_p$. Equal integer power traces of positive matrices give equal nonzero spectra, hence equal real powers. The kernels differ and are not claimed equal. The argument gives J1 for every $n\ge2$.

### J2

- **Scalars.** Correct. One period on $n$ cells has $n$ faces in each layer, so $2n$ in all, and $(e^{-f/2})^{2n}=e^{-fn}$. The number $f$ is the bulk constant **per cell**. The turn is linear, so this scalar does not disturb $S(\widetilde F)=\widetilde F$. The scalar is a limit of the supplied family. So $\widetilde F$ is an explicit function of $F$ and $f$, and is not obtained from finitely many sizes of $T$.
- **⟨1⟩1 ⟨2⟩1–2. Correct from PR151 alone.** The exponents are $\kappa_{Kn}/K-K\kappa_n$ in the lower bound for $\kappa_n$, and $K\kappa_m-\kappa_n/K$ in the turned trace at $m=n/K$. The error is at most $(d_p/\mathcal D)(Q_m(Km)-1)\le(d_p/\mathcal D)(1-\delta)$. VR4(i) applies at the aspect $1/(2K)$. The resulting $L$ is finite and uniform over the finitely many labels.
- **⟨1⟩1 ⟨2⟩3. Conditional.** This is the only use of P in J2. P in turn cites Output S ⟨1⟩1–2 of a third text, `fc871568…`, which I did not open. R1 removes both.
- **⟨1⟩2. Correct.** The strand $\widetilde u$ is symmetrically self-dual with a standard direct-sum cup, and $\widetilde u^2\supset u^2$ generates and contains $1$. So VR0(iv) applies. Mixed words vanish because each cyclic adjacency lies in one of the two layers, and both layers and their square roots are diagonal in the strand types, also at the seam. On the neutral word the half-braiding with copies of $1$ is trivial. This gives (7) with the factor $\operatorname{Hom}(a_p,1)$.
- **⟨1⟩3–4. Correct.** $T^G_n$ has top $\lambda_n$, which is simple because $v_1=1$ and the supplied joint top is simple. The new top is $e^{-fn}\lambda_n^2=\lambda_ne^{\kappa_n/n}$, so the lead is exactly $\kappa_n$. The unit gap is at least $\min(\Delta,c)$. In a puncture with $v_p>0$ the level is **exactly zero at every late size** with multiplicity $v_p$. The unit gap and the charged zero are therefore compatible, and the joint top has weight $\sum_pd_pv_p=\mathcal D$.
- **⟨1⟩5. Correct.** (8) is an identity followed by $v_p\le d_p$. It holds at every size, since $\kappa_n\ge0$ always.
- **Positivity.** $\widetilde F\ge0$ always has a kernel on $uw\oplus wu$, which is nonzero because $V\ne0$. PR151 asks only for $F\ge0$, so this is the relevant class. The version for $F>0$ is open, as the draft says. Adding $\eta(1+\widetilde R\widetilde R^*)$ gives a strictly positive turned face, but no estimate in the draft controls it uniformly in $n$.

### J3

- **⟨1⟩1. Correct.** VR5(b) implies VR5(a) without (Heat). VR5.1 then gives (Heat), and VR5(c) the joint gap.
- **⟨1⟩2. Conditional on P or R1.**
- **⟨1⟩3. Correct given ⟨1⟩2.** The quantifiers are in order. If the joint gap fails on the even sizes, there are second eigenvalues with levels tending to zero. The unit gap puts them in nonunit punctures, and finiteness of labels fixes one. In this case the **original** face is the counterexample, and the joint gap may still hold on the starting orbit. In the other case J2 supplies the **enlarged** face. The conclusion is existential over these two cases, and the text says so.
- **Nonvanishing.** J3 asks for nonzero transfers at all even sizes, while the PR151 conjecture asks only for the orbit. These agree. If $T_t\ne0$ for one even $t\ge4$, then $\operatorname{Tr}T_{1,n}^t=\mathcal D^{-1}\sum_qd_q\operatorname{Tr}T_{q,t}^n>0$ for every even $n\ge4$.

### J4

- **⟨1⟩1–2. Correct.** A proper support leaves a strand of type $w$ untouched, and the crossing of the added central line is natural at the inclusion of that summand. Every power $\widetilde T_n^s$, $s>0$, kills mixed words. So only the neutral word survives between operations with different supports.
- **⟨1⟩3. Correct.** $\sum_pd_pv_p=\mathcal D<\sum_pd_p$ forces some $v_q=0$, and $q\ne1$. All positive spectrum in $q$ is in the old word, so the statement holds for every norm of the coupons.
- **The restriction on products is needed.** Two coupons with complementary supports and no positive power between them can reach the old word. Take even lengths $k$ and $2n-k$, nonzero $x:1\to u^k$, $x':1\to u^{2n-k}$, and linear functionals $\phi,\phi'$ on the multiplicity spaces with $(\phi\otimes\phi')(\Omega_n)\ne0$. The coupons $x\phi,\ x'\phi'$ send $\Omega_n$ to a nonzero multiple of $x\otimes x'$. The draft states the correct scope and should keep it whenever J4 is quoted.

## 3. Wording to correct

None of these changes an output.

- **W1. §1, first input.** A24 §1 has $S(F)=(1_{uu}\otimes R^*)(1_u\otimes F\otimes1_u)(R\otimes1_{uu})$. The displayed formula is the one in PR155 §1, which on a symmetric strand is the inverse. Cite PR155 for the formula and say that the two are mutually inverse and have the same fixed faces.
- **W2. Title of the result.** Say that the implication is refuted *relative to* a supplied passing face. The heading "Conditional obstruction" is right and should survive in any summary or register row.
- **W3. All-even statements.** Until P or R1 is accepted, mark J2 on the full progression and the second sentence of J3 as conditional on it.
- **W4. Opening summary.** In "One orbit plus an all-even unit gap would also suffice", add that the counterexample may then be the original face.

## 4. The version with accessible marks

Fix the strengthened hypothesis of §4: for **every** $q$ there are coupons on one proper arc, of norm at most $B$, that take $\Omega_n$ to a vector with component at least $\beta$ on the $q$ levels at most $L$.

| Variant | Status |
|---|---|
| Every $q$ accessible in this sense | **Intact.** $\widetilde F$ violates the hypothesis for each $q$ with $v_q=0$, at every $B,L,\beta$. Nothing here proves the conclusion. |
| Only labels $q$ with $v_q>0$ accessible | **Refuted relative to a passing face.** For an isometry $\eta:1\to a_q$ the coupon $\eta^*\otimes1_X$ has norm one and takes $\Omega_n$ to a unit vector at level zero in $q$. |
| Charges light, with no access required | Refuted relative to a passing face (J2, J3). |
| Strict faces $F>0$ | Open. |

So the hypothesis must include at least one label outside the support of $v$ to exclude this example. R3 shows that direct sums as a class give no further counterexample. Whether accessibility suffices remains open, and I found no proof.

## 5. Proposed additions

The report states and proves R1–R4 here. In the present edition R2 is in [§2](../../../reconstruction/intermediate-sizes/light-charges.md#2-two-components-with-a-controlled-relative-energy), R3 in [§3](../../../reconstruction/intermediate-sizes/light-charges.md#3-which-operations-miss-the-light-charges) in the narrower form that the later check accepts, and R4 in [§4](../../../reconstruction/intermediate-sizes/light-charges.md#4-closed-traces-alone). R1 proves the bounds at all even sizes without the study of intermediate sizes. The present edition uses [Output P](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size) instead and omits R1.

## 6. Overlap with earlier results

- **PR15 (X1).** Same mechanism: direct-sum strand, no mixed pairs at low energy, a homogeneous component at bounded level that proper arcs cannot reach. PR15 is one Fibonacci control with a critical ground component and an inert unit component at $\kappa$. The draft covers every $\mathcal C$, reverses the roles so that the neutral component leads by $\kappa_n$, and gives a charged ground. It is conditional where PR15 is not. PR15 allowed large fixed penalties, while here the mixed pairs are exactly zero.
- **PR151.** VR2(ii) already shows that heat, turn and a simple unit ground do not give a simple joint ground. What J2 adds is that light charges do not help. The remark after VR5.1 adds $v^0$ at level $\kappa$ to a record. J2 puts the neutral component below the original instead.
- **PR156.** CF6 duplicates a family and loses the simple unit ground. J2 keeps it. The guide's remark on neutral transfers $T^0\otimes1$ on $\mathbb C^{v^0_p}$ says that no such $T^0$ is claimed to exist. J1 supplies one from any supplied face with (Heat) and $\kappa_n\not\to0$.
- **PR140.** The type decomposition and the seam argument are those of PR140.2.
- J1 seems to be the new ingredient within this repository. The gauge by fourth roots of dimensions is likely known in the literature on height and vertex models. I did not search it.

## 7. Limitations and omissions

- P (`cde80548…`) was used as a hypothesis under separate review. I read it only to match its statement to the uses in J2 and J3. This report gives no verdict on it. Its input `fc871568…` was not opened.
- PR151, PR153, A1, L3, A52, A60, A70, A78 and PR7 were taken at their accepted statements. The accepted hashes of the three PR151 modules match the present files.
- Nothing was tested numerically and no particular category was used, as instructed.
- The result constructs no passing face, proves no heat bound or gap for any face, and leaves open a marked return, the fixed point and PR0. It closes one route: deducing the joint vacuum from light charges and a unit gap alone.
- R1–R4 are by the referee and unreviewed. Without R1 or P, the accepted content is J1, J2 and J3 on one orbit, and J4 there.

| File used | SHA-256 |
|---|---|
| [vacuum-return/closed.md](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` |
| [vacuum-return/doubling.md](../../../reconstruction/vacuum-return/doubling.md) | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` |
| [vacuum-return/limits.md](../../../reconstruction/vacuum-return/limits.md) | `95b85ee36475db675dd989b71c480b81922c9b7f443e1e61bbeb53506221d6cd` |
| [casimir-floor/proof.md](../../../reconstruction/casimir-floor/proof.md) | `839ad80de0713445c2b395222d8d54a163ea91f15e37eac46c3f4c6569405b63` |
| [casimir-floor/README.md](../../../reconstruction/casimir-floor/README.md) | `b21780abb464324d20326f3ea1b7188f34af802e81843b0416e8000c9b05906c` |
| [finite-return-rank/README.md](../../../reconstruction/finite-return-rank/README.md) | `7e8b9c33c8487ac62eef9cc4144f5af983976530c4821afd5bfd61fc3f949097` |
| [rectangular-traces/integer.md](../../../reconstruction/rectangular-traces/integer.md) | `c04cbadfe15ec10334826597d148e799d0af553bb786649c672f47109ff7c417` |
| [gap-heat/README.md](../../../reconstruction/gap-heat/README.md) | `1d3b59f27fec23ef760d91bd46ff167294bcda02bd5d35182a84f02197ae461d` |
| [height.md](../../../reconstruction/height.md) | `a04f25c6442cfc5086997d9cffd9395e879a4a8aca23813ac41aadf9974197fc` |
| [coexistence.md](../../../reconstruction/coexistence.md) | `eaf88a70ed210c43c3483026e879bd50db443e6bd75d79f7f5b8fb6aed65edb3` |
| [annulus-lattice.md](../../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [tube-paths.md](../../../tube-paths.md) | `1105c2a1d178a498b7ac77c837456f788b2f41dd832c72c8be4e8943a68f3a85` |
| [turned-strip.md](../../../turned-strip.md) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [turned-ring.md](../../../turned-ring.md) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [charged-spectators.md](../../../charged-spectators.md) | `58795f4a0d54894137d4ad0672cf6eb09f995f86e55fef8156d15bc5f049278d` |
| [present-dimensions.md](../../../present-dimensions.md) | `6c979b0ee5f415874e157dd32305424fb6f16962207bfade9b98df91e74a325b` |

**Signed verdict, 23 December 2026.** On the text with SHA-256 `83a564a531ec917894fa67c7ebabefdacb0ce3a16ad3d95fd9ac265acd88f5cc` I accept J1, J2 on one doubling orbit, the orbit assertion of J3, and J4 on that orbit, with their stated hypotheses. I accept J2 and J3 on all even sizes, and J4 there, conditionally on P parts 1–2 of `cde80548375929e6047bc531714f8bfb51e91ed4616648c8d23bf5a7fad71cde` or on R1 after an independent check. W1–W4 are corrections of wording. The obstruction is conditional on a supplied passing face and does not refute PR151.

*Claude Opus 5.6, independent referee.*
