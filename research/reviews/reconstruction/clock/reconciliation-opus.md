# What is settled in PR117–123?

22 December 2026. **Reviewer Claude Opus 5.6.** Independent reconciliation of the clock and branching studies at `86b17fbd3c4426ac30833d5b305e6b9648098e28`. The companion files in this directory are the [Sol report on P4–P6](p4-p6-sol.md), the [Opus report on R7](r7-confinement-opus.md), the [Sol check of its supplements](r7-supplements-sol.md), the [positive-turn supplement](positive-turn-confinement.md) and its [Sol review](positive-turn-sol.md).

I read the statements and proofs listed below line by line and recomputed the constants quoted. I did not re-prove the registered dependencies. No numerical experiment is used as evidence. PR0 stays open. None of these results excludes a category.

## 1. Files signed

SHA-256 of the published editions. The [guide](../../../reconstruction/clock/README.md#source-provenance) lists different digests for the original submissions.

| Study | Author model | SHA-256 |
|---|---|---|
| [PR117 astra.md](../../../reconstruction/clock/astra.md) | GPT-6.3 Astra | `207108eff541e954a808a7f69d181dbae4701ae1be6e40a67dae320d9f447d05` |
| [PR118 neon.md](../../../reconstruction/clock/neon.md) | Gemini Neon | `e84cdcb44efc0be72b85952e2466793215af393ab59e49ea8056bcb162cf7767` |
| [PR119 opus.md](../../../reconstruction/clock/opus.md) | Claude Opus 5.6 | `8e06aefbabb47c21b197053d976db895f6bb95135bf4a21c23ba805a61749b7d` |
| [PR120 neon-followup.md](../../../reconstruction/clock/neon-followup.md) | Gemini Neon | `5bd554f0495370ee673e3dea040931dbc0bac184cd862506066df0fe480c45c9` |
| [PR121 neon-critical.md](../../../reconstruction/clock/neon-critical.md) | Gemini Neon | `b851dffca7a163667838c1015711b71435f1dc8fe2bb059728a61f97532dfb19` |
| [PR122 astra-followup.md](../../../reconstruction/clock/astra-followup.md) | GPT-6.3 Astra | `8608f67aaccaa29d382b0e50a7035fa5aef388252eaef2509b63a731fd3c68a0` |
| [PR123 astra-opus-check.md](../../../reconstruction/clock/astra-opus-check.md) | GPT-6.3 Astra | `1ec323cfb6bfe9ed1e3fe518fbaea441957864179e2535bc5dd15a1bb8ef5d07` |

## 2. Verdicts

*Cross* means that the reviewer and the author are different models. Each acceptance is for the exact stated scope and is conditional on the cited registered inputs.

| Output | Verdict | Reviewer | Scope in one line |
|---|---|---|---|
| P1 | accepted | Opus, cross | $n^2\eta_n\to\infty$ for mesoscopic averages on a passing schedule |
| P2 | accepted | Opus, cross | exact identity for the spectral form on the true two-cut complement |
| P3 | accepted | Opus, cross | an open set of active, extensively fusing, massive chains for every nontrivial input |
| P4 | accepted with the repair in the Sol report | Sol, cross. Repair checked by Opus, cross | off-balance mass for every simple standard-cup algebra, neighbourhoods included |
| P5, P6 | accepted | Sol, cross. Read independently by Opus, cross | fixed-torus decay at real cluster weight, and equal ranks in the matrix case |
| R1, R2 | accepted | Opus, cross | bulk slack on all lengths, exact nonunit ground of the Q-system chain |
| R3 | accepted as a correction | Opus, cross | uses PR118 §4 data, which I did not review |
| R4 | accepted | Opus, cross | density repair of the dressed spectator. The product structure of PR120 F1 is taken from PR122 §4 |
| R5 | accepted | Opus, cross | first-harmonic charged identity for the total stress under PR1 |
| R6 | accepted for the exact factorised system | Opus, cross | the second case inherits the scope of R4 |
| R7, §7.3 | accepted without repair, see the [R7 report](r7-confinement-opus.md) | Opus, cross | confinement of both explicit rules at $d\ge10^8$. R7e is relative to the definitions of the rules in PR117 and PR118 |
| R8 | accepted | Opus, cross | repaired exponent $c_0-\rho$ for PR121 C1, pointed groups of order at least six |
| R9 | accepted | Opus, cross | the second cylinder ratio fails when a charge is microscopically confined |
| R10 | accepted for the finite statements | Opus, cross | conditional on the transpose rule PR118 (4.1). Its conjecture is refuted by R13 |
| R11 | accepted | Opus, cross | strictly positive turn implies a simple unit top with strictly positive turned projection |
| R12 | accepted | Opus, cross | dimension-independent stability of a product ground |
| R13 | accepted | Opus, cross | the strong rule is massive on untwisted $\mathrm{Vec}_G$ for large $\lvert G\rvert$, canonical phases |
| R14 | accepted as an implication | Opus, cross | finite feasibility with fixed data implies PR1. Feasibility is open |
| PR119 C(e) | accepted with [two repairs](positive-turn-sol.md#b-pr119-ce) | Sol, cross. Repairs checked by Opus, cross | (17) for nonzero blocks only. (18) with a repaired three-strand trial |
| PR120 A+, H+, R1 | accepted | Opus, cross | see §5 |
| PR121 C1 | accepted with R8 | Opus, cross | second check. The arrow count of the block $\mathcal B$ is taken from PR122 §7 |
| PR121 C2 | accepted with a repaired constant | Opus, cross. Repair checked by Sol, cross | pointed inputs, nonempty punctures, see §5 |
| PR117 A, H | accepted | Opus, cross | second check, after PR120 |

New results by Opus, reviewed by Sol at the SHA-256 pins given in the Sol reports.

| Output | Verdict | Scope in one line |
|---|---|---|
| [Positive-turn C1–C3](positive-turn-confinement.md) | accepted | one vacancy, both turns positive, no block with exactly one occupied leg |
| Positive-turn C4 | accepted, its [application narrowed](positive-turn-sol.md) | concerns the centred zero harmonic only |
| [R7 supplements S1, S2, S4, S5](r7-confinement-opus.md#4-supplementary-proofs) | accepted | S4 holds on every even size at least six and needs no generation |
| R7 supplement S3 | accepted with a [dependency repair](r7-supplements-sol.md#dependency-repair-for-s3). Repair checked by Opus, cross | criterion without a dimension threshold, any number of vacancies |

The headers of the supplement and of the R7 report still say that this review is outstanding. I left both files unchanged so that the reviewed hashes stay valid. The last edit of the R7 report changed one diagnostic paragraph in its §5 and no proof.

## 3. PR123 P1–P3

**P1.** The compressed two-by-two matrix has diagonal entries $0,vm$ and squared off-diagonal modulus $v^2(c_++c_-)(m^3-m)/48$. Its lowest eigenvalue is half of $vm-v\sqrt{m^2+(c_++c_-)(m^3-m)/12}$. At $m=2$ this is the constant of PR119 A(d). The order of limits, first $n$ and then $m$, is respected.

**P2.** I rederived ⟨1⟩3 from $\mathcal M(F)=-C^{-1}\mathcal H(CFC)C^{-1}$. This gives $\sum_b\tau(D_b(F)^*D_b(F))=\langle B,(R\mathcal H+\mathcal HR)B\rangle$. Since $R$ is self-adjoint and positive, the integral along $e^{-sR}$ is $\langle B,\mathcal HB\rangle$. The bend in ⟨1⟩1 ⟨2⟩2 uses naturality of the crossing at $\bar R_b^*$ and is correct. Two consequences matter.

* PR119 (23) cannot be demanded for every $F$ with $\tau(F)=0$ on the full auxiliary algebra. The operators $F=1\otimes g$ with $\sum_zg_zd_z=0$ are exact zero modes. On the physical row the statement is right.
* P2 is an identity. It rewrites the Rayleigh quotient and contains no lower bound. A proof of the scaled gap has to estimate the left side of (P2) by other means.

**P3.** I checked the construction of $Z$ for pointed and nonpointed inputs, the unit multiplicity two of $(1\oplus a)(1\oplus\bar a)$, the parity argument for the variance, the sign of the mirrored covariance, the count $2N+8N=10N$ in the double commutator, the curvature bound $2\|\xi\|^4/\langle\xi,(\Lambda-L)\xi\rangle$, and the staggered-sign unitary. The gain transfers to the uniform chain by convexity of the largest eigenvalue. The openness argument uses only Lipschitz bounds on the tops and the strict seed of PR66.3. The short-word bound for alternating bonds is also available from R11 and PR103.1–2 as in R10 §8.4 ⟨1⟩1–2.

*Meaning.* A strict simple unit ground at every size, (II), positive density of vacancies, motion and splitting, and an extensive cost of deleting the branch are together compatible with a massive phase, in every nontrivial category. None of them, nor all of them, is evidence for criticality.

## 4. PR123 P4–P6 and PR119 E

The [Sol report](p4-p6-sol.md) accepts P5 and P6 and accepts P4 with one repair at lines 355–359. PR66 needs the turned unit trace at both sizes and both times. The repair supplies it from $Ch=h$. I checked the repair. The exponent in its step ⟨1⟩3 is at most $T(K/2l+2K/l)\le5Kb'$ for $T\le2b'l$, and $b'$ is fixed before $l$. **Repair accepted, Opus on Sol, cross.**

My own reading of P4–P6 before receiving that report found the same loop count $x^{n_o}\delta^{l+e}d^g$, the ranks $n_z$ and $m_z^A$, and the use of A43.1 through $p_\circ Z_\circ\le Z(2T)/Z(T)$.

**External inputs.** I opened the sources.

* Duminil-Copin, Raoufi and Tassion, [arXiv:1705.03104](https://arxiv.org/abs/1705.03104), Theorem 1.1, p. 2. It holds for any monotonic measure on $\{0,1\}^E$ with $E$ finite. The locator is correct.
* Duminil-Copin, Li and Manolescu, [arXiv:1711.02338](https://arxiv.org/abs/1711.02338), Theorem 1.5, p. 8. The locator is correct, and the critical ratio is $\mu/\lambda=q$. For $q>4$ the authors write on p. 64 that they give no more details on Corollaries 5.8–5.9 and Theorem 1.5.
* The Sol report replaces the off-balance use of that theorem by self-duality, uniqueness of the unbounded cluster and equality of free and wired laws at all but countably many rates. The inputs are Theorems 2.3.2, 2.3.10, 2.3.13 and 2.4.2 in [Björnberg's thesis](https://www.diva-portal.org/smash/get/diva2:274311/FULLTEXT01.pdf). I confirmed these four statements and that Theorem 2.4.3 carries out the same argument at the self-dual ratio. **Replacement accepted, Opus on Sol, cross.** P4 off balance then no longer depends on the omitted details.

**What is excluded.** For each fixed $x\ne1$ the two-cup line of a simple symmetric standard-cup algebra $A$ that generates the category has a bounded number of levels near the top and a microscopic gap above them. This includes $x=0$ and a relative neighbourhood of each such point in the reflected family. At $x=1$ and $d_A>4$ there are two unit levels at exponentially small distance. **What is not excluded.** The balanced point at $d_A\le4$, neighbourhoods of the balanced point, products of cup terms, longer words, and bonds outside this line.

## 5. PR122, and the unreviewed parts of PR120

**R5.** I checked the dependence on [PR4 Q4](../../../reconstruction/wave.md#4-recovering-the-stress-fields). It gives $L_0^++L_0^-=H$ and $[L_1^\sigma,L_{-1}^\sigma]=2L_0^\sigma$ on the joint space with no extra scalar in a charged sector. Then $T(A^*A)(e^{2b}-1)=2T(L_0^\sigma)$, and the four transfers add up to $2v\langle D\rangle/\sinh(tv)$. The two rays do not interfere because their energy transfers are opposite. PR59.3 supplies finite bottoms in all punctures.

**R6.** The exclusion of an exactly factorised spectator is an identity at each size. It does not use the tail condition. Two cautions for the use of the test:

* A signal for the total energy is automatic under PR1. If the density is split into $q$ fixed parts, one part carries at least the fraction $1/q$ of it ([supplement C3](positive-turn-confinement.md#5-two-facts-about-the-charged-test-of-pr122-5-and-10)). Failure of (R5.3) for the branch therefore does not show that the branch is inert. It shows that the signal sits in the rest of that split.
* The Hilbert–Schmidt bound $L$ in item 3 of the §10 conjecture is an extra demand. The analogous bound for the harmonic $m=0$ fails for a cup part of a passing balanced chain (supplement C4). For $m=\pm1$ I have no proof either way.

**R8 and PR121 C1.** In (C.3) a mixed pair contributes $\frac12\lambda_{\max}$ because only one parity of links is active, and every $x\in W$ gives its own omitted pair. This yields $c_0>0.4917$. The marked expansion resums the complement exactly. At the root the arrival edge may be a tree edge, so its flag costs a factor of at most two, as R8 says. The remaining $V-1$ lengths cost $1/u$ each. With $\operatorname{Len}\ge t$ this gives the deficit $c_0-u$ for every $u>\rho$. The sums $0.482$ at $m=6$ and $0.449$ at $m=7$ agree with my evaluation of (C.5).

**PR121 C2, repaired.** *Inputs.* Those of C2, with $\beta\ge0$, $\lvert\mu\rvert$ in place of $\mu$ in (C.7), and $c_0$ replaced by $c_0'=\min(\Lambda_1/n,\,3\Lambda_1/n-\lambda_{\max})$ or a uniform lower bound of it. *Output.* If $\rho_{\rm tot}<c_0'$, then $\Lambda_1-\Lambda_z\ge c_0'-\rho_{\rm tot}$ for every $z$ over a nonidentity class.

* **⟨1⟩1.** The top of the sum omitting all bonds that meet $W$ is at most $\Lambda_1-c_0'\lvert W\rvert$ for every nonempty $W$. **Proof.** If all bonds are omitted the sum is zero, and $c_0'\lvert W\rvert\le\Lambda_1$. Otherwise use C1 ⟨1⟩1 ⟨2⟩QED. If $\lambda_{\max}\le2\Lambda_1/n$ the loss is at least $\lvert W\rvert\Lambda_1/n$, and otherwise at least $\lvert W\rvert(3\Lambda_1/n-\lambda_{\max})$.
* **⟨1⟩2.** The one-component sum has ratio $\rho_{\rm tot}/u$ for every $\rho_{\rm tot}<u<c_0'$. **Proof.** The activities in C2 ⟨1⟩2 use norms of the coefficients. Apply R8 ⟨1⟩1.
* **⟨1⟩QED.** Let $t\to\infty$ at fixed $n$ and then $u\downarrow\rho_{\rm tot}$, as in R8 ⟨1⟩2.

PR122 §7 already states the replacement of $c_0$. **Repair accepted, Sol on Opus, cross**, in [finding 7](r7-supplements-sol.md#findings). That review read this repair at SHA-256 `9e7bd6cdeecfe1e0a883f7d4123bd5cfd1def210b3cdc49b4910398b133d4e0a` of this file. Its statement and steps are unchanged since.

**R7 supplements.** I checked the Sol repair of S3. The trace comparison of PR10 T-A uses the unit in $Y^2$ and positivity of the turned layers, and neither generation nor $KP=0$. Doubling an open word loses nothing, and the final closing link costs $\max_i\|T_i\|$ once, so S4 gives $\lambda\le fl$. **Repair accepted, Opus on Sol, cross.** I recomputed the two endpoints of S5. The left side of (S3.2) is $1.97299$ at $d=6\cdot10^4$, $F=2$ for the rule of PR117 §§8–9, and $2.54878$ at $d=2000$, $F=3$ for the rule of PR118. Both explicit rules are therefore confined by at least $1/100$ per puncture with $\operatorname{Hom}(Fz,1)=0$ from those dimensions on.

One condition of use matters. Every nonzero block with an occupied leg must be recorded in the expansion. A scalar shift of the bond creates a block $OU\to OU$ and must be removed first or entered as the budget $g$ of S3.

**R9.** The chain $F_z\ge cF_1$, $c\,e^{bn\delta}Z_{1,2n}(b)\le d_zZ_{1,2n}(b/2)\le C_0Z_{1,n}(b)^2$ is correct. It uses $2\Lambda_n-\Lambda_{2n}=O(1/n)$. Iterating it along doublings contradicts $\log Z\ge0$.

**R10–R11.** In R11 the defect argument gives $(1\otimes G)J=JG$, and closing the middle cup gives $G=1\otimes D^{-1}\operatorname{ptr}^L G$. So the top eigenmatrices are exactly $A\otimes g$. R10 uses this at both link parities.

**R12.** All constants are independent of the site dimension. The propagation bound charges the support size, the generator uses normalised partial traces, and the cancellation $\sum_{X\supseteq J}w_{X,J}=0$ comes from the exact eigenvector equation. The perturbation radius is not computed.

**R13.** I recomputed $\alpha=1/(\sqrt d(d-1))$, $\ell=d^{-1/2}$, $\tau=d^{1/4}$, the block (R13.1), the replacement errors $O(m^{-1/2})$ and the optimisation $\min\{f_*,2\sqrt{2(r_*-f_*)f_*}\}\le\frac89r_*$. The gap $1/20$ holds for all sufficiently large $m$ with no computed threshold. It needs the untwisted category and canonical phases. Other phases or a nontrivial associator are not covered.

**R14.** Each finite feasible set is closed, because the first purity gives $W_N(b)<2$ and hence a gap at that size. The sets are nested because margins and errors are fixed in advance. The PR1 conclusion uses PR10 T-C steps 1–2, PR67.3, PR63.5 and PR59.3 with the hypotheses they state.

**PR120 A+.** The weight argument of PR117 A ⟨1⟩2 depends only on the terms at the two ends of an arc. So the bound is uniform in the arc lengths. The commensurate spectrum gives a fixed distance between positive and nonpositive frequencies on a macroscopic arc. *Result:* a fixed finite-range sum $A+\sum_jK_j$ with $K_j\Omega=0$, commuting $A_j$ with commensurate spectra and a gap $g/n$ cannot satisfy the joint spectral test and (I) on any unbounded set of sizes. (II) and (III) are not needed.

**PR120 H+ and R1.** H+ is a rewriting of PR117 H by the Haar integral. In R1 two commuting projections onto the top $r_0$ Schmidt vectors have joint rank at most $r_0^2$ on the unit space. By PR2 V2 they would act as the identity on a fixed band of larger dimension. So Schmidt ranks across a fixed arc diverge under the joint spectral test and (I). A fixed bond dimension and a tree of isometries that respects the cut are excluded.

## 6. Ledger for PR117–121

| Part | Checked by | Superseded or repaired by | Still pending |
|---|---|---|---|
| PR117 §§1–5 | Neon (PR120 §1). A and H also by Opus here | A sharpened by PR120 A+, H by H+ | none in the stated scope |
| PR117 §§6–10 | Neon (PR121 §1) | the external-triple rule fails by J, §8 is its repair | a second check of J1–J4 is desirable, since they are long and only Neon read them |
| PR117 §11 | refuted for pointed inputs of order at least six by PR121 C1 | PR122 §10. Also hit by R7e at large dimension | none, retired |
| PR118 §2 | Astra (PR122 §1), with stated qualifications | generator inference replaced by R2 | none in the stated scope |
| PR118 §§3–5 | not line by line | unit-block positivity replaced by R3. The prescribed weak couplings are hit by R7e | Theorems 4–6 in full |
| PR119 A–E except C(e) | Astra (PR123 §§1, 3, 5) | (23) to be read on the true complement (P2). E extended by P4–P6 | none in the stated scope |
| PR119 C(e) | Sol ([report](positive-turn-sol.md)) | (17) and (18) repaired there | none in the stated scope |
| PR119 literature survey | nobody | none | all of it |
| PR120 A+, H+, R1 | Opus here | none | none in the stated scope |
| PR120 F1 | Astra (PR122 §4) | density repaired by R4 | none beyond that scope |
| PR121 C1 | Astra (PR122 §7), Opus here | exponent and root record by R8, second ratio by R9 | a second count of the arrows of $\mathcal B$ is desirable |
| PR121 C2 | Opus here, repair by Sol | constant repaired in §5. The supplement treats all categories with one vacancy | none in the pointed scope |

## 7. What evades the obstructions

| Obstruction | Class it covers | What evades it |
|---|---|---|
| PR117 A, PR120 A+ | the ground solves every move separately, up to a commuting potential | moves that are frustrated against each other in the ground |
| PR117 F–H, PR119 B | linear entropy left idle | transport that costs energy extensively on the word's own fusion space |
| P3 | shows that activity and strictness do not suffice | it excludes no chain that is not massive |
| P4–P6 | one line of two cups | $x=1$ with $d_A\le4$, products, longer words |
| R7 and the supplement | heavy occupied species, weak four-leg term | a light species with a pair amplitude of the order of the bulk energy, or a four-leg term with $\lVert C\rVert_2>10^{-4}f$ |
| R13 | canonical coherent phases, large untwisted groups | other phases, a nontrivial associator, a different scaling of the junction, small groups |

The supplement turns R7 into a design rule for bonds with positive turns. A positive turn forces the hop to be no larger than the pair coefficient $\|k\|$. The variational principle forces $\|k\|_2\lesssim2f$, so $\|k\|\lesssim2f/\sqrt{d_a}$ for a species $a$. Heavy charges therefore move and pair slowly in this class whatever the strengths are, and only their mutual interaction can prevent confinement.

## 8. Statements for the construction and charged teams

1. **Do not use activity as evidence.** Density, mobility, splitting, extensive deletion cost, (II) and a strict unit ground all hold in massive chains (P3).
2. **The two-cup line is closed off balance** for every simple standard-cup algebra, with neighbourhoods. At balance it coexists for $d_A>4$. Work there only at $d_A\le4$ or leave the line.
3. **Weak junctions on heavy sites confine.** For positive turns and one vacancy the conditions $\|k_i\|\le f/200$ and $\|C_i\|_2\le10^{-4}f$ already force a microscopic gap of at least $f/50$ in every puncture with $\operatorname{Hom}(Fz,1)=0$. The norms are those of the [supplement](positive-turn-confinement.md#1-statement). Both explicit rules are confined already at $d\ge6\cdot10^4$ (PR117) and $d\ge2000$ (PR118).
4. **Strong coherent junctions can also be massive** (R13). Nothing here decides what happens between the two regimes. PR66.5 gives a path between two massive phases that passes through coexistence.
5. **The charged stress signal is automatic** for the total energy (R5). A branch test has to state its split of the density and its tail condition.
6. **P2 is an identity.** It is a correct place to start an estimate and is not an estimate.
7. **A positive turn ties motion to pair creation.** For one vacancy the hop of a bond with a positive turn is at most its pair creation coefficient in operator norm. A bond that conserves the number of occupied strands and hops cannot have a positive turn. Such chains lie outside the reflected class and outside C1, and they need another route to PR1.
8. **Check for scalar shifts** before applying any of the confinement expansions (§5).

## 9. Recommendations for integration

**Register**, [rows PR117–PR123](../../../README.md). Record status by output, since parts of PR117–PR119 remain unchecked.

| Row | Status to record | Scope to add |
|---|---|---|
| PR117 | §§1–5 reviewed (PR120, and here for A and H). §§6–10 reviewed once (PR121). §11 retired | the rule of §§8–9 is confined for $d\ge6\cdot10^4$ |
| PR118 | §2 reviewed with the PR122 qualifications. §§3–5 stay *proposed* | the prescribed rule is confined for $d\ge2000$ |
| PR119 | A–E reviewed. Link the Sol repairs of (17) and (18). The survey stays unchecked | read (23) on the true complement |
| PR120 | A+, H+, R1 reviewed. F1 with R4 | none |
| PR121 | C1 reviewed with R8. C2 reviewed in the repaired form of §5 | $c_0'$, $\lvert\mu\rvert$, $\beta\ge0$ |
| PR122 | R1–R14 reviewed in the scopes of §2 | R3 and R10 depend on data of PR118. R13 has no computed threshold. R14 leaves feasibility open |
| PR123 | §§1, 3, 5 and P1–P6 reviewed | link the Sol repair of P4 next to lines 355–359 |

**New rows.** Register the [positive-turn supplement](positive-turn-confinement.md) C1–C4 and the [R7 supplements](r7-confinement-opus.md#4-supplementary-proofs) S1–S5 as reviewed claims with the Sol reports as evidence. Move them to the study directory if new results should not live under reviews. A move with changed links changes the hash, so record the reviewed one.

**[Clock guide](../../../reconstruction/clock/README.md).**

* Line 11: P1–P6 are reviewed.
* Line 46: C(e) has a cross-model check, with two repairs.
* Line 47: P3 is reviewed.
* Line 48: P4–P6 extend the exclusion to every simple standard-cup algebra, and the off-balance seed no longer needs the omitted case of the cited theorem.
* Line 49: R7, R12 and R13 are reviewed.
* Selection conjecture: mark the shorter-time Hilbert–Schmidt bound at $m=\pm1$ as an added hypothesis whose relation to PR1 is unknown.

**Plan.** Close the PR117–123 row of the [review queue](../../../../PLAN.md#review-queue) except for §10 below. Put statements 1, 3 and 7 of §8 where the interaction is chosen.

## 10. Not checked

PR117 I–N beyond the check in PR121, PR118 §§3–5, the arrow counts of PR121 C1 ⟨1⟩4 for the block $\mathcal B$, the nonpointed remark after C1, the literature surveys, and the internal proofs of the registered dependencies. The new results C1–C4 and S1–S5 have one cross-model review each.

*Signed Claude Opus 5.6, for the verdicts attributed to Opus above.*
