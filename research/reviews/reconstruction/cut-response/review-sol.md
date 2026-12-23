# Independent review of PR170

Verified SHA-256 hashes

- [proof.md](../../../reconstruction/cut-response/proof.md) — `4cbeb397809cb213f7adb98cca70436e1b92b0ac9148b88744a7f0f1a2c665f5`
- [README.md](../../../reconstruction/cut-response/README.md) — `f081e389ecc99b2aebfa60d91f2ea0afac96c9e184ebe5a792b789492495bf9c`
- Frozen Astra source — `42adfb0b8fee5297c8993d455b6067ea6a792ddf55662a2b41cb71495451629c`
- Frozen Opus response source — `fb231f19429b5862b1848074bab7190727837404825d3a02eeebd7d617146676`
- Frozen Opus turn source — `c5cf96d0f70227c7a878f5d6b593696ef355be7ce1b3f22648820c62db07e298`

| Output | Verdict | Scope and checks |
|---|---|---|
| DR0(i) | **Accepted after repair F1** | (P), all integers $n,m\ge1$, arbitrary real powers. Checked ⟨1⟩1 / ⟨2⟩1–4 with Addition A. |
| DR0(ii)–(iv) | **Accepted after F1 for the use of (2) in (iii)** | (P), with even sizes in (iii). Checked ⟨1⟩2–5. The top and total weight bounds give the stated $C_n$ uniformly in $\beta$. The midpoint product is positive because the $B_j$ commute. Weighted Schatten Hölder and the time limit give the two convexities. In (3) the two half sums share the same end term because $[V_j,V_k]=0$. The norm at a cut uses the faithful **joint** puncture action and the nonzero tensor product of the top projections. The erase-only one-cell word is $A$. |
| DR1(i)–(v) | **Accepted, using repaired DR0(i)** | (P), integer sizes with the ranges stated. Checked ⟨1⟩1–6. Positive moments include the $R_1^0=1$ moment for $O_1$. Convexity and $o(n)$ give nonincrease. The four corners have signs $+,-,-,+$. The limit is of the corner sums after integration, with error $4C_N/m$. Each diagonal integral costs at most the width $\omega$ of the first derivative interval. The dyadic sum telescopes. In (v) the factor $3$ covers odd $n=3$ onward, $33/4$ comes from $(3+8)(3/4)$, the even middle interval has at least $n$ indices, and (5) covers $n=1$ in (c). The comparison in (d) also holds at $n=1$. |
| DR2(i)–(v) | **Accepted, using repaired DR0(i), with F2** | (P), even $N\ge4$, all finite $m$ and real backgrounds. Checked ⟨1⟩1–7. The two real Fourier eigenvalues give the odd sum bound. Symmetrisation and fixed integer exponents justify the comparison at signed and zero eigenvalues. The odd count is $2\lceil j/2\rceil$ off the antipode and $N/2$ at the antipode. The pointwise bound uses the curvature at the same power. Integration bounds the curvature by the derivative increment and bounds signed sums by $3\omega/2$. Markov's inequality and Fatou give the two measure assertions for a fixed pair and each specified sequence. |
| DR3(i)–(iv) | **Accepted, using repaired DR0(i)** | (P), even $n\ge4$ for the profiles and the stated ranges for (10)–(11). Checked ⟨1⟩1–6. One designated erased edge suffices for the repetition identity even with other zero powers. Integrating the signed mixed derivative first in $v$ gives the difference between the uniform and clipped derivatives. Integrating in $z$ cancels both copies of $P_{n,m}(0)$. The plateau has at least half the edges. Its factor $4$ multiplies the one-dimensional integral bound in (A) or the pair area $8\delta(j,k)^2/n^2$ in (B), giving all three constants. Fekete on even sizes and convexity give the finite lower and upper estimates with denominator $n-2$. |
| DR3(v) | **Accepted after repair F3** | A common positive self-turned face $F=A=B$, every integer $b\ge1$, $n\ge2$. Checked ⟨1⟩7 / ⟨2⟩1–4 with Addition B. The palindromic rows give strict positivity. The exact tiling gives the factor $b$ in the top and $b^2$ in the bulk. Four subdiamonds give the open two-cell word after swapping the two positive sandwich factors. |
| DR4 | **Accepted, using repaired DR0(i), with F4** | Every nontrivial category, the doubled strand and the conjugate-turn face taken from PR158 T. Checked ⟨1⟩1–5, including each substep of ⟨1⟩2, with Addition C. The binomial sum gives $256d^2\eta$ as a bulk upper bound. The even-size top from T and monotonicity give (13). The floor is at least half its argument in the asserted range, and $e^\omega\le d/\eta+1+2d$ gives the stated growth requirement with the category and strand fixed. |

## Findings and repairs

- **F1 · gap · DR0 ⟨1⟩1 / ⟨2⟩2–3 and input (I1).** The displayed turn of PR155.0 for $\bar u=u$ is the inverse of the displayed turn in A24 §1. The equality of the coupons here is a consequence of (P). PR155.0 states a positive constant-column result, so the geometry and the use of variable Hermitian columns need to be identified separately. Insert Addition A. Use the same recut to define the across layer on one cell, where its sole coupon is wrapped.
- **F2 · minor · DR2(v), ⟨1⟩5–6 and guide.** Specify $0<|I|<\infty$. In the proof of (7), the count comparison uses $c(j)>0$. For $c(j)\le0$, (7) follows from $\Gamma\ge0$. This is already implicit in the cited odd signs. In the guide specify even $N\ge4$ and finite $m$. The $1/j$ bound with a size- and time-independent coefficient is an integral upper bound on the signed response. A pointwise upper bound still holds with the curvature at the prescribed power. DR1 already bounds the absolute finite-time strong-defect integral by $\omega$, with no distance decay.
- **F3 · gap · DR3 ⟨1⟩7 / ⟨2⟩2 and output (v).** Specify $f$ and $a_n$ for the original uniform face $A=B=F$ in this part. The given lattice periods establish a partition of the vertices. The missing identification in the proof is how each square boundary becomes an ordered bundle of strands and how a bundle crossing the seam is recut. Insert Addition B.
- **F4 · minor · DR4 ⟨1⟩2 / ⟨2⟩1–4 and guide.** Use “lower left to upper left and lower right to upper right” for the through pairing. Specify the connected degree-four **multigraph**, since the small tori can have parallel edges. Cite the parallel-curve argument in A47.2 and the evaluation by signed unitary recuts in A47.3, using the diagram proof for the symmetric strand $u$. Addition C makes these checks explicit. In the guide say that the estimate applies to the positive perturbations of the face of PR158 T. The perturbing term is fixed by the turn, so $S(F_\eta)-F_\eta=S(F^\sharp)-F^\sharp\ne0$. PR158 T is used as an input with its original scope. Problem A for literal self-turn remains open.
- **F5 · wording · guide and provenance.** The guide's two-sided pressure estimate and its hypotheses agree with (11). The relation to PR10 should name its reflected-bond hypotheses as well as the linear generator. In the DR1 row distinguish the limiting nonnegative two-cut values from the finite-time signed integrands. Say explicitly that DR3(A) and (B) require common control functions or constants for the claimed uniform conclusion. The guide already labels Problem A open. Keep that status and make clear that its equivalence with a bound on $a_n$ concerns the same even sizes.

## Hypotheses, attribution and citations

The strict faces of Astra A1–A4 satisfy (P). The extended even and odd size ranges follow from the repaired all-size trace identity, positive moments at powers zero and one, and joint faithfulness. The edge count in A4 for its subset of even indices remains a consequence of the two-cut identity and $X_{N,j}\ge a_N$. The guide's stronger equivalence uses the full middle interval, including odd indices.

Opus R1 is recovered under (P). R2 already had a pointwise curvature bound at the antipode and an integrated bound with a uniform coefficient. DR2 extends the distances and adds signs, sums and measure conclusions. Opus R2 and T3(i) allowed a Hermitian turn without requiring $S(B)\ge0$. The edited (P) restricts that domain and proves Hermitian turning of every real power inside it. The edition retains the strict block case of T3(ii), with the bulk value per cell instead of per vertex. The source's optional conjugate-turn block extension is omitted. DR4 replaces R3's example and estimate using the PR158 T face. It does not carry over R3(i)'s exact identities for the discarded kernel gate. These scope changes should be recorded in the provenance table.

All relative links and heading anchors in the two pinned files resolve, as does the provenance link to the source check. A24.1 ⟨1⟩1–2 and PR20.1 ⟨1⟩4 / ⟨2⟩1 give (1). A1 items 1–3 give the recuts, and A52.1 ⟨1⟩1 and A60.1 (1) apply to the stated arbitrary coupons. In (I3) only the finite identity within A73.2 ⟨1⟩3 / ⟨2⟩2 is used, with its proof from L6 §2 item 1 as recorded in PR155.0 ⟨1⟩6. The PR10 T-B, PR158 S and T, and PR162 links support the comparisons within their stated scopes. The edition uses hierarchical steps and local QEDs. For strict adherence to the proof template, put the justification on a **Proof.** line at QED steps where it is currently appended to the label.

## Addition A, referee repair for DR0 ⟨1⟩1 / ⟨2⟩2–3

**Inputs.** (P), the symmetric cup $R$, (1), PR155.0 ⟨1⟩2–3, A1 items 1–3, A52.1 ⟨1⟩1 and A60.1 (1).

**Output.** Equation (2) holds for all $n,m\ge1$ and all $\beta\in\mathbb R^n$ with the Hermitian matrix and positivity assertions of DR0(i).

**⟨1⟩1.** The PR155.0 turn gives the same coupons here as $S$.

**Proof.** The PR155.0 formula for the rightward bend, with $\bar u=u$ and $\bar R=R$, is $S^{-1}$ by A24.1 ⟨1⟩1. For a self-adjoint $C$ whose $S(C)$ is Hermitian, (1) gives $S^{-1}(C)=S(C)$ and $S^2(C)=C$. Apply this to $A,B$. The product-reversing transpose fixes $B^s$ by real spectral calculus, so $S^{-1}(B^s)=S(B^s)$ and both are Hermitian. The operators $S(A)$, $S(B^0)=RR^*$ and $S(B)$ are positive.

**⟨1⟩2.** The forward reading of the variable-column diagram has weighted trace $Z_{n,m}(\beta)$.

**Proof.** In the coordinates of PR155.0 ⟨1⟩2 put $A$ at every even vertex and $B^{\beta_j}$ throughout odd column $j$. Recut from the even matching to the odd matching by moving the first strand to last with $L_u$. On the odd matching the across layer is postcomposition with the ordered tensor product of the respective $B^{\beta_j}$, including the wrapped coupon. The next recut is $L_u^{-1}$. These are unitary inverse cut changes in every puncture by A1 items 1–3. They have zero net cut displacement, including at $n=1$. The rows thus give the two layers in $T_n(\beta)$. Cyclicity combines the $A_{\rm tot}^{1/2}$ halves and gives each forward trace.

**⟨1⟩3.** The turned reading has the asserted cyclic product.

**Proof.** PR155.0 ⟨1⟩3 / ⟨2⟩1–3 computes each individual coupon and each cut passage. These operations are independent of coupon positivity and of the values in other columns. The even column is therefore the positive layer $\mathsf A$ of $S(A)^{\otimes m}$. Odd column $j$ is the layer $\mathsf B(\beta_j)$ of $S(B^{\beta_j})^{\otimes m}$, conjugated by the single unitary cut change on the turned word. Each adjacent recut is inverse to the preceding cut change, including at $m=1$. The period factors are $\mathsf B(\beta_j)\mathsf A$ in chronological order. By A60.1 (1) the forward weighted trace of ⟨1⟩2 equals the turned **unit** trace. Split each repeated $\mathsf A$ into identical positive square roots and use cyclicity to obtain the trace of the product of $R_m(\beta_j)=\mathsf A^{1/2}\mathsf B(\beta_j)\mathsf A^{1/2}$. Reversing the enumerated product complex conjugates its trace because the factors are Hermitian, and that trace is real by the forward reading. Thus (2) uses the declared cyclic order.

**⟨1⟩4. QED.**

**Proof.** Steps ⟨1⟩1–3 give the equality and all size assertions. Smoothness follows from $B^s=\exp(s\log B)$ and linearity of the turn. Positivity of $S(B^s)$ makes the tensor-product layer positive and then makes its sandwich positive.

## Addition B, referee repair for DR3 ⟨1⟩7 / ⟨2⟩2

**Inputs.** Uniform $A=B=F>0$ with $S(F)=F$, the diamond $G_b$ of DR3(v) with its nested cup, the checkerboard of PR155.0 ⟨1⟩2, A1 items 1–3 and A52.1 ⟨1⟩1.

**Output.** $Z^{(b)}_{n,m}(\mathbf1)=Z_{nb,mb}(\mathbf1)$ for integers $b,n,m\ge1$.

**⟨1⟩1.** The fine graph partitions into diamonds and their connecting bundles.

**Proof.** In the coordinates $p=(i+j)/2$, $q=(j-i)/2$, the two directed edges from a site are $(1,0)$ and $(0,1)$, since fine time is $j=p+q$. Tile by the sets $b(P,Q)+\{0,\ldots,b-1\}^2$ indexed by $(P,Q)\in\mathbb Z^2$. The directed internal network of each square is the diamond $G_b$. Exactly $b$ consecutive parallel edges leave each outgoing side, with the transverse fine order given by the index along that side. They enter the corresponding side of the neighbouring square in the same tensor order. The quotient periods $(nb,-nb)$ and $(mb,mb)$ preserve this entire construction, including edge order. The coarse directed graph on $(P,Q)$ has the two unit steps and quotient periods $(n,-n),(m,m)$. Changing back to checkerboard coordinates gives $(2n,0),(0,2m)$.

**⟨1⟩2.** Replacing each diamond by its coupon gives the coarse trace in every puncture.

**Proof.** Take small disk neighbourhoods of the diamonds and thin strips along the ordered connecting bundles from ⟨1⟩1. The incoming and outgoing side bundles give the two $u^b$ factors of each diamond coupon. The replacement by $G_b$ is planar composition inside its disk. Passing a spatial cut through an entire bundle of $b$ strands uses $L_{u^b}$, the composite of the $b$ fine bends by A1 item 3 with the nested cup. The reverse passage uses its inverse. Therefore the replacement preserves the annular action through the seam as well as the interiors. It is valid at period one because distinct edges and bundle orders are inherited from the quotient of the lifted grid. Apply A52.1 ⟨1⟩1 with the directions of the cycles fixed.

**⟨1⟩3. QED.**

**Proof.** Take the same weighted sum of the forward traces in ⟨1⟩2. Taking the time limit by DR0(ii) then gives $\Lambda^{(b)}_n=b\Lambda_{nb}$, so DR1(i) gives $f_b(1)=b^2f$.

## Addition C, referee check of DR4 ⟨1⟩2

**Inputs.** The $F_\eta$ expansion in DR4, PR155.0 ⟨1⟩2, A1 items 1–3, A52.1 ⟨1⟩1, A60.1 (1), (I3), and the elementary torus curve classification used in [A47 §2](../../../torus-words.md#2-the-remaining-graph). Use the signed recut calculation of [A47.3 ⟨1⟩1 / ⟨2⟩1–2](../../../torus-words.md#3-the-winding-estimate) at the level of diagrams, with the symmetric cup of $u$.

**Output.** The configuration estimate of DR4 ⟨1⟩2 holds for all $n,m\ge1$.

**⟨1⟩1.** With defect set $S$, the number of admissible coloured smoothings is at most $2\cdot 2^{7|S|}$.

**Proof.** The checkerboard is the quotient of the connected square grid in the $(p,q)$ coordinates of Addition B. Its edges are still distinct at period one by PR155.0 ⟨1⟩2. Insert the orthogonal copy projections and use $\iota_c^*\iota_{c'}=\delta_{cc'}1_u$. Away from $S$, all four colours agree and fix the pairing. In $S$, the through pairing identifies the colours on each vertical pair, and the cup-cap pairing identifies the two lower colours and the two upper colours separately. There is one term per admissible colouring and choice of those pairings, each with coefficient $\eta^{|S|}$. For nonempty $S$, each component off $S$ touches $S$, so at most $4|S|$ component colours and $2|S|$ colours on edges internal to $S$ determine the colours. There are at most $2^{|S|}$ pairing choices. For empty $S$ the graph is connected, giving the two constant patterns.

**⟨1⟩2.** The number of contractible curves is at most $2|S|$.

**Proof.** Smooth the two pairings in disjoint small vertex disks. A curve avoiding $S$ keeps its colour. In the through pairing it proceeds monotonically in fine time, alternating between two adjacent columns on the lift. In the cup-cap pairing it proceeds monotonically in space, alternating between adjacent rows. After one period of the relevant coordinate the lifted path returns modulo the periods, with nonzero winding. Each contractible curve therefore visits $S$ and each vertex there accounts for at most two such curves. These arguments use lifted paths, including when two edges have the same endpoints on the quotient.

**⟨1⟩3.** The absolute weighted evaluation is at most $d^{2|S|+2n+2m}$.

**Proof.** Remove disk circles from the inside out. A52.1 ⟨1⟩1 allows the cuts to avoid each disk during the removal, and the zigzags with $R^*R=d$ give $d$ per circle. The remaining $k$ disjoint essential simple curves have one primitive slope up to sign by the torus curve classification. The empty remainder has weighted value one by A60.1 (1). For a nonempty remainder with temporal winding $\alpha\ne0$, orient the curves with positive temporal winding using the symmetric self-duality, then straighten them to parallel monotone representatives. As in the signed recut argument of A47.3, the trace in puncture $p$ is the trace of a product of the actual unitary seam bends and inverse bends on $\operatorname{Hom}(a_p,u^{k|\alpha|})$. This accounts for every spatial winding and retains any full turns. A regular horizontal slice in the original diagram crosses $2n$ edges and meets each essential curve at least $|\alpha|$ times by algebraic intersection. Hence (I3) bounds the weighted absolute trace by $d^{k|\alpha|}\le d^{2n}$. For zero temporal winding, the primitive space winding has modulus one. In the turned reading all $k$ curves can be straightened to vertical circles, so A60.1 (1) gives the weighted value $\dim\operatorname{Hom}(1,u^k)\le d^k$. An original vertical slice crosses $2m$ edges, giving $k\le2m$. Combine these estimates with ⟨1⟩2.

**⟨1⟩4. QED.**

**Proof.** Sum the bounds of ⟨1⟩1 and ⟨1⟩3 with the weight $\eta^{|S|}$ over the subsets of the $2nm$ vertices. This gives $2d^{2n+2m}(1+128d^2\eta)^{2nm}$.

The three frozen sources were compared for scope and attribution. This verdict does not review T1–T2 or the discarded example of R3 as standalone results. It does not verify DR3(A) or (B) for a family of faces, a uniform decay bound for strong defects on strict faces, or any of the fixed-point, heat, vacuum or marked propagation conditions. All checks were analytic.

**gpt-6.2-sol, independent referee, 23 December 2026**

Signed for proof SHA-256 `4cbeb397809cb213f7adb98cca70436e1b92b0ac9148b88744a7f0f1a2c665f5` and guide SHA-256 `f081e389ecc99b2aebfa60d91f2ea0afac96c9e184ebe5a792b789492495bf9c` only.
