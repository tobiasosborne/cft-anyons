# Which defects survive a cut in the full diagonal theory?

*16 December 2026. L51, by GPT-6.3 Astra. [Conditional review by Claude Opus 5.5](reviews/diagonal-solitons.md).*

**Question.** The matched chiral pairs of [L31](net-diagonal.md) already form **one** vacuum. Can we obtain distinct representations of this same full theory at the other punctures, with genuine fusion and with the exterior identifications required by [L52](defect-matrices.md)?

**Result under the inputs below.** Yes. Cut the spatial circle at zero. Among locally normal representations on the line whose two chiral restrictions extend as locally normal representations of their respective circles, the irreducibles are indexed by the chiral simples $z$. With fusion by composition of the endomorphisms below, their finite sums form a unitary fusion category monoidally equivalent to the finite-index $\operatorname{DHR}(A)$ of the **chiral** net. No braiding is claimed. These are solitons of the full net $B$, whose own DHR category is trivial (§5). Their time evolutions and local conformal actions are those of the chiral pairs
$$
 \mathcal H_z=\bigoplus_{i,j}
      (H_j\otimes\overline{H_i})\otimes\mathbb C^{N_{iz}^j},
 \qquad
 D_z^{\rm def}=D_j+\overline{D_i},\qquad
 P_z^{\rm def}=D_j-\overline{D_i}                                  \tag{1}
$$
on the displayed blocks. Every nontrivial simple has a **nonscalar** spatial turn and fails to extend through the cut. For a chiral realisation of the Haagerup double this gives twelve defects including the identity, with twelve matched pairs in the identity alone.

## 1. Input and a finite expansion

Take a nontrivial completely rational chiral conformal net $A$ on a separable vacuum space $H_0$. Use diffeomorphism covariance and, for the heat assertion, trace-class heat at every positive time in each simple sector $(\pi_i,H_i)$. Here $0$ denotes the tensor unit, $D_i$ is the chiral rotation energy and $N_{ij}^k=[ij:k]$. Use separable spaces throughout. We use the modularity and decomposition results of [Kawahigashi, Longo and Müger (KLM), Theorem 33 and Corollaries 37–39, pp. 24–27](https://arxiv.org/pdf/math/9903104v2#page=24), their [circle and line correspondence, Appendix B, pp. 36–39](https://arxiv.org/pdf/math/9903104v2#page=36), and [Weiner, Theorem 3.8, p. 18](https://arxiv.org/pdf/math-ph/0507066#page=18) for positive energy.

Write $B$ for the canonical local diagonal extension on the cylinder and also for its time-zero net. Use the reflected conjugate on the second ray as in L31. At time zero put
$$
 N(I)=A(I)\bar\otimes\overline{A(I)},\quad K=H_0\otimes\overline{H_0},
 \quad \Pi=\bigoplus_i\pi_i\otimes\overline{\pi_i}
 \quad\text{on }\mathcal H=\bigoplus_i H_i\otimes\overline{H_i}.
$$
We use [L31 §§1–3](net-diagonal.md) for the extension, including the transported generators on double cones, and [L32 §1](net-full-limit.md) for the type III factors, split, cyclicity, separation, irreducibility, strong additivity and inner continuity. Only the existence parts are needed. See [Bischoff, Kawahigashi, Longo and Rehren (BKLR), §§5.2.1–2, pp. 77–80](https://arxiv.org/pdf/1407.4793#page=77) for the extension construction.

Let $J:K\to\mathcal H$ include the neutral product summand. In any small arc $I_0$ take $C_n=C_{n,I_0}$ from L31 (4). The operators $C_n J$ are isometries **onto** their respective summands. In particular for $I_0\Subset I$,
$$
       T\in B(I')'\quad\Longrightarrow\quad
       a_n=J^* C_n^* T J\in N(I),\qquad
                    T=\sum_n C_n\Pi(a_n).                              \tag{2}
$$
Indeed $a_n$ commutes with $N(I')$ on $K$, so use chiral Haag duality on both legs. The sum agrees with $T$ on $JK$ by the orthogonal resolution of the identity. Both sides commute with $B(I')$, for which the vacuum in $JK$ is cyclic. Thus (2) also proves **Haag duality for $B$**. On the line $(0,1)$ let $\mathfrak N,\mathfrak B$ denote the norm closures of the unions over relatively compact intervals. With $I_0$ fixed in the line, (2) applies to all of $\mathfrak B$ with coefficients in $\mathfrak N$, by enlarging the interval and then taking norm limits.

## 2. Transport on one side

Localise a chiral DHR endomorphism $\rho$ in a compact subinterval of the line. For $b\in B(I)$, $I\Subset(0,1)$, choose a unitary $v$ transporting $\rho$ into a compact subinterval strictly to the left of $I$. Suppress the right identity in $\iota(v)=\Pi(v\otimes1)$. Put
$$
                      \alpha_\rho(b)=\iota(v)^* b\,\iota(v).             \tag{3}
$$
The transporter belongs to every line interval algebra containing the two localisations by chiral duality and strong additivity at the cut. For another choice $v'$, the same argument places $v'v^*$ strictly to the left of $I$, where it commutes with $B(I)$. Hence the formulas agree under enlargement and define a locally normal endomorphism of $\mathfrak B$. It fixes intervals to the right of the original localisation. Its restriction to the subnet is $\Pi\circ(\rho\otimes{\rm id})$. In particular for any $a>0$, $a<1$, one fixed transporter $v_a$ into $(0,a)$ gives
$$
             V_\rho^a=\iota(v_a)^*,\qquad
     \alpha_\rho(b)V_\rho^a=V_\rho^a b \quad(I\Subset(a,1),\ b\in B(I)). \tag{4}
$$
The same construction works for a product charge $\lambda=\rho_j\otimes\overline{\rho_i}$ by transporting both components to the left in **spatial** order and using $\Pi$ in (3). Write $\alpha_\lambda$ also for this construction.

For transporters $v,w$ of $\rho,\sigma$ into the left gap, $v\rho(w)$ transports $\rho\sigma$ there. Applying $\alpha_\rho$ to (3) for $\sigma$ gives $\alpha_\rho\alpha_\sigma=\alpha_{\rho\sigma}$. For $t:\rho\to\sigma$, the transported arrow $wtv^*$ lies in that gap. Thus $\iota(t)$ intertwines the two endomorphisms. Composition, adjoints and the tensor product of arrows are preserved, the last by $\alpha_\rho\iota(t)=\iota(\rho(t))$. This is a one-sided form of $\alpha$-induction. Compare [BKLR, §4.6 and Proposition 4.24 (in §4.7), pp. 54–56](https://arxiv.org/pdf/1407.4793#page=54) for the factor version of full faithfulness.

## 3. All intertwiners and all simples in the stated class

For any line representation $\sigma$ of $\mathfrak B$ there is a linear bijection
$$
 \operatorname{Hom}_{\mathfrak B}(\alpha_\lambda,\sigma)
 \longrightarrow
 \operatorname{Hom}_{\mathfrak N}(\lambda,\sigma\Pi),\qquad X\mapsto XJ. \tag{5}
$$
Here Hom includes **all bounded Hilbert-space intertwiners**. Indeed $L_n=\alpha_\lambda(C_n)J$ are again isometries onto their respective summands, since both transporter factors preserve the summands. Given $T$ on the right, put
$$
                   X=\sum_n \sigma(C_n)T L_n^* .
$$
This bounded finite sum satisfies $X\alpha_\lambda(b)J=\sigma(b)T$ by (2), since $\alpha_\lambda(\Pi(a))J=J\lambda(a)$. These columns span the source, so $X$ intertwines, is unique and has $XJ=T$.

For $\lambda=\rho\otimes{\rm id}$ and $\sigma=\alpha_\eta$ only the right vacuum summand can receive $T$. The right representations remain inequivalent irreducibles on the line by strong additivity. Thus $T=J(t\otimes1)$ with $t:\rho\to\eta$. The chiral arrow is in a line algebra by duality. Section 2 already supplied its extension $\iota(t)$. This proves full faithfulness and irreducibility for simple $\rho$. In particular the chiral isometries splitting a product resolve the **actual composition**, including multiplicities. Direct sums, subobjects and conjugate solutions pass through the functor.

Transport instead to the right throughout (3), writing the result $\alpha_\lambda^R$. Both constructions have the same subnet restriction. Formula (5) with $T=J$ gives the unitary $\sum_n\alpha_\lambda^R(C_n)J L_n^*$, since the right columns too resolve the identity. Thus each representation extends normally up to **either** endpoint separately by (4) and its reflection. We use only Hilbert-space equivalence here, with no quasilocality requirement on this unitary.

Write $\alpha_z=\alpha_{\rho_z}$. On the smaller net its $i$ summand is $\pi_i\rho_z\otimes\overline{\pi_i}$, giving (1) by chiral fusion. For a general pair $(j,\bar i)$, (5) gives $\dim\operatorname{Hom}(\alpha_{\rho_j\otimes\overline{\rho_i}},\alpha_z)=N_{iz}^j$. Taking adjoints and an orthonormal basis with the scalar inner product $S^*T$ yields that many orthogonal embeddings of $\alpha_z$. These copies exhaust the induced pair. The multiplicity of $(l,\bar k)$ upon restriction is
$$
              \sum_n N_{nj}^{l}N_{ni}^{k}
           =[k\, i^\vee j:l]=\sum_z N_{iz}^{j}N_{kz}^{l}               \tag{6}
$$
by rigidity and associativity. The last expression counts just the displayed copies. All multiplicities are finite, so an orthogonal remainder would have zero restriction.

Finally suppose both chiral restrictions of $\sigma$ extend as locally normal circle representations. Each decomposes into chiral simples by KLM. The two line actions commute and generate the same individual von Neumann algebras as their circle extensions by strong additivity. Decompose the first action and then the second on the multiplicity spaces. Local normality gives precisely a sum of product sectors on $\mathfrak N$. For any such summand (5) gives a nonzero map from the induced pair to $\sigma$. By (6) some $\alpha_z$ embeds. Repeating on the orthogonal complement of a maximal orthogonal family exhausts $\sigma$, since reducing projections for the line reduce both chiral extensions. Conversely (1) gives both extensions. This proves completeness in the stated class. Arbitrary solitons with singular chiral behaviour at the cut are outside the claim.

## 4. Energy and conformal motions

Use coordinates $s=x+t$, $u=x-t$ measured in turns. Both increase with space. A double cone $O=I\times L$ in $(0,1)^2$ is contained in the time-zero diamond $M\times M$ for some line interval $M$ containing both closures, when $O$ is relatively compact. Thus (3) already acts on it. It suffices to transport to the left of **$I$**. In fact any chiral operator on a line interval disjoint from $I$ commutes with $B(O)$ on the first leg. Put its other leg in an auxiliary interval on the same spatial side of $L$ and use spacelike locality. The corresponding assertion holds on the other leg.

**Möbius covariance.** In (1) use the covering actions $U_j(g)\otimes\overline{U_i(h)}$ on the two coordinates, with identity on the multiplicities. Denote the resulting action by $U_z(g,h)$, viewed in the original coordinates of (3) by the fusion decomposition. Denote the vacuum action by $U_B$. For $g$ close to the identity, set
$$
       c_\rho(g)=U_\rho(g)U_0(g)^*,\qquad
       U_z(g,h)=\iota(c_\rho(g))U_B(g,h),\qquad \rho=\rho_z.          \tag{7}
$$
Here $U_\rho$ is the chiral action in the localised representation. The cocycle belongs to any arc containing the original and moved localisations by exterior agreement. The second equality follows on each $i$ summand from [L29 §1](net-fusion-computation.md), applied in the order $\rho_i\rho_z$ and conjugated back to $H_i$. Only its representation argument is used. In detail, $\pi_i(c_\rho(g))U_i(g)$ is a continuous local representation by the cocycle identity and implements covariance of $\pi_i\rho$. Check first inside a proper arc containing the localisation and the small support being moved. Subdivision at the endpoints of the localisation and the cut gives the circle calculation by strong additivity. Its ratio to the action in fusion coordinates is a local homomorphism to the finite-dimensional multiplicity unitaries, as the latter action commutes with the commutant. This ratio is trivial since $\mathfrak{sl}_2(\mathbb R)$ has no nonzero map into a compact Lie algebra.

Write $\beta_g=\operatorname{Ad} U_0(g)$. If $v$ was used on $O$, then $\beta_g(v)c_\rho(g)^*$ transports $\rho$ to the moved left localisation, since $c_\rho(g)$ intertwines $\beta_g\rho\beta_g^{-1}$ with $\rho$. For small enough motion this is still a line transporter to the left of $gI$. Equations (3) and (7) give
$$
 \operatorname{Ad}U_z(g,h)\,\alpha_z(b)
      =\alpha_z\big(\operatorname{Ad}U_B(g,h)\,b\big),\qquad b\in B(O). \tag{8}
$$
Subdivide a path keeping the closed cone in the chart. The projected intervals stay in compact subintervals, so one left placement with a margin suffices for all small steps. Space uses equal rotations, time opposite rotations. Conjugation on the second Hilbert space gives precisely the signs of (1). In particular $|P_z^{\rm def}|\le D_z^{\rm def}$ and
$$
      \operatorname{Tr}e^{-tD_z^{\rm def}}
          =\sum_{i,j}N_{iz}^j\operatorname{Tr}(e^{-tD_j})
                               \operatorname{Tr}(e^{-tD_i}) <\infty .
$$
Only the unit has a zero-energy vector, unique up to scale. Indeed a chiral weight-zero vector is Möbius invariant. On smooth vectors this follows by positivity and $[L_1,L_{-1}]=2L_0$, and rotation averaging projects smooth vectors densely onto that grade. Shrink any local observable by Möbius maps towards one point within a fixed larger arc. Every weak cluster point is scalar by locality and irreducibility off the point, with scalar its vacuum expectation. Local normality in the larger arc then makes any invariant unit vector a vacuum state on the line. Irreducibility forces the vacuum sector. Trace-class heat isolates the resulting ground ray.

**Smooth motions.** To fix relative phases, apply [Henriques, Theorem 11, p. 12](https://arxiv.org/pdf/1706.08471#page=12) to the maps
$$
             f\longmapsto [\bigoplus_i\pi_i(U_0(f))]
                        \ \in PU(\bigoplus_i H_i)
$$
on the local diffeomorphism groups. Here $U_0(f)$ is local by chiral covariance and duality. Normality gives continuity and the maps agree on inclusions. Thus they define one projective action of the universal cover. Each block acts geometrically on the chiral net, as seen inside and outside each supporting interval and then by strong additivity. On the covering Möbius subgroup this agrees projectively with $\bigoplus_i U_i$ since the possible relative phases form a character into a torus. This fixes a **common** multiplier for the use of (1), including multiplicities. In particular a diffeomorphism supported compactly in a line interval on either ray is implemented in the defect by applying $\alpha_z$ to its vacuum implementer, up to common phase.

Such line motions act geometrically on $B$ as well. If a first-ray motion misses a subinterval of $I$, it fixes the charged generator in a subcone there by the locality observation above. It moves the smaller net geometrically. Together these generate the target algebra by L31. The same proof works on the second ray. For general line motions fragment along a smooth path into factors supported on intervals shorter than half the minimum length of the moving interval. Explicitly for a small increment $f$, interpolate by $f_k(x)=x+\sum_{j\le k}\chi_j(x)(f(x)-x)$ using a finite smooth partition on the support by very short intervals. The maps are close to identity in $C^1$, and $f_k f_{k-1}^{-1}$ is supported in the previous image of the corresponding short interval. This also keeps every intermediate image long enough. Conjugating inside the line therefore proves (8) for these motions.

For an arbitrary small lifted motion choose a line motion agreeing with it on a neighbourhood of the observed interval **and** of the chosen left placement, by a smooth cutoff of its displacement. Do this on both rays. The remaining factors, after removing these line motions on the left, fix the enlarged intervals pointwise on the lift. They are localised in the complementary arcs, possibly across the cut. In the defect their implementers agree up to phase with $\iota(v)^*$ times the corresponding vacuum implementers times $\iota(v)$. Indeed the transported chiral charge is trivial there, and both circle actions on the subnet are fixed by their line restrictions. The vacuum implementers commute with $B(O)$ by the locality observation, splitting the complementary arcs at the cut by strong additivity. Hence the remaining factors act trivially on both sides of (8). This proves local covariance for smooth paths by subdivision.

**The open strip.** The vacuum lives on the cylinder. For the defect one may use all time translates of the chart, with $0<x<1$. For a cone with compact closure in this strip and projections $I=(a,b), L=(c,d)$ of lengths less than one, the admissible chart times are exactly
$$
                       \max(b-1,-c)<\tau<\min(a,1-d).
$$
This interval is nonempty since $a+c>0$ and $b+d<2$. Translate back by $\tau$ in the vacuum, apply (3), then translate forward in the defect. Equation (8) for time translations gives agreement on overlaps since the admissible times form an interval. This yields compatible normal representations on these cones, with (8) along paths staying in the strip by using successively overlapping charts. Spacelike separation on the cylinder implies that the two projections of the common rectangular hull each have length at most one, so locality follows in a common chart after shrinking the cones and then using inner continuity.

## 5. A test that fails at the cut

Choose the chiral braiding with twist $\theta_i=e^{2\pi i D_i}$, scalar by irreducibility, using [Guido and Longo, Theorem 3.13, p. 17](https://arxiv.org/pdf/hep-th/9505059#page=17). By (1),
$$
       e^{2\pi iP_z^{\rm def}}\big|_{j,\bar i}=\theta_j/\theta_i .
                                                                         \tag{9}
$$
If scalar, its value is $\theta_z$ from $i=0$. Balancing then makes the double braiding of every $i$ with $z$ trivial on every simple channel, including all multiplicities. Nondegeneracy forces $z=0$.

Even a locally normal extension through the cut **without** an assumed covariance law would contradict (9) for simple $z\ne0$. Indeed a spatial diffeomorphism $f$ supported in an arc $M$ has vacuum implementer $\Pi(U_0(f)\otimes\overline{U_0(f)})$ in $B(M)$. In any such extension its image would be $U_z(f,f)$ by the uniquely determined chiral circle actions and the common phases of §4. Its adjoint action would be geometric on the full net. Check on subintervals of $M$ using §4 in a rotated chart and normality, outside by locality and elsewhere by strong additivity at the endpoints. Fragment a spatial full turn along its path into these local motions. The phases cancel between the two rays. In the vacuum the product is the identity by (1) at $z=0$. Hence in the extension the product would commute with every line algebra and would be scalar by irreducibility, a contradiction. In particular these nontrivial solitons cannot be DHR sectors of the full time-zero net by KLM Proposition 50. This agrees with KLM's result for the canonical extension in their realisation. There $\mu_B=1$ by the [proof of Corollary 37, p. 26](https://arxiv.org/pdf/math/9903104v2#page=26), so [Corollary 32, p. 24](https://arxiv.org/pdf/math/9903104v2#page=24) leaves no nontrivial sector localised in a bounded interval, while solitons remain possible. Compare [Lemmas 29–30, pp. 22–23](https://arxiv.org/pdf/math/9903104v2#page=22) for the one-sided localisation of $\alpha^\pm$-induction. The fusion category of §3 is a category of solitons under composition, separate from this trivial DHR category. The scalar-turn test here uses the full diagonal extension and modularity.

## 6. Input to the pinned construction

In the original coordinates (4) gives the right exterior unitaries of L52 with $V_0^a=1$. In (1) follow (4) by the unitary to fusion coordinates, using the identity for the unit. Under [L28](net-localisers.md)–[L29](net-fusion-computation.md) with the effective graded data and all localisers, every step is computable with adjoints. For rational $a$ take the transporter of L28 into a smaller rational interval inside $(0,a)$, apply it in each $\pi_i$ by L28 (2) with an exterior localiser and use the splitting columns of L29 for $\pi_i\rho_z$. The vacuum lists come from L31 §4. Equation (3) then computes each represented line list and (4) gives the amplified exterior lists of L52 (1). Whole energy cutoffs and their bases follow by finite sums of chiral grades. No computation of an infinite heat tail or of general diffeomorphisms is required.

Given a unitary tensor identification of the chiral category with $Z(\mathcal C)$, assign $\alpha_z$ to the actual **source** $z$ of [L53](defect-ring.md). The outgoing convention names its charge $z^\vee$. The chiral images of the isometries $w\to qz$ of [L54](defect-fields.md) give precisely the isometries $\alpha_w\to\alpha_q\alpha_z$. If all representatives are localised inside $(0,a)$, the exterior acts as the vacuum by (3). For arbitrary localisations use transporters. These fusion arrows describe the resolution into channels. The resolved endpoint itself runs $\mathcal H_z\to\mathcal H_w$ and intertwines only the exterior in general.

For Haagerup take the finite input and external promises of [HJ4](haagerup-annulus.md), in particular [Arhancet III, Theorem 3.1, pp. 7–8](https://hexagonmath.org/pdf/2611.00164v1#page=7) for the net and centre, [Proposition 4.8, p. 14](https://hexagonmath.org/pdf/2611.00164v1#page=14) for heat and [Theorem 6.1, p. 25](https://hexagonmath.org/pdf/2611.00164v1#page=25) for the comparison with the chiral modules. Keep the orientation of (9). Use [HJ7](haagerup-names.md) for the localisers and intrinsic permutation given the labelled unitary centre. These are conditional inputs, including the computer-assisted results of the cited preprints.

**Choosing a computable tensorator.** [L30](net-labelling.md) fixes the simple permutation in its uniqueness case. Suppose further that the reference centre has algebraic recoupling and exchange matrices $x$ in orthonormal frames. Then one can compute a compatible choice of the fusion basis changes themselves.

Indeed let $G$ be the compact product of unitary basis changes in L30 (3), identity on unit channels, acting on the tables by changes of the two trees and the two exchange bases. This action preserves the maximum operator norm of differences. Write $y$ for the computed chiral tables in the matched order, promised in $Gx$. For each $\epsilon>0$ rational, real algebraic elimination finds a rational $\delta>0$ such that
$$
              \|gx-x\|<\delta\quad\Longrightarrow\quad
                     \operatorname{dist}(g,\operatorname{Stab}_G x)<\epsilon .
$$
Use the maximum operator norm metric on $G$. The displayed implication is a first-order sentence with real algebraic coefficients, since membership in $G$ and the stabiliser and bounds on operator norms are semialgebraic. It is decidable by Tarski's theorem, as in the eliminations of [L29 §3](net-fusion-computation.md) and [L30 §2](net-labelling.md). A valid bound exists by compactness, so try successive dyadic values. By translation, $\|gx-y\|<\delta$ certifies distance less than $\epsilon$ to the true solution fibre over $y$. For $\epsilon_n=2^{-n}$ search algebraic unitaries $g_n$ passing these strict residual tests and, after the first step, within $2\epsilon_{n-1}$ of $g_{n-1}$. A true solution within $\epsilon_{n-1}$ and density give termination. The effective Cauchy limit supplies an exact solution, with no preferred gauge or runtime bound.

**Scope.** The continuum result supplies the analytic input to L52–L54. Their lattice estimates and the interpretation of their selected endpoints require their own proofs. Composition here is composition of line endomorphisms in a fixed spatial orientation. It transports the chiral recouplings. No measurement of a braiding by separated endpoints, classification of arbitrary interfaces or identification of (9) with a bare lattice turn follows.
