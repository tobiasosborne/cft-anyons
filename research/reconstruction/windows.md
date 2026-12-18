# Can a test on vanishing windows control every proper arc?

*18 December 2026. PR11 (W1–W3), by GPT-6.3 Astra. [Review](../reviews/reconstruction/windows-review.md) · [Proof guide](README.md).*

For the bonds of [the pressure note](pressure.md) the only local failure that can escape vacuum preparation is a readable phase label. Such a label would be visible in arbitrarily short windows. Reflection lets us compare lengths by interpolation of positive powers, without solving for the dependence of the thermodynamic functions on circumference.

## 1. A quantitative change of circumference

**Inputs.** Use [T-A to T-C](pressure.md) with (R) and the two strict tests (4) there. Use all sufficiently large even numbers of whole cells. Use time units $D_{z,n}=n(\Lambda_n-L_{z,n})$ and the bulk constant $f$ of T-B, with $L$ the positive-sign sum defining the heat. Let $n$ be the target length and $m=20n$ the source length. Keep one segment of cells and one word $0\le A\le1$ on it fixed on the two rings. The segment may depend on $n$, with at most $\alpha n$ cells for a fixed $0<\alpha<1$. Use an arbitrary position in a common chart, with the same order of sites. Let $T=yn$ with $y>0$ fixed. Denote the normalised-with-respect-to-bulk functionals by
$$
      f_z^l(A)=e^{-Tf l}\operatorname{Tr}\big(e^{T L_{z,l}}\pi_{z,l}(A)\big),
                    \qquad g^l(A)=C f^l(A).
$$
Use the spatial reading of [A52.1](../turned-ring.md) and its reflection of a coupon $A^{\rm r}=(A^*)^\vee$ with the symmetric duality of the strand. Use disjoint padding when inserting both a coupon and its reflection.

**Output W1.** There are $c>0$ and $C_0<\infty$ independent of $n,A,z$, with the other inputs fixed, such that
$$
                 f_z^n(A)\le C_0 \big(f_1^m(A)\big)^c .             \tag{1}
$$
In particular a bounded word operator whose full output vanishes on all fixed energy bands on the large unit ring also has this property on the smaller joint ring. The same holds for the adjoint tested separately.

**⟨1⟩1.** The empty bulk-normalised traces stay bounded uniformly for even $l$ with $l/n$ in a fixed compact subinterval of $(0,\infty)$. The same bound up to a constant holds on all insertions of norm at most one.

**Proof.** Write $f_z^l(1)=e^{T(\Lambda_l-fl)}Z_{z,l}(T/l)$. Apply T-B (3) and T-C (5) with monotonicity at larger times. A contraction costs at most one in the trace against a positive matrix, and the change of reading is a fixed finite matrix.

**⟨1⟩2.** Fix $\alpha<a<1$ and let $k$ be an even integer with $k/n\to a$. At each fixed $n$ and sufficiently fine time mesh there are matrices $S_w=S_w^*$ and $V_w$ in the turned punctures, independent of the total length outside the padded segment, with the following limits as the mesh is removed:
$$
 \begin{split}
 \operatorname{Tr} S_w^l&\to g_w^l(1),\\
 \operatorname{Tr} S_w^{n-k} V_w&\to g_w^n(A),\\
 \operatorname{Tr} V_w^*V_w&\to g_w^{2k}(A\otimes A^{\rm r}),\\
 \operatorname{Tr} S_w^{m-2k} V_w^*V_w&\to g_w^m(A\otimes A^{\rm r}).
 \end{split}                                                         \tag{2}
$$
In the last two lines the notation denotes the two padded mirror segments in the order obtained by gluing.

> **⟨2⟩1.** The unmarked columns have matrix $S_w=e^{-Tf}R_w(1)$ from T-A. The $k$ columns containing the insertion have a single turned matrix $V_w$ with factor $e^{-Tfk}$.
>
> **Proof.** In the checkerboard of T-A step 2 put the word at a fixed time cut between the same two alternate rows. The original columns at internal pairs and the columns at boundary pairs each have a fixed parity. Take spatial cuts through the positive internal-pair layers, splitting each of those layers with the same square root. Place the whole word strictly between two such cuts $k$ periods apart. The fixed positive padding available for large $n$ allows the two end cuts to miss its incident legs. The seam in the new transverse circle can be chosen away from the single insertion row. Composition of consecutive bands is matrix composition by A52.1 steps 1–2. The empty and one-insertion limits are the Trotter limits at fixed $n,l,T$ in T-A, including a bounded operator on the chosen time cut.
>
> **⟨2⟩2.** Reflecting this band in the turned time direction and gluing to the original gives the last two traces in (2).
>
> **Proof.** The turned layers and both split end layers are self-adjoint by (R). Reversing the column order preserves the two alternating parities about an internal-pair column. Adjacent half layers multiply back to the full internal-pair layer. By the adjoint rule of A52.1 step 1 the inserted coupon is reflected in the original spatial direction at unchanged time, giving the adjoint transpose in reversed order, as in [A52.2 step 3](../turned-ring.md). Reflection about the split internal-pair column sends whole cells to whole cells, with the same real self-duality. Both original insertions are therefore at the same time and on disjoint supports. Add either zero or $m-2k$ empty periods in the outside gap and take the fixed-size Trotter limit. The orientation of the first band can be fixed by reading the forward strip first.
>
> **⟨2⟩QED.** The factors for bulk normalisation multiply with the widths. The same matrices apply to all four displayed traces at the same mesh.

**⟨1⟩3.** For $\theta=(n-k)/(m-2k)\in(0,1)$ the following finite estimate holds:
$$
 |\operatorname{Tr} S_w^{n-k}V_w|^2
  \le \operatorname{Tr} S_w^{n-k}\,
         (\operatorname{Tr}V_w^*V_w)^{1-\theta}
         (\operatorname{Tr} S_w^{m-2k} V_w^*V_w)^\theta .             \tag{3}
$$

**Proof.** The two powers of the Hermitian matrix are even. Cauchy–Schwarz against the positive trace with weight $|S_w|^{n-k}$ gives the first factor and $\operatorname{Tr}|S_w|^{n-k}V_w^*V_w$. In the eigenbasis of $S_w$ apply scalar Hölder to this last sum with the nonnegative diagonal weights of $V_w^*V_w$. No positivity of the inserted matrix is needed.

**⟨1⟩4.** In the mesh limit the final trace on the right of (3) is at most $(\mathcal D/d_w) f_1^m(A)$.

**Proof.** Every label's trace is nonnegative by (2). The inverse-turn unit row sums them with strictly positive weights $d_w/\mathcal D$ to give $f_1^m(A\otimes A^{\rm r})$. Since $0\le A^{\rm r}\le1$ and the two supports are disjoint, this last expression is at most $f_1^m(A)$.

**⟨1⟩QED.** Use step 1 on the other two right factors of (3), take the limits (2) and apply step 4. Since $\theta\to(1-a)/(20-2a)>0$, one may take any smaller positive exponent than half this limit in (1), changing the constant for values above one. Apply $C^{-1}$ and sum. In either direction of the last assertion concerning heat versus bounded bands, use the spectral theorem at the fixed times $y/20,y$ and uniform tails from T-C (5) at half these times. For operator outputs take the inserted word to be the square divided by the squared norm bound.

## 2. Passing operations from a shorter angular arc

**Inputs.** Keep §1. On a given joint heat and local extraction at $n$ take a further simultaneous extraction at $20n$. Existence of the inner nets and ordered heat uses T-C (5) and [L83.2–3](../local-time-limit.md). Use one unit copy on the larger ring, and either the unit copy or the joint sum on the smaller. These extractions are taken without assuming the vacuum criterion. Write $M_0(I/20)$ for the source unit net and $M(I)$ for the chosen target net. The notation $I/20$ means the rescaled subinterval about one common origin. Align actual segments of cells about that origin, rounding with fixed positive clearance. Use a single proper chart with this convention on its subarcs. The local algebras of a single sector are also obtained by restricting the joint inner net, by the zero extension of finite block contractions and the argument of [D1 step 1, substep 2](inclusion.md). Only the ordered comparisons and the weak and implemented descriptions of L83.3 are needed for this restriction. Alternatively one may extract the unit nets separately.

**Output W2.** After a further common selection, for every subarc $I$ in the chart there is a compatible normal unital onto homomorphism
$$
              \Phi:M_0(I/20)\longrightarrow M(I)
$$
sending the limit of common words to the limit of those same words. Local time is intertwined for sufficiently short times in a larger chart, with a factor $20$ on the target time. Every stationary projection in a compactly contained target subarc has a stationary projection lift in any slightly larger source subarc. No global identification of the vacua or injectivity of $\Phi$ is required.

**⟨1⟩1.** On uniformly bounded coupons with common support and positive clearance, a difference small on the source in the thermal norm for the operator and its adjoint is uniformly small on the target in that norm.

**Proof.** Use the two traces in W1 on the squared difference and its adjoint square, at fixed $y$. The factors for changing from the bulk to the common ground subtraction are uniformly bounded above and below by T-B (3). On bounded sequences of implementing operators the two thermal norms converge to the corresponding strong-star determining norms on the physical spaces, by the uniform heat tails and faithfulness of the limiting heats, as in [A62.1 step 1](../local-resizing.md).

**⟨1⟩2.** If the words implement a source action with adjoint convergence and have a weak target limit then they implement that target action with adjoint convergence.

**Proof.** Use short real-time averages at a fixed width in source units and restrict the dynamics to a common slightly larger segment. These restricted operations are identical words on both rings, since the interactions are fixed and the common scalars drop out. The target width is $20$ times the source width. [L60 §3](../thermal-probes.md) and L83.2 give full-output convergence on both sides at every sufficiently small fixed width. Choose widths decreasing to zero after the size limit by a diagonal selection as in A62.1 step 2. The difference of the original and the averaged representatives vanishes in the source thermal norm. Step 1 transfers this to the target. Heat truncation on each fixed energy coordinate gives the claimed full output convergence.

**⟨1⟩3.** A common selection gives the stated normal maps and their range.

> **⟨2⟩1.** First work on a fixed segment with slightly more space available on both sides. The source implementable algebra for this segment is a von Neumann algebra by [L78.3](../local-reconstruction.md). Take a countable dense set in its unit ball for the two-sided thermal norm and bounded representatives of norm at most two.
>
> **Proof.** Strong-star on a bounded ball embeds into a countable product of separable Hilbert spaces, by action on a basis in both directions. The representative bound follows by decomposing contractions into real parts of unitaries and using L78.1. The source finite word lifts are faithful here since the complementary word contains all simples for large sizes. Extract their weak target limits. Step 2 gives full convergence, and the uniform continuity in step 1 extends the map to the ball. Any given bounded implementing sequence has this image by comparison with the dense list, using step 1 for the differences. Apply the same reasoning on rescaled balls. Products, adjoints and the unit are preserved by full implementation. Strong-star continuity on balls gives normality by increasing suprema of projections.
>
> **⟨2⟩2.** On each inner arc the map carries the source algebra onto the chosen target algebra.
>
> **Proof.** A source inner generator has a common representative by the first substep, so its image is in the target by L83.3. Conversely take any bounded common words with weak limits on the two sides. At fixed small width the averaged words implement both averages. The image of the source average is the target average by ⟨2⟩1. Normality or strong-star continuity lets the width decrease to zero, identifying the two weak limits under the map. Every target inner generator has bounded word representatives, lifted by zero on unrepresented blocks. Extract a weak source limit. The same argument applies also on further subsequences because the estimates in step 1 and the images on the dense lists persist. The image is weakly closed by normality, as detailed in A62.2 step 4.
>
> **⟨2⟩QED.** Apply these substeps on a countable exhaustion with slightly enlarged segments, and use inner generation. On overlaps the two maps agree by the same implementing representatives. For short time translates within a larger segment, use the common restricted evolution at those times in place of its average and apply L83.2. This gives the asserted time comparison. These steps use the mechanism of A62.1–2 with W1 in place of its model-specific estimate.

**⟨1⟩4.** Let $P$ be stationary in $M(I)$ with $I\Subset J$ still inside the chart. It has a stationary lift in $M_0(J/20)$.

> **⟨2⟩1.** The join $Q$ of all source projections from arcs compactly inside $J/20$ whose images are bounded above by $P$ has $\Phi(Q)=P$.
>
> **Proof.** Lift $P$ first to a self-adjoint in $M_0(I/20)$ by surjectivity and take its spectral projection above $1/2$. This works by normality. The image of the join is the join of the images, by normality and preservation of finite joins.
>
> **⟨2⟩QED.** Each generating projection of $Q$ is carried by short time translates to another projection from the same collection by step 3 and stationarity of $P$. Thus the translated range stays inside $QH_1^{(0)}$ for a neighbourhood of zero, where $H_1^{(0)}$ denotes the source unit space. Positive-energy continuation of each matrix entry against the orthogonal complement gives the same inclusion for all real times by [A63.1 step 2](../vacuum-motion.md). Take closed spans and both signs. The join is stationary.

**⟨1⟩QED.** Steps 1–4 give the assertion. This proof lifts a stationary projection by its order interval, allowing a kernel. No comparison at a changing ratio is used.

## 3. The vanishing-window test

**Inputs.** Keep T-A through T-C and test the **unit puncture only**. At one fixed $b>0$ denote its normalised heat by $\omega_{n,b}$ and the ground state by $\omega_{n,\infty}$. For a segment $J$ take the full word algebra. Consider
$$
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
       \sup_{\substack{|J|\le\epsilon n\\0\le A\le1,\ A\in\operatorname{End}(Y^{|J|})}}
       |\omega_{n,b}(A)-\omega_{n,\infty}(A)|=0 .                     \tag{S}
$$
Lengths $|J|$ in this display count cells. Equivalently require this along every sequence with $|J|/n\to0$, allowing unbounded cell counts. Probability differences test half the norm difference of the two states restricted to that algebra.

**Output W3.** Under the stated hypotheses (S) is equivalent to the full joint test (V) of [V2–V4](vacuum.md) on every fixed proper arc. In the sufficient direction one may instead impose (S) on all closed-height measurements with their ordinary closed-height thermal and vacuum states, if more convenient. The latter is a sufficient variant.

**⟨1⟩1.** On any of the unit heat and local extractions a stationary projection localised in an arc of length less than $1/10$ turn is invariant under the spatial lift of [A58 §2](../spatial-lift.md).

**Proof.** This lift is available on a further extraction preserving the inner net by L83.3, using only the translation symmetry and finite energy multiplicities. On each finite energy eigenspace the projection and its translates are finite matrices, and their commutator is real analytic in the shift. It vanishes on an open interval where the two arcs are disjoint, hence everywhere. The translated projections commute pairwise. Since unequal commuting projections have norm distance one and the translations are norm continuous on each finite-dimensional block, they are constant there. Sum over the energy blocks as in [A59.1 step 2](../arc-response.md).

**⟨1⟩2.** Every such stationary projection $P$ belongs to the unit global commutant.

> **⟨2⟩1.** On any source unit ring limit a stationary projection in a short arc commutes with the algebra of every arc short enough to move a positive distance away from it.
>
> **Proof.** Use the spatial lift on the source. For each fixed pair of eigenvectors, the commutator of the projection with a translated bounded operator has entries that are finite sums of exponentials in the shift. The projection preserves both finite energy blocks, and the spatial action preserves them too. Locality makes this function vanish on an open interval, hence at zero.
>
> **⟨2⟩2.** $P$ commutes with the unit algebra in an arbitrary proper arc $I$.
>
> **Proof.** By step 1 move the localisation of $P$ to have the same midpoint as $I$, without changing $P$. Both closures fit in a common proper enlarged chart. Use W2 there with the unit target. Lift $P$ to a stationary projection on the long ring in this divided-by-twenty chart. It commutes with the source algebra of $I/20$ by ⟨2⟩1. Use surjectivity of W2 on $I$.
>
> **⟨2⟩QED.** The conclusion concerns already fixed inner algebras. The further selection for each $I$ does not change them by the two inclusions in L83.3 (5). Use ⟨2⟩2 for each $I$.

**⟨1⟩3.** If (S) holds, every such stationary projection is zero or one.

> **⟨2⟩1.** The projection belongs to every unit arc, with positive contractive finite word representatives on any slightly larger arc.
>
> **Proof.** On the unit puncture, the finite commutant of the word algebra on a segment is exactly the word algebra on its complement, by [A54.2 steps 1–2](../arc-fields.md) with $p=1$. Step 2 and L78.3 (4) applied on the unit comparison put $P$ in the implementation algebra on any prescribed short arc, by testing the complementary segment slightly inside its own enlargement as in [A66.1 step 2](../arc-cyclicity.md). In detail choose $I_0\Subset I_1$ inside the prescribed short arc. All weak cluster limits of the finite complements of $I_0$ lie in a larger proper unit arc containing the closed complement of $I_0$. Thus $P$ commutes with them and has representatives on $I_0$, hence belongs to $I_1$. Implement $2P-1$ by unitaries there using L78.1. Take real parts and apply $x\mapsto(1+x)/2$. Lift through any missing word blocks by zero.
>
> **⟨2⟩QED.** The unit ground is simple. If the projection is nontrivial, replace it by its complement if necessary so that it kills the ground. Its thermal probability on the unit limit is strictly positive by faithfulness of the heat. For every fixed arbitrarily small arc the representatives in ⟨2⟩1 have ground probabilities tending to zero and thermal probabilities tending to that same positive number by the trace tails of T-C. This contradicts (S). For the variant, the closed ground is the same unit ground by T-C and L3. The closed heat numerator of a positive word dominates the unit numerator, and the full closed partition sum is uniformly bounded by T-C with finite multiplicities. The same contradiction follows.

**⟨1⟩4.** On any target joint extraction every stationary projection in a proper arc is zero or one.

**Proof.** Enlarge the arc slightly within a proper chart, lift by W2 step 4 to the source unit net and use step 3. The source length is $20n$, so (S) applies there. Its divided chart is shorter than $1/10$. The map is unital.

**⟨1⟩5.** Equation (S) implies (V).

> **⟨2⟩1.** No nonzero positive element in an inner target joint arc kills the vacuum.
>
> **Proof.** Otherwise take its support projection. In a slightly larger proper arc take the join of all projections in compactly contained subarcs killing the vacuum. This nonzero projection still kills the vacuum. It is stationary by the short-time propagation and positive-energy continuation argument of W2 step 4, since time fixes the vacuum. This contradicts step 4.
>
> **⟨2⟩QED.** A violation of V2 statement 1 yields bounded positive words, a fixed band and a subsequence with a nonvanishing band compression but vanishing ground probability. Take the joint local and heat extraction and a further weak cluster limit. The bounded band lies in a fixed finite set of ordered coordinates by T-C (5), and missing coordinates eventually leave that band. Its nonvanishing therefore gives a nonzero positive element in a slightly larger arc, by L83.3 (5), killing the vacuum. Apply ⟨2⟩1. Use V2 with the smaller-time trace bound of T-C.

**⟨1⟩6.** Conversely (V) forces (S).

**Proof.** Otherwise take offending effects with shrinking supports and a common positive difference along a subsequence. By translation invariance centre their supports at one limiting point. Make the joint extraction of V4–V5 and the spatial choice of [G2](puncture.md). A weak cluster point on the unit space commutes with every arc avoiding that point, by disjointness and the strong implementations of the inner generators on the exterior. G2 makes it scalar. Positive-time trace convergence and convergence on the vacuum therefore give equal probabilities, a contradiction.

**⟨1⟩QED.** Steps 1–5 give sufficiency, including the closed variant. Step 6 proves necessity for the unit test. The step from shrinking windows to fixed arcs does not assume a power rate, nor does it identify vacua by keeping cells unchanged at different circumferences.

**Scope.** This argument requires the reflected-insertion comparison of §1, a fixed interaction, and the schedule of sufficiently large even rings, including the longer source rings. It does not derive (S) from the absence of a classical order parameter. A measurement can depend on all internal quantum coherences of a segment of $o(n)$ cells.
