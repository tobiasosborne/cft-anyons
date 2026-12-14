# Review of `research/range.md`

*Independent referee report, 14 December 2026. Reviewer Opus 5.5. The proofs came from the Astra coordinator (GPT-6.3), so the model differs. The reviewer also typeset the note; every step was rederived by hand before writing.*

## Verdicts

| Item | Verdict |
|---|---|
| R3(a), range $1$ forces $c=0$ | Accepted |
| R3(b), $b_2\to ic/(48\pi s)$, $b_1+2b_2\to0$ | Accepted, with the rate sharpened to $O(N^{-2})$ and the bound $|c|\le96\pi\sup\|h\|^2$ added |
| R4, $\beta=-2\alpha^2$ | Accepted after repair of the hypotheses |
| R4′, sum and difference of chiralities | Accepted |

All are statements about Fourier modes of one fixed density and one sequence of vectors. None asserts a model, a vacuum, convergence or a central charge.

## What was checked

- **Fourier formula.** $f_N(m)=2is\kappa^2N\sum_{r\ge1}b_r\sin(rm\theta)$ from oddness of $b_r$. Oddness uses only relabelling of the sum over $l$, so translation invariance is indeed not needed.
- **Constants.** $\sin4\theta-2\cos\theta\sin2\theta=2\sin2\theta(\cos2\theta-\cos\theta)=-6\theta^3+O(\theta^5)$ and $\kappa^2N\theta^3=2\pi$, so the prefactor is $-24\pi is$. With $f(2)\to c/2$ and $f(1)\to0$ this gives $b_2\to ic/(48\pi s)$, matching the coordinator. At $c=8$, $b_2\to i/(6\pi s)$. The normalised vacuum values $f(1)=0$, $f(2)=c/2$ follow from $[L_m,L_{-m}]=2mL_0+\frac c{12}(m^3-m)$ with $\langle L_0\rangle=0$.
- **R4 identity.** $[\sum e_l,\sum x^je_j]=(x-1)\sum x^j[e_j,e_{j+1}]$ needs $x^N=1$ for the cyclic shift and $N\ge3$ so that $e_{j-1}\ne e_{j+1}$.
- **R4 sign and factors.** The key observation is that $L^+_m$ and $L^-_{-m}$ carry the same phase $x^j$, so their sum is $2\alpha\kappa E(x)$ and their difference $2\beta\kappa Q(x)$. With $H=2\alpha\kappa E(1)$ the commutator is exactly $(2\alpha^2/\beta)\gamma_ND_m$ with $\gamma_N=-i\kappa(x-1)\to m$, and transport gives $-mD_m$. Hence $\beta=-2\alpha^2$; both factors of $2$ and both factors of $\kappa$ were tracked. The relation is invariant under $e\mapsto\lambda e$, a consistency check.
- **R4′.** $[q_{l+2},e_l]=0$, $[e_{l+2},e_l]=0$ and $[h_{l+3},h_l]=0$ were checked from nearest-neighbour commutation. The cross term has sign $s$, the $q$–$q$ term does not, which isolates the mixed commutator $A_N$ in the difference.
- **Numerics.** A scratch script (seven-site qubit ring, independent random $e_j$, random unit vector) confirmed every displayed identity to $10^{-13}$. It is not committed and tests no hypothesis.

## Objections and repairs

1. **Hypotheses of R4.** "Convergence as forms on common lifts" and "$L^+_m-L^-_{-m}$ is not zero" were imprecise. The repair states exactly what is used: transport (T) in one pair of lifts for $(+,m)$ and $(-,-m)$ only, and a nonzero limit (D) of $D_m$ in the same pair. Nothing about $[H,L^+_m-L^-_{-m}]$ is used; that commutator contains $[E(1),Q(x)]$, which is not controlled here.
2. **Same state for both chiralities.** R4′ needs (V3) for $s=\pm$ in the same $\Omega_N$. This is now explicit.
3. **Scope.** "Strictly two-site" was replaced by commutator range $1$, which is what the proof uses and covers path-basis anyon chains whose projectors touch three labels. Escapes (mode-dependent coefficients, longer or quasi-local tails, $m$-dependent states) are listed. The sign of $\beta$ is tied to stated orientation conventions.
4. **Time reversal** was not needed; the sum and difference of chiralities suffice and assume no antiunitary symmetry.

## Not verified

- No comparison with Koo–Saleur-type lattice Virasoro formulas was made, since no source was checked here. Agreement of $|\beta|=2\alpha^2$ with such formulas, and the relative sign, remain open.
- Nothing was computed for any half-$E_8$ seed. Whether a family $\Omega_N$ meets (V3), (T) or (D) is entirely open.
