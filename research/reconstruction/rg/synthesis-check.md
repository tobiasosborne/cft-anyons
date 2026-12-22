# Can the blocked rows test a fixed cylinder of the original Hamiltonian?

**PR133 · Proposal · 22 December 2026.** Historical same-model check by GPT-6.3 Astra of PR132 D1–D2, with proposed extensions. [PR134](selection.md) gives a separate route with two hypotheses on a sparse size sequence. The findings and all new arguments await a different-model review. The [PR132 submission](dilation-check.md) has SHA-256 `f1b9ad016def51d9413780cc2aff91874011c2d542c8ed9d32444f23288da117`. [Guide and source provenance](README.md) · [Claim register](../../README.md)

**Verdict.** I found no break in [D1–D2](dilation-check.md#d-one-unit-sector-determines-all-the-fixed-spectra). One can replace the signed energy estimate by a single averaged overlap loss of unit Gibbs roots. Section 2 below gives an equivalent finite optimisation on the actual blocked rows for product isometries on matched intervals. Its smallness remains unproved. The exact square with a free side isometry is too flexible to supply that estimate.

## 1. What one temperature fixes

**Inputs.** Take [PR10 §§1–3](../pressure.md), including (R), the full late even schedule and the first strict weighted ratio in (4), equivalently (H),(G) of [DIL1](dilation.md#1-auditing-the-two-spectral-representations). Keep its unit subtraction and scaled generators throughout. In the following test use only the physical unit spaces. Fix $b>0$, $G_n=e^{-bD_{1,n}/2}$, $Z_n=\operatorname{Tr}G_n^2$, $B_n=G_n/\sqrt{Z_n}$. On edges $m=qn$, $q=2,3$, let $V:K_{1,n}\to K_{1,m}$ be any isometry. Use either probability scheme $\mu_j$ of [DIL2 §2](dilation.md), with both outgoing edges, fixed $\gamma_q>0$ summing to one. Assume
$$
 f_{n,q}=\operatorname{Tr}(B_n V^* B_m V),\qquad
 \liminf_j\sum_n\mu_j(n)\sum_q\gamma_q(1-f_{n,q})=0.                 \tag{1}
$$
The ratio assumption remains joint. PR10 T-C step 1 gives (H),(G). Conversely the DIL1 heat bound at one and (G) give $W_n(b)\le1+Ce^{-(b-1)g}$ for $b>1$, so the ratio exceeds $1/2$ uniformly for sufficiently large fixed $b$. A strictly gapped unit space alone does not supply (G).

**Output SC1.** On an extraction of original rings, the full labelled ordinary spectra on both axes obey DIL2 (7)–(8). Every fixed edge of the recentered grid has the unit heat and physical map conclusions of DIL5, excluding the relative entropy and energy-form claims unless their stronger inputs hold. The signed test D2 implies (1).

**⟨1⟩1.** The signed test implies (1), and (1) gives a grid of good edges.

**Proof.** By [A15 §§1–2](../../annulus-overlap.md),
$2(1-f)=\|B_m-VB_nV^*\|_2^2$. D2 step 1 bounds this by $b\Delta^1_{n,q}+\log Z_m-\log Z_n$. The log difference has vanishing mean by DIL2 step 2 applied to the unit. On the square the error lies on boundary lines. On the multiples of fixed even $d$ with weights proportional to $1/n$, replace $q\log Z_{qn}/(qn)$ by the sum of the next $q$ terms starting at $qn$ with spacing $d$. DIL1 step 4 gives summable $O_d(n^{-2})$ errors. Bounded boundary sums disappear after normalisation. For (1) choose windows realising its lower limit. For each fixed $h$ avoid losses above $1/h$ at all bases $2^a3^k n,\ 0\le a,k\le 2h$, retaining only initial points for which those bases lie in the sampled window. Their outgoing edges are tested even when the neighbour lies outside the window. Each fixed translated bad fraction vanishes. In the harmonic case the pullback costs at most $2^a3^k$ by injection, and the discarded upper boundary has vanishing weight. Recenter at $N_h=6^h n$ as in DIL2 step 3. Only fixed grid translates are asserted good.

**⟨1⟩2.** On a DIL1 extraction the ground-subtracted unit trace is independent of circumference at every fixed positive aspect.

**Proof.** On a good edge the two normalised states differ in trace norm by at most $2\sqrt{2(1-f)}$ by squaring. Their norms are $1/Z_n,1/Z_m$ with a common positive lower bound. Restore these scalars. DIL2 step 4 / ⟨2⟩2 applies to the two raw heats at $b$, since DIL1 bounds traces at half of any desired aspect. This gives trace-norm intertwining at each positive aspect. The grid $2^{\mathbb Z}3^{\mathbb Z}$ is connected by the edges and dense by irrationality of $\log 2/\log 3$. Use continuity as in D2 step 2. DIL5 steps 2–3 now apply in the unit on one further extraction for the countable grid.

**⟨1⟩3.** D1 fixes all labels, including in the presence of irrational or rationally dependent dimensions.

> **⟨2⟩1.** Fix $\lambda>0$. The ratio $\mathcal F_1(x,t)/\mathcal F_1(\lambda x,\lambda t)=\exp(t[\alpha(x)-\lambda\alpha(\lambda x)])$ is identically one.
>
> **Proof.** By step 2 and the bulk bound it tends to one as $x\to\infty$. The inverse unit row of PR10 T-A gives two spatial exponential series with coefficients in the same countable set of positive sums $\mathcal D^{-1}\sum_w d_w m_w$ with nonnegative integral $m_w$. DIL1 step 5 gives finite counts on bounded energy ranges and convergence at one. Thus the leading exponent and coefficient agree. If the ratio differs from one its first correction coefficient is a difference of two allowed coefficients (zero permitted), divided by their common leading coefficient. This set is countable independently of $t$. If the ratio at one differs from one, powering by every real $t>0$ multiplies that first nonzero coefficient by $t$, a contradiction. This is precisely D1 step 1. The rational-coefficient argument in DIL2 step 6 would not suffice here.
>
> **⟨2⟩QED.** The spatial and physical ordinary lists, with their own labels, are fixed in the units of DIL2.
>
> **Proof.** By ⟨2⟩1 the spatial union at $x=st$ has fixed exponents $a_j$ and fixed weighted coefficients by uniqueness of the exponential series. Positivity detects every exponent. In label $w$ subtract the earlier terms and multiply by $e^{s a_j}$. The error in recovering the integer multiplicity is at most $(\mathcal D/d_w)e^{a_j}\mathcal F_1(1,1)e^{-(s-1)(a_{j+1}-a_j)}$ for $s\ge1$, or zero at the last exponent. The uniform limit is continuous in $t>0$, hence constant. This induction allows zero at every index. Apply the finite inverse turn and uniqueness in physical time. The unit minima give the two subtraction constants, with spatial degeneracy unrestricted. DIL1 supplies their strict signs and infinite unit lists. Empty nonunit lists remain possible.

**⟨1⟩QED.** The one-temperature conclusion holds.

**Proof.** Steps 1–3 prove SC1. In D2 the stronger entropy estimate also gives DIL5 (18) for the full trial. In the sparse version DIL3–3a apply to the unit list by the unit lower count, joint upper count and the uniform $O(n^2)$ energy bound. An arbitrary extension need only preserve the root comparison.

**Audit of DIL1.** I checked the even-power extraction in step 1 and the half-power domination in steps 3 and 5. The latter uses a multiple of four in step 3. The lower bound on $Tu(T)$ needs the order $j\to\infty$ before $l\to\infty$, the fixed bounded positive joint level from step 2 and the integer plateau on three grid points. The exponential upper and polynomial lower bounds on the second difference then conflict as stated. Step 4 controls the unit trace separately via the inverse turn. No uniformity of a preferred eigenbasis in the other variable is used.

## 2. Matched blocks give a compact test on the two-axis recursion

**Inputs.** Keep SC1 before (1). In addition take as a hypothesis the real product placements, positivity and estimates (S3) of [scale.md S2 §§2–8](scale.md) with $P\ge20$ and fixed microscopic $h>0$. I use these estimates conditionally. For an edge $n\to m=qn$ run that construction with upper working size $m$. Choose $q_j=3^j q_0\in[\sqrt n,3\sqrt n)$ and match even widths $x_i\in[2q_j,3q_j]$ summing to $n$ with $qx_i$ summing to $m$. Use levels $j,j+1$ respectively. Work in the recut $c=uu$ of S2 with the same angular origin. For $r=n,m$ let $S_r=\bigotimes_i S_{r,i}$ denote the placement, $U_{r,i}$ its domain objects and $T_r$ the positive normalised physical row on the retained unit space. Its width is $\tau_r=t_{\text{level}}/r$. Set
$$
 k_r=\text{nearest integer to }b/(2\tau_r),\qquad
 \widetilde B_r=T_r^{k_r}/\|T_r^{k_r}\|_2 .
$$
Take the maximum
$$
 \widetilde f^*_{n,q}=\max_{A_i:U_{n,i}\to U_{m,i},\ \|A_i\|\le1}
 \operatorname{Tr}(\widetilde B_n A^*\widetilde B_m A),\qquad
 A=\bigotimes_i A_i .                                                  \tag{2}
$$
All arrows are categorical, acting by postcomposition. The Hilbert traces are ordinary unit traces. Use either complex arrows everywhere or restrict each block arrow to the real subspace $\bar A_i=(A_i^\vee)^*=A_i$ for the chosen symmetric cups. Choose one convention on both sides of the comparison. No equality of optima between conventions is assumed. Local reality does not impose a palindrome of blocks around the ring.

**Output SC2.** Let $f^*_{n,q}$ maximise the original overlap in (1) over products of isometries $V_i:c^{x_i}\to c^{qx_i}$ in the same convention. Uniformly at late edges,
$$
                    |\widetilde f^*_{n,q}-f^*_{n,q}|=O_b(n^{-1/4}).     \tag{3}
$$
Consequently a vanishing lower mean of $1-\widetilde f^*$ in (1) is equivalent to (1) for some such original product maps. It gives SC1 and the unit version of the inner word comparison of DIL5a after recentering. Optimisation is independent between edges. Within one edge it is joint over all blocks.

**⟨1⟩1.** The widths give admissible lists at both levels.

**Proof.** Start with $\lfloor n/(2q_j)\rfloor$ blocks of width $2q_j$ and distribute the even remainder, less than $2q_j$, in even increments up to $q_j$ per block. The fine widths lie in $I_{j+1}$ for both ratios. There are eventually more than four blocks, with $4q_{j+1}\le m$.

**⟨1⟩2.** For $r=n,m$,
$$
             \|S_r\widetilde B_r S_r^*-B_r\|_2=O_b(n^{-1/4}).
$$

> **⟨2⟩1.** The operator-norm error between $S_r T_r^{k_r} S_r^*$ and $G_r$ is $O_b(n^{-1/2})$.
>
> **Proof.** At one step (S3) gives error $O(m^{2-P})+2e^{-\tau_r\Lambda}$ against $e^{-\tau_r D_{1,r}}$. Here $\tau_r\asymp n^{-1/2}$ and $\Lambda=rK_0\log^2(m)/8$. Telescope $k_r=O_b(\sqrt n)$ factors with norms bounded by $e^{O(m^{2-P})}$. Rounding costs $O_b(\tau_r)$ by $\sup_{E\ge0} E e^{-bE/4}<\infty$. In particular the row is nonzero.
>
> **⟨2⟩QED.** The normalised roots satisfy the claimed estimate.
>
> **Proof.** The trace norms of both powers are bounded by DIL1 and (S3) with Schatten exponent $k_r$, raised to $k_r$, since $k_r\tau_r\to b/2$. Use $\|X\|_2^2\le\|X\|\|X\|_1$ on the difference. Normalisation costs a factor at most two by the reverse triangle inequality and $\|G_r\|_2\ge1$.

**⟨1⟩3.** Every original product contraction is a convex combination of original product isometries, also in the blockwise real convention.

> **⟨2⟩1.** Each original block contraction $L$ factors as $V|L|$ with $V$ an isometry of that block in the same convention.
>
> **Proof.** Extend the polar from its initial support across the kernel. Unit padding makes every leftover target multiplicity at least its corresponding kernel multiplicity. For real $L$ both leftover projections are bar invariant by functional calculus. On the Hom space between them bar is an antilinear involution by the symmetric zigzags of [A1 §1](../../annulus-lattice.md). Its fixed vectors span over $\mathbb C$. A product of full-column minors nonzero at some complex injection cannot vanish identically on this real form, by polynomial uniqueness in one coordinate at a time. Normalise such a real injection by its positive Gram inverse square root as in spatial.md S1 step 5 / ⟨2⟩2. The polar on the initial support is itself real.
>
> **⟨2⟩QED.** A convex decomposition exists.
>
> **Proof.** The positive contraction $|L|$ is an average over $0<t<1$ of sign unitaries $2\,1_{[t,1]}(|L|)-1$, a finite convex combination, real whenever required. Multiply by $V$ and tensor the combinations.

**⟨1⟩4.** Equation (3) holds.

**Proof.** By steps 2–3 the normalisations exist and the isometry spaces are nonempty. Both maxima exist by continuity on compact subsets of finite products of Hom spaces. Replace $B_r$ in the original optimisation by $S_r\widetilde B_r S_r^*$. Step 2 and Hilbert–Schmidt Cauchy–Schwarz cost $O_b(n^{-1/4})$ uniformly over all contractions. The replaced objective on any original isometry equals (2) for $A_i=S_{m,i}^*V_i S_{n,i}$. Conversely any choice in (2) lifts to the original product contraction with blocks $S_{m,i}A_i S_{n,i}^*$. The replaced objective is convex in the full contraction, being the squared Hilbert–Schmidt norm of the contraction between the two positive square roots of the replaced operators. Step 3 selects a product isometry scoring at least as well. This proves equality of the replaced optimum and (2). No inequality between retained ranks is needed.

**⟨1⟩QED.** The mean test and the inner word conclusion follow.

**Proof.** Each sampling measure gives vanishing mass to finite sets, so step 4 transfers the test. On a fixed fine arc a product isometry pulls any word contraction back to a contraction on the coarse blocks meeting it. Other factors cancel by isometry, including on crossing the seam by [A1–A2 §2](../../annulus-lattice.md). The angular enlargement is $O(n^{-1/2})$, including the one-strand recut. Thus DIL5a (19) holds exactly at late sizes for every fixed collar. Apply its steps 1–4 and QED in the unit, with the SC1 root errors in place of edge entropies in the diagonal selection. These steps require only fixed-edge heat and unitary convergence. They compare inner algebras with a choice of representatives, allowing different paths to act differently. No strong continuous dilation action follows.

**Sector scope.** Even though each categorical $V$ acts in every puncture, (2) tested in the unit gives no estimate on its charged action. One can instead use the ordinary joint direct sum throughout SC2, with one common $A$, one joint normalisation and the same original subtraction. The same proof works because (S3) holds jointly, DIL2 steps 4–6 replace D1, and all $V$ preserve labels. This also supplies DIL5a (19) for the closed height balls. In [L3 §2 items 1–3](../../tube-paths.md) the amplification is by identities on $\operatorname{Hom}(1,Fz)$. At fixed endpoint heights the compressions on an interval of whole blocks use $1_a\otimes V_{\rm interval}$ in incoming height $a$. Exterior isometries cancel separately, so a height contraction stays in the enlarged height ball. This stronger test would give the joint and closed inner comparison with the included words. Neither vanishing mean is established for a new interaction. Compactness of each optimisation gives no uniform rate or tractable search bound.

## 3. Lost weight, returns, and the obstruction at a persistent cut

**Inputs.** Take one tested sector system as above, one original isometry on each edge, and use the good edges of SC1. Put $P=VV^*$, $Q=1-P$, $C(X)=V^*XV$, $T=G_m$, $F=B_m$, $h=\operatorname{Tr}(QT^2)$. Use ordinary Schatten norms. For the last step only assume also joint [PR1 §2 (I)](../principle.md) and the proposed [physical.md P3](physical.md) under its three inputs.

**Output SC3.** One root comparison forces the heat defect, missing Gibbs weight and the entire family of first-return coefficients to vanish on the good edges. It need not give a summable sequence of errors. Under the last inputs the SC2 product optimum obeys $\sum_j\sqrt{1-\widetilde f^*_{n_{j-1},q_j}}=\infty$ along every infinite chain $n_j=q_j n_{j-1}$, $q_j\in\{2,3\}$, where here $q_j$ denotes the edge ratio.

**⟨1⟩1.** The three terms satisfy
$$
  \|C(F)-B_n\|_2^2+\|QFV\|_2^2+h/Z_m=2(1-f),\qquad
  h/Z_m=\|QFV\|_2^2+\|QFQ\|_2^2 .
$$

**Proof.** Use A15.2 and split the input of $QF$ by $P,Q$. The middle term is $\operatorname{Tr}(C(F^2)-C(F)^2)$. In particular even $\|C(F)-B_n\|_2\to0$ alone suffices since $1=\|C(F)\|_2^2+2\|QFV\|_2^2+\|QFQ\|_2^2$. DIL1 bounds $Z_m$. Also $\|Q1_{[0,K]}(D_m)\|^2\le e^{bK}h$ for each fixed $K$.

**⟨1⟩2.** For $i,j\ge1,\ l\ge2$,
$$
 \|C(T^{i+j})-C(T^i)C(T^j)\|_1\le h,\quad
 \|V^*TQ(QTQ)^{l-2}QTV\|_1\le h^{l/2},\quad
 \operatorname{Tr}(QTQ)^l\le h^{l/2}.
$$

**Proof.** Insert $Q$ in the first difference as in [wilson.md W6a (21)–(22)](wilson.md). Use $\|QT^i\|_2\le\|QT\|_2=\sqrt h$ and $\|QTQ\|\le\|QTQ\|_2\le\sqrt h$. The last two estimates are summable over $l$ for $h<1$, with total tending to zero. This uses the fixed positive physical width. At an exact edge $C(T^2)=C(T)^2$ means $QTV=0$, precisely membership of this self-adjoint $T$ in the multiplicative domain. A decoupled orthogonal summand can still carry heat. For the actual positive-width heat $h=0$ at finite size would force $Q=0$. No estimate here transfers to the unbounded generator by differentiating.

**⟨1⟩3.** Marked products need an output test.

**Proof.** For a bounded mark $A$ the diagonal loss on input $\xi$ is $\|QAV\xi\|^2$. For a sequence of compressions of the same operator [L88 §1](../../filter-defect.md) sums those losses after transport. SC1 and full-output convergence on physical inputs for $A,A^*$ kill them on fixed paths by DIL5. For specified weakly convergent marks [L60 §§1–3](../../thermal-probes.md) gives the needed two-sided thermal test. A flip to a diverging level there has zero physical compression and square one. If the representatives are free, [L83 §§1–3](../../local-time-limit.md) supplies them from weak local limits by time averaging in a collar using the fixed finite-range interaction. These conclusions concern fixed products and bounded physical times.

**⟨1⟩QED.** The divergence claim is compatible with (1).

**Proof.** Choose original maximisers on the chain. Their largest angular widths are $O(n_j^{-1/2})$, summable. The recut preserves (I) by [PR3 M2](../overlap.md) since every recut proper arc fits inside an enlarged original proper arc, and the equivalent domination test restricts to subalgebras. Thus P3 (8) applies, also on the unit alone. For any sufficiently late fixed ancestor the composite image asymptotically misses each fixed terminal band in the placements of P3. The thermal tail above $K$ is bounded by $e^{-bK/2}Z_{n_J}(b/2)$ with the appropriate trace. Testing the band and sending $J\to\infty$ before $K\to\infty$ gives trace distance tending to two from any pushed ancestor Gibbs state. Independent translations preserve the step distances. Telescoping as in P4a bounds this distance by $\sum_{j=i+1}^J 2\sqrt{2(1-f^*_{n_{j-1},q_j})}$. No summable sequence can have lower tail limit at least two at every late $i$. Equation (3) costs only a summable $O(n_j^{-1/8})$ in square roots. The good boxes of SC1 send their bases to infinity and compare fixed paths. Neither an infinite tail from one ancestor nor the Cauchy criterion of A15.1 is obtained.

## 4. Other checks and limits

* **[local.md §§1,11](local.md).** The cut order bound uses the whole four-strand unit word. The nonzero projection test in §1 step 1 / ⟨2⟩2 detects every simple block. In §11 steps 1–5, turning $F-mU$ gives $1-u\ge Dm$, the error on the padded cup matrix costs $4\sqrt D\,\epsilon$, and the secant remainder has the stated sign for $a\le u$. Both constants in (11.1) check out. In §11.1 the transpose-odd space vanishes at $D=2$. This is a balanced local rule.
* **[spatial.md §§4–6](spatial.md).** In S4 step 3 the two offset lists join at distance two. Inverting their time ordering where needed only interchanges disjoint bonds. The two half-diamonds give $T^q$ on flat centres after the return, with $T^{q/2}$ on a single crossing for even $q$. Truncation on slant sides gives the pairwise polar in step 4 on flat cuts. S5 step 2 bounds the traceless kernel by comparing coefficients $d$ and $2/d$, strictly separated for $d\ge2$. The bottom $U$ pairing in step 3 survives both cap constraints on the varied leg. The derivative in step 4 is therefore nondegenerate. A fixed ray really can be manufactured for every nearby invariant Hermitian face, allowing $W$ to depend on that face. S6a steps 3–4 use the downward-closed $p$-square and the commuting pair $P,Z$ in (16), without order monotonicity of squaring. S6b applies even to the proper product of flat polars, at fixed width on divisible sizes. The continuous variant needs the stated [PR103 §§1–3](../branching-turn.md) or strict-turn substitutions. No fixed-width transfer identity identifies the continuous-time sum. [A24 §§1,5](../../turned-strip.md), [A97 §2](../../square-detector.md) and [A98 §§1–2](../../isotropic-scale.md) keep these hypotheses separate.
* **[scale-check.md §B](scale-check.md).** B1 steps 1–5 check out. [A60 §1](../../cup-pressure.md) gives the categorical trace after dividing the weighted sum by $\mathcal D$. Zero-profile columns cancel before taking the pressure limit in (B5). The entropy uses ordinary block densities with the added mean of $\log d_a$. The common projection is a spectral cutoff on the weighted interval Hamiltonian. This gives no comparison of the two states in preparation.
* **Open.** I did not re-audit the entire two-axis construction, the long charged-mark arguments or the later physical proposals. The new comparison still requires a uniform spectral premise and a vanishing mean of (2)'s losses. Neither follows here from reflection positivity or a local fixed tensor. [PR59 §3](../order-quantization.md) supplies all physical bottoms with additional preparation. The speed and preparation tests in [PR68 §§2–4](../neutral-reconstruction.md) remain independent work. There is no new PR0 selection.
