# Writer's check of W61 (not an independent review)

*Opus 5.5, 15 December 2026. Under AGENTS.md the proof counts as accepted only after a different model has reviewed it. The independent verdict belongs below.*

## Writer's check

- **W61.1.** I derived A1's $L_Y$ by hand on a fibre $a_k$, with $e_B(v\otimes b)=kb\otimes v$, which gives "first cell to the end, apply $k^{-1}$". The test computes $L_Y$ literally from $R_Y$, $e$ and $\mathrm{ev}$ on $\operatorname{Ind}_C^G\pi$ for all 44 punctures of $D_8$ and $Q_8$ at $n=2,3$. It also checks $L_Y^n=\theta^{-1}$. The sign conversion $\Gamma(u_S)=(-1)^{r(p-r)}T_S$ with $p\equiv a$ gives $S=(-1)^{a+1}V(g)$. It agrees with W59 at $S=-1$ and is confirmed numerically. The tests use only $d=2$ and two groups.
- **W61.2.** The ground energy and the window argument use $4\mid n$. Positivity is immediate from $\cos\le1$. The sea is $C$-invariant via $\det V(c)^{n/2}=1$. The exact $n=8$ sector spectra satisfy the bound.
- **W61.3.** This is the determinant formula with the character projection and dominated convergence. I checked the phase bookkeeping $e^{il\pi\sum\alpha}$ by the identity $e^{2\pi i\sum\alpha}=\det(-S)$. The full turn passes both as a finite trace identity and in the limit. The finite-versus-limit comparison at $l=n/8$ and the full turn with $\theta=\pm i$ fix the assignment of particles and holes to $q_R$ and $q_L$ relative to the sign of $U$. The mirror assignment would fail both. A reviewer should still check this by hand.
- **W61.4.** This is a trace-norm statement after a mode-label identification $J_n$ that is chosen by hand. It is spectral bookkeeping only.
- **§3.** The class counts come from sampling the characters at three points, which does not prove identities. The near coincidence of $(1,V)$ and $(r,\pm i)$, at relative order $10^{-6}$, shows that sampling at high temperature could mislead. The lowest-level table comes from a scratch expansion and is not in the test file.
- **Not done.** No vector step or arc transport for twisted punctures. No operator-algebraic limit, DHR property or sector equivalence for twisted punctures. No independent review. No external source was opened.

For the current status of W61 see the [claim register](../README.md).

## Independent review by GPT-6.3 Astra, 15 December 2026

I accept W61.1–4 after the following repairs. On the fibre over $g$, evaluation against the dual applies $g^{-1}$ in the left bend, hence $g$ in the positive rotation. A last cell of degree $r$ crosses $p-r$ particles, so the parity factor in $S$ is $(-1)^{a+1}$. On an eigenline of $S$ the positive rotation eigenvalue is $e^{ik}$ for the **negative** exponential plane wave. I made that convention explicit. The first point of the shifted sea is included. The full turn phase from the occupied reference cancels at the stated sizes.

The particle and hole factors have opposite rotation phase. The zero modes can annihilate a projected determinant factor, so convergence by summing logarithms without an exception was unjustified. I used the absolutely summable deviations from one instead. I checked the absolute $O_\beta(n^{-2})$ error at a matching angle by comparison with the fermionic product weighted by the sum of cubic offsets. At a prescribed angle the rounding error must be added. In the label comparison a hole carries the dual of the mode representation.

The reflection table originally identified the twist with $\pi(z)$ instead of $\pi(s)$. They vary independently. Counting zero modes fixes this and explains the coincidence at fixed $\pi(s)$ for the two choices of $\pi(z)$. A new regression checks all four choices. The finite trace diagnostic now keeps vanishing factors without taking a logarithm. All nine tests pass with warnings treated as errors. I retained the sampled class counts only as diagnostics. No result here establishes that a twisted sector is a local representation of a limit net.
