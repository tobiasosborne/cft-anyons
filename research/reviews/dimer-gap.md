# Review of `research/dimer-gap.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument as a brief. The referee rederived each step, sharpened one lemma and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [A1](../annulus-lattice.md) through its use in [W11](../hopping.md), and W11 itself. W20 and W27 are in preparation elsewhere and were not read, and nothing here depends on them. Nothing in `archive/` was used.*

*The text has had one reader besides the prover, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| W28.1, blocks exist for $p\ge b^2-b$ | **Correct.** Elementary. |
| W28.2, kernel | **Correct** for every $b\ge3$ and every $d>1$, with no smallness. The brief asked for $b$ large here, which is not needed. |
| W28.3, three-block estimate | **Correct with a repair.** The projection lemma is proved in the form $\|\Pi-G\|\le\|S-1\|\max(1,\|S^{-1}\|)$. |
| W28.4, gap $1-2\varepsilon$ | **Correct** once $s<1/7$. |
| W28.5, explicit $b$ | **Correct** as arithmetic on the bound. The bound is far from sharp. |
| W28.6, ring | **Correct** as stated, a statement about the span only. |
| W28.7, one penalty $q_{2b+2}$ | **Correct.** Verified by an injective assignment of pairs to windows, with no loss of a factor. |

## What was checked

- *Snake count.* In $v_1$ the legs $2k,2k+1$ are paired inside the block for both lengths $b,b+1$ with $k=\lfloor(b-1)/2\rfloor$, because $2k+1\le b$ and $2k+1$ is odd, so it is never the free last leg of an even block. Then $(\beta^{k*}\otimes1)(1\otimes\beta^k)=(\nu/d)^k1_B$ and $v_1^*Pv_1=d^{-2k}$, independent of $\nu$.
- *Block map.* $S=1+(v_1-w_1)w_1^*$ has the explicit inverse $1-(v_1-w_1)w_1^*/c$, from $w_1^*v_1=c$. So it is invertible for every $k\ge1$, and $\|S-1\|=\sqrt{2-2c}$ exactly. The scratch check reproduces this value to $10^{-15}$.
- *Range transport.* The statement "the good range is carried by $S$" was made precise as $E\approx\Pi$, meaning $\Pi E=E$ and $E\Pi=\Pi$ for the idempotent $E=SGS^{-1}$. This needs only $EV_\sigma=V_\sigma$ and that $\Pi$ is a polynomial in $R_0+R_1$ without constant term. It is an algebraic statement in $\mathrm{End}(B^l)$ and implies equality of fixed spaces in every representation.
- *Commutation.* In the sector $w_\tau w_\tau^*$ of the shared block the two $G$ act through $w_\tau$ on the left and right open legs, which are distinct, so the interchange law applies. Both vanish off $w_0w_0^*+w_1w_1^*$.
- *XOR rule and ends.* The bits propagate by $\sigma_{j+1}=\sigma_j\oplus\ell_j$. For odd $p$ exactly one end is open and $\mathrm{Hom}(1,B)=0$. For even $p$ the two orientations give $\mathrm{Hom}(1,1)$ and $\mathrm{Hom}(1,B^2)=\mathbb C\beta$.
- *The bend.* With naturality from W11 Step 1, $L_B\eta_p=\lambda v_1\beta$ and $L_B(v_1\beta)=\lambda\eta_p$ for the eigenvalue $\lambda=\pm1$ of $L_B$ on $\beta$. So $C\eta_p=\lambda v_1\beta$ and $C^2\eta_p=\eta_p$ exactly. The overlap is $(\nu/d)^{(p-2)/2}$.
- *Join.* $E_\vee=E^{(i)}+E^{(i+1)}-E^{(i)}E^{(i+1)}$ is $\approx\Pi^{(i)}\vee\Pi^{(i+1)}$, which gives the third distance $\delta$ in $\varepsilon=3\delta$.
- *Anticommutator.* $\langle\xi,AA'\xi\rangle=\langle A\xi,AA'A'\xi\rangle$ with $A,A'$ the parts of the penalties above their meet, then AM–GM. Each penalty meets at most two neighbours, hence $1-2\varepsilon$.
- *Translated penalty.* Assign pair $i$ the window starting at $\min(t_i,p-L+1)$. All pairs but the last start before $p-L+1$ because $b>2$, and the last starts at or after it. So the map is injective and $H\le H'$ with constant $1$.

## Corrections to the brief

1. *Projection lemma.* The brief bounded the distance between a projection and its transported range by an unspecified $O(d^{-k})$. The study uses $(\Pi-G)^2=\Pi(1-G)\Pi+(1-\Pi)G(1-\Pi)$ to get $\|\Pi-G\|\le\|S-1\|\max(1,\|S^{-1}\|)$, which gives $\delta=s/(1-s)$ rather than the cruder $s(1+s)/(1-s)$ of the referee's first pass.
2. *Kernel hypothesis.* The kernel needs no largeness of $b$. Invertibility of each $S_j$ holds for $k\ge1$.
3. *The phase of $\zeta$.* $\zeta_p=C\eta_p$ is $\lambda$ times the diagram with cups $(1,p),(2,3),\dots$. The brief left the phase implicit. That $\lambda$ equals $\nu$ in the usual convention is not used and not checked here.
4. *Threshold.* The partition exists for $p\ge b^2-b$, which is the Frobenius threshold for parts $b$ and $b+1$, and every partition works.
5. *Gap constant.* Positive gap needs $d^k>21.98$. For half-$E_8$ this is $b=7$ with gap at least $1/8$, and $b=11$ gives at least $4/5$.

## Attempts to break it

- *Hidden kernel in other channels.* On the Temperley–Lieb path representations the kernel also appears in $\rho_1$ (odd $p$) and $\rho_2$ (even $p$). These are the patterns with one open end, or with the two outer legs fused to the spin-one channel. In $\mathcal C$ they come with multiplicity $\dim\mathrm{Hom}(1,B)=0$ and with the complement of $\beta$ in $\mathrm{Hom}(1,B^2)$, also $0$. The numerics match Step 5 exactly in every sector tested.
- *Small blocks.* At $b=2$, where $k=0$ and the proof is empty, the kernel dimensions are still right. The proof does not explain this.
- *Uniformity at small $b$.* For $d=\sqrt2$ and $b=3$ the measured gap drifts from $0.47$ to $0.27$ as $p$ grows to $28$. This is far outside the proof's regime ($b\ge19$ for $d=\sqrt2$) and says nothing about W28. It does warn that uniformity for small $b$ is not to be assumed.
- *Long products.* The global $\mathbf S$ has norm up to $(1+s_1)^m$. It enters the kernel only through invertibility and the gap only through three factors, so no estimate on it is needed.
- *Braiding and $\nu$.* The penalties are polynomials in the $e_i$, so $\nu$ cannot enter $H$. A check with the path model, where effectively $\nu=+1$, therefore covers both signs.

## Gaps and limits

- The numerics cannot reach the regime $d^k\ge22$ and test the lemmas only on small blocks with $k\le2$.
- Completeness of the path representations, used only to choose test cases, is quoted and not rechecked. So is Jones's restriction $d\ge\sqrt2$ used in a scope remark.
- Item 6 is not a gap statement for a ring. Seam penalties, other charges, vacancies and hopping are untouched.

## Diagnostics run

A scratch script in the referee's session, not committed, built the path representations at $d=\sqrt2,\varphi,\sqrt3,2,[3],3$. It checked the Temperley–Lieb relations, the block and pair identities of Steps 2 to 4 and Step 1(b) on three blocks, the kernel dimension in every sector for $b=2,3,4$ and $p$ up to $16$ to $28$, the overlap $d^{1-p/2}$, and the translated penalty. All agreed with the study. The numbers are summarised in its Diagnostics section.

# Second review

*Referee Sonnet 5.5, 15 December 2026. This is the first reader who is not the author of the text. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the [study](../dimer-gap.md), the review above, [W11](../hopping.md) for the naturality of the bend, and for the interface only [W28′](../dimer-range.md), [W29](../hopping-comparison.md) and [W30](../hopping-gap.md). Of [W27](../dimer-local.md) only the sign convention was consulted. Nothing in `archive/` was used. No edit was made to W28′, W30, the register or the git index.*

## Verdict

| Claim | Verdict |
|---|---|
| W28.1 to W28.3 | **Correct.** Every step rederived with no change to the statements. |
| W28.4, W28.5 | **Correct.** The constants were recomputed independently. |
| W28.6, W28.7 | **Correct.** |
| W28.8, cyclic windows | **Added in this review.** Three lines from W11 Step 1 and W28.6, 7. Read by nobody else. |
| Interface to W28′, W29, W30 | **W28′ and W29 match exactly. W30 did not, and now does through item 8.** |

## What was rederived

- *Snake count.* In $v_1$ the cups are $(2,3),\dots,(2k,2k+1)$ and the caps of $\beta^{k*}$ are $(1,2),\dots,(2k-1,2k)$. They chain into $k$ zigzags $(\beta^*\otimes1)(1\otimes\beta)=\nu d^{-1}$, so $v_1^*Pv_1=d^{-2k}$. Both patterns start with at least $k$ cups for $\ell\in\{b,b+1\}$ and $k=\lfloor(b-1)/2\rfloor$.
- *Block map.* With $w_1^*(v_1-w_1)=c-1$ one finds $SS^{-1}=1$ coefficient by coefficient, and $\lVert S-1\rVert^2=\lVert(v_1-w_1)^*(v_1-w_1)\rVert=2-2c$ because $w_1^*$ is a coisometry.
- *Range transport.* $E\approx\Pi$ follows from $EV_\sigma=V_\sigma$ and $\Pi E=E$ through a polynomial in $R_0+R_1$. For Step 1(b) the identity $(\Pi-G)^2=\Pi(1-G)\Pi+(1-\Pi)G(1-\Pi)$ is correct and the two displayed bounds are correct. The same lemma applied to the pair $\Pi^{(i)},\Pi^{(i+1)}$ gives $E_\vee\approx\Pi_\vee$.
- *Commutation and the long product.* By induction on the number of blocks each term of $G^{(1)}\cdots G^{(m)}$ ends in the factor $w^{(m+1)}_\tau$ of the last block. So the product is $\sum_\sigma\mathcal W_\sigma\mathcal W_\sigma^*$ with the bit rule $\sigma_{j+1}=\sigma_j\oplus\ell_j$. The global map $\mathbf S$ enters only through invertibility. No norm of a product of more than three factors is used anywhere.
- *Kernel and ends.* $\dim\mathrm{Hom}(1,B^2)=1$ for simple self-dual $B$ and $\mathrm{Hom}(1,B)=0$. So even $p$ gives exactly $\eta_p$ and $v_1^p\beta$, and odd $p$ gives $0$. Naturality from W11 Step 1 gives $L_B\eta_p=\lambda v_1^p\beta$ and $L_B(v_1^p\beta)=\lambda\eta_p$ with the chosen $T$, and the overlap is a closed loop of $(p-2)/2$ zigzags and one $\beta^*\beta=1$.
- *Gap.* $AA'=q^{(i)}q^{(i+1)}-q_\wedge$ holds because $q_\wedge\le q^{(i)},q^{(i+1)}$. Only the fact that $q_\wedge$ is a projection below both is used. The Hilbert space meet $\pi(q)\wedge\pi(q')$ and $\pi(q\wedge q')$ coincide anyway, since $(PQ)^n\to P\wedge Q$ and $\pi$ is continuous. Two penalties two apart act on disjoint legs, so the cross terms are positive.
- *Frobenius.* $p\ge b^2-b$ gives $m\ge b-1\ge r$, so $r$ blocks of $b+1$ and $m-r$ of $b$ exist.
- *Item 7.* $t_i\le p-3b+1<p-(2b+2)+1$ exactly when $b>2$, so the assignment of windows is injective, and each pair lies in its window.
- *Constants.* With $x=d^{-k}$ the threshold $s<1/7$ is $x<0.045504$, that is $d^k>21.976$. At $x=1/25$ and $x=1/100$ the guaranteed gap $1-6\delta$ is $0.14372$ and $0.81251$. The table of $b$ is right for $d=[3],2,\varphi,\sqrt2$. For $[3]=1+2\cos(\pi/15)=2.9563$ the pairs are $(b,d^k)=(7,25.8)$ and $(11,225.8)$. For $\sqrt2$ the pairs are $(21,32)$ and $(29,128)$, and $b=19$ already gives a positive gap since $2^{9/2}=22.6$.

## Attempts to break it

- *Categorical transfer.* All identities are equations in $\mathrm{End}(B^n)$ by the interchange law and one zigzag. The map $T\mapsto1\otimes T\otimes1$ is an injective $*$-homomorphism, so norms do not grow, and the representation on $M_p$ is contractive. Nothing needs the representation to be faithful.
- *Range and intersection norms.* The three-block estimate is a statement about the distance of a product of two projections from their meet. It does not need the meet to be computed in a particular representation. Numerically it is $0.040=d^{-k}$ in the two sectors where it is not zero, far below $3\delta$.
- *Open ends.* Both end bits are free, which is why two orientations survive. For odd $p$ exactly one end is open. The case $p$ even with both ends open gives the plane. A third kernel vector would need a bit pattern outside the XOR rule, and Step 4 shows there is none.
- *Independence of the Frobenius–Schur sign.* Only $\nu^2$ enters. The algebra generated by the $e_i$ satisfies $e_i^2=e_i$, $e_ie_{i\pm1}e_i=d^{-2}e_i$ for either sign, so the path representations used in the diagnostics are the same algebra for both. $\lambda$ and $\nu$ affect only the phase of $\zeta_p$.
- *Windows.* The injection of Step 11 needs $b>2$ and nothing more. Item 6 needs $l<p$ so that the pair $(1,p)$ of $\zeta_p$ cannot lie inside a window.
- *A trap that was ruled out.* The block map $S_j$ is the same in the two pairs that contain block $j$, so the conjugation in Step 7 by $S_i\otimes S_{i+1}\otimes S_{i+2}$ acts correctly on both $G^{(i)}$ and $G^{(i+1)}$.

## Interface with W28′, W29 and W30

- *W28′.* Its operator $G_p$, windows $w_i$, patterns $v^{(l)}_\sigma$ and subobject $S_l$ coincide with $H$, $q^{(i)}$, $v^l_\sigma$ and $\Pi_l$ here. Its $\Pi_p$ is the projection onto $\ker H$ of W28.2. H28 holds with $a=1-2\varepsilon$ for every partition when $s<1/7$. Its overlap and invariance statements agree with W28.2 and the bend.
- *W29.* The hypothesis $H_{\rm ord}\ge a(1-P_p)$ is W28.7 with $\mathcal Q=\{q_{2b+2}\}$, $k_*=2b+2$ and $p_0=\max(b^2-b,2b+3)$. Translates are the right objects, since W11 Step 1 gives $C(X\otimes1)C^{-1}=1\otimes X$. $P_p$ commutes with the seam unitary because the span is $C$-invariant and $C$ is unitary.
- *W30.* Its hypothesis (G) is a gap for the sum over all $p$ cyclic windows $C^{r-1}(q_s\otimes1)C^{1-r}$ on $M_p$ with $C^p=1$. W28 as first written gave only the open chain and said the ring was not shown. That was too cautious. Item 8 shows the cyclic sum dominates the open one, kills the same span and so has the same kernel and gap. The conditions $p_0\ge\ell$, $q_s$ a projection, and $P_p=\bigcap\ker q_{s,r}$ hold with $\ell=2b+2$.
- *Seam and translation.* In W28 the seam enters only through $C$. The conjugation formula shows that windows through the seam are $C$-conjugates of windows inside the chain. Whether a block-pair penalty through the seam has a gap is not claimed.

## Edits made

In [dimer-gap.md](../dimer-gap.md) the header now records this reading. Item 8 and Step 12 were added. The "Ring" scope bullet, which said a ring gap was not shown, was replaced. The "Not tested" diagnostics bullet was split, since the proof regime is reachable at $d=5$ and $b=5$, and the first open item was narrowed. A pointer says that W27 identifies $\lambda$ with $\nu$. No statement of items 1 to 7 was changed.

## Gaps and limits

- Item 8 is a corollary written by this referee and has had no other reader.
- The constants are far from sharp. At $d=5$, $b=5$ the measured gap is $0.959$ and the proved one $0.144$.
- Completeness of the path representations is quoted. The runs below test the algebra and say nothing about a particular $\mathcal C$.
- Nothing is claimed for charge sectors other than $M_p$, vacancies, hopping, or a nontrivial puncture.

## Diagnostics run

A scratch script in the referee's session, not committed, built the Temperley–Lieb path representation on $A_\infty$ at $d=5$ with the standard $q$-number weights, and set $q_l=(1-R_0-R_1)^8$, which equals the support projection to $10^{-20}$ when $d^{-(l/2-1)}\le2\cdot10^{-3}$. It found the following.

- Three blocks $(5,5,5)$ with $k=2$, so $x=0.04$, $s=0.1249$ and $3\delta=0.428$. The distance $\lVert q^{(1)}q^{(2)}-q^{(1)}\wedge q^{(2)}\rVert$ was $0.03997$ and $0.04000$ in the sectors with endpoint $1$ and $3$, and below $3\cdot10^{-15}$ in the sectors $5,7,9$.
- $p=20$ with $(5,5,5,5)$ and endpoint $0$, dimension $16796$. The kernel had dimension $2$ and the next eigenvalue was $0.95924$. For $p=22$ with $(5,6,6,5)$ and $(6,5,5,6)$ it was $2$ with $0.98870$ and $0.95921$. For $p=21$ in the sector with endpoint $1$ and blocks $(5,5,6,5)$ and $(6,5,5,5)$ it was $2$ with $0.95921$ in both. The proved lower bound is $0.1437$.
- $p=20$ with $H'$, $L=12$. The kernel had dimension $2$, the next eigenvalue was $2.0$ and the least eigenvalue of $H'-H$ was $-3\cdot10^{-15}$.
- The constants $s_1$, $s$, $\delta$, the threshold $d^k>21.976$ and the table of $b$ were recomputed numerically and agree.

Item 6 and item 8 were not run. They are consequences of naturality of the bend and of item 2.

## Integration check, 15 December 2026

GPT-6.3 Astra checked the addition in item 8 separately. Conjugation by the right bend moves an interior window one position to the right by W11 Step 1. The cyclic sum therefore contains the open sum. The two dimer vectors span a bend-invariant subspace, so each remaining positive term also vanishes on the open kernel. This preserves the lower bound on its orthogonal complement. Item 8 is accepted.

The decimal $21.98$ in the first two readings rounded the threshold up. It is sufficient but cannot be used for an exact equivalence. Solving the displayed equation in Step 9 gives the threshold $1/(u\sqrt{1-u^2/4})=21.97602785\ldots$ used in the integrated study. This changes none of the examples.
