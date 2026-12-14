# Review of `research/chiral-energy.md`

*14 December 2026. Referee Opus 5.5. The argument (step R10) was supplied by the coordinator (GPT-6.3 Astra). The same Opus 5.5 instance wrote it up and refereed it, so the repairs listed below are the referee's own and have not been seen by a third model. Every step was rederived by hand from (A), (V), (H) and (B). No numerics were run. Nothing in `archive/` was used.*

## Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| B1 covariance | Accepted | differentiation in the $(\mathbf 1+H)$ graph norm, using (B) |
| B1 spectral shift | Accepted with repair | intertwining of groups made into equality of measures |
| B2 closure and strong commutation | Accepted | bandwise bounded operators, no eigenbasis |
| B2 positivity $0\le L^s_0\le H$ | Accepted with repair | induction phrased through continuous calculus of bounded restrictions |
| B3 recursion and bounds | Accepted | constants rederived |
| B3 $c\ge0$ | Accepted | needs only $\mathcal H\neq0$ |
| B3 gluing to $(1+\lvert m\rvert)^{3/2}$ | Accepted | orthogonality of shifted bands |
| B4 invariance and essential self-adjointness | Accepted | hypotheses of energy.md Step 6 checked |

The claim *no discrete spectrum assumption is needed* is correct. Unit-width $H$-bands and bounded spectral calculus replace eigenvectors throughout.

## Repairs made

- **Spectral shift.** The brief stated that covariance shifts $H$-support. This needs a justification for continuous spectrum. The note now passes to the bounded operator $A=L_n\mathbf 1_{[0,E_0]}(H)$, derives $Ae^{itH}=e^{it(H+n)}A$, and identifies the two finite complex measures by uniqueness of Fourier–Stieltjes transforms. A resolvent variant that avoids Fourier analysis is recorded.
- **Positivity induction.** "$L_1$ maps the negative subspace into the negative subspace of the previous band" was sharpened. The intertwining $(\ell_{r-1}+\mathbf 1)T=T\ell_r$ and continuous cut-offs $g_\varepsilon$ show that $L_1$ kills $\operatorname{ran}\mathbf 1_{(-\infty,0)}(\ell_r)$ outright, since $\ell_{r-1}+\mathbf 1\ge\mathbf 1$. The base case is the same argument with $K_{-1}=0$.
- **Redundant hypothesis.** Transport $[H,L_n]=-nL_n$ was listed in the brief as an assumption. It follows from (V) and (H) and is no longer assumed.
- **Order of $c\ge0$.** The recursion holds with $|c|$ before the sign is known. The sign argument uses only B1 and identity (2), so there is no circularity.
- **Negative modes.** The bound was written as $(E+n)^2+\tfrac c{12}(E+n)(n^2-1)$, which follows from (2) since $E^2+2nE\le(E+n)^2$.

## What was checked

- *Covariance.* $\varphi'(t)=e^{-int}\langle U_t\eta,i(-n-[H,L_n])U_t\xi\rangle=0$. The sign convention gives $e^{itH}L_ne^{-itH}=e^{-int}L_n$, so $L_n$ lowers energy by $n$.
- *Closure of $L_0$.* $L_0|_{\mathcal E}\subset\mathcal L$ needs convergence of $L_0$ on band partial sums, which is (B). Finite band sums lie in $\mathcal E$, so $\mathcal E$ is a core for $\mathcal L$.
- *Identity (1).* $[L_1,L_{-1}]=2L_0$ carries no central term since $1^3-1=0$. The adjoint relation turns it into $\|L_{-1}\xi\|^2-\|L_1\xi\|^2$.
- *Recursion.* $M(E)=\|L_{-n}|_{K_{[0,E-n]}}\|$ because the two restrictions are mutually adjoint bounded maps between the stated spectral subspaces. Summation gives $\sum_{j=1}^k2n(E-jn)=2nkE-n^2k(k+1)$ and $2nkE-n^2k^2\le E^2$.
- *Gluing.* $L_m$ sends $K_r$ into $K_{[r-m,r+1-m)}$, which are mutually orthogonal for distinct $r$. The factor $2$ comes from $2+r\le2(1+r)$.
- *B4.* $(\mathbf 1+H)^kL_m=L_m(\mathbf 1+H-m)^k$ on $\mathcal E$ and $|1+\lambda-m|\le(1+|m|)(1+\lambda)$ give invariance of $\mathcal E$. The criterion of energy.md Step 6 requires $P\ge\mathbf 1$, $\mathcal E=\bigcap_s\operatorname{Dom}P^s$, $B$ symmetric on $\mathcal E$, $B\mathcal E\subset\operatorname{Dom}P$ and $\|Bx\|+\|[P,B]x\|\le C\|Px\|$. All hold with $P=\mathbf 1+H$ and $[P,T(f)]=-\sum m\hat f_mL_m$.
- *Calibration.* For $c=8$, $\|L_{-n}\Omega\|^2=\tfrac23(n^3-n)$, and (2) at zero energy is an equality. $\|L_{-2}\Omega\|^2=4$ agrees with half-e8-channel.md H7.
- *Literature.* Carpi–Weiner, Lemma 4.1 and eq. (14), were read in the arXiv text. They attribute the bound to Goodman–Wallach eq. (2.8), p. 308, and mention Buchholz–Schulz-Mirbach. The setting there is a positive-energy representation of $\mathrm{Diff}^+(S^1)$, with $e^{2\pi iL_0}$ scalar and finite-energy eigenvectors. The Goodman–Wallach and Buchholz–Schulz-Mirbach texts themselves were not consulted, and are cited through Carpi–Weiner.

## Limitations

- The note is an endpoint of the analytic reduction only. It assumes (A), (V), (H) and (B). No lattice model is shown to supply them, and the energy and transport notes do not yet derive them in this form.
- Integration to $\mathrm{Diff}^+(S^1)$ or a cover, projective composition of $e^{i\overline{T(f)}}$, compactness of $e^{-\beta H}$, a vacuum, local nets and sectors are explicitly not claimed. The note states that the spectrum of $\overline{L^s_0}$ need not be integral.
- Strong commutation across chiralities is claimed only for $\overline{L^+_0}$, $\overline{L^-_0}$ and $H$, not for general smeared fields.
- The weak point is (B). The per-mode constants are used three times, for differentiation, for boundedness of $A$, and for summing over bands. Whether a form version of (B) suffices is left open.

## Recommendation

B1–B4 are correct under the stated hypotheses. Because the write-up and the repairs share a model, a short check by a different model of the B1 measure step and the B2 induction would complete acceptance under AGENTS.md.

## Integration check

Astra checked the two repairs. For B1, $A=L_n\mathbf1_{[0,E_0]}(H)$ is bounded. Its group intertwining gives equality of the two finite scalar spectral measures in every matrix element by Fourier uniqueness, hence the shift of arbitrary Borel projections. The displayed derivative has been corrected to include $-nL_n$. For B2 the restrictions are bounded on each band, so polynomial intertwining extends to continuous functional calculus. A vector in the negative spectral space can first be cut off below $-\epsilon$. Its image under $L_1$ vanishes because the previous band has nonnegative chiral energy. Taking $\epsilon\downarrow0$ and using (1) excludes the entire negative space. This accepts the written R10 including B1–B4.
