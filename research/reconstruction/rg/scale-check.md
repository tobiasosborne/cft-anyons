# Does the ternary compression retain both cylinders?

**PR130 · Proposal · 22 December 2026.** Historical same-model check by GPT-6.3 Astra of PR129 §§1–9 and 11. The sharper bounds and marked results are new proposals. See [PR133 §2](synthesis-check.md#2-matched-blocks-give-a-compact-test-on-the-two-axis-recursion) for the overlap comparison using PR129. The findings and all new arguments await a different-model review. The [PR129 submission](scale.md) has SHA-256 `0e96c34225cde97495d92f0276f14057a028c2b39245963b75670faa2dd948f9`. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Verdict on this revision.** S1, the estimates and constructions S2–S8 at their stated cuts and spacings, S9, S11a and S11b survive my check with the readings below. I found a boundary qualification worth making explicit for marked products, and a possible overreading of the word “contraction”. I did not use the other drafts’ W, C or P proposals as theorems. I did not check §10's verdict on those proposals.

**Additions.** The new statements below separate the cost of the two axes. A triangularly weighted open Hamiltonian has a polynomially bounded partition function and gives a logarithmic entropy bound on the actual restricted state. A nested smoothing of many such Hamiltonians gives inverse-power leakage at quasi-polynomial rank on a narrower, scale-dependent band. It can replace the physical choices of the draft, with a change at the last time step giving the same rank bound on both final sides. Under the two spectral hypotheses there is a quantitative obstruction to compression on either axis and a compact family of two-directional trace limits. A finite count at each size tests the heat hypothesis. None selects a density, compares different circumferences by a synthesis circuit or proves a nontrivial charged fixed point.

## A. Audit by step

**Check 1. Pressure and the gap.** [PR10 T-A, T-B and T-C](../pressure.md) supply, respectively, the common finite-mesh spatial matrices at fixed microscopic time, the $K/n$ bulk comparison and the extension from one heat aspect to all positive aspects. T-C step 2 needs its step 1 only for an upper bound on the weighted heat. T-A and $\sum_z d_z^2=\mathcal D^2$ from [L3 §2](../../tube-paths.md) give this from (H). The gap requires a separate input.

* S1 steps 1–2 work for **absolute** spatial eigenvalues and even powers. The fixed-$T$ diagonal extraction loses no term for any exponent strictly larger than the fixed controlling exponent. There is no need to identify the resulting eigenvectors or take a joint limit in $T$. The formula for $u$ uses $a_n$ with $T/n$ as coefficient and then divides the logarithm by $n$. The factor $\mathcal D$ in (S2) has the right orientation.
* Steps 3–4 use the joint simple unit zero, the gap and $\mathcal D>1$. The level extracted at small $b_0$ can be in any puncture. The lower bound on $a_n$ is uniform after **one** choice of large $b$. It is a useful independent output.
* Steps 5–7 use $m_j/2$ even, a common grid, and the order “$j$ first at fixed $l$”. The half-moment excludes loss at power one. The integer multiplicity at one can jump only downwards along the selected grid, even though no coordinatewise monotonicity of the turned eigenvalues was shown. The common bound in step 5 controls the number of jumps. In the curvature determinant the two shifts by the common subtraction cancel in the exponent. The two ordered contributions of a zero and a bounded positive joint level give the stated $l^{-2}$. This contradicts the exponentially small errors on a constant triple. No uniformity of a spectral gap as $s$ varies between grid points is needed.
* QED uses the unit inequality after the **joint** lower bound. Read (S1) on sufficiently large even rings. If earlier defined even sizes are desired, increasing $T_0$ makes its logarithmic lower bound nonpositive there because $bn\ge T_0$ forces $b$ large. The proof gives no marked lower bound or charge designation.

**Check 2. The two transfers.** I used [A1–A2 §2](../../annulus-lattice.md), [A24 §§1,5](../../turned-strip.md), [PR20 §1 step 4](../cut-bonds.md), [A52 §1](../../turned-ring.md) and [A60 §1](../../cup-pressure.md).

* §2 uses $2y+z$ with **both** outer widths equal. Even widths differing by two give left endpoints differing by four. This covers the prescribed interval and its entire fourfold sum. There is no common translation by one retained block in a nonuniform list.
* §3 steps 1–3 give a genuine Hermitian single-cell spatial matrix and a positive **even power**. The right event becomes $[R,\sqrt\eta M]$ and the left its adjoint. Joining the adjacent two half-gates gives the shifted matching, including the recut on the closing pair. The two identities in step 2 / ⟨2⟩1 follow with the nested $X$ cup, using $M^*=M=M^\vee$. The slot adjoint reverses chronological order under transpose. A projection only on total count across the two halves would be insufficient for the physical square proof. Here the two halves are restricted separately. The time-reflected band at a seam uses the inverse unitary recut, with the same puncture, by A52 §1 step 1. No claim that a single shifted matching is positive is needed.
* §3 step 4 and QED have a uniform Schatten estimate. Factoring $C(z)=W^*X(z)W$ uses positivity of the **unmarked** matching and ratios on disjoint pairs, with $2ps$ on the $2s$ outer factors. Inclusion and exclusion costs at most $(1+O(n^{-P-8}))^m-1$. The logarithmic starting error is $O(n^2/s)$ for the unrestricted period. No branch of a logarithm of a restricted slot is used. This step avoids any import of W3 or C2.
* §§2 and 6 give positivity and a norm upper bound $e^{O(n^{2-P})}$ on the normalised physical row. The latter permits eigenvalues above one. The proof does not give an exact norm bound by one with the prescribed subtraction or a nonnegative logarithmic generator on all levels. “Contraction” for the tensor operation can mean summing over shared indices. Treat a literal norm-one claim about these rows as unproved. The canonical semigroup does have the contractive bound.

**Check 3. Physical sides.** In §4 steps 1–2 the original generator is recut to put $B$ inside and $A$ across. Symmetry of an inclusion means its transpose is its adjoint with the restricted cup. This allows self-dual simples of either Frobenius–Schur sign through their multiplicities. Only the middle child needs a label adjustment, giving at most $4J$ extra cost at this generation. The tensor-unit padding is used for all sufficiently large **original** blocks.

* Step 3 restricts open operators before adjoining the four inner links. The restrictions commute with the corresponding open sums. The two interaction-picture norms cost $e^{8s_0h_j}$ together. The constants printed in §4 dominate the resulting exponent. In step 4 the deleted links may meet the seam. The time variables in the nested commutators act on a held-fixed deleted link. The distance count uses incidence of edges with an interval and still holds around the circle. Replacing the discarded copy by the low copy is isometric on that summand because the simple label is unchanged. The two removed links cost at most $2J$. The offset on $4\Lambda$ is $w/2$ before applying the exponential. The chosen exponent absorbs the single sum over sites.
* Step 5's residual is $E'(1-P)A' V$ with the low projection on the **left**. The two generally non-self-adjoint terms of its displayed expansion have a positive sum $T^*A'T$. Taking norms gives the claimed factor $2\Lambda$ after absorption. The short comparison heat is inverted on the initial band once, after telescoping along the tree. The energy comparison and projection estimate do not require (H).
* Step 6 uses positivity of the padded middle edge of heat sign. Turned compression by a real inclusion on each half is a two-sided compression after bending two legs. The two internal mirror sums turn to adjoint terms with a cup on at least one side. This suffices for A24 §5. It does not show that the turned logarithm of the actual tensor row has this property.
* Step 7 may evaluate the product of open minima on the joint ring by faithfulness of the $d_z$-weighted trace. It may miss the unit puncture. The upper bound for the retained count instead uses the enlarged **unit** ring for each retained copy, with one complementary simple, followed by vector Jensen. Orthogonality follows from the isometric multiplicity choices on the first piece. Under (H) the estimate is logarithmic in dimension of order $\sqrt{x}\log n$, uniformly on all child types. The central $U$ contributes only one chain of earlier such terms.

**Check 4. Single-slot compression and gluing.** In §5 step 1, each component cut from $R_a^4$ uses ordinary isometric coordinates, including orthonormalisation of $\operatorname{Hom}(Fa,uv)$ for the A1 trace inner product. The crossed rank counts a morphism between two $U^4$ words with fixed endpoint simples. All multiplicities of $V$ are external indices, by naturality in the A52 disk formula. Thus $O(d_U^8)$ is sufficient with a category constant. In step 2 the Hilbert–Schmidt calculation is on $ABC'$ and uses the operator bound only **afterwards** on $D$. The two tolerances multiply to the stated $16d_0L^8\epsilon^{-8}$. Step 3 uses a join with the actual transpose, at most doubling categorical dimension. In QED the bound for $R$ follows by spectral Jensen on the discarded subspace and adjunction. Hermiticity suffices.

* §6 steps 1–2 sandwich a positive central row by two identical Hermitian modified rows. Only the interfaces **between** triples are changed on these outer times. In the other reading $R'_y$ has the analogous changes at the external time joins, and the unmodified positive column is $R_z$. This includes one new period. Reflection reverses a half-word at its adjoint. It need not preserve an arbitrary whole ordered spatial product.
* In step 3 the weighted physical pairing turns to $\mathcal D$ times a **unit** spatial trace. Conversely §7 step 3 turns a weighted spatial trace to $\mathcal D$ times a unit physical trace. The respective scalars are $2t_j(e_m-\sum_i e_{4x_i}/4)$ in the exponent and $2t_j e_{4x}$ in the exponent. The area terms cancel before estimating the first. The remaining estimate uses four Schatten-four factors other than the one paying the discarded norm. Hence the five-column restriction is real. Twelve old columns are available in a transition. The four-column calibration has no new interface projection. The term $n/q_j$ in (S10) can consume the whole gain at small $q_j$ and must be retained.

**Check 5. The iteration.** §7 step 1 controls the whole positive spectrum by taking the old Schatten exponent $3p$ before multiplying and using the comparison norm at least one on the **joint** space. This is absolute, with no relative estimate on an individual vanishing sector. The logarithmic error grows by at most $3^b$ times a constant. Step 2 uses the preceding *actual* row, its internal projections included. Replacing only the new exterior projections by the block-diagonal contractions leaves the positive high block. Its norm bound alone would not exclude a large trace. Steps 3–4 use step 1 to bound the calibration traces under (H) after the estimate involving the measured $L_j$ is established. This order avoids circularity. Summing the trivial rank growth up to $q_j\asymp\sqrt n/\log n$ and the second estimate thereafter gives $\log d_{V_j}=O(\sqrt n\log n)$, including the inherited middle time side.

* Step 5 uses positive powers in $[1,2]$, with the elementary divided-difference integral valid also at zero. $O(n)$ telescoping factors suffice. In QED, an error $O(n^{3-P})$ on the band gives a square-root vector error $O(n^{(3-P)/2})$ and a further square root in the trace estimate. The $\beta/2$ trace in this step is the **original** one. There is no need to assume trace convergence for a fractional power below the working width.
* §8 steps 1–3 compare a spatial product on the original histories **after** §3. They require a mirrored half geometry, $4\mid m$, integer periods and absolute weighted Hilbert–Schmidt norm. The scalar is the same in all four pairings. At an intermediate comparison the old doubled word is the same in every pairing. It has at least twelve old cells. The lifted new range is contained in the range of each possibly partial new physical projection. The case $r=3$ needs two unchanged Hilbert–Schmidt factors. The extra operator factor makes the high product small. For $r\ge4$, using the $r/2$ bound on the $r-1$ unchanged factors has uniformly bounded cost, since their number divided by that exponent stays bounded. These checks do not compare a general spatially marked transfer, spatial positive fractional powers, or an exact continuum history space.
* In physical time the trace estimate for arbitrary contractions covers products $F_0 M_1 F_1\cdots M_k F_k$ with **both ends** heated and all spacings in the stated range. In a cyclic trace marks may also be moved around the cut. For an exposed mark, zero extension produces one extra $P_S$ on the outside. Its loss needs a separate output hypothesis. The same issue arises for adjacent unsmoothed marks, as in [L88 §1](../../filter-defect.md).
* §8 step 4 bounds $(1-P')L$ by the gap between the two positive spectral ranges in the Sylvester integral. On $P'$ the logarithmic residual is bounded after integration against the resolvents, at cost $2/\sigma$, then division by $\tau$. The spectral real-time convention is $e^{-it\log T/\tau}$ on its positive support with zero extension on the kernel. No logarithm is required at zero. Step 5 compares right partial products on original inputs. The short-word commutator count is for local **word** endomorphisms, with disjointness by A1–A2. The estimate permits locations varying with size. If disconnected support is intended one needs the commutator support count for the specified algebra on that support. A categorical coupon spanning a large gap can charge the gap and need not be local there.
* §8 steps 6–7 use diagonal spectral placements and an independent physical-output test for representatives. No [A15 §1](../../annulus-overlap.md) refinement between circumferences has been constructed. The product inclusion on a block interval and its local lift agree on the global retained space. L3 §2 provides this also for heights, with incoming height fixed and unchanged endpoints. The collars vanish only for shrinking angular block size. The assertion for a prescribed operator-norm placement concerns the heat support and recoverable actions, without trace convergence from just that placement.

**Check 6. S9.** [PR1 §§1–2](../principle.md) gives the common unit extraction, with the implementing representatives of [PR2 V4](../vacuum.md). Proper infiniteness by itself would allow minimal projections. The localised nonunit sector of [PR8 D1–D2](../inclusion.md) supplies the contradiction in step 1. The constructed isometry intertwines the matrix units inside the factor and extends to them all by normality, then to the line by exterior localization and strong additivity. Step 2 uses duality for a weak limit and [L78 §§1,3–4](../../local-reconstruction.md) on the varying full first interval. Sequential row contractions implementing the splitting projections give $P f_i P\le\lambda_iP$ by lower semicontinuity against actual implemented adjoints. Multiplying two weakly convergent sequences would be invalid. Steps 3–4 count the Schmidt coefficients after **zero extension** and count all connections through both cuts. The normalized overlap obstruction holds for each bounded Schmidt rank at these cuts. S9 makes no claim about an arbitrary history factorisation which also allows other connections.

**Check 7. S11.** In S11a the limit at fixed $4x$ uses $n$ arbitrarily large, so the low band eventually covers the whole finite matrix. It gives a uniform bound only because the hypothesis is uniform over these runs. At a nearby smaller multiple of eight, the time aspect increases. The T-C step 2 power estimate and $K/m$ bulk control suffice. S11b uses the exact lifted transfer at the final level of that run. In fact $2\le k_n<6$. The low-entry bound is $n^{5-P}$, making the absolute $n^{3-P}$ error a relative $n^{-2}$. In the tail estimate $b_* n/2$ is the **same microscopic time** at $n,l$. The upper exponent cost is $b_*K(1+(n/l)^2)/2\le5b_*K$. The finite base and the indicated strict inequality close the induction. In the converse, increasing $h$ for the strict version must occur before fixing the size threshold. The test still uses all large sizes and supplied ground energies.

**Calibration.** At $A=B=0$, (R) holds, the original $D_m$ vanishes and the entire physical side must be retained to meet the first inequality of (S3). At $A=0$, $B=RR^*/d_u$ in the recut where $B$ acts inside $c$, the ground has a cup on each cell with a full $m_z=\dim\operatorname{Hom}(Fz,1)$ multiplicity in puncture $z$. This second example also diagnoses exposed marks.

**Inputs.** Use these choices of bonds in PR10, taking $\mathcal D>1$. In the second example use the physical projections of S4 and a final macroscopic tiling.

**Output.** The second example satisfies (H), has $a_m=0$, fails (G), and admits an exposed norm-one mark spoiling the unqualified trace norm comparison.

**⟨1⟩1.** With $A=0$ the two stated choices satisfy (R). For the cup choice $\Lambda_m=m$ and the weighted normalized heat trace is
$$
 W_m(s)=\mathcal D\,[1+(d_c-1)e^{-sm}]^m .
$$
**Proof.** $S(B)=1/d_u$ for the cup by A24 §1. The recut puts all these commuting one-site terms on disjoint cells. Their maximum is attained by the all-cup state, one copy per $\operatorname{Hom}(Fz,1)$ in sector $z$. Apply A60 §1 steps 2–3 to the unwrapped product and multiply the categorical one-cell traces. In the zero example the same trace formula gives $W_m(s)=\mathcal D d_c^m$.

**⟨1⟩2.** For the cup choice the all-cup sector has weighted multiplicity $\mathcal D$ and unit multiplicity one, $a_m=0$, and (H) holds.

**Proof.** Use step 1 at fixed size and $s\to\infty$ for the multiplicities, and at fixed $s>0$ and $m\to\infty$ for bounded heat. The bulk density is one. Since $\mathcal D>1$, the joint ground is degenerate.

**⟨1⟩QED.** On a macroscopic final tiling let $\Omega$ be the unit all-cup ground and $\zeta$ a unit vector in the discarded unit range. Put $M=|\zeta\rangle\langle\Omega|$.

**Proof.** The all-cup ground is retained by the open-energy cutoff at every step. For large sizes such a discarded vector exists. Indeed the full unit rank grows exponentially, since a fixed power of $c$ contains two unit copies by generation, unit padding and nontriviality. The final retained rank is subexponential under (H). The exact $M e^{-\beta D}$ has trace norm one and the compressed mark vanishes. The two adjacent original marks $M^*M$ also restore the ground. This proves the claimed qualifications without contradicting the internally spaced statement.

## B. A logarithmic bound for the actual local entropy

**Inputs.** Use PR10 T-A and T-B with (R), on all sufficiently large even rings. In its original cut $Y=uu$, $A_i$ is internal, $B_i$ crosses to cell $i+1$ and
$$
 h_i=-B_i-\tfrac12(A_i+A_{i+1}),\qquad H_m=\sum_i h_i,\qquad
 e_m=-\Lambda_m,\qquad D_m=m(H_m-e_m).
$$
Use $J\ge1$ with $\|A\|,\|B\|\le J$ and the PR10 T-B constants $f,K$. Assume (H) of scale.md §2 for the entropy and rank bounds only. No simple ground or gap is required. Write $\operatorname{tr}_X^c$ for the **unnormalised categorical trace** on $\operatorname{End}(X)$, so after resolving $X=\bigoplus_a H_a\otimes a$ it is $\sum_a d_a\operatorname{Tr}_{H_a}$, and $\operatorname{Tr}_{\rm bl}=\sum_a\operatorname{Tr}_{H_a}$. The latter is the block trace used for probability densities in PR1 §2 (I).

On a word $Y^l$ of $l\ge1$ cells, let $\lambda_i=\min(i,l-i)$ for $0\le i\le l$, and set
$$
             Q_l=\sum_{i=1}^{l-1}\lambda_i(h_i+f1).
$$
For the recut $c^x$ of scale.md §2 with $B$ internal, pad $Q_{x-1}$ by the two exterior single strands, for $x\ge2$. This gives a symmetric word supported on the original $Y$ cells wholly inside the recut interval. The two paddings multiply the categorical trace by $d_u^2$. Constants below are independent of the block, the ambient ring and the state.

**Output B1.** There is $C$ depending on the fixed data and the bound in (H) such that
$$
 \log \operatorname{tr}_{Y^l}^c e^{-Q_l}\le C\log(l+1),\qquad
 -C\log(l+1)\le Q_l\le l(H_m-e_m)+C\log(l+1)
                                                        \tag{B1}
$$
where the second assertion is on the joint ring, $l\le m$, and its constant does not need (H). For any state $\rho$ on that ring, let $\rho_I=\bigoplus_a\rho_{I,a}$ be its density on the full word algebra of this interval with respect to $\operatorname{Tr}_{\rm bl}$. Then
$$
 \begin{split}
 S_{\rm bl}(\rho_I)+\sum_a\operatorname{Tr}\rho_{I,a}\log d_a
      &\le C'\log(l+1)+\tfrac lm\,\rho(D_m),\\
 S_{\rm bl}(\rho_I)&=-\sum_a\operatorname{Tr}\rho_{I,a}\log\rho_{I,a}.
 \end{split}                                               \tag{B2}
$$
For each $0<\epsilon<1$ and $\rho(D_m)\le E$ a **common** real projection on the interval has missing probability at most $\epsilon$ and categorical rank at most
$$
 \exp\left(C''(1+\epsilon^{-1})\log(l+1)+\epsilon^{-1}l E/m\right).
                                                            \tag{B3}
$$
For recut intervals the estimates hold with $l$ replaced by $x$ and modified constants. For $\rho$ equal to the unit ground or a joint normalized heat at a fixed positive aspect, $E$ can be bounded independently of $m$.

**⟨1⟩1.** For any nonnegative profile $v_i$ on bonds wholly inside an interval of $l$ cells, extend by zero, set $R(v)=\sum_i(\sqrt{v_i}-\sqrt{v_{i-1}})^2$, and write $H(v)=\sum_i v_i(h_i+f)$. On the joint ring
$$
 H(v)\ge-\tfrac J2 R(v)-K\sum_i v_i/m^2.
                                                            \tag{B4}
$$
On the abstract interval $H(v)\ge-\tfrac J2 R(v)$.

**Proof.** Divide PR10 T-B (2) by $m$. Use $|\Lambda_m/m-f|\le K/m^2$. For the abstract inequality hold the word fixed and send the surrounding even circumference to infinity. The abstract action embeds faithfully on a sufficiently large unit ring by generation and unit padding, as in PR10 T-B step 4. Thus the abstract norm order passes to the limit. The ring version of (B4) works also for profiles extending round the circle.

**⟨1⟩2.** On the same abstract word, with $p(T)$ defined by the pressure limit of scale.md §1 step 2 and $u(T)=p(T)-fT$,
$$
 \log\operatorname{tr}_{Y^l}^c e^{-H(v)}
 \le (l-\#\{i:v_i>0\})\log d_Y+
             \sum_{v_i>0}u(v_i)+\tfrac J2 R(v).
                                                            \tag{B5}
$$
For $T\ge1$, $u(T)\le C/T$ under (H).

> **⟨2⟩1.** Put $L(v)=\sum_i(v_iB_i+\sqrt{v_{i-1}v_i}\,A_i)$. At a fixed surrounding large even size $M$,
> $$
> d_Y^{M-l}\operatorname{tr}_{Y^l}^c e^{L(v)}
>       \le \prod_{i=1}^M G_1(M,v_i)^{1/M}.
> $$
> **Proof.** On the left A60 §1 steps 2–3 convert the unwrapped word to the dimension-weighted physical trace divided by $\mathcal D$. PR10 T-B steps 1–2 and [R38 §1 step 1](../../cup-energy-inequality.md) give the bound **before** sending microscopic time to infinity. Use time one and weights $v_i$ in that mesh argument, then take the mesh limit at this fixed $M$. The profile vanishes off the word, so $G_1(M,0)=d_Y^M$ exactly by A60 §1. The constant profiles give precisely the factors displayed.
>
> **⟨2⟩2.** The pressure limit and upper bound used here require no (G).
>
> **Proof.** For fixed positive $T$, PR10 T-A and monotonicity of the even sequence norms give a limit of $M^{-1}\log G_1(M,T)$, bounded below by the unit ground term and T-B (3). T-A and T-C step 2 with (H) supply $\log W_M(s)\le C/s$ for $0<s\le1$ as in §A check 1. Use $s=T/M$ and then $M\to\infty$ to obtain $u(T)\le C/T$.
>
> **⟨2⟩QED.** The bound (B5) holds.
>
> **Proof.** Cancel all zero-profile factors using ⟨2⟩1. Take $M\to\infty$ with the entire finite word fixed. The difference between $-H(v)$ and $L(v)-f\sum_i v_i$ is $\tfrac12\sum_i(\sqrt{v_i}-\sqrt{v_{i-1}})^2 A_i$. It has norm at most $JR(v)/2$. Apply min–max to the exponent in each simple block. This proves (B5) by ⟨2⟩2. In particular no $1/v_i$ estimate at a zero was used.

**⟨1⟩3.** Formula (B1) holds.

**Proof.** For $v_i=\lambda_i$, positive values are integers occurring at most twice. Both $\sum_{\lambda_i>0}1/\lambda_i$ and $R(\lambda)$ are $O(\log(l+1))$, using $(\sqrt k-\sqrt{k-1})^2\le1/k$. The first two bounds of (B1) follow by steps 1–2. For the upper operator bound apply (B4) to the complementary ring profile $l-\lambda_i$. Its gradient sum is $O(1)$ as each value is at least $l/2$ and each increment is at most one, with at most $l$ changes. The bulk correction is at most $Kl/m$. Add the two profiles and use $|e_m+mf|\le K/m$.

**⟨1⟩4.** Formula (B2) holds.

**Proof.** In each block use an eigenbasis of $Q_l$, with probabilities $p_{a,k}$ from the diagonal of $\rho_I$ and eigenvalues $q_{a,k}$. Concavity of $-t\log t$ and the doubly stochastic change of eigenbasis bound $S_{\rm bl}$ by the Shannon entropy of the diagonal. The weighted entropy is then bounded by
$$
 \rho(Q_l)+\log\sum_{a,k}d_a e^{-q_{a,k}},
$$
by scalar Jensen on $\sum_{p_{a,k}>0}p_{a,k}\log(d_a e^{-q_{a,k}}/p_{a,k})$. The eigenvalues of $\rho_I$ use ordinary block traces. The $d_a$ enter **only** through the displayed additive correction and the Gibbs sum. Apply step 3.

**⟨1⟩5.** The projection and the stated thermal choices satisfy (B3).

**Proof.** Take the spectral projection through $[2C\log(l+1)+lE/m]/\epsilon$ of $Q_l+C\log(l+1)\ge0$. Use step 3 and the scalar Markov inequality in its spectral measure. On the retained spectrum $e^{-Q_l}$ is at least the exponential of the negative cutoff. Its categorical trace bounds the retained categorical dimension after multiplying by the exponential of the cutoff. The symmetric profile and $A^\vee=A,B^\vee=B$ give a transpose-invariant projection. A normalized heat at $s>0$ has mean energy bounded by $\sup_{t\ge0} t e^{-st/2}$ times the original joint trace at $s/2$, uniformly bounded under (H). The unit ground has mean zero.

**⟨1⟩QED.** The recut estimates hold with fixed extra constants.

**Proof.** Use the two identity paddings of the inputs in the operator inequalities and the trace. Repeat steps 4–5 on the recut word algebra. Taking identity handles a single recut cell. These arguments prove all assertions.

**Meaning.** The entropy and missing-probability estimates are on precisely the one-interval matrix algebra of PR1 (I), with the original cut for that test. They apply as well to the restriction of the normalized global thermal **square** $B_k^2$ in A15 §1. They give no comparison between different circumferences by A15 and no mutual domination of the two states in (I). Two orthogonal pure block states have zero ordinary entropy each and can each be retained in their two-dimensional span. Taking $\epsilon$ polynomially small in (B3) alone would lose the rank advantage.

## C. A narrower moving band with inverse-power leakage

**Question.** Can one spend much less rank than (B3) at inverse-polynomial tolerance? The form estimate for a single triangular profile controls the mean. Higher moments require another argument. We replace it by a sum of smoothed profiles. Their time scales differ, yet they arise from applying one sequence of averages to the entire sum. This preserves the small Gibbs bound.

**Inputs.** Use B1's fixed bonds, turns, site and schedule, initially without (H). Take an upper working even size $n$, $r=\lceil\log n\rceil$, any $1\le l\le m\le n$ with $m$ a sufficiently large even circumference, and any interval of $l$ original cells. Let $P_m(E)=1_{[0,E]}(H_m-e_m)$ in **unscaled** energy. Allow any fixed $a>0$. All constants below may depend on the fixed data and on $a$, independently of the block, $m,n$ and the puncture. Use all punctures with their actual seams. Only original Hamiltonians occur in the spectral input.

**Output C1.** There are finite real projections $P_{n,l}\in\operatorname{End}(Y^l)$, independent of $m$, such that for each fixed $M>0$ and all sufficiently large $n$,
$$
       \|(1-P_{n,l})P_m(a r^2/l)\|\le n^{-M}.
                                                            \tag{C1}
$$
Under (H) their categorical ranks satisfy
$$
             \log(1+d_{\operatorname{ran}P_{n,l}})=O(r^8).
                                                            \tag{C2}
$$
The same assertions hold for any recut block $c^x$ of §B, with $l$ replaced by $x$. These are word projections, before the nesting operation in §D. No continuum spectrum enters. Only the finite scalar $\Lambda_n/n$ is needed in place of $f$, and an alternative cutoff below removes that scalar too. Rank at small widths can equal the full rank.

### C.1. The profiles and the averages

**Construction.** If $l\le8r$, take identity. Otherwise successively divide the interval by removing a left and a right shell, symmetric about the midpoint. For width $w=1,2,4,\dots$, when the remaining length exceeds $8rw$, remove $r$ pairs of that width and double the width. At the first remaining length $L\le8rw$, remove $\lfloor(L-w)/(2w)\rfloor$ further pairs of width $w$, then use the central interval of width between $w$ and $3w-1$. The last width is handled as one group. Index the groups from the outside by $j=0,\ldots,b$, write $w_j$ for the width of one member, and $C_j$ for the contiguous core consisting of groups $j,\ldots,b$. Thus the total number of groups is $O(r^2)$, $\sum_{i\le j}w_i\le C r w_j$, and successive widths differ by a factor at most three. Widths in any string of at most $r$ successive groups differ by a factor at most six. Indeed each completed dyadic size has $r$ pairs. At the stop the preceding removal left more than $3rw$ cells at the new width.

On each group of width $w_j>r^4$ let $X_j$ be the sum of the $Q_{w_j}$ from §B on its one or two members. Smaller groups contribute zero. Use $f$ in the proof for now. Define on bonds inside $C_j$
$$
 \chi_{j,i}=\min(1,4d_i/w_j),\qquad
 d_i=\min(k,|C_j|-k)
$$
where $k=1,\ldots,|C_j|-1$ counts cells of $C_j$ to the left of the bond. Set $\chi=0$ elsewhere and $G_j=\sum_i\chi_{j,i}h_i$. Let
$$
 \sigma_j=\kappa w_j/r^{5/2},\qquad
 \Phi_j(X)=\mathbb E_{t\sim N(0,\sigma_j^2)} e^{it G_j}X e^{-it G_j}.
$$
Choose a small fixed $\kappa>0$ as in step 3 below. Apply the averages from the inside outward,
$$
        X=\Phi_0\Phi_1\cdots\Phi_b\Big(\sum_j X_j\Big)
         =\sum_j T_j,\qquad T_j=\Phi_0\cdots\Phi_j(X_j).
                                                            \tag{C3}
$$
For $i>j$, $G_i$ is disjoint from $X_j$. Every average is a finite spectral formula multiplying entries by $\exp[-\sigma_j^2(E-E')^2/2]$ in the eigenbasis of $G_j$. This identity follows by integrating the Gaussian transform by parts to get its scalar first-order differential equation and value one at zero. In the actual construction replace $f$ by $\Lambda_n/n$ to form $X^{\rm fin}$ and set
$$
                 P_{n,l}=1_{(-\infty,r^8]}(X^{\rm fin}).
                                                            \tag{C4}
$$
The scalar change is bounded by $K\sum_j 2w_j^2/n^2\le2K$ by PR10 T-B (3).

### C.2. Proof of C1

**⟨1⟩1.** Both $X$ and $X^{\rm fin}$ are self-adjoint and fixed by transpose. Under (H),
$$
                 \log\operatorname{tr}_{Y^l}^c e^{-X}=O(r^5)
                          \quad\text{as an upper bound}.
                                                            \tag{C5}
$$

> **⟨2⟩1.** The trace bound holds before averaging.
>
> **Proof.** The occupied profiles are on disjoint words, so the trace of the exponential factors by the categorical product trace of A1 §1 (P). Each nonzero profile costs $O(r)$ in the logarithm by (B1). The total width of omitted groups of size $\le r^4$ is $O(r^5)$ by geometric summation, giving at most that order times $\log d_Y$. There are $O(r^2)$ groups.
>
> **⟨2⟩QED.** The averages preserve the upper bound and the stated symmetries.
>
> **Proof.** In an eigenbasis of the averaged matrix in each simple block, apply scalar convexity of the exponential first to the average and then to the spectral measure of the unaveraged conjugate on that eigenvector. Sum diagonal entries with weights $d_a$ and use unitary invariance. Apply successively. Every $X_j$ is fixed by transpose, and so is each $G_j$ by symmetry of its profile and $A^\vee=A,B^\vee=B$. Transpose reverses $t$ in each conjugation, and the Gaussian is even. The bounded scalar change has no effect on these symmetries.

**⟨1⟩2.** On the original joint ring and for a nonzero group $j$ of width $w=w_j$,
$$
          -C r\le\Phi_j(X_j)\le w(H_m-e_m)+Cr .
                                                            \tag{C6}
$$

> **⟨2⟩1.** Let $v$ be the one- or two-shell profile defining $X_j$, and put $p=w\chi_j$. All three profiles $v,p-v,w-p$ are nonnegative and their $R$ in (B4) are $O(r)$.
>
> **Proof.** For $v$ use step 3 of B1 separately. For $p-v$ on either exterior member, up to the ramp endpoint $d_i=w/4$ it equals $3d_i$. Beyond that endpoint it is at least $w/2$ with slopes bounded by five, becoming constant $w$ off the members in $C_j$. At a rounded transition use the same slope bound and values comparable to $w$. Outside the core it is zero. For $w-p$ the two ramps go linearly from $w$ to zero with slope four, with constants elsewhere. Summing squared square-root differences on each linear ramp gives $O(\log(w+1))$ by the harmonic sum. The central singleton satisfies the same description with two ends on the one interval.
>
> **⟨2⟩2.** On the joint ring,
> $$
>       -Cr\le X_j\le H(p)+Cr,\qquad H(p)\le w(H_m-e_m)+Cr .
> $$
> **Proof.** Apply (B4) three times, using $\sum p_i\le wm$, $w\le m$, and $|e_m+mf|\le K/m$.
>
> **⟨2⟩QED.** The first active average preserves the required form bound.
>
> **Proof.** $H(p)=wG_j+f\sum_i p_i$ commutes with $G_j$. Conjugate the **first** inequality of ⟨2⟩2, average and then apply the second. There is no assumption that a local evolution preserves total energy.

**⟨1⟩3.** For each nonzero group there is a self-adjoint $T_j^{\rm loc}$ supported on its one or two members enlarged by $\lfloor w/32\rfloor$ cells on either side, with
$$
  \|T_j^{\rm loc}-T_j\|\le e^{-c r^3}.
$$
There is also a self-adjoint $\widehat T_j$ formed on the ring by using **global** $H_m$ in all averages $\Phi_i$ with $i<j$, keeping the first active average $\Phi_j$ unchanged. It satisfies
$$
  \|\widehat T_j-T_j\|\le e^{-c r^3},\qquad
             -Cr\le \widehat T_j\le w(H_m-e_m)+Cr .
                                                            \tag{C7}
$$
Each of the three operators has norm at most $C n^2$.

> **⟨2⟩1.** A sequence of piecewise constant nearest-neighbour Hamiltonians, each bond of norm $\le2J$, acting for total absolute time $u$, changes its action by at most
> $$
>        C m(1+u)\|A\|\exp(-d+C_J u)
> $$
> on a local observable $A$ when the bond terms are changed only at distance at least $d$ from its support. Here $C_J$ depends only on $J$, and distances are in cells on the circle. An additive fixed change in $d$ is immaterial.
>
> **Proof.** Use the path proof of [L83 §2 steps 1–2 and QED](../../local-time-limit.md) in cell units. For clarity, write the composed observable evolution as a right evolution $\partial_t\alpha_t(A)=\alpha_t(i[H(t),A])$, listing intervals in the appropriate reverse order, absorbing negative times by signs. Differentiate $[\alpha_t(B_Z),A]$ for a bond $Z$. The homogeneous term is generated by the sum of the evolved incident terms and is norm preserving. The inhomogeneous bound is $2\sum_{Y\cap Z\ne\varnothing}\|h_Y(t)\|F_Y(t)$ for a unit bond input, where $F_Y$ is the supremum of the same commutator on the unit ball at $Y$. The initial term is bounded by $2\|A\|$ on intersecting supports and zero otherwise. Iteration costs at most $2\|A\|(12Ju)^k/k!$ at depth $k$. A path reaching the support needs $k+1\ge d$. Weight by $e^{k+1-d}$ and sum. Duhamel comparison between the two evolutions inserts one changed term at a time against the remaining evolution of $A$. Bound that commutator using the inverse remaining evolution on the changed term, with the same path estimate, and sum over at most $m$ terms of norm at most $4J$ and integrate. This proves the claimed bound with, for example, $C_J=12\mathrm e J$. Disjoint support commutation follows from A1–A2 also across a recut. For two pieces the tested algebra can be the join on their separate intervals.
>
> **⟨2⟩2.** All active times in the evolution of $X_j$ may be restricted to $|t_i|\le \kappa w_i/r$ for these comparisons with cost at most $e^{-c r^3}$.
>
> **Proof.** Their standard deviations are $\kappa w_i/r^{5/2}$. The probability of any exception is bounded by $2(b+1)e^{-r^3/2}$ by the Gaussian exponential moment. All unitary conjugations preserve the norm $\|X_j\|\le Cn^2$. The total absolute time on the remaining event is at most $C_*\kappa w$, by the width sum, with a universal $C_*$.
>
> **⟨2⟩3.** The two replacements give the stated norm errors.
>
> **Proof.** For the localized operator restrict every evolution to the enlarged members, dropping terms not wholly contained there. The nearest change is at distance at least $w/32-2$. For the global replacement, the nearest change in an $i<j$ generator is at distance at least $3w_{j-1}/4-2\ge w/4-2$. Indeed these generators already equal the global one on the entire core around group $j$ up to the exterior ramps. This also holds if the large interval meets the seam since the shorter route to the complement must still leave the core. Choose $\kappa>0$ with $C_J C_*\kappa<1/128$. Apply ⟨2⟩1 on the event in ⟨2⟩2, using $w>r^4$ to absorb $O(n^4)$ factors, then restore the omitted times. The localized average is on the join of the enlarged word algebras. For example $C_*=12$ suffices for the width sum because each width occurs at most $4r$ times before the last member, the earlier widths form a geometric series, and the final member adds its own width.
>
> **⟨2⟩QED.** Equation (C7) and the norm assertions hold.
>
> **Proof.** After the first average in step 2 all the global replacement evolutions preserve $H_m$. Use ⟨2⟩3 and the norm bound of ⟨2⟩2.

**⟨1⟩4.** Write $P(E)=P_m(E)$, $\Delta_j=6r^4/(\kappa w_j)$ for nonzero groups. For all $E\ge0$,
$$
 \begin{split}
 \|(1-P(E+\Delta_j))T_jP(E)\|&\le e^{-c r^3},\\
 \|P(E)T_jP(E)\|&\le w_j E+Cr .
 \end{split}                                                \tag{C8}
$$

> **⟨2⟩1.** For any finite self-adjoint $H$ and $A$, a Gaussian average of $e^{itH}A e^{-itH}$ with standard deviation $\sigma$ has operator norm from $H\le E$ to $H>E+\Delta$ at most $e^{-\sigma^2\Delta^2/2}\|A\|$.
>
> **Proof.** In the Gaussian integral between these projections shift the contour to $t+iy$ for $y>0$. Finite matrices give an entire integrand and the vertical sides vanish by Gaussian decay at infinity at fixed $y$. The two spectral factors together cost at most $e^{-y\Delta}$ and the modulus of the shifted Gaussian costs $e^{y^2/(2\sigma^2)}$. Set $y=\sigma^2\Delta$. This is dimension independent.
>
> **⟨2⟩QED.** Apply this estimate to the global replacement.
>
> **Proof.** Every nonzero group has a preceding outer group since its width exceeds $r^4$. The $j-1$ average in the replacement has $\sigma_{j-1}\ge\kappa w_j/(3r^{5/2})$, and all later averages preserve the spectral projections and do not increase the norm. Use ⟨2⟩1 with $H=H_m-e_m$, then (C7). The second assertion follows by compressing the two-sided form bounds there.

**⟨1⟩5.** With $E_0=a r^2/l$,
$$
       \|X^rP(E_0)\|\le(C_a r^7)^r .
                                                            \tag{C9}
$$

> **⟨2⟩1.** Up to an error $\le e^{-c' r^3}$, a word of $r$ nonzero $T_j$ can be ordered in groups such that when the word acts from right to left, every previously applied width is at least one sixth the currently applied width.
>
> **Proof.** Replace the factors by $T_j^{\rm loc}$. The error is at most $r(Cn^2)^{r-1} e^{-cr^3}$ by step 3. Non-neighbouring group indices have disjoint enlarged supports. Indeed the intervening width is at least a third of either adjacent width, and on the two opposite sides the same estimate holds across the central interval. For nonconsecutive indices farther apart one can use the immediately neighbouring width beside the larger member. The exterior end of a nonzero group also has a preceding width at least one third of its own, so the enlargement does not wrap across the exterior gap. Thus different components of the set of occupied indices, joined at successive indices, commute. Reorder **components only**, preserving order within each, with larger widths applied first. Each connected component occupies at most $r$ consecutive indices, so the width bound in C.1 applies. Replace the localized factors back by $T_j$, paying the same error.
>
> **⟨2⟩2.** Each ordered word has norm on $P(E_0)$ bounded by $(C_a r^5)^r$.
>
> **Proof.** Starting on the right, insert after each successive factor the spectral projection through $E_0$ plus the sum of the $\Delta$'s applied so far. The first estimate of (C8) bounds the total replacement error by $r(Cn^2)^{r-1}e^{-cr^3}$. At a factor of width $w$ the new cutoff is at most $a r^2/l+36r^5/(\kappa w)$ by ⟨2⟩1. Since $w\le l$, the second estimate of (C8) bounds the sandwiched operator by $C_a r^5$. The nested projections allow the same bound between the successive input and output bands. Multiply.
>
> **⟨2⟩QED.** Sum over at most $(C r^2)^r$ words.
>
> **Proof.** Expand (C3), use ⟨2⟩1–2 and increase the constant. This proves (C9).

**⟨1⟩QED.** Equations (C1)–(C2) hold.

**Proof.** On the discarded projection in (C4), $X>r^8-2K$. Apply (C9) and the spectral theorem to bound the leakage by $(2C_a/r)^r$. This is eventually at most $n^{-M}$ for every fixed $M$. By (C5), $\operatorname{tr}^c e^{-X^{\rm fin}}\le\exp(O(r^5))$ under (H). Each retained eigenvector costs at least $e^{-r^8}$ times its simple dimension, giving (C2). Transpose invariance is step 1. A recut $c^x$ uses $l=x-1$ as in B1. Its requested band $a r^2/x$ is smaller and the two extra strands cost only $d_u^2$. The identity choices on short words satisfy both bounds.

**Scope.** The estimate tests the same local reduced matrices as B1. In a bounded band it measures probability loss by a squared norm and is uniform in the input vector. It does not bound the missing probability of a state created by an arbitrary unsmoothed mark. The proof needs neither a local Hamiltonian for the turned transfer nor a continuum limit of its logarithm.

### Removing the bulk input in the block projection

**Inputs.** Use C1, with $X^0$ denoting (C3) computed with the scalar $f$ set to zero throughout the individual shell observables. Keep the same generators and a block of length $l>8r$.

**Output.** The projection $1_{(-\infty,\min X^0+r^8]}(X^0)$ works in (C1)–(C2). This modification uses only block data.

**⟨1⟩1.** With the bulk constant $f$ in (C3), $|\min X|\le C r^3$.

**Proof.** Each summand is bounded below by $-Cr$ by (B4) on the abstract block and positivity of the averages. For the upper estimate on the minimum take the unit ground of the even $n$ ring containing the word. Each summand has expectation at most $Cr$ by (C7), including its exponentially small error and using the zero of $H_n-e_n$. Sum over $O(r^2)$ terms. The least eigenvalue on the abstract word cannot exceed that expectation.

**⟨1⟩QED.** The stated projection has the same bounds.

**Proof.** $X-X^0$ is scalar, so both versions of the centered spectral cutoff are equal. By step 1 the cutoff in the $X$ coordinates is between $r^8-Cr^3$ and $r^8+Cr^3$. Use (C9) and (C5) as in C1 QED.

## D. Quasi-polynomial final sides in both directions

**Inputs.** Use S2 of [scale.md](scale.md) with $P\ge20$ and its initial mesh, and the recut projections $P_{n,x}$ of C1. In this section $r=\lceil\log n\rceil$, $q_j=3^j q_0$ and $b$ is the last spatial level of S2. Use $n$ sufficiently large that $b\ge1$. Make the following two changes.

1. For the current block inclusion $S_{j,x}:U_{j,x}\to c^x$, let $Z_{j,x}$ now be the range of $S_{j,x}^*P_{n,x}$, taking a transpose-invariant subobject with its restricted cup. Use the same $Z_{j,y} U_{j,z} Z_{j,y}$ in (S5). If a selected range vanishes one can enlarge by the span of a simple copy and its transpose, at bounded categorical cost. A uniform choice is to add such a span whenever needed. Use **all original** charges and the original $e_m$.
2. Keep the time changes of S2 through level $b-1$. At the **last** transition only, use four time rows instead of three, with the same three spatial widths $y,z,y$. Keep the original prescription (S10) for choosing the last $k_{b-1}:W_{b-1}\to V_{b-1}$. On each side use $V_b=W_{b-1}^{\otimes4}$ and $K_b=k_{b-1}^{\otimes4}$. Set $t_b=4t_{b-1}$. For all $j$ put
$$
      \Lambda_j=m r^2/q_j,\qquad E_j=1_{[0,\Lambda_j]}(D_m),
                    \qquad \tau_j=t_j/m .
                                                            \tag{D1}
$$

**Output D1.** With these changes the two positivity assertions, the compressed generator and strip test, (S3) with $E_j,\Lambda_j$ and (S6) on $E_j$ hold without (H). Under (H) we also have (S15) and (S17) at the specified spacings and geometries of §§7–8. Without (H) the operator estimate is
$$
             \|B_j-e^{-\tau_jD_m}\|=O(n^{2-P}).
                                                            \tag{D2}
$$
Under (H) the logarithms of all **physical** side dimensions and the **final time** dimension are $O(\log^9 n)$. The intermediate time-side bound remains $O(\sqrt n\log n)$. The fixed-band time and product statements hold with the new cutoffs in the output tests. For the narrower final band I do not claim the earlier unconditional estimate for unsmoothed microscopic short-word products with canonical time.

**⟨1⟩1.** Every lifted physical inclusion is real and for each fixed $M$, eventually
$$
                      \|(1-P_S)E_j\|\le n^{-M}.
                                                            \tag{D3}
$$

> **⟨2⟩1.** If $S$ denotes one old block inclusion and $v$ the new single-block isometry, then
> $$
>        0\le SS^*-Svv^*S^*\le1-P_{n,x}.
> $$
> **Proof.** The range of the left difference consists of vectors in the old range orthogonal to the projection of $\operatorname{ran} P_{n,x}$ onto that range, possibly with further constraints from the stated enlargement. These vectors are orthogonal to $\operatorname{ran}P_{n,x}$ itself. The range of $S^*P_{n,x}$ is the positive support of $S^*P_{n,x}S$, fixed by transpose since $S$ is real and $P_{n,x}$ is real. Use the restricted cups and the same palindrome as in S4 step 1 to prove reality by induction.
>
> **⟨2⟩2.** On the original band $E_j$ each single descendant loss costs at most $n^{-M-3}$ in norm for all large $n$.
>
> **Proof.** Any descendant cut at a lower level $i<j$ acts on an original recut width $x\le3q_i\le q_j$. Hence $r^2/q_j\le r^2/x$. Apply (C1) with $a=1$, and ⟨2⟩1 at that location. Tensoring further range projections on other blocks can only shrink this discarded subspace. The projection comparison uses only word morphisms, hence is valid in all punctures by A1.
>
> **⟨2⟩QED.** The product leakage obeys (D3).
>
> **Proof.** Along the chosen tree successively replace old block ranges by their subranges one at a time. Every replacement on a subset of the list is a product projection. The total difference is their telescoping sum, with at most $n(1+\log_3 n)$ terms. Apply ⟨2⟩2. A partial product has the same upper bound. This proof uses neither spectral commutation on open children nor (S7) on the compressed generators.

**⟨1⟩2.** The local canonical sums and both positive transfers exist with the indicated times. Equation (S12) holds at each transition for the relevant modified old rows.

**Proof.** Compression is still by a product of real block maps, so S4 steps 1 and 6 give the canonical claims with (D3). The S5 calculation and (S10)–(S13) depend only on the current two-slot transfer and $t_j/q_j=h/q_0$ at the old levels $j<b$. At the changed transition the new physical matrix is $I^*\widehat T^4 I$ with modifications on the interfaces between triples. The four modified rows are identical and Hermitian. Spatially the sandwich is $K^*R'_yR_zR'_yK$ around four times the new period count. Only the two exterior widths have physical modifications at the joins between quadruples. The same reflection proof as S6 steps 1–2 works with this palindrome. Every old physical row requiring (S12) has at least twelve old widths. The mesh remains the prescribed one.

**⟨1⟩3.** Equation (D2) and the Schatten upper bound in (S3) hold without (H).

> **⟨2⟩1.** At a transition of temporal multiplicity $d=3,4$ the logarithmic Schatten excess obeys $u_{j+1}\le d u_j+d n^{-P-2}$.
>
> **Proof.** Use S7 step 1 with $dp$ for each factor. The old joint reference norm is at least one, (S12) controls every modification in Schatten $dp$, and the new isometric compression is norm nonincreasing. Iterate from (S4) using $\prod d=4\cdot3^{b-1}=O(n)$.
>
> **⟨2⟩2.** At every level the new projection can be omitted next to the exact new heat at superpolynomial cost.
>
> **Proof.** By (D3) and $\tau_j\Lambda_j\ge h r^2/q_0$,
> $$
>     \|(1-P_S)e^{-\tau_jD_m}\|
>            \le n^{-M}+e^{-h r^2/q_0}
> $$
> for arbitrary fixed $M$ eventually. Use also its adjoint.
>
> **⟨2⟩QED.** The operator-norm error is $O(n^{2-P})$.
>
> **Proof.** Telescope the $d$ old zero-extended factors in the exact new sandwich against $e^{-\tau_jD_m}$, paying (S12) for each modification. Their norms are at most $e^{O(n^{2-P})}$ by ⟨2⟩1. Apply ⟨2⟩2 at the new level on both exterior sides. This gives a recursion multiplying the old error by at most $d e^{O(n^{2-P})}$ and adding $O(n^{-P-2})$. Iterate from (S4). Use the exact complementary heat as $F$ in (S3).

**⟨1⟩4.** The rank bounds follow under (H).

**Proof.** The logarithms of the single retained $Z$ dimensions are $O(r^8)$ by (C2) and the range definition. At each step there are two such children and one earlier $U$. The central chain has $O(r)$ levels and hence costs $O(r^9)$. Now S7 step 3 bounds the $L_j$ by (H) independently of ranks. S7 step 4 up to the crossover is unchanged. Above it the logarithmic physical cost per step is $O(r^9)$, with $O(r)$ steps and $O(\sqrt n\log n)$ for the sum of the $n/q_j$ terms. At $j=b-1$, $n/q_j<36$. Thus (S8)–(S10) give $\log d_{W_{b-1}}=O(r^9)$ and the quadruple has the same order.

**⟨1⟩5.** The physical and spatial comparisons hold for this variant.

**Proof.** For (S15) apply S7 step 5 and QED with $E_j$, using $\Lambda_j\ge4r^2$. Both $\tau_j^{-1}=O(n)$ and $\tau_j=O(1)$ remain valid. For (S17) repeat S8 steps 1–3. The old doubled list is unchanged by a time grouping, the number of immediately preceding slots is at least three, and every new physical projection contains the full doubled new range. Use $E_{j+1}$ throughout a single comparison between $j$ and $j+1$. The old heat's high block is negligible since $(t_j/m)\Lambda_{j+1}=h r^2/(3q_0)$. The other norm inputs are step 3 and (S12). Thus the trace costs and telescoping estimate are the same. For real times and products, S8 steps 4–7 use (D3), $\Lambda_j\to\infty$ and the same full-output conditions with the indicated band replacements. The canonical short-word argument based on $\exp[-s\Lambda_j/m]$ is not used.

**⟨1⟩QED.** The recursion gives the stated comparisons and final rank.

**Proof.** Combine steps 1–5. At the final level $\tau_b\in(h/(9q_0),h/(3q_0)]$. Any fixed number of whole final periods may be calibrated by the choice of $h$ in a compact interval for a fixed aspect. This changes neither the original density nor the subtraction.

**Work per step.** The small dimensions in D1 are dimensions of the retained objects. The construction of the operators in (C3) still acts on the original words, and the calibration and normalization still use original ground energies. Neither the work nor peak storage of this procedure has been bounded by a quasi-polynomial.

## E. A sharp matrix-rank obstruction on both axes

**Inputs.** Use the hypotheses of S1, including (H),(G). Take $m\asymp n$, $4\mid m$, in the schedule of S8. Fix $h$ and $\beta$ in compact positive intervals with $T=\beta m=p h$ for a positive integer $p$. Use the actual starting tensors of §3 with working size $n$. On the unit punctures of the corresponding axes take
$$
          F=e^{-\beta D_{1,m}},\qquad Y=\widetilde Y_{0,1}
$$
where $Y$ in this section denotes the original spatial half product of S8 on the $p$ starting history slots. This is the operator after the §3 truncations. No claim concerns a hypothetical compression before that starting construction. For positive $X$ let $N_X(E)$ count eigenvalues $\ge e^{-E}$ with ordinary multiplicity.

**Output E1.** There are $\Gamma\ge1$, $c,C,c_0,E_*>0$ independent of $m,n$ and of the indicated times such that for $X=F/\Gamma$ and $Y/\Gamma$,
$$
      0\le X\le1,\qquad
      e^{c\sqrt E}\le N_X(E)\le e^{C\sqrt E}
        \quad(E_*\le E\le c_0 m^2).
                                                            \tag{E1}
$$
For $e^{-c_1m^2}\le\epsilon\le e^{-C_1}$ with sufficiently small $c_1>0$ and large $C_1$, the logarithm of the least **ordinary matrix rank** achieving absolute error $\le\epsilon$ is of order $\sqrt{\log(1/\epsilon)}$ for any Schatten norm from trace through operator norm. This is a sharp order for unrestricted matrix approximation at either cut. It is not a sufficient rank estimate for a local disk.

**⟨1⟩1.** Let $R$ be the unscaled single-cell spatial column around $p$ starting slots on the spatial unit puncture. For each sufficiently large even $l\le m$,
$$
 \operatorname{Tr}\,(e^{-fT}|R|)^l
   = \mathcal D^{-1}\exp(T a_l/l)\,
        \operatorname{Tr}_{\mathbf d} B_{0,l}^{\,p},\qquad
 Y=e^{-T a_m/(2m)}(e^{-fT}|R|)^{m/2}.
                                                            \tag{E2}
$$
Here $B_{0,l}$ is the normalized starting physical row at width $l$.

**Proof.** The same restricted tensor at each interface is used at every shorter width in the same run. The single-cell spatial column is Hermitian by S3 step 2. Hence $R^l=|R|^l$ at every indicated power, including $m/2$. Apply A52 §1 and A60 §1. The scalar in the starting row is $e^{h e_l}$ at circumference $l$. Removing it $p$ times and multiplying by $e^{-fTl}$ gives the first identity. The spatial half scalar of S8 is $e^{T e_m/2}$, giving the second. All sufficiently large even $l$ can be tiled at the initial scale by §2, or one can use (S4) directly.

**⟨1⟩2.** Uniformly in the same $l$,
$$
           1/2\le\operatorname{Tr}_{\mathbf d} B_{0,l}^{\,p}\le C .
$$

**Proof.** The norm estimate of (S4) on a unit ground vector gives an eigenvalue at least $1-O(n^{-P-2})$. The row is positive and $p=O(n)$, giving the lower bound. For the upper bound apply (S4) in Schatten $p$, raise to $p$, and use bounded sector weights and (H) at the lower aspect bound $T/l\ge\inf\beta$. The estimate uses no growing upper bound on the aspect because the original heats decrease.

**⟨1⟩3.** For $s=2l/m$ with $l$ as in step 1 and $0<s\le1$, both matrices $X$ have
$$
          c'/s-C'\ \le\ \log\operatorname{Tr}X^s
                            \ \le\ C'/s+C'.
                                                            \tag{E3}
$$

**Proof.** For $Y$ use (E2) and step 2 with $a_*\le a_l\le K$ from S1 step 4, since $T/l=2\beta/s$. Also (E2) at $l=m$ bounds $\operatorname{Tr}Y^2$ uniformly, so a fixed $\Gamma$ makes $Y/\Gamma$ a positive contraction. For $F$, apply (S1) of scale.md at $b=\beta s$ and the PR10 T-C step 2 upper bound, using monotonicity on aspects above one. Take the lower threshold for $l$ large enough that $\beta s m$ lies above $T_0$. Multiplying by $\Gamma^{-s}$ changes the logarithms by bounded amounts. For the upper bound in (E3), one may also just use step 2 and the bulk upper estimate for the spatial axis.

**⟨1⟩4.** Equation (E1) follows.

> **⟨2⟩1.** For a sufficiently large fixed $A>0$ choose $s=2l/m$ with $l$ divisible by four and
> $$
>        A/\sqrt E\le s\le 2A/\sqrt E,\qquad s\le1
> $$
> so both $s,s/2$ are admissible in step 3.
>
> **Proof.** Increase $E_*$ for the upper constraint. Choose $c_0$ small enough that the interval for $l$ then has length at least four and its left endpoint exceeds twice the threshold in step 3, even at $E=c_0m^2$.
>
> **⟨2⟩2.** The contribution to $\operatorname{Tr}X^s$ from eigenvalues below $e^{-E}$ is at most one for $E_*$ sufficiently large.
>
> **Proof.** Bound it by $e^{-sE/2}\operatorname{Tr}X^{s/2}$. Its logarithm is at most $-A\sqrt E/2+2C'\sqrt E/A+C'$ by step 3. Choose $A$ large before fixing the size thresholds.
>
> **⟨2⟩QED.** The count obeys (E1).
>
> **Proof.** Since $X\le1$, the count is at least $\operatorname{Tr}X^s-1$. It is at most $e^{sE}\operatorname{Tr}X^s$. Apply step 3 and ⟨2⟩1.

**⟨1⟩QED.** The optimal unrestricted rank has the claimed order.

**Proof.** A matrix of rank less than $N_X(E)$ has a kernel vector in that spectral subspace. Its operator error is at least $e^{-E}$. Use $E=\frac12\log(1/\epsilon)$. Conversely take the spectral truncation at $E=4\log(1/\epsilon)$. Choose an admissible $s\in[1/4,1/2]$ in (E3). The discarded trace is at most $e^{-E/2}\operatorname{Tr}X^s\le C\epsilon^2$. Adjust $c_1,C_1$ to keep both cutoffs in the range of (E1) and the latter bound below $\epsilon$. Every intermediate Schatten norm is bounded by the trace norm and dominates the operator norm. A fixed rescaling by $\Gamma$ only changes the tolerance constants.

### Consequence for an actual iteration

**Inputs.** Use E1 at a mirrored final tiling, a bounded number $k$ of final time periods and four physical blocks. One may use the original S2 or D1 here, or any disk giving the same lifted approximations on both unit spaces. Require an absolute error $O(n^{-\delta})$ for some fixed $\delta>0$ in at least operator norm on each axis.

**Output E2.** The logarithms of the maximum physical side dimension and of the common time side dimension must each be $\Omega(\sqrt{\log n})$. With only $o(1)$ error both diverge. In the actual S2 and D1 constructions the estimates of S7–S8 give the power-law premise.

**⟨1⟩1.** The physical rank is at most $\prod_{i=1}^4 d_{U_i}$, the spatial half-product rank at most $d_V^k$.

**Proof.** Each zero extension factors through the corresponding unit $\operatorname{Hom}$ space. Its ordinary dimension is at most the categorical dimension of the object, by simple resolution and $d_a\ge1$. The physical power is on a single retained ring regardless of its exponent. The spatial half product is on the word of $k$ time sides.

**⟨1⟩2.** The two lifted target matrices have the stated errors.

**Proof.** For the two specific constructions use (S15) on the unit physical space and the S8 step 3 proof of (S17) on the unit spatial space, with $p=k t_b/h$. The respective costs are $O(n^{(4-P)/4})$ and $O((1+\log n)n^{(4-P)/2})$. Use D1 step 5 for the modified version.

**⟨1⟩QED.** The lower bounds follow by E1 and step 1.

**Proof.** Apply E1 with a tolerance $n^{-\delta/2}$ eventually in the power-law case. For vanishing tolerance take arbitrary fixed $E$ first and use (E1) and the kernel-vector argument, then increase $E$. This proves both assertions.

**Distinctions.** On the time side E2 tests the **actual lifted spatial half product at the same density**. It is stronger input than matching a single unmarked scalar trace. A scalar trace could always be matched by rescaling a rank-one positive matrix. The physical obstruction of S9 instead uses the Schmidt rank across the spatial bipartition of the physical operator and proves a vanishing normalized overlap from PR1. These are different tests. The spectral assumptions here are (H),(G) for the original reflected density, without a lower bound in any designated nonunit puncture.

## F. What is compact under changes of scale?

**Inputs.** Use S1's original density and assumptions (R),(H),(G). Write $F_z(m,T),G_w(m,T)$ for the **unshifted** PR10 T-A traces in the two directions and $\mathsf C$ for the A52 §1 transformation with $G=\mathsf C F$. At a real scale parameter $N\to\infty$ set, on the even mesh $x=m/N$ and for all $t>0$,
$$
 \begin{split}
 \mathcal F_{z,N}(x,t)&=e^{-f m Nt}F_z(m,Nt),&
 \mathcal G_{w,N}(x,t)&=e^{-f m Nt}G_w(m,Nt),\\
 \alpha_N(x)&=N(\Lambda_m-mf),&
 \nu_N(t)&=N u(Nt).
 \end{split}                                               \tag{F1}
$$
Interpolate the first three functions linearly in $x$ between consecutive mesh points. All assertions are local in the open quadrant. The factor involving $f$ removes a common area term. At fixed $x$, multiplying $\mathcal F$ by $e^{-t\alpha(x)}$ below restores the original unit subtraction.

**Output F1.** The family has a nonempty compact set of locally uniform subsequential limits, invariant under the full scale action
$$
      (\mathcal F,\mathcal G,\alpha,\nu)\longmapsto
      (\mathcal F(\lambda x,\lambda t),\mathcal G(\lambda x,\lambda t),
                    \lambda\alpha(\lambda x),\lambda\nu(\lambda t)),
                 \qquad \lambda>0.
                                                            \tag{F2}
$$
Each limit has $\mathcal G=\mathsf C\mathcal F$ and separate discrete heat trace representations
$$
 \mathcal F_z(x,t)=\sum_i e^{-t E_{i,z}(x)},\qquad
 \mathcal G_w(x,t)=\sum_i e^{-x \widehat E_{i,w}(t)} .
                                                            \tag{F3}
$$
The lists have ordinary integer multiplicities, may be empty in individual labels and have finite counts below each finite energy. The physical unit minimum $-\alpha(x)$ is simple with joint gap at least $g/x$, and the spatial unit minimum is $-\nu(t)$. Both **unit** lists are infinite, with $c/x\le\alpha(x)\le C/x$ and $c/t\le\nu(t)\le C/t$. In particular
$$
 \begin{split}
   \log\mathcal F_1(x,t)&= x\nu(t)+O(1) &&(0<t\le x),\\
   \log\mathcal G_1(x,t)&= t\alpha(x)-\log\mathcal D
                              +O(e^{-c t/x}) &&(0<x\le t).
 \end{split}                                               \tag{F4}
$$
There is a dilation-invariant pair of nontrivial unmarked positive trace **functions** in the closed convex hull of these pairs, still related by $\mathsf C$. This last assertion is about reflection-positive scalar kernels. It does not assert integer spectra or a dilation-fixed point of the set of microscopic limits itself.

**⟨1⟩1.** The arrays (F1) are uniformly bounded and equicontinuous on compact subrectangles for large $N$.

> **⟨2⟩1.** The uniform bounds follow from (H), S1 and the bulk estimates.
>
> **Proof.** On the mesh $\mathcal F_{z,N}=e^{t\alpha_N}\operatorname{Tr}e^{-(t/x)D_{z,m}}$. Use $|\alpha_N|\le K/x$, the compact-aspect heat bound and $\mathcal G_N=\mathsf C\mathcal F_N$. S1 and the eventual positivity of $a_m$ give also the two-sided bounds on $\alpha_N,\nu_N$ on the mesh, hence their stated bounds in the limit.
>
> **⟨2⟩2.** All four arrays admit uniform local Lipschitz estimates in each of their variables.
>
> **Proof.** At fixed $t$ each $\mathcal G_{w,N}$ is convex in $x$. Indeed at finite mesh of PR10 T-A the even powers of the absolute spatial eigenvalues after bulk removal are convex on the even length lattice. Pass to the T-A limit and interpolate. For $\alpha_N$ use log convexity of the unit spatial power sum by Cauchy–Schwarz and send microscopic time to infinity at each fixed length. The slope limit in time is the original $\Lambda_m$ by the positive weighted trace. The function $u$ is convex as the limit of scaled log sums of positive physical exponentials minus a linear term. On compact subintervals, convex functions bounded on a larger compact interval have bounded interior slopes by secants. This controls the indicated directions and $\mathcal F_N=\mathsf C^{-1}\mathcal G_N$ in $x$. In $t$ differentiate $\mathcal F_N$ on the mesh. The factors with one $D_{z,m}$ cost a uniform constant times the heat at half the least positive aspect of the larger rectangle, since $\sup_{s\ge0}s e^{-\delta s}<\infty$. Interpolate, then apply $\mathsf C$.
>
> **⟨2⟩QED.** The assertion follows by adding the two directional estimates.
>
> **Proof.** Enlarge the rectangle inside the open quadrant and use ⟨2⟩1–2.

**⟨1⟩2.** The compactness and invariance assertions in (F2) hold.

**Proof.** Extract on a countable dense subset by step 1 and extend convergence uniformly on compact sets by the same step. Cluster points of a sequence of limits are again limits by diagonal approximation on exhausting compact sets. Replacing $N$ by $\lambda N$ implements (F2) exactly, also on the interpolants. The inverse dilation gives equality of the transformed limit set with the original one.

**⟨1⟩3.** Formula (F3) holds with the stated minima and physical gap.

> **⟨2⟩1.** Fix $x>0$. The physical lists exist.
>
> **Proof.** At the nearest mesh point $m/N$, order the energies $(N/m)D_{z,m}-\alpha_N(m/N)$ in each simple label, padding by $+\infty$. Along a further extraction they converge coordinatewise in a half-line with that endpoint. At any positive time, the uniformly bounded trace at half time bounds the ordered heat entries at time itself by $C/i^2$. Thus the trace identities pass to the limit for every time, by step 1. The ground and joint gap assertions pass directly. Here the shifted notation means the eigenvalues of the stated shifted matrices.
>
> **⟨2⟩2.** Fix $t>0$. The spatial lists exist.
>
> **Proof.** For each $N$ take the absolute-value spatial lists $r_{i,w}(Nt)$ by the proof of S1 step 1, applied to all labels, with zero padding if necessary. The controlling power sum is bounded for each fixed $Nt$ by PR10 T-A. Use energies $-N\log(e^{-fNt} r_{i,w}(Nt))$, with $+\infty$ at zero. At a nearest mesh exponent $m/N\to1$ the bounded power sums give a uniform lower bound on these energies. Extract coordinates as before. For any fixed $x>0$, take the even $m$ nearest $Nx$ and an even $l$ nearest $Nx/3$. Bounded power sums at $l/N$ control the tails at $m/N$ by $C/i^2$ since $m/l\ge2$ eventually. Use step 1. The largest unit root has logarithm $p(Nt)$, hence the first unit energy is $-\nu_N(t)$ before taking limits.
>
> **⟨2⟩QED.** The lists have finite counts below each finite energy.
>
> **Proof.** This follows from the finite traces at one positive argument. The extra coordinate extractions at a given $x$ or $t$ do not change the already locally uniform limit functions. No choice of a common eigenbasis varying with $x$ or $t$ is claimed.

**⟨1⟩4.** Formula (F4) and infinitude hold.

**Proof.** At $x=t$, $\mathcal G_1(t,t)$ is bounded above independently of $t$ by the bulk estimate and the uniform physical heat at aspect one. For $x\ge t$, the unit spatial list gives
$$
      1\le e^{-x\nu(t)}\mathcal G_1(x,t)
                   \le e^{-t\nu(t)}\mathcal G_1(t,t).
$$
Use $\mathcal D^{-1}\mathcal F_1\le\mathcal G_1\le\mathcal D\mathcal F_1$ from T-A to get the first line. For $t\ge x$ the unit physical zero contributes one after subtraction. The remaining weighted physical sum is bounded by the fixed aspect-one bound times $e^{-(t-x)g/x}$ by step 3. Use A60 §1 for the second line. Let $t\downarrow0$ with $x$ fixed in the first line, and $x\downarrow0$ with $t$ fixed in the second. The strictly positive lower bounds on the coefficients force the two infinite lists.

**⟨1⟩QED.** A fixed pair of unmarked positive functions exists in the convex hull closure.

**Proof.** Average one limit pair under (F2) with $\lambda=e^s$ and normalized Lebesgue measure on $0\le s\le L$. These continuous averages are locally uniform limits of finite convex combinations. Step 1 and compactness of the limit set give the same bounds and equicontinuity for the averages. Pass along $L\to\infty$ by step 2's selection argument. Any fixed displacement of the averaging interval changes a compact-uniform bound by $O(1/L)$, giving exact dilation invariance. The kernels with entries $\mathcal F_z(x,t_i+t_j)$ and $\mathcal G_w(x_i+x_j,t)$ for positive arguments are positive semidefinite by (F3), hence also after averaging and limiting. The linear torus identity passes likewise. The two lower growth bounds from step 4 are uniform over the orbit, so the pair is nontrivial. Averaging may mix the subtractions and multiplicities of different limits.

**Remaining gap.** (F2) is compactness of two readings of one family of **unmarked** cylinders. No tensor, state isometry between circumferences, or ordered product of marked observables is extracted from the invariant average. Even genuine simultaneous fixed traces would still leave the order, preparation and speed tests of [PR68 §§2–4](../neutral-reconstruction.md). For survival [PR59 §3](../order-quantization.md) additionally needs joint preparation. Establishing these inputs for an interaction selected uniformly from the finite category data remains open.

## G. Testing only finitely many ordered levels at each size

**Inputs.** Use PR10 T-A and T-B, (R), the full large even schedule and the original common subtraction. No initial heat bound or gap. Put $w_m=\Lambda_m-mf$. For $l=n-2$ define
$$
     L_n^\circ=\frac{n l}{n-l}
                    \left(\frac n l\Lambda_l-\Lambda_n\right)
          =n\left(\Lambda_{n-2}
                 -\tfrac{n-2}{2}(\Lambda_n-\Lambda_{n-2})\right).
                                                            \tag{G1}
$$
This symbol is a scalar, separate from the operator $L_n$ of PR10 and the calibration traces of scale.md §6. It uses only two adjacent unit ground energies. Let $N_n(E)$ count all eigenvalues of $D_n$ through $E$ on the ordinary joint sum. Optionally use one final physical tiling and normalized row $T_n$ per size from S2 or D1, with $\tau_n$ bounded above and bounded away from zero. Write $N'_n(E)$ for the number of eigenvalues of $T_n$ at least $e^{-\tau_n E}$, again on the ordinary joint sum. The rows use the same fixed microscopic interaction on all sizes.

**Output G1.** One has $0\le L_n^\circ\le4K+o(1)$. The following three conditions are equivalent.

1. (H) holds.
2. There are a fixed $\epsilon>0$ and a fixed finite $M$ with $N_n(L_n^\circ+\epsilon)\le M$ eventually.
3. There are a fixed $\epsilon>0$ and a fixed finite $M$ with $N'_n(L_n^\circ+\epsilon)\le M$ eventually.

Either count can instead use **any one** fixed cutoff $E>4K$. Also (G) alone is equivalent to an eventual fixed separation of the second largest row eigenvalue below one, padding by zero. The first row eigenvalue tends to one regardless of (G). This version dispenses with (S20). All the counts and gaps are still tested at **every sufficiently large even size**. There is no finite termination claim.

**⟨1⟩1.** The scalar in (G1) is nonnegative, bounded as claimed, and if $a_m=m w_m\to a$ then $L_n^\circ\to2a$.

> **⟨2⟩1.** The sequence $w_m$ is convex and nonincreasing to zero on the large even lattice.
>
> **Proof.** By PR10 T-A the logarithm of $G_1(m,T)$ at fixed $T$ is convex on that lattice, by the finite-mesh Cauchy–Schwarz inequality and passage to the limit. Divide by $T$ and let $T\to\infty$ at fixed sizes. Subtract the affine term $mf$. PR10 T-B (3) gives $w_m\to0$, excluding a positive secant slope.
>
> **⟨2⟩2.** One has $0\le L_n^\circ\le4K+o(1)$.
>
> **Proof.** Formula (G1) cancels $f$. By ⟨2⟩1,
> $$
>  0\le L_n^\circ/n=w_l+l\frac{w_l-w_n}{n-l}
>            \le w_l+l\frac{w_u-w_l}{l-u}
>            \le \frac{l K}{u(l-u)}
> $$
> with $u$ the nearest even integer to $l/2$. Multiply by $n$.
>
> **⟨2⟩QED.** The additional convergence holds if $a_m\to a$.
>
> **Proof.** For any fixed $0<\delta<1$, compare the secant on $[l,n]$ to those on $[u,l]$ and $[n,v]$ with $u,v$ nearest even to $(1-\delta)l,(1+\delta)n$. Under this additional assumption, the lower and upper limiting bounds on $l^2(w_l-w_n)/(n-l)$ are $a/(1+\delta)$ and $a/(1-\delta)$. Let $\delta\downarrow0$ and use (G1).

**⟨1⟩2.** Suppose a nonnegative cutoff $E_n$ obeys $L_n^\circ+\epsilon\le E_n\le E_{\max}$ eventually and $N_n(E_n)\le M$. Set $M'=M\max_z d_z$, $\theta=(n-l)/n$, $q=n/l$. At every fixed $b>0$,
$$
 W_n(b)\le (1-e^{-b\theta E_n})M'
                         + e^{-b\theta\epsilon}W_l(b)^q .
                                                            \tag{G2}
$$

> **⟨2⟩1.** The heat at the slightly hotter aspect obeys
> $$
> W_n(b(1-\theta))
>    \le\mathcal D^{1-q} e^{b\theta L_n^\circ}W_l(b)^q .
> $$
> **Proof.** Apply PR10 T-C step 2 / ⟨2⟩2 at the same microscopic time $T=b l$, without any heat hypothesis, directly to $G_1(n,T)\le G_1(l,T)^q$. Use its formula in terms of $W$ and (G1).
>
> **⟨2⟩QED.** The low count enters with a small prefactor.
>
> **Proof.** Subtract $e^{-b\theta E_n}W_n(b(1-\theta))$ from $W_n(b)$. At energy $s$ the summand without its weight is $e^{-bs}[1-e^{-b\theta(E_n-s)}]$, nonpositive above $E_n$ and at most $1-e^{-b\theta E_n}$ below. Apply the count and ⟨2⟩1, using $\mathcal D^{1-q}\le1$. This gives (G2). Bounding the low part by $M'$ alone would lose the small factor needed at adjacent sizes.

**⟨1⟩3.** Equation (G2) implies (H).

> **⟨2⟩1.** Choose $B>\max(1,M'\max(1,2E_{\max}/\epsilon))$. For sufficiently large fixed $b$, the right side of (G2) is at most $B$ whenever $W_l(b)\le B$ and $n$ is in the large-size range.
>
> **Proof.** Since $q-1\le2\theta$, take $b\ge4\log B/\epsilon$ so the second term is at most $B e^{-b\theta\epsilon/2}$. The first is at most $B(1-e^{-b\theta\epsilon/2})$ by monotonicity of $1-e^{-x}$ and the decrease of $(1-e^{-x})/x$ on $x>0$.
>
> **⟨2⟩QED.** Induction starts with a single sufficiently large even size.
>
> **Proof.** Fix a size $l$ already satisfying the count and beyond the stated thresholds. At that one size $W_l(b)$ decreases to the weighted ground multiplicity at most $M'<B$. Increase $b$ once, preserving ⟨2⟩1. Induct in increments of two. This yields a uniform bound, in particular on the unit heat.

**⟨1⟩4.** The two count tests are equivalent to (H).

**Proof.** A uniform bound in (H), with T-A and T-C step 2, bounds $N_n(E)$ through any fixed finite cutoff by the heat at a chosen fixed aspect times $e^{b E}$. Conversely use steps 1–3. To pass to the rows, (S3) at the final level gives $\|S T_n S^*-e^{-\tau_n D_n}\|=o(1)$ since both complementary blocks have norm at most $e^{-\tau_n\Lambda}$ there, with $\tau_n\Lambda\to\infty$. Alternatively use (D2). At bounded nonnegative energies a fixed increase $\eta>0$ gives a uniformly positive decrease of $e^{-\tau_n E}$, since $\tau_n$ stays in a compact positive interval. Thus min–max gives $N_n(E)\le N'_n(E+\eta)$ and $N'_n(E)\le N_n(E+\eta)$ eventually uniformly on this range. Use half the available slack for the reverse implication. This proves both the moving and fixed versions.

**⟨1⟩QED.** The top and second eigenvalue statements hold.

**Proof.** Apply the same norm comparison to the first two ordered eigenvalues. The original top is one, with a unit ground by T-A. The second original heat entry is bounded strictly below one exactly when all the remaining joint levels are bounded away from zero, by the same two bounds on $\tau_n$. Padding by zero does not change any positive ordered entry. This proves all assertions.

**Consequence.** If the physical joint gap is already known with a lower bound strictly greater than $\limsup L_n^\circ$, the count condition holds with $M=1$, hence (H) follows. This is a relative size condition on the gap and the bulk correction. It is not assumed in S1. To retain only finitely many ordered values for **testing** one still needs to compute or bound those values for the actual transfers, with their growing side spaces.


## H. Retaining products of short local marks

**Inputs.** Use D1 and its $r=\lceil\log n\rceil$, with the recut $c$ words. A mark is a categorical endomorphism of a consecutive word of positive length, of norm at most one, translated to any location by A1, or its adjoint. A mark on the original cell origin is supported on at most one additional recut cell. Let $k=\lceil r^5\rceil$. Use $P_{n,x}$ of C1 on each recut interval of length $x$, with either scalar convention in §C. For $x\le2k+2$ set $P^+_{n,x}=1$. Otherwise take the following span in $c^x$ in the sense of subobjects. For each $\ell,d\in\{0,\ldots,k\}$, use the interior of length $y=x-\ell-d$ and take
$$
  c^\ell\ \operatorname{ran}\!\big(M P_{n,y}\big)\ c^d
                                                            \tag{H1}
$$
for all ordered products $M$ of internal recut marks of **total** support length at most $k$, including identity. Take the join of all these subobjects and its transpose and write $P^+_{n,x}$ for the range projection. Use this in place of $P_{n,x}$ in D1's nesting prescription.

**Output H1.** All conclusions of D1 hold, including the same side estimates. Fix a level $j$, the inclusion $S$ of that list and $E_j$ from (D1). For any ordered product of marks of total original or recut length at most $r^2$, interspersed with exact times $e^{itD_m}$ of total absolute duration at most $r/m$, denote the product by $A$. Let $A'$ use individually compressed marks and canonical times $e^{it S^*D_m S}$. Then uniformly in the level, choices and allowed rings, for each fixed $M_*>0$ and all sufficiently large $n$,
$$
  \|(1-P_S) A E_j\|+\|(S A' S^*-A)E_j\|\le n^{-M_*}.
                                                            \tag{H2}
$$
The adjoint products obey the same estimate. The equal-time version allows total recut length $k$. The sum of the transported L88 §1 diagonal defects for compression of the single original product $A$, on final vectors $S^*E_j\xi$ with $\|\xi\|\le1$, is also superpolynomially small.

**⟨1⟩1.** The enlarged block projection is real, contains the old block projection and has categorical log rank $O(r^8)$ under (H).

**Proof.** Include $\ell=d=0$, $M=1$ in (H1). Closing under transpose costs at most a factor two by S5 step 3. At a fixed sequence of mark lengths and positions it suffices to take bases of the endomorphism spaces on the separate words, since a product is multilinear. The product of basis sizes is at most $d_c^{2k}$ by bending the words to the unit. There are at most $(k+1)(1+n k)^k$ choices of lengths and positions, and $(k+1)^2$ possible trimmings. Each range costs at most $d_c^{2k}d_{\operatorname{ran}P_{n,y}}$. Thus the extra logarithmic cost is $O(k\log n)$, and (C2) suffices. The small widths costing $O(k)$ in log dimension satisfy the same bound. The enlarged projections still satisfy (C1). The proof of D1 uses only these properties of the individual projections, so all of D1 persists.

**⟨1⟩2.** For an equal-time product $A$ of total recut length at most $k$ and every original block of width $x$ selected in a transition leading to level $j$,
$$
               \|(1-P^+_{n,x}) A E_j\|\le n^{-M}
                                                            \tag{H3}
$$
for any fixed $M$ eventually.

**Proof.** The small widths are immediate. For $x>2k+2$, in the first $k+1$ possible cuts from each end choose a cut passing through no mark. Indeed the number of cuts in the interiors of any of the marked arcs is at most $k$. This defines $\ell,d$ in (H1). Every mark is entirely inside the resulting core or wholly in its complementary arc. The exterior factors commute with the interior ones and with the core projection by A1–A2, including at the seam. Apply $P_{n,y}$ first. The interior factors then have range in (H1) on the core, while exterior factors leave this core range unchanged. The error from the first projection is bounded by (C1), since $y\le x\le q_j$. This argument uses the order inside each family and needs no factorization of a coupon that meets an original block boundary.

**⟨1⟩3.** Equation (H3) implies the first estimate in (H2) at equal times.

**Proof.** In D1 step 1 each single discarded subspace in the telescoping comparison is under the complement of the enlarged original projection. Apply the same proof to $A E_j$ using (H3), with $M$ increased by three. The bound also holds for every shorter right partial product and reversed adjoint list.

**⟨1⟩4.** The first estimate in (H2) holds also at the stated times, uniformly on every partial product, including truncation partway through a time interval.

**Proof.** Combine consecutive times and commute all time factors to the right, conjugating each mark by a cumulative time of absolute value at most $r/m$. The rightmost time preserves $E_j$. For $m\le2k+2$ the physical block projections are identities. Otherwise view each conjugation as an evolution by $H_m$ of microscopic duration at most $r$. Restrict it to the marked arc enlarged by $\lceil r^2\rceil$ cells on each side. The estimate in C1 step 3 / ⟨2⟩1 bounds the cost by $C n(1+r)e^{-r^2+C_J r+O(1)}$ per mark. The resulting contractions are categorical endomorphisms on the enlarged arcs by the local sum and A1. After any recut there are at most $r^2$ marks of total length at most $2r^2+(2r^2+2)r^2\le k$ eventually. Telescope the replacement and use step 3. The same proof applies to every partial list.

**⟨1⟩5.** The second estimate of (H2) follows with arbitrary inverse powers, also for adjoints.

**Proof.** For each replacement use an original right partial product as input. A lifted mark is $P_S M P_S$, so its cost is bounded by the two leakage norms before and after the mark. For a time acting on such an input $\zeta$, differentiate the two-time intertwining product to obtain
$$
 \|(e^{it S^*D_m S}S^*-S^* e^{itD_m})\zeta\|
     \le 4Jm^2\int_0^{|t|}
           \|(1-P_S)e^{i\,\mathrm{sgn}(t)sD_m}\zeta\|\,ds .
$$
Indeed the residual is $-S^*D_m(1-P_S)$, and $\|D_m\|\le4Jm^2$. Lifting adds just the final projection loss. All terms are bounded by step 4, with step 3 in the longer equal-time case. There are at most $2k+1$ factors after combining adjacent times. Contractivity and telescoping suffice, increasing the requested exponent in the earlier steps. Reverse the list and take adjoints for the same result.

**⟨1⟩QED.** The transported defects are small in sum.

**Proof.** The individual inclusions compose to $S$. Apply [L88 §1 steps 1–3](../../filter-defect.md) to their compression maps with the single original operator $A$. The sum of diagonal defects in the indicated vector equals
$$
             \|(1-P_S) A P_S E_j\xi\|^2 .
$$
This identity also holds for a subnormalized vector by homogeneity. Use (D3), the first estimate of (H2) and $\|A\|\le1$. Steps 1–5 prove the rest.

**Scope and open question.** This repair treats the specified microscopic time range and the canonical generator. It gives no corresponding bound at arbitrary macroscopic intervening real times for all local marks or for the row logarithm on escaping outputs. The fixed-time tests of S8 still require the appropriate partial-product tails. Nor does (H2) imply that an unsmoothed mark gives a physical output after taking a limit at fixed energy. The all-category choice of a passing fixed interaction remains open.
