# Can we refine through every successive size at half filling?

*15 December 2026. W46. Proof by GPT-6.3 Astra, checked independently by Sol. See the [review](reviews/consecutive-bank.md).*

**Question.** The decay estimate of [W42](variable-bank.md) deteriorates when $M/N$ tends to one. Even a one-site enlargement at each step need not be summable in angle along $N,N+4,N+8,\ldots$. Can we use strictly local circuits on every step, obtain one coherent family on **all** sufficiently large multiples of four, and still keep the two dimer bands and local observables?

**Answer in brief.** Yes. Use a common smaller grid for a whole interval of sizes. Undo its orbital transform, insert a pair in the detail slots and apply the transform for the next size. The old details stay present. Their occupied slots give a deterministic supply of particles for the cup test. Between any two sizes in one interval the intermediate orbital circuits cancel exactly, and the tests always stay within the same blocks. Thus the relevant enlargement is paid once per interval.

## 1. Sizes and streams

Use [W31](dimer-spectrum.md) §1 with a simple self-dual $B$ of dimension $d>1$ in a unitary fusion category, $Y=1\oplus B$, puncture $1$ and ring $K_{1,n}$. Use the site and mode order there. The two bands have bend $\pm1$ and seam factor $\mp1$. Write $P_n=T_n^*T_n$ on the joint label space $\mathcal H$. Beyond the size threshold of W31 Lemma 3 this just cuts out modes with $|j|\ge3n/16$. In particular these projections increase to one. In statements about the heat and time evolution take W31 with either penalty list of [W37](dimer-character.md). For unital observable embeddings assume the site has a unitary central lift with central vacancy as in [W18](periodic-bank.md). For half-$E_8$ use $B=x$ and the lift $1\oplus(2,1)$ of [H10](generator.md).

Write $n=4a$ and take $m=2^j$. Use the reference size $k=4m$ for the whole interval $2m\le a\le4m$, endpoints included. A step starts in the half-open interval $2m\le a<4m$. Thus an endpoint $a=4m$ has two descriptions, one for the arriving step and one for the departing step. The physical basis and $T_{4a}$ at that endpoint are the same in both descriptions. Take $m$ sufficiently large throughout.

A **group** has four sites. Each of the $m$ cells, in order $0,\ldots,m-1$, starts with one retained group and one detail group. A detail group carries two filled slots and then two vacant slots. To grow from $a=2m$ to $4m$, append one detail group at the end of one cell per step. Visit the cells in the order obtained by reversing the $j$ bits of $0,\dots,m-1$, then repeat this order once. Old sites retain their order, including at a step that extends the last cell. The retained slots carry the $k$ reference sites. The filled slots and the vacant slots carry two ordered streams of $2(a-m)$ sites each. There are no additional physical sites.

**Lemma 1 (displacement).** At every stage the first $i$ cells contain $ia/m+O(1+j)$ groups, uniformly for $0\le i\le m$. The order-preserving matching of each of the three streams to its counterpart in the merged layout of W42 moves sites by $O(1+j)$ on the *open* chain. A fixed number of layers of local orbital permutations suffice.

*Proof.* The first $v$ visits in a partial pass decompose into at most $j+1$ aligned dyadic blocks of ranks. A block of $2^h$ ranks goes to one residue class modulo $m/2^h$, so its count below $i$ differs from $2^hi/m$ by at most one. A complete pass has no discrepancy. This proves the prefix estimate. For the retained group $i$ compare with $\lceil ia/m\rceil$ in W42. For detail group $l$ in cell $i$, numbered from zero in its own stream, $l=i(a-m)/m+O(1+j)$ by the prefix estimate and the bound of three details per cell. Its merged position in groups is $\lfloor la/(a-m)\rfloor+1$. Since $a/(a-m)\le2$, it is also $ia/m+O(1+j)$. This proves the displacement bound for all slots, with no wrap.

For a permutation of displacement at most $w\ge1$, cut into blocks of lengths between $2w$ and $4w$ for large $m$. Equal numbers of input sites cross each cut in either direction by counting the sites on the left. Pair and swap these sites within $w$ of the cut. The windows are disjoint. The remaining permutation stays within blocks, giving a second layer. $\square$

## 2. Analysis and insertion

For each $(m,a)$ let $Q_{m,a}$ be the zero-index choice of [W45](variable-routes.md) item 1 for $k\to4a$, with its input columns placed at the nested slots by Lemma 1. This means first taking the stream permutation **from** the nested layout **to** the merged layout and then applying the W45 bank. It moves entire retained groups and entire detail groups, preserving the order within each stream. Write $F_{m,a}$ for placing a reference wedge in the retained slots and wedging the filled slots in site order. In the occupation basis every added pair has even degree and is adjacent, so there is no sign. Choose Gevrey order $1<\sigma<2$. The ratio $4a/k$ lies in $[2,4]$.

For a fixed $m$ put
$$R=\lceil(\log k)^2\rceil,\qquad l=\lfloor R/2\rfloor.$$
Use the two orbital layers of [W43](variable-circuit.md) items 3 and 4 and the permutation layers of Lemma 1. Lift each gate $q$ starting at site $y$ by $\mathcal R^y(V_q\otimes1)\mathcal R^{-y}$, with $\mathcal R$ the physical rotation. By [W10](anyon-bank.md) items 1 and 2 and [W11](hopping.md) item 2, its neutral action on $(p,\lambda)$ is
$$\Lambda^p\big(s_\gamma^y(q\oplus1)s_\gamma^{-y}\big)\otimes1,\qquad\gamma=(-1)^{p-1}\lambda.$$
This formula uses only the spherical rotation and the ordered minors. The central lift in W43 item 6 enters here only for observable embeddings. On the two dimer bands $\bar\gamma=\gamma=\pm1$.

Call the resulting physical unitary $U_{m,a}$. Choose it once and use its actual adjoint for analysis. On each dimer band it differs from the exterior action of the corresponding $Q_{m,a}$ by at most $4a\,\epsilon_k$, where $\epsilon_k=O_A(k^{-A})$ for every $A>0$, uniformly in $a$. Indeed the permutation is exact, W43 controls both twists, and the exterior-power bound costs at most $p\le4a$. These are exact local gates of width $O(R)$ in a bounded number of layers. The approximation concerns their action relative to the target orbital transform.

For $P_k e_\lambda=e_\lambda$ put
$$D_{m,a}e_\lambda=\Theta\big(F_{m,a}w^k_\lambda\otimes\chi^\pm_{p_{4a}(\lambda)}\big),\qquad
p_{4a}(\lambda)=p_k(\lambda)+2(a-m),$$
using the sign of the band. Set $D_{m,a}=0$ on $1-P_k$. It is isometric on $P_k$ by orthonormality of the wedges at fixed count, orthogonality of counts and orthogonality of the two bend lines. By W45 item 2,
$$\|U_{m,a}D_{m,a}-(-i)^{a-m}T_{4a}P_k\|\le4a\,\epsilon_k. \tag{1}$$

Partition the $m$ **cells** once, at the reference cut and then into consecutive blocks of $R$ to $2R-1$ cells. Every block occupies fewer than $32R$ sites at every stage. For $a\to a+1$, insert the four slots at their prescribed position. Apply the block map of [W20](dimer-bank.md) only to the block that grows. Write $B_{m,a}$ for this isometry. More explicitly, on each old configuration in that block retain all old sites and fill the first two new slots. On the ordered labels insert one cup after label $2l$ on the range of the projection of the first $2l$ labels onto $l$ cups, and after label $2l+1$ on the complementary range. With fewer than $2l+1$ labels insert the cup at the start. The insertion rank in the fusion word need not coincide with the slot rank. The two outputs have the same physical occupation and orthogonal control ranges. As in W20 item 1, distinct configurations remain distinct and the entire map is a vacancy insertion followed by one block unitary, since its range is orthogonal to that of vacancy insertion in the growing block.

**Lemma 2 (deterministic buffer).** Uniformly in the interval,
$$\|B_{m,a}D_{m,a}-D_{m,a+1}\|\le\sqrt2\big(2d^{-l}+2d^{1-m}\big). \tag{2}$$

*Proof.* Every configuration in $D_{m,a}$ has at least $2R$ particles in the growing block because each cell has at least one filled pair. Thus the small-count choice never enters here. On $\eta_p$ and $\zeta_p$ the control is aligned on one orientation and has wrong component of norm $d^{-l}$ on the other. The correct insertion on each gives the corresponding longer word, with the bend sign unchanged, by W20 item 2. Hence for either normalised sum or difference the error against the longer combination with the old denominator is at most $2d^{-l}$, since the denominator is at least one. With $p\ge2(a-m)\ge2m$, the squared denominators at $p$ and $p+2$ differ by at most $4d^{1-m}$. The change to the new normalisation costs at most $2d^{1-m}$. Old configurations go to distinct new ones with no orbital sign. The estimates therefore hold in operator norm on each band, and the triangle inequality across the orthogonal input bands costs at most $\sqrt2$. $\square$

## 3. Every size and every later size

Define
$$V_{4a+4,4a}=U_{m,a+1}B_{m,a}U_{m,a}^*.$$
For observables use the composition of $\mathrm{Ad}\,U_{m,a}^*$, the W18 embedding at the new slots dressed by the block unitary, and $\mathrm{Ad}\,U_{m,a+1}$. These are maps of the full natural-family algebras. For any multiples of four $M\ge N$ in the tail take the composites in increasing order and use identities at equality. Denote them by $V_{M,N}$ and $\alpha_{M,N}$.

**Theorem W46.**

1. The $V$ are isometries on the whole neutral spaces. With the lift, the $\alpha$ are unital injective $*$-homomorphisms and $\alpha_{M,N}(A)V_{M,N}=V_{M,N}A$ in the neutral component. Both families compose exactly through every intermediate size in this schedule.
2. Let $k(N)=4m$ for $2m\le N/4<4m$. Thus $N/4<k(N)\le N/2$. For all $A>0$,
$$\sup_{M\ge N}\|(V_{M,N}T_N-(-i)^{(M-N)/4}T_M)P_{k(N)}\|=O_A(N^{-A}). \tag{3}$$
Both boundary conditions and all labels of the reference window are included, with no lower bound on $(M-N)/N$.
3. For any fixed proper arc with room for an enlargement, the angular enlargement of its support under $\alpha_{M,N}$ on each side is at most $O((\log N)^2/N)$ uniformly in $M\ge N$. One successor step uses a bounded number of layers with width $O((\log N)^2)$ sites. Between two sizes in one interval the state map can also be implemented with a bounded number of such layers and one vacancy insertion.

*Proof.* Item 1 follows from the isometries, W18 items 4 and 7 and the definition by composition. For item 2, apply (1) at both ends of a step and (2) in the middle. The phase quotient is $-i$ and the operator-norm error is at most $(8a+4)\epsilon_k+\sqrt2(2d^{-l}+2d^{1-m})$. Since $n=4a$ is comparable with $k$, this is $O_B(n^{-B})$ for every $B>0$. The projection $P_{k(n)}$ is nondecreasing. In particular at the common endpoint of two intervals the next estimate applies on the previous window, even though its analysis circuit changes. Telescope on $P_{k(N)}$ and sum $n^{-A-2}$ over all multiples of four at least $N$. This proves (3).

For item 3, consider a subpath in one interval. The intermediate $U_{m,a}^*U_{m,a}$ cancel exactly on states and their conjugations cancel exactly on observables. The remaining input and output circuits enlarge support by $O(R)$ sites each. For the middle steps cover the input arc by all blocks it touches, including both end blocks. At each insertion the hull of the retained sites in that cover stays inside the same consecutive blocks by W18 item 5, also across the seam. The block unitary either acts within the cover or commutes with the observable. Thus no new block is needed at any intermediate step. By Lemma 1 a cell boundary with index $i$ has angle $2\pi i/m+O((1+j)/m)$ at every size. Covering the endpoints by whole blocks therefore costs $O(R/m)$ in angle for the entire subpath. For a fixed positive margin all covers are proper for large $m$, since
$$\sum_{h\ge0}\frac{(1+\log(2^hm))^2}{2^hm}=O((\log m)^2/m).$$
This bounds the total enlargement over all later intervals. For the last state-map assertion, the middle composite is a tensor product over the fixed blocks of isometries between their initial and final site objects. In a block with additions its range has the new pairs occupied, hence is orthogonal to the range of simultaneous vacancy insertion. W20's unitary swap of the two ranges implements it in one layer. Unchanged blocks use the identity. No claim that this replacement gives the same embedding on the whole observable algebra is needed. $\square$

## 4. Physical space

**Corollary.** Let $J_n$ denote the isometries into the Hilbert direct limit $\mathcal K$. Then $J_n(-i)^{n/4}T_n$ converges strongly to an isometry $W$ from $\mathcal H$, with error $O_A(n^{-A})$ on $P_{k(n)}$ for every $A>0$. Its image has infinite codimension. With the stated penalties,
$$\|J_ne^{-tK_n}J_n^*-We^{-tK}W^*\|_1\longrightarrow0\quad(t>0).$$
Real time and rotations by lattice shifts divisible by four converge strongly on $\operatorname{ran}W$ in the sense of [W32](dimer-tower.md) item 5. With the central lift, the tower representation is irreducible. Let $\mathcal M(I)$ be generated as a von Neumann algebra by the represented natural families at finite stages whose lifts at that and every later stage are supported inside one compact subarc of $I$. For the physical interval algebra of [W35](dimer-net.md),
$$W^*\mathcal M(I)W=W^*(\mathcal M(I)\cap\{WW^*\}')W=\mathcal B(I).$$

*Proof.* Estimate (3) and $J_MV_{M,N}=J_N$ give the Cauchy property and its stated rate first on the increasing windows. These exhaust the labels and all maps are contractions, so the strong limit exists and preserves norms. Under W37 item 3 the trace-norm error on the ring tends to zero. Embed into the limit and approximate $e^{-tK}$ by finite spectral sums in trace norm. On each rank-one summand strong convergence of the two copies of $J_n(-i)^{n/4}T_n$ suffices. For real time and rotations use W31 items 2 and 7 on single labels, followed by density and contractivity. Thus $J_ne^{isK_n}J_n^*W\to We^{isK}$ strongly, uniformly on compact time intervals, and $J_n\mathcal R^{r_n}J_n^*W\to We^{-ix\mathsf j}$ strongly when $4\mid r_n$ and $2\pi r_n/n\to x$, with $\mathsf j$ of W32.

For codimension take the word projections $P^{\rm word}_n$ of [W32′](dimer-complement.md), including the counts $0,2$. Both orbital circuits commute with these projections by its Lemma 1. Its deletion argument applies to the single growing block with $q=1$. At old count $p\ge4$ even, the output has $p+2\ge6$ and both dimer denominators are at least one. An unaligned deletion on a large block contributes an error at most $2d^{-l}$ on either word. In a small block deleting the inserted cup gives an exact multiple of the shorter word by the choice $I_0$. Thus W32′ item 1 gives
$$\|P^{\rm word}_{n+4}V_{n+4,n}(1-P^{\rm word}_n)\|\le6d^{-l}.$$
The sum over the tail tends to zero. The image of each $T_M$ lies in the word projection, so telescoping gives $\|W^*J_N(1-P^{\rm word}_N)\|=o(1)$. Hence $1-WW^*$ is injective on the images under $J_N$ of these complements for large $N$. Their ranks tend to infinity already at $p=6$ by W32′ item 3.

Finally W18 intertwining gives the tower representation, and compression to all finite stages gives irreducibility as in W32 item 6. Disjoint supports at a common stage commute by [A2](annulus-lattice.md) item 1. Apply the proof of W35 item 7 directly on the full sequence. If $Y$ is a limit on labels of a bounded family $Y_n$ and its adjoints in a compact subarc of $I$, lift each $Y_n$ to a natural family of the same norm on that arc. This is possible by discarding the kernel summand of the finite-dimensional arc algebra, also for rotated arcs. By item 3 the represented lifts $X_n$ lie in $\mathcal M(I)$ for large $n$. Intertwining gives $X_nW\xi=J_n(-i)^{n/4}Y_nT_n\xi+o(1)\to WY\xi$ and likewise for the adjoints. A weak cluster point therefore commutes with $WW^*$ and compresses to $Y$. The reduced algebra is weakly closed, giving the lower inclusion. For the other one, such lifts on $I'$ commute with $\mathcal M(I)$ and reduce the physical projection. Thus every compression commutes with $\mathcal B(I')$. Haag duality in W35 item 4 gives the upper inclusion. $\square$

## 5. Scope and checks

- The four-site increment is the natural one for the two reference seas. The unrestricted $N\to M$ position morphisms of W10 have no divisibility condition.
- The common reference grid describes modes of the existing sites. Analysis retains every slot. No projection onto the reference chain or additional Hilbert factor is used.
- The shrinking angular support bound is for the composite. Adding the individual support bounds at successive sizes would give a divergent series. The agreement in (3) concerns an increasing low-energy window. The coherent schedule need not equal the direct W42 bank or a different schedule at the same endpoints.
- The conformal net is on the physical space. Positive-time heat on its complement has zero limit. No dynamics on that complement or recovery of the input category is asserted.
- The [finite reference](../scripts/consecutive_bank.py) uses the exact orbital formula in floating point. The [checks](../tests/test_consecutive_bank.py) cover nested layouts through $m=64$, composition across an interval boundary and reference and excitation phases in both bands. They use no categorical gates and give no evidence for a uniform error rate.
