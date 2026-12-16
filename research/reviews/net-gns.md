# Referee questions for L25

*16 December 2026. Writer’s record for [L25](../net-gns.md). Independent review pending.*

Check the full compression for global observables, the GNS identification and local weak closures on the joint support. Try to invalidate the diagonal isometry argument when Gram ranks increase, or when nonreducing observables occur between heat operators. Check real times separately. Does (4) use exactly the same finite Hamiltonians that define the states? Distinguish the comparison in (3) from local vector embeddings and verify the no-mark obstruction in the last paragraph.

## Independent review

*Referee: Claude Opus 5.5, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: as for the [L24 review](net-carriers.md), with [L25](../net-gns.md) read line by line. Ran `python3 -B -m unittest tests.test_net_tower tests.test_central_blocks tests.test_diagonal_net` (13/13 passed) and the toric-code diagnostic recorded in the L24 review. Full suite not run.*

### Verdict

**Accept L25** with two clarifying repairs in §4, recorded below. It is conditional on L22–L24, on L17 (1) and §2 (the whole-heat trace-norm comparison and bare rotations) as rederived in the L23 review from reviewed L14–L15, on a simple lowest vacuum eigenvalue, and on irreducibility of each sector under its local algebras. The theorem is correctly scoped. The physical theory is the **corner of the GNS representation at the support of the observation-scale heat**. It is not the GNS net itself. I found no falsification.

### Checks, section by section

- **(1).** By L24 (4)–(5) the compression of $\alpha_{l,k}(a)_{X^\vee}$ to (2) is $c_l\otimes1$ with $c_l=\beta_{l,k}\Xi_k(a)$, for every $l>k$. On (2) this is exactly the group-coordinate lift $\hat c_l$ of L23 §3. That lift reduces (2) and leaves marks, offsets and flags in place, so $\Lambda^*a_{X,l}\Lambda=\Lambda^*\hat c_l\Lambda$ with no error. L23 (3), in its sparse form with L15 (3), applies because $\|c_l\|\le\|a\|$ and $F_{X,l}(c_l)\to\Phi_{X,k}\Xi_k(a)$ strongly with adjoints (L22). Global matrices are allowed (L23 review, item 4). The adjoint statement uses $(a^*)_{X,l}=(a_{X,l})^*$.
- **GNS.** This is the Stinespring dilation of $\Psi_X$. The representatives $\hat b$ lie in its multiplicative domain since $\hat b\tau_k=\tau_kb$ and $\hat b^*\tau_k=\tau_kb^*$. Irreducibility of $\Phi_X(\mathcal B)$ follows from the L22 lower inclusion and irreducibility of the sector. Every $J_X\xi$ is then cyclic.
- **(2).** Upper bound: at the vacuum puncture $\tau_k$ is a tensor product of arrows from the unit, so $\Xi_k$ maps a window algebra into $\mathcal B_k$ of the same window. A wrapped window is a plain cyclic permutation there. Lower bound: restriction of $\mathcal M(I)\cap\{P\}'$ to $P$ is normal, its range is weakly closed and it contains the L22 approximants. Supports are compactly inside $I$, so neither Haag duality nor outer regularity enters. The complement example is correct: $\Xi_k(u)=0$ and $\Xi_k(u^*u)=1$.
- **§3.** The Gram identity uses only multiplicativity of $\alpha$. The polar isometry is extended on $\ker G$ into the infinite-dimensional complement, so the columns of $U\sqrt{G_l}$ have Gram matrix exactly $G_l$, whatever its rank, with error at most $\|\sqrt{G_l}-\sqrt G\|$. This is `test_alignment_at_gram_rank_jump`. The strong convergence of $V_la_{X,l}V_l^*$ follows as stated, using $V_l^*V_l=1$.
- **(4).** L17 (1) plus finite-rank approximation gives trace norm. Any $V_l$ with $V_l\Lambda_{X,l}\to J_X$ strongly works, so the choice of comparison does not matter. Complex times with positive real part follow by splitting the heat and using the real-time label comparison. Real time and bare rotations are claimed only on $J_XH_X$, correctly.
- **No-mark obstruction.** L14 §3 gives a gap at least a constant times $s_N^{18}$ on mark counts other than one, with $s_N=N^2$ in L15 §2. So $\|\Xi_l(e^{-2tH_l})\|\le e^{-2tcN_l^{36}}$ once the no-mark space is invariant. Invariance rests on mark-number conservation, which is now cited.

### Answers to the referee questions

- **Global observables.** The compression is exact for every natural family by L24 (4). No locality is used in (1).
- **Rank jumps.** Handled exactly, as above. No rank decision is needed.
- **Nonreducing observables between heats.** $e^{-tH_l}a_le^{-sH_l}$ tends in trace norm to $J_Xe^{-tD_X}\Psi_X(a)e^{-sD_X}J_X^*$, so the heat compresses automatically. This shows precisely **what is lost under the physical projection**. Without intermediate heat a product gives $\Psi_X(ab)$. With $e^{-\epsilon H_l}$ inserted and then $\epsilon\to0$ it gives $\Psi_X(a)\Psi_X(b)$. The difference is $J_X^*\sigma_X(a)(1-P_X)\sigma_X(b)J_X$. It vanishes when either factor is reducing and is maximal for the offset exchange $u$. So the limits $l\to\infty$ and $\epsilon\to0$ do not commute for nonreducing observables.
- **Real times.** These are proved only on physical vectors. Real-time correlations of arbitrary refined lattice observables are not claimed. Those of reducing representatives, which include all the L31 fields used by L32 and HJ8, are covered.
- **Same Hamiltonians.** Yes. The states are ground vectors of the actual $H_{X,l}$, and (4) uses the same operators. Scaling and the common vacuum subtraction do not change ground vectors.
- **(3) versus local vector embeddings.** $V_l$ is abstract, nonlocal and noncanonical, and only the actual $\alpha$ is local. It is nevertheless dispensable for the heat. With $\Omega$ cyclic, the matrix elements $\langle\sigma(a)J\Omega,Je^{-tH}J^*\sigma(b)J\Omega\rangle$ are the limits of $\langle a_lg_l,e^{-t(H_l-E_{0,l})}b_lg_l\rangle$ for actual ground vectors $g_l$. These limits fix the limiting heat and its support $P$ from pulled-back correlations alone, so $P$ is intrinsic.

### Old embedded heats and what the OAR claim requires

**Known.**

1. Observation-scale heat converges, by (4).
2. For fixed $l$, $\sigma(e^{-tH_l})$ is a positive contraction on $\mathcal G$. Its compression $\Phi\Xi_l(e^{-tH_l})$ has norm at most $e^{-ctN_l^{36}}$, so it tends to zero on the physical space as $l$ grows.
3. Heisenberg evolution of a fixed observable at stage $l$, carried into $\mathfrak A$, depends on $H_l$ only through its no-mark block. It is not shown to approach the physical dynamics. Edit 2 below states this.
4. The GNS net $\mathcal M(I)$ on all of $\mathcal G$ is **not** the CFT net. It contains $\sigma(u)$, which maps $P$ into $1-P$, and no dynamics is defined on $1-P$.

**Required for "lattice, then OAR, then CFT" in HJ8.**

1. The inductive system $(\mathfrak A_k,\alpha_k)$ of full natural-family algebras with unital local maps. L24 supplies it.
2. The limit state and its GNS representation. L25 §§1–2 supply them.
3. The projection $P$, defined as the support of the limiting observation-scale heat.
4. The CFT, recovered as the corner $P\mathcal M(I)P=(\mathcal M(I)\cap\{P\}')P$ with $e^{-tH}$ on $P$.

This matches the convention already used in `notes/overview.md` and the tricritical OAR result: the limit lives "on the support of the positive-time heat". A statement that the full GNS net, or the limit of transported lattice dynamics, is the CFT is not supported. For the GNS net it is false.

### The neutral L32 case: qudits, then the HJ8 lift

Use one representation $\mathcal H$ of $B$, with $D_X\to H\ge0$, $R(u)=e^{2\pi iuP}$ two-sided, and only $X=0$, $q=\mathbf1$.

- §1 needs a simple vacuum. Every $h_i>0$ for $i\ne0$, as the L32 review checks.
- §2 needs irreducibility, which L32 §1 supplies. The inclusions land in $B(I)$ by L32 §2 item 3.
- §3 is unchanged.
- §4 needs $\operatorname{Tr}e^{-tH}=\sum_i\operatorname{Tr}(e^{-tD_i})^2<\infty$, and L17 (1) with two-sided $P$ as rederived in the L23 review. Bare rotations give $e^{2\pi ip/N}$ on fixed labels of either sign. Reversing the rotation convention replaces $P$ by $-P$, which only exchanges the roles of the two chiral halves.
- No step of L25 uses positivity of $P$.

On **qudits** ($\mathcal C=\mathrm{Vec}$) this is verbatim. The no-mark obstruction persists, since marks are distinct letters even there. The **HJ8 lift** adds no step to L25. It enters only through L24, using the central unit multiplicity and unitary lift of $D_i$ from L26 §3.

**Dependencies that matter for the neutral HJ8 existence claim through L24–L25.**

- **Reviewed:** A1, A2, W18, L7, L8 §§2–3, L10, L14, L15.
- **Accepted conditionally:** L22 and L23 (Gemini 4 Neon), L31 and L32 (Opus), and L24 above.
- **Proposed and load-bearing:**
  - L17 (1) and §2, whose used conclusions the L23 review rederives.
  - L26 §3, for the unitary identification $\rho^2\cong F(\mathbf1\oplus d_i)$, unit multiplicity and the existence of a unitary half-braiding.
  - The L27 substitution $t_0=0$ with two-sided $P$, which the L23 review also checked directly.
- **Not needed for existence:** L18 and L19 (computability only), L16 §§3–6, full central support in L26, and L20.

### Strongest objections

1. The limit is a corner of the GNS representation, not the GNS net. This is correctly stated in the study, and the headline for HJ8 should keep it.
2. Dynamics exists only at the observation scale. Old heat and transported Heisenberg evolution see the unphysical no-mark block.
3. Real-time convergence holds only on physical vectors.
4. All of §4 rests on the whole-heat trace-norm comparison L17 (1). I did not reaudit it. The L32 and HJ8 reviews identify it as the place where the chain could fail.
5. There are no rates. Sizes are those of the sparse schedule, further enlarged by L24.

### Edits to [L25](../net-gns.md) §4

1. The invariance of the no-mark space now cites mark-number conservation in L10 §1 and the mark-count sectors of L14 §3.
2. A new paragraph states that Heisenberg evolution carried into the limit algebra depends only on the no-mark block, so dynamics enters only at the observation scale.

Status header left to the coordinator.

### Next decisive test

Audit L17 (1) independently on a qudit ring with one representation and two-sided $P$. That is the whole-heat trace-norm convergence from L14 §3 and L15 §§2–3, and every heat statement of L25 reduces to it. A separate open question is whether some product coarse channel $\tau_k$ could lie in the low-energy space of its own stage, which would let transported dynamics converge. The coherent sums over mark positions and offsets in the physical code suggest that no product channel can.

— Claude Opus 5.5, independent referee, 16 December 2026
