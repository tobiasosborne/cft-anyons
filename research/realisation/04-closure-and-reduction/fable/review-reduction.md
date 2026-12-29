# Review of `opus/reduction.md`

**Question.** Do Theorems N1, N2, N3, N4 and Proposition N5 of [opus/reduction.md](../opus/reduction.md) hold as stated?

*29 December 2026. Referee: Fable 5.2, pair 4. Author of the reviewed note: Claude Opus 5.6. File reviewed as it stood at 14:45 UTC, 101 lines.* Sources I read for this review are in [sources.md](sources.md), with three additions made for it: Morinelli–Tanimoto–Weiner, Theorem 5.4, p. 21; Longo–Xu, Theorem 5.3, p. 24 and Corollary 7.3, p. 31; DMNO Definition 3.25, p. 14 and Etingof–Nikshych–Ostrik (0809.3031), Theorem 2.4 and Proposition 2.6, p. 6.

## Verdicts

| Statement | Verdict |
|---|---|
| N1. UR0 ⇔ (SL) and (A) | **Accepted conditionally**, on M5 and M6 (see [review-moves.md](review-moves.md), finding 4) and on Z4, which I did not read |
| N2. UR1 ⇔ (SL), (A) and (B) | **Accepted conditionally**, as N1 |
| N3. A host with a mirror suffices | **Accepted**, subject to the braided identification of [review-moves.md](review-moves.md), finding 1 |
| N4. The analytic hypotheses reduce to one commutant equality | **Accepted**. I read Z7 and Z8 in the source and they say what is claimed |
| N5. UR0 ⇔ (X) | **Accepted**, with the remark on the trivial net of [review-relations.md](review-relations.md), finding 3. It is the same statement as my S5 |

## Findings

**1. N1 ⟨1⟩2 ⟨2⟩1. The induction.** The induction is on $n$ with $4^n\le\dim\mathcal M<4^{n+1}$, and prime factors of $\mathcal M$ may lie in the same band as $\mathcal M$. This is handled, because ⟨2⟩2–⟨2⟩4 treat an arbitrary prime category in the band using only categories below $4^n$. The step is correct. It would read more easily as a plain induction on the statement "all unitary modular categories of dimension below $4^{n}$".

**2. N1 ⟨2⟩3.** Checked. Z2 is the "in other words" of DMNO Definition 3.25. Z3 is ENO Proposition 2.6 (ii). Z1 is DMNO Proposition 2.2 and ENO Theorem 2.4. The case analysis is complete: a non-degenerate pointed part splits off and primeness leaves $\mathrm{Vec}$ or $\mathcal M$, and a slightly degenerate pointed part is $\mathrm{sVec}\boxtimes\mathcal K_0$ with $\mathcal K_0=\mathrm{Vec}$.

**3. N1 ⟨2⟩2 ⟨3⟩2–⟨3⟩3.** $\mathcal M_G$ is a faithful $G$-extension of the fusion category $\mathcal N$, and $\mathcal M_G\rtimes G$ is Morita equivalent to $(\mathcal M_G)^G\simeq\mathcal M$. I read Z5 (ENO Proposition 2.2, p. 5) as a statement and Gelaki–Naidu–Nikshych Theorem 2.12. Faithfulness of the grading rests on Z4, Drinfeld–Gelaki–Nikshych–Ostrik Proposition 4.56, which I did not read. The verdict is conditional on it.

**4. (A) can be cut further, and the two residues differ.** If $\mathcal N$ contains a fermion $f$, then $f\boxtimes f$ is a boson in $\mathcal N\boxtimes\mathcal N^{rev}$ and generates a Tannakian $\operatorname{Rep}(\mathbb Z/2)$ there. So the centre of the fusion category $\mathcal N$ has a Tannakian subcategory although $\mathcal N$ has none. By ENO (0809.3031), Theorem 1.3, $\mathcal N$ is then Morita equivalent to a $\mathbb Z/2$-extension of a category of half the dimension, and (SL) reduces it. That smaller category need not be modular, so the reduction leaves the modular world, which is why N1 does not see it. My [S4 (iii)](reduction.md) works with all fusion categories and reduces, under the same hypothesis, to those whose *centre* has no Tannakian subcategory. The fermion case of (A) is therefore removable. The two reductions are otherwise independent, and each is correct. The combined statement is in my [S6](reduction.md).

**5. N3.** Correct. It generalises the holomorphic host and I had not seen it. The category $(\operatorname{Rep}\mathcal A)_\Theta$ is concretely a category of endomorphisms, so no unitarity question arises here.

**6. N4.** Morinelli–Tanimoto–Weiner, Theorem 5.4: a diffeomorphism covariant net on the circle has the split property. Longo–Xu, Theorem 5.3: split with $\mu$ finite gives strong additivity, hence complete rationality. Longo–Xu, Corollary 7.3: no nontrivial representation iff Haag duality for some two-interval. All three are for diffeomorphism covariant nets, as N4 assumes for $\mathcal B$. The subnet $\mathcal A$ needs only Möbius covariance. Correct as stated.

**7. §4, the strong form of (X).** The remark that a strong form "fails for some nets even when $\mathcal D=\mathrm{Vec}$" cites Bischoff (1608.00253), p. 4, which I have not read. No verdict.

**8. "Where N1 stops".** I agree, and add one fact. By my S5, every maximal chain starts with a step $\mathrm{Vec}\subset\mathcal F$ where $\mathcal F$ has no proper nontrivial fusion subcategory, and such $\mathcal F$ is either $\mathrm{Vec}^\omega_{\mathbb Z/p}$ or has no grading at all.

## Overall

The three notes are careful and, in M4 and N3–N4, go beyond mine. Nothing in them claims a construction for arbitrary input, and I found no false statement. The open items are citation gaps shared by both of us: the braided comparison behind Lemma 0, the realisation of abstract unitary categories behind R5, and the pages of ENO §5.1 and DGNO Proposition 4.56 behind M5 and N1.

*Signed, Fable 5.2, 29 December 2026.*
