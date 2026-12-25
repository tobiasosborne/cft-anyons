# Batch T9 · a fixed profile without averaging, and returns with memory

*First reading of `11a`, `11b`, `20` by Claude Opus 5.6, 25 December 2026. All three read in full. Nothing here is a verdict. Records: [11a](11a.md), [11b](11b.md), [20](20.md).*

## Ranked list

| Rank | Result | Grade | One line |
|---|---|---|---|
| 1 | 20 M1–M4 (with M5, M6, M9) | GOLD | For any self-turned local face with heat over any category, a compressed blocking step positive in both readings, log memory $O(\sqrt b)$ per edge, trace-norm control of words at any depth |
| 2 | 11b Outputs 4–6 | GOLD candidate, conditional on heat (6 also on a unit gap at all late sizes) | Marked, charged traces have first and second differences $O(1/i)$, $O(1/i^2)$. One word algebra, continuity and all real scale factors follow for local rules |
| 3 | 11a P3–P4 | SILVER, high | The same continuity by an independent route, $o(1)$ modulus only |
| 4 | 11b Outputs 9–11 | SILVER, high | Above a constant vacuum, a finite list of hidden unit levels keeps its length, $\kappa$ is constant, and closed spectra cannot recur without being constant |
| 5 | 11a P7 | SILVER | Top eigenvalues of matrices linear in single marks determine all ordered vacuum products, with no gap at the target size |
| 6 | 11b Outputs 7–8 | SILVER | Without a fixed profile the average has an absolutely continuous part in one compression, and at least linearly many independent vectors |
| 7 | 11a P11 | SILVER | From heat alone, a finite list of coupons on 7/10 of the ring sees any second low unit vector at every late size |
| 8 | 11a P6 | SILVER | Case of no hidden levels of item 4 |
| 9 | 20 M8, M10, M3a, M11 | SILVER | Rank bounds across a spatial cut in the PR161.3 norm, consistency with PR155 |
| 10 | 11b Output 12, 11a P1–P2 | SILVER | Marked traces determine the representation. Two one-sided comparisons saturate |
| 11 | 20 M7–M7a | SILVER, crux undecided | Charged words with changing punctures after the turn |

ORE: the selection criteria 11a (P), (O), (S), P5, P8–P10 and 11b (6), (7), Outputs 1–3.

## The five questions

**1. Is a fixed profile obtained without averaging?** No, in neither draft. Both obtain, for arbitrary categories, a compact *limit set* of marked closed records with an action of all real scale factors. The hypotheses are one local face $F=S(F)\ge0$ and bounded heat on one doubling orbit. With a uniform unit gap at all late sizes this includes the unit vacuum functionals. A single fixed vacuum *profile* (one state on one algebra of names) then follows from a signed mean, (P) or (S) in 11a and (6) in 11b. With a joint test or a simple joint peak its word vacuum is simple. It becomes a fixed closed record, with RT1's closed equalities, only if the vacuum words exhaust the heat at one circumference, or if the full marked record is selected. The signed means are not derived. I checked that (S) and (6), with exact endpoint values, equal minus or plus one half of the mean squared increment up to a vanishing term, and that (P) telescopes to the mean absolute increment. So they hold **exactly when** the tests become stationary along such windows (for (6), given the regularity of Output 5). They are the goal in scalar form and not weaker inputs. Nontriviality is not shown. The names are chosen by hand and may all become scalars.

**2. Do the twins agree?** Yes, in method, in conclusion and in what they cannot prove. The trace estimate is the same (put all marks in one strip, change the power of the empty strip) with different bookkeeping of the charge, PR132 B1 in 11a and PR167.1 in 11b. Both derive rigidity of closed spectra from one circumference by flatness against analyticity. No contradiction found. 11b is stronger on regularity, hidden levels and the average. 11a is stronger on the finite tests (P7, P11) and needs a gap on one orbit only for P9.

**3. Draft 20.** Positivity is obtained in both directions for the *same* stored tile, in every puncture. The error is in the reflection norm $\chi$ on tiles, in weighted trace norm on full rows and columns, and in a common multilinear norm for words in both readings that includes sums over joint outcomes. PR155 is respected, since the exact version pays $d_Y^{b}$ for strict faces and the compressed one is never exact. Against PR161, the upper bound across a spatial cut now stands in the norm of the lower bound, but as $e^{C\sqrt\ell}$ against $\ell^{c}$ and with different hypotheses. **The gap is narrowed and not closed.**

**4. The cut-off provers.** 11b was in a last audit of slot formulas in Output 4 and of the kernel of $G$ in Output 12. A resumed prover should first write the introduction and closing section, and prove explicitly that $B_0$ in (21) does not depend on the derivative order. 20 had just added M3a. A resumed prover should first check M7a ⟨1⟩1–2, then try the replacement of the energy cut described below. Neither file has a missing proof.

**5. The one idea for a fresh prover.** *Polynomial memory for the two-sided step.* Take draft 20 with a face $F=S(F)\ge0$ with bounded heat, over an arbitrary unitary fusion category. In M2 the flank projection $Q_h$ is an energy cut of the open interval, which costs $e^{C\sqrt b}$ states. The proof uses only that the omitted part $D=1-Q_h$ has small weight $\sum_pw_p\operatorname{Tr}(T_{p,2b}^{2b}D)$ in the thermal state of the $2b\times2b$ torus, with $w_p=\mathcal D1_{p=1}+d_p$. So let $Q_h$ be a spectral projection of the marginal $\rho_h$ of that state on $h<b$ cells. By the self-turn it serves both axes. Compression to an available subspace only lowers ordered eigenvalues, so the nested recursion M3 survives. *Prove that $\operatorname{Tr}\rho_h^{\alpha}\le Cb^{C}$ for one fixed $\alpha<1$, with constants depending on the category, the face and the heat bound only.* Then the log dimension per edge is $O(\log b+\log(1/\eta))$, and with the precision schedule of M3 the whole tower has polynomial dimension, positive in both readings, matching the form of the PR161.3 lower bound. Draft 25 E5–E5b gives the starting point, bounded mutual information of separated arcs in the thermal square with coefficients whose cube roots are summable, and an entropy $O(\log)$ for ring vacua. An entropy bound alone gives polynomial rank at fixed accuracy for one state. The recursion needs an order $\alpha<1$, because earlier tiles need precision $2^{-r-iq}$. If the bound fails for some face with heat, that face is an instructive obstruction. *The observation about $\rho_h$ is mine, checked only against the lines of M2–M3 cited. Draft 25 is unreviewed and I read only parts of its §§1–3 and E5b, not the proof of E5.*

## Conflicts
None inside the batch. One sharpening across batches: 20 (19) gives $O(\sqrt a)$ for the entropy where 25 E5b claims $O(\log a)$ for ring vacua. These are compatible, and the second is stronger where it applies. 11b Output 10 with trivial words agrees with PR156 CF4.

## Ideas worth keeping
- The reflection norm $\chi$ as the norm for an invariant domain of a Wilsonian step.
- Linear tests see ordered products (11a P7). The two-copy resolvent $K(i,j)$, whose Gram vectors are all words, with variational lower bounds by unrelated trials (11b Output 1).
- Selecting a fixed profile by an upper bound $o(n)$ on the rank of one observable across scales (11b Outputs 7–8).
- A moving closed spectrum above a fixed vacuum needs infinitely many hidden unit levels at every scale.
- The remaining freedom now sits in the choice of names. Coherent names across scales are the marked renormalisation problem.

## What would change if these survive review
- PLAN, "Average, profile and transfer", and `coherent-return/scale.md` §1: continuity and the action of all real factors follow from a self-turned local face with heat. Simple word vacua need the joint gap.
- PR161 row and "How much a step must remember": a model positive in both readings exists with $e^{O(\sqrt b)}$ states per edge.
- The handoff statement that no fixed point has been constructed stays.

## Proposed review order
1. `20` M1–M6 and M9. Attack M1 ⟨1⟩3–4, M3 ⟨1⟩2 and ⟨1⟩5.
2. `11b` Outputs 4–6 merged with `11a` P7. Attack Output 4 ⟨1⟩1–3 and $B_0$ in Output 6 ⟨1⟩1.
3. `11b` Outputs 9–11, replacing `11a` P6.
4. `11b` Outputs 7–8 and `11a` P11.
5. `20` M8, M10, then M7–M7a.

## What I did not do
I did not reopen the proofs of PR132 B1 steps 2–3, PR151 VR0, PR158 S §1, PR160 P.1 or PR175 Lemma H. I did not verify M7 and M7a of draft 20. I did not open the T8 drafts.
