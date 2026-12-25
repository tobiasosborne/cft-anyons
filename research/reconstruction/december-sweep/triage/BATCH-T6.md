# Batch T6 · Persistence of low charged levels across sizes

Reader: Claude Opus 5.6, 25 December 2026. Slots 10a, 10b, 06b, 23, all finished sessions, all read in full. I sign no verdict. Every result below is for an arbitrary nontrivial unitary fusion category and, except 10b F12, conditional on supplied local rules. No draft constructs a rule or a witness.

## Ranked results

**GOLD**

1. **Finite-horizon persistence and its use for moving witnesses (10a FH, W, W1 = 10b FH, F10).** Heat and a uniform unit gap on the witness's own past, plus one joint inequality at its terminal size, give joint slack at every cluster point. Two proofs, both checked, no gap found.
2. **A neutral collision splits the closed theory (23.3–23.6).** Under bounded heat, two unit levels that meet force all limit traces to split into two parts, each obeying the turn, read by one projection on $o(n)$ cells.
3. **Orbit-only tests for the gap at all late sizes (23.7, 23.9(1), 23.11(3)).** For a rule passing PR151 on one orbit, one orbit size per bounded stretch with $g_l\ge\kappa_l$ is enough.

**SILVER**

4. **10b F12, unconditional.** A nonzero self-turned positive face has nonzero transfers at every even size from four on, so norm-one faces on one strand are a compact admissible family.
5. **10a §10 and 10b F11.** The unit gap follows from logarithmically many unit traces $q_v(Lv)\le5/4$.
6. **10b F7 and 10a A.2.** Projections with small mixed amplitudes from an averaged mark at a random threshold. Replaces the spectral bins of AT9.
7. **23.1–23.2.** Charged zeros move with a unit gap at the starting size only. The joint question reduces to the neutral one.
8. **23.10–23.11(1)–(2).** The hidden part has log heat at least $\theta/z-O(1)$ on the orbit.
9. **23.6a.** Analytic continuation in the circumference for local insertions.
10. **10a §2.** Square and heat bounds up to $2N$ from one orbit up to $N$.
11. **06b Lemma 3, Corollary 4, Corollary 14.** Shorter one-step comparison with power $3/8$. A prescribed charge at exact zero level stays there at every larger even size.
12. **10a Appendix A.1 and 10b F5–F6.** Finite prescriptions for the compactness scale. Optional.

## 1. Do 10a and 10b prove the same theorem?

Yes, up to schedules. Common form:

> Fix $\mathcal C,u,E,\Delta$. For every $\eta>0$ there are $\eta_0>0$ and $n_*$ such that for **every** face $F=S(F)\ge0$ on $u$ and **all** $n_*\le n\le N$ on the schedule: if the heat of **this** $F$ is at most $E$ at the listed sizes up to $N$, and the unit top of **this** $F$ is simple with gap at least $\Delta$ at the listed sizes in $[n,N]$, then $e_n(F)\le\eta_0$ implies $e_N(F)\le\eta$.

| | heat listed at | unit gap listed at |
|---|---|---|
| 10a | $2\mathcal O$ up to $N$, one doubling orbit | $d\mathbb N\cap[n,N]$, fixed even $d$ |
| 10b | $4\mathbb N\cap[n/4,N]$ | every even size in $[n,N]$ |
| 10a §10, 10b F11 | one orbit | a mesh of fixed ratio $1+\sigma$ |

The constants depend on neither the face nor $N/n$.

**The unit-gap hypothesis for witnesses.** There are one $s_0$ and one $\Delta>0$ such that **each** witness $x_N$ has its second unit level at least $\Delta$ at **every** listed size in $[s_0,N]$. It is uniform in the witness, the size and $N$. A gap of the cluster point alone does not suffice.

**Is this the hard part moved elsewhere?** Partly. FH discharges the whole **charged** half of the problem: no charge has to be examined at any size below $N$. The **neutral** half stays as an assumption. PW3 does not supply it. It is testable at finite size, by $q_v(Lv)\le5/4$ on a logarithmic mesh. The terminal inequality can also be written with a neutral trace by PW1(ii), so all hypotheses are statements about the unit puncture.

**Compatibility.** With PR159: in the families of PR159.2 the second copy has unit level $(x-x^2)s^2\to0$ at each fixed $s$ as the witness moves, so the hypothesis fails at early sizes. No conflict. With PR160 J1–J3: a permanent charged vacuum is allowed by FH and is excluded for witnesses only by the terminal inequality. With PR177 PW6: along a path through two unit vacua the unit gap closes near the coexistence, so FH is silent there, as it must be. Compactness is used only to pass closed inequalities at fixed sizes to the limit.

**Which is cleaner?** 10a for the main line: one compactness step on reviewed AT8–AT9, finite normalisation, weaker heat data. 10b has F12 and the tidier two-label projection. Merge them.

## 2. The fragile step: does the point-mark argument need data beyond $N$?

No. I followed AT8–AT9 back to PR166 DP4. Its Lemmas R and S use aligned traces with circumference between a fixed fraction of $m$ and $2m$. Long times cost only $\sum y^r\le(\sum y)^r$. Heat to $2N$ follows from heat to $N$, by PW2 in 10b and by a chord estimate in 10a. Both drafts choose $m$ so that $2m\le2N$ holds with room. AT8 fixes the separation before the size limit, so no uniformity in it is needed. The compactness step in 10a runs over the face, $N$ and $m$ together, with the scalar site fixed by $(\mathcal C,u)$, so constants are uniform in the family. The contour estimate at circumference $s\le N$ and time $2s$ needs no heat at circumference $2s$.

## 3. What 06b adds to PR181

A confirmation by nearly the same route, so only partly independent. Worth filing as a short supplement: the mixed-trace identity, the power $3/8$, and the exact-zero statement. By the last, the set of charges at exact level zero is nondecreasing and so eventually constant. No separate review of its AC-T proof is needed.

## 4. Does 23 work without the all-size neutral gap?

Yes. It assumes passing on one orbit only and takes the neutral collision as the alternative to be analysed. It does not use PR174. Every import is reviewed. The $1/z$ log-heat statement is a true necessary condition for failure, but as a test it is hard to verify. The usable tests are the inequalities between $g$ and $\kappa$ at orbit sizes, 23.9(1) and 23.11(3). They follow from 23.7, and 23.9(1) does not need the fragile 23.6b.

## 5. The cleanest chain

1. Fix $u$. Norm-one self-turned positive faces on $u$ are compact with nonzero transfers. **10b F12.**
2. Suppose there are faces $F_N$ for infinitely many orbit sizes $N$ with heat at most $E$ on the orbit up to $N$ and the terminal inequality $Q_N(KN)\le2-\delta$, for instance through the neutral certificate **PW1(ii)**. These are the PW3 witnesses.
3. **(U)** The same $F_N$ have $q_v(Lv)\le5/4$ on a fixed-ratio mesh of $[s_0,N]$. This gives a uniform past unit gap. **10a §10.**
4. The terminal joint gap is carried back to every size in $[n_1,N]$. **FH.**
5. Every cluster point has bounded heat and a uniform joint gap at all late sizes of the progression and passes PR151. **10a W, VR5.** PR181 is then not needed separately. With (U) on an orbit only, one would instead need the tests of **23**.

**The single hypothesis left between PW3 witnesses and a passing face is step 3, the past neutral gap.** Step 2, existence of the witnesses, is also unproved for every category. The chain selects a face from witnesses. It constructs none.

**What failure of step 3 would mean.** For one fixed rule with heat at all late sizes, 23.3–23.6 show that a neutral collision is a splitting of the closed limit theory with a local order projection. The finite-size steps of 23.3 look as if they allow faces that vary along the sequence, as long as heat holds on the ratios used. That would turn failure of (U) at sizes tending to infinity into coexistence of two parts, and is a natural next question. The draft does not prove it. When $N/s\to\infty$, a passing terminal size by itself does not rule out such a past collision.

## Conflicts

None between the drafts, and none with the reviewed no-go results that I checked (PR159, PR160 J and U2, PR177 PW6).

## Ideas worth keeping across the batch

- Charged data are needed at the terminal size only. The rest of the programme for witnesses is neutral.
- Collision means splitting (23.5), through the positivity of $(J^2-1)^2$ over all punctures.
- Average, then a random threshold, to get local projections with quantitative control.
- Compare only with the preceding multiple. No error accumulates.
- 23.1 needs a gap at the starting size only. It may thin the schedule in FH.

## Proposed review order

1. **10a** §§1–10, without Appendix A, with 10b as the second derivation. Attack §7 ⟨1⟩2 and ⟨1⟩4.
2. **10b F12** alone. Short and unconditional.
3. **23** part 1: 23.1–23.5, 23.7, 23.9(1). Attack 23.5 ⟨1⟩3–6.
4. **23** part 2: 23.6a–b, 23.8, 23.10–23.11. Attack 23.6b ⟨1⟩3–4.
5. **10b F7 / 10a A.2** as a replacement for AT9, then **06b** Lemma 3, Corollary 4 and the exact-zero statement as a supplement to PR181.

## What I did not check

Appendix A.1 of 10a (interval certificates and the constant $10^6/\delta$) and the numerical exponents in 10b F5 were only followed, not recomputed. I took PR164 L2 and the A54.1 fidelity calculation from their register scopes without reopening the proofs.
