# Can a mobile branching clock pass the direct reconstruction tests?

**PR118 · Proposal · 22 December 2026.** Independent proposal by Neon. [PR122 §§1–3](astra-followup.md#1-signed-assessment-of-n-2) qualify the obstructions, repair the Q-system count and specify what the smaller site gives. See the register for the scope of any reviewed result. [Guide and source provenance](README.md) · [Claim register](../../README.md)

---

## Executive Verdict and Summary

**Question.** *Can a finite density of mobile, branching categorical degrees of freedom turn the exact coherence mechanism of the clock into intrinsic conformal dynamics?*

### Explicit Verdict

1. **Literal / exact clock-coherence conjecture (Conjecture C-FF): REFUTED (PROVED FALSE for every nontrivial unitary fusion category $\mathcal C$).**
   No frustration-free or sub-Casimir local Hamiltonian—in particular, no clock Hamiltonian built from positive transition squares $\sum_j \|v - Du\|_j^2$ or any fixed finite-range Hermitian density $h$ with frustration excess $\Phi_n(h) := e_n - n\lambda_{\min}(h) = o(1/n)$—can pass even the first two conditions of [PR1](../principle.md) (Test 1 and local preparation (I)), even modulo arbitrary lattice divergences or arbitrary choices of velocity (Theorem 1(a)). Passing all four PR1 conditions quantitatively forces $\lim_{n\to\infty} n\Phi_n(h) = +\infty$ (Theorem 1(b)), and in the reflected class [PR10 (R)](../pressure.md) forces **strictly extensive bulk frustration** $\lim_{n\to\infty} \Phi_n(h)/n > 0$ (Theorem 1(d)).

2. **Ancillary finite-density and inert/Q-system obstructions: PROVED FOR ALL $\mathcal C$.**
   - Any locally conserved single-site mark projection $m$ with a uniform $1/n$ scaled unit gap must have strictly positive finite density bounded away from $0$ and $1$ (Theorem 2), quantitatively ruling out single-head ($O(1/n^2)$ gap) and all $o(n)$-head clocks.
   - Transparent central transport along open paths gauges away ([L92.1](../../occupied-programs.md)) and single-loop return is scalar ([L90.1](../../coherent-loops.md)); pure finite-density hopping on $Y = 1 \oplus B$ ($B$ self-dual, $d_B > 1$) suffers exponential thermal explosion $\operatorname{Tr}_{K_{1,n}} e^{-sD_{1,n}} \ge c e^{-Cs} d_B^{\alpha n} \to \infty$ at every finite-density chemical potential $|\mu| < 2$ (Theorem 3(b)); and augmenting hopping by the commuting frustration-free branching projector $P = d_Q^{-1} m^* m$ of **any** standard unitary Q-system $(Q, m, \iota)$ with $d_Q > 1$ confines every puncture with nontrivial topological spin $\theta_z \ne 1$ (which exists in every nontrivial $\mathcal C$) to scaled energy $\Omega(n)$ (Theorem 3(c)).

3. **Redesigned frustrated turned branching-clock conjecture for PR0 (Conjecture C-TBC): PARTIALLY PROVED (strongest all-category structural, spectral-separation, PR1 (II), finite-density, non-spectator extensive branching-gain, single-coupon cost, and half-ring correlation theorems proved for EVERY nontrivial unitary fusion category $\mathcal C$), BLOCKED AT PR0.**
   Replacing exact clock coherence ($\Phi_n = 0$) by a **frustrated, strictly positive turned branching-clock bond** $(Y_{\mathcal C}, T_{\mathcal C})$—canonical for every nontrivial unitary fusion category $\mathcal C$ with arbitrary unitary associator, arbitrary fusion multiplicities, arbitrary Frobenius–Schur indicators $\nu_a \in \{0, +1, -1\}$, and pointed categories handled intrinsically—we prove uniformly for **every** nontrivial $\mathcal C$:
   - **Theorem 4** (*proposed*): Explicit finite categorical rule for $Y_{\mathcal C} = 1 \oplus B_{\mathcal C}$ and range-2 density $h_{\mathcal C} = -T_{\mathcal C}(\varepsilon_2; \varepsilon_2, \eta)$ (with explicit universal constants $\varepsilon_2 = \eta = (200D)^{-1}$, zero existential parameters), passing all three finite turn tests of [PR103 (1)](../branching-turn.md) with explicit universal spectral margins via an entrywise-positive Perron–Frobenius unit block.
   - **Theorem 5** (*proposed*): Simple unit ground, strict finite-size joint spectral separation across all punctures of $Z(\mathcal C)$, unconditional [PR1 (II)](../principle.md) energy regularity on all $M \in 4\mathbb N$, bulk energy density convergence $|\Lambda_M - M f_\infty| \le K/M$, uniform strictly positive finite density of the vacancy and every simple species, uniform strictly positive local output norms for hopping, pair conversion, branching, and recoupling, and—on the 1-cell translation-invariant alternating version $(Y_{\mathcal C}^2, A(\varepsilon_2), B)$—**rigorous non-spectator extensive quadratic bulk branching gain** $\Lambda_1(\varepsilon_2) - \Lambda_1(0) \ge c_* \varepsilon_2^2 N$ and strictly positive uniform equilibrium branching density $\frac{1}{N}\langle \psi, X_{\mathrm{even},z}\psi\rangle \ge c_*\varepsilon_2/2 > 0$ on every bounded scaled energy band in every puncture whenever $\mathcal C$ admits occupied fusion ($\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$).
   - **Theorem 6** (*proposed*): Universal all-category generalization of [PR106](../local-branch-cost.md) (single-coupon energy cost lower bound $\exp(-C_{\mathcal C} B_0^k)$ in every nonunit puncture $z \in Z(\mathcal C)$) and [PR102](../branching-bond.md)/[PR105](../branching-order.md)/[PR107](../branching-stability.md) (universal half-ring height-correlation necessary rate $R_M^{(A)} = O(1/\log M)$ for every real zero-mean height multiplier $A$, without assuming a real splitting gauge).

4. **Exact Remaining Open Gap (Why Full PR0 Is Not Proved Here).**
   By [PR68.1](../neutral-reconstruction.md), since our alternating cell construction $(Y_{\mathcal C}^2, A^{\mathrm{cent}}(\varepsilon_2), B^{\mathrm{adj}})$ satisfies [PR10 (R)](../pressure.md) for every nontrivial $\mathcal C$, proving PR0 for it reduces **equivalently** to proving the four unit-ring measurements of PR68.1 on $K_{1,N}$: unit heat purity **(U)** (giving a *uniform* $1/N$ scaled unit gap), shrinking-window / half-turn local preparation **(S)/(H)**, two-window charged-order entropy **(O)** ($< \log 2$), and static three-harmonic one-speed response **(V)** (ruling out unequal speeds as in [PR14](../families.md) and hidden phases as in [PR15](../coexistence.md)). Establishing that a fixed universal coupling (or a finite categorical tuning rule with no external CFT seed) hits a conformal critical manifold for **every** unitary fusion category—including exotic non-integrable categories beyond the [PR70](../closure-limits.md) closure barrier such as Haagerup $\mathcal H_3$, Asaeda–Haagerup, and Extended Haagerup—would in particular construct a completely rational local conformal net realizing $Z(\mathcal C)$ and $\mathcal C$ for every unitary fusion category, which remains an open fundamental problem.

---

### Summary Table of Claims

| Claim | Scope | Status |
|---|---|---|
| **Conjecture C-FF** (exact / sub-Casimir clock coherence $\implies$ PR1) | Every nontrivial UFC $\mathcal C$ | **Refuted** (Theorem 1) |
| **Theorem 1** (Universal lattice Epstein–Glaser–Jaffe obstruction: $n\Phi_n \to 0$ fails Test 1 + (I); PR1 $\implies n\Phi_n \to +\infty$; sub-extensive collapse; PR10 (R) $\implies \Phi_n/n \to f_0 > 0$) | Every nontrivial UFC $\mathcal C$, any generating $Y \supset 1$, any range-$k$ Hermitian $h$ | **Proposed** (full Lamport proof, §2.1) |
| **Theorem 2** (Quantitative finite-density LSM necessity for conserved mark projection) | Every nontrivial UFC $\mathcal C$, any range $k \ge 2$ Hermitian $h$, conserved single-site projection $m$ | **Proposed** (full Lamport proof, §2.2) |
| **Theorem 3** (Transparent gauging/scalar return; exponential hopping explosion for all $|\mu|<2, d_B>1$; universal Q-system $\Omega(n)$ confinement of $\theta_z \ne 1$) | Every nontrivial UFC $\mathcal C$, any self-dual $B$ ($d_B>1$), any standard unitary Q-system $(Q,m,\iota)$ ($d_Q>1$) | **Proposed** (full Lamport proof, §2.3) |
| **Theorem 4** (Canonical turned branching-clock $(Y_{\mathcal C}, T_{\mathcal C}(t; \varepsilon_2, \eta))$ passes all three PR103 (1) tests with explicit universal $\varepsilon_2 = \eta = (200D)^{-1}$) | Every nontrivial UFC $\mathcal C$, arbitrary associator, multiplicities, $\nu_a \in \{0, \pm 1\}$, pointed intrinsically | **Proposed** (full Lamport proof, §3) |
| **Theorem 5** (Simple unit ground, strict finite-size joint separation, unconditional PR1 (II), finite density NAF1, local branching/recoupling norm NAF2, extensive quadratic bulk branching gain & equilibrium branching density NAF3) | Every nontrivial UFC $\mathcal C$ (NAF3 whenever $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$) on $M \in 4\mathbb N$ | **Proposed** (full Lamport proof, §4) |
| **Theorem 6** (Universal single-coupon cost lower bound $\exp(-C_{\mathcal C} B_0^k)$ for all $z \ne 1$, and universal half-ring height-correlation necessary rate $g_{\mathrm{ch}} \le C_{\mathcal C,A}/(R_M^{(A)}\log(2+MR_M^{(A)}))$ for arbitrary complex associators) | Every nontrivial UFC $\mathcal C$, every $z \in \operatorname{Irr}(Z(\mathcal C))\setminus\{1\}$, every real zero-mean height multiplier $A$ | **Proposed** (full Lamport proof, §5) |
| **Conjecture C-TBC** (Turned branching-clock family passes PR68.1 (U), (S)/(H), (O), (V) $\iff$ PR0) | Every nontrivial UFC $\mathcal C$ | **Open** (exact gap isolated in §6) |

---

## 1. Conventions, Conjectures, and Nonvacuous Active-Fusion Criteria

### 1.1 Categorical and Ring Conventions

Throughout, $\mathcal C$ is a nontrivial finite unitary fusion category in the standard spherical conventions (S), (T), (P) of [A1 §1](../../annulus-lattice.md), with finite simple representative list $\operatorname{Irr}(\mathcal C)$ containing the tensor unit $1$, Frobenius–Perron/categorical dimensions $d_a \ge 1$, and global dimension $\mathcal D := \sum_{a \in \operatorname{Irr}(\mathcal C)} d_a^2 > 1$. Let $Z(\mathcal C)$ be its Drinfeld centre, $F: Z(\mathcal C) \to \mathcal C$ the forgetful functor, $c_{z,w} = e^z_{Fw}$ the unitary braiding, and $\theta_z = \omega_z 1_{Fz}$ ($|\omega_z| = 1$) the ribbon twist on each simple $z \in \operatorname{Irr}(Z(\mathcal C))$ ([A1 §1–§2](../../annulus-lattice.md)). Note $\sum_{z \in \operatorname{Irr}(Z(\mathcal C))} d_z^2 = \mathcal D^2 > 1$ ([L3 §2](../../tube-paths.md), citing [Etingof–Nikshych–Ostrik, Prop. 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32)).

Given a generating site $Y \in \mathcal C$ containing $1$ and a size $n$, the punctured spaces and joint space are
$$
K_{z,n} = \operatorname{Hom}_{\mathcal C}(Fz, Y^{\otimes n}), \qquad K_n = \bigoplus_{z \in \operatorname{Irr}(Z(\mathcal C))} K_{z,n}, \qquad \langle f, g\rangle = \operatorname{Tr}_{Fz}(f^* g).
$$
Let $L_Y$ be the [A1](../../annulus-lattice.md) left bend and $U = L_Y^{-1}$ the positive one-site rotation. For a fixed finite-range Hermitian interaction $h \in \operatorname{End}(Y^{\otimes k})$ ($k \ge 1$), let $h_j = U^j (h \otimes 1_{Y^{\otimes(n-k)}}) U^{-j}$ ($0 \le j < n$) be its cyclic translates including the [A1–A2](../../annulus-lattice.md) seam bend, and set
$$
S_n = \sum_{j=0}^{n-1} h_j, \qquad e_n = \min\operatorname{spec} S_{1,n}, \qquad D_n = n(S_n - e_n 1), \qquad E_{m,n} = n\left(\sum_{j=0}^{n-1} e^{2\pi i m j/n} h_j - \delta_{m,0} e_n 1\right),
$$
with $D_{z,n} = D_n|_{K_{z,n}}$ and unit ground vector $\Omega_n \in K_{1,n}$ ([PR1 §1](../principle.md)). In §§3–5 we also follow the heat-bond convention of [PR10](../pressure.md) and [PR103](../branching-turn.md), writing $T = -h \in \operatorname{End}(Y^2)$, $L_M = -S_M = \sum_{j=0}^{M-1} T_j$, $\Lambda_M = -e_M = \max\operatorname{spec} L_{1,M}$, so $D_M = M(\Lambda_M 1 - L_M)$ identically.

### 1.2 Nonvacuous Quantitative Active-Fusion Criteria (*proposed*)

To separate genuine categorical mobility and branching from inert spectators (such as the free-fermion/hopping models of [W11](../../hopping.md), [W74](../../cluster-input.md), or the unbranched mobile models of [PR101](../unbranched-mobile.md)), we define four quantitative, falsifiable criteria on a site $Y = 1 \oplus \bigoplus_{\sigma \in \mathcal I} b_\sigma$ containing $1$ and every simple of $\mathcal C$, with range-2 Hamiltonian $S_n = -L_n$ on a schedule $n \in q\mathbb N$:

- **(NAF1) Uniform Finite Density of All Generating Species.** There exists $c_1(\mathcal C) > 0$ such that for every fixed energy cutoff $K \ge 0$, every sufficiently large scheduled $n$, every simple puncture $z \in \operatorname{Irr}(Z(\mathcal C))$, every unit vector $\psi \in K_{z,n}$ with $\langle \psi, D_{z,n}\psi\rangle \le K$, and every site $j$:
  $$
  \langle \psi, P_{1,j}\psi\rangle \ge c_1(\mathcal C) \qquad \text{and} \qquad \langle \psi, P_{\sigma,j}\psi\rangle \ge c_1(\mathcal C) \quad \forall \sigma \in \mathcal I.
  $$
- **(NAF2) Uniform Local Branching and Recoupling Output Norm.** Whenever $\mathcal C$ admits nonunit occupied fusion, i.e. $\mathcal F := \bigoplus_{\sigma, \tau, \eta \in \mathcal I} \operatorname{Hom}(b_\sigma, b_\tau \otimes b_\eta) \ne 0$ (which holds for every nontrivial $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$), let $Z_j$ denote the odd-occupation-parity trivalent split/fuse part of the local bond $T_j$ (mapping $(1 \otimes B) \oplus (B \otimes 1) \leftrightarrow B \otimes B$) and $R_j$ the occupied-pair recoupling part on $B \otimes B$. There exists $c_2(\mathcal C) > 0$ such that for every fixed $K \ge 0$, every sufficiently large scheduled $n$, every puncture $z$, every unit vector $\psi$ with $\langle \psi, D_{z,n}\psi\rangle \le K$, and every active link $j$:
  $$
  \|Z_j \psi\| \ge c_2(\mathcal C) \qquad \text{and} \qquad \|R_j \psi\| \ge c_2(\mathcal C).
  $$
- **(NAF3) Extensive Bulk Branching Gain and Positive Equilibrium Branching Density.** Writing the total heat sum as $L(\varepsilon) = L_0 + \varepsilon X_{\mathrm{br}}$ where $L_0$ preserves global occupation parity $U_{\mathrm{par}} = \bigotimes_j (P_1 - P_B)$ and $X_{\mathrm{br}}$ is the sum of trivalent split/fuse terms ($U_{\mathrm{par}} X_{\mathrm{br}} U_{\mathrm{par}} = -X_{\mathrm{br}}$), require whenever $\mathcal F \ne 0$ that there exist $c_3(\mathcal C), c_4(\mathcal C) > 0$ such that for all sufficiently large scheduled $n$:
  $$
  \Lambda_1(\varepsilon) - \max\operatorname{spec}_{\text{joint}} L_0 \ge c_3(\mathcal C) n,
  $$
  and consequently, for every fixed $K \ge 0$, every puncture $z$, and every unit vector $\psi \in K_{z,n}$ with $\langle \psi, D_{z,n}(\varepsilon)\psi\rangle \le K$,
  $$
  \frac{1}{n}\langle \psi, X_{\mathrm{br}, z}\psi\rangle \ge c_4(\mathcal C) > 0.
  $$
  Criterion (NAF3) quantitatively certifies that trivalent fusion/branching actively lowers the bulk ground-state energy extensively beyond the unbranched parity-conserving dynamics, rather than acting as a zero-expectation perturbation or an inert spectator.
- **(NAF4) Continuum Sector Recovery (PR0).** All four conditions of [PR1 §2](../principle.md) hold with common unit subtraction $e_n$ and one speed $v > 0$, recovering the conformal inclusion $\pi A \subset B$ with $[B(I):\pi A(I)] = \mathcal D$, $\mu_A = \mathcal D^2$, $\mu_B = 1$, DHR category $Z(\mathcal C)$, and oriented recovery of $\mathcal C$.

### 1.3 Two Precise Falsifiable Conjectures

We separate the literal clock-coherence question from the redesigned frustrated branching-clock target.

> **Conjecture C-FF (Literal Exact / Sub-Casimir Clock Coherence — REFUTED in §2.1).**
> For a nontrivial unitary fusion category $\mathcal C$, there exist a generating site $Y \supset 1$, a fixed range $k \ge 1$, a Hermitian density $h \in \operatorname{End}(Y^{\otimes k})$ whose frustration excess satisfies $n\Phi_n(h) = n(e_n - n\lambda_{\min}(h)) \to 0$ along an unbounded schedule $n \in q\mathbb N$ (in particular, a frustration-free local clock Hamiltonian $h \ge 0$ with $e_n = 0$, such as local coherence squares $\|v - Du\|_j^2$), such that $S_n = \sum_{j=0}^{n-1} h_j$ satisfies PR1 Test 1 and local preparation (I).

> **Conjecture C-TBC (Frustrated Turned Branching-Clock Conjecture — PROPOSED, OPEN; structural half proved in §§3–5, exact gap in §6).**
> Let $\mathcal C$ be any nontrivial unitary fusion category, let $Y_{\mathcal C} = 1 \oplus B_{\mathcal C}$ be the canonical symmetrically self-dual site of §3.1, and let $(A^{\mathrm{cent}}(\varepsilon), B^{\mathrm{adj}})$ be the finite-dimensional family of reflected branching-clock bonds on $Y_{\mathrm{cell}} = Y_{\mathcal C}^{\otimes 2}$ constructed in §§3–4 (carrying finite-density vacancy hopping, pair conversion, all trivalent split/fuse branching histories, and recoupling in a strictly positive turned operator $W_{\mathcal C} > 0$, with no external CFT input, program, or size-dependent coupling). Then there exists an explicit finite categorical choice of couplings inside this strictly positive turned cone (e.g. a single canonical critical point selected by finite categorical data) satisfying (NAF1)–(NAF3) and passing the four unit-ring measurements **(U)**, **(S)/(H)**, **(O)**, **(V)** of [PR68.1](../neutral-reconstruction.md) on all sufficiently large even cell counts, thereby realizing [PR0](../principle.md#6-the-direct-reconstruction-conjecture) via all four PR1 conditions.

---

## 2. Universal All-Category Obstructions

### 2.1 Theorem 1: Universal Lattice Epstein–Glaser–Jaffe Obstruction (*proposed pending independent review*)

Exact clock coherence—such as the Feynman–Kitaev / annular selector Hamiltonians of [L7](../../annular-selector.md), [L10](../../mobile-selector.md), [L14](../../mobile-sweep.md), [L41](../../net-vector-lattice.md), [L91](../../occupied-selector.md), [L92](../../occupied-programs.md), or any transition-square mechanism $\sum_j \|v - Du\|_j^2$—is frustration-free ($\Phi_n(h) = 0$). Theorem 1 proves that exact or sub-Casimir frustration-freeness is universally incompatible with intrinsic conformal dynamics, even without imposing the wave law (III) or energy regularity (II), and regardless of whether $S_n$ is rewritten by any lattice divergence $h'$.

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category ($\mathcal D > 1$), $Y \supset 1$ any generating site, $k \ge 1$ fixed, and $h \in \operatorname{End}(Y^{\otimes k})$ Hermitian. Put $\lambda_{\min}(h) := \min\operatorname{spec}_{\operatorname{End}(Y^{\otimes k})}(h)$, $\tilde h := h - \lambda_{\min}(h) 1_{Y^{\otimes k}} \ge 0$, and on an unbounded size schedule $n \in q\mathbb N$ ($n \ge 2k$) define the frustration excess
$$
\Phi_n(h) := e_n - n\lambda_{\min}(h) \ge 0.
$$
For any fixed $\lambda > 0$, set $H_n := \lambda D_n = \lambda n(S_n - e_n 1)$, $P_n(K) := 1_{[0,K]}(H_n)$, and
$$
\tilde E_{m,n} := \lambda n\left(\sum_{j=0}^{n-1} e^{2\pi i m j/n} \tilde h_j - \delta_{m,0}\Phi_n(h) 1\right) \qquad (m \in \mathbb Z).
$$
Use [A1–A2](../../annulus-lattice.md), [PR1 §2–§3](../principle.md), [PR2 V4–V5](../vacuum.md), [PR3 M2](../overlap.md), [PR4 Q1 and Q4](../wave.md), and [PR10 T-B](../pressure.md).

**Output (Theorem 1).**
- **(1a) Universal no-go for exact and sub-Casimir frustration-free Hamiltonians.** If $\lim_{n \to \infty} n\Phi_n(h) = 0$ along the schedule (in particular, if $h$ is frustration-free, $\Phi_n(h) = 0$), then the ring Hamiltonian $S_n = \sum_{j=0}^{n-1} h_j$ **cannot** satisfy PR1 Test 1 and local preparation (I) simultaneously. In particular, Conjecture C-FF is false for every nontrivial $\mathcal C$, and no rewriting of $S_n$ by another finite-range density $h'$ (lattice divergence), no velocity $v$, and no wave test can rescue it.
- **(1b) Quantitative diverging frustration bound under full PR1.** If $h$ passes all four PR1 conditions on the schedule with speed $v > 0$, then on every [PR4 Q1–Q4](../wave.md) extraction of any subsequence of sizes, with ray central charges $c_+, c_- \ge 0$ ($\max(c_+, c_-) > 0$), every integer $m \ge 2$ satisfies
  $$
  \liminf_{n \to \infty} \big(v(m + 1) + n\Phi_n(h)\big)\big(n\Phi_n(h)\big) \ge \frac{v^2\max(c_+, c_-)}{12}(m^3 - m). \tag{1.1}
  $$
  Consequently $\lim_{n \to \infty} n\Phi_n(h) = +\infty$.
- **(1c) Sub-extensive frustration collapse.** If $\liminf_{n \to \infty} \Phi_n(h)/n = 0$, then for every integer $L \ge k$ the finite open chain $H_L^{\mathrm{open}} := \sum_{j=0}^{L-k} \tilde h_j \in \operatorname{End}(Y^{\otimes L})$ has exact zero eigenvalue ($\min\operatorname{spec} H_L^{\mathrm{open}} = 0$). Moreover, letting $b \ge 1$ be the least integer such that $Y^{\otimes b}$ contains every simple object of $\mathcal C$,
  $$
  0 \le \Phi_n(h) \le (b + k - 1)\|\tilde h\| \qquad \forall n \ge b + k. \tag{1.2}
  $$
- **(1d) Extensive bulk frustration in the reflected class.** If $h$ admits a reflected representation satisfying [PR10 (R)](../pressure.md) (or more generally satisfies $|\Phi_n(h) - n f_0| \le K/n$ for constants $f_0 \ge 0$, $K < \infty$) and passes all four PR1 conditions, then bulk frustration is **strictly extensive**:
  $$
  \lim_{n \to \infty} \frac{\Phi_n(h)}{n} = f_0 > 0. \tag{1.3}
  $$

**Proof (Lamport notation).**

**⟨1⟩1.** On every puncture $K_{z,n}$ ($n \ge 2k$), $\lambda n \sum_{j=0}^{n-1} \tilde h_j = H_n + \lambda n \Phi_n(h) 1 \ge 0$. Whenever $H_n \ge 0$, for every $K \ge 0$ and every $m \in \mathbb Z$,
$$
\|P_n(K)\tilde E_{m,n} P_n(K)\| \le K + \lambda n\Phi_n(h), \tag{1.4}
$$
and for every $m \in \mathbb Z \setminus \{0\}$ and every Borel interval $I = [a_0, b_0) \subset [0, \infty)$ (with $H_n \Omega_n = 0$, $\|\Omega_n\| = 1$),
$$
\|1_I(H_n)\tilde E_{m,n}\Omega_n\|^2 \le \big(b_0 + \lambda n\Phi_n(h)\big)\big(\lambda n\Phi_n(h)\big). \tag{1.5}
$$

**Proof.** By [A2 item 1](../../annulus-lattice.md), each $\tilde h_j$ is a $*$-representation of $\tilde h \ge 0$ in $\operatorname{End}(Y^{\otimes k})$, hence $\tilde h_j \ge 0$ on $K_{z,n}$. Summing over $j = 0, \dots, n-1$ gives
$$
\lambda n \sum_{j=0}^{n-1} \tilde h_j = \lambda n(S_n - n\lambda_{\min}(h) 1) = \lambda n(S_n - e_n 1) + \lambda n(e_n - n\lambda_{\min}(h)) 1 = H_n + \lambda n\Phi_n(h) 1 \ge 0.
$$
In particular, evaluating on $\Omega_n \in K_{1,n}$ gives $\Phi_n(h) \ge 0$. For $m = 0$, $\tilde E_{0,n} = H_n$, so $\|P_n(K)\tilde E_{0,n} P_n(K)\| \le K \le K + \lambda n\Phi_n(h)$. For any $m \ne 0$ and any $\xi, \eta \in K_n$, Cauchy–Schwarz on the positive operators $\tilde h_j = (\tilde h_j^{1/2})^2$ gives
$$
\begin{aligned}
|\langle \xi, \tilde E_{m,n}\eta\rangle| &= \lambda n\left|\sum_{j=0}^{n-1} e^{2\pi i m j/n} \langle \tilde h_j^{1/2}\xi, \tilde h_j^{1/2}\eta\rangle\right| \\
&\le \left(\lambda n \sum_{j=0}^{n-1} \|\tilde h_j^{1/2}\xi\|^2\right)^{1/2} \left(\lambda n \sum_{j=0}^{n-1} \|\tilde h_j^{1/2}\eta\|^2\right)^{1/2} \\
&= \langle \xi, (H_n + \lambda n\Phi_n(h))\xi\rangle^{1/2} \langle \eta, (H_n + \lambda n\Phi_n(h))\eta\rangle^{1/2}.
\end{aligned}
$$
Taking $\xi, \eta \in \operatorname{ran} P_n(K)$ with unit norms yields (1.4). Taking $\eta = \Omega_n$ (so $H_n\Omega_n = 0$) and $\xi = 1_I(H_n)\tilde E_{m,n}\Omega_n$ (so $\langle \xi, H_n\xi\rangle \le b_0 \|\xi\|^2$) gives $\|\xi\|^2 \le (b_0 + \lambda n\Phi_n(h))^{1/2}\|\xi\|(\lambda n\Phi_n(h))^{1/2}$, proving (1.5).

**⟨1⟩2.** Assertion (1a) holds.

> **⟨2⟩1.** Suppose for contradiction that $\lim_{n\to\infty} n\Phi_n(h) = 0$ and that $S_n$ satisfies PR1 Test 1 and (I). Put $\lambda = 1$ (so $H_n = D_n$). Then there is an ordered heat extraction along which the limiting joint Hilbert space $H_{\mathrm{lim}} = \bigoplus_p H_p$ with Hamiltonian $H \ge 0$ and ground $\Omega \in H_1$ has: simple isolated zero $\Omega$ with gap $g > 0$, discrete finite-multiplicity spectrum, $\dim H_1 > 1$, and $\Omega$ separating for every joint proper-arc algebra $\mathcal A(I)$.
>
> **Proof.** By PR1 Test 1 and [PR3 M2](../overlap.md), PR1 (I) implies [PR2 (V)](../vacuum.md) at the fixed inverse temperature $b > 0$. The fixed-range density $h$ satisfies the propagation hypothesis of [PR2 V3](../vacuum.md) (there are $n$ terms $n h_j$ of fixed range $k$, norm $n\|h\|$, overlap at most $2k-1$). By [PR2 V4](../vacuum.md), on a common extraction the heat converges in trace norm, giving discrete finite-multiplicity spectrum, simple zero $\Omega$ with gap $g > 0$, and $\Omega$ separating for $\mathcal A(I)$ on every proper arc $I$. Since $\mathcal C$ is nontrivial, $\sum_{p \in \operatorname{Irr}(Z(\mathcal C))} d_p^2 = \mathcal D^2 > 1$, so $Z(\mathcal C)$ has at least one nonunit simple, and hence any simple tensor generating set of $Z(\mathcal C)$ contains a nonunit simple $p$. By PR1 Test 1, $p$ has uniformly bounded lowest energy, so $H_p \ne 0$ on the extraction. By [PR2 V5 step 2](../vacuum.md), $\dim H_1 > 1$.
>
> **⟨2⟩2.** Along this extraction, the local density $\tilde h_j$ satisfies PR4 Q1 (1), (Q), and (W+) at $\lambda = 1$, and in fact $\|e^{-a H_n}\tilde E_{m,n}\Omega_n\| \to 0$ for every $a > 0$ and every $m \in \mathbb Z \setminus \{0\}$.
>
> **Proof.** The operators $\tilde E_{m,n}$ have the exact form [PR4 Q1 (1)](../wave.md) with $h_{j,n} = \tilde h_j$, $\Lambda_n = \Phi_n(h)$, and $\lambda = 1$. Since $\sup_n n\Phi_n(h) =: M_0 < \infty$, (1.4) gives $\|P_n(K)\tilde E_{m,n} P_n(K)\| \le K + M_0 \le (1 + M_0)(1 + K + |m|)^2$ for all $K \ge 1, m \in \mathbb Z$, which is PR4 Q1 (Q). For any $a > 0$ and $m \ne 0$, splitting $[0, \infty) = \bigsqcup_{j=0}^\infty [j, j+1)$ and applying (1.5) gives
> $$
> \|e^{-a H_n}\tilde E_{m,n}\Omega_n\|^2 = \sum_{j=0}^\infty \|e^{-a H_n} 1_{[j,j+1)}(H_n)\tilde E_{m,n}\Omega_n\|^2 \le \sum_{j=0}^\infty e^{-2aj}\big(j + 1 + n\Phi_n(h)\big)\big(n\Phi_n(h)\big).
> $$
> Because $\sum_{j=0}^\infty e^{-2aj}(j+1) = (1 - e^{-2a})^{-2} < \infty$ and $\sum_{j=0}^\infty e^{-2aj} = (1 - e^{-2a})^{-1} < \infty$, letting $n \to \infty$ gives $\|e^{-a H_n}\tilde E_{m,n}\Omega_n\| \to 0$. Since $H_n \ge 0$ and $t > 0$ imply $\|e^{-t H_n} - e^{-t|m|}\| \le 1$, both limits in PR4 Q1 (W+) follow immediately.
>
> **⟨2⟩QED.** By ⟨2⟩1–⟨2⟩2, all hypotheses of [PR4 Q1](../wave.md) are satisfied. Passing to a further extraction, PR4 Q1 yields limiting operators $\tilde E_m$ on the finite-energy eigenvector span $\mathcal V$ with $\tilde E_0 = H$ and smeared operators $\tilde E(f) = \sum_m \hat f_m \tilde E_m$ satisfying PR4 Q1 (2) whenever $\operatorname{supp} f \Subset I$. For every $m \ne 0$ and every unit eigenvector $\eta \in \mathcal V$ of $H$ with energy $e$, let $\eta_n$ be the matching ordered unit eigenvector of $H_n$ with eigenvalue $e_n \to e$; then
> $$
> |\langle \eta, \tilde E_m \Omega\rangle| = \lim_n |\langle \eta_n, \tilde E_{m,n}\Omega_n\rangle| = \lim_n e^{a e_n}|\langle \eta_n, e^{-a H_n}\tilde E_{m,n}\Omega_n\rangle| \le e^{ae}\lim_n \|e^{-a H_n}\tilde E_{m,n}\Omega_n\| = 0.
> $$
> Also $\tilde E_0 \Omega = H\Omega = 0$. Hence $\tilde E_m \Omega = 0$ for all $m \in \mathbb Z$, so $\tilde E(f)\Omega = 0$ for every real $f \in C_c^\infty(I)$ (with $I$ any proper arc). By PR4 Q1 (2), $\langle \tilde E(f)\eta, Y\Omega\rangle = \langle \eta, Y\tilde E(f)\Omega\rangle = 0$ for all $\eta \in \mathcal V$ and $Y \in \mathcal A(I)'$. Since $\Omega$ separates $\mathcal A(I)$, $\mathcal A(I)'\Omega$ is dense in $H_{\mathrm{lim}}$, so $\tilde E(f)\eta = 0$ on $\mathcal V$. Taking a smooth partition of unity $1 = f_1 + f_2 + f_3$ on the circle with each $\operatorname{supp} f_r \Subset I_r$ a proper arc gives $H = \tilde E_0 = \tilde E(1) = \sum_{r=1}^3 \tilde E(f_r) = 0$ on $\mathcal V$, contradicting $\dim H_1 > 1$ and $H \ge g(1 - |\Omega\rangle\langle\Omega|)$ with $g > 0$.

**⟨1⟩3.** Assertion (1b) holds.

**Proof.** Assume $h$ passes all four PR1 conditions at speed $v > 0$, and put $\lambda = v^{-1}$, $H_n = v^{-1} D_n$. For any fixed nonzero $m \in \mathbb Z$ and all $n > |m|$, $\sum_{j=0}^{n-1} e^{2\pi i m j/n} = 0$, so $\tilde E_{m,n} = \lambda E_{m,n}$ coincides literally with the rescaled PR1 mode of [PR4 Q1 (1)](../wave.md). Let $(n_r)$ be any subsequence of the schedule; by [PR1 §2 step 2](../principle.md) and [PR4 Q1–Q4](../wave.md), pass to a common extraction with Virasoro modes $L_m^\pm$ on $\mathcal V$ and central charges $c_+, c_- \ge 0$ satisfying $\max(c_+, c_-) > 0$ (PR4 Q4 QED). Fix an integer $m \ge 2$ and $\sigma \in \{+,-\}$. By PR4 §2 and Q4, $E_{-\sigma m}\Omega = L_{-m}^\sigma \Omega \in \ker(H - m)$ and
$$
\|E_{-\sigma m}\Omega\|^2 = \langle \Omega, [L_m^\sigma, L_{-m}^\sigma]\Omega\rangle = \frac{c_\sigma}{12}(m^3 - m).
$$
Let $\{e_1, \dots, e_d\}$ be an orthonormal basis of the finite-dimensional eigenspace $\ker(H - m)$, and let $\{e_{1,n}, \dots, e_{d,n}\}$ be the matching orthogonal unit eigenvectors of $H_n$ with eigenvalues $E_{i,n} \to m$. Eventually $E_{i,n} < m + 1$ for all $1 \le i \le d$, so Bessel's inequality and (1.5) with $I = [0, m+1)$ give
$$
\sum_{i=1}^d |\langle e_{i,n}, \tilde E_{-\sigma m, n}\Omega_n\rangle|^2 \le \|1_{[0, m+1)}(H_n)\tilde E_{-\sigma m, n}\Omega_n\|^2 \le \big(m + 1 + v^{-1} n\Phi_n(h)\big)\big(v^{-1} n\Phi_n(h)\big).
$$
Letting $n \to \infty$ along the extraction yields
$$
\frac{c_\sigma}{12}(m^3 - m) = \|E_{-\sigma m}\Omega\|^2 \le \liminf_n \big(m + 1 + v^{-1} n\Phi_n(h)\big)\big(v^{-1} n\Phi_n(h)\big).
$$
Multiplying by $v^2$ and maximizing over $\sigma \in \{+,-\}$ gives (1.1). If $L := \liminf_{n\to\infty} n\Phi_n(h) < \infty$, choose a subsequence $(n_r)$ with $n_r \Phi_{n_r}(h) \to L$ and pass to its PR4 extraction; then $(v(m+1) + L) L \ge \frac{v^2\max(c_+, c_-)}{12}(m^3 - m)$ for all integers $m \ge 2$. Dividing by $m^3$ and letting $m \to \infty$ gives $0 \ge v^2\max(c_+, c_-)/12 > 0$, a contradiction. Thus $\lim_{n\to\infty} n\Phi_n(h) = +\infty$.

**⟨1⟩4.** Assertion (1c) holds.

**Proof.** Assume $\liminf_{n\to\infty} \Phi_n(h)/n = 0$. Fix any integer $L \ge k$ and put $\lambda_0(L) := \min\operatorname{spec}_{\operatorname{End}(Y^{\otimes L})}(H_L^{\mathrm{open}}) \ge 0$. For any scheduled $n > L$, by [A2 item 1](../../annulus-lattice.md) every cyclic translate $U^r H_L^{\mathrm{open}} U^{-r}$ ($0 \le r < n$) acts as a $*$-representation of $H_L^{\mathrm{open}}$ on $K_{1,n}$, hence $U^r H_L^{\mathrm{open}} U^{-r} \ge \lambda_0(L) 1$. Each link $\tilde h_j$ lies in exactly $L - k + 1$ translates of the length-$L$ open window, so $\sum_{r=0}^{n-1} U^r H_L^{\mathrm{open}} U^{-r} = (L - k + 1)\sum_{j=0}^{n-1} \tilde h_j$. Evaluating on a unit ground $\Omega_n \in K_{1,n}$ gives
$$
0 \le n\lambda_0(L) \le (L - k + 1)\Phi_n(h) \implies 0 \le \lambda_0(L) \le (L - k + 1)\frac{\Phi_n(h)}{n}.
$$
Taking the lower limit in $n$ forces $\lambda_0(L) = 0$ for every $L \ge k$.

Since $1 \subset Y$ and $Y$ generates the finite fusion category $\mathcal C$, the support sets $S_m := \{a \in \operatorname{Irr}(\mathcal C) : \operatorname{Hom}(a, Y^{\otimes m}) \ne 0\}$ increase with $m$ and exhaust $\operatorname{Irr}(\mathcal C)$ at some finite $b \ge 1$. For any integer $n \ge b + k$, put $L := n - b \ge k$. Since $\operatorname{End}(Y^{\otimes L}) \cong \bigoplus_{c \in \operatorname{Irr}(\mathcal C)} B(\operatorname{Hom}(c, Y^{\otimes L}))$ and $\lambda_0(L) = 0$, there exist $c \in \operatorname{Irr}(\mathcal C)$ and an isometry $v : c \to Y^{\otimes L}$ ($v^* v = 1_c$) with $H_L^{\mathrm{open}} v = 0$, hence $\tilde h_j v = 0$ for all $0 \le j \le L - k$. Because $\bar c \in S_b$, pick an isometry $w : \bar c \to Y^{\otimes b}$ ($w^* w = 1_{\bar c}$) and define
$$
\psi_n := d_c^{-1/2}(v \otimes w) \bar R_c \in \operatorname{Hom}(1, Y^{\otimes L} \otimes Y^{\otimes b}) = K_{1,n},
$$
where $\bar R_c : 1 \to c \otimes \bar c$ is the standard cup with $\bar R_c^* \bar R_c = d_c$ ([A1 §1](../../annulus-lattice.md)). Then $\psi_n^* \psi_n = d_c^{-1}\bar R_c^*(v^* v \otimes w^* w)\bar R_c = d_c^{-1}\bar R_c^* \bar R_c = 1$, so $\psi_n$ is a unit vector. The $L - k + 1$ terms $\tilde h_j$ with $0 \le j \le L - k$ act purely inside $Y^{\otimes L}$ and kill $\psi_n$; the remaining $n - (L - k + 1) = b + k - 1$ terms satisfy $0 \le \tilde h_j \le \|\tilde h\| 1$. By the variational principle,
$$
0 \le \Phi_n(h) \le \Big\langle \psi_n, \sum_{j=0}^{n-1} \tilde h_j \psi_n\Big\rangle \le (b + k - 1)\|\tilde h\|.
$$

**⟨1⟩5.** Assertion (1d) holds.

**Proof.** Under [PR10 (R)](../pressure.md), [PR10 T-B (3)](../pressure.md) gives real $f$ and finite $K$ with $|\Lambda_n - n f| \le K/n$, i.e., $|e_n - n(-f)| \le K/n$, hence $|\Phi_n(h) - n f_0| \le K/n$ with $f_0 := -f - \lambda_{\min}(h)$. Because $\Phi_n(h) \ge 0$, dividing by $n$ gives $f_0 \ge 0$. If $f_0 = 0$, then $n\Phi_n(h) \le K$ for all large $n$, contradicting (1b). Hence $f_0 > 0$.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩5 prove all four assertions of Theorem 1. $\blacksquare$

---

### 2.2 Theorem 2: Quantitative Finite-Density Necessity (Sublinear-Mark / Single-Head LSM Obstruction) (*proposed pending independent review*)

Any clock with a conserved head or sublinearly many mobile markers—such as the single-head sweeps of [L10](../../mobile-selector.md), [L14](../../mobile-sweep.md), [L91](../../occupied-selector.md), [L92](../../occupied-programs.md)—necessarily fails the $1/n$ scaled unit gap of PR1 Test 1.

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category, $Y \supset 1$ a generating site, $k \ge 2$ fixed, $h \in \operatorname{End}(Y^{\otimes k})$ nonzero Hermitian, and $m \in \operatorname{End}(Y)$ a single-site orthogonal projection ($m = m^* = m^2$) locally conserved by $h$:
$$
\left[h,\ \sum_{a=0}^{k-1} m_a\right] = 0 \qquad \text{in } \operatorname{End}(Y^{\otimes k}),
$$
where $m_a = 1_{Y^{\otimes a}} \otimes m \otimes 1_{Y^{\otimes(k-1-a)}}$. On a ring of size $n \ge 2k$, put $M := \sum_{j=0}^{n-1} m_j$ on $K_{1,n}$, and suppose $S_{1,n}$ has a simple unit ground $\Omega_n$ with scaled unit gap $g > 0$: $D_{1,n} = n(S_{1,n} - e_n 1) \ge g(1 - |\Omega_n\rangle\langle\Omega_n|)$.

**Output (Theorem 2).** $\Omega_n$ is an eigenvector of $M$ with integer eigenvalue $M_0(n) \in \{0, 1, \dots, n\}$, and either $M_0(n) \in \{0, n\}$ or
$$
\frac{2g}{\pi^2 k^3(k-1)^2 \|h\|} \le \frac{M_0(n)}{n} \le 1 - \frac{2g}{\pi^2 k^3(k-1)^2 \|h\|}. \tag{2.1}
$$
In particular, if $1 \le M_0(n) = o(n)$ (including a single head $M_0(n) = 1$), the scaled unit gap vanishes at rate $g_n \le \frac{\pi^2}{2} k^3(k-1)^2 \|h\| \frac{M_0(n)}{n} \to 0$ (microscopic gap $O(M_0(n)/n^2)$).

**Proof (Lamport notation).**

**⟨1⟩1.** $[S_{1,n}, M] = 0$, so $M\Omega_n = M_0(n)\Omega_n$ for a unique $M_0(n) \in \{0, 1, \dots, n\}$.

**Proof.** For each $0 \le \ell < n$, the support $I_\ell = \{\ell, \dots, \ell+k-1\} \pmod n$ consists of $k$ distinct sites since $n \ge 2k$. By [A2 item 1](../../annulus-lattice.md), $h_\ell$ commutes with $m_r$ for all $r \notin I_\ell$, and by local conservation $h_\ell$ commutes with $\sum_{r \in I_\ell} m_r$. Hence $[h_\ell, M] = 0$ for all $\ell$, so $[S_{1,n}, M] = 0$. Since $\Omega_n$ is a simple eigenvector of $S_{1,n}$ and $m_0, \dots, m_{n-1}$ are commuting projections, $M\Omega_n = M_0(n)\Omega_n$ with $M_0(n) \in \{0, \dots, n\}$.

**⟨1⟩2.** Put $\theta := 2\pi/n$ and $U_n := \exp\!\left(i\theta \sum_{j=0}^{n-1} j m_j\right) \in \operatorname{End}(Y^{\otimes n})$. Whenever $1 \le M_0(n) \le n - 1$, both unit vectors $U_n\Omega_n$ and $U_n^*\Omega_n$ are orthogonal to $\Omega_n$.

**Proof.** Let $T = L_Y$ be the left shift on $K_{1,n}$ ([A1](../../annulus-lattice.md)), so $T m_j T^* = m_{j-1}$ for $1 \le j < n$ and $T m_0 T^* = m_{n-1}$. Because the $m_j$ commute and $e^{-2\pi i m_{n-1}} = 1$ (as $m_{n-1}$ is a projection),
$$
T\left(\sum_{j=0}^{n-1} j m_j\right)T^* = \sum_{r=0}^{n-2}(r+1)m_r = \sum_{r=0}^{n-1} r m_r + M - n m_{n-1} \implies T U_n T^* = e^{i\theta M} U_n.
$$
By [A2 item 2](../../annulus-lattice.md) and simplicity of $\Omega_n$, $T\Omega_n = \lambda_0 \Omega_n$ for some $|\lambda_0| = 1$. Since $[U_n, M] = 0$, $T(U_n\Omega_n) = \lambda_0 e^{i\theta M_0(n)}(U_n\Omega_n)$ and $T(U_n^*\Omega_n) = \lambda_0 e^{-i\theta M_0(n)}(U_n^*\Omega_n)$. When $1 \le M_0(n) \le n - 1$, $e^{\pm 2\pi i M_0(n)/n} \ne 1$, so both vectors lie in $T$-eigenspaces orthogonal to $\Omega_n$.

**⟨1⟩3.** Assume $1 \le M_0(n) \le n-1$. For each $0 \le \ell < n$, write $r_a = (\ell + a) \bmod n$ ($0 \le a < k$), $A_\ell := \sum_{a=0}^{k-1} a\, m_{r_a}$, and $Q_\ell := 1 - \prod_{a=0}^{k-1}(1 - m_{r_a})$. Then $F_\ell(\theta) := U_n^* h_\ell U_n + U_n h_\ell U_n^* - 2 h_\ell$ satisfies
$$
F_\ell(\theta) = Q_\ell F_\ell(\theta) Q_\ell, \qquad \|F_\ell(\theta)\| \le \frac{\theta^2 k^2(k-1)^2}{4}\|h\|. \tag{2.2}
$$

**Proof.** In $U_n = \prod_{r=0}^{n-1} e^{i\theta r m_r}$, all factors with $r \notin \{r_0, \dots, r_{k-1}\}$ commute with $h_\ell$. For $0 \le a < k$, since $r_a \equiv \ell + a \pmod n$ and $e^{\pm 2\pi i m_{r_a}} = 1$, we have $e^{i\theta r_a m_{r_a}} = e^{i\theta(\ell + a)m_{r_a}}$. Factoring out $e^{i\theta\ell \sum_{a=0}^{k-1} m_{r_a}}$, which commutes with $h_\ell$ by local conservation, gives
$$
U_n^* h_\ell U_n = e^{-i\theta A_\ell} h_\ell e^{i\theta A_\ell}, \qquad U_n h_\ell U_n^* = e^{i\theta A_\ell} h_\ell e^{-i\theta A_\ell},
$$
uniformly for all $0 \le \ell < n$ including the seam. Note $Q_\ell$ is a spectral projection of $\sum_{a=0}^{k-1} m_{r_a}$, so $[Q_\ell, h_\ell] = [Q_\ell, A_\ell] = 0$. On $1 - Q_\ell = \prod_{a=0}^{k-1}(1 - m_{r_a})$, every $m_{r_a}$ vanishes, so $A_\ell(1 - Q_\ell) = 0$ and hence $F_\ell(\theta)(1 - Q_\ell) = 0$; this gives $F_\ell(\theta) = Q_\ell F_\ell(\theta) Q_\ell$.

Now set $\tilde A_\ell := A_\ell - \frac{k(k-1)}{4} 1$. Because $0 \le A_\ell \le \sum_{a=0}^{k-1} a = \frac{k(k-1)}{2}$, we have $\|\tilde A_\ell\| \le \frac{k(k-1)}{4}$. Defining $f(s) := e^{-is\tilde A_\ell} h_\ell e^{is\tilde A_\ell} + e^{is\tilde A_\ell} h_\ell e^{-is\tilde A_\ell}$, we have $f(0) = 2 h_\ell$, $f'(0) = 0$, and $f''(s) = -e^{-is\tilde A_\ell}[\tilde A_\ell, [\tilde A_\ell, h_\ell]]e^{is\tilde A_\ell} - e^{is\tilde A_\ell}[\tilde A_\ell, [\tilde A_\ell, h_\ell]]e^{-is\tilde A_\ell}$. Thus
$$
\|f''(s)\| \le 2\cdot 4\|\tilde A_\ell\|^2 \|h\| \le \frac{k^2(k-1)^2}{2}\|h\|.
$$
By Taylor's formula $F_\ell(\theta) = f(\theta) - f(0) = \int_0^\theta (\theta - s) f''(s)\,ds$, we obtain $\|F_\ell(\theta)\| \le \frac{\theta^2}{2}\frac{k^2(k-1)^2}{2}\|h\| = \frac{\theta^2 k^2(k-1)^2}{4}\|h\|$.

**⟨1⟩QED.** Assume $1 \le M_0(n) \le n-1$. By ⟨1⟩2 and the gap hypothesis $S_{1,n} - e_n 1 \ge \frac{g}{n}(1 - |\Omega_n\rangle\langle\Omega_n|)$,
$$
\frac{g}{n} \le \frac{1}{2}\langle U_n\Omega_n, (S_{1,n} - e_n 1)U_n\Omega_n\rangle + \frac{1}{2}\langle U_n^*\Omega_n, (S_{1,n} - e_n 1)U_n^*\Omega_n\rangle = \frac{1}{2}\sum_{\ell=0}^{n-1}\langle \Omega_n, F_\ell(\theta)\Omega_n\rangle.
$$
Because $Q_\ell \le \sum_{a=0}^{k-1} m_{r_a}$ (as $1 - \prod_{a=0}^{k-1}(1 - x_a) \le \sum_{a=0}^{k-1} x_a$ for $x_a \in \{0, 1\}$), we have $\sum_{\ell=0}^{n-1} Q_\ell \le k M$. Using (2.2) and $\theta = 2\pi/n$,
$$
\frac{g}{n} \le \frac{1}{2} \cdot \frac{(2\pi/n)^2 k^2(k-1)^2}{4}\|h\| \cdot k M_0(n) = \frac{\pi^2 k^3(k-1)^2\|h\|}{2 n^2} M_0(n),
$$
giving the left inequality of (2.1). Applying the identical proof to the complementary locally conserved single-site projection $1_Y - m$ (which has eigenvalue $n - M_0(n)$ on $\Omega_n$) yields the right inequality of (2.1). $\blacksquare$

---

### 2.3 Theorem 3: Transparent Transport, Inert Hopping Explosion, and Universal Q-System Confinement (*proposed pending independent review*)

Even at finite density, mobility without genuinely frustrated categorical branching fails PR0 for three distinct structural mechanisms.

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category ($\mathcal D > 1$) in [A1–A2](../../annulus-lattice.md) conventions.
- In **(3b)**, let $B \in \mathcal C$ be any self-dual object with $d_B > 1$, $Y = 1 \oplus B$, and $H_n(\mu) := \sum_{j=0}^{n-1} b_j(-1) - \mu\sum_{j=0}^{n-1} \nu_j$ the nearest-neighbour hopping Hamiltonian of [W11 item 3](../../hopping.md) with chemical potential $\mu \in (-2, 2)$, unit minimum $e_n(\mu) := \min\operatorname{spec} H_{1,n}(\mu)$, and $D_{1,n}(\mu) := n(H_{1,n}(\mu) - e_n(\mu) 1)$.
- In **(3c)**, let $(Q, m, \iota)$ be any standard (symmetric special) unitary Q-system in $\mathcal C$ with $d_Q > 1$, meaning $m : Q \otimes Q \to Q$ and $\iota : 1 \to Q$ satisfy:
  $$
  m(m \otimes 1_Q) = m(1_Q \otimes m), \qquad m(\iota \otimes 1_Q) = 1_Q = m(1_Q \otimes \iota),
  $$
  $$
  (m \otimes 1_Q)(1_Q \otimes m^*) = m^* m = (1_Q \otimes m)(m^* \otimes 1_Q), \qquad m m^* = d_Q 1_Q, \qquad \iota^* \iota = 1_1,
  $$
  with standard symmetric cup $R_Q := m^* \iota : 1 \to Q \otimes Q$ ($R_Q^*(f \otimes 1_Q) R_Q = R_Q^*(1_Q \otimes f) R_Q = \operatorname{Tr}_Q(f)$ for all $f \in \operatorname{End}(Q)$). Put $P := d_Q^{-1} m^* m \in \operatorname{End}(Q^{\otimes 2})$, $q := 1_{Q^{\otimes 2}} - P$, and on $Y = 1 \oplus Q$ with $\mu > 0$ define
  $$
  H_{z,n}^{\mathrm{Q}} := \sum_{j=0}^{n-1} b_j(-1) + \mu \sum_{j=0}^{n-1} U^j\big((i_Q^{\otimes 2}\, q\, (i_Q^*)^{\otimes 2}) \otimes 1_{Y^{\otimes(n-2)}}\big) U^{-j} \qquad \text{on } K_{z,n}.
  $$
  Use [W11](../../hopping.md), [W30](../../hopping-gap.md), [L5 §3 Step 5](../../cluster-punctures.md), [L90.1](../../coherent-loops.md), [L92.1](../../occupied-programs.md), and [W74.3 ⟨1⟩1](../../cluster-input.md).

**Output (Theorem 3).**
- **(3a) Transparent transport and scalar loop return (registered context).** By [L92.1](../../occupied-programs.md), transparent central transport along an open segment is unitarily equivalent to an inert adjacent swap (gauged away on any open interval), and by [L90.1](../../coherent-loops.md), a single closed-loop traversal of a central probe $p$ around a puncture $z$ acts as the scalar $(\chi_z(p)/d_p) 1_{K_z(X)}$, leaving internal fusion words untouched.
- **(3b) Exponential thermal explosion of inert finite-density hopping.** For every $\mu \in (-2, 2)$ with $k_F := \arccos(-\mu/2) \in (0, \pi)$, every $s > 0$, and every even $n \ge 4$,
  $$
  \operatorname{Tr}_{K_{1,n}} e^{-s D_{1,n}(\mu)} \ge \mathcal D^{-1} e^{-81 s} d_B^{\frac{k_F}{\pi} n - 2} \xrightarrow[n\to\infty]{} +\infty, \tag{3.1}
  $$
  and at $\mu = 0$ on $n \in 4\mathbb N$, $\operatorname{Tr}_{K_{1,n}} e^{-s D_{1,n}(0)} \ge \mathcal D^{-1} e^{-s\pi^2/2} d_B^{n/2}$. Hence $H_n(\mu)$ violates PR1 Test 1 exponentially fast for every $|\mu| < 2$.
- **(3c) Universal Q-system confinement.** Every nontrivial unitary fusion category $\mathcal C$ possesses at least one simple $z \in \operatorname{Irr}(Z(\mathcal C))$ with nontrivial topological spin $\theta_z \ne 1$. For **every** standard unitary Q-system $(Q, m, \iota)$ with $d_Q > 1$ and every $\mu > 0$, there exist constants $c > 0$ and $n_0 \in 4\mathbb N$ (independent of $Q, \mathcal C, n, z$) such that for all $n \in 4\mathbb N$ with $n \ge n_0$:
  1. $e_n^{\mathrm{Q}} := \min\operatorname{spec} H_{1,n}^{\mathrm{Q}} = -2\csc(\pi/n)$, and
  2. for every simple $z \in \operatorname{Irr}(Z(\mathcal C))$ with $\theta_z \ne 1$,
     $$
     D_{z,n}^{\mathrm{Q}} := n\big(H_{z,n}^{\mathrm{Q}} - e_n^{\mathrm{Q}} 1\big) \ge c\min(1, \mu)\, n \xrightarrow[n\to\infty]{} +\infty. \tag{3.2}
     $$
  Hence every commuting Q-system hopping model fails PR1 Test 1 (sector survival) for every nontrivial $\mathcal C$.

**Proof (Lamport notation).**

**⟨1⟩1.** For any self-dual $B \in \mathcal C$ and any integer $m \ge 0$, $\dim\operatorname{Hom}(1, B^{\otimes 2m}) \ge \mathcal D^{-1} d_B^{2m}$.

**Proof.** For $m = 0$, $\dim\operatorname{Hom}(1, 1) = 1 > \mathcal D^{-1}$. For $m \ge 1$, write $B^{\otimes m} \cong \bigoplus_{a \in \operatorname{Irr}(\mathcal C)} a^{\oplus N_a}$ with $N_a = \dim\operatorname{Hom}(a, B^{\otimes m})$. Because $B$ is self-dual, $N_{\bar a} = N_a$, so $\dim\operatorname{Hom}(1, B^{\otimes 2m}) = \sum_a N_a N_{\bar a} = \sum_a N_a^2$. By Cauchy–Schwarz,
$$
d_B^{2m} = \left(\sum_{a \in \operatorname{Irr}(\mathcal C)} d_a N_a\right)^2 \le \left(\sum_{a} d_a^2\right)\left(\sum_a N_a^2\right) = \mathcal D\dim\operatorname{Hom}(1, B^{\otimes 2m}).
$$

**⟨1⟩2.** Assertion (3b) holds.

> **⟨2⟩1.** For $\mu = 0$ and $n \in 4\mathbb N$, on every block $(n/2, \lambda)$ of [W11 item 2](../../hopping.md) ($\gamma = (-1)^{n/2 - 1}\lambda = -e^{i\delta}$, $\delta \in (-\pi, \pi]$), the $n/2$ modes $k_j = \frac{2\pi(j + 1/2) + \delta}{n}$ ($-n/4 \le j \le n/4 - 1$) satisfy $e^{i n k_j} = \gamma$ and have orbital sum
> $$
> E_{\mathrm{orb}}(\gamma) := -2\sum_{j=-n/4}^{n/4 - 1} \cos k_j = -\frac{2\cos(\delta/n)}{\sin(\pi/n)} \le -2\csc(\pi/n) + \frac{\pi^2}{2n}.
> $$
>
> **Proof.** The exact Dirichlet cosine sum gives $\sum_{j=-n/4}^{n/4 - 1}\cos k_j = \frac{\sin(\pi/2)}{\sin(\pi/n)}\cos(\delta/n) = \frac{\cos(\delta/n)}{\sin(\pi/n)}$. Using $1 - \cos(\delta/n) = 2\sin^2(\delta/(2n)) \le \delta^2/(2n^2) \le \pi^2/(2n^2)$ and $\sin(\pi/n) \ge \frac{2}{\pi}\cdot\frac{\pi}{n} = \frac{2}{n}$ (since $n \ge 4 \implies \pi/n \le \pi/4 < \pi/2$), we get $E_{\mathrm{orb}}(\gamma) + 2\csc(\pi/n) = \frac{2(1 - \cos(\delta/n))}{\sin(\pi/n)} \le \frac{\pi^2}{2n}$. By [W30 Lemma 1](../../hopping-gap.md), $e_n(0) \ge -2\csc(\pi/n)$, so the filled wedge $\psi_\gamma \in \Lambda^{n/2}\mathbb C^n$ tensored with any $v \in M_{n/2,\lambda}$ has $D_{1,n}(0) \le \pi^2/2$. Summing over an ONB of $M_{n/2} = \bigoplus_\lambda M_{n/2,\lambda}$ and applying ⟨1⟩1 with $2m = n/2$ yields $\operatorname{Tr}_{K_{1,n}} e^{-s D_{1,n}(0)} \ge \mathcal D^{-1} e^{-s\pi^2/2} d_B^{n/2}$.
>
> **⟨2⟩2.** For any $\mu \in (-2, 2)$ with $k_F = \arccos(-\mu/2) \in (0, \pi)$ and any even $n \ge 4$, put $L_n := 2\lfloor \frac{k_F n}{2\pi}\rfloor \in \{0, 2, \dots, n-2\}$. On every block $(L_n, \lambda)$ ($\gamma = -e^{i\delta}$, $\delta \in (-\pi, \pi]$), the $L_n$ modes $k_j = \frac{2\pi(j+1/2)+\delta}{n}$ ($-L_n/2 \le j \le L_n/2 - 1$) satisfy $E_{L_n}(\gamma, \mu) - e_n(\mu) \le 81/n$.
>
> **Proof.** By the Dirichlet sum, $E_{L_n}(\gamma, \mu) = -2\frac{\sin(\pi L_n/n)}{\sin(\pi/n)}\cos(\delta/n) - \mu L_n \le f(L_n) + \frac{\pi^2}{2n}$, where $f(x) := -2\frac{\sin(\pi x/n)}{\sin(\pi/n)} - \mu x$. For any twist $\gamma'$ and any occupation $p$, the minimum sum of $-2\cos k - \mu$ over $p$ distinct $\gamma'$-modes is bounded below by summing over the $m = m(\gamma')$ modes of $\gamma'$ in $(-k_F, k_F)$, which form a consecutive run of $m$ points of spacing $2\pi/n$; hence $e_n(\mu) \ge \min_{m} f(m)$ where $|m - k_F n/\pi| \le 1$. Since $k_F n/\pi - 2 < L_n \le k_F n/\pi$, every such $m$ satisfies $|m - L_n| \le 3$ and every $x$ between $L_n$ and $m$ satisfies $|x - k_F n/\pi| \le 2$. On that interval, using $0 \le \frac{\pi/n}{\sin(\pi/n)} - 1 \le \frac{\pi^2}{3n^2}$ ($n \ge 4$) and $-2\cos k_F - \mu = 0$,
> $$
> |f'(x)| = \left|-\frac{2\pi/n}{\sin(\pi/n)}\cos\left(\frac{\pi x}{n}\right) - \mu\right| \le 2\left|\cos\left(\frac{\pi x}{n}\right) - \cos k_F\right| + \frac{2\pi^2}{3n^2} \le \frac{4\pi}{n} + \frac{2\pi^2}{3n^2} \le \frac{6\pi}{n}.
> $$
> Integrating over $|m - L_n| \le 3$ gives $|f(L_n) - f(m)| \le 18\pi/n$, so $E_{L_n}(\gamma, \mu) - e_n(\mu) \le \frac{\pi^2/2 + 18\pi}{n} < \frac{81}{n}$.
>
> **⟨2⟩QED.** Summing over an ONB of $M_{L_n}$ (with $L_n$ even, $L_n \ge \frac{k_F n}{\pi} - 2$) and applying ⟨1⟩1 gives (3.1).

**⟨1⟩3.** For the Q-system $(Q, m, \iota)$ and any simple $z \in \operatorname{Irr}(Z(\mathcal C))$, on $M_{p,z} = \operatorname{Hom}(Fz, Q^{\otimes p})$ with $p \ge 3$, the cyclic translates $P_r := C_{z,p}^{r-1}(P \otimes 1_{Q^{\otimes(p-2)}}) C_{z,p}^{1-r}$ ($1 \le r \le p$) are pairwise commuting orthogonal projections. Writing $m^{(p)} : Q^{\otimes p} \to Q$ for the iterated multiplication and $\Delta^{(p)} := d_Q^{-(p-1)/2}(m^{(p)})^* : Q \to Q^{\otimes p}$, we have $(\Delta^{(p)})^* \Delta^{(p)} = 1_Q$ and $P_1 P_2 \cdots P_{p-1} = \Delta^{(p)}(\Delta^{(p)})^*$.

**Proof.** $P^* = P$ and $P^2 = d_Q^{-2} m^*(m m^*) m = d_Q^{-1} m^* m = P$. On $Q^{\otimes 3}$, Frobenius and associativity give
$$
(m^* m \otimes 1_Q)(1_Q \otimes m^* m) = (m^* \otimes 1_Q) m^* m (1_Q \otimes m) = \big(m(m \otimes 1_Q)\big)^* \big(m(1_Q \otimes m)\big) = (m^{(3)})^* m^{(3)},
$$
which is Hermitian, so $P_1 = P \otimes 1_Q$ and $P_2 = 1_Q \otimes P$ commute. Since $p \ge 3$, every pair $(P_r, P_{r'})$ is either disjoint (commuting by [A2 item 1](../../annulus-lattice.md)) or adjacent on three distinct strands (conjugate by $C_{z,p}$ to $P_1, P_2$), so $P_1, \dots, P_p$ pairwise commute. By induction on $p \ge 2$, $m^{(p)}(m^{(p)})^* = d_Q^{p-1} 1_Q$, so $\Delta^{(p)}$ is isometric, and
$$
(P_1 \cdots P_{p-2}) P_{p-1} = d_Q^{-(p-1)}\big((m^{(p-1)})^* \otimes 1_Q\big)\big(m^{(p-1)} \otimes 1_Q\big)\big(1_{Q^{\otimes(p-2)}} \otimes m^* m\big) = d_Q^{-(p-1)} (m^{(p)})^* m^{(p)}
$$
using $(m^{(p-1)} \otimes 1_Q)(1_{Q^{\otimes(p-2)}} \otimes m^*) = (m \otimes 1_Q)(1_Q \otimes m^*)(m^{(p-2)} \otimes 1_Q) = m^* m^{(p-1)}$.

**⟨1⟩4.** Define the contraction $T_z : \operatorname{Hom}(Fz, Q) \to \operatorname{Hom}(Fz, Q)$ by $T_z(g) := d_Q^{-1} m\, L_Q(m^* g)$, independent of $p$. For every $p \ge 3$ and every $g \in \operatorname{Hom}(Fz, Q)$:
1. $(\Delta^{(p)})^* L_Q(\Delta^{(p)} g) = T_z(g)$,
2. $\Delta^{(p)} g \in \ker T_{z,p}$ (where $T_{z,p} := \sum_{r=1}^p (1 - P_r)$) if and only if $\|T_z(g)\| = \|g\|$, in which case $L_Q(\Delta^{(p)} g) = \Delta^{(p)} T_z(g)$.

Consequently, if $\theta_z \ne 1$, then $\ker T_{z,p} = 0$ and $T_{z,p} \ge 1$ on $M_{p,z}$ for every $p \ge 3$.

**Proof.** By coassociativity, $\Delta^{(p)} = d_Q^{-(p-1)/2}(1_Q \otimes (m^{(p-1)})^*) m^*$. Applying [W11 §3 Step 1](../../hopping.md) (naturality of $L_Q$ with $S = 1_Q$, $T = (m^{(p-1)})^*$, $f = m^* g$) gives
$$
L_Q(\Delta^{(p)} g) = d_Q^{-(p-1)/2}\big((m^{(p-1)})^* \otimes 1_Q\big) L_Q(m^* g).
$$
Left-multiplying by $(\Delta^{(p)})^* = d_Q^{-(p-1)/2} m (m^{(p-1)} \otimes 1_Q)$ and using $m^{(p-1)}(m^{(p-1)})^* = d_Q^{p-2} 1_Q$ yields $(\Delta^{(p)})^* L_Q(\Delta^{(p)} g) = d_Q^{-1} m L_Q(m^* g) = T_z(g)$, proving (1).

For (2), $f := \Delta^{(p)} g \in \operatorname{ran}(P_1 \cdots P_{p-1})$ already satisfies $P_1 f = \cdots = P_{p-1} f = f$, so $f \in \ker T_{z,p} \iff P_p f = f$. Because $L_Q P_r L_Q^{-1} = P_{r-1}$ for $2 \le r \le p$ (from $P_r = L_Q^{1-r} P_1 L_Q^{r-1}$), we have $P_r(L_Q f) = L_Q P_{r+1} f = L_Q f$ for $1 \le r \le p-2$ automatically, while $P_{p-1}(L_Q f) = L_Q P_p f$. Thus
$$
P_p f = f \iff (P_1 \cdots P_{p-1})(L_Q f) = L_Q f \iff \|\Delta^{(p)}(\Delta^{(p)})^* L_Q f\| = \|L_Q f\| \iff \|T_z(g)\| = \|g\|,
$$
using unitarity of $L_Q$ and isometry of $\Delta^{(p)}$. When equality holds, $L_Q f = \Delta^{(p)}(\Delta^{(p)})^* L_Q f = \Delta^{(p)} T_z(g)$.

Now suppose $\ker T_{z,p} \ne 0$ for some $p \ge 3$. Since $\ker T_{z,p} \subset \operatorname{ran}(P_1 \cdots P_{p-1}) = \Delta^{(p)}\operatorname{Hom}(Fz, Q)$, there is a nonzero $g \in \operatorname{Hom}(Fz, Q)$ with $\|T_z(g)\| = \|g\|$. Since this condition is independent of $p$, both $\Delta^{(3)} g \in \ker T_{z,3}$ and $\Delta^{(4)} g \in \ker T_{z,4}$. Iterating $L_Q(\Delta^{(r)} g) = \Delta^{(r)} T_z(g)$ $r$ times and applying [A1 item 4](../../annulus-lattice.md) ($L_Q^r = \omega_z^{-1} 1$ on $M_{r,z}$) gives $T_z^3(g) = \omega_z^{-1} g$ and $T_z^4(g) = \omega_z^{-1} g$. Hence $T_z(\omega_z^{-1} g) = T_z^4(g) = \omega_z^{-1} g \implies T_z(g) = g \implies \omega_z^{-1} g = T_z^3(g) = g \implies \omega_z = 1$. Contrapositively, $\theta_z \ne 1 \implies \ker T_{z,p} = 0$ for all $p \ge 3$. Because $P_1, \dots, P_p$ are commuting projections, $\operatorname{spec}(T_{z,p}) \subset \{0, 1, \dots, p\}$, so $\ker T_{z,p} = 0$ implies $T_{z,p} \ge 1$ on $M_{p,z}$ for all $p \ge 3$.

**⟨1⟩5.** Every nontrivial unitary fusion category $\mathcal C$ has a simple $z \in \operatorname{Irr}(Z(\mathcal C))$ with $\theta_z \ne 1$.

**Proof.** For any two simples $p, z \in \operatorname{Irr}(Z(\mathcal C))$, compute $L_{pz}^{pz}(1_{pz}) = \theta_{pz}^{-1}$ ([A1 item 4](../../annulus-lattice.md)) via $L_{pz}^{pz} = L_z^{pz} L_p^{pz}$ ([A1 item 3](../../annulus-lattice.md)). Directly from the definition of $L_p$ in [A1 §1](../../annulus-lattice.md), $e^{pz}_{\bar p} = (e^p_{\bar p} \otimes 1_z)(1_p \otimes e^z_{\bar p})$, and naturality of $e^z$ on $R_p : 1 \to \bar p p$ giving $(e^z_{\bar p} \otimes 1_p)(1_z \otimes R_p) = (1_{\bar p} \otimes (e^z_p)^{-1})(R_p \otimes 1_z)$ (as in [A1 §3 Step 4](../../annulus-lattice.md)), we obtain
$$
L_p^{pz}(1_{pz}) = (e^z_p)^{-1}\big((\mathrm{ev}_p e^p_{\bar p} \otimes 1_p)(1_p \otimes R_p) \otimes 1_z\big) = c_{z,p}^{-1}(\theta_p^{-1} \otimes 1_z) = \omega_p^{-1} c_{z,p}^{-1}.
$$
Since $c_{z,p}^{-1} : pz \to zp$ is a morphism in $Z(\mathcal C)$, naturality of $L_z$ on central morphisms ([A1 §3 Step 2](../../annulus-lattice.md)) gives $L_z^{pz}(c_{z,p}^{-1}) = L_z^{zp}(1_{zp}) c_{z,p}^{-1} = \omega_z^{-1} c_{p,z}^{-1} c_{z,p}^{-1}$. Thus $\theta_{pz}^{-1} = \omega_p^{-1}\omega_z^{-1} c_{p,z}^{-1} c_{z,p}^{-1}$, i.e., $c_{p,z}^* c_{z,p}^* = \omega_p \omega_z \theta_{pz}^{-1}$.

If $\theta_w = 1$ for every simple $w \in \operatorname{Irr}(Z(\mathcal C))$, then $\omega_p = \omega_z = 1$ and $\theta_{pz} = 1$, forcing $c_{p,z}^* c_{z,p}^* = 1_{pz}$ for all $p, z \in \operatorname{Irr}(Z(\mathcal C))$. Taking $\operatorname{ptr}^L_p$ in [L90.1](../../coherent-loops.md) gives $\chi_z(p) = d_p$ and $C_{zp} = d_z d_p / \mathcal D$, a rank-$1$ matrix. This contradicts unitarity of the $|\operatorname{Irr}(Z(\mathcal C))| \times |\operatorname{Irr}(Z(\mathcal C))|$ matrix $C$ ([L90.1](../../coherent-loops.md)), since $\sum_w d_w^2 = \mathcal D^2 > 1$ implies $|\operatorname{Irr}(Z(\mathcal C))| \ge 2$.

**⟨1⟩QED.** On the unit puncture $z = 1$, $L_Q(m^* \iota) = L_Q(R_Q) = R_Q = m^* \iota$ by the symmetric zigzag of $R_Q$, so $T_1(\iota) = d_Q^{-1} m m^* \iota = \iota$. Hence for every $n \in 4\mathbb N$ ($n \ge 8$), $f := \Delta^{(n/2)}\iota \in \ker T_{1, n/2}$ satisfies $C_{1, n/2} f = f$ ($\lambda = +1$, so $\gamma = (-1)^{n/2 - 1}(+1) = -1$). Tensoring $f$ with the antiperiodic filled Fermi sea achieves exact energy $-2\csc(\pi/n)$, matching the lower bound of [W30 Lemma 1](../../hopping-gap.md); thus $e_n^{\mathrm{Q}} = -2\csc(\pi/n)$.

For any simple $z$ with $\theta_z \ne 1$, ⟨1⟩4 supplies hypothesis (G) of [W30](../../hopping-gap.md) with $p_0 = 3$, $\ell = 2$, $a = 1$, and $P_{z,p} = 0$ for all $p \ge 3$. By [W30 items 1–3](../../hopping-gap.md) extended to arbitrary simple punctures $z$ and arbitrary nonzero occupied objects $Q$ by [L5 §3 Step 5](../../cluster-punctures.md) and [W74.3 ⟨1⟩1](../../cluster-input.md), there exist universal constants $c > 0$ and $n_0 \in 4\mathbb N$ such that $H_{z,n}^{\mathrm{hop}} + F_{z,n} - e_n^{\mathrm{Q}} 1 \ge c 1_{K_{z,n}}$ for all $n \in 4\mathbb N$ with $n \ge n_0$. Since $H_{z,n}^{\mathrm{hop}} - e_n^{\mathrm{Q}} 1 \ge 0$ and $F_{z,n} \ge 0$, splitting $\mu \ge 1$ vs $0 < \mu < 1$ yields $H_{z,n}^{\mathrm{Q}} - e_n^{\mathrm{Q}} 1 \ge c\min(1, \mu) 1_{K_{z,n}}$, proving (3.2). Together with ⟨1⟩5 and ⟨1⟩2, this proves Theorem 3. $\blacksquare$

---

## 3. Explicit Canonical Turned Branching-Clock Construction for Every Nontrivial UFC

Theorems 1–3 prove that turning the clock mechanism into intrinsic conformal dynamics **must** abandon exact frustration-freeness ($\Phi_n = 0$), single/sublinear conserved heads, pure hopping, and commuting Q-system penalties. Instead, following the positive-turn mechanism of [A24](../../turned-strip.md), [PR10](../pressure.md), [PR87](../vacancy-chain.md), and [PR103](../branching-turn.md), we build a **canonical frustrated range-2 turned branching-clock family** $(Y_{\mathcal C}, T_{\mathcal C}(t; \varepsilon_2, \eta))$ valid for **every** nontrivial unitary fusion category $\mathcal C$ with **explicit universal constants** and no existential tuning.

### 3.1 Canonical Symmetrically Self-Dual Generating Site $Y_{\mathcal C}$

Partition $\operatorname{Irr}(\mathcal C) \setminus \{1\}$ into three disjoint finite sets:
- $\mathcal S_{\mathrm{pair}}$: non-self-dual simples ($a \not\cong \bar a$), paired into $\{a, \bar a\}$;
- $\mathcal S_{\mathrm{real}}$: self-dual simples ($a \cong \bar a$) with Frobenius–Schur indicator $\nu_a = +1$;
- $\mathcal S_{\mathrm{pseudo}}$: self-dual simples ($a \cong \bar a$) with Frobenius–Schur indicator $\nu_a = -1$.

Explicitly, for any self-dual simple $a \cong \bar a$ and any chosen unitary $\phi_a : \bar a \to a$, the cup $r_a := (\phi_a \otimes 1_a) R_a : 1 \to a \otimes a$ satisfies $r_a = \lambda_a (1_a \otimes \phi_a) \bar R_a$ for a unique scalar $\lambda_a \in U(1)$ independent of the phase of $\phi_a$; direct zigzag evaluation gives $(r_a^* \otimes 1_a)(1_a \otimes r_a) = \lambda_a 1_a$ and $(1_a \otimes r_a^*)(r_a \otimes 1_a) = \lambda_a 1_a$, while taking the adjoint of the first gives $\bar\lambda_a 1_a$, so $\nu_a := \lambda_a \in \{+1, -1\}$.

Define the finite occupied index set
$$
\mathcal I := \mathcal S_{\mathrm{pair}} \sqcup \mathcal S_{\mathrm{real}} \sqcup \{a_+, a_- : a \in \mathcal S_{\mathrm{pseudo}}\},
$$
with summands $b_\sigma := a$ for $\sigma = a \in \mathcal S_{\mathrm{pair}} \cup \mathcal S_{\mathrm{real}}$ and $b_{a_+} = b_{a_-} := a$ for $a \in \mathcal S_{\mathrm{pseudo}}$, and involution $\sigma \mapsto \bar\sigma$ on $\mathcal I$ given by $\bar a$ on $\mathcal S_{\mathrm{pair}}$, $\bar a = a$ on $\mathcal S_{\mathrm{real}}$, and $\overline{a_+} = a_-$, $\overline{a_-} = a_+$ on $\mathcal S_{\mathrm{pseudo}}$. Set
$$
B_{\mathcal C} := \bigoplus_{\sigma \in \mathcal I} b_\sigma, \qquad Y_{\mathcal C} := 1 \oplus B_{\mathcal C}, \qquad D := d_{Y_{\mathcal C}} = 1 + \sum_{\sigma \in \mathcal I} d_\sigma \ge 2.
$$
Note that $Y_{\mathcal C}$ contains $1$ with multiplicity $1$ and every simple of $\mathcal C$ in **one cell** ($b = 1$), is **multiplicity-free** whenever $\mathcal S_{\mathrm{pseudo}} = \emptyset$ (including Fibonacci, Ising, Haagerup $\mathcal H_3$, half-$E_8$, and all untwisted $\mathrm{Vec}_G$), and uses the minimal provably necessary multiplicity $2$ on pseudoreal simples $\nu_a = -1$ (such as semion $\mathrm{Vec}_{\mathbb Z_2}^\omega$).

Equip $Y_{\mathcal C}$ with the canonical standard cup $r := i + \sum_{\sigma \in \mathcal I} r_\sigma : 1 \to Y_{\mathcal C}^2$, where $i : 1 \to 1 \otimes 1$ is the unit inclusion and $r_\sigma : 1 \to b_\sigma \otimes b_{\bar\sigma} \subset Y_{\mathcal C}^2$ is defined by:
- $r_a = \bar R_a : 1 \to a \otimes \bar a$ and $r_{\bar a} = R_a : 1 \to \bar a \otimes a$ for each dual pair $\{a, \bar a\} \subset \mathcal S_{\mathrm{pair}}$ (choosing one ordering per pair);
- $r_a = (\phi_a \otimes 1_a) R_a : 1 \to a \otimes a$ for $a \in \mathcal S_{\mathrm{real}}$;
- $r_{a_+} = +r_a : 1 \to a_+ \otimes a_-$ and $r_{a_-} = -r_a : 1 \to a_- \otimes a_+$ for $a \in \mathcal S_{\mathrm{pseudo}}$.

Let $P_1, P_\sigma \in \operatorname{End}(Y_{\mathcal C})$ denote the orthogonal projections onto $1$ and $b_\sigma$, and let $l_\sigma : b_\sigma \to 1 \otimes b_\sigma \subset Y_{\mathcal C}^2$ and $r'_\sigma : b_\sigma \to b_\sigma \otimes 1 \subset Y_{\mathcal C}^2$ be the canonical mixed inclusions. Let $S : \operatorname{End}(Y_{\mathcal C}^2) \to \operatorname{End}(Y_{\mathcal C}^2)$ be the rightward quarter turn of [A24 §1](../../turned-strip.md) with $S(1) = rr^*$:
$$
S(X) = (1_{Y^2} \otimes r^*)(1_Y \otimes X \otimes 1_Y)(r \otimes 1_{Y^2}), \qquad S^{-1}(W) = (r^* \otimes 1_{Y^2})(1_Y \otimes W \otimes 1_Y)(1_{Y^2} \otimes r).
$$

### 3.2 Canonical $\Theta$-Symmetric Branching Data and Turned Family

For each $\sigma \in \mathcal I$, put
$$
\mathcal F_\sigma := \bigoplus_{\tau, \eta \in \mathcal I} \mathcal F_\sigma^{\tau,\eta}, \qquad \mathcal F_\sigma^{\tau,\eta} := \operatorname{Hom}_{\mathcal C}(b_\sigma, b_\tau \otimes b_\eta) \subset \operatorname{Hom}_{\mathcal C}(b_\sigma, B_{\mathcal C}^{\otimes 2}), \qquad M_\sigma := \dim \mathcal F_\sigma,
$$
and $\mathcal F := \bigoplus_{\sigma \in \mathcal I} \mathcal F_\sigma$. Since $b_\sigma$ is simple, every $\alpha, \beta \in \mathcal F_\sigma$ satisfy $\alpha^*\beta \in \operatorname{End}(b_\sigma) = \mathbb C 1_{b_\sigma}$; we equip $\mathcal F_\sigma$ with the isometry inner product $(\alpha, \beta)_\sigma := d_\sigma^{-1}\operatorname{Tr}_{b_\sigma}(\alpha^*\beta)$, so that unit vectors $u \in \mathcal F_\sigma$ are isometries ($u^* u = 1_{b_\sigma}$, $\|u\|_{\mathrm{op}} = 1$).

Define the orthogonal projection $P_{\mathcal F_\sigma} \in \operatorname{End}(B_{\mathcal C}^{\otimes 2}) \subset \operatorname{End}(Y_{\mathcal C}^2)$ onto the $b_\sigma$-isotypic subspace of $B_{\mathcal C}^{\otimes 2}$, i.e., $P_{\mathcal F_\sigma} = \sum_{k=1}^{M_\sigma} u_{\sigma, k} u_{\sigma, k}^*$ for any orthonormal basis $\{u_{\sigma, k}\}$ of $(\mathcal F_\sigma, (\cdot,\cdot)_\sigma)$ (each $u_{\sigma, k}$ is an isometry $b_\sigma \to B_{\mathcal C}^{\otimes 2}$).

**Theorem 4 (Canonical Turned Branching-Clock Family for Every Nontrivial UFC — *proposed pending independent review*).**

**Inputs.** Any nontrivial unitary fusion category $\mathcal C$, with $(Y_{\mathcal C}, r, S, \mathcal F_\sigma, P_{\mathcal F_\sigma})$ as above. Fix any $\varepsilon_2, \eta > 0$ and $t \in [-\varepsilon_2, \varepsilon_2]$.

**Output (Theorem 4).**
1. The cup $r = i + \sum_{\sigma \in \mathcal I} r_\sigma$ is a standard symmetric cup of $Y_{\mathcal C}$ with $r^* r = D$ and both zigzags $+1_{Y_{\mathcal C}}$.
2. For each $\sigma \in \mathcal I$, there is a unique antiunitary map $\Theta : (\mathcal F_\sigma, (\cdot,\cdot)_\sigma) \to (\mathcal F_{\bar\sigma}, (\cdot,\cdot)_{\bar\sigma})$ defined by
   $$
   (\alpha l_\sigma^*)^\vee = r'_{\bar\sigma}\Theta(\alpha)^* \qquad (\alpha \in \mathcal F_\sigma), \tag{4.1}
   $$
   and it satisfies $(\alpha (r'_\sigma)^*)^\vee = l_{\bar\sigma}\Theta(\alpha)^*$, $\Theta^2 = +1_{\mathcal F}$, $\Theta(\mathcal F_\sigma^{\tau,\eta}) = \mathcal F_{\bar\sigma}^{\bar\eta,\bar\tau}$, and $(\alpha\beta^*)^\vee = \Theta(\beta)\Theta(\alpha)^*$ for all $\alpha, \beta \in \mathcal F_\sigma$.
3. There is a finite canonical choice of vectors $\{f_\sigma \in \mathcal F_\sigma\}_{\sigma \in \mathcal I}$ with $\Theta(f_\sigma) = f_{\bar\sigma}$ for all $\sigma$, $f_\sigma = 0$ when $M_\sigma = 0$, and $f_\sigma^* f_\sigma = 1_{b_\sigma}$ (with equal squared weight $\dim \mathcal F_\sigma^{\tau,\eta}/M_\sigma$ in every nonzero $(\tau, \eta)$ fusion channel) whenever $M_\sigma > 0$. Moreover, $\mathcal F = 0$ (all $M_\sigma = 0$) if and only if $\mathcal C \simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$.
4. Define on $Y_{\mathcal C}^2$:
   $$
   \begin{aligned}
   W_0 &:= \frac{1}{4} ii^* + \frac{1}{\sqrt{D-1}}\sum_{\sigma \in \mathcal I}(l_\sigma + r'_\sigma)(l_\sigma + r'_\sigma)^*, \\
   W_{\mathrm{br}}^{(1)} &:= (D-1)^{-1/4}\sum_{\sigma:\, M_\sigma > 0}\big((l_\sigma + r'_\sigma) f_\sigma^* + f_\sigma (l_\sigma + r'_\sigma)^*\big), \qquad W_{\mathrm{br}}^{(2)} := \sum_{\sigma:\, M_\sigma > 0} P_{\mathcal F_\sigma}, \\
   W_{\mathcal C}(t; \varepsilon_2, \eta) &:= W_0 + t W_{\mathrm{br}}^{(1)} + \varepsilon_2^2 W_{\mathrm{br}}^{(2)} + \eta 1_{Y^2}, \qquad T_{\mathcal C}(t; \varepsilon_2, \eta) := S^{-1}\big(W_{\mathcal C}(t; \varepsilon_2, \eta)\big).
   \end{aligned} \tag{4.2}
   $$
   Then for **every** $\varepsilon_2, \eta > 0$ and **every** $t \in [-\varepsilon_2, \varepsilon_2]$:
   - $W_{\mathcal C}(t; \varepsilon_2, \eta) \ge \eta 1_{Y^2} > 0$,
   - $T_{\mathcal C}(t; \varepsilon_2, \eta) = T_{\mathcal C}^* = T_{\mathcal C}^\vee$,
   - $\operatorname{ptr}^L_Y\big(T_{\mathcal C}(t; \varepsilon_2, \eta)\big) = \frac{1}{4} P_1 + \eta 1_Y$ identically (independent of $t, \varepsilon_2$).
5. With the explicit universal parameter choice
   $$
   \varepsilon_2 = \eta := \frac{1}{200 D}, \qquad |t| \le \varepsilon_2, \tag{4.3}
   $$
   both $T := T_{\mathcal C}(t; \varepsilon_2, \eta)$ and $T^\circ := T - 1_Y \otimes D^{-1}\operatorname{ptr}^L_Y(T)$ attain their simple maximum eigenvalues strictly inside the unit block $\operatorname{Hom}(1, Y_{\mathcal C}^2)$ (with spectral margins $> 0.09$ and $> 0.024$ respectively above all other eigenvalues), their unique unit-channel top eigenvectors $\psi_{\mathrm{top}}, \psi_{\mathrm{top}}^\circ$ have strictly positive coordinates on $i$ and every $\hat r_\sigma := d_\sigma^{-1/2} r_\sigma$, and both $S(E(T))$ and $S(E(T^\circ))$ are strictly positive definite in every simple block. Hence $T_{\mathcal C}(t; \varepsilon_2, \eta)$ passes **all three** [PR103 (1)](../branching-turn.md) tests for every nontrivial $\mathcal C$ and every $|t| \le \varepsilon_2$.

**Proof (Lamport notation).**

**⟨1⟩1.** Item 1 holds.

**Proof.** On $\mathcal S_{\mathrm{pair}}$, $(\bar R_a^* \otimes 1_a)(1_a \otimes R_a) = 1_a$ and $(R_a^* \otimes 1_{\bar a})(1_{\bar a} \otimes \bar R_a) = 1_{\bar a}$ by [A1 §1](../../annulus-lattice.md). On $\mathcal S_{\mathrm{real}}$, $(r_a^* \otimes 1_a)(1_a \otimes r_a) = \nu_a 1_a = +1_a$. On $\mathcal S_{\mathrm{pseudo}}$, $(r_{a_+}^* \otimes 1_{a_+})(1_{a_+} \otimes r_{a_-}) = -(r_a^* \otimes 1_a)(1_a \otimes r_a) = -(-1)1_{a_+} = +1_{a_+}$, and symmetrically on $a_-$. Summing over $1$ and all $\sigma \in \mathcal I$ gives $(r^* \otimes 1_Y)(1_Y \otimes r) = 1_Y$; taking the adjoint gives $(1_Y \otimes r^*)(r \otimes 1_Y) = 1_Y$. Moreover $r^* r = 1 + \sum_\sigma d_\sigma = D$, and for any $f \in \operatorname{End}(Y)$, $r^*(f \otimes 1_Y) r = r^*(1_Y \otimes f) r = \operatorname{Tr}_Y(f)$ by blockwise evaluation on $1$, $\mathcal S_{\mathrm{pair}}$, $\mathcal S_{\mathrm{real}}$, and $\mathcal S_{\mathrm{pseudo}}$.

**⟨1⟩2.** For every $X \in \operatorname{End}(Y_{\mathcal C}^2)$, $S(X)^* = S^{-1}(X^*)$, $S^2(X) = X^\vee$, and $\|S^{-1}(X)\| \le D\|X\|$. In particular, $T = S^{-1}(W)$ satisfies $T = T^* = T^\vee$ if and only if $W = W^* = W^\vee$.

**Proof.** Taking the adjoint of $S(X) = (1_{Y^2} \otimes r^*)(1_Y \otimes X \otimes 1_Y)(r \otimes 1_{Y^2})$ directly gives $(r^* \otimes 1_{Y^2})(1_Y \otimes X^* \otimes 1_Y)(1_{Y^2} \otimes r) = S^{-1}(X^*)$. Applying $S$ twice rotates $X$ by $180^\circ$ with the symmetric nested cup $R_{Y^2} = (1_Y \otimes r \otimes 1_Y) r$, giving $S^2(X) = X^\vee$ ([PR20.1 step 4](../cut-bonds.md), cited in [PR103.4 ⟨2⟩1](../branching-turn.md)). Since $\|r\| = \|r^*\| = \sqrt D$, $\|S^{-1}(X)\| \le \|r^*\|\|X\|\|r\| = D\|X\|$. Finally, if $W = W^* = W^\vee$, then $S^2(W) = W$ implies $S^{-1}(W) = S(W)$, so $T^\vee = S^2(S^{-1}(W)) = S(W) = T$ and $T^* = S(W^*) = S(W) = T$; the converse follows identically.

**⟨1⟩3.** For every $\sigma \in \mathcal I$,
$$
S^{-1}(l_\sigma l_\sigma^*) = r_\sigma i^*, \quad S^{-1}(r'_\sigma(r'_\sigma)^*) = i r_{\bar\sigma}^*, \quad S^{-1}(l_\sigma(r'_\sigma)^*) = r'_\sigma l_\sigma^*, \quad S^{-1}(r'_\sigma l_\sigma^*) = l_{\bar\sigma}(r'_{\bar\sigma})^*, \tag{4.4}
$$
and consequently $(l_\sigma l_\sigma^*)^\vee = r'_{\bar\sigma}(r'_{\bar\sigma})^*$, $(l_\sigma (r'_\sigma)^*)^\vee = l_{\bar\sigma}(r'_{\bar\sigma})^*$, and $W_0^\vee = W_0$.

**Proof.** Direct substitution into $S^{-1}(W) = (r^* \otimes 1_{Y^2})(1_Y \otimes W \otimes 1_Y)(1_{Y^2} \otimes r)$:
- For $W = l_\sigma l_\sigma^* = P_1 \otimes P_\sigma$, the left cap selects $i^* : 1 \otimes 1 \to 1$ and the right cup selects $r_\sigma : 1 \to b_\sigma \otimes b_{\bar\sigma}$, leaving $r_\sigma i^*$.
- For $W = r'_\sigma(r'_\sigma)^* = P_\sigma \otimes P_1$, the left cap selects $r_{\bar\sigma}^* : b_{\bar\sigma} \otimes b_\sigma \to 1$ and the right cup selects $i : 1 \to 1 \otimes 1$, leaving $i r_{\bar\sigma}^*$.
- For $W = l_\sigma (r'_\sigma)^* : b_\sigma \otimes 1 \to 1 \otimes b_\sigma$, both left cap and right cup select $i^*, i$, yielding $r'_\sigma l_\sigma^* : 1 \otimes b_\sigma \to b_\sigma \otimes 1$.
- For $W = r'_\sigma l_\sigma^* : 1 \otimes b_\sigma \to b_\sigma \otimes 1$, the right cup selects $r_\sigma : 1 \to b_\sigma \otimes b_{\bar\sigma}$ and the left cap selects $r_{\bar\sigma}^* : b_{\bar\sigma} \otimes b_\sigma \to 1$; by the $+1$ zigzag $(r_{\bar\sigma}^* \otimes 1_{b_{\bar\sigma}})(1_{b_{\bar\sigma}} \otimes r_\sigma) = +1_{b_{\bar\sigma}}$ of ⟨1⟩1 (including the sign cancellation for $\nu_a = -1$), this yields $+l_{\bar\sigma}(r'_{\bar\sigma})^* : b_{\bar\sigma} \otimes 1 \to 1 \otimes b_{\bar\sigma}$.

Applying $S^{-1}$ twice gives $(l_\sigma l_\sigma^*)^\vee = S^{-2}(l_\sigma l_\sigma^*) = r'_{\bar\sigma}(r'_{\bar\sigma})^*$ and $(l_\sigma (r'_\sigma)^*)^\vee = S^{-2}(l_\sigma (r'_\sigma)^*) = l_{\bar\sigma}(r'_{\bar\sigma})^*$. Since $\sigma \mapsto \bar\sigma$ is a bijection on $\mathcal I$ and $(ii^*)^\vee = ii^*$, $W_0^\vee = W_0$.

**⟨1⟩4.** Item 2 holds.

**Proof.** For $\alpha \in \mathcal F_\sigma^{\tau,\eta} = \operatorname{Hom}(b_\sigma, b_\tau \otimes b_\eta)$, the morphism $\alpha l_\sigma^* : 1 \otimes b_\sigma \to b_\tau \otimes b_\eta$ has transpose $(\alpha l_\sigma^*)^\vee : b_{\bar\eta} \otimes b_{\bar\tau} \to b_{\bar\sigma} \otimes 1 = \operatorname{ran}(r'_{\bar\sigma})$, hence uniquely equals $r'_{\bar\sigma}\Theta(\alpha)^*$ for a unique $\Theta(\alpha) \in \mathcal F_{\bar\sigma}^{\bar\eta, \bar\tau}$. Because $(\cdot)^\vee$ preserves $\operatorname{Tr}_{Y^2}(X^* Y)$ (by $\operatorname{Tr}((X^\vee)^* Y^\vee) = \operatorname{Tr}((Y X^*)^\vee) = \operatorname{Tr}(Y X^*)$), $r'_{\bar\sigma}$ is isometric, and $d_{\bar\sigma} = d_\sigma$,
$$
(\Theta(\beta), \Theta(\alpha))_{\bar\sigma} = d_\sigma^{-1}\operatorname{Tr}_{Y^2}\big((r'_{\bar\sigma}\Theta(\alpha)^*)^*(r'_{\bar\sigma}\Theta(\beta)^*)\big) = d_\sigma^{-1}\operatorname{Tr}_{Y^2}\big((\alpha l_\sigma^*)^*(\beta l_\sigma^*)\big) = (\alpha, \beta)_\sigma,
$$
so $\Theta$ is antiunitary from $(\mathcal F_\sigma, (\cdot,\cdot)_\sigma)$ onto $(\mathcal F_{\bar\sigma}, (\cdot,\cdot)_{\bar\sigma})$.

Using $\alpha(r'_\sigma)^* = (\alpha l_\sigma^*)(l_\sigma(r'_\sigma)^*)$, $(XY)^\vee = Y^\vee X^\vee$, and ⟨1⟩3,
$$
\big(\alpha (r'_\sigma)^*\big)^\vee = \big(l_\sigma(r'_\sigma)^*\big)^\vee (\alpha l_\sigma^*)^\vee = l_{\bar\sigma}(r'_{\bar\sigma})^* \cdot r'_{\bar\sigma}\Theta(\alpha)^* = l_{\bar\sigma}\Theta(\alpha)^*.
$$
Taking $(\cdot)^\vee$ of (4.1) once more and using $X^{\vee\vee} = X$ and $(X^*)^\vee = (X^\vee)^*$ gives
$$
\alpha l_\sigma^* = \big(r'_{\bar\sigma}\Theta(\alpha)^*\big)^\vee = \Big(\big(\Theta(\alpha)(r'_{\bar\sigma})^*\big)^\vee\Big)^* = \big(l_\sigma \Theta^2(\alpha)^*\big)^* = \Theta^2(\alpha) l_\sigma^* \implies \Theta^2(\alpha) = \alpha.
$$
Finally, writing $\alpha\beta^* = (\alpha l_\sigma^*)(\beta l_\sigma^*)^*$ gives $(\alpha\beta^*)^\vee = ((\beta l_\sigma^*)^\vee)^*(\alpha l_\sigma^*)^\vee = \Theta(\beta)(r'_{\bar\sigma})^* r'_{\bar\sigma}\Theta(\alpha)^* = \Theta(\beta)\Theta(\alpha)^*$.

**⟨1⟩5.** Item 3 holds.

**Proof.** Note $M_{\bar\sigma} = M_\sigma$ since $\Theta : \mathcal F_\sigma \to \mathcal F_{\bar\sigma}$ is antiunitary. If $M_\sigma = 0$, set $f_\sigma = 0$. Suppose $M_\sigma > 0$.
- For $\sigma = \bar\sigma \in \mathcal S_{\mathrm{real}}$, $\Theta$ is an antiunitary involution on $\mathcal F_\sigma$ mapping each $\mathcal F_\sigma^{\tau,\eta}$ onto $\mathcal F_\sigma^{\bar\eta,\bar\tau}$. For every $\Theta$-fixed pair $(\tau, \bar\tau)$, pick an ONB $\{e_j\}$ of the real fixed space $(\mathcal F_\sigma^{\tau,\bar\tau})^{\Theta = +1}$; for every $\Theta$-swapped pair $\{(\tau, \eta), (\bar\eta, \bar\tau)\}$ (choosing one ordering), pick an ONB $\{u_j\}$ of $\mathcal F_\sigma^{\tau,\eta}$ and include both $u_j$ and $\Theta(u_j)$. Let $f_\sigma$ be $M_\sigma^{-1/2}$ times the sum of all $M_\sigma$ resulting orthonormal vectors. Then $f_\sigma^* f_\sigma = 1_{b_\sigma}$, $\Theta(f_\sigma) = f_\sigma$, and the squared projection of $f_\sigma$ onto each block $\mathcal F_\sigma^{\tau,\eta}$ is $\dim \mathcal F_\sigma^{\tau,\eta}/M_\sigma$.
- For each pair $\{\sigma, \bar\sigma\}$ with $\sigma \ne \bar\sigma$, choose one representative $\sigma$, pick a block-respecting ONB $\{u_{\sigma, k}\}_{k=1}^{M_\sigma}$ of $\mathcal F_\sigma$, put $f_\sigma := M_\sigma^{-1/2}\sum_{k=1}^{M_\sigma} u_{\sigma, k}$, and put $f_{\bar\sigma} := \Theta(f_\sigma)$. Then $f_\sigma^* f_\sigma = 1_{b_\sigma}$, $f_{\bar\sigma}^* f_{\bar\sigma} = 1_{b_{\bar\sigma}}$, $\Theta(f_\sigma) = f_{\bar\sigma}$, and $\Theta(f_{\bar\sigma}) = f_\sigma$.

For the characterization of $\mathcal F = 0$: if $\mathcal C$ has a noninvertible simple $a$ ($d_a > 1$), then $d_{a \otimes \bar a} = d_a^2 > 1$ while $\dim\operatorname{Hom}(1, a \otimes \bar a) = 1$, so $a \otimes \bar a$ contains a nonunit simple $b_\sigma$, giving $M_\sigma \ge 1$. If $\mathcal C \simeq \mathrm{Vec}_G^\omega$ is pointed with $|G| \ge 3$, every $g \in G \setminus \{1\}$ splits as $h \cdot (h^{-1}g)$ for every $h \in G \setminus \{1, g\}$, giving $M_g \ge |G| - 2 \ge 1$. Conversely, if $\mathcal C \simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$, the sole nonunit simple $g$ satisfies $g \otimes g = 1$, so $M_\sigma = 0$ for all $\sigma$.

**⟨1⟩6.** Item 4 holds.

**Proof.** For each $\sigma \in \mathcal I$ with $M_\sigma > 0$, put $v_\sigma := (D-1)^{-1/4}(l_\sigma + r'_\sigma)$. Since $f_\sigma \in \mathcal F_\sigma$ has $f_\sigma^* f_\sigma = 1_{b_\sigma}$, we have $f_\sigma f_\sigma^* \le P_{\mathcal F_\sigma}$. Therefore, for every $|t| \le \varepsilon_2$,
$$
v_\sigma v_\sigma^* + t(v_\sigma f_\sigma^* + f_\sigma v_\sigma^*) + \varepsilon_2^2 P_{\mathcal F_\sigma} = (v_\sigma + t f_\sigma)(v_\sigma + t f_\sigma)^* + (\varepsilon_2^2 - t^2) f_\sigma f_\sigma^* + \varepsilon_2^2(P_{\mathcal F_\sigma} - f_\sigma f_\sigma^*) \ge 0.
$$
Summing over $\sigma \in \mathcal I$ (with $v_\sigma v_\sigma^* \ge 0$ when $M_\sigma = 0$) and adding $\frac{1}{4} ii^* + \eta 1_{Y^2}$ yields $W_{\mathcal C}(t; \varepsilon_2, \eta) \ge \eta 1_{Y^2} > 0$.

By ⟨1⟩3 and ⟨1⟩4, $(W_{\mathrm{br}}^{(1)})^\vee = W_{\mathrm{br}}^{(1)}$ (since $(f_\sigma(l_\sigma + r'_\sigma)^*)^\vee = (l_{\bar\sigma} + r'_{\bar\sigma}) f_{\bar\sigma}^*$) and $(W_{\mathrm{br}}^{(2)})^\vee = \sum_{\sigma: M_\sigma > 0} P_{\mathcal F_{\bar\sigma}} = W_{\mathrm{br}}^{(2)}$ (since $(P_{\mathcal F_\sigma})^\vee = P_{\mathcal F_{\bar\sigma}}$). Together with $W_0^\vee = W_0$ and $1_{Y^2}^\vee = 1_{Y^2}$, $W_{\mathcal C} = W_{\mathcal C}^* = W_{\mathcal C}^\vee$, so $T_{\mathcal C} = T_{\mathcal C}^* = T_{\mathcal C}^\vee$ by ⟨1⟩2.

For the left partial trace $\operatorname{ptr}^L_Y(T) = (r^* \otimes 1_Y)(1_Y \otimes T)(r \otimes 1_Y)$, substituting $T = S^{-1}(W) = (r^* \otimes 1_{Y^2})(1_Y \otimes W \otimes 1_Y)(1_{Y^2} \otimes r)$ and applying the $+1$ zigzag $(r^* \otimes 1_Y)(1_Y \otimes r) = 1_Y$ to the first three legs yields, for **every** $W \in \operatorname{End}(Y^2)$,
$$
\operatorname{ptr}^L_Y\big(S^{-1}(W)\big) = (r^* \otimes 1_Y)(W \otimes 1_Y)(1_Y \otimes r). \tag{4.5}
$$
Every summand in $W_{\mathcal C} - \frac{1}{4} ii^* - \eta 1_{Y^2}$ factors through nonunit simples $b_\sigma$, hence is annihilated on the left by $r^* : Y^2 \to 1$. By (4.5), $\operatorname{ptr}^L_Y(S^{-1}(\frac{1}{4} ii^*)) = \frac{1}{4} P_1$ and $\operatorname{ptr}^L_Y(S^{-1}(\eta 1_{Y^2})) = \eta 1_Y$, so $\operatorname{ptr}^L_Y(T_{\mathcal C}(t; \varepsilon_2, \eta)) = \frac{1}{4} P_1 + \eta 1_Y$.

**⟨1⟩7.** Item 5 holds.

> **⟨2⟩1.** For $T_0 := S^{-1}(W_0)$ and $T_0^\circ := T_0 - \frac{1}{4D}(1_Y \otimes P_1)$, every eigenvalue outside the simple top unit line is at most $1$, while their top unit eigenvalues satisfy
> $$
> \lambda_0 := \max\operatorname{spec} T_0 = \frac{1 + \sqrt{65}}{8} > 1.1327, \qquad \lambda_0^\circ := \max\operatorname{spec} T_0^\circ \ge \frac{1 + \sqrt{257}}{16} > 1.0644.
> $$
>
> **Proof.** By (4.4), $T_0 = \frac{1}{4} ii^* + (\hat R i^* + i \hat R^*) + (D-1)^{-1/2}\sum_{\sigma \in \mathcal I}(r'_\sigma l_\sigma^* + l_\sigma (r'_\sigma)^*)$, where $\hat R := (D-1)^{-1/2}\sum_{\sigma \in \mathcal I} \sqrt{d_\sigma}\hat r_\sigma$ is a unit vector in $\operatorname{Hom}(1, Y_{\mathcal C}^2)$ orthogonal to $i$. On $\operatorname{span}\{i, \hat R\}$, $T_0$ has matrix $\begin{pmatrix} 1/4 & 1 \\ 1 & 0 \end{pmatrix}$ with eigenvalues $\frac{1 \pm \sqrt{65}}{8}$ ($\lambda_0 > 1.1327$, other eigenvalue $< 0$). On $\operatorname{span}\{i, \hat R\}^\perp \cap \operatorname{Hom}(1, Y^2)$ it is $0$. On all nonunit channels, $T_0$ acts only as $(D-1)^{-1/2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ on each $(1 \otimes b_\sigma) \oplus (b_\sigma \otimes 1)$, whose eigenvalues are $\pm (D-1)^{-1/2} \in [-1, 1]$ since $D \ge 2$. Subtracting $\frac{1}{4D}(1_Y \otimes P_1) \ge 0$ leaves all nonunit eigenvalues $\le 1$ and changes the $\operatorname{span}\{i, \hat R\}$ block to $\begin{pmatrix} \frac{1}{4}(1 - D^{-1}) & 1 \\ 1 & 0 \end{pmatrix}$; since $D \ge 2$ implies $\frac{1}{4}(1 - D^{-1}) \ge \frac{1}{8}$, its top eigenvalue is at least $\frac{1/8 + \sqrt{1/64 + 4}}{2} = \frac{1 + \sqrt{257}}{16} > 1.0644$, while its second eigenvalue is $< 0$.
>
> **⟨2⟩2.** For all $|t| \le \varepsilon_2 = \eta = (200 D)^{-1}$, $\|W_{\mathrm{br}}^{(1)}\| \le 2\sqrt 2 < 3$, $\|W_{\mathrm{br}}^{(2)}\| \le 2$, and
> $$
> \|T_{\mathcal C}(t; \varepsilon_2, \eta) - T_0\| \le D(3|t| + 2\varepsilon_2^2 + \eta) \le 0.02003. \tag{4.6}
> $$
> Consequently, both $T_{\mathcal C}$ and $T_{\mathcal C}^\circ$ have their unique maximum eigenvalues strictly inside $\operatorname{Hom}(1, Y_{\mathcal C}^2)$, separated from all other eigenvalues of $\operatorname{End}(Y_{\mathcal C}^2)$ by margins $> 0.092$ and $> 0.024$ respectively.
>
> **Proof.** Each simple $a \in \operatorname{Irr}(\mathcal C) \setminus \{1\}$ appears with multiplicity at most $2$ in $\mathcal I$. Thus in $W_{\mathrm{br}}^{(2)} = \sum_{\sigma: M_\sigma > 0} P_{\mathcal F_\sigma}$, each simple isotypic projection $P_{a\text{-iso}}$ is summed at most twice, giving $\|W_{\mathrm{br}}^{(2)}\| \le 2$. In $W_{\mathrm{br}}^{(1)} = X + X^*$ with $X = \sum_{\sigma: M_\sigma > 0} v_\sigma f_\sigma^*$, the range of $X$ lies in $(1 \otimes B) \oplus (B \otimes 1)$ and the range of $X^*$ lies in $B^{\otimes 2}$ (orthogonal), so $\|W_{\mathrm{br}}^{(1)}\| = \|X\|$. Distinct simples $a \ne a'$ give orthogonal blocks; within a single simple $a$ (multiplicity at most $2$), $\|v_\sigma\| = \sqrt 2(D-1)^{-1/4} \le \sqrt 2$ and $\|f_\sigma\| = 1$ give $\|X\| \le 2\sqrt 2 < 3$. Applying ⟨1⟩2 gives $\|T_{\mathcal C} - T_0\| \le D(3|t| + 2\varepsilon_2^2 + \eta)$. At (4.3) with $D \ge 2$, this is at most $\frac{4}{200} + \frac{2}{40000 D} \le 0.020025 < 0.02003$. By Weyl's inequality and ⟨2⟩1, the top eigenvalue of $T_{\mathcal C}$ in $\operatorname{Hom}(1, Y^2)$ exceeds every other eigenvalue of $T_{\mathcal C}$ by at least $\lambda_0 - 1 - 2(0.02003) > 0.0926$. By ⟨1⟩6, $T_{\mathcal C}^\circ + \frac{\eta}{D} 1_{Y^2} - T_0^\circ = T_{\mathcal C} - T_0$, so the scalar shift $\frac{\eta}{D} 1_{Y^2}$ cancels in eigenvalue differences, leaving a margin at least $\lambda_0^\circ - 1 - 2(0.02003) > 0.0243$.
>
> **⟨2⟩3.** In the orthonormal basis $\{i\} \cup \{\hat r_\sigma : \sigma \in \mathcal I\}$ of $\operatorname{Hom}(1, Y_{\mathcal C}^2)$, both $T_{\mathcal C}|_{\mathrm{unit}}$ and $(T_{\mathcal C}^\circ + \frac{\eta}{D} 1)|_{\mathrm{unit}}$ are entrywise strictly positive real symmetric matrices.
>
> **Proof.** Compute each term of $T_{\mathcal C} = T_0 + t S^{-1}(W_{\mathrm{br}}^{(1)}) + \varepsilon_2^2 S^{-1}(W_{\mathrm{br}}^{(2)}) + \eta rr^*$ on $\{i, \hat r_\sigma\}$:
> - $T_0$: $(i, i) = 1/4$, $(i, \hat r_\sigma) = (\hat r_\sigma, i) = \sqrt{d_\sigma/(D-1)} > 0$, $(\hat r_\tau, \hat r_\eta) = 0$.
> - $S^{-1}(W_{\mathrm{br}}^{(1)})$: every term of $W_{\mathrm{br}}^{(1)}$ maps $(1 \otimes B) \oplus (B \otimes 1) \leftrightarrow B^{\otimes 2}$; applying $S^{-1}$ bends one leg from each side, mapping even occupation $\leftrightarrow$ odd occupation. Since $\operatorname{Hom}(1, Y^2)$ lies purely in even occupation, $S^{-1}(W_{\mathrm{br}}^{(1)})|_{\mathrm{unit}} = 0$.
> - $S^{-1}(W_{\mathrm{br}}^{(2)})$: $W_{\mathrm{br}}^{(2)}$ kills $1$ on both legs, so its $(i, i)$ and $(i, \hat r_\sigma)$ entries vanish. For any $\tau, \eta \in \mathcal I$, substituting $S^{-1}(W) = (r^* \otimes 1_{Y^2})(1_Y \otimes W \otimes 1_Y)(1_{Y^2} \otimes r)$ into $r_\tau^* S^{-1}(W) r_\eta = (r^* \otimes r_\tau^*)(1_Y \otimes W \otimes 1_Y)(r_\eta \otimes r)$ closes the left leg of $W$ by $r_\eta, r_\eta^*$ and the right leg by $r_\tau, r_\tau^*$, giving the full categorical trace $\operatorname{Tr}_{b_{\bar\eta} \otimes b_\tau}(W)$ by [A1 (P)](../../annulus-lattice.md). Thus
>   $$
>   \langle \hat r_\tau, S^{-1}(W_{\mathrm{br}}^{(2)})\hat r_\eta\rangle = \frac{1}{\sqrt{d_\tau d_\eta}}\sum_{\sigma:\, M_\sigma > 0} d_\sigma \dim\operatorname{Hom}(b_\sigma, b_{\bar\eta} \otimes b_\tau) \ge 0.
>   $$
> - $\eta rr^*$: since $r = i + \sum_\sigma \sqrt{d_\sigma}\hat r_\sigma$ and $\eta > 0$, every entry of $\eta rr^*$ on $\{i, \hat r_\sigma\}$ is strictly positive ($\eta$, $\eta\sqrt{d_\sigma}$, $\eta\sqrt{d_\tau d_\eta}$).
>
> Subtracting $\frac{1}{4D}(1_Y \otimes P_1)$ for $T_{\mathcal C}^\circ + \frac{\eta}{D} 1$ changes only the $(i, i)$ entry to $\frac{1}{4}(1 - D^{-1}) + \eta \ge \frac{1}{8} + \eta > 0$. Thus both unit-block matrices are entrywise strictly positive and real symmetric.
>
> **⟨2⟩QED.** By the Perron–Frobenius theorem for entrywise strictly positive symmetric matrices, the top eigenvectors $\psi_{\mathrm{top}} = a_0 i + \sum_\sigma a_\sigma \hat r_\sigma$ of $T_{\mathcal C}|_{\mathrm{unit}}$ and $\psi_{\mathrm{top}}^\circ = a_0^\circ i + \sum_\sigma a_\sigma^\circ \hat r_\sigma$ of $T_{\mathcal C}^\circ|_{\mathrm{unit}}$ are simple and satisfy $a_0, a_\sigma, a_0^\circ, a_\sigma^\circ > 0$ for all $\sigma \in \mathcal I$. By ⟨2⟩2, $E(T_{\mathcal C}) = \psi_{\mathrm{top}}\psi_{\mathrm{top}}^*$ and $E(T_{\mathcal C}^\circ) = \psi_{\mathrm{top}}^\circ(\psi_{\mathrm{top}}^\circ)^*$. For any $\psi = a_0 i + \sum_\sigma a_\sigma \hat r_\sigma$ with all $a_0, a_\sigma > 0$, define the strictly positive diagonal operators $K := a_0 P_1 + \sum_\sigma (a_{\bar\sigma}/\sqrt{d_\sigma}) P_\sigma > 0$ and $K' := a_0 P_1 + \sum_\sigma (a_\sigma/\sqrt{d_\sigma}) P_\sigma > 0$ in $\operatorname{End}(Y_{\mathcal C})$, so $\psi = (K' \otimes 1_Y) r$ and $\psi^* = r^*(1_Y \otimes K)$. Direct evaluation of $S(\psi\psi^*) = (1_{Y^2} \otimes r^*)(1_Y \otimes (K' \otimes 1_Y) r r^* (1_Y \otimes K) \otimes 1_Y)(r \otimes 1_{Y^2})$ using the $+1$ zigzag of ⟨1⟩1 twice gives
> $$
> S(\psi\psi^*) = K \otimes K' > 0. \tag{4.7}
> $$
> Hence both $S(E(T_{\mathcal C}))$ and $S(E(T_{\mathcal C}^\circ))$ are strictly positive definite in every simple block.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩7 prove Theorem 4. $\blacksquare$

---

## 4. Joint Spectral Separation, PR1 (II), Finite Density, and Non-Spectator Extensive Branching Gain

We study both:
1. the **1-site translation-invariant unblocked model** on $Y_{\mathcal C}$ with bond $T_{\mathcal C} := T_{\mathcal C}(\varepsilon_2; \varepsilon_2, \eta)$, $L_M^{\mathrm{unif}} = \sum_{j=0}^{M-1} (T_{\mathcal C})_j$; and
2. the **1-cell translation-invariant alternating cell model** on $Y_{\mathrm{cell}} := Y_{\mathcal C}^{\otimes 2}$ ($M = 2N$ literal sites, $N \ge 4$ even) with interior-cell bond $A(t) := T_{\mathcal C}(t; \varepsilon_2, \eta) = T_{\mathrm{even}} + t Z$ ($Z := S^{-1}(W_{\mathrm{br}}^{(1)})$) and across-cell bond $B := T_{\mathrm{even}} = T_{\mathcal C}(0; \varepsilon_2, \eta)$:
   $$
   L(t) := \sum_{a=0}^{N-1}\big(A(t)_{2a} + B_{2a+1}\big) = L_0 + t X_{\mathrm{even}}, \qquad L_0 := \sum_{j=0}^{2N-1} (T_{\mathrm{even}})_j, \qquad X_{\mathrm{even}} := \sum_{a=0}^{N-1} Z_{2a}, \tag{5.1}
   $$
   with physical choice $t = \varepsilon_2 = \eta = (200 D)^{-1}$.

**Theorem 5 (All-Category Separation, Energy Regularity, Finite Density, and Non-Spectator Extensive Branching Gain — *proposed pending independent review*).**

**Inputs.** Any nontrivial unitary fusion category $\mathcal C$, with $\varepsilon_2 = \eta = (200 D)^{-1}$, $M = 2N$ literal sites with $N \ge 4$ even ($M \in 4\mathbb N$, $M \ge 8$), and both $L_M^{\mathrm{unif}}$ and $L(t)$ ($|t| \le \varepsilon_2$) as above.

**Output (Theorem 5).**
- **(5a) Simple unit ground and strict finite-size joint spectral separation.** For both $L_M^{\mathrm{unif}}$ ($N \ge 3$) and $L(t)$ ($|t| \le \varepsilon_2$, $N \ge 4$ even), the joint top eigenvalue $\Lambda_1$ is attained uniquely on a simple unit ground line $\mathbb C\Omega_M \subset K_{1,M}$ (write $\Phi_t$ for $L(t)$), and $D_{z,M} > 0$ strictly on all $z \ne 1$ and on $\Omega_M^\perp \subset K_{1,M}$. Moreover, for $L(t)$, $\Phi_t$ is represented by strictly positive half-ring eigenmatrices $A_t > 0$ across odd cuts and $\tilde A_t > 0$ across even cuts.
- **(5b) Unconditional PR1 (II) and bulk energy density convergence.** Putting $q := P_1 - D^{-1} 1_Y$ and
  $$
  A^{\mathrm{cent}}(t) := A(t) - \frac{1}{4D}(P_1 \otimes 1_Y + 1_Y \otimes P_1) - \left(\frac{\eta}{D} - \frac{1}{4D^2}\right) 1_{Y^2}, \qquad B^{\mathrm{adj}} := 2 T_{\mathrm{even}} - A^{\mathrm{cent}}(0),
  $$
  the pair $(A^{\mathrm{cent}}(t), B^{\mathrm{adj}})$ satisfies [PR10 (R)](../pressure.md) ($S(A^{\mathrm{cent}}(t)) \ge 0$, $S(A^{\mathrm{cent}}(t)) r = 0$, $S(B^{\mathrm{adj}}) = S(B^{\mathrm{adj}})^*$) and reproduces $L(t)$ identically; analogously $(A^{\mathrm{cent}}(\varepsilon_2), 2 T_{\mathcal C} - A^{\mathrm{cent}}(\varepsilon_2))$ reproduces $L_M^{\mathrm{unif}}$ in both pairings. Consequently, **PR1 (II)** holds unconditionally on all $M \in 4\mathbb N$ ($M \ge 8$) for both the 1-site density $-T_{\mathcal C}$ of $L_M^{\mathrm{unif}}$ and the symmetric cell density of $L(t)$, and $|\Lambda_M - M f_\infty| \le K/M$ for fixed $f_\infty, K$.
- **(5c) Uniform short-word faithfulness, finite density (NAF1), and local branching/recoupling output norms (NAF2).** Both $L_M^{\mathrm{unif}}$ and $L(t)$ (with constants uniform in $t \in [-\varepsilon_2, \varepsilon_2]$ and even $N \ge 4$) satisfy the [PR103.3](../branching-turn.md) short-word lower bound:
  $$
  \langle \psi, E\psi\rangle + \delta \ge \big(c_{\mathrm{unif}}\overline{\operatorname{Tr}}_k E\big)^{B_0^k} \qquad (1 \le k \le N,\ 0 \le E \le 1,\ E \in \operatorname{End}(Y_{\mathcal C}^k)), \tag{5.2}
  $$
  where $\delta = \langle \psi, (\Lambda_1 - L)\psi\rangle$, with $B_0 = 4(p+1)$ independent of $t, N, k, E$. Consequently:
  1. **(NAF1)** holds for every nontrivial $\mathcal C$: the vacancy $1$ and every occupied species $b_\sigma$ ($\sigma \in \mathcal I$) have strictly positive uniform density $\ge c_1(\mathcal C) > 0$ on every site on every bounded scaled energy band $D_M \le K$ in every puncture.
  2. **(NAF2)** holds whenever $\mathcal F \ne 0$ (i.e., every $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$): hopping, pair creation/annihilation, trivalent split/fuse branching $Z_j$, and occupied recoupling $S^{-1}(W_{\mathrm{br}}^{(2)})_j$ all have uniformly positive output norm $\ge c_2(\mathcal C) > 0$ on every active link on every bounded scaled band $D_M \le K$ in every puncture.
- **(5d) Non-spectator extensive quadratic bulk branching gain and equilibrium branching density (NAF3).** Assume $\mathcal F \ne 0$ (every nontrivial $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$). For the alternating cell model $L(t) = L_0 + t X_{\mathrm{even}}$ on $M = 2N$ ($N \ge 4$ even), there exists an explicit constant $c_*(\mathcal C) > 0$, independent of $N$ and $t$, such that:
  $$
  \Lambda_1''(t) \ge 2 c_*(\mathcal C) N \quad \forall t \in [-\varepsilon_2, \varepsilon_2], \qquad \Lambda_1(\varepsilon_2) - \Lambda_1(0) \ge c_*(\mathcal C)\varepsilon_2^2 N. \tag{5.3}
  $$
  Since $\Lambda_1(0) = \max\operatorname{spec}_{\text{joint}} L_0$, every unit vector $\psi \in K_{z, 2N}$ in **any** puncture $z \in \operatorname{Irr}(Z(\mathcal C))$ with bounded scaled energy $\langle \psi, D_{z, 2N}(\varepsilon_2)\psi\rangle \le K$ satisfies
  $$
  \frac{1}{N}\langle \psi, X_{\mathrm{even}, z}\psi\rangle \ge c_*(\mathcal C)\varepsilon_2 - \frac{K}{2\varepsilon_2 N^2}. \tag{5.4}
  $$
  Hence **(NAF3)** holds unconditionally on all sufficiently large even $N$ with $c_4(\mathcal C) = \frac{1}{2} c_*(\mathcal C)\varepsilon_2 > 0$. Moreover, by convexity of $\Lambda_1(t_e, t_o) := \max\operatorname{spec}(L_0 + t_e X_{\mathrm{even}} + t_o X_{\mathrm{odd}})$, at least one of the uniform ($+$) or staggered ($-$) all-link branching choices $L_0 + \varepsilon_2(X_{\mathrm{even}} \pm X_{\mathrm{odd}})$ achieves the same extensive bulk gain $\ge c_*(\mathcal C)\varepsilon_2^2 N$.

**Proof (Lamport notation).**

**⟨1⟩1.** Assertion (5a) holds.

**Proof.** For $L_M^{\mathrm{unif}}$, Theorem 4 item 5 verifies all hypotheses of [PR103.1–PR103.2](../branching-turn.md), yielding simplicity and strict joint separation for all $N \ge 3$.

For the alternating model $L(t)$ at even $N \ge 4$ and $|t| \le \varepsilon_2$, cut the $2N$-site ring across the two odd links $(2N-1, 0)$ and $(N-1, N)$ (both odd since $N$ is even!). Both cut links carry $B = T_{\mathrm{even}}$. On the open half $X = Y_{\mathcal C}^N$ (sites $0, \dots, N-1$), the internal links are $(0,1), (1,2), \dots, (N-2, N-1)$, reversing to $(N-2-j, N-1-j)$ which has the same parity as $j$ since $N$ is even. Because $A(t)^\vee = A(t)$ and $B^\vee = B$, the open half-chain $H_{\mathrm{open}}(t)$ is transpose-invariant ($H_{\mathrm{open}}(t)^\vee = H_{\mathrm{open}}(t)$). Thus [PR103.1 step 1–step 3](../branching-turn.md) hold verbatim with cut bond $B$ (since $S(B) > 0$ and $S(E(B)) > 0$ by Theorem 4). In [PR103.1 step 4](../branching-turn.md), the boundary bond at step $j$ ($1 \le j < N$) alternates between $A(t)$ (odd $j$) and $B$ (even $j$); since **both** $S(E(A(t)^\circ))$ and $S(E(B^\circ))$ are invertible by Theorem 4, step 4 iterates through $j = N$ verbatim, proving $A_t > 0$ and [PR103.2](../branching-turn.md) (simple unit ground $\Phi_t$ and strict joint separation). Shifting the cut by one literal site places both cuts on even links $(0,1)$ and $(N, N+1)$ carrying $A(t)$, with the remaining open half $\{1, \dots, N\}$ again palindromic because $N$ is even, and both $S(A(t)) > 0$, $S(E(A(t))) > 0$, $S(E(A(t)^\circ))$ invertible; hence $\Phi_t$ is also represented by a strictly positive half-ring eigenmatrix $\tilde A_t > 0$ across even cuts.

**⟨1⟩2.** Assertion (5b) holds.

**Proof.** Write $W_{\mathrm{nonunit}}(t) := W_{\mathcal C}(t; \varepsilon_2, \eta) - \frac{1}{4} ii^* - \eta 1_{Y^2} \ge 0$, which annihilates $r$ (Theorem 4 ⟨1⟩6). Since $q = P_1 - D^{-1} 1_Y$ satisfies $q^\vee = q$ and $\operatorname{Tr}_Y(q) = 0$, [PR87.1 ⟨1⟩2](../vacancy-chain.md) gives $S(q \otimes q) = v v^* \ge 0$ with $v = (1_Y \otimes q) r \perp r$. Also $S(rr^* - D^{-1} 1_{Y^2}) = 1_{Y^2} - D^{-1} rr^* \ge 0$ annihilates $r$. Expanding $P_1 \otimes P_1 - q \otimes q = D^{-1}(P_1 \otimes 1_Y + 1_Y \otimes P_1) - D^{-2} 1_{Y^2}$ shows that
$$
A^{\mathrm{cent}}(t) = S^{-1}\big(W_{\mathrm{nonunit}}(t)\big) + \frac{1}{4}(q \otimes q) + \eta\big(rr^* - D^{-1} 1_{Y^2}\big)
$$
satisfies $S(A^{\mathrm{cent}}(t)) \ge 0$ and $S(A^{\mathrm{cent}}(t)) r = 0$. Since $A(t) - A^{\mathrm{cent}}(t) = B - A^{\mathrm{cent}}(0)$ is a symmetric sum of identical one-site terms on both endpoints plus a scalar, shifting it from even links to odd links leaves the total periodic sum $L(t) = \sum_{a=0}^{N-1}(A^{\mathrm{cent}}(t)_{2a} + B^{\mathrm{adj}}_{2a+1})$ unchanged and preserves Hermiticity of $S(B^{\mathrm{adj}}) = 2 S(B) - S(A^{\mathrm{cent}}(0))$. Thus $(A^{\mathrm{cent}}(t), B^{\mathrm{adj}})$ satisfies [PR10 (R)](../pressure.md), giving PR1 (II) for its symmetric cell density and $|\Lambda_M - M f_\infty| \le K/M$ by [PR10 T-B](../pressure.md). For $L_M^{\mathrm{unif}}$, both parities of pairing give the same sum $L_M^{\mathrm{unif}}$, so [PR87.1 steps 3–4](../vacancy-chain.md) give PR1 (II) for the literal 1-site density $-T_{\mathcal C}$ on all $M \in 4\mathbb N$ ($M \ge 8$) and $|\Lambda_M - M f_\infty| \le K/M$.

**⟨1⟩3.** Assertion (5c) holds.

**Proof.** For $L_M^{\mathrm{unif}}$, [PR103.3](../branching-turn.md) applies directly with $p \le \sum_{a \in \operatorname{Irr}(\mathcal C)}\dim\operatorname{Hom}(a, Y_{\mathcal C}^2) - 1$.

For $L(t)$ with uniformity across $t \in [-\varepsilon_2, \varepsilon_2]$, note from Theorem 4 ⟨2⟩1–⟨2⟩2 that for every $t \in [-\varepsilon_2, \varepsilon_2]$, $\lambda_{\max}(A(t)) \in [1.112, 1.153]$ while every other eigenvalue of $A(t)$ lies in $[-1.2, 1.021]$; hence $A(t) + 2 \cdot 1_{Y^2} \ge 0.8 \cdot 1_{Y^2} > 0$, and every non-maximal eigenvalue $\mu$ obeys $0 < \frac{\mu + 2}{\lambda_{\max}(A(t)) + 2} \le \frac{3.021}{3.112} < 0.971$. By compactness of $[-\varepsilon_2, \varepsilon_2]$ and continuity of the simple top projection $t \mapsto E(A(t))$, $c_{\min} := \inf_{|t|\le \varepsilon_2}\lambda_{\min}(S(E(A(t)))) > 0$. Fix a single integer $m \ge 1$ such that $D(0.971)^m \le c_{\min}/2$ and define the fixed-degree polynomial $Q_t(x) := \left(\frac{x + 2}{\lambda_{\max}(A(t)) + 2}\right)^m$. Then $\|Q_t(A(t)) - E(A(t))\| \le (0.971)^m$, so by Theorem 4 ⟨1⟩2,
$$
S\big(Q_t(A(t))\big) \ge S\big(E(A(t))\big) - D(0.971)^m 1_{Y^2} \ge \frac{c_{\min}}{2} 1_{Y^2} > 0 \qquad \forall t \in [-\varepsilon_2, \varepsilon_2],
$$
with uniformly bounded polynomial coefficients in $t$ (covering $B = A(0)$ simultaneously). Running [PR103.3 steps 1–5](../branching-turn.md) with $Q_t$ at even cuts and $Q_0$ at odd cuts (using ⟨1⟩1 for both cut parities) establishes (5.2) with $p = m$, $B_0 = 4(m+1)$, and $c_{\mathrm{unif}} > 0$ independent of $t \in [-\varepsilon_2, \varepsilon_2]$ and even $N \ge 4$.

For (NAF1), apply (5.2) at $k = 1$ to $E = P_1$ ($\overline{\operatorname{Tr}}_1 P_1 = D^{-1}$) and $E = P_\sigma$ ($\overline{\operatorname{Tr}}_1 P_\sigma = d_\sigma/D \ge D^{-1}$) with $\delta \le K/(2N) \to 0$. For (NAF2), whenever $\mathcal F \ne 0$, both $W_{\mathrm{br}}^{(1)}$ and $W_{\mathrm{br}}^{(2)}$ are nonzero; since $S^{-1}$ is invertible, $Z = S^{-1}(W_{\mathrm{br}}^{(1)})$ and $R = S^{-1}(W_{\mathrm{br}}^{(2)})$ are nonzero Hermitian elements of $\operatorname{End}(Y_{\mathcal C}^2)$, so $Z^2 \ge \|Z\|^2 Q_Z$ and $R^2 \ge \|R\|^2 Q_R$ for nonzero projections $Q_Z, Q_R \in \operatorname{End}(Y_{\mathcal C}^2)$ of normalized trace $\ge D^{-2}$ (since every simple dimension is $\ge 1$). Applying (5.2) at $k = 2$ (and likewise to the hopping and pair-creation squares) gives uniformly positive local output norms on every bounded scaled band $D_M \le K$ for all large $M$.

**⟨1⟩4.** Assertion (5d) holds.

> **⟨2⟩1.** For every $t \in [-\varepsilon_2, \varepsilon_2]$, even $N \ge 4$, and distinct cell indices $0 \le a \ne b < N$, write $\omega_t(\cdot) := \langle \Phi_t, (\cdot)\Phi_t\rangle$ and $\widetilde Z := Z - \omega_t(Z_0) 1_{Y^2}$. Then $\omega_t(\widetilde Z_{2a} \widetilde Z_{2b}) \ge 0$.
>
> **Proof.** Since $\Phi_t$ is simple and $L(t)$ is invariant under the 2-site cell shift $U^2$, $\omega_t(Z_{2a}) = \omega_t(Z_0)$ for all $a$. Consider the reflection $j \mapsto c - j \pmod{2N}$ with $c := 2(a + b) + 1$. It maps link $(2a, 2a+1)$ to link $(2b, 2b+1)$, preserves link parity (mapping even links to even links and odd links to odd links), and fixes the two opposite cut links $k_1 := (a + b) \bmod N$ and $k_2 := k_1 + N$. Because $N$ is even, $k_2 \equiv k_1 \pmod 2$, so both cut links have the **same parity** (both odd if $a+b$ is odd, both even if $a+b$ is even). Neither $(2a, 2a+1)$ nor $(2b, 2b+1)$ is a cut link, because $2a \equiv a + b \pmod N \iff a \equiv b \pmod N$, excluded by $a \ne b$.
>
> Shift the ring by $k_1 + 1$ so the two halves are $\bar X = Y_{\mathcal C}^N$ and $X = Y_{\mathcal C}^N$ separated by the two same-parity cut links. By ⟨1⟩1, $\Phi_t$ is represented by $(1_{\bar X} \otimes M_t) R_X$ with strictly positive $M_t > 0$ ($M_t = A_t$ if $a+b$ is odd, $M_t = \tilde A_t$ if $a+b$ is even). One of the two links lies in $X$, acting by $F := 1 \otimes \widetilde Z \otimes 1 \in \operatorname{End}(X)$ (left multiplication on $M_t$), and the other is its exact mirror in $\bar X$, acting by $F^\vee$ since $\widetilde Z^\vee = \widetilde Z$ (Theorem 4 item 4). By [A1 (T)](../../annulus-lattice.md), postcomposition by $F^\vee$ on $\bar X$ acts on $M_t$ as right multiplication by $F$. Hence
> $$
> \omega_t(\widetilde Z_{2a} \widetilde Z_{2b}) = \langle M_t, F M_t F\rangle = \operatorname{Tr}_X(M_t F M_t F) = \operatorname{Tr}_X\big((M_t^{1/2} F M_t^{1/2})^2\big) \ge 0.
> $$
>
> **⟨2⟩2.** There exists $c_{\mathrm{var}} > 0$ independent of $t \in [-\varepsilon_2, \varepsilon_2]$ and even $N \ge 4$ such that
> $$
> \|\widetilde X_{\mathrm{even}}\Phi_t\|^2 \ge N\operatorname{Var}_{\omega_t}(Z_0) \ge c_{\mathrm{var}} N, \qquad \widetilde X_{\mathrm{even}} := \sum_{a=0}^{N-1} \widetilde Z_{2a}.
> $$
>
> **Proof.** Since $\mathcal F \ne 0$, $\lambda_+ := \|Z\| > 0$. Let $\Gamma := (P_1 - P_B) \otimes (P_1 - P_B) \in \operatorname{End}(Y_{\mathcal C}^2)$ be two-site occupation parity ($\Gamma = \Gamma^* = \Gamma^{-1}$). As shown in Theorem 4 ⟨2⟩3, $Z = S^{-1}(W_{\mathrm{br}}^{(1)})$ maps even occupation $\leftrightarrow$ odd occupation, so $\Gamma Z \Gamma = -Z$. Thus both $+\lambda_+$ and $-\lambda_+$ are eigenvalues of $Z$, with nonzero orthogonal spectral projections $Q_+ := 1_{\{+\lambda_+\}}(Z)$ and $Q_- := 1_{\{-\lambda_+\}}(Z) = \Gamma Q_+ \Gamma$, each of normalized trace $\ge D^{-2}$. Writing $\mu := \omega_t(Z_0) \in \mathbb R$ and applying (5.2) at $k = 2$, $\delta = 0$ to $Q_\pm$,
> $$
> \operatorname{Var}_{\omega_t}(Z_0) \ge (\lambda_+ - \mu)^2\omega_t(Q_+) + (\lambda_+ + \mu)^2\omega_t(Q_-) \ge 2(\lambda_+^2 + \mu^2)\min\big(\omega_t(Q_+), \omega_t(Q_-)\big) \ge 2\lambda_+^2 (c_{\mathrm{unif}} D^{-2})^{B_0^2} =: c_{\mathrm{var}} > 0.
> $$
> Expanding $\|\widetilde X_{\mathrm{even}}\Phi_t\|^2 = \sum_{a=0}^{N-1}\omega_t(\widetilde Z_{2a}^2) + \sum_{a \ne b}\omega_t(\widetilde Z_{2a}\widetilde Z_{2b})$ and applying ⟨2⟩1 yields $\|\widetilde X_{\mathrm{even}}\Phi_t\|^2 \ge c_{\mathrm{var}} N$.
>
> **⟨2⟩3.** Put $H(t) := \Lambda_1(t) 1 - L_1(t) \ge 0$ on $K_{1, 2N}$. Then
> $$
> \langle \widetilde X_{\mathrm{even}}\Phi_t, H(t)\widetilde X_{\mathrm{even}}\Phi_t\rangle \le 10 M_0 \|Z\|^2 N, \qquad M_0 := \sup_{|t|\le \varepsilon_2}\max(\|A(t)\|, \|B\|) < 2.
> $$
>
> **Proof.** Since $H(t)\Phi_t = 0$ and $\widetilde X_{\mathrm{even}}$ is Hermitian, $\langle \widetilde X_{\mathrm{even}}\Phi_t, H(t)\widetilde X_{\mathrm{even}}\Phi_t\rangle = \frac{1}{2}\langle \Phi_t, [\widetilde X_{\mathrm{even}}, [H(t), \widetilde X_{\mathrm{even}}]]\Phi_t\rangle = -\frac{1}{2}\langle \Phi_t, [X_{\mathrm{even}}, [L(t), X_{\mathrm{even}}]]\Phi_t\rangle$. Expanding $L(t) = \sum_{a=0}^{N-1}(A(t)_{2a} + B_{2a+1})$ and using that the summands $Z_{2a}$ of $X_{\mathrm{even}}$ have pairwise disjoint supports: each $A(t)_{2a}$ overlaps only $Z_{2a}$ (double commutator norm $\le 4\|Z\|^2\|A(t)\|$), and each $B_{2a+1}$ overlaps only $Z_{2a} + Z_{2a+2}$ (double commutator norm $\le 4(2\|Z\|)^2\|B\| = 16\|Z\|^2\|B\|$). Summing over $0 \le a < N$ and dividing by $2$ yields $(2\|A(t)\| + 8\|B\|)\|Z\|^2 N \le 10 M_0 \|Z\|^2 N$, with $M_0 \le \|T_0\| + 0.021 < 2$ by Theorem 4 ⟨2⟩1–⟨2⟩2.
>
> **⟨2⟩QED.** By ⟨1⟩1, $\Lambda_1(t)$ is a simple eigenvalue of the affine Hermitian family $L_1(t) = L_0 + t X_{\mathrm{even}}$ on $[-\varepsilon_2, \varepsilon_2]$, hence real-analytic in $t$ with smooth eigenvector choice $\Phi_t$ satisfying $\langle \Phi_t, \Phi_t'\rangle = 0$. Standard perturbation theory gives $\Lambda_1'(t) = \langle \Phi_t, X_{\mathrm{even}}\Phi_t\rangle$, $H(t)\Phi_t' = \widetilde X_{\mathrm{even}}\Phi_t$, and $\Lambda_1''(t) = 2\langle \widetilde X_{\mathrm{even}}\Phi_t, H(t)^{-1}\widetilde X_{\mathrm{even}}\Phi_t\rangle$ (pseudoinverse on $\Phi_t^\perp$, where $H(t) > 0$). By Cauchy–Schwarz on $H(t)|_{\Phi_t^\perp}$ together with ⟨2⟩2–⟨2⟩3,
> $$
> \Lambda_1''(t) \ge 2\frac{\|\widetilde X_{\mathrm{even}}\Phi_t\|^4}{\langle \widetilde X_{\mathrm{even}}\Phi_t, H(t)\widetilde X_{\mathrm{even}}\Phi_t\rangle} \ge \frac{2 c_{\mathrm{var}}^2}{10 M_0 \|Z\|^2} N =: 2 c_*(\mathcal C) N \qquad \forall t \in [-\varepsilon_2, \varepsilon_2].
> $$
> The global occupation-parity unitary $U_{\mathrm{par}} := \bigotimes_{j=0}^{2N-1}(P_1 - P_B)$ commutes with $L_0$ (all terms of $T_{\mathrm{even}}$ preserve two-site occupation parity) and anticommutes with $X_{\mathrm{even}}$ (every $Z_{2a}$ flips occupation parity), so $U_{\mathrm{par}} L(t) U_{\mathrm{par}} = L(-t)$ and $\Lambda_1(-t) = \Lambda_1(t)$, forcing $\Lambda_1'(0) = 0$. Integrating $\Lambda_1''(s) \ge 2 c_*(\mathcal C) N$ twice from $0$ to $\varepsilon_2$ gives (5.3).
>
> By ⟨1⟩1 at $t = 0$, $\Lambda_1(0) = \max\operatorname{spec}_{\text{joint}} L_0$. For any unit vector $\psi \in K_{z, 2N}$ with $\langle \psi, D_{z, 2N}(\varepsilon_2)\psi\rangle \le K$,
> $$
> \Lambda_1(\varepsilon_2) - \frac{K}{2N} \le \langle \psi, L_z(\varepsilon_2)\psi\rangle = \langle \psi, L_{z,0}\psi\rangle + \varepsilon_2\langle \psi, X_{\mathrm{even},z}\psi\rangle \le \Lambda_1(0) + \varepsilon_2\langle \psi, X_{\mathrm{even},z}\psi\rangle.
> $$
> Rearranging and applying (5.3) gives (5.4). Finally, $\Lambda_1(t_e, t_o) := \max\operatorname{spec}(L_0 + t_e X_{\mathrm{even}} + t_o X_{\mathrm{odd}})$ is convex in $(t_e, t_o)$, so $\frac{1}{2}(\Lambda_1(\varepsilon_2, \varepsilon_2) + \Lambda_1(\varepsilon_2, -\varepsilon_2)) \ge \Lambda_1(\varepsilon_2, 0) \ge \Lambda_1(0) + c_*(\mathcal C)\varepsilon_2^2 N$, giving the uniform-or-staggered corollary.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩4 prove Theorem 5. $\blacksquare$

---

## 5. All-Category Charged-Coupon Cost Lower Bound and Half-Ring Height-Correlation Rate Test

We now generalize [PR106](../local-branch-cost.md) and [PR102](../branching-bond.md)/[PR105](../branching-order.md)/[PR107](../branching-stability.md) from Haagerup $1 \oplus \rho$ to our canonical turned branching-clock bond $T_{\mathcal C} = T_{\mathcal C}(\varepsilon_2; \varepsilon_2, \eta)$ for **every** nontrivial unitary fusion category $\mathcal C$, with **no reality assumption on the associator** and **no category-specific crossing table**.

**Theorem 6 (Universal Single-Coupon Cost Lower Bound and Half-Ring Height-Correlation Necessary Rate — *proposed pending independent review*).**

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category ($\mathcal D > 1$), and take the 1-site translation-invariant bond $T_{\mathcal C} := T_{\mathcal C}(\varepsilon_2; \varepsilon_2, \eta)$ of Theorem 4 on $Y_{\mathcal C}$ at $M = 2N$ literal sites ($N \ge 5$, and $N \ge 6$ even in (6b)), with simple unit ground $\Omega \in K_{1,M}$, state $\omega(\cdot) = \langle \Omega, (\cdot)\Omega\rangle$, unit top $\Lambda_1$, $D_{z,M} = M(\Lambda_1 - L_{z,M})$, and $B_0 = 4(p+1)$ from Theorem 5(c).
- For **(6a)**, let $z \in \operatorname{Irr}(Z(\mathcal C)) \setminus \{1\}$ be any nonunit simple central label, $Z = Fz$, and for $0 \le k \le N-2$ and any coupon $s : Y_{\mathcal C}^k Z \to Y_{\mathcal C}^k$ put $v(s) := (1_{Y^{M-k}} \otimes s)(\Omega \otimes 1_Z) \in K_{z,M}$.
- For **(6b)**, let $A : \operatorname{Irr}(\mathcal C) \to \mathbb R$ be **any** real zero-mean, unit-norm height multiplier with respect to the Plancherel weights $d_a^2 / \mathcal D$:
  $$
  \sum_{a \in \operatorname{Irr}(\mathcal C)} \frac{d_a^2}{\mathcal D} A(a) = 0, \qquad \sum_{a \in \operatorname{Irr}(\mathcal C)} \frac{d_a^2}{\mathcal D} A(a)^2 = 1
  $$
  (for example, the canonical choice $A(1) = \sqrt{\mathcal D - 1}$ and $A(a) = -1/\sqrt{\mathcal D - 1}$ for all $a \ne 1$, which exists for every nontrivial $\mathcal C$). Let $A_j$ ($0 \le j < M$) act on the closed-path ring $K_M^{\mathrm{cl}} = \bigoplus_{a \in \operatorname{Irr}(\mathcal C)} \operatorname{Hom}(a, a Y_{\mathcal C}^M)$ of [L3 §2](../../tube-paths.md) by multiplying the simple height at gap $j$ by $A(a)$. Define
  $$
  Q_j^{(A)} := \omega(A_0 A_j), \qquad p_k^{(A)} := \frac{1}{M}\sum_{j=0}^{M-1} e^{-ikj} Q_j^{(A)}, \qquad \chi_A := \max_k p_k^{(A)}, \qquad R_M^{(A)} := Q_N^{(A)} = \omega(A_0 A_N),
  $$
  and the lowest nonunit closed-height scaled energy
  $$
  g_{\mathrm{ch}} := \min_{\substack{w \in \operatorname{Irr}(Z(\mathcal C)) \setminus \{1\} \\ \operatorname{Hom}(1, Fw) \ne 0}} \min\operatorname{spec} D_{w,M} > 0.
  $$

**Output (Theorem 6).**
- **(6a) Single-coupon cost lower bound.** There is a constant $C_{\mathcal C} > 0$ depending only on $\mathcal C$ (independent of $N, k, z, s$) such that for every nonunit simple $z \in \operatorname{Irr}(Z(\mathcal C))$, every $0 \le k \le N-2$, and every nonzero coupon $s : Y_{\mathcal C}^k Fz \to Y_{\mathcal C}^k$, the vector $v(s)$ is nonzero and
  $$
  \frac{\langle v(s), (\Lambda_1 - L_{z,M}) v(s)\rangle}{\|v(s)\|^2} \ge \exp(-C_{\mathcal C} B_0^k). \tag{6.1}
  $$
  In particular, bounded scaled mean energy $O(1/M)$ for a single coupon requires $k \ge \frac{\log\log M}{\log B_0} - O(1)$.
- **(6b) Universal half-ring height-correlation necessary rate.** The set $\{w \ne 1 : \operatorname{Hom}(1, Fw) \ne 0\}$ is nonempty. For every real zero-mean unit-norm $A$ and every even $N \ge 6$:
  1. The Hankel matrix $(Q_{r+s}^{(A)})_{0 \le r, s \le N}$ is strictly positive definite, $\chi_A = \max\{p_0^{(A)}, p_\pi^{(A)}\}$, $0 < R_M^{(A)} \le Q_2^{(A)}$, and
     $$
     \frac{R_M^{(A)}}{2} \le \chi_A \le \frac{1}{N} + \frac{1 - R_M^{(A)}}{\log(1/R_M^{(A)})}. \tag{6.2}
     $$
  2. There is a constant $C_{\mathcal C, A} > 0$ independent of $M$ such that
     $$
     0 < g_{\mathrm{ch}} \le \frac{C_{\mathcal C, A}}{R_M^{(A)}\log(2 + M R_M^{(A)})}. \tag{6.3}
     $$
  Consequently, a uniformly positive scaled joint gap necessitates $R_M^{(A)} = O(1/\log M)$ for **every** zero-mean height multiplier $A$; conversely, a lower bound $R_M^{(A)} \ge c'/\log M$ for some $A$ yields an $O(1)$ scaled upper energy bound $g_{\mathrm{ch}} \le C'$ in at least one nonunit puncture $w \ne 1$ with $\operatorname{Hom}(1, Fw) \ne 0$. (As in [PR105](../branching-order.md), $R_M^{(A)} = O(1/\log M)$ is necessary only, not sufficient, for a uniform scaled gap.)

*(Remark: For the alternating cell model $(A(\varepsilon_2), B)$ of §4, the same proofs hold with 2-site cell padding in (6a) and even-gap correlations in (6b).)*

**Proof (Lamport notation).**

**⟨1⟩1.** Assertion (6a) holds.

**Proof.** Repeat [PR106 steps 1–4 and QED](../local-branch-cost.md) verbatim, replacing $28$ by $B_0 = 4(p+1)$ and replacing $b$ by an arbitrary nonunit simple $z \in \operatorname{Irr}(Z(\mathcal C))$. The four finite-size inputs of [PR106](../local-branch-cost.md) are supplied uniformly by Theorems 4 and 5:
1. Renormalizing the positive effect to norm $1$ at each step of Theorem 5(c) gives $\omega(E) \ge \exp(-C_0 B_0^j)$ for every norm-$1$ positive $E \in \operatorname{End}(Y_{\mathcal C}^j)$ ($1 \le j \le N$), exactly as in PR106 step 1.
2. Since $\Omega$ is a simple 1-site shift eigenvector (Theorem 5(a)), $(L_{z,M} - \Lambda_1) v(s) = v(B_k s)$ up to shift and phase for $B_k s := H_{k+2} P_k s - P_k s(H_{k+2} \otimes 1_Z)$ with $P_k s = (1_Y \otimes s \otimes 1_Y)(1_{Y^{k+1}} \otimes e_Y^*)$ (PR106 step 2).
3. Because $S(E(T_{\mathcal C}^\circ))$ is invertible (Theorem 4 item 5), PR106 step 3 ⟨2⟩1 gives $\|V - 1_Y \otimes D^{-1}\operatorname{ptr}^L_Y V\| \le C_3\|B_k s\|$ for $P_k s = 1_Y \otimes V$. At $k = 0$: if $\operatorname{Hom}(Z, 1) = 0$ then $B_0$ is vacuously injective; if $\operatorname{Hom}(Z, 1) \ne 0$ and $B_0 s = 0$, then $(s \otimes 1_Y) e_Y^* = 1_Y \otimes g$, compressing the first leg to the unit summand $1 \subset Y_{\mathcal C}$ gives $g = s$, so $(1_Y \otimes s) e_Y = s \otimes 1_Y$. Because $Y_{\mathcal C}$ contains every simple of $\mathcal C$ in one cell, naturality on direct summands shows $s \in \operatorname{Hom}_{Z(\mathcal C)}(z, 1) = 0$ (since $z \ne 1$ is simple). Thus $B_0$ is injective, and the recurrence of PR106 step 3 QED yields $\|B_k s\| \ge e^{-C_2(k+1)\log(k+2)}\|s\|$ for all $0 \le k \le N - 2$.
4. PR106 step 4 and spectral Hölder ($\|H v(s)\|^3 \le \langle v(s), H v(s)\rangle\|H^2 v(s)\|$ for $H = \Lambda_1 - L_{z,M} \ge 0$) yield (6.1), taking $C_{\mathcal C}$ to be the maximum over the finitely many simple $z \in \operatorname{Irr}(Z(\mathcal C)) \setminus \{1\}$.

**⟨1⟩2.** Under the unitary $\Psi : \bigoplus_w K_{w,M} \otimes M_w^1 \to K_M^{\mathrm{cl}}$ of [L3 §2 item 1](../../tube-paths.md), $v_j := A_j \Psi(\Omega \otimes 1)$ is a unit vector lying entirely in $\mathcal H_{\mathrm{ch}} := \bigoplus_{w \ne 1, \operatorname{Hom}(1, Fw) \ne 0} K_{w,M} \otimes M_w^1$. In particular $\{w \ne 1 : \operatorname{Hom}(1, Fw) \ne 0\} \ne \emptyset$, and in any ONB $\{\psi_{w,\alpha}\}$ of $M_w^1$ (in the L3 metric $d_w^{-1}\operatorname{Tr}_1(\psi^*\psi')$), the $(w, \alpha)$-component of $\Psi^* v_0$ is a single $k = 0$ coupon $v_0^{(w,\alpha)} = \Omega \circ s_{w,\alpha} = v(s_{w,\alpha}) \in K_{w,M}$ for a fixed $s_{w,\alpha} : Fw \to 1$.

**Proof.** On the $a$-summand of $K_M^{\mathrm{cl}}$, $\Psi(\Omega \otimes 1)_a = \sqrt{d_a/\mathcal D}\,(1_a \otimes \Omega)$. Hence
$$
\|v_0\|^2 = \sum_a \frac{d_a}{\mathcal D} A(a)^2 \operatorname{Tr}_a(1_a \otimes \Omega^*\Omega) = \sum_a \frac{d_a^2}{\mathcal D} A(a)^2 = 1,
$$
and for any $f \in K_{1,M}$, $\langle \Psi(f \otimes 1), v_0\rangle = \big(\sum_a \frac{d_a^2}{\mathcal D} A(a)\big)\langle f, \Omega\rangle = 0$. By shift invariance of $\Psi$ ([L3 item 3](../../tube-paths.md)) and $\Omega$, every $v_j$ is a unit vector in $\mathcal H_{\mathrm{ch}}$ (forcing $\mathcal H_{\mathrm{ch}} \ne 0$). For any $w \ne 1$, $k \in K_{w,M}$, and $\psi \in M_w^1$, [L3 item 1](../../tube-paths.md) and [A1 (P)](../../annulus-lattice.md) give
$$
\langle \Psi(k \otimes \psi), v_0\rangle = \sum_{a \in \operatorname{Irr}(\mathcal C)} \frac{d_a}{\mathcal D} A(a)\operatorname{Tr}_a\big((\psi^* \otimes 1_a) e_a^*(1_a \otimes k^*\Omega)\big) = \operatorname{Tr}_1\big(\psi^* M_A^{(w)}(k^*\Omega)\big),
$$
where $M_A^{(w)} \in \operatorname{End}(\operatorname{Hom}(1, Fw))$ is the linear map $M_A^{(w)}(\phi) := \sum_a \frac{d_a}{\mathcal D} A(a)\operatorname{ptr}^R_a(e_a^*(1_a \otimes \phi))$. Writing $(M_A^{(w)*}\psi)^* : Fw \to 1$ for the adjoint of $M_A^{(w)*}\psi \in \operatorname{Hom}(1, Fw)$ (with adjoint taken in the plain $\operatorname{Tr}_1(\cdot^*\cdot)$ metric on $\operatorname{Hom}(1, Fw)$), cyclicity of trace yields
$$
\langle \Psi(k \otimes \psi), v_0\rangle = \operatorname{Tr}_1\big((M_A^{(w)*}\psi)^* k^* \Omega\big) = \operatorname{Tr}_{Fw}\big(k^*(\Omega \circ (M_A^{(w)*}\psi)^*)\big) = \langle k, v((M_A^{(w)*}\psi)^*)\rangle_{K_{w,M}}.
$$
Setting $s_{w,\alpha} := (M_A^{(w)*}\psi_{w,\alpha})^* : Fw \to 1$ gives $v_0^{(w,\alpha)} = v(s_{w,\alpha})$.

**⟨1⟩3.** Part 1 of (6b) holds.

**Proof.** Because $A_0$ and $A_j$ are commuting self-adjoint operators, $Q_j^{(A)} = \omega(A_0 A_j)$ is real, $Q_0^{(A)} = Q_M^{(A)} = 1$, and shift invariance of $\Omega$ gives $Q_{M-j}^{(A)} = Q_j^{(A)}$. By Theorem 5(a), $\Omega = (1_{\bar X} \otimes A_{\mathrm{mat}}) R_X$ with $A_{\mathrm{mat}} > 0$ on $X = Y_{\mathcal C}^N$. By [PR105.1 steps 1–3](../branching-order.md) (which use only [L3](../../tube-paths.md), [A1 (P), (T)](../../annulus-lattice.md), and the symmetric cup $r$), $Q_{r+s}^{(A)} = \sum_a \frac{d_a}{\mathcal D}\operatorname{Tr}(B_a H_r(a) B_a H_s(a))$ with $B_a = 1_a \otimes A_{\mathrm{mat}}^\vee > 0$, where $H_r(a)$ multiplies the simple total of $a Y_{\mathcal C}^r$ by $A$.

To see strict positivity of this Gram matrix without assuming $A(1) \ne 0$: since $A$ is nonzero and zero-mean, pick $a_0 \in \operatorname{Irr}(\mathcal C)$ with $A(a_0) \ne 0$ and $a_1 \in \operatorname{Irr}(\mathcal C)$ with $A(a_1) \ne A(a_0)$. Choose a simple summand $c$ of $\bar a_0 \otimes a_1$, so $\operatorname{Hom}(a_1, a_0 \otimes c) \ne 0$; because $Y_{\mathcal C}$ contains every simple in one cell, $c \subset Y_{\mathcal C}$. On $a_0 \otimes Y_{\mathcal C}^N$, test $H_0(a_0), \dots, H_N(a_0)$ on the all-vacancy path (constant height $a_0$, values $A(a_0)$ for all $r$) and the $N$ single-particle paths placing $c$ at site $j$ fused via $a_0 \otimes c \to a_1$ and $1$ elsewhere (height $a_0$ for $r < j$ and $a_1$ for $r \ge j$). The resulting $(N+1) \times (N+1)$ evaluation matrix is triangular after subtracting row $0$, with determinant $A(a_0)(A(a_1) - A(a_0))^N \ne 0$. Hence $H_0(a_0), \dots, H_N(a_0)$ are linearly independent and $(Q_{r+s}^{(A)})_{0 \le r,s \le N}$ is strictly positive definite.

By [PR105.1 step 4 and QED](../branching-order.md), $\chi_A = \max\{p_0^{(A)}, p_\pi^{(A)}\}$ and $p_0^{(A)} + p_\pi^{(A)} = \frac{1}{N}\sum_{j=0}^{N-1} Q_{2j}^{(A)}$. By [PR105.2 step 1 and step 3](../branching-order.md), $a_j := Q_{2j}^{(A)}$ is strictly positive, log-convex, and symmetric about $N/2$, giving $0 < R_M^{(A)} \le Q_2^{(A)}$ and (6.2).

**⟨1⟩4.** Put $u_k := M^{-1}\sum_{j=0}^{M-1} e^{-ikj} v_j$, $\mu_k(S) := \|1_S(D) u_k\|^2$, and the symmetrized spectral measure $\bar\mu_k := \frac{1}{2}(\mu_k + \mu_{-k})$ (where $D = M(\Lambda_1 - L^{\mathrm{cl}})$ on $K_M^{\mathrm{cl}}$). Then $\bar\mu_k$ is supported on $[g_{\mathrm{ch}}, \infty)$, has total mass $p_k^{(A)}$, and has $k$-independent first moment
$$
\int \lambda\,d\bar\mu_k(\lambda) = c_A := \langle v_0, (\Lambda_1 - L^{\mathrm{cl}}) v_0\rangle, \qquad 0 < e^{-C_{\mathcal C}} \le c_A \le 2\|A\|_\infty^2 \|T_{\mathcal C}\|. \tag{6.4}
$$

**Proof.** By ⟨1⟩2 and [L3 item 4](../../tube-paths.md), $v_j \in \mathcal H_{\mathrm{ch}}$, so every $\mu_k$ and $\bar\mu_k$ is supported on $[g_{\mathrm{ch}}, \infty)$ (with $g_{\mathrm{ch}} > 0$ by Theorem 5(a)). Since $Q_j^{(A)} = Q_{M-j}^{(A)} \in \mathbb R$, $p_k^{(A)} = p_{-k}^{(A)}$, so $\int d\bar\mu_k = p_k^{(A)}$. By shift invariance of $D$ and $\Omega$,
$$
\int \lambda\,d\bar\mu_k(\lambda) = \frac{1}{2}\big(\langle u_k, D u_k\rangle + \langle u_{-k}, D u_{-k}\rangle\big) = \frac{1}{M}\sum_{j=0}^{M-1} \cos(kj)\langle v_0, D v_j\rangle = \frac{1}{M}\sum_{j=0}^{M-1}\cos(kj)\operatorname{Re}\langle v_0, D v_j\rangle.
$$
For $j \ne 0$, since $D\Omega = 0$ and only the bond $T_j$ crossing gap $j$ fails to commute with $A_j$, we have $D A_j \Omega = -M[T_j, A_j]\Omega$. Because $A_0$ commutes with both $T_j$ and $A_j$ when $j \ne 0$, the operator $A_0[T_j, A_j]$ is **skew-adjoint**, so $\langle v_0, D v_j\rangle = -M\langle \Omega, A_0[T_j, A_j]\Omega\rangle \in i\mathbb R$, hence $\operatorname{Re}\langle v_0, D v_j\rangle = 0$ for all $j \ne 0$ (with no real-gauge assumption on $\mathcal C$!). Thus only $j = 0$ survives, giving $\int \lambda\,d\bar\mu_k(\lambda) = M^{-1}\langle v_0, D v_0\rangle = \langle v_0, (\Lambda_1 - L^{\mathrm{cl}}) v_0\rangle = c_A$.

For the upper bound, $c_A = \langle \Omega, A_0(\Lambda_1 - L^{\mathrm{cl}}) A_0\Omega\rangle = \frac{1}{2}\langle \Omega, [A_0, [L^{\mathrm{cl}}, A_0]]\Omega\rangle = \frac{1}{2}\langle \Omega, [A_0, [T_0, A_0]]\Omega\rangle \le 2\|A\|_\infty^2\|T_{\mathcal C}\|$. For the lower bound, decompose $v_0$ via ⟨1⟩2 and [L3 item 4](../../tube-paths.md) and apply (6.1) at $k = 0$ to each nonzero component $v(s_{w,\alpha})$:
$$
c_A = \sum_{w \ne 1}\sum_\alpha \langle v(s_{w,\alpha}), (\Lambda_1 - L_{w,M}) v(s_{w,\alpha})\rangle \ge e^{-C_{\mathcal C}}\sum_{w \ne 1, \alpha}\|v(s_{w,\alpha})\|^2 = e^{-C_{\mathcal C}}\|v_0\|^2 = e^{-C_{\mathcal C}} > 0.
$$

**⟨1⟩QED.** Define the symmetrized commutator average
$$
\tilde F_j(T_*) := \frac{i}{4 T_*^2}\int_0^{T_*}\big(\omega([A_j(t), A_0]) + \omega([A_{-j}(t), A_0])\big)\,dt \qquad (A_j(t) = e^{itD} A_j e^{-itD}).
$$
Expanding $\omega(A_j(t) A_0) = \sum_k e^{ikj}\int e^{-it\lambda}\,d\mu_k(\lambda)$ and $\omega(A_0 A_j(t)) = \sum_k e^{ikj}\int e^{it\lambda}\,d\mu_{-k}(\lambda)$ yields
$$
\tilde F_j(T_*) = \sum_k e^{ikj}\int \frac{1 - \cos(T_*\lambda)}{T_*^2 \lambda}\,d\bar\mu_k(\lambda),
$$
again with no real-gauge assumption. Because $T_{\mathcal C}$ is range-$2$ in the closed-path basis (leaving exterior heights fixed) and $A_j$ acts only on gap $j$, the finite-speed Lieb–Robinson bound of [L83.2 steps 1–2](../../local-time-limit.md) applies identically to [PR102.3 steps 2–4](../branching-bond.md), giving uniformly in $k$ and $1 \le K \le M$:
$$
\int_{[0, K]} \lambda\,d\bar\mu_k(\lambda) \le \frac{C'}{1 + \log(M/K)}.
$$
Taking $k_* \in \{0, \pi\}$ attaining $\chi_A = \max_k p_k^{(A)}$ and $K := \max\{1, 2 c_A / \chi_A\}$, Markov's inequality on (6.4) gives $\bar\mu_{k_*}([0, K]) \ge \chi_A/2$. When $K \le M$, $g_{\mathrm{ch}}\chi_A/2 \le C'/(1 + \log(M/K)) \le C''/\log(2 + M\chi_A)$ using the uniform bounds $0 < e^{-C_{\mathcal C}} \le c_A \le 2\|A\|_\infty^2\|T_{\mathcal C}\|$ in (6.4); when $K > M$, $M\chi_A < 2 c_A$ and the bare Rayleigh bound $g_{\mathrm{ch}} \le c_A/\chi_A$ gives the same inequality. Substituting $\chi_A \ge R_M^{(A)}/2$ from (6.2) establishes (6.3), completing Theorem 6. $\blacksquare$

---

## 6. Exact Reduction to the Remaining Open Step and Assessment of the Criticality Wall

### 6.1 Exact Reduction via PR68

By Theorem 5(b), our 1-cell translation-invariant alternating branching-clock construction $(Y_{\mathrm{cell}} = Y_{\mathcal C}^{\otimes 2},\ A^{\mathrm{cent}}(\varepsilon_2),\ B^{\mathrm{adj}})$ lies inside the reflection class [PR10 (R)](../pressure.md) for **every** nontrivial unitary fusion category $\mathcal C$, has strictly positive turned operators on both bond parities, obeys unconditional [PR1 (II)](../principle.md), and satisfies the non-spectator active-fusion criteria **(NAF1)–(NAF3)** (Theorem 5(c)–(d)).

By the reviewed equivalence theorem [PR68.1](../neutral-reconstruction.md) (and its two-temperature condensation [PR68.2](../neutral-reconstruction.md)), passing all four PR1 conditions—and thereby proving [PR0](../principle.md#6-the-direct-reconstruction-conjecture) with full physical recovery of the conformal nets $(A, B)$, index $[B(I):\pi A(I)] = \mathcal D$, $\mu_A = \mathcal D^2$, $\mu_B = 1$, DHR category $Z(\mathcal C)$, and oriented recovery of $\mathcal C$—is **strictly equivalent** to establishing the following four unit-ring estimates on $K_{1,N}$ (for all sufficiently large even cell counts $N$):

1. **Unit heat purity (U):** $\liminf_{N\to\infty} \frac{Z_N(2b_+)}{Z_N(b_+)^2} > \frac{1}{2}$ for some fixed $b_+ > 0$ (which enforces a **uniform** $1/N$ scaled unit gap and joint log-heat growth $\le C/s$).
2. **Local preparation (S) or half-turn (H):** Shrinking-window thermal-to-vacuum convergence $|\omega_{N,b}(Q) - \omega_N(Q)| \to 0$, or uniform half-turn projection variance $\omega_{N,b}(P(1 - \alpha_N(P))) \ge c_\delta > 0$, or combined with (U) in the single two-temperature test [PR68.2 (T)](../neutral-reconstruction.md).
3. **Two-window charged-order entropy (O):** $\limsup_{N\to\infty} f_N(I) < \log 2$ for some fixed separated window pair $I = (I_1, I_2)$ (which rules out a vanishing nonunit gap and forces uniform survival of every puncture via [PR58.1](../order-gap.md) and [PR59.3](../order-quantization.md)).
4. **Static three-harmonic one-speed response (V):** $F_N \to 0$, $\liminf_N J_N > 0$, and $\limsup_{N,N'\to\infty}[(A_N + A_{N'})(Q_N + Q_{N'}) - (J_N + J_{N'})^2] \le 0$ (which rules out unequal speeds as in [PR14](../families.md), fixes one common velocity $v = \frac{1}{3}\lim_N\sqrt{J_N/Q_N} > 0$, and guarantees a nonvanishing Virasoro central charge).

### 6.2 Why the Remaining Gap Is Genuinely Hard (and Why Finite-Size Turn Positivity Cannot Cross It Alone)

We record explicitly why none of the finite-size mechanisms proved in Theorems 4–6 suffices by itself to establish **(U), (S)/(H), (O), (V)**, and why a genuine proof of Conjecture C-TBC / PR0 remains open:

1. **Strictness at finite size does not imply a uniform $1/N$ gap or criticality.** As already proved in [PR103.4 step 5](../branching-turn.md) (and [PR101](../unbranched-mobile.md)), an unbranched mobile control bond $T_{\mathrm{u}}$ passes all three PR103 (1) tests and has strict finite-size joint separation yet **fails** the uniform scaled joint gap on Haagerup $\mathcal H_3$. Similarly, [PR66](../massive-certificate.md) shows that generic points in the positive-turn cone [PR10 (R)](../pressure.md) are **massive** (gapped in unscaled units, with $\Lambda_N - L_{z,N} \ge m_0 > 0$ or exponentially narrow symmetry-broken/coexistence bands violating (O) or (S), as in [PR15](../coexistence.md) and [PR90–PR91](../large-loop-bound.md)). Even our explicit bond $T_{\mathcal C}(\varepsilon_2; \varepsilon_2, \eta)$ at the arbitrary small perturbation $\varepsilon_2 = \eta = (200D)^{-1}$ has **no mechanism forcing it onto a critical manifold** rather than into a gapped or first-order phase!
2. **Tuning a fixed generic categorical coupling to criticality without an integrable/free-fermion seed.** Every category currently proven to satisfy PR0 in the repository—the group-theoretical categories in [PR69](../group-theoretical.md), the Ising/graded-transfer families in [PR77](../fluctuating-length.md), [PR80](../graded-transfer.md), [PR86](../ty-transfer.md), and the ADE/cup models under [R63](../../uniform-conformal.md)—relies on either free-fermion Gaussianity ([PR65](../free-preparation.md), [PR78](../length-controls.md)) or Yang–Baxter integrability. By [PR70](../closure-limits.md), all six categorical closure moves from weakly integral, Fibonacci, half-$E_8$, and standard ADE seeds are provably blocked by global-dimension fields from reaching Haagerup $\mathcal H_3$, Asaeda–Haagerup, $2221$, or Extended Haagerup.
3. **Why a non-integrable critical selection principle is missing.** A complete analytic proof of PR0 for all unitary fusion categories must solve two intertwined problems that remain open:
   - *(Selection / Criticality)* Find a finite categorical rule—or a variational/renormalization fixed-point principle such as the proposed *small implies near* refinement-complex programme ([PR95](../refinement-energy.md), [PR99](../detail-charge.md), [PR108–PR110](../refinement-complex.md))—that canonically locates a **critical** (scale-invariant, gapless $1/N$, non-coexistence) bond inside the frustrated positive-turn branching cone for every $\mathcal C$, where [PR99](../detail-charge.md) already shows that non-trivial cut-crossing charge-mixing refinement gates are forced.
   - *(Analytic Certification)* Prove uniform $1/N$ scaling **(U)**, physical-arc preparation **(S)/(H)** (bridging from the $O(\log\log N)$ scale of Theorem 5(c) / [PR103.3](../branching-turn.md) to fixed positive angular fractions $\epsilon N$), absence of symmetry-breaking order **(O)** ($f_N(I) < \log 2$), and one-speed relativistic dispersion **(V)**—none of which follows from the necessary rate $R_M^{(A)} = O(1/\log M)$ of Theorem 6(b) alone.

### 6.3 Conclusion

The literal clock-coherence mechanism ($\Phi_n(h) = 0$, or even $\Phi_n(h) = o(1/n)$) **cannot** produce intrinsic conformal dynamics for any nontrivial unitary fusion category (Theorem 1). Neither can sublinearly many conserved marks (Theorem 2), transparent transport, pure finite-density hopping, or commuting Q-system branching (Theorem 3). Redesigning the mechanism into a **frustrated, strictly positive turned branching-clock bond** $(Y_{\mathcal C}, T_{\mathcal C})$ overcomes every one of these universal obstructions across **all** nontrivial unitary fusion categories—achieving explicit universal positive-turn certification (Theorem 4), strict finite-size joint separation, unconditional PR1 (II), finite density of all species, and rigorous extensive non-spectator branching gain (Theorem 5), as well as universal charged-coupon lower bounds and half-ring correlation rate tests (Theorem 6)—while exposing the exact unsolved analytic wall separating finite-size positive-turn branching from PR0: proving existence and unit-ring criticality (**U, S/H, O, V** of [PR68.1](../neutral-reconstruction.md)) for a fixed non-integrable branching interaction across all unitary fusion categories.
