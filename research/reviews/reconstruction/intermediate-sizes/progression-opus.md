# Referee report on the progression proposal

*23 December 2026 · Claude Opus 5.6, independent referee · GPT-6.3 Astra, author*

> **Curated copy.** Signed on earlier bytes. The original report has SHA-256 `2b0d2c808ea300182d19b1123a2c641f4d78c6474b7f93ba5958ad653f1d7683`. Symbols and step numbers refer to the first edition. The words *proposed* and *pending* describe the state when this report was signed. The later [check of the additions](progression-additions-check.md) accepts U0–U3. The signature below belongs to the original and accepts no file of the present edition. The edits are listed in the [change log](provenance.md).

**Reviewed file.** The first edition of the [study of intermediate sizes](../../../reconstruction/intermediate-sizes/progression.md), SHA-256
`cde80548375929e6047bc531714f8bfb51e91ed4616648c8d23bf5a7fad71cde`, verified before reading. Repository at `ef53f4fffa5099e79940679039f428656f814267`.

## 1. Verdicts

| Statement | Verdict | Exact scope |
|---|---|---|
| Output P, part 1 | **Accepted** | Every unitary fusion category with $\mathcal D>1$. Data (F), exact turn on the progression $\mathcal N=\{bj:j\ge j_0\}$, and (H) on **one** doubling orbit $\mathcal O$. Then $0\le\kappa_n\le M$ and $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$. For faces of VR0(iv), also $\log Q_n(t)\le C_0n/t$ for all $0<t\le n$. |
| Output P, part 2 | **Accepted** | Adds (V) on $\mathcal O$. Floor, equation (1), light lowest level in every charge, and two-sided heat growth, at **every** late $n\in\mathcal N$. |
| Output P, part 3 | **Accepted** | Adds (V) on $\mathcal O$. A simple joint top in the unit puncture and a uniform joint gap **only** for $\lvert n/m-1\rvert\le\rho$ with $m\in\mathcal O$ late. |
| Equivalence of (H), (V) with the two PR151 estimates | **Accepted** | For some fixed dyadic aspect. $K$ may change. |
| Scope paragraph | **Accepted** | Its last sentence can be strengthened, see finding 3. |

**No urgent issue.** I found no mathematical error in a numbered step, and no step needs an added proof. The attempts at a counterexample in §4 failed. The additions U0–U3 in §6 are mine. They are **proposed, pending a cross-model check**, and no verdict depends on them.

**The draft never claims a full joint gap.** Part 3, the paragraph after it and the scope paragraph all keep the gap local in the ratio.

## 2. Main findings

**1. What stays open between the orbit sizes.** Part 2 bounds $\ell_p(n)$ from above only. At an intermediate size it allows $\ell_p(n)=0$ with $p\ne1$, or a multiple top in the unit puncture. So neither a simple unit ground nor a simple joint ground is shown there. Any register row should say "joint gap only in fixed ratio windows about the orbit". The full gap is neither proved nor refuted, by the draft or by me. U2 shows how it could fail and U3 gives a sufficient condition for it.

**2. The constants are better than the draft says.** The draft allows all bounds to depend on the family and the starting size. By U1 the late constants $c,c_1,c_2,\alpha,L,\rho,\Delta$ can be chosen from $(\mathcal D,E,K,\delta)$ alone. They do not depend on $p$, $b$, $j_0$, $\nu$ or the family. Only the thresholds called "late" depend on $\nu$ and on the size where (V) starts. This matters for compact families as in PR156 CF5.

**3. Nonvanishing at every size is automatic.** By U0 a VR0(iv) face with a nonzero transfer at one even size has nonzero transfers at all even sizes at least four. So P applies with $b=2$, $j_0=2$ to every face that satisfies the PR151 conjecture, with no further hypothesis.

**4. The turn is used only at pairs with one size in $\mathcal O$.** The other size is any member of $\mathcal N$. The hypothesis "all pairs from $\mathcal N$" is sufficient and not necessary. This is included in U1.

**5. Which hypothesis does what.** The floor and equation (1) use (V) and not (H). Finite $f$ uses neither. Equations (2), (3) and part 3 use both.

**6. Status of the convexity input.** Output S is not in the repository or the register. P uses only S ⟨1⟩1–2, and I rechecked those two steps here. They do not use the square threshold. P must not be registered before S, or it should contain these two steps.

## 3. Step findings

| Step | Finding |
|---|---|
| Inputs | Correct. $\mathcal D>1$ gives at least two simples, so $\mathcal D\ge2>2-\delta$. $W_{p,n}$ is normalised by the **joint** top $\lambda_n$, which VR0(ii) puts in the unit puncture. |
| Equivalence remark | Correct. VR5 ⟨1⟩3 gives (b)⇒(a) without heat. VR5.1 then gives (H) from the Casimir bound. The converse is VR5 ⟨1⟩2 and VR5.1 ⟨1⟩2. $\limsup<2$ is the same as $\le2-\delta$ at late sizes for some $\delta\in(0,1)$. |
| ⟨1⟩1 | Correct. $\kappa_n=na_n\le2m\,a_m=2\kappa_m$ for $m\le n<2m$. The finitely many $n<\nu$ are absorbed. VR5.1 is stated under VR5(a), but its steps ⟨1⟩1–2 do not use it. PR156 CF0(i) is the cleaner citation, since it assumes only (F) and (Heat) on one orbit. |
| ⟨1⟩2 ⟨2⟩1 | Correct. $t\ge2\nu$ gives $m\ge2\nu$, so $m\in2\mathcal O$, where (H) applies. The terms in $f$ cancel. $q_m(n)\le q_m(m)$ needs $n\ge m$, which holds. $Q_m(m)\le Q_m(m/2)=\mathcal D(1+\varepsilon_m)$. The exponent is at most $nM/m\le2Mn/t$. |
| ⟨1⟩2 ⟨2⟩2 | Correct. $n/2\in\mathcal N$ for $n\in2\mathcal N$, and $n\ge4\nu$ suffices. For $t<t_*$, $Q_n(t)\le\sum_pd_p\dim\operatorname{Hom}(Fp,u^{2n})=\mathcal Dd_u^{2n}$ since normalised eigenvalues are at most one. Then $n\le t_*n/t$. This also covers $n<t_*$. The bound for small $t$ needs the local data, and the draft says so. |
| ⟨1⟩3 | Correct. $a_{Km}\ge0$ and $q_{Km}\ge1$ are used in the right direction. For $m\le n<2m$ the bound uses (V) at $2m$. |
| ⟨1⟩4 ⟨2⟩1 | Correct. With $x=n/(Km)\ge1$, $\sum_iw_iy_i^x\le\sum_i(w_iy_i)^x\le(\sum_iw_iy_i)^x$. The first inequality needs $w_i\ge1$. Exactly one copy of the unit maximum is removed. |
| ⟨1⟩4 ⟨2⟩2 | Correct. The entry bound on $C$ gives a relative error that does not depend on $p$. |
| ⟨1⟩5 | Correct. $t\ge2\nu$ gives $m/2\in\mathcal O$ and $m/2<t$. $\alpha\le1/(2K)$ gives $n\ge Km$, so $1+e\ge\delta$. $d_p\ge1$ gives $\log(d_p/\mathcal D)\ge-\log\mathcal D$. A suitable $\alpha$ exists because the left side of its condition stays bounded as $\alpha\to0$. The upper bound uses $W_{p,n}\le Q_n$. No turn at a noninteger time is used, only monotonicity. |
| ⟨1⟩6 | Correct. $e^{-xt/n}\le e^{-\ell_pt/(2n)}e^{-xt/(2n)}$ for each level $x\ge\ell_p$. It needs $\alpha n/2\ge t_*$. No sector is zero at late sizes. |
| ⟨1⟩7 ⟨2⟩1 | Correct. The three-point inequality at $m/2,m,n$ holds for a convex sequence on the progression, and all three sizes lie in $\mathcal N$. The constant is $4KM+M/K$. |
| ⟨1⟩7 ⟨2⟩2 | Correct. Both terms of the exponent are nonpositive for $n\le m$. (4) is used at size $Km$ and time $m/2$, so $m\ge4\nu$ is needed. "Sufficiently large" covers it. |
| ⟨1⟩8 | Correct. $n\log(\lambda_n/\mu)\ge\frac n{Km}\log\frac1{1-\delta/2}\ge\Delta$. The window lies in $[m/2,2m]$ because $\rho\le1/2$. |
| S ⟨1⟩1–2 | Correct as used. $\log Z_1(bj,m)$ is convex in $j$ by the turn. The limit $m\to\infty$ at fixed $j$ gives convexity of $\Lambda$. A convex sequence lies above its first secant, so $f$ is finite. A positive increment of $a$ would persist and contradict $a_n/n\to0$. |

## 4. Attempts to disprove

- **Escape of multiplicities.** It cannot happen. (4) bounds the full weighted sum at time $t$ at every size with $n\ge t\ge2\nu$. The turn moves the count at size $n$ to a trace at an orbit size $m$, where (H) controls it. No lower gap or integrality is used, only weights at least one.
- **Heat failing between orbit sizes.** The only possible loss is $e^{na_m}$, and $\kappa_m\le\frac23\log(1+E)$ bounds it.
- **Known failures of the heat bound.** The involution face of the square proposal satisfies (V) and has $\kappa_n=2n\log d$. It violates (H) on every orbit. This agrees with P. It also has the floor and equation (1), as finding 5 predicts.
- **Known failures of the joint test.** Constant records and their sums have $\kappa=0$ and satisfy (H). They fail (V), so they do not contradict the floor.
- **Endpoints.** I checked $t=2\nu$, $t=n$, $n=Km$, $n=m/2$, $n=2m$ and $n<\nu$. None fails. The lower bound in (3) cannot be extended to $t\to0$ at fixed $n$, since $W_{p,n}(t)$ tends to a finite rank. The draft restricts it to $t\ge t_0$.
- **Full joint gap.** I tried to build a counterexample as a direct sum. It reduces to U2 and needs two families whose excesses cross between orbit sizes at infinitely many scales. I have no such pair, so this is no counterexample.

## 5. Overlaps and conflicts

There is no conflict with a reviewed result.

| Result | Relation |
|---|---|
| PR151 VR4(i) | The heat bound (4) at dyadic fractions along the orbit. P extends it to all of $\mathcal N$. |
| PR151 VR5(c), (e), (f) | Gap on the orbit, floor and equation (1) for limits at dyadic aspects. P gives finite-size versions at all $n\in\mathcal N$, without the gap. |
| PR156 CF0(i), CF3 | CF0(i) is the upper bound on the orbit. The register already records that the joint test with heat implies the floor there. By part 1, CF3 applies on every orbit $\{n2^k\}$ with $n\in\mathcal N$, $n\ge2\nu$, with one common heat bound. Under (V) part 2 excludes decay on all of them. |
| PR10 T-C | Heat, light charges **and** the gap on all late even sizes, for Hamiltonian bonds under (R), from two ratios on the **full** schedule. P needs one orbit and does not give the full gap. |
| PR138 SW1–SW5 | Transfers (I) and (III) to ratio windows for reflected bonds. It **assumes** the joint gap (G) on all late even sizes. P concerns transfers and does not supply (G). It must not be quoted for that. |

## 6. Added arguments, proposed pending a cross-model check

The report states and proves four additions here. In the present edition U0, U2 and U3 are in [§§3–4 of the study](../../../reconstruction/intermediate-sizes/progression.md#3-nonvanishing-at-every-size). U1 gives constants that depend on $(\mathcal D,E,K,\delta)$ alone, under the turn at pairs with one size in $\mathcal O$. It is merged into [Output P](../../../reconstruction/intermediate-sizes/progression.md#2-from-the-orbit-to-every-size).

## 7. Requested edits

1. In the summary and any register row, say that the joint gap holds only in fixed ratio windows about the orbit, and that part 2 does not exclude charged or multiple ground states elsewhere.
2. Cite PR156 CF0(i) for the bound on the orbit in ⟨1⟩1.
3. Include S ⟨1⟩1–2 in the text, or register S first.
4. In ⟨1⟩5 state that $n\ge Km$ gives $1+e\ge\delta$, that $d_p\ge1$, and that $W_{p,n}\le Q_n$.
5. Define "(Heat) on $\mathcal N$" as $\sup_{n\in2\mathcal N}\varepsilon_n<\infty$, since PR151 defines (Heat) on one orbit.
6. After a check of U0 and U1, drop the separate nonvanishing hypothesis for faces and state the uniform constants.

None of these changes a numbered proof.

## 8. Dependencies read, and omissions

| File read | SHA-256 | Used for |
|---|---|---|
| Square test, first edition, §1 (PR158) | `fc871568456314fc6ece1b6b4a88a15f9077433c1499f63011e865dd66707adf` | S ⟨1⟩1–2, rechecked |
| Review of the square test (PR158) | `e6cb39c81d21b24229bfb125176a597ad6d9c643970fd7e8ad89e10bfe6c02e1` | Verdict on S, comparison families |
| [vacuum-return/closed.md](../../../reconstruction/vacuum-return/closed.md) | `88a4203b1a8c980bbce48d0f64d67fc3a47abe3fe75678cf0b1a893bea66d49b` | (F), entry bounds, VR0, VR2 |
| [vacuum-return/doubling.md](../../../reconstruction/vacuum-return/doubling.md) | `85eb44c481a3b087133e91b4ee5a3ccfb9bdcc7aea6845259bd66a4ba20d103f` | VR3(i) |
| [vacuum-return/limits.md](../../../reconstruction/vacuum-return/limits.md) | `95b85ee36475db675dd989b71c480b81922c9b7f443e1e61bbeb53506221d6cd` | VR4, VR5, VR5.1 |
| [vacuum-return/README.md](../../../reconstruction/vacuum-return/README.md) | `5870e794aecc51cf5680ad592952bf45b7a5dbdb50e81ecd8ac8916a3c166876` | Conjecture and scope |
| [casimir-floor/proof.md](../../../reconstruction/casimir-floor/proof.md) | `839ad80de0713445c2b395222d8d54a163ea91f15e37eac46c3f4c6569405b63` | CF0, CF3 to CF6, comparison |
| [finite-return-rank/README.md](../../../reconstruction/finite-return-rank/README.md) §1 | `7e8b9c33c8487ac62eef9cc4144f5af983976530c4821afd5bfd61fc3f949097` | PR155.0 ⟨1⟩5–6 |
| [turned-components.md](../../../turned-components.md), ⟨1⟩3 ⟨2⟩2 | `72b66f6f8885844119f5955fece0e3fb857d5d3d9b8c8592464cf3f3c56c705b` | Source of the multiplicity identity |
| [turned-ring.md](../../../turned-ring.md) §1 | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` | A52.1 |
| [pressure.md](../../../reconstruction/pressure.md) §§2–3 | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` | PR10 comparison |
| [sparse-wave/README.md](../../../reconstruction/sparse-wave/README.md) | `fa9eb72f5b1d7f559be66739b2e33f81f61d8e3016ae71846b20783a9bc92c9e` | PR138 scope |
| [sparse-wave/transfer.md](../../../reconstruction/sparse-wave/transfer.md), inputs, SW1–SW3 in part, SW5, §6 | `c2c2b541ebd92c97837a1a35a4ca7847ab2d7891f8a83d68bae089791b4188b0` | PR138 scope |

- `AGENTS.md`, the register rows of PR138, PR151 and PR156, and the matching sections of `PLAN.md` were read for scope.
- The reviewed inputs were taken as reviewed and not refereed again, apart from S ⟨1⟩1–2. The entry bounds on $C$ were taken from `closed.md` (1).
- S and its first review come from the same two model families as this report. That is the required cross-model pattern, and it is no third check.
- No special category, literature search or numerical experiment was used. Novelty is not assessed. The repository was not changed.

**Signed.** Output P, parts 1–3, the equivalence remark and the scope paragraph are accepted on the exact hash at the top. The joint gap is accepted only in the ratio windows of part 3. U0–U3 are proposed by this referee and await a check by a different model.

*Claude Opus 5.6, 23 December 2026*
