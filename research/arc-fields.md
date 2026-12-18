# Can an operation in an arc change the puncture at finite energy?

*18 December 2026. A54, by GPT-6.3 Astra. [Review record](reviews/arc-fields.md).*

**Question.** Does the overlap proposed in [A48 §3](charged-heat.md) stay positive? If it does, can we implement it by a categorical endpoint in that arc and keep products on physical inputs?

## 1. A finite-energy matrix element

**Inputs.** Take [A48.2–3](charged-heat.md) and [A53.2](arc-heat.md), including their hypotheses on the uniform cups and crossings. Write $K_{x,N}$ for the space of puncture $x$, $D_{x,N}\ge0$ for its energy and $Z_{x,N}(t)$ for its heat trace. Use the same energy reference everywhere. Take any arc of consecutive cells with at least $\epsilon N$ cells, $0<\epsilon<1$, and nonempty contiguous complement. Use the full [A2](annulus-lattice.md) word algebra $B$ of the complement. Write $\pi_x$ for its action. The term *exterior intertwiner* means $C:K_{x,N}\to K_{y,N}$ with $C\pi_x(b)=\pi_y(b)C$ for every $b\in B$.

**Output A54.1.** There are $E<\infty$ and $\kappa>0$ depending only on the inputs and $\epsilon$, such that for every sufficiently large $N$ and every $x,y$ there are unit eigenvectors $\xi,\zeta$ in the two spaces of energies at most $E$, and a contractive exterior intertwiner $C$ with
$$
                        |\langle\zeta,C\xi\rangle|\ge\kappa .
$$
The vectors can be chosen from any specified orthonormal energy bases. Thus for every $t>0$,
$$
     \sup_C\|e^{-tD_{y,N}/2} C e^{-tD_{x,N}/2}\|_2\ge\kappa e^{-tE} .    \tag{1}
$$
The supremum is over those contractions and the norm is Hilbert–Schmidt.

**⟨1⟩1.** Fix $\beta>0$ small enough that the two normalised Gibbs states restricted to $B$ have distance at most one for all these sizes and pairs.

**Proof.** By A53.2 (5) and the triangle inequality the distance is at most $2K e^{-c\epsilon/\beta}$ once $\epsilon\ge L_0\beta$ and $N\beta\ge T_0$. The choice is uniform.

**⟨1⟩2.** Represent the two restricted states by densities $\sigma_x,\sigma_y$ against the sum of ordinary block traces on $B$. Then
$$
                     \|\sqrt{\sigma_y}\sqrt{\sigma_x}\|_1\ge1/2.
$$

**Proof.** Put $P=\sqrt{\sigma_x}$, $Q=\sqrt{\sigma_y}$ and $S=P-Q$. Test $P^2-Q^2=PS+SQ$ against $\operatorname{sign} S$ to get $\|P^2-Q^2\|_1\ge\operatorname{Tr}(|S|(P+Q))\ge\operatorname{Tr} S^2$. The last bound follows in an eigenbasis of $S$ since $P+Q\ge\pm S$. Expand the square and use step 1.

**⟨1⟩3.** For the eigenvectors $\xi_i,\zeta_j$ and Gibbs weights $p_i,q_j$ of the two spaces, put $c_{ji}=\sup_C|\langle\zeta_j,C\xi_i\rangle|$. Then
$$
                  1/2\le\sum_{j,i}\sqrt{q_jp_i}\ c_{ji}.               \tag{2}
$$

> **⟨2⟩1.** On each matrix block $r$ write the representations as the defining space tensored with multiplicity spaces. Reshape the vector components into matrices $X_{ri},Y_{rj}$ with the defining index first. Then $c_{ji}=\sum_r\|Y_{rj}^*X_{ri}\|_1$.
>
> **Proof.** Matrix units identify all their diagonal ranges in a block with one multiplicity space. Commuting with these units gives precisely identity tensored with an arbitrary map on the multiplicities, independently in each block. The matrix entry pairs the transpose of that map with $Y_{rj}^*X_{ri}$ by trace. Singular value decomposition attains the stated sum with contractions, including when a multiplicity is zero.
>
> **⟨2⟩2.** Set $X_r=[\sqrt{p_i}X_{ri}]_i$ and $Y_r=[\sqrt{q_j}Y_{rj}]_j$ by horizontal concatenation. Then
> $$
>            \|\sqrt{\sigma_y}\sqrt{\sigma_x}\|_1=\sum_r\|Y_r^*X_r\|_1 .
> $$
>
> **Proof.** The densities on block $r$ are $X_r X_r^*,Y_rY_r^*$. Polar decomposition on their supports gives the same nonzero singular values on either side.
>
> **⟨2⟩QED.** Bound each concatenated product by the sum of the trace norms of its rectangular entries using the triangle inequality. Apply both substeps and step ⟨1⟩2.

**⟨1⟩4.** Both square-root weight sums are bounded by a fixed $M$, with their tails above $E$ at most $M e^{-\beta E/4}$.

**Proof.** For $x$ use $Z_{x,N}(\beta/4)/\sqrt{Z_{x,N}(\beta)}$ as an upper bound before the tail factor. A48.2 bounds the numerator and bounds the denominator away from zero by its uniform lowest-energy bound. Use the same estimate for $y$.

**⟨1⟩QED.** Since $c_{ji}\le1$, choose $E$ with $2M^2e^{-\beta E/4}\le1/4$. The remaining sum in (2) forces some $c_{ji}\ge1/(4M^2)$. Use attainment in step 3. The indicated matrix entry weighted on both sides gives (1).

## 2. A local coupon and its conjugate

**Inputs.** Use the [A1 §1](annulus-lattice.md) cups, including $R_a:1\to\bar a a$ and $\bar R_a:1\to a\bar a$. Put the cut just before the chosen arc, with word $X$ on that arc and $W$ on the complement. Fix a simple central object $p$ with underlying $a=Fp$. Use its unitary dual $\bar p$ and the induced standard cups in the centre, so evaluation and coevaluation are central morphisms. Use the chosen dual of the dual with interchanged cups. Equivalent representatives are identified by their fixed unitary, including in the self-dual case. The endpoint coupon and the map it gives are
$$
 t:aX\to X,\qquad
 B_p(t):K_{1,N}\to K_{p,N},\quad
 B_p(t)f=(t\otimes1_W)(1_a\otimes f).
$$
Define the conjugate coupon $t^\sharp=(R_a^*\otimes1_X)(1_{\bar a}\otimes t^*)$ and let $\pi_z$ on arc words mean the A2 action in sector $z$.

**Output A54.2.** Every contractive exterior intertwiner from $1$ to $p$ is $B_p(t)$ for $\|t\|\le\sqrt{d_p}$. Both $B_p(t), B_{\bar p}(t^\sharp)$ intertwine the exterior. One has
$$
 \begin{split}
  B_p(t)^* B_p(t)&=\pi_1(t^\sharp t^{\sharp *}),\\
  B_p(t) B_p(t)^*&\le d_p\,\pi_p(tt^*),\qquad (t^\sharp)^\sharp=t .
 \end{split}                                                          \tag{3}
$$
The two endpoints can be included together in a larger arc, and conjugation by the same local word unitary preserves their pairing.

**⟨1⟩1.** The bend $k\mapsto (R_X^*\otimes1_W)(1_{\bar X}\otimes k)$ identifies $K_{z,N}$ with $\mathrm{Hom}(\bar X Fz,W)$ isometrically, intertwining the exterior action with postcomposition. The given contraction is precomposition in these coordinates by some $s:\bar X a\to\bar X$ of norm at most one.

**Proof.** The first assertion is the first isometry in A1 §3 step 1. Decompose $\bar X$, $\bar X a$ and $W$ into simples. On each common simple $i$ the two Hom spaces are rectangular matrix spaces with inner product $d_i$ times Hilbert–Schmidt, and $\mathrm{End}(W)$ acts on the left. Matrix units as in §1 step 3 give right multiplication by a contraction on that block, since the weight is the same on both spaces. Take $s=0$ on unseen blocks.

**⟨1⟩2.** The choice $t=(\bar R_a^*\otimes1_X)(1_a\otimes s^\vee)$ gives the original contraction and has the asserted norm.

**Proof.** Here $s^\vee:X\to\bar a X$ uses the canonical double dual. The transpose identity (T) of A1 applied to $s$ gives
$$
 R_X^*(s\otimes1_X)=\bar R_{\bar X a}^*
       (1_{\bar X a}\otimes s^\vee)
       =R_X^*(1_{\bar X}\otimes t)
$$
where the middle cap denotes the nested evaluation $\bar R_{\bar X a}^*=R_X^*(1_{\bar X}\otimes\bar R_a^*\otimes1_X)$. Thus the bend of $B_p(t)f$ is the bend of $f$ precomposed by $s$. The norm follows from unitarity of the dual functor and $\|\bar R_a\|=\sqrt{d_p}$.

**⟨1⟩3.** Both maps commute through every exterior word action and (3) holds.

**Proof.** The formulas act before $W$. Write $B_p(t)$ as postcomposition by $t\otimes1_W$ after $f\mapsto1_a\otimes f$, whose norm is at most $\sqrt{d_p}$ by the trace. This gives the inequality. The inner product of two outputs is the inner product on the unit space with $\mathrm{ptr}^L_a(t^*t)=t^\sharp t^{\sharp *}$ inserted by (P) of A1. The zigzag $(\bar R_a^*\otimes1_a)(1_a\otimes R_a)=1_a$ gives the double conjugation.

**⟨1⟩4.** On enlarging the arc to $L X J$ the extension is
$$
     t'=(1_L\otimes t\otimes1_J)(e^p_L\otimes1_{XJ}) .
$$
It preserves the map in the appropriate cut coordinates, has norm at most $\|t\|$, and $(t')^\sharp$ is the analogous extension for $\bar p$.

> **⟨2⟩1.** Moving the cut past $L$ recovers $B_p(t)$ in the original coordinates.
>
> **Proof.** For $f:1\to L V$, the A1 bend gives
> $$
> L_L^p (e^p_L\otimes1_V)(1_a\otimes f)=1_a\otimes L_L^1 f .
> $$
> Indeed the two crossings in the bend combine to $e^p_{\bar L L}$ and disappear by naturality at $R_L^*$. Move $t$ and the identities on the remaining letters through the bend by [A47.1 ⟨1⟩2](torus-words.md). The norm assertion uses the unitary crossing.
>
> **⟨2⟩2.** Conjugating the extension gives the extension of $t^\sharp$.
>
> **Proof.** In $(t')^\sharp$ use
> $$
> (R_a^*\otimes1_L)(1_{\bar a}\otimes (e^p_L)^*)
>       =(1_L\otimes R_a^*)(e^{\bar p}_L\otimes1_a),
> $$
> which is centrality of evaluation at $L$ multiplied by the inverse crossing.
>
> **⟨2⟩QED.** Apply the two identities. All nested extensions use the same path of cuts inside the enlarged proper arc.

**⟨1⟩QED.** Steps 1–4 give the representation and inclusions. For a word unitary $U$ on $X$, send $t$ to $U t(1_a\otimes U^*)$. Its conjugate is $U t^\sharp(1_{\bar a}\otimes U^*)$ by the definition. This implements the two corresponding time-zero conjugations on the puncture spaces.

## 3. Passing through products

**Inputs.** On any joint heat subsequence of A48.3 use one copy of each puncture, with comparison maps as in [L60 §§1–3](thermal-probes.md). For rectangular maps, convergence on physical inputs means norm convergence in the entire common output space on each physical input, also for the adjoint. Let $I$ be an open arc with nonempty interior and positive-length complement.

**Output A54.3.** On a further subsequence there are uniformly bounded coupons supported compactly in $I$ whose two maps in §2 converge on physical inputs, with a nonzero limiting map from $1$ to $p$. They intertwine the exterior neutral operations carried with adjoints. They participate in fixed composable products, including bounded real-time translates, without intermediate heat. One can do this simultaneously for all simple $p$ and a countable basis of arcs.

**⟨1⟩1.** Inside a fixed smaller arc $I_0\Subset I$, choose the maps in §§1–2. Pass to weak limits of both physical compressions, the first nonzero.

**Proof.** The coupons and their conjugates are bounded by §2 and $\|t^\sharp\|\le\sqrt{d_p}\|t\|$. Use the ordered bases of A48.3. The two eigenvector indices from §1 lie in a fixed finite set by the heat bound at $1$ and the energy cutoff. Pass to constant indices and a converging entry of modulus at least $\kappa$. Their limiting energies are finite. Extract both weak limits by boundedness and separability.

**⟨1⟩2.** For any intermediate arc $I_0\Subset I_1\Subset I$, both evolutions at sufficiently small fixed times are approximable in operator norm by conjugating the pair with the word dynamics restricted to $I_1$.

**Proof.** Regard the maps as off-diagonal entries on the finite direct sum. The proof of [L83.2](local-time-limit.md) uses only that the initial operator commutes with disjoint interaction terms, which follows from §2. Explicitly, in its step 1 the initial commutator with an operator on a listed support vanishes off $I_0$ and is bounded by twice the map norm otherwise. The remaining commutators there are between word operators, so the same path estimate and Duhamel bound apply. Use the interaction constants of A48.3 step 4. All retained terms belong to the word algebra on $I_1$, independent of the sector. Extend the coupon inside $I_1$ as in §2 step 4 before conjugating, using a fixed cut for this arc.

**⟨1⟩3.** The two weak limits in step 1 have simultaneous representatives of the required form with convergence on physical inputs.

**Proof.** At any sufficiently small fixed averaging width, [L60 §3](thermal-probes.md) gives convergence on physical inputs with adjoints for both averaged maps. By step 2 one may take the restricted evolution in the average. This is the same averaged coupon for the pair since the weights are real. Its norm remains bounded. Let the width decrease to zero after the size limit by the diagonal argument of L83.1 step 2 on both input and output spaces. The limiting operators are the original weak limits by strong continuity.

**⟨1⟩QED.** Use L60 §2 for translates, products and exterior commutations. Each fixed exterior representative supported away from $I_1$ commutes through the maps by §2, so the limiting products agree. Apply the extractions on countably many prescribed pairs of arcs and charges by diagonal subselection. The bounds need not be uniform in the arc length.

**Scope.** The input vector yielding the nonzero entry can be excited. Neither preparation of the charged ground state from the vacuum nor a lossless change of the whole sector by a unitary has been shown. The coupons are allowed to occupy a fixed angular arc. Their lattice lengths need not stay bounded.
