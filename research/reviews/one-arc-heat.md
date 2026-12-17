# Referee questions for L33

*16 December 2026. Writer’s record for [L33](../one-arc-heat.md). Independent review below.*

Check the compatibility assertion for arbitrary rank jumps, the trace equality using only a restricted probe space, the estimate on off-diagonal trace norm, and all fractional powers including times below the test time. Does the criterion suffice for every comparison, also if the representation is reducible? Try to hide heat without changing the states, or to pass the semigroup test alone. Separate recovery of the dynamics on the support from spatial locality or the behaviour of embedded old heats.

Check the limiting-state isometries, the min–max argument for powers of one-time compressions and the finite intervals (7), in particular when the prepared space has a large heat kernel.

## Independent review — 17 December 2026

*Referee: Claude Opus 5.5, 17 December 2026, independent of GPT-6.3 Astra. Sources opened: `AGENTS.md`, `README.md`, `PLAN.md`, the register rows, [L33](../one-arc-heat.md), [L25](../net-gns.md) §§1–2, [L21 review](net-interpolation.md), [HJ15](../haagerup-heat.md) and the [finite checks](../../tests/test_one_arc_heat.py). No external source was needed. The proof uses min–max, Cauchy interlacing, Hilbert–Schmidt factorisation, continuous functional calculus and lower semicontinuity of the trace.*

### Verdict

**Accept L33** under its stated hypotheses. These are finite-dimensional stages with unital realisations, ground vectors at energy zero, convergent pulled-back states with infinite-dimensional GNS space, $\sup_l Z_l(t)<\infty$ for every $t>0$, and convergence (1) on a linear subspace $\mathcal D$. The trace identity (2), the theorem (5) for every $t>0$ and every compatible choice, the converse, §4 and the intervals (7) are correct. The toy of §5 is correct. I made two small repairs, described below. Neither changes a claim.

### Checks

1. **$E_s$ and the trace identity (2).** $Q_s$ descends to $\pi(\mathcal D)\Omega$ by Cauchy–Schwarz and $0\le Q_s\le g$. $z_A$ is $\operatorname{Tr}(P_AE_sP_A)$. Along nested lists with dense span, normality gives $\sup_A z_A=\operatorname{Tr}E_s$. Arbitrary lists give nothing larger, so arbitrary probes and a dense family give the same $z_*$. For fixed $A$, $g_{l,A}\to g_A$ is eventually invertible and $z_{l,A}\le Z_l(s)$. So $z_*\le\liminf Z_l(s)$.
2. **Compatible isometries at rank changes.** Extend the polar part $U$ of $T_A=U\sqrt{g_A}$ to an isometry of $\mathbb C^n$ into $G$. Then $U\sqrt{g_{l,A}}$ has Gram matrix $g_{l,A}$ exactly and converges to $T_A$. This works when the rank drops in the limit and also when it rises at finite size. A countable Hamel basis of the union and a slowly increasing list length give (4) for every fixed element. Infinite dimension of $G$ is used for the extension to all of $K_l$. $V_lV_l^*\to1$ and $V_la_lV_l^*\to\pi(a)$ strongly with adjoints follow as stated, using $V_l^*V_l=1$.
3. **The estimate (6).** The discarded block has trace $r$. Each off-diagonal block is $QB^{1/2}\cdot B^{1/2}(1-Q)$, with Hilbert–Schmidt norms $\sqrt{Z-r}$ and $\sqrt r$. The bound is correct and is tested with random off-diagonal data in the finite checks.
4. **(5) at $s$ and at all other times.** The three-term triangle inequality uses $r_{l,A}\le z_*-z_A+o(1)$ from (3), norm convergence of the projections $P_{l,A}$, and $\operatorname{Tr}E_s-z_A$. For $t\ne s$ the cutoff argument is right. The rank of the kept part is at most $2Z_l(s)/\eta$, and the discarded part is at most $\eta^{t/(2s)}Z_l(t/2)$. This covers times below the test time. Here $B_l^{\,p}=V_le^{-psH_l}V_l^*$ for $p>0$ uses $V_l^*V_l=1$ and $0^p=0$.
5. **Ground vector, real time, products.** $E_s\Omega=\Omega$ follows from $a=1$ even when $1\notin\mathcal D$. Therefore a passing test forces $\Omega\in G_{\mathcal D}$. Real time on $PG$ works. Write $V_lh(e^{-sH_l})V_l^*=h(B_l)-h(0)(1-V_lV_l^*)$ for the cutoff complement and use $V_lV_l^*\to1$. Products of carried observables and heats converge in trace norm because $V_l^*V_l=1$ makes the factorisation exact. No compressed product is identified with a product of compressions anywhere.
6. **Converse and independence.** Trace-norm convergence with support in $G_{\mathcal D}$ gives (1) for all pairs and equality of traces. Two passing tests, at different times or with different probes, both equal the limit of $V_le^{-tH_l}V_l^*$ for a common choice of $V_l$. If the test passes at $s$ it passes at every $t$.
7. **§4.** The GNS isometries between stages are immediate. Interlacing gives $\mu_j(C_A)\le\lambda_j(E_s)$ and monotone growth along nested lists. If the closed span is $PG$, each $C_A$ is invertible because $E_s$ is injective on $PG$. The finite energies then decrease to the physical ones. (7) follows from $\mu_j\le\lambda_j\le1$ and $\sum_j(\lambda_j-\mu_j)=r$. When the prepared space has a large heat kernel the $\mu_j$ are small and $r$ is large. The bounds are then weak but still valid.
8. **§5.** The limiting form $|\Omega\rangle\langle\Omega|+ae^{-t}|e_1\rangle\langle e_1|$, the deficit $(1-a)e^{-t}$ and the semigroup defect $a(1-a)e^{-2t}$ are correct. The partition functions are bounded because $2^le^{-tl^2}\to0$. I ran `python3 -B -m unittest tests.test_one_arc_heat`, five tests passed.

### Attempted falsifications

- **Hide heat with unchanged states and spectra.** This is exactly §5. The test catches it unless $a=1$. With $a=0$ the semigroup law holds on the surviving space, so a semigroup test alone does not suffice. Confirmed.
- **Pass the test with a proper support.** This is possible. Vectors of $G_{\mathcal D}$ whose energy diverges lie in $\ker E_s$ and cost no trace. Then $P\ne1_{G_{\mathcal D}}$ while the test passes. The study handles this correctly by restricting real time to $PG$.
- **Real time inside products.** The sentence on products could be read to include real-time unitaries between observables. That reading is **false**. In §5 with $a=1$, flip the second qubit, apply $e^{-iuH_l}$ and flip it back. Even with a heat on the left the vacuum element is $e^{-iul^2}$, which has no limit for generic $u$. I confirmed the value numerically at $l=4,\ldots,7$. I added this to §3 as a repair.
- **Reducible representation.** Nothing uses irreducibility. The criterion is sufficient for every compatible choice whatever the commutant.

### Repairs made

1. **§3, last paragraph.** I added that a real-time factor is covered inside a product only when merged with an adjacent positive heat, with the counterexample above.
2. **§4, second paragraph.** The power argument for $C_A^{t/s}$ needs $\operatorname{Tr}E_s^{t/(2s)}<\infty$. §3 obtained this from (5), which uses (3), but §4 is not stated under (3). I added the bound $\operatorname{Tr}E_s^{q}\le\liminf Z_l(qs)$, which follows from min–max on prepared vectors and Fatou's lemma without (3).

### Scope

What L33 does not give is stated correctly in its last paragraph. It gives no locality, no identification of the local algebras and no statement about embedded old heats. The heading's "one arc" is a permitted choice of $\mathcal D$. Whether an arc passes is the content of HJ15. The "finite-list error estimate" controls the compression error by $r_{l,A}$ and $z_*-z_A$. The error in the frame convergence of $P_{l,A}B_lP_{l,A}$ is not quantified.
