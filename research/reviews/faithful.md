# Review of `research/faithful.md`

*Referee Fable 5.2, 14 December 2026. GPT-6.3 Astra wrote the proof of W17 and supplied it as a brief. The referee tried to break each step, repaired three and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [vacuum-circle.md](../vacuum-circle.md), [alternating.md](../alternating.md), [graph-circle.md](../graph-circle.md), [construction.md](../construction.md), [field.md](../field.md) and the statement of W10 in `anyon-bank.md`. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W17 | **Accepted with corrections**, on the total-unit ring of G3 with input (P), either shading, the sign $-L$, arcs of $k\le N$ strands. The constant is not explicit. *(Superseded by W17′ with an explicit constant, see the second and third reviews.)* |
| Corollary 1 | **Accepted** for arcs of at most $N$ strands of the G5 path ring, $N\ge3$. |
| Corollary 2 | **Accepted** as stated. Its application to a given bank is **conditional** on strict locality of the detail projection, which was not checked. |

No continuum statement and no general no-go follows. See *Scope*.

## What was checked

- **Cut.** Bending the last $N$ strands is unitary from $L^2(A_N,\mathrm{Tr})$. The mirror half is $\bar X_N$ for $N$ even and odd.
- **Hamiltonian.** $U_i\mapsto e_i\,\cdot$ and $U_{2N-i}\mapsto\cdot\,e_i$ for $i<N$, by zigzags pairing $R$ with $\bar R$, so no Frobenius–Schur sign. $U_N=dE_R$ and $U_{2N}=dE_L$, the seam by sphericality. $d^{-1}\mathrm{ptr}$ is the trace-preserving expectation without simplicity of $u$. The count is $2(N-1)+2=2N$.
- **Positivity.** Both semigroups preserve $A_N^+$, the cone is closed, and the rainbow overlaps $\Omega$ by positivity of the Perron vector and of the Gram entries. Simplicity of $\rho$ is G3 item 3.
- **Pimsner–Popa.** The constant is $d^{-2}$ per strand for the expectation, $d^{-1}$ for the bare partial trace. The direct proof needs one commuting projection and one zigzag. The orientation of $R,\bar R$ follows G3, not G5.
- **Cancellation of $\rho$.** $\|(\rho-L_0)E_kX\|_2\le2d+4kd$. This uses only that $e_{k+1},\dots,e_{N-1}$ lie in the range of $E_k$. The cup $e_k$ straddles and is put with $h_\le$.
- **Pairing.** Every error term keeps a factor $qX$ or $Xq$. The term $\mathrm{Tr}(qYq\,E_RX)$ is non-negative and is discarded.
- **Rotation.** One strand at a time. The rotated vacuum is the G3 vacuum of the opposite shading, hence positive in its own cut. The quantity carried across is the expectation $\langle\Omega,q'\Omega\rangle$, which is cut-independent. The induction is therefore run for both shadings together.
- **Compactness.** Bounded and unbounded $N_j$ are both covered, because Step 6 holds for every $N\ge k$ with $N$-independent data.
- **Path ring.** G4 item 4 and G3 item 3 give the same cap-word expectations, and both rings compress through the same $E$.

## Corrections to the brief

1. *Wrong norm.* For general $q\ge0$, $\mathrm{Tr}(qSqS)=\|q^{1/2}Sq^{1/2}\|_2^2$, not $\|qSq\|_2^2$. The study works with projections, which suffices.
2. *Iteration.* $E_L(q)$ is not a projection. The study passes to a spectral projection $q'\le e/\lambda$ before the next step.
3. *Last inequality.* "$eXe\le d^2eSe$, hence $\|eX\|_2\to0$" does not follow by taking traces, since $\|e\otimes1\|_2$ grows with $N$. It follows from monotonicity of $\|\cdot\|_2$ on ordered positive elements and the Hilbert–Schmidt lemma a second time.
4. *Base case.* At $k=1$ no rotation is needed, since $E_L(q)$ is already a scalar.
5. *Extension by $E$.* On $K_N$ the proof handles all of $A_k$ directly. The expectation onto the cap algebra is needed only to pass to the path ring.
6. *Range.* The brief stated $N\to\infty$. The exact version of Step 5 with $\varepsilon=0$ gives faithfulness at every $N\ge k$, so the bound holds for all $N\ge k$ and $X$ is invertible.

## Attempts to break it

- **Frustration-free product vacua.** A generic local Hamiltonian can have a ground state that is not locally faithful. The proof escapes this only through the terms $dE_L$, $dE_R$ and positivity. Without the seam term the first step of the induction has nothing to pair with, so the argument says nothing about open chains.
- **Growth with $N$.** The only $N$-dependent quantities are $\rho$ and $\|h\|$. Both enter through $(\rho-L_0)Y$ alone and cancel there.
- **Non-simple $u$.** $\mathrm{ptr}_1$ of an element of $\mathrm{End}(u)$ is a scalar because the unit is simple. Nothing else uses $\mathrm{End}(u)$.
- **$d=1$.** Then $u$ is invertible, $A_k=\mathbb C$ and the statement is trivial. No step divides by $d-1$.
- **Numerics.** Spin-$\tfrac12$ singlet ring, $N\le5$. Equation (1), $X>0$ and $S\ge X/4$ hold to rounding. Two-strand density floor $0.0943$, $0.0979$, $0.0995$ at $N=3,4,5$. A first run with a wrong seam operator violated (1) and positivity, which shows the check is sensitive to the seam.

No counterexample was found.

## Scope

- *(Stale after the second review.)* W17 is qualitative. The constant comes from compactness and an eighth root per strand.
- It forbids norm transport of the vacua only by maps whose image is killed by a fixed-size positive arc element. Banks with growing spread, heat-normalised maps and convergence on fixed observables are untouched.
- *(Settled by the second review.)* The locality of the detail projection of a completed bank is a hypothesis of §4, not a result.
- *(Settled by W17′.)* Whether $c(k)$ depends on $d$ alone is open.
- (P) for a rigid C$^*$ 2-category is taken as input, as in G3.

## Residual risk

The referee both repaired and wrote the study, so corrections 1 to 3 and 6 have had no second reader. The proof originated with a different model, which meets the rule of AGENTS.md for the main line.

## Second review, by Opus 5.5

*14 December 2026. Commissioned by the coordinator to referee W17 independently and to check the explicit strengthening W17′ proposed by the coordinator's GPT-6.3 Astra prover. Consulted were [AGENTS.md](../../AGENTS.md), [anyon-bank.md](../anyon-bank.md) (W10), [pair-wavelet.md](../pair-wavelet.md) (W16), [vacuum-circle.md](../vacuum-circle.md) (G3), [alternating.md](../alternating.md) (G5), the statements of [rectangular.md](../rectangular.md) (W9, Lemma W9.1) and of [lift.md](../lift.md) (W7 (a)). Nothing in `archive/` was used. The referee edited the study: Steps 5 to 7, the statements W17′, W17 and Corollary 3, and §4, Open and Diagnostics. Those additions are marked* (second referee) *in the study.*

### Verdict

| Label | Verdict |
|---|---|
| W17, Steps 1 to 5 | **Accepted.** Every step re-derived. Corrections 1 to 3 and 6 of the first review are confirmed, which removes the residual risk stated above. |
| W17, compactness proof (old Steps 6 and 7) | **Correct**, and superseded. |
| W17′ and explicit $\kappa_k(d)=(\tfrac23d^{-k-6/5})^{2\cdot8^k}$ | **Accepted with corrections** (below). Proof by GPT-6.3 Astra, checked by Opus 5.5. |
| Corollaries 1, 2 | **Accepted**, now with the explicit constant. |
| Corollary 3 (growth) | **Accepted.** Elementary from Corollary 2. |
| §4 Proposition and instances 1 to 3 | **Accepted.** Instance 1 was conditional on W9, which is now registered. See the third review for the corrections to instance 2. |
| §4 instance 4 | **Proposed.** Added by this referee, no second reader. |

### What was checked

- **Cut.** $\bar X_N$ matches ring strands $N+1,\dots,2N$ for both parities of $N$. Left multiplication is action on ring strands $1,\dots,k$, so $\|T\Omega\|=\|TX\|_2$ is cut-independent. This is the invariant the iteration carries.
- **Hamiltonian.** $U_{2N-i}Z=Ze_i$ because the rotated cup is its own transpose. $U_N$ and the seam give $dE_R$ and $dE_L$. The count is $2N$.
- **Positivity and (1).** Trotter on the closed cone, overlap with the rainbow by the Perron vector, simplicity from G3.
- **Pimsner–Popa.** Recomputed $G^*pMpG=d^{-1}Z$ through $pG=d^{-1}\bar R\otimes1$. Iterating to $Y\ge d^{-2(k-1)}S$ uses only that the expectations are positive and nested.
- **Step 5.** Recomputed $(\rho-L_0)Y$ from the bimodule property; $\rho$ and $h_>$ cancel exactly. Every error term keeps a factor $qX$, $Xq$ or $qXq$. The constant is $\|qSq\|_2^2\le2(1+4k)d^{2k-2}\varepsilon$, so $C_k=d(2(1+4k)d^{2k-2})^{1/8}$. At $k=N$ the sum $h_\le$ is all of $h$ and nothing changes.
- **Old Step 6.** $\|q'X\|_2\le\lambda^{-1}\|eX\|_2$ holds because $q'$ is a spectral projection of $e$ and commutes with it. Mere $q'\le e/\lambda$ would give only $\|e^{1/2}X\|_2$.
- **Old Step 7.** The compactness argument handles bounded and unbounded $N_j$. It is correct and no longer needed.

### W17′: checks and corrections

- **Contractions.** For $0\le q\le1$ the brief's lower bound $\mathrm{Tr}(qYqS)\ge d^{-2(k-1)}\mathrm{Tr}(qSqS)\ge d^{-2(k-1)}\|qSq\|_2^2$ holds: $\mathrm{Tr}(qSqS)=\|q^{1/2}Sq^{1/2}\|_2^2$, and compressing by $q^{1/2}$ does not increase $\|\cdot\|_2$. The other estimates use only $\|q\|\le1$, $\|E_L(q)\|\le1$ and self-adjointness. Confirmed.
- **Quantity carried.** For a contraction $e$, $\|eX\|_2^2=\langle\Omega,e^2\Omega\rangle$, not $\langle\Omega,e\Omega\rangle$. The iteration must carry the vector norm $\|e\Omega\|$, which is cut-independent. It does, so nothing breaks. The study states this explicitly. *(correction to the brief's phrasing)*
- **Base.** $E_L^k(q)=d^{-k}\mathrm{Tr}(q)$ because $E_L$ preserves $\mathrm{Tr}$ and $\mathrm{Tr}(1_{X_k})=d^k$. Confirmed.
- **Constant.** $\Pi_k=\prod C_j^{8^{1-j}}\le\tfrac32d^{6/5}$ for all $k$ and $d\ge1$, using $\sum8^{1-j}=\tfrac87$, $\sum(2j-2)8^{-j}=\tfrac2{49}$ and $2+8j\le10e^{j-1}$. Checked numerically as well (ratio $\le0.94$).
- **From projections to positives.** Nonzero projections have $\mathrm{Tr}\ge1$ since simple dimensions are at least $1$. Because $(\mathrm{Tr}\,p)^{2\cdot8^k}\ge\mathrm{Tr}\,p$, the factor $d^{-k}$ that a cruder spectral argument would lose is not needed, and $c=\kappa_k$. *(improvement on the brief)*
- **Growth.** $\eta^2\ge\kappa_k$ gives $8^k((k+\tfrac65)\log d+\log\tfrac32)\ge\log(1/\eta)$. With $\eta\le N^{-\beta}$, $k\ge(1/\log8-o(1))\log\log N$ strands, as the brief says. In cells the constant halves, $(1/(2\log8)-o(1))$. For the two-layer W10 bank $\ell\le12r-2$, so $r\ge(1/(24\log8)-o(1))\log\log N$.

### §4: checks and corrections

- **Choice of projection.** The first version said the detail slot is "empty on the whole image". At the fine slot $d_k$ this is false once $U$ mixes, since $V_U$ moves particles onto $d_k$. The correct annihilator is $Q=1-V_U(ii^*)_{d_k}V_U^*$, and $QV_S=V_U(jj^*)_{d_k}v_w=0$ follows from $V_S=V_Uv_w$ alone (W10 items 2 and 4). The half-braiding and the central vacancy are not used. The first-review statement that locality of $Q$ was not examined is replaced: with the two-layer completion, $Q$ lies in at most $12r-2$ fine cells.
- **Ordered slots.** Used once, in $V_{L_m}=\bigotimes V_{\rm block}$, which needs the blocks in slot order (W10 item 2). Without it $V_U$ is unitary but not a local circuit.
- **Pair gates.** The W16 pair bank applies its gates to inserted vacancies before the bank, so it is $WJ_0$ with one more layer and the Proposition applies. The gates do not rescue norm convergence at fixed $r$. Gates after the bank, and string gates of bounded length, are further layers.
- **Periodic versus lines.** The theorem is about the periodic ring and needs the seam. W10 and W16 banks are line-ordered and act on the periodic spaces without rotation covariance, which the Proposition allows. Open-chain vacua, periodic banks with wrapped determinant blocks, and the line-only spread bound of W7 (a) are flagged as not covered or not checked. *(Corrected by the third and fourth reviews. A periodic bank is covered whenever its annihilator $Q$ is local, including blocks through the seam. Only whether the wrapped determinant map is such a circuit is unchecked.)*
- **What is not a no-go.** Unrestricted or dense detail columns, spread growing with scale (including of order $\log\log N$), heat-collar normalisation, and convergence of states on fixed observables or in another GNS representation are all untouched. The study says so.

### Attempts to break it

- **Rank-one $q$.** These are the hardest case for the pairing, since $qSq$ is then small. The numerics included them. No violation.
- **$k=N$.** The arc fills the half and $E_k$ maps to scalars. Steps 5 and 6 still apply, and $X^2\ge\kappa_N$.
- **Shading.** Each rotation exchanges $u$ and $\bar u$. All constants depend only on $d$, which is the same.
- **Pair creation versus A7.** A7 rules out number-preserving banks. The Proposition rules out every vacancy insertion followed by a bounded local circuit, number-changing or not. This is consistent with A7 and strictly stronger in that class. The constant is so small that it says nothing at any accessible size.

### Diagnostics

$\mathcal C=\mathrm{Vec}$, $u=\mathbb C^2$, $d=2$, cut form on $M_{2^N}$ for $N=3,4,5$. $S\ge X/4$ held. For $200$ random positive contractions per $k\le N$, the Step 5 inequalities held and the ratio $\|E_L(q)X\|_2/(C_k\varepsilon^{1/8})$ was at most $0.30$. Scratch script, not committed. It proves nothing.

### Residual risk

- W17′, Corollary 3 and the §4 Proposition were written into the study by this referee. The proof of W17′ came from a different model (GPT-6.3 Astra). The Proposition, instance 4 and the constant arithmetic of Step 7 have had one reader.
- Instance 1 depended on W9 and Lemma W9.1, which were not in the register at the time. W9 is now registered.

## Third review, by Sonnet 5.5

*14 December 2026. Commissioned by the coordinator to recheck W17 and W17′ independently, in particular the explicit constant, the passage from positive contractions to the floor, the circuit corollary, the spread arithmetic for W9, W10 and W16, and the local isometric blocks. Consulted were [AGENTS.md](../../AGENTS.md), the README, the overview, the register, [vacuum-circle.md](../vacuum-circle.md), [anyon-bank.md](../anyon-bank.md), [rectangular.md](../rectangular.md), [pair-wavelet.md](../pair-wavelet.md) and [lift.md](../lift.md). Nothing in `archive/` was used. The referee edited only the study and this review. The study was edited in the header, the Proposition, instances 1, 2 and 4, the Growth and seam paragraphs and the references. Edits are marked *(third referee)* or described in the study header.*

### Verdict

| Label | Verdict |
|---|---|
| W17′ and $\kappa_k(d)=(\tfrac23d^{-k-6/5})^{2\cdot8^k}$ | **Accepted.** Every step re-derived, constants recomputed. |
| W17 from W17′ (positive contractions to the floor) | **Accepted.** |
| Corollaries 2 and 3 | **Accepted.** Corollary 1 was read and not re-derived. |
| §4 Proposition | **Accepted** after restating $W$ as a unitary on $K_M$ with arcs that may cross the seam. The proof was incomplete for such arcs and is now complete. |
| Instance 1 (W10, $\ell\le12r-2$) | **Accepted.** W9 is registered, so the stale caveat was removed. |
| Instance 2 (W16 pair gates) | **Accepted after correction.** The bound $16r-2$ was valid only with an unstated convention, and it mixed the propagation $r$ of W16 with the window radius $r$ of W9. It is now stated for a bank of bandwidth $R$. |
| Instance 3 (postlayers) | **Accepted.** |
| Instance 4 (local isometric blocks) | **Accepted.** |
| Circuit through the seam with one initially empty detail | **Covered** by the Proposition. A sentence was added. |

### What was checked

- **Cut and Hamiltonian.** The bend is unitary for both parities of $N$. The cut form $LZ=hZ+Zh+d(E_L+E_R)Z$ was also confirmed numerically, see Diagnostics.
- **Positivity.** Trotter on the closed cone, with $e^{tdE}=1+(e^{td}-1)E$, and the overlap of the rainbow with $\Omega$ from G3 give $X\ge0$.
- **Pimsner–Popa.** $G^*pMpG=d^{-1}Z$ through $pG=d^{-1}\bar R\otimes1$ was recomputed. Then $S\ge d^{-2}X$ and $Y\ge d^{-2(k-1)}S$, because $E_k$ restricted to the range of $E_L$ is a composite of $k-1$ one-strand expectations.
- **Step 5.** Pairing with $qYq\ge0$. The term $\mathrm{Tr}(qYqE_RX)\ge0$ is dropped. Then $d^{3-2k}\|qSq\|_2^2\le\langle qYq,(\rho-L_0)X\rangle$. The commutator expansion, the cancellation of $\rho$ and $h_>$ in $(\rho-L_0)Y$ and the bounds $\|[h,q]\|\le2kd$ and $\|(\rho-L_0)Y\|_2\le2d+4kd$ all hold. The pairing is at most $(2d+8kd)\varepsilon$, which gives $\|qSq\|_2^2\le2(1+4k)d^{2k-2}\varepsilon$. Lemma (b) is checked directly, since $\mathrm{Tr}(Ba^2B)=\mathrm{Tr}(a^2B^2)$ and $\|B^{1/2}a^2B^{1/2}\|_2=\|aBa\|_2$. The chain $\|eX\|_2^4\le d^4\|eS\|_2^2\le d^4\|qS\|_2^2\le d^4\|qSq\|_2$ gives the exponent $1/8$ and $C_k$ as stated.
- **Iteration.** The quantity carried is the vector norm $\|q_j\Omega\|$, which is cut independent, so the loss of the second-referee phrasing is not an issue. The recursion $a_{j-1}\le C_ja_j^{1/8}$ unrolls to $a_0\le\Pi_ka_k^{8^{-k}}$ with $\Pi_k=\prod C_j^{8^{1-j}}$, and $a_0=d^{-k}\mathrm{Tr}\,q$ because $E_L$ preserves $\mathrm{Tr}$.
- **Constant.** $\sum_{j\ge1}8^{1-j}=\tfrac87$ and $\sum_{j\ge1}(2j-2)8^{-j}=\tfrac2{49}$, so the $d$-exponent is at most $\tfrac{58}{49}\le\tfrac65$. With $2+8j\le10e^{j-1}$ the logarithmic sum is at most $\tfrac17\log10+\tfrac1{49}=0.3494<\log\tfrac32=0.4055$. Hence $\Pi_k\le\tfrac32d^{6/5}$.
- **Floor.** A nonzero projection has $\mathrm{Tr}\ge1$, because minimal projections have trace $d_a\ge1$. So $(\mathrm{Tr}\,p)^{2\cdot8^k}\ge\mathrm{Tr}\,p$ and $\langle\Omega,p\Omega\rangle\ge\kappa_k\mathrm{Tr}\,p$. Summing over a spectral decomposition gives $\langle\Omega,q\Omega\rangle\ge\kappa_k\mathrm{Tr}\,q$ for every $q\ge0$.
- **Corollaries 2 and 3.** The inequalities $\|\varphi-\Omega\|\ge\|q\Omega\|$ and $|\langle\varphi,\Omega\rangle|^2\le1-\|q\Omega\|^2$ hold for every phase. Taking $\log$ twice gives $k\log8+\log\big((k+\tfrac65)\log d+\log\tfrac32\big)\ge\log\log(1/\eta)$, and the $\log\log N$ growth follows for fixed $d>1$.
- **Proposition.** $J_0$ is an isometry for the trace forms, $W$ is unitary, so $V$ is an isometry and $\|V\Omega_N-\Omega_M\|^2\ge\kappa_{2\ell}$ for every phase. $QV=0$ holds for an insertion at any cell. Conjugation by a layer of disjoint arc unitaries enlarges an arc by at most $w_s-1$ cells on each side, because only the leftmost and rightmost gate meeting it matter. The hull at every stage has at most $\ell\le M/2$ cells, so it is proper, which is the point the proof needed for seam arcs.
- **Instance 1.** $V_S=V_UV_{i_b}$ and $V_{S'S}=V_{S'}V_S$ give $V_U=V_{L_2}V_{L_1}$. Each $V_{L_m}$ is a tensor product of block unitaries by $V_{S_1\oplus S_2}=V_{S_1}\otimes V_{S_2}$. The first layer contributes the single block holding the detail cell, at most $4r$ cells. The second adds at most $2(4r-1)$. So $\ell\le12r-2$, consistent with $12r-1$ from W9.3. The conversion to $r\ge(\tfrac1{24\log8}-o(1))\log\log N$ is correct.
- **Instance 2.** The gate layer puts $Q$ inside one pair, so two cells. Conjugation by a bank of bandwidth $R$ adds at most $3R-1$ per side by W9.3, giving $6R$, or $8R-2$ by two layers of width $2R$ from Lemma W9.1. For the W9 completion $R=2r$. The old figure $16r-2$ equals the crude count only for this completion.
- **Instance 3.** Each further layer of arcs of width $w$ adds $2(w-1)$.
- **Instance 4.** A morphism isometry $v\colon Y^{\otimes a}\to Y^{\otimes b}$ has complement $\mathrm{ran}(v)^\perp$ in $Y^{\otimes b}$ with class $[Y^b]-[Y^a]$, and so does the complement of $1\otimes i^{\otimes(b-a)}$. Semisimple objects with equal classes are isomorphic, polar decomposition makes the isomorphism unitary, and $W_v=vu_0^*+t(1-u_0u_0^*)$ with $u_0=1\otimes i^{\otimes(b-a)}$ is a unitary morphism. A slot-ordered tensor product of blocks is one layer on disjoint arcs applied after one insertion.
- **Seam circuit.** The Proposition uses only $QV=0$, the interchange law on rotated arc algebras and the size of the hull. A detail at any cell, in particular next to the seam, and gates through the seam, therefore give the same bound.

### Corrections made

1. *Proposition statement.* $W$ was written as a unitary on $Y^{\otimes M}$, which excludes arcs through the seam. It is now a unitary on $K_M$ with cyclic arcs, and the proof says why the hull is proper.
2. *Instance 2.* Spread arithmetic stated for bandwidth $R$ with W9.3, and the line bound of W7 (a) is not used.
3. *Instance 1.* The caveat that W9 is not registered was removed.
4. *Growth.* Added the remark that $2\ell>M$ forces $\ell>N/2$.
5. *Status.* Header and references now say which of W9, W10, W7 and W16 are registered. Stale remarks in the earlier reviews are marked.

### Attempts to break it

- **Rank-one and small-rank $q$.** Spectral projections of the reduced density on its smallest eigenvalues are the hardest cases for the pairing. See Diagnostics.
- **$k=N$ and $k=1$.** At $k=N$ the sum $h_\le$ is all of $h$ and nothing changes. At $k=1$ the expectation $E_L(q)$ is already a scalar.
- **Non-simple $u$.** Only $\mathrm{End}(\mathbb 1)=\mathbb C$ and $d_a\ge1$ enter.
- **Shading and rotation.** All constants depend on $d$ alone, which is the same for $u$ and $\bar u$.
- **Constant too large to be wrong.** Because $C_k\varepsilon^{1/8}\ge d\cdot2^{1/8}\varepsilon^{1/8}$ is large, the numerics cannot test the constant, only the intermediate inequalities. This is stated as a limit below.

### Diagnostics, not proofs

Scratch script, not committed. Ring of $2N$ qubits with $d=2$, built as the sum of cyclic cups $e=\sum_{ab}|aa\rangle\langle bb|$ for $N=3,4,5$, ground state by Lanczos, $X$ obtained by reshaping with the mirror order.

- $X$ is symmetric to $10^{-15}$ and positive, with least eigenvalues $0.063$, $0.0075$, $0.00048$.
- Equation (1) holds to $6\times10^{-15}$ and $S-X/4\ge0$. This confirms the cut form including the seam term and the factor $d$.
- The least eigenvalue of the vacuum density is $0.0943$, $0.0979$, $0.0995$ on two strands and $0.0040$, $0.0055$, $0.0062$ on three strands for $N=3,4,5$. Arcs shifted across the seam give the same values to $10^{-15}$. The two- and three-strand values match the study.
- For spectral projections $q$ of the reduced density on its $m$ smallest eigenvalues, $m=1,2,2^{k-1}$, $k\le N$, the inequalities $\|qSq\|_2^2\le2(1+4k)d^{2k-2}\varepsilon$ and $\|E_L(q)X\|_2\le C_k\varepsilon^{1/8}$ held with large slack. The ratio $\|qSq\|_2^2/\big(2(1+4k)d^{2k-2}\varepsilon\big)$ was at most $0.08$.
- $\Pi_k/(\tfrac32d^{6/5})\le0.937$ for $d\in\{1,1.0001,1.5,2,2.956,10,100,10^4\}$ and $k\le40$, and $\log_{10}\kappa_2(2)=-145.84$.

### Limits

- Corollary 1 for the path ring was read against G4 and G5 and not re-derived. Only arcs of at most $N$ strands are claimed.
- The Proposition covers the total-unit sector $z=1$ only, number-changing or not, and banks whose $Q$ is local. It says nothing about unrestricted detail columns, spread growing with scale, heat-collar maps or convergence on fixed observables.
- The conversion from $\kappa_k$ to a growth law is only as sharp as the doubly exponential constant. Whether $\log\log N$ is anywhere near optimal is open.
- The spread statements for instance 2 rest on W9.3 as registered. *(Stale. W16 is now registered, and the fourth review derives the count from W10 item 2 without K11.)*
- The seam remark covers the vacuum overlap only. It does not claim that a periodic bank with blocks across the seam exists. That is a question about the observable embedding, which this review did not examine.
- The numerics use $\mathrm{Vec}$ with $u=\mathbb C^2$ and small rings. They prove nothing about other categories or larger rings.

### Residual risk

W17′ and the Step 7 arithmetic have now been read by two models other than their authors. The seam remark, the restated Proposition and the corrected instance 2 were written by this referee and have had no second reader.

## Fourth review, by Opus 5.5

*14 December 2026. Commissioned by the coordinator to recheck the third-review changes, chiefly the Proposition with arcs through the seam and the spread bound of instance 2, and to register W17 and W17′. Consulted were [AGENTS.md](../../AGENTS.md), the README, the overview, the register, [vacuum-circle.md](../vacuum-circle.md) item 5 and Step 7, [anyon-bank.md](../anyon-bank.md) items 2, 4 and 6, [rectangular.md](../rectangular.md) Lemma W9.1 and Proposition W9.3, and [pair-wavelet.md](../pair-wavelet.md) items 3 and 4. Nothing in `archive/` was used. This referee wrote none of the earlier proof text.*

### Verdict

| Label | Verdict |
|---|---|
| W17′ | **Accepted.** Step 5 re-derived, including the commutator expansion $(\rho-L_0)(qYq)=q(\rho-L_0)Yq-[h,q]Yq-qY[q,h]$, the cancellation of $\rho$ and $h_>$, and the exponent $1/8$. |
| W17 and Corollaries 2, 3 | **Accepted.** Corollary 1 was read, not re-derived. |
| §4 Proposition with arcs through the seam | **Accepted.** |
| Instance 2, $\ell\le6R$ and $8R-2$ | **Accepted**, with the transfer of W9.3 to $V_U$ made explicit. |
| Instances 1, 3 and 4 | Read and consistent. Not re-derived beyond the third review. |

### What was checked

- **Seam.** By G3 item 5 an arc through the seam acts as $r^{-q}(T\otimes1)r^q$. Isotopy invariance under (P) makes this independent of the cut for every cut outside the arc. Two disjoint arcs leave a gap on the ring, so a cut exists outside both and they commute by interchange. Conjugating a hull $I$ by one layer, the gates disjoint from $I$ drop out by this commutation and the gates meeting $I$ lie in the next hull. While every hull has at most $M/2$ cells it is a proper arc, and the final $Q$ lies in its algebra as a unitary conjugate of $(jj^*)_c\ne0$. So $Q$ is a nonzero projection of $\mathcal A_{2\ell}$ and Corollary 2 applies with $k=2\ell\le M$.
- **Annihilation.** $QV=W(jj^*)_cJ_0=0$ from $j^*i=0$ alone. $J_0$ is an isometry because $i^*i=1$. Neither rotation covariance nor an embedding of observables enters.
- **Instance 2.** The gate layer of W16 item 4 acts on inserted vacancies before the bank, so $L(jj^*)_cL^*$ lies in one adjacent pair. By Lemma W9.1 a unitary of bandwidth $R$ is $B^*C$ with $C$ in blocks $(k_{m-1},k_m]$ of width $2R$ and $B$ in disjoint windows of width $2R$ centred on the cuts. W10 item 2 gives $V_U=V_{B^*}V_C$ and $V_C=\bigotimes V_{C_m}$, with no reordering because the blocks are in slot order. The proof of W9.3 then runs verbatim. The $C$ layer moves an end to a block end within $2R-1$, and a window meeting that block end reaches $R$ further. So $3R-1$ per side and $\ell\le6R$. The blocks are linear, so the hull never wraps for $6R\le M/2$. K11 is not needed.
- **Registration.** W9, W10 and W16 are in the register as reviewed. The stale statements that W16 is unregistered were removed from the study and marked in the third review, and a link to an unregistered study was removed from the third review.

### Corrections made

1. The paragraph on periodic banks no longer suggests that they escape §4. It says the Proposition applies whenever $Q$ is local, and the Open list asks only whether the wrapped determinant map is a circuit of arc unitaries.
2. Instance 2 now says why W9.3 applies to $V_U$, and describes W16 item 3 correctly. That item already transfers W7 (a) to the finite chain, and W9.3 is merely sharper.

### Limits

- Only the total-unit sector $z=1$ and the sign $-L$.
- §4 covers maps $WJ_0$ with empty inserted details, and details prepared from empty cells by a circuit of the same kind. An arbitrary entangled detail of full rank is not covered, so the optimised $\epsilon_F$ of W14 is not bounded below in general.
- The constant is doubly exponentially small and says nothing at accessible sizes.
- No numerics were run in this review.

### Residual risk

The seam argument, the restated Proposition and the corrected instance 2 now have a reader other than their writer. Instance 4 and the Step 7 arithmetic rest on the second and third reviews.
