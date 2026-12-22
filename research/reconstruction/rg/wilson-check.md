# Can we cut both kinds of boundary, iterate, and still control the physical cylinder?

**PR128 · Proposal · 22 December 2026.** Historical same-model check by GPT-6.3 Astra, with proposed extensions. [PR129 §10](scale.md#10-adversarial-check-of-the-binary-proposal) corrects the alternating-interface placement in C5. The findings and all new arguments await a different-model review. The [PR127 submission](wilson.md) has SHA-256 `a4d4798a966c2622b82e05d2145eb3d84e439460cbb24e707767b52ca687315e`. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Verdict on this hash.** I found no counterexample to W1–W8 with the restrictions below. W1–W5 yield an actual finite transfer construction. I would keep the logarithm estimate, the concrete positive orbit and the comparison using the *original* marks. I would add an open-column proof to W4 and the scope qualifications in §1. The time fixed family leaves the generator free. Neither W6a nor W6c by itself gives a smaller physical site after a spatial move.

**New proposals.** §2 removes the depth factor in W6c, controls the sum over all orthogonal detail histories and gives a marked version. §§3–7 give a recursive reduction of the physical Hilbert space as well. This works on a single fine circumference at a time. It uses a choice of dyadic blocking depth, a starting time step and two local cutoffs. The row at the final level can have fixed short microscopic duration. Every level is made by contracting four preceding tensors and projecting their four sides. The power comparisons apply to the actual iterated network, including its internal projections. The local physical ranks on blocks of size $q\gg\log^2 n$ are exponentially smaller than the original ranks for nontrivial ring sums. A bounded unit heat trace gives much smaller ranks. The dimension per time side is at most $\exp(O(\log^2 n))$. None of these claims assert a fixed infrared site or return to the same Hamiltonian at a different circumference.

## 1. Points checked and qualifications on W1–W8

* **W1 steps 1–3.** The adjoint uses reversed order of the event **objects** as well as of the ordered times. The opposite order would break it already for two events. The two bent adjoint identities use the nested $R_X$, with $M^\vee=M$ coming from PR20 §1 step 4 and $A=A^*$. A52 §1 step 1 permits this reflection on a punctured band. The $e^*$ in (6) agrees with A52 §1 step 2. A symmetric strand needs no half-braiding of its own.
* **W2 steps 1–3.** On a missing $B$ edge the whole tensor separates, since it is exactly the identity propagation over every gap. This would require new work if the two endpoint maps acted on the same physical strand. On an entirely occupied cycle the closing cost $D^{k_1}$ is necessary in the given proof. At order below $n$ there is an empty $A$ edge. Recutting there removes the return object at that edge only. The polynomial reproduction argument never projects on an internal simplex again after its integration. The convolution with the two exterior exponentials preserves the order of agreement.
* **W3 step 3.** In $S_{E\setminus N[I]}S_{E\setminus i}^{-1}$ the deletion ratios are multiplied with the last deletion on the left. These are inverse ratios for strictly smaller sets throughout. There is no commutative logarithm expansion. The bound with both ratios and the real homotopy are needed for positivity. A small coefficient error per vertex alone would give no such conclusion.
* **W4 step 2.** The finite mesh equality is an open-column equality. See C1 below. In (15) the times on both sides use the same chronological chart, so the two half Jacobians are correct. Nonuniform temporal products in (15) need not be Hermitian. That formula is a trace identity.
* **W5a steps 1–3.** Restrictions of total degree $\le r-k$ lie in every required local polynomial space, with the appropriate Jacobian. The collapsing intermediate isometries are on the two external legs of one stack. If a spatial contraction with different intermediate projections intervenes, that simplification no longer holds except at coincident cuts. W5b (19) uses separate collision tests on the two incident lists and constant tensors for one-event first order. Its bound absorbs $2k(1+v)$ since $2k\le2^k$ for $k\ge1$ and $1+v\le2^v$. W5c's Lipschitz argument uses the exact empty-block square. Its complete contracting ball is in a space of families. The map is on families even when one inspects just one value of $\delta$. Reflection positivity has been checked on the specified orbit, with the stated small-width assumption for physical positivity. No proof covers every point of the contracting ball.
* **W6a–b.** The Schur complement identities and the closed complement term are needed separately. The coefficient $-4z/(1-z)$ in W6b is the turned quadratic form of the second-order return contribution. The example applies to general compression. There is no turn positivity criterion for a logarithm inferred from a positive finite transfer. A24 §5 requires a Hermitian turn and positive complementary compression of the generator itself. A positive row defines its own spectral semigroup. Equality to the prescribed family at all fractional widths is a separate identity.
* **W6c steps 1–5.** The physical positivity there refers to the same final time bin on every repeated period. Each spatial edge can use its own equal subdivision inside that bin. Time reversal of the whole bin preserves every such edge space. W6c step 1 extends to signed selectors as in C2. In (23) one must retain the projections on previously joined inside cuts for $Y_i$. Step 4 uses a simultaneous basis of eigenvectors of just $P_bRP_b$, and needs no commutation of different compressions. The trace and squared loss constants work also when a signed transfer is squared before an odd power. The even-group restriction for the application in W7a is sufficient.
* **W7.** W7a step 1 needs the nonnegative spatial traces for arbitrary integer powers at fixed $n$, hence the even count in that argument. The W7b estimates use PR10 §2 for the *original* energy marks. The dimension-free continuity argument for (O) uses the mixed-state bound of PR51 §1, including the full-support assumption on both windows and gaps. W7c's normalized-root comparison works on any nonzero sublist. To use A15 for *unnormalized* heat and its Hamiltonian with the specified subtraction one needs a list containing a zero, as on the joint or unit system. A disappearing sublist alone need not have this property. A23 §2 and F26 §§2–3 still distinguish full outputs from low matrix entries.
* **W8.** In (32) the vacuum and the two marked placements must be distinct summands even when isomorphic. In the pointed order-two case the orthogonality at the occupied unit is orthogonality of specified copies. Dimension weighting by A60 §1 evaluates each unwrapped product and a whole-cell shift moves the one wrapped $B$ bond off the cut. In (33) $\Gamma$ denotes the global tensor product. The witness is at arbitrary energy on the full joint system. It does not show fusion activity on low states.

### C1. A check on the local turns

**Inputs.** W1 (1), (3), W4 (12) and a single mesh with $s\ge1$ slots, $\eta=T/s$. Use A1 §1 (T), (P), A24 §1, A52 §1 and PR10 §1 step 2. The time cut in the untwisted disk is at the start of a period. Write $U=[R,\sqrt\eta\,M]$ as in W4. Let $N$ be the physical column with zero or one event on each boundary in every slot and a full $e^{\eta B}$ after each slot's events. Include $\sqrt\eta$ at each event end. The column has open history words at its two sides.

**Output.** On $\operatorname{Hom}(Fw,(1\oplus X)^s)$ the spatial reading between these open sides is
$$
          (U^{\otimes s})^*\,\mathsf B_{w,s}\, U^{\otimes s}
$$
with the shifted matching in W4, including $s=1$ interpreted by a one-strand recut. In particular no side trace or spectral equivalence is needed to deduce self-adjointness.

**⟨1⟩1.** At a right boundary slot, rotating the half-event so the incoming history is below gives $U$, and at a left boundary slot the outgoing map is $U^*$.

**Proof.** Let $U_0=R$ and $U_1=\sqrt\eta\,M$. For either history object $Z=1,X$, the right cap map is $(R^*\otimes1)(1\otimes U_i):uZ\to u$. The left cup map is $(U_i^*\otimes1)(1\otimes R):u\to Zu$. These are the empty straight pieces and the occupied maps in (3). Undo the cap and cup by the two zigzags. The two open orders are chronological, so there is no crossing between slots.

**⟨1⟩2.** The pieces between these halves form the shifted matching of $S(e^{\eta B})$.

**Proof.** Between two consecutive event levels the four legs of a $B$ vertex meet the two adjacent turned pairs. Bending the left input and right output is the formula of A24 §1 for $S$. At the closing level use the nested $R_c$ of (12). Its two bends move the cut one fine strand past the chosen pair and back, the conjugate A1 recuts. This is the shifted matching of PR10 §1 step 2. For one slot the same recut acts on the two strands of that one pair. Naturality moves the crossing with $Fw$ through the cups and coupons. A52 §1 step 2 then closes precisely the returning $c$ of (12).

**⟨1⟩QED.** The open-column identity holds.

**Proof.** The slot maps in step 1 act on disjoint pairs, on the two sides of the matching of step 2. Their product in this order gives the display. A24 §5 makes the middle layer Hermitian, and positive under (2). For the midpoint rule join the adjacent half propagators, including at the closing recut, before applying step 2.

## 2. All intervening histories on a half cylinder

**Inputs.** W1–W4 and W6c with $R=\bigoplus_w\mathsf R_w(T)$, $T=M_0\delta$, $m=\min(r+1,n)$, $\theta=32C_0\delta\le1/16$, $\kappa=2\theta^m$, $a=2nM_0\kappa$, $Z=\operatorname{Tr}_{\mathbf d}R^n$. Use even $n$ and $L=n/2$. In each temporal bin on any spatial cut allow real contractions on the time functions separately at each count, tensored with identity on $X^k$. Require them to commute with simultaneous time reversal on that simplex and to fix the polynomial space of W1 pointwise through the retained counts $k\le r$. Their tensor products over bins are allowed to vary independently between spatial cuts. Call them selectors. Products and adjoints remain selectors. For reflected half-cylinder words allow selectors also at the two ends. All actions on histories use their respective puncture and the original crossing.

**Output C2.** For any words $U,V$ of $L$ copies of $R$ separated and bounded by arbitrary selectors, suppose first that the pattern at each spatial cut repeats in the $M_0$ bins. Then
$$
 e^{-a}Z\le\operatorname{Tr}_{\mathbf d}(U^*V)\le e^a Z,\qquad
 \|U-V\|_{2,\mathbf d}^2\le2(1-e^{-a})Z.                       \tag{C2}
$$
The pairing is real. This removes $i+1$ from the $Y_i$ estimate in W6c (25) and controls nonuniform placements with the same constant. Suppose each selector position has a finite orthogonal resolution of the identity into one kept projection containing the bin polynomial spaces and real details, commuting with reversal and count as above. Use separate resolutions in separate time bins. For a history $\sigma$ let $U_\sigma$ insert one chosen projection per position and bin. Then
$$
  \sum_{\sigma\ {\rm with\ a\ detail}}\|U_\sigma\|_{2,\mathbf d}^2
                 \le (1-e^{-a}) Z.                                 \tag{C3}
$$
For (C3) only the kept pattern needs to repeat across bins. For general bin-dependent selectors use (C4) below and replace $1-e^{-a}$ by $e^a-1$ everywhere in the squared estimates. This includes successive nested details and the unresolved complementary projection. It measures the entire squared mass, without cancellation between different histories.

**⟨1⟩1.** The W3 order estimate holds for a single physical row with arbitrary selectors at its edges.

> **⟨2⟩1.** A selector and its transpose both fix every retained polynomial.
>
> **Proof.** If $\|K\|\le1$ and $Kx=x$, then $\langle x,(1-K^*K)x\rangle=0$, so $K^*x=x$. Reality identifies adjoint and transpose on the chosen real bases.
>
> **⟨2⟩2.** At each finite count cutoff approximate by compressions in larger finite polynomial spaces, with reversal preserved.
>
> **Proof.** Total-degree spaces are invariant under reversal. Use degree at least $r-k$ for each retained $k$. Their projections increase strongly to identity by the simplex density argument of W6c step 1. At fixed count, the cell tensors are square-integrable Hilbert-space-valued kernels by W2 step 1. In the matrix-of-coefficients estimate there, absorb a selector into the polynomial coefficients on the incoming side of each cell. The sum of squared trace Hilbert norms cannot increase, by contraction on that factor. Use the same estimate $D^{k_1}$ at the categorical closure, since the selector never acts on the event object. Products converge by the same estimate and telescoping. The factorial series is summable at each fixed $n$. Thus the W2 coefficient bounds apply.
>
> **⟨2⟩3.** The support factorization, exact low orders and Hermiticity persist.
>
> **Proof.** At a missing $A$ there is just the identity on the empty record. At a missing $B$, the two distinct strands still separate. Use ⟨2⟩1 at each exposed polynomial in W2 step 3. Reflection of physical time acts on both times of a side kernel without exchanging its two spatial ends. Its required scalar identity is simultaneous reversal with complex conjugation, which holds by reality and the reversal hypothesis. W1 step 3 supplies the event-object bends.
>
> **⟨2⟩QED.** The single-row order bound follows.
>
> **Proof.** Apply W3 steps 1–4 with these coefficients and the real homotopy in $\delta$. This uses neither invertibility of a selector nor positivity of its kernel.

**⟨1⟩2.** For repeated bin patterns the mixed pairing in (C2) is real and in the asserted interval.

**Proof.** Glue the two words, multiplying the selectors at coincident ends. A52 §1 and A60 §1 express the weighted trace as $\mathcal D$ times the **unit** physical trace of the ordered product of $M_0$ rows. Each row is the same positive operator. Take powers by min–max in the upper and lower inequalities of step 1 as in W6c step 3. Use finite-degree approximations as in step 1 on all cuts before turning, then pass to the limit by the Hilbert–Schmidt product estimate.

**⟨1⟩3.** Each word has squared norm at most $Z$.

**Proof.** In each puncture use the Schatten product bound of R38 §1 step 1 on the reflected product of $n$ copies of $R$, with contractions inserted. Its absolute trace is at most $\operatorname{Tr}|R|^n$. Approximate by finite spectral sums in Hilbert–Schmidt norm if necessary, as in W4 step 3. Sum with $d_w$.

**⟨1⟩4.** For variable temporal patterns the correct general mixed bound is
$$
     \left|\operatorname{Tr}_{\mathbf d}(U^*V)-Z\right|
                           \le (e^a-1)Z .                         \tag{C4}
$$
For the real interval and the constant $1-e^{-a}$ in (C2)–(C3) require identical patterns repeated across the bins. With arbitrary independent bins replace $1-e^{-a}$ by $e^a-1$ and take (C4) in place of the real interval.

**Proof.** On the unit ring each row has logarithm within $2n\kappa$ of $\delta L$ by step 1. Apply the telescoping heat argument W7a step 3 and QED to the successive rows, with generator error $2n\kappa$ per unit of bin time. The proof uses only a separate error bound for each changed factor. Sum the resulting integral to get $(e^a-1)F_1(n,T)$, then multiply by $\mathcal D$. Taking real parts and using step 3 gives the squared-norm version of (C4). For repeated patterns the real bound follows from step 2's min–max calculation and gives (C2).

**⟨1⟩QED.** The detail estimate (C3) holds in both versions.

**Proof.** Put independent signs on every detail summand at every position and bin, with sign one on the kept summand. The signed sum is a selector. Its mean word is $U_{\rm kept}$ and the mean of the squared norm equals $\sum_\sigma\|U_\sigma\|_{2,\mathbf d}^2$ by independence and orthogonality of products of distinct sign variables. Step 3 bounds this mean by $Z$. When $U_{\rm kept}$ has the identical kept pattern in every bin, step 2 applied to its self-pair gives squared norm at least $e^{-a}Z$. Otherwise use step 4. Subtract the kept term. This gives (C3) under the stated qualification even though independent signs need not give identical bin patterns.

**Marked version.** With arbitrary bin selectors and contractions on the physical unit ring inserted between the $M_0$ rows, the difference between the two weighted traces obtained with and without selectors is at most $(e^a-1)Z$ if the marks are actual word coupons, turned as in A52 §1. On the physical side alone the trace-norm statement holds for arbitrary matrices in that puncture with $Z/\mathcal D$ in place of $Z$.

**⟨1⟩QED.** The marked versions hold.

**Proof.** Keep the same contractions at each telescoping step of C2 step 4, using W7a step 3. For the turned identity keep a whole strip for any mark meeting several columns as in W4 step 4. No assertion about positivity of an isolated turned mark or of a logarithm enters.


## 3. A recursive physical projection

**Inputs.** W1 and all sufficiently large even $n$. Choose any integer $b\ge0$ with $2^b\mid n$ and $N_b=n/2^b\ge4$. Write $q_j=2^j$, $N_j=n/q_j$ for $0\le j\le b$. Every statement below is uniform in these choices. Work in the recut $c=uu$ of W1 with $B$ on one $c$, $A$ at its boundary. Take the Hamiltonian sign $H=-L_n$, its unit minimum $e=-\Lambda_n$, $D=n(H-e)\ge0$ by PR10 §1. A fixed scalar in the one-block term will always be transported, including in normalization. Use one copy per simple central puncture. All statements on a sublist also hold with fixed finite multiplicities.

Fix a desired error exponent $p>0$. Constants may depend on $p$ and the fixed input, never on $n,b,j$. Use the spectral width
$$
       w=K\log^2 n,\qquad \Lambda=n w/8,\qquad K=K(p)>0.
$$
This $\Lambda$ is a band cutoff, distinct from $\Lambda_n$. The algorithm may use the starting size and requested precision. Put $Z_0=c$, $v_0=1$, $B_0=-B$, $A_0$ equal to $-A$ padded at the middle of $cc$. Let $J\ge1$ bound both norms. Use symmetric words with nested cups and the bar $x\mapsto(x^\vee)^*$ reversing order. At level $j$ form
$$
 \begin{split}
      G_{j+1}&=B_j\otimes1+1\otimes B_j+A_j,
      &a_{j+1}&=\min\operatorname{spec}G_{j+1},\\
      w_{j+1}:Z_{j+1}&\longrightarrow Z_j^2,
      &w_{j+1}w_{j+1}^*&=1_{(-\infty,a_{j+1}+w]}(G_{j+1}),\\
      B_{j+1}&=w_{j+1}^*G_{j+1}w_{j+1},
      &v_{j+1}&=(v_j\otimes v_j)w_{j+1},\\
      A_{j+1}&=(w_{j+1}\otimes w_{j+1})^*(1\otimes A_j\otimes1)
                         (w_{j+1}\otimes w_{j+1}).
 \end{split}                                                       \tag{C5}
$$
Use the subobject of the spectral projection and its inclusion for the isometry. The indices on $A_j,B_j$ from here on label blocking levels, with W1's original indexed placements designated explicitly as fine bonds. The letter $w$ without an index is the width. Let $S_j$ be the tensor of the $v_j$ on the whole ring and $P_j=S_jS_j^*$. Put
$$
    H_j=S_j^*H S_j,\qquad D_j=n(H_j-e),\quad
    I_{j+1}=(w_{j+1})^{\otimes N_{j+1}},\quad S_{j+1}=S_j I_{j+1}.
$$
These are the actual A1 postcompositions on the relevant Hom spaces. In this section $B_j,A_j$ are the auxiliary local matrices that choose the projections. The transfer in §5 will not be made by exponentiating a fresh block Hamiltonian.

**Output C3.** For $K$ sufficiently large and all sufficiently large $n$,
$$
  P_0\ge P_1\ge\cdots\ge P_b,\qquad
  \max_{j\le b}\|(1-P_j)1_{[0,\Lambda]}(D)\|\le n^{-p}.              \tag{C6}
$$
One may use a larger $p$ whenever needed below. The subobjects have symmetric standard cups and the isometries are real in the bar convention. Every $H_j$ is a nearest-neighbor sum with its actual original scalar and the matrices of (C5), on $N_j$ sites. No thermal, gap or preparation assumptions enter (C6).

**⟨1⟩1.** The recursion preserves the stated cup and Hamiltonian conventions. One has $\|A_j\|\le J$ and $\|D_j\|\le4Jn^2$.

**Proof.** The two initial matrices are bar-invariant by (1) and PR20 §1 step 4. In a squared word the two one-block terms are exchanged by the bar, and the middle interaction is fixed. Functional calculus preserves the invariant spectral projection. For a bar-invariant projection $P$ on a symmetric word $X$, restrict the same cup by $P\otimes P$ and regard it as a cup of the subobject. Sliding $P=P^\vee$ across the cup by A1 (T) gives the two zigzags with identity $P$. The two partial traces are the restrictions of the ambient traces by A1 (P). They agree and have the subobject dimension on its identity, giving the standard normalization. The inclusion is real in these conventions. Apply this at each step. Tensor interchange and the A1 recut compose all the local sums exactly as in (C5), including the closing bond. The norm bounds follow by isometric compression and $\|H\|\le2Jn$.

**⟨1⟩2.** There is a fixed $j_*\ge1$ such that at every $j\ge j_*$ reached, $Z_j$ contains every simple. Each simple has a copy in an eigenspace of $B_j$ with energy at most $\min\operatorname{spec}B_j+C(j+1)$ for a fixed $C$. The same bound holds in the untruncated $G_j$.

**Proof.** Take $j_*$ large enough that $c^{q_{j_*}}$ contains every simple, using generation and unit padding. Up to this fixed level there is no truncation for sufficiently large $n$. For the induction let $x$ be a simple with a lowest child copy. For any desired parent simple $y$ choose $z\subset\bar x y$ simple, so $y\subset x z$ by rigidity. Use a lowest copy of $x$ and the indicated low copy of $z$. Its mean energy on $y$ is at most twice the child minimum plus the child allowance and $J$. The parent minimum is at least twice the child minimum minus $J$. The allowance therefore grows by at most $2J$ per step. Since $j\le\log_2 n$ the width covers it for large $n$. The spectral projection retains such a lowest copy of $y$.

**⟨1⟩3.** Put $L_j=B_j\otimes1+1\otimes B_j$ and
$$
    h_j(s)=\sup_{|u|\le s}\|e^{uL_j}A_j e^{-uL_j}\|.
$$
There is $c_0>0$ depending only on $J$ such that for $s=c_0/(1+\log_2 n)$, $h_j(s)\le2J$ for every $j\le b$.

> **⟨2⟩1.** One has $h_0(s)\le J e^{4Js}$ and $h_{j+1}(s)\le h_j(s)e^{4s h_j(s)}$.
>
> **Proof.** Use the norm bounds at the first level. For the recursion, the isometry $w_{j+1}$ intertwines $B_{j+1}$ with $G_{j+1}$ by spectral truncation. Before compressing the two parents, the sum on four children is $F+V$, where $F$ is the four one-block terms and $V$ the two disjoint internal interactions. Then $\|e^{uF} V e^{-uF}\|\le2h_j(s)$. The operator $e^{u(F+V)} e^{-uF}$ satisfies a right multiplication differential equation with this coefficient. Its inverse satisfies the corresponding left equation with negative coefficient. Integrating gives norm at most $e^{2s h_j(s)}$ for both. In between, the middle interaction conjugated by $e^{uF}$ has norm at most $h_j(s)$. Compress the result.
>
> **⟨2⟩QED.** The bound stays uniform for the indicated number of steps.
>
> **Proof.** Assuming the earlier bounds, the next is at most $J\exp(4Js+8Jjs)$ at level $j$. Choose $8Jc_0<\log 2$ and induct.

**⟨1⟩4.** For any prescribed $m>0$ choose $K$ large enough. Uniformly for $0\le j<b$ one has
$$
 \|(1-I_{j+1}I_{j+1}^*)\,1_{[0,4\Lambda]}(D_j)\|\le n^{-m}.       \tag{C7}
$$

> **⟨2⟩1.** Delete the two bonds incident to one parent, writing $H_j=G+M$ with $G$ containing $G_{j+1}$ on that parent. One has $\|e^{sG} e^{-s H_j}\|\le C'$ at the $s$ of step 3.
>
> **Proof.** In the interaction picture for $F=\sum B_j$, all time-evolved edges $A_i(u)=e^{uF}A_{j,i}e^{-uF}$ have norm $\le2J$ for $|u|\le s$ and still act on their original two children. To bound $e^{uG}M e^{-uG}$ write $E(u)=e^{uG}e^{-uF}$, so $E'=E\sum_{i\ {\rm undeleted}}A_i(u)$. For a fixed operator $X$, $E(u)XE(u)^{-1}$ equals $X$ plus the integral of $E(v)[\sum_i A_i(v),X]E(v)^{-1}$ from $0$ to $u$. Iterate with $X$ one deleted edge at its fixed time $u$. At commutator number $a$ the support has length at most $a+1$ before the commutator, so at most $a+2$ edges can intersect it by A1–A2. The order-$k$ contribution per deleted edge is at most $2J(4Js)^k(k+2)!/(2k!)$. At finite volume the integral series is exact by bounded matrix iteration. Decrease $c_0$ so $4Js<1/2$. This gives a uniform bound after summation. The equation for $e^{uG}e^{-uH_j}$ is left multiplication by $-e^{uG}M e^{-uG}$. Integrate it.
>
> **⟨2⟩2.** On the discarded part of the parent, $G\ge e+w-C(j+2)-2J$.
>
> **Proof.** There is no discarded part at the fixed initial levels. Otherwise $G$ is block diagonal in the open parent eigen-copies. On any copy of simple $x$, replace it by the low copy of the same $x$ from step 2 using the corresponding partial isometry. The complement energy is unchanged by disjointness and naturality at the seam. The open energy decreases by at least $w-C(j+2)$ for a discarded copy. Use $G\ge e-2J$ on its replacement, since $H_j\ge e$ by compression.
>
> **⟨2⟩QED.** The joint step leakage satisfies (C7).
>
> **Proof.** The discarded projection commutes with $G$. Insert $e^{-sG}(e^{sG}e^{-sH_j})e^{sH_j}$ between it and the band. The last factor on that band has norm at most $e^{s(e+w/2)}$. Steps ⟨2⟩1–2 give $C'e^{-s(w/2-C(j+2)-2J)}$. Telescope the disjoint parent projections, costing at most $n$. Increasing $K$ gives (C7).

**⟨1⟩5.** The step estimates (C7) imply (C6) without a multiplicative loss of $n$ at each level.

> **⟨2⟩1.** Write $A=D_j$, $V=I_{j+1}$, $B=V^*AV$, $P=VV^*$, $E=1_{[0,4\Lambda]}(A)$, $X=EV$ and $\epsilon=n^{-m}$. Then
> $$
>     \|AX-XB\|\le\epsilon\|A\|,\qquad
>     \|(1-E)V1_{[0,2\Lambda]}(B)\|^2
>                  \le\epsilon\|A\|/(2\Lambda).
> $$
>
> **Proof.** The first residual is $E(1-P)AV$. For $Y=1_{[0,2\Lambda]}(B)$ and $T=(1-E)VY$,
> $$
>   4\Lambda T^*T\le T^* A T
>          = T^*T\, BY-Y X^*(AX-XB)Y.
> $$
> Expand $YBY$ and subtract $Y X^* AX Y$ to get the equality. Take norms, using $\|BY\|\le2\Lambda$.
>
> **⟨2⟩2.** For $t>0$,
> $$
>  \|e^{-tA}-Ve^{-tB}V^*\|
>       \le 2\epsilon(1+t\|A\|)+e^{-4t\Lambda}
>                +e^{-2t\Lambda}+\epsilon\|A\|/(2\Lambda).
> $$
>
> **Proof.** The left $E$ compression of the difference with unrestricted input has norm at most $\epsilon+t\epsilon\|A\|$ by $E(1-P)$ and the integral intertwining formula applied to $AX-XB$. Use the adjoint for the right compression. On both complements the first heat has norm at most $e^{-4t\Lambda}$, and the second is bounded by splitting at $2\Lambda$ in $B$ and using ⟨2⟩1 on both sides.
>
> **⟨2⟩QED.** The original low band obeys (C6) at every level.
>
> **Proof.** Choose $t=(p+4)\log n/\Lambda$. Telescope ⟨2⟩2 after lifting by $S_j$ to the initial ring. The sum has at most $\log_2 n$ terms and $\|A\|\le4Jn^2$. Left multiplication by $1-P_j$ kills the lifted final heat. On the right restrict to the original band $[0,\Lambda]$ and invert the initial heat there at cost $n^{p+4}$. Choosing e.g. $m=3p+20$ gives the claim.

**⟨1⟩QED.** All assertions of C3 hold.

**Proof.** Steps 1–2 give the recursive real isometries and the stated exact compressions. Steps 3–5 imply the uniform leakage bound. The only assumed spectral comparison on the original ring was the joint minimum of PR10 §1.


## 4. How many physical states are retained?

**Inputs.** C3 with $p\ge3$. Write $d_c=d^2$. The trivial exception is $A=0$ and $B$ scalar. For the stronger bound assume only that for some $s_*>0$ the original **unit** trace $\operatorname{Tr}e^{-s_*D_{1,l}}$ is bounded on all sufficiently large even $l$.

**Output C4.** For the nonexceptional sums there are constants $\alpha,c_1>0$ such that
$$
      d_{Z_j}\le d_c^{q_j}e^{-c_1 q_j}\qquad(q_j\ge\alpha w).
                                                                    \tag{C8}
$$
Under the extra heat assumption,
$$
            \log d_{Z_j}\le C\sqrt{q_j(w+1)}                         \tag{C9}
$$
at every level. Both bounds concern the original categorical dimension of the retained subobject. They bound the ordinary multiplicity in every simple block. A proper reduction at every *individual* level is not asserted.

**⟨1⟩1.** If $\hat B_q$ is the original open Hamiltonian on $q$ cells $c$ with minimum $\hat a_q$, then
$$
       v_j^*\hat B_{q_j}v_j=B_j,\qquad
       \hat a_{q_j}\le\min\operatorname{spec}B_j\le\hat a_{q_j}+2J+1.
$$

**Proof.** The internal terms compose by (C5). In the normalized projection of a fine unit ground to $P_j$ the energy expectation is at most $e+1$ for large $n$ by (C6) and $\|H\|\le2Jn$. The retained ring minimum is at least $N_j\min\operatorname{spec}B_j-JN_j$. On the original ring the disjoint open-block minimum is $N_j\hat a_{q_j}$ on the joint list. Indeed the tensor product of its open spectral projections is nonzero and has nonzero action by the strictly positive dimension-weighted trace of A60 §1 steps 2–3. Adding the missing edges costs at most $JN_j$. Therefore $e\le N_j\hat a_{q_j}+JN_j$, giving the upper bound. The lower bound is compression.

**⟨1⟩2.** For the nonexceptional sums subtract the normalized one-site trace of $B_0$ per cell in the open sums. In these coordinates the minima obey $\hat a_q\le-c_2 q$ eventually with $c_2>0$. For small fixed $u>0$ the normalized categorical trace $\tau$ satisfies $\tau(e^{-u\hat B_q})\le e^{C u^2 q}$.

> **⟨2⟩1.** Both normalized endpoint traces of $A_0$ vanish.
>
> **Proof.** This is A24 §1 applied to $S(A)P_0=P_0 S(A)=0$ in W1, followed by padding.
>
> **⟨2⟩2.** The extensive gain holds.
>
> **Proof.** If $A_0\ne0$, use the product density $1-uA_0$ relative to normalized categorical trace on disjoint pairs, with identity on any leftover cell. Every one-site marginal is tracial and every cross-pair interaction has mean zero by ⟨2⟩1. On a chosen pair the interaction has mean $-u\tau(A_0^2)<0$. If $A_0=0$ use the same construction at each cell with the centered $B_0\ne0$.
>
> **⟨2⟩3.** In a finite sum of matrix blocks with positive trace weights, $\tau(e^{X+Y})\le\tau(e^Xe^Y)$ for Hermitian $X,Y$.
>
> **Proof.** For strictly positive $U,V$, triangularize $UV$ unitarily on each block. Each positive eigenvalue raised to $2m$ is bounded by the corresponding diagonal entry of $((UV)^*UV)^m$ by vector Cauchy–Schwarz and scalar convexity. Sum and cycle to bound $\tau((UV)^{2m})$ by $\tau((U^2V^2)^m)$. Use $U=e^{X/(2m)},V=e^{Y/(2m)}$, iterate for dyadic $m$ and use the finite-matrix product limit by Taylor expansion and telescoping.
>
> **⟨2⟩QED.** The open exponential moment has the claimed bound.
>
> **Proof.** Use two disjoint matchings for the interactions and attach the one-site terms to the first matching with a singleton if needed. Apply ⟨2⟩3 followed by trace Cauchy–Schwarz. Within each layer the normalized trace factors, with each factor at most $1+C'u^2$ by centering, the uniform norm and Taylor expansion. This proves the trace estimate.

**⟨1⟩3.** Bound (C8) holds.

**Proof.** For $q_j\ge\alpha w$ with $\alpha$ large, every retained vector has mean open energy $\le -c_2q_j/2$ by the construction and steps 1–2. In each simple block use the retained orthonormal columns and the scalar Jensen lower bound for the exponential on each column. Sum with dimension weights. This gives
$$
       d_{Z_j} e^{u c_2q_j/2}\le d_c^{q_j} e^{Cu^2 q_j}.
$$
Choose $u$ sufficiently small.

**⟨1⟩4.** Under the extra assumption the unit heat obeys $\operatorname{Tr}e^{-sD_{1,l}}\le e^{C/s}$ for $0<s\le1$ and all sufficiently large even $l$.

**Proof.** PR10 §1 bounds all puncture traces by dimension times the unit trace. Thus PR10 §3 step 2 applies with the supplied fixed-time bound, using PR10 §2 (3). No purity margin or second cylinder estimate is used in that step.

**⟨1⟩QED.** The sharper dimension bound follows under the extra assumption.

**Proof.** For $q=q_j$ append a fixed number $r_0$ or $r_0+1$ of $c$ cells so that $l=q+r_0$ or $q+r_0+1$ is even and the appended word contains every simple. Given each retained eigen-copy with simple $x$, bend a fixed complementary $\bar x$ copy to get a normalized unit vector on the enlarged ring. These vectors are orthogonal by the isometries, and the open means are the eigenvalues of $B_j$ by step 1. The omitted terms have total norm at most a fixed constant. By the same estimate the enlarged ring minimum is at least $\hat a_q-C'$. Each vector therefore has scaled mean $\le l(w+C'')$. Jensen and step 4 give
$$
      d_{Z_j}\le(\max_x d_x)\exp(C/s+s l(w+C'')).
$$
Take $s=\big[l(w+C''+1)\big]^{-1/2}$ and absorb any fixed small lengths by the elementary dimension bound. This proves (C9). Step 3 proves (C8).


## 5. The square move on the actual finite tensor

**Inputs.** W1–W4 and C3. Write $h=\delta/2^b$, $\delta_j=2^j h$ with $0<\delta\le\delta_*=1/(1024 C_0)$, using W2's $C_0$. The smallest microscopic bin has width $h$. Choose integers $r,R\ge1$ independent of $j$, specified below. Begin with the W1 tensor $C_r(h)$ at the recut $c$. The initial physical object is $U_0=c$, the time-side history object is $V_0=H_r$, and history labels count $k$ events. Suppress the punctures in the tensor description. They enter only at actual closures, by A1 and A52 §1.

Use the following recursion at every $j=1,\ldots,b$.

1. Tile two preceding columns over two preceding time rows. Contract the internal edges in the categorical rectangular order, using the tensor map from the lower and right edges to the left and upper edges.
2. On each horizontal side use $\mathcal I_j:U_j\to U_{j-1}^2$ from (C10) below. On each vertical side use $k_j\otimes k_j:V_j\to V_{j-1}^2$, where $k_j$ includes the subobject of $V_{j-1}$ of **total** count at most $R$ and $V_j=(\operatorname{dom} k_j)^2$. Retain the individual old slot and polynomial labels. Use each isometry on an incoming side and its adjoint on an outgoing side.
3. **Physical indexing.** With $U_0=c$ the first physical inclusion on each old half is $1_c$. At step $j\ge2$ it is $w_{j-1}:Z_{j-1}\to Z_{j-2}^2=U_{j-1}$. Thus the exact formula in the initialization used here is
$$
      U_j=Z_{j-1}^2,\qquad
      \mathcal I_1=1_{c^2},\qquad
      \mathcal I_j=w_{j-1}\otimes w_{j-1}\quad(j\ge2).
                                                                    \tag{C10}
$$
This one-level delay is important. Each vertical side similarly imposes the count bound separately on its two old halves. The first step may be a grouping without physical rank loss.

Denote the new tensor by $C[j]:U_j V_j\to V_j U_j$. Its unscaled row on $N_j$ sites has an ordinary physical transfer in each original puncture. Write $T_j$ for this row multiplied by $e^{\delta_j e}$, with the original scalar in every sector, and $\mathcal S_j=S_{\max(j-1,0)}$. The groups of two at $j\ge1$ are just a change of parentheses in this physical space. Use the zero extension $B[j]=\mathcal S_j T_j\mathcal S_j^*$ on the original ring. The spatial transfer refers to the same unscaled tensor read through one new block around a temporal circle of any positive integer number of new bins. The scalar, if included, distributes as a positive scalar per tensor.

**Output C5.** The following claims concern the transfer on the cuts just specified.

* Every physical step is positive semidefinite. At level zero it is strictly positive in the given interval. At every higher level its kernel is zero outside a discrete exceptional set of $\delta$ for fixed finite data, size and depth. Every single spatial step after the first merge is positive semidefinite. At the initial level use W4, with a square unless (2) holds. These are reflection-positive transfer forms across the new block cuts with coupons reflected by adjoint.
* A final time side has categorical dimension at most $\exp(O(\log^2 n))$ if $r,R=O(\log n)$. For $j\ge1$ the corresponding physical dimension is $d_{Z_{j-1}}^2$ per $q_j$-block, with (C8)–(C9) at the half size.
* At every level the network read on the original rectangle has only physical projections at internal horizontal joins and count restrictions on the original spatial interfaces. On any given original interface the effective restricted time intervals within a row of $C[j]$ can be taken pairwise disjoint. They have total length at most $\delta_j$ there.

**⟨1⟩1.** The actual network on expansion has the stated interior pattern. Each physical time boundary carries a product of projections $P_i$ in the following sense. Where maps coincide they simplify to the smallest range, and every remaining full horizontal section is an initial-ring projection $P_i$ at some $0\le i\le\max(j-1,0)$. The external sections are $P_{\max(j-1,0)}$ after zero extension.

**Proof.** At an internal time join of two equal rectangles before the next projection, the outgoing and incoming physical inclusions multiply to their common range projection. The new external inclusion composes with the previous one, giving $S_{j-1}$ at level $j$ by (C5), (C10). Tensor products over the aligned spatial groups cover the original ring. The times of the internal joins coincide across all groups since all use the same time partition. Apply this argument recursively. On the other axis the inclusions are diagonal in the tuple of finest-bin counts, with every interior condition imposed on a dyadic time interval. Conditions on coincident intervals coincide, and any two others at one spatial interface are disjoint or nested. Since counts are nonnegative, the condition on a larger interval implies the one on its subintervals. Discard these redundant tests. The original polynomial projections of W1 are already in the starting tensor. This expansion makes no interchange of a physical projector with a time coupling.

**⟨1⟩2.** Both local reflections are preserved under the recursion, including insertion of the corresponding range projection on either pair of opposite boundaries.

> **⟨2⟩1.** For the starting tensor, time reflection pairs the two physical boundaries by adjoint and reverses the history time coordinates. Spatial reflection pairs the two history boundaries by adjoint and acts by the bar on the physical word, with reversal of order.
>
> **Proof.** The physical assertion is the open computation of W1 step 3. On $X^k$ use the nested reversal, on polynomial coefficients the real orthogonal involution of the reversed times. For the other assertion use C1 before closing the $c$ legs. Its side pieces are adjoints and its middle piece is Hermitian by A24 §5. A physical boundary coupon under this reflection becomes the transpose of its adjoint by A1 (T), exactly as in A52 §2 step 3. Pass from the mesh to the polynomial slots by W4 step 2 and projection on both sides. Equivalently this limit holds before closing for finitely many columns and physical coupons, by integrating the bounded ordered kernels at the finitely many retained counts. No equality of the two boundary object types is being used.
>
> **⟨2⟩2.** The two inclusion pairs respect these reflections.
>
> **Proof.** The physical inclusions are real by C3 and are repeated identically on the two halves, which reverse order under the bar. The history inclusions select whole count spaces and preserve each reversal, including the reversed order of finest bins. On the other pair of sides the inclusions are always matched with their adjoints. Reflecting the contracted interiors therefore preserves them by induction, with the same assertion when either inclusion is joined to its adjoint first.
>
> **⟨2⟩QED.** The seams preserve these adjoint relations.
>
> **Proof.** A1 and A52 §1 step 1 give the adjoints after the actual seam closure. In particular a row or column with a repeated reflected projection on its incident internal interfaces is Hermitian.

**⟨1⟩3.** A new transfer in either direction is a compression of a Hermitian square.

**Proof.** In physical time one old row has $k_jk_j^*$ inserted at every old spatial interface. This is the same in both old rows since the new inclusion is $k_j\otimes k_j$ on the sides. There is no coupling of these rows through that projection. The modified old row is Hermitian by step 2. Multiply its two copies and compress by the tensor of $\mathcal I_j$ at the lower and upper ends. In spatial time the analogous modified old column has the single-half physical projection of (C10) on each interface between old time bins. Its two copies again multiply before the compression on the outer history boundaries. Use step 2 with axes exchanged. A positive transfer $T$ gives a positive reflected form $(X_i^*T X_j)_{ij}$ by factoring its square root. This is an assertion at the new block boundaries, with no positivity test imposed through the interior of a new block.

**⟨1⟩4.** For physical transfer strictness one may choose a common microscopic $\delta$ independent of size.

**Proof.** For fixed choices of all cutoffs, projections and sizes the row is analytic in $\sqrt\delta$ by W1 and finite contractions. The projections (C5) are independent of $\delta$. At zero the row is identity because only empty records propagate and all physical inclusions are isometries. Its determinant therefore has only isolated zeros in the compact parameter interval. For any countable schedule take the union of those finite exceptions, leaving almost every positive width. All power comparisons below work at exceptional widths too. An explicit alternative for a given finite size is to try rational widths in $[\delta_*/2,\delta_*]$ in parallel with certified strict lower bounds from finite Taylor approximations, when the input projections and matrices have effective arithmetic. Only finitely many widths can fail for a given finite collection. No uniform lower bound on the smallest eigenvalue is claimed.

**⟨1⟩QED.** The remaining boundary dimensions satisfy the stated bounds.

**Proof.** Steps 1–4 give the contraction, reflection and positivity statements, using W3–W4 at the initial level. For a side with $Q=2^j$ finest slots, the total count is at most $2R$ after the first merge. The categorical dimension at count $k$ is bounded by the coefficient of $x^k$ in $(1+d_X x)^{rQ}$ by W1 (4). Summing through $2R$ gives at most $(2R+1)(1+rQd_X)^{2R}$, which has the announced growth. At level zero use (4) itself. The physical object is (C10).


## 6. A uniform estimate for the actual iterated row

**Inputs.** C3–C5 with a prescribed $a>0$, $p\ge a+6$, sufficiently large $K$, and integers
$$
      r=R=\left\lceil(a+10)\log_2 n\right\rceil,\qquad
      \delta_*/2\le\delta\le\delta_* .
$$
Let $E=1_{[0,\Lambda]}(D)$, $E^\perp=1-E$, $\tau_j=\delta_j/n$. The lower bound on $\delta$ is for rates at macroscopic times. The next estimate holds for every $0<\delta\le\delta_*$. All errors use ordinary operator norm, uniformly in the level, the original puncture and the number of blocks.

**Output C6.** There is a positive semidefinite matrix $F_j$ on $E^\perp$ such that
$$
   \big\|B[j]-(E e^{-\tau_j D}E\oplus F_j)\big\|\le n^{-a},\qquad
            0\le F_j\le e^{-\tau_j\Lambda}1_{E^\perp}.              \tag{C11}
$$
This compares the full output of a row and also charges any new low eigenvalues on the discarded-energy side. No assumption of $n\delta\ll1$ enters. The comparison is absolute on this normalized row. It does not imply a small error in the whole-space logarithm once physical projections have been inserted.

**⟨1⟩1.** At the smallest width $h$ mark arbitrary event edges by factors $z_i$ per event, $|z_i|\le2$, with $z_i=1$ elsewhere. Let $J(h,z)$ be the resulting W1 physical row, $L(z)=L_n+\sum_i(z_i-1)A_i^{\rm fine}$ in W1 heat sign, and $d_0$ the number of marked edges. Then
$$
  \|e^{he}J(h,z)\|\le e^{3J h d_0+u},\qquad
  \|e^{he}J(h,1)-e^{-(h/n)D}\|\le e^u-1,\qquad
         u=4n(64 C_0h)^{\min(n,r+1)}.                            \tag{C12}
$$

> **⟨2⟩1.** $\|e^{-hL(z)/2}J(h,z)e^{-hL(z)/2}-1\|\le e^u-1$.
>
> **Proof.** W2 uses independent variables and absolute coefficient bounds. Apply W3 steps 1–2 at twice the width, now for complex edge variables of modulus at most $2h$. The same bound on the sum of norms of connected terms is at most $u$ after summing over vertices. The sum of norms of products of any nonempty compatible collection is at most $\prod_I(1+\|U_I\|)-1\le e^u-1$. There is no logarithm or positivity argument for the complex matrices.
>
> **⟨2⟩QED.** Both inequalities of (C12) follow.
>
> **Proof.** The Hermitian part of $L(z)+e$ is at most $3Jd_0$ since $L_n+e\le0$. Differentiating the squared norm along the exponential gives $\|e^{v(L(z)+e)}\|\le e^{3Jd_0v}$ for $v\ge0$. Restore the two outer half propagators in ⟨2⟩1, taking $d_0=0$ for the second estimate.

**⟨1⟩2.** On expanding the level-$j$ normalized row, deleting every *extra* count restriction after the initial W1 projection changes the operator by at most
$$
      e^{2^j u}
        \left[(1+e^{3J\delta_*}2^{-R})^{\,n2^j}-1\right].            \tag{C13}
$$

> **⟨2⟩1.** Denote the effective interval conditions of C5 step 1 by $\mathcal L$. For a subset $\mathcal T\subset\mathcal L$ mark every finest-bin event on each selected interval and edge by its own interval variable $z_l$ shared throughout that interval. Let $Q_{\mathcal T}(z)$ be the normalized row without the extra restrictions, with these variables. For $|z_l|\le2$,
> $$
>             \|Q_{\mathcal T}(z)\|\le e^{2^ju+3J\delta_*|\mathcal T|}.
> $$
>
> **Proof.** After removing all count restrictions the expansion is a product of the $2^j$ marked finest rows interspersed with the physical projections of C5 step 1. No edge belongs to two selected intervals at the same finest time, so (C12) applies. Each interval contributes its length at most $\delta_*$ to the sum of $h d_0$. The other factors have norm at most one.
>
> **⟨2⟩2.** Imposing failures of every selected condition and no restriction on the others gives norm at most $e^{2^j u}(e^{3J\delta_*}2^{-R})^{|\mathcal T|}$.
>
> **Proof.** The marked row is a polynomial in these variables, because the finest count is bounded and the count projection acts on the entire corresponding summand. At any tuple of exponents $k_l$ its coefficient is the integral average over $z_l=2e^{i\theta_l}$ of $Q_{\mathcal T}(z)\prod_l2^{-k_l}e^{-ik_l\theta_l}$ by orthogonality. Sum the norm bounds over $k_l>R$ in every variable. Each geometric tail is $2^{-R}$.
>
> **⟨2⟩QED.** The total omission obeys (C13).
>
> **Proof.** Expand the product of one minus the failure indicators. The unrestricted term cancels, and the sum over nonempty subsets gives (C13) since $|\mathcal L|\le n2^j$.

**⟨1⟩3.** The normalized row differs by $o(n^{-a})$ in norm from the symmetric product of the original $e^{-(h/n)D}$ and the physical projections at the original time joins, including the two ends.

**Proof.** In (C13) use $2^j\le n$, $64 C_0h\le1/16$ and $r+1\le n$ eventually. Thus (C13) is $o(n^{-a})$. Telescope (C12) at $z=1$ in the unrestricted product. Its additional error is at most $e^{2^j u}-1=o(n^{-a})$. The resulting product is invariant under reversal by the aligned dyadic construction and equality of the two outer inclusions. It is positive since it is a palindrome of positive matrices.

**⟨1⟩4.** Replace every physical projection $P_i$ in that product by
$$
                     E+E^\perp P_i E^\perp .
$$
This changes the norm by at most $3(2^j+1)n^{-p}$.

**Proof.** The two off-diagonal blocks each have norm $\le n^{-p}$ by (C6), as does the error in the $E,E$ block. All old and new factors are contractions. There is at most one effective projection per time cut by C5 step 1. Telescope.

**⟨1⟩QED.** The normalized row satisfies (C11).

**Proof.** The replacement product remains a positive palindrome, gives the exact stated heat on $E$, and on $E^\perp$ each of the $2^j$ heat factors costs at most $e^{-h\Lambda/n}$ in norm. Combine steps 3–4. This proves (C11).

**What was integrated.** The time side discards summands with excessive total count while keeping the individual finest-bin labels for lower counts. Using just the W5 global polynomials instead in this argument would couple time slices across the inserted physical projections. The count restrictions make the complex-variable estimate (C13) possible. The two maps agree neither as tensors nor as choices of retained histories. The W5 fixed-family theorem concerns (17) in the source draft.


## 7. Spectral fidelity and marked operations

**Inputs.** C6 on any level, with $\delta_*/2\le\delta\le\delta_*$ so $c n^{-2}\le \tau=\tau_j\le\delta_*/n$. In the following comparisons write $T=B[j]$ on the original ring, $T_0=E e^{-\tau D}E\oplus F_j$, $\epsilon=n^{-a}$. Take $a>4$ and increase it where specified. For any positive real powers of $T$, use zero on the kernel. For logarithms put $\tilde D=-\tau^{-1}\log T$ on its support, with all spectral functions extended by zero off that support. This equals the corresponding lifted generator of the finite retained row there. The subtraction remains $e$ in $T$, including in a puncture with no low states. If desired, one may then subtract the top-log energy in the retained unit puncture *once for all labels*.

**Output C7.** For fixed positive $\beta_0,\ldots,\beta_k$ with sum $\beta$, and arbitrary contractions $M_1,\dots,M_k$ on the tested list, the trace-norm difference of the two products
$$
    T^{\beta_0/\tau}\prod_{i=1}^k (M_i T^{\beta_i/\tau}),
               \qquad e^{-\beta_0 D}\prod_{i=1}^k (M_i e^{-\beta_i D})   \tag{C14}
$$
with products ordered by increasing index from left to right, is at most
$$
   C_{\beta,k} n^{2-a}\,(1+Z(\beta))
                   + C_k d_c^n \exp[-(\min_i\beta_i)\Lambda],
        \qquad Z(\beta)=\operatorname{Tr}e^{-\beta D}.              \tag{C15}
$$
This includes $k=0$. The first product is the lift using the individual compressed insertions $\mathcal S_j^* M_i\mathcal S_j$. The bound is relative on the joint and unit lists, since $Z(\beta)\ge1$ there. It is absolute at a bounded-heat aspect. No relative assertion is made for a disappearing sector. For integer powers and physical word coupons one can read the entire product directly from the diagrams. Spectral powers suffice for other durations.

For any fixed $l>0$, set $L=l n\log n$ and $\sigma=n^{-l\delta_*}$. Then uniformly for $|t|\le t_*$ fixed,
$$
    \|(e^{it\tilde D}-e^{itD})1_{[0,L]}(D)\|
                \le C_{t_*} n^2\epsilon/\sigma.                    \tag{C16}
$$
There is quantitative control of products on low inputs for short word marks below. There is also convergence for more general bounded marks satisfying an explicit output condition. No estimate here identifies the logarithm on the entire projected Hilbert space with a sum of local densities.

**⟨1⟩1.** For $P=\beta/\tau$ and $N$ the dimension of the tested list,
$$
   N^{2/P}\le C_\beta,\qquad
   \max(\|T\|_P,\|T_0\|_P)
     \le \big(1+Z(\beta)+N e^{-\beta\Lambda}\big)^{1/P}
                                     + N^{1/P}\epsilon .
$$

**Proof.** $N\le C d_c^n$ by the fixed finite multiplicities and the A1 Hom dimensions. Use $P\ge\beta n/\delta_*$, the spectrum of $T_0$ and the ordinary Schatten triangle inequality, or apply min–max to corresponding eigenvalues followed by scalar $\ell^P$ triangle. Write $M$ for the right side. Then $M\ge1$ and $M^P\le C_\beta(1+Z(\beta))$ eventually since $P\epsilon=O_\beta(n^{2-a})$.

**⟨1⟩2.** On positive matrices of norm at most two and $1\le u\le2$ one has $\|X^u-Y^u\|\le C\|X-Y\|$ with an absolute constant.

**Proof.** The endpoints are elementary. For $v=u-1\in(0,1)$, by the scalar change of variables and spectral calculus
$$
     X^{1+v}=
     \frac{\int_0^\infty \lambda^{v-1} X^2(X+\lambda)^{-1}\,d\lambda}
          {\int_0^\infty \lambda^{v-1}/(1+\lambda)\,d\lambda}.
$$
For $\lambda\le1$ use $X^2/(X+\lambda)=X-\lambda+\lambda^2/(X+\lambda)$ and the inverse difference formula. For $\lambda\ge1$ subtract the two products directly. The respective bounds on the integrand before $\lambda^{v-1}$ are $2\|X-Y\|$ and $8\|X-Y\|/\lambda$. Both are at most $16\|X-Y\|/(1+\lambda)$.

**⟨1⟩3.** Replacing $T$ by $T_0$ throughout the first product of (C14) costs at most $C_{\beta,k}n^{2-a}(1+Z(\beta))$.

**Proof.** Split each sufficiently large exponent $\beta_i/\tau$ into summands in $[1,2]$, using at most $P$ factors altogether. Telescope. At the changed factor of exponent $u$, step 2 gives Schatten $P/u$ norm at most $C N^{u/P}\epsilon$. The remaining factors with exponents $v$ have Schatten $P/v$ norms at most $M^v$ by step 1. Apply the Schatten product inequality of R38 §1 step 1, ignoring the contractions. The reciprocal exponents sum to one. The total is at most $C P N^{2/P}\epsilon M^P$, giving the claim. Finally $T_0^{\beta_i/\tau}$ and $e^{-\beta_i D}$ agree on $E$ and each has norm $\le e^{-\beta_i\Lambda}$ on $E^\perp$. All are contractions. Another telescoping gives the last term of (C15).

**⟨1⟩4.** For $E_L=1_{[0,L]}(D)$, $P'=1_{[\sigma/2,\infty)}(T)$ and $X=P'E_L:E_L\mathcal K\to P'\mathcal K$ on the original joint space $\mathcal K$,
$$
     \|(1-P')E_L\|\le2\epsilon/\sigma,\qquad
                 \|\tilde D X-XD|_{E_L}\|\le2\epsilon/(\tau\sigma).
                                                                    \tag{C17}
$$

> **⟨2⟩1.** The first inequality holds.
>
> **Proof.** Eventually $L<\Lambda$ and $A=e^{-\tau D}|_{E_L}\ge\sigma$. Thus $TE_L-E_L A$ has norm at most $\epsilon$ by (C11), using the inclusion convention for $E_L$ on this domain. On the lower spectral space of $T$ the operator $Y=(1-P')E_L$ solves $T_{\rm low}Y-YA=R$ with $\|R\|\le\epsilon$. Integrate the derivative of $e^{s T_{\rm low}}Y e^{-sA}$ for $s\ge0$. The endpoint at infinity vanishes and the integrand costs at most $\epsilon e^{-s\sigma/2}$.
>
> **⟨2⟩QED.** The second inequality in (C17) follows.
>
> **Proof.** On the other spectral space, $T'X-XA$ has norm at most $\epsilon$, where $T'=T|_{P'}$. Insert this between $(T'+s)^{-1}$ and $(A+s)^{-1}$ and integrate over $s\ge0$ using W3 QED. This bounds $(\log T')X-X\log A$ by $\epsilon\int_0^\infty(\sigma/2+s)^{-2}ds=2\epsilon/\sigma$. Divide by $\tau$.

**⟨1⟩QED.** The claimed power and real-time comparisons hold.

**Proof.** Duhamel on the two unitary groups with the intertwiner of step 4, then step 4's first bound on the discarded component, gives (C16). Steps 1–3 prove (C15). If one changes to the common retained unit subtraction, the largest unit eigenvalue of $T$ differs from one by at most $\epsilon$, by (C11) on the original unit ground and the norm bound. The common shift is $O(\epsilon/\tau)$, which does not affect the rates up to constants. Positivity on the retained Hilbert space at the generic widths of C5 avoids any kernel convention.

### C7a. What multiplication survives?

**Inputs.** C7, a fixed number $k$ of original norm-one word operators and their adjoints on at most $c_2\log n$ consecutive original cells each, with arbitrary original placements. Allow fixed-length products interspersed with real times bounded by a fixed constant. Measurements are made on joint inputs with $D\le K_0$ for fixed $K_0$. Real times in the original comparison use the original generator. In the retained comparison use individual compressions by $\mathcal S_j$ and the retained generator. Include the two end isometries when lifting back.

**Output.** For every requested $m>0$ the two full-output products differ on that band by $O(n^{-m})$ uniformly in $j$, upon choosing $a,K$ sufficiently large. This tests products before a further limit to finite energy. With uniformly bounded marks of arbitrary support the difference tends to zero if every original right-hand partial product, including each single initial time or mark, takes that input band into vectors whose norm outside $D\le L$ tends uniformly to zero. Use the same hypothesis for the adjoint comparisons when those are required.

**⟨1⟩1.** There are fixed $s>0$ and $C$ such that a word contraction $M$ on $\ell$ original cells satisfies
$$
              \|e^{sH}M e^{-sH}\|\le \exp(C(\ell+1)).
$$

**Proof.** In the recut this word occupies at most $\ell+1$ cells. In the nested commutator series each overlapping one-site or two-site term increases the support length by at most one. At step $i$ there are at most $3(\ell+i+2)$ choices by A1–A2, each commutator costing at most $2J$. Divide by $i!$ at total order $i$ and sum the resulting majorant $\sum_{i\ge0}\binom{\ell+i+2}{i}(6Js)^i=(1-6Js)^{-\ell-3}$ for $6Js<1$. This applies to wrapped words by recutting.

**⟨1⟩2.** Every original partial product obeys the required tail bound with rate $O(n^{-m})$ for $l$ sufficiently large.

**Proof.** Imaginary conjugation of the real times leaves their norms one. Multiply step 1 over the fixed list and insert the conjugations between the two energy cutoffs. The bound is at most
$$
       \exp\big(C k(c_2\log n+1)-s(L-K_0)/n\big).
$$
Choose $l$ after $m,k,c_2$.

**⟨1⟩3.** The lifted comparison can use the compression of each mark separately.

**Proof.** Telescope against exact partial products starting from the right. A lifted time replacement costs (C16) on the band through $L$, plus twice the corresponding tail. An isometric range projection costs (C6) there. For a lifted mark $P M P$, $P=\mathcal S_j\mathcal S_j^*$, use $\|(P M P-M)\xi\|\le\|(1-P)\xi\|+\|(1-P)M\xi\|$, testing the two adjacent exact partial products. Lifted factors are contractions. This gives the general statement, and steps 1–2 and $a>m+3+l\delta_*$ give the rate.

**⟨1⟩QED.** The full-output comparison follows with the stated support property.

**Proof.** Include any missing empty end product as the identity projection and use step 3. For an original word the compression is a word on the retained blocks meeting its support because the other isometries cancel by tensor interchange. The same assertion holds on the closed height space for the actual induced isometries, by the fixed endpoint path decomposition of L3 §2 or by applying the word maps along each path. Rectangular comparisons on the direct sum require the stated tail condition unless a separate bound like step 1 is proved for those maps.

**Scope.** These are full-output comparisons with a *growing* cutoff. A mark may still send a finite-energy state to energies diverging below $L$. F26 §3 is an explicit warning. For actual physical products use A23 §2's consistency and fixed-output-energy tests where applicable. For adjacent unsmoothed arbitrary marks one can always carry the entire product as a single mark in (C14). Replacing it by a product of individual compressions without a tail estimate has no justification.


### C7b. Recovering the same four tests after the reduction

**Inputs.** W7b's exact PR10 symmetric density and full schedule of sufficiently large even $n$. Choose any allowed $b(n)$, allowing zero when needed, and any $j(n)\le b(n)$. Use the construction above, with $a$ a sufficiently large fixed constant. Use the actual physical trace of the retained powers for (U), (S), (T). In (S), (T), (O) test the original word algebras on the lifted states. For (V) use $\mathcal S_j^* E_{m,n}\mathcal S_j$ with the original placement and phase of every energy mark. The unit reduced inverse uses the logarithm on the support with the new unit ground removed, zero off the support. All subtractions are common across punctures. The retained transfer may have less microscopic translation symmetry than the original.

**Output.** The listed measurements (U), (S), (O), (V), or the (T) variant in PR68 §§2–4, pass exactly when PR1 holds on the original Hamiltonian. This neither chooses a passing interaction nor proves a measurement. It gives a finite replacement of their matrix elements with error tending to zero. The choice of $a$ may depend on the fixed density. Choosing the polynomial cutoffs requires no gap value.

**⟨1⟩1.** Purity and normalized heat states differ by $o(1)$ in the indicated unit tests.

**Proof.** Apply (C15) at the finitely many fixed positive temperatures. The unit denominator is at least one, so normalization and purity are continuous with the stated errors, also after restriction to any word algebra. This proves equivalence for (U) and (T). Under either successful purity condition the original unit ground is simple with uniform positive scaled gap $g$ by PR68 §3 step 1.

**⟨1⟩2.** On this hypothesis the retained unit ground is simple with gap at least $g/2$ eventually. Its lifted projection $\tilde\Pi$ and the original $\Pi$ satisfy $\|\tilde\Pi-\Pi\|\le C_g\epsilon/\tau$.

**Proof.** On the unit system $T_0$ in (C11) has top one and remaining spectrum at most $e^{-\tau g}$ eventually. Apply min–max with error $\epsilon=o(\tau)$ to the top two levels and take the logarithmic gap. For a normalized top vector of $T$, the complementary component in $\Pi^\perp$ has norm at most $\epsilon/(1-e^{-\tau g}-\epsilon)$ by its eigenvector equation with $T_0$. This gives the projection estimate. Thus (S) agrees uniformly, and (O) agrees by W7b step 4, using the lifted pure state on the original algebras. The pair is held fixed before taking the even size limit.

**⟨1⟩3.** For $L=l n\log n$ as in (C17), the lifted reduced inverse $\tilde R$ and the original $R$ obey
$$
     \|(\tilde R^k-R^k)E_L\|\le C_{g,k}\epsilon/(\tau\sigma)
                   \qquad(k=1,3,5).
$$

**Proof.** Use (C17) on the unit system. Add the unit ground projections to the two generators after changing to the retained unit zero. The residual with the same $X$ increases by at most $C_g\epsilon/\tau$ by step 2 and the common shift estimate, since $P'$ contains the retained ground and $E_L$ the original ground. Both shifted operators on their indicated domains have uniformly bounded inverse. Multiplying the intertwining difference by these inverses on the appropriate sides proves it for their inverses. Subtract the projections and telescope the fixed powers. Replacing $X$ by the inclusion on either side costs at most $C_{g,k}2\epsilon/\sigma$ by (C17). The reduced inverse outside $P'$ has norm at most $2/g$, with the convention in the inputs.

**⟨1⟩4.** Every inverse moment in (V) differs by $o(1)$.

**Proof.** Choose phases in step 2. Each original source $E_{m,n}\Omega$ has norm $O(n^2)$ and tail above $L$ at most $O(n^2 e^{-s l\log n})$ by C7a step 1 applied term by term. Take $sl>10$ and $a>10+l\delta_*$. In the retained moment the outside range projections next to the reduced inverse cancel by its support. Replacing the ground vectors, then the lifted inverse powers on the low part of the original source, costs $O_g(n^4\epsilon/(\tau\sigma))$ by steps 2–3. The tails cost $O_g(n^4 e^{-s l\log n})$. Both vanish. The original moments are uniformly bounded by PR10 §2 and the ground gap, as in W7b step 3. Thus the comparison is uniform also in the independent second size of the quadratic test.

**⟨1⟩QED.** The original measurements are recovered.

**Proof.** The successful unit purity test on either side gives the hypothesis for steps 2–4. Combine them with step 1 and PR68 §§3–4. The value of the speed is unchanged by the moment comparison. The net conclusions refer to the original word and regular-height operations with their PR1 hypotheses. Where one has the original energy-tight representatives with their adjoints, C7a transports their finite ordered actions. The comparison in both directions for local operations requires the shrinking-block assumption of C7c.

### C7c. Local actions in both directions

**Inputs.** C7 on a sequence of sizes with $q_{j(n)}/n\to0$. Use the actual word actions and regular closed-height actions of PR1 §1. At level $j$ the corresponding algebras use words in $U_j$ and, for the regular heights, arbitrary matrices in $\operatorname{End}(aX)$ for each incoming simple $a$ on a block interval with word $X$. Use the same incoming-height convention on the fine ring. The isometry $S=\mathcal S_j$ is in the actual recut, with the original location convention restored after its application.

For the limit assertion only, assume placements $J_n$ of the original finite Hilbert spaces as isometries in common Hilbert spaces for which $J_ne^{-\beta D}J_n^*$ converge in operator norm for one $\beta>0$ on the tested lists. Use the fixed multiplicity placements of L3 §2 for the closed list when starting from joint placements. The physical spaces are the closures of the ranges of the limiting heats. A bounded family represents a physical operation when its zero extensions and their adjoints converge on all physical inputs in the entire ambient space with physical outputs. Compare algebras after taking inner arcs, meaning the algebras generated by operations with support in compact subarcs of the open interval. No uniform bound on the trace is required for this assertion.

**Output.** The retained placements $J_nS$ have the same heat support and real time there, and exactly the same represented local actions after taking inner arcs, with their ordered products. This holds jointly for the word-to-height inclusion in those charts. These conclusions concern the specified extraction. No existence of a nonzero norm limit of the original heat has been deduced.

**⟨1⟩1.** On each fixed support of retained blocks, lifting a local operator gives a contractive, possibly nonunital star homomorphism to a fine local algebra, intertwining the operator with its lift on the **whole** retained space. Conversely compression of a fine local operator gives a retained local operator in the covering blocks, in both cases with at most $O((q_j+1)/n)$ angular enlargement at each end.

**Proof.** Write $v$ for the tensor of the interval embeddings. Use $B\mapsto v B v^*$ within the interval with identity on the complement, or $B_a\mapsto (1_a\otimes v)B_a(1_a\otimes v^*)$ for every incoming height. These formulas respect multiplication by $v^*v=1$. The disjoint factors of $S$ give $\mathcal L(B)S=SB$ and the same for adjoints. To compress in the reverse direction, pad to the covering interval, then use $v^*(\cdot)v$ or the corresponding endpoint formula. For heights, padding at the left resolves the old incoming height on the added path, applies its prescribed endomorphism and leaves both endpoints of the enlarged interval fixed. Thus it belongs to the enlarged height algebra. All recuts follow by A1 and L3 §2 items 2–3, including the half-cell displacement to $c$. The padding to whole original cells or whole retained blocks gives the stated collar. Word lifts and compressions agree in the height action because their endpoint formulas tensor with $1_a$.

**⟨1⟩2.** $J_nSS^*J_n^*$ converges strongly to identity on physical inputs. The lifted positive heat powers of $T$ at aspect $\beta$ have the given norm limit.

**Proof.** Write $G$ for the norm limit. On $G\xi$ replace $G$ by $J_ne^{-\beta D}J_n^*$, with vanishing error. The omitted component now has norm at most $(n^{-p}+e^{-\beta\Lambda})\|\xi\|$ by (C6) and spectral calculus. Use density and contractivity. For the heat itself, telescope the powers in C7 step 3 in operator norm, using step 2 there and $\max(\|T\|,\|T_0\|)\le1+\epsilon$. The error is $O_\beta(n^{2-a})+2e^{-\beta\Lambda}$, without a dimension or trace factor. Apply the placements.

**⟨1⟩3.** Fine and retained real times have the same action on physical inputs, uniformly on bounded time intervals.

**Proof.** The two heats in step 2 converge in norm to $G\ge0$. Use the continuous functions $x^{1-it/\beta}$, zero at $x=0$, on a common compact spectral interval, uniformly for $t$ in a fixed bounded interval by joint continuity and finite nets. They implement the two real times on vectors in the respective heat images. Replace each heat image by $G\xi$ with norm error tending to zero and use density, as in A15 §1 step 4.

**⟨1⟩4.** Individual operations and adjoints survive both conversions.

**Proof.** For a convergent fine family the lifted compression has the range projection from step 2 on both sides of the fine action. On input and limit output those projections converge to identity. Uniform boundedness gives the same full-output limit, also for the adjoint. For any convergent retained family the lift of step 1 agrees with the lifted retained action on the range projection. On physical inputs the remaining component tends to zero by step 2. Repeat for adjoints.

**⟨1⟩QED.** The two represented local actions, the included word action and all finite ordered products coincide.

**Proof.** The collars in step 1 shrink, so the two conversions work within any slightly larger inner interval. Use steps 3–4 and replace each factor from the right by its physical limit on the given vector. Every limit intermediate vector is physical and the norms of the other factors are uniformly bounded. This proves the product assertion. For arbitrary fixed-time translates the same argument applies, uniformly on compact time sets by finite nets of intermediate vectors. Taking the inner algebras proves the claim.

## 8. Scope and remaining question

The scale variables in this construction are explicit. At level $j$ the spatial spacing in the original coordinate is $q_j/n$, the row duration in the original unscaled Hamiltonian units is $\delta_j$, and in the common $D$ units it is $\delta_j/n$. A fixed positive physical aspect needs order $n/\delta_j$ rows. The block Hamiltonian used to choose the isometries would need an extra factor $q_j$ in an $N_j$-times-energy convention. No such rescaling of the original dynamics is hidden here. A fixed small final $\delta$ allows up to $\log_2 n$ simultaneous doublings beginning with $h=\delta/2^b$. The spatial site still grows, and the final bin is microscopic. This gives a finite-cylinder algorithm. Scale invariance remains open. Only W5 of the original draft supplies a contracting fixed-family theorem.

The elementary reflective cut statements here concern transfer forms. All-time complementary-channel positivity of a *local generator* requires a further test such as A24 §5. Single-bin semigroup equality after blocking would require appropriate reducing-subspace or return estimates and the independent closed term of W6a. The estimate (C11) concerns the given iterated network. It does not silently replace the network by the formal exponential of (C5).

The physical compositions use independent block inclusions and a growing starting scale for accuracy. They can retain the original reaction to marked operators at each finite comparison. They leave the cut between neighboring ultimate blocks uncrossed. The [persistent cut argument](physical.md) §§3–5, itself unreviewed, explains why identifying the resulting states with those of a *fixed ancestor chain* at summable error is a different demand. In particular nothing here gives the same-interaction comparison of PR95 §1. A concrete next question is whether genuine gates across adjacent blocks give the P12 inequality (53) of that draft with summable errors and an admissible reflection on the new marked algebras. Even a positive solution to the spectral inequality leaves the preparation, order and speed tests.

All statements beyond the cited reviewed inputs remain proposals. This is a same-model adversarial check on the hash above, with the added C1 proof and new results C2–C7c.
