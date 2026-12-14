# Review of `research/four-tap.md`

*Independent referee report, 14 December 2026. Reviewer Claude Sonnet 5.5, working alone. The author was Astra and Opus, so the model differs. Every proof in the study was rederived by hand. Numerical checks were run in scratch and are not committed.*

## Verdicts

| Item | Verdict |
|---|---|
| Lemma 1 (gate circuit is $\Lambda^p(w)\otimes1$) | Accepted |
| Proposition 2 (stencil $h,g$ and moments) | Accepted |
| Theorem 3 (W3, unitary decomposition and coarse isometry) | Accepted after repair of the braid definition |
| Proposition 4 (observable embedding) | Accepted after repair of the padding argument |
| Lemma 5, Theorem 6 (W4, Hilbert limit on $\ell^2(\mathbb Z)$) | Accepted |
| Corollary 7 (all particle numbers) | Accepted after repair of the measure normalisation |

All are accepted as kinematic statements, for any unitary braided fusion category (Proposition 4 and Theorem 3 need the braiding, the rest do not), with repeated labels and multiplicities allowed, and without symmetry of the braiding.

**Excluded.** Nothing about dynamics, a Hamiltonian, a ground or scaling state, a continuum net, criticality or covariance is established or implied. Finite strings with boundary and the circle are not treated. Non-dyadic scalings are not treated.

## What was checked

- **Stencil.** Both layers act as stated and the weights of $ue_{2j}$ and $ue_{2j+1}$ equal $h$ and $g$ exactly, using $c_\theta,s_\theta,c_\varphi,s_\varphi$ in closed form. The sums $\sum h$, $\sum g$, $\sum kg$ and the formulas $(Sx)_{2j}$, $(Sx)_{2j+1}$ were rederived. The two minors $\tfrac14$ and $\tfrac{3+2\sqrt3}{16}$ were recomputed.
- **Determinant on ordered positions.** In Lemma 1 a gate with one occupied site moves the particle into a vacancy and keeps the wedge ordered. With both sites occupied $\det R_\theta=1$ is the identity on $HH$. Labels are never permuted, so repeated labels and multiplicity spaces play no role. On a $\mathbb Z_3$ pointed model with non-symmetric braiding $c(a,b)=e^{2\pi i ab/3}$, a random circuit of fourteen gates on seven sites reproduced the minors $\det[w_{n_im_k}]$ for all sectors with at most four particles and repeated labels, to $4\times10^{-16}$.
- **All-particle limit and measure.** The normalisation $\langle\wedge u,\wedge v\rangle=\det\langle u_i,v_j\rangle$ requires the factor $1/p!$ in passing from $\mathbb R^p$ to $\Delta_p$. This was missing and is now stated. Surjectivity and the strong convergence of $\Lambda^pP_n$ are fine. The density argument no longer routes through the step embeddings.
- **Wavelet packets versus step functions.** The step embeddings $J_n$ occur only as comparison maps in the proofs. The proposed image is $\Lambda^pI_n$, a Slater determinant of scaling functions $\phi_{n,n_i}$, and this is now stated in Corollary 7. The earlier text gave the formula for $\Lambda^pJ_n$ in the corollary, which could be read as the image. That formula was removed.
- **Symmetrisation versus statistics.** The determinant is bookkeeping of ordered positions. A permanent would give $\tfrac18$ instead of $\tfrac14$ for the contact amplitude, as `tests/test_wavelets.py` confirms. No exchange statistics is attached to the labels, and braid phases enter only through $c$ in $B$ and in the detail sectors.
- **Lemma 5 and Theorem 6.** All identities were rederived, including $h_1-h_0=h_2-h_3$, $h_3-h_0=h_2-h_1$, $h_0^2+h_3^2=\tfrac14$, $(|h_0|+|h_3|)^2=\tfrac38$, the geometric tail, the support recursion $[a,b]\mapsto[2a-1,2b+2]$ and the refinement equation.
- **Finite windows versus $\mathbb Z$.** The string version $S_N$ equals $S$ on vectors supported on coarse cells $1,\dots,N-2$, since all gates touching their fine support lie inside the string. Proposition 4(b) now selects a window with a spare cell on each side and uses that gates on two vacancies are trivial.

## Substantive objections and repairs

1. **Braid uniqueness.** The original padding proof appealed to "uniqueness of positive permutation braids" in [Ka95, Ch. XIII]. That is unnecessary. The shuffle $\beta_N$ is now defined by an explicit recursion (cable $O_N$ over the new even strand $e_N$) and Lemma B proves by induction, using the two hexagons and the interchange law, that adding a cell on the left is the crossing of $o_0$ over the cable $E_N$. The proof compares two three-crossing composites that differ only by the order of two crossings on disjoint tensor factors.
2. **Role of the half-braiding.** Right padding needs only the interchange law. Left padding needs naturality of $c_{o_0,-}$ in its second argument, applied to an arbitrary $T\in\mathrm{End}(E_N)$. Symmetry of $c$ is not needed and charge preservation of $T$ is not needed. On the $\mathbb Z_3$ model with $T$ random grading-preserving on two sites, $B_{I'}(T\otimes1)=B_I(T)\otimes1$ and $B_{I'}(1\otimes T)=1\otimes B_I(T)$ held to $2\times10^{-15}$, and a three-site $T$ padded to four cells held likewise on both sides. The recursion from the left and from the right gave the same $\beta_3,\beta_4$, and $B$ built with $c$ and with $c^{-1}$ differed by order one, so the dependence of $\alpha$ on $c$ is real and is now recorded. The map $\mathcal V$ does not depend on $c$.
3. **Definition of $\alpha$.** It is now $\mathrm{Ad}_{L_2}\mathrm{Ad}_{L_1}\circ B$, with $B$ padding-compatible and the layer automorphisms of $\mathfrak A$. Homomorphism, unitality and injectivity follow without a separate cancellation argument.
4. **Unitality under padding on both sides.** Stated and proved in 4(a), with $\alpha(1)=1$ and isometry from AF uniqueness of the norm.
5. **Vacuum detail.** "Once some $a\in\mathrm{Irr}_*$" was imprecise. Any $a\in\mathrm{Irr}_*$ has $\bar a\in\mathrm{Irr}_*$, so $K_1^{\rm od}\supsetneq\mathbb C\Omega$ for $N\ge2$ whenever $\mathrm{Irr}_*\ne\emptyset$.
6. **Diagnostics.** The numerical paragraph (80-site checks, "$-1.2247$", "$0.4987$", twelve random gates on eight sites) was not reproducible from the repository and was removed. It now points to `tests/test_wavelets.py`, which is exact but limited to filters and two-particle minors and does not cover three particles, Lemma 5, Theorems 3 and 6 or any braided case. The test suite passes (19 tests). The quoted decimal values for the Evenbly–White filter were dropped, since the closed form was checked directly and the printed truncation differs from the rounded value in the last digit.
7. **Citations.** [Ka95] was narrowed to Ch. XI and Ch. XIII §1 for coherence and hexagons, and the claim that it proves positive-braid uniqueness was dropped. The unitary refinement of strictification is stated as unchecked.

## Not verified

- Page-level content of [Da88], [EW16], [EW18] and [Ka95] was not rechecked. The mathematical content used from them was verified independently above, so none of the proofs depends on them.
- The unitary refinement of strictification of a unitary braided fusion category. It is standard, but not rechecked here.
- No test with a non-abelian category such as Fibonacci. The $\mathbb Z_3$ model is abelian, so it exercises non-symmetric braiding, repeated labels and the cable-crossing identities, but trivial multiplicity spaces. Multiplicities enter the proofs only through Schur's lemma and the isometry of $\Phi$.
- The register `research/README.md` was not touched.
