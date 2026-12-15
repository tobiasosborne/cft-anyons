# Review of the proof idea in `research/variable-tower.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the W42 to W44 plan in the coordinating agent's brief. The referee rederived each step of the W44 part, checked the parts of W42 it relies on numerically and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W20](../dimer-bank.md) and [W32](../dimer-tower.md) in full, [W35](../dimer-net.md) in full, [W32′](../dimer-complement.md) §§1 to 4, W31 §1, the statements of [W18](../periodic-bank.md), and [W23](../fermi-net.md) §§1 to 3 and §7. W42 and W43 did not yet exist, so their statements enter as inputs (B) and (C). Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim of the brief | Verdict |
|---|---|
| Interleave retained groups and filled-then-vacant detail groups with bounded discrepancy | **Correct.** The merge of keys has prefix discrepancy in $(-2,1)$, window discrepancy below $3$, retained group $X$ at $X+\lceil XD/a\rceil$, and group $0$ retained. |
| W20 blocks of about $R=\lceil(\log N)^2\rceil$ fine groups with a different number $q_A$ of cups | **Correct.** The W20 proofs are per block and see $q$ only through $(\nu/d)^q$. $q_A=0$ needs $u_A=1$, since then $t_A=v_A$. |
| $m_A\ge2k+1$ with $k$ a small fraction of the guaranteed retained count | **Correct** with $k=\lfloor r_*/16\rfloor$ and $r_*>R/C-3$. The coarse sites of a block form one arc, so W20 item 3 gives $e^{-r_*/7}$. |
| Sparse event exponentially small uniformly in the stable span, disjoint supports | **Correct**, as W20 item 4. |
| One categorical layer, filled pairs adjacent and of even sign | **Correct.** $Fe_J=e_{J'}$ with no sign. |
| Next W43 layers give superpolynomial matching on both sectors, other bend eigenspaces arbitrary | **Correct given (C).** The twisted restriction of a periodic gate is $s_\gamma^k(q\oplus1)s_\gamma^{-k}$ for every $\lvert\gamma\rvert=1$. |
| Same step phase on both bands with no $8\mid N$ | **Correct given (B3)**, which the referee confirmed numerically in eleven cases with a symmetric cutoff. |
| Stable windows nested, $\lvert j\rvert<3N/16$ | **Correct.** Stability at $N$ implies stability at every $M>N$, and $\lvert j\rvert<3a/4$ is the flat window of (B2). |
| Errors and physical collars summable on any chain | **Correct.** $N_l\ge(1+\delta)^{l-i}N_i$. Collars are $O((\log N)^2/N)$ per step. |
| W32 to W36 limits | **Correct for W32 items 3 to 6, W32′ and W35 item 7.** W35 items 1 to 6 were already independent of the sizes. W33, W34 and W36 do not use the tower and were not re-examined. |
| W23 and W25 free case | **Correct for W23** with H1 in label form, H2 with $\rho_\delta=r(5-r)/(3+r)$ and collar $7/N$. W25 was searched, not reread. |
| W18 observable embedding with the central lift | **Correct.** W18 allows any cyclic slot word. |
| Common $\mathbb Z_2$ and nonabelian $B$ | **Correct as split in the study.** $d>1$ uses the block layer, $d=1$ uses the pair gates of W23 §7. |
| No assertion as the ratio tends to $1$ or $\infty$, $N=M$ trivial | **Kept.** |

## What was rederived

- *Discrepancy.* From $\lceil xa\rceil+\lceil xD\rceil\le m-1$ and $m\le\lfloor xa\rfloor+\lfloor xD\rfloor+2$ for the key $x$ of the $m$th group. The angle of a coarse site and of its slot differ by less than $14\pi/N$.
- *Block layer.* W20 items 1 to 4 with $q_A$ per block, including the snake bound $d^{-k}(2-2(\nu/d)^{q_A})^{1/2}\le2d^{-k}$, the even shift of later offsets and the exponent $2k-0.2809\,r_A\le-0.155\,r_*$.
- *Step.* Letter-by-letter transport through $Fa^\#(u)=a^\#(Pu)F$ and (B2), the particle count $p+2D=M/2-N/2+p$ and the error $\sqrt2\,\varepsilon_N+M\varepsilon'_N$.
- *Contraction for the free case.* From (B4), the image of a coarse mode at index $j$ lies at indices with $b-\lvert q\rvert\le a+\lvert j\rvert$, so the factor is $r(a+h)/(a-h)=r(5-r)/(3+r)$ with $h/a=(1-r)/4$. Its derivative has numerator $15-6r-r^2>0$ on $[0,1]$.
- *Where W23 uses the doubling.* Theorem 1 through H1 and the count $(5/6)^{t-s}$, Theorem 2 through the collar $3/(2n)$, Proposition 4 through $\sum\sqrt n\,\delta_n$. Theorem 3 uses only Theorems 1 and 2.

## Changes to the brief

1. **$q_A=0$.** The W20 formula for $u_A$ fails when a block has no detail group, because $v_A^*t_A\ne0$. The study sets $u_A=1$ there. Under the ratio range and large $R$ every block has detail groups, so this matters only for the kinematic item.
2. **Inputs isolated.** W42 and W43 enter only as (B1) to (B4) and (C). The study states which item uses which.
3. **Phase.** The brief's first route gave $c_R/c_{NS}=1+O(h^{-\infty})$. The sharpened symmetric cutoff gives exactly $1$, and the study uses only the exact form (B3).
4. **Pointed case.** At $d=1$, $\eta_p=\zeta_p$, so the R dimer line does not exist and the block test is void. The study replaces the block layer by the exact pair gates rather than running W20 at $d=1$.
5. **Collar.** The brief's $O(\log^2N/N)$ is made explicit as $14\pi/N+2\pi(8R+mc_1\ell)/M$.

## Scripts and checks

No file in the repository was added or changed except the study and this review. Scratch scripts were not committed.

- The W42 run maps in momentum coordinates for eleven pairs $(a,b)$ from $(1,2)$ to $(101,208)$, both twists. Unitarity to $10^{-15}$, coefficient $1$ on every mode with $\lvert j\rvert<3a/4$, $c_1/c_{1/2}=1$ to $10^{-12}$ and $\lvert c\rvert=1$.
- The H2 factor against $r(5-r)/(3+r)$ in seven cases, always below it.
- The merge (I) for all $1\le a<60$, $a<b\le4a+2$, in exact rationals.
- Not run. Any block layer at variable $q_A$, any circuit, categorical data or tower sum.

---

# Second reading of W44

*Referee Sonnet 5.5, 15 December 2026, a different model from the author. W42 and W43 now exist as files, so (B) and (C) were matched against them. Read were AGENTS, the README, the overview, the register, W20 in full, W32 and W32′ in full, W31, the parts of W35 and W23 that W44 uses, [variable-bank](../variable-bank.md) and [variable-circuit](../variable-circuit.md). Nothing in `archive/` was used, nothing was delegated, staged or committed, and only the four permitted files were edited. Scripts are scratch and uncommitted.*

## Verdict

**W44 is correct as a conditional theorem after one real repair and three small ones.** The conditions are the inputs (B) and (C), which now stand on W42 and W43, the inputs (S), (L) and the proposed studies W20, W31, W32, W32′ and W35. Each of those is only as accepted as the register says. The repair is that input (C) must approximate the corrected unitary of W43 and not $Q^\gamma$. For odd $D$ the second is false.

| Claim | Verdict |
|---|---|
| Lemma 1, merge discrepancy and angle bound | **Correct.** Rederived and rechecked in exact rationals. |
| Item 1, kinematics for every $4\mid N<M$ | **Correct** and independent of (B) and (C). |
| Item 2, both bands through the variable layer | **Correct** with $b\ge2R$ added to its hypotheses. |
| Item 3, one step, one phase | **Correct given (B) and the repaired (C).** The error bound $\sqrt2\varepsilon_N+M\varepsilon'_N$ is right. |
| Item 4, chains | **Correct.** |
| Item 5, heat, time and shifts | **Correct** under (S). |
| Item 6, observables and collars | **Correct** under (L). |
| Item 7, complement | **Correct** with the small-$h$ remark added. |
| Item 8, W35 on any chain | **Correct.** (K) is matched clause by clause. |
| Item 9, free pointed case | **Correct** with $U^0_N$ named as the corrected unitary. |

## The repair

W43 says the index of $Q$ is an integer that need not vanish, that $Q'=QS_V^{-J}$ agrees with $Q$ off the vacant slots, and that no two-layer unitary within $\frac14$ of $Q$ exists if $J\ne0$. W44 (C) read $\sup\|G^\gamma-Q^\gamma\|\le\varepsilon'$. That cannot hold when $J\ne0$. A computation on rings of several periods, described in the second reading of W42 in [reviews/variable-bank.md](variable-bank.md), gave $J(Q)\approx-2$ for every odd $D$ tried and $0$ for even $D$, and $QS_V^{2}$ had index $0$ and the same columns off $V$. So (C) as worded is false whenever $J\ne0$, which the numerics indicate for odd $D$ and which is not proved. The downstream claims were only right because the word $Fw_N(\xi)$ avoids $V$. The study now states (C) for $\mathbf Q=QS_V^{-J}$. Item 3 compares $\mathfrak G$ with $\Lambda(\mathbf Q_\gamma)\otimes1$ and then replaces $\mathbf Q_\gamma$ by $Q^\gamma$ on $\Lambda$ of the coarse and filled slots, which is W43 item 6. Item 9 names $U^0_N=\mathbf Q_{-1}$. The two bands lie in different blocks $(p+2D,\lambda)$ and both operators are block diagonal, so the errors add in quadrature and the factor in $\delta_N$ stays $M\varepsilon'_N$, as written.

## Smaller repairs

- *Hypothesis of item 2.* The block partition needs $b\ge2R$ and the item did not say so. It holds for large $N$ on the ratio range, and item 3 absorbs it in $N_*$.
- *Non-real twist.* Item 3 said $\mathfrak G=\Lambda^p(G^\gamma)\otimes1$ on every block with $\gamma=(-1)^{p-1}\lambda$. For non-real $\gamma$ the physical lift is built from $s_\gamma$ and is the restriction at $\bar\gamma$ in the convention of W43. Only $\gamma=\pm1$ enter item 3 and only the form $\Lambda^p(\cdot)\otimes1$ enters item 7. The study now says so.
- *Item 7, small $h$.* W32′ item 1 takes $h\ge4$ to make $n_\pm>1$. Here $p'=p+2D\ge6$, so $h\ge3$ and $n_\pm^2\ge2-2d^{-2}\ge1$, which is all that is needed. Blocks with $q_A=0$ have $T^A_J=1$ and an exact adjoint.
- *Constants.* The $N_*$ of item 3 is not explicit, and $\varepsilon'_N\le C_AN^{-A}$ has $C_A$ depending on $A$. The study says so. W43 supplies $m=2$ and $c_1=2$.

## What was rederived and checked

- *Against W43.* Items 2 to 4 of W43 give two layers, windows of radius $\lfloor\ell/4\rfloor$ and blocks of at most $2\ell-1$ sites, so $m=2$ and $c_1=2$. The error $72\theta''(r+1)$ is uniform on the ratio range, because $|J|\le2\theta(1)$ bounds $K'=Ke^{c(|J|g)^a}$ and the gap of the vacant set is bounded in terms of $\delta$. It needs $a=1/s_0>\frac12$, so the W42 cutoff must have $s_0<2$. This is now stated in (C).
- *Against W42.* (B1) and (B3) were reproduced in the exact form used here, with $F\psi=\Lambda P\psi\wedge\omega$ and the filled detail wedge placed after the coarse one. The phase ratio was $1$ and the image lay in the fine sea for $271$ pairs. (B2) holds with modulus $1$ for $|j_F|<3a/4$, and (B4) holds by the form of (B1). The placement (I) of W44 is the layout of W42, namely cells $c_i=i+\lceil Di/a\rceil$, $c'_l=l+\lfloor al/D\rfloor+1$, filled slots first.
- *Merge.* Prefix discrepancy in $(-2,1)$ and $g(X)-Xb/a\in[0,1)$ for all $1\le a<70$ and $a<b\le4a+3$, in exact rationals, with group $0$ retained. The proof of Lemma 1 was rederived. The angle bound $14\pi/N$ is loose but valid.
- *Variable cups.* A Temperley–Lieb model at spin $\frac12$, $d=2$, $\nu=-1$ built the block map $T^A_J$ with $q_A$ unequal across blocks, for $(o,m,q)$ lists $[(0,4,1),(4,4,2)]$, $[(0,3,1),(3,5,3)]$, $[(0,5,2),(5,5,1)]$ and three blocks with $q=1,2,3$, at $p=8,10,12$ and $k=1,2$. The image of $\eta_p$ or $\zeta_p$ had norm $1$. The error to the comparison word was $0$ when every block was aligned and was $d^{-k}(2-2(\nu/d)^{q})^{1/2}$ per misaligned block, for instance $0.433$ and $0.306$ at $k=2$, as item 2 of W20 says. At $k=1$ the bound $2sd^{-k}$ exceeds $1$ and tests nothing. This checks the structure and not the asymptotics.
- *Common phase and no $8\mid N$.* The exact equality (B3) makes the step phase one number. W32's $(-1)^Le^{-2\pi i\delta_L}$ does not occur.
- *Chains.* $N_l\ge(1+\delta)^{l-i}N_i$ makes $\sum\delta_{N_l}$ and the collars geometric. A label stable at $N_i$ is stable at every later size, since the label $j$ is fixed and the bound $3N/16$ grows.
- *W32′.* Lemmas 1 to 3 allow a different $q_i$ per block and $I_0$ on small blocks, and the rank count at $p=6$ is at one stage. Item 7 follows.
- *W35.* Item 4 there already covers any infinite set of sizes. (K) asks for $\mathcal K$, $J_s$, lifts, commutation, a collar $C^+$ and $W$, and items 4 and 6 supply each.
- *W23, free case.* H1 in label form is what the proof of Theorem 1 uses through $\Phi_{M}S^0=\Phi_N$. H2 with $\rho_\delta$ only changes the step count $\rho_\delta^{t-s}\frac\pi2<w$. The measured worst contraction over all components of all coarse modes was below $r(5-r)/(3+r)$ at all eight sizes tried, for example $0.98<0.99$ at $(50,51)$. H3 and (R) follow from (B1) and unitarity of $\mathbf Q$. H4 holds with $\delta_N=\varepsilon'_N$, $r_N\le mc_1\ell$ and the displacement $7/N$ of $P$. The ratio of sizes enters W23 only through H1, the step count, the collar and the sums, which is as the study says. Sampling in Theorem 2 needs $4\mid n$ and nothing else. The doubling is not used elsewhere in §§1 to 3 and §7.

## Qualifications

- *Conditional, and by how much.* Items 3 to 9 hold only if W42 and W43 do, and each of those has had one reading by its author and now one by me. Items 5 and 7 need (S) from W31 and items 6 and 8 need (L). All of W20, W31, W32, W32′ and W35 are proposed.
- *Not reviewed.* The second part of W43, apart from its interface with W44. Its statement of the seam rule for non-real $\gamma$ was noted in the second reading of W42 and plays no role here.
- *Not tested.* The block layer on a categorical model beyond the spin $\frac12$ check above, any half-$E_8$ data, any circuit of (C), any tower sum, and W25 and W24, which W44 itself says it did not reread.
- *Restrictions that bind.* The ratio must lie in $[1+\delta,C]$ for items 2 to 9. Constants and the error bound degrade as the ratio tends to $1$ or $\infty$ and nothing is claimed there. Item 1 holds at every size and ratio. Small sizes are excluded from items 2 and 3 by $N\ge72$, $b\ge2R$, $r_*\ge16$ and $N\ge N_*$.
- *Independence and path dependence.* The step $N\to M$ is not compared with any composite through intermediate sizes. Different chains give different $\mathcal K$, $W$ and $\mathcal M(I)$, and only $\mathcal B(I)$ is common. W42 gives no composition rule, so nothing more can be read out of it.
- *Rotation.* No covariance of the step is claimed. Shifts by multiples of four converge on labels through (S3) only.

## Integration check, 15 December 2026

The original and corrected targets agree on the subspace actually used in item 3. W43 item 5 excludes small error for the whole line bank at nonzero index, or uniformly over twists for one periodic circuit. It does not by itself exclude an approximation at a given twist. The reviewer's correction of (C) and the amended W43 seam rule agree. The new small-size convention in item 1 uses the existing $I_0$ rule on single groups when the prescribed partition is too large. It gives the same direct isometry and uses no asymptotic estimate. The register records independent readings of the cited inputs.
