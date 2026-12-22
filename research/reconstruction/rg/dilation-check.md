# Does the signed test fix a cylinder, and which marks does it compare?

**PR132 · Proposal · 22 December 2026.** Historical same-model check by GPT-6.3 Astra of PR131 §§1–8, with proposed extensions. [PR133 §1](synthesis-check.md#1-what-one-temperature-fixes) compares the signed and overlap tests. The findings and all new arguments await a different-model review. The [PR131 submission](dilation.md) has SHA-256 `83d013c20841cc00589718f864d34de5971511c52c2684e0ea68858e8281f839`. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Verdict.** DIL1, DIL1a, DIL2, DIL3, DIL3a and DIL4 survive the checks below. DIL7a survives, including the sign and factor of the global dimension, the precise generating criterion, and the shorter route to infinite rank. DIL7's optional finite-rank classification and the spectral example DIL8 survive. DIL5–6b survive with the chart, path, collar and sampling qualifications below. None of the proposed scale constructions is assumed in this verdict. I have no counterexample to the fixed-point implication. I have no proof that every reflected bond passing the two spectral hypotheses has a fixed limit.

**Additions.** Sections B–C below give a stronger comparison for nearly equal circumferences. It includes the joint word system, physical heights and common charged coupons on a cut line without PR1 preparation. In particular preparation can be dropped from the corresponding DIL6b extension when the grid already compares both systems. D2 in §D reduces the signed test to the physical unit. Section E gives a scalar test and §F connects it to lower bounds on the generator. These are additions to the pinned proof.

## A. Audit by step

**A1. Spectral inputs.** [PR10 T-A, T-B, T-C](../pressure.md) uses the sign $L=-\sum h_j$ and width $T=bn$. Use a nontrivial unitary fusion category, symmetric self-duality, the specific (R) of T-A, $Y=u u$ with generation and unit inclusion, and every sufficiently large even number of whole cells. The ground energy of the ordinary Hamiltonian is $-\Lambda_n$. The unit first column and first row of the transform and its inverse are $\mathbf d/\mathcal D$, with $\mathcal D=\sum_i d_i^2$ in the input category. On the centre $\sum_z d_z^2=\mathcal D^2$ by [L3 §2](../../tube-paths.md). Use one copy per simple in the joint heat. Weight $d_z$ appears in $W_n$ only. The first strict test of PR10 (4) gives (G) and (H) by T-C step 1. Conversely (G),(H) force this test at some sufficiently large fixed aspect by the excited tail estimate in DIL1 step 2. Hence one strict ratio can serve as the complete extra spectral premise. No second ratio, trial hypothesis or preparation enters DIL1 or DIL7a.

* DIL1 ⟨1⟩1–2. T-A gives $W_n\le \mathcal D^2 Z_{1,n}$ and T-C step 2 needs just the one upper bound from step 1. At each $T$ extract the **absolute** spatial eigenvalues before passing to the scaling limit. The bound by the controlling power applies to every larger power, with strict inequality of exponents for summability. The threshold is chosen once. The $T$ dependence of the constant is harmless in this step. Taking the largest unit root after the mesh limit gives $\log r_{1,1}(T)-fT=u(T)$ and hence the factor $\mathcal D$ in (4). The positive lower bound on $a_n$ uses a single large fixed $b$, and the positive joint energy uses a single small fixed $b$ followed by a fixed cutoff. No label assignment follows at this point.
* DIL1 ⟨1⟩3. The nearest multiple of four makes $m_j/2$ even. The half-power sum controls the tails even at the first power. For each fixed $l$ the limiting upper bound on the grid is independent of $l$, using $m_j u(T_j)\to0$. The integer counts are nonincreasing by taking $j$ before $l$. A grid with more than $2\lceil C_0\rceil$ entries forces the required triple. In the determinant the two subtraction scalars multiply to $\mathcal D^{-2}\exp(2ba_{lm_j})$. The zero and one excitation in $[g,B]$ give a strictly positive constant times $l^{-2}$. The pair need not persist as the same eigenvectors. Exponential convergence with fixed grid points and this lower bound are incompatible.
* DIL1 ⟨1⟩4–QED. The secant argument needs a slightly larger compact rectangle and works on the even mesh. The cell spacing of the interpolant at parameter $N$ is $2/N$. Taking $T\to\infty$ at fixed sizes recovers convexity of $\Lambda_n$ from the logarithm of the unit spatial trace. Mesh exponents tending to $x/3$ control the tails of the spatial heat at $x$. These arguments retain ordinary integer multiplicities on both axes with a common limiting function. They allow separate coordinate extractions at each argument. At fixed aspect the two adjacent comparison points have times $b$ and $b(1+2/n)$ in the $N=n$ chart. This gives the claimed summable error after an additional $1/n$ sampling weight.
* DIL1a ⟨1⟩1–QED. After cancellation of $f$, $L_n^\circ/n=w_l+l(w_l-w_n)/(n-l)$. The upper bound from the secant to $u$ nearest $l/2$ is $lK/[u(l-u)]$. At $T=bl$ the exponent in the power estimate is $bl(q\Lambda_l-\Lambda_n)=b\theta L_n^\circ$ and the scalar is $\mathcal D^{1-q}$. The low-count contribution must retain $1-e^{-b\theta E_n}$. With that factor the induction and the uniform positive cutoff slack work. The converse uses only (H) and T-A for bounded cutoffs. The use of DIL1 step 1 can be restricted accordingly.

**A2. Fixed spectra and sparse testing.**

* DIL2 ⟨1⟩1–3. The term $\log Z_{qn}-\log Z_n$ is **added** to $b\Delta_{n,q}$ in (10). The scalar excess of each bracket over the squared-root distance is $2r_k(y\log y-y+1)$ for $y=\sqrt{p_i/r_k}$, including a zero after extension. At a logarithmic window the block replacement costs $O_d(m^{-2})$ per term. The boundary harmonic sums are bounded independently of the endpoints. Square sampling needs only boundedness. Forward shifts by integers have bounded change of mass at each fixed shift. Using the window subsequence and recentering by $6^h$ makes every fixed negative shift available as well. If a size occurs repeatedly, use one coherent list of assigned outgoing edges **within each sampled window**. No inter-window identification of trials is required.
* DIL2 ⟨1⟩4–5. The common actual zero makes the largest eigenvalues of the two states the inverses of their unweighted partition sums. Their uniform lower bound follows from (H) **via** DIL1. Taking powers below one in (12) is legitimate because the half-time trace bound is on the original heats. The joint list is then fixed on a dense group and by continuity. The coefficient at each isolated exponent in any one label is a locally uniform limit of continuous functions, using the fixed joint tail. Integer-valued continuity on the connected half-line gives label constancy even with label-mixing trials.
* DIL2 ⟨1⟩6–QED. The spatial unit ratio tends to one since $d(x)=O(1/x)$ in the notation of that step. Two discrete spatial series at fixed positive times must agree at the first exponent and its multiplicity. At their first discrepancy the coefficient of the ratio minus one is a nonzero integer divided by the common leading integer. Multiplication of exponents by $\lambda$ costs no multiplicity factor. The coefficient at time $\sqrt 2$ would have to be irrational whenever the ratio at time one is nontrivial. Thus ground-normalised invariance fixes the area-removed subtraction as well. No common eigenvectors in $t$, simple spatial minimum, analyticity of $\nu$, or interchange of large circumference and lattice limits is required.
* DIL3 ⟨1⟩1–QED. Optimising the upper bound at $b=E^{-1/2}$ and using $b=A E^{-1/2}$ with $A^2>4C$ on the lower side works. The lower count is in the unit. Above the useful range, failure of the proposed cutoff to fit below $\delta n^2$ makes the trivial operator bound $O(n^2)$ sufficient. Equation (13) is for the ordered **joint** list only.
* DIL3a ⟨1⟩1–QED. Differences of decreasing weights multiply rank inequalities with the correct sign. Truncation costs at most the unnormalised tail in the logarithm, uniformly as $k\to\infty$. The exponentiated lower bound of (13) absorbs the upper logarithmic square even at the larger endpoint. An arbitrary extension need only converge in trace distance of states. It can have a large relative entropy. The converse is proved for movable windows or bases. An anchored statement would need a further argument.
* DIL4 ⟨1⟩1–QED. Additive error $O(n^{-\epsilon})$ suffices for log ratios because all the requested entries have negative logarithm $o(\log n)$. The ratio of probabilities changes by at most $e^{2br}$ for a uniform error $r$. A gap test on rows must use a **uniform** separation of the second ordinary joint entry below one, padding by zero. A count test needs the full late schedule with a fixed positive margin. The row estimate for the independent (H) test must have been obtained before using (H). Only the ordered spectral estimate is needed for the DIL3a scalar. It supplies no placement for marks.

**A3. Operations and changing scales.**

* DIL5 ⟨1⟩1–QED and (18). The three terms are precisely [A15 §2](../../annulus-overlap.md) with $P_V=VV^*$ on the larger ring. One entropy estimate carries each fixed band in both directions. For (18), $\log(p_i/r_k)=b(e'-e)+\log(Z_m/Z_n)$, so the proposed threshold buys $be'/2$ after subtracting one. This direction uses the full trial entropy. Strong convergence with adjoints on physical inputs follows on **regular** finite cutoffs after selection. Products with bounded time parameters are compared at the same parameters, uniformly on compact sets. For forward chains [L88 §1](../../filter-defect.md) applies to their isometric compressions. Paths using adjoint edges also converge on physical vectors, but the reverse compression is in general subunital. Read the assertion about unital compressions for forward isometries. These conclusions concern fixed path lengths.
* DIL5a ⟨1⟩1–QED. Use the heat metric on the support. In (19), fixed integer cutoffs exhaust every finite test, including when a cutoff lands at a limiting eigenvalue by going to a larger one. Packing cardinalities are finite for each fixed separation, and equality of the cardinalities yields the desired Hausdorff estimate for a nested pair. Recentring must include both raw and inner compact sets, and finite spectral coordinates, as in step 4. A diagonal over rational arcs suffices. For arbitrary arcs take directed inner unions. [L83 §§1–3](../../local-time-limit.md) supplies representatives in collars because the actual scaled generator has fixed range in cells and $O(n)$ norm per term with bounded overlap. The height action uses [L3 §2 items 1–4](../../tube-paths.md) on the same labelled coordinates. The square test gives flat transport on the countable grid on a further extraction. Even zero square defects give no continuity at the identity of the dense group.
* DIL6 ⟨1⟩1–QED. At positive times the strip argument uses [A52 §1](../../turned-ring.md) and the geometry of [PR11 W1 step 2](../windows.md), independently of W1's extra trace assumptions. After measuring the mixed moments one needs **paired** weak limits with both projections onto the inner generators. The optional paired-ball choice at the end of step 3 achieves this and is needed for the assertion about every common pair. The different positions of the cut have to be handled by the complementary commutant as at QED, rather than by multiplying weak limits. A proof with larger finite mark sets is given below.
* DIL6a ⟨1⟩1–QED. [PR2 V3–V4](../vacuum.md) and [PR3 M1–M2](../overlap.md) under (I) give the density required by step 1. In step 2 the multiplier $2(1-\operatorname{sinc}(s(n/l)E))$ is at least one for $E\ge4/s$ at late sizes. The time $tn$ at the second size is indeed $(n/l)t$ in its scaled units. The adjoints need the rotated channels of [A70.1 (1)](../../charged-spectators.md). Use [PR7 C1–C2](../height.md) before the shift comparison. One scalar on all sectors of a ring fixes the unit ground and cancels in channel conjugation. Repeated small shifts are used a fixed finite number of times, so no regularity of an extracted lift is necessary.
* DIL6b ⟨1⟩1–QED. The finite-energy block unitary group is compact in the strong topology with adjoints. Paths to the grid approaching the target need no bounded-length hypothesis because the argument takes limits of the **already existing** grid equivalences, not products of a growing number of finite maps with accumulated errors. Inner collars make the two one-sided set limits sufficient. Keep the order of subselections in this proof.

**A4. Charge arithmetic and diagnostic.**

* DIL7 ⟨1⟩1–3. The elementary sums obey a rank test by positivity in $t$ and analyticity in $x$. The inequality for the vanishing orders goes in the stated concave direction. A constant positive order contradicts the doubling inequality. In the optional finite-rank proof the product of the largest $j$ entries and the $j$th symmetric sum differ by at most the fixed binomial factor. At step 2 / ⟨2⟩3 / ⟨3⟩1, the derivatives at one of orders below $m$ retain at least one vanishing factor. In the other case choosing $\Delta L>A$ makes the next group invisible through $\kappa<A$. The quadratic polynomial in $s$ at ⟨3⟩3 takes values in a fixed countable set, even after the finitely many exact subtractions. This forces zero coefficients. Fixed-$t$ analyticity then extends the resulting tail identity. The long argument is unnecessary for the forced labels.
* DIL7 ⟨1⟩4–QED. Removing the physical simple ground at aspect $t/x$ leaves error $O(e^{-g(t/x-1)})$ in the region $x\le t$. Every fixed finite spatial prefix disappears under $e^{-t\alpha(x)}$ as $x\downarrow0$. Rational row reduction and the seam count then apply. In the seam count one sums the ordinary dimensions of the Hilbert spaces multiplied by $d_s$ only after using L3. This yields $\sum_w d_w\dim\operatorname{Hom}(Fw,i)=\mathcal D d_i$. The rational span of ordinary dimensions is closed under products by fusion and under inverses by finite-dimensionality. This gives the claimed field, with no restriction on the odd vertices of a cup resolution.
* DIL7a ⟨1⟩1–3. The finite identities used are exactly [A78 §1](../../present-dimensions.md) and A52.1. The row character matrix is invertible. Frobenius reciprocity gives commuting normal fusion matrices because the centre is braided. The unitary row normalisation follows by symmetry and the nonzero first row. The real character values on the dimensions of central labels imply reality on the whole dimension field by the seam count. In particular $\sigma(\mathcal D)=\sum_i\sigma(d_i)^2>0$. The row norm gives $d_{z_\sigma}=\mathcal D/\sigma(\mathcal D)$ with no sign or square-root ambiguity. The embedding matrix is invertible and $\mathsf C e_{z_\sigma}=\sigma(\mathbf d)/\sigma(\mathcal D)$, so the union in (22) contains **exactly** these $r$ labels.
* DIL7a ⟨1⟩4–QED. The spatial ground vector has nonnegative integer entries and $h_1\ge1$. Injectivity gives a nonzero conjugate of its positive weighted coefficient. Positivity on the physical side fixes the sign, including at a degenerate spatial minimum. The finite rank contradiction uses only DIL7 ⟨1⟩1. By A78.1 ⟨1⟩3–4, centralisation of the generating list is equivalent to fixing the dimension under every field embedding. A rational simple dimension is integral by its fusion matrix, and the converse is immediate. The full centraliser formula therefore follows even without any assertion about fusion closure of **surviving** labels. The aspect-one bound does put $h$ in one finite set for all $t$ and limiting pairs. It gives no uniform rate of exponent separation. The last rational rescaling observation is valid by permuting a finite nonzero root set.
* DIL8 ⟨1⟩1–QED. The factors at $z=q,-1$ give the claimed denominator, including $2q^{1/4}$. The Gaussian at $r/R^2$ supplies $R/\sqrt r$ on inversion. Hence $\mathsf C_{w1}P_\mathcal D(r)=d_wP_{1/\mathcal D}(1/r)$. Integer exponents in the sense required here mean real energies with integer **multiplicities**. Integrality of the input guarantees $d_w$ integral. The physical ground is simple and the positive scaled gap is at least $\pi\min(1,\mathcal D^{-2})$. The example is a two-way trace family. Its realisation as a scaling limit of a fixed interaction is separate.


## B. A charged comparison without preparation

**Question.** Can we compare the full exterior commutants at nearly equal circumferences? A central spectator line inside the measured strip allows arbitrary rectangular marks between labels. The line is a way to evaluate a trace. It changes neither the ring Hilbert spaces being compared nor their Hamiltonians.

### B1. Moving the spectator

**Inputs.** Use the finite standard duality, cups, bend $L_P^z$ and punctures of [A1 §§1–3, A2 §2](../../annulus-lattice.md). For central objects $q,z$ write $Q=Fq$, $Z=Fz$, $C=F\bar q=\bar Q$. We identify double duals by the pivotal isomorphism. Use the induced standard cups in the centre as in [A54 §2](../../arc-fields.md). Write $e_P^c$ for the half-braiding of a central object $c$ with an ordinary word $P$. The **spectator** is the extra ordinary letter $C$ whose specified crossings are those of $\bar q$. For $X$ any word define
$$
 J_{q,X}^z:\operatorname{Hom}(QZ,X)\longrightarrow
              \operatorname{Hom}(Z,CX),\qquad
 J_{q,X}^z f=(1_C\otimes f)(R_Q\otimes1_Z).
$$

**Output B1.** This is a unitary. If $X=PV$, then
$$
 J_{q,VP}^z L_P^{qz}
       = L_P^z\, (e_P^{\bar q}\otimes1_V)\, J_{q,PV}^z .             \tag{B1}
$$
In the middle term postcomposition is meant. A ring of ordinary cells with one spectator at a gap can be evaluated on $\operatorname{Hom}(Z,CY^r)$ using the ordinary local gates off the gap. A gate meeting the gap is evaluated by first moving the spectator past the ordinary legs on one side with its half-braiding, applying the gate and undoing the move. This ring is unitarily equivalent at each gate to the ordinary ring at puncture $qz$. Several stationary central spectators give the same rule with the gathered spectator product and its dual in reverse order. Reflecting the physical strip in space replaces a spectator by its dual with the corresponding rule.

**⟨1⟩1.** The bend and (B1) hold.

> **⟨2⟩1.** The inverse is $g\mapsto(\bar R_Q^*\otimes1_X)(1_Q\otimes g)$ and the bend is isometric.
>
> **Proof.** The two zigzags give the inverse. The trace of the inner product after bending is the left partial trace over $Q$ followed by the trace over $Z$, equal to the original trace by A1 (P).
>
> **⟨2⟩2.** For $c=\bar q$ the identities needed to move the bend through $P$ are
> $$
> \begin{split}
> (1_C\otimes e_{\bar P}^q)(R_Q\otimes1_{\bar P})
>    &=((e_{\bar P}^{c})^*\otimes1_Q)(1_{\bar P}\otimes R_Q),\\
> (1_C\otimes R_P^*)((e_{\bar P}^{c})^*\otimes1_P)
>    &=(R_P^*\otimes1_C)(1_{\bar P}\otimes e_P^{c}).
> \end{split}
> $$
>
> **Proof.** Apply centrality of $R_Q$ to $\bar P$ in the first case and naturality of $e^c$ at $R_P^*$ in the second. Expand the product crossings and cancel the adjacent unitary.
>
> **⟨2⟩QED.** The two sides of (B1) agree.
>
> **Proof.** In A1's formula for $L_P^{qz}$ write $e_{\bar P}^{qz}=(e_{\bar P}^q\otimes1_Z)(1_Q\otimes e_{\bar P}^z)$. After adjoining $R_Q$, apply the first identity in ⟨2⟩2. Commute the resulting crossing on $\bar P,C$ past $f$ on $QZ$ by interchange and then use the second identity on the cap. The remaining factors are the definition of $L_P^z$ applied to the right side before its last bend.

**⟨1⟩2.** The gate and gathering assertions hold.

> **⟨2⟩1.** A single spectator gives the stated gate rule.
>
> **Proof.** Away from the gap postcomposition commutes with $J$. For a gate meeting the gap before $P$, where $P$ is the part of its support to the right, recut through $P$ by (B1). The ordinary gate now avoids the spectator and the cut. Transport back. In the recut on the enlarged word the $L_P^z$ is just the annular change of cut, leaving $e_P^c$ before the gate and its inverse afterwards. Moving the spectator to the left instead gives the same operator. Indeed the two ways of removing a spectator between $A,B$ differ by the crossing of $c$ through all of $AB$, which intertwines the gate by naturality.
>
> **⟨2⟩2.** Moving a spectator to a neighbouring gap gives unitary conjugacy of every gate.
>
> **Proof.** Move $c$ to the right past the intervening letter $P$ by $e_P^c$. Gates missing this letter and the two gaps are unchanged. For a gate meeting one gap the rule of ⟨2⟩1 permits moving out of the gate through $P$ if that suffices. For a gate covering $P$ and further letters on that side, the two successive moves equal the move past their product by multiplicativity of $e^c$. A gate supported entirely on $P$ is intertwined by naturality. The inverse argument treats moving left. These checks are in a chart containing the gate and the move. A change of chart is unitary by A1, with naturality for the moved subword.
>
> **⟨2⟩QED.** Gather any fixed finite list on one side of a chosen exterior cut without permuting them.
>
> **Proof.** Use ⟨2⟩2 successively along ordinary letters. At a shared gap moving the ordered spectators past a letter gives the crossing of the tensor product by the centre tensor rule. Thus ⟨2⟩1 applies with $C$ their product. The proof uses a single change of coordinates throughout any time slab with these fixed lines. A nonsimple puncture decomposes into the ordinary sum of simple spaces with finite multiplicities by resolving its identity with central isometries, as in [A70.1 step 1](../../charged-spectators.md). The resolution intertwines the bends by A1.

**⟨1⟩3.** Spatial reflection of the spectator rule is the rule for its dual.

> **⟨2⟩1.** For any spectator $c$,
> $$
>                    (e_P^c)^\vee=e_{\bar P}^{\bar c}.
> $$
> **Proof.** Put $C=Fc$, $\bar C=F\bar c$. By A1 (T) this identity amounts to equality of the two evaluations on $\bar C\,\bar P\,C\,P$. The nested cap after $1_{\bar C\bar P}\otimes e_P^c$ gives
> $$
> R_C^*(1_{\bar C}\otimes R_P^*\otimes1_C)
>             (1_{\bar C\bar P}\otimes e_P^c).
> $$
> Use the second identity of step 1 / ⟨2⟩2 and then
> $$
> (R_C^*\otimes1_{\bar P})(1_{\bar C}\otimes(e_{\bar P}^c)^*)
>  =(1_{\bar P}\otimes R_C^*)(e_{\bar P}^{\bar c}\otimes1_C),
> $$
> obtained from centrality of $R_C^*$. Interchange the disjoint evaluations. What remains is $R_P^*(1_{\bar P}\otimes R_C^*\otimes1_P)(e_{\bar P}^{\bar c}\otimes1_{CP})$, the second nested cap.
>
> **⟨2⟩QED.** Reflection reverses the word order, sends each morphism $a$ to $(a^*)^\vee$ and preserves its operator norm.
>
> **Proof.** Use [A52.1 step 1 and A52.2 step 3](../../turned-ring.md) for the adjoint and A1 (S) for duality. In particular a move to the right becomes the inverse crossing to the left for the dual by ⟨2⟩1. Its return is the opposite move. The reflected ordinary heat gates are unchanged under [PR10 (R), T-A step 2](../pressure.md) by Hermiticity of the turned gates. For a straddling boundary bond one may move the spectator through the entire ordinary cell on its right, using the identity on the unused strand. The reflected crossing moves through a whole cell on the opposite side.

**⟨1⟩QED.** B1 follows from steps 1–3. The reflection assertion for the heat gates uses (R). No positivity of a spectator crossing is required.


### B2. The trace with rectangular marks

**Inputs.** Use PR10 T-A and T-B, (H) on all late even whole-cell sizes, and the same category, seam and density. Omit (G) for now. Use (2)'s heat **upper** bound from DIL1 step 1 and the uniform Lipschitz estimates for the adjacent bulk correction in step 4, both of which use only (H) beyond T-A, T-B. Let $n,l\to\infty$ be even with $l/n\to1$. Use common positions on the cut line, and a segment with word $X$ of at most $\alpha n$ cells for some fixed $\alpha<1$. Its complement at size $r$ is $W_r$ for $r=n,l$. For simple central labels $q,w$ and an arbitrary contraction $a:F\bar q\,X\to F\bar w\,X$ set
$$
 M_r(a)= (J^{1}_{w,X W_r})^{-1}
                  (a\otimes1_{W_r})J^{1}_{q,X W_r}:
                      K_{q,r}\to K_{w,r}.
$$
Use the cut just before $X$, or transport by the same annular convention to it. The markings may depend on $n$. Extend by zero off the specified source in the ordinary joint sum $K_r$.

**Output B2.** For every fixed finite list of such contractions $a_j$ and positive times $y_j$,
$$
 \operatorname{Tr}_{K_n}\prod_j(e^{-y_j D_n}M_n(a_j))
 -
 \operatorname{Tr}_{K_l}\prod_j(e^{-y_j D_l}M_l(a_j))
                       =O(|l-n|/n).                                   \tag{B2}
$$
The constant is uniform in contractions and positions with this clearance. One may use different compact subsegments of a common chart by padding as in step 1. The conclusion includes adjoints. The joint commutant of the exterior word algebra consists of sums over the finitely many $q,w$ of precisely these blocks, with contractive coefficients available for every contraction.

**⟨1⟩1.** The marks are consistent under padding, have the indicated norm bound and give the commutant.

> **⟨2⟩1.** Left padding by $P$ replaces $a$ by
> $$
> ( (e^{\bar w}_P)^*\otimes1_X )
>    (1_P\otimes a)( e^{\bar q}_P\otimes1_X ).
> $$
> Right padding tensors an identity.
>
> **Proof.** Apply (B1) on the two sides. The $L_P^1$ bends commute through a map on the remaining subword by interchange in A1's formula, also for rectangular maps. Norm control follows by unitarity, and the adjoint uses $a^*$.
>
> **⟨2⟩QED.** Every exterior intertwiner from $K_{q,r}$ to $K_{w,r}$ of norm at most one has this form with $\|a\|\le1$.
>
> **Proof.** In $J^1$ coordinates the exterior acts on $W_r$ by postcomposition. Bend the entire prefix $F\bar q\, X$ or $F\bar w\,X$ to the source as in A54.2 step 1. The spaces become $\operatorname{Hom}(\overline{F\bar q\,X},W_r)$ and $\operatorname{Hom}(\overline{F\bar w\,X},W_r)$. On each simple block the exterior is the full left matrix algebra. Intertwiners are right multiplication by a contraction between the source blocks, with matching Hilbert–Schmidt weight on the two sides. Choose zero on unseen blocks. This gives precomposition by a contraction $s:\overline{F\bar w\,X}\to\overline{F\bar q\,X}$. Its inverse transpose $a$ has the same norm and implements the intertwiner by A1 (T). Conversely these maps commute through every exterior word. Taking blocks works because the finite sector projections reduce the exterior. No factor growing with $X$ appears.

**⟨1⟩2.** There is an ordinary labelled torus to which A52.1 applies for the cyclic trace with all the marks.

> **⟨2⟩1.** Only a cyclically composable list needs attention. In each open time slab insert the stationary line $F\bar q$ for its label $q$ immediately to the left of $X$. Insert the rectangular coupon $a_j$ on this line and $X$ between successive slabs.
>
> **Proof.** Incompatible lists have zero trace. For a compatible list, use microscopic spacings $ny_j$ and the scalar $\exp(-frn\sum_j y_j)$ on the torus of circumference $r$. Use PR10 T-A's checkerboard with $M$ periods of width $n\sum_j y_j/M$, rounding slab lengths to whole periods with the prescribed total. Within each slab use B1's gap rule. Every crossing and coupon is an ordinary morphism of $\mathcal C$. All the **extra** coupons and lines fit inside the segment and a bounded number of additional cells on its two sides, including the gates touching the gap. A spatial cut in the empty padding and a time cut inside a slab avoid the coupons. The trace at external puncture $z=1$ is the desired trace with the bulk factors and times $ny_j$, in the fixed-size mesh limit, by (B1) and the finite-dimensional product limit of PR10 T-A step 1. At every external $z$ the heat in each slab is similarly the ordinary one on $K_{qz,r}$ with these factors. The intervening maps have norm at most one, even if the labels change.
>
> **⟨2⟩QED.** For fixed $\alpha<a_0<1$ and even $k\sim a_0 n$, every turned trace is $\operatorname{Tr}(S_w^{r-k} V_w)$ at each sufficiently fine mesh, with $S_w$ Hermitian and $V_w$ independent of $r$.
>
> **Proof.** Put all the modifications strictly in $k$ whole columns with padding on both sides. Take the identical split internal layers of [PR11 W1 step 2](../windows.md). The labels of the time cuts through the two empty ends are the usual ones. There is no spectator at either end. The transverse seam avoids the insertion rows. The turned matrix outside the strip is $S_w=\exp(-fn\sum_j y_j)R_{w,M}(n\sum_j y_j)$ of T-A. Absorb the remaining bulk factor in $V_w$. Use composition of bands and the fixed matrix in A52.1 before taking any limit. A change of physical cut within a slab is the annular unitary of A1, so does not change the trace just computed.

**⟨1⟩3.** The upper mesh limits of $\operatorname{Tr}|S_w|^d$ for even $d$ comparable to $n$ and of $\|V_w\|_2^2$ are bounded uniformly in size and marks for compact positive ranges of the ratios.

> **⟨2⟩1.** The first bound is the empty torus estimate. The second trace is obtained by gluing the two mirror copies of the strip, at physical circumference $2k$.
>
> **Proof.** Use (H), DIL1 step 1 and T-B (3) at the empty circumference $d$. For the second trace use A52.1 step 1. The half layers rejoin by (R). By B1 step 3 the reflected line is a dual spectator and the reflected rectangular coupon is a contraction at the original time. The two inserted copies are disjoint. Thus each resulting slab contains two stationary spectators. The number of ordinary cells is $2k$, and the scalar is the one at that circumference.
>
> **⟨2⟩QED.** The glued trace has the claimed bound.
>
> **Proof.** Turn back using A52.1. In each physical label each slab is unitarily equivalent by B1 to the ordinary checkerboard with a fixed finite sum of punctures. This equivalence need only hold separately in the slabs. Between them there are contractions, possibly composed with different unitaries at their ends. Pass to the mesh limit at this fixed doubled size. The bulk scalar on each slab has residual $\exp(ny_j w_{2k})$, uniformly bounded by T-B (3). Use the trace norm on one heat and operator norm on all others, with aspects $ny_j/(2k)$, and DIL1 step 1. Rectangular compositions obey this bound by putting the finite list of spaces into a direct sum. All multiplicities, the number of terms and the entries of the turn matrix are fixed independently of $n,l$ and the marks. This gives the bound on the turned squared norm.

**⟨1⟩4.** After the mesh limit the bulk traces at $n,l$ differ by $O(|l-n|/n)$.

**Proof.** Put $u=\min(n-k,l-k)$ and $v=\max(n-k,l-k)$. Both are even and comparable to $n$. For $s>0$ the difference of the powers is at most $(v-u)|\log s|\max(s^u,s^v)$. On $s\le1$ bound this by $C(v-u)n^{-1}s^{d_-}$ with $d_-$ even near $u/2$. On $s\ge1$ use $d_+$ even near $2v$. Both follow from boundedness of $r e^{-r}$ for $r\ge0$. At zero the difference vanishes. Apply to the absolute eigenvalues of $S_w$, square and sum using step 3 at $2d_\pm$. Pair against $V_w$ by Hilbert–Schmidt Cauchy–Schwarz and undo the finite turn matrix. The mesh limit is taken separately at each fixed pair of sizes.

**⟨1⟩QED.** Equation (B2) and the commutant statement hold.

**Proof.** Remove the factor $\exp(nw_r\sum_j y_j)$ on each ring. The two factors and their inverses are bounded by T-B (3) and their logs differ by $O(|l-n|/n)$ by convexity of $w$ on the even mesh and the interior secant bound, as in DIL1 step 4. In the $l$ ring change $ny_j/l$ to $y_j$ by telescoping in trace norm. The trace of $D_l e^{-sD_l}$ is uniformly bounded on compact positive aspect intervals by the heat at half the least aspect. Apply step 4 and step 1. Only (H) was needed beyond PR10's finite and bulk inputs.


## C. Joint comparison at every real scale of a marked grid

**Inputs.** In B2 take ordered heat and weak-ball comparisons on both sequences, as in DIL6 and DIL5a step 1. Use (G) for the claim on the vacuum. Use joint word algebras and regular height algebras as defined in [PR1 §1](../principle.md). No assumption (I), (III), or trial maps is made for the comparison at nearby circumferences.

**Output C1.** There is a label-preserving unitary $U$ matching energy, time and both physical inner systems on the whole circle, using $U^{\rm cl}=\bigoplus_q U_q\otimes1_{\operatorname{Hom}(1,Fq)}$ on heights. With (G) choose $U$ fixing the two vacuum vectors. After further selection it matches the weak limits of every common bounded family in B2 on the cut line, including adjoints. If the representatives there implement an action in full output on one side, those **same** representatives implement the matched action on the other. This includes the channels of a common charged coupon. Fixed products and bounded physical time translates compare for implemented representatives. These conclusions do not say that the vacuum prepares a dense set.

**⟨1⟩1.** There is a single $U$ matching the paired weak limits of all B2 contractions supported on compact subarcs of the common line.

> **⟨2⟩1.** Paired compact sets of weak limits exist with the full-sequence approximation property on a further extraction.
>
> **Proof.** In each rational line segment use the same positions, anchored at the cut, on both rings. For example take integer cells inside the prescribed rational subarc at scale $n$, copied at size $l$. The angular difference tends to zero. Use every ordered pair of labels. Compress the finite images of the entire common ball of rectangular morphisms into the two physical supports in ordered coordinates and use the product of the two weak metrics from DIL5a step 1. Compactness and the distance-function diagonal argument of [L83.3 step 2](../../local-time-limit.md) give Hausdorff limits for the countable list. A further extraction leaves these sets unchanged. B2 step 1 lets any common family compactly supported on the line be put into such a set by padding. Use arbitrary fixed collars to include families starting on either sequence.
>
> **⟨2⟩2.** Mixed traces of these limits and label projections with individual energy projections between marks agree.
>
> **Proof.** Any finite list fits a common larger proper segment of the line with fixed clearance. Choose paired approximants by ⟨2⟩1. Include the label projections as identity coupons on the corresponding spectator. B2 and trace tails at positive times pass all heated cyclic traces to the paired limits, since truncating all heats to regular finite bands leaves an arbitrarily small error and weak convergence gives matrix-entry convergence there. With the label projections alone, uniqueness of the discrete heat expansion gives equality of the spectra in each label. For the other traces, fix every time but one. Its series has coefficients bounded by the associated finite energy ranks times a fixed norm bound. Remove the least exponent successively using absolute convergence at positive time. This matches the individual spectral projection in that slot. Repeat in every slot. Adjoint pairs are available by B2 step 1.
>
> **⟨2⟩QED.** The paired limits are spatially implemented by a single unitary.
>
> **Proof.** Use the finite-dimensional trace argument of DIL6 step 3 / ⟨2⟩3 on the joint finite sum through a regular cutoff, now including all label projections as generators. In detail ⟨2⟩2 gives equality of ordinary traces on star polynomials in the compressed generators. Applying this to a polynomial times its adjoint identifies the kernels and induces a trace-preserving star isomorphism. Split the identity into minimal projections in the first algebra. Each nonzero corner between two minimal projections is spanned by a partial isometry because both diagonal corners are scalar. In each connected class of these projections choose partial isometries from one base projection. Their pairwise products with adjoints give matrix units. The isomorphism preserves all their diagonal ranks, so a unitary between base ranges extended by these matrix units gives the required unitary on the class. Sum over classes. The unitary matches energy and label projections. Extend by any label- and energy-preserving unitary on the remaining blocks. Compactness on each finite-dimensional energy block gives a subsequential limit as the cutoff increases, matching every generator on every finite matrix entry. A common phase fixes the simple ground under (G).

**⟨1⟩2.** The same $U$ compares full-output implementations, including charged coupons, on the line.

> **⟨2⟩1.** A sequence of common contractions converging in full output on the first side converges in full output on the second side after the matching of inputs and outputs.
>
> **Proof.** Every paired weak cluster point obeys step 1, so uniqueness of the first weak limit gives the second. The same applies to the square $a^*a$, since composition at the same segment is ordinary postcomposition in $J^1$ coordinates. Its first weak limit is the square of the implemented action by convergence on vectors. The second weak limit therefore gives convergence of output norms there. Weak convergence on the physical support and convergence of the whole output norm to the physical norm give whole output convergence, including the complement of the support. Repeat with the adjoint whenever it is implemented on the first side. The argument works in reverse.
>
> **⟨2⟩QED.** Every channel $K(v)T_q^p(t)$ of A70.1 is a mark of B2 with a fixed category bound times $\|t\|$.
>
> **Proof.** Set $P=Fp$, $Q=Fq$, $W=Fw$ for $v:w\to pq$ and $t:PX\to X$. Use
> $$
> a=(1_{\bar W}\otimes t)
>     (1_{\bar W P}\otimes\bar R_Q^*\otimes1_X)
>     (1_{\bar W}\otimes Fv\otimes1_{\bar Q X})
>     (R_W\otimes1_{\bar Q X}).
> $$
> This is a morphism $\bar Q X\to\bar W X$ of norm at most $\sqrt{d_wd_q}\|t\|$. Applying the inverse source bend in B1 step 1, the channel formula of A70.1, and the forward target bend gives exactly $M_r(a)$. Use ⟨2⟩1 and [L60 §2](../../thermal-probes.md) for implemented products and time.

**⟨1⟩3.** Common word and height measurements on the line are matched in the respective physical coordinates.

**Proof.** A word $b$ gives $a=1_{\bar Q}\otimes b$ in each label. For heights use the finite expansion [PR7 C1 (1)–(3)](../height.md). Its finite tuple of coupons has a norm bound independent of length after lifting the height contraction by zero on unrepresented blocks. The action is a finite sum of the channels of step 2 with fixed multiplicity maps. Steps 1–2 and the same amplification on both sides therefore match every weak cluster pair. Heights acting in the line can be recovered in either direction by copying the finite measurement into any fixed slightly larger arc on the other side. The same applies to words. Use the inner characterisation of L83.3 for both algebra equalities. The height implementation claim for a whole measurement follows also by applying the weak comparison to its two squares, as in step 2, without assuming that each individual component of a strongly convergent sum converges strongly.

**⟨1⟩4.** For the closed height space the full finite commutant of the algebra on a segment is the height algebra of the complementary cells.

**Proof.** Resolve the intermediate height $b$ of $\operatorname{Hom}(a,aXW_r)$ after $X$. The orthonormal path decomposition of [L3 §§1–2](../../tube-paths.md) gives, up to the scalar norm on each endpoint block, the direct sum over $a,b$ of $\operatorname{Hom}(b,aX)\otimes\operatorname{Hom}(a,bW_r)$. The two height algebras act as the full matrix algebra of the first and second factor separately on every nonzero summand. Both contain the projections onto these summands by choosing the corresponding endpoint blocks. Taking matrix commutants gives the assertion.

**⟨1⟩QED.** The comparison extends to the entire circle.

**Proof.** For an inner support $I$ meeting the cut in its interior, choose $I\Subset I_0\Subset I'$ with $I'$ proper. The complementary cells of $I_0$ fit inside a fixed compact segment of the cut line strictly disjoint from $I$. On the target use the finite commutant of the algebra on $I_0$. For joint words, each contraction there is a finite sum of B2 marks on these complementary cells by B2 step 1. For heights it is a complementary height by step 4. Every weak cluster point pulls back under $U$ or $U^{\rm cl}$ to a weak cluster point of the corresponding common measurements in the source line, by steps 1 and 3. This pullback commutes with the source inner algebra on $I$ because its implemented generators, also for the adjoints, commute at finite size with the pulled-back measurements in the disjoint segment. For joint words this uses the **exterior intertwiner** property in B2, not locality of arbitrary charged fields with one another. The target action thus belongs to the commutant of the entire weak cluster algebra of the finite commutants. By [L78.3 (4) and L78.4](../../local-reconstruction.md) it is implementable on $I_0$ and hence belongs to the target inner algebra on $I'$. Reverse the roles and exhaust from inside. Arcs ending at the cut are exhausted in the line. The time and products assertions use steps 1–3 and L83.1. This proves C1.

**Inputs for C2.** Use DIL5a's recentered grid with its height option and both physical and height tests in (19). Keep all its actual assumptions except that no preparation is needed. Take $m_i/N_i\to x>0$ with even $m_i$ on any ordered weak-ball extraction.

**Output C2.** The joint word and regular height systems at this extraction are equivalent to those at $1$ as in DIL6b, without (I).

**⟨1⟩QED.** The asserted equivalence follows.

**Proof.** DIL6b step 1 provides on a further subsequence actual grid sizes $l_i$ with $l_i/m_i\to1$ and the inner systems equivalent to the reference, with common multiplicity coordinates. Use C1 for the last comparison. The extraction at $m_i$ preserves its designated inner algebras by L83.3. Compose the equivalences. The near-size part matches the charged line families of C1. The prescribed grid edges are only known to match the two algebras under (19). Nothing here makes an arbitrary choice of those edges match named charged coupons or defines a continuous dilation action.


## D. One unit sector determines all the fixed spectra

### D1. A weighted spatial union

**Inputs.** Let $(\mathcal F,\mathcal G,\alpha,\nu)$ be any one locally uniform DIL1 extraction, with the two discrete ordinary trace lists (3), the finite linear turn, and $|\alpha(x)|\le K/x$. For the argument up to homogeneity it suffices to have the upper heat bounds and the physical unit minimum $-\alpha(x)$. Assume that
$$
          Z_1(x,b)=e^{-bx\alpha(x)}\mathcal F_1(x,bx)
             \quad\text{is independent of }x\text{ for every }b>0.   \tag{D1}
$$

**Output D1.** The **entire** quadruple is fixed under every simultaneous dilation. In particular it satisfies (7)–(8) of DIL2, with ordinary integer multiplicities in both directions. The spatial joint minimum may have any multiplicities consistent with DIL1. There is no simple spatial ground assumption.

**⟨1⟩1.** The subtraction is homogeneous.

> **⟨2⟩1.** For $\lambda>0$ fixed and $t>0$ let $d(x)=\alpha(x)-\lambda\alpha(\lambda x)$. Then
> $$
> R_t(x)=\frac{\mathcal F_1(x,t)}{\mathcal F_1(\lambda x,\lambda t)}
>       =\exp(t d(x))\longrightarrow 1 \qquad (x\longrightarrow\infty).
> $$
> Both traces in the ratio are positive Dirichlet series in $x$ with coefficients in the same countable set
> $$
> \mathcal P=\Big\{\mathcal D^{-1}\sum_w d_w m_w:
>                  0\ne m\in\mathbb Z_{\ge0}^{|\operatorname{Irr}Z(\mathcal C)|}\Big\}.
> $$
> **Proof.** In (D1) the aspects on the two rectangles agree. Both terms of $d(x)$ are $O(1/x)$. Use the unit row of the inverse turn in PR10 T-A to write $\mathcal F_1=\mathcal D^{-1}\sum_w d_w\mathcal G_w$. A spatial exponent carries one finite integer multiplicity vector. Multiplying the exponents by $\lambda$ changes none of the coefficients.
>
> **⟨2⟩2.** Either $R_t\equiv 1$ or $R_t(x)-1\sim r_t e^{-\kappa_t x}$ with $\kappa_t>0$ and $0\ne r_t\in ((\mathcal P\cup\{0\})-(\mathcal P\cup\{0\}))/\mathcal P$, a countable set independent of $t$.
>
> **Proof.** The leading exponents and coefficients agree because the ratio tends to one. If the combined weighted lists differ, subtract at the least differing exponent, using zero for an absent exponent. This exponent exists by the finite counts and lower bounds. The tail after any retained exponent is dominated for $x\ge1$ by the sum of the two series at one times the exponential at the next exponent for time $x-1$. Divide the leading difference by the common leading term. This argument allows irrational positive coefficients and arbitrary ties **within** and **between** labels.
>
> **⟨2⟩QED.** The difference $d$ is identically zero.
>
> **Proof.** If $R_1\not\equiv1$, then $R_t=R_1^t$ implies $\kappa_t=\kappa_1$ and $r_t=t r_1$ for every $t>0$ by the first-order expansion at one. Those coefficients fill an uncountable set, contradicting ⟨2⟩2. Hence $R_1=1$. The argument holds for arbitrary $\lambda$, giving $\alpha(x)=\alpha(1)/x$. This is where countability replaces the rational-coefficient argument in DIL2.

**⟨1⟩2.** The weighted spatial spectrum in units of $t$ is fixed, and each individual spatial multiplicity is fixed.

> **⟨2⟩1.** For $s,t>0$,
> $$
> \mathcal F_1(st,t)=\mathcal F_1(s,1)
>      =\mathcal D^{-1}\sum_w d_w \sum_i e^{-s t\widehat E_{i,w}(t)}.
> $$
> Consequently the distinct exponents of $t\widehat E_{i,w}(t)$ in their union over $w$ form one list $a_1<a_2<\cdots$ independent of $t$, and at each $a_j$ the total weight $p_j\in\mathcal P$ is independent of $t$.
>
> **Proof.** Apply step 1 and (D1), then uniqueness by successive removal of leading exponents as in step 1 / ⟨2⟩2. Positivity of every $d_w$ prevents the disappearance of any exponent in the union.
>
> **⟨2⟩2.** At every fixed $a_j$ the ordinary multiplicity $m_{w,j}(t)$ in each label is constant in $t$.
>
> **Proof.** In $\mathcal G_w(st,t)$ remove the already recovered lower terms and multiply by $e^{s a_j}$. The result is continuous in $t>0$ for every fixed $s>0$. It tends to $m_{w,j}(t)$ as $s\to\infty$ with uniform error bounded by
> $$
> \frac{\mathcal D}{d_w} e^{a_j}\mathcal F_1(1,1)
>                 e^{-(s-1)(a_{j+1}-a_j)}\qquad (s\ge1)
> $$
> when there is a next exponent, and zero otherwise. This follows by the positive weighted majorant in ⟨2⟩1. The integer-valued limit is therefore continuous and constant on the connected half-line. Begin with no lower terms at $j=1$ and induct. A rational linear dependence of the weights cannot transfer a multiplicity discontinuously.
>
> **⟨2⟩QED.** Every $\mathcal G_w(st,t)$, and therefore every $\mathcal F_z(st,t)$, is independent of $t$.
>
> **Proof.** Use ⟨2⟩2 in the discrete series and apply the finite inverse turn.

**⟨1⟩QED.** D1 holds.

**Proof.** The unit spatial minimum in step 2 gives $\nu(t)=\nu(1)/t$. All spatial minima are bounded below by the unit one by PR10 T-A. With step 1 the original physical subtraction has been restored in every label. Use discrete trace uniqueness to recover the ordinary spectra at all arguments from the spectra at one. In DIL1 the positive lower bounds and physical gap apply as stated. Neither step identifies any particular eigenvectors.

### D2. A signed trial test using only the physical unit ring

**Inputs.** Use the exact PR10 setup and schedule of DIL1 and (H),(G). Equivalently for these two bounds one may assume the first strict ratio of PR10 (4) at some fixed aspect. Fix $b>0$, positive $\gamma_2,\gamma_3$ summing to one, and either sampling scheme of DIL2, including its unmeasured outgoing neighbours. For each tested edge choose an arbitrary isometry
$$
 V^1_{n,q}:K_{1,n}\longrightarrow K_{1,qn},\qquad q=2,3,
 \qquad
 \rho_{1,n}=\frac{e^{-bD_{1,n}}}{Z_{1,n}(b)}.
$$
Only unit spaces occur in this test. Use the actual unit subtraction at each size and assume
$$
 \liminf_j\sum_n\mu_j(n)\sum_{q=2,3}\gamma_q
   \operatorname{Tr}\rho_{1,n}
       \big((V^1_{n,q})^*D_{1,qn}V^1_{n,q}-D_{1,n}\big)\ \le 0 .      \tag{D2}
$$

**Output D2.** All **spectral** conclusions of DIL2, in every physical and every spatial label, hold on a single extraction of the original rings. This includes (7)–(8), integer multiplicities, the common original subtraction, and both limiting minima, with the spatial degeneracy left free. On every fixed edge of the selected grid the unit maps have vanishing relative entropy as in (9), unit heat intertwining as in (12), and the unit version of DIL5. The spectral implication holds also for the sparse and optimised unit trials of DIL3a. No trial or matrix-element estimate in a charged space is required.

**⟨1⟩1.** The entropy identity and the sampling argument give vanishing unit relative entropy on every fixed edge of a recentered grid.

> **⟨2⟩1.** With $P=V^1_{n,q}\rho_{1,n}(V^1_{n,q})^*$, $Q=\rho_{1,qn}$ and $\Delta^1_{n,q}$ the expectation in (D2),
> $$
> 0\le \|\sqrt P-\sqrt Q\|_2^2\le
>       \operatorname{Ent}(P\mid Q)
>       = b\Delta^1_{n,q}+\log Z_{1,qn}(b)-\log Z_{1,n}(b).
> $$
> **Proof.** Use the finite eigenbasis calculation DIL2 step 1 with the two unit spaces. The actual zero is in the unit on both rings by T-A. Thus the corresponding states have maximal eigenvalues exactly $1/Z_{1,n}$ and $1/Z_{1,qn}$.
>
> **⟨2⟩2.** The mean logarithmic difference tends to zero for both sampling rules.
>
> **Proof.** For $h_n=\log Z_{1,n}(b)$ use $Z_{1,n}\ge1$ and the labelwise Lipschitz bound in DIL1 step 4, with no sum over labels. They give boundedness and $|h_{n+d}-h_n|\le C_d/n$. On the square only two boundary lines remain. On the logarithmic sample use the same block replacement as in DIL2 step 2 / ⟨2⟩2, with summable $O_d(n^{-2})$ errors and bounded boundary sums.
>
> **⟨2⟩QED.** The mean of the sum of unit relative entropies vanishes along a subsequence of windows, and a recentered sequence $N_i$ exists.
>
> **Proof.** Apply (D2) and the two substeps, using strictly positive weights. For each fixed $h$ the probability of entropy above $1/h$ on either edge tends to zero. Requiring all translates by $2^a3^k$ for $0\le a,k\le2h$ loses vanishing probability by the finite union bound of DIL2 step 3. Choose an interior base $m$ and put $N_h=6^h m$. All fixed grid translates and their edges eventually satisfy the claim. Pass to a DIL1 extraction.

**⟨1⟩2.** On this extraction (D1) holds.

> **⟨2⟩1.** Each fixed edge has unit heat comparison in trace norm at every positive aspect.
>
> **Proof.** By step 1 the trace distance of the states tends to zero by Hilbert–Schmidt Cauchy–Schwarz on the difference of squares. Their largest eigenvalues are uniformly bounded below by DIL1, so the two actual unit partition sums at $b$ differ by $o(1)$. This gives the raw unit heat comparison at $b$. For any $y>0$ the two zero-extended $b$-heats have powers $y/(2b)$ differing by $o(1)$ in operator norm by polynomial approximation on $[0,1]$. Their trace norms are uniformly bounded by DIL1 at $y/2$. Multiply out the squares to get the comparison in trace norm at $y$.
>
> **⟨2⟩QED.** The normalised unit heat is constant in circumference.
>
> **Proof.** Taking traces gives $Z_1(s,y)=Z_1(qs,y)$ for $s\in2^{\mathbb Z}3^{\mathbb Z}$ and both $q$. These edges connect the grid. The grid is dense by irrationality of $\log 2/\log 3$ and the elementary approximation argument of DIL2 step 4. Use continuity from DIL1.

**⟨1⟩3.** D1 gives all spectral assertions. DIL5's unit assertions hold for the specified maps.

**Proof.** Apply D1 to step 2. On the unit use step 1 in [A15 §2](../../annulus-overlap.md) and step 2 on regular cutoffs as in DIL5 steps 1–3. The energy-form tail estimate (18) holds with unit quantities for full trials. These uses concern the unit spaces alone.

**⟨1⟩QED.** The sparse and optimised unit versions have the same spectral implication.

**Proof.** The unit count already has the lower bound of DIL3 step 1, and its upper bound follows from the joint count. The trivial full energy bound also applies in the unit. This gives both sides of (13) on the ordered **unit** list through its last entry. Unit padding permits the same orthonormal trials, and the rank-projection minimisation in DIL3a step 1 is internal to the unit. With $k(n)\to\infty$ the omitted probability and the log partition error vanish uniformly by the lower bound. The truncated entropy identity of DIL3a step 2 applies on the unit, so steps 1–2 here yield (D1), then D1 applies. As before, arbitrary extensions of truncated trials need not have vanishing full relative entropy. The optimised converse on sliding windows follows from the uniform tails and compact-aspect argument of DIL3a steps 3–4 applied to the unit. For a compressed test the comparison (15) must resolve the **unit** leading entries, as a label-preserving placement or an ordered unit eigenvalue estimate would do. An unlabelled joint row alone does not suffice for this version.

**Scope of D2.** The signed test on the joint Gibbs state has been replaced by (D2) in the unit. The separate spectral hypothesis (G) remains joint. In particular (G) is not being inferred from a simple gapped **unit-only** ground. D2 gives neither a charged trial family nor transport of the closed inclusion. A further locality test on the unit maps, using the unit balls and the argument of DIL5a, would compare the unit inner word systems. C1 concerns only the last comparison between asymptotically equal circumferences. It does not manufacture the missing charged transport between different grid vertices.


## E. One heat value per sampled size

**Question.** Can we test spectral fixedness without either trial vectors or ordered entries? Here is a version allowing a one-sided heat inequality, using a countable set of temperatures interlaced on a single square grid. The temperature is the same at the two ends of each tested edge.

**Inputs.** Use DIL1, the square windows $n=r_j2^a3^k$ of DIL2, $0\le a,k<L_j$, and an arbitrary fixed $b_0>0$. Put
$$
 h(a)=\lfloor a/2\rfloor,\quad
 d(a)=\max\{v\ge0:2^v\text{ divides }h(a)+1\},\quad
 b_a=b_0+\frac{1}{1+d(a)},\quad
 q_a=\begin{cases}2&a\text{ even},\\3&a\text{ odd}.\end{cases}
$$
In each square read only $Z_{1,n}(b_a)$ at that vertex. Omit a term if its outgoing vertex $q_a n$ leaves the square. Use $[x]_+=\max(x,0)$. Assume
$$
 \liminf_j \frac{1}{L_j^2}\sum_{a,k}
          [ Z_{1,q_a n}(b_a)- Z_{1,n}(b_a)]_+=0 .                  \tag{E1}
$$
The opposite sign works equally well. The same test can instead use $W_n$ throughout.

**Output E1.** There is an actual simultaneous dilation-fixed limit with all DIL2 spectral conclusions. With movable square bases the test is also necessary for the existence of such a limit. The condition makes no assertion about trial maps.

**⟨1⟩1.** Each sampled scalar $f_m(b)$, either $Z_{1,m}(b)$ or $W_m(b)$, is bounded on $b\in[b_0,b_0+1]$ uniformly at late even sizes, and
$$
       |f_m(b)-f_{m'}(b)|\le C|\log(m'/m)|
                 \quad(1/2\le m'/m\le2)
$$
there.

**Proof.** Use DIL1 step 4 on the rectangle containing both points with the same aspect and a real scale parameter $N=m$. Removing the two bulk factors has the same Lipschitz bound by that step. Weights and sums are finite. The relative difference and absolute log ratio are comparable on the stated compact range.

**⟨1⟩2.** For each fixed $v\ge0$ and each parity of $a$, the mean **signed** difference on that class with $d(a)=v$ tends to zero.

> **⟨2⟩1.** The class is one residue of $a$ modulo $M=2^{v+2}$, of positive limiting density $1/M$ in the square. Every edge in that class compares the same fixed $b=b_0+1/(1+v)$.
>
> **Proof.** For parity $\epsilon\in\{0,1\}$ write $a=2h+\epsilon$. The condition is $h+1\equiv2^v\bmod 2^{v+1}$. On an even column the next column has the same $h$. On an odd column the outgoing vertex stays in that column.
>
> **⟨2⟩2.** For $q=2$ or $3$ the class average of $f_{qn}(b)-f_n(b)$ tends to zero.
>
> **Proof.** Fix any $\delta\in(0,\log 2)$. There are fixed integers $u,w$ with $|\log q-Mu\log 2-w\log 3|<\delta$ by irrationality of $M\log 2/\log3$ and the same density argument as in DIL2 step 4. Compare the first term to $f_{r_j2^{a+Mu}3^{k+w}}(b)$ where both shifted coordinates stay in the square. This costs $C\delta$ by step 1. The shift preserves the class and gives a bijection of the retained indices to their image. The omitted boundary and the missing image boundary have size $O_{u,w,M}(L_j)$, including omitted outgoing edges. Thus the average of the shifted difference is $o(1)$ as $j\to\infty$ for this fixed shift. Send $\delta$ to zero afterwards. The same proof works if finitely many early sizes are excluded.
>
> **⟨2⟩QED.** The signed means tend to zero.
>
> **Proof.** Use the appropriate $q$ in ⟨2⟩2 for the parity in ⟨2⟩1. The constants need not be uniform in $v$.

**⟨1⟩3.** A sequence of interior vertices $N_i=r_{j_i}2^{a_i}3^{k_i}$ can be chosen so that the extracted limiting functions satisfy
$$
 f(x,b)=f(qx,b)
 \quad\text{for all } x>0,\quad q=2,3,\quad
 b=b_0+1/(1+v),\quad v=0,1,\dots,                                 \tag{E2}
$$
where $f(x,b)$ is the corresponding heat with the actual ground subtraction.

> **⟨2⟩1.** On a subsequence of windows, within every fixed class the mean absolute difference tends to zero.
>
> **Proof.** Choose windows realising (E1). The positive parts on any fixed class have vanishing mean by its positive density. Its signed mean tends to zero by step 2. Use $|x|=2[x]_+-x$ or the same identity for the opposite sign.
>
> **⟨2⟩2.** One can pick interior boxes with radii $i\to\infty$ and centres $(a_i,k_i)$ for which all tested differences with $d(a)\le i$ in that box have absolute value at most $1/i$.
>
> **Proof.** For each fixed $i$, the bad fraction in the finitely many classes tends to zero by ⟨2⟩1. The union over all translations by integer pairs of size at most $i$ still has vanishing fraction. Omit the fixed-width boundary including one extra cell. Choose a late enough window and a centre outside this union. Increasing $i$ makes $N_i\to\infty$.
>
> **⟨2⟩QED.** Equation (E2) holds.
>
> **Proof.** Pass to a DIL1 extraction and stabilise $a_i\bmod 2^{v+2}$ for every fixed $v$ by a countable diagonal. For this $v$ and a fixed parity, the relative column offsets $c$ putting $a_i+c$ in the desired class eventually form one residue modulo $M=2^{v+2}$. For every fixed such $c$ and every fixed integer $l$, apply ⟨2⟩2 at $(a_i+c,k_i+l)$. The limiting equality holds at $x=2^c3^l$. These $x$ are dense because the logarithms form a translate of $M\log 2\,\mathbb Z+\log3\,\mathbb Z$. Use continuity, for both parities.

**⟨1⟩4.** The resulting limit is fixed.

**Proof.** At each fixed $x$, the heat $f(x,b)$ is holomorphic on $\operatorname{Re} b>0$ by the absolutely convergent physical series on every smaller right half-plane. The points in (E2) accumulate at the interior point $b_0$. Thus both equalities hold at all $b>0$. Density of the group and continuity give independence of $x$. For $Z_1$ apply D1. For $W$ the physical joint list is then fixed as a positive weighted union. Isolate successive exponents in each individual physical trace exactly as in D1 step 2, using the fixed majorant $W(1,1)$ for the ground-subtracted heat at aspect one. This fixes the ordinary integer multiplicities in each label, in particular the unit, so D1 applies here as well.

**⟨1⟩QED.** The converse holds on movable squares.

**Proof.** Suppose a fixed extraction exists. For each integer $h>0$ choose one extraction parameter $N$ so late that on $1\le x\le2\cdot 6^h$, $b_0\le b\le b_0+1$, the original scalar at every mesh point is within $1/h$ of its fixed value at aspect $b$. This is available by local uniform convergence after the ground shifts. Choose the next scheduled multiple above $N$ as base and side $h$. Both vertices of each retained edge are in the comparison range. Every difference is at most $2/h$. Steps 1–4 give the other implication.

### A sparse spectral premise when using the weighted version

**Inputs.** Assume just PR10 T-A and T-B on the full late even schedule with $\mathcal D>1$. Use growing squares anchored at one fixed even $r$. Read $W_n(b_a)$ on these squares with the assignment of E1. Assume at every large grid size $n=r2^a3^k$ that
$$
                         W_n(b_a)\le 2-\epsilon                     \tag{E3}
$$
for a fixed $\epsilon>0$. Here the number at the site uses one and the same temperature assignment whenever the square grows.

**Output E2.** Equation (E3) implies (H),(G) on the **full** late even schedule. Adding (E1) for the same weighted readings gives E1's spectral conclusion. The readings are weighted physical heats, equivalently turned unit traces with the exact scalar of PR10 T-A.

**⟨1⟩1.** There is a uniform heat bound on every late even size at $B=b_0+1$.

**Proof.** At a grid size monotonicity gives $W_n(B)\le2-\epsilon$. For any late even $m$ choose $l=r2^a$ with $l\le m<2l$. Use the even-power bound of T-C step 2 / ⟨2⟩2 at $T=Bm$. It gives
$$
 W_m(B)\le\mathcal D^{1-m/l}
       e^{Bm((m/l)w_l-w_m)} W_l(Bm/l)^{m/l}
          \le e^{5BK}\max(1,2^2).
$$
Use $|w_j|\le K/j$, the cancellation of the area term and monotonicity. This implies (H).

**⟨1⟩2.** Every sufficiently large even $m$ lies within an arbitrarily small fixed relative tolerance of the anchored grid.

**Proof.** For each tolerance the fractional parts $k\log 3/\log 2$ for a finite set of nonnegative $k$ give a net on the circle modulo one. Indeed pigeonhole to obtain a positive multiple with nonzero distance to an integer smaller than the net spacing desired, then take its nonnegative multiples through one complete traversal. Match $\log(m/r)/\log2$ modulo one with that finite net and choose the compensating integer exponent of $2$, nonnegative once $m$ is large. Exponentiate.

**⟨1⟩QED.** The full gap and the conditional fixed limit follow.

**Proof.** The Lipschitz argument of E1 step 1 uses only (H) beyond the finite and bulk inputs. Apply it at $B$ with the tolerance in step 2 small enough to give $W_m(B)\le2-\epsilon/2$ at every late even size. The unit contributes one. Every other eigenvalue $E$ has weight at least one, so $e^{-BE}\le1-\epsilon/2$. This gives the simple joint ground and a uniform gap, and E1 applies. Conversely (H),(G) permit (E3) by choosing $b_0$ sufficiently large. This last assertion concerns (E3) alone. The fixed-limit converse of E1 still uses movable windows.


## F. What would suffice from a comparison of generators?

**Inputs.** In E1 take the physical unit version. For $m=q_a n$ let $P_m(K)=1_{[0,K]}(D_{1,m})$. For every fixed $K>0$ assume that on all late tested edges there is a linear map $A:\operatorname{ran}P_m(K)\to K_{1,n}$ with
$$
 A^*A\ge(1-\eta)1,\qquad
 A^*(1+D_{1,n})A\le (1+\eta)(1+D_{1,m})|_{\operatorname{ran}P_m(K)},
 \qquad 0\le\eta\le1/2 .                                             \tag{F1}
$$
The errors may depend on $K$ and on the edge. Assume they tend to zero in the arithmetic mean over the square for each fixed $K$ on the same sequence of windows. One may omit an exceptional fraction tending to zero at each fixed $K$. In the uniform version simply require $\eta=o_K(1)$ as $n\to\infty$. These are maps **from the larger band into the smaller unit space**. They need no compatibility as $K$ changes.

**Output F1.** The one-sided test (E1) follows. This is a sufficient estimate in the direction of the whole-space lower bounds proposed in [spatial.md §11](spatial.md) and [physical.md §12](physical.md). It requires neither summability along an infinite chain nor a Gibbs trial in the opposite direction.

**⟨1⟩1.** Write $e_{r,i}^1$ for ordered unit energies. For every $i$ with $e_{m,i}^1\le K$,
$$
            1+e_{n,i}^1\le\frac{1+\eta}{1-\eta}(1+e_{m,i}^1).
$$

**Proof.** The image of the span of the first $i$ fine eigenvectors has dimension $i$ by the first inequality of (F1). The second bounds its maximum coarse Rayleigh quotient after normalising by the lower norm bound. Apply the finite-dimensional min–max principle.

**⟨1⟩2.** Uniformly on the temperature range of E1,
$$
   [Z_{1,m}(b)-Z_{1,n}(b)]_+
        \le C_K\eta+C e^{-b_0 K/2}
$$
at every such edge.

**Proof.** Step 1 bounds the positive fine-minus-coarse difference of the two exponential terms at each retained index by $4(b_0+1)(1+K)\eta$, using nonnegativity. The number of retained indices is uniformly bounded for fixed $K$ by DIL1. Ignore the remaining coarse terms. The remaining fine heat costs at most $e^{-b_0K/2}Z_{1,m}(b_0/2)$.

**⟨1⟩QED.** The test follows.

**Proof.** Average at fixed $K$. On exceptional edges use the uniform heat bound. Take the upper limit in the window index, then $K\to\infty$, and apply E1.

**Inputs for F2.** At the edges of F1 suppose a unit isometry $V:K_{1,n}\to K_{1,m}$ satisfies
$$
 V(1+D_{1,n})V^*+c_m(1-VV^*)\le(1+\delta_m)(1+D_{1,m}),\qquad
                    c_m\to\infty,\quad \delta_m\to0,\quad\delta_m\ge0. \tag{F2}
$$

**Output F2.** Equation (F1) holds and the fixed-spectrum conclusion follows under E1's spectral inputs.

**⟨1⟩QED.** Take $A=V^*|_{\operatorname{ran}P_m(K)}$.

**Proof.** Dropping the detail term gives the upper form estimate. Dropping the first term bounds the lost squared norm on unit vectors in this band by $(1+\delta_m)(1+K)/c_m$. Take $\eta$ the larger of that bound and $\delta_m$. Use F1. No summable error or approximation of the image of a marked operator was used.

### What the proposed constructions supply

These are checks of interfaces. I did not review those proposed proofs here and do not assume any of them as registered facts.

* [scale.md S2, §§7–8](scale.md) compares a row to the heat of the **same** original circumference. At its final width, the proposed (S3) plus the high-energy tails would give (15). The proposed [scale-check.md §D (D2)](scale-check.md) would give it directly. The dimension claims conditional on (H) cannot establish (H) by themselves. DIL4 needs the spectral comparison and D2's version needs its unit restriction. A physical-time row at the original size, the compressed density $S^*D_m S$, and the original smaller-ring density $D_n$ are three separate objects. The proposed operator estimate alone compares none of the last two to each other. [Scale-check §F](scale-check.md) gives averaged fixed trace functions in a convex hull, where ordinary discrete spectra can be lost.
* [spatial.md §§1–3,11](spatial.md) compares with a compressed generator. Its return cost (22) concerns the **other** direction from the synthesis expectation in (D2). If an actual unit comparison of the form (F2) were supplied at the prescribed edges, it would suffice. The detail term and the return to the original density must both be accounted for. The displayed S11 return cost has no smallness proof. A change of basis inside a retained space does not give a new range projection.
* [physical.md §12, P12 step 1](physical.md) proposes exactly a bound of type (F2) after restriction to the unit, with coefficient $1+\epsilon_m$ and detail cost $c_m$. To use F2 one would need the required size pairs, $c_m\to\infty$ and $\epsilon_m\to0$ there. P12's one chosen predecessor per size need not include these edges. In particular P12's stated conclusion by itself supplies no (F1) or (D2). [Physical §5](physical.md) addresses an obstruction for summable errors along persistent product constructions under its extra inputs. The estimate in F1 uses bounded bands and does not ask for those sums. [Physical §6](physical.md) has its own unbounded family of rectangle estimates. A purity lower bound on rectangles does not identify their complete unit spectra.
* [local.md §§2–4,8–10](local.md) and [spatial.md §§4–10](spatial.md) distinguish face fixedness, one-width strict turns and the actual time generator. Even if their proposed examples and estimates are granted, their finite-size strictness has no uniform scaled lower bound as a consequence stated there. Their massive or nearly degenerate examples fail the required joint gap. Their exact face identities supply no average over the original heat spectra at different sizes. The positivity at a fixed width does not justify replacing an alternating product by the heat of the summed logarithms.

## G. Signed scope and remaining test

**Signed GPT-6.3 Astra, same-model only, on the pinned hash above.** My positive verdict is on the numbered conditional assertions in §A. Sections B–F are my added arguments. A sufficient set of inputs for D2 consists of the PR10 setup, one joint strict purity ratio, and a signed unit trial estimate at one fixed positive aspect on the stated sampling windows. The alternative in E1 uses no trial vectors, but still requires a vanishing mean of positive parts over growing windows. Neither condition has been proved here for a new category-selected interaction. A decisive next comparison for a reflected blocking is (F1) on its actual unit bands at the specified size ratios, or directly (D2) on the original unit sum. No unproved return of a compressed density is used to infer either condition.

The spectral result DIL7a is available before these tests. It provides the generator clause of [PR1 §2 input 1](../principle.md) from its explicit list alone exactly in the case stated there. It makes no claim of local preparation or that all surviving labels are generated by that list in other categories. [PR59 §3](../order-quantization.md) supplies all bottoms once joint gap, heat growth and preparation hold. PR10 T-B supplies (II) for the symmetric density. Without preparation or the one-speed condition, neither [PR68 §§2–4](../neutral-reconstruction.md) nor the conformal and inclusion conclusions of [PR8 §§1–5](../inclusion.md) apply on this evidence alone. A fixed cylinder, equivalence of physical algebras and continuous coherent dilations remain different assertions. I have proved no interaction selection for every category, no unconditional exclusion of an orbit without a fixed point under the spectral premises, and no new velocity or branching matrix element.
