# Does the first reflected branching candidate meet the selection tests?

**PR121 · Proposal · 22 December 2026.** Historical independent check by Neon of PR117 §§6–11, with new proposed arguments. [PR122 §7](astra-followup.md#7-second-audit-independent-pointed-bound-and-comparison-of-the-two-graph-proofs) corrects the pointed confinement argument. The signed findings apply to the pinned submission. The full [PR117 submission](astra.md) has SHA-256 `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff`. [Guide and source provenance](README.md) · [Claim register](../../README.md)

---

## Executive Verdict and Summary

1. **Signed Independent Referee Verdict on `astra.md` §§6–11 (Outputs I, J, J1–J4, K, L, M, N): ACCEPTED within exact stated scopes (§1).**
   Every numbered step, equation, constant, and citation across §§6–11 (`lines 482–1116`, SHA-256 `171684479e1fcdc4fe301cb5ed9f20ad4cad19871fa7b6e91afd2ee4bfb29cfe`) was adversarially checked and holds within its stated scope. In particular:
   - The physical sign-winding pulse `(19)` and crossing-path bound `(20)` in §6 are valid.
   - The hidden free-group obstruction (Output J, J1–J4 in §7) refuting the external-triple candidate on noncyclic $\Gamma$-graded categories is completely airtight.
   - The shared-root compressed-multiplicity repair (Output K–L in §8, eq. `(31)`) genuinely removes every group-grading lift to a free group, and the perturbed rigidity theorem (Output M in §9, eq. `(32)`) genuinely blocks all PR83 terminal unit-column paths for starts with zero central-unit multiplicity.
   - The proper-arc sign-pulse persistence bound (Output N in §10, eqs. `(33)–(35)`) is valid.

2. **Decisive Verdict on Astra's §11 All-Category Conjecture: REFUTED (*proposed pending independent review*, Theorem C1, §2).**
   We prove **Theorem C1**: on **every** pointed unitary fusion category $\mathcal C = \mathrm{Vec}_G^\omega$ with $|G| = m \ge 6$ and arbitrary 3-cocycle $\omega \in H^3(G, U(1))$ (including **every** cyclic group $\mathbb Z_m$, $m \ge 6$, which escapes §7's noncyclic obstruction, as well as all nonabelian groups $|G| \ge 6$), Astra's exact §11 Hamiltonian $h_* = -\widetilde T$ on $Y = O \oplus U$ ($d = 8m^2 + 4m \ge 312$) confines **every** simple central puncture $z = (C, \pi) \in \operatorname{Irr}(Z(\mathcal C))$ supported on a nonidentity conjugacy class $C \ne \{1_G\}$ (equivalently $\operatorname{Hom}_{\mathcal C}(Fz, 1) = 0$) to a **uniform strictly positive microscopic mass gap**:
   $$
   \Lambda_1(\widetilde T, n) - \Lambda_z(\widetilde T, n) \ge c_1 > 0 \qquad (\text{all } n \in 4\mathbb N),
   $$
   where $c_1 = 0.006$ at $m = 6$ and $c_1 \ge 0.02$ for all $m \ge 7$ ($c_1 \to 0.23^-$ as $m \to \infty$). Consequently,
   $$
   \min\operatorname{spec} D_{z,n} = n\big(\Lambda_1(\widetilde T, n) - \Lambda_z(\widetilde T, n)\big) \ge c_1 n \xrightarrow[n\to\infty]{} +\infty.
   $$
   This **refutes PR1 Test 1** (bounded lowest energies for a generating set of $Z(\mathcal C)$, since the unexcluded punctures lie strictly inside the proper fusion subcategory $\operatorname{Rep}(G) \subsetneq Z(\mathcal C)$), refutes the second purity ratio of [PR10 T-C (4)](../pressure.md), is incompatible with PR1 (I) + joint gap + heat by [PR59](../order-quantization.md) / [PR68.1](../neutral-reconstruction.md), and **refutes Astra's §11 Conjecture**.

3. **Structural Resolution of the Questions on `(19)`, `(35)`, `(36)`, and Charged Order (§3).**
   - **No analytic route from `(19)` and `(35)` to charged order (O):** On the very same Hamiltonian $h_* = -\widetilde T$ for $\mathrm{Vec}_G^\omega$ ($|G| \ge 6$), **all** of Astra's Outputs B, C `(8)`, D `(10)`, K, L `(31)`, M `(32)`, and Output N `(19)`, `(33)–(35)` hold verbatim while every nonunit-charge puncture is confined by $D_{z,n} \ge c_1 n \to +\infty$. The structural reason is transparent: the conserved sign $q = \pm 1/2$ is already carried by the unit-charge vacancy doublet $O = 0_+ \oplus 0_-$, so `(19)` and `(35)` live in the trivial categorical charge sector even when all nonunit categorical charges decouple completely.
   - **Parametric confinement trap (Proposition C2):** To maintain the positive-turn stability margin $S(T) \ge (\beta/2)(1 - rr^*/D)$ around the dominant pair flip $J = (R R_0^* + R_0 R^*)/\sqrt{2d}$, Astra's parameter caps force $\beta = 1/(64d)$, $\mu = O(d^{-1/2})$, and $\lambda, \eta = O(d^{-1} b_0^{-1})$, whereas $J$ creates a **$d$-independent static pinning barrier** $c_0 \ge 0.49$ against any single unpaired occupied ($U$) defect. As soon as the defect-propagation parameter $\rho_{\mathrm{tot}} = 4/\sqrt d + 4\mu + 16\beta d + \rho_{\mathcal B}$ drops below $c_0$, confinement is forced unconditionally.
   - **Why `(36)` alone does not cure the obstruction:** Even proving `(36)` on the unit sector $K_{1,n}$ cannot rescue the §11 rule (which fails by *linear confinement* on $C \ne \{1_G\}$, not merely gap collapse). Avoiding this obstruction requires an all-category bond outside the weak-coupling $J$-dominated perturbative corner, with $O(1)$ (dimension-independent) charge-carrying kinetic/branching rates balanced against the pair-flip barrier; constructing and certifying such a family for PR0 remains **OPEN**.

---

## 1. Signed Adversarial Referee Audit of `astra.md` §§6–11

### 1.1 Exact SHA-256 Hashes Audited

The audited file is `astra.md` (`1116` lines, exact full-file SHA-256 `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff`). Sections §§1–5 were previously audited and accepted in [neon-followup.md §1](neon-followup.md).

| Scope | Lines (1-indexed, inclusive) | Bytes | SHA-256 |
|---|---:|---:|---|
| Full file (`astra.md`) | `1–1116` | `117626` | `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff` |
| §§6–11 combined | `482–1116` | `72788` | `171684479e1fcdc4fe301cb5ed9f20ad4cad19871fa7b6e91afd2ee4bfb29cfe` |
| §6 (Output I, eqs. `(19)–(20)`) | `482–580` | `9965` | `79618c1d1505cfd750e7bdd126391e51f876f28a4f212bb9e8eef9d828cfd1f1` |
| §7 (Output J, J1–J4, eqs. `(21)–(28)`) | `581–813` | `22876` | `323e08baa481349be478fc165795c0d713a52c804069c5fffa1af9afe860a0b` |
| §8 (Outputs K–L, eqs. `(29)–(31)`) | `814–952` | `16759` | `d31754669005d1b3b3186fcbba3f03810fb4e99e6ebc2c31583de7e950ec5a7f` |
| §9 (Output M, eq. `(32)`) | `953–1027` | `11496` | `fdbb23a984b8b34a26f37cf0b01ad0f1475a181e9f3b64a9d3afe05abfd78804` |
| §10 (Output N, eqs. `(33)–(35)`) | `1028–1094` | `7579` | `6a0696fe85f1ec9fb6cea50d0253d8ab42753690b05a2dd1a66f47c91f13f6e4` |
| §11 (Conjecture & bottleneck `(36)`) | `1095–1116` | `4113` | `8dc6f4187a363529a6239d5aee6f0d3a52dd2ff2ee5e895268b111e604d8a0f8` |

### 1.2 Section-by-Section Adversarial Verification

#### §6 — Output I (Two-Vacancy Orientation, Sign Winding `(19)`, Crossing Bound `(20)`)
- **Turn, cone, and variational estimates (`⟨1⟩1–⟨1⟩3`):** Valid. With $O = 0_+ \oplus 0_-$ ($d_O = 2$, $R_0 = |0_+0_-\rangle + |0_-0_+\rangle$), $S(J) = (P_{OU} + P_{UO})/\sqrt{2d}$, $\mu\|S(H_0)\| \le 1/(64\sqrt{2d})$, and $S(K - D^{-1}1) = P_{OO} + P_{UU} - rr^*/D$ keep $S(T) \ge (\beta/2)(1 - rr^*/D)$ and isolate the unit top on $\operatorname{span}\{R_0/\sqrt 2, R/\sqrt d\}$. Because $O$ is a sum of unit copies, $O$-matchings factor into ordinary multiplicity spaces without crossing $U$-strands; the extra $O$-trace closure divides the $\mathcal V^*\mathcal V$ mixed-placement term by $2$, reducing $M_* p/(2d)$ to $M_* p/(4d) > M_*/(80 d)$, while $J \le P_{OO} + e$ gives $\varphi(P_{UU} - e) \le 1 - p - \varphi(J) < 1/2$, confirming $q_* = M_*(\frac{1}{80 d} - \frac{1}{2(d^2 - 1)}) > 0$ for $d \ge 48$.
- **Charge lower bound & winding pulse (`⟨1⟩4–⟨1⟩5`, eq. `(19)`):** Valid. Checking every row of `(4)` with $q(0_+, B, C, Y) = +1/2$, $q(0_-, A, D, X) = -1/2$ (opposite on barred copies) confirms total charge conservation (row sums $0, +1, 0, 0$) and individual sign-exchange on rows 1 and 4. With $v = (1 \otimes q)r$, $\|v\|^2 = D/4$ and $v \perp r$, so $S(T/\rho) \ge vv^*$ for $\rho = 2\beta/D$. Applying [PR61.3 (5)](../interaction-seed.md#3-gaussian-bound-for-the-conserved-charge) on $N = n/2$ paired cells gives $D_n/(2\rho) \ge \frac{1}{2}\mathcal Q^2$, i.e., $D_n \ge \rho\mathcal Q^2$ and $\mathcal Q\Omega_n = 0$. In `⟨1⟩5`, the shift conjugation of $U_\pm = \exp(\pm\frac{2\pi i}{n}\sum_j j q_j)$ multiplies by $e^{\pm 2\pi i q_0} = -1$ on $\mathcal Q\Omega_n = 0$ (giving $U_\pm\Omega_n \perp \Omega_n$); conservation reduces each link conjugation (including the seam, where $e^{\pm 2\pi i q_0} = -1$ is scalar) to $e^{\mp i(2\pi/n) q_{j+1}} T_j e^{\pm i(2\pi/n) q_{j+1}}$, whose second derivative has norm $\le 4\|q\|^2\|T\| = \|T\|$, yielding mean microscopic deficit $\le \frac{1}{2}(2\pi/n)^2\|T\| \cdot n = 2\pi^2\|T\|/n$ and hence $0 < \min\operatorname{spec}(D_n|_{K_{1,n}\ominus\mathbb C\Omega_n}) \le 2\pi^2\|T\|$.
- **Crossing paths for $Fz = m\cdot 1$ (`⟨1⟩6`, eq. `(20)`):** Valid. Naturality of $e_a : Fz\otimes a \to a\otimes Fz$ at $s \to ab$ gives $U_s = U_b U_a$ (since $e_a$ acts first on $\mathbb C^m$, then $e_b$), matching $A_a \mapsto M_a$, $B_b \mapsto M_b$, $C_c \mapsto M_c$, $X_\ell \mapsto M_b M_a$, $Y_{r'} \mapsto M_c M_b$, $D_{a,b,c,s} \mapsto M_c M_b M_a$ on all four rows of `(4)` with no commutation required, Lipschitz constant $\le 3\pi$, and [PR83.2 (6)](../auxiliary-twist.md#2-a-terminal-unit) yielding $36\pi^2 m\|T\| n/(n-1)$.
- **Scope:** As Astra notes, `(20)` covers only the subcategory $Fz = m\cdot 1$, `(19)` gives no lower gap on $\mathcal Q = 0$, and the external-triple root indexing $D_{a,b,c,s}$ is fatal in §7.

#### §7 — Output J, J1–J4 (Hidden Free-Group Obstruction to the External-Triple Candidate)
- **§7.1 (Output J1 — Dyadic variance vanishing for bounded-end commuting contractions):** Valid.
  - `⟨1⟩1`: $\langle B\Omega, D B\Omega\rangle = \frac{1}{2}\langle\Omega, [B, [D, B]]\Omega\rangle$; by `(22)` and mutual commutation of $\{F_{\mathbf i}\}$, $[F_{\mathbf l}, [h_j, F_{\mathbf i}]] = 0$ unless $j \in \mathbf i \cap \mathbf l$, giving $\int x\,d\nu \le 2 k^2 \|h\| = C_k$.
  - `⟨1⟩2`: Exact Jacobi differentiation $C_j' = i[H - H'_j, C_j] + i\sum_{b\sim j}[[h_b, F(t)], h_j]$ and iterated Duhamel give the Lieb–Robinson bound $\|[e^{itH} F_{\mathbf i} e^{-itH}, h_j]\| \le C_k e^{v|t| - \operatorname{dist}(j, \mathbf i)}$, and separating the $\le k$ bonds of $\mathbf l$ gives the same bound for $\|[F(t), F_{\mathbf l}]\|$.
  - `⟨1⟩3`: Splitting close vs far tuple pairs at $R = \lceil 2vnT + 2\rceil$, using symmetry of the close set with $f_T(D) = (1 - \cos(TD))/(T^2 D) \ge 0$ and AM-GM, and summing over dyadic $T = 2^j/n \le 1/K$ (where $\sum_j T f_T(x)$ is uniformly bounded and $f_T(x) \ge x/4$ on $(0, K]$) yields $\int_{(0,K]} x\,d\nu = O_k(1/\log(n/K)) \to 0$, and `⟨1⟩QED` combines with the gap $g$ and `⟨1⟩1` to drive $\operatorname{Var}_\Omega(B) \to 0$.
- **§7.2 (Output J2 — No cyclic coset carries positive vacuum prefix fraction):** Valid.
  - `⟨1⟩1–⟨1⟩2`: Cayley-tree axis classification establishes torsion-freeness and root-closure of every maximal cyclic subgroup $H \le G$; hence any $g \in G$ stabilizing a finite set of left cosets fixes every member, supplying a $G$-equivariant deterministic choice function.
  - `⟨1⟩3–⟨1⟩4`: Restricting the closed height space $K_n^{\mathrm{cl}}$ ([L3 §2](../../tube-paths.md)) to total free word $1_G$ preserves simplicity of the unit vacuum and the joint scaled gap $g$; the height degree $\gamma$ at gap $0$ is independent of the sampled marks with probability $\sum_{\deg a = \gamma} d_a^2/\mathcal D > 0$. Changing reference gap left-translates all $x_j \mapsto b x_j$ and shifts $\gamma \mapsto \gamma\pi(b)^{-1}$, leaving `(25)` $1_{\{\gamma\pi(x) \in \pi(H)\}}$ invariant—which crucially also guarantees `(22)` when bond $h_{n-1}$ crosses gap $0 \notin \mathbf i$.
  - `⟨1⟩5`: Averaging threshold $t \in [\epsilon/4, \epsilon/2]$, bounding empirical sampling errors by Markov's inequality $\le 1/(k\delta^2)$, and using noncyclicity of $\Gamma$ (so $\pi(H) \subsetneq \Gamma$, giving conditional variance $\ge p_*(1-p_*) \ge p_*^2$) yields a contradiction with J1.
- **§7.3 (Output J3 — Bounded period $p$ and positive axis-neighborhood density $\delta_n$):** Valid.
  - `⟨1⟩1–⟨1⟩2`: Origin shifts along $\mathscr L$ change $t_j$ by multiples of $p$, making $Z = \exp(\frac{2\pi i}{np}\sum_j t_j)$ well-defined with shift multiplier $e^{2\pi i m/n}$. On any unwrapped move changing $t_{j+1}$, uniqueness of tree geodesics forces both old and new $x_{j+1}$ within $2L$ of $\mathscr L$ and $|\Delta t| \le 2L$, yielding `(28)`.
  - `⟨1⟩3` & `⟨1⟩QED`: Since $m p = t_n - t_0 \le L n \delta_n$ with $m \ge 1$ (nontrivial class!), $p \to \infty$ or $\delta_n \to 0$ forces $1 \le m = o(n)$ and $\delta_n/p^2 \to 0$, so for any fixed $R$, the $R$ vectors $\{Z^k\psi_n\}_{k=0}^{R-1}$ eventually carry distinct shift eigenvalues (hence are orthonormal) with uniformly bounded mean energies, contradicting $\sup_n \operatorname{Tr}(e^{-D_n}) < \infty$ via Jensen.
- **§7.4–§7.5 (Outputs J & J4):** Valid. By [L48 §1](../../universal-site.md), some tensor generator of $Z(\mathcal C)$ carries a nonidentity conjugacy class in $\Gamma$; its bounded bottom eigenvector in a single nontrivial free conjugacy class puts $\ge \delta/(2N_0)$ of its prefixes on an arc of length $\lfloor n/2\rfloor$ inside a coset from a fixed finite list of maximal cyclic subgroups, producing a neutral arc effect whose vacuum probability vanishes by J2, contradicting [PR2 V2 statement 1](../vacuum.md) (only PR1 spectral control and (I) are needed, not (II)–(III)). In §7.5, the external-triple arrows obey `(21)`, and strictly positive half-ring overlap $\operatorname{Tr}(P_{O^{n/2}} A) > 0$ from [PR103.1](../branching-turn.md) pins the simple unit vacuum to total free word $1_G$ even after branching perturbations.

#### §8 — Outputs K and L (Shared-Root Compressed-Multiplicity Repair, eqs. `(29)–(31)`)
- **§8.1 (Output K):** Valid. Retaining $M_x = \operatorname{span}\{R_{i'}, C_{j'}\} \subset \mathbb C^u \otimes \mathbb C^v$ ($\dim M_x = u + v - 1$, $R_{i'}^* R_{i''} = v\delta_{i',i''}$, $C_{j'}^* C_{j''} = u\delta_{j',j''}$, $R_{i'}^* C_{j'} = 1$) leaves all splitting maps in `(4)` intact with $d \ge 40$. Retaining both factors in Cauchy–Schwarz ($15/32 \le 2\sqrt{p(1-p)}$) tightens $p > 11/200$ ($4 \cdot \frac{11}{200}\cdot \frac{189}{200} = 0.2079 < 0.2197 = (15/32)^2$), keeping $q_* = M_*(\frac{11}{800 d} - \frac{1}{2(d^2 - 1)}) > 0$ for all $d \ge 40$. Projecting $e_{i'j'}$ onto $M_x$ gives $z = 1/u + 1/v - 1/(uv) > 0$ with exact Kronecker overlaps against rows and columns, preserving `(10)`.
- **§8.2 (Output L):** Valid. The four unit maps `(29)` preserve total sign charge $\mathcal Q$ and change both marks. Crucially, on $0_- U \to UU$ only negative rows 2 and 3 act (unaffected by $\alpha Z$, since $Z$ uses only rows 1 and 4 whose negative partners have source $U 0_-$), so the $0_-$ entry $b > 0$ of $\operatorname{ptr}_R(B_*^* B_*)$ is independent of $\alpha$, while the $0_+$ entry is $a(1-\alpha)^2 + \epsilon^2$ ($a > 0$), guaranteeing at most one equality among $\alpha \in \{\epsilon, \epsilon/2\}$. Distinctness of $u^2/2 \ne w^2/d$ ($w/u < 2$, $d \ge 40$) grades $P_O, P_U$, then `⟨1⟩2–⟨1⟩3` isolate $0_\pm$ and all coarse/simple role supports; $R_{i'}^* C_{j'} = 1 \ne 0$ collapses each $M_x$ to a scalar degree (`⟨1⟩4`); identity hops force $o_\pm$ central, and `(29)` collapses the normalized unit degrees to $1$, yielding `(31)` and excluding any lift of a nontrivial physical grading to a free group.

#### §9 — Output M (Auxiliary-Crossing Rigidity, eq. `(32)`)
- **Valid.** Because $\{R_{i'}\}$ are pairwise orthogonal and $\{C_{j'}\}$ are pairwise orthogonal, the source Gram of row 4 and target Gram of row 3 (using $\operatorname{ptr}_c^R(f_j f_{j''}^*) = (d_s/d_x)\delta_{j,j''}1_x$) are diagonal in the row and column lines with eigenvalues positive multiples of distinct squared multipliers $t^2$; similarly the four exterior-type Grams (isolated to role blocks first to exclude `(29)`) depend on disjoint sets of variables $t^2$. Thus the product polynomial is nonzero, and evaluating on a $(d_0 + 1)$-point interior grid per variable selects a finite passing tuple. Spectral projections pass every compatible auxiliary crossing $C$; $R_{i'}^* C_{j'} = 1$ collapses $C|_{Z M_x}$ to identity on $M_x$; `(29)` and unitors equate all normalized crossings $C'_L = C_L(V^{-\sigma}\otimes 1_a)$ to a single central structure $e_a$ (`(32)`). Continuity of the integer rank of the [L3 §2](../../tube-paths.md) central-averaging projection rules out any [PR83 (5)](../auxiliary-twist.md) terminal unit column from any central start with zero central-unit multiplicity.

#### §10 — Output N (Sign Transport and Proper-Arc Pulse Persistence, eqs. `(33)–(35)`)
- **Valid.** Because $R = R_{+-} + R_{-+}$ with $\|R_{+-}\|^2 = \|R_{-+}\|^2 = d/2$ and $\|R_{0,+-}\| = \|R_{0,-+}\| = 1$, the sign-pinched $J_{\mathrm{st}}$ has norm $1/2$, hence mean $\le \min((1 - \bar p)/2, \sqrt{\bar p(1-\bar p)}) \le 2/5$ (equality at $\bar p = 1/5$). Combined with $\|\widetilde T - J\| < 1/32$ and $\Lambda(\widetilde T)/n \ge 1/2 - \beta/D$, this proves `(33)`. Charge conservation on every link gives exact cosine averaging `(34)` and $\|T_{\mathrm{mov}}\| \le \|\widetilde T\|$. Partitioning the ramp $2\pi x$ into $l$ Lipschitz pieces shorter than $I$ and telescoping against $\|U_+\Omega_n - e^{i\theta}\Omega_n\| = \sqrt 2$ yields $1 - |\omega(A_n)|^2 \ge 1/l^2 = a_I$ and bounded mean energy $C_I$; Jensen gives `(35)` with $b_I = 2 C_I/a_I$, and sandwiching the second inequality of `(33)` by $e^{-uD_n}$ gives the unnormalised $\mathcal L(\widetilde Q)/n$ lower bound.

#### Signed Referee Verdict
> **Signed Referee Verdict (`neon`):** Outputs **I** (§6), **J, J1–J4** (§7), **K–L** (§8), **M** (§9), and **N** (§10) of `astra.md` (lines `482–1116`, exact full-file SHA-256 `4c151554790fe5e73e7685ce040070aac97fff080104c1c54b80e01810d5fbff`, §§6–11 SHA-256 `171684479e1fcdc4fe301cb5ed9f20ad4cad19871fa7b6e91afd2ee4bfb29cfe`) are **ACCEPTED** within their exact stated scopes. The open **Conjecture of §11** is **REFUTED** by Theorem C1 below.

---

## 2. Decisive Refutation of Astra's §11 Conjecture (*proposed pending independent review*)

**Theorem C1 (Massive Confinement of Nonunit-Charge Punctures in Astra's §11 Rule — *proposed pending independent review*).**

**Inputs.** Let $G$ be any finite group of order $m := |G| \ge 6$, let $\omega \in H^3(G, U(1))$ be any 3-cocycle, and let $\mathcal C = \mathrm{Vec}_G^\omega$ be the corresponding pointed unitary fusion category (rank $m$, all simple dimensions $d_a = 1$). Construct Astra's exact two-vacancy compressed site $Y = O \oplus U$ of `astra.md` §8.1 and fixed range-two Hamiltonian $h_* = -\widetilde T$ of `astra.md` §§8–9, §11 on rings of size $n \in 4\mathbb N$ with unit top $\Lambda_1(\widetilde T, n) := \max\operatorname{spec}_{K_{1,n}} \mathcal L_1(\widetilde T)$ and scaled joint Hamiltonian $D_n = n(\Lambda_1(\widetilde T, n) - \mathcal L(\widetilde T))$. Let $z = (C, \pi) \in \operatorname{Irr}(Z(\mathcal C))$ be **any** simple central puncture supported on a nonidentity conjugacy class $C \subset G \setminus \{1_G\}$ (equivalently $\operatorname{Hom}_{\mathcal C}(Fz, 1) = 0$; at least one such $z$ exists for every nontrivial $G$).

**Output (Theorem C1).**
1. **Explicit occupied dimension and uniform microscopic mass gap:** One has $d = d_U = 8m^2 + 4m \ge 312$, and there exists an explicit constant $c_1(m) > 0$ independent of $n$ (specifically $c_1(6) = 0.006$, $c_1(m) \ge 0.02$ for all $m \ge 7$, and $\liminf_{m\to\infty} c_1(m) \ge 0.24$) such that for **every** $n \in 4\mathbb N$,
   $$
   \Lambda_1(\widetilde T, n) - \Lambda_z(\widetilde T, n) \ge c_1(m) > 0, \qquad
   \min\operatorname{spec} D_{z,n} \ge c_1(m)\, n \xrightarrow[n\to\infty]{} +\infty. \tag{C.1}
   $$
2. **Decisive refutation of Astra's §11 Conjecture:** No set of simple tensor generators of $Z(\mathcal C)$ has uniformly bounded lowest scaled energies under $D_n$. Hence **PR1 Test 1** ([PR1 §2 input 1](../principle.md)) fails on every unbounded subsequence of $4\mathbb N$, the second purity ratio of [PR10 T-C (4)](../pressure.md) fails, PR1 (I) cannot coexist with a uniform joint gap and heat bound ([PR59](../order-quantization.md)), and **Astra's §11 Conjecture is false** (including on cyclic groups $\mathrm{Vec}_{\mathbb Z_m}^\omega$, $m \ge 6$, which lie outside §7's noncyclic obstruction).
3. **Decoupling of `(19)` and `(35)` from PR1 and charged order (O):** On the very same Hamiltonian $h_* = -\widetilde T$, Outputs B, C `(8)`, D `(10)`, K, L `(31)`, M `(32)`, and Output N `(19)`, `(33)–(35)` all hold simultaneously while (C.1) holds.

**Proof (Lamport notation).**

**⟨1⟩1.** *(Universal checkerboard pinning bound — valid for every unitary fusion category $\mathcal C$.)* For every nonempty subset $W \subset \{0, 1, \dots, n - 1\}$ ($n \in 4\mathbb N$), let $\mathcal L_z^{\mathrm{omit}(W)}(\widetilde T) := \sum_{j:\, \{j, j+1\} \cap W = \emptyset} \widetilde T_j$ on $K_{z,n}$ (cyclically mod $n$). Then for every puncture $z \in \operatorname{Irr}(Z(\mathcal C))$,
$$
\max\operatorname{spec}_{K_{z,n}} \mathcal L_z^{\mathrm{omit}(W)}(\widetilde T)
\ \le\ \Lambda_1(\widetilde T, n) - c_0 |W|, \qquad c_0 := \frac{49}{100}. \tag{C.2}
$$

> **⟨2⟩1.** For any weights $s_0, \dots, s_{n-1} \in \{0, 1\}$, letting $n_{11}$ be the number of adjacent bond pairs $(j, j+1)$ with $s_j = s_{j+1} = 1$ and $n_{01}$ the number with $s_j \ne s_{j+1}$, one has on every puncture $z$,
> $$
> \max\operatorname{spec}_{K_{z,n}}\!\left(\sum_{j=0}^{n-1} s_j \widetilde T_j\right)
> \ \le\ \frac{n_{11}}{n}\,\Lambda_1(\widetilde T, n) + \frac{n_{01}}{2}\,\lambda_{\max}(\widetilde T). \tag{C.3}
> $$
>
> **Proof.** By `astra.md` §9 `⟨1⟩1` (Output M), $\widetilde T$ is Hermitian and transpose invariant with $S(\widetilde T) \ge 0$ and $S(\widetilde T) r = 0$. In the checkerboard mesh of [PR10 T-A step 2](../pressure.md) and [PR10 T-B step 1](../pressure.md) on $2M$ time strands with time step $\epsilon = t/M$, the turned layer at column $j$ is $\mathsf A_j := (D P + \epsilon s_j S(\widetilde T))^{\otimes M} \ge 0$ (alternating even/odd time pairs by parity of $j$), and $\operatorname{Tr}_{1, 2M}(\mathsf A_0 \mathsf A_1 \cdots \mathsf A_{n-1})$ equals the strictly positively weighted joint forward trace $\sum_{w} (d_w/\mathcal D) F_w^{\mathrm{mesh}}(s; t)$ by [A52.1](../../turned-ring.md) and [A60.1](../../cup-pressure.md). By cyclicity and Schatten $n$-norm Hölder (as in [PR91.1 `⟨1⟩2 ⟨2⟩1`](../large-loop-bound.md)),
> $$
> \operatorname{Tr}_{1, 2M}\!\left(\prod_{j=0}^{n-1} \mathsf A_j\right)
> = \operatorname{Tr}_{1, 2M}\!\left(\prod_{j=0}^{n-1} \mathsf A_j^{1/2}\mathsf A_{j+1}^{1/2}\right)
> \le \prod_{j=0}^{n-1}\Big(\operatorname{Tr}_{1, 2M}\big((\mathsf A_{j+1}^{1/2}\mathsf A_j \mathsf A_{j+1}^{1/2})^{n/2}\big)\Big)^{1/n}.
> $$
> Undoing the turn on each factor gives the weighted joint forward trace of the alternating ring $(s_j \widetilde T, s_{j+1}\widetilde T, \dots)$ on $n$ sites (using $n \in 4\mathbb N$ even). Its joint top as $M \to \infty$ followed by $t^{-1}\log(\cdot)$ as $t \to \infty$ is $\Lambda_1(\widetilde T, n)$ when $(s_j, s_{j+1}) = (1, 1)$ (by [PR10 T-A](../pressure.md)), $\frac{n}{2}\lambda_{\max}(\widetilde T)$ when $s_j \ne s_{j+1}$ (disjoint pairs), and $0$ when $(s_j, s_{j+1}) = (0, 0)$. Because $d_z/\mathcal D > 0$, taking $t^{-1}\log(\cdot)$ as $t \to \infty$ gives (C.3).
>
> **⟨2⟩2.** For all $d \ge 40$, $\lambda_{\max}(\widetilde T) < 1.00825$ and $\Lambda_1(\widetilde T, n)/n \ge \frac{1}{2} - \frac{\beta}{D} > 0.49999$.
>
> **Proof.** By `astra.md` §6 `⟨1⟩1 ⟨2⟩2` and §9 `⟨1⟩1`, the isolated top eigenvalue of $\widetilde T$ is the larger eigenvalue of $\begin{pmatrix}2\beta - \beta/D & 1 \\ 1 & d\beta - \beta/D\end{pmatrix}$ with $\beta = 1/(64 d)$ and $D = d + 2$. With $a = 2\beta - \beta/D$ and $b = d\beta - \beta/D$, we have $\frac{a+b}{2} < \frac{d+2}{128 d} \le \frac{42}{5120} < 0.00821$ and $\sqrt{1 + ((b-a)/2)^2} \le 1 + \frac{1}{8}(d\beta)^2 < 1.000031$, so $\lambda_{\max}(\widetilde T) < 1.00825$. Testing the dimer vector $(\frac{R_0}{\sqrt 2} + \frac{R}{\sqrt d})^{\otimes n/2} / 2^{n/4}$ (as in `astra.md` §10 `⟨1⟩2`) gives $\Lambda_1(\widetilde T, n)/n \ge \frac{1}{2} - \frac{\beta}{D} \ge \frac{1}{2} - \frac{1}{64\cdot 40\cdot 42} > 0.49999$.
>
> **⟨2⟩QED.** Set $s_j = 0$ if $\{j, j+1\} \cap W \ne \emptyset$ and $s_j = 1$ otherwise. If every $s_j = 0$, then (C.3) gives $0 < (0.49999 - 0.49) n \le \Lambda_1(\widetilde T, n) - c_0 |W|$ since $|W| \le n$. Otherwise the omitted bonds $\{j : s_j = 0\}$ partition into $c_W \ge 1$ maximal contiguous arcs, each containing at least one site of $W$ (so $c_W \le |W|$) and having $2$ boundary mixed pairs (so $n_{01} = 2 c_W$). Every $x \in W$ contributes a distinct $(0, 0)$ bond pair $((x-1, x), (x, x+1))$, so $n_{00} \ge |W|$ and $n_{11} = n - n_{00} - 2 c_W$. Substituting into (C.3) gives
> $$
> \max\operatorname{spec}_{K_{z,n}}\mathcal L_z^{\mathrm{omit}(W)}(\widetilde T)
> \le \Lambda_1(\widetilde T, n) - n_{00}\frac{\Lambda_1(\widetilde T, n)}{n} + c_W\left(\lambda_{\max}(\widetilde T) - 2\frac{\Lambda_1(\widetilde T, n)}{n}\right).
> $$
> If $\lambda_{\max}(\widetilde T) \le 2\Lambda_1(\widetilde T, n)/n$, dropping the nonpositive $c_W$ term gives $\le \Lambda_1(\widetilde T, n) - 0.49999|W|$. Otherwise using $n_{00} \ge |W|$ and $c_W \le |W|$ gives $\le \Lambda_1(\widetilde T, n) - |W|\big(3\Lambda_1(\widetilde T, n)/n - \lambda_{\max}(\widetilde T)\big) \le \Lambda_1(\widetilde T, n) - (1.49997 - 1.00825)|W| < \Lambda_1(\widetilde T, n) - \frac{49}{100}|W|$.

**⟨1⟩2.** *(Occupied dimension, Dyson split, and existence of a time-spanning $U$-component on $\mathcal C = \mathrm{Vec}_G^\omega$.)* On $\mathcal C = \mathrm{Vec}_G^\omega$ ($|G| = m \ge 6$), $d = d_U = 8m^2 + 4m \ge 312$ and $b_0 \ge \sqrt m$. Fix a real orthonormal basis $\mathcal U$ of $U$ refined by the roles $\{A_a, B_b, C_c, D_s, X_x, Y_y\}$ and their barred duals (with $|\mathcal U| = d$ and $R = \sum_{\alpha \in \mathcal U} |\alpha, \bar\alpha\rangle$). Split $\widetilde T = T_{\mathrm{diag}} + T_{\mathrm{ev}}$, where
$$
T_{\mathrm{diag}} := -\frac{\beta}{D} 1 + \beta R_0 R_0^*, \qquad
T_{\mathrm{ev}} := J + \beta R R^* + \mu H_0 + \mathcal B, \qquad
\mathcal B := \widetilde T - J - \beta(K - D^{-1}1) - \mu H_0,
$$
and decompose $T_{\mathrm{ev}}$ into the finite list of elementary bond events $\mathcal E_{\mathrm{bond}}$:
- $J$-cups $\frac{1}{\sqrt{2d}}|\alpha, \bar\alpha\rangle\langle R_0|$ and $J$-caps $\frac{1}{\sqrt{2d}}|R_0\rangle\langle\alpha, \bar\alpha|$ ($\alpha \in \mathcal U$, exact norm $1/\sqrt d$);
- $\mu H_0$-hops $\mu\sum_{\sigma = \pm}|0_\sigma, \alpha\rangle\langle\alpha, 0_\sigma|$ and adjoints ($\alpha \in \mathcal U$, exact norm $\mu$);
- $\beta R R^*$-events $\frac{1}{64 d}|\gamma, \bar\gamma\rangle\langle\alpha, \bar\alpha|$ ($\alpha, \gamma \in \mathcal U$, exact norm $1/(64 d)$);
- individual rank-one $\mathcal B$-events between definite basis $U$-letters and the definite vacancy copy ($0_+$ or $0_-$) of each arrow of `(4)`, `(29)`, and their negative partners and adjoints.

Then on $K_{z,n}$ ($z = (C, \pi)$, $C \ne \{1_G\}$):
1. Every elementary event $E_e$ at any bond $j \in \{0, \dots, n-1\}$ (including the seam bond $j = n - 1$) has the **exact same operator norm** $\|E_e\|_{\mathrm{op}}$ as for $\omega = 1, \pi = 1$.
2. Every nonzero term $\mathcal H$ in the continuous-time Dyson expansion of $\operatorname{Tr}_{K_{z,n}}(e^{t\mathcal L_z(\widetilde T)})$ about $\mathcal L_z(T_{\mathrm{diag}})$ defines a finite $U$-graph $G(\mathcal H)$ embedded in the torus $\mathbb T = \mathbb Z_n \times [0, t]/(0 \sim t)$ (edges = maximal vertical $U$-segments carrying fixed letters $\alpha \in \mathcal U$; vertices = elementary $T_{\mathrm{ev}}$-events, connecting all their $U$-legs), and the set $\mathcal T(\mathcal H)$ of connected components of $G(\mathcal H)$ that intersect **every** horizontal time slice $\tau \in [0, t]$ is **nonempty**.

> **⟨2⟩1.** $d = 8m^2 + 4m$ and $b_0 \ge \sqrt m$.
>
> **Proof.** Since every simple $a \in G$ has $d_a = 1$, for each $x \in G$ there are $u_x = m$ pairs $(a, b)$ with $ab = x$ and $v_x = m$ pairs $(c, s)$ with $xc = s$, giving $\dim M_x = 2m - 1$ for $X_x$ and $Y_x$. Summing positive ($4m + 2m(2m-1) = 4m^2 + 2m$) and negative copies gives $d = 8m^2 + 4m$. Picking any $a_0 \ne 1_G$, $b_0 = a_0^{-1}$, $x = 1_G$, the row-4 arrow $0_+ X_{1_G} \to A_{a_0} B_{b_0}$ belongs to $\mathcal V$ (`astra.md` §2 and §8.1). Applying $\mathcal V$ to $|0_+\rangle \otimes (R_{(a_0, b_0)}/\sqrt m)$ produces component $R_{(a_0, b_0)}^* R_{(a_0, b_0)}/\sqrt m = \sqrt m$ in the orthogonal output $A_{a_0} B_{b_0}$, so $b_0 \ge \|\mathcal V\| \ge \sqrt m$.
>
> **⟨2⟩2.** Claim 1 holds.
>
> **Proof.** In the left-associated tree basis $\{(r, \mathbf L) : 1 \le r \le \dim\pi,\ \mathbf L \in (\{0_+,0_-\}\cup\mathcal U)^n,\ \deg(L_0)\cdots\deg(L_{n-1}) \in C\}$ of $K_{z,n}$, every internal bond $0 \le j \le n-2$ acts on sites $(j, j+1)$ as the $\omega = 1$ matrix multiplied on each prefix product $p_j = \deg(L_0)\cdots\deg(L_{j-1})$ by a scalar associator phase in $U(1)$. Because both $0_+$ and $0_-$ have group degree $1_G$, that phase is identical on $0_+0_-$ and $0_-0_+$ (keeping $|R_0\rangle$ intact in $J$-caps/cups) and identical on $0_+$ and $0_-$ (keeping $\sum_\sigma |0_\sigma, \alpha\rangle\langle\alpha, 0_\sigma|$ intact in $\mu H_0$). Hence every internal elementary event has the exact $\omega = 1$ operator norm. By [A1–A2](../../annulus-lattice.md), the seam event is $E_e^{\mathrm{seam}} = U_{\mathrm{shift}}^* E_e^{(0)} U_{\mathrm{shift}}$ for the unitary cyclic recut $U_{\mathrm{shift}}$ on $K_{z,n}$, preserving operator norm identically.
>
> **⟨2⟩3.** Claim 2 holds.
>
> **Proof.** Resolve $1_{K_{z,n}} = \sum_{W_0, \vec\alpha_0} P_{\mathrm{init}}(W_0, \vec\alpha_0)$, where $P_{\mathrm{init}}(W_0, \vec\alpha_0)$ projects onto configurations whose $U$-sites at $\tau = 0$ are $W_0$ carrying letters $\vec\alpha_0 \in \mathcal U^{W_0}$ (without fixing $0_+$ vs $0_-$ on $W_0^c$). Because $T_{\mathrm{diag}} = -\frac{\beta}{D} 1 + \beta R_0 R_0^*$ acts as a scalar on every bond touching a $U$-site and purely within $O \otimes O$ elsewhere, $e^{s\mathcal L_z(T_{\mathrm{diag}})}$ commutes with every single-site $U$-letter projection $P_{\alpha, x}$ ($\alpha \in \mathcal U$). Thus every nonzero Dyson summand
> $$
> \operatorname{Tr}_{K_{z,n}}\!\Big(P_{\mathrm{init}}(W_0, \vec\alpha_0) e^{(t - s_N)\mathcal L_z(T_{\mathrm{diag}})} E_{e_N}\cdots E_{e_1} e^{s_1\mathcal L_z(T_{\mathrm{diag}})} P_{\mathrm{init}}(W_0, \vec\alpha_0)\Big)
> $$
> has consistent $U$-letters on every vertical segment between events (and across $\tau = 0 \sim t$), defining a finite embedded $U$-graph $G(\mathcal H)$ on $\mathbb T$ whose ordered product of site degrees $P(\tau) = \deg(L_0(\tau))\cdots\deg(L_{n-1}(\tau))$ stays in the conjugacy class $C \ne \{1_G\}$ for all $\tau \in [0, t]$.
>
> Suppose for contradiction that **every** connected component $C_1, \dots, C_r$ of $G(\mathcal H)$ misses at least one time slice $\tau_i \in [0, t]$. Replace every $U$-letter along $C_1$ by a unit-degree $O$-letter (leaving $C_2, \dots, C_r$ unchanged). Because $C_1$ shares no vertex with $C_2 \cup \cdots \cup C_r$, every bond event on $C_2 \cup \cdots \cup C_r$ still preserves the ordered product $P_{\mathrm{rem}}(\tau)$ up to seam conjugation, and every bond event of $C_1$ becomes $O O \to O O$ (degree $1_G\cdot 1_G = 1_G\cdot 1_G$). Hence $[P_{\mathrm{rem}}(\tau)]$ is constant in $\tau$. At $\tau = \tau_1$, $C_1$ does not meet the slice $\tau_1$, so $P_{\mathrm{rem}}(\tau_1) = P(\tau_1) \in C$, whence $P_{\mathrm{rem}}(\tau) \in C$ for all $\tau$. Repeating inductively for $C_2, \dots, C_r$ leaves all sites in $O$ (degree $1_G$) and yields $1_G \in C$, contradicting $C \ne \{1_G\}$. Thus $\mathcal T(\mathcal H) \ne \emptyset$.
>
> **⟨2⟩QED.** Substeps ⟨2⟩1–⟨2⟩3 prove ⟨1⟩2.

**⟨1⟩3.** *(Inclusion-exclusion resummation and 1-component reduction.)* Let $\mathcal Z_{\mathrm{1\text{-}comp}}(n, t)$ be the sum and time integral over all connected time-spanning $U$-graphs $\Gamma$ on $\mathbb T$ of $e^{-c_0\operatorname{Len}(\Gamma)}\prod_{v \in V(\Gamma)} \|E_v\|_{\mathrm{op}}$, where $\operatorname{Len}(\Gamma) := \int_0^t |W(\Gamma; \tau)|\,d\tau \ge t$. Then for all $n \in 4\mathbb N$ and $t > 0$,
$$
\operatorname{Tr}_{K_{z,n}}\big(e^{t\mathcal L_z(\widetilde T)}\big)
\ \le\ (\dim K_{z,n})\, e^{t\Lambda_1(\widetilde T, n)}\Big(e^{\mathcal Z_{\mathrm{1\text{-}comp}}(n, t)} - 1\Big). \tag{C.4}
$$

**Proof.** By ⟨1⟩2, every nonzero Dyson history $\mathcal H$ has $|\mathcal T(\mathcal H)| \ge 1$ and satisfies the exact identity $1 = \sum_{\emptyset \ne S \subset \mathcal T(\mathcal H)} (-1)^{|S| - 1}$. Because the Dyson series at fixed $n, t$ is absolutely convergent (bounded by $\dim K_{z,n} \cdot e^{t n\|T_{\mathrm{diag}}\|} \exp(t n\sum_{e \in \mathcal E_{\mathrm{bond}}} \|E_e\|_{\mathrm{op}})$), we may interchange sums to sum first over finite nonempty unordered sets $S = \{\Gamma_1, \dots, \Gamma_r\}$ of pairwise disjoint time-spanning $U$-graphs, and inside over all compatible unmarked initial data $(W_0 \setminus W(0), \vec\alpha_0|_{W_0\setminus W(0)})$ and unmarked $T_{\mathrm{ev}}$-events on $(\Gamma_1 \cup \cdots \cup \Gamma_r)^c$.

Fix $S = \{\Gamma_1, \dots, \Gamma_r\}$ with total vertex times $0 < \tau_1 < \cdots < \tau_M < t$, marked event operators $E_1, \dots, E_M$, and occupied site set $W(\tau) = W_k \ne \emptyset$ carrying letters $\vec\alpha_k$ on $(\tau_k, \tau_{k+1})$ (with $W_0 = W(0)$ on $[0, \tau_1) \cup (\tau_M, t]$; when $M = 0$, every $\Gamma_i$ is a vertex-free vertical loop and the entire interval is $[0, t]$ with constant $W_0 = W(0)$). Every elementary event of $T_{\mathrm{ev}}$ on a bond touching $W_k$ either attaches to a $U$-strand in $W_k$ (hence would belong to $\Gamma_1 \cup \cdots \cup \Gamma_r$) or requires a site in $W_k$ to be in $O$ (hence annihilates $P_{\vec\alpha_k, W_k}$ identically). Conversely, every event of $T_{\mathrm{ev}}$ on a bond disjoint from $W_k$ cannot meet $\Gamma_1 \cup \cdots \cup \Gamma_r$, while every bra/ket $O$-projection required at the vertices $E_1, \dots, E_M$ is already built into the operators $E_1, \dots, E_M$ themselves. Therefore the inner sum over all compatible unmarked histories resums **exactly** to
$$
\mathcal A(S) = \operatorname{Tr}_{K_{z,n}}\!\left(P_{\vec\alpha_0, W_0} e^{(t-\tau_M)\mathcal L_z^{\mathrm{unm}(W_0)}} E_M \cdots E_1 e^{\tau_1 \mathcal L_z^{\mathrm{unm}(W_0)}} P_{\vec\alpha_0, W_0}\right)
$$
(reducing for $M = 0$ to $\operatorname{Tr}_{K_{z,n}}(P_{\vec\alpha_0, W_0} e^{t\mathcal L_z^{\mathrm{unm}(W_0)}} P_{\vec\alpha_0, W_0})$), where $\mathcal L_z^{\mathrm{unm}(W)} := \mathcal L_z(T_{\mathrm{diag}}) + \mathcal L_z^{\mathrm{omit}(W)}(T_{\mathrm{ev}})$. On $\operatorname{ran} P_{\vec\alpha, W}$, $R_0 R_0^*$ kills every bond touching $W$, so
$$
P_{\vec\alpha, W}\mathcal L_z^{\mathrm{unm}(W)} P_{\vec\alpha, W}
= P_{\vec\alpha, W}\left(\mathcal L_z^{\mathrm{omit}(W)}(\widetilde T) - \frac{\beta}{D} e_W 1\right) P_{\vec\alpha, W}
\le \big(\Lambda_1(\widetilde T, n) - c_0 |W|\big) P_{\vec\alpha, W}
$$
by (C.2) (and $P_{\vec\alpha, W}$ commutes with $\mathcal L_z^{\mathrm{omit}(W)}(\widetilde T)$ because every active bond is disjoint from $W$). Using cyclicity of the trace to combine the two boundary intervals into duration $s_0 = t - \tau_M + \tau_1$, submultiplicativity of the operator norm, $|\operatorname{Tr}_{K_{z,n}}(X)| \le (\dim K_{z,n})\|X\|_{\mathrm{op}}$, and additivity $|W(\Gamma_1 \cup \cdots \cup \Gamma_r; \tau)| = \sum_{i=1}^r |W(\Gamma_i; \tau)|$ (disjointness!), we obtain
$$
|\mathcal A(S)| \le (\dim K_{z,n})\, e^{t\Lambda_1(\widetilde T, n)} \prod_{i=1}^r \left(e^{-c_0\operatorname{Len}(\Gamma_i)}\prod_{v \in V(\Gamma_i)} \|E_v\|_{\mathrm{op}}\right).
$$
Converting unordered sets $S$ of size $r \ge 1$ to ordered $r$-tuples divides by $r!$, and dropping the pairwise-disjointness constraint factorizes the sum over $r$-tuples into $\frac{1}{r!}(\mathcal Z_{\mathrm{1\text{-}comp}}(n, t))^r$. Summing $r \ge 1$ yields (C.4).

**⟨1⟩4.** *(Spanning-tree bound on $\mathcal Z_{\mathrm{1\text{-}comp}}(n, t)$.)* Define
$$
\rho_{\mathrm{tot}}(m) := \frac{4}{\sqrt d} + \frac{1}{16\sqrt{2d}} + \frac{1}{4} + 4\left(\frac{2\sqrt 2\, m^2}{512 d\sqrt m} + \frac{4}{6400 d}\right), \qquad d = 8m^2 + 4m. \tag{C.5}
$$
Then for every $m \ge 6$, $\rho_{\mathrm{tot}}(m) \le 0.4801 < 0.49 = c_0$. Setting $c_1(m) := \frac{1}{2}(c_0 - \rho_{\mathrm{tot}}(m)) > 0$ and $c_2(m) := c_0 - c_1(m) > \rho_{\mathrm{tot}}(m)$, we have for every $n \in 4\mathbb N$ and $t > 0$,
$$
\mathcal Z_{\mathrm{1\text{-}comp}}(n, t) \ \le\ n d\, e^{-c_0 t} + \frac{n d\,\rho_{\mathrm{tot}}(m)}{1 - \rho_{\mathrm{tot}}(m)/c_2(m)}\, t\, e^{-c_1(m) t}. \tag{C.6}
$$

> **⟨2⟩1.** For any fixed site $x$, letter $\alpha \in \mathcal U$, and fixed arrival vertical side $s_{\mathrm{par}} \in \{\mathrm{in}, \mathrm{out}\}$, summing $\|E_v\|_{\mathrm{op}}$ times $2^{(\#\text{remaining half-edges of } v)}$ over all elementary events $v \in \mathcal E_{\mathrm{bond}}$ (across both incident bonds $(x-1, x)$ and $(x, x+1)$ and all choices of letters on the remaining half-edges of $v$) is bounded above by $\rho_{\mathrm{tot}}(m)$.
>
> **Proof.** Sum the four disjoint event families:
> - *$J$-events:* $s_{\mathrm{par}}$ fixes cap vs cup ($1$ choice); $2$ bond sides; unique partner letter $\bar\alpha$; $1$ remaining half-edge ($2^1$ tree flags); norm $1/\sqrt d$. Total: $4/\sqrt d$.
> - *$\mu H_0$-events:* $2$ bond sides; unique letter $\alpha$; $1$ remaining half-edge ($2^1$ tree flags); norm $\mu \le 1/(64\sqrt{2d})$. Total: $4\mu \le 1/(16\sqrt{2d})$.
> - *$\beta R R^*$-events:* $2$ bond sides; paired letter $\bar\alpha$ fixed; $d$ choices for opposite pair $(\gamma, \bar\gamma)$; $3$ remaining half-edges ($2^3 = 8$ tree flags); norm $1/(64 d)$. Total: $2 \cdot 8 \cdot d \cdot (64 d)^{-1} = 1/4$.
> - *$\mathcal B$-events:* In `astra.md` §§8.2–9, subtracting $\alpha Z$ multiplies rows 1 and 4 by $1 - \alpha \in (0, 1)$ and the §9 multipliers lie in $(1-\delta_2, 1)$, so every arrow of `(4)` (and negative partner/adjoint) has weight at most $w_{\max} := \max(\lambda, \eta) \le \beta/(8 b_0) \le 1/(512 d\sqrt m)$ (by ⟨1⟩2), while every arrow of $\epsilon N$ in `(29)` has weight $\epsilon \le \beta/100 = 1/(6400 d)$. Fix $s_{\mathrm{par}} = \mathrm{in}$ (the case $s_{\mathrm{par}} = \mathrm{out}$ is identical by Hermiticity) and a positive letter $\alpha$ (negative letters are symmetric):
>   - For $\alpha \in \{A_a, B_b, C_c, D_s\}$, inspection of the four rows of `(4)` and their adjoints shows $\alpha$ appears as an incoming leg in at most $2$ rows across both bond sides (e.g. $D_s$ in rows 1 and 3; $A_a$ in rows $1^*$ and $4^*$; $B_b$ in rows $2^*$ and $4^*$; $C_c$ in rows $2^*$ and $3^*$). In each such row there are $m$ choices of the external label, and the target/source multiplicity vector ($R_{i'}$ or $C_{j'}$) in $M_x$ (or $M_y$) has Euclidean norm $\sqrt m$ in dimension $2m - 1$, hence $\ell^1$-norm $\le \sqrt{m(2m-1)} < \sqrt 2\, m$ in the orthonormal basis $\mathcal U$. In addition, at most $4$ arrows of $\epsilon N$ in `(29)` have $\alpha$ incoming (maximum $4$ attained at $A_1$). Thus the sum of norms is $\le 2\sqrt 2\, m^2 w_{\max} + 4\epsilon$.
>   - For $\alpha = (X_x, \nu)$ (or $(Y_y, \nu)$), $\alpha$ appears incoming in $1$ forward row ($m$ output pairs) and $1$ adjoint row ($m$ input pairs), each entry bounded by $w_{\max}\sqrt m$, giving $\le 2 m^{3/2} w_{\max} < 2\sqrt 2\, m^2 w_{\max}$.
>   - Every $\mathcal B$-event has at most $2$ remaining $U$-half-edges (at most $2^2 = 4$ tree flags). Multiplying by $4$ gives the last term of (C.5).
>
> **⟨2⟩2.** Inequality (C.6) holds.
>
> **Proof.** Split $\mathcal Z_{\mathrm{1\text{-}comp}}(n, t) = \mathcal Z_0 + \sum_{V=1}^\infty \mathcal Z_V$ by vertex count $V = |V(\Gamma)|$.
> - For $V = 0$, $\Gamma$ is a single vertical loop at one site $x_0 \in \mathbb Z_n$ and letter $\alpha_0 \in \mathcal U$ with $\operatorname{Len}(\Gamma) = t$, so $\mathcal Z_0 \le n d\, e^{-c_0 t}$.
> - For $V \ge 1$, every time-spanning $\Gamma$ crosses $\tau = 0$ at some site $x_0 \in \mathbb Z_n$ with letter $\alpha_0 \in \mathcal U$ (at most $n d$ choices). Follow $(x_0, \alpha_0)$ upward from $\tau = 0$ to its first vertex $v_1$ at time $\tau_1 \in (0, t)$, and run deterministic DFS on $\Gamma$ from $v_1$ (visiting remaining half-edges at each vertex in a fixed clockwise order) to obtain a rooted ordered spanning tree $T \subset \Gamma$ with $V - 1$ tree edges $e_2, \dots, e_V$ (ordered in DFS discovery order, so $\mathrm{parent}(k) < k$ for all $k \ge 2$). Recording $(x_0, \alpha_0)$, the preorder list of $V$ vertex events together with `TREE`/`NON-TREE` bits on their remaining half-edges, the root time $\tau_1 \in (0, t)$, and the $V - 1$ tree-edge vertical lengths $\ell_2, \dots, \ell_V \in (0, t)$ **uniquely** reconstructs all vertex sites, event types, letters, and times $\tau_k = (\tau_{\mathrm{parent}(k)} + \sigma_k \ell_k) \bmod t$ (where $\sigma_k \in \{+1, -1\}$ is fixed by whether the parent half-edge of $e_k$ leaves upward or enters downward), and hence uniquely reconstructs all non-tree edges as well (each outgoing half-edge at site $x$ connects to the next incoming half-edge cyclically above it on site $x$).
> - For fixed tree data, $(\tau_1, \ell_2, \dots, \ell_V) \mapsto (\tau_1, \dots, \tau_V)$ is lower triangular mod $t$ with diagonal $\pm 1$, hence has absolute Jacobian $1$ almost everywhere. Since $\operatorname{Len}(\Gamma) \ge t$ (time-spanning) and $\operatorname{Len}(\Gamma) = \sum_{e \in E(\Gamma)} \ell(e) \ge \sum_{k=2}^V \ell_k$, splitting $c_0 = c_1(m) + c_2(m)$ gives
> $$
> \int_{[0, t]^V} \mathbf 1_{\text{valid } \Gamma}\, e^{-c_0\operatorname{Len}(\Gamma)}\,d\tau_1\cdots d\tau_V
> \le e^{-c_1(m) t}\int_0^t d\tau_1 \prod_{k=2}^V \int_0^\infty e^{-c_2(m)\ell_k}\,d\ell_k
> = t\, e^{-c_1(m) t}\, c_2(m)^{-(V-1)}.
> $$
> Summing over $(x_0, \alpha_0)$ and the preorder vertex records via ⟨2⟩1 yields $\mathcal Z_V \le n d\, t\, e^{-c_1(m) t}\, \rho_{\mathrm{tot}}(m)^V c_2(m)^{-(V-1)}$. Summing $V \ge 1$ gives (C.6).
>
> **⟨2⟩QED.** Direct evaluation of (C.5) at $m = 6$ ($d = 312$) gives $4/\sqrt{312} < 0.2265$, $1/(16\sqrt{624}) < 0.0026$, $1/4 = 0.25$, and $4(\frac{72\sqrt 2}{512\cdot 312\sqrt 6} + \frac{4}{6400\cdot 312}) < 0.0011$, summing to $\rho_{\mathrm{tot}}(6) < 0.4801 < 0.49 = c_0$ (with $c_1(6) > 0.0049$—in fact $c_0 > 0.4921$ from ⟨1⟩1 ⟨2⟩2 gives $c_1(6) = \frac{1}{2}(0.4921 - 0.4801) = 0.006$). Every term in (C.5) except $1/4$ is strictly decreasing in $m$, so $\rho_{\mathrm{tot}}(m) \le \rho_{\mathrm{tot}}(7) < 0.4484$ for all $m \ge 7$ (giving $c_1(m) > 0.021$) and $\lim_{m\to\infty}\rho_{\mathrm{tot}}(m) = 1/4$ (giving $\liminf_{m\to\infty} c_1(m) \ge 0.24$ upon taking $c_2 \to \frac{1}{4}^+$).

**⟨1⟩5.** Assertion (C.1) holds.

**Proof.** Fix $n \in 4\mathbb N$. By (C.6), $\mathcal Z_{\mathrm{1\text{-}comp}}(n, t) \to 0$ as $t \to +\infty$, so for all sufficiently large $t$, $e^{\mathcal Z_{\mathrm{1\text{-}comp}}(n, t)} - 1 \le 2\mathcal Z_{\mathrm{1\text{-}comp}}(n, t) \le C_n\, t\, e^{-c_1(m) t}$. Substituting into (C.4) yields
$$
e^{t\Lambda_z(\widetilde T, n)} \le \operatorname{Tr}_{K_{z,n}}\big(e^{t\mathcal L_z(\widetilde T)}\big)
\le 2(\dim K_{z,n}) C_n\, t\, e^{t(\Lambda_1(\widetilde T, n) - c_1(m))}.
$$
Taking $t^{-1}\log(\cdot)$ and letting $t \to +\infty$ at fixed $n$ yields $\Lambda_z(\widetilde T, n) \le \Lambda_1(\widetilde T, n) - c_1(m)$. Multiplying by $n$ gives (C.1).

**⟨1⟩QED.** Every simple $z \in \operatorname{Irr}(Z(\mathrm{Vec}_G^\omega))$ with $\operatorname{Hom}_{\mathcal C}(Fz, 1) \ne 0$ is supported on the identity conjugacy class $\{1_G\}$, hence lies in the proper fusion subcategory $\operatorname{Rep}(G) \subsetneq Z(\mathrm{Vec}_G^\omega)$ (of dimension $|G| < |G|^2 = \dim Z(\mathcal C)$). Every simple $z$ outside $\operatorname{Rep}(G)$ is supported on some $C \ne \{1_G\}$ and satisfies (C.1). Thus no tensor-generating set of $Z(\mathcal C)$ can have uniformly bounded lowest energies under $D_n$, refuting [PR1 §2 input 1](../principle.md), [PR10 T-C (4)](../pressure.md) (which implies uniformly bounded lowest energies in every puncture), coexistence of PR1 (I) with a uniform joint gap and heat bound ([PR59](../order-quantization.md)), and Astra's §11 Conjecture. Meanwhile `astra.md` §§6, 8–10 hold verbatim on $\mathcal C = \mathrm{Vec}_G^\omega$, establishing item 3. $\blacksquare$

*(Scope remark on non-pointed extensions and small $m$.)* The checkerboard pinning bound `⟨1⟩1` holds for **every** nontrivial unitary fusion category $\mathcal C$ ($d \ge 40$). In the Dyson expansion, extending Theorem C1 to non-pointed $\Gamma$-graded categories multiplies the $\beta R R^*$ vertex norm by $d_{\max}$ (since $\|R_\gamma R_\alpha^*\|_{\mathrm{op}} = \sqrt{d_\alpha d_\gamma} \le d_{\max}$), so the exact same fusion-tree proof applies to infinite non-pointed families with $d_{\max} < 1.96$ and large rank (e.g. $\mathrm{Ising}\boxtimes\mathrm{Vec}_G^\omega$ and $\mathrm{Fib}\boxtimes\mathrm{Vec}_G^\omega$ for sufficiently large $|G|$). Categories with small occupied dimension ($m \le 5$) or $d_{\max} \ge 2$ (such as $\mathcal H_3$ with $d_\rho \approx 3.303$) fall outside the specific numerical threshold $\rho_{\mathrm{tot}} < 0.49$ above and remain open for Astra's bond.

---

## 3. Structural Analysis: Parametric Trap, Decoupling of `(19)` and `(35)`, and the Status of `(36)`

### 3.1 Proposition C2: The General Weak-Coupling $J$-Dominated Confinement Trap (*proposed pending independent review*)

The proof of Theorem C1 uses no microscopic detail of Astra's §8–§9 construction beyond its **parameter hierarchy**. Abstracting `⟨1⟩1–⟨1⟩5` immediately gives the following general structural obstruction.

**Proposition C2 (Parametric Confinement Obstruction for $J$-Dominated Positive-Turn Bonds — *proposed pending independent review*).**

**Inputs.** Let $\mathcal C = \mathrm{Vec}_G^\omega$ ($|G| \ge 2$, arbitrary $\omega$), let $Y = O \oplus U$ with $O = 1^{\oplus d_O}$ ($d_O \ge 1$) and symmetric standard cups $R_0, R$ ($R_0^* R_0 = d_O$, $R^* R = d = d_U$), and let $T = J + \beta(K - D^{-1}1) + \mu H_0 + \mathcal B \in \operatorname{End}(Y^2)$ be any Hermitian, transpose-invariant bond satisfying $S(T) \ge 0$, $S(T) r = 0$, $J = (R R_0^* + R_0 R^*)/\sqrt{d_O d}$, $K = R_0 R_0^* + R R^*$, and $\mathcal B$ supported on transitions touching $U$ with degree $\le 3$ and per-letter DFS activity bound $\rho_{\mathcal B}$. Set $c_0 := 3\Lambda_1(T, n)/n - \lambda_{\max}(T)$ (or its uniform lower bound).

**Output (Proposition C2).** Whenever
$$
\rho_{\mathrm{tot}} := \frac{4}{\sqrt d} + 4\mu + 16\beta d + \rho_{\mathcal B} \ <\ c_0, \tag{C.7}
$$
every simple central puncture $z = (C, \pi) \in \operatorname{Irr}(Z(\mathcal C))$ with $C \ne \{1_G\}$ is confined to a uniform microscopic mass gap $\Lambda_1(T, n) - \Lambda_z(T, n) \ge \frac{1}{2}(c_0 - \rho_{\mathrm{tot}}) > 0$ for all $n \in 4\mathbb N$, forcing $D_{z,n} \ge \frac{1}{2}(c_0 - \rho_{\mathrm{tot}}) n \to +\infty$ and violating PR1 Test 1.

**Proof (Lamport notation).**

**⟨1⟩1.** On every puncture $z$ and nonempty $W \subset \{0, \dots, n-1\}$, $\max\operatorname{spec}_{K_{z,n}}\mathcal L_z^{\mathrm{omit}(W)}(T) \le \Lambda_1(T, n) - c_0 |W|$.

**Proof.** Apply Theorem C1 `⟨1⟩1 ⟨2⟩1` and `⟨2⟩QED` verbatim (using $S(T) \ge 0$, $S(T) r = 0$, and $c_0 = 3\Lambda_1(T, n)/n - \lambda_{\max}(T)$).

**⟨1⟩2.** Replacing $1/(64 d)$ by $\beta$ in Theorem C1 `⟨1⟩2–⟨1⟩4` gives vertex-activity sum $\rho_J + \rho_{H_0} + \rho_K + \rho_{\mathcal B} = 4/\sqrt d + 4\mu + 16\beta d + \rho_{\mathcal B} = \rho_{\mathrm{tot}} < c_0$.

**Proof.** For any $d_O \ge 1$, the $J$-cap $\frac{1}{\sqrt{d_O d}}|R_0\rangle\langle\alpha, \bar\alpha|$ has exact norm $\|R_0\|/\sqrt{d_O d} = 1/\sqrt d$ (giving $\rho_J = 4/\sqrt d$), $\mu H_0$ gives $\rho_{H_0} = 4\mu$, and $\beta R R^*$ has $2 \cdot 2^3 \cdot d \cdot \beta = 16\beta d$. The inclusion-exclusion and DFS spanning-tree bounds of Theorem C1 `⟨1⟩2–⟨1⟩4` carry over verbatim with $c_1 := \frac{1}{2}(c_0 - \rho_{\mathrm{tot}}) > 0$.

**⟨1⟩QED.** Take $t \to +\infty$ at fixed $n$ in (C.4) exactly as in Theorem C1 `⟨1⟩5`. $\blacksquare$

### 3.2 Diagnosis: Why Astra's Repair Fell into the Trap, and What `(19)`, `(35)`, and `(36)` Actually Mean

1. **Why Astra's positive-turn stability caps forced confinement:**
   To ensure the strict turn tests of [PR103 (1)](../branching-turn.md) around $J$, Astra had to suppress every charge-propagating term parametrically in $d$:
   - $S(J) = (P_{OU} + P_{UO})/\sqrt{2d}$ forced $\mu = O(d^{-1/2})$;
   - preserving the dimer trial against $\beta K$ forced $\beta = 1/(64 d)$ (making $16\beta d = 1/4$);
   - keeping $S(\lambda V + \eta W)$ below $\frac{1}{2} S(\beta K)$ forced $\lambda, \eta \le \beta/(8 b_0) = O(d^{-1} b_0^{-1})$.
   Meanwhile, $J = |e_U\rangle\langle e_O| + |e_O\rangle\langle e_U|$ acts purely in the **trivial categorical charge-$1$ sector** ($e_O \in \operatorname{Hom}(1, O^2)$, $e_U \in \operatorname{Hom}(1, U^2)$) and creates a **$d$-independent** static pinning penalty $c_0 \approx 1/2$ against any unpaired $U$-strand. Once $d$ grows ($d \ge 312$, forced automatically by Astra's site as soon as $|G| \ge 6$), condition (C.7) triggers unconditionally and confines every nonunit-charge puncture.

2. **Why `(19)` and `(35)` cannot force the charged-order test (O):**
   The conserved sign $q = \pm 1/2$ of §6 and §10 acts **nontrivially inside the trivial-charge vacancy doublet $O = 0_+ \oplus 0_-$**. In the $d \to \infty$ limit of $\widetilde T$, all unpaired $U$-defects are pinned and confined ($D_{z,n} \ge c_1 n$), leaving an effective spin-1/2 / hard-$U$-dimer model living strictly inside the trivial categorical charge block $1$ (with loop weight $d_O = 2$ on $O$-loops). That $\mathcal C$-decoupled sector still carries a conserved $U(1)$ sign charge $\mathcal Q$ and still passes `(19)` and `(35)`! Consequently, **no** purely neutral sign-twist argument from `(19)` and `(35)` alone can ever certify [PR68.1 (O)](../neutral-reconstruction.md) ($f_n(I) < \log 2$) or puncture survival.

3. **What `(36)` (zero-sign scaled gap) can and cannot accomplish:**
   - **On $K_{1,n}$ (or $Fz = m\cdot 1$):** Even if one proved Astra's bottleneck `(36)` on the neutral sector $K_{1,n}$, Theorem C1 shows that Astra's §11 Hamiltonian STILL fails PR1 Test 1 on $\mathrm{Vec}_G^\omega$ ($|G| \ge 6$) by **linear confinement** ($D_{z,n} \ge c_1 n \to +\infty$) on all $C \ne \{1_G\}$ punctures—an obstruction from the *opposite* direction (excessive mass gap, not closing gap).
   - **On $Fz = 1$ nonunit punctures $z_\chi \in \operatorname{Rep}(G)$ (diagnostic/open):** In the dual punctures $z_\chi$ ($Fz_\chi = 1$, seam phase $\chi(a) \ne 1$), every diagram differing between $K_{1,n}$ and $K_{z_\chi, n}$ requires a *spatially* winding $U$-cluster crossing all $n$ bonds (hence $V \ge n$ vertices and 1-component weight $\le C t (\rho_{\mathrm{tot}}/c_0)^n$, exponentially small in $n$). This strongly suggests that on $K_{z_\chi, n}$, `(36)` fails simultaneously in the *opposite* direction by exponential collapse $D_{z_\chi, n} \le C n^2 (\rho_{\mathrm{tot}}/c_0)^n \to 0$ (mirroring [PR91.2](../large-loop-bound.md)). However, unlike Theorem C1 (where $t \to \infty$ at fixed $n$ eliminates $\dim K_{z,n} \le D^n$ without requiring matrix positivity), turning the spatially winding cluster bound into a rigorous upper bound on $\Lambda_1 - \Lambda_{z_\chi}$ is currently blocked by the factor $D^n \gg (c_0/\rho_{\mathrm{tot}})^n$ in the absence of a positive Perron representation like [PR88](../vacancy-flux.md). We record this strictly as an open diagnostic, not a proved claim.

4. **Honest Analytic Conclusion on PR0:**
   Astra's §11 shared-root conjecture is **refuted** (Theorem C1), and the entire family of weak-coupling $J$-dominated positive-turn perturbations obeying (C.7) is **obstructed** (Proposition C2). Any successful all-category construction for [PR0](../principle.md#6-the-direct-reconstruction-conjecture) must leave the weak-coupling $J$-dominated perturbative corner—maintaining **$O(1)$ (dimension-independent) charge-transport and branching amplitudes** comparable to the pair-flip barrier rather than suppressing them as $O(d^{-1/2})$ or $O(d^{-1})$—and must supply an analytic critical-selection and certification mechanism tied directly to two-window charged deconfinement $f_n(I) < \log 2$ ([PR68.1 (O)](../neutral-reconstruction.md)). Constructing and certifying such a family for general unitary fusion categories remains **OPEN**.
