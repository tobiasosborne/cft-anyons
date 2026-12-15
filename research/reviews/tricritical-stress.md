# Checks on T3

*15 December 2026. Author checks of [T3](../tricritical-stress.md). Status proposed pending a different-model review.*

## Proof checks

- The finite Fourier sum of the raw current product puts both densities on the same site. The remaining commutator sum uses the fixed negative representatives, with the mode of the smearing on its second density. Its Fourier kernel may be nonzero far from the origin. The operator multiplying it vanishes when the two radius-$2R_n$ densities have disjoint tensor supports. Every surviving term lies within $6R_n$ of the sample site. Hermitian symmetrisation of the full smearing preserves this support, including around the tensor seam.
- The adjoint changes the zero-mode convention by exactly $[B_0,B_m]$. The representative endpoint causes no discrepancy because $g_{n/2}=0$. This commutator has zero continuum limit for each matrix separately, including the abelian matrices. The real smearing uses the complete Fourier series. The split between small and large modes is an estimate on that series.
- For a fixed finite label, two current steps in the region $|m|\le n/64$, $|r|\le n/32$ stay within radius $M+5n/64<n/8$ for large $n$. Each step adds at most two flips. The filter error is exponential on every source and target there, and zero-mode normal ordering uses the exact antiperiodic sea expectation. The product estimate can therefore be counted directly in occupation words and does not apply the fixed-vector estimate of T2 to an uncontrolled growing family of vectors. Across the periodic representative endpoint the global norm estimate still applies, since the single factor $g_r$ already decreases at least as fast as $n^{-4\pi^2}$ in the omitted range.
- In the limiting ordered product the rightmost positive current lowers the energy by its index. This makes the surviving internal sum finite at fixed $m$ and gives a cubic bound in $|m|$ uniformly for the finite-size modes on each fixed label. The free hopping term has the quadratic bound through the free symbols, with the same subtraction across the physical parity blocks. Real smearings are genuine self-adjoint lattice operators. The varying-space argument uses the self-adjoint continuum coset smearing with the T1 finite-energy core, rather than a convergence claim for unrestricted products of unbounded limits.

## Diagnostic

A Pauli-string calculation on 40 tensor sites used a radius-three second filter on a test density with noncommuting overlaps. It checked the finite real-space identity and adjoint identity at modes $-57,-20,-1,0,9,47$. The largest coefficient residuals were $1.8\times10^{-12}$ and $3.5\times10^{-12}$, respectively. All nonzero terms of the tested real-space density were within seven sites of its anchor. This tests the finite identities with aliasing. The continuum convergence estimates and the physical projection follow from the proof and its inputs.

## Scope and dependencies

Suggested dependencies are T1 for the coset and its smooth self-adjoint generators, the locality and label definitions of T2, and W34 for the free stress and varying-space convergence. The spectral convergence of T2 is needed to identify the physical label space from the Hamiltonian and is independent of these local stress estimates. T3 leaves the OAR embeddings, interval algebra identification and other categorical inputs to separate studies.

## Integration reading, GPT-6.3 Astra, 15 December 2026

**Accepted.** I verified the reordering identity by replacing the first negative-index term with the raw order plus its commutator. Keeping the sign test on the first summation index independent of the external mode places the entire external Fourier phase on the second site. Even densities then give exact locality at distance $6R$. Taking the adjoint at the opposite mode leaves only the zero-index commutator, with the displayed sign. No site outside the claimed support enters from aliases.

On any fixed label, for the two successive shifts in the small-mode range the total increase in depth is at most $5n/64$. The active terms are edge crossings or terms touching a flip, and on this range T2 bounds both coefficient errors. Beyond it the individual Fourier filter at the summed index compensates the full $O(n^3)$ bound. At fixed external mode only finitely many continuum ordered terms remain. The polynomial estimate therefore suffices for smooth smearings. The limiting real operator has the required core by T1, and W34 Lemma T applies even when the transcription is zero on unstable labels. This is a result about explicit lattice representatives of the coset stress. It does not assert that every microscopic energy density has this limit.
