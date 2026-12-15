# Writer's check of `research/time-filter.md` (R22)

*15 December 2026. Opus 5.5, the writing model. **This is not the independent review required by AGENTS.md.** The study stays proposed until a different model checks it.*

## Result as written

Under (A) arc locality, (D) a finite-range density with sum $S$, and (K) a real compactly supported kernel with $K-1$ vanishing moments at time scale $r=L^\beta$:

1. The time-averaged density equals the original plus a discrete divergence of time-averaged currents. Truncating the current evolutions to arcs of $vr+O(\log L)$ bonds gives a strictly local self-adjoint density whose sum is $S$ exactly, at any truncation and any quadrature.
2. A Lieb–Robinson bound holds using only commutation of distant arc algebras (Lemma 1), so it applies to categorical, path and spin representations alike.
3. On fixed scaled windows the compressed smoothed modes agree with the compressed raw modes in operator norm, with error $O(L^{2-K(1-\beta)})$. So $K>2/(1-\beta)$ moments beat the $O(L^2)$ lattice norms, with no energy bound assumed.
4. Leakage above scaled energy $E+L^{1-\beta+\delta}$ is $O(L^{-q})$ for every $q$, which justifies inserting cutoffs in finite products.
5. The R21 tail above fixed unscaled energy, indeed above $L^{-\beta+\delta}$, is superpolynomially suppressed.
6. The smoothed vacuum moment is an exact spectral integral (Lemma 3). It tends to zero only if the energy-weighted weight of $E_{\pm1}\Omega$ vanishes on scaled windows $(\Lambda,c_0L^{1-\beta}]$, and it does tend to zero if this holds on $(\Lambda,L^{1-\beta+\delta}]$ together with the low-window target (Lemma 4).

## Steps I rechecked

- Continuity equation (1.1) for range $R_0$: the telescoping keeps $m=j$ and removes $l=j$. Checked numerically for $R_0=1$.
- Divergence form: in an eigenbasis, $\int\Phi_r(s)e^{i\omega s}ds=(\hat\varphi(r\omega)-1)/(i\omega)$, and $(J_{j-1}-J_j)_{ab}=i\omega(h_j)_{ab}$. The identity is exact. Checked numerically.
- Taylor remainder: $\|\tau_t(Y)-\sum_{k<K}(it)^k\operatorname{ad}^k_SY/k!\|\le|t|^K\|\operatorname{ad}^K_SY\|/K!$, and $\|\operatorname{ad}^K_S(P_EYP_{E'})\|\le(2\max(E,E')/\kappa)^K\|Y\|$ because $P_E$ commutes with $S$.
- Schur multiplier step in (3): $\|\check g\|_{L^1}$ is scale invariant and bounded by $C(\|g\|_1+\|g''\|_1)$, and $g$ vanishes on $|y|<r\Delta/2$.
- Lemma 1 arithmetic: $(6eC|t|/n)^n\le2^{-n}$ for $n\ge12eC|t|$, and $e^{1/(2e)}/2<e^{-1/2}$.

## Gaps and weak points

- **Lemma 1 chain count.** The proof sketches the iteration. The first step has $|I|+2$ choices and later steps three, and the factor from $\|[u_i,B]\|$ at the end is absorbed loosely. The stated constant is plausible but should be rederived by the reviewer. Any constant of the form $C'(|I|+2)e^{-n/2}$ for $n\ge v|t|$ suffices for every use.
- **Interaction-picture claim.** "The first term generates a norm-preserving flow" is standard (Nachtergaele–Sims), but it is stated, not proved. In finite dimension it is the unitary propagator of the time-dependent generator $\tau_t(S_X)$.
- **Part 4** uses norms $O(L^{2+\beta})$ for the kept factors. It is a statement about operator norms of the cut products only, not about convergence of the products.
- **Lemma 4** is conditional on (W0), the low-window form of the vacuum target. (W0) is not proved for either cup chain. The two windows in Lemma 4 differ by $L^\delta$, so it is not quite an equivalence.
- **R1 range.** R1 does not apply to the smoothed density as stated. Section 4 lists two routes, both open.
- **$\kappa$ convention.** R21 uses $\kappa=N/2\pi=L/4\pi$. Nothing depends on the constant.

## What would falsify or confirm

Compute the spectral measure of $E_{\pm1}\Omega$ in $H$ on the Fibonacci and half-$E_8$ cup rings and plot $w_L((\Lambda,c_0L^{1-\beta}])$ against $L$ at fixed $\Lambda$. Growth or a positive plateau for all $\beta<1$ would refute time averaging as the cure (negative form of Lemma 4). Decay would support it, without proving it. The R21 witness gives no information on this window, so a new estimate would be needed for a proof.

## Tests

`python3 -B -m unittest tests.test_time_filter` runs three diagnostics on a Temperley–Lieb ring at $d=2$, $L=8$ strands (Heisenberg representation): the continuity equation, the divergence form with exact sum after truncation and monotone decay of the truncation error in $\ell$, and the compressed moment bound of part 2 for $K=1$ and $K=3$. All pass. They are sanity checks of signs and conventions and do not test Lemma 4.

## Suggested register row

| R22 | Averaging the bond density over microscopic time with a real compactly supported kernel of width $L^\beta$, $0<\beta<1$, written as a divergence of Lieb–Robinson-truncated currents, gives a local density of range $O(L^\beta)$ with exactly the Hamiltonian sum. With $K>2/(1-\beta)$ vanishing moments, compressed modes on fixed windows match the raw ones in norm, leakage above scaled energy $L^{1-\beta+\delta}$ is superpolynomially small, and the R21 tail is suppressed. The smoothed vacuum moment vanishes only if the energy-weighted weight of $E_{\pm1}\Omega$ vanishes on scaled windows up to $L^{1-\beta}$, and does vanish if this holds up to $L^{1-\beta+\delta}$ given the low-window target. | Arc locality and a finite-range density only. The low-window target (W0) is assumed, not proved. R1 does not apply as stated, because the range grows. No mode convergence or CFT claim. | R1, R17, R21 | proposed | [study](time-filter.md), [writer's check](reviews/time-filter.md) |

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept R22 with the changes now in the study. The statement concerns estimates at finite size and a conditional reduction of the vacuum moment.

I redid the current count. With pitch $b$, terms at cell separation $t$ can cross a specified cut in $t$ ways, up to $t=D=\lfloor R_0/b\rfloor$. The old constant $R_0^2 C_0^2$ misses a term already at pitch one. The new $D(D+1)C_0^2$ uses the commutator norm $2C_0^2$. Both currents and the density fit in a common hull of $3R_0$ bonds. A current shared between adjacent densities must use the same truncated evolution in both occurrences.

For the arc bound I iterated the differential inequality, retaining the factorial remainder and counting the first step separately. An exterior bond that contributes to Duhamel is at distance at least $\ell+1$. Keeping $e^{-\ell/2}$ from Lemma 1 gives a faster-than-polynomial remainder at the fixed stated radius and a uniform density bound by comparison with the exact average. The draft's weaker $L^{-m}$ estimate at fixed $m$ would have failed for arbitrarily long fixed products. The insertion order in item 4 is corrected as well.

The low-window Taylor bound only uses the two compressed generators. For leakage I checked that two derivatives on the moving cutoff still give arbitrary inverse powers, so the Fourier integral is bounded independently of multiplicity. For Lemma 4 the actual endpoint is $c_0\kappa/r$. I checked both inequalities and retained the small gap between them. The fixed unscaled R21 witness requires bounded first moment. Neither (W0) nor the intermediate bound is established for either chain.

The finite checks with NumPy pass and skip without it. They check the divergence signs, including pitch two, and small matrix inequalities. They give no evidence of an asymptotic vacuum estimate.
