# Review of `research/wavelet-vacuum.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of W14 and supplied it as a brief. The referee rederived each step independently and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), the [register](../README.md), [annulus-vacuum.md](../annulus-vacuum.md), [annulus-gluing.md](../annulus-gluing.md), [lift.md](../lift.md), [generator.md](../generator.md), [vacuum-circle.md](../vacuum-circle.md), [anyon-bank.md](../anyon-bank.md) and [hopping.md](../hopping.md). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W14 Parts 1 to 4, 5(a), 5(b), 6(a) | **Accepted with corrections.** Unitary fusion category, $Y=1\oplus B$ with an isometric vacancy, unit vectors $\Omega_N,\Omega_M$ in the total-unit spaces. Banks are arbitrary unitaries of $\mathrm{End}_{\mathcal C}(Y^{\otimes M})$. Part 5(b) takes the hypotheses of A7. |
| W14 items marked *(referee)* (5(b) sharpening, 6(b) to 6(d), 7(b)) | **Proposed.** Derived by the referee in review and checked by no second reader. |
| W14 1(e) and 6(d) | **Conditional** on W10 (items 1, 4 and 5), which is itself proposed and rests on W9. |

No claim is made about the interacting vacuum, a limit net or any gap.

## What was checked

- **Intertwining and composition.** $\alpha_F(T)V=VT$ follows from interchange of $T\otimes1$ with $1\otimes\eta$. $VV^*$ commutes with the image by taking adjoints. Composition $F=F_2(F_1\otimes1)$ gives $V=V_2V_1$ by interchange of $V_1$ with $\eta_2$, and details concatenate as $\eta_1\otimes\eta_2$.
- **Light cone.** A layer conjugates an operator on $J$ only through blocks meeting $J$, so each layer of width $w$ adds at most $w-1$ cells per side, whether or not layers overlap.
- **Exhaustiveness.** Lemma E needs only $[Q]=[P\otimes W]$ and equal classes of the two complements, which holds because $[Y^M]=[Y^N][Y^K]$ in the Grothendieck ring. For (b) the inclusion matrix of $T\mapsto T\otimes1$ is $\dim\mathrm{Hom}(c,a\otimes Y^K)=\sum_bN_{ab}^c\dim\mathrm{Hom}(b,Y^K)$, and the row sums $\sum_a\dim\mathrm{Hom}(a,Y^N)\Lambda_{ca}=\dim\mathrm{Hom}(c,Y^M)$ agree. Equal inclusion matrices give unitary equivalence inside $\mathrm{End}_{\mathcal C}(Y^M)=\bigoplus_c\mathrm{End}\,\mathrm{Hom}(c,Y^M)$. Lemma T then adjusts the intertwiner inside the commutant.
- **Key theorem.** $\Omega_M^*F(\Omega_N\otimes\eta)=v_F^*\eta$ and $v_F^*v_F=\Omega_M^*\alpha_F(\Omega_N\Omega_N^*)\Omega_M$ are two lines of interchange. Equality holds iff $F^*\Omega_M=\Omega_N\otimes v_F$.
- **Distance.** $\min\|\Omega_M-cV\Omega_N\|^2=2-2\sqrt s$ and $\epsilon\le2-2\sqrt s\le2\epsilon$. The tower step is $\sqrt{2-2\sqrt{1-\epsilon_j}}\le\sqrt{2\epsilon_j}$, and the limit has unit norm because the embeddings are isometric.
- **A7 with details.** For $[F,n_M]=0$, $V^*n_MV=n_N+\eta^*n_K\eta$ is exact, so A7 item 2 applies with $e=\eta^*n_K\eta$.
- **Gate.** $e$ and $p$ are orthonormal because $i^*j=0$. $D_c=1\otimes(1-\pi)+G_\theta\otimes\pi$ is unitary since $\pi$ is a projection. It fixes $n\le1$ because $n\ge2$ on the range of $\pi$ and $\pi$ commutes with $n$. Haar determinants of the four fine configurations are all $\tfrac12$, and only $\{2k+1,2k+2\}$ triggers the control with the window $(2k-1,2k)$ empty.

## Corrections to the brief

1. *Detail is gauge.* For a given $(\alpha,V)$ the detail $\eta$ is not determined. Any unit $\eta$ works, because $V$ differs from $F(1\otimes\eta)$ by an element of the commutant (2(c)). Also a given $F_0$ need not produce $V$ as a global $1\otimes\eta$ at all. General intertwiners are $F_0(\bigoplus v_a\otimes1)$ with $a$-dependent $v_a$. Only $v_1$ reaches the vacuum, so the optimum over $\eta$ is the optimum over all intertwiners at fixed $\alpha$.
2. *No automatic locality.* Exhaustiveness is kinematic. The inclusion matrix fixes no support, and no spread is claimed for $F$ in 2(a) and 2(b).
3. *The gate alters one-particle amplitudes unless controlled.* The uncontrolled mixing of the empty pair with a neutral pair multiplies the one-particle amplitude at every cell outside its window by $\cos\theta$. This is forced for every strictly local dressing that moves the empty window (6(b)). Exact preservation is possible only if the gate acts as the identity on all vectors with $n\le1$, for example by two-cell control. That gate leaves the empty vacuum and every one-particle state fixed, so the brief's wish to change occupancy while preserving low-pass amplitudes is met only for states of occupancy at least two.
4. *A7 is a statement about empty details.* For number-preserving banks, neutral occupied details of density about $g$ are not excluded (5(b)). The brief's global matching theorem and A7 are consistent for this reason.
5. *Summability.* Norm convergence needs the phases of the $\Omega_j$ to be chosen successively. Only $\epsilon_j\to0$ is necessary, and $\sum\sqrt{\epsilon_j}<\infty$ is sufficient. Local expectations give lower bounds on $\epsilon_F$, and an upper bound needs a gap on all charge sectors of $Y^N$.
6. *Hopping.* The sector residual needs $[H_M,n_M]=0$. The cup Hamiltonians change occupancy and fall outside it.

## Attempts to break it

- *Charged detail.* A detail of charge $c\ne1$ leaves $\mathrm{Hom}(1,\cdot)$, so the best neutral detail is the best detail for $K_N\to K_M$.
- *Reduced state in other blocks.* $s_F\le\varphi_F(e_1)$ with strict inequality possible, since $F^*\Omega_M$ may have coarse charge $a\ne1$. This is why $s_F=1$ is equivalent to the pulled-back state being the coarse vacuum state and not merely supported in the neutral block.
- *Degenerate cases.* $N=M$ gives $K=0$ and $F=V$ unitary. $\dim\mathrm{Hom}(1,Y^K)=1$ makes $\eta$ unique up to phase. Both are covered.
- *No neutral pair.* If $\mathrm{Hom}(1,B\otimes B)=0$ there is no gate $G_\theta$. This is stated as a hypothesis of Part 6.
- *Block banks.* A8 does not bound $s_F$ for block-diagonal $F$ with an entangled detail, so Part 5(c) records a gap in coverage and not a result.

## Diagnostics, not proofs

Two private scripts in the scratch area, not committed. In $\mathrm{Vec}$ with $B=\mathbb C$ and $M=6$, $N=3$, $\theta=0.7$ they gave amplitude $0.76484=\cos\theta$ for the uncontrolled gate, mean occupancy $2.20751=2+\tfrac12\sin^2\theta$ after $D_c$, weight $0.10375=\tfrac14\sin^2\theta$ on occupancy four, and unitarity of $D_c$ with $D_c\xi=\xi$ on all basis vectors with $n\le1$. A random unitary at $d=2$, $N=3$, $K=2$ gave $\max_\eta|\Omega_M^*V\Omega_N|=\|v_F\|=0.27402$ against $0.26594$ by random search, $\Omega_M^*\alpha_F(p_N)\Omega_M=\|v_F\|^2$ to $10^{-16}$, and the squared distance $2-2\sqrt s$. These checks have no nontrivial charge and test only the arithmetic.

## Not checked

- Any model with nontrivial fusion, including half-$E_8$. No categorical numerics were run.
- Novelty. Lemmas E and T and the inclusion-matrix classification are standard algebra, and no source was consulted.
- W10 and W9, on which 1(e) and 6(d) depend. The A7 hypotheses ($M\ge2N$, $N\ge2$, $d>1$) were taken from its statement and not rechecked.
- Whether any finite-depth bank gives $\epsilon_F\to0$ for the G3 vacua. Nothing here decides it.

## Integration check

Suggested register row. **W14.** Label, scope and dependencies in the verdict table. Claim text. Every categorical isometry and every unital refinement with the stated inclusion matrix is a bank with neutral detail. For prescribed vacua the best detail is $v_F$ and the squared overlap is the fine vacuum weight on the image of the coarse vacuum projection. Trace distance gives observable bounds and a summability criterion for norm-convergent vacua. Scope. Kinematics only, no locality unless the bank is a finite-depth circuit, no claim about the interacting vacuum. Dependencies G3, A7, A8, with W10 only for 1(e) and 6(d). The `research/README.md` and the tests were not edited. The arithmetic of 6(d) is a candidate exact test.

## Second review by Opus 5.5

*Opus 5.5, 14 December 2026, as an independent referee of the whole of W14, including the items Sonnet 5.5 marked *(referee)*. Consulted were the note, the review above, [annulus-vacuum.md](../annulus-vacuum.md) items 1 and 2, [anyon-bank.md](../anyon-bank.md) items 1 to 5, [hopping.md](../hopping.md) items 2 to 5 and the [register](../README.md) rows W9 to W13. Every proof in the note was re-derived. Additions are marked *(second referee)* in the note and have had no further reader.*

### Verdict

| Label | Verdict |
|---|---|
| W14 Parts 1 to 4, 5(a), 5(b), 6(a) | **Accepted**, with the corrections of the first review. Hypotheses as in the table above. |
| W14 *(referee)* items 6(b), 6(c), 6(d), 7(b) and the 5(b) sharpening | **Accepted** on re-derivation, with the scope corrections below. |
| W14 1(e), 6(d) | **No longer conditional.** W10 was registered as reviewed in commit 3743845. Items 1 to 5 of W10, which are all that 1(e) and 6(d) use, do not depend on W9. |
| W14 *(second referee)* items 3(f), 3(g), 4(b'), 6(e), 7(c) extension, 7(d), 7(e) and the domain paragraph | **Proposed.** Each needs a reader other than Opus 5.5. |

No claim about the interacting vacuum, a limit net or any gap follows.

### Corrections made in the note

1. *Domain.* Banks act on the open chain and on every $\mathrm{Hom}(z,Y^n)$. The periodic G3 and G5 Hamiltonians have a seam term that is not in $\mathrm{End}_{\mathcal C}(Y^{\otimes n})$, so 7(a), 7(b) and 4(c) do not apply to them. 7(c) uses only $H_N\Omega_N=E\Omega_N$ and holds for any self-adjoint operators on $K_N,K_M$. This is now stated. Part 3 is for $z=1$. For charged vacua the neutral-detail optimum can be strictly below $\|v_F\|$ (3(g)).
2. *Class bounds.* The scope bullet derived "every $V$ of A7 is a bank" from 2(a), which concerns morphisms. A7's $V$ are Hilbert isometries $K_N\to K_M$. The correct reason is the charge-one block argument of 5(a). The conclusion stands.
3. *Gap bound.* 7(c) holds for every unit $\eta$, not only the optimal one.
4. *Necessity of control.* Correction 3 of the first review says exact preservation is possible "only if" the gate fixes all vectors with $n\le1$. No proof was given and it is false. What holds for every unitary $D$ is that preserving the bare one-particle low-pass amplitudes is equivalent to $DV_0\psi=V_0\psi$ on occupancy one, by a norm argument. A gate rotating the antisymmetric one-particle vector of an aligned Haar cell into a pair fixes all of $V_S$ yet moves an $n=1$ vector, and composed with $D_c$ it still changes occupancy (6(e)). The answer in brief no longer reads "unless two occupied cells control it". 6(b) now requires $|c_D|<1$ and a column meeting the complement of $I$, since a pure phase or a window covering the column's support evades it.
5. *Bare versus dressed.* 6(b) concerns bare matrix elements in the original basis. For a full layer of $G_\theta$ they decay as $\cos^L\theta$. This says nothing about quasi-particles over a dressed background. Following the GPT-6.3 Astra observation, 7(d) states that for any local unitary dressing $C$ the vectors $C\psi_k$ are orthonormal over the new vacuum $C\psi_0$, $CHC^*$ is local through the light cone of 1(d) and transports them exactly, while the bare count changes. 7(e) records the limit. If $H_M$ is preassigned, $R_{CF}=C(C^*H_MC-\alpha_F(H_N))V_F$ needs an independent estimate, and conjugation cannot show alignment with existing fine physics.
6. *Compressed detail.* $s_F=\Omega_M^*\alpha_F(p_N)\Omega_M$ depends on $F$ only through $\alpha_F$. A detail-only change or any gauge of 2(c) therefore leaves the optimum unchanged, and a dressing helps only by changing $\alpha_F$, equivalently by replacing $\Omega_M$ with $D^*\Omega_M$ (3(f)).
7. *Trace distance.* On the whole coarse algebra $\epsilon_F\le T_F\le\sqrt{\epsilon_F}$, with $A=p_N$ giving the lower bound. Local observables give only lower bounds on $\epsilon_F$, so they cannot certify a small defect, and 4(c) needs a global $h$ with a gap on every coarse charge block (4(b')).
8. *Resonance.* 7(b) is empty for bare W10 banks, which preserve $n$. After a count-changing dressing it penalises only sectors whose spectrum stays away from $E$ and gives nothing at resonance. W11's spectra live on the punctured ring, whose seam is not a morphism of $Y^{\otimes M}$. The open-chain sector spectra were not computed. After $H_M=CHC^*$ the bound moves to the dressed count and adds nothing.

### Checks

- Parts 1 to 5: interchange identities, the commutant $\bigoplus_a\mathrm{End}_{\mathcal C}(a\otimes Y^K)\otimes1_{H_a}$, the inclusion matrix $\dim\mathrm{Hom}(c,a\otimes Y^K)$, the bounds $\epsilon\le2-2\sqrt s\le2\epsilon$, the tower step, and A7 item 2 with $e=\eta^*n_K\eta$ (a scalar, since $\eta\in\mathrm{Hom}(1,Y^K)$). All agree.
- Part 6: unitarity of $G_\theta$ and $D_c$, the fixed space, and the Haar determinants $\tfrac12$ with consistent fine indexing ($k\mapsto\{2k,2k+1\}$, so the window at odd $m$ straddles).
- Diagnostics (private scratch, $\mathrm{Vec}$ with $B=\mathbb C$, $M=6$, $N=3$, $\theta=0.7$): the layer factor $\cos^2\theta/\sqrt2$, $G'_\theta$ fixing $V_S$, $D_cG'_\theta$ fixing all low-pass images with $n\le1$, and mean occupancy $2+\tfrac12\sin^2\theta$. These test no categorical content.

### Not checked

- No categorical numerics, including half-$E_8$. The claim $x\prec x\otimes x$ is read off $Y^{\otimes2}=2\cdot1+3x+y$ and was not checked independently.
- No finite-depth bank with $\epsilon_F\to0$ for the G3 vacua and no lower bound for bounded circuits.
- Novelty. 7(d) is the standard observation that unitary conjugation preserves dynamics, and no source was consulted.
- `research/README.md` and the tests were not edited. Before a register row, a third reader should check the *(second referee)* items. 6(d) and 6(e) are candidate exact tests in $\mathrm{Vec}$.

## Third review by Sonnet 5.5

*Sonnet 5.5, 14 December 2026, as reader of the items that Opus 5.5 added or marked *(second referee)*: 3(f), 3(g), 4(b′), 6(e), 7(c) extension, 7(d), 7(e) and the domain paragraph. Sonnet 5.5 wrote the first version of the note, and these items were written by Opus 5.5, so the reader differs from the writer. Consulted were the note, the two reviews above, [annulus-vacuum.md](../annulus-vacuum.md) items 1 and 2 and the [register](../README.md). Nothing in `archive/` was used. Everything below was rederived afresh.*

### Verdict

| Label | Verdict |
|---|---|
| W14 3(f), 3(g), 4(b′), 6(e), 7(c) extension, 7(d), 7(e), domain paragraph | **Accepted** after the two repairs below. Hypotheses as stated in the note: unitary fusion category, $Y=1\oplus B$ with an isometric vacancy, banks in $\mathrm{End}_{\mathcal C}(Y^{\otimes M})$. |
| W14 as a whole | **Reviewed.** Every item has now been read by a model other than its writer. |

No claim about the interacting vacuum, a limit net or any gap follows. Nothing new is claimed.

### Rederived

- **3(f).** For a gauge $F\mapsto F(1\otimes h)$ with any unitary $h$, $v\mapsto h^*v$ preserves the norm, and in general $s_F=\Omega_M^*\alpha_F(p_N)\Omega_M$ sees only $\alpha_F$. For a dressing $\alpha_{DF}(p_N)=D\alpha_F(p_N)D^*$ gives $s_{DF}=s_F[D^*\Omega_M]$. Both hold.
- **3(g).** For simple $z$, $\Omega_N\Omega_N^*$ is a rank one projection on $H_z$, $v_F=(\Omega_N^*\otimes1)F^*\Omega_M\in\mathrm{Hom}(z,z\otimes Y^K)$ and $v_F^*v_F=s_F1_z$ since $\mathrm{End}(z)=\mathbb C$. A neutral detail gives overlap $v_F^*(1_z\otimes\eta)$, so the optimum is the norm of the component of $v_F$ in the isometric image $1_z\otimes\mathrm{Hom}(1,Y^K)$. A general intertwiner has independent isometric blocks $v_a$, so the optimum over intertwiners is $\|v_F\|$. The note's "may be smaller" is correct and no example was constructed.
- **4(b′).** $T_F\ge\Delta_{p_N}=1-s_F$ because $\omega_N(p_N)=1$ and $\varphi_F(p_N)=s_F$. The upper bound is 4(b) with $\Psi=V_{F,\eta_*}\Omega_N$, since $\Psi^*\alpha_F(A)\Psi=\omega_N(A)$. A supremum over a subalgebra can only decrease, so local expectations bound $\epsilon_F$ from below only. Correct as stated.
- **6(e).** $a=(j\otimes i-i\otimes j)/\sqrt2$ and $b=(j\otimes j)\mu$ are isometries $B\to Y^{\otimes2}$ with $a^*a=b^*b=1_B$ and $a^*b=0$ by $i^*j=0$. They are morphisms because they are composites of tensor products of morphisms, so $G'_\theta=1+(\cos\theta-1)(aa^*+bb^*)+\sin\theta(ba^*-ab^*)$ is a unitary element of $\mathrm{End}_{\mathcal C}(Y^{\otimes2})$ and uses no braiding. In the image of $V_S$ an aligned pair $(2k,2k+1)$ carries only $e$ or the symmetric vector $s=(j\otimes i+i\otimes j)/\sqrt2$, because the two Haar rows coincide and a second particle gives a vanishing minor. The overlaps $s^*a=s^*b=e^*a=e^*b=0$ show that $G'_\theta$ fixes it. The vector $a$ has $n=1$ and is moved to $\cos\theta\,a+\sin\theta\,b$. The equivalence in the first sentence of 6(e) is the norm argument with $V_0$ preserving $n$. For half-$E_8$, $B=x$ and $N_{xx}^x=1$ give $\mu$.
- **7(d), 7(e).** The light cone is 1(d) applied to $h_x$ and each layer of $C$, giving $r+2t(w-1)$. Also $e^{-i\tau CHC^*}=Ce^{-i\tau H}C^*$, so eigenvectors and orthonormality transport. 7(a) with $D=C$ gives $R_{CF}=C(C^*H_MC-\alpha_F(H_N))V_F$, which is 7(e) and, for $H_M=CHC^*$, the undressed residual up to the isometry $C$.
- **7(c) extension.** $R\Omega_N=(H_M-E)V\Omega_N=(H_M-E)\chi$ uses only $H_N\Omega_N=E\Omega_N$ and $H_M\Omega_M=E\Omega_M$ on $K_N,K_M$, so any self-adjoint operators work.

### Repairs made in the note

1. *Domain.* The paragraph said Parts 3 to 5 and 7(c) use only $z=1$, which 3(g) contradicts. It now says "except 3(g), which takes $z$ simple, and 7(b), which allows any $z$".
2. *7(d).* "The conserved count is $CnC^*$" needs $[H,n]=0$. The hypothesis is now stated. Orthonormality and exact transport do not need it.
3. *Status line.* The header no longer says "proposed until registered" and records this review.

### Diagnostics, not proofs

A scratch script in $\mathrm{Vec}$ with $B=\mathbb C$ ($Y=\mathbb C^2$, $V_S$ by minors, $M=6$, $N=3$, $\theta=0.7$) gave: $V_S$ an isometry, $G'_\theta$ unitary, fixing $V_S$ for each of the three aligned pairs, moving $a$ and fixing the symmetric vector and $e$. $D_c$ was unitary and fixed every coarse input with $n\le1$ and the inputs $101,110$. On the coarse pair $011$ it gave mean occupancy $2.20751=2+\tfrac12\sin^2\theta$, on $111$ it gave $3.10375$, and $D_cG'_\theta$ again fixed all low-pass images with $n\le1$. The script tests the arithmetic only, with no nontrivial charge, and is not a repository test.

### Not checked

- Any nontrivial category, including half-$E_8$. That $x\prec x\otimes x$ is read from $N_{xx}^x=1$ and was not rechecked beyond the fusion rules in the overview.
- Novelty. 7(d) is the standard fact that unitary conjugation transports dynamics.
- The statement of 3(g) that the neutral optimum can be strictly smaller has no example.
- Dependences on W10 items 1, 4 and 5 were taken from the register, not rederived.
