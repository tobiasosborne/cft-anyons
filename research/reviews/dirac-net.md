# Source-check log and reading brief for `research/dirac-net.md`

*14 December 2026. Opus 5.5, the author of the note. This is a log of what was read and a brief for the independent reader. It is not a review by a different model, so nothing here upgrades the status of W24, which stays proposed.*

## Verdict

| Label | Status |
|---|---|
| W24 | **Proposed.** Awaiting a reader from a different model. |

## Sources read

Each PDF was downloaded from arXiv and converted with `pdftotext -layout`. The decorations lost in conversion on Kawahigashi–Longo p. 6 were read from a rendered image of the page. In every source below the PDF page equals the printed page.

| Source | Version | What was read | Result |
|---|---|---|---|
| [Ten] Tener, *Geometric realization of algebraic conformal field theories*, [arXiv:1611.01176](https://arxiv.org/pdf/1611.01176v2) | v2, 2 Apr 2019 | p. 8, Hardy projection, $\mathrm{Diff}^{NS}_+$, $u_{NS}$, eq. (2.4), the $L_0$ eigenbasis. p. 17, Example 2.22 and Prop. 2.23, $c=1$. p. 19, Prop. 2.26, Virasoro integrates to $U_{NS}$. pp. 20–21, Def. 2.27, Thm 2.28, Thm 2.29, the graded tensor product and Example 2.31 | As quoted in S1–S3. Example 2.31 asserts the net axioms for $M(I)=\{a(f),a(f)^*\mid\mathrm{supp}\,f\subset I\}''$ and calls the check straightforward. |
| [CGH] Carpi, Gaudio, Hillier, [arXiv:2304.14263](https://arxiv.org/pdf/2304.14263v3) | v3, 18 Oct 2026 | p. 33–34, the test space $C^\infty_\chi(S^1)$ with $\chi(e^{ix})=e^{ix/2}$. p. 36, eq. (53) and Def. 4.15. pp. 66–67, Examples 7.1, 7.2 and Remark 7.4 | The complex free fermion net $F^2$ is an irreducible graded-local conformal net with $c=1$. Odd fields are smeared with antiperiodic test functions, which is the NS structure. The Segal and vertex-algebra nets coincide. |
| [CKL] Carpi, Kawahigashi, Longo, [arXiv:0705.3609](https://arxiv.org/pdf/0705.3609v2) | v2, 3 Mar 2008 | pp. 5–9, axioms of Möbius covariant and conformal Fermi nets, Reeh–Schlieder, twisted Haag duality, Prop. 8, Lemma 10. p. 13, graded tensor product | Graded locality, $U(2\pi)=\Gamma$, the Bose subnet is local, and the Bose part of $A_1\hat\otimes A_2$ is $A_{1b}\otimes A_{2b}+\Gamma_1A_{1f}\otimes A_{2f}$. |
| [KL] Kawahigashi, Longo, [arXiv:math-ph/0304022](https://arxiv.org/pdf/math-ph/0304022v1) | v1, 14 Apr 2003 | pp. 6–8, axioms on $M$ with $\widetilde{PSL}(2,\mathbb R)^{2}$, Prop. 2.1, Einstein cylinder, Prop. 2.2, definition of a local conformal net via $\mathrm{Conf}(E)$ | The group is the universal cover pair. Prop. 2.1 gives factoring through spatial $2\pi$ rotation. Haag duality on $E$ is Prop. 2.2(ii). |
| [Was] Wassermann, [arXiv:math/9806031](https://arxiv.org/pdf/math/9806031) | v1, 7 Jun 1998 | pp. 9–11, Fock representation $\pi_P$, Segal's criterion, the spin-$\frac12$ action of $SU(1,1)$ commuting with the Hardy projection. p. 13, rotation energies. p. 21, §15 theorem | Cross-check only. Wassermann's rotation $R_\theta$ on p. 13 has integer energies and a degenerate ground space $\Lambda(V)$. The NS weights come from the $SU(1,1)$ action of p. 11, as in Tener's eq. (2.4). His p. 10 and p. 13 creation conventions look opposite to each other. The note therefore takes all conventions from Tener. |

## Not checked

- Tener 2017, *Construction of the unitary free fermion Segal CFT*, [arXiv:1608.02095](https://arxiv.org/abs/1608.02095), §2.1, cited by Tener for $u_{NS}\in U_{\rm res}$ and the continuity of $U_{NS}$. Not opened.
- Brunetti–Guido–Longo, behind KL Prop. 2.2(ii). Not opened.
- A source stating that $\mathrm{Conf}(E)$ is $\mathrm{Diff}^{(\infty)}(S^1)^2$ modulo $\delta$. Not found.
- The conventions of W23. The note assumes them as listed in its §1.

## Brief for the reader

Please try to break the following.

1. **Signs in item 1.** The energy of $\psi_\sigma(e_k)\Omega_\sigma$ is $-s_\sigma k$ under $\mathrm{Ad}\,e^{itH}$ as Heisenberg evolution. Check $W_\sigma f^\sigma_t=u_{NS}(e^{-it/2},r_t)W_\sigma f$ against Tener's convention $u_{NS}(\psi,\gamma)f=\psi\cdot(f\circ\gamma^{-1})$ and eq. (2.4). Check that $a(z^n)\Omega\ne0$ iff $n<0$ in Tener's basis.
2. **Which branch is reflected.** The note reflects the right-movers, $\psi_R(t,x)=\psi_R(0,x-t)$, because their time-$s$ algebra over $I$ is the time-zero algebra over $I-s$.
3. **Graded product.** The note assumes the W23 branches anticommute. If W23 tensors them so that they commute, item 3 needs a separate Klein-transformation check, since the odd–odd generators change by $\Gamma$ on one summand of $H_0$ and no diagonal unitary repairs that.
4. **Locality on the cylinder.** The note proves commutation for chirally disjoint double cones. Check the lemma that spacelike separation on $E$ implies disjoint arcs, including deck translates.
5. **Descent.** Check that the image of $\tilde r_{2\pi}$ in $\mathrm{Diff}^{NS}_+$ is $(-1,\mathrm{id})$ and that $U(\rho_R)=\Gamma\otimes1$ is not scalar on $H_0$.
6. **Irreducibility.** Check the pairing of generators into single double cones in the proof.
7. **Positive translations.** Check the $\mathfrak{sl}(2,\mathbb R)$ identities in the Lemma and that the Gårding domain is a core for $P$.
