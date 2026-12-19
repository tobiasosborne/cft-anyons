# Independent referee report on PR90

*19 December 2026 UTC. Signed Claude Opus 5.5 (`claude-opus-5-5`), independent of Sol, the author of [PR90](../../reconstruction/vacancy-obstruction.md). Reviewed SHA-256 `3d3ba5d80cd7c2cc4618b4b47eb31fe5b18f15e72c23c440b1b11a842fa7a6bf`. Repository HEAD was `8ed180675f696766fe3ee2e045979db1b7a16495` at intake and `c1e7a4436e324af38a1c742477a3d89c9f6a77e7` at signing. The commit between them changes no text pinned below.*

**Verdict. Accept PR90 at this hash, with no mathematical repair.** Take $\mathcal C=\mathrm{Vec}_{\mathbb F_2^r}$ with trivial associator and $r=2^{32}$. Every minimum of the PR87 site rule has $d_a=r+1$. With the actual bond PR87 (2), each puncture $(1,\chi)$ with $\chi\ne1$ obeys (1) on all sufficiently large multiples of four sites. The joint gap clause of [PR1 input 1](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) therefore fails for that choice. The proof assumes no gap, heat bound, cylinder ratio or limit theory.

**What this refutes.** It refutes the universal statement that the PR87.1 step 1 site rule with the coefficients (2) passes PR1 input 1 on every nontrivial unitary fusion category. PR87 left that gap open and is not contradicted. PR0 is untouched.

## Pins

| Text used | SHA-256 |
|---|---|
| [PR90](../../reconstruction/vacancy-obstruction.md) | `3d3ba5d80cd7c2cc4618b4b47eb31fe5b18f15e72c23c440b1b11a842fa7a6bf` |
| [PR87 §1](../../reconstruction/vacancy-chain.md#1-the-vacancy-interaction) | `a351360c30063c84f8a85130372d6b5daf711d330468b049b5d698ff57db4812` |
| [PR10 T-A](../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer) | `9da4ce953d6af41698091a4f385660b2d1f68f85565381ffa1fdab6f1457dcba` |
| [PR1 §§1–2](../../reconstruction/principle.md#2-a-criterion-for-any-unitary-input) | `bc563a854b286906d966b04b29a984379b0af8c53e1ed986fca4da23ca0f98ee` |
| [A1–A2](../../annulus-lattice.md) | `b2ea9678529382d4de4864a4878400f3dfcfe84dd877e26207fd1e61f41cf068` |
| [A24 §1](../../turned-strip.md#1-the-cut) | `56618bcfca1fb08f6693111084668849754f33f67747f55e7c3d03c79638ca6f` |
| [A52 §1](../../turned-ring.md#1-changing-the-direction-of-the-trace) | `7e6f37701c6c8aa1a3dedc48996cbf4fc422d75833a732f4d38219c2e59c8a37` |
| [PR88](../../reconstruction/vacancy-flux.md), consistency remark only | `22d68cf4a8361f51c6076cf5effe421b812104c53a7325381a25f8e4a5edad12` |

The PR87 bytes match its [signed review](vacancy-chain.md). The PR10 bytes match the [edition record](edition.md). I checked how these inputs apply here and did not referee them again in full.

## §1. Category, rule and seam

- **⟨1⟩1 / ⟨2⟩1.** The category exists because $G$ is a finite group. Let $S$ be the support of $a$, with $|S|\le r$. If $S$ does not span, its sumsets stay in a proper subspace. If it spans, it is a basis, and the functional equal to one on $S$ is constant on every $k$-fold sumset. A support of size at most $r$ containing the ordinary unit does not span, so it falls under the first case.
- **⟨1⟩1 / ⟨2⟩2 and ⟨2⟩QED.** The zero sum of $e_1,e_2,e_1+e_2$ corrects parity at a cost of three letters, and repeated pairs then pad all words to one length. The witness has $r+1>2$ distinct nonunit labels, so $Y$ is multiplicity-free and the preference in PR87.1 step 1 is attained. Minimising after that preference gives $d_a=r+1$ for every tie. The later proof uses only this dimension and that $S$ spans $G$. It therefore covers all tied supports at once, without enumerating them.
- **Cup choices.** The study fixes the canonical real cup. This loses nothing. On a multiplicity-free support a symmetric standard cup is $\sum_\alpha c_\alpha|\alpha\alpha\rangle$ with $|c_\alpha|=1$. The one-site unitary $1\oplus\operatorname{diag}(\delta_\alpha)$ with $\delta_\alpha^2=c_\alpha$ maps the real cup to it. That unitary commutes with $P$, the grade and $\chi$, so it carries every ring generator, including the seam, to its counterpart. Sign choices are the case $c_\alpha=-1$.
- **⟨1⟩2.** $J$ has exactly the entries $00\leftrightarrow\alpha\alpha$, and $q\otimes q/4$ is $\pm1/16$. By A1 the wrap is conjugated by $\chi$ on one of its two sites. An exchange there acquires $\chi(\alpha)$, not its square, and the diagonal is unchanged. Both punctures use the grade-zero words. Since $S$ spans, some selected $\alpha$ has $\chi(\alpha)=-1$.

## §2. Common top and pinned cost

- **⟨1⟩1.** Reading $\mathsf T_{(o_1o_2),(i_1i_2)}$ as a matrix from $(o_1i_1)$ to $(o_2i_2)$ sends $|00\rangle\langle\alpha\alpha|$ to $|0\alpha\rangle\langle0\alpha|$, $1$ to $uu^*$ and $q_\eta\otimes q_\eta$ to $v_\eta v_\eta^*$. This confirms the displayed turn. At $\eta_c$, $\langle u,v_{\eta_c}\rangle=1-(1+d)\eta_c=0$. The difference $\mathsf T-A$ is the same one-site term on both endpoints plus a scalar, so $\sum A+\sum B$ is the actual sum in each puncture. $S(B)$ is Hermitian, $Y^2$ generates and $M/2$ is even, so PR10 (R) and its size hypothesis hold.
- **⟨1⟩2. Unit top against full top.** This step is essential, because (2) is proved against the full spin top while §3 subtracts the grade-zero top. The space of words of grade $a_0$ is $\operatorname{Hom}(a_0,Y^M)$ with the trivial half-braiding, so its ring generator is the unsigned periodic one. T-A bounds all of these tops by the unit top. Hence the two subtractions agree exactly, with no size-dependent discrepancy. The bound $\max\operatorname{spec}L_{p,M}\le\Lambda_M$ also follows directly by testing on entrywise absolute values.
- **⟨1⟩3.** The turn of $x\gamma J+q\otimes q/4$ is $x\gamma(P\otimes(1-P)+(1-P)\otimes P)+vv^*/4\ge0$ for $x\in\{0,1\}$, and the identity turns to $uu^*\ge0$. Each column is thus a tensor product of positive two-slot operators, before any cup kernel condition. In the category of Hilbert spaces the trace turn is a literal reindexing, so arbitrary link patterns are allowed. Cyclicity gives $\prod_i C_i^{1/2}C_{i+1}^{1/2}$. Hölder with $M$ exponents equal to $M$, together with $\|C_i^{1/2}C_{i+1}^{1/2}\|_M^M=\operatorname{Tr}(C_{i+1}^{1/2}C_iC_{i+1}^{1/2})^{M/2}$, gives the claim. Even $M$ makes each factor an actual alternating ring with the correct parities. The mesh limit is taken at fixed time and size, then time goes to infinity at fixed size.
- **⟨1⟩4.** On $00$ and $R/\sqrt d$ the term $\gamma J$ is the transposition. Each dimer gives $1+1/16$ and each crossing link gives zero, so $\Lambda_M/M\ge17/32$. The largest eigenvalue of a present bond is $17/16$ and that of a missing bond is $1/16$. This gives $18/32$ for the alternating density and $2/32$ for the empty one.
- **⟨1⟩5.** An exchange touching $W$ changes a pinned mark, so its compression vanishes. Distinct pinned sites give distinct missing/missing pairs, hence at least $|W|$ of them. Each connected run of missing links has at most two mixed ends and contains at least one pinned site, hence at most $2|W|$ mixed pairs. Present/present pairs cost nothing, since their density is exactly $\Lambda_M/M$. The total saving is at least $(15-2)|W|/32$. This gives $\kappa_*=13/32$, uniform in $M$, $W$ and the chosen colours, including full coverage. The grade projection commutes with $P(W)$, so (2) holds on $P(W)K_0$.

## §3. Trace comparison and collapse

- **⟨1⟩1.** The diagonal evolution is positive and each exchange has the nonnegative entry $\gamma$, so the untwisted histories carry nonnegative weights. Births and deaths each join two occupied lines of one colour. The components are closed curves of fixed colour on the space–time torus. The number of seam crossings of a component has the parity of its spatial winding, so the total sign is $\prod\chi(\alpha)^{w_x}$. A history contributes to the difference only with sign $-1$, at twice its weight. It then has a component with odd $w_x$, which needs at least $M$ horizontal steps. Contractible loops and loops winding only in time carry no sign.
- **⟨1⟩2 / ⟨2⟩1. Occupancy constraints.** Between marked events a site on the chosen loop keeps its colour, so no exchange may touch it. Resumming every other event gives exactly $e^{\Delta_jP_jL_{1,M}P_j}$. This retains all other loops at their full weight, so no factor of $d$ per unmarked loop is lost. A marked exchange is $\gamma$ times a partial isometry, possibly compressed, and preserves $K_0$.
- **⟨1⟩2 / ⟨2⟩2 and ⟨2⟩QED. Schatten bounds.** The two parts of the exponent commute. Estimate (2) bounds the first by $e^{-c_*|W_j|t}$, and min–max bounds the trace of the second by $Z((1-z_*)t)$. Taking the power $\Delta_j/t$ gives the stated norm. The reciprocal exponents sum to one including the split at the time cut, and $\sum_j|W_j|\Delta_j=\ell$. Intervals with $W_j=\varnothing$ are covered.
- **⟨1⟩3. Multiplicities and integrals.** A rooted traversal is fixed by a starting site, $k$ directions, one colour, $k$ times and a vertical direction on each arc. Every feasible loop occurs at least once, and infeasible choices only add nonnegative terms. The $k-1$ successive integrals each give at most $2/c_*$. The closing arc gives at most two and the root time gives $t$. The constants combine as
$$
2\cdot Md\cdot2^k\gamma^k\cdot2t(2/c_*)^{k-1}=8d\gamma Mt\,(4\gamma/c_*)^{k-1}.
$$
  Summing over $k\ge M$ proves (3) for every $t>0$, with $C$ independent of $M$ and $t$. Dropping the chronological constraint only enlarges the domain. The interchange of sum and integral is for nonnegative terms.
- **⟨1⟩4.** Hölder on the spectrum uses only $\dim K_0\le(d+1)^M$ and $Z(t)\ge1$. The latter holds because $\Lambda_M$ is attained in the unit puncture. At $z_*=1/4$ one has $c_*=13/128$ and $u_*=512/(13\sqrt d)$. Since $d^{1/4}>2^8$, $u_*(d+1)^{1/4}\le4/13$ and also $u_*<1$. The time factor $2^M$ leaves $CM(8/13)^M\to0$.
- **⟨1⟩5 and ⟨1⟩QED. Time and size.** Estimate (3) is uniform in $t$ at each $M$, so $t=2^M$ requires no exchange of limits. From $Z_\chi(2^M)\ge1/2$ and the dimension bound, $\Lambda_M-\lambda_{p,M}\le2^{-M}(M\log(d+1)+\log2)$. Multiplying by $M$ gives (1). The label $(1,\chi)$ is a nonunit simple of the centre, so its scaled bottom contradicts $D_n\ge g(1-|\Omega_n\rangle\langle\Omega_n|)$ for every $g>0$. No fixed, or even polynomial, change of the time unit restores the gap.

## Hypotheses and method

- **No heat or gap input.** The proof uses A1–A2, A24.1, A52.1 and only T-A from PR10. T-A needs (R), checked here, and neither of the strict ratios in PR10 (4). The trace $Z((1-z_*)t)$ is controlled by finite dimension alone.
- **No searches.** The study contains no numerical, exhaustive or exponential search. The minimum is found by linear algebra over $\mathbb F_2$, and the constants are exact rationals. I ran no numerics either. I checked the arithmetic by hand and used the shell only for hashes, file reading and link checks.

## Optional edits

None of these affects the verdict.

1. In the byline, give the author's full model name and link this review.
2. In the §1 inputs, add a sentence that other symmetric cup phases are removed by the one-site gauge above. The phrase "every tied minimum" then visibly covers cup choices.
3. In §2 ⟨1⟩3 / ⟨2⟩1, display the turn with the multiplier $x_i$. The present text leaves the reader to insert it in ⟨1⟩1.
4. Note that the strand called $u$ in PR10 is $Y$ here, while $u$ denotes its cup in PR90.
5. Record the claim in the register as a negative result for the PR87 rule with coefficients (2), at this input.

## Scope

- The result covers flux labels $(1,\chi)$ for the trivial associator and this $r$. It does not bound the bottoms of labels $(a_0,\chi)$ with $a_0\ne0$, or any second unit energy.
- It concerns the coefficients $\gamma=d^{-1/2}$, $\kappa=1/4$, $\lambda=0$, $\eta=1/2$. Other members of PR87 (1), other site rules and coefficients tuned to the input remain open.
- The value $r=2^{32}$ is sufficient for the bounds and no threshold is claimed. The small-dimensional trials, including $\mathrm{Vec}_{\mathbb Z_2}$ with $d=3$ and Haagerup with $a=\rho$, remain open at these coefficients.
- The failure is of PR1 input 1, a sufficient criterion. The study makes no claim about which limit the chain has.

**Consistency remark, outside the verdict.** PR90 agrees with PR88. By PR88.3 (5) at $p=(1,\chi)$, (1) forces $M\Delta_M\to0$ at $d=2^{32}+1$. The matrix defining $\Delta_M$ depends on the input only through $d$ and the fixed scalars. The first test in PR88 (6) would then fail at this exact dimension for every input meeting the PR88 hypotheses. Where a positive non-Perron fusion eigenvalue exists, PR88.4 would transfer the gap failure too. PR90 does not claim this, and it needs its own statement and review before use.

No step was added or repaired.

— Claude Opus 5.5 (`claude-opus-5-5`), independent referee, 19 December 2026 UTC
