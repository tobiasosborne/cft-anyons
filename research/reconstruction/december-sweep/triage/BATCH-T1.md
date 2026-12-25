# Batch T1 · floors and witnesses · summary

*Claude Opus 5.6, 25 December 2026. Slots 16, 02a, 02b, 18, all read in full. Records in this directory. I read no record of another batch. "Holds" means that I checked the step by hand, not that the result is reviewed.*

## In short

**For every nontrivial unitary fusion category there is one fixed, strictly positive, local self-turned face with bounded heat, a unit gap and a floor for $\kappa_n$.** The proof in 02a A–D survives a hand check. The floor comes entirely from a neutral free-fermion factor. The category sits beside it in a contracting face and plays no part. So the first half of the handoff's "precise question" has the answer yes, and the question was too weak. What remains is the joint inequality $Q_n(Kn)\le2-\delta$, which no draft reaches.

**This was already claimed in the repository.** PR182 UG0(ii), `research/reconstruction/december-proposals/unit-gap.md`, unreviewed, has the same construction. Its neutral factor equals that of 02a up to a scalar and a change of basis that keeps the cup. Neither 02a nor 16 mentions it. 02b does, and does not use it. Novelty lies in the completeness of the proofs and in the other results.

I found no fatal error in any of the four drafts.

## Ranking

All results are for every nontrivial unitary fusion category. All are proposed.

| | Result | Grade | One line |
|---|---|---|---|
| 1 | 02a A–D | GOLD | One fixed strict face, heat at all even sizes from four, unit gap, $\kappa_n\ge b_*>0$, $\kappa_n\to\pi/6$. Not new as a claim (PR182 UG0(ii)) |
| 2 | 16A–E | GOLD | Another fixed strict face with $\kappa_n\ge\theta>0$ at every even $n\ge4$, from an entropy bound and the turn, with no exact spectrum. No heat bound |
| 3 | 02b B1, B2, B9 | SILVER, high | $e^{f(F)/2}$ is a norm on Hermitian self-turned coupons, at most the operator norm. Every nonzero face has nonzero transfers |
| 4 | 02a E, F, H and 02b B12 | SILVER, high | A full norm ball about every nonzero neutral face fails the joint test, for perturbations of any sign and without a heat hypothesis. Extends PR171 |
| 5 | 02a I, J | SILVER, high | A limit of joint witnesses keeps a universal share of activity outside every neutral corner, at every block size |
| 6 | 18 M, S | SILVER, high | For strict families, selection by compactness is false or its hypothesis is never met |
| 7 | 02b B3, B4 | SILVER, high | Near neutral and corner faces, puncture $p$ carries $v_p$ copies of the unit spectrum up to exponentially small errors |
| 8 | 02a N, N1 and 02b B10 | SILVER | Vertex replacement costs a fixed factor per vertex. A joint witness at size $n$ is stable in a ball of radius of order $n^{-2}$ |
| 9 | 02a O and 02b B11, B13 | SILVER | Neighbourhoods of all corner faces fail. Distance from them at each block size, and finite certificates of failure |
| 10 | 18 U | SILVER | In that counterfamily every witness sequence has lost its unit gap at earlier sizes |
| 11 | 16G | SILVER | On the face of 16, a neutral word on a fixed fraction of the ring puts weight at least $1/6$ in a fixed positive energy band |
| 12 | 16F | SILVER | On that face, a conserved integer costs at least $cl^2$, without heat |
| 13 | 02a G | SILVER | An explicit lower bound for transfers of nonzero faces. Partly the same as 02b B9 |
| 14 | 18 A, B | SILVER | Strict neutral factors with one or several vacua at will |
| 15 | 02a K–M and 02b B5, B6, B8 | SILVER | Fixed corner faces with a kernel, a floor and slow correlations in nonunit labels |
| 16 | 16H, 16I and 02b B7 | SILVER | A second proof of the floor in 16, a further study of its face, and strict moving witnesses |

Lower items (02a N2, P, Q, 16J, 16K, 18 P) are graded in the records.

## 1. The three floors

| | 16 A–E | 02a A–D | 02b B5–B6 | 02b B7 |
|---|---|---|---|---|
| Strand | $v\bar v\otimes\bigwedge\mathbb C^2$, $v$ the sum of all simples | $(1\oplus z\bar z)\otimes\mathbb C^2$, $z$ the sum of all simples | $w\bar w$, $w$ the sum of all simples | same as B5 |
| Face | $H_0\otimes G_0+H_1\otimes G_1$, $H_0=1+R_wR_w^*$, $H_1$ the vacancy projection | $M\otimes H_s$, $H_s$ contracting | corner face with critical Ising weights on unit against nonunit labels | $F_n=B_0+n^{-3}(1+R_uR_u^*)/(1+d_u)$ |
| Fixed or moving | **one fixed face** | **one fixed face** | **one fixed face** | **moves with $n$** |
| Strictly positive | yes | yes | no, has a kernel | yes |
| Bounded heat | **not proved** | **at all even $n\ge4$** | yes | only up to the size $n$ of the witness |
| Unit gap | not proved | yes | yes | at the size of the witness |
| Floor | $\kappa_n\ge\theta$ at every even $n\ge4$ | $\ge b_*$, limit $\pi/6$ | limit $\pi/6$ | $\ge\pi/16$ at size $n$ |
| Joint test | undecided | fails, $\liminf Q_n\ge\mathcal D$ | fails | fails at late sizes |

**All are real and all meet the definition of a local self-turned face in PR151 VR0(iv).** I checked the turn, positivity, generation and the seam. The strands all have multiplicity or are reducible, which PR151 allows. Nothing is shown for a multiplicity-free site.

**They are different faces with one common source**, a free-fermion system in neutral variables.

- In **02a** the split is exact, $T_{p,n}=T^M_n\otimes T^{H_s}_{p,n}$. Twisted charges are confined. Charges with $\operatorname{Hom}(a_p,1)\ne0$ sit at level zero.
- In **02b B5** the two-valued variable is the unit or nonunit label of the strand. It looks categorical, but the puncture enters only through $v_p$.
- In **16** the two categorical coefficients do not commute, so there is no exact split. The proof of the floor still uses only the auxiliary fermions, and runs unchanged with $H_1=0$. A spectator in the limit is not excluded, as the draft says.

**Does this matter?** Not for a floor and heat. PR162 HF9 and PR156 ask for nothing else. It matters for everything after that, because none of them is a step towards a passing rule.

## 2. The best floor proof

**02a A–D is the strongest and should be the text of record.** It alone gives heat, a unit gap and the floor at all even sizes from four for one fixed strict face. The key estimate is the comparison of $\sum\log$ over the integer and the half-shifted momentum grid. The derivative jump $4\pi$ gives $4\pi/24=\pi/6$, and strict concavity keeps the difference positive at every size. Both check.

**16 has the more robust method.** A smeared fermion mode nearly commutes with $\log T$, at cost $O(1/L)$. This gives entropy proportional to the ring at temperature of order $1/m$, and the turn converts it into a floor. No exact solution is needed. It has no heat bound, so it must not be quoted for PR162 or PR156.

**02b B7 must not be quoted as one strict face.** Its cluster point is the face with a kernel.

## 3. What would change in AGENTS.md and PLAN.md

After acceptance of 02a A–D or PR182 UG0(ii), not before.

| Place | Sentence | Change |
|---|---|---|
| AGENTS.md, heat bullet | "No witness is known, and the floor does not replace the slack of PR151" | First half false for the witnesses of PR162. Still true for the joint witnesses of PR177. Second half stands and now has an example |
| PLAN 104 | "no family with the floor is exhibited" | False |
| PLAN 112 | "No nontrivial witness in it is known" | False |
| PLAN 115 | "Neither the past heat nor the witnesses are supplied for any family" | False for the floor |
| PLAN 132 | "No literal self-turned face is shown to be non-summable" | False. By 16A–E alone also |
| PLAN 518, 529 | "No witness is known". "Next, a literal self-turned face that is not summable" | False. Done |
| PLAN 544, first bullet | "Does some construction … give a compact … family … with one common heat bound and the size-dependent witnesses" | Yes, by a constant family. **Replace the question** by the joint inequality |
| PLAN 577 | the last part, on a common lower bound for $\gamma_n$ as what a family needs | Rescope. It gives a floor and no vacuum |
| Register, PR162, PR173, PR177 | "No nontrivial witness is given for any category". "Open: a literal self-turned face that is non-summable, its heat and floor". "no witness is known" | First two answered. For PR177 it stands for PW3, and the hypotheses of PW4(iii) are met |

After acceptance of the **exclusions** (02a H, 02b B12):

- AGENTS.md, PR171: "Generic perturbations are not excluded". A full norm ball about each nonzero neutral face is now excluded at late sizes. Its radius is relative and explicit. Large generic changes stay open.
- PLAN 244, the same sentence. PLAN 540, "Two regions of rules are known to fail", needs a third, the neighbourhoods of neutral and corner faces.
- The hypothesis "nonzero transfers" in PR151, PR165 and PR181 is automatic for nonzero local faces (02a G, 02b B9).

After acceptance of **18**: PLAN 173, 515 and 577, and the PR159 row of the register, where the positive definite case is called open.

**Unchanged:** no passing rule is known, no fixed point is constructed, no joint witness is known, and PR160 stays relative to a supplied passing face.

## 4. Does 18 conflict with 02a and 02b?

**No.** The construction is sound as far as I checked it. 02a and 02b look for joint witnesses with bounded past heat. PR177 PW3 then promises one member with heat, a floor and light charges, and no joint gap. 18 says that no compactness argument can upgrade this to a passing member, even for strict faces.

Three limits apply. The counterfamily lives on four copies of the strand. It needs witnesses as input, so it is empty if none exist. It says nothing about a prescribed strand.

Its relation to earlier work: PR159.2(c) had the same conclusion with a singular endpoint and a supplied seed. In PR160 the failure is a charged ground and a kernel, here it is a second **neutral** vacuum with charge levels untouched. **The practical lesson is to ask of witnesses a uniform unit gap at all earlier sizes as well.** Proposition U shows that this rules out the counterfamily. Whether it suffices is open.

## 5. What the failures of the joint inequality teach

**Common mechanism.** In every face that was excluded, the time-like lines that carry a nonunit categorical label are cut into pieces that close in discs. Nothing nontrivial then winds round the ring in the time direction. Each puncture sees $v_p=\dim\operatorname{Hom}(a_p,1)$ copies of the unit spectrum, up to exponentially small errors. As $\sum_pd_pv_p=\mathcal D$, one gets $Q_n\to$ at least $\mathcal D\ge2$. Critical fluctuations in the neutral variables do not change this. This is the étale algebra of PR168 with vector $v^0$.

**What a passing rule must therefore have.** Nonunit lines that branch and wind at every scale, with a pressure cost comparable to that of the best neutral part. 02a J and 02b (17) make this quantitative at each block size.

**Do the exclusions agree?** Yes, and their proofs are independent.

- In the variable $r=P^{1/2}=e^{f/4}$, 02b B12 excludes $r(F_{11})/r(F)\le1/25=0.04$. 02a J has $\sigma\approx0.0465$, slightly stronger. 02a F has $t_*\approx0.0445$ relative to $r(F_{00})$.
- Both contain the conclusion of PR171 at late sizes and drop its sign restriction. PR171 keeps its own constants and its coloured Hölder bound, which 02a reuses.
- 02b (17) is not implied by 02a J. It tests distance from all corner faces, which can have large nonunit activity.
- The face of 16 is not excluded by 02a H as far as I can tell. A heuristic remark of mine, not a result: $1+R_wR_w^*$ is the symmetric loop face with loop weight $\mathcal D\ge2$, and above weight 2 it is expected to have coexisting vacua. I would not invest in it as a candidate.

## Conflicts

- **With my view:** none among the four drafts.
- **With the repository:** the handoff says that no non-summable literal face is known, while the unreviewed PR182 UG0(ii) claims one. The two texts are consistent only because PR182 is not reviewed. The sentences above should at least point to it.

## Ideas worth keeping

1. **The pressure norm.** Rules form a convex cone in a normed space, and the norm is the exponential of half the pressure. Phase questions become questions about its unit sphere (compare PR178 and PR172).
2. **A finite check list for candidates.** Run 02b B13 and 02a J on small blocks of any proposed rule before trying to certify it.
3. **Joint witnesses with a past unit gap** as the target, in place of joint witnesses with past heat alone.
4. **The entropy method of 16** for faces with no exact solution, if some charged variable has a nearly conserved mode.
5. **The direction $1+R_uR_u^*$ from a corner face**, where separate corners reconnect (02b).

## Review order

1. **02a A–D**, together with PR182 UG0(ii) as one item. Short, and it changes the handoff. Attack the wrapped gate and the parity rule.
2. **02b B1, B2, B9, B12 with 02a E–J**, as one item on the pressure norm and the exclusions. Attack the diagonal change of basis in B1 ⟨1⟩4 and its use of PR166 Lemma R.
3. **18.** Attack Lemma B2 and Lemma A.
4. **16A–E.** Attack 16C ⟨1⟩2–3 and 16D ⟨1⟩1. Then 16F and 16G.
5. **02b B3, B4 with 02a N, O.**
6. The rest only if needed.

## What I did not check

- The recut in 02a K ⟨1⟩2, and the details of 02a I and N2.
- 02b B8 and B10, and PR166 Lemma R itself, on which 02b B1 relies.
- The torus bookkeeping of 16F ⟨1⟩1 beyond its index and sign rules.
- The operator algebra of 18 B1 and the derivative estimate in 18 U were read and not rederived.
- PR182 UG0(ii) was read for its statement and construction, and was not refereed.

**Numerical checks used**, all of finite identities and none as proof. The turn and positivity of $G_0,G_1$ in 16. The spectrum formula of 18 B1 at one size, for four parameter pairs. The equality of the spectra of the neutral factors of 02a and PR182 at $n=2,3,4$.

**Line numbers.** Those of PLAN.md refer to commit `4255014`. PLAN.md, AGENTS.md and the register were being edited by others while I wrote this, and I did not touch them.
