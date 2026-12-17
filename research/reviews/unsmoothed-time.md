# Referee questions for L67

*16 December 2026. Writer’s record for [L67](../unsmoothed-time.md). Independent review below.*

Try to invalidate the order of the choices, the extension of the pair frame on the unused directions, and in particular (3). Check the strong assertion after physical output projection in (4), the weak assertion on the entire GNS space and the coset rule at repeated times. Does any intermediate factor see the new register? Test the uniform claim at shrinking times in §4 and the scope of the heat trace and finite-energy assertions. Compare L64 for the moving-mark construction.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L67, L65, L66, L40, L42, L57 §§1–3, with the L40–L42 reviews. My verdicts on [L65](finite-records.md) and [L66](whole-cell-sweep.md) are separate. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L67** conditionally on L38–L40, L42, L57 §§1–3, L65 and L66. This includes the strong limit after physical output projection, the weak limit on all of $\mathcal G$, the coset rule at repeated times and uniformity of the commutator through time zero. I added one sentence of scope, explained below.

### Independent derivations

- **Order of choices.** $S^\circ_{k+1}$, $T_{k+1}$ and the circuit come from L40 and depend only on the previous spins. The padding needs $[Y^L:1]$ of the finished previous ring. Then $E$, next $l$ from $\dim E$ and $\|DP_k\|$, then $N$ from $\|K\|$ and the dimensions. No step refers forward.
- **The program is allowed.** $P_d$ lives on the all-unit list, where the neutral fusion space is one-dimensional. At another source it acts on multiplicities only. So $K$ preserves names and is nonnegative everywhere.
- **Hypotheses of L42.** $V\Lambda_k=c_{k+1}L_kT_k$, so the step error is exactly that of L40 (4). The complementary heat is at most $\dim E\,\dim\mathcal B_l\,e^{-\beta l^4}$ with $\log\dim E<l$ and $\log\dim\mathcal B_l=O(l^2)$. Positivity gives the uniform family bound.
- **Second gate condition.** Split each old group into active idle units, other units and nonunits. A nonunit stays in the first child because the second child contains only units. The other units number at most $[Y^L:1]\le\dim S_{k+1}$ and fit in (one unused vector) $\otimes S_{k+1}$, orthogonal to $S^\circ\otimes S^\circ$. Later gates preserve the all-active subspace of their window and its complement. Hence $V(\operatorname{ran}c_k)^\perp\subset(\operatorname{ran}c_{k+1})^\perp$. An old register vector orthogonal to $e$ counts as an inactive unit.
- **Equation (3).** For $\eta\perp\operatorname{ran}c_k$ every later image is orthogonal to $\operatorname{ran}\Lambda_m$, so $Pj_k\eta=0$. The projection onto $C_k(E\otimes e)$ commutes with $c_kc_k^*$ and dominates it. Therefore $Pj_k=PF_kj_k$ exactly.
- **Strong output.** $W_kF_k$ takes values in $j_k\mathcal K_k$ for earlier probes, since $\sigma$ is reduced there. Thus $PW_kF_k=PF_kW_kF_k$ with no error. The remaining input $(1-F_k)\zeta$ vanishes in norm because $\operatorname{ran}F_k\supset j_{k-1}\mathcal K_{k-1}$. Without the second gate condition one would have only weak convergence here.
- **Word rule (4).** The three data factors converge strongly with adjoints to $P$, $JU(s)J^*-P$ and $1-P$. They match the three terms of $\mathcal U(s)$ one by one. The scalar coefficient is exactly one when the reduced word lies in $G_1$, because $L_1e=0$. Otherwise L65 (3) applies. After deleting zero runs, a merged run is again the sum over one whole consecutive string, which justifies the stated uniformity condition.
- **Commutator through zero.** Write $\varphi_l=\alpha+i\gamma$. The excess is $\alpha(U(t)b-bU(-t))-i\gamma(U(t)b+bU(-t))$. The second term vanishes uniformly. In the first, $\alpha$ is small away from zero and the bracket is strongly small near zero. Equality of the two $b$'s uses both commutations. For noncommuting approximants the two differ by the norm approximation error only.
- **States.** Ground, thermal and finite-energy statements follow from norm or trace-norm convergence of finite-rank or trace-class operators against bounded weakly convergent words.

### Repair made

The closing paragraph now records that §4 does not extend to finite operations. The word $V^*X(t)V$ repeats a time. By (4) the component of $\sigma(V)J\xi$ outside the physical space contributes $J^*\sigma(V)^*(1-P)\sigma(X)(1-P)\sigma(V)J$, independently of $t$. The [L65 review](finite-records.md) gives a finite program with commuting probes on separate factors where this changes a probability from $3/4$ to $3/8$ while the commutator tends to zero.

### Hardest objection

Physical output projection could have picked up mass from high-energy vectors that are invisible to a weak limit. Equation (3) removes this exactly and not just asymptotically. I tried to break it through the old register, unused unit copies, charged groups and wrapped gates. Each stays outside the active idle space.

### Scope and gaps

- The probes are fixed elements of the norm limit. Nothing is uniform over probes chosen at the current size.
- At repeated times the limits are generally not those of the continuum theory. They become so for reducing probes. A sequential measurement uses such words, so its statistics are covered by (4) and not by (2).
- Uncompressed outputs do not converge strongly to the physical answer. The extra directions carry a discontinuous group representation with no physical meaning.
- The rates, dimensions and sizes are not effective. The size growth is recorded in the [L66 review](whole-cell-sweep.md).
- There is no contradiction with [L64](mark-response.md). Its argument needs a fast position band that old probes can read. Here there is no mark, and old probes act as the identity on the only fast register.

— Claude Fable 5.2, independent referee, 17 December 2026
