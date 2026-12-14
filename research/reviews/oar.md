# Review of `research/oar.md`

*Independent referee report, 14 December 2026. Reviewer Claude Opus 5.5, a different model from the Sonnet author. Sources checked are the arXiv PDFs [2010.11121v2](https://arxiv.org/pdf/2010.11121v2) (63 pp., MMST) and [2107.13834v3](https://arxiv.org/pdf/2107.13834v3) (72 pp., OS), read through `pdftotext` with page breaks. Versions were confirmed from the abstract pages and the arXiv stamp in each PDF. PDF page numbers agree with the printed ones.*

## Scope and limitations

Every cited page, equation and theorem number in the study was located in the text and the surrounding statement read. Proofs were read where a claim of the study depended on them, namely OS Lemma 4.5, Thm 4.6, Cor. 4.7, pp.48–55 and Thm 6.3. The rest of both papers was not read line by line. Text extraction garbles some formulas, so subscripts and signs in displayed equations were checked against context only. The study's **New** claims were not refereed as proofs and remain proposed.

## Corrections made

1. **MMST locality and covariance.** The study said only $c'\ge1$ is obtained and that Poincaré covariance and vacuum uniqueness are not claimed. In fact the paper leaves these out of its *axioms* ([pp.10–11](https://arxiv.org/pdf/2010.11121v2#page=11)), while Thm 4.11 ([p.35](https://arxiv.org/pdf/2010.11121v2#page=35)) proves unitary equivalence with the free field time-zero net for $K\ge6$. Prop. 4.15 is a separate Lieb–Robinson route for $K\ge2$. "Needs $K\ge2$, $K\ge6$" became "proved under".
2. **Wavelet RG at $c\ne0$.** The study's "gap" said $c\ne0$ is proved only with the cutoff. Cor. 4.7 ([p.47](https://arxiv.org/pdf/2107.13834v3#page=47)) gives norm convergence of the KS Bogoliubov automorphisms with the wavelet RG in any admissible quasi-free representation. What needs the cutoff is strong convergence of the generators in $\pi_\pm$ (Thm 4.11), apart from the Möbius modes in NS, where Rem. 4.14 sketches a wavelet proof. "Wavelet cutoff" was renamed the wavelet RG, and "$c=0$" now names the standard Fock representation.
3. **Thm 4.11 statement.** Normal ordering relative to $\pi_\pm$ was added, as were the Ramond footnote and the Ramond shift $L_0\mapsto L_0+\tfrac18$ ((173)–(174), p.41). The study's sector and vacuum hypotheses were incomplete.
4. **Thm 4.16.** "As I read the notation" was replaced by OS's explicit statement on p.50 that $\alpha$ is the cutoff RG and $S$ the wavelet RG.
5. **§6 of OS.** The study described only products of generators. Thm 6.3 also covers products of exponentials, whose proof is complete given Cor. 4.17. The two unproved steps concern only the generator case and are now described as stated in one sentence each, not as absent.
6. **Rates.** "Heuristic" was too broad. Explicit bounds are derived at $k=0$ ((209), (212)) and only $k\ne0$ (210) is a suggestion.
7. **States.** In the table, "norm convergence because finite-dimensional" became the actual hypotheses of OS Lemma 3.11, which are quasi-free states with momentum-diagonal, pointwise convergent symbols. MMST Prop. 2.2 is conditional on existence. "$VV^*$ a proper projection" was dropped as a general claim.
8. **Category models.** "A fusion-category chain has no one-particle space" was removed. Free-fermion-equivalent models such as Ising (OS p.7) have one. The claim is now that no such reduction is known for general anyonic chains.
9. **$(\ast)$.** This is now framed as a sufficient Cauchy-type criterion, not as what the programme needs. Rates are optional, and closability and the relations must be checked separately. The level mismatch ($L^{(N)}\in\mathcal A_N$ acting on $\mathcal H_\infty$) was fixed with $\pi_\infty\alpha^N_\infty$.
10. **Vacuum test.** Integer mode conventions are now recorded ($k=n\pi/L$, OS (41), (129)). The prediction is generalised to $a_n\to2nh+\tfrac c{12}n(n^2-1)$, with Ramond $h=\tfrac18$ breaking $1\!:\!4\!:\!10$. Reading $c$ also needs a normalisation, which ratios alone do not give. Unsmeared mode products are not covered by Thm 6.3. The tests $u=\omega_0(\alpha(1))$ and $s=\omega_0(\alpha(A^*A)-\alpha(A)^*\alpha(A))$ were removed. A non-faithful ground state cannot certify a \*-identity, and a compression is detected only when $\alpha(1)$ is a proper projection whose complement the state sees. They were replaced by tests in norm or in the trace.
11. **Citations.** (119) is on p.30, not p.29. MMST "p.5" for the Weyl algebra was replaced by p.11. Non-locality of the cutoff RG is now cited to OS p.48. The aliasing mechanism for chirality leakage is now marked as a hypothesis.

## Verified as stated

MMST (2.5), the $r_{\max}$ locality assumption, (4.18), Lemma 4.2, Thm 4.7, Prop. 4.8, Cor. 4.9, Rem. 4.12, Thms 5.1, 5.7, 5.10 and 5.11. OS Def. 3.1, Def. 4.1, Def. 4.2, (27)–(29), (112), (168), (170), (197), (200), Lemmas 4.5 and 4.10, Thm 4.6, Prop. 3.3, Prop. 3.6, Cor. 4.12, p.3 (ucp language), p.7 (Jones–Wenzl), p.9 (non-pure renormalised states) and p.10 ($V\pi V^*$ formula). OS state no theorem on strong convergence of products on the core. Their numbered results were listed and checked for this.

## Not verified

- The study's **New** paragraph in §3 (cocycle convergence and products on plane-wave vectors). This is plausible on a quick reading because for fixed $k$ the off-diagonal blocks are finite rank, but it has not been refereed.
- Whether Rem. 4.14's "simple extension" holds as stated. The wavelet approximant need not have vanishing off-diagonal blocks, and this was not checked.
- Whether the uniform bound used in the proof of Thm 6.3 holds as written.
