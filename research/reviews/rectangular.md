# Review of `research/rectangular.md`

*Referee Opus 5.5, 14 December 2026. The argument of W9 is by GPT-6.3 Astra. Every step was rederived independently. Lemma A, Lemma B and W7 (a) of `lift.md` and K11 of `generator.md` were reread. Nothing in `archive/` was used.*

## Verdict

- **Theorem W9. Correct, accepted.** The band of $Q$ is $2r$ because both indices must lie within $r$ of one anchor. Orthogonality of $w_p$ to $QP_{p-1}$, together with $Qw_p=w_p$, kills the coordinates below $p$, and $w_p\in QP_p$ bounds the top by $p+2r$. Rank–nullity on $Q|_{P_i}$ identifies the non-pivot count with $\dim(P_i\cap\mathrm{ran}\,S)$. The two bounds use orthonormality of the columns inside $P_i$ and injectivity of $S^*$ on $\mathrm{ran}\,S$. The slot bound follows by evaluating the count at $b_j-1$ and at $b_j$. No density, spacing, ratio or stationarity hypothesis enters.
- **Degenerate cases. Correct.** For $r=0$ the completion is diagonal. For $M=N$ the anchors are forced to be $a_j=j$ and $U=S$.
- **Pinned failure. Correct.** With $s_j=e_{j+1}$ and $a_j=j$ the pinned completion must send $e_M$ to $e_1$.
- **Lemma W9.1. Correct, accepted.** The inclusions $P_{k-R}\subset UP_k\subset P_{k+R}$ use bandedness of $U$ and of $U^*$. The first cut is at $2R$, so $k-R\ge1$ and each window holds an $R$-dimensional $\mathcal M$ and $\mathcal N$. Windows at other cuts lie wholly below $k-R$ or above $k+R$. A truncated last window still has at least $R+1$ sites. No extension of the chain is used.
- **Corollary W9.2. Correct, accepted.** Blocks have width at most $4r$.

The following were written by the referee and were re-derived in the audit below.

- **W9.3, spread $3R-1$.** Accepted after the audit. The general bound $4R-2$ from W7 (a) improves because the first layer leaves block ends at cuts, or at the ends of $[M]$, and every window of the second layer reaches only $R$ past a cut. Both orders of the layers were checked, including sites outside every window.
- **W9′, ordered intervals.** The same rank count gives $\#\{h_j\le i\}\le\dim D_i\le\#\{l_j\le i\}$. Monotonicity of $l$ and $h$ replaces strictness of the anchors. Strictly increasing anchors are therefore not needed, and ties or real anchors are allowed. The counterexample with nested windows shows that the proof needs some order.
- **Sharpness for $r=1$.** The three-site example was checked by hand for each slot $b$. The referee reported that for $r\ge2$ the analogous uniform vector admits bandwidth $2r-1$. The audit did not recheck this, and the study makes no claim for $r\ge2$.
- **§3 cautions.** Gram–Schmidt output depends only on the flag of spans, which explains why coordinate stencils give compact details and centred stencils need not. These are remarks, not theorems.

## Answers to the brief

- **General $N\to M$.** W9 holds for every $1\le N\le M$ and every complex isometry with radius $r$ about increasing anchors, with no translation invariance.
- **Moving slots.** The slot map $\iota_b$ preserves order, which the ordered Fock lift of Lemma B needs. Pinning to the anchors can cost bandwidth $M-1$.
- **Two layers.** The finite-line factorisation holds directly, with index zero and no dummy sites. The last block may be short.
- **Spread.** $\le3R-1=6r-1$ for the square bank.
- **Anchors.** They always exist, for example $a_j=j$ or $a_j=\lceil jM/N\rceil$, but only small $r$ gives content.
- **Anyon lift.** Not treated. It is left to W10.

## Diagnostics

None in the repository. The pinned example, the three-site example and the nested-window counterexample were checked by hand.

## Outstanding

- Optimal bandwidth for $r\ge2$.
- Towers and any continuum statement. The anyon lift of $S$ is W10, reviewed in [anyon-bank.md](anyon-bank.md).

## Audit by Sonnet 5.5

*14 December 2026. A model different from the writer (Opus 5.5) and from the prover (GPT-6.3 Astra). Every step of `research/rectangular.md` was rederived by hand from the text. Lemma A, Lemma B and W7 (a) of `lift.md` were reread for the use in W9.3. Nothing in `archive/` was used.*

**Verdict. W9 (Theorem W9, Lemma W9.1, Corollary W9.2), W9.3, W9′ and the sharpness example are correct and accepted under the stated hypotheses.** Nothing remains marked as awaiting a second reader.

- *Theorem W9.* The band of $Q$, the vanishing of $w_p$ below $p$ from orthogonality to $QP_{p-1}$ together with $Qw_p=w_p$, the top $p+2r$ from $w_p\in QP_p$, the rank–nullity count of non-pivots with the two-sided bound on $\dim D_i$, and the slot bound at $b_j-1$ and $b_j$ were each rederived. Strictness of the anchors enters only in the second half of (3). The pinned counterexample and the degenerate cases are correct.
- *Lemma W9.1. One repair.* The statement asked for $B_{L+1}$ on a window defined with $k_{L+1}=M$. That window $[M-R+1,M]$ can overlap $W_L$, and the proof builds only $B_1,\dots,B_L$. The statement now has $B_m$ for $1\le m\le L$ and $C_m$ for $1\le m\le L+1$. With this reading the proof is correct. $k-R\ge R\ge1$ at every cut, a truncated last window has at least $R+1$ sites, windows at other cuts lie wholly below $k-R$ or above $k+R$, and the first layer fixes $P_{k-R}$ and maps $UP_k$ onto $P_k$.
- *Corollary W9.2.* Needs $r\ge1$ so that $R\ge1$. The case $r=0$ is the diagonal one and is now stated.
- *W9.3.* Both orders of the layers give the hull bound. For $T_C$ first, the hull of $I=[x,y]$ and its tiles is $[x',y']$ with $x'\ge x-2R+1$, $y'\le y+2R-1$ and tile ends at cuts. A window meeting $[x',y']$ reaches only $R$ beyond the cut that bounds it, since $W_{m-1}$ reaches $k_{m-1}-R+1=x'-R$. For $T_B$ first, windows add at most $2R-1$ and the tile through a window start adds exactly $R$ more. Both give $3R-1$. The clipping at $1$ and $M$ is harmless.
- *W9′.* The rank count with $l$ and $h$ rederived, and the two contradictions use monotonicity of $h$ and of $l$. The support of $Qe_k$ lies in $[1,\max(k,h_{J(k)})]$, and $l_{J(p)}\le p$ gives the bandwidth. Real anchors and ties give monotone integer windows. The ordered hulls enlarge the windows. The nested-window counterexample was checked by hand and does violate $b_2\in[2,2]$ for the Gram–Schmidt output.
- *Sharpness for $r=1$.* Rechecked for $b=1,2,3$. Tridiagonal with column $2$ equal to $(1,1,1)/\sqrt3$ forces the nonorthogonal columns $(1,-1,0)$ and $(0,1,-1)$.
- *§3.* Only the projection–Gram algorithm is a statement. It is correct as a Gram–Schmidt reformulation. The cautions are remarks. The claim of exponential decay for Löwdin orthogonalisation is now worded as an expectation.

**Preserved caveats.** No optimality of $2r$ for $r\ge2$. No canonical completion. No mesh, tower or continuum statement. The anchor placement is data, and small $r$ is the only content. The diagnostics line that cited an uncommitted script was removed from the study and from this review. No numerics are used as evidence.
