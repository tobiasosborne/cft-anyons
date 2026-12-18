# Independent review of R41

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [one-wave.md](../one-wave.md) at SHA-256 `3dc770825f7101636809562ffecfe7c309111be6ae9b6b2b41013142c51da6c8`.*

**Verdict.** R41.1 and R41.2 are accepted on this revision as stated. They are conditional on R39 and R40 as reviewed in [their](three-harmonics.md) [records](current-moments.md), on R32, R33.1 step 1, R33.3, A48 §§2–3, and for the positivity of $B$ on A63 and A66.3 through R33.3. No numbered step needs repair. The static criterion (4) and the formulas (5) are correct. One clarification is recommended. §2 should state that $D_N$, $\Omega_N$ and $K_{m,N}$ are taken in the unit puncture, which loses nothing because the energy modes preserve punctures and $\Omega_N$ lies there.

## Findings by step

- **§1 ⟨1⟩1.** Accepted. $\mu_1=0$ gives $A=-B$, and R40.2 gives $B\ge0$. If $B=0$ the gap gives $E_m\Omega=0$ for all $m$, both R33 tests hold, and R33.3 gives $c=0$, a contradiction. A further subsequence leaves the vacuum measures unchanged.
- **§1 ⟨1⟩2.** Accepted. At $x=4$ single support gives $C_s(4)=M(4)/(4+s^2)$ and $Q_s(4)=M(4)/(4+s^2)$, so $G_s(4)=p_s(4)$. The third difference of $p_s$ is $B$, so R40.2 (4) on $0,1,4,x$ leaves $(G_s-p_s)(x)/(x(x-1)(x-4))\le0$.
- **§1 ⟨1⟩3.** Accepted. I verified $G_s-p_s=-s^2(x+s^2)x^{-1}((x+s^2)C_s-M)$ symbolically and numerically. The limit $s\downarrow0$ uses the gap. $M(9)/9=8B$ and $M(4)/4=3B$.
- **§1 ⟨1⟩QED.** Accepted. The Jensen argument of R39.3 step 2 needs $C_0(x)=M(x)/x$ only at the index used, here $x=9$. Equality in (2) at $x=9$ then forces support at $\{3\}$, and R39.3 applies to $1,2,3$.
- **§2 ⟨1⟩1.** Accepted. For a simple eigenvalue, second-order perturbation gives $-2\|D_N^{-1/2}Z\Omega_N\|^2$ with $Z=(F_m+F_{-m})/2$. The two momenta are orthogonal for $0<m<N/2$, which holds for $m\le3$ and $N>6$, so this equals $-K_{m,N}$.
- **§2 ⟨1⟩2.** Accepted. $K_1=\int e^{-1}d\mu_1$ at unit time, so $K_1=0$ gives $\mu_1=0$. §1 step 1 used only this, so $B=-a>0$ and $M(4)=-12a$. Cauchy–Schwarz on $e^{1/2}e^{-1/2}$ gives $V^2\le M(4)K_2$, with equality exactly for a single energy.
- **§2 ⟨1⟩3.** Accepted. The energy is $e_2=\sqrt{-12a/K_2}$, so $\lambda=2/e_2=\sqrt{K_2/(-3a)}$. At units $\lambda$ the energies scale by $\lambda$ and masses by $\lambda^2$, so $C_0(m^2)=\lambda K_m$ and (3) becomes $3K_3\le8K_2$.
- **§2 ⟨1⟩QED.** Accepted. $M$ scales by $\lambda^3$, so $B=-\lambda^3a$. Under the wave law $M(4)=2\cdot$ mass of $\mu_2=12B$, and R33.3 gives mass $c/2$, so $c=12B=-12\lambda^3a=2\lambda^2V$. This agrees with $M(m^2)=c\,m^2(m^2-1)/12$ from the Virasoro vacuum.

## Probes requested by the coordinator

- **Static criterion.** The three data are a ground-energy curvature at three harmonics, the linear coefficient $a$ of two finite double-commutator expectations and the variance $V$. The scope remark that $a$ must be the coefficient of $X_N$ and not the full finite moment is correct and essential, since R40 allows $B_N\not\to B$.
- **Concavity.** Used once at $x=9$, with the correct mean from the static equality.

## Scope

- **Accepted.** Under (1), the inequality (2), the equivalence of (3) with the full wave law and the reverse inequality. Without (1), the equivalence of a passing $\lambda$ with (4), uniqueness of $\lambda$ and the formulas (5).
- **Conditional.** On R39, R40, R32, R33.1 step 1, R33.3 and A48 §§2–3.
- **Not claimed and not accepted.** Any of the identities (4) for the lattice.

## Checks

I read AGENTS.md, README.md, notes/overview.md, research/README.md and PLAN.md, then R32–R34 with their reviews, R39 and R40. I recomputed each step, the scaling of energies, masses and moments, and the central charge identities. This review uses dollar-delimited mathematics, and I checked it for control characters other than newlines.
