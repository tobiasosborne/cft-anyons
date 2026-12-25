# Batch T8 · slots 05a, 05b, 32

*Claude Opus 5.6, first reader, 25 December 2026. All three drafts were read in full. These are first readings and no verdict is signed. Records: [05a](05a.md), [05b](05b.md), [32](32.md).*

**Outcome.** No draft constructs a nontrivial fixed point, and each says so. The value lies in three places: lifts of charged and joint neutral operations from bounded heat alone, a precise reason why sharp charges cannot be kept as probes at a passing rule, and an exact ordered step whose letters must be spread over arcs of positive fractional length. All results are for an arbitrary nontrivial unitary fusion category and a **supplied** face.

"Passing" means that the PR151 ratio holds. $\mathcal D=\sum_ad_a^2$, $m_p=\dim\operatorname{Hom}(1,Fp)$ and $N_p$ is the number of limiting zero levels of charge $p$.

## Ranked results

| Rank | Grade | Result | Hypothesis | Confidence |
|---|---|---|---|---|
| 1 | GOLD | 05b D with Lemmas 11–12, and 05a C′, C″. Evolved neutral operations are lifted on all punctures at once, and evolved charged ones between any two punctures. | Bounded heat | High |
| 2 | GOLD | 05b A, B and 05a D0, D. The charge of a macroscopic interval has law $d_a^2/\mathcal D$, and its variance leaves every bounded energy band. | 05b A: gap on closed heights. 05b B: bounded heat. 05a D: passing | High |
| 3 | GOLD | 05b E. Some neutral operation in every arc excites the vacuum at bounded energy. | Passing | Moderate to high, longest chain |
| 4 | SILVER | 32 M7–M8. A charge made on one microscopic end strand leaks above every energy. | Strict face, M8 also bounded heat, no gap | High |
| 5 | SILVER | 05b Lemma 13, Corollary 14, F. Letters fixed at finite size are tight at every depth, and the step maps a compact set onto itself. | Bounded heat. Passing for the charges | Moderate to high |
| 6 | SILVER | 32 M1–M5. An exact step on ordered words, finite cuts whose errors do not add up, and a tightness test at one row period. | Supplied face with the turn. Tight letters for the limit | Moderate to high |
| 7 | SILVER | 05a F, G. The analogous charged step, and a finite-memory bound that allows coincident letters. | Passing | Moderate |
| 8 | SILVER | 05a C, H. Access in bands above any prescribed energy, and a reformulation of PR180 (D). | C: passing. H: bounded heat | Moderate |
| 9 | SILVER | 05b C, G. Access at every late orbit size, and a countable dense list of local letters. | Passing for C, bounded heat for G | Moderate |

Lower grades: 05a E and 32 M9–M11 are ORE. 05b H (first half), 32 M6 and 32 M12 are SLAG **as fixed points**, because all energies vanish and charged vacua coexist. 05a Lemmas A and B repeat the reviewed RH2 and CA1.

## The five questions

**1. Is a step defined, and what is proved about it?** The answer is the same for 05a and 05b.

| Item | 05a | 05b |
|---|---|---|
| Step on a stated space of records with insertions | Proved for a supplied face, §5.1 E, §5.2 F | Proved for a supplied face, §11 F, (26)–(27) |
| Nonempty invariant set | Proved, §5.1 E ⟨1⟩3–5 | Proved, §11 F ⟨1⟩3 |
| Compactness and continuity | Proved. They give $\mathcal R\Lambda=\Lambda$ for a limit set | Proved, same conclusion |
| Enough for a fixed point | **Absent** | **Absent** |
| Nontrivial fixed point | **Absent**. The one shown is collapsed, §5.1 E ⟨1⟩4 | **Absent**. The one shown is collapsed, §12.2 H |
| Charges present | Proved in every member of the limit set **if a passing face is supplied**, F | The same, Corollary 14 and F |

The step reads one microscopic face on rings $2^dL$. It is exact with a growing hidden space, so it does not conflict with PR155. It is a shift in depth and selects no rule. Without a passing face the invariant set may consist of collapsed records only. No convexity or contraction is available, and averaging is excluded by PR152. Neither draft uses a neutral critical factor tensored with inert categorical data.

**2. Agreement and difference.** Both provers found the same obstruction by different routes. *At a passing rule the total charge $a$ of a macroscopic interval has the law $w_a=d_a^2/\mathcal D$, and its whole variance $w_a(1-w_a)$ leaves every fixed energy band at zero time. So the canonical sharp probes of PR152.1 violate RT1(iii). Keeping them without loss forces $N_p\ge m_p$ for every $p$, hence a weighted vacuum of at least $\mathcal D$, which is coexistence.* They also agree on access (as in PR184), on the charged lifts and on the step.

05b needs less: a gap on closed heights for the law, and none for the loss bound $(1-\rho)/\mathcal D$. It alone has joint neutral lifts, the spectator product that settles the scope of PR175 LM1, Theorem E, and tightness uniform in depth. 05a alone has the raw-endpoint lemma D0, stability under circuits of width $o(n)$, the criterion with more than $\mathcal D$ cuts, bands above any energy, the finite-memory bound and the reformulation of PR180 (D).

**3. Where they were cut off.** 05a was comparing its hypotheses with PR180 and exploring integer constraints and independence of the cutoff. 05b was trying to remove the gap from the heat-removal estimate. Nothing of either is in the files, and both files are complete. A resumed prover should first take 05b D and E in reviewed form and not derive them again. Then 05b continues with the gap-free estimate, and 05a with the selection of one member of the invariant set.

**4. What does 32 preserve?** It preserves ordered products of the restricted seam probes of M1, in all A70.1 channels, with adjoints and coincident times, under integer blocking $\mathcal R_s$. At finite size this is exact for any supplied face with the turn. In the limit it holds for letters in the tight algebra $\mathcal B_L$. RT1 follows only at a simultaneous fixed record, which is not shown to exist for an active rule. So 32 gives a **conditional form** of the ordered marked return. Its one unconditional fixed ordered record (M12) is collapsed. By M8 its own end-strand letters fail for every strict face with bounded heat.

**5. The idea for a fresh prover** *(mine, not proved)*. Use the probability $\rho_n$ that a macroscopic interval carries the unit label in the ground state. It is static and is read at one time. By 05b Lemma 7 and Theorem B, its limits satisfy
$$\mathcal D^{-1}\le\rho\le\mathcal D^{-1}\sum_pd_p\min(m_p,N_p).$$
It is $1/\mathcal D$ when the ground state on closed heights is simple and gapped, and $1$ in the collapsed phase. Assume bounded heat and a simple gapped unit ground. By PR168 a second vacuum is then a connected étale algebra $A$ in the centre. *Assignment.* Express $\rho$ through $A$. Decide whether $\rho=1/\mathcal D$ forces $N_p=0$ for every nonunit $p$ with $m_p>0$. Then look for an upper bound on $\rho_n$ below the next possible value, for a rule built from arbitrary categorical data, by reflection or by conditional probabilities as in 32 M7. This would replace one part of the spectral test by one static inequality. Two limits are known in advance. Algebras $A$ with no nonunit $p$ with $m_p>0$ are not seen, and M7 gives lower bounds, so the upper bound needs a new argument.

*Fallback.* Take the letters of 05b Corollary 14 as sources, the sector projections as probes and the step of 32 M2–M5. Ask for one fixed member in the limit set of a passing face, or for a proof that compactness cannot give one.

## Comparison and conflicts
- **No contradiction was found** among the three drafts. 32 M6 and M12 keep sharp charges at zero energy only because $N_p=m_p$ there, as 05a D(2) and 05b B require.
- **32's probe algebra is too sharp for an active rule.** It contains block-interval charges, excluded by 05a and 05b at a passing rule, and end-strand creations, excluded by M8. The smeared letters of 05b on arcs of positive fractional length are the right replacement.
- **Memory.** 05a G and 32 M3, M5 bound it for ordered words with coincident letters. PR161.2 excludes these. A referee should compare the three statements and keep one.
- **Other batches.** Slots 12a and 12b have the topic of 05b D. Slots 11a, 11b and 20 are nearest to 32. I did not read them or their records.

## Ideas worth keeping
- The spectator product. Tensor the chain with the original face to apply a theorem outside its stated scope, then restrict (05b).
- Two exact commutants in place of coupons, which makes finite duality a definition in every puncture (05b).
- Tightness decided at one row period (32 M4a).
- Rigidity of a separable product along a path of rules (32 M10).
- Conditional probabilities bounded below by strictness alone, at every even size (32 M7).

## Proposed review order
1. 05b D with Lemmas 11 and 12, with 05a C′ and C″ merged. Attack Lemma 12 ⟨1⟩1–3 first.
2. The no-go for sharp charges: 05b A and B, with 05a D0, the circuit statement and the count over more than $\mathcal D$ cuts.
3. 05b E. Attack ⟨1⟩3–4 first.
4. 32 M7 and M8, short and separate.
5. 05b Lemma 13, Corollary 14 and G, with 32 M1–M5 and 05a F, G.
6. 05a C and H as additions to PR184 and PR180.
7. 32 M9–M12 last, for technique only. M11 depends on PR165 G4–G7 with repairs R5–R7, and I did not open the repairs.

## What would change if these survive
- The PR175 row and handoff: "on the unit puncture" and "charged marks … open". The window and the bound on the speed do not change.
- The remark that the canonical probe algebra of PR152.1 is a natural choice for a return.
- The line on the ordered marked return, which becomes conditional on tight letters and one fixed member.

**Still open:** existence of a passing rule, one fixed member, the turned cone, speed one, a spatial turn for charged words, a gap without charge, and access on less than half the ring from a hypothesis weaker than the joint gap.
