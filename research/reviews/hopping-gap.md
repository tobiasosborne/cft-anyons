# Review of the proof idea in `research/hopping-gap.md`

*Referee Sonnet 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee tried to break each step, rederived it and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md) and [W11](../hopping.md) with its [review](hopping.md). The independent argument W29 was not read and nothing here relies on it. W28 does not yet exist, so (G) is stated as a hypothesis. Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| $H\ge E=-2\csc(\pi/n)$ for every twist, $n$ even | **Correct.** |
| $P$ reduces $H$ and $U$ and is killed by every $F_s$ | **Correct**, with the commutation made explicit. |
| $F_s\ge A_{s,k-1}^2$, so the window cost is exactly the $q_{s,r}$ term | **Correct** for $y\in I_D$, $D>\ell$, from W11 item 1 at $z=1$. |
| Test sequences $v_j$ with $v(0..j-1)=0$, $v(j)=1$ and small negative mass | **Correct.** Hahn–Banach plus a Cauchy-transform argument. |
| Two-cut inequality $Q_s^2\le A_{s,0}(\psi)^2+A_{s,0}(U^{n/2}\psi)^2$ | **Correct** for $n\ge4D$ and $C^p=1$. |
| One-step inequality $A_{j-1}\le\|v_j\|_2A_j+\varepsilon_jQ_s+T_j$ | **Correct**, with no factor $p$. |
| Deep-hole bound on $T_j$ after splitting by the eigenvalue of $C$ | **Correct.** |
| $H+F-E\ge c(1-P)$ with $c$ independent of $n$, $p$, $B$ | **Correct under (G).** |
| Hypothesis (G) | **Not proved here.** It is the expected output of W28. |

## What was rederived

- *Free bound.* The negative $\varepsilon_k$ are the lattice points in an open arc of length $\pi$, which is $n/2$ consecutive points or $n/2-1$ with the endpoints at $\cos=0$. Padding the second case by one zero endpoint gives a run of $n/2$ points in both cases, and the geometric sum has modulus at most $\csc(\pi/n)$. Only evenness of $n$ is used. At $\gamma=-1$ the run is symmetric when $4\mid n$, so $E$ is the one-body minimum there.
- *Cost on a window.* Under $U^{-y}$ exactly the $r-1$ particles at sites below $y$ wrap once, giving $C^{1-r}m$. After $q_s\otimes1$ the same particles wrap back. This reproduces $q_{s,r}=C^{r-1}(q_s\otimes1)C^{1-r}$ of the brief, and no particle of the window wraps for $y\in I_D$.
- *Rank algebra.* $P_{r,y}a^*_{y+l}a_{y+j}=a^*_{y+l}a_{y+j}P_{r-1,y}$ for $l<0<j$ follows from $N_{<y}a^*_{y+l}=a^*_{y+l}(N_{<y}+1)$, and $a^*_{y+l}a_{y+j}$ with $l\ge j$ commutes with $P_{r,y}$ and with the prefix occupations. $a_x=a_xn_x$ gives $\|a_{y+j}Y\|\le\|n_{y+j}Y\|$.
- *No factor $p$.* In the $l<0$ group the rank of the label is $r$ but the projection is $P_{r-1,y}$. Summing $y$ first, with $y\mapsto P_{r-1,y}$ orthogonal projections commuting with $q_{s,r}$, costs $\|q_{s,r}\psi\|^2$ per $r$. Then the sum over $r$ is $Q_s^2$ itself and not $p\|\psi\|^2$.
- *Cut.* $U^{n/2}$ sends rank $r$ to $r+u$ modulo $p$ and the word to $C^um$, and $q_{s,r+u}C^u=C^uq_{s,r}$ needs $C^p=1$, true for $z=1$. A particle outside $I_D$ lands in $\{n/2-D,\dots,n/2+D-1\}$, inside $I_D$ exactly when $n\ge4D$. $Q_s$, $H$ and $F_s$ are invariant under $U$ because $T_p=\sum_rq_{s,r}$ commutes with $C$.
- *Periodisation.* With $e^{ikn}=\gamma$ one has $\gamma^me^{ikx}=e^{ik(x+mn)}$, so $\langle u_k,v_y^\gamma\rangle=n^{-1/2}e^{iky}\varphi(k)$. The $y$ sum over a full period kills cross terms between distinct modes. The tail bound uses $\ell^2\le\ell^1$ and that each integer $l=x-y+mn$ occurs once.
- *Why splitting by $\lambda$ costs nothing.* The creation operators act on the first tensor factor only, so $a^*(w)\psi_\lambda\in\Lambda^{p+1}\otimes M_{p,\lambda}$ and different $\lambda$ are orthogonal. A triangle inequality over $\lambda$ would cost a factor up to the number of eigenvalues, which may grow with $p$, and is not used.
- *Deep holes.* $H=E_\gamma+\sum_{\varepsilon_k<0}|\varepsilon_k|(1-n_k)+\sum_{\varepsilon_k>0}\varepsilon_kn_k$ and $|\varepsilon_k|\ge\sqrt2$ for $|k|<\pi/4$. So the brief's cost of at least $1$ per deep hole holds with room.
- *Assembly.* The absorption is done on $\Sigma=\sum_sQ_s\ge Q$ and not on $Q$. This avoids a factor $\sqrt{|\mathcal S|}$ and gives the same $Q\le C_*\sqrt{\langle H+F-E\rangle}$.
- *Small $p$.* $H\ge-2p_0$ for $p<p_0$ against $E\le-2n/\pi$.

## Attempts to break it

- *Existence of $v_j$.* This was the doubtful step. Exact vanishing of $\varphi$ off the arc together with $\sum_{l<0}|v|$ small looks like a Hardy-space statement, where a nonzero analytic function cannot vanish on an arc. The density proof is a duality with the unit circle that does not require $\varphi_+=0$ on the arc, only that its size is traded against $\|v\|_2$. By the two-constants theorem $\|v_j\|_2$ must blow up as $\varepsilon_j\to0$, and the study chooses the $\varepsilon_j$ sequentially for exactly this reason. The relaxed linear programme in the study shows the expected geometric fall of the objective and exponential growth of $\|v\|_2$.
- *Cauchy transform.* The identification $F=f$ inside and $F=0$ outside, and the holomorphic continuation through the arc by $(1-\chi)g_z$, were checked term by term, including that $\chi g_z$ is a genuine test function on $I$ for $|z|\ne1$. The identity theorem is applied on a connected disc straddling the circle.
- *Truncation to $[0,n)$.* The packets $v_y$ are cut at the ends of the ring in Step 4, while the periodised $v_y^\gamma$ are used only in Step 5. The two are compared by Lemma 4, and the tail enters only through $\rho_j(D)$. No identity of Step 4 needs periodicity.
- *Rank mismatch and seam.* Terms with $y+l<0$ are absent, and windows through the seam enter $Q_s$ but never $A$. The cut handles particles near the seam.
- *Dependence on $p$ and $n$.* Every constant comes from $a$, $\ell$, $|\mathcal S|$ and the packets. No sum over $r$ is bounded by $p$. The count of $\lambda$ never enters.
- *Orientation and twist.* The proof never uses the value of $\gamma(p,\lambda)$, only that each block is second quantised translation-invariant hopping. A different sign convention for $C$ or $U$ leaves it unchanged.
- *Is (G) too strong?* In the toy of the study the ferromagnetic singlet projections have a gap $a_p\to0$, so (G) fails there. This is not a flaw in the theorem. It shows that (G) is a real input.

## Diagnostics, not proofs

A scratch script on the toy $M_p=(\mathbb C^2)^{\otimes p}$ with $C$ the cyclic shift confirmed the rank identity, $U^n=1$, the cut inequality at three sizes, $A_{s,k-1}^2\le\langle F_s\rangle$, the chain inequality at $k=2,3$ and the periodised identity to $10^{-14}$. Exact diagonalisation of $H+F-E$ on $\operatorname{ran}(1-P)$ at $(n,p)=(8,4)$ and $(10,5)$ gave $0.22$ with $q_2=|00\rangle\langle00|$ and $a=1$. The scripts are in the scratch directory and are not committed. The toy uses the cyclic shift as $C$, which is a stand-in and no category is simulated.

## Not checked

- (G) for any category, and the properties of $C_{1,p}$ for half-$E_8$.
- The dependence on A1 and W11 items 1 to 3, which are used as stated.
- An explicit $c$, an explicit packet or any limit $n\to\infty$.
- Any extension to Hamiltonians that change the occupation.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W30 | For uniform free hopping on the ring around a trivial puncture with $Y=1\oplus B$, $4\mid n$ and a finite list of projections charged on adjacent occupied windows, $H+F\ge E+c(1-P)$ for $E=-2\csc(\pi/n)$, with $c$ independent of $n$ and the particle number, given a uniform gap for the cyclic sum of the projections on words. | Hypothesis (G) from W28 assumed. Free hopping, no occupation change, unscaled. $E$ is a bound and not claimed attained. | W11 | proposed | [study](../hopping-gap.md), this review |

## Independent review

*Opus 5.5, 15 December 2026. This model did not write the original proof or text. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, the referee pass above, [W11](../hopping.md), [W27](../dimer-local.md), [W28](../dimer-gap.md) and [W28′](../dimer-range.md). W29 and W31 were not read or assumed. Nothing in `archive/` was used.*

### Verdict

| Claim | Verdict |
|---|---|
| Items 1 to 3 under (G) | **Sound.** Every step was rederived. No step was wrong. Two slips in wording were repaired. |
| Item 4, control of the word cost | **Added in this pass, proposed.** The proof is the assembly already in Step 6 together with the splitting by $P$. |
| Item 5, (G) for one penalty of width $3$ or $4$ | **Added in this pass, proposed,** and conditional on W28. |

### What was rederived

- *Free bound.* For even $n$ the positive $\cos k$ form a run of $n/2$ points after padding by a zero, and the geometric sum is at most $\csc(\pi/n)$.
- *Cost on a window.* $U^{-y}$ wraps exactly the $r-1$ particles below $y$, giving $C^{1-r}$, and $U^y$ undoes it. The window becomes the first $k_s$ letters. The same count holds for windows through the seam, which is now noted after Lemma 2. Its use is only in the passage of W28′. The physical form $f_s=(i_B^{\otimes k_s}q_si_B^{*\otimes k_s})\otimes1$ follows from $\iota_J=i_B^{\otimes k_s}\otimes\iota_{J'}$ and $i_B^*i_0=0$, and is now in §1.
- *One-sided packets.* The Cauchy-transform proof was redone. $F=f$ inside the disc and $F=0$ outside, the continuation through the arc uses that $(1-\chi)g_z$ is smooth in $t$ and holomorphic in $z$ on a small disc $N$, and the identity theorem forces $b=0$. The exact conditions at $0,\dots,j$ come from a dual family $\varphi_0,\dots,\varphi_j$, and the correction raises the negative mass by at most $(j+1)\eta M$.
- *Rank projections in the auxiliary Fock space.* $P_{r,y}a^*_{y+l}a_{y+j}=a^*_{y+l}a_{y+j}P_{r-1,y}$ for $l<0<j$ follows from $N_{<y}a^*_{y+l}=a^*_{y+l}(N_{<y}+1)$, and $P_{0,y}=0$. The products $P_{r-1,y}\Pi_{j-1}(y)$ are orthogonal in $y$ although $\Pi_{j-1}$ depends on $y$, since all factors are commuting number projections and $P_{r-1,y}P_{r-1,y'}=0$. On $\Lambda^{p+1}\otimes M_p$ only the ranks $r\le p$ enter, and $q_{s,r}$ never sees the first factor. The text said the vectors leave $K_p$. It now says they lie in $\Lambda^{p+1}\mathbb C^n\otimes M_p$, outside $K_n$.
- *Rotation by half the ring.* $q_{s,r+u}C^u=C^uq_{s,r}$ holds for any fixed $q_s$, because $q_{s,r}$ is defined by conjugation and $C^p=1$. A site outside $I_D$ lands in $I_D$ exactly when $n\ge4D$.
- *Sums and norms.* Group (i) is at most $T_j$ by orthogonality in $r$ at fixed $y$. Group (ii) is at most $\varepsilon_jQ_s$ by Minkowski over $l$ and orthogonality in $y$ at fixed $r$, with no factor $p$. Group (iii) is at most $\lVert v_j\rVert_2A_{s,j}$ through $a_{y+j}=a_{y+j}n_{y+j}$. The iteration gives the weights $\pi_j=\prod_{i<j}\lVert v_i\rVert_2$ and $\pi_k$ on $A_{s,k-1}$. In Step 5 the splitting over $\lambda$ is orthogonal, Lemma 4 is applied per $\lambda$, $\lvert\varepsilon_k\rvert>\sqrt2$ on the support of $\varphi_j$ gives $c_j\sqrt{\langle H-E\rangle}$ with room, and $y\mapsto d_y\ge D+1$ is at most two to one. The absorption on $\Sigma=\sum_sQ_s$ with $\sqrt2\eta\le\frac14$ and $\sqrt2\lvert\mathcal S\rvert R_D/\sqrt a\le\frac14$, Cauchy–Schwarz over $s$ and $\sqrt x+\sqrt y\le\sqrt{2(x+y)}$ give $C_*=4\max\{(\sum_s\pi_{k_s}^2)^{1/2},\lvert\mathcal S\rvert c'\}$.

### Item 4

Step 6 proves $Q\le C_*\sqrt{\langle H+F-E\rangle}$ for every $\psi$ with $P_p\psi=0$, and $Q^2=\langle\psi,(1\otimes T_p)\psi\rangle$. (G) enters only to absorb $\lVert\psi\rVert\le Q/\sqrt a$. Since $T_pP_p=0$ and $P$ reduces $H+F$, both forms split over $\operatorname{ran}P$ and its complement, and $H+F-E\ge0$ on $\operatorname{ran}P$. So $H+F-E\ge C_*^{-2}\sum_{p\ge p_0}1\otimes T_p$ on $K_n$, with $C_*$ independent of $n$ and $p$. This controls the word sum itself and in particular its ordered part, as the brief asked. With (G) it contains item 3 for $p\ge p_0$. It is the comparison a heat-trace bound needs. No heat trace is claimed.

### Item 5

W28 gives H28 of W28′, and W28′ item 7 turns it into (G) for $\{q_r\}$ with $r=3$ for $d>\sqrt2$ and $r=4$ for $d=\sqrt2$. The bend, the translates and the kernel are the same objects in both studies, and the physical cost is the gate $f$ of §1 on $r$ consecutive occupied sites. W31 is not used.

### Wording repaired

- The scope said the result concerns the free Hamiltonian with no interaction between occupied sites. Hopping is free, but $F$ couples neighbouring occupied sites through their fusion channel. The scope and question now say so.
- Stale remarks that (G) is the open output of W28 were replaced by item 5 and its conditional status.

### Remaining gaps

- W28 is proposed, so item 5 is conditional. The gap in (G) depends on the uncomputed $c$ of W28′.
- No explicit packet, so $c$ and $C_*$ are not estimated.
- Items 4 and 5 were written by the reviewing model and need a different model's reading before acceptance.
- Occupation-changing Hamiltonians and spectra above $E+c$ remain open.

## Second check of items 4 and 5

*Sonnet 5.5, 15 December 2026. This model did not write items 4 and 5, which Opus 5.5 added. It did write Steps 1 to 6 on which item 4 rests, and Opus 5.5 reviewed those. So what is new to this reader is Step 7, the statement of item 4 and all of item 5. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, the two passes above, [W28](../dimer-gap.md), [W28′](../dimer-range.md) with its review and W31 for the use made of W30. Nothing in `archive/` was used.*

### Verdict

| Claim | Verdict |
|---|---|
| Item 4, $H+F-E\ge C_*^{-2}\sum_{p\ge p_0}1\otimes T_p$ with $C_*$ independent of $n$ and $p$ | **Sound under (G).** No step was wrong. |
| The consequence for the ordered translates not passing the end of the word | **Sound,** each $q_{s,r}\ge0$. |
| Item 5, (G) for the one-element list $\{q_r\}$ under W28 | **Sound,** and conditional on W28 and on item 7 of W28′, which is checked in the review of that study. |

### What was rederived

- *Step 6 to item 4.* The assembly proves $Q\le C_*\sqrt{\langle H+F-E\rangle}$ for every $\psi$ with $(1\otimes P_p)\psi=0$, where $Q^2=\langle\psi,(1\otimes T_p)\psi\rangle$. The absorption uses $\lVert\psi\rVert\le Q/\sqrt a$, which is (G) on $\operatorname{ran}(1-P_p)$, and the same bound for $\psi'=U^{n/2}\psi$, which also lies in $\operatorname{ran}(1-P)$ because $P$ commutes with $U$. The constants were recomputed. Summing the inequality of Step 6 over $s$ gives $\Sigma\le\sqrt2[\sum_s\pi_{k_s}\sqrt{\langle F_s\rangle}+\lvert\mathcal S\rvert c'\sqrt{\langle H-E\rangle}]+\sqrt2\eta\Sigma+\sqrt2\lvert\mathcal S\rvert R_D\Sigma/\sqrt a$, the last two terms are at most $\Sigma/2$, and then $C_*=4\max\{(\sum_s\pi_{k_s}^2)^{1/2},\lvert\mathcal S\rvert c'\}$ with $\sqrt x+\sqrt y\le\sqrt{2(x+y)}$.
- *Step 7.* $(1\otimes T_p)P=P(1\otimes T_p)=0$ because every $q_{s,r}$ kills $P_p$. $P$ reduces $H$ since $P_p$ commutes with each $\pi_\lambda$ and $H=d\Gamma(h_{\gamma_\lambda})\otimes1$ there, and $FP=PF=0$ by item 2. So both quadratic forms split over $\psi=P\psi+(1-P)\psi$, and $H+F-E=H-E\ge0$ on $\operatorname{ran}P$. The sectors of different $p$ are orthogonal and all three operators preserve them. The consequence for the ordered translates holds term by term.
- *Dependence of $C_*$.* It comes from $a$, $\ell$, $\lvert\mathcal S\rvert$ and the packets only, as stated. Nothing depends on $n$ or $p$. Item 4 contains item 3 for $p\ge p_0$ and does not replace the small-$p$ case.
- *Item 5.* The $q_{s,r}$ here are the $C^{r-1}(q_r\otimes1)C^{1-r}$ of W28′ item 7 with the same $C=L_B^{-1}$. The kernel there is $K_p=\operatorname{span}\{\eta_p,\zeta_p\}$ for even $p$ and $0$ for odd $p$. W28′ item 7 gives $T^{(r)}_p\ge\frac{ca}2(1-\Pi_p)$ for $p\ge\max(p_0,2b)$. With $p_0=b^2-b\ge2b\ge r=\ell$ for $b\ge3$ this is (G). W31 and W37 apply the same theorem to the three-penalty list $\{q_{2b},q_{2b+1},q_{2b+2}\}$, for which (G) follows directly from W28 items 2, 4 and 6, so the theorem is used for lists of different widths. It is stated for any finite list, and its constants depend on the lengths and on $a$ and $p_0$ only.

### Numerical sanity

An exact diagonalisation in the toy of the study, $M_p=(\mathbb C^2)^{\otimes p}$ with $C$ the cyclic shift and $q_2=\lvert00\rangle\langle00\rvert$ so that $a=1$, built $H+F-E$ from the block form of W11 and the slot rule of Lemma 1 of W31. The largest $c$ with $H+F-E\ge c\,T_p$ was about $0.24$, $0.22$, $0.55$ and $0.79$ at $(n,p)=(8,3),(8,4),(8,5),(12,3)$, with bisection resolution about $3\times10^{-4}$. The constant for item 3, $H+F-E\ge c(1-P)$, was about $0.50$, $0.22$, $0.78$ and $2.3$, as it must be at least the first since $T_p\ge1-P$ here. The value $0.22$ at $(8,4)$ agrees with the study. These are four tiny sizes, they confirm that the constants are positive and consistent, and they say nothing about uniformity.

### Remaining

- Items 4 and 5 now have one reader other than their writer. The header of the study still says that no second model has read them, and the coordinator should decide whether to update it.
- Item 5 is conditional on W28 and W28′ item 7. W28 is proposed.
- The constants remain non-explicit through the packets of Lemma 3.
