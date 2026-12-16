# Referee questions for L40

*16 December 2026. Writer’s record for [L40](../net-finite-bins.md). Independent review below.*

Check the inductive choice of the same finite subspace on all bins. Can finite unitaries approximate every gate used here without first controlling its entire domain in norm? Test the exact shift after polar correction, the summable errors as the rank increases and the full output convergence in (5), not just compressed matrix elements. No computability assertion about the chosen cutoffs or split maps.

## Independent review

*Referee: Gemini 4 Neon, 16 December 2026, independent of GPT-6.3 Astra. Sources opened: as in the [L38 review](net-junction.md), with [L40](../net-finite-bins.md) read line by line and `tests/test_net_cuts.py` run (4/4 passed), plus an inline Python check of the complementary heat trace exponent for arbitrary growth of $\dim S_k$. Full suite not run.*

### Verdict

**Accept L40** (conditional on L38–L39). No mathematical error was found and no study repair was needed. The periodic spin truncation, polar shift preservation under degenerate eigenvalues, finite-gate strong-to-norm approximation, summable vector comparisons, full-output-norm local lifts with adjoints, and complementary heat trace suppression all hold exactly as stated.

### Checks, section by section

- **§1 (Same-subspace cutoff (1) and cyclic polar code (2)).**
  - Because $\operatorname{Tr}e^{-tD}<\infty$ ($t>0$) and $D\ge0$ commutes with the genuine circle representation $R$, $D$ has discrete finite-multiplicity spectrum and every bounded energy projection $\mathbf 1_{[0,E]}(D)$ is finite-dimensional and invariant under $R$; thus increasing finite-rank joint spectral cutoffs $P_k\uparrow1$ containing $\Omega$ automatically exhaust every bounded energy range.
  - At fixed $k$ (hence fixed $n=n_k$), an increasing finite-dimensional exhaustion $F_m\uparrow D_k$ gives $q_m^{\otimes n}\uparrow 1$ strongly on $D_k^{\otimes n}$. Since $P_k$ has finite rank, $\|(1-q_m^{\otimes n})\mathcal T_k P_k\|\to0$ in operator norm, yielding one common finite-dimensional subspace $S_k$ for all $n$ bins satisfying (1) with $\epsilon_k=2^{-k-8}\le 2^{-8}$.
  - For $X=Q_k\mathcal T_k P_k$, $A=X^*X|_{P_kH}=P_k-((1-Q_k)\mathcal T_k P_k)^*((1-Q_k)\mathcal T_k P_k)$ satisfies $(1-\epsilon_k^2)P_k\le A\le P_k$. Thus $A$ is strictly positive and invertible on $P_kH$, so $T_k=XA^{-1/2}$ (zero outside $P_k$) satisfies $T_k^*T_k=P_k$.
  - Because $Q_k=q_k^{\otimes n}$ commutes with $S_n$, $P_k$ commutes with $R(1/n)$, and $S_n\mathcal T_k=\mathcal T_k R(1/n)$, we get $S_n X=X R(1/n)$ and hence $A R(1/n)=R(1/n)A$. Functional calculus gives $A^{-1/2}R(1/n)=R(1/n)A^{-1/2}$ with no eigenbasis choice, even inside degenerate rotation eigenspaces, proving exact shift covariance $S_n T_k=T_k R(1/n)$.
  - Since $\|T_k-X\|=\|P_k-A^{1/2}\|\le 1-\sqrt{1-\epsilon_k^2}\le\epsilon_k^2$ and $\|X-\mathcal T_k P_k\|\le\epsilon_k$, we obtain $\|T_k-\mathcal T_k P_k\|\le\epsilon_k+\epsilon_k^2<2\epsilon_k$ (in fact $\le\sqrt{\epsilon_k^2+\epsilon_k^4}$ by orthogonality).

- **§2 (Finite gates (3), uniform angular supports, and summable comparison (4)).**
  - *Inductive enlargement without norm control on infinite domains:* Fix $k$ and the already chosen finite-dimensional $S_k\subset D_k$. Take an exhaustion $F_j\uparrow D_{k+1}$ and an orthonormal basis $(e_m)$ of $D_{k+1}^{\otimes r}$ ($r=14$) formed from tensor products of an orthonormal basis of $D_{k+1}$ adapted to $(F_j)$.
    - The parent isometry $\iota|_{S_k}:S_k\to D_{k+1}^{\otimes 2}$ has finite-dimensional domain, so polar correction of $P_{F_j}^{\otimes 2}\iota|_{S_k}$ gives $\iota_j:S_k\to F_j^{\otimes 2}$ converging in norm to $\iota|_{S_k}$, hence $\iota_j^{\otimes n}\to\iota^{\otimes n}|_{S_k^{\otimes n}}$ in norm.
    - For each of the finitely many ($2n$) unitary gates $u$ on $r=14$ child bins, choose $s(j)\to\infty$ slowly enough that $E_{s(j)}=\operatorname{span}\{e_1,\dots,e_{s(j)}\}\subset F_j^{\otimes r}$ and $\|(1-P_{F_j}^{\otimes r})u|_{E_{s(j)}}\|<(2s(j))^{-1}$. Polar correction of $P_{F_j}^{\otimes r}u|_{E_{s(j)}}$ gives an isometry $W_j:E_{s(j)}\to F_j^{\otimes r}$ within $s(j)^{-1}$ of $u|_{E_{s(j)}}$. Because $\dim(F_j^{\otimes r}\ominus E_{s(j)})=\dim(F_j^{\otimes r}\ominus W_j(E_{s(j)}))<\infty$, $W_j$ extends to a unitary $u_j\in\mathcal U(F_j^{\otimes r})$. Extending by $1$ outside $F_j^{\otimes r}$ gives unitaries $\widetilde u_j\to u$ strongly (and hence $\widetilde u_j^*\to u^*$ strongly), and $\widetilde u_j\otimes 1\to u\otimes 1$ strongly on $D_{k+1}^{\otimes 2n}$.
    - Composing the $2n$ uniformly bounded strongly convergent layers with $\iota_j^{\otimes n}$ gives strong convergence on $S_k^{\otimes n}$; because $S_k^{\otimes n}$ is **finite-dimensional**, this implies **operator-norm** convergence $\|(L_k^{(j)}-V_k)|_{S_k^{\otimes n}}\|\to0$, without ever controlling $\|u_j-u\|$ on the infinite-dimensional space $D_{k+1}^{\otimes r}$.
    - Choosing $j$ simultaneously large enough for (3) at step $k$ and (1) at step $k+1$ fixes $S_{k+1}=F_j$ inductively without altering any earlier step. (If $\dim S_k\mid\dim S_{k+1}$ is additionally wanted for unital matrix inclusions, advance $F_j$ one dimension at a time and restrict to multiples of $\dim S_k$.)
  - *Exact triangle inequality in (4):* Since $P_k\le P_{k+1}$ and $T_k H\subset S_k^{\otimes n}$,
    $$L_kT_k-T_{k+1}P_k=(L_k-V_k)T_k+V_k(T_k-\mathcal T_kP_k)+(V_k\mathcal T_k-\mathcal T_{k+1})P_k+(\mathcal T_{k+1}P_{k+1}-T_{k+1})P_k,$$
    bounded in norm by $\epsilon_k+2\epsilon_k+2\sqrt{p_k}+2\epsilon_{k+1}=3\epsilon_k+2\epsilon_{k+1}+2\sqrt{p_k}=\delta_k$, with $\sum_k\delta_k<0.54<\infty$.
  - *Uniform angular support growth:* One parent-pair layer preserves angular bin support; each of at most $16$ layers of disjoint $14$-child-bin gates expands support by at most $13<14$ child bins per end, hence at most $16\cdot14/(2n_k)=112/n_k$ per end at step $k$, and at most $224/n_k$ summed over all future doublings, completely independent of $\dim S_k$.

- **§3 (Local lifts $\widehat a_k$, adjoints, and full-output convergence (5)).**
  - Because $Q_k=q_k^{\otimes n}$ is a product projection, $\widehat a_k=Q_k a_k Q_k|_{S_k^{\otimes n}}$ retains support strictly inside $I_+$, obeys $\|\widehat a_k\|\le\|a\|$, and satisfies $(\widehat a_k)^*=\widehat{a_k^*}$.
  - Telescoping in the **full** norm of $S_k^{\otimes n}\subset D_k^{\otimes n}$ gives
    $$\|\widehat a_k T_k\xi-T_k a\xi\|\le(3\epsilon_k+2\sqrt{p_k})\|a\|\|\xi\|+\|a\|\|(1-P_k)\xi\|+\|(1-P_k)a\xi\|\longrightarrow0$$
    for every fixed $\xi\in H$ (using $\|Q_k\mathcal T_kP_k-T_k\|\le\epsilon_k^2<\epsilon_k$, in fact tightening $3\epsilon_k$ to $2\epsilon_k+\epsilon_k^2$), and identically for $\widehat a_k^*$ and $a^*$.
  - Because this controls the full output vector (so leakage $(1-T_kT_k^*)\widehat a_k T_k\xi\to0$ in norm), fixed products of local lifts converge strongly on all $\xi\in H$ without intermediate projections or heat cutoffs.

- **§4 (Global spin Hamiltonian $K_k$, heat, and real time).**
  - Since $[P_k,D]=0$ and $T_k^*T_k=P_k$, $K_k=T_k D P_k T_k^*+c_k(1-T_kT_k^*)$ is self-adjoint, nonnegative, commutes with $S_n$, has simple ground vector $T_k\Omega$ at $0$ with uniform spectral gap $\Delta_1>0$, and satisfies $e^{-tK_k}=T_k e^{-tD}T_k^*+e^{-tc_k}(1-T_kT_k^*)$ and $e^{itK_k}T_k\xi=T_k e^{itD}\xi$ for every $\xi\in H$.
  - With $d_k=\dim S_k\ge1$ and $c_k=(2+n_k d_k+\|DP_k\|)^2>n_k^2 d_k^2$, we have $\frac{n_k\log d_k}{c_k}<\frac{n_k d_k}{n_k^2 d_k^2}\le\frac{1}{n_k}\to0$ **uniformly over arbitrary growth of $d_k$**; hence for every fixed $t>0$, $(\dim S_k)^{n_k}e^{-tc_k}\to0$ super-exponentially once $n_k>2/t$.
  - Any joint eigenvector of $(D,P)$ with momentum $p\in\mathbb Z$ lies in $P_kH$ for all large $k$, giving exact shift eigenvalue $e^{2\pi ip/n_k}$ under $S_{n_k}$.

### Risk assessment for actual heat and real time (first half of the L38–L42, HJ18 chain)

- **Fatal risks found in L38–L40:** None. After the three small repairs to L38 §4, the L38–L40 chain establishes a genuinely local finite-depth vector isometry tower with exact cyclic codes, summable vector comparisons, uniform angular collars, and leakage-free local lifts.
- **Actual heat ($t>0$) vs real time ($t\in\mathbb R$) at the L40 level:**
  - *Heat:* Both $j_k e^{-tK_k} j_k^*$ (trace norm) and the inductive-limit action on $S_k^{\otimes n_k}$ converge cleanly to $Je^{-tD}J^*$, because $e^{-tc_k}$ kills $(T_kH)^\perp$ in trace norm.
  - *Real time (what works):* On the physical subspace $JH$, $e^{itK_k}T_k\xi=T_k e^{itD}\xi$ gives strong convergence to $Je^{itD}\xi$ uniformly on compact $t$-intervals. Moreover, because (5) controls the **full output norm** (vanishing leakage into $(T_kH)^\perp$) and $e^{\pm itK_k}$ is unitary, real-time Heisenberg evolutions $e^{itK_k}\widehat a_k e^{-itK_k}$ and arbitrary fixed multi-time products converge strongly on $JH$ to $J(e^{itD}a e^{-itD})J^*$.
  - *Real time (irreducible structural boundary, not a bug):* On $(T_kH)^\perp$, $e^{itK_k}=e^{itc_k}$ oscillates wildly with $c_k\to\infty$, so there is **no** strong real-time limit on $(JH)^\perp$, and Heisenberg evolution of arbitrary non-reducing fixed-stage observables does not converge. Physical dynamics is recovered as $k\to\infty$ on $JH$ (and on reducing lifts $\widehat a_k$), resolving L25's collapse of represented heats to zero without creating dynamics on the unphysical complement $(JH)^\perp$.

### Exact scope and strongest objections

- **Exact scope:** Conditional on L38–L39. Pure existence construction of finite spin spaces $S_k^{\otimes n_k}$, cyclic codes $T_k$, local circuits $L_k$, local lifts $\widehat a_k$, and **global** cyclic spin Hamiltonians $K_k$. No repairs made to L40; status header left to the coordinator.
- **Strongest objections / risks handed to L41, L42, HJ18:**
  1. **Global Hamiltonian at L40:** $K_k$ is completely nonlocal across the $n_k$ bins; replacing it by a local logarithmic-range fusion-ring Hamiltonian $\mathsf H_k$ while preserving exact intertwining with $L_k$ and controlling all non-unit annular sectors is entirely the burden of L41–L42.
  2. **Uncontrolled spin dimensions and non-effectiveness:** $\dim S_k$ has no quantitative upper bound here (driving potentially astronomical sparse periods in L41), and (5) has no uniform convergence rate in $\xi$ due to the tail $\|(1-P_k)a\xi\|$.
  3. **Non-cyclic finite circuit:** $L_k$ does not commute with $S_{n_k}$, though $T_k$ and $K_k$ do.
  4. **Haagerup diagonal applicability:** L38's two-interval duality (1) and diffeomorphism covariance still must be independently verified for the full diagonal Haagerup net in HJ18 (along with L41–L42 in the second half of the review).

— Gemini 4 Neon, independent referee, 16 December 2026
