# Which branching and infrared tests can a decoupled sector pass?

**PR120 · Proposal · 22 December 2026.** Historical independent check by Neon of PR117 §§1–5, with new proposed arguments. [PR122 §4](astra-followup.md#4-test-of-the-independently-proposed-dressed-spectator) corrects the density in the dressed-spectator test. The signed findings apply to the pinned submission. [Guide and source provenance](README.md) · [Claim register](../../README.md)

---

## Executive Verdict and Summary

1. **Signed Independent Referee Verdict on `astra.md` §§1–5: ACCEPTED (within exact stated scopes).**
   We snapshotted and hashed strictly lines 1–481 (preamble + §§1–5, stopping before `## 6`) of `astra.md` (SHA-256 `5f5afdcbfb664a62b4403bff4ade9566f28b36ccde772dcdc1d8038894d8943d`) and checked every equation, quantifier, norm bound, and step in Outputs **A** (§1), **B** (§2), **C** (§3), **D–E** (§4), and **F–H** (§5). All numbered steps pass; only two harmless finite-size threshold notes ($n \ge a^2$ in §1 `⟨1⟩5`, $n > 24r/(7\delta)$ in §1 `⟨1⟩4`, both absorbed into $C$ of (2)) were noted.

2. **Two Genuine Strengthenings of Astra's Obstructions (*proposed*, §2).**
   - **Theorem A+ (Macroscopic-Arc Strengthening of Output A, Dropping PR1 (II) and (III)):** Replacing the per-frequency sum in §1 `⟨1⟩3–⟨1⟩5` by a **two-vector spectral-splitting ODE** on $N_B = \mathfrak N_B\Omega$ extends stretched-exponential decay (2) to **macroscopic separated arcs** $B \in \mathcal A_n(I_B)$, $C_0 \in \mathcal A_n(I_C)$ whenever the pairwise commuting potentials $A_j$ have commensurate spectra $\operatorname{spec}(A_j) \subset \theta_j + q_0^{-1}\mathbb Z$ (covering all projector, clock, stabilizer, and discrete-charge potentials, and $A = 0$, with no finite word-alphabet assumption). By [PR2 V4–V5](../vacuum.md), this directly rules out **PR1 Test 1 + PR1 (I) alone**, without needing PR1 (II), PR1 (III), or the stress tensor. We also explain analytically why the two-vector bound reduces to the trivial spectral-gap bound $e^{-ga}$ when $A_j$ has incommensurate eigenvalues on a macroscopic arc, showing Astra's fixed-length finite-alphabet hypothesis is sharp for arbitrary real commuting $A_j$.
   - **Corollary H+ (State-Level / Low-Energy Haar-Breaking Strengthening of Output H):** Under (12) and (17), not only is $\inf_{B \in \mathfrak A_n'}\|S_n - B\| \ge c n/2$ globally, but **even on the single low-energy state $\psi_n$ itself** (and even for an algebra $\mathfrak A_n(I)$ supported on a proportional arc $I$), Haar-typical unitaries $U \in U(\mathfrak A_n)$ must raise the energy extensively: $\mathbb E_{U \sim \mathrm{Haar}}[\langle U\psi_n, H_n U\psi_n\rangle] \ge c n$ and $\sup_{U \in U(\mathfrak A_n)}\|[S_n, U]\psi_n\| \ge c n$. Thus emergent/low-energy commutation with an extensive-entropy active word is also impossible.

3. **Rigorous Falsification of Proposed Energy, Branching, and Infrared-Overlap Criteria (*proposed*, §3).**
   - **Theorem F1 (All-Category Local-Circuit Dressed Spectator Falsification):** For **every** nontrivial unitary fusion category $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$, conjugating $(\text{critical Ising on } Y_{\mathrm{cr}} = \mathbb C^4) \otimes (\text{gapped trivial }\mathcal C\text{-chain on } Y_{\mathcal C}^3)$ by a depth-1 cell-local unitary $W = u^{\otimes N}$ produces a fixed finite-range translation-invariant Hamiltonian $\tilde H$ that simultaneously passes:
     - uniform positive finite density and local branching output norm (NAF1–NAF2),
     - **extensive bulk branching deletion cost** ($\ge \frac{1}{2} c_{\mathrm{br}} N$, falsifying NAF3 / Output C (8) as an IR indicator),
     - **unfiltered associator visibility** (Output D (10)),
     - **both inequalities of Astra's infrared stress-branch overlap test (11) at $m = \pm 2$** (using the exact 2-bond cell operator $O_{\mathrm{cr}} = -X_{2a} - Z_{2a} Z_{2a+1}$, whose $q = 2$ staggered amplitude is $O(N^{-1})$, avoiding the $\Delta_\epsilon = 1$ divergence of a 3-bond operator), and
     - **PR68.1 (U), (S)/(H), and (V)** on the unit ring $K_{1,N}$,
     yet **fails PR0 completely**: every puncture $z \in Z(\mathcal C)$ with $\operatorname{Hom}(Fz, 1) = 0$ (including every $\theta_z \ne 1$, nonempty for every nontrivial $\mathcal C$) is confined to scaled energy $\ge \Delta N \to +\infty$, the continuum limit is $\mathcal C$-free $c = 1/2$ Ising, and PR68.1 **(O)** fails identically with $f_N(I) = \log\mathcal D \ge \log 2$ for every cell-aligned window pair (by pure-state Schmidt cancellation on the critical Ising factor).

4. **All-Category Refinement / Entanglement Obstruction and Critical-Selection Wall (*proposed*, §§4–5).**
   - **Theorem R1 (Universal Schmidt-Tail and Cut-Respecting Block-Isometry / TTN Obstruction):** For **every** nontrivial $\mathcal C$ and every fixed proper arc $I$, PR1 Test 1 + (I) forces $\liminf_{n\to\infty} \sum_{k > r_0} \lambda_k(\rho_{n,I}) > 0$ for every fixed integer $r_0 \ge 1$ (ruling out all fixed-bond-dimension MPS and all cut-respecting categorical tree tensor networks $V_k = w_k^{\otimes N_k}$ without disentanglers across cuts, generalizing [PR99](../detail-charge.md) to all $\mathcal C$ without any unit-charge subspace restriction). Moreover, any cut-respecting categorical block isometry preserves $f_{2N}(I) = f_N(I)$ identically.
   - **Defensible Analytic Conclusion on PR0:** Full PR0 for general (non-integrable) unitary fusion categories remains **OPEN**. Every purely local/neutral energy, branching, symmetry, or stress-overlap selection rule is now rigorously falsified (Theorem F1 + Theorem R1 + prior controls). Solving PR0 requires an all-category **non-integrable critical selection and certification mechanism** with cut-crossing charge-mixing refinement that simultaneously certifies **(U), (S)/(H), (O), (V)** of [PR68.1](../neutral-reconstruction.md).

---

## 1. Independent Referee Audit of `astra.md` §§1–5

### 1.1 Exact Snapshot Hashes Checked

The audit used an immutable snapshot of [PR117](astra.md), lines 1–481, ending immediately before §6.

| Scope | Lines (1-indexed, inclusive) | Bytes | SHA-256 |
|---|---:|---:|---|
| Full audited prefix (preamble + §§1–5) | `1–481` | `44838` | `5f5afdcbfb664a62b4403bff4ade9566f28b36ccde772dcdc1d8038894d8943d` |
| §1 (Output A) | `5–110` | — | `e7ca1d6f30f7454558b0334c2c2411fb34dbe8e9f9c35b7a591f4860da30334c` |
| §2 (Output B) | `111–184` | — | `de9a30d9910388bc99a992ff9684aacd917fad20b566c4727cf7dc2c2f50752e` |
| §3 (Output C) | `185–285` | — | `e2d51dab4c8f9b97f9671f599f4b5e16f7e1f0878482dc45474991843d4fff87` |
| §4 (Outputs D–E) | `286–353` | — | `7076a240e66a02a8365bbd3dc841812f0746414e6991cc178776c9a733387f18` |
| §5 (Outputs F–H) | `354–481` | — | `4003a4d9acc6b8022a8586766438d13592011f9d124816b9bfbf4f23ed906fbb` |

### 1.2 Step-by-Step Verification of Output A (§1)

- **Equations checked:** `(1)`, `(2)`, `(3)`.
- **`⟨1⟩1` (Filtration $M_s = \mathfrak M_s\Omega$, $0 \le s \le R = \lfloor \delta n/(32 r)\rfloor$):** Valid.
  - `⟨2⟩1`: Every $A_j$ meeting $I_s$ extends at most $r - 1$ cells beyond $I_s$, so $\mathfrak M_s \subset \mathcal A_n(N_r(I_s))$. At $s = R$, $N_r(I_R)$ extends at most $\frac{\delta n}{8} + r$ beyond $I_0$, leaving distance $\ge \frac{7}{8}\delta n - r$ to $B$.
  - `⟨2⟩2`: From $K_j\Omega = 0$ and (1), $A\Omega = e_n\Omega$. Pairwise commutation of $\{A_j\}$ ensures every $A_j$ disjoint from $I_s$ commutes not only with $\mathcal A_n(I_s)$ but also with every $A_{j'}$ meeting $I_s$ (even across overlapping collars outside $I_s$). Thus $[A, O] = [A_{\mathrm{in}}, O] \in \mathfrak M_s$ and $A O\Omega = (e_n O + [A_{\mathrm{in}}, O])\Omega \in M_s$.
  - `⟨2⟩3` & `⟨2⟩QED`: Any $K_j$ disjoint from $N_r(I_s)$ kills $M_s$ via $K_j O\Omega = O K_j\Omega = 0$. Any $K_j$ supported inside $I_s$ preserves $M_s$. Any remaining $K_j$ must contain at least one site in the two boundary strips of width $r$ adjacent to $I_s$ ($2r \le 4r+4$ sites, hence at most $2rb \le (4r+4)b = c_1$ terms) and extends at most $2r - 1 < 4r$ past $I_s$, hence lies in $I_{s+1}$ and maps $M_s \to M_{s+1}$.
- **`⟨1⟩2` (Block-tridiagonal heat propagation (3)):** Valid.
  - $H = H_{\mathrm{diag}} + J + J^*$ with $\|J\| = \max_{0 \le s \le R}\|Q_{s+1} H Q_s\| \le c_1 b$ (at $s = R$, only the $\le c_1$ outer collar $K_j$ fail to preserve $M_R$).
  - For $0 \le \lambda \le 1$, $\operatorname{Re}(e^{\lambda L} H e^{-\lambda L}) = H + (\cosh\lambda - 1)(J + J^*) \ge -(\cosh 1 - 1)\cdot 2 c_1 b \ge -2 c_1 b \lambda^2 1$.
  - Gronwall gives $\|e^{\lambda L} e^{-uH} e^{-\lambda L}\| \le e^{2 c_1 b\lambda^2 u}$; since $(1-P)C_0\Omega \in M_0$ ($L|_{M_0} = 0$, norm $\le 1$) and $L|_{M_R^\perp} = R + 1 > \frac{\delta n}{32 r}$, choosing $\lambda = \eta/\sqrt n$ with $0 < \eta < \min(1, \frac{\delta}{128 r(1+c_1 b)})$ yields $\lambda(R+1) - 2 c_1 b\lambda^2 u > \frac{\eta\delta}{64 r}\sqrt n = c_2\sqrt n$ uniformly on $0 \le u \le T = n^{3/2}$.
- **`⟨1⟩3` (Locality and finiteness of the finite-frequency expansion $B = \sum_\omega B_\omega$):** **CRITICAL CHECK — VALID.**
  - Put $A_B := \sum_{j:\, \mathrm{supp}(A_j) \cap I_B \ne \emptyset} A_j$. Every summand has length $\le r$ meeting $I_B$ ($|I_B| \le l$), so $A_B$ has at most $lb$ terms and is supported in $I_B^{(r)}$ (enlarging $I_B$ by at most $r - 1 < r$ on each side).
  - Because $\{A_j\}$ come from a fixed finite alphabet of words up to placement with multiplicity at most $b$ per site, the abstract element $A_B \in \operatorname{End}(Y^{\otimes |I_B^{(r)}|})$ belongs to a **fixed finite set** $\mathcal S_{l,r,b}$ independent of $n$ and of the location of $B$.
  - Every $A_j$ disjoint from $I_B$ commutes with $B$ (disjoint intervals) and with $A_B$ (pairwise commutation of $A_j$), hence commutes with every spectral projection $P_\alpha = p_\alpha(A_B) \in \mathcal A_n(I_B^{(r)})$ of $A_B$!
  - Setting $B_\omega := \sum_{\alpha - \beta = \omega} P_\alpha B P_\beta$: (i) $B_\omega \in \mathcal A_n(I_B^{(r)})$ (strictly local, enlarged by $< r$ on each side); (ii) $[A, B_\omega] = [A_B, B_\omega] = \omega B_\omega$; (iii) $\|B_\omega\| = \max_\alpha \|P_\alpha B P_{\alpha-\omega}\| \le \|B\| = 1$ (orthogonal domains and ranges); (iv) $\omega$ ranges over the fixed finite set $\Omega_{l,r,b} = \bigcup_{X \in \mathcal S_{l,r,b}}(\operatorname{spec}_{\mathrm{abs}}(X) - \operatorname{spec}_{\mathrm{abs}}(X))$, so $\omega_{\min} := \min\{\omega \in \Omega_{l,r,b} : \omega > 0\} > 0$ is strictly bounded below independently of $n$ (a ring representation $\pi_n$ can drop eigenvalues but never create new ones).
  - **Sharpness note:** Both pairwise commutation of $A_j$ and the fixed finite alphabet (plus fixed $|I_B| \le l$) are genuinely essential for $\omega_{\min} > 0$ when $A_j$ has arbitrary real eigenvalues (see §2.1 below for what changes on macroscopic arcs).
- **`⟨1⟩4`–`⟨1⟩5` (Forward/backward ODE and stretched-exponential decay (2)):** Valid.
  - $H B_\omega\Omega = \omega B_\omega\Omega + \sum_{j \text{ near } B_\omega} K_j B_\omega\Omega$. For $n > \frac{24 r}{7\delta}$, every $K_j$ meeting $I_B^{(r)}$ is disjoint from $N_r(I_R)$ and hence kills $M_R$; by Hermiticity $K_j B_\omega\Omega \perp M_R$, giving $|f'(u) + \omega f(u)| \le (l + 2r) b^2 e^{-c_2\sqrt n}$ on $0 \le u \le T = n^{3/2}$.
  - For $n \ge a^2$ (so $a n \le T$): integrating $(e^{\omega u} f(u))' = e^{\omega u} r(u)$ forward on $[0, an]$ for $\omega > 0$ gives $|f(an)| \le e^{-\omega_{\min} a n} + a n C_3 e^{-c_2\sqrt n}$; integrating backward on $[an, T]$ for $\omega \le 0$ uses $e^{\omega(T - an)} \le 1$, $e^{\omega(u - an)} \le 1$, and $|f(T)| \le \|B_\omega\| e^{-(g/n) n^{3/2}} = e^{-g\sqrt n}$. Finite small sizes ($n < \max(a^2, \frac{24r}{7\delta})$) are absorbed into $C$ of (2).
- **`⟨1⟩6` and `⟨1⟩QED` (Heat-correlation Fourier limit vs PR1 on a subsequence):** **CRITICAL CHECK — VALID.**
  - `⟨2⟩1`: On a simple ground, $U\Omega = \lambda_0\Omega$ makes $\langle \Omega, h_j\Omega\rangle$ constant in $j$. For $m \notin n\mathbb Z$, $E_{m,n}\Omega = (1 - P)E_{m,n}\Omega = n\sum_j e^{2\pi i m j/n}\zeta_j$, so by shift invariance $\|e^{-(a_0+t)D} E_{m,n}\Omega\|^2 = n^2 \sum_{j,k} e^{2\pi i m(k-j)/n}\langle \zeta_j, e^{-a'D}\zeta_k\rangle = n^3\sum_{d=0}^{n-1} e^{2\pi i md/n}\langle \zeta_0, e^{-a'D}\zeta_d\rangle = \widehat{\nu_n}(m)$ (matching the positive exponent convention $\int e^{2\pi i mx}\,d\nu_n(x)$). For $m \in n\mathbb Z$, $\widehat{\nu_n}(m) = n^3\langle \zeta_0, e^{-a'D}\sum_d \zeta_d\rangle = 0$ because $\sum_d \zeta_d = (1-P)S_n\Omega = 0$. Splitting $[0, \infty) = \bigsqcup_{k=0}^\infty [k, k+1)$ and applying PR1 (II) at $K = k + 1$ gives $b_{m,n} \le 8(C')^2(\sum_{k=0}^\infty e^{-2(a_0+t)k}(1+k)^4)(1+|m|)^4 = C_4(1+|m|)^4$ uniformly for all $m \in \mathbb Z$ (valid at all non-aliased $m$ and trivially $0$ at $m \in n\mathbb Z$).
  - `⟨2⟩2`: Along any convergent subsequence of $(b_{m,n})$ (from the subsequence $\mathcal N'$ satisfying (1)), PR1 (III) forces $\big|\|e^{-(a_0+t)D} E_{m,n}\Omega\| - e^{-tv|m|}\|e^{-a_0 D} E_{m,n}\Omega\|\big| \to 0$ for each fixed $m \ne 0$, yielding $0 \le b_m \le C_5 e^{-2tv|m|}(1+|m|)^4$ (and $b_0 = 0$).
  - `⟨2⟩3`: Thus $F(x) := \sum_{m \in \mathbb Z} b_m e^{-2\pi i m x}$ converges absolutely and uniformly to a continuous (even real-analytic) function on $\mathbb T$. For every $\phi \in C^\infty(\mathbb T)$, $\int \phi\,d\nu_n = \sum_{m \in \mathbb Z}\hat\phi_m \widehat{\nu_n}(m) \to \sum_m \hat\phi_m b_m = \int \phi F$ by dominated convergence (using $|\hat\phi_m\widehat{\nu_n}(m)| \le C_4(1+|m|)^4 |\hat\phi_m| \in \ell^1(\mathbb Z)$). When $\operatorname{supp}\phi \subset [\delta, 1-\delta]$, every term $d/n \in [\delta, 1-\delta]$ has cyclic separation $\ge (\delta/2) n$ for $n \ge 2\operatorname{range}(h)/\delta$, so (2) gives $|\int \phi\,d\nu_n| \le C n^4 e^{-c\sqrt n} \to 0$. Thus $F \equiv 0$ on $\mathbb T \setminus \{0\}$, hence $F(0) = 0$ by continuity, forcing $b_m = 0$ for all $m \in \mathbb Z$.
  - `⟨1⟩QED`: Applying [PR1 §2](../principle.md) to the unbounded subsequence $\mathcal N'$ where (1) holds produces a common further extraction with $\max(c_+, c_-) > 0$, where [PR1 §3 (7)](../principle.md) and PR1 (III) give $\lim \|e^{-(a_0+t)D} E_{-2\sigma,n}\Omega\|^2 = \frac{v^2 c_\sigma}{2} e^{-4(a_0+t)v} > 0$, contradicting `⟨1⟩6`.

### 1.3 Step-by-Step Verification of Outputs B, C, D–E (§§2–4)

- **Output B (§2, eqs. `(4)–(6)`):** Valid. Doubling every letter into positive/negative dual copies produces a symmetric standard cup $R$ with $d \ge 48$ and avoids Frobenius–Schur sign obstructions. Both partial traces vanish ($T^\circ = T$, since $\operatorname{ptr}^L_Y(K) = P_0 + P_U = 1_Y = \operatorname{ptr}^L_Y(D^{-1}1)$); $S(T) \ge (\beta/2)(1 - rr^*/D)$ kills $r$; on the unit plane $\operatorname{span}\{i_0, R/\sqrt d\}$ the matrix before $-\beta/D$ is $\begin{pmatrix}\beta & 1\\ 1 & d\beta\end{pmatrix}$ with simple top eigenvalue $> 1$ and positive vector $u i_0 + w R/\sqrt d$, while the complement has norm $\le \mu + \beta/4 < 1$. All [PR103 (1)](../branching-turn.md) tests and [PR10 T-B](../pressure.md) / [PR87.1 steps 3–4](../vacancy-chain.md) apply verbatim (with $V = 0$ in PR87.1 step 4).
- **Output C (§3, eqs. `(7)–(9)`):** Valid. Verified: the dimer trial gives $\varphi(J) \ge 1/2 - \mu - \beta d \ge 15/32$ ($d \ge 48$); splitting $J_j$ by equal vs mixed occupancy on link $(j-1, j)$ gives $|\varphi(J_j)| \le 2\sqrt p \implies p > 1/20$; the Duhamel integral in `⟨1⟩3` satisfies $p - 50 s_* > 1/40$; and the role-and-sign check in `⟨1⟩4 ⟨2⟩3` kills all adjacent products $\varphi(\mathcal V_j^*\mathcal V_{j+1}) = \varphi(\mathcal V_j\mathcal V_{j+1}^*) = 0$ identically (in particular for the 3-leg order-preserving closure, site-1 inputs $\{Y, D, \bar D, \bar X\}$ and site-1 outputs $\{B, X, \bar Y, \bar B\}$ are disjoint because signed copies are distinct).
- **Outputs D–E (§4, eqs. `(10)–(11)`):** Valid. Each step between projections selects a unique marked arrow; $G_L^* G_R = w_L w_R F_{\ell r'} P$. Output E cleanly proves that a literal decoupled tensor product $\Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}}$ fails (11). (Note: in §3 below, Theorem F1 proves that a depth-1 local unitary dressing of that same tensor product *passes* (11), showing (11) is still insufficient to rule out dressed $\mathcal C$-free spectators.)

### 1.4 Step-by-Step Verification of Outputs F, G, H (§5)

- **Output F (§5.1, eqs. `(12)–(15)` — Tiled open-chain entropy and multiplicity argument):** **CRITICAL CHECK — VALID.**
  - `⟨1⟩1` & `⟨2⟩1`: The finite-state Markov chain $P_Y(i,j) = [iY:j]\frac{d_j}{d_i d_Y}$ has strictly positive stationary measure $\pi_i = d_i^2/\mathcal D$; summing stationarity over any source strongly connected component forces zero outgoing transition mass, so every SCC is recurrent, hence every reached simple can return to $1$ and its dual also appears in powers of $Y$. With the isometry inner product $\langle u, v\rangle_{\mathrm{iso}} = d_x^{-1}\operatorname{Tr}_x(u^* v)$ on $V_{x,l} = \operatorname{Hom}(x, Y^l)$ and fixed isometries $w_x : \bar x \to Y^k$, the map $\Phi(u) = d_x^{-1/2}(u \otimes w_x)\bar R_x$ is an exact isometric embedding $\bigoplus_x V_{x,l} \hookrightarrow K_{1,M}$ intertwining $O_l$. With $\|S_M - O_l\| \le (k + \operatorname{range}(h))\|h\| = C_1$, Cauchy interlacing gives $\lambda_i(S_M) \le \mu_i(O_l) + C_1$ for all $1 \le i \le \sum_x \dim V_{x,l}$; exponentiating and summing yields (14).
  - `⟨1⟩2`: For $n = rM + t$ ($0 \le t < M$), the product trial $\Omega_M^{\otimes r} \otimes i_1^{\otimes t}$ gives $e_n \le r e_M + C_2(r + t)$, and omitting the $r(k + r_0 - 1) + t$ boundary/cap links gives $\|S_n - \sum_{i=1}^r O_l^{(i)}\| \le C_2(r + t)$. **Sign check:** both bounds point in the required direction for an upper bound on $Z_n(\beta)$: $S_n - e_n \ge \sum_{i=1}^r(O_l^{(i)} - e_M) - 2 C_2(r + t) 1$.
  - `⟨1⟩3`: Resolving each $Y^l \cong \bigoplus_x x \otimes V_{x,l}$ gives the exact unitary decomposition
    $$
    K_{1,n} \cong \bigoplus_{x_1, \dots, x_r \in \operatorname{Irr}(\mathcal C)} \big(V_{x_1, l} \otimes \cdots \otimes V_{x_r, l}\big) \otimes \operatorname{Hom}_{\mathcal C}(1, x_1 Y^k \cdots x_r Y^k Y^t),
    $$
    on which $\sum_{i=1}^r O_l^{(i)}$ acts purely on the $V_{x_i,l}$ factors. Since every simple has dimension $\ge 1$, the multiplicity satisfies $\dim\operatorname{Hom}(1, x_1 Y^k \cdots x_r Y^k Y^t) \le d_{x_1}\cdots d_{x_r} d_Y^{kr+t} \le d_{\max}^r d_Y^{kr+t}$. Applying eigenvalue monotonicity and (14) to each block gives (15) with $C_3 = \max(\log d_{\max} + k\log d_Y, C_1 + 2 C_2)$ independent of $M, n, \beta$.
  - `⟨1⟩QED`: Setting $\beta = s M$ ($M \in \mathcal N$ fixed, $0 < s \le 1$), dividing (15) by $n$, taking $\limsup_{n\to\infty}$ (all $n$, using $r/n \to 1/M$, $t/n \to 0$), then $M \to \infty$ along $\mathcal N$ using (12), and finally $s \downarrow 0$ (monotonicity of $Z_n(\beta) \ge 1$) establishes (13).
- **Output G (§5.2, eq. `(16)` — Arbitrary-alphabet channel lower bound):** **CRITICAL CHECK — VALID.**
  - Works verbatim for arbitrary (even reducible) nonzero objects $a \in \mathcal F$, since $[ia:j] = [j\bar a:i]$ and $\sum_j [ia:j][jb:k] = [iab:k]$ hold for arbitrary objects.
  - In `⟨1⟩2`, $\pi(E) = \sum_{i \in F}\pi_i P_a(i, E) \le \pi(F)$; equality forces $P_a(i, E) = 1$ for every $i \in F$ (since $\pi_i > 0$), so $w_i = \sum_{j \in E} P_a(i, j) v_j \ge \min_{j \in E} v_j$. At most $2^r$ strict increases of support can occur, giving $P_X(1, x) = [X:x]d_x/d_X \ge \epsilon^{2^r}$ whenever $[X:x] > 0$, hence (16) with $c_{\mathcal F} = \epsilon^{2^r}/\max_x d_x$.
- **Output H (§5.3, eqs. `(17)–(18)` — Information cost of active transport):** **CRITICAL CHECK — VALID.**
  - `⟨1⟩1`: In block $\gamma$, $\rho = \mathbb E_n(|\psi_n\rangle\langle\psi_n|)$ acts as $\frac{1}{m_\gamma} 1_{\mathbb C^{m_\gamma}} \otimes \sigma_\gamma$ with $\operatorname{Tr}\sigma_\gamma = \|P_\gamma\psi_n\|^2 \le 1$, so every eigenvalue $\lambda_{\gamma, i} \in (0, 1]$ of $\sigma_\gamma$ contributes $-\lambda_{\gamma, i}\log\lambda_{\gamma, i} \ge 0$, leaving $-\operatorname{Tr}(\rho\log\rho) \ge \sum_\gamma \|P_\gamma\psi_n\|^2\log m_\gamma$.
  - `⟨1⟩2`: Jensen in the $H_n$ eigenbasis followed by log-concavity in the $\rho$ eigenbasis proves the exact Gibbs–Bogoliubov inequality $\beta\operatorname{Tr}(\rho H_n) \ge -\operatorname{Tr}(\rho\log\rho) - \log Z_n(\beta)$.
  - `⟨1⟩3` & `⟨1⟩QED`: Choosing fixed $\beta$ from Output F with $\limsup_n n^{-1}\log Z_n(\beta) < \xi/4$, subtracting $\langle H_n\rangle_{\psi_n} = o(n)$, and using contractivity $\|\mathbb E_n(X)\| \le \|X\|$ with $\mathbb E_n(B) = B$ for $B \in \mathfrak A_n'$ establishes (18).

### 1.5 Comparison of Obstruction Scopes (`astra.md` §§1, 5 vs `neon.md` §2)

| Obstruction | Hypotheses on $S_n$ | PR1 hypotheses needed to contradict | What it uniquely rules out |
|---|---|---|---|
| **Neon Thm 1(a)–(b)** | $h \ge \lambda_{\min}(h)$, $n\Phi_n(h) \to 0$ (or $O(1)$ for (1b)) | **(1a):** Test 1 + (I) only; **(1b):** all four PR1 | Approximate / sub-Casimir frustration-free ($K_j\Omega \ne 0$, $\Phi_n = o(1/n)$) without (II)–(III) |
| **Astra Output A (§1)** | $S_n = A + \sum K_j$, pairwise commuting finite-alphabet $A_j$, **exact** $K_j\Omega = 0$ (no positivity on $K_j$!) | All four PR1 (uses (II), (III), $c_\sigma > 0$) | Indefinite annihilating moves $K_j\Omega = 0$ + arbitrary commuting potentials $A$ (even when $A\Omega = e_n\Omega$ is not $\min\operatorname{spec} A$) |
| **Theorem A+ (§2.1 below)** | Same as Output A, with commensurate $\operatorname{spec}(A_j) \subset \theta_j + q_0^{-1}\mathbb Z$ (no finite word alphabet needed) | **Test 1 + (I) only** (drops (II), (III), $c_\sigma$) | Macroscopic-arc heat correlations vanish as $e^{-c\sqrt n}$; rules out all discrete/projector commuting $A_j$ + $K_j\Omega = 0$ without wave law |
| **Neon Thm 3(b)–(c)** | Pure hopping on $1 \oplus B$ ($|\mu|<2$) or hopping + commuting Q-system projector $1-P$ | Test 1 (heat / sector survival) | Exponential thermal explosion at $|\mu|<2$; universal $\Omega(n)$ confinement of $\theta_z \ne 1$ for every standard unitary Q-system |
| **Astra Outputs F–H (§5) + Cor H+ (§2.2)** | Any fixed finite-range $h$ with unit heat bound (12) + algebra $\mathfrak A_n$ with linear entropy (17) | **Only unit heat bound (12)** (no gap, no (I)–(III), no nonunit punctures!) | Arbitrary frustrated/nonlocal spectator dynamics commuting up to $o(n)$ (even only on $\psi_n$, Cor H+) with an active-word algebra of linear entropy |

**Signed Referee Verdict (`neon`):** Outputs **A, B, C, D, E, F, G, H** of `astra.md` §§1–5 (lines 1–481, SHA-256 `5f5afdcbfb664a62b4403bff4ade9566f28b36ccde772dcdc1d8038894d8943d`) are **ACCEPTED** within their exact stated scopes.

---

## 2. Strengthenings of Outputs A and H (*proposed pending independent review*)

### 2.1 Theorem A+: Macroscopic-Arc Strengthening of Output A (Dropping PR1 (II) and (III))

**Inputs.** Use the setting of `astra.md` §1 (1) on $K_{1,n}$ along an unbounded subsequence $\mathcal N'$: $H = S_n - e_n \ge (g/n)(1 - P)$ with simple unit ground $\Omega$, $S_n = A + \sum_j K_j$, $A = \sum_j A_j$, where every $A_j, K_j$ is Hermitian on a connected interval of length $\le r$ with norms $\le b$ and at most $b$ terms meeting any site, the $A_j$ commute pairwise, and $K_j\Omega = 0$ for every $j$. Replace the finite-word-alphabet assumption on $A_j$ by the **commensurate-spectrum** assumption: there exists a fixed $\Delta_0 > 0$ and real scalars $\theta_j \in \mathbb R$ such that
$$
\operatorname{spec}(A_j) \subset \theta_j + \Delta_0\mathbb Z \qquad \text{for every } j. \tag{A.1}
$$
(This holds for every projector, clock, stabilizer, Potts, Ising, or rational-eigenvalue commuting potential, and trivially for $A = 0$.) Let $I_B, I_C$ be **arbitrary macroscopic proper arcs** on the ring separated by cyclic distance at least $\delta n$ ($\delta > 0$).

**Output (Theorem A+).**
1. Given any $a > 0$ and $\delta > 0$, there exist $C, c > 0$ independent of $n$ and of the lengths $|I_B|, |I_C|$ such that for **every** pair of norm-one word operators $B \in \mathcal A_n(I_B)$ and $C_0 \in \mathcal A_n(I_C)$,
   $$
   |\langle B\Omega, (e^{-aD} - P) C_0\Omega\rangle| \le C e^{-c\sqrt n}. \tag{A.2}
   $$
2. Consequently, **no** fixed finite-range translation-invariant Hamiltonian whose ring sum $S_n$ satisfies (1) and (A.1) on an unbounded subsequence can satisfy **PR1 Test 1 and PR1 (I)** alone (no PR1 (II), no PR1 (III), no wave law, and no stress tensor are required).

**Proof (Lamport notation).**

**⟨1⟩1.** Starting from $I_0 := I_C$ and enlarging each side by $4rs$ ($0 \le s \le R = \lfloor \delta n/(32 r)\rfloor$), define $\mathfrak M_s$ and $M_s = \mathfrak M_s\Omega$ exactly as in `astra.md` §1 `⟨1⟩1`. Then for all $0 \le u \le T := n^{3/2}$,
$$
\|(1 - P_{M_R}) e^{-uH}(1 - P) C_0\Omega\| \le e^{-c_2\sqrt n}, \tag{A.3}
$$
with $c_2 > 0$ depending only on $b, r, \delta$ (independent of $|I_C|$).

**Proof.** In `astra.md` §1 `⟨1⟩1`–`⟨1⟩2`, the collar of $K_j$ terms meeting $N_r(I_s)$ without lying inside $I_s$ touches only the two boundary strips of width $r$ at the two ends of $I_s$. Thus the count $c_1 = (4r+4)b$, the tridiagonal off-diagonal norm $c_1 b$, and the resulting constant $c_2$ depend solely on $b, r, \delta$ and are completely independent of $|I_C|$.

**⟨1⟩2.** Let $\mathfrak N_B$ be the unital $*$-algebra generated by $\mathcal A_n(I_B)$ and all $A_j$ whose supports meet $I_B$, and set $N_B := \mathfrak N_B\Omega$. Then:
1. $A - e_n$ preserves $N_B$, and its self-adjoint restriction $A_0 := (A - e_n)|_{N_B}$ satisfies $\operatorname{spec}(A_0) \subset \Delta_0\mathbb Z$.
2. For all $n > \frac{24 r}{7\delta}$ and every $v \in N_B$, $(H - A_0) v \perp M_R$ and $\|(H - A_0) v\| \le n b^2 \|v\|$.

**Proof.** By the exact argument of `astra.md` §1 `⟨1⟩1 ⟨2⟩2`, every $A_j$ disjoint from $I_B$ commutes with $\mathcal A_n(I_B)$ and (by pairwise commutation) with every $A_{j'}$ meeting $I_B$, hence commutes with $\mathfrak N_B$; since $(A - e_n)\Omega = 0$, $A - e_n$ maps $N_B$ into $N_B$. By pairwise commutation and (A.1), $\operatorname{spec}(A) \subset (\sum_j \theta_j) + \Delta_0\mathbb Z$. Since $A\Omega = e_n\Omega$ with $\Omega \ne 0$, $e_n \in (\sum_j \theta_j) + \Delta_0\mathbb Z$, so the shift $\sum_j \theta_j$ cancels and $\operatorname{spec}(A_0) \subset \operatorname{spec}(A - e_n) \subset \Delta_0\mathbb Z$.

Every generator of $\mathfrak N_B$ is supported in $N_r(I_B)$. Any $K_j$ disjoint from $N_r(I_B)$ commutes with $\mathfrak N_B$ and kills $\Omega$, so $K_j v = 0$. Any $K_j$ meeting $N_r(I_B)$ extends at most $2r$ past $I_B$, whereas $N_r(I_R)$ extends at most $\frac{\delta n}{8} + r$ past $I_C$. For $n > \frac{24 r}{7\delta}$, $\frac{\delta n}{8} + 3r < \delta n$, so every such $K_j$ is disjoint from $N_r(I_R)$, hence kills $M_R$ and (by Hermiticity) maps $N_B$ into $M_R^\perp$. There are at most $n b$ such $K_j$, each of norm $\le b$, giving $\|(H - A_0) v\| \le n b^2 \|v\|$.

**⟨1⟩3.** Assertion (A.2) holds.

**Proof.** Assume $n > \max(a^2, \frac{24 r}{7\delta})$ (smaller $n$ are absorbed into $C$). Set $\psi(u) := e^{-uH}(1 - P) C_0\Omega$ ($0 \le u \le T = n^{3/2}$). For any $w \in N_B$, differentiating $u \mapsto \langle e^{u A_0} w, \psi(u)\rangle$ and using ⟨1⟩2 gives
$$
\frac{d}{du}\langle e^{u A_0} w, \psi(u)\rangle = \langle (A_0 - H) e^{u A_0} w, (1 - P_{M_R})\psi(u)\rangle. \tag{A.4}
$$
Decompose $B\Omega \in N_B$ orthogonally into **two** vectors $v_+ := 1_{(0,\infty)}(A_0) B\Omega$ and $v_- := 1_{(-\infty, 0]}(A_0) B\Omega$ ($\|v_+\|, \|v_-\| \le 1$). By ⟨1⟩2(1), $A_0|_{v_+} \ge \Delta_0$ and $A_0|_{v_-} \le 0$.
- Put $w_+ := e^{-a n A_0} v_+ \in N_B$. For $0 \le u \le a n$, $\|e^{u A_0} w_+\| = \|e^{-(an - u)A_0} v_+\| \le e^{-\Delta_0(an - u)} \le 1$, and $\|w_+\| \le e^{-\Delta_0 a n}$. Integrating (A.4) from $0$ to $a n$ and using ⟨1⟩2(2) and (A.3) gives
  $$
  |\langle v_+, \psi(an)\rangle| \le |\langle w_+, \psi(0)\rangle| + \int_0^{an} n b^2 e^{-c_2\sqrt n}\,du \le e^{-\Delta_0 a n} + a n^2 b^2 e^{-c_2\sqrt n}.
  $$
- Put $w_- := e^{-a n A_0} v_- \in N_B$. For $a n \le u \le T$, $\|e^{u A_0} w_-\| = \|e^{(u - an)A_0} v_-\| \le 1$ (since $A_0|_{v_-} \le 0$). Integrating (A.4) from $a n$ to $T = n^{3/2}$ and using $\|\psi(T)\| \le e^{-(g/n) T} = e^{-g\sqrt n}$ gives
  $$
  |\langle v_-, \psi(an)\rangle| \le |\langle e^{T A_0} w_-, \psi(T)\rangle| + \int_{an}^T n b^2 e^{-c_2\sqrt n}\,du \le e^{-g\sqrt n} + n^{5/2} b^2 e^{-c_2\sqrt n}.
  $$
Summing the two bounds for $B\Omega = v_+ + v_-$ gives $|\langle B\Omega, (e^{-aD} - P)C_0\Omega\rangle| \le e^{-\Delta_0 a n} + e^{-g\sqrt n} + (a n^2 + n^{5/2}) b^2 e^{-c_2\sqrt n} \le C e^{-c\sqrt n}$.

**⟨1⟩QED.** Suppose for contradiction that $S_n$ satisfies PR1 Test 1 and PR1 (I) (at fixed heat parameter $b > 0$) along with (1) and (A.1) on an unbounded subsequence $\mathcal N'$. By [PR3 M2](../overlap.md) and [PR2 V4–V5](../vacuum.md) on $\mathcal N'$, pass to an ordered heat extraction with limiting unit space $H_1$, limiting Hamiltonian $H_{\mathrm{lim}} \ge 0$ (having purely discrete finite-multiplicity eigenvalues $0 = E_0 < E_1 < E_2 < \cdots$), simple vacuum $\Omega$, and proper-arc algebras $N(I)$. Because $\mathcal C$ is nontrivial, $\mathcal D(Z(\mathcal C)) = \mathcal D(\mathcal C)^2 > 1$, so PR1 Test 1 guarantees that a nonunit simple $p \in Z(\mathcal C)$ survives together with the joint gap $g > 0$, whence $\dim H_1 > 1$ by [PR2 V5 step 2](../vacuum.md). Choose two disjoint proper arcs $I_B, I_C$ at positive distance $\delta > 0$, and slightly larger arcs $I_B' \supset \overline{I_B}$, $I_C' \supset \overline{I_C}$ still separated by $\ge \delta/2$. For any $B \in N(I_B)$ and $C_0 \in N(I_C)$, [PR2 V4 step 2](../vacuum.md) supplies bounded sequences $B_n \in \mathcal A_n(I_B')$ and $C_{0,n} \in \mathcal A_n(I_C')$ implementing $B, C_0$ in full output norm on $\Omega$. By trace-norm heat convergence at every $a > b$ ([PR2 V4 step 1](../vacuum.md)) and (A.2), for every $a > b$,
$$
\sum_{k \ge 1} e^{-a E_k} \langle B\Omega, P_{E_k} C_0\Omega\rangle = \langle B\Omega, (e^{-a H_{\mathrm{lim}}} - P) C_0\Omega\rangle = \lim_n \langle B_n\Omega_n, (e^{-a D_n} - P_n) C_{0,n}\Omega_n\rangle = 0.
$$
Multiplying by $e^{a E_k}$ and letting $a \to +\infty$ inductively on $k = 1, 2, \dots$ yields $\langle B\Omega, P_{E_k} C_0\Omega\rangle = 0$ for every $k \ge 1$, hence $\langle B\Omega, (1 - P) C_0\Omega\rangle = 0$ for all $B \in N(I_B)$ and $C_0 \in N(I_C)$. By cyclicity of $\Omega$ for both $N(I_B)$ and $N(I_C)$ ([PR2 V4 (4)](../vacuum.md) at $p = 1$), $1 - P = 0$ on $H_1$, contradicting $\dim H_1 > 1$. $\blacksquare$

*(Analytic sharpness remark.)* If (A.1) is dropped and $A_j$ has irrational eigenvalue ratios, $A_0$ on a macroscopic arc $N_B$ can have positive eigenvalues $\omega \sim n^{-1}$; splitting at $\omega_* = c_*/n$ with $c_* = \frac{1}{2}\min(g, c_2)$ yields only $\limsup_n |\langle B\Omega, (e^{-aD} - P)C_0\Omega\rangle| \le e^{-c_* a}$, which is weaker than the trivial spectral-gap bound $e^{-ga}$ ($c_* \le g/2 < g$). This explains analytically why Astra's fixed-length finite-alphabet assumption in Output A is sharp for arbitrary real commuting potentials.

---

### 2.2 Corollary H+: State-Level / Low-Energy Haar-Breaking Strengthening of Output H

**Inputs.** Keep the exact hypotheses (12) and (17) of `astra.md` §5.3 (Output H), with Haar probability measure $dU$ on the compact unitary group $U(\mathfrak A_n)$ of $\mathfrak A_n$.

**Output (Corollary H+).** There is a fixed $c > 0$ such that for all sufficiently large tested $n$,
$$
\int_{U(\mathfrak A_n)} \langle U\psi_n, H_n U\psi_n\rangle\,dU \ge c n, \qquad \sup_{U \in U(\mathfrak A_n)} \|[S_n, U]\psi_n\| \ge c n. \tag{H.1}
$$
In particular, even *low-energy* or *ground-state* invariance under an active-word algebra carrying linear entropy (17)—including any subalgebra $\mathfrak A_n(I)$ localized on a proportional arc $I$—is excluded by the unit heat bound (12) alone.

**Proof (Lamport notation).**

**⟨1⟩1.** $\langle \psi_n, \mathbb E_n(H_n)\psi_n\rangle = \int_{U(\mathfrak A_n)} \langle U\psi_n, H_n U\psi_n\rangle\,dU$ and $\langle \psi_n, (\mathbb E_n(S_n) - S_n)\psi_n\rangle = \int_{U(\mathfrak A_n)} \langle U\psi_n, [S_n, U]\psi_n\rangle\,dU$.

**Proof.** By definition of the conditional expectation onto $\mathfrak A_n'$, $\mathbb E_n(X) = \int_{U(\mathfrak A_n)} U^* X U\,dU$. Substituting $X = H_n = S_n - e_n 1$ gives the first identity, and writing $U^* S_n U - S_n = U^*[S_n, U]$ gives the second.

**⟨1⟩QED.** By `astra.md` Output H (18) and $\langle \psi_n, H_n\psi_n\rangle = o(n)$, $\langle \psi_n, \mathbb E_n(H_n)\psi_n\rangle = \langle \psi_n, (\mathbb E_n(S_n) - S_n)\psi_n\rangle + \langle \psi_n, H_n\psi_n\rangle \ge c n$ for all large tested $n$. Applying Cauchy–Schwarz $|\langle U\psi_n, [S_n, U]\psi_n\rangle| \le \|[S_n, U]\psi_n\|$ to ⟨1⟩1 yields both inequalities of (H.1). $\blacksquare$

---

## 3. Falsification of Energy, Branching, and Infrared-Overlap Criteria (*proposed pending independent review*)

The following all-category counter-theorem rigorously demonstrates why extensive bulk branching gain (Theorem 5(d) of [neon.md](neon.md), Output C (8) of `astra.md`), unfiltered associator visibility (Output D (10)), **and even Astra's infrared stress-branch overlap test (11)**—as well as unit-ring purity **(U)**, local preparation **(S)/(H)**, and one-speed wave response **(V)** combined—are all **strictly insufficient** to certify that fusion of $\mathcal C$ participates in the continuum scaling limit.

**Theorem F1 (All-Category Local-Circuit Dressed Spectator Falsification — *proposed pending independent review*).**

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category admitting occupied fusion ($\mathcal F \ne 0$, i.e. any $\mathcal C \not\simeq \mathrm{Vec}_{\mathbb Z_2}^\omega$), with canonical generating site $Y_{\mathcal C} = 1 \oplus \bigoplus_{\sigma \in \mathcal I} b_\sigma$ and cup $r = i + \sum_\sigma r_\sigma$ from [neon.md §3.1](neon.md). Pick one nonzero trivalent splitting isometry $\alpha \in \operatorname{Hom}_{\mathcal C}(b_\sigma, b_\tau \otimes b_\eta)$ ($\sigma, \tau, \eta \in \mathcal I$, $\alpha^*\alpha = 1_{b_\sigma}$).

Define the cell $Y_{\mathrm{cell}} := Y_{\mathrm{cr}} \otimes Y_{\mathcal C}^{\otimes 3}$, where $Y_{\mathrm{cr}} := \mathbb C^2 \otimes \mathbb C^2$ carries two ordinary qubits (trivial category $\mathrm{Vec}$). On $N$ cells ($2N$ qubits, $3N$ literal $\mathcal C$-sites):
1. Let $H_{\mathrm{cr}} := -\sum_{j=0}^{2N-1}(Z_j Z_{j+1} + X_j) = \sum_{a=0}^{N-1} h_{\mathrm{cr}, a}$ be the critical periodic transverse-field Ising Hamiltonian on $Y_{\mathrm{cr}}^{\otimes N}$ ($h_{\mathrm{cr}, a} = -X_{2a} - Z_{2a} Z_{2a+1} - X_{2a+1} - Z_{2a+1} Z_{2a+2}$), and set the strictly 1-cell Hermitian operator
   $$
   O_{\mathrm{cr}, a} := -X_{2a} - Z_{2a} Z_{2a+1} \in \operatorname{End}(Y_{\mathrm{cr}}) \qquad (O_{\mathrm{cr}}^2 = 2\cdot 1_{Y_{\mathrm{cr}}}),
   $$
   with spectral projections $P_\pm := \frac{1}{2}(1 \pm O_{\mathrm{cr}}/\sqrt 2)$.
2. In the unit block $\operatorname{Hom}_{\mathcal C}(1, Y_{\mathcal C}^3)$, take the three pairwise orthogonal unit vectors
   $$
   e_0 := i_1^{\otimes 3}, \qquad e_1 := d_\sigma^{-1/2}(r_{\bar\sigma} \otimes i_1), \qquad e_2 := d_\sigma^{-1/2}(1_{b_{\bar\sigma}} \otimes \alpha) r_{\bar\sigma},
   $$
   let $r'_\sigma := \iota_{b_\sigma} \otimes i_1 \in \operatorname{Hom}_{\mathcal C}(b_\sigma, Y_{\mathcal C}^2)$ be the isometric inclusion of $b_\sigma \otimes 1 \subset Y_{\mathcal C}^2$ (where $\iota_{b_\sigma} : b_\sigma \hookrightarrow Y_{\mathcal C}$ is the canonical summand inclusion), define the genuine two-site trivalent branching operator $Q_{\mathrm{br}} := 1_{Y_{\mathcal C}} \otimes (\alpha(r'_\sigma)^* + r'_\sigma \alpha^*) \in \operatorname{End}(Y_{\mathcal C}^3)$ (note $\|Q_{\mathrm{br}}\| = 1$, $Q_{\mathrm{br}} e_0 = 0$, $Q_{\mathrm{br}} e_1 = e_2$, $Q_{\mathrm{br}} e_2 = e_1$), and define the 1-cell gapped $\mathcal C$-Hamiltonian $H_{\mathrm{g}} := \sum_{a=0}^{N-1} h_{\mathrm{g}, a}^{\mathrm{cell}}$ where, for fixed $\Delta > 0$ and $0 < \gamma, \kappa < \Delta/10$,
   $$
   h_{\mathrm{g}}^{\mathrm{cell}} := \Delta\big(1_{Y_{\mathcal C}^3} - |e_0\rangle\langle e_0| - |e_1\rangle\langle e_1| - |e_2\rangle\langle e_2|\big) + \Delta(|e_1\rangle\langle e_1| + |e_2\rangle\langle e_2|) - \gamma(|e_0\rangle\langle e_1| + |e_1\rangle\langle e_0|) - \kappa Q_{\mathrm{br}}|_{\operatorname{span}\{e_1, e_2\}}.
   $$
   (Replacing $Q_{\mathrm{br}}|_{\operatorname{span}\{e_1,e_2\}}$ by the full bare operator $Q_{\mathrm{br}}$ adds only bounded norm $\kappa$ on $(e_0, e_1, e_2)^\perp$, keeping $h_{\mathrm{g}}^{\mathrm{cell}} \ge (\Delta - \kappa) 1 > 0 > E_0(0)$ on $(e_0, e_1, e_2)^\perp$ and on every nonunit simple $a \ne 1$ of $Y_{\mathcal C}^3$, with identical ground state and eigenvalues below $\Delta - \kappa$.)
3. Put $e_+ := \frac{1}{\sqrt 2}(e_1 + e_2)$, $A_{\mathrm{br}} := -i(|e_+\rangle\langle e_0| - |e_0\rangle\langle e_+|)$ (Hermitian on $\operatorname{span}\{e_0, e_1, e_2\}$), and for small fixed $\theta > 0$ define the depth-1 cell-local unitary $u := P_+ \otimes e^{i\theta A_{\mathrm{br}}} + P_- \otimes e^{-i\theta A_{\mathrm{br}}} \in \operatorname{End}(Y_{\mathrm{cell}})$ and $W := u^{\otimes N}$. Define the fixed range-2 translation-invariant Hamiltonian
   $$
   \tilde H := W\big(H_{\mathrm{cr}} \otimes 1 + 1 \otimes H_{\mathrm{g}}\big) W^* = \sum_{a=0}^{N-1} \tilde h_a, \qquad Q_a := 1_{Y_{\mathrm{cr}}} \otimes Q_{\mathrm{br}, a}, \qquad B_{m, N} := N\sum_{a=0}^{N-1} e^{2\pi i m a/N} Q_a.
   $$

**Output (Theorem F1).** For sufficiently small fixed $\theta > 0$, the Hamiltonian $\tilde H$ on $Y_{\mathrm{cell}}$ satisfies all of the following on all sufficiently large even cell counts $N$:
1. **Extensive bulk branching deletion cost (NAF3 / Output C (8)):** Deleting the bare branching sum $-\kappa\sum_{a=0}^{N-1} Q_a$ raises the ground energy extensively:
   $$
   \min\operatorname{spec}_{K_{1,N}}\!\left(\tilde H + \kappa\sum_{a=0}^{N-1} Q_a\right) - \min\operatorname{spec}_{K_{1,N}}(\tilde H) \ge \frac{1}{2} c_{\mathrm{br}} N \qquad (c_{\mathrm{br}} > 0). \tag{F.1}
   $$
2. **Infrared stress-branch overlap test (`astra.md` (11)) passes on both $m = \pm 2$:** For every fixed $a > 0$ and $m \in \{+2, -2\}$,
   $$
   \liminf_{N\to\infty}\left|\big\langle e^{-a D_N}\tilde E_{m,N}\tilde\Omega_N,\ e^{-a D_N} B_{m,N}\tilde\Omega_N\big\rangle\right| > 0 \qquad \text{and} \qquad \sup_{N \ge 4}\big\|e^{-a D_N/2} B_{m,N}\tilde\Omega_N\big\| < \infty. \tag{F.2}
   $$
3. **Unit-ring tests (U), (S)/(H), (V) of [PR68.1](../neutral-reconstruction.md) all pass** on $K_{1,N}$ with $c_+ = c_- = 1/2$ and speed $v = 2\pi$ per cell.
4. **Complete failure of PR0 and complete absence of $\mathcal C$ from the scaling limit:** Every simple puncture $z \in \operatorname{Irr}(Z(\mathcal C))$ with $\operatorname{Hom}(Fz, 1) = 0$ (in particular every $\theta_z \ne 1$, which is nonempty for every nontrivial $\mathcal C$ by [neon.md Theorem 3(c) ⟨1⟩5](neon.md)) is confined to scaled energy
   $$
   D_{z,N} \ge (\Delta - \kappa) N \xrightarrow[N\to\infty]{} +\infty. \tag{F.3}
   $$
   Moreover, for **every** pair of cell-aligned windows $I = (I_1, I_2)$, the two-window charged-order relative entropy of [PR51.1 (2)](../charged-order.md) / [PR68.1 (O)](../neutral-reconstruction.md) satisfies
   $$
   f_N(I) = \log\mathcal D \ge \log 2 \qquad \text{identically for all } N. \tag{F.4}
   $$

*(Remark: Adding tiny couplings $-\gamma'\sum_\nu(|e_0\rangle\langle r_\nu \otimes i_1| + \text{h.c.})$ and $-\gamma'\sum_\nu(|e_0\rangle\langle i_1 \otimes r_\nu| + \text{h.c.})$ inside $\operatorname{Hom}(1, Y_{\mathcal C}^3)$ keeps $h_{\mathrm{g}}^{\mathrm{cell}}$ strictly inside the unit block with gap $\ge \Delta/2$, while simultaneously imparting strictly positive site density to every simple $b_\nu$ (NAF1) and unfiltered associator visibility (Output D (10)) on every cell.)*

**Proof (Lamport notation).**

**⟨1⟩1.** $h_{\mathrm{g}}^{\mathrm{cell}}$ has a unique ground vector $\phi_0 = c_0 e_0 + c_1 e_1 + c_2 e_2 \in \operatorname{Hom}(1, Y_{\mathcal C}^3)$ with $c_0, c_1, c_2 > 0$, eigenvalue $E_0(\kappa) < 0$, spectral gap $\ge \Delta/2$ above $E_0(\kappa)$, strict branching gain $c_{\mathrm{br}} := E_0(0) - E_0(\kappa) > 0$, and $h_{\mathrm{g}}^{\mathrm{cell}} \ge (\Delta - \kappa) 1$ on every nonunit simple block $\operatorname{Hom}(a, Y_{\mathcal C}^3)$ ($a \ne 1$).

**Proof.** On $\operatorname{span}\{e_0, e_1, e_2\}$, $h_{\mathrm{g}}^{\mathrm{cell}}$ has matrix $\begin{pmatrix} 0 & -\gamma & 0 \\ -\gamma & \Delta & -\kappa \\ 0 & -\kappa & \Delta\end{pmatrix}$ (since $Q_{\mathrm{br}} e_0 = 0$, $Q_{\mathrm{br}} e_1 = e_2$, $Q_{\mathrm{br}} e_2 = e_1$). Negating and adding $\Delta 1$ gives an irreducible entrywise nonnegative symmetric matrix, so by Perron–Frobenius its unique ground vector $\phi_0$ has $c_0, c_1, c_2 > 0$, and strictly lowers its ground eigenvalue when $\kappa$ increases from $0$ to $\kappa > 0$ (since $2 c_1 c_2 > 0$ gives $\frac{d}{d\kappa} E_0(\kappa) = -2 c_1 c_2 < 0$). Since $0 < \gamma, \kappa < \Delta/10$, Gershgorin places $E_0(\kappa) \in (-\gamma, 0)$ and the two excited eigenvalues in $(\frac{4}{5}\Delta, \frac{6}{5}\Delta)$, while all eigenvalues on $\operatorname{span}\{e_0, e_1, e_2\}^\perp$ (including every nonunit simple $a \ne 1$, since $e_0, e_1, e_2$ lie in the unit block) are $\ge \Delta - \kappa > \frac{9}{10}\Delta$.

**⟨1⟩2.** Assertion (F.1) holds for sufficiently small $\theta > 0$, and $P_{\mathrm{g}}(u^*(1 \otimes Q_{\mathrm{br}}) u) P_{\mathrm{g}} = (\alpha(\theta) O_{\mathrm{cr}} + \beta(\theta) 1_{Y_{\mathrm{cr}}}) \otimes P_{\mathrm{g}}$ with $\alpha(\theta) = c_0(c_1 + c_2)\theta + O(\theta^3) > 0$, where $P_{\mathrm{g}} := |\phi_0\rangle\langle\phi_0|$.

**Proof.** Because $u = P_+ \otimes e^{i\theta A_{\mathrm{br}}} + P_- \otimes e^{-i\theta A_{\mathrm{br}}}$ and $P_\pm = \frac{1}{2}(1 \pm O_{\mathrm{cr}}/\sqrt 2)$, setting $q_\pm(\theta) := \langle e^{\pm i\theta A_{\mathrm{br}}}\phi_0, Q_{\mathrm{br}} e^{\pm i\theta A_{\mathrm{br}}}\phi_0\rangle$ gives
$$
P_{\mathrm{g}}\big(u^*(1 \otimes Q_{\mathrm{br}}) u\big) P_{\mathrm{g}} = \big(q_+(\theta) P_+ + q_-(\theta) P_-\big) \otimes P_{\mathrm{g}} = \left(\frac{q_+(\theta) - q_-(\theta)}{2\sqrt 2}\, O_{\mathrm{cr}} + \frac{q_+(\theta) + q_-(\theta)}{2}\, 1_{Y_{\mathrm{cr}}}\right) \otimes P_{\mathrm{g}}.
$$
Since $i A_{\mathrm{br}} = |e_+\rangle\langle e_0| - |e_0\rangle\langle e_+|$ and $Q_{\mathrm{br}} e_0 = 0$, $Q_{\mathrm{br}} e_+ = e_+$, we have $[Q_{\mathrm{br}}, i A_{\mathrm{br}}] = |e_+\rangle\langle e_0| + |e_0\rangle\langle e_+|$ and hence
$$
q_\pm'(\theta)\big|_{\theta=0} = \pm\langle \phi_0, [Q_{\mathrm{br}}, i A_{\mathrm{br}}]\phi_0\rangle = \pm 2 c_0\langle e_+, \phi_0\rangle = \pm\sqrt 2\, c_0(c_1 + c_2) \ne 0.
$$
Thus $\alpha(\theta) := \frac{q_+(\theta) - q_-(\theta)}{2\sqrt 2} = c_0(c_1 + c_2)\theta + O(\theta^3) > 0$ for small $\theta > 0$. Moreover $\|u - 1\| \le \theta\|A_{\mathrm{br}}\| = \theta$. On $\operatorname{span}\{e_0, e_1, e_2\}^\perp$ we have $h_{\mathrm{g}}^{\mathrm{cell}} + \kappa Q_{\mathrm{br}} \ge (\Delta - \kappa) 1 > 0 > E_0(0)$ (since $\|Q_{\mathrm{br}}\| = 1$ and $\kappa < \Delta/10$), whereas on $\operatorname{span}\{e_0, e_1, e_2\}$ the operator $h_{\mathrm{g}}^{\mathrm{cell}} + \kappa Q_{\mathrm{br}}$ equals $h_{\mathrm{g}}^{\mathrm{cell}}|_{\kappa=0}$ with minimum eigenvalue $E_0(0)$. Hence $\min\operatorname{spec}(h_{\mathrm{g}}^{\mathrm{cell}} + \kappa Q_{\mathrm{br}}) = E_0(0)$ identically, and by unitary invariance under $W$ and ⟨1⟩1,
$$
\min\operatorname{spec}\!\left(\tilde H + \kappa\sum_{a=0}^{N-1} Q_a\right) - \min\operatorname{spec}(\tilde H) = \min\operatorname{spec}\!\left(H_0 + \kappa\sum_{a=0}^{N-1} W^* Q_a W\right) - \min\operatorname{spec}(H_0)
$$
$$
\ge \min\operatorname{spec}\!\left(H_0 + \kappa\sum_{a=0}^{N-1} Q_a\right) - \min\operatorname{spec}(H_0) - 2\kappa\theta\|Q_{\mathrm{br}}\| N = (c_{\mathrm{br}} - 2\kappa\theta\|Q_{\mathrm{br}}\|) N \ge \frac{1}{2} c_{\mathrm{br}} N
$$
for $\theta \le c_{\mathrm{br}}/(4\kappa\|Q_{\mathrm{br}}\|)$.

**⟨1⟩3.** On the critical Ising chain $H_{\mathrm{cr}} = -\sum_{j=0}^{2N-1}(Z_j Z_{j+1} + X_j)$, the ground state $\Omega_{\mathrm{cr}}$ is simple, lies in the even parity sector $\Pi_X = \prod_{j=0}^{2N-1} X_j = +1$, and for $O_{m,N}^{\mathrm{cr}} := N\sum_{a=0}^{N-1} e^{2\pi i m a/N} O_{\mathrm{cr}, a}$, every fixed $a > 0$, and $m \in \{+2, -2\}$:
$$
\liminf_{N\to\infty}\operatorname{Re}\big\langle e^{-a D_{\mathrm{cr}}} E_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}},\ e^{-a D_{\mathrm{cr}}} O_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}}\big\rangle \ge \frac{\pi^2}{2} e^{-8\pi a} > 0, \qquad \sup_{N \ge 4}\big\|e^{-a D_{\mathrm{cr}}/2} O_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}}\big\| < \infty. \tag{F.5}
$$

> **⟨2⟩1.** Define the $4N$ Jordan–Wigner Majoranas $\gamma_{2j} = (\prod_{r < j} X_r) Z_j$, $\gamma_{2j+1} = (\prod_{r < j} X_r) Y_j$ ($0 \le j < 2N$), and $m_r := -i\gamma_r\gamma_{r+1}$ with $\gamma_{4N} := -\gamma_0$ on $\Pi_X = +1$. Then on $\Pi_X = +1$, $H_{\mathrm{cr}} = \sum_{r=0}^{4N-1} m_r$, $h_{\mathrm{cr}, a} = \sum_{s=0}^3 m_{4a+s}$, $O_{\mathrm{cr}, a} = m_{4a} + m_{4a+1}$, and the 1-Majorana shift $S_{\mathrm{Maj}}$ ($S_{\mathrm{Maj}}\gamma_r S_{\mathrm{Maj}}^* = \gamma_{r+1}$) is unitary, commutes with $H_{\mathrm{cr}}$, and fixes $\Omega_{\mathrm{cr}}$ up to phase.
>
> **Proof.** Direct Pauli algebra gives $-i\gamma_{2j}\gamma_{2j+1} = -X_j$, $-i\gamma_{2j+1}\gamma_{2j+2} = -Z_j Z_{j+1}$, and $-i\gamma_{4N-1}\gamma_0 = \Pi_X Z_{2N-1} Z_0$. Diagonalizing via $c_k := (8N)^{-1/2}\sum_{r=0}^{4N-1} e^{-ikr}\gamma_r$ for $k \in \frac{\pi}{2N}(\mathbb Z + \frac{1}{2}) \cap (0, \pi)$ yields $H_{\mathrm{cr}}|_{\Pi_X = +1} = \sum_{k > 0} 4\sin k\,(c_k^* c_k - 1/2)$ with ground energy $-2\csc(\pi/(4N))$; on $\Pi_X = -1$ the periodic modes $k \in \frac{\pi}{2N}\mathbb Z \cap (0, \pi)$ give ground energy $-2\cot(\pi/(4N)) > -2\csc(\pi/(4N)) + \frac{\pi}{4N} - O(N^{-3})$. Thus $\Omega_{\mathrm{cr}}$ is the unique NS Fock vacuum ($c_k\Omega_{\mathrm{cr}} = 0$). Both $h_{\mathrm{cr}, a}$ and $O_{\mathrm{cr}, a}$ commute with $\Pi_X$.
>
> **⟨2⟩2.** Set $M_p := N\sum_{r=0}^{4N-1} e^{2\pi i p r/(4N)} m_r$ and $\zeta := e^{-i\pi m/(2N)}$ ($m = \pm 2$). Then on $\Omega_{\mathrm{cr}}$,
> $$
> E_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}} = \sum_{q=0}^3 c_q(E) M_{m+qN}\Omega_{\mathrm{cr}}, \qquad O_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}} = \sum_{q=0}^3 c_q(O) M_{m+qN}\Omega_{\mathrm{cr}},
> $$
> where $c_q(E) = \frac{1}{4}\sum_{s=0}^3 (-i)^{sq}\zeta^s$, $c_q(O) = \frac{1}{4}(1 + (-i)^q\zeta)$, and the four vectors $M_{m+qN}\Omega_{\mathrm{cr}}$ ($q = 0, 1, 2, 3$) are mutually orthogonal after any function of $D_{\mathrm{cr}}$.
>
> **Proof.** The discrete Fourier identity $\frac{1}{4}\sum_{q=0}^3 e^{2\pi i q(r - s)/4} = \mathbf 1_{r \equiv s \pmod 4}$ yields $N\sum_{a=0}^{N-1} e^{2\pi i ma/N} m_{4a+s} = \frac{1}{4}\sum_{q=0}^3 e^{-2\pi i s(m + qN)/(4N)} M_{m+qN}$. Under $S_{\mathrm{Maj}}$, $M_{m+qN}\Omega_{\mathrm{cr}}$ carries eigenvalue $e^{2\pi i m/(4N)} i^q$ (distinct for $q = 0, 1, 2, 3$), and $[S_{\mathrm{Maj}}, D_{\mathrm{cr}}] = 0$.
>
> **⟨2⟩QED.** Evaluate each sector $q \in \{0, 1, 2, 3\}$ for $m = +2$ (and identically for $m = -2$ by conjugation):
> - $q = 0$: $c_0(E) = 1 + O(N^{-1})$, $c_0(O) = \frac{1}{2} + O(N^{-1})$. In $M_2\Omega_{\mathrm{cr}}$, the unique positive pair $k_1 + k_2 = \frac{\pi}{N}$ is $\{k_1, k_2\} = \{\frac{\pi}{4N}, \frac{3\pi}{4N}\}$, with scaled energy $D_{\mathrm{cr}} = 4N(\sin\frac{\pi}{4N} + \sin\frac{3\pi}{4N}) \to 4\pi$ and squared norm $16 N^2 \sin^2(\frac{\pi}{4N}) \to \pi^2$. Hence $\|e^{-a D_{\mathrm{cr}}} M_2\Omega_{\mathrm{cr}}\|^2 \to \pi^2 e^{-8\pi a}$ (giving $c_+ = c_- = 1/2$ at $v = 2\pi$!).
> - $q \in \{1, 3\}$: Any pair $k_1, k_2 \in (0, \pi)$ with $k_1 + k_2 \equiv \pm\pi/2 + O(N^{-1})$ satisfies $\sin k_1 + \sin k_2 \ge 1 - O(N^{-1})$, so $D_{\mathrm{cr}} \ge 3N$ eventually and $\|e^{-a D_{\mathrm{cr}}/2} M_{2 + qN}\Omega_{\mathrm{cr}}\| \le 4 N^2 e^{-3aN/2} \to 0$.
> - $q = 2$: $c_2(E) = \frac{1}{4}(1 - \zeta)(1 + \zeta^2) = \frac{1}{2}(1 - \zeta) + O(N^{-2})$ and $c_2(O) = \frac{1}{4}(1 - \zeta)$, so $|c_2(O)|^2 = \frac{\pi^2}{16 N^2} + O(N^{-4})$, $\operatorname{Re}(\overline{c_2(E)} c_2(O)) = \frac{\pi^2}{8 N^2} + O(N^{-4}) > 0$, and $|\operatorname{Im}(\overline{c_2(E)} c_2(O))| = O(N^{-3})$. Each pair $(k, \pi + \frac{\pi}{N} - k)$ ($k \in (\frac{\pi}{N}, \pi)$) has amplitude $|-2i N(e^{-ik_2} - e^{-ik_1})| \le 4N$ and scaled energy $D(k) = 4N(\sin k + \sin(k - \frac{\pi}{N}))$, with $\sum_{k \in (\pi/N, \pi)} e^{-a D(k)} \le C_a < \infty$ uniformly in $N$ (using $\sin k \ge \frac{2}{\pi} k$ on $(\frac{\pi}{N}, \frac{\pi}{2}]$ and $\sin(k - \frac{\pi}{N}) \ge \frac{2}{\pi}(\pi - k)$ on $(\frac{\pi}{2}, \pi)$). Thus $\|e^{-a D_{\mathrm{cr}}/2} M_{2+2N}\Omega_{\mathrm{cr}}\|^2 \le 16 C_a N^2$, so $|c_2(O)|^2 \|e^{-a D_{\mathrm{cr}}/2} M_{2+2N}\Omega_{\mathrm{cr}}\|^2 = O(1)$ uniformly and the $q = 2$ inner-product contribution has strictly nonnegative real part (and $O(N^{-1}) \to 0$ imaginary part).
>
> Summing $q = 0, 1, 2, 3$ proves both inequalities of (F.5).

**⟨1⟩4.** Assertions (F.2) and item 3 hold.

**Proof.** Because $W = \bigotimes_{b=0}^{N-1} u_b$ is a product of 1-cell unitaries and $\tilde h_a = (u_a \otimes u_{a+1})(h_{\mathrm{cr}, a}\otimes 1 + 1\otimes h_{\mathrm{g}, a}^{\mathrm{cell}})(u_a^* \otimes u_{a+1}^*)$, conjugating by $W^*$ yields $W^*\tilde h_a W = h_{\mathrm{cr}, a}\otimes 1 + 1 \otimes h_{\mathrm{g}, a}^{\mathrm{cell}}$ on every cell $a$, transforms $\tilde\Omega_N \mapsto \Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}}$ ($\Omega_{\mathrm{g}} = \phi_0^{\otimes N}$), $D_N \mapsto D_{\mathrm{cr}} \otimes 1 + 1 \otimes N(H_{\mathrm{g}} - N E_0(\kappa))$, and $W^* B_{m,N} W (\Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}}) = \alpha(\theta) O_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}} + \xi_\perp$, where $\xi_\perp$ lies in $\Omega_{\mathrm{g}}^\perp$ (where $H_{\mathrm{g}} - N E_0(\kappa) \ge \Delta/2$) with $\|\xi_\perp\| \le N^2\|Q_{\mathrm{br}}\|$. Thus $\|e^{-a D_N/2}\xi_\perp\| \le N^2\|Q_{\mathrm{br}}\| e^{-a\Delta N/4} \to 0$. Similarly, because $h_{\mathrm{g}, a}^{\mathrm{cell}}\Omega_{\mathrm{g}} = E_0(\kappa)\Omega_{\mathrm{g}}$ is constant in $a$ and $\sum_{a=0}^{N-1} e^{2\pi i m a/N} = 0$ for $m = \pm 2$ ($N \ge 4$), we have $W^*\tilde E_{m,N}\tilde\Omega_N = E_{m,N}^{\mathrm{cr}}\Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}}$ identically. Combining with (F.5) and $\alpha(\theta) > 0$ proves (F.2).

For item 3, on $K_{1,N}$ the trace of $e^{-b N(H_{\mathrm{g}} - N E_0(\kappa))}$ lies in $[1, (1 + D^3 e^{-b\Delta N/2})^N] \to 1$ exponentially fast for every fixed $b > 0$, so unit heat purity **(U)**, shrinking-window local preparation **(S)** (by [PR65 §2](../free-preparation.md)), and static three-harmonic response **(V)** hold identically to critical Ising.

**⟨1⟩5.** Assertions (F.3) and (F.4) hold.

**Proof.** Take any simple $z \in \operatorname{Irr}(Z(\mathcal C))$ with $\operatorname{Hom}(Fz, 1) = 0$. Since $W = u^{\otimes N}$ is a unitary in $\operatorname{End}(Y_{\mathrm{cell}}^{\otimes N})$, $D_{z,N}$ is unitarily equivalent to $D_{\mathrm{cr}} \otimes 1 + 1 \otimes N(H_{\mathrm{g}, z} - N E_0(\kappa))$ on $K_{z,N} = Y_{\mathrm{cr}}^{\otimes N} \otimes \operatorname{Hom}_{\mathcal C}(Fz, (Y_{\mathcal C}^3)^{\otimes N})$. Because $1^{\otimes N} = 1$ has $\operatorname{Hom}(Fz, 1) = 0$, every simple decomposition of $(Y_{\mathcal C}^3)^{\otimes N}$ supporting a nonzero morphism from $Fz$ must contain at least one cell $a$ in a nonunit simple $c \ne 1$. By ⟨1⟩1, $h_{\mathrm{g}, a}^{\mathrm{cell}} \ge (\Delta - \kappa) 1$ on that cell and $h_{\mathrm{g}, b}^{\mathrm{cell}} \ge E_0(\kappa) 1$ on every other cell, so $H_{\mathrm{g}, z} - N E_0(\kappa) \ge \Delta - \kappa - E_0(\kappa) > \Delta - \kappa$, proving (F.3).

For (F.4), $W = u^{\otimes N}$ is a cell-local unitary automorphism of every cell-interval algebra $\mathcal A_N(I_1), \mathcal A_N(I_2), \mathcal A_N(J_1), \mathcal A_N(J_2)$, hence leaves $f_N(I)$ invariant. On $\Omega_{\mathrm{cr}} \otimes \Omega_{\mathrm{g}}$, the algebra $N = \mathcal A_N(I_1) \vee \mathcal A_N(I_2)$ splits as $N_{\mathrm{cr}} \otimes N_{\mathcal C}$ and $M' = M'_{\mathrm{cr}} \otimes M'_{\mathcal C}$, where $N_{\mathrm{cr}} = B(\mathcal H_{I_1 \cup I_2}^{\mathrm{cr}})$ and $M'_{\mathrm{cr}} = B(\mathcal H_{J_1 \cup J_2}^{\mathrm{cr}})$ are complementary full matrix algebras (trivial category $\mathrm{Vec}$). By Schmidt decomposition of the pure vector $\Omega_{\mathrm{cr}}$, $S(\omega_{\mathrm{cr}}|_{N_{\mathrm{cr}}}) = S(\omega_{\mathrm{cr}}|_{M'_{\mathrm{cr}}})$ identically. Meanwhile $\Omega_{\mathrm{g}} = \phi_0^{\otimes N}$ lies purely in the trivial charge block $1$ on every interval, so $\widehat S_{\omega_{\mathrm{g}}}(I_1, I_2) = \widehat S_{\omega_{\mathrm{g}}}(J_1, J_2) = 0$. Therefore [PR51.1 (2)](../charged-order.md) gives $f_N(I) = \log\mathcal D + 0 - 0 = \log\mathcal D$. Finally, every nontrivial unitary fusion category has $\mathcal D \ge 2$ (if $|\operatorname{Irr}(\mathcal C)| \ge 3$ then $\mathcal D \ge 3$; if $|\operatorname{Irr}(\mathcal C)| = 2$ then either $\mathcal D = 1 + 1 = 2$ or $d_a \ge \varphi$ giving $\mathcal D \ge 1 + \varphi^2 > 3.6$). Thus $f_N(I) = \log\mathcal D \ge \log 2$.

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩5 prove Theorem F1. $\blacksquare$

---

## 4. Universal All-Category Schmidt-Tail and Cut-Respecting Refinement Obstruction (*proposed pending independent review*)

Motivated by [PR95](../refinement-energy.md), [PR99](../detail-charge.md), and the pure-state invariance of $f_N(I)$ revealed in Theorem F1, we prove a universal all-category entanglement and tree-tensor-network obstruction for PR1 Test 1 + (I).

**Theorem R1 (Universal Schmidt-Tail and Cut-Respecting Block-Isometry Obstruction — *proposed pending independent review*).**

**Inputs.** Let $\mathcal C$ be any nontrivial unitary fusion category ($\mathcal D > 1$), $Y \supset 1$ any generating site, and $S_n$ any fixed finite-range translation-invariant Hamiltonian on an unbounded schedule. For any fixed proper arc $I$ with nonempty interior and complement $I^c$ (rounded to cells), let $S_{n, I} = \bigoplus_{a \in \operatorname{Irr}(\mathcal C)} \rho_{n, I, a}$ be the reduced density of the unit ground $\Omega_n \in K_{1,n}$ on $\mathcal A_n(I)$ (against the ordinary block traces), and let $\lambda_1(\rho_{n,I}) \ge \lambda_2(\rho_{n,I}) \ge \cdots \ge 0$ be the combined nonincreasing list of all eigenvalues of $S_{n,I}$ across all simple blocks $a \in \operatorname{Irr}(\mathcal C)$ ($\sum_k \lambda_k(\rho_{n,I}) = 1$).

**Output (Theorem R1).**
1. **Unbounded Schmidt tails under PR1 Test 1 + (I).** If $S_n$ satisfies PR1 Test 1 and PR1 (I) on the schedule (no PR1 (II) or (III) needed), then for **every** fixed proper arc $I$ and **every** fixed integer $r_0 \ge 1$,
   $$
   \liminf_{n\to\infty} \sum_{k > r_0} \lambda_k(\rho_{n, I}) > 0. \tag{R.1}
   $$
   In particular, the total Schmidt rank $r_n(I) := \operatorname{rank}(S_{n,I}) \to +\infty$, and no sequence of vacua $\Omega_n$ asymptotically supported on a fixed finite Schmidt rank (including any fixed-bond-dimension MPS) can satisfy PR1 Test 1 + (I).
2. **Exact invariance of $f_\Omega(I)$ and failure of cut-respecting categorical tree tensor networks.** Let $V_m := w_m^{\otimes N_m} : K_{1, N_m} \to K_{1, 2 N_m}$ be any site-wise categorical block isometry ($w_m : Y \to Y^{\otimes 2}$, $w_m^* w_m = 1_Y$). Then for any unit vector $\Omega \in K_{1, N_m}$ and any coarse-aligned four-arc partition $I = (I_1, J_1, I_2, J_2)$ satisfying [PR51 (F)](../charged-order.md),
   $$
   f_{V_m\Omega}(I) = f_\Omega(I) \qquad \text{and} \qquad \operatorname{spec}\big(S_{2N_m, I_1}(V_m\Omega)\big) = \operatorname{spec}\big(S_{N_m, I_1}(\Omega)\big) \text{ (up to zeros)}. \tag{R.2}
   $$
   Consequently, no sequence of ground states $\Omega_{N_0 2^m} = V_{m-1}\cdots V_0 \Omega_{N_0}$ generated from a fixed base size $N_0$ by cut-respecting categorical block isometries (with arbitrary intra-block charge mixing, generalizing [PR99](../detail-charge.md) to all $\mathcal C$) can satisfy PR1 Test 1 + (I).

**Proof (Lamport notation).**

**⟨1⟩1.** For any $n$ and any fixed integer $r_0 \ge 1$, let $P_n \in \mathcal A_n(I)$ project onto the top $r_0$ eigenvectors of $S_{n, I}$ and $P_n' \in \mathcal A_n(I^c)$ project onto the top $r_0$ eigenvectors of $S_{n, I^c}$. Then $P_n$ and $P_n'$ commute, $\langle \Omega_n, (1 - P_n)\Omega_n\rangle = \langle \Omega_n, (1 - P_n')\Omega_n\rangle = \sum_{k > r_0} \lambda_k(\rho_{n, I})$, and the global rank of $Q_n^{\mathrm{tot}} := P_n P_n'$ on $K_{1,n}$ satisfies
$$
\operatorname{rank}_{K_{1,n}}(Q_n^{\mathrm{tot}}) \le r_0^2. \tag{R.3}
$$

**Proof.** Decompose $K_{1,n} \cong \bigoplus_{a \in \operatorname{Irr}(\mathcal C)} H_{a, I} \otimes H_{\bar a, I^c}$ where $H_{a, I} = \operatorname{Hom}(a, Y^{|I|})$, $H_{\bar a, I^c} = \operatorname{Hom}(\bar a, Y^{|I^c|})$, $\mathcal A_n(I) = \bigoplus_a B(H_{a,I}) \otimes 1$, and $\mathcal A_n(I^c) = \bigoplus_a 1 \otimes B(H_{\bar a, I^c})$. Writing $\Omega_n = \bigoplus_a \Omega_{n, a}$, the reduced densities $\rho_{n, I, a}$ and $\rho_{n, I^c, \bar a}$ are the two partial traces of $|\Omega_{n, a}\rangle\langle\Omega_{n, a}|$, hence have identical nonzero spectrum (counting multiplicities). Thus $\tau_n(r_0) := \sum_{k > r_0} \lambda_k(\rho_{n, I}) = \langle \Omega_n, (1 - P_n)\Omega_n\rangle = \langle \Omega_n, (1 - P_n')\Omega_n\rangle$. Writing $P_n = \bigoplus_a P_{n, a} \otimes 1$ with $r_a := \operatorname{rank}_{H_{a,I}}(P_{n, a})$ and $P_n' = \bigoplus_a 1 \otimes P'_{n, \bar a}$ with $r'_a := \operatorname{rank}_{H_{\bar a, I^c}}(P'_{n, \bar a})$, we have $\sum_a r_a \le r_0$ and $\sum_a r'_a \le r_0$, whence
$$
\operatorname{rank}_{K_{1,n}}(P_n P_n') = \sum_{a \in \operatorname{Irr}(\mathcal C)} r_a r'_a \le \left(\sum_a r_a\right)\left(\sum_a r'_a\right) \le r_0^2.
$$

**⟨1⟩2.** Assertion (R.1) holds.

**Proof.** Suppose for contradiction that $\liminf_n \tau_n(r_0) = 0$ for some fixed integer $r_0 \ge 1$. Pass to a subsequence along which $\tau_n(r_0) \to 0$, and then to a [PR2 V4–V5](../vacuum.md) extraction (using [PR3 M2](../overlap.md)). Since $\mathcal C$ is nontrivial, $\mathcal D(Z(\mathcal C)) = \mathcal D(\mathcal C)^2 > 1$, so PR1 Test 1 supplies a surviving nonunit simple $p \in Z(\mathcal C)$ and the joint gap $g > 0$, whence [PR2 V5](../vacuum.md) gives $\dim H_1 = \infty$. Choose a fixed cutoff $E < \infty$ such that $\dim(1_{[0, E]}(H_{\mathrm{lim}}|_{H_1})) \ge r_0^2 + 1$; by ordered heat convergence ([PR2 V4 step 1](../vacuum.md)), $\operatorname{rank}(P_{1,n}(E)) \ge r_0^2 + 1$ for all sufficiently large $n$ in the extraction.

Let $L_0$ be a fixed generation length such that every simple $a \in \operatorname{Irr}(\mathcal C)$ occurs in $Y^{L_0}$. Once $n$ is large enough that $|I| \ge L_0$ and $|I^c| \ge L_0$, every summand $H_{a, I} \otimes H_{\bar a, I^c}$ of $K_{1,n}$ is nonzero, so $\pi_{1,n} : \operatorname{End}(Y^{|I|}) \to B(K_{1,n})$ and $\pi_{1,n} : \operatorname{End}(Y^{|I^c|}) \to B(K_{1,n})$ are faithful $*$-isomorphisms onto their images. Thus $1 - P_n$ and $1 - P_n'$ lift uniquely to projections $F_n \in \mathcal A_n(I)$ and $F_n' \in \mathcal A_n(I^c)$ on the joint space $K_n$ with $\langle \Omega_n, F_n\Omega_n\rangle = \langle \Omega_n, F_n'\Omega_n\rangle = \tau_n(r_0) \to 0$. Since both $I$ and $I^c$ are proper arcs with nonempty interior and positive complement, [PR2 V2 statement 1](../vacuum.md) gives $\|P_n(E) F_n P_n(E)\| \to 0$ and $\|P_n(E) F_n' P_n(E)\| \to 0$ on $K_n$; compressing to the $p = 1$ summand yields $\|P_{1,n}(E)(1 - P_n) P_{1,n}(E)\| \to 0$ and $\|P_{1,n}(E)(1 - P_n') P_{1,n}(E)\| \to 0$. Since $0 \le 1 - P_n P_n' \le (1 - P_n) + (1 - P_n')$, we obtain $\|P_{1,n}(E)(1 - Q_n^{\mathrm{tot}}) P_{1,n}(E)\| \to 0$. Once this norm is strictly less than $1$, $Q_n^{\mathrm{tot}}|_{\operatorname{ran} P_{1,n}(E)}$ is injective, forcing $\operatorname{rank}(P_{1,n}(E)) \le \operatorname{rank}(Q_n^{\mathrm{tot}}) \le r_0^2$ by (R.3), a contradiction.

**⟨1⟩3.** Assertion (R.2) and the TTN obstruction hold.

**Proof.** On any coarse-aligned interval $I_r$ of $|I_r|$ sites, $w_m^{\otimes |I_r|} : Y^{|I_r|} \to Y^{2|I_r|}$ is a categorical isometry, hence induces an isometric embedding $W_{i_r} : \operatorname{Hom}(i_r, Y^{|I_r|}) \hookrightarrow \operatorname{Hom}(i_r, Y^{2|I_r|})$ on each simple block $i_r \in \operatorname{Irr}(\mathcal C)$. In the exact [PR51.1 ⟨1⟩1](../charged-order.md) decomposition, $V_m$ acts as $\bigoplus_{i,j} W_i \otimes W'_j \otimes 1_{L_{ij}}$, so the reduced density of $V_m\Omega$ on each simple block $i$ of $N = \mathcal A(I_1) \vee \mathcal A(I_2)$ (and each block $j$ of $M'$, and each block $a$ of $\mathcal A(I_1)$) is unitarily conjugate by an isometry to that of $\Omega$ (padded by zeros). Hence all nonzero spectra and block probabilities $p_i$ are identical, giving (R.2). Iterating $V_{m-1}\cdots V_0\Omega_{N_0}$ keeps the Schmidt rank across any coarse-aligned proper arc $I_1$ bounded by the fixed constant $r_0 := \dim\operatorname{End}(Y^{|I_1|})$ for all $m \ge 0$, contradicting (R.1).

**⟨1⟩QED.** Steps ⟨1⟩1–⟨1⟩3 prove Theorem R1. $\blacksquare$

---

## 5. Synthesis on the General Critical-Selection Step and Exact Remaining Gap

Combining the validated obstructions of `astra.md` §§1, 5 (Outputs **A, F–H**), our prior [neon.md](neon.md) Theorems **1–6**, and the new results above (**Theorem A+, Corollary H+, Theorem F1, Theorem R1**), we obtain a complete map of what is now **rigorously proved** vs what remains **open**:

### 5.1 Mechanisms Now Rigorously Ruled Out (Universally for Every Nontrivial $\mathcal C$)
1. **Exact or sub-Casimir clock coherence** ($\Phi_n(h) = o(1/n)$, or exact $K_j\Omega = 0$ with arbitrary commuting finite-alphabet $A_j$): **Refuted** (Theorem 1, Output A, Theorem A+).
2. **Sublinear conserved mobile heads** ($1 \le M_0(n) = o(n)$): **Refuted** (Theorem 2).
3. **Inert finite-density transport, pure hopping ($|\mu|<2$), commuting Q-system branching ($1-P$), or any $o(n)$ (even state-level) perturbation of an extensive-entropy active-word commutant**: **Refuted** (Theorem 3, Outputs F–H, Corollary H+).
4. **Purely neutral / local energy, branching, visibility, or stress-branch overlap selection criteria** (NAF1–NAF3, Output C (8), Output D (10), Astra's IR test (11), and even PR68.1 (U)+(S)+(V) combined without (O)): **Falsified** as certificates of $\mathcal C$-participation or criticality (Theorem F1).
5. **Fixed-bond-dimension MPS and cut-respecting categorical tree tensor networks / block-isometry refinements** (even with arbitrary intra-block charge mixing): **Refuted** (Theorem R1).
6. **Generic positive-turn self-dual branching bonds without a critical tuning rule** (including 1-site translation-invariant bonds passing all three PR103 (1) tests): **Insufficient** ([PR103.4 step 5](../branching-turn.md), [PR101](../unbranched-mobile.md), [PR66](../massive-certificate.md), [PR90–91](../large-loop-bound.md)).

### 5.2 Exact Remaining Open Gap for PR0

Inside the frustrated, strictly positive turned branching-clock cones constructed for every nontrivial $\mathcal C$ (our canonical Theorem 4 / §4 alternating cell model in [neon.md](neon.md) and Astra's Output B–C), **all** of the above obstructions are avoided and PR1 reduces equivalently via [PR68.1](../neutral-reconstruction.md) to the four unit-ring measurements **(U), (S)/(H), (O), (V)**.

The **exact remaining unsolved step** is a **non-integrable all-category critical-selection and certification theorem**:
1. **Fixed-coupling critical selection:** Specifying (from the finite categorical data of $\mathcal C$, with no size-dependent coupling and no supplied CFT or integrable seed) a coupling point $T_* \in \mathcal K_{\mathcal C}$ inside the frustrated positive-turn branching cone that avoids massive phases ([PR66](../massive-certificate.md)), first-order coexistence / hidden phases ([PR15](../coexistence.md), [PR90–91](../large-loop-bound.md)), and unequal speeds ([PR14](../families.md)). By Theorem F1, any valid selection functional **must** couple directly to **two-window charged deconfinement** $f_N(I) < \log 2$ (PR68.1 (O)) rather than purely neutral energy/branching observables.
2. **Uniform scale-invariant certification:** Proving **(U), (S)/(H), (O), (V)** uniformly as $N \to \infty$ for that fixed $T_*$—which by Theorem R1 necessarily requires a **cut-crossing, charge-mixing renormalization/refinement mechanism** (extending the *small implies near* refinement-complex programme of [PR95](../refinement-energy.md) and [PR108–PR110](../refinement-complex.md) beyond the quadratic Ising neighborhood to interacting non-integrable categories beyond the [PR70](../closure-limits.md) closure barrier, such as Haagerup $\mathcal H_3$).

Proving those two steps for arbitrary nontrivial unitary fusion categories $\mathcal C$ remains genuinely open.
