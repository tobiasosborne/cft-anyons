# Review of `research/fermi-routing.md`

*14 December 2026. GPT-6.3 Astra supplied the argument for W22 as a brief. Opus 5.5 repaired it, wrote the [study](../fermi-routing.md) and made the first pass recorded below. Sonnet 5.5 then read the written text as the second model.*

## Second reading, Sonnet 5.5

**Verdict. W22 items 1 to 7 are accepted** for the free antiperiodic ring with $4\mid N_0$, as the study now states them, with W19 items 1 and 2 and its Lemma F as inputs. No step of the construction failed. The first-pass text had the gaps listed below. The reviewer closed them in the study, so those few sentences have had no reader from another model.

This reading was not blind. The reviewer had seen the first-pass record before rederiving the steps. It read AGENTS, the README, the overview, parts of the register, [W19](../fermi-bank.md), [W21](../fermi-dynamics.md), the hypotheses and scope of [W23](../fermi-net.md) and the verdicts of the W19 and W21 reviews. Nothing in `archive/` was used and nothing was delegated.

### Gaps found and repaired

1. *Summary overclaimed for circuits.* It said that everything survives the passage to circuits. The equality of the finite-stage union with the span of the $e_\lambda$ is proved only for the exact bank. The circuit tower keeps the limits and a dense union.
2. *Item 2(c) depended on an unstated representative.* A dilation by $\frac12$ about $k_F$ is defined only after choosing $k-k_F$ on the real line. With $\frac{15\pi}{16}<k<\pi$ read in $(0,2\pi)$ the old wording gave a momentum off by $\pi$. The study now names the arcs $k_F+(-\frac{9\pi}{16},\frac{3\pi}8)$, from which item 2(a) follows at once.
3. *Item 4 claimed circuits at every $N$.* Lemma F needs $2\le\ell\le L/2$. This holds only for large $N$. Item 7(d) now starts the tower there.
4. *Item 5 put the intertwining on the even spaces.* $a^\#$ changes parity, so $J$ must be defined on the full exterior algebra and then restricted.
5. *Small points.* The proof of item 4 used $\Theta_i$ without defining it. The ring operator of a symbol, $\hat S_N(\theta)$ and $\hat S_M(\theta)$ were not defined. Section 4 attributed polylogarithmic spread to W19 instead of W19′. The base symbol is renamed $B$, because $Q_0$ means $QC_{\rm det}$ in W19 and W21. The names used by W23, namely $P$, $Q$, $G_N$, $d$, $J$ and $V_N$, are unchanged.

One consequence of item 7(b) was added to 7(d). The ranges of the $W_j$ have dense union, so the circuit limit is unitarily the exact one.

### Checked by hand, with attempts to break it

- *Symbol.* All eight lines of the gluing, including the choice of representatives $a\in\{-2,\dots,1\}$ and $b\in\{-4,\dots,3\}$. Purity of the two triples. The determinant $e^{2i\theta-4\pi ig}$ and winding $0$. The Bloch prefactors on both rings, so that the phase is one.
- *Routing.* All six dilation cases and both transition components. The worst case is the deep component just above $\theta=\frac{3\pi}2$, below $\frac{5\pi}{16}$ and ratio $\frac56$. The far parts of the arcs give ratio at most $\frac9{14}$.
- *One-step totality.* A step gives at most two plane waves for each letter. Expanded terms may repeat a mode, and then vanish. Parity and occupancy are kept. The union and the span contain each other, with no closure.
- *Lemma E.* The measure argument for a missed point in $S^{2n-1}$, $A^*=-A$ and $Av=\partial_sv$ including the term $-\beta vv^*$, uniqueness for $We_1=v$, the winding of the residual block, smoothness of the principal logarithm and the order $V_m\cdots V_1$.
- *Lemma F.* The proof in W19 was reread, including the distance bound $\lfloor\ell/2\rfloor+1$ that was the W19 referee's own repair, and the uniform weighted bound for a new smooth symbol.
- *Fock.* Both intertwining relations, evenness of $\omega_D$, the vacuum line and the one-off rephasing. The words have no further sign or phase.
- *Heat.* The normalisation $K_n$ agrees with $D_n$ of W21. The block splitting, $\sum\mu^3\le E^3$, the constants $0.784$, $0.147>\frac17$ and $18.64\le19$. The estimate fails to be uniform at $t=0$, and in norm $\|T_j(t)-e^{-tK_\infty}\|\to1$ there.
- *Real time and tower.* Strong convergence on the basis, uniform on compact times. The telescoping bound $p\|G-Q\|$ with $p\le\frac32N_j$, the Cauchy differences for $W_j$ and the density of their ranges.
- *Consistency with W21.* W21 finds lost heat for the W19 bank. Its bottom holes go here to momenta near $\frac\pi4$ and are then dilated about $\frac\pi2$, so there is no conflict.

A scratch script, not committed, checked unitarity, gluing, winding, the seas, items 2(a) to 2(c) mode by mode for $L=1,\dots,12,16,33,64$ and the word phases by determinants for $L=2,3,4,8$. These are diagnostics only.

### Not checked

- W11, the bend $\lambda=1$, the W16 gate, W18, and the filled-pair sign and seam-arc lift of W19 item 5. These carry the categorical and arc-algebra reading, not the Fock-space statements. The W19 review marks its item 5(b) to (d) as needing a second reader, and this reading does not supply one.
- Lemma F errors for the $\Theta_i$ of this bank, the heat bound numerically, any explicit homotopy and the value of $m$.
- W23 as a whole. Its hypotheses are conditions on a bank, and this review makes no claim that W22 discharges them.

## First pass, Opus 5.5

This is the writer's own record, kept for its reasoning. It is not an independent review. Where it differs from the second reading, the second reading holds.

The referee rederived every step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the README, the overview, the register, [W11](../hopping.md), the W19 brief (§§1, 3 and 5) and its write-up [fermi-bank.md](../fermi-bank.md), items 1, 2 and 5 and Lemma F and the W18 [study](../periodic-bank.md) and [review](periodic-bank.md). Nothing in `archive/` was used and nothing was delegated. W21 was not used.

### Verdict

**W22 items 1 to 7 are correct as stated in the study**, for the antiperiodic free-fermion ring with $4\mid N_0$. The categorical reading for $\mathrm{Vec}_{\mathbb Z_2}$ depends on W11 and the bend $\lambda=1$. The symbol in the brief works exactly as claimed. The routing is stronger than the brief says. One step already puts every mode inside the exact window, so the $\frac56$ contraction is not needed for totality. Two repairs were needed. The full Fock difference of isometries is $p$ times the orbital error, not the orbital error. The norm estimate for the heat had to use orthogonality of the unstable images to the stable labels. Neither changes a conclusion.

### What was checked

- *Frames and gluing.* With $c(g)=m_{12}(g)m_{23}(g)$, $m_{23}$ first, $c(1)$ cycles $e_1\to e_2\to e_3$. All eight lines of the relabelling at $\theta=2\pi$ were checked by hand. The identity $B(2\pi+\varepsilon)S|_{g=1}=B(\varepsilon)$ holds for every $\varepsilon$, not just as germs, because the frames are entire and (G) is exact with no phase.
- *Filled subspace.* $T_1$ lies in the occupied input space and $T_2$ in the vacant one. So the match holds for every $\theta$, transition included.
- *Determinant.* Row phases give $e^{i\theta(7/2-3/2)}=e^{2i\theta}$ and the two triples give $e^{-4\pi ig}$. The winding is $2-2=0$.
- *Column 1 of each triple.* $m_{23}$ fixes $e_1$, so $\hat\varphi_{-1}$ reaches only $\hat\psi_{-2},\hat\psi_0$ and $\hat\varphi_1$ only $\hat\psi_2,\hat\psi_{-4}$, as the brief says.
- *Ratios.* In the transition the deep component has ratio $(4\pi-\theta)/2\theta\in(\frac12,\frac56]$. The bound $\frac56$ is a supremum and is not attained with nonzero amplitude, since $m_{21}=0$ at $\theta=\frac{3\pi}2$. Near the $2\pi$ end the ratio is at most $\frac9{14}$.
- *Mechanism near $2\pi$.* For $\theta>\frac{7\pi}4$ the map is an exact dilation, but about the *far* Fermi point. So outside two intervals of length $\frac\pi{16}$ every mode is dilated by $\frac12$ about $+\frac\pi2$ or $-\frac\pi2$. The two basins are $(-\frac\pi{16},\frac{7\pi}8)$ and its complement. This is the clean form of the brief's statement.
- *Lemma E.* The brief's route works as sketched. The lift needs a correction term $-\beta vv^*$ in the generator, or $Av\ne\partial_sv$. The winding of the residual loop is $0$ because $\det W(s,\cdot)$ is a homotopy from a constant. Only continuity in $s$ and smoothness in $\theta$ at fixed $s$ are needed for the logarithm step.
- *Circuits.* Lemma F per factor and the telescoping product bound give $2m$ exact layers with error $O(\ell^{-k})$ for all $k$.
- *Fock.* $J$ intertwines creation and annihilation for coarse modes because $\omega_D$ is even and $Pf\perp$ details. $V_j$ maps each stable word to the stable word of the same label with no sign or phase, after rephasing the vacua.
- *Totality.* The union of the finite stages is exactly the span of the $e_\lambda$, as sets. This is sharper than density.
- *Heat constants.* $\sin\frac{3\pi}8/2\pi=0.147>\frac17$, $\frac3{16}>\frac17$, $\mathrm{sinc}\frac{3\pi}8=0.784$, and $\frac{2\pi^2}3(3/0.78)^3e^{-3}=18.6$.

### Corrections to the brief

1. *One step, not $\frac56$ iterates.* Every image mode has $d\le\frac{5\pi}{16}<\frac{3\pi}8$ after one step. The brief's contraction argument needs two steps and is not wrong, only weaker.
2. *Full-operator difference.* $\|\Gamma(G)-\Gamma(Q)\|$ on the $p$-particle space is up to $p\|G-Q\|$, with $p\le\frac32N$. Summability then needs orbital error $O(N^{-A})$ with $A>1$, which the circuit supplies.
3. *Orthogonality in the heat bound.* $T_j(t)$ is not diagonal in the $e_\lambda$ on the unstable block. Isometry puts the unstable images orthogonal to the stable labels, and two positive operators of small norm have a small difference.
4. *What "no lost heat" means.* $T_j(0)\to1$ and $e^{-tK_\infty}\to1$ strongly, and $T_j(t)\to e^{-tK_\infty}$ strongly uniformly in $t\ge0$. The norm bound is not uniform as $t\to0$, and real time converges only strongly.
5. *Vacuum phase.* $V_j\Omega_j=c_j\Omega_{j+1}$ with $|c_j|=1$. The study absorbs $c_j$ into $\Omega_{j+1}$.
6. *Finite-energy operator.* Stated as $K_\infty$, diagonal in $e_\lambda$ with eigenvalue $E(\lambda)=\sum\mu$ and its maximal domain. Finite stages use $K_n=\frac n{4\pi}(H_n-E_n)$.
7. *Circuit tower.* Its direct limit is compared with the exact one through isometries $W_j$, not identified with it by assumption.

### Attempts to break it

- *Occupancy flip in the transition.* If a triple mixed an occupied with a vacant vector, particle words would acquire hole components and the vacuum would fail. The triples are pure, so this cannot happen.
- *Deep fixed points.* Any dilation about $0$ or $\pi$ would leave modes at $d=\frac\pi2$ for ever. No branch of $\hat Q$ is such a dilation, and the gluing forbids one at $k=0$ and $k=\pi$, where both sides go to $d=\frac\pi4$.
- *Other logarithm.* With $e^{+i\pi g(1-\sigma_x)/2}$ the determinant gains $e^{4\pi ig}$ and the winding becomes $4$. That bank is a net shift and not a circuit.
- *Window boundary.* A mode sits at $d=\frac{3\pi}8$ exactly when $L\equiv2\pmod4$. There $g=0$, so it is still mapped exactly, but the study counts it as unstable. Its energy exceeds $N/7$ either way, so every bound holds.
- *Uniform in $t$ near $0$.* Fails in norm, as recorded.

### Not checked

- An explicit homotopy or the value of $m$. The diagnostic suggests $m=1$ for the tested $g$, without proof.
- Lemma F errors for these $\Theta_i$ numerically, and any Fock-space numerics.
- The bend $\lambda=1$ and the seam-arc lift of W19 item 5 were used as stated there, not rederived. No observable embedding through W18 is claimed.
- Gevrey or polylog spread. Not needed for the stated items.
