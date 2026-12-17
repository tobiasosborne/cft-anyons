# Referee questions for L70

*16 December 2026. Writer’s record for [L70](../uniform-bins.md). Independent review below.*

Try to break uniformity over all contractions as the exterior local algebra changes, or at a shrinking collar. Verify the type I averaging and use of adjoints, and check the two Fourier signs and uniformity for arbitrary unbounded intermediate energies. L39 is used on its infinite bins before any finite polar approximation.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L70, L39 §4, L40 and L38 §1. The proofs of L38 and L39 §§1–3 were not checked again. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L70** conditionally on L38–L40. Estimate (1) is uniform over the whole unit ball at the current size, and (2) needs no bound on intermediate energies. One stale sentence was repaired.

### Independent derivations

- **Commutator with the exterior.** Let $\widetilde X=X\oplus0$ on the window. The representative $v_k$ lives on disjoint bins, so it commutes with $\widetilde X$ exactly. Moving $v$ through $\mathcal T_k$ uses $\|v_k\mathcal T_k-\mathcal T_kv\|$ on one side and the adjoint estimate on the other. This gives $\|[B,v]\|\le4\sqrt{p_k}$.
- **One threshold for all $v$.** In L39 §4 the size threshold depends on the arcs, the two buffers and the gaps. On a good configuration the represented operator is correct for the **entire** algebra $A(I_+')$. The estimate contains only $\|v\|$.
- **From commutators to distance.** Each Haar average is within $4\sqrt{p_k}$ of $B$. Full matrices on finite spans with scalars on the complement increase to the type I factor, so a weak cluster point commutes with it. The factors increase to $A(I_+')$ by split and inner continuity. Haag duality puts the second cluster point in $A(I_+)$. Both norm balls are weak operator closed. No modular or amenability constant appears.
- **Finite restriction.** $T_k^*XT_k=T_k^*\widetilde XT_k$ is exact because $T_k$ lands in the finite spins. Two replacements cost $2\epsilon_k$ each.
- **Shrinking collars.** A good configuration meets every closed interval of length $1/n_k$. A collar of $n_k^{-1/2}$ turns has room for two disjoint buffers and the rounding for large $k$. The algebra $A(I_+)$ may vary with $k$, since the averaging is done at each size separately.
- **Signs in (2).** With $g$ even, $W=\int Lg(Lu)U(\mp u)\,du$. The first term becomes $U(t)xU(-t-u)y$ and the second $yU(t+u)xU(-t)$. Each needs one exterior replacement costing $|u|R$. The sum is $\int Lg(Lu)\langle\eta,[x(t+u),y]\xi\rangle\,du$, and only $|u|>\delta$ contributes.

### Repair made

The last paragraph announced an “experiment below” that is not in this study. It now refers to the commutator in L72.

### Diagnostics

For 160 levels extending to $40L$, random unitaries and $R\le4$, I compared the tapered difference with the averaged commutator. The discrepancy was $0.001$ to $0.02$ against the bound $2R\,\|sg\|_1/L$ of $0.3$ to $1.2$. Both Fourier signs are confirmed.

### Hardest objection

A contraction may send the vacuum to arbitrarily high energy, so a cutoff between $x$ and $y$ looks uncontrolled. In (2) the intermediate energy never enters. The smooth taper is rewritten as small time shifts of the **outer** vectors. A sharp cutoff has a kernel with no finite first moment, and the argument fails for it.

### Exact hypotheses

The target satisfies L38 §1, including split, Haag duality, two-interval duality, inner continuity and local diffeomorphism covariance, with $D$ as in L40 §1. The outer vectors lie in $\{D\le R\}$. The commutation in (2) is required on the whole time window $|u|\le\delta$.

### Unverified or outside the claim

- L39 (3)–(5) and L40 (1)–(5) are taken from their reviewed statements.
- The continuum contraction $x$ depends on $X$ and on $k$. No convergence of probes and no rate in $\dim S_k$ is asserted.
- Estimate (1) says nothing about the output of $X$ outside the comparison space.

— Claude Fable 5.2, independent referee, 17 December 2026
