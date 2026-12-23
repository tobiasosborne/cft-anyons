# Independent review of PR176

*23 December 2026 · gpt-6.2-sol · Submission by Claude Opus 5.6*

I verified both SHA-256 pins with sha256sum before reading the submission on main at a710340.

| File | Verified SHA-256 |
|---|---|
| [README.md](../../../reconstruction/entropy-slope/README.md) | 631f99865d1a78ac6e27bfda9088d7fee4229bc55a416a0284b5ad4bd208dc5a |
| [proof.md](../../../reconstruction/entropy-slope/proof.md) | fd06c80e737caa36d561084770a8ab3f3571447585a285331e45b9a8bd740b51 |

## Verdicts

| Output | Verdict | Exact scope |
|---|---|---|
| ES0(i) | Accept | The weighted ordinary trace equals $\mathcal D$ times the categorical trace on the whole word algebra. |
| ES0(ii) | Accept | Discrete concavity for the line and for proper ring arcs, including the zero-length endpoint. |
| ES0(iii) | Accept | Entropy increases under restriction with the inherited faithful trace. |
| ES1(i) | Accept with minor corrections | The line limit through all sizes, the integer Rényi bounds and the min-entropy bound under (F), including kernels and arbitrary unit top multiplicity. Clarify the seam and the two readings of the square roots as in finding 1. |
| ES1(ii) | Accept | Line increments at every length under (F), from ES1(i) and concavity. |
| ES2(i) | Accept | Under (S), $s_n=\Lambda_n-n\eta$ and $0\le\bar S_n(\ell)-\ell s_n\le2kn$ for every size $n$ and $\ell\ge0$. |
| ES2(ii) | Accept | The lower bound at every size and the upper bound when $n/2$ is a size. |
| ES2(iii) | Accept | Under (S), $4kn$ bounds product-algebra mutual information for every two disjoint line segments, including adjacent ones. |
| ES3(i) | Accept | The $\log N_n$ bound for complementary ring arcs in the full unit top projection, also for arcs recut across the seam. |
| ES3(ii) | Accept | Under (S), the bound with $4k\beta$ at every size $n>\ell$ and every comparison size $\beta$. The square-root bound uses the stated orbit upper bound and $\ell\ge\nu^2$. |
| ES4(i) | Accept | The product-state witness on any eligible site for a size with $\gamma_n\le n\log2$, including equality at the threshold. This concerns the entropy inequalities of ES1. |
| ES4(ii) | Accept with minor corrections | The two families for every eligible site and $0<\theta\le4\log2$. The comparison of increments requires $2\ell<N$. See finding 3. |
| ES5(i) | Accept with minor corrections | Under (S), the two orbit bounds and (R) with $A\ge0$, the increment lower bound on the stated range of integers. |
| ES5(ii) | Accept with minor corrections | Under those hypotheses, the stated logarithm for the two disjoint macroscopic arcs. The sharpness claim concerns the stated subset of inequalities. See findings 3–5. |
| README | Accept with minor corrections | The distinction between the states and the conditional scope of the logarithm are sound. Correct the finite-ring comparison, the rate and the ranges in findings 6–7. |

## Imported inputs

- VR0(iv), ⟨1⟩4, gives the checkerboard and the closed turn. VR0(i)–(ii) give the weighted-to-unit identity and a unit eigenvalue at the joint top. A52.1 applies to arbitrary coupons with cuts missing coupons. The weighted-to-unit identity for a marked diagram uses $C_{1p}=d_p/\mathcal D$ from VR0's inputs. The column identity $C\mathbf d=\mathcal D e_1$ alone would be insufficient. [VR0 and its inputs](../../../reconstruction/vacuum-return/closed.md#1-families-of-transfers) · [A52.1](../../../turned-ring.md#1-changing-the-direction-of-the-trace)
- A1 §1 supplies the standard spherical trace and the two partial traces. A1 items 1–4 and A2(i) supply the unitary recut, cyclic covariance and locality. A full recut in the unit puncture acts trivially, while the bend still transports the word. [A1 and A2](../../../annulus-lattice.md#2-results)
- PR160 B(i)–(ii) applies with $b=j_0=2$, using VR0(iv) at every even size at least four. CF0(i) gives $\bar\kappa=\frac23\log(1+E)$ on the chosen orbit under heat on its doubled sizes. The bulk limits in the two results agree by restriction to the orbit. [PR160 §1](../../../reconstruction/intermediate-sizes/progression.md#1-inputs-and-a-convex-bulk-term) · [CF0](../../../reconstruction/casimir-floor/proof.md#2-cf0-the-trace-identity-normalised-by-the-area)
- I opened the versioned PDF. Equation (7) on p. 4 gives monotonicity under trace-preserving completely positive maps. Theorem 3 and (16) on p. 8 give Klein's inequality for positive definite matrices, with the needed semidefinite cases obtained by limits. Section 3.3 and (21) on p. 9 give the two bounds in (T). The application of (7) to unnormalised second functionals follows by normalisation and trace preservation. [Ruskai p. 4](https://arxiv.org/pdf/quant-ph/0205064v2#page=4) · [p. 8](https://arxiv.org/pdf/quant-ph/0205064v2#page=8) · [p. 9](https://arxiv.org/pdf/quant-ph/0205064v2#page=9)

## Step checks

| Steps | Check |
|---|---|
| §1, (1)–(2) | The ordinary density on block $x$ is $d_x\rho_x$, giving the entropy correction and cancellation of the trace weights in relative entropy. Minimal trace at least one gives $\rho\le1$ and nonnegative entropy. The product trace really is the restriction of the word trace. In (2), $a_n\ge a_{\alpha n}\ge0$ gives the outer bounds, and the chord from $n$ to $\alpha n$ at $2n$ gives the middle one, with equality there for $\alpha=2$. |
| ES0 ⟨1⟩1 | The turned cut between the last and first strands misses the diagram with the single coupon. In the unit reading its closure is the spherical categorical trace. This proves faithfulness of the joint action used later. |
| ES0 ⟨1⟩2–5 | The relative entropy comparison takes place in the full three-word algebra and its overlapping subalgebra. Nested partial traces commute on disjoint factors by the cup formulas. Restriction in ordinary densities is trace-preserving and completely positive, and changing trace preserves the two relative entropies. Faithful regularisations justify singular densities. The one-cell substitutions give every allowed concavity inequality. The conditional expectation gives the exact entropy difference in ⟨1⟩4. The QED collects the three outputs. |
| ES1 ⟨1⟩1–2 | The parity, angular seam and staggered cell convention give the unit transfer in the turned strip. The weighted trace turns with the coupon in place. At fixed $n,\ell$, the positive finite-dimensional $T_{1,n}$ gives convergence through all even $L\ge4$, retaining every unit top vector. Positivity, normalisation and consistency of the line restrictions pass from the finite states. See finding 1 and addition A. |
| ES1 ⟨1⟩3 / ⟨2⟩1–3 | Capping both rims and removing the slit coupon gives the disk used in the categorical trace pairing. Stacking reconnects opposite sides of each slit, retaining the ordered words at both ends. The $\alpha$ seam faces become ordinary across-cell faces at the joints. The end-vector inclusion is isometric, and no extra loop factor occurs. Addition A gives the cut and ordering checks for (4). |
| ES1 ⟨1⟩4–6 | The factors $N_n^\alpha$ cancel in the average, leaving $(\lambda_{\alpha n}/\lambda_n^\alpha)^\ell$. The minimal trace bound gives the min-entropy limit as the integer $\alpha\to\infty$ in the already fixed word algebra. Jensen at order two gives the entropy lower bound. A smaller slope at any length contradicts that lower bound at large lengths by discrete concavity. The QED uses the limit and both estimates. |
| ES2 ⟨1⟩1–2, including ⟨2⟩1–4 | Each removed across-cell face gives one factor between $c$ and $\lVert F\rVert$. Order survives the congruence and then the operator logarithm. In (5) the product state has additive entropy by the multiplicative trace. The Gibbs bound is Klein's inequality. Comparison of the traces of powers uses ordered eigenvalues, so it avoids any operator monotonicity assumption on the power. The residual end cost disappears when $M\to\infty$ at fixed $\ell,\beta$. |
| ES2 ⟨1⟩3–4 | The two Fekete bounds yield $\lvert\eta_\ell-\ell\eta\rvert\le k$. For the periodic mean the remainder costs at most $2k\ell$, with at most $q+1$ deleted faces and no remainder term if $\ell'=0$. The means are bounded by $2k$. First let $m\to\infty$ at fixed block length, then use arbitrary block length to identify every limit point. Equation (5) adds $nk$ to the $nk$ error from replacing $\eta_\ell$ by $\ell\eta$. |
| ES2 ⟨1⟩5 / ⟨2⟩1–3 and ⟨1⟩6 | The entropy in the joint algebra is $\log J-n\tau(\log T_m)$. The restricted trace on the product algebra is $\mathcal D$ times its categorical trace, giving one $+\log\mathcal D$ before division by $q$. The upper comparison for the log transfer gives the lower comparison for entropy. With $q\to\infty$ at fixed $n,\ell$, this gives $\ell\Lambda_n-n\eta_\ell-nk$. Only then let $\ell\to\infty$ to identify $s_n$. Concavity removes the additive error from the lower bound. |
| ES2 ⟨1⟩7–9 | Convexity at real time exponents gives the backward secant lower bound on $\eta$. Turning both partition functions is valid when $n/2$ is a size. The coefficient is $n(2\Lambda_{n/2}-\Lambda_n)=2\gamma_{n/2}$, so the entire chain through $4\kappa_{n/2}$ holds in that range. For information, restrict $AG{:}B$ to $A{:}B$ and compare the product entropy to the full word entropy using ES0(iii). The linear parts cancel and the two upper errors give $4kn$. The QED uses all three bounds. |
| ES3 ⟨1⟩1 | A whole-cell recut puts both complementary arcs into the contiguous tensor split. The isometric fusion embedding uses a standard coevaluation divided by $\sqrt{d_x}$ for isometric multiplicity coordinates. Off-diagonal charge blocks disappear in each ordinary marginal. The two categorical corrections coincide because $d_{\bar x}=d_x$. The full ground projection gives entropy $\log N_n$, irrespective of coherences in the complementary charge decomposition. |
| ES3 ⟨1⟩2–5 | The open norms have an additive error $k$ by multiplicativity in faithful word representations. The periodic comparison identifies their slope with $f$. The two deleted faces cost $2k$, and the complement open norm costs another $k$, giving $3k$ in ⟨1⟩3. Equation (5) gives $4k\beta$. For $\ell\ge\nu^2$ there is an orbit $\beta\in[\sqrt\ell,2\sqrt\ell)$. The ring size needs only $n>\ell$, including when it lies outside the orbit. The QED and subsequent one-circumference comparison use the two separate state estimates. |
| ES4 ⟨1⟩1–4 | Generation implies $e'\ne0$ for every admissible site. Its categorical trace is at least one, so $\lVert\sigma_p\rVert=1-p$ throughout the stated interval. The bound by min-entropy proves all the desired Rényi inequalities in (i). For (ii), continuity and $S(\sigma_{1/2})\ge\log2$ give the required one-cell entropy. The repeated unit inclusion is cyclically invariant by A1 and gives the claimed densities on all proper arcs. Both families factor on disjoint arc algebras. The QED gives the two separate witnesses. |
| ES5 ⟨1⟩1 | The first orbit size at least $K\ell$ lies in $[K\ell,2K\ell)$ because $K\ell\ge\nu$. It is at most $N$, and $t=\ell/n\le1/4$. For $A\ge0$, $At^\varepsilon\le\theta/2$; the bound $(\theta/2)t\ge\theta/(4K)$ has the stated constant. |
| ES5 ⟨1⟩2 / ⟨2⟩1–3 | Pinching costs at most $r^2$. Within each isotypic pair, $s\le d_xd_{x'}$ and the normalised weighted partial trace cost at most $(d_xd_{x'})^2\le d_*^4$ together. Bimodularity kills off-diagonal terms under $E$. The same estimate survives matrix amplification, so each entropy increase is at most $\log(r^2d_*^4)$. The ordinary triangle inequality applies after block-diagonal embedding, with a nonnegative categorical correction from $G$. This gives $k_{\mathcal C}=2\log(r^2d_*^4)$. |
| ES5 ⟨1⟩3–5 | Restriction gives the direction of the information inequality. Use the ring entropy throughout. The later increments are at most $S_N(a)/a$, so the term for the large arc costs at most $2(\bar\kappa+8k)$. Interpolated concavity controls the small dyadic intervals as in addition B. The resulting constant has exactly the allowed dependence, including the finitely many small $N$. The last assertion in the QED has the restricted sharpness scope of finding 3. |

## Findings

1. **Minor.** ES1 ⟨1⟩1–3. The angular seam can meet strands and contains an across-cell face in the turned reading before splitting the slit. The unit puncture means trivial half-braiding and a removable core label. Replace the sentence about no seam crossings and specify why both cuts can be chosen to miss coupons for A52.1. In (4) use the same angular order on the two ends of the strip. Addition A supplies these details and distinguishes the two square roots.

2. **Minor.** Proof §1 and ES0 ⟨1⟩2–4. Put the proof of (2) in numbered Lamport form and label the local assumptions (F) explicitly. Add one sentence on faithful approximation for logarithms of singular marginal densities and $E(\rho)$. Finite dimensionality gives continuous entropies, so this also covers kernels and zero probabilities.

3. **Wording.** ES4(ii) and the last claim of ES5. Quantify the comparison at $1\le 2\ell<N$, or state it on the comparison range of (R). The first-order obstruction permits an unrestricted finite $A$. ES4(ii) meets the weakened comparison with $A$ equal to its line entropy parameter. A bound $A<\theta$ at exponent zero still leaves a positive increment by the proof of ES5 ⟨1⟩1. For the reading that includes $\gamma_n/n$ in ES1(ii), addition D gives compatible bulk numbers for the abstract witness.

4. **Minor.** ES5 inputs and ⟨1⟩4. Require $0\le A<\infty$, or use $A_+=\max(A,0)$ in $K$, so the power of $2A/\theta$ is defined. The small-scale sign is a statement about secants of the concave entropy, including intervals that overlap the first comparison scale. Write the secant argument and the large-$N$ threshold from addition B.

5. **Gap.** Proof §7, final paragraph. ES4(ii) supports failure of an implication from the restricted input in the sharpness claim. The assertion that (R) fails to follow from all the preceding entropy inequalities is unsupported by that witness, which has no proved Rényi bounds of the required strength. Replace the assertion by the restricted claim and keep the full-system question open. Describe (R) as a uniform **one-sided** bound of order $(\ell/n)^{1+\varepsilon}$ on the deficit in ring increments. It compares entropies in two states across scales. Its verification for the transfer data is a separate task from estimating the mutual information within one ring state.

6. **Error.** README, below the two-states table. The unit-only and all-puncture finite-$L$ states can coincide on the word algebra, as in addition C. Say that the unit-only prescription can differ and that the weighted trace is what the marked turn uses.

7. **Wording.** README, opening and output table. Use $ns_n$ in the comparison with $\kappa_n$ and $4\kappa_{n/2}$. The entropy of the length-$n$ segment itself has the additional $2kn$ error in ES2(i). State the comparison scope $n/2$ a size in both places. The slope estimate concerns the line. The ring estimate gives approximate symmetry and leaves its increments otherwise undetermined. Add the ranges of ES4, the required floor as well as the orbit upper bound in ES5, and the macroscopic-arc restriction in the ES5 row. In the heat paragraph, CF0(i) provides the upper bound only. In the two-states table, describe inverse temperature as the finite-ring Gibbs weight or its spectral version when the transfer has a kernel. The fixed-word limit proves convergence of those restrictions. In the limits paragraph, qualify the vanishing of $\ell\kappa_n/n$ by bounded $\kappa_n$ or explicitly assume $\ell\kappa_n/n\to0$.

## Referee additions for author check

### A. Cut and sewing conventions for ES1 ⟨1⟩1–3

**Inputs.** The checkerboard of VR0(iv) ⟨1⟩4 and PR10 T-A ⟨1⟩2, A52.1 including ⟨1⟩1, A1 §1 and items 1–4, and the split marked row and unit end vectors of ES1. Write $s=j$ for the turned angular coordinate and $t=-i$ for the turned time, taking $s$ modulo $2n$.

**Output.** The marked-turn expression in (3) and the sewing equality (4) with the stated cell convention.

**⟨1⟩1.** The transverse cuts and the original slit can be prepared on disjoint sets of face coupons.

**Proof.** Each edge joins $(i,j)$ to $(i\pm1,j+1)$, or is the reverse incidence. In the original reading the only faces on $j=0$ have even $i$. Split these horizontally in the original reading at the slit, then insert $Q$ there. The cuts at $i=-1,2\ell-1$ meet face centres only at odd $j$. Split those faces in the turned reading, using $(S(F))^{1/2}$ on each side. The two splits act at separate vertices, and at $(i,0)$ on either odd cut there is neither a face centre nor an edge. In particular there is no assertion that $S(F^{1/2})=F^{1/2}$. For the torus identity put the original trace cut on a row away from $Q$ and between coupons, and the turned trace cut between the split coupons on an odd column. Their intersection can be placed off the diagram. Local equality and recutting in A52.1 ⟨1⟩1 preserve both evaluations.

**⟨1⟩2.** In the unit reading each unmarked column period is $T_{1,n}$ and the marked contribution in (3) has the stated normalisation.

**Proof.** In increasing $s$ from $0$, a cut on an odd column meets the two legs of each cell centred at $s=1,3,\ldots,2n-1$. That layer is $\mathsf A$. The even column between successive cuts has faces at $s=0,2,\ldots,2n-2$. They act across those cells, including the face at the cyclic joint $s=0$, so the middle layer is $\mathsf B$ with the A1 recut there. The two cut halves from ⟨1⟩1 give the outer factors of $T_{1,n}$. Any bend across the angular seam uses the trivial unit half-braiding by A1. There are $\ell$ periods inside the marked strip and $L-\ell$ outside. Apply the first row of A52.1 to get $\mathcal D\operatorname{Tr}_{K_{1,n}}(T_{1,n}^{L-\ell}V_Q)$. At $Q=1$ the original halves recompose, giving $V_1=T_{1,n}^\ell$. Normalise and take the fixed-$n,\ell$ spectral limit as in ES1 ⟨1⟩2.

**⟨1⟩3.** Sewing $\alpha$ copies of the strip gives $\ell$ periods of $T_{1,\alpha n}$.

**Proof.** The unit core can be capped on both rims with the chosen vector and its adjoint. Removing the $Q$ coupon then leaves a disk with the two ordered lists of slit ports. The complementary disk pairing is the categorical trace pairing by spherical duality, so its open reading is $R_i$. Composition and the closing trace match opposite lists port by port in the original spatial order. Equivalently, on the $\alpha$ copies of the angular interval $[0,2n]$, join $2n$ in one copy to $0$ in the next, cyclically. This preserves increasing angular coordinate at both radial rims. At each joint the even-column face halves from the original split meet their matching legs, giving $F$ before the turn and $S(F)=F$ in the turned reading. The odd-column cut halves remain inside their respective angular cells by ⟨1⟩1. The concatenated grid has the same parity since $2n$ is even. By ⟨1⟩2 its period is the claimed transfer, including all across-cell faces at the joints.

**⟨1⟩4.** Both radial rims have the same replica word order, with mutually adjoint end vectors.

**Proof.** The joint identification in ⟨1⟩3 is constant along the radial coordinate. Start both words at one joint and use increasing $s$. The end vectors have tensor factors in that order, with the input vectors at one rim and their adjoints at the other. The order follows the trace product or its reverse according to the slit convention. A common cyclic change is the A1 recut. Tensoring morphisms with source $1$ is isometric since $(\bigotimes_j v_j)^*(\bigotimes_j w_j)=\prod_j(v_j^*w_j)$ as a scalar.

**⟨1⟩5. QED.**

**Proof.** Evaluate the sewn strip of ⟨1⟩3 between the end vectors of ⟨1⟩4 to obtain (4) for each index tuple. Step ⟨1⟩2 gives (3). Neither computation restricts the multiplicity of the unit top.

### B. Small lengths and constants in ES5 ⟨1⟩4

**Inputs.** ES0(ii), ES3(ii), ES5(i), ES5 ⟨1⟩3 and the parameters of ES5 with $A\ge0$.

**Output.** The small dyadic terms have nonnegative sign, and one constant of the stated dependence suffices in ES5(ii).

**⟨1⟩1.** For $N\ge N_0=\max(16,4(\nu^2+2),K^2)$, $a=\lfloor N/4\rfloor-1$ satisfies $N/8\le a$, $\nu^2\le a$ and $\sqrt a\le N/(2K)$.

**Proof.** Use $N/4-2\le a\le N/4$ and the three lower bounds on $N$. For $b+g\le2\sqrt a$, $a+b+g\le2a\le N-1$ since $a\ge\nu^2\ge16$.

**⟨1⟩2.** If $1\le h<\nu/K$, then $S_N(2h)-S_N(h)\ge0$ for $N\ge N_0$.

**Proof.** Put $h_0=\max(1,\lceil\nu/K\rceil)$. By ⟨1⟩1, $h_0\le\nu\le \sqrt a\le N/(2K)$, so ES5(i) bounds the secant on $[h_0,2h_0]$ below by $c_0/h_0$. Linearly interpolate the discrete concave entropy of ES0(ii). A concave function's secant slope is nonincreasing in each endpoint, by the concavity inequality at three ordered points. The secant on $[h,2h]$ has both endpoints earlier, so its slope is at least $c_0/h_0$.

**⟨1⟩3.** For $N\ge N_0$ and $g\le\sqrt a$, the first bracket of ES5 ⟨1⟩3 is at least $c_0(\tfrac12\log_2N-\log_2 g-\log_2\nu-\tfrac72)$.

**Proof.** Use $b=2^jg$ as in ES5 ⟨1⟩4. By ⟨1⟩2 the at most $\log_2\nu+1$ terms below $\nu/K$ are nonnegative. By ES5(i) each remaining term is at least $c_0$, since its initial length is at most $\sqrt a$. Thus the bracket is at least $c_0(j-\log_2\nu-1)$. Maximality gives $j>\log_2(\sqrt a/g)-1$, and ⟨1⟩1 gives the stated bound.

**⟨1⟩4. QED.**

**Proof.** Use ⟨1⟩3 and the bound $2(\bar\kappa+8k)$ for the second bracket from ES5 ⟨1⟩4, and subtract $k_{\mathcal C}$. When $N\ge N_0$ and $g>\sqrt a$, the logarithmic expression before multiplication by $c_0$ is at most $3/2$ by ⟨1⟩1. For $N<N_0$ it is at most $\tfrac12\log_2N_0$ since $g\ge1$. In the latter two ranges use nonnegativity of mutual information and take the maximum of the resulting constants.

### C. Coincidence of the two finite-ring prescriptions on words

**Inputs.** The arbitrary-category rule of VR2(ii), with a chosen unit inclusion in the strand, and the state definition in PR176 §1.

**Output.** The finite-$L$ weighted and unit-only states agree on all word coupons for this rule.

**⟨1⟩1.** For a coupon $Q$ on an $\ell$-cell arc, $\operatorname{Tr}_{K_{p,L}}(T_{p,L}^n Q)=v_p^0\,e_\ell^*Qe_\ell$, where $e_\ell:1\to u^{2\ell}$ is the product of the chosen unit inclusions.

**Proof.** VR2(ii) ⟨1⟩2 identifies $T_{p,L}$ with the projection onto maps with range in the repeated unit word, a subspace of rank $v_p^0$. Compression to this subspace sends the coupon to the scalar $e_\ell^*Qe_\ell$, also for a recut arc by A1. Positive powers of the projection equal the projection.

**⟨1⟩2. QED.**

**Proof.** Normalising in the weighted and unit-only expressions cancels $\sum_p d_pv_p^0=\mathcal D$ and $v_1^0=1$, respectively. Both yield the scalar in ⟨1⟩1.

### D. Sharpness at first order for the restricted comparison argument

**Inputs.** The states of ES4(ii), with its parameter written $\Theta\in(0,4\log2]$, and the definitions of the bulk numbers and the inequality (2) in PR176 §1.

**Output.** Abstract states and bulk numbers satisfying the concavity, full ES1(ii) increments, an orbit floor and upper bound, and (R) with $\varepsilon=0$, while the ring increments and mutual information vanish.

**⟨1⟩1.** The scalar assignment $\Lambda_m=fm+2\Theta/(3m)$ has $\kappa_m=2\Theta/3$ and $\gamma_m=\Theta$ for every size.

**Proof.** Substitute in the two definitions. The excess $a_m=2\Theta/(3m)$ is positive, decreasing and convex, so it satisfies the hypotheses used for (2).

**⟨1⟩2. QED.**

**Proof.** ES4(ii) gives the line increment $\Theta/n$ per cell and zero ring increments and information. With the numbers of ⟨1⟩1 these meet the bounds of ES1(ii), and equality holds in (R) with $\varepsilon=0$ and $A=\Theta$. The positive constant in ES5(i) and a growing logarithm in ES5(ii) both fail for these states. This comparison uses abstract bulk numbers and word states.

## Scope and limits

I checked each numbered step and the README against the pinned proof, and opened the inputs listed above. I did not re-referee the imported theorems, search the literature beyond verifying the specified citation, or use numerical or category-specific evidence.

The fixed-circumference slope concerns the line state, where the information bound is uniform in the segment lengths. The ring logarithm in ES5 comes from (R) and the orbit bounds, for the stated macroscopic arcs. Its lower bound grows when $\sqrt N/g	o\infty$. Establishing (R) for a rule, proving a logarithm from the floor alone, and deciding what the joint inequalities of ES1–ES3 force remain open. No rule with bounded heat and a positive floor is constructed. PR151 slack, marked dynamics and a conformal limit are outside these results.

*Signed 23 December 2026 · gpt-6.2-sol · SHA-256 README.md 631f99865d1a78ac6e27bfda9088d7fee4229bc55a416a0284b5ad4bd208dc5a · proof.md fd06c80e737caa36d561084770a8ab3f3571447585a285331e45b9a8bd740b51*
