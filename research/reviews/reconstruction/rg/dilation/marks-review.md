# Independent review of the marked part of PR131 and PR132

*Signed by Claude Opus 5.6 (model ID `claude-opus-5-6`, dispatched as effort xhigh), 22 December 2026. Writer GPT-6.3 Astra. Repository revision `86b17fbd3c4426ac30833d5b305e6b9648098e28`.*

| File | Working-tree SHA-256 reviewed |
|---|---|
| [dilation.md](../../../../reconstruction/rg/dilation.md), §§5–6 | `c75eb5cd9278b8c9bf212c52fff4e4ecded90a53f936e4b48a65c227eebc3d52` |
| [dilation-check.md](../../../../reconstruction/rg/dilation-check.md), §§B–C and the parts of §A that concern marks | `93f2b913837905d9fba1a7f971f77580341c2165301fbb204517aa720684148a` |

**Scope.** Actual maps, local operations, cutting charts and shifted sectors. DIL1 and DIL2 are taken as hypotheses, as assigned. I re-derived the numbered steps below and did not rely on the same-model audit in PR132 §A. No numerics were used. Other referees' files (`spectral-review.md`, `repairs.md`, `repairs-recheck.md`) were present in this directory when I finished. I have not opened them.

**Verdict.** I found no significant break. Every marked output holds under its stated hypotheses. Two need a small repair of wording or of one citation. PR1 (I) is genuinely unnecessary for C1 and C2. The most useful by-product is that DIL6 (21), B2 and C1 need far less than DIL1. Supplement R4 derives what they use from PR10 T-A, T-B and (H) alone.

## 1. Verdict by output

"DIL1", "DIL2" mean those outputs taken as hypotheses. "(H) on all late even sizes" is part of DIL1's inputs and cannot be weakened to the sampled sizes, because the strip estimate uses intermediate circumferences.

| Output | Verdict | Hypotheses actually used |
|---|---|---|
| DIL5 with (17) | accept | DIL2 with (9), (12) on each fixed edge. Any isometries, label mixing allowed. A15.2. The sentence on truncated trials is conditional on DIL3a. |
| (18) | accept | (10), full relative entropy, $Z_l(b)\ge1$, $\sup_l Z_l(b)<\infty$. |
| Marks paragraph | accept with stated repair (F3, R1) | DIL5 and full-output convergence of representatives and adjoints. |
| DIL5a, words | accept | DIL2 and DIL5, label-preserving full isometries, (19) for all rational pairs $I\Subset J$ and all fixed $K$, L83.1–3. |
| DIL5a, height option | accept | The same with (19) also for height balls, L3 items 1–4. |
| Square measurement | accept | DIL5, full trials, $h_n$ added inside the same limit inferior. |
| DIL6, traces (21) | accept | PR10 T-A, T-B with (R), (H) on all late even sizes, $n,l$ even, $l/n\to1$, common segment at most $\alpha n$ cells, $\alpha<1$. |
| DIL6, cut-line unitary | accept | (21) for finite lists, ordered heats, L83.1–3. Further selection. |
| DIL6, whole circle, unit | accept | The previous row, (G) for the vacuum line, A54.2 at $p=1$, L78.3 (4), L78.4. |
| DIL6a | accept | DIL6, (I) on both compared sequences for every proper arc, PR2 V3–V4, PR3 M1–M2, PR7 C1–C2, finite parts of A70. |
| DIL6b, unit | accept | DIL5a (words) on its recentred extraction, DIL6. |
| DIL6b, joint | accept with stated repair (F1) | DIL5a with heights, (I) on the full schedule, DIL6a. C2 removes (I). |
| B1 | accept | Finite. A1 (S), (T), (P), centrality of the cups, naturality. (R) only for the reflected gates. |
| B2 | accept | PR10 T-A, T-B, (H) on all late even sizes, B1, A52.1. Not (G), not (I). |
| C1 | accept | B2, ordered heats, L78.3–4, L83.1–3, PR7 C1, A70.1. (G) only for the vacuum. Not (I). |
| C2 | accept | DIL5a with heights on its recentred extraction, DIL6b ⟨1⟩1, C1. Not (I). |

**Unreviewed material.** Nothing from PR124–PR130 or PR134 enters §§5, 6, B or C. PR129 S1 and PR130 §F are named in DIL1 for provenance, and DIL1's proof is written from PR10. PR130 §G enters DIL1a and PR129 S2, PR130 §D enter DIL4. None of these is used here. The unreviewed inputs of the marked part are DIL1, DIL2 and, for one sentence of DIL5, DIL3a. All other citations are to register entries marked reviewed, and in each case the cited statement supplies what is used. Two of those entries carry heat hypotheses of the uniform cup models (A54 §§1, 3 and A70 §§2–3). Only their finite parts (A54.2, A70.1, the substitution in A70.3 step 2) are used here, apart from the versions reproved in PR2 V4 under (I). That is legitimate.

## 2. Findings in order of severity

No finding affects a conclusion. F1–F3 should be edited before registration.

**F1. DIL6b Output, "equivalent as in DIL6a" (minor, scope).** DIL6a includes the matching of charged families by the *same coupons* on a cut line. The composite with the reference scale does not have this property. (19) tests balls of words and heights, so the edge from $s$ to $qs$ is known to match algebras and not named coupons. C2 says this correctly. *Repair.* In DIL6b read "its joint word and closed height algebras, time and vacuum line are equivalent to those at $1$. The charged families are matched by common coupons only between $m_i$ and the nearby grid sizes."

**F2. Angular translations (minor, scope).** No output listed above states that the equivalences intertwine rotations. The word "equivalent" should not be read that way.

- For DIL5a, hence for DIL6b and C2, nothing is known. If $w_s$ are limiting shifts, $U^*w_{qs}U$ and $w_s$ move the arc algebras in the same way. They can differ by a unitary implementing an internal automorphism that preserves each arc algebra and commutes with time.
- For C1 the same representatives are used on both rings. Hence $U$ intertwines conjugation by a common integer shift on any mark whose support and translate stay on the line. The shift operators themselves can still differ by a unitary commuting with those marks.
- DIL6a ⟨1⟩QED does prove the operator statement for paired common shifts, using density from (I). Dropping (I) loses this, vacuum preparation and uniqueness of $U$. It loses nothing in the stated Outputs of C1 and C2.

**F3. Marks paragraph, ⟨1⟩QED, use of L88.1 on "a fixed path" (minor, citation).** L88.1 assumes unital Schwarz maps. DIL5 paths may use reverse edges, where $X\mapsto VXV^*$ is not unital. PR132 A3 notices this and restricts to forward chains. The restriction is not needed. R1 below covers all fixed paths, since a reverse edge has zero product defect.

**F4. PR132 §A2, formula for the excess in (10) (minor, false as printed).** With $p=ry^2$ the bracket minus $(\sqrt p-\sqrt r)^2$ is
$$ r(2y^2\log y-y^2+1)-r(y-1)^2=2r\,y\,(y\log y-y+1). $$
The text omits the factor $y$. At $y=0$ its expression gives $2r$ and the true excess is $0$. The inequality in (10) uses only the sign and stands.

**F5. PR132 §A3 on DIL6 ⟨1⟩3, need for the paired-ball choice (minor, overstated).** A3 says that choice "is needed for the assertion about every common pair". Two dense lists, one from each side, already determine the answer. See R2. The construction in dilation.md, offered there with "if needed", is correct and convenient.

**F6. DIL5, "converges in the energy form norm on every fixed input band" (cosmetic).** If $K$ is a limiting eigenvalue, $1_{[0,K]}(D_n)$ need not converge. Take $K$ regular, or restrict from a larger regular band. (18) itself holds for every $K$.

**F7. B2, constants (cosmetic).** The $O(|l-n|/n)$ constant also depends on the number $p$ of marks, the spacings $y_j$ (upper and least values), $\alpha$, the clearance, the category and the bond. The text lists only what it is uniform in.

**F8. Provenance.** The audit in PR132 §A was made of the submission with SHA-256 `83d013c2…`. The [source table](../../../../reconstruction/rg/README.md#source-provenance) says that the committed edition changes links, introductions and trailing whitespace only. The submission is not in the repository, so I could not check that. This review concerns the two hashes at the top.

## 3. Re-derivation of the load-bearing steps

### DIL5, (18) and marks

- **(17).** Splitting the input by $P_V$ gives $\|F-VBV^*\|_2^2=\|FV-VB\|_2^2+\operatorname{Tr}(1-P_V)F^2$. Splitting the output gives $\|FV-VB\|_2^2=\|C(F)-B\|_2^2+\operatorname{Tr}V^*F(1-P_V)FV$. The last term is $\operatorname{Tr}(C(F^2)-C(F)^2)$. This is A15.2 on the larger ring. The bound by $R$ is (10) with $\sqrt{V\rho_nV^*}=V\sqrt{\rho_n}V^*$.
- **Capture in both directions.** Let $E$ be the band projection at a regular $K$. In ordered coordinates the two finite bands are eventually the same coordinate span, because half-time traces force $e_{n,i}\to\infty$ uniformly in $i$ and only finitely many indices matter. A continuous $f$ with $f(0)=0$ that is $1$ on the retained heat values gives $\|E_m-VE_nV^*\|\to0$ from (12). Then $\|(1-E_m)VE_n\|\to0$. Also $\|E_mV(1-E_n)\|^2=\|E_m(P_V-VE_nV^*)E_m\|\to0$, using capture $\|(1-P_V)E_m\|\to0$. Both Gram matrices tend to the identity, so finite matrices converge along one diagonal extraction to unitaries on each band. They commute with $e^{-bD}$ by (12).
- **Label mixing.** The target space is the same labelled space because DIL2 ⟨1⟩5 makes each label's list constant. The limit $U$ then permutes nothing by itself. It is an arbitrary unitary in each finite energy eigenspace and need not respect labels. The text claims label preservation only for label-preserving $V$, which is right. DIL5a correctly requires that hypothesis.
- **Truncated trials.** From $\operatorname{Ent}(P^{[k]}\mid\rho_{qn})\to0$ one gets $\|P^{[k]}-\rho_{qn}\|_1\to0$. The omitted weight is at most $Z_n(b/2)^2/k$, since $e^{-be_i/2}\le Z_n(b/2)/i$. Hence (12) for every isometric extension. The existence of the selected edges is DIL3a and was not reviewed.
- **(18).** With $p=e^{-be}/Z_n$, $r=e^{-be'}/Z_m$, discard $+r$ and use $Z_m\ge1$. The bracket is at least $p[be'-bK-\log\sup Z-1]$. The threshold on $M$ makes the subtraction less than $be'/2$. Insert $p\ge e^{-bK}/Z_n$ and sum $u_{ik}e'_k$. The constant $2b^{-1}e^{bK}Z_n$ is correct.
- **Marks.** If $A_m$ and $A_m^*$ converge in full output, then $A_mV\xi_n\to aU\xi$ in norm. Hence $V^*A_mV\xi_n\to U^*aU\xi$ and $(1-P_V)A_mV\xi_n\to0$, because $1-P_V\to0$ strongly on physical vectors. The flip example of L60 shows the hypothesis cannot be dropped.

### DIL5a

- **Compact sets.** The metric $d_D$ gives the weak topology on the unit ball. After one diagonal extraction the compressed finite balls converge in Hausdorff distance for every $s\in\Gamma$ and rational arc. So $K_s(I)$ is the set of all cluster points, and each is a full-sequence limit. Only arcs are needed. An inner region of an arc lies in a smaller arc, so closure of the basis under unions in L83.3 plays no role.
- **⟨1⟩2 with growing cutoffs.** (19) is used only for each fixed integer $K$. Choose thresholds $i_K$ beyond which its left side is below $1/K$ and set $K_i=\max\{K\le i:i_K\le i\}$. The chosen coarse contractions $B_i\in\mathcal B_n(J)$ satisfy $\|P(K_i)(V^*A_iV-B_i)P(K_i)\|\to0$. Every finite-energy vector is eventually in the range of $P(K_i)$. Thus $B_i\to U^*XU$ weakly and $U^*XU\in K_s(J)$. No rate in $K$ is used. For the averaged version, Markov's inequality on finitely many tests at each stage suffices.
- **⟨1⟩3.** (20) embeds $K^-_{qs}(I)$ isometrically in $K^-_s(I)$, so the $\epsilon$-packing number is nonincreasing in both exponents. Its minimum over the quadrant is attained and persists to the northeast. If the numbers agree, a point of the larger set at distance at least $\epsilon$ from the smaller would enlarge a maximum packing. So the distance is below $\epsilon$ at all later points. The threshold depends on $\epsilon$ and $I$. That is enough.
- **⟨1⟩4.** For fixed $h$ every scale $6^hs$ is in $\Gamma$. All requirements concern finitely many pairs $(s,I)$, edges, coordinates and one compact rectangle, and each holds for all large $i$ on the *first* extraction. So $i(h)$ exists. Scale invariance (7) is what makes the array at parameter $6^hN_i$ converge to the same limit, with $\alpha_{6^hN}(x)=6^h\alpha_N(6^hx)$. The sandwich $H'_s(B)\subseteq K'_s(B)\subseteq H'_s(J)$ then replaces inner by raw sets. No size outside the samples is used.
- **What is concluded.** For the limits $U'_{s,q}$ of the given edges, $U'^*\mathcal A_{qs}(I)U'=\mathcal A_s(I)$ for every arc. Vacuum line and time are preserved, since $U'$ commutes with $D$ and preserves labels. Representatives on the two rings are unrelated. The equality is available on the recentred sizes and not necessarily on the original $N_i$. The algebras can be scalar.
- **Closed heights.** $V^{\rm cl}=\bigoplus_pV_p\otimes1$ through L3's unitary. Height matrices on adjacent cells fix the shared height and commute, so L83.2 applies to the algebras generated on site sets. The multiplicity factors are finite and independent of size. The argument is then word for word the same.

### Square measurement

Full-output convergence of both two-edge paths on finite bands and the uniform tail of $\rho_n$ give $h_n\to\operatorname{Tr}\rho\,|U_{2s,3}U_{s,2}-U_{3s,2}U_{s,3}|^2$. The state $\rho$ is faithful, so the limit is zero exactly when the paths agree. In the amended test, (10)–(11) write the left side as an average of nonnegative terms plus $o(1)$. So both kinds of term vanish on a subsequence of windows. Boundary squares have vanishing weight and $h_n\le4$. Commuting squares on $\mathbb Z^2$ give path independence. Nothing is said about a scalar holonomy when the test is absent.

### DIL6

- **Turned strip.** At fixed mesh $\epsilon=T/M$, $T=n\sum y_j$, the turned internal layer is $\mathsf A=\bigotimes(dP+\epsilon K)$ and the boundary layer is $\mathsf B=\bigotimes(dP+\epsilon S(B))$. (R) is used in three places. First, $K\ge0$ and $KP=0$ give the half layer $\sqrt d\,P+\sqrt{\epsilon K}$ at the strip ends. Second, $\mathsf B$ and $S_w=e^{-fT}\mathsf A^{1/2}\mathsf B\mathsf A^{1/2}$ are Hermitian. Third, a gate with Hermitian turn equals its own spatial reflection, so the mirror strip carries the original bond. Positivity of $S_w$ is neither true in general nor used.
- **Same strip on both rings.** The microscopic time $T$ and the mesh are common. The marks and $k$ whole columns with half layers at both ends form $V_w$, with factor $e^{-fTk}$. Only the number $r-k$ of empty columns depends on $r$. The finite matrix $C$ is the same. Hence $g^r_w=\operatorname{Tr}S_w^{r-k}V_w$ exactly at each mesh, for any number of insertion rows, with the transverse seam placed off those rows.
- **Strip norm.** $\operatorname{Tr}V_w^*V_w$ is the turned trace at circumference $2k$ with the pairs $A_j\otimes(A_j^*)^\vee$ at the original times. In the forward direction this is a trace of positive heats and contractions. Bound one heat in trace norm at aspect $ny_1/2k$ and the others in operator norm. The scalar $e^{Tw_{2k}}$ is bounded by T-B. The bound does not see whether marks commute.
- **Changing the length.** For $u=\min(n,l)-k$, $v=\max(n,l)-k$, both even, $|r^v-r^u|\le(v-u)|\log r|\max(r^u,r^v)$ holds for absolute eigenvalues. Trading $|\log r|$ against $r^{u/2}$ or $r^{-v}$ costs $O(1/n)$ and leaves $r^{d_-}+r^{d_+}$, whose squares are summable by the empty bounds at $2d_\pm$. This gives $O(|l-n|/n)$ in (21).
- **An attempted break.** A shift by $o(n)$ cells can converge to a nontrivial internal unitary, since no lattice momentum bound is available (A58 scope). If adding cells inserted such a twist at the seam, spectra and marks near the far end of the line would jump. An oscillation in circumference needs eigenvalues of $S_w$ off the real axis or of negative sign. The first is excluded by Hermiticity. The second has period two and is invisible at even widths. So evenness of $n$, $l$ and $k$ is essential and is present.
- **Energy projections and the unitary.** Coefficients of each Dirichlet series are bounded by $\operatorname{rank}P_e$, so successive removal of least exponents is valid slot by slot. Under a cutoff $E$, words in the $EaE$ expand through $E=\sum P_e$, and traces of all star polynomials agree. Then $p(a)\mapsto p(a')$ is well defined by $\operatorname{Tr}p^*p$, trace preserving and unital, hence implemented on the finite space. The unitary commutes with each $P_e$. Compactness on energy blocks removes the cutoff.
- **Across the cut.** Let the cut lie in $I$ and $J$ be the open complement. Then $U\mathcal A(I)U^*\subseteq U\mathcal A(J)'U^*=\mathcal A'(J)'$ on the unit. For $I\Subset I_0$ the cells outside $I_0$ lie compactly in $J$, and A54.2 at $p=1$ identifies their word algebra with the finite commutant of that of $I_0$. L78.3 (4) gives representatives on $I_0$. This never multiplies weak limits. It is restricted to the unit because on the joint space the finite commutant also contains label-changing maps. C1 handles those.

### DIL6a and DIL6b

- **DIL6a ⟨1⟩2.** $e^{itnL}$ restricted to the common segment is the same word unitary on both rings. On the $l$ ring it corresponds to time $(n/l)t$ in $D_l$ units. The multiplier $2(1-\operatorname{sinc}x)$ is at least one for $x\ge2$, and $s(n/l)E\ge2$ for $E\ge4/s$ eventually. This gives tightness. The same finite word computes every Gram entry.
- **DIL6a ⟨1⟩QED.** Scaling the joint shift by one scalar per ring fixes the finite vacuum. With that choice $W_nB(t)\Omega_n$ is the preparation by the translated coupon, by A54.2 step 4 and A70.1 step 3. So $Uw=w'U$ holds on a dense set. Then $U\mathcal A(I)U^*=w'^{-k}U\mathcal A(I+k\delta)U^*w'^{k}=\mathcal A'(I)$. No full turn is made and no twist enters.
- **DIL6b ⟨1⟩1.** Paths are products of *limiting* unitaries, each exactly carrying $K^-$ sets onto each other. Their number may grow without error. The limit is taken in a compact group of label and energy preserving block unitaries. The sandwich $K^-(B)\subseteq K(B)\subseteq K^-(J)$ passes to it. The diagonal choice $l_{i(j)}=s_jN_{i(j)}$ uses only heats and finitely many ball sets at grid sizes, and $l_{i(j)}/m_{i(j)}\to1$.

### B1 and B2

- **(B1).** Centrality of $R_q$ at $\bar P$ gives $(1_C\otimes e^q_{\bar P})(R_Q\otimes1)=((e^c_{\bar P})^*\otimes1)(1\otimes R_Q)$. Naturality of $e^c$ at $R_P^*$ gives $(1_C\otimes R_P^*)((e^c_{\bar P})^*\otimes1)=(R_P^*\otimes1_C)(1\otimes e^c_P)$. Substituting $e^{qz}_{\bar P}=(e^q_{\bar P}\otimes1)(1\otimes e^z_{\bar P})$ in $J L_P^{qz}f$ and applying the two identities in turn leaves $L_P^z$ of $(e_P^c\otimes1)J f$. Types agree at every stage. $J$ is isometric by A1 (P), with no dimension factor.
- **Gates at the spectator.** For a gate $g$ on $AP$ with $C$ between, moving right uses $e^c_P$ and moving left uses $(e^c_A)^*$. The two results differ by $e^c_{AP}$, and $e^c_{AP}(1\otimes g)=(g\otimes1)e^c_{AP}$. So the rule is well defined. Half-cell crossings are allowed because each strand $u$ is an object of $\mathcal C$.
- **Reflection.** From the two evaluations on $\bar C\bar PPC$ and $\bar P\bar CCP$ one gets $(e^c_P)^\vee=e^{\bar c}_{\bar P}$. The reflected crossing is $(e^{\bar c}_{\bar P})^*$, which moves $\bar c$ to the opposite side. Reflection preserves composition order, so it sends the slab rule to the slab rule with the opposite move. That is the same operator by the previous item.
- **Marks.** The map $(a\otimes1)$ acts on $\operatorname{Hom}(1,CXW)$ by postcomposition, so $\|M_r(a)\|\le\|a\|$ and $M_r(a)^*=M_r(a^*)$. Left padding is the displayed conjugation by crossings, by (B1) at $z=1$ and interchange.
- **Exterior commutant.** Bend the whole prefix $CX$ to the source. An intertwiner of $\operatorname{End}(W)$ becomes right multiplication by $s:\overline{C'X}\to\overline{CX}$. The block weight is $d_i$ on both sides, so $\|s\|\le1$, with $s=0$ on simples absent from $W$. Then $a^\vee=s$ and $\|a\|=\|s\|$. This is sharper than the $\sqrt{d_p}$ of A54.2 because the spectator is kept on both sides. Label projections commute with the exterior, so a joint contraction has contractive blocks.
- **Traces.** At external label $1$ the slab with spectator $F\bar q$ is $J_q(\cdot)J_q^{-1}$ of the heat on $K_{q,r}$, so the forward unit trace of the diagram is the ordinary trace in (B2). At other external labels $z$ it is the heat on $K_{qz,r}$. This is needed only to apply $C$ and to bound. The spectators close up inside the strip, so both end cuts carry only the $2M$ ordinary strands and $S_w$ is unchanged.
- **Two spectators.** In the doubled strip each slab contains $C$ and its mirror. Gathering them gives a direct sum of ordinary rings of $2k$ cells over a list of punctures fixed by the category. Its bottom energy is nonnegative with the common subtraction by T-A, and its trace is at most a fixed multiple of $Z_{2k}$. Different slabs use different unitary coordinates. That is harmless, since between them only contractions occur. Neither (G) nor the lower bounds of DIL1 are used.

### C1 and C2

- **One unitary for all labels.** The generators now include label projections, energy projections and rectangular marks $q\to w$ on one joint space. The unitary therefore has a definite relative phase between two sectors whenever a surviving mark connects them. The remaining freedom is a unitary commuting with $D$, labels and all line limits (R2).
- **Same representatives.** Let $A_n=M_n(a_n)$ converge in full output on the first side to $X$. The weak limit of $M(a_n^*a_n)$ is then $X^*X$. Step 1 gives the second weak limits $UXU^*$ and $UX^*XU^*$, so $\|A'\xi\|\to\|UXU^*\xi\|$. With weak convergence this is full output convergence. It uses that marks on one segment compose as morphisms.
- **Coupon formula.** Applying the displayed $a$ to $J_qf$ and using the zigzag $(\bar R_Q^*\otimes1)(1\otimes R_Q)=1$ gives $J_w(K(v)T_q(t)f)$. The norm bound is $\sqrt{d_wd_q}\|t\|$.
- **Heights.** PR7 C1 (2)–(3) write a height contraction as a fixed finite sum of such channels with multiplicity maps independent of size and $\|t_{p,\eta}\|\le\sqrt{d_p}$. Hence $U\otimes1$ matches every weak pair. Full output for the whole sum follows from the two squares, without convergence of each summand.
- **Commutant on the closed space.** $\operatorname{Hom}(a,aXW)=\bigoplus_b\operatorname{Hom}(b,aX)\otimes\operatorname{Hom}(a,bW)$. The two height algebras are the full matrix algebras of the two factors on every nonzero summand $(a,b)$, and both contain the summand projections. The recut $T_X$ of L3 item 3 carries $\beta\otimes\omega$ to the path starting at $b$, so the second algebra is the ordinary height algebra of $W$.
- **Whole circle.** A contraction in the finite commutant of the target algebra on $I_0$ is a finite sum of marks on the complementary line segment. The same coupons on the source commute with representatives of $\mathcal A(I)$, so the paired limits commute with $U\mathcal A(I)U^*$. L78.3 (4) gives representatives on $I_0$. Label-changing marks are included, as they must be on the joint space. Only their exterior intertwining is used.
- **Preparation.** L78, L83, PR7 C1 and A70.1 contain no cyclicity or separation assumption. PR7 C2, PR2 and PR3 are not used. So (I) is unnecessary for C1 and C2. What it would add is listed in F2 and R3.
- **C2.** DIL6b ⟨1⟩1 is independent of (I). Composition with C1 is legitimate because $U'^{\rm cl}$ and $U^{\rm cl}$ use the same multiplicity coordinates. The same proof with the word test alone gives the joint **word** system on the whole circle at every real ratio, without the height option. This is slightly more than the unit statement of DIL6b.
- **Cut charts and twists.** On one ring, moving the cut past a mark $q\to w$ the long way round multiplies it by $\omega_w\omega_q^{-1}$, by A1 item 4. This depends only on labels and is the same on both rings. Common positions measured from two different cuts differ on the wrapped part by $l-n$ cells. C1 claims charged matching on one line only, which is what is proved.

No output asserts a continuous action of dilations, compatibility of selections at different ratios, or a canonical extension of the given edges.

## 4. Supplements by the referee

These are not part of the reviewed text. They need review by a different model before use. None is needed for the verdicts except R1 (for F3).

### R1. Product losses along any fixed path

**Inputs.** Finite spaces $K_0,\dots,K_m$ at each stage and contractions $W_j:K_j\to K_{j-1}$, each an isometry or the adjoint of one. $T_j(X)=W_j^*XW_j$. Bounded $a_0$ on $K_0$ and $a_j=T_j(a_{j-1})$. Physical comparisons on which all $W_j,W_j^*$ and $a_0,a_0^*$ converge in full output, as in DIL5.

**Output.** $D_T(a_0,a_0)=\sum_jT_m\cdots T_{j+1}D_{T_j}(a_{j-1},a_{j-1})$ with every summand positive, and each summand tends to zero in expectation on physical vectors.

**⟨1⟩1.** The identity holds.

**Proof.** The proof of L88.1 ⟨1⟩1 uses linearity and $S_jT_j=S_{j-1}$ only. Unitality is not used.

**⟨1⟩2.** Each $D_{T_j}(x,x)$ is positive. It vanishes if $W_j$ is the adjoint of an isometry.

**Proof.** $D_{T_j}(x,x)=W_j^*x^*(1-W_jW_j^*)xW_j\ge0$. If $W_j=V^*$ with $V^*V=1$ then $W_jW_j^*=1$.

**⟨1⟩3.** The expectations of the summands tend to zero.

**Proof.** On $\xi_n$ the $j$th expectation is $\|(1-W_jW_j^*)^{1/2}a_{j-1}W_jW_{j+1}\cdots W_m\xi_n\|^2$. The vector before the projection converges to a physical vector. $W_jW_j^*\to1$ strongly on physical vectors, since the limits are unitary.

**⟨1⟩QED.** Combine ⟨1⟩1–3. The number $m$ is fixed.

### R2. The correspondence on the line is determined

**Inputs.** The paired comparison of C1 on one cut line (or DIL6, with square marks). A unitary $U$, commuting with $D$ and labels, matching for every rational segment $I$ of the line a list of weak pairs $(x_k,x_k')$ of common marks with $\{x_k\}$ $d_D$-dense in the first limit set $K(I)$. On a further subsequence a common family supported in $I$, of norm at most one, with weak limits $(x,x')$.

**Output.** $x'=UxU^*$. In particular two such unitaries differ by a unitary commuting with $D$, labels and all first-side weak limits on the line.

**⟨1⟩1.** On the further subsequence there is a unitary $U_2$, commuting with $D$ and labels, matching the whole list and $(x,x')$.

**Proof.** The list pairs keep their limits on a subsequence. Apply C1 ⟨1⟩1 / ⟨2⟩2–QED to the enlarged countable list.

**⟨1⟩2.** $x'=UxU^*$.

**Proof.** $x\in K(I)$, so choose $x_{k(r)}\to x$ in $d_D$. Conjugation by $U$ and by $U_2$ preserves $d_D$. Both $Ux_{k(r)}U^*$ and $U_2x_{k(r)}U_2^*$ equal $x'_{k(r)}$. Pass to the limit and use ⟨1⟩1.

**⟨1⟩QED.** Apply ⟨1⟩2 to two unitaries $U,U_2$. Then $U^*U_2$ commutes with every limit $x$ on every rational segment of the line.

### R3. With preparation one unitary serves every cut

**Inputs.** C1 with (G) at the cut $0$ and at a second rational cut $c$, positions measured rightward from each cut. $U,U_c$ are the resulting unitaries, normalised by $U\Omega=\Omega'=U_c\Omega$. PR2 V4 (4) holds on the first sequence, for instance from (I) and (H).

**Output.** $U_c=U$. Hence one unitary matches the common charged families on each of the countably many rational cut lines.

**⟨1⟩1.** For a segment $X$ in an open arc $S$ compactly inside the part of the circle from $c$ rightward to $0$, the two charts give the same finite marks on each ring, at the same cells.

**Proof.** The path of the cut from $0$ through $c$ to $X$ is the direct path. Use $L_{X'}L_X=L_{XX'}$ of A1. A cell at distance $j$ from $c$ is at distance $c+j$ from $0$ on both rings.

**⟨1⟩2.** Vectors $x\Omega$, with $x$ implemented by bounded charge-$p$ endpoints in $S$, are dense in $H_p$, and $Ux\Omega=x'\Omega'=U_cx\Omega$.

**Proof.** Density is V4 (4). An endpoint is the mark of C1 ⟨1⟩2 with $q=1$, $w=p$. On a further subsequence its second weak limit $x'$ exists. Apply R2 in each chart, using ⟨1⟩1 to identify the pair.

**⟨1⟩QED.** $U$ and $U_c$ agree on a dense set of each $H_p$.

### R4. What B2 and (21) need from the spectral part

**Inputs.** PR10 §§1–2 (T-A, T-B) on all even $n\ge n_0$ and $\sup_nZ_{1,n}(b_*)<\infty$. Notation of dilation.md §1.

**Output.** $\log W_n(b)\le C/b$ for $0<b\le1$ at late even $n$, and $n|w_n-w_l|\le C|n-l|/n$ for late even $n$ and even $l\in[n/2,2n]$.

**⟨1⟩1.** $W_m(b)\le C_1$ for $b\ge b_*$ and late even $m$.

**Proof.** T-A gives $Z_{z,m}\le d_zZ_{1,m}$, and $\sum_zd_z^2=\mathcal D^2$. $D_m\ge0$ on all labels, so the trace decreases in $b$.

**⟨1⟩2.** For a fixed $T_0$, $0<b<b_*$ and $T=bn\ge T_0$, $W_n(b)\le\mathcal De^{bK}C_2^{2b_*/b}$ with $C_2\ge1$.

**Proof.** Let $l$ be the largest even integer at most $T/b_*$. Choose $T_0$ so that $l\ge n_0$ and $T/l\le2b_*$. Then $e^{-fTl}G_1(l,T)=\mathcal D^{-1}e^{Tw_l}W_l(T/l)$ is bounded by ⟨1⟩1 and T-B (3). Now $l\le n$, and the monotonicity of sequence norms in PR10 T-C ⟨1⟩2 / ⟨2⟩2 uses only T-A. It gives the power $n/l\le2b_*/b$. Return to $W_n$ with $|Tw_n|\le bK$.

**⟨1⟩3.** For $bn<T_0$, $W_n(b)\le e^{c_0n}\le e^{c_0T_0/b}$.

**Proof.** The spaces have at most exponential dimension by the fixed fusion matrix.

**⟨1⟩4.** $w_n$ is convex on the even mesh, with the stated Lipschitz bound.

**Proof.** At finite mesh $G_1(n,T)$ is $\sum_i|r_i|^n$ for even $n$, which is logarithmically convex. This passes to the mesh limit. $T^{-1}\log G_1(n,T)\to\Lambda_n$ as $T\to\infty$ at fixed $n$, since $G_1=\mathcal D^{-1}\sum_zd_zF_z$. Hence $w_n=\Lambda_n-nf$ is convex. Secant slopes on $[n/2,2n]$ lie between slopes on $[n/4,n/2]$ and $[2n,4n]$, up to rounding, which are $O(n^{-2})$ by $|w_m|\le K/m$.

**⟨1⟩QED.** Steps 1–3 give the heat bound for $b<b_*$. For $b\ge b_*$ use ⟨1⟩1. Step 4 is the second claim. These are the only facts from DIL1 used in B2, in (21) and in C1 without its vacuum clause.

## 5. Not checked

- DIL1, DIL1a, DIL2, DIL3, DIL3a, DIL4 (§§1–4), §§7–8 of PR131 and §§D–G of PR132. DIL1 and DIL2 were assumed. R4 covers only the two facts stated there.
- The proofs of the reviewed register entries. I checked that their statements and scopes supply what is used.
- Existence, for any interaction, of label-preserving maps satisfying (6) and (19), or of a bond satisfying (R), (H) and (G). No output claims it.
- The exact difference between the committed edition and the submissions pinned in the source table (F8).
