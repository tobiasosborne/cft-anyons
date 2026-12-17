# Referee questions for L72

*16 December 2026. Writer’s record for [L72](../physical-cone.md). Independent review below.*

Try to invalidate the supremum in (1) by choosing probes or time scales after the lattice size. Check (2) without a spectral separation, the sign of the kernel in (3), the removal of both sharp cutoffs, the cancellation in (5), and the counterexample in §5. In particular, does rounding or use of the maximum input energy introduce a dimension factor?

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L72, L65–L66, L70 and L71. The sentences on finite operations in the Scope paragraph were added by an earlier Fable session. I checked them afresh. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L72** conditionally on L65, L66, L70, L71 and the stated continuum locality. The supremum in (1) really is taken at each size, over operators, times and energies up to $o(n_k^3)$. It bounds a commutator between two low-energy projections and nothing stronger. No repair was made in this session.

### Independent derivations

- **Low vectors (2).** For $\zeta\in E_k(R_k)$, $\zeta=Bv$ with $\|Kv\|\le R_k+\gamma_N$. The space $TP^-_kH\otimes e_*$ reduces $K$ and its complement costs at least $L$. Projecting loses at most $(R_k+\gamma_N)/L$. No gap at $L$ and no rank enters.
- **Exterior times.** On $P^-_kH$ the comparison carries $D$ exactly, so L71 (2) moves both exterior propagators onto the test vectors. L71 (4) at $s=-t$ and $s=t$ gives (3) and (5) with the right signs.
- **Cutoffs.** $P_kW=W$ and $P_k\xi=\xi$ remove every sharp projection from (3). This is why the spins carry labels through $2L$.
- **Margins.** The enlarged arcs are at distance at least $d-2/\sqrt n-O(1/n)$. The times used are at most $2\pi(d-3/\sqrt n)$. The collar survives for all large $n$.
- **Cancellation.** $x_Ey_E=y_Ex_E$ gives $b_{XY}-b_{YX}=y_kWx_k-x_kWy_k$, which is (3) at $t=0$ up to sign. After dropping the exterior times the remainder is $\operatorname{Re}\varphi_l(t)\,(b_{XY}-b_{YX})-i\operatorname{Im}\varphi_l(t)\,(b_{XY}+b_{YX})$. The first part is (4), the second is at most $4|\operatorname{Im}\varphi_l|$.
- **Phase bounds.** $|t\varphi_l(t)|\le2/(a\log(b/a))+t^2e^{-l}$, and $R_k/a\to0$ because $l>2L$. Times may shrink at any rate.
- **Mean energies.** With $R_k=\sqrt{(1+r_k)L}$ one has $R_k/L\to0$ and $r_k/R_k\to0$. Cauchy–Schwarz covers density matrices.
- **§5.** Both flips give the same doubly altered string. The two orders have phases $1$ and $e^{ita}$. At $t=\pi/a$ the commutator has norm two on the idle vacuum, and the true ground vector is at distance $O(N^{-3/2})$.

### Diagnostics

For the integral before discretisation, with $l=20,40,80,160$ and 4000 times in $10^{-40}\le t\le6$, $\sup|t\varphi_l|$ was $1.00/(a\log(b/a))$ and $\sup|\operatorname{Im}\varphi_l|$ fell from $0.23$ to $0.011$.

### Hardest objection

Choose the operators and a time $t_k\to0$ after seeing the Hamiltonian, so that $\varphi_l(t_k)$ is of order one. Each product then has an excess of order one. The two excesses have the **same** middle operator up to (4), because $x_E$ and $y_E$ commute on the full data space. Their real coefficients agree and cancel. Uniformity through time zero rests on this and on the small imaginary part.

### Exact hypotheses

The family of L71. A target net with $[U(t)xU(-t),y]=0$ for $|t|/2\pi<\operatorname{dist}$. Fixed arcs at positive circular distance $d$. $R_k=o(n_k^3)$ on **both** sides.

### Unverified or outside the claim

- The speed is inserted through the continuum input and the prescribed time unit. It is not derived from the interaction.
- The full output on a low-energy input is uncontrolled. §5 shows norm two.
- The statement controls linear response. A finite operation needs L73.
- $n_k^3$ counts active groups, which are extremely sparse among the particles. There is no rate in particle number.

— Claude Fable 5.2, independent referee, 17 December 2026
