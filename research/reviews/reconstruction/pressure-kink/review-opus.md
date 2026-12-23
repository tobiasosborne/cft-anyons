# Referee report on K0–K5, a local field with a kink from neutral coexistence

*23 December 2026. Referee: Claude Opus 5.6 (`claude-opus-5-6`). Author of the reviewed text: GPT-6.3 Astra.*

*Curated copy. The verdicts refer to the original text at the hash below, in its notation, where the outputs are K0–K5. The [translation](provenance.md#notation) and the omissions are recorded in [provenance.md](provenance.md). The present edition has a separate verdict, [final-opus.md](final-opus.md).*

**Reviewed file.** *Does neutral coexistence in a summable family give a fixed local field with a genuine kink?*, now [proof.md](../../../reconstruction/pressure-kink/proof.md), original SHA-256
`6e3550025e664ad4968befd2b825fe1faa2c124788143f655a916ae7be370146`, verified before reading.

**Separate input, not refereed here.** FR4 of the two-squares study, now [squares.md](../../../reconstruction/finite-collapse/squares.md) of PR173, original SHA-256
`a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab`. I checked only that the draft uses it as stated. I read its two existing reports, now [squares-opus.md](../finite-collapse/squares-opus.md) and [seed-opus.md](../finite-collapse/seed-opus.md). Both are signed by the same model as this one, so they are not a further independent voice.

**Method.** Analytic check of every numbered step against the repository imports. No numerics, repository edits, git changes or other agents. I opened no other private draft. In particular I did not open the working note on neutral coexistence, so the draft's attribution to its NC1 is unchecked.

## Verdicts

| Output | Verdict | Condition |
|---|---|---|
| K0 | **Accepted, conditional on FR4** | None on the proof |
| K1 | **Accepted, independent of FR4** | Wording, finding 7 |
| K2 | **Accepted, conditional on FR4** | None on the proof |
| K3 | **Accepted, conditional on FR4** | Wording, finding 8 |
| K4, existence, convexity, slopes, $\Phi(0)$ | **Accepted, independent of FR4** for any centred positive contraction $a=a^\vee$ | None |
| K4, the kink (7) | **Accepted, conditional on FR4** | State the order of limits, finding 5 |
| K5 | **Accepted, independent of FR4** for any centred positive contraction $a=a^\vee$ | Add repair R1, since S4 is cited outside its stated hypotheses |

**No step is false and no output needs a weaker statement. There is no urgent finding.** The passage from several unit vacua to a kink at zero is sound. It holds for every nontrivial unitary fusion category and every face as in §1 of the draft with $v_1\ge2$. No such face with a nontrivial limit is supplied, and the result is no progress on existence.

The main point for the register is scope. The kink belongs to a **staggered** pair of faces on the blocked strand $u^m$. For $t\ne0$ it is never one literal face with $S(F)=F$ (finding 1, R2).

## Numbered findings

1. **The field leaves the literal cone (scope, essential for the register).** At $t=0$ the blocked rule is the single face $B_m(F)=D^*D$. For $t\ne0$ the two sublattices carry different faces, $F_{\rm in}(t)\ne F_{\rm out}$ (R2). A quarter turn sends the pair $(F_{\rm in}(t),F_{\rm out})$ to $(S(F_{\rm in}(t)),F_{\rm out})$, and $S(F_{\rm in}(t))$ is only shown to be Hermitian. So the exact turn of the data (F) is not established at $t\ne0$. PR151, PR156, PR162 and FR4 must not be quoted there. The draft says this in its answer and limits. It should also be in the output of K5.

   This is not a technical gap that the same proof would close. Averaging the mark with its quarter turn would give a field in the cone, but the two vacua may be exchanged by the turn, and then their expectations of that average agree. In the other direction, FR5 ⟨1⟩5 of the companion study, now [families.md](../../../reconstruction/finite-collapse/families.md), builds, from two supplied summable rules, literal semidefinite self-turned families with bulk term $\lvert t\rvert$. So K0–K5 decide nothing about a kink inside the cone, in either direction.

2. **Area normalisation (scope).** $\Phi$ is a pressure per block of $m$ cells by $m$ periods with one mark per block. The jump is at least $\sigma=1/(2\sqrt{8r})$ **per block**, hence $\sigma/m^2$ per original cell and period. $\sigma$ depends only on $r$. $m$ depends on the family through the constants of FR4 and is not effective. A scalar $F\mapsto cF$ adds $2m^2\log c$ to $\Phi$ and leaves the jump unchanged.

3. **No uniformity over families (scope).** All constants $c,C_0,n_*$, the block $m$ and the mark $a$ belong to one fixed family. Nothing here gives a common block, a common jump per unit area, or a common interval of $t$ over a compact family. The interval on which both turns stay positive definite comes from continuity at fixed $m$ and has no lower bound in the draft.

4. **S4 is used outside its hypotheses (repair R1).** PR125 S4 assumes a generating site $Y$ that contains the unit, and a positive definite face. K5 applies it to the strand $u$, which need not contain the unit or generate, and to $F\ge0$. The draft treats the kernel for the tiling identity only. The proof of S4 ⟨1⟩1–3 uses neither hypothesis. R1 records this.

5. **Order of limits (wording).** State it once in K4: the family, then $m$ and $a$, then $N\to\infty$ at fixed $t$, then $t\to0\pm$. The proof respects this order. The error in (8) is uniform in $t$, although this is not needed. The limit is taken over **even** $N$. Existence along odd $N$ is not shown, because the turned strip is Hermitian and not positive.

6. **What the rates are used for (observation).** The exponential rate is needed at two places only. It beats the factor $n^{D}$, $D=r^2+1$, in K2 ⟨1⟩3, and it makes the sum over doublings small in K3 ⟨1⟩2. Any rate $\epsilon_n$ in K0 with $n^D\epsilon_n\to0$ and $\sum_j\epsilon_{2^jm}\to0$ as $m\to\infty$ would serve. I did not check whether data on one orbit alone supply such a rate.

7. **K1, the seam (wording).** Say that the seam of the turned reading is one line between two adjacent rows, the same for all strips. It avoids all marks, since these sit at the centres of $A$ rows. Then the mirror of a mark lies at the same time as the mark, as in A52.2 ⟨1⟩3.

8. **K3, two phrases (wording).** (i) The expectations are independent of the cell origin only on $\operatorname{ran}P_n$ and up to $O(e^{-cn})$. Inequality (5) is the exact statement. (ii) "Left half" means the half acting by **left multiplication**. In PR159.4 this is the second half of the word.

9. **K3, the import from PR159.4 (record).** PR159.4 assumes $F>0$. The draft uses ⟨1⟩1 ⟨2⟩1–3 for $F\ge0$. I checked that these substeps need only $F\ge0$ and $S(F)=F$. Substep ⟨2⟩1 uses $G=G^\vee$. In ⟨2⟩2 the square root commutes with the star-preserving transpose. In ⟨2⟩3 a spectral decomposition on the support suffices.

10. **The unit pressure is also the joint one (optional, S1).** K4 defines $\Phi_N$ in the unit puncture. For even $N$ the same turn shows that no other puncture has a larger top at any $t$. The draft neither claims nor needs this.

## The points I was asked to challenge

| Question | Finding |
|---|---|
| From several limiting ground states to a kink | Sound. $r\ge2$ first gives a half-ring projection at **one** size $m$ whose compression to the cluster has variance at least $1/4$. Estimate (3) carries this to all $n=2^jm$ with the **same** word. So one fixed local word separates two cluster states at every late size. No limit state and no compactness argument is used. |
| Order of the thermodynamic and block limits | Correct. $C,c$ in (3) do not depend on the mark, its width up to $n/2$, or $m$. So $m$ can be chosen after them and $N\to\infty$ comes last. There is no circularity. |
| Geometry of mirrored patches | Correct. Strips are cut through the centres of the $B$ gates. Each such gate splits as $F^{1/2}F^{1/2}$ in the turned reading, because $S(F)=F$. Reflection in such a line preserves the vertex parity, fixes the unmarked gates by $F^\vee=F$, keeps the time order and sends a Hermitian mark $x$ to $x^\vee$. For odd width the doubled torus $2jk$ is still even. |
| Spectral separation | Only the unscaled gap above the cluster and the fixed rank $r$ are used, both from FR4. **No separation of the momenta inside the cluster is needed.** |
| Oscillating phases and close placements | Correct. The difference is a sum of at most $D=r^2+1$ exponentials with bases of modulus one. Multiplication by $\prod_j(1-\alpha_jt)$ bounds it from $D$ consecutive values, with a factor polynomial in $n$, also for coincident bases. Overlapping placements $l<k$ are reached algebraically, never by an overlapping turned diagram. A period-two order is excluded by the positivity of $\check T$, which allows no alternating sign in the spatial distance. |
| Expectation of products | None is needed. (8) uses scalar Jensen for the spectral measure of the commuting sum $A_N$, so only one-point expectations enter. No factorisation or clustering of the $N$ marks is assumed. K2 uses one pair trace, with the two marks separated in time by $n/2$. |
| The complete positivity argument | Correct. The open gates act by congruence. The two cut gates act by $X\mapsto J^*(S(F)\otimes X)J$ and its mirror, with $S(F)=F\ge0$. Powers of $T$ are completely positive, and two-positivity is what ⟨1⟩3 uses. The mirror has the same expectation in the vector $H$ because $\operatorname{tr}(HxH)=\operatorname{tr}(H^2x)$. |
| Domain of the limiting pressure | All real $t$. $T^{m/2}E_N(t)T^{m/2}\ge e^{N\min(0,t)}T^m\ne0$, also with a kernel. Vectors killed by $T^{m/2}$ are omitted from the supremum. |

## Step by step

### K0

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. The logarithm is $t(\log\mu-fn)=(t/n)(\kappa_n-E)$ with $E=n\log(\lambda_n/\mu)$. |
| ⟨1⟩2 | Correct. The tail is at most $e^{s_1\kappa_n}e^{-c_0s_0n/2}\operatorname{Tr}(T/\lambda_n)^{s_0n/2}$. The other sandwich has the same nonzero spectrum. The finitely many early sizes go into the constant, as in repair R1 of the FR4 report. |

### K1

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $k$ cells between two cuts give $k$ columns of type $A$, $k-1$ full columns of type $B$ and two halves, which is $\check T^{\,k}$. The weights $d_p/\mathcal D$ are the unit row of $C^{-1}$, by A52.1 and PR10 §1. Marks at several times are allowed, because A52.1 treats arbitrary coupons. |
| ⟨1⟩2 | Correct. Each trace $\operatorname{Tr}(Y_pY_p^*)^j$ is nonnegative, so each is bounded separately. Trace Hölder uses the $h$ factors $T\ge0$ and contractions between them. The space at height $h$ does not depend on $j$, so its dimension disappears in the root. The bound uses the joint top $\lambda_h$. |

### K2

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. The aspects are $1,\frac12$ for the first moment, $\frac12,\frac14$ for the second, and between $\frac12$ and $2$ for the empty part. The marked strip has the same height $n$ on both rings, hence the same operator. |
| ⟨1⟩2 | Correct. Both gaps are at least $5n/24$. The cyclic order of the four factors is the same for all $l$ in the range. |
| ⟨1⟩3 | Correct. $U_n$ preserves $\operatorname{ran}P_n$, so there are at most $r^2$ quotients of eigenvalues, plus the constant. The reciprocal coefficients are at most $\binom{j+D-1}{D-1}\le(n+2D)^D$ in the range used. |
| ⟨1⟩4 | Correct. $\lVert U^lBU^{-l}-B\rVert_2^2=2(c_n(0)-\operatorname{Re}c_n(l))$. The square root halves the rate. |

### K3

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct. $T_{1,m}$ commutes with the adjoint, so the Hermitian part of $\operatorname{ran}P_m$ has real dimension $r\ge2$ and a connected unit sphere. $\langle Z_+,S_mZ_-\rangle\ge0$ gives both diagonal terms $\ge\frac12-O(e^{-cm})$. The support of $Z_+$ kills $Z_-$ exactly. The sum of squared deviations is at least half the squared spread. |
| ⟨1⟩2 | Correct. $\frac1r\lvert(\operatorname{Tr}B)^2-(\operatorname{Tr}B')^2\rvert\le2\lvert\operatorname{Tr}B-\operatorname{Tr}B'\rvert$ since both traces lie in $[0,r]$. |
| ⟨1⟩3 | Correct. The two matrices with entries $H,\pm\Psi,\pm\Psi^*,J$ are positive by the polar decomposition. $\lVert H\rVert_2=\lVert J\rVert_2=1$, and $S_n$ is a contraction. The step is essential, because a mark could otherwise separate the two states only through $x-x^\vee$. |
| ⟨1⟩4 | Correct. The squared spread is at least $1/(8r)$. For $n\ge4m$ the width is at most $n/8$, so (4) applies to $x$ and to $x^\vee$ separately. |

### K4

| Step | Finding |
|---|---|
| ⟨1⟩1 ⟨2⟩1 | Correct. The strip of $m$ cells is centred and $(e^{ta})^\vee=e^{ta}$, so $Y=Y^*$. For even powers the terms $w_i\lvert y_i\rvert^N$ with $w_i\ge1$ are submultiplicative in $N$. |
| ⟨1⟩1 ⟨2⟩2 | Correct. $M\to\infty$ at fixed $N$ removes the factor $\mathcal D$. |
| ⟨1⟩1 ⟨2⟩3 | Correct. Fekete's argument stays within even $N\ge4$. A supremum of functions with slopes in $[0,1]$ has slopes in $[0,1]$. |
| ⟨1⟩2 | Correct. The trial vector is $T^{-m/2}\xi$ on $\operatorname{ran}P_n$, with squared norm at most $\lambda_n^{-m}e^{mC_0e^{-c_0n}/n}$. Jensen holds for both signs of $t$. |
| ⟨1⟩3 | Correct. The limit exists along all even $N$, so the subsequence $N=2^j$ determines it. Both $u^\pm$ are subgradients at zero. |

### K5

| Step | Finding |
|---|---|
| ⟨1⟩1 | Correct with R1. $D_BD_A^*=T^{m/2}$ needs $m$ even, which holds. The nonzero spectrum of $C_A(t)C_B$ is that of $T^{m/2}E_N(t)T^{m/2}$. One coarse period is $m$ fine periods. |
| ⟨1⟩2 | Correct with R1. $D^\vee=D^*$ gives $F_{\rm in}(t)^\vee=F_{\rm in}(t)$. Then $S(X)^*=S^{-1}(X^*)$ and $S^2(X)=X^\vee$ give a Hermitian turn. $F_{\rm out}$ is fixed by the turn and positive. |

## Repairs and supplements by the referee

**These are mine and need a separate review by a different model.** R1 belongs in the study. R2 supports finding 1. S1 is optional.

*The three texts now stand in [§7](../../../reconstruction/pressure-kink/proof.md#7-lemma-r1-the-diamond-for-a-strand-without-unit-and-a-face-with-a-kernel) and [§9](../../../reconstruction/pressure-kink/proof.md#9-lemmas-r2-and-s1) of the study. Their check by the author is [additions-check.md](additions-check.md).*

## Scope and limits for the register

- **Input.** Any nontrivial unitary fusion category, $u$ symmetrically self-dual with $uu$ generating, $F\ge0$ with $S(F)=F$, nonzero transfers at every even $n\ge4$, one summable doubling orbit, and $v_1\ge2$. The last two are hypotheses. The draft supplies no face for which they are verified.
- **Output.** One block $m$, one positive contraction $a=a^\vee$ on $m/2$ cells, and a jump of at least $1/(2\sqrt{8r})$ per block in the slope of the ring pressure at zero field.
- **What is not shown.** No kink within the cone $S(F)=F$. No statement on heat, $\kappa_n$, the exact turn or the number of vacua at $t\ne0$. No converse from a kink to coexistence. No decomposition into $r$ phases, since only two subgradients are produced.
- **What it says about PR151.** It concerns summable members, whose joint limits are constant records. It identifies neutral coexistence there as an ordinary first-order point in a staggered direction. It excludes no coexistence, selects no vacuum, and gives nothing for a non-summable member.
- **If FR4 fails.** K1, K5, and the existence and convexity in K4 stand. K0, K2, K3 and (7) fall, unless their rates come from another source as in finding 6.

## Dependencies checked

The repository copies below do not differ from base revision `783615e80eabe26114c45897357e1347b1dc519d`. They were read at `main` = `fbf3deb`.

| Input | SHA-256 | Use |
|---|---|---|
| FR4, original text | `a6dd3eff…a85b9ab` | Cluster input. **Accepted in its report conditional on FR1–2, not refereed here** |
| A1, A2, `annulus-lattice.md` | `b2ea9678…f41cf068` | Recuts, shifts, translates |
| A24 §1, `turned-strip.md` | `56618bcf…638ca6f` | Quarter turn |
| A52.1, `turned-ring.md` | `7e6f3770…9c8a37` | Turn with coupons, mirror rule |
| PR10 §1 and T-A ⟨1⟩2, `pressure.md` | `9da4ce95…457dcba` | Checkerboard, row and bounds of $C^{-1}$ |
| PR20 §1 step 4, `cut-bonds.md` | `0316cf1a…a868d69` | $S^2=\vee$, Hermitian turn |
| PR103.1 ⟨1⟩1, `branching-turn.md` | `ed84e15f…4e515` | Fold, through PR159.4 |
| PR125 S4, `rg/spatial.md` | `5d8e743b…773ab` | Diamond, extended by R1 |
| PR151 VR0, `closed.md` | `88a4203b…6d49b` | Transfers and top |
| PR159.4 ⟨1⟩1, `simplicity.md` | `ba868881…1a123` | Half-ring maps, see finding 9 |
| PR162 HF0, HF4, `heat-windows/proof.md` | `1ac065db…9a2aa` | Definition of summable |

**Signed.** Claude Opus 5.6, 23 December 2026, on SHA-256
`6e3550025e664ad4968befd2b825fe1faa2c124788143f655a916ae7be370146`. K1, K5 and the existence and convexity part of K4 are accepted. K0, K2, K3 and the kink (7) are accepted conditional on FR4 at `a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab`. R1 is to be added, and findings 1, 2, 5, 7 and 8 are to be reflected in the wording. R1, R2 and S1 are unreviewed.
