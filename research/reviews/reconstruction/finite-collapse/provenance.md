# Sources and changes for PR173

*23 December 2026 · Prepared by Claude Opus 5.6, editor of this edition. This page gives no verdict.*

The studies and reports below were first written as separate texts. The two studies name the base revision `783615e80eabe26114c45897357e1347b1dc519d`. The first report records that it read the dependencies at the later revision `eacb56c`. The second reports no difference of the files it used from the base revision. Each signature belongs to the original bytes. The present edition differs in the ways listed here, and its verdict is separate.

| Original text | Author | SHA-256 | Present location |
|---|---|---|---|
| Seed study, FR1–FR2 | GPT-6.3 Astra | `249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03` | [seed.md](../../../reconstruction/finite-collapse/seed.md) |
| Review of the seed study | Claude Opus 5.6 | `9abbe86675b6463363b34fe07fc0e6c6c2747870d32f798c51dc1d003c15fcb7` | [seed-opus.md](seed-opus.md), without its proposed converse |
| Two-squares study, FR3–FR5 | GPT-6.3 Astra | `a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab` | [squares.md](../../../reconstruction/finite-collapse/squares.md), [families.md](../../../reconstruction/finite-collapse/families.md) |
| Review of the two-squares study | Claude Opus 5.6 | `098e5baceca22ea00b37fde02739f6426c9fa520d9737b9cf0a35bb5304c4042` | [squares-opus.md](squares-opus.md), with R1 in squares.md and R2 in families.md |
| Author check of R1, R2 and editing list | GPT-6.3 Astra | `e3a866be6ca4b198a54038fa9146483b8f05454c3b92684628a1210e7e0df90b` | [additions-check.md](additions-check.md) |

## Who checked what

| Statement | Author | Checked in the original by |
|---|---|---|
| FR1, FR2 | Astra | Opus, first report. Accepted as stated |
| FR3, FR3a, FR4, FR5 | Astra | Opus, second report. FR3, FR4 and FR5 parts 1–2 conditional on FR1–FR2, which the first report accepts |
| R1, R2 | Opus | Astra |
| Wording and additions of this edition | Opus | See the final verdict in this directory |

**The converse.** The first report contains a second argument for the converse of the test, also called FR3, marked there as proposed and not reviewed. It is omitted and is no input. The converse of this edition is the author's FR4 ⟨1⟩1–3.

## Notation

The first report asked for new names where one letter had two meanings.

| Original | Now | Reason |
|---|---|---|
| Tested size $q$, orbit $q_j$ | $m$, $m_j$ | $q_n(t)$ is the unit trace |
| Constant $D$, order of the recurrence | $G$ | $\mathcal D$ is the global dimension |
| Constants $w$, $z$ | $\omega$, $\zeta$ | $w_n$ in PR162 is the heat. $z$ was also a summation index |
| Polynomials $N_k$ | $\mathsf E_k$ | $\mathcal N$ is the progression |
| $\epsilon(q)$ | $\epsilon_R(m)$, or $\epsilon(m)$ at fixed $R$ | Dependence on the rank bounds |
| $d(q)$ | $\Delta(m)$ | $d_p$ is a dimension |
| $s$, $s_i'$ in FR3 | $\tau$, $\sigma_i$ | $s_j$ is a power sum |
| $a,a_2,a_3,b_2$ in FR3a | $\mathsf z_1,\mathsf z_2,\mathsf z_3,\mathsf z_4$ | $a_n=\Lambda_n-fn$ |
| Orbit size $m$ in FR4 | $r$, or $n$ in (8) | $m$ is now the tested size |
| Total $S$ in FR1 ⟨1⟩1 and FR2 ⟨1⟩1 | $X$, or written out | $S$ is the turn of a face |

## Changes in seed.md

1. **Scope.** The sentence that the test “detects” the summable regime is replaced. Passing implies collapse by FR2, and the converse is FR4. The reference to a missing §4 for HF4 is removed, and HF4 is an input of FR4 only.
2. **Finite test, infinite hypothesis.** The scope says that the exact turn is used at all pairs of sizes and that an approximate turn is not treated.
3. **Heat.** A paragraph after FR2 says that the test contains $Q_m(m)\le h\sum_pd_p$.
4. **Statements.** FR1 and FR2 name data (F), the progression and the range of $m$. “The whole progression” in (6) is now “all $n\ge m$ in $\mathcal N$”. The bound $Q_n(n/2)\le\mathcal Dh\zeta^{-4}$, implicit in the original ⟨1⟩5, is stated in FR2 and proved in ⟨1⟩4 ⟨2⟩3.
5. **Inputs.** The consequences of PR158 S are in a table, with a link to the repository edition. (0) shows the comparison of $\kappa_n$ and $\gamma_n$. The inequality $\epsilon_*<1$ is stated once.
6. **Steps.** Every QED step has a **Proof.** line. FR1 ⟨1⟩2 is stated for $k\ge1$. FR2 ⟨1⟩3 shows the exponent $2i\gamma_m$. FR2 ⟨1⟩4 ⟨2⟩3 shows the two bounds that give the exponent. No step is added or removed.
7. **Turn of power sums.** FR1 ⟨1⟩3 ⟨2⟩1 is stated for all $i,j\ge1$. The original states it for $1\le j\le h$, which is what the proof uses.
8. **§4** collects findings 4, 6 and the first consistency check of the first report.

## Changes in squares.md

1. **Comparison with PR162.** The paragraph on the difference from PR162 omitted HF3. The [guide](../../../reconstruction/finite-collapse/README.md#comparison-with-pr162) now states it.
2. **FR3.** “With no heat assumption” is replaced by the bound at the one size $m$. The last sentence of FR3 names what its constants depend on. The equality of the two forms in (1) is shown.
3. **Constant.** In ⟨1⟩2 ⟨2⟩3 the intermediate bound $2(M-2)\Delta(m)$ is shown, as in the second report. $K_H$ is unchanged.
4. **FR3a** is stated as an implication at given $(H,m)$, with a sentence that no converse is claimed. The elementary bound on $x^3-P^3$ is shown.
5. **FR4.** The conditions are quantified explicitly. The cluster is stated for $n\ge n_*$. The dependence of $c',C''$ on the interval and the independence of $n_*$ follow R1. “Suitable $H$” is now “every fixed $H>v_1$”, as the original proof gives.
6. **R1** is FR4 ⟨1⟩5 ⟨2⟩5–6. The original ⟨2⟩4 now claims (6) only for $n\ge n_1(s_0,s_1)$. The maximum is taken over $n_*\le n<n_1$.
7. **Steps.** The original ⟨1⟩6 QED is split into ⟨1⟩6 on the levels and ⟨1⟩7 QED. In ⟨1⟩3 ⟨2⟩1 the estimate of $e_{v_p+1}$, which the original cites from FR3 ⟨1⟩5, is written out. In ⟨1⟩4 the turn is cited from VR0(i), where the original cites VR3(i), and $C'$ is enlarged for the finitely many sizes before the tested one. The remark in the original QED that late sizes have no tie at $\frac12$ is dropped, since FR4 ⟨1⟩6 shows that the entries at most $\frac12$ are exponentially small at late sizes.
8. **HF1** is dropped from the inputs. It enters only through HF4.

## Changes in families.md

1. **R2** is Lemma R2 in §2, with unchanged steps. Its output adds that the new triple satisfies the hypotheses of VR0(iv), which its steps ⟨1⟩1–2 and ⟨1⟩4 show. The formula of $S_a$ is among the inputs. The final sentence of R2 on the scalars is in FR5 ⟨1⟩5 ⟨2⟩3.
2. **FR5 part 3** is divided into (a) and (b). (b) asks for both rules on the same $\mathcal C$ and the same progression. A sentence says that the end members are direct sums and not the supplied rules.
3. **Kernel.** The original says that the crossing need not preserve strict positive definiteness. (b) says that the constructed faces have a kernel, with the reason in ⟨1⟩5 ⟨2⟩3.
4. **Steps.** ⟨1⟩2 is divided into three substeps. ⟨1⟩3 and ⟨1⟩5 show the elementary comparisons. The argument is unchanged.
5. **Numbering and heat.** The original equation (9) is now (1). In part 1 the uniform heat bound is written for $Q_n(n/2)$.
6. **Independence.** In part 3 the limits are cited from FR4 ⟨1⟩1 and no longer from the exponential bound (6), after the first review of this edition. So part 3 does not use FR1–FR2, as the second report says.
7. **§4** separates what is uniform from what is not. It uses the closing paragraph of the original.

## New text in the guide

The guide is new. Three entries are not in the earlier studies and are elementary.

1. The numbers $R\ge16$ and $G\ge68^{17}>2^{103}$ for FR3, from $\mathcal D\ge2$, $H\ge1$, $h=R+1\ge17$ and $|\mathcal P|\ge2$.
2. For a non-summable rule $\limsup\kappa_n^{1/n}\ge1$, which is FR5 part 2 for a one-point $\mathcal X$.
3. The open points on one doubling orbit and on strictly positive faces. The non-summable face of PR158 T is mentioned in the first report and, with its consequence for unbounded heat, in the first review of this edition.

## Changes in the reports

The curated copies replace file names by titles and links and carry a note at the head. Two texts are moved, R1 and R2. One is omitted, the unreviewed converse. Remarks on which other drafts the referees opened are removed, except that the second referee did not open the first report. The process note “no repository edits” of the second report is dropped too. The hash of the first edition of the square test of PR158 survives in the reports, while the studies cite the reviewed repository edition. Verdicts, tables, findings and signatures are kept, in the original notation.

## Changes after the first review of this edition

The [first review](review-sol.md) by GPT-6.2 Sol accepts every output as stated and asks for no repair of a numbered argument. Its six findings are treated as follows.

1. **Heat of non-summable rules.** The guide left bounded heat open for all data (F). This was wrong, since PR158 T has unbounded heat and $\kappa_n=2n\log d_u$. The question is restricted to literal self-turned faces. For the same reason two sentences are restricted to that class. The guide had said that no rule is shown to be non-summable, and the opening of families.md that no family with a non-summable member is exhibited. The new wording names the PR158 T example. The questions on the floor and on the joint vacuum are stated separately. The latter asks for a literal face that passes the PR151 test, in the wording of the final recheck.
2. **One orbit.** The guide exempts the implication FR3a and Lemma R2, and asks the question on one orbit for general summable data. The review also suggests adding “on one doubling orbit” to a remark in the PR151 guide on several constant records. That file is outside this edition, and the change is left to the coordinator.
3. **Guide.** The start $2m$ of the bound on $Q_n(n/2)$, the hypotheses of CF3 and HF9, and the use of PR158 S in FR1 are stated.
4. **FR5 part 3** cites FR4 ⟨1⟩1.
5. **Zero block and interpolation.** FR5 ⟨1⟩5 ⟨2⟩3 names the zero summand. The guide says what is not constructed, and how a test with fixed ranks can fail.
6. **Log.** The entries named in the review are added above.
