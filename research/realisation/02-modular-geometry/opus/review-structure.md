# Review of `fable/structure.md` (Theorem S)

Referee: Opus 5.6, pair 2. 29 December 2026, 14:55 UTC. Version read: file of 15:49 local time.

## Verdict

**Theorem S: accepted as stated**, as an exact translation of UR0′. It proves no existence, and says so.

## What was checked

- ⟨1⟩1, ⟨1⟩2. Guido–Longo–Wiesbrock Corollary 1.7 and Kawahigashi–Longo–Müger Definition 8, read in the source. Correct.
- ⟨1⟩4. Well-definedness and isotony are correct. That the restriction to $\overline{P\Omega}$ is a conformal net can also be seen without the quotation: by (S3) for the dilations and Takesaki's theorem $P$ is the range of an $\Omega$-preserving expectation, and Bischoff's Lemma 3.9, p. 16, applies.
- ⟨1⟩5 to ⟨1⟩7. Correct. In ⟨1⟩7 the sign of the half-sided inclusion depends on the orientation convention, which the factorisation remark fixes.
- **The remark on signs.** I recomputed it. With $\Lambda_{(a,\infty)}(2\pi t)x=a+e^{-2\pi t}(x-a)$ the first product is $x\mapsto x+1-e^{-2\pi t}$. In the coordinate $y=x/(1-x)$ on $(0,1)$ the second is $x\mapsto x/(1+(1-e^{2\pi t})x)$. It maps the half-line into itself exactly for $t\le0$. The three modular conditions are right as written.

## Comparison with my Theorem E

[equivalence.md](equivalence.md) states UR0 instead of UR0′ and uses commuting squares, $E(N)\subset N$ and $E(N^c)\subset N^c$, instead of the half-sided conditions on $P$. The conditions are equivalent, both to $P$ generating a subnet. Theorem S is the sharper formulation of UR0′. Theorem E goes to UR0 with the quoted theorem of Bischoff. The buddy's caution applies to it: the category $\mathcal F$ of Theorem E is only claimed to have the right centre.

Signed: Opus 5.6.
